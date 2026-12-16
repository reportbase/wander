"""PLM run 4's second list (plans/plm-plan.md, "Run 4's prediction"): Hunt & Reffert 2023's members of the Pleiades
(Melotte 22), Gaia DR3 source_ids and membership probabilities, a list made from DR3 by another method (HDBSCAN on
five parameters) than Babusiaux et al. 2018's. Written to PLM_CACHE (default /tmp/plm-cache), outside the repository.
Hunt & Reffert 2023, A&A 673, A114, table "members" (VizieR J/A+A/673/A114, read from the IDIA mirror: on 16 Dec 2026
the CDS server returned an unavailable page and the CfA mirror a VOTable error).
Run: python3 -I runs/plm/fetch4.py"""
import urllib.request, os, hashlib
C = os.environ.get("PLM_CACHE", "/tmp/plm-cache"); os.makedirs(C, exist_ok=True)
u = ("https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=J/A%2BA/673/A114/members&-out.max=unlimited"
     "&Name=Melotte_22&-out=GaiaDR3&-out=Prob&-out=Plx")
t = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "curl/8"}), timeout=600).read().decode()
open(f"{C}/hr23.tsv", "w").write(t)
print("hr23.tsv", hashlib.sha256(open(f"{C}/hr23.tsv", "rb").read()).hexdigest())
