"""Build the offline fixtures and the browser demo's scenarios.js.

The four scenario days are simulated (a diurnal temperature curve and a
slowly varying dew point), tuned to typical summer climatology for each city.
They are labelled as simulated everywhere they appear. The fixture JSON files
copy the exact shape of the real API responses so the parsers are exercised.

    python comfort-index/tools/make_fixtures.py
"""
from __future__ import annotations

import json
import math
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
from wxstat.comfort import c_to_f, rh_from_dewpoint  # noqa: E402

SCENARIOS = {
    "houston": dict(name="Houston, TX", lat=29.7604, lon=-95.3698, utc=-5, date="2026-07-15",
                    tmin=25.5, tmax=35.0, dp=23.5, dp_amp=0.8, nws=True,
                    blurb="Hot and sticky. The air conditioner's real job is moisture."),
    "phoenix": dict(name="Phoenix, AZ", lat=33.4484, lon=-112.0740, utc=-7, date="2026-06-20",
                    tmin=29.0, tmax=43.5, dp=3.0, dp_amp=1.5, nws=True,
                    blurb="Brutal heat, bone dry. A warmer setpoint still feels fine."),
    "vallarta": dict(name="Puerto Vallarta, MX", lat=20.6534, lon=-105.2253, utc=-6, date="2026-09-10",
                     tmin=25.0, tmax=32.5, dp=24.5, dp_amp=0.6, nws=False,
                     blurb="Tropical and humid. No NDFD grid in Mexico, so the forecast comes from Open-Meteo."),
    "atlanta": dict(name="Atlanta, GA", lat=33.7490, lon=-84.3880, utc=-4, date="2026-05-12",
                    tmin=15.0, tmax=27.0, dp=11.0, dp_amp=1.0, nws=True,
                    blurb="A mild spring day. Most hours need no compressor at all."),
}


def day(s: dict) -> list[dict]:
    """48 hourly values from local midnight."""
    start = datetime.fromisoformat(s["date"]).replace(tzinfo=timezone.utc) - timedelta(hours=s["utc"])
    mean, amp = (s["tmax"] + s["tmin"]) / 2, (s["tmax"] - s["tmin"]) / 2
    out = []
    for i in range(48):
        lh = i % 24
        t = mean + amp * math.cos(2 * math.pi * (lh - 15) / 24) + 0.4 * math.sin(i * 1.7)
        dp = s["dp"] + s["dp_amp"] * math.sin(2 * math.pi * (lh - 9) / 24)
        dp = min(dp, t - 0.3)
        out.append({"time": start + timedelta(hours=i), "t": round(t, 1),
                    "rh": round(rh_from_dewpoint(t, dp), 0)})
    return out


def write_fixtures(key: str = "houston"):
    s, rows = SCENARIOS[key], day(SCENARIOS[key])
    fx = HERE / "fixtures"
    fx.mkdir(exist_ok=True)
    now = rows[14]  # 2 pm local
    ms = int(now["time"].timestamp() * 1000)
    (fx / "ambient.json").write_text(json.dumps([{
        "macAddress": "00:0E:C6:20:0F:7B",
        "lastData": {"dateutc": ms, "tempf": round(c_to_f(now["t"]), 1), "humidity": now["rh"],
                     "tempinf": 75.2, "humidityin": 62, "windspeedmph": 4.5, "baromrelin": 29.92,
                     "feelsLike": None, "dewPoint": None, "date": now["time"].isoformat()},
        "info": {"name": "Backyard WS-2902", "location": s["name"]}}], indent=2))
    (fx / "weatherlink.json").write_text(json.dumps({
        "station_id": 123456, "generated_at": int(now["time"].timestamp()),
        "sensors": [
            {"lsid": 1, "sensor_type": 45, "data_structure_type": 10, "data": [{
                "ts": int(now["time"].timestamp()), "temp": round(c_to_f(now["t"]), 1),
                "hum": now["rh"], "dew_point": None, "heat_index": None, "wind_speed_avg_last_1_min": 4}]},
            {"lsid": 2, "sensor_type": 243, "data_structure_type": 12, "data": [{
                "ts": int(now["time"].timestamp()), "temp_in": 75.2, "hum_in": 62, "dew_point_in": 61.5}]}]},
        indent=2))
    (fx / "openmeteo.json").write_text(json.dumps({
        "latitude": round(s["lat"], 2), "longitude": round(s["lon"], 2), "timezone": "UTC",
        "current": {"time": now["time"].strftime("%Y-%m-%dT%H:%M"), "temperature_2m": now["t"],
                    "relative_humidity_2m": now["rh"]},
        "hourly": {"time": [r["time"].strftime("%Y-%m-%dT%H:%M") for r in rows],
                   "temperature_2m": [r["t"] for r in rows],
                   "relative_humidity_2m": [r["rh"] for r in rows]}}, indent=2))

    def rle(vals):  # NDFD style: start/duration, merging equal neighbours
        out = []
        for r, v in zip(rows, vals):
            if out and out[-1][1] == v:
                out[-1][2] += 1
            else:
                out.append([r["time"], v, 1])
        return [{"validTime": f"{t.isoformat()}/PT{n}H", "value": v} for t, v, n in out]

    (fx / "nws_griddata.json").write_text(json.dumps({
        "type": "Feature", "properties": {
            "gridId": "HGX", "gridX": 63, "gridY": 95,
            "temperature": {"uom": "wmoUnit:degC", "values": rle([round(r["t"]) for r in rows])},
            "relativeHumidity": {"uom": "wmoUnit:percent", "values": rle([r["rh"] for r in rows])}}},
        indent=2))


def write_scenarios_js():
    data = {}
    for k, s in SCENARIOS.items():
        rows = day(s)[:24]
        data[k] = {**{x: s[x] for x in ("name", "lat", "lon", "utc", "date", "nws", "blurb")},
                   "t": [r["t"] for r in rows], "rh": [r["rh"] for r in rows]}
    (HERE / "scenarios.js").write_text(
        "// Simulated summer days for the browser demo. Built by tools/make_fixtures.py.\n"
        "window.WX_SCENARIOS = " + json.dumps(data, indent=1) + ";\n")


if __name__ == "__main__":
    write_fixtures()
    write_scenarios_js()
    print("fixtures and scenarios.js written")
