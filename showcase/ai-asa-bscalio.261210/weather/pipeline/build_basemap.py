"""Clip Natural Earth 1:50m land + borders to the demo region -> demo/data/basemap.json.
Source: https://github.com/nvkelso/natural-earth-vector (public domain)."""
import json, sys

LAT0, LAT1, LON0, LON1 = -2, 42, -182, -78


def keep(ring):
    return any(LAT0 <= y <= LAT1 and LON0 <= x <= LON1 for x, y in ring)


def thin(ring, step=0.08):
    out = [ring[0]]
    for p in ring[1:]:
        if abs(p[0] - out[-1][0]) + abs(p[1] - out[-1][1]) >= step:
            out.append(p)
    return [[round(x, 2), round(y, 2)] for x, y in out]


land, borders = [], []
for f in json.load(open(sys.argv[1]))["features"]:
    g = f["geometry"]
    polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    for poly in polys:
        if keep(poly[0]):
            land.append(thin(poly[0]))
for f in json.load(open(sys.argv[2]))["features"]:
    g = f["geometry"]
    lines = g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]
    for ln in lines:
        if keep(ln):
            borders.append(thin(ln))
json.dump({"land": land, "borders": borders, "source": "Natural Earth 1:50m"}, open(sys.argv[3], "w"), separators=(",", ":"))
