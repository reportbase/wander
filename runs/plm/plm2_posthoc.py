"""PLM run 2, post hoc (written after run 2's result; reported only, no prediction): the 614 selected stars that are not
Babusiaux members by source_id. How many are Babusiaux members renamed between DR2 and DR3 (matched by position within
1" to the members whose DR2 source_id is not in DR3), and how do the rest split by parallax and speed slot?
Run from the repository's root:  python3 runs/plm/plm2_posthoc.py"""
import os, math
import numpy as np
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "plm2.py")).read()
exec(src[:src.index("# ---- P4")].replace("print(s, flush=True); ", ""))
out2 = []
def say2(*a):
    s = " ".join(str(x) for x in a); print(s); out2.append(s)
say2("PLM run 2, post hoc: the selected non-members (reported only)")
ids = set(sid.tolist()); un = []
for ln in open(f"{C}/members.tsv"):
    p = ln.split("\t")
    if len(p) > 4 and p[0].strip().isdigit() and p[1].strip() == "Pleiades" and int(p[0]) not in ids:
        un.append((float(p[2]), float(p[3])))
say2(f"Babusiaux members whose DR2 source_id is not in the DR3 set fetched: {len(un)}")
stray = np.flatnonzero(sel & ~ismem)
ra, de = g["ra"].astype(float), g["dec"].astype(float)
def v(a, d):
    a, d = np.radians(a), np.radians(d); return np.stack([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)], -1)
U = v(np.array([u[0] for u in un]), np.array([u[1] for u in un])); S = v(ra[stray], de[stray])
c2 = (2 * math.sin(math.radians(1 / 3600) / 2)) ** 2
d2 = ((S[:, None, :] - U[None, :, :]) ** 2).sum(-1)
renamed = (d2 <= c2).any(1)
say2(f"selected non-members within 1\" of one of those (renamed members, epoch differences under 1\"): {int(renamed.sum())} of {len(stray)}")
rest = stray[~renamed]
near = np.abs(plx[rest] - 7.364) < 1
say2(f"the rest {len(rest)}: parallax within 1 mas of 7.364: {int(near.sum())}; by speed slot (125, 126, 127):"
     f" {[int((RS[rest] == j).sum()) for j in (125, 126, 127)]}; of those near in parallax, in slot 126: {int((RS[rest][near] == 126).sum())}")
G = g["phot_g_mean_mag"].astype(float)
say2(f"the rest near in parallax: G median {np.median(G[rest][near]):.2f} (members' {np.median(G[ismem]):.2f}); within 3 deg"
     f" of the centre {int((np.degrees(np.arccos(np.clip(v(ra[rest][near], de[rest][near]) @ v(np.array([56.871]), np.array([24.105]))[0], -1, 1))) < 3).sum())}")
far = ~near
say2(f"the rest far in parallax {int(far.sum())}: parallax median {np.median(plx[rest][far]):.2f} mas; in slot 126 {int((RS[rest][far] == 126).sum())}")
cnt_purity = (both + int(renamed.sum())) / ns
say2(f"purity counting the renamed as members: {100 * cnt_purity:.2f}%; counting also the rest near in parallax and in"
     f" slot 126: {100 * (both + int(renamed.sum()) + int((RS[rest][near] == 126).sum())) / ns:.2f}% (post hoc, not a prediction)")
open(os.path.join(HERE, "run2-posthoc.txt"), "w").write("\n".join(out2) + "\n")
