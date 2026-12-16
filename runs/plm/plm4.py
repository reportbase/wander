"""PLM run 4 (plans/plm-plan.md, "Run 4's prediction", committed after run 3 and before this script): run 3's selection,
then the parallax read as a second moved pivot (p = plx/median, 7 reads, slots 59-68), and the stars left outside
Babusiaux's list asked of Hunt & Reffert 2023's. Run from the repository's root:  python3 runs/plm/plm4.py"""
import os, math, time, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); C = os.environ.get("PLM_CACHE", "/tmp/plm-cache")
T0 = time.time(); out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
say("PLM run 4: the parallax as a second moved pivot, and a second list (plans/plm-plan.md)")
SHA = {"gaia.csv": "e4435a1cc0b2a7e1a5f39122a4bad02d658c4517c5305e73960ea07ec5a76558",
       "members.tsv": "0f82f03e928d4d73de35440a83beef6d8d0a571c6e65883d241b41219ea3aa38",
       "hr23.tsv": "6a0700bcc151d04fd939659a20a2e7bab84259289c2e808285e830a0db18a93f"}
for f, h in SHA.items(): assert hashlib.sha256(open(f"{C}/{f}", "rb").read()).hexdigest() == h, f
g = np.genfromtxt(f"{C}/gaia.csv", delimiter=",", names=True, dtype=None, encoding=None)
mem, memra, memde = set(), [], []
for ln in open(f"{C}/members.tsv"):
    p = ln.split("\t")
    if len(p) > 3 and p[0].strip().isdigit() and p[1].strip() == "Pleiades":
        mem.add(int(p[0])); memra.append(float(p[2])); memde.append(float(p[3]))
memsid = np.array(sorted(mem)); memra = np.array(memra); memde = np.array(memde)
msid_in_order = [int(ln.split("\t")[0]) for ln in open(f"{C}/members.tsv")
                 if len(ln.split("\t")) > 3 and ln.split("\t")[0].strip().isdigit() and ln.split("\t")[1].strip() == "Pleiades"]
hr, hrp = {}, {}
for ln in open(f"{C}/hr23.tsv"):
    p = ln.split("\t")
    if len(p) >= 3 and p[0].strip().isdigit(): hr[int(p[0])] = float(p[1]); hrp[int(p[0])] = float(p[2])
sid = g["source_id"].astype(np.int64); X, Y = g["pmra"].astype(float), g["pmdec"].astype(float)
plx, eplx = g["parallax"].astype(float), g["parallax_error"].astype(float)
ra, de, G = g["ra"].astype(float), g["dec"].astype(float), g["phot_g_mean_mag"].astype(float)
ismem = np.array([s in mem for s in sid]); ishr = np.array([s in hr for s in sid])
say(f"data: Gaia {len(g)}; Babusiaux members {len(mem)}, {int(ismem.sum())} fetched by source_id; Hunt & Reffert 2023"
    f" Melotte 22 members {len(hr)}, {int(ishr.sum())} among the Gaia stars fetched")

# ---- run 3's selection, unchanged ---------------------------------------------------------------------------------------
INF = float("inf"); ROOTS = 0
def address(s, nb):
    global ROOTS
    n = len(s); a = np.zeros(n); b = np.full(n, INF); ra_ = np.ones(n); rb = np.full(n, INF); addr = np.zeros(n, dtype=np.int64)
    with np.errstate(invalid="ignore", divide="ignore"):
        for k in range(nb):
            m = np.where(np.isinf(b), a + ra_, (a * rb + b * ra_) / (ra_ + rb)); rm = np.sqrt(1.0 + m * m); ROOTS += n
            up = s >= m; addr = (addr << 1) | up
            a = np.where(up, m, a); ra_ = np.where(up, rm, ra_); b = np.where(up, b, m); rb = np.where(up, rb, rm)
    return addr
