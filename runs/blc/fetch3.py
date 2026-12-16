"""BLC run 3's data (plans/blc-plan.md): Gaia DR3 cones about IC 2602, IC 2391, NGC 2516 and Coma Berenices (G < 18, five-parameter solutions,
radius 5 deg x plx_HR/7.361), and Hunt & Reffert 2023's members of each. Written to BLC_CACHE (default /tmp/blc-cache),
outside the repository. Gaia: ESA/Gaia/DPAC, CC BY-SA 3.0 IGO (gea.esac.esa.int). Hunt & Reffert 2023, A&A 673, A114
(VizieR J/A+A/673/A114, IDIA mirror). Run: python3 -I runs/blc/fetch3.py"""
import urllib.parse, urllib.request, os, time, hashlib, math
C = os.environ.get("BLC_CACHE", "/tmp/blc-cache"); os.makedirs(C, exist_ok=True)
GAIA = "https://gea.esac.esa.int/tap-server/tap/sync"
CL = {"ic2602": ("IC_2602", 160.97308272, -64.39323626, 5 * 6.60033095 / 7.361),
      "ic2391": ("IC_2391", 130.26015116, -53.04169916, 5 * 6.62159912 / 7.361),
      "ngc2516": ("NGC_2516", 119.52149869, -60.79290454, 5 * 2.42715498 / 7.361),
      "com": ("Melotte_111", 186.01719879, 26.42267478, 5 * 11.70934406 / 7.361)}
def get(url, data=None):
    for attempt in range(5):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, data=data, headers={"User-Agent": "curl/8"}),
                                          timeout=900).read().decode()
        except Exception as e:
            print("retry", attempt + 1, e); time.sleep(10 * (attempt + 1))
    raise SystemExit("no answer")
def tap(q):
    return get(GAIA, urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}).encode())
for key, (name, ra, de, r) in CL.items():
    f = f"{C}/{key}-gaia.csv"
    if not os.path.exists(f):
        parts, lo, step = [], de - r, 0.5
        while lo < de + r:
            hi = min(lo + step, de + r + 1e-9)
            t = tap("SELECT source_id, ra, dec, parallax, parallax_error, pmra, pmdec, phot_g_mean_mag FROM gaiadr3.gaia_source"
                    f" WHERE phot_g_mean_mag < 18 AND pmra IS NOT NULL AND dec >= {lo:.6f} AND dec < {hi:.6f}"
                    f" AND 1=CONTAINS(POINT(ra,dec),CIRCLE({ra},{de},{r:.6f}))")
            lines = t.strip().split("\n"); n = len(lines) - 1
            if n >= 50000 and step > 0.05: step /= 2; continue      # cut finer
            print(key, f"{lo:.3f}", n); parts.append(lines[1:] if parts else lines); lo = hi
        open(f, "w").write("\n".join(sum(parts, [])) + "\n")
    m = f"{C}/{key}-hr.tsv"
    if not os.path.exists(m):
        open(m, "w").write(get("https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=J/A%2BA/673/A114/members&-out.max=unlimited"
                               f"&Name={name}&-out=GaiaDR3&-out=Prob&-out=Plx"))
    for g in (f, m): print(os.path.basename(g), hashlib.sha256(open(g, "rb").read()).hexdigest())
