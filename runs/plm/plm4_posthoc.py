"""PLM run 4, post hoc (no prediction): where on the sky the selected stars outside Babusiaux's list lie, against the
listed members. Runs plm4.py's selection by executing it, then measures distance from the cluster's centre.
Run from the repository's root:  python3 runs/plm/plm4_posthoc.py"""
import os, math, runpy, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
with contextlib.redirect_stdout(io.StringIO()): ns = runpy.run_path(os.path.join(HERE, "plm4.py"))
ra, de, sel, isB, unl, ishr = ns["ra"], ns["de"], ns["sel"], ns["isB"], ns["unl"], ns["ishr"]
RA0, DE0 = 56.75, 24.12   # the cluster's centre (Babusiaux et al. 2018 Table 2, rounded)
def sep(a, d):
    a0, d0, a, d = map(np.radians, (RA0, DE0, a, d))
    return np.degrees(np.arccos(np.clip(np.sin(d0) * np.sin(d) + np.cos(d0) * np.cos(d) * np.cos(a - a0), -1, 1)))
r = sep(ra, de); out = ["PLM run 4, post hoc: distance from the cluster's centre (deg)"]
for name, m in (("selected listed members", sel & isB), ("selected unlisted", unl), ("unlisted held by Hunt & Reffert", unl & ishr)):
    out.append(f"{name}: {int(m.sum())}; median {np.median(r[m]):.2f}, 16th-84th {np.percentile(r[m], 16):.2f} to"
               f" {np.percentile(r[m], 84):.2f}; beyond 3 deg {int((m & (r > 3)).sum())}")
L = sel & isB; U = unl
for lo, hi in ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5.5)):
    b = (r >= lo) & (r < hi)
    out.append(f"  ring {lo}-{hi} deg: listed {int((L & b).sum())}, unlisted {int((U & b).sum())}")
print("\n".join(out)); open(os.path.join(HERE, "run4-posthoc.txt"), "w").write("\n".join(out) + "\n")
