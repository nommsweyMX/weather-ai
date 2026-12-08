"""Rebuild demo/data/season.json: every 2026 eastern Pacific hurricane, every 00/12 UTC
forecast from GFS, AIGFS, IFS, AIFS (+ HAFS-A tracks), verified against TCVitals.

    python3 pipeline/build_season.py --cache /tmp/wx-cache [--storms 20E,17E] [--workers 8]

Runs anywhere with Python 3.10+, numpy and pygrib: a laptop, a container, or an
OpenShift Job (see deploy/). The first full run downloads ~6 GB in small range
requests and takes 30-60 minutes; reruns reuse the cache.
"""
import argparse
import base64
import datetime as dt
import json
import os
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
import models  # noqa: E402
import tcvitals  # noqa: E402
from tracker import dist_km, track  # noqa: E402

SEASON = (dt.datetime(2026, 5, 15), dt.datetime(2026, 11, 30, 18))
STEPS = list(range(0, 121, 6))
HERO_BOX = {  # storms whose wind fields we keep for the animated side-by-side
    "20E": (12.0, 26.0, -114.0, -98.0),   # Simon: Puerto Vallarta / Cabo Corrientes landfall
    "17E": (12.0, 32.0, -118.0, -98.0),   # Polo: strongest of the season (892 hPa)
}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def iso(t):
    return t.strftime("%Y-%m-%dT%H:%MZ")


def pick_cases(storms, only=None):
    cases = {}
    for sid, s in storms.items():
        fx = s["fixes"]
        if max(v[2] for v in fx.values()) < 64 or (only and sid not in only):
            continue
        times = sorted(fx)
        for t in times:
            if t.hour not in (0, 12) or fx[t][2] < 34:
                continue
            if times[-1] - t < dt.timedelta(hours=24):
                continue
            cases.setdefault(t, []).append(sid)
    return dict(sorted(cases.items()))


def hafs_track(sid, t):
    url = f"https://noaa-nws-hafs-pds.s3.amazonaws.com/hfsa/{t:%Y%m%d}/{t:%H}/{sid.lower()}.{t:%Y%m%d%H}.hfsa.trak.atcfunix"
    try:
        txt = urllib.request.urlopen(url, timeout=60).read().decode()
    except Exception:
        return None
    seen, out = set(), []
    for line in txt.splitlines():
        p = [x.strip() for x in line.split(",")]
        if len(p) < 10:
            continue
        fh = int(p[5])
        if fh in seen or fh % 6 or fh > 120:
            continue
        seen.add(fh)
        lat = int(p[6][:-1]) / 10 * (1 if p[6][-1] == "N" else -1)
        lon = int(p[7][:-1]) / 10 * (-1 if p[7][-1] == "W" else 1)
        out.append([fh, lat, lon, int(p[8]), float(p[9])])
    return out or None


def wind_box(f, box):
    la0, la1, lo0, lo1 = box
    iy = (f["lats"] >= la0) & (f["lats"] <= la1)
    ix = (f["lons"] >= lo0) & (f["lons"] <= lo1)
    w = np.hypot(f["u10"], f["v10"])[np.ix_(iy, ix)] * 1.94384  # knots
    return base64.b64encode(np.clip(np.round(w), 0, 255).astype(np.uint8).tobytes()).decode(), w.shape


def run_init(t, sids, storms, cache, workers):
    fn = os.path.join(cache, "runs", f"{t:%Y%m%d%H}.json")
    if os.path.exists(fn) and not os.environ.get("RETRACK"):
        done = json.load(open(fn))
        if all(s in done for s in sids):
            return done
    jobs = [(m, fh) for m in models.MODELS for fh in STEPS]

    def get(job):
        m, fh = job
        fn = os.path.join(cache, "fields", m, f"{t:%Y%m%d%H}", f"f{fh:03d}.npz")
        if os.path.exists(fn):
            z = np.load(fn)
            if not z.files:
                return job, None
            return job, {k: z[k].astype(np.float32) if k in ("msl", "u10", "v10") else z[k] for k in z.files}
        os.makedirs(os.path.dirname(fn), exist_ok=True)
        try:
            f = models.fetch_step(m, t, fh)
        except FileNotFoundError:  # step not published: tracker stops there
            np.savez(fn)
            return job, None
        except Exception:
            return job, None
        np.savez_compressed(fn, msl=f["msl"].astype(np.float16), u10=f["u10"].astype(np.float16),
                            v10=f["v10"].astype(np.float16), lats=f["lats"], lons=f["lons"])
        return job, f

    with ThreadPoolExecutor(workers) as ex:
        res = dict(ex.map(get, jobs))
    out = {}
    for sid in sids:
        la, lo, kt, hpa = storms[sid]["fixes"][t]
        out[sid] = {"tracks": {}, "fields": {}}
        for m in models.MODELS:
            fields = {fh: res[(m, fh)] for fh in STEPS if res.get((m, fh)) is not None}
            out[sid]["tracks"][m] = track(fields, la, lo, STEPS)
            if sid in HERO_BOX and fields:
                frames, shape = [], None
                for fh in STEPS:
                    if fh in fields:
                        b, shape = wind_box(fields[fh], HERO_BOX[sid])
                        frames.append(b)
                    else:
                        frames.append(None)
                out[sid]["fields"][m] = {"shape": shape, "frames": frames}
        h = hafs_track(sid, t)
        if h:
            out[sid]["tracks"]["HAFS-A"] = h
    os.makedirs(os.path.dirname(fn), exist_ok=True)
    json.dump(out, open(fn, "w"))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default="/tmp/wx-cache")
    ap.add_argument("--storms", default="")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--out", default=os.path.join(ROOT, "demo", "data"), help="where the demo's .js data files go")
    ap.add_argument("--tmp", default=None, help="where the raw season.json / fields_*.json go (default: <cache>/out)")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    a.tmp = a.tmp or os.path.join(a.cache, "out")

    files = tcvitals.fetch(*SEASON, os.path.join(a.cache, "tcvitals"))
    storms = tcvitals.parse(files)
    only = set(a.storms.split(",")) if a.storms else None
    cases = pick_cases(storms, only)
    print(f"{len(cases)} forecast cycles, {sum(map(len, cases.values()))} storm-cases", flush=True)
    if a.list:
        for t, s in cases.items():
            print(t, s)
        return
    results = {}
    for i, (t, sids) in enumerate(cases.items()):
        results[t] = run_init(t, sids, storms, a.cache, a.workers)
        print(f"[{i + 1}/{len(cases)}] {t:%Y-%m-%d %HZ} {','.join(sids)}", flush=True)
    write(storms, cases, results, a.tmp)
    import package_demo
    package_demo.main(a.tmp, a.out)


