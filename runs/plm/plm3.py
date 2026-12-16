"""PLM run 3 (plans/plm-plan.md, "Run 3's prediction", committed after run 2 and before this script): run 2's route,
then the pivot moved: the thumb at the median q of run 2's speed mode, r2 = q/that read by 7 reads, members in slots 57-70.
Run from the repository's root:  python3 runs/plm/plm3.py"""
import os, math, time, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); C = os.environ.get("PLM_CACHE", "/tmp/plm-cache")
T0 = time.time(); out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
say("PLM run 3: the pivot moved to the cluster's speed (plans/plm-plan.md)")
SHA = {"gaia.csv": "e4435a1cc0b2a7e1a5f39122a4bad02d658c4517c5305e73960ea07ec5a76558",
       "members.tsv": "0f82f03e928d4d73de35440a83beef6d8d0a571c6e65883d241b41219ea3aa38"}
for f, h in SHA.items(): assert hashlib.sha256(open(f"{C}/{f}", "rb").read()).hexdigest() == h, f
g = np.genfromtxt(f"{C}/gaia.csv", delimiter=",", names=True, dtype=None, encoding=None)
mem = set()
for ln in open(f"{C}/members.tsv"):
    p = ln.split("\t")
    if len(p) > 2 and p[0].strip().isdigit() and p[1].strip() == "Pleiades": mem.add(int(p[0]))
sid = g["source_id"].astype(np.int64); X, Y = g["pmra"].astype(float), g["pmdec"].astype(float)
plx, eplx = g["parallax"].astype(float), g["parallax_error"].astype(float)
ismem = np.array([s in mem for s in sid])
say(f"data: Gaia DR3 within 5 deg, G < 18, five-parameter: {len(g)}; Babusiaux et al. 2018 Pleiades members: {len(mem)},"
    f" of which {int(ismem.sum())} are among the Gaia stars fetched (DR2 source_id equal to DR3's)")

# ---- bearings: quadrant by two signs, then 6 reads of parallax on the slope (PBY's recurrence) --------------------------
INF = float("inf"); ROOTS = 0
def address(s, nb):
    global ROOTS
    n = len(s); a = np.zeros(n); b = np.full(n, INF); ra = np.ones(n); rb = np.full(n, INF); addr = np.zeros(n, dtype=np.int64)
    with np.errstate(invalid="ignore", divide="ignore"):
        for k in range(nb):
            m = np.where(np.isinf(b), a + ra, (a * rb + b * ra) / (ra + rb)); rm = np.sqrt(1.0 + m * m); ROOTS += n
            up = s >= m; addr = (addr << 1) | up
            a = np.where(up, m, a); ra = np.where(up, rm, ra); b = np.where(up, b, m); rb = np.where(up, rb, rm)
    return addr
NB = 6; K = 1 << NB
def bearing_slot(x, y):
    ax, ay = np.abs(x), np.abs(y)
    q0 = (x > 0) & (y >= 0); q1 = (x <= 0) & (y > 0); q2 = (x < 0) & (y <= 0)
    num = np.where(q0 | q2, ay, ax); den = np.where(q0 | q2, ax, ay)        # the slope that grows with the turn
    with np.errstate(divide="ignore", invalid="ignore"): s = np.where(den > 0, num / den, INF)
    quad = np.where(q0, 0, np.where(q1, 1, np.where(q2, 2, 3)))
    return quad * K + address(s, NB)
B = bearing_slot(X, Y)
cnt = np.bincount(B, minlength=4 * K); mode = int(np.argmax(cnt))
PUB = (19.997, -45.548); pub_slot = int(bearing_slot(np.array([PUB[0]]), np.array([PUB[1]]))[0])
pub_deg = math.degrees(math.atan2(PUB[1], PUB[0])) % 360
say(f"\nbearings: {4 * K} slots of {90 / K:.4f} deg, {NB} reads a star, {ROOTS} roots, 0 transcendental calls")
say(f"P1 the mode: slot {mode} ({mode * 90 / K:.2f} to {(mode + 1) * 90 / K:.2f} deg) holds {cnt[mode]} stars; the published"
    f" mean bearing {pub_deg:.2f} deg is in slot {pub_slot}")
srt = np.sort(cnt)[::-1]
say(f"   reported: the largest counts {srt[:6].tolist()}; the median slot {int(np.median(cnt))}; around the mode"
    f" {[int(cnt[(mode + d) % (4 * K)]) for d in range(-3, 4)]}")
KPA = min((mode - pub_slot) % (4 * K), (pub_slot - mode) % (4 * K)) > 1

W = 2
cand = np.isin(B, [(mode + d) % (4 * K) for d in range(-W, W + 1)])
q = X * X + Y * Y; qm = np.median(q[cand]); r = q / qm
RS = np.full(len(X), -1, dtype=np.int64); RS[cand] = address(r[cand], 7)
rc = np.bincount(RS[cand], minlength=128); rmode = int(np.argmax(rc))
pub_r = 49.744 ** 2 / qm; pub_rs = int(address(np.array([pub_r]), 7)[0])
say(f"\ncandidates in the mode's slot and {W} either side: {int(cand.sum())} (members among them {int((cand & ismem).sum())});"
    f" median q {qm:.1f} (mas/yr)^2")
say(f"Q1 the speed's mode: r slot {rmode} holds {rc[rmode]} candidates (edges tan(j pi/256): {math.tan(rmode * math.pi / 256):.1f}"
    f" to {math.tan((rmode + 1) * math.pi / 256) if rmode < 127 else float('inf'):.1f}); the published speed's r {pub_r:.1f} is in slot {pub_rs}")
