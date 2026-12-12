"""wxstat command line.

    python -m wxstat now            # where is the weather from, and what should the thermostat do
    python -m wxstat plan           # day-ahead schedule from the forecast
    python -m wxstat apply          # apply the current block (dry run unless WXSTAT_ALLOW_WRITE=1)
    python -m wxstat publish        # push the whole day's schedule (MQTT retained / mock)
    python -m wxstat comfort 33 70  # what would 33 C at 70 % RH call for?
    python -m wxstat mcp            # run as an MCP server (stdio); --http for streamable HTTP

Add --offline (or WXSTAT_OFFLINE=1) to use the bundled fixtures.
"""
from __future__ import annotations

import argparse
import json
import os
import sys


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="wxstat", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--offline", action="store_true", help="use bundled fixtures, no network")
    ap.add_argument("--json", action="store_true", help="raw JSON output")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("now")
    p = sub.add_parser("plan"); p.add_argument("--hours", type=int, default=24)
    a = sub.add_parser("apply"); a.add_argument("--write", action="store_true")
    pb = sub.add_parser("publish"); pb.add_argument("--write", action="store_true")
    c = sub.add_parser("comfort"); c.add_argument("temp_c", type=float); c.add_argument("rh", type=float)
    m = sub.add_parser("mcp"); m.add_argument("--http", action="store_true")
    args = ap.parse_args(argv)

    if args.offline:
        os.environ["WXSTAT_OFFLINE"] = "1"

    from . import engine
    from .comfort import advise, c_to_f

    if args.cmd == "mcp":
        from .mcp_server import serve
        serve(http=args.http)
        return 0
    if args.cmd == "now":
        out = engine.conditions()
    elif args.cmd == "plan":
        out = engine.plan(hours=args.hours)
    elif args.cmd == "apply":
        out = engine.apply_now(dry_run=False if args.write else None)
    elif args.cmd == "publish":
        out = engine.publish(dry_run=False if args.write else None)
    else:
        out = advise(args.temp_c, args.rh).as_dict()

    if args.json or args.cmd in ("apply", "publish", "comfort"):
        print(json.dumps(out, indent=2, default=str))
        return 0
    if args.cmd == "now":
        o, adv = out["observation"], out["advice"]
        print("Sources tried: " + " -> ".join(out["source_trail"]))
        print(f"Outside ({o['source']}): {c_to_f(o['temp_c']):.0f} F, {o['rh']:.0f} % RH, "
              f"dew point {c_to_f(o['dewpoint_c']):.0f} F, feels like "
              f"{c_to_f(adv['outdoor_heat_index_c']):.0f} F")
        print(f"Thermostat: {adv['mode']} at {adv['setpoint_f']:.0f} F. {adv['reason']}")
    else:
        print(f"Forecast: {out['forecast_source']}  ({' -> '.join(out['source_trail'])})")
        for b in out["blocks"]:
            tags = ",".join(b["tags"])
            print(f"  {b['local_start']:02d}:00 local  {b['hours']:2d} h  {b['mode']:8s} "
                  f"{b['setpoint_f']:>3d} F  {tags}")
        s = out["savings"]
        print(f"Cooling load vs a fixed 72 F: {s['reduction_pct']:.0f} % lower ({s['note']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
