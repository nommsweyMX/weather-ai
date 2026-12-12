"""wxstat as an MCP server, so an agent can reason about comfort and act safely.

Tool design follows the Red Hat OpenShift AI MCP catalog trust badges: the
first four tools are read only; the one tool that changes anything
(``set_thermostat``) defaults to a dry run and goes through the same
Guardrail as the cron job. Deploy it with the MCP lifecycle operator
(deploy/openshift/mcpserver.yaml) and register it behind the MCP Gateway
(deploy/openshift/mcp-gateway.yaml), which adds identity and per-tool access.

Works with the MCP Python SDK 2.x (MCPServer) and 1.x (FastMCP).
"""
from __future__ import annotations

import os

from . import engine
from .comfort import advise

try:  # mcp >= 2
    from mcp.server.mcpserver import MCPServer as _Server
except ImportError:  # mcp 1.x
    from mcp.server.fastmcp import FastMCP as _Server  # type: ignore

try:
    from mcp.types import ToolAnnotations
    RO = ToolAnnotations(readOnlyHint=True, openWorldHint=True)
    WRITE = ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=True)
except Exception:  # very old SDKs
    RO = WRITE = None

INSTRUCTIONS = """Weather-aware thermostat. Indoor comfort depends on humidity as much as
temperature. Use get_conditions first, explain_comfort to reason about a reading,
plan_day for the schedule. Only call set_thermostat after a person agrees; it is a
dry run unless the server was started with WXSTAT_ALLOW_WRITE=1, and it refuses
anything outside the homeowner's limits."""

mcp = _Server("wxstat", instructions=INSTRUCTIONS)


@mcp.tool(annotations=RO)
def get_conditions() -> dict:
    """Current outdoor conditions from the best available source (personal weather
    station, else Open-Meteo), the trail of sources tried, and the recommended
    setpoint and HVAC mode right now."""
    return engine.conditions()


@mcp.tool(annotations=RO)
def explain_comfort(temp_c: float, rh: float, outdoor_mean_c: float | None = None) -> dict:
    """What setpoint and mode a given outdoor temperature (C) and relative
    humidity (%) call for, with the dew point, heat index and the reason."""
    return advise(temp_c, rh, outdoor_mean_c=outdoor_mean_c).as_dict()


@mcp.tool(annotations=RO)
def plan_day(hours: int = 24) -> dict:
    """Day-ahead thermostat schedule built from the NWS NDFD forecast (US) or
    Open-Meteo (elsewhere): merged blocks, per-hour detail and the cooling-load
    reduction versus a fixed 72 F."""
    p = engine.plan(hours=max(1, min(hours, 48)))
    p.pop("hours")
    return p


@mcp.tool(annotations=RO)
def get_guardrails() -> dict:
    """The limits every write must pass: setpoint band, max step, rate limit and
    whether writes are enabled on this server."""
    g = engine.GUARD
    return {"min_c": g.min_c, "max_c": g.max_c, "max_step_c": g.max_step_c,
            "max_writes_per_hour": g.max_writes_per_hour, "writes_enabled": g.allow_write}


@mcp.tool(annotations=WRITE)
def set_thermostat(setpoint_c: float, mode: str, dry_run: bool = True) -> dict:
    """Ask the thermostat to change. Modes: cool, dry, heat, fan_only, off.
    Defaults to a dry run. Refused if outside the guardrails."""
    return engine.set_setpoint(setpoint_c, mode, dry_run=dry_run)


def serve(http: bool = False):
    if http:
        os.environ.setdefault("MCP_HOST", "0.0.0.0")
        try:
            mcp.run(transport="streamable-http", host=os.environ["MCP_HOST"],
                    port=int(os.environ.get("PORT", "8080")))
        except TypeError:  # 1.x reads host/port from settings
            mcp.settings.host = os.environ["MCP_HOST"]  # type: ignore[attr-defined]
            mcp.settings.port = int(os.environ.get("PORT", "8080"))  # type: ignore[attr-defined]
            mcp.run(transport="streamable-http")
    else:
        mcp.run()
