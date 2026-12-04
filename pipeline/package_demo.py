"""Turn pipeline output (season.json, fields_*.json) into the .js files the demo loads.

Plain <script> files instead of fetch() so demo/index.html also works straight from disk
(file://) on a laptop with no web server.

    python3 pipeline/package_demo.py <pipeline-out-dir> demo/data
"""
import glob
import json
import os
import sys

MAX_FIELD_INITS = 5  # keep the wind-field file small: first N forecast cycles of each hero storm
FEATURED = {"20E": "2026-10-09T00:00Z"}  # opening scene: Simon, 2.5 days before closest approach


def main(src, dst):
    os.makedirs(dst, exist_ok=True)
    season = json.load(open(os.path.join(src, "season.json")))
    season["featured"] = FEATURED
    with open(os.path.join(dst, "season.js"), "w") as f:
        f.write("window.WX=window.WX||{};WX.season=" + json.dumps(season, separators=(",", ":")) + ";\n")
    for fn in glob.glob(os.path.join(src, "fields_*.json")):
        sid = os.path.basename(fn)[7:-5]
        d = json.load(open(fn))
        keys = sorted(d["inits"])
        if sid in FEATURED and FEATURED[sid] in keys:
            i = keys.index(FEATURED[sid])
            keys = keys[max(0, i - 1): max(0, i - 1) + MAX_FIELD_INITS]
        else:
            keys = keys[:MAX_FIELD_INITS]
        d["inits"] = {k: d["inits"][k] for k in keys}
        with open(os.path.join(dst, f"fields_{sid}.js"), "w") as f:
            f.write(f"window.WX=window.WX||{{}};WX.fields_{sid}=" + json.dumps(d, separators=(",", ":")) + ";\n")
    bm = os.path.join(dst, "basemap.json")
    if os.path.exists(bm):
        with open(os.path.join(dst, "basemap.js"), "w") as f:
            f.write("window.WX=window.WX||{};WX.basemap=" + open(bm).read() + ";\n")
    for fn in sorted(glob.glob(os.path.join(dst, "*.js"))):
        print(f"{os.path.getsize(fn) / 1e6:6.2f} MB  {fn}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
