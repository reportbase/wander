"""XMT's data (plans/xmt-plan.md): Gaia DR3 G < 13, Gaia's Hipparcos-2 best neighbours, and Hipparcos-2, all within 15 deg
of Alcyone (ra 56.871, dec 24.105). Written to XMT_CACHE (default /tmp/xmt-cache) as CSV, outside the repository.
Gaia: ESA/Gaia/DPAC, CC BY-SA 3.0 IGO (gea.esac.esa.int). Hipparcos-2: van Leeuwen 2007, VizieR I/311/hip2 (CDS).
Run: python3 -I runs/xmt/fetch.py"""
import urllib.parse, urllib.request, os, time, hashlib
C = os.environ.get("XMT_CACHE", "/tmp/xmt-cache"); os.makedirs(C, exist_ok=True)
RA0, DE0, R = 56.871, 24.105, 15
GAIA = "https://gea.esac.esa.int/tap-server/tap/sync"
VIZ = "https://tapvizier.cds.unistra.fr/TAPVizieR/tap/sync"
def tap(url, q):
    data = urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}).encode()
    for attempt in range(5):
        try:
            req = urllib.request.Request(url, data=data, headers={"User-Agent": "curl/8"})
            return urllib.request.urlopen(req, timeout=600).read().decode()
        except Exception as e:
            print("retry", attempt + 1, e); time.sleep(10 * (attempt + 1))
    raise SystemExit("no answer from " + url)
HAVE = os.path.exists(f"{C}/gaia.csv") and os.path.exists(f"{C}/bestnb.csv")
cone = f"1=CONTAINS(POINT(ra,dec),CIRCLE({RA0},{DE0},{R}))"
parts = []
for lo in ([] if HAVE else range(9, 40, 3)):
    t = tap(GAIA, f"SELECT source_id, ra, dec FROM gaiadr3.gaia_source WHERE phot_g_mean_mag < 13 AND dec >= {lo}"
                  f" AND dec < {lo + 3} AND {cone}")
    lines = t.strip().split("\n"); assert len(lines) - 1 < 50000, "cut finer"
    print("gaia strip", lo, len(lines) - 1); parts.append(lines[1:] if parts else lines)
if not HAVE: open(f"{C}/gaia.csv", "w").write("\n".join(sum(parts, [])) + "\n")
if not HAVE:
  t = tap(GAIA, "SELECT b.source_id, b.original_ext_source_id, b.angular_distance FROM gaiadr3.hipparcos2_best_neighbour b"
              f" JOIN gaiadr3.gaia_source g ON g.source_id = b.source_id WHERE 1=CONTAINS(POINT(g.ra,g.dec),CIRCLE({RA0},{DE0},{R}))")
  open(f"{C}/bestnb.csv", "w").write(t); print("best neighbours", t.count("\n") - 1)
# CDS's TAP reset every connection on 16 Dec 2026; VizieR's ASU service at the CfA mirror answered, the same table
u = ("https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=I/311/hip2&-out.max=unlimited&-out.form=|"
     f"&-c={RA0}%20%2B{DE0}&-c.rd={R}&-out=HIP&-out=RArad&-out=DErad&-out=pmRA&-out=pmDE")
t = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "curl/8"}), timeout=600).read().decode()
open(f"{C}/hip2.tsv", "w").write(t); print("hipparcos-2 lines", t.count("\n"))
for f in ("gaia.csv", "bestnb.csv", "hip2.tsv"):
    print(f, hashlib.sha256(open(f"{C}/{f}", "rb").read()).hexdigest())
