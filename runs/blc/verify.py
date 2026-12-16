"""Check cached Gaia cones against the archive's own counts, strip by strip (0.5 deg in dec, cut finer on a timeout):
on 16 Dec 2026 some transfers through the session's proxy were cut short at multiples of 8,192 lines with no error, so
every cone used by PLM and BLC is checked here. Run: python3 -I runs/blc/verify.py"""
import urllib.parse, urllib.request, os, time
import numpy as np, pandas
CB = os.environ.get("BLC_CACHE", "/tmp/blc-cache"); CP = os.environ.get("PLM_CACHE", "/tmp/plm-cache")
GAIA = "https://gea.esac.esa.int/tap-server/tap/sync"
CONES = [("pleiades (PLM)", f"{CP}/gaia.csv", 56.871, 24.105, 5.0),
         ("praesepe", f"{CB}/praesepe-gaia.csv", 130.08810396, 19.66587324, 5 * 5.40414334 / 7.361),
         ("aper", f"{CB}/aper-gaia.csv", 51.3319384, 49.11865853, 5 * 5.74094086 / 7.361),
         ("ngc2516", f"{CB}/ngc2516-gaia.csv", 119.52149869, -60.79290454, 5 * 2.42715498 / 7.361)]
def count(q):
    data = urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}).encode()
    for attempt in range(2):
        try:
            t = urllib.request.urlopen(urllib.request.Request(GAIA, data=data, headers={"User-Agent": "curl/8"}), timeout=900).read().decode()
            return int(t.strip().split("\n")[1])
        except Exception as e:
            print("  retry", e); time.sleep(10)
    return None
for name, f, ra, de, r in CONES:
    dec = pandas.read_csv(f, usecols=["dec"])["dec"].to_numpy(); tot = srv = 0; bad = []
    lo, step = de - r, 0.5
    if name.startswith("pleiades"): lo, step = 19.0, 1.0          # PLM fetched whole-degree strips from 19
    while lo < de + r:
        hi = min(lo + step, de + r + 1e-9)
        n = count(f"SELECT COUNT(*) FROM gaiadr3.gaia_source WHERE phot_g_mean_mag < 18 AND pmra IS NOT NULL AND dec >= {lo:.6f}"
                  f" AND dec < {hi:.6f} AND 1=CONTAINS(POINT(ra,dec),CIRCLE({ra},{de},{r:.6f}))")
        if n is None: step /= 2; continue
        have = int(((dec >= lo) & (dec < hi)).sum()); tot += have; srv += n
        if have != n: bad.append((round(lo, 3), have, n))
        lo = hi
    print(f"{name}: file {len(dec)}, in strips {tot}, archive {srv}; strips that differ {bad}", flush=True)
