"""Where the weather comes from, in order of preference.

1. Your own personal weather station (PWS): Ambient Weather or Davis WeatherLink.
   It is on your roof, so it is the truth for your house.
2. If the station is missing or stale, Open-Meteo for the nearest grid point.
3. For the day ahead, the NWS NDFD grid (api.weather.gov gridpoints) inside the
   US, or Open-Meteo hourly anywhere else (NDFD does not cover Mexico).

Every fetcher returns plain dataclasses in metric units, so the comfort engine
never cares which source won. Offline mode (WXSTAT_OFFLINE=1) reads the JSON
files in ../fixtures, which have the same shape the real APIs return.

Only the standard library is used, so this runs in a UBI micro image.
"""
from __future__ import annotations

import json
import os
import time
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path

from .comfort import dewpoint_c, f_to_c, rh_from_dewpoint

FIXTURES = Path(__file__).resolve().parent.parent / "fixtures"
STALE_AFTER = timedelta(minutes=int(os.environ.get("WXSTAT_STALE_MINUTES", "15")))
USER_AGENT = os.environ.get("WXSTAT_USER_AGENT", "wxstat-demo/0.1 (weather-aware thermostat demo)")


@dataclass
class Observation:
    time: datetime
    temp_c: float
    rh: float
    source: str
    indoor_temp_c: float | None = None
    indoor_rh: float | None = None
    notes: list[str] = field(default_factory=list)

    @property
    def dewpoint_c(self) -> float:
        return dewpoint_c(self.temp_c, self.rh)

    @property
    def indoor_dewpoint_c(self) -> float | None:
        if self.indoor_temp_c is None or self.indoor_rh is None:
            return None
        return dewpoint_c(self.indoor_temp_c, self.indoor_rh)

    def age(self, now: datetime | None = None) -> timedelta:
        return (now or datetime.now(timezone.utc)) - self.time

    def as_dict(self) -> dict:
        return {"time": self.time.isoformat(), "source": self.source,
                "temp_c": round(self.temp_c, 2), "rh": round(self.rh, 1),
                "dewpoint_c": round(self.dewpoint_c, 2),
                "indoor_temp_c": self.indoor_temp_c, "indoor_rh": self.indoor_rh,
                "notes": self.notes}


@dataclass
class Forecast:
    times: list[datetime]
    temp_c: list[float]
    rh: list[float]
    source: str

    def as_dict(self) -> dict:
        return {"source": self.source, "times": [t.isoformat() for t in self.times],
                "temp_c": [round(x, 2) for x in self.temp_c], "rh": [round(x, 1) for x in self.rh]}


class SourceError(RuntimeError):
    pass


# --------------------------------------------------------------------------- http

def _offline() -> bool:
    return os.environ.get("WXSTAT_OFFLINE", "").lower() in ("1", "true", "yes")


def _fixture(name: str):
    return json.loads((FIXTURES / name).read_text())


def _get_json(url: str, headers: dict | None = None, timeout: float = 10.0):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT,
                                               "Accept": "application/json", **(headers or {})})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode())
    except Exception as e:  # network, HTTP, JSON: all mean "try the next source"
        raise SourceError(f"{urllib.parse.urlsplit(url).netloc}: {e}") from e


# ----------------------------------------------------------------- Ambient Weather

def parse_ambient(payload) -> Observation:
    """GET https://rt.ambientweather.net/v1/devices -> list of devices with lastData.

    Fields used: dateutc (ms), tempf, humidity, and the console's indoor sensor
    tempinf, humidityin when present.
    """
    devices = payload if isinstance(payload, list) else [payload]
    mac = os.environ.get("AMBIENT_MAC")
    dev = next((d for d in devices if not mac or d.get("macAddress") == mac), None)
    if not dev or "lastData" not in dev:
        raise SourceError("ambient: no device data")
    d = dev["lastData"]
    obs = Observation(
        time=datetime.fromtimestamp(d["dateutc"] / 1000, timezone.utc),
        temp_c=f_to_c(d["tempf"]), rh=float(d["humidity"]), source="ambient")
    if "tempinf" in d and "humidityin" in d:
        obs.indoor_temp_c, obs.indoor_rh = round(f_to_c(d["tempinf"]), 2), float(d["humidityin"])
    return obs


