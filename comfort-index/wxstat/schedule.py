"""Turn a day-ahead forecast into a thermostat schedule.

For every forecast hour we ask the comfort engine for a setpoint, then layer
three household rules on top:

* Sleep: a little cooler overnight.
* Pre-cool: if the utility has a peak window (time-of-use rates), cool the
  house a bit in the two hours before it, then let it coast during the peak.
  The forecast is what makes this possible: you only pre-cool on days when the
  afternoon will actually be hot and sticky.
* Guardrails: every setpoint stays inside the homeowner's min/max band.

Hours with the same setpoint and mode are merged into blocks, which is the
shape most thermostats (and Home Assistant schedules) want.

The naive baseline for comparison is the familiar 72 F, cool all day.
"""
from __future__ import annotations

from dataclasses import dataclass, field, asdict
from datetime import datetime, timedelta, timezone

from .comfort import Comfort, advise, c_to_f, dewpoint_c, vapour_pressure_hpa
from .sources import Forecast


@dataclass
class Household:
    utc_offset_h: float = -6.0     # local time for sleep and peak windows
    sleep_start: int = 22
    sleep_end: int = 6
    sleep_offset_c: float = -0.5
    peak_start: int | None = 16    # None = flat-rate electricity
    peak_end: int = 21
    precool_hours: int = 2
    precool_c: float = -1.0
    coast_c: float = 1.0
    indoor_dp_c: float | None = None   # measured, if the station has an indoor sensor


@dataclass
class Hour:
    time: str
    local_hour: int
    outdoor_c: float
    outdoor_rh: float
    outdoor_dp_c: float
    heat_index_c: float
    setpoint_c: float
    mode: str
    naive_c: float
    tags: list[str] = field(default_factory=list)
    reason: str = ""


def _in_window(h: int, start: int, end: int) -> bool:
    return start <= h < end if start <= end else (h >= start or h < end)


def build(fc: Forecast, cfg: Comfort | None = None, hh: Household | None = None,
          start: datetime | None = None, hours: int = 24) -> list[Hour]:
    cfg, hh = cfg or Comfort(), hh or Household()
    start = (start or datetime.now(timezone.utc)).replace(minute=0, second=0, microsecond=0)
    idx = [i for i, t in enumerate(fc.times) if t >= start][:hours]
    if not idx:
        idx = list(range(min(hours, len(fc.times))))
    window = [fc.temp_c[i] for i in idx]
    mean = sum(window) / len(window)

    out: list[Hour] = []
    for i in idx:
        t, tc, rh = fc.times[i], fc.temp_c[i], fc.rh[i]
        local = int(((t.hour + hh.utc_offset_h) % 24 + 24) % 24)
        a = advise(tc, rh, outdoor_mean_c=mean, indoor_dp_c=hh.indoor_dp_c, cfg=cfg)
        sp, tags = a.setpoint_c, []
        cooling = a.mode in ("cool", "dry")
        if _in_window(local, hh.sleep_start, hh.sleep_end):
            sp += hh.sleep_offset_c if cooling else -1.0
            tags.append("sleep")
        if cooling and hh.peak_start is not None:
            pre = (hh.peak_start - hh.precool_hours) % 24
            if _in_window(local, pre, hh.peak_start):
                sp += hh.precool_c
                tags.append("pre-cool")
            elif _in_window(local, hh.peak_start, hh.peak_end):
                sp += hh.coast_c
                tags.append("coast")
        if cooling:
            sp = min(cfg.max_setpoint_c, max(cfg.min_setpoint_c, sp))
        reason = a.reason
        if tags and round(c_to_f(sp)) != round(c_to_f(a.setpoint_c)):
            reason += f" Scheduled at {c_to_f(sp):.0f} F ({', '.join(tags)})."
        out.append(Hour(t.isoformat(), local, round(tc, 2), round(rh, 1),
                        round(dewpoint_c(tc, rh), 2), round(a.outdoor_heat_index_c, 2),
                        round(sp * 2) / 2, a.mode,
                        cfg.naive_setpoint_c if tc >= 16 else cfg.heat_setpoint_c,
                        tags, reason))
    return out


def blocks(hours: list[Hour]) -> list[dict]:
    """Merge consecutive hours with the same setpoint, mode and tags."""
    res: list[dict] = []
    for h in hours:
        key = (h.setpoint_c, h.mode, tuple(h.tags))
        if res and res[-1]["_key"] == key:
            res[-1]["end"] = h.time
            res[-1]["hours"] += 1
            continue
        res.append({"_key": key, "start": h.time, "end": h.time, "hours": 1,
                    "local_start": h.local_hour, "setpoint_c": h.setpoint_c,
                    "setpoint_f": round(c_to_f(h.setpoint_c)), "mode": h.mode,
                    "tags": h.tags, "reason": h.reason})
    for b in res:
        b.pop("_key")
        b["end"] = (datetime.fromisoformat(b["end"]) + timedelta(hours=1)).isoformat()
    return res


def savings(hours: list[Hour]) -> dict:
    """A load proxy, not kWh: sensible degree-hours plus a latent term.

    Sensible load ~ (outdoor - setpoint) for each cooling hour. Latent load ~
    vapour pressure the AC has to pull out. Both scale with the same house, so
    the ratio is meaningful even though the units are not energy.
    """
    def load(sp_attr: str) -> float:
        total = 0.0
        for h in hours:
            sp = getattr(h, sp_attr)
            if h.outdoor_c >= 16:
                total += max(0.0, h.outdoor_c - sp)
                total += 0.15 * max(0.0, vapour_pressure_hpa(h.outdoor_dp_c) - vapour_pressure_hpa(12.0))
        return total

    naive, smart = load("naive_c"), load("setpoint_c")
    pct = 0.0 if naive == 0 else 100.0 * (naive - smart) / naive
    return {"naive_load": round(naive, 1), "comfort_load": round(smart, 1),
            "reduction_pct": round(pct, 1),
            "note": "Cooling-load proxy (degree-hours plus a latent term), not metered kWh."}


def as_json(hours: list[Hour]) -> list[dict]:
    return [asdict(h) for h in hours]
