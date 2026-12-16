"""BLC run 2 (plans/blc-plan.md, "Run 2's prediction", committed before this script): run 1's route with one read
changed, the first: the bearing's mode replaced by the mode of a word of two parts, (bearing slot, speed slot about the
whole cone's median q). Run on the Pleiades, Praesepe and alpha Persei, checked against Hunt & Reffert 2023.
Run from the repository's root:  python3 runs/blc/blc2.py"""
import os, math, time, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CB = os.environ.get("BLC_CACHE", "/tmp/blc-cache"); CP = os.environ.get("PLM_CACHE", "/tmp/plm-cache")
T0 = time.time(); out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
SHA = {f"{CB}/praesepe-gaia.csv": "02e648aecd9f72f8d75775913a4a95e8174922eef57db01f459386996b821bae",
       f"{CB}/praesepe-hr.tsv": "2d03b1e7f2737cfc96ff98a0fe96366db7af73ddeb0a2c451426b5b23519b6db",
       f"{CB}/aper-gaia.csv": "bdf81f10f22ff1c6071dbec52393cadc4414c63fb40ec7eacd5043e9df849aef",
       f"{CB}/aper-hr.tsv": "074d5d60ce5b32e243f9c71cf4db1e4334890cc7d697f54305ab0bed805f21b5",
       f"{CP}/gaia.csv": "e4435a1cc0b2a7e1a5f39122a4bad02d658c4517c5305e73960ea07ec5a76558",
       f"{CP}/hr23.tsv": "6a0700bcc151d04fd939659a20a2e7bab84259289c2e808285e830a0db18a93f"}
for f, h in SHA.items(): assert hashlib.sha256(open(f, "rb").read()).hexdigest() == h, f
INF = float("inf"); ROOTS = 0
def address(s, nb):                       # PBY's parallax recurrence, as in plm3.py and blc.py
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

def route2(X, Y, plx):
    B = bearing_slot(X, Y); q = X * X + Y * Y; q0 = np.median(q)
    S0 = address(q / q0, 7); word = B * 128 + S0
    wc = np.bincount(word, minlength=256 * 128); w = int(np.argmax(wc)); mode = w // 128
    cand = np.isin(B, [(mode + d) % (4 * K) for d in range(-2, 3)])          # from here, run 1's route unchanged
    qm = np.median(q[cand])
    RS = np.full(len(X), -1, dtype=np.int64); RS[cand] = address((q / qm)[cand], 7)
    rc = np.bincount(RS[cand], minlength=128); rmode = int(np.argmax(rc))
    q2 = np.median(q[cand & (RS == rmode)])
    RS2 = np.full(len(X), -1, dtype=np.int64); RS2[cand] = address((q / q2)[cand], 7)
    sel3 = cand & (RS2 >= 57) & (RS2 <= 70)
    pt = np.median(plx[sel3]); pos = sel3 & (plx > 0)
    PS = np.full(len(X), -1, dtype=np.int64); PS[pos] = address((plx / pt)[pos], 7)
    sel = pos & (PS >= 59) & (PS <= 68)
    return dict(B=B, q0=q0, wc=wc, w=w, mode=mode, cand=cand, rmode=rmode, rc=rc, q2=q2, sel3=sel3, pt=pt, sel=sel)

CL = [("Pleiades (Melotte 22)", "KCL", f"{CP}/gaia.csv", f"{CP}/hr23.tsv", (19.95516294, -45.45667271), 7.37826421),
      ("Praesepe (NGC 2632)", "KCP", f"{CB}/praesepe-gaia.csv", f"{CB}/praesepe-hr.tsv", (-35.94345088, -12.90300685), 5.40414334),
      ("alpha Persei (Melotte 20)", "KCA", f"{CB}/aper-gaia.csv", f"{CB}/aper-hr.tsv", (22.91817838, -25.46256265), 5.74094086)]