say(f"   reported: the largest r-slot counts {sorted(rc.tolist())[::-1][:5]}; slots {rmode - 2}..{min(127, rmode + 1)}:"
    f" {[int(rc[j]) for j in range(rmode - 2, min(128, rmode + 2))]}")
assert rmode == 126
inmode = cand & (RS == rmode); q2 = np.median(q[inmode]); r2 = q / q2
RS2 = np.full(len(X), -1, dtype=np.int64); RS2[cand] = address(r2[cand], 7)
say(f"\nthe pivot moved: the median q of the {int(inmode.sum())} candidates in r slot {rmode}: {q2:.1f} (mas/yr)^2,"
    f" speed {math.sqrt(q2):.2f} mas/yr (published 49.744; the root for the report only)")
c2 = np.bincount(RS2[cand], minlength=128)
say(f"   reported: r2 slots 54..73 around the corner: {[int(c2[j]) for j in range(54, 74)]}")
sel = cand & (RS2 >= 57) & (RS2 <= 70)
ns, nm, both = int(sel.sum()), int(ismem.sum()), int((sel & ismem).sum())
rec, pur = both / nm, both / max(ns, 1)
stray = sel & ~ismem; farp = int((np.abs(plx[stray] - 7.364) >= 1).sum())
say(f"R1 recovery: {both} of {nm} members selected ({100 * rec:.2f}%)")
say(f"R2 purity: {both} of {ns} selected are members ({100 * pur:.2f}%)")
say(f"R3 selected non-members 1 mas or more from the cluster's parallax: {farp} (of {int(stray.sum())} non-members)")
KPA, KPB, KPC = rec < 0.95, pur < 0.75, farp > 100
# ---- P4: the speed carries the distance ---------------------------------------------------------------------------------
good = sel & ismem & (plx / eplx > 10) & (plx > 0)
mu = np.sqrt(X * X + Y * Y)
if good.sum() < 3:
    say(f"\nR4 selected members with parallax/error > 10: {int(good.sum())}: nothing to measure; KPD counts as killed")
    KPD = True
else:
    vt = 4.74 * mu[good] / plx[good]
    lx, ly = np.log(plx[good]), np.log(mu[good]); slope = np.polyfit(lx, ly, 1)[0]
    say(f"\nR4 selected members with parallax/error > 10: {int(good.sum())}; median tangential speed 4.74|mu|/plx ="
        f" {np.median(vt):.2f} km/s (published 32.02); slope of ln|mu| on ln plx = {slope:.3f}")
    from scipy.stats import spearmanr
    say(f"   reported: Spearman correlation of |mu| with plx {spearmanr(mu[good], plx[good])[0]:.3f}; tangential speed"
        f" spread (16th to 84th percentile) {np.percentile(vt, 16):.2f} to {np.percentile(vt, 84):.2f} km/s; ln plx spread"
        f" {np.std(lx):.4f}, ln|mu| spread {np.std(ly):.4f}")
    KPD = abs(np.median(vt) - 32.02) > 1 or not (0.7 <= slope <= 1.3)
memmu = mu[ismem]
say(f"   reported: members' speeds 16th-84th {np.percentile(memmu, 16):.2f} to {np.percentile(memmu, 84):.2f} mas/yr,"
    f" their q against the candidates' median {np.percentile(memmu, 16) ** 2 / qm:.1f} to {np.percentile(memmu, 84) ** 2 / qm:.1f};"
    f" members among the candidates {int((cand & ismem).sum())} of {int(cand.sum())}")

# ---- reported: the bearings' spread against the speeds', the strays and the missed --------------------------------------
m_all = ismem
bear = np.degrees(np.arctan2(Y[m_all], X[m_all])) % 360
say(f"\nreported: among all {nm} members, bearing spread (16th-84th) {np.percentile(bear, 16):.2f} to"
    f" {np.percentile(bear, 84):.2f} deg (half-width {(np.percentile(bear, 84) - np.percentile(bear, 16)) / 2:.2f} deg);"
    f" speed spread in levels (log2 of q's 16th-84th ratio, halved) {math.log2(np.percentile(mu[m_all], 84) / np.percentile(mu[m_all], 16)):.3f}")
stray = sel & ~ismem
say(f"reported: selected non-members {int(stray.sum())}: parallax median {np.median(plx[stray]) if stray.any() else float('nan'):.2f} mas"
    f" (members' {np.median(plx[ismem]):.2f}); within 1 mas of 7.36: {int((np.abs(plx[stray] - 7.364) < 1).sum())}")
miss = ismem & ~sel
inb = cand[miss]
say(f"reported: members missed {int(miss.sum())}: outside the bearing slots {int((~inb).sum())}, inside them but outside"
    f" the speed slots {int(inb.sum())}; missed bearings {np.round(np.degrees(np.arctan2(Y[miss], X[miss])) % 360, 1).tolist()[:30]}")

say(f"\nKRA: {'KILLED' if KPA else 'not killed'}"); say(f"KRB: {'KILLED' if KPB else 'not killed'}")
say(f"KRC: {'KILLED' if KPC else 'not killed'}"); say(f"KRD: {'KILLED' if KPD else 'not killed'}")
say(f"[{time.time() - T0:.0f} s]")
open(os.path.join(HERE, "run3.txt"), "w").write("\n".join(out) + "\n")