def fetch_ambient() -> Observation:
    if _offline():
        return parse_ambient(_fixture("ambient.json"))
    api, app = os.environ.get("AMBIENT_API_KEY"), os.environ.get("AMBIENT_APP_KEY")
    if not (api and app):
        raise SourceError("ambient: AMBIENT_API_KEY / AMBIENT_APP_KEY not set")
    q = urllib.parse.urlencode({"apiKey": api, "applicationKey": app})
    return parse_ambient(_get_json(f"https://rt.ambientweather.net/v1/devices?{q}"))


# ------------------------------------------------------------- Davis WeatherLink

def parse_weatherlink(payload) -> Observation:
    """GET https://api.weatherlink.com/v2/current/{station_id} (WeatherLink v2).

    The response is a list of sensors, each with data records. Outdoor ISS
    records carry temp and hum (deg F, %) and ts (epoch s); the WeatherLink Live
    or console base station carries temp_in and hum_in. Field names differ a
    little by sensor type, so check yours with the first real call.
    """
    out = ind = None
    for s in payload.get("sensors", []):
        for rec in s.get("data", []):
            if out is None and rec.get("temp") is not None and rec.get("hum") is not None:
                out = rec
            if ind is None and rec.get("temp_in") is not None and rec.get("hum_in") is not None:
                ind = rec
    if out is None:
        raise SourceError("weatherlink: no outdoor temp/hum record")
    obs = Observation(time=datetime.fromtimestamp(out["ts"], timezone.utc),
                      temp_c=f_to_c(out["temp"]), rh=float(out["hum"]), source="davis")
    if ind:
        obs.indoor_temp_c, obs.indoor_rh = round(f_to_c(ind["temp_in"]), 2), float(ind["hum_in"])
    return obs


def fetch_weatherlink() -> Observation:
    if _offline():
        return parse_weatherlink(_fixture("weatherlink.json"))
    key, secret = os.environ.get("WEATHERLINK_API_KEY"), os.environ.get("WEATHERLINK_API_SECRET")
    station = os.environ.get("WEATHERLINK_STATION_ID")
    if not (key and secret and station):
        raise SourceError("davis: WEATHERLINK_API_KEY / _API_SECRET / _STATION_ID not set")
    url = f"https://api.weatherlink.com/v2/current/{station}?api-key={urllib.parse.quote(key)}"
    return parse_weatherlink(_get_json(url, headers={"X-Api-Secret": secret}))


# --------------------------------------------------------------------- Open-Meteo

def _om_url(lat: float, lon: float) -> str:
    q = urllib.parse.urlencode({
        "latitude": lat, "longitude": lon, "timezone": "UTC", "forecast_days": 2,
        "current": "temperature_2m,relative_humidity_2m",
        "hourly": "temperature_2m,relative_humidity_2m"})
    return f"https://api.open-meteo.com/v1/forecast?{q}"


def _om_payload(lat: float, lon: float):
    return _fixture("openmeteo.json") if _offline() else _get_json(_om_url(lat, lon))


def _om_time(s: str) -> datetime:
    return datetime.fromisoformat(s).replace(tzinfo=timezone.utc)


def parse_openmeteo_current(p) -> Observation:
    c = p["current"]
    return Observation(time=_om_time(c["time"]), temp_c=float(c["temperature_2m"]),
                       rh=float(c["relative_humidity_2m"]), source="open-meteo",
                       notes=[f"grid point {p.get('latitude')},{p.get('longitude')}"])


def parse_openmeteo_hourly(p) -> Forecast:
    h = p["hourly"]
    return Forecast([_om_time(t) for t in h["time"]], [float(x) for x in h["temperature_2m"]],
                    [float(x) for x in h["relative_humidity_2m"]], "open-meteo")


def fetch_openmeteo(lat: float, lon: float) -> Observation:
    return parse_openmeteo_current(_om_payload(lat, lon))


