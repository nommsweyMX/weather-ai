"""A small, transparent vortex tracker.

Same rules for every model, so the comparison is fair:
  1. Start at the observed centre at forecast hour 0.
  2. Each step, guess where the storm went (persistence of the last motion),
     then search 350 km around that guess for the lowest smoothed sea-level pressure.
  3. Keep it only if it is a real tropical cyclone: at least 1 hPa deeper than
     the ring 300 km out, with a closed counter-clockwise circulation (mean
     tangential 10 m wind >= 3 m/s, 50-200 km out), and no jump > 350 km in 6 h.
  4. Intensity = strongest 10 m wind within 150 km, deepest pressure within 100 km.
Operational trackers (GFDL/NCEP) use more fields (vorticity, 700/850 hPa height),
but MSLP alone is enough to compare track skill out to 5 days.
"""
import math

import numpy as np

R = 6371.0


def dist_km(la1, lo1, la2, lo2):
    p1, p2 = math.radians(la1), math.radians(la2)
    dp, dl = p2 - p1, math.radians(lo2 - lo1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R * math.asin(min(1, math.sqrt(a)))


def _dist_grid(lats, lons, la, lo):
    LA, LO = np.meshgrid(np.radians(lats), np.radians(lons), indexing="ij")
    p, l = math.radians(la), math.radians(lo)
    a = np.sin((LA - p) / 2) ** 2 + np.cos(p) * np.cos(LA) * np.sin((LO - l) / 2) ** 2
    return 2 * R * np.arcsin(np.minimum(1, np.sqrt(a)))


def _smooth(a):
    p = np.pad(a, 1, mode="edge")
    return sum(p[1 + dy: p.shape[0] - 1 + dy, 1 + dx: p.shape[1] - 1 + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1)) / 9.0


def find_centre(f, la, lo, radius=350.0, min_vt=3.0):
    lats, lons = f["lats"], f["lons"]
    d = _dist_grid(lats, lons, la, lo)
    sm = f.get("_sm")
    if sm is None:
        sm = f["_sm"] = _smooth(f["msl"])
    masked = np.where(d <= radius, sm, np.inf)
    if not np.isfinite(masked).any():
        return None
    iy, ix = np.unravel_index(np.argmin(masked), masked.shape)
    cla, clo = float(lats[iy]), float(lons[ix])
    dc = _dist_grid(lats, lons, cla, clo)
    ring = sm[(dc > 250) & (dc < 350)]
    if ring.size == 0 or ring.mean() - sm[iy, ix] < 1.0:
        return None
    # cyclonic (counter-clockwise in the northern hemisphere) tangential wind
    LA, LO = np.meshgrid(lats, lons, indexing="ij")
    dy = (LA - cla) * 111.0
    dx = (LO - clo) * 111.0 * math.cos(math.radians(cla))
    r = np.hypot(dx, dy) + 1e-6
    vt = (-dy * f["u10"] + dx * f["v10"]) / r
    ring2 = (dc >= 50) & (dc <= 200)
    if not ring2.any() or vt[ring2].mean() < min_vt:
        return None
    w = np.hypot(f["u10"], f["v10"])
    vmax = float(w[dc <= 150].max()) * 1.94384
    pmin = float(f["msl"][dc <= 100].min())
    return cla, clo, round(vmax), round(pmin, 1)


def track(fields, la0, lo0, steps):
    """fields: {fh: field dict}. Returns [[fh, lat, lon, kt, hPa], ...] until the vortex is lost."""
    out = []
    guess = (la0, lo0)
    for n, fh in enumerate(steps):
        f = fields.get(fh)
        if f is None:
            break
        c = find_centre(f, *guess, radius=250 if n == 0 else 300)
        if c is None:
            break
        if out and dist_km(out[-1][1], out[-1][2], c[0], c[1]) > 350 * (fh - out[-1][0]) / 6:
            break
        out.append([fh, round(c[0], 2), round(c[1], 2), c[2], c[3]])
        if len(out) >= 2:
            (_, a1, o1, *_), (_, a2, o2, *_) = out[-2], out[-1]
            guess = (a2 + 0.75 * (a2 - a1), o2 + 0.75 * (o2 - o1))
        else:
            guess = (c[0], c[1])
    return out
