"""CPV's field (plans/cpv-plan.md): Gaia DR3 stars within 20 deg of the Hyades (66.75, +15.87), parallax 10-40 mas,
G < 14, five-parameter astrometry. Written to HYC_CACHE (default /tmp/hyc-cache) as field.csv, outside the repository.
Gaia: ESA/Gaia/DPAC, CC BY-SA 3.0 IGO. The members are HYC's (runs/hyc/fetch.py).
Run: python3 -I runs/cpv/fetch.py"""
import urllib.parse, urllib.request, os, time, hashlib
C = os.environ.get("HYC_CACHE", "/tmp/hyc-cache"); os.makedirs(C, exist_ok=True)
q = ("SELECT source_id, ra, dec, parallax, pmra, pmdec, phot_g_mean_mag FROM gaiadr3.gaia_source"
     " WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', 66.75, 15.87, 20))"
     " AND parallax BETWEEN 10 AND 40 AND phot_g_mean_mag < 14 AND pmra IS NOT NULL")
data = urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}).encode()
for attempt in range(5):
    try:
        t = urllib.request.urlopen(urllib.request.Request("https://gea.esac.esa.int/tap-server/tap/sync", data=data,
                                   headers={"User-Agent": "curl/8"}), timeout=600).read().decode(); break
    except Exception as e:
        print("retry", attempt + 1, e); time.sleep(10 * (attempt + 1))
else: raise SystemExit("no answer")
open(f"{C}/field.csv", "w").write(t)
print("field rows", t.count("\n") - 1, "sha256", hashlib.sha256(t.encode()).hexdigest())
