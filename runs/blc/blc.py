"""BLC run 1 (plans/blc-plan.md, predictions committed before this script and before the data): PLM's route, frozen
(runs/plm/plm3.py and plm4.py: bearing mode +-2 slots, speed mode from the candidates' median, pivot moved to the speed,
slots 57-70, pivot moved to the parallax, slots 59-68), run on Praesepe and alpha Persei and checked against Hunt &
Reffert 2023. Run from the repository's root:  python3 runs/blc/blc.py"""
import os, math, time, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); C = os.environ.get("BLC_CACHE", "/tmp/blc-cache")
T0 = time.time(); out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
SHA = {"praesepe-gaia.csv": "02e648aecd9f72f8d75775913a4a95e8174922eef57db01f459386996b821bae",
       "praesepe-hr.tsv": "2d03b1e7f2737cfc96ff98a0fe96366db7af73ddeb0a2c451426b5b23519b6db",
       "aper-gaia.csv": "bdf81f10f22ff1c6071dbec52393cadc4414c63fb40ec7eacd5043e9df849aef",
       "aper-hr.tsv": "074d5d60ce5b32e243f9c71cf4db1e4334890cc7d697f54305ab0bed805f21b5"}
for f, h in SHA.items(): assert hashlib.sha256(open(f"{C}/{f}", "rb").read()).hexdigest() == h, f
INF = float("inf"); ROOTS = 0
def address(s, nb):                       # PBY's parallax recurrence, as in plm3.py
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

def route(X, Y, plx):
    """The frozen route. Returns the selection and the steps' counts."""
    B = bearing_slot(X, Y); cnt = np.bincount(B, minlength=4 * K); mode = int(np.argmax(cnt))
    cand = np.isin(B, [(mode + d) % (4 * K) for d in range(-2, 3)])
    q = X * X + Y * Y; qm = np.median(q[cand])
    RS = np.full(len(X), -1, dtype=np.int64); RS[cand] = address((q / qm)[cand], 7)
    rc = np.bincount(RS[cand], minlength=128); rmode = int(np.argmax(rc))
    q2 = np.median(q[cand & (RS == rmode)])
    RS2 = np.full(len(X), -1, dtype=np.int64); RS2[cand] = address((q / q2)[cand], 7)
    sel3 = cand & (RS2 >= 57) & (RS2 <= 70)
    pt = np.median(plx[sel3]); pos = sel3 & (plx > 0)
    PS = np.full(len(X), -1, dtype=np.int64); PS[pos] = address((plx / pt)[pos], 7)
    sel = pos & (PS >= 59) & (PS <= 68)
    return dict(B=B, cnt=cnt, mode=mode, cand=cand, qm=qm, rc=rc, rmode=rmode, q2=q2, RS2=RS2, sel3=sel3, pt=pt, PS=PS, sel=sel)

REF = {"praesepe": ("Praesepe (NGC 2632)", "KBP", (-35.94345088, -12.90300685), 5.40414334),
       "aper": ("alpha Persei (Melotte 20)", "KBA", (22.91817838, -25.46256265), 5.74094086)}
