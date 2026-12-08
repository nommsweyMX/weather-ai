#!/usr/bin/env python3
"""Ask the season data a question. A small, honest tool over demo/data/season.js.

    python3 tools/ask.py --season
    python3 tools/ask.py --storm 20E --init 2026-10-09T00:00Z --lead 72 --place "Puerto Vallarta" --lat 20.65 --lon -105.23
    python3 tools/ask.py --storm 20E --init 2026-10-09T00:00Z --lead 72 --json
    python3 tools/ask.py --scorecard

Every number comes from demo/data/season.js, which pipeline/build_season.py writes from the open model
output and the NHC/JTWC TCVitals fixes. This is the "tool" a chat assistant would call: it returns the
forecast model's numbers; it does not forecast anything itself."""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEASON = os.path.join(ROOT, 'demo', 'data', 'season.js')


def load(path: str = SEASON) -> dict:
    s = open(path, encoding='utf-8').read()
    return json.loads(re.search(r'=\s*(\{.*\})\s*;?\s*$', s, re.S).group(1))


def haversine(lat1, lon1, lat2, lon2) -> float:
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = math.radians(lat2 - lat1), math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def parse_t(s: str) -> datetime:
    return datetime.strptime(s.replace('Z', ''), '%Y-%m-%dT%H:%M').replace(tzinfo=timezone.utc) if len(s) == 17 else datetime.strptime(s.replace('Z', ''), '%Y-%m-%dT%H:%M:%S').replace(tzinfo=timezone.utc)


def observed_at(storm: dict, when: datetime):
    """The fix at `when`, or a linear interpolation between the two nearest fixes."""
    obs = [(parse_t(o[0]), o[1], o[2], o[3], o[4]) for o in storm['obs']]
    for t, lat, lon, kt, hpa in obs:
        if t == when:
            return lat, lon, kt, hpa, 'fix'
    before = [o for o in obs if o[0] < when]
    after = [o for o in obs if o[0] > when]
    if not before or not after:
        return None
    (t0, la0, lo0, k0, p0), (t1, la1, lo1, k1, p1) = before[-1], after[0]
    f = (when - t0) / (t1 - t0)
    return la0 + f * (la1 - la0), lo0 + f * (lo1 - lo0), k0 + f * (k1 - k0), p0 + f * (p1 - p0), 'interpolated'


def forecast_table(d: dict, sid: str, init: str, lead: int, place=None):
    storm = next(s for s in d['storms'] if s['id'] == sid)
    key = next((k for k in storm['runs'] if k.startswith(init[:13])), None)
    if key is None:
        raise SystemExit(f'no forecast cycle {init} for {sid}; cycles: {", ".join(sorted(storm["runs"]))}')
    t0 = parse_t(key)
    valid = t0 + timedelta(hours=lead)
    ob = observed_at(storm, valid)
    rows = []
    for model, track in storm['runs'][key].items():
        pt = next((p for p in track if p[0] == lead), None)
        if pt is None:
            continue
        _, lat, lon, kt, hpa = pt
        row = {'model': model, 'family': d['models'].get(model, {}).get('family', 'physics'), 'lat': round(lat, 2), 'lon': round(lon, 2), 'kt': round(kt), 'hpa': round(hpa, 1)}
        if ob:
            row['track_error_km'] = round(haversine(lat, lon, ob[0], ob[1]))
            row['intensity_error_kt'] = round(kt - ob[2])
        if place:
            row['km_to_place'] = round(haversine(lat, lon, place[1], place[2]))
        rows.append(row)
    rows.sort(key=lambda r: r.get('track_error_km', 9e9))
    out = {'storm': sid, 'name': storm['name'], 'init': key, 'lead_h': lead, 'valid': valid.strftime('%Y-%m-%dT%H:%MZ'),
           'observed': ({'lat': round(ob[0], 2), 'lon': round(ob[1], 2), 'kt': round(ob[2]), 'hpa': round(ob[3], 1), 'how': ob[4]} if ob else None),
           'peak_kt': storm['peak_kt'], 'models': rows, 'source': 'demo/data/season.js generated ' + d['generated'],
           'note': 'model guidance, not an official forecast; warnings come from NHC and SMN'}
    if place:
        out['place'] = {'name': place[0], 'lat': place[1], 'lon': place[2]}
        if ob:
            out['observed']['km_to_place'] = round(haversine(ob[0], ob[1], place[1], place[2]))
    return out


