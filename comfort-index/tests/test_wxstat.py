import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ["WXSTAT_OFFLINE"] = "1"

from wxstat import comfort, schedule, sources, thermostat  # noqa: E402
from wxstat.comfort import advise, c_to_f, f_to_c  # noqa: E402


# ---------------------------------------------------------------- physics

def test_dewpoint_roundtrip():
    for t in (10, 25, 35):
        for rh in (20, 50, 90):
            dp = comfort.dewpoint_c(t, rh)
            assert abs(comfort.rh_from_dewpoint(t, dp) - rh) < 0.01


def test_heat_index_matches_nws_table():
    # NWS heat index chart: 96 F at 65 % -> 121 F; 90 F at 70 % -> 106 F; 100 F at 40 % -> 109 F
    for t, rh, want in ((96, 65, 121), (90, 70, 106), (100, 40, 109)):
        assert abs(c_to_f(comfort.heat_index_c(f_to_c(t), rh)) - want) <= 1.0


def test_dry_heat_runs_warmer_than_humid_heat():
    dry = advise(40, 10)
    humid = advise(33, 70)
    assert dry.setpoint_c > humid.setpoint_c
    assert dry.mode == "cool" and humid.mode == "dry"


def test_hot_outside_never_means_blast():
    cfg = comfort.Comfort()
    for t in range(26, 46, 2):
        for rh in (10, 40, 70, 95):
            a = advise(t, rh, cfg=cfg)
            assert cfg.min_setpoint_c <= a.setpoint_c <= cfg.max_setpoint_c


def test_indoor_sensor_overrides_estimate():
    est = advise(34, 60)
    measured = advise(34, 60, indoor_dp_c=10.0)
    assert measured.setpoint_c > est.setpoint_c


# ---------------------------------------------------------------- parsers

def test_parsers_read_fixture_shapes():
    a = sources.fetch_ambient()
    d = sources.fetch_weatherlink()
    o = sources.fetch_openmeteo(29.76, -95.37)
    assert a.source == "ambient" and a.indoor_rh == 62
    assert d.source == "davis" and d.indoor_rh == 62
    assert abs(a.temp_c - d.temp_c) < 0.1
    assert abs(a.temp_c - o.temp_c) < 0.1


def test_ndfd_run_length_expansion():
    fc = sources.fetch_nws_forecast(29.76, -95.37)
    assert fc.source == "nws-ndfd"
    assert len(fc.times) == 48
    steps = {(b - a).total_seconds() for a, b in zip(fc.times, fc.times[1:])}
    assert steps == {3600.0}


def test_iso_duration():
    assert sources._iso_duration_hours("PT1H") == 1
    assert sources._iso_duration_hours("P1DT6H") == 30


def test_fallback_chain(monkeypatch):
    def boom():
        raise sources.SourceError("down")
    monkeypatch.setattr(sources, "fetch_ambient", boom)
    monkeypatch.setattr(sources, "fetch_weatherlink", boom)
    obs, trail = sources.current_conditions(29.76, -95.37, order=["ambient", "davis"])
    assert obs.source == "open-meteo"
    assert trail[-1].startswith("open-meteo: ok")


def test_stale_station_falls_back(monkeypatch):
    monkeypatch.delenv("WXSTAT_OFFLINE")
    old = sources.Observation(datetime(2026, 7, 15, tzinfo=timezone.utc), 30, 50, "ambient")
    monkeypatch.setattr(sources, "fetch_ambient", lambda: old)
    om = sources.Observation(datetime.now(timezone.utc), 31, 55, "open-meteo")
    monkeypatch.setattr(sources, "fetch_openmeteo", lambda lat, lon: om)
    obs, trail = sources.current_conditions(0, 0, order=["ambient"])
    assert obs.source == "open-meteo" and "stale" in trail[0]


def test_outside_us_uses_openmeteo_forecast(monkeypatch):
    def nogrid(lat, lon):
        raise sources.SourceError("404")
    monkeypatch.setattr(sources, "fetch_nws_forecast", nogrid)
    fc, trail = sources.day_ahead(20.65, -105.23)
    assert fc.source == "open-meteo" and "fallback" in trail[-1]


# ---------------------------------------------------------------- schedule

def test_schedule_precool_and_coast():
    fc = sources.fetch_nws_forecast(0, 0)
    hh = schedule.Household(utc_offset_h=-5)
    hrs = schedule.build(fc, hh=hh, start=fc.times[0])
    by_hour = {h.local_hour: h for h in hrs}
    assert "pre-cool" in by_hour[15].tags and "coast" in by_hour[17].tags
    assert by_hour[15].setpoint_c < by_hour[12].setpoint_c < by_hour[17].setpoint_c
    blk = schedule.blocks(hrs)
    assert sum(b["hours"] for b in blk) == 24
    assert schedule.savings(hrs)["reduction_pct"] > 0


# ---------------------------------------------------------------- guardrail

def test_guardrail_refuses_and_dry_runs(tmp_path):
    stat = thermostat.MockThermostat(str(tmp_path / "s.json"))
    g = thermostat.Guardrail(min_c=20, max_c=28, max_step_c=3, max_writes_per_hour=2, allow_write=False)
    assert thermostat.apply(stat, 15, "cool", g)["applied"] is False
    assert "refused" in thermostat.apply(stat, 15, "cool", g)
    assert "refused" in thermostat.apply(stat, 24, "turbo", g)
    r = thermostat.apply(stat, 24.5, "cool", g)
    assert r.get("dry_run") is True and not (tmp_path / "s.json").exists()
    g.allow_write = True
    assert thermostat.apply(stat, 24.5, "cool", g)["applied"] is True
    assert thermostat.apply(stat, 25, "cool", g)["applied"] is True
    assert "refused" in thermostat.apply(stat, 25.5, "cool", g)  # rate limit


# ---------------------------------------------------------------- MCP + CLI

def test_mcp_tools_registered():
    pytest.importorskip("mcp")
    import asyncio
    from wxstat import mcp_server
    tools = asyncio.run(mcp_server.mcp.list_tools())
    names = {t.name for t in tools}
    assert names == {"get_conditions", "explain_comfort", "plan_day", "get_guardrails", "set_thermostat"}
    def read_only(a):
        return a is not None and (getattr(a, "read_only_hint", None) or getattr(a, "readOnlyHint", None))
    ro = {t.name for t in tools if read_only(t.annotations)}
    assert "set_thermostat" not in ro and len(ro) == 4


def test_cli_offline():
    out = subprocess.run([sys.executable, "-m", "wxstat", "--offline", "--json", "plan"],
                         cwd=ROOT, capture_output=True, text=True, check=True).stdout
    assert json.loads(out)["forecast_source"] == "nws-ndfd"


def test_js_engine_matches_python():
    """The browser demo re-implements the engine; keep the two in step."""
    node = subprocess.run(["which", "node"], capture_output=True, text=True).stdout.strip()
    if not node:
        pytest.skip("node not installed")
    cases = [(40, 10), (33, 70), (28, 50), (24, 60), (18, 90)]
    js = (ROOT / "engine.js").read_text() + "\nconsole.log(JSON.stringify(" + json.dumps(cases) + \
        ".map(([t,rh])=>{const a=WX.advise(t,rh);return [a.setpoint_c,a.mode]})));"
    got = json.loads(subprocess.run([node, "-e", js], capture_output=True, text=True, check=True).stdout)
    for (t, rh), (sp, mode) in zip(cases, got):
        a = advise(t, rh)
        assert abs(a.setpoint_c - sp) < 0.01 and a.mode == mode, (t, rh)
