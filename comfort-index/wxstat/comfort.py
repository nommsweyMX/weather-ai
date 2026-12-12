"""Comfort physics: how the outside actually feels, and what that means indoors.

Everything is metric inside (deg C, %, hPa). Fahrenheit helpers are at the bottom.

The idea in one line: pick the indoor setpoint that hits a target *apparent*
temperature, given how much moisture is in the indoor air, instead of chasing
the outdoor thermometer. Dry air lets you run warmer; humid air needs drying,
not a colder blast.

Formulas
--------
* Dew point and vapour pressure: Magnus form (Alduchov and Eskridge 1996,
  a=17.625, b=243.04 C).
* Heat index: NWS Rothfusz regression with the NWS adjustments
  (https://www.wpc.ncep.noaa.gov/html/heatindex_equation.shtml).
* Humidity correction: Steadman's apparent temperature without wind or sun,
  AT = T + 0.33 e - 4.0 (Steadman 1994, as used by the Australian Bureau of
  Meteorology). Indoors there is no sun and little wind, so the shaded,
  still-air form fits. We only use its humidity slope: each extra hPa of
  vapour pressure feels like 0.33 C warmer, relative to a reference indoor
  dew point of 12 C (54 F).
* Target comfort: the ASHRAE 55 adaptive comfort line, Tcomf = 0.31 Tout + 17.8,
  clamped to a sensible indoor band. People accept warmer rooms when it has
  been hot outside for a while, which is exactly why "hot outside" should not
  mean "blast cold air".
"""
from __future__ import annotations

import math
from dataclasses import dataclass, asdict

A, B = 17.625, 243.04
REF_DP_C = 12.0  # indoor dew point at which the setpoint equals the comfort target


def vapour_pressure_hpa(dewpoint_c: float) -> float:
    return 6.1094 * math.exp(A * dewpoint_c / (B + dewpoint_c))


def dewpoint_c(temp_c: float, rh: float) -> float:
    rh = min(max(rh, 1.0), 100.0)
    g = math.log(rh / 100.0) + A * temp_c / (B + temp_c)
    return B * g / (A - g)


def rh_from_dewpoint(temp_c: float, dp_c: float) -> float:
    return min(100.0, 100.0 * vapour_pressure_hpa(dp_c) / vapour_pressure_hpa(temp_c))


def heat_index_c(temp_c: float, rh: float) -> float:
    """NWS heat index. Below about 80 F it returns the simple Steadman fit."""
    t = c_to_f(temp_c)
    simple = 0.5 * (t + 61.0 + (t - 68.0) * 1.2 + rh * 0.094)
    if (simple + t) / 2 < 80:
        return f_to_c(simple)
    hi = (-42.379 + 2.04901523 * t + 10.14333127 * rh - 0.22475541 * t * rh
          - 6.83783e-3 * t * t - 5.481717e-2 * rh * rh + 1.22874e-3 * t * t * rh
          + 8.5282e-4 * t * rh * rh - 1.99e-6 * t * t * rh * rh)
    if rh < 13 and 80 <= t <= 112:
        hi -= ((13 - rh) / 4) * math.sqrt((17 - abs(t - 95.0)) / 17)
    elif rh > 85 and 80 <= t <= 87:
        hi += ((rh - 85) / 10) * ((87 - t) / 5)
    return f_to_c(hi)


def apparent_indoor_c(temp_c: float, dp_c: float) -> float:
    """Steadman apparent temperature, shade and still air."""
    return temp_c + 0.33 * vapour_pressure_hpa(dp_c) - 4.0


def adaptive_target_c(outdoor_mean_c: float, lo: float = 22.5, hi: float = 25.5) -> float:
    """ASHRAE 55 adaptive comfort temperature, clamped to an indoor band."""
    return min(hi, max(lo, 0.31 * outdoor_mean_c + 17.8))