def print_forecast(res: dict):
    print(f"{res['name']} ({res['storm']})  forecast cycle {res['init']}  +{res['lead_h']} h  valid {res['valid']}")
    ob = res.get('observed')
    if ob:
        print(f"observed at valid time: {ob['lat']:.1f}N {abs(ob['lon']):.1f}W  {ob['kt']} kt  {ob['hpa']:.0f} hPa  ({ob['how']} from TCVitals)")
    place = res.get('place')
    head = f"{'model':8s} {'kind':8s} {'position':16s} {'kt':>4s} {'err km':>7s} {'kt err':>7s}" + (f" {'km to ' + place['name']:>20s}" if place else '')
    print(head)
    for r in res['models']:
        pos = f"{r['lat']:.1f}N {abs(r['lon']):.1f}W"
        line = f"{r['model']:8s} {r['family']:8s} {pos:16s} {r['kt']:4d} {r.get('track_error_km', 0):7d} {r.get('intensity_error_kt', 0):+7d}"
        if place:
            line += f" {r['km_to_place']:20d}"
        print(line)
    if place and ob:
        print(f"observed position was {ob['km_to_place']} km from {place['name']}")
    print(f"peak observed this storm: {res['peak_kt']} kt · source: {res['source']}")
    print(res['note'])


def scorecard(d: dict):
    hom = d['stats']['homogeneous']; al = d['stats']['all']
    print('mean track error, km, same cases for all four global models')
    print(f"{'lead':>6s} " + ' '.join(f'{m:>7s}' for m in ['AIFS', 'IFS', 'AIGFS', 'GFS']) + '   cases')
    for lead in ['24', '48', '72', '96', '120']:
        vals = [hom[m].get(lead, {}).get('track_km') for m in ['AIFS', 'IFS', 'AIGFS', 'GFS']]
        n = hom['AIFS'].get(lead, {}).get('n')
        print(f"{lead + ' h':>6s} " + ' '.join(f'{v:7.0f}' if v is not None else f'{"-":>7s}' for v in vals) + f'   {n}')
    print()
    print('peak-wind bias at 48 h, kt, negative means too weak (all cases)')
    for m in ['AIFS', 'AIGFS', 'IFS', 'GFS', 'HAFS-A']:
        v = al[m]['48']
        print(f"{m:8s} {v['int_bias_kt']:+6.0f} kt   mean abs {v['int_abs_kt']:5.1f}   n={v['n']}")
    print()
    print(f"{len(d['storms'])} hurricanes · forecasts verified against NHC/JTWC TCVitals fixes · season.js generated {d['generated']}")


def season(d: dict):
    cycles = sorted({k for s in d['storms'] for k in s['runs']})
    cases = sum(len(s['runs']) for s in d['storms'])
    print(f"2026 eastern Pacific hurricane season as the demo holds it: {len(d['storms'])} hurricanes, {len(cycles)} forecast cycles, {cases} storm-cases")
    print(f"{'id':4s} {'name':10s} {'peak kt':>7s} {'min hPa':>8s} {'cycles':>6s}  first fix            last fix")
    for s in d['storms']:
        print(f"{s['id']:4s} {s['name']:10s} {s['peak_kt']:7d} {s['min_hpa']:8d} {len(s['runs']):6d}  {s['obs'][0][0]}  {s['obs'][-1][0]}")
    print('models: ' + ', '.join(f"{m} ({v['family']}, {v['org']})" for m, v in d['models'].items()))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--season', action='store_true', help='list the storms and the forecast cycles the demo holds')
    ap.add_argument('--scorecard', action='store_true', help='the season scorecard: track error by lead time, intensity bias at 48 h')
    ap.add_argument('--storm', help='storm id, for example 20E')
    ap.add_argument('--init', help='forecast cycle, for example 2026-10-09T00:00Z')
    ap.add_argument('--lead', type=int, default=72, help='lead time in hours')
    ap.add_argument('--place', help='a place to measure distance to')
    ap.add_argument('--lat', type=float)
    ap.add_argument('--lon', type=float)
    ap.add_argument('--json', action='store_true', help='machine-readable output, the shape a tool call returns')
    ap.add_argument('--data', default=SEASON)
    a = ap.parse_args()
    d = load(a.data)
    if a.season:
        season(d); return 0
    if a.scorecard:
        scorecard(d); return 0
    if a.storm and a.init:
        place = (a.place, a.lat, a.lon) if a.place and a.lat is not None and a.lon is not None else None
        res = forecast_table(d, a.storm, a.init, a.lead, place)
        if a.json:
            print(json.dumps(res, indent=1))
        else:
            print_forecast(res)
        return 0
    ap.print_help(); return 2


if __name__ == '__main__':
    sys.exit(main())