kills = []
for key, (name, tag, (pa, pd), phr) in REF.items():
    g = np.genfromtxt(f"{C}/{key}-gaia.csv", delimiter=",", names=True, dtype=None, encoding=None)
    hr = {}
    for ln in open(f"{C}/{key}-hr.tsv"):
        p = ln.split("\t")
        if len(p) >= 3 and p[0].strip().isdigit(): hr[int(p[0])] = float(p[1])
    sid = g["source_id"].astype(np.int64); X, Y = g["pmra"].astype(float), g["pmdec"].astype(float)
    plx, eplx = g["parallax"].astype(float), g["parallax_error"].astype(float)
    ishr = np.array([s in hr for s in sid]); prob = np.array([hr.get(s, 0.0) for s in sid]); hr5 = ishr & (prob > 0.5)
    say(f"\n==== {name}\ndata: Gaia DR3 cone {len(g)} stars; Hunt & Reffert members {len(hr)}, {int(ishr.sum())} among the stars"
        f" fetched ({int(hr5.sum())} with probability > 0.5)")
    R = route(X, Y, plx); sel = R["sel"]
    hb = int(bearing_slot(np.array([pa]), np.array([pd]))[0]); m = R["mode"]
    say(f"B1 bearing mode slot {m} ({m * 90 / K:.2f} to {(m + 1) * 90 / K:.2f} deg), {R['cnt'][m]} stars; HR's mean bearing"
        f" {math.degrees(math.atan2(pd, pa)) % 360:.2f} deg is in slot {hb}")
    say(f"   reported: around the mode {[int(R['cnt'][(m + d) % (4 * K)]) for d in range(-3, 4)]}; candidates {int(R['cand'].sum())}"
        f" (HR members among them {int((R['cand'] & ishr).sum())})")
    rm = R["rmode"]; rc = R["rc"]
    say(f"   reported: speed mode r slot {rm} with {rc[rm]} candidates; slots {rm - 3}..{min(127, rm + 2)}:"
        f" {[int(rc[j]) for j in range(rm - 3, min(128, rm + 3))]}; the median q {R['qm']:.1f}; HR's speed's r"
        f" {(pa * pa + pd * pd) / R['qm']:.1f} in slot {int(address(np.array([(pa * pa + pd * pd) / R['qm']]), 7)[0])}")
    say(f"   reported: the pivot moved to the speed: {math.sqrt(R['q2']):.2f} mas/yr (HR {math.hypot(pa, pd):.2f}); kept"
        f" {int(R['sel3'].sum())} (HR members {int((R['sel3'] & ishr).sum())})")
    say(f"   reported: the pivot moved to the parallax: {R['pt']:.3f} mas (HR {phr:.3f}); kept {int(sel.sum())}")
    rec = int((sel & hr5).sum()) / max(int(hr5.sum()), 1); pur = int((sel & ishr).sum()) / max(int(sel.sum()), 1)
    say(f"B2 recovery of HR members with probability > 0.5: {int((sel & hr5).sum())} of {int(hr5.sum())} ({100 * rec:.2f}%)")
    say(f"B3 purity against HR, any probability: {int((sel & ishr).sum())} of {int(sel.sum())} ({100 * pur:.2f}%)")
    good = sel & (plx / eplx > 10) & (plx > 0); mu = np.hypot(X, Y)
    vt = np.median(4.74 * mu[good] / plx[good]) if good.any() else float("nan"); vref = 4.74 * math.hypot(pa, pd) / phr
    say(f"B4 median 4.74|mu|/plx of {int(good.sum())} selected with parallax/error > 10: {vt:.2f} km/s (HR's {vref:.2f})")
    say(f"   reported: recovery of all HR members fetched {int((sel & ishr).sum())} of {int(ishr.sum())}"
        f" ({100 * (sel & ishr).sum() / max(ishr.sum(), 1):.2f}%)")
    st = sel & ~ishr
    if st.any():
        say(f"   reported: selected non-members {int(st.sum())}: parallax median {np.median(plx[st]):.2f} mas, within 1 mas of"
            f" {phr:.2f}: {int((np.abs(plx[st] - phr) < 1).sum())}; G median {np.median(g['phot_g_mean_mag'][st]):.2f}")
    miss = hr5 & ~sel
    say(f"   reported: HR p > 0.5 members missed {int(miss.sum())}: outside the bearing slots {int((miss & ~R['cand']).sum())},"
        f" dropped at the speed {int((miss & R['cand'] & ~R['sel3']).sum())}, at the parallax {int((miss & R['sel3']).sum())}")
    ks = [abs(((m - hb + 128) % 256) - 128) > 1, rec < 0.90, pur < 0.90, not (abs(vt - vref) <= 1)]
    for i, k in enumerate(ks): kills.append((f"{tag}{i + 1}", k))
say("")
for k, v in kills: say(f"{k}: {'KILLED' if v else 'not killed'}")
say(f"roots {ROOTS}, 0 transcendental calls in the addresses; [{time.time() - T0:.0f} s]")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