NB = 6; K = 1 << NB
def bearing_slot(x, y):
    ax, ay = np.abs(x), np.abs(y)
    q0 = (x > 0) & (y >= 0); q1 = (x <= 0) & (y > 0); q2 = (x < 0) & (y <= 0)
    num = np.where(q0 | q2, ay, ax); den = np.where(q0 | q2, ax, ay)
    with np.errstate(divide="ignore", invalid="ignore"): s = np.where(den > 0, num / den, INF)
    quad = np.where(q0, 0, np.where(q1, 1, np.where(q2, 2, 3)))
    return quad * K + address(s, NB)
B = bearing_slot(X, Y); cnt = np.bincount(B, minlength=4 * K); mode = int(np.argmax(cnt))
cand = np.isin(B, [(mode + d) % (4 * K) for d in range(-2, 3)])
q = X * X + Y * Y; qm = np.median(q[cand])
RS = np.full(len(X), -1, dtype=np.int64); RS[cand] = address((q / qm)[cand], 7)
rmode = int(np.argmax(np.bincount(RS[cand], minlength=128))); assert rmode == 126
q2 = np.median(q[cand & (RS == rmode)])
RS2 = np.full(len(X), -1, dtype=np.int64); RS2[cand] = address((q / q2)[cand], 7)
sel3 = cand & (RS2 >= 57) & (RS2 <= 70)
say(f"run 3's selection: {int(sel3.sum())} stars, {int((sel3 & ismem).sum())} Babusiaux members (run 3: 1,312 and 1,085)")
assert int(sel3.sum()) == 1312 and int((sel3 & ismem).sum()) == 1085

# ---- the renamed: within 1 arcsec of a Babusiaux member whose DR2 source_id is not in DR3 -------------------------------
fetched = set(sid.tolist()); lost = np.array([s not in fetched for s in msid_in_order])
lra, lde = memra[lost], memde[lost]
renamed = np.zeros(len(sid), dtype=bool)
for i in np.where(sel3 & ~ismem)[0]:
    d = np.hypot((lra - ra[i]) * math.cos(math.radians(de[i])), lde - de[i]) * 3600
    if len(d) and d.min() < 1: renamed[i] = True
say(f"Babusiaux members not fetched by source_id: {int(lost.sum())}; run 3's selected non-members within 1 arcsec of one:"
    f" {int(renamed.sum())}")
isB = ismem | renamed

# ---- the parallax's pivot ---------------------------------------------------------------------------------------------
pt = np.median(plx[sel3]); pos = sel3 & (plx > 0)
PS = np.full(len(X), -1, dtype=np.int64); PS[pos] = address((plx / pt)[pos], 7)
pc = np.bincount(PS[pos], minlength=128)
say(f"\nthe parallax's thumb: median parallax of run 3's selection {pt:.3f} mas ({1000 / pt:.1f} pc); dropped for"
    f" parallax <= 0: {int((sel3 & ~(plx > 0)).sum())}")
say(f"   reported: p slots 54..73 about the corner: {[int(pc[j]) for j in range(54, 74)]}; below 54: {int(pc[:54].sum())},"
    f" above 73: {int(pc[74:].sum())}")
sel = pos & (PS >= 59) & (PS <= 68)
nB = int(ismem.sum()) + int(renamed.sum())
recB = int((sel & ismem).sum()) / int(ismem.sum())
say(f"\nS1 recovery: {int((sel & ismem).sum())} of {int(ismem.sum())} members fetched by source_id ({100 * recB:.2f}%);"
    f" with the renamed {int((sel & isB).sum())} of {nB}")
stray = sel & ~ismem; farp = int((np.abs(plx[stray] - 7.364) >= 1).sum())
say(f"S2 selected non-members 1 mas or more from 7.364: {farp} (of {int(stray.sum())} selected non-members; renamed among"
    f" them {int((stray & renamed).sum())})")
unl = sel & ~isB
inhr = unl & ishr
say(f"S3 selected stars in neither Babusiaux list: {int(unl.sum())}; in Hunt & Reffert's: {int(inhr.sum())}"
    f" ({100 * inhr.sum() / max(unl.sum(), 1):.1f}%)")