say("BLC run 2: the first read a word of two parts, (bearing, speed); the rest as run 1 (plans/blc-plan.md)")
kills = []
for name, tag, gf, hf, (pa, pd), phr in CL:
    g = np.genfromtxt(gf, delimiter=",", names=True, dtype=None, encoding=None)
    hr = {}
    for ln in open(hf):
        p = ln.split("\t")
        if len(p) >= 3 and p[0].strip().isdigit(): hr[int(p[0])] = float(p[1])
    sid = g["source_id"].astype(np.int64); X, Y = g["pmra"].astype(float), g["pmdec"].astype(float)
    plx, eplx = g["parallax"].astype(float), g["parallax_error"].astype(float)
    ishr = np.array([s in hr for s in sid]); prob = np.array([hr.get(s, 0.0) for s in sid]); hr5 = ishr & (prob > 0.5)
    say(f"\n==== {name}\ndata: {len(g)} stars; HR members fetched {int(ishr.sum())} ({int(hr5.sum())} with probability > 0.5)")
    R = route2(X, Y, plx); sel = R["sel"]; wc = R["wc"]; w = R["w"]
    hb = int(bearing_slot(np.array([pa]), np.array([pd]))[0])
    top = np.argsort(wc)[::-1][:5]
    say(f"C1 the word's mode: cell (bearing slot {R['mode']}, speed slot {w % 128}) with {wc[w]} stars; HR's mean bearing"
        f" {math.degrees(math.atan2(pd, pa)) % 360:.2f} deg is in slot {hb}; HR's speed's r0 {(pa * pa + pd * pd) / R['q0']:.1f}"
        f" in speed slot {int(address(np.array([(pa * pa + pd * pd) / R['q0']]), 7)[0])}")
    say(f"   reported: the five fullest cells {[(int(c // 128), int(c % 128), int(wc[c])) for c in top]}; the cone's median q"
        f" {R['q0']:.1f}; HR members in the winning cell {int((ishr & (R['B'] * 128 + address((X * X + Y * Y) / R['q0'], 7) == w)).sum())}")
    say(f"   reported: candidates {int(R['cand'].sum())} (HR {int((R['cand'] & ishr).sum())}); speed mode r slot {R['rmode']}"
        f" ({R['rc'][R['rmode']]}); the pivot at the speed {math.sqrt(R['q2']):.2f} mas/yr (HR {math.hypot(pa, pd):.2f}), kept"
        f" {int(R['sel3'].sum())}; at the parallax {R['pt']:.3f} mas (HR {phr:.3f}), kept {int(sel.sum())}")
    rec = int((sel & hr5).sum()) / max(int(hr5.sum()), 1); pur = int((sel & ishr).sum()) / max(int(sel.sum()), 1)
    say(f"C2 recovery of HR members with probability > 0.5: {int((sel & hr5).sum())} of {int(hr5.sum())} ({100 * rec:.2f}%)")
    say(f"C3 purity against HR, any probability: {int((sel & ishr).sum())} of {int(sel.sum())} ({100 * pur:.2f}%)")
    good = sel & (plx / eplx > 10) & (plx > 0); mu = np.hypot(X, Y)
    vt = np.median(4.74 * mu[good] / plx[good]) if good.any() else float("nan"); vref = 4.74 * math.hypot(pa, pd) / phr
    say(f"C4 median 4.74|mu|/plx of {int(good.sum())} selected with parallax/error > 10: {vt:.2f} km/s (reference {vref:.2f})")
    miss = hr5 & ~sel; st = sel & ~ishr
    say(f"   reported: HR p > 0.5 missed {int(miss.sum())}: outside the bearing slots {int((miss & ~R['cand']).sum())}, at the"
        f" speed {int((miss & R['cand'] & ~R['sel3']).sum())}, at the parallax {int((miss & R['sel3']).sum())}; all HR members"
        f" fetched found {int((sel & ishr).sum())} of {int(ishr.sum())}; selected non-members {int(st.sum())}"
        + (f", parallax median {np.median(plx[st]):.2f}, within 1 mas of {phr:.2f}: {int((np.abs(plx[st] - phr) < 1).sum())}" if st.any() else ""))
    ks = [abs(((R['mode'] - hb + 128) % 256) - 128) > 1, rec < 0.90, pur < 0.90, not (abs(vt - vref) <= 1)]
    for i, k in enumerate(ks): kills.append((f"{tag}{i + 1}", k))
say("")
for k, v in kills: say(f"{k}: {'KILLED' if v else 'not killed'}")
say(f"roots {ROOTS}, 0 transcendental calls in the addresses; [{time.time() - T0:.0f} s]")
open(os.path.join(HERE, "run2.txt"), "w").write("\n".join(out) + "\n")
