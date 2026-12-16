"""BLC run 1, post hoc (no prediction): alpha Persei's bearing slots about HR's mean bearing, and what the bearing count
holds there: the field against the cluster. Run from the repository's root:  python3 runs/blc/blc_posthoc.py"""
import os, runpy, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); C = os.environ.get("BLC_CACHE", "/tmp/blc-cache")
with contextlib.redirect_stdout(io.StringIO()): ns = runpy.run_path(os.path.join(HERE, "blc.py"))
out = ["BLC run 1, post hoc: the bearing counts"]
for key in ("praesepe", "aper"):
    g = np.genfromtxt(f"{C}/{key}-gaia.csv", delimiter=",", names=True, dtype=None, encoding=None)
    hr = {int(p[0]) for p in (l.split("\t") for l in open(f"{C}/{key}-hr.tsv")) if len(p) >= 3 and p[0].strip().isdigit()}
    sid = g["source_id"].astype(np.int64); X, Y = g["pmra"].astype(float), g["pmdec"].astype(float)
    ishr = np.array([s in hr for s in sid]); B = ns["bearing_slot"](X, Y); cnt = np.bincount(B, minlength=256)
    hrc = np.bincount(B[ishr], minlength=256); mode = int(np.argmax(cnt)); top = int(np.argmax(hrc))
    out.append(f"{key}: {len(g)} stars; the bearing mode slot {mode} ({cnt[mode]}); HR members' own most-filled slot {top}"
               f" holds {hrc[top]} members among {cnt[top]} stars; slots {top - 3}..{top + 3} all stars"
               f" {cnt[top - 3:top + 4].tolist()}, HR members {hrc[top - 3:top + 4].tolist()}; the field's median slot count"
               f" {int(np.median(cnt))}, largest {sorted(cnt.tolist())[::-1][:3]}")
    mu = np.hypot(X, Y); fast = mu > 20
    c2 = np.bincount(B[fast], minlength=256); m2 = int(np.argmax(c2))
    out.append(f"   stars moving faster than 20 mas/yr: {int(fast.sum())}; their bearing mode slot {m2} ({c2[m2]}), HR members there {int(hrc[m2])}")
print("\n".join(out)); open(os.path.join(HERE, "run1-posthoc.txt"), "w").write("\n".join(out) + "\n")
