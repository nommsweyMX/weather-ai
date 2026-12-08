"""Observed storm positions from operational TCVitals (NOAA GFS bucket on AWS).

TCVitals are the real-time "fixes" NHC/JTWC send to the models every 6 hours:
centre position, central pressure and maximum wind. They are the operational
estimate of where the storm actually was, published before the final best track.
"""
import datetime as dt
import os
import re
import urllib.request
from concurrent.futures import ThreadPoolExecutor

URL = "https://noaa-gfs-bdp-pds.s3.amazonaws.com/gfs.{t:%Y%m%d}/{t:%H}/atmos/gfs.t{t:%H}z.syndata.tcvitals.tm00"
LINE = re.compile(r"^(\S+)\s+(\d\d[A-Z])\s+(\S+)\s+(\d{8})\s+(\d{4})\s+(\d+)([NS])\s+(\d+)([EW])\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)")


def fetch(start, end, cache):
    os.makedirs(cache, exist_ok=True)
    times = []
    t = start
    while t <= end:
        times.append(t)
        t += dt.timedelta(hours=6)

    def get(t):
        fn = os.path.join(cache, t.strftime("%Y%m%d%H"))
        if not os.path.exists(fn):
            try:
                data = urllib.request.urlopen(URL.format(t=t), timeout=60).read()
            except Exception:
                data = b""
            open(fn, "wb").write(data)
        return fn

    with ThreadPoolExecutor(8) as ex:
        return list(ex.map(get, times))


def parse(files, basin="E"):
    """Return {storm_id: {"name": str, "fixes": {iso_time: (lat, lon, kt, hPa)}}}."""
    storms = {}
    for fn in files:
        for line in open(fn, errors="replace"):
            m = LINE.match(line)
            if not m:
                continue
            _, sid, name, ymd, hm, la, ns, lo, ew, _dir, _spd, pc, _penv, _rad, vmax = m.groups()
            if not sid.endswith(basin):
                continue
            lat = int(la) / 10 * (1 if ns == "N" else -1)
            lon = int(lo) / 10 * (-1 if ew == "W" else 1)
            t = dt.datetime.strptime(ymd + hm, "%Y%m%d%H%M")
            s = storms.setdefault(sid, {"names": [], "fixes": {}})
            if name not in s["names"]:
                s["names"].append(name)
            s["fixes"][t] = (lat, lon, round(int(vmax) * 1.94384), int(pc))
    for sid, s in storms.items():
        named = [n for n in s["names"] if not re.match(r"^(ONE|TWO|THREE|FOUR|FIVE|SIX|SEVEN|EIGHT|NINE|TEN|ELEVEN|TWELVE|THIRTEEN|FOURTEEN|FIFTEEN|SIXTEEN|SEVENTEEN|EIGHTEEN|NINETEEN|TWENTY|INVEST)", n)]
        s["name"] = (named or s["names"])[-1].title()
    return storms