def estimate_indoor_dewpoint(outdoor_dp_c: float, cooling: bool = True) -> float:
    """Rough indoor dew point when the station has no indoor sensor.

    Outdoor moisture leaks in; a running air conditioner removes some of it.
    Below 12 C dew point the house is about as dry as outside. Above it, assume
    the AC pulls back a bit more than half of the excess. A station with an
    indoor sensor (Ambient tempinf/humidityin, Davis temp_in/hum_in) replaces
    this guess with a measurement.
    """
    if not cooling or outdoor_dp_c <= 12.0:
        return outdoor_dp_c
    return 12.0 + 0.45 * (outdoor_dp_c - 12.0)


@dataclass
class Comfort:
    """Settings a homeowner would actually touch."""
    min_setpoint_c: float = 21.5   # never cool below this (71 F)
    max_setpoint_c: float = 27.5   # never let it climb above this (81.5 F)
    heat_setpoint_c: float = 20.5  # winter setpoint (69 F)
    offset_c: float = 0.0          # "I run warm / cold" personal dial
    dry_above_dp_c: float = 15.5   # indoor dew point that feels sticky (60 F)
    naive_setpoint_c: float = 22.2 # the 72 F "just blast it" baseline


@dataclass
class Advice:
    setpoint_c: float
    mode: str               # cool | dry | heat | fan_only | off
    comfort_target_c: float
    indoor_dp_c: float
    outdoor_heat_index_c: float
    outdoor_dp_c: float
    reason: str

    def as_dict(self) -> dict:
        d = asdict(self)
        d["setpoint_f"] = round(c_to_f(self.setpoint_c), 1)
        return {k: (round(v, 2) if isinstance(v, float) else v) for k, v in d.items()}


def advise(outdoor_c: float, outdoor_rh: float, outdoor_mean_c: float | None = None,
           indoor_dp_c: float | None = None, cfg: Comfort | None = None) -> Advice:
    """One recommendation for one moment."""
    cfg = cfg or Comfort()
    mean = outdoor_c if outdoor_mean_c is None else outdoor_mean_c
    dp_out = dewpoint_c(outdoor_c, outdoor_rh)
    hi_out = heat_index_c(outdoor_c, outdoor_rh)
    target = adaptive_target_c(mean) + cfg.offset_c

    if outdoor_c < 16.0:
        return Advice(cfg.heat_setpoint_c + cfg.offset_c, "heat", target,
                      dp_out if indoor_dp_c is None else indoor_dp_c, hi_out, dp_out,
                      "Cold outside: heat to the winter setpoint.")

    dp_in = estimate_indoor_dewpoint(dp_out) if indoor_dp_c is None else indoor_dp_c
    # Keep apparent temperature equal to what the target would feel like at the
    # reference humidity: AT(sp, dp_in) = AT(target, REF_DP_C). Closed form, since
    # vapour pressure depends only on dew point.
    raw = target + 0.33 * (vapour_pressure_hpa(REF_DP_C) - vapour_pressure_hpa(dp_in))
    sp = min(cfg.max_setpoint_c, max(cfg.min_setpoint_c, raw))

    if outdoor_c <= sp - 1.0:
        mode = "fan_only" if dp_out < cfg.dry_above_dp_c else "dry"
        why = ("Outside is cooler than the setpoint: no compressor needed."
               if mode == "fan_only" else
               "Outside is cool but muggy: dry the air instead of cooling it.")
    elif dp_in >= cfg.dry_above_dp_c:
        mode = "dry"
        why = (f"Indoor air is sticky (dew point {c_to_f(dp_in):.0f} F). Dry it at "
               f"{c_to_f(sp):.0f} F instead of over-cooling.")
    else:
        mode = "cool"
        why = (f"Indoor dew point is {c_to_f(dp_in):.0f} F, so {c_to_f(sp):.0f} F feels like "
               f"{c_to_f(target):.0f} F in normal air. No need to blast it colder.")
    return Advice(sp, mode, target, dp_in, hi_out, dp_out, why)


def c_to_f(c: float) -> float:
    return c * 9.0 / 5.0 + 32.0


def f_to_c(f: float) -> float:
    return (f - 32.0) * 5.0 / 9.0
