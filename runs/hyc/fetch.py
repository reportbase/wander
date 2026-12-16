"""HYC's data (plans/hyc-plan.md): Babusiaux et al. 2018's Hyades members (table A1a) and their Gaia DR3 astrometry and
radial velocities, by source_id. Written to HYC_CACHE (default /tmp/hyc-cache), outside the repository.
Gaia: ESA/Gaia/DPAC, CC BY-SA 3.0 IGO (gea.esac.esa.int). Babusiaux et al. 2018, A&A 616, A10 (VizieR; the IDIA mirror, the CfA one and CDS not answering on 16 Dec 2026).
Run: python3 -I runs/hyc/fetch.py"""
import urllib.parse, urllib.request, os, time, hashlib
C = os.environ.get("HYC_CACHE", "/tmp/hyc-cache"); os.makedirs(C, exist_ok=True)
u = ("https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=J/A%2BA/616/A10/tablea1a&-out.max=unlimited"
     "&Cluster=Hyades&-out=Source&-out=Cluster&-out=RAdeg&-out=DEdeg&-out=Gmag&-out=plx")
t = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "curl/8"}), timeout=600).read().decode()
open(f"{C}/members.tsv", "w").write(t)
ids = [ln.split("\t")[0].strip() for ln in t.split("\n") if ln.split("\t")[0].strip().isdigit() and "Hyades" in ln]
print("members", len(ids))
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
rows = []
for k in range(0, len(ids), 200):
    t = tap("SELECT source_id, ra, dec, parallax, parallax_error, pmra, pmdec, radial_velocity, radial_velocity_error,"
            " phot_g_mean_mag FROM gaiadr3.gaia_source WHERE source_id IN (" + ",".join(ids[k:k + 200]) + ")")
    lines = t.strip().split("\n"); rows += lines[1:] if rows else lines
open(f"{C}/gaia.csv", "w").write("\n".join(rows) + "\n"); print("gaia rows", len(rows) - 1)
for f in ("members.tsv", "gaia.csv"):
    print(f, hashlib.sha256(open(f"{C}/{f}", "rb").read()).hexdigest())
