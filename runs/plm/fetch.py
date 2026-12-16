"""PLM's data (plans/plm-plan.md): Gaia DR3 within 5 deg of Alcyone, G < 18, five-parameter solutions, and Babusiaux et
al. 2018's cluster members (table A1a). Written to PLM_CACHE (default /tmp/plm-cache), outside the repository.
Gaia: ESA/Gaia/DPAC, CC BY-SA 3.0 IGO (gea.esac.esa.int). Babusiaux et al. 2018, A&A 616, A10 (VizieR, CfA mirror).
Run: python3 -I runs/plm/fetch.py"""
import urllib.parse, urllib.request, os, time, hashlib
C = os.environ.get("PLM_CACHE", "/tmp/plm-cache"); os.makedirs(C, exist_ok=True)
RA0, DE0, R = 56.871, 24.105, 5
GAIA = "https://gea.esac.esa.int/tap-server/tap/sync"
def tap(q):
    data = urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}).encode()
    for attempt in range(5):
        try:
            return urllib.request.urlopen(urllib.request.Request(GAIA, data=data, headers={"User-Agent": "curl/8"}),
                                          timeout=600).read().decode()
        except Exception as e:
            print("retry", attempt + 1, e); time.sleep(10 * (attempt + 1))
    raise SystemExit("no answer")
if not os.path.exists(f"{C}/gaia.csv"):
    parts = []
    for lo in [19 + k for k in range(11)]:
        t = tap("SELECT source_id, ra, dec, parallax, parallax_error, pmra, pmdec, phot_g_mean_mag FROM gaiadr3.gaia_source"
                f" WHERE phot_g_mean_mag < 18 AND pmra IS NOT NULL AND dec >= {lo} AND dec < {lo + 1}"
                f" AND 1=CONTAINS(POINT(ra,dec),CIRCLE({RA0},{DE0},{R}))")
        lines = t.strip().split("\n"); assert len(lines) - 1 < 50000, "cut finer"
        print("gaia strip", lo, len(lines) - 1); parts.append(lines[1:] if parts else lines)
    open(f"{C}/gaia.csv", "w").write("\n".join(sum(parts, [])) + "\n")
u = ("https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/A%2BA/616/A10/tablea1a&-out.max=unlimited"
     "&Cluster=Pleiades&-out=Source&-out=Cluster&-out=RAdeg&-out=DEdeg&-out=Gmag&-out=plx")
t = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "curl/8"}), timeout=600).read().decode()
open(f"{C}/members.tsv", "w").write(t)
for f in ("gaia.csv", "members.tsv"):
    print(f, hashlib.sha256(open(f"{C}/{f}", "rb").read()).hexdigest())
