"""Push setpoints to an open thermostat, behind a guardrail.

Backends (pick with WXSTAT_THERMOSTAT):

* ``mock`` (default): writes state.json next to the working dir. Good for demos.
* ``homeassistant``: Home Assistant REST API, any ``climate.*`` entity. That
  covers ESPHome thermostats, Zigbee/Z-Wave thermostats, ecobee, Nest and
  most others HA already knows. Env: HA_URL, HA_TOKEN (long-lived access
  token), HA_ENTITY, HA_UNITS (F or C, match your HA unit system).
* ``mqtt``: publishes JSON to ``<prefix>/setpoint`` and a retained day
  schedule to ``<prefix>/schedule``. Point an ESPHome, Tasmota or HA MQTT
  climate at those topics. Env: MQTT_HOST, MQTT_PORT, MQTT_USER, MQTT_PASSWORD,
  MQTT_PREFIX. Needs ``pip install paho-mqtt``.

Every write goes through :class:`Guardrail` first, whether a cron job or an AI
agent asked for it. The agent never gets a raw thermostat handle.
"""
from __future__ import annotations

import json
import os
import time
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path

from .comfort import c_to_f

HVAC_MODES = {"cool", "dry", "heat", "fan_only", "off", "heat_cool", "auto"}


class GuardrailError(ValueError):
    pass


@dataclass
class Guardrail:
    """Hard limits that hold no matter who is asking."""
    min_c: float = float(os.environ.get("WXSTAT_MIN_C", "20.0"))
    max_c: float = float(os.environ.get("WXSTAT_MAX_C", "28.0"))
    max_step_c: float = float(os.environ.get("WXSTAT_MAX_STEP_C", "3.0"))
    max_writes_per_hour: int = int(os.environ.get("WXSTAT_MAX_WRITES_PER_HOUR", "6"))
    allow_write: bool = os.environ.get("WXSTAT_ALLOW_WRITE", "").lower() in ("1", "true", "yes")
    _writes: list[float] = field(default_factory=list)

    def check(self, setpoint_c: float, mode: str, current_c: float | None) -> list[str]:
        problems = []
        if mode not in HVAC_MODES:
            problems.append(f"mode {mode!r} is not one of {sorted(HVAC_MODES)}")
        if not (self.min_c <= setpoint_c <= self.max_c):
            problems.append(f"setpoint {setpoint_c:.1f} C is outside {self.min_c}-{self.max_c} C")
        if current_c is not None and abs(setpoint_c - current_c) > self.max_step_c:
            problems.append(f"change of {abs(setpoint_c - current_c):.1f} C exceeds the "
                            f"{self.max_step_c} C step limit")
        now = time.time()
        self._writes = [t for t in self._writes if now - t < 3600]
        if len(self._writes) >= self.max_writes_per_hour:
            problems.append(f"rate limit: {self.max_writes_per_hour} writes per hour")
        return problems

    def record(self):
        self._writes.append(time.time())


class Thermostat:
    name = "base"

    def read(self) -> dict:
        raise NotImplementedError

    def set(self, setpoint_c: float, mode: str) -> dict:
        raise NotImplementedError

    def publish_schedule(self, schedule: list[dict]) -> dict:
        return {"published": False, "why": f"{self.name} has no schedule channel; "
                "the hourly job applies the current block instead"}