# --------------------------------------------------------------- NWS NDFD grid

def _iso_duration_hours(d: str) -> int:
    """PT1H, PT6H, P1D, P1DT6H -> hours."""
    days = hours = 0
    d = d.upper().lstrip("P")
    date, _, tpart = d.partition("T")
    if date.endswith("D"):
        days = int(date[:-1])
    if tpart.endswith("H"):
        hours = int(tpart[:-1])
    return max(1, days * 24 + hours)


def _expand(layer: dict) -> dict[datetime, float]:
    """NDFD grid layers are run-length encoded: validTime = start/duration."""
    out: dict[datetime, float] = {}
    for v in layer.get("values", []):
        if v.get("value") is None:
            continue
        start, _, dur = v["validTime"].partition("/")
        t0 = datetime.fromisoformat(start).astimezone(timezone.utc)
        for h in range(_iso_duration_hours(dur)):
            out[t0 + timedelta(hours=h)] = float(v["value"])
    return out


def parse_nws_griddata(p) -> Forecast:
    props = p["properties"]
    temp = _expand(props["temperature"])
    rh = _expand(props.get("relativeHumidity", {}))
    dp = _expand(props.get("dewpoint", {}))
    times = sorted(temp)
    rhs = []
    for t in times:
        if t in rh:
            rhs.append(rh[t])
        elif t in dp:
            rhs.append(rh_from_dewpoint(temp[t], dp[t]))
        else:
            rhs.append(50.0)
    return Forecast(times, [temp[t] for t in times], rhs, "nws-ndfd")


def fetch_nws_forecast(lat: float, lon: float) -> Forecast:
    if _offline():
        return parse_nws_griddata(_fixture("nws_griddata.json"))
    pts = _get_json(f"https://api.weather.gov/points/{lat:.4f},{lon:.4f}")
    url = pts["properties"]["forecastGridData"]
    return parse_nws_griddata(_get_json(url))


# ------------------------------------------------------------------ the chain

def current_conditions(lat: float, lon: float, order: list[str] | None = None,
                       now: datetime | None = None) -> tuple[Observation, list[str]]:
    """Walk the chain and return the first fresh observation, plus a trail of
    what was tried. A stale station reading is kept only as a last resort."""
    order = order or os.environ.get("WXSTAT_STATIONS", "ambient,davis").split(",")
    fetchers = {"ambient": fetch_ambient, "davis": fetch_weatherlink}
    trail: list[str] = []
    stale: Observation | None = None
    for name in [o.strip() for o in order if o.strip()]:
        if name not in fetchers:
            continue
        try:
            obs = fetchers[name]()
        except SourceError as e:
            trail.append(f"{name}: unavailable ({e})")
            continue
        age = obs.age(now)
        if age > STALE_AFTER and not _offline():
            trail.append(f"{name}: stale ({int(age.total_seconds() // 60)} min old)")
            stale = stale or obs
            continue
        trail.append(f"{name}: ok")
        return obs, trail
    try:
        obs = fetch_openmeteo(lat, lon)
        trail.append("open-meteo: ok (fallback)")
        return obs, trail
    except SourceError as e:
        trail.append(f"open-meteo: unavailable ({e})")
    if stale:
        stale.notes.append("using stale station data: every other source failed")
        return stale, trail
    raise SourceError("no weather source available: " + "; ".join(trail))


def day_ahead(lat: float, lon: float) -> tuple[Forecast, list[str]]:
    """NWS NDFD in the US, else Open-Meteo hourly."""
    trail = []
    try:
        fc = fetch_nws_forecast(lat, lon)
        trail.append("nws-ndfd: ok")
        return fc, trail
    except (SourceError, KeyError) as e:
        trail.append(f"nws-ndfd: unavailable ({e}); outside the US NDFD has no grid")
    fc = parse_openmeteo_hourly(_om_payload(lat, lon))
    trail.append("open-meteo hourly: ok (fallback)")
    return fc, trail


def wait_politely(seconds: float = 1.1):
    """Ambient allows 1 request/s per API key."""
    time.sleep(seconds)
