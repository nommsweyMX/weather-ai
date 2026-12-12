"""The four things the service does. The CLI, the cron job and the MCP server
all call these, so a human, a schedule and an AI agent get the same answers."""
from __future__ import annotations

import os
from datetime import datetime, timezone

from .comfort import Comfort, advise
from .schedule import Household, as_json, blocks, build, savings
from .sources import current_conditions, day_ahead
from .thermostat import Guardrail, apply, get_thermostat

GUARD = Guardrail()


def location() -> tuple[float, float]:
    # Default: Houston, TX (inside NDFD, hot and humid). Override with WXSTAT_LAT/LON.
    return float(os.environ.get("WXSTAT_LAT", "29.7604")), float(os.environ.get("WXSTAT_LON", "-95.3698"))


def household() -> Household:
    peak = os.environ.get("WXSTAT_PEAK", "16-21")
    hh = Household(utc_offset_h=float(os.environ.get("WXSTAT_UTC_OFFSET", "-5")))
    if peak.lower() in ("", "none", "off"):
        hh.peak_start = None
    else:
        a, b = peak.split("-")
        hh.peak_start, hh.peak_end = int(a), int(b)
    return hh


def conditions() -> dict:
    lat, lon = location()
    obs, trail = current_conditions(lat, lon)
    a = advise(obs.temp_c, obs.rh, indoor_dp_c=obs.indoor_dewpoint_c)
    return {"observation": obs.as_dict(), "source_trail": trail, "advice": a.as_dict()}


def plan(hours: int = 24, start: datetime | None = None) -> dict:
    lat, lon = location()
    fc, trail = day_ahead(lat, lon)
    hh = household()
    try:
        obs, _ = current_conditions(lat, lon)
        hh.indoor_dp_c = obs.indoor_dewpoint_c
    except Exception:
        pass
    if start is None and os.environ.get("WXSTAT_OFFLINE"):
        start = fc.times[0]
    hrs = build(fc, Comfort(), hh, start=start, hours=hours)
    return {"forecast_source": fc.source, "source_trail": trail,
            "blocks": blocks(hrs), "hours": as_json(hrs), "savings": savings(hrs)}


def publish(dry_run: bool | None = None) -> dict:
    p = plan()
    stat = get_thermostat()
    if dry_run is None:
        dry_run = not GUARD.allow_write
    if dry_run:
        return {"published": False, "dry_run": True, "blocks": p["blocks"]}
    return stat.publish_schedule(p["blocks"])


def apply_now(dry_run: bool | None = None, now: datetime | None = None) -> dict:
    """Apply the block that covers 'now'."""
    p = plan()
    now = now or datetime.now(timezone.utc)
    blk = next((b for b in p["blocks"]
                if datetime.fromisoformat(b["start"]) <= now < datetime.fromisoformat(b["end"])),
               p["blocks"][0])
    res = apply(get_thermostat(), blk["setpoint_c"], blk["mode"], GUARD, dry_run=dry_run)
    return {"block": blk, **res}


def set_setpoint(setpoint_c: float, mode: str, dry_run: bool | None = None) -> dict:
    return apply(get_thermostat(), setpoint_c, mode, GUARD, dry_run=dry_run)