class MockThermostat(Thermostat):
    name = "mock"

    def __init__(self, path: str | None = None):
        self.path = Path(path or os.environ.get("WXSTAT_MOCK_STATE", "thermostat-state.json"))

    def read(self) -> dict:
        if self.path.exists():
            return json.loads(self.path.read_text())
        return {"setpoint_c": 24.0, "mode": "cool", "schedule": []}

    def set(self, setpoint_c: float, mode: str) -> dict:
        st = self.read()
        st.update(setpoint_c=setpoint_c, setpoint_f=round(c_to_f(setpoint_c), 1), mode=mode,
                  updated=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
        self.path.write_text(json.dumps(st, indent=2))
        return st

    def publish_schedule(self, schedule: list[dict]) -> dict:
        st = self.read()
        st["schedule"] = schedule
        self.path.write_text(json.dumps(st, indent=2))
        return {"published": True, "blocks": len(schedule), "where": str(self.path)}


class HomeAssistant(Thermostat):
    """POST /api/services/climate/set_hvac_mode and set_temperature."""
    name = "homeassistant"

    def __init__(self):
        self.url = os.environ["HA_URL"].rstrip("/")
        self.token = os.environ["HA_TOKEN"]
        self.entity = os.environ.get("HA_ENTITY", "climate.thermostat")
        self.units = os.environ.get("HA_UNITS", "F").upper()

    def _call(self, method: str, path: str, body: dict | None = None):
        req = urllib.request.Request(
            f"{self.url}{path}", method=method,
            data=None if body is None else json.dumps(body).encode(),
            headers={"Authorization": f"Bearer {self.token}", "Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=10) as r:
            return json.loads(r.read().decode() or "null")

    def read(self) -> dict:
        s = self._call("GET", f"/api/states/{self.entity}")
        t = s["attributes"].get("temperature")
        c = None if t is None else (t - 32) * 5 / 9 if self.units == "F" else t
        return {"setpoint_c": c, "mode": s["state"], "raw": s["attributes"]}

    def set(self, setpoint_c: float, mode: str) -> dict:
        temp = round(c_to_f(setpoint_c)) if self.units == "F" else round(setpoint_c * 2) / 2
        self._call("POST", "/api/services/climate/set_hvac_mode",
                   {"entity_id": self.entity, "hvac_mode": mode})
        if mode not in ("off", "fan_only"):
            self._call("POST", "/api/services/climate/set_temperature",
                       {"entity_id": self.entity, "temperature": temp})
        return {"entity": self.entity, "temperature": temp, "units": self.units, "mode": mode}


class MQTT(Thermostat):
    name = "mqtt"

    def __init__(self):
        import paho.mqtt.publish as publish  # optional dependency
        self.publish = publish
        self.prefix = os.environ.get("MQTT_PREFIX", "wxstat/home")
        self.kw = {"hostname": os.environ.get("MQTT_HOST", "localhost"),
                   "port": int(os.environ.get("MQTT_PORT", "1883"))}
        if os.environ.get("MQTT_USER"):
            self.kw["auth"] = {"username": os.environ["MQTT_USER"],
                               "password": os.environ.get("MQTT_PASSWORD", "")}
        self.last: dict = {}

    def read(self) -> dict:
        return self.last or {"setpoint_c": None, "mode": None}

    def set(self, setpoint_c: float, mode: str) -> dict:
        msg = {"setpoint_c": setpoint_c, "setpoint_f": round(c_to_f(setpoint_c), 1), "mode": mode}
        self.publish.multiple([
            (f"{self.prefix}/setpoint", json.dumps(msg), 1, True),
            (f"{self.prefix}/mode", mode, 1, True),
            (f"{self.prefix}/target_temp_c", f"{setpoint_c:.1f}", 1, True)], **self.kw)
        self.last = msg
        return {"topic": f"{self.prefix}/setpoint", **msg}

    def publish_schedule(self, schedule: list[dict]) -> dict:
        self.publish.single(f"{self.prefix}/schedule", json.dumps(schedule), qos=1,
                            retain=True, **self.kw)
        return {"published": True, "topic": f"{self.prefix}/schedule", "blocks": len(schedule)}


def get_thermostat(kind: str | None = None) -> Thermostat:
    kind = (kind or os.environ.get("WXSTAT_THERMOSTAT", "mock")).lower()
    return {"mock": MockThermostat, "homeassistant": HomeAssistant, "ha": HomeAssistant,
            "mqtt": MQTT}[kind]()


def apply(stat: Thermostat, setpoint_c: float, mode: str, guard: Guardrail,
          dry_run: bool | None = None) -> dict:
    """The only path to a write. Returns what happened, including refusals."""
    try:
        current = stat.read().get("setpoint_c")
    except Exception:
        current = None
    problems = guard.check(setpoint_c, mode, current)
    if problems:
        return {"applied": False, "refused": problems, "setpoint_c": setpoint_c, "mode": mode}
    if dry_run is None:
        dry_run = not guard.allow_write
    if dry_run:
        return {"applied": False, "dry_run": True, "would_set": {"setpoint_c": setpoint_c,
                "setpoint_f": round(c_to_f(setpoint_c), 1), "mode": mode},
                "hint": "set WXSTAT_ALLOW_WRITE=1 to let this write"}
    res = stat.set(setpoint_c, mode)
    guard.record()
    return {"applied": True, "backend": stat.name, "result": res}
