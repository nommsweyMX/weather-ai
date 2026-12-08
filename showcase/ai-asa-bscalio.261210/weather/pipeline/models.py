"""Where each model's public forecast lives, and how to pull just MSLP + 10 m wind.

All four are free, open data. We read only the bytes we need (HTTP range
requests driven by each file's index), so one forecast step costs ~2 MB instead
of ~500 MB.

  GFS     NOAA, physics (dynamical NWP)            AWS  noaa-gfs-bdp-pds
  AIGFS   NOAA, AI (GraphCast architecture, GFS initial conditions)   AWS noaa-nws-graphcastgfs-pds
  IFS     ECMWF, physics (dynamical NWP, "the European")   GCS ecmwf-open-data
  AIFS    ECMWF, AI (graph transformer, IFS initial conditions)       GCS ecmwf-open-data
"""
import io
import json
import time
import urllib.request

import numpy as np

# Region kept from each global field: eastern + central North Pacific
LAT0, LAT1, LON0, LON1 = 0.0, 40.0, -180.0, -85.0

MODELS = {
    "GFS": dict(kind="noaa", family="physics", org="NOAA",
                url="https://noaa-gfs-bdp-pds.s3.amazonaws.com/gfs.{t:%Y%m%d}/{t:%H}/atmos/gfs.t{t:%H}z.pgrb2.0p25.f{fh:03d}",
                want={"PRMSL:mean sea level": "msl", "UGRD:10 m above ground": "u10", "VGRD:10 m above ground": "v10"}),
    "AIGFS": dict(kind="noaa", family="ai", org="NOAA",
                  url="https://noaa-nws-graphcastgfs-pds.s3.amazonaws.com/aigfs.{t:%Y%m%d}/{t:%H}/model/atmos/grib2/aigfs.t{t:%H}z.sfc.f{fh:03d}.grib2",
                  want={"PRMSL:mean sea level": "msl", "UGRD:10 m above ground": "u10", "VGRD:10 m above ground": "v10"}),
    "IFS": dict(kind="ecmwf", family="physics", org="ECMWF",
                url="https://storage.googleapis.com/ecmwf-open-data/{t:%Y%m%d}/{t:%H}z/ifs/0p25/oper/{t:%Y%m%d%H}0000-{fh}h-oper-fc.grib2",
                want={"msl": "msl", "10u": "u10", "10v": "v10"}),
    "AIFS": dict(kind="ecmwf", family="ai", org="ECMWF",
                 url="https://storage.googleapis.com/ecmwf-open-data/{t:%Y%m%d}/{t:%H}z/aifs-single/0p25/oper/{t:%Y%m%d%H}0000-{fh}h-oper-fc.grib2",
                 want={"msl": "msl", "10u": "u10", "10v": "v10"}),
}


def _get(url, rng=None, tries=6):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"Range": f"bytes={rng[0]}-{rng[1]}"} if rng else {})
            return urllib.request.urlopen(req, timeout=25).read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                raise FileNotFoundError(url)
            time.sleep(min(2 ** i, 8))
        except Exception:
            time.sleep(min(2 ** i, 8))
    raise IOError(url)


def _ranges(model, url):
    m = MODELS[model]
    out = {}
    if m["kind"] == "noaa":
        lines = _get(url + ".idx").decode().strip().splitlines()
        offs = [int(l.split(":")[1]) for l in lines]
        for i, l in enumerate(lines):
            key = ":".join(l.split(":")[3:5])
            if key in m["want"] and m["want"][key] not in out:
                end = offs[i + 1] - 1 if i + 1 < len(offs) else ""
                out[m["want"][key]] = (offs[i], end)
    else:
        idx = url[: -len(".grib2")] + ".index"
        for l in _get(idx).decode().strip().splitlines():
            r = json.loads(l)
            if r.get("param") in m["want"]:
                out[m["want"][r["param"]]] = (r["_offset"], r["_offset"] + r["_length"] - 1)
    return out


_grid_cache = {}


def fetch_step(model, init, fh):
    """Return dict msl (hPa), u10, v10 (m/s) on the regional 0.25° grid, plus lats/lons."""
    import pygrib

    url = MODELS[model]["url"].format(t=init, fh=fh)
    out = {}
    for var, rng in _ranges(model, url).items():
        raw = _get(url, rng)
        g = pygrib.fromstring(raw)
        vals = g.values
        key = (model, vals.shape)
        if key not in _grid_cache:
            lats, lons = g.latlons()
            lat1d, lon1d = lats[:, 0], ((lons[0] + 180) % 360) - 180
            iy = np.where((lat1d >= LAT0) & (lat1d <= LAT1))[0]
            ix = np.where((lon1d >= LON0) & (lon1d <= LON1))[0]
            ix = ix[np.argsort(lon1d[ix])]
            iy = iy[np.argsort(lat1d[iy])]
            _grid_cache[key] = (iy, ix, lat1d[iy], lon1d[ix])
        iy, ix, la, lo = _grid_cache[key]
        sub = vals[np.ix_(iy, ix)].astype(np.float32)
        if var == "msl":
            sub /= 100.0
        out[var] = sub
        out["lats"], out["lons"] = la, lo
    if not {"msl", "u10", "v10"} <= out.keys():
        raise FileNotFoundError(f"{model} {init} f{fh}: missing fields")
    return out