def write(storms, cases, results, outdir):
    os.makedirs(outdir, exist_ok=True)
    allm = list(models.MODELS) + ["HAFS-A"]
    season = {"generated": iso(dt.datetime.now(dt.timezone.utc)), "steps": STEPS, "models": {}, "storms": [], "hero_box": HERO_BOX}
    for m in models.MODELS:
        season["models"][m] = {k: models.MODELS[m][k] for k in ("family", "org")}
    season["models"]["HAFS-A"] = {"family": "physics", "org": "NOAA", "note": "regional hurricane model, 2 km nest"}
    fields_out = {}
    sids = sorted({s for v in cases.values() for s in v})
    for sid in sids:
        s = storms[sid]
        fx = s["fixes"]
        st = {"id": sid, "name": s["name"],
              "peak_kt": max(v[2] for v in fx.values()), "min_hpa": min(v[3] for v in fx.values()),
              "obs": [[iso(t), *fx[t]] for t in sorted(fx)], "runs": {}}
        for t, sl in cases.items():
            if sid in sl:
                r = results[t][sid]
                st["runs"][iso(t)] = r["tracks"]
                if r["fields"]:
                    fields_out.setdefault(sid, {})[iso(t)] = r["fields"]
        season["storms"].append(st)
    season["stats"] = stats(storms, cases, results, allm)
    json.dump(season, open(os.path.join(outdir, "season.json"), "w"), separators=(",", ":"))
    for sid, f in fields_out.items():
        json.dump({"box": HERO_BOX[sid], "steps": STEPS, "inits": f},
                  open(os.path.join(outdir, f"fields_{sid}.json"), "w"), separators=(",", ":"))
    print("wrote", outdir)


def stats(storms, cases, results, allm):
    """Mean track error (km) and intensity error/bias (kt) by lead time.

    'homogeneous' uses only cases where GFS, AIGFS, IFS and AIFS all still had the storm,
    the standard way to compare models fairly (HAFS-A is reported separately).
    """
    core = list(models.MODELS)
    agg = {m: {fh: {"te": [], "ie": [], "ib": []} for fh in STEPS} for m in allm}
    homo = {m: {fh: [] for fh in STEPS} for m in core}
    per_storm = {}
    for t, sl in cases.items():
        for sid in sl:
            fx = storms[sid]["fixes"]
            tr = results[t][sid]["tracks"]
            for fh in STEPS:
                vt = t + dt.timedelta(hours=fh)
                if vt not in fx:
                    continue
                ola, olo, okt, _ = fx[vt]
                errs = {}
                for m in allm:
                    pt = next((p for p in tr.get(m) or [] if p[0] == fh), None)
                    if pt is None:
                        continue
                    e = dist_km(ola, olo, pt[1], pt[2])
                    errs[m] = e
                    agg[m][fh]["te"].append(e)
                    agg[m][fh]["ie"].append(abs(pt[3] - okt))
                    agg[m][fh]["ib"].append(pt[3] - okt)
                    if fh in (48, 72, 96, 120):
                        per_storm.setdefault(sid, {}).setdefault(m, {}).setdefault(fh, []).append(e)
                if all(m in errs for m in core):
                    for m in core:
                        homo[m][fh].append(errs[m])
    r = lambda x: round(float(np.mean(x)), 1) if x else None
    out = {"all": {}, "homogeneous": {}, "per_storm": {}}
    for m in allm:
        out["all"][m] = {fh: {"track_km": r(v["te"]), "int_abs_kt": r(v["ie"]), "int_bias_kt": r(v["ib"]), "n": len(v["te"])}
                         for fh, v in agg[m].items()}
    for m in core:
        out["homogeneous"][m] = {fh: {"track_km": r(v), "n": len(v)} for fh, v in homo[m].items()}
    for sid, d in per_storm.items():
        out["per_storm"][sid] = {m: {fh: {"track_km": r(v), "n": len(v)} for fh, v in dd.items()} for m, dd in d.items()}
    return out


if __name__ == "__main__":
    main()