either = sel & (isB | ishr)
purE = int(either.sum()) / int(sel.sum())
say(f"S4 purity against both lists: {int(either.sum())} of {int(sel.sum())} ({100 * purE:.2f}%)")
KSA, KSB, KSC, KSD = recB < 0.93, farp > 15, inhr.sum() < 0.5 * unl.sum(), purE < 0.95

# ---- reported --------------------------------------------------------------------------------------------------------
say(f"\nreported: purity against Babusiaux alone (source_id and renamed) {int((sel & isB).sum())} of {int(sel.sum())}"
    f" ({100 * (sel & isB).sum() / sel.sum():.2f}%); by source_id alone {100 * (sel & ismem).sum() / sel.sum():.2f}%")
say(f"reported: purity against Hunt & Reffert alone {int((sel & ishr).sum())} of {int(sel.sum())}"
    f" ({100 * (sel & ishr).sum() / sel.sum():.2f}%)")
say(f"reported: G of the selected Babusiaux members, median {np.median(G[sel & isB]):.2f} (16th-84th {np.percentile(G[sel & isB], 16):.2f}"
    f" to {np.percentile(G[sel & isB], 84):.2f}); of the unlisted {np.median(G[unl]):.2f} ({np.percentile(G[unl], 16):.2f} to"
    f" {np.percentile(G[unl], 84):.2f}); unlisted with G >= 17: {int((unl & (G >= 17)).sum())}")
say(f"reported: parallax/error of the selected Babusiaux members, median {np.median((plx / eplx)[sel & isB]):.1f}; of the"
    f" unlisted {np.median((plx / eplx)[unl]):.1f}; unlisted with parallax/error < 10: {int((unl & (plx / eplx < 10)).sum())}")
if inhr.any():
    pr = np.array([hr[s] for s in sid[inhr]])
    say(f"reported: Hunt & Reffert probabilities of the unlisted they hold: median {np.median(pr):.3f}; above 0.5"
        f" {int((pr > 0.5).sum())}, above 0.9 {int((pr > 0.9).sum())}")
nohr = unl & ~ishr
say(f"reported: unlisted in neither list: {int(nohr.sum())}; their parallax median {np.median(plx[nohr]) if nohr.any() else float('nan'):.2f}"
    f" mas, G median {np.median(G[nohr]) if nohr.any() else float('nan'):.2f}")
recH = int((sel & ishr).sum()) / int(ishr.sum())
say(f"reported: recovery of Hunt & Reffert's members fetched: {int((sel & ishr).sum())} of {int(ishr.sum())} ({100 * recH:.2f}%);"
    f" of those with probability > 0.5: {int((sel & ishr & np.array([hr.get(s, 0) > 0.5 for s in sid])).sum())} of"
    f" {int((ishr & np.array([hr.get(s, 0) > 0.5 for s in sid])).sum())}")
lostp = sel3 & ismem & ~sel
say(f"reported: Babusiaux members run 3 held and run 4 dropped: {int(lostp.sum())}; their parallax/error median"
    f" {np.median((plx / eplx)[lostp]) if lostp.any() else float('nan'):.1f}, p values"
    f" {np.round(plx[lostp] / pt, 3).tolist()[:20]}")
dropped_field = sel3 & ~isB & ~sel
say(f"reported: run 3's selected non-members dropped by the parallax: {int(dropped_field.sum())}; of them in Hunt & Reffert's:"
    f" {int((dropped_field & ishr).sum())}")
mu = np.sqrt(q); good = sel & isB & (plx / eplx > 10)
vt = 4.74 * mu[good] / plx[good]
say(f"reported: median 4.74|mu|/plx of the selected listed members with parallax/error > 10: {np.median(vt):.2f} km/s ({int(good.sum())} stars)")
say(f"roots {ROOTS}, 0 transcendental calls in the addresses")
for k, v in (("KSA", KSA), ("KSB", KSB), ("KSC", KSC), ("KSD", KSD)): say(f"{k}: {'KILLED' if v else 'not killed'}")
say(f"[{time.time() - T0:.0f} s]")
open(os.path.join(HERE, "run4.txt"), "w").write("\n".join(out) + "\n")
