"""FDD run 1: the cycle on readings that are not Cauchy (plans/fdd-plan.md).

LIGO strain (FWD's two segments), whitened and IQR-scaled, read as a direction (d = 0) and as ratios of totals of
d squares (d = 1 to 4, F(d, d) for normal noise). Each arm's digits by OBP's tie-named cycle (float64, depth 12);
its lean D_m, its lean after n passes D_6(n) and what a pass forgets H_1, plug-in with Miller-Madow, against the
model's numbers from runs/fdd/model.py's formulas. KiDS reported.
"""
import os, sys, math, hashlib, time
import numpy as np
import mpmath as mp
from gwpy.timeseries import TimeSeries

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.environ.get("BIT_CACHE", "/tmp/bit-cache"); os.makedirs(CACHE, exist_ok=True)
OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)
T0 = time.time()
LN2 = math.log(2.0)
SHA = {1245000000: ("9cd4d190c332edb337b0af605204b63cc12c35ea84a1cbc3926491cfb44e09a4",
                    "9bf16e378db8c3b1c9ab4e432885fb1b02cdc13672d28e5e322d323765034dcb"),
       1258000000: ("1de4aa92ace306652da8c9d2143f37fd0a8142df9a37e5722705858b09ebbe45",
                    "80c78cc647010480fea23b078f68b8b9cad945f477f783dfa481200c6fe435dc")}
DUR = 512; DEPTH = 12

# ---------------- the model (the plan's table, recomputed from the same formulas) ----------------
mp.mp.dps = 30
def edges_mp(m):
    e = [mp.mpf(1)]
    for _ in range(m - 1):
        e = [x / (1 + mp.sqrt(1 + x * x)) for x in e] + [mp.mpf(1)] + [x + mp.sqrt(1 + x * x) for x in e]
    return e
EM = edges_mp(12)
def model(d):
    F = lambda s: mp.betainc(mp.mpf(d) / 2, mp.mpf(d) / 2, 0, s / (1 + s), regularized=True)
    v = [mp.mpf(0)] + [F(x) for x in EM] + [mp.mpf(1)]; p = [v[i + 1] - v[i] for i in range(len(v) - 1)]
    lev = {12: p}; q = p
    for m in range(11, 0, -1):
        q = [q[2 * i] + q[2 * i + 1] for i in range(len(q) // 2)]; lev[m] = q
    def D(p):
        m = int(round(math.log2(len(p)))); return float(mp.fsum(x * mp.log(x * 2 ** m, 2) for x in p if x > 0))
    Dm = {m: D(lev[m]) for m in range(1, 9)}
    push = {}
    for n in range(5):
        P = lev[n + 6]; push[n] = D([mp.fsum(P[j * 64 + w] for j in range(2 ** n)) for w in range(64)])
    W = [mp.fsum(lev[7][j * 64 + w] for j in range(2)) for w in range(64)]
    H1 = 1 - D(lev[7]) + D(W)
    return Dm, push, H1
MODEL = {0: ({m: 0.0 for m in range(1, 9)}, {n: 0.0 for n in range(5)}, 1.0)}
for d in (1, 2, 3, 4):
    MODEL[d] = model(d)
say("FDD run 1: the cycle on readings that are not Cauchy")
say("Model (F(d, d)): D_2, D_4, D_6, D_8 | D_6(n), n = 1..4 | H_1")
for d in (1, 2, 3, 4):
    Dm, pu, H1 = MODEL[d]
    say(f"  d = {d}: {Dm[2]:.5g}, {Dm[4]:.5g}, {Dm[6]:.5g}, {Dm[8]:.5g} | "
        + ", ".join(f"{pu[n]:.4g}" for n in range(1, 5)) + f" | {H1:.5f}")

# ---------------- the cycle's digits and the estimates ----------------
def digits(s, depth=DEPTH):
    s = np.asarray(s, dtype=np.float64).copy(); out = np.zeros((depth, len(s)), dtype=np.uint8)
    for k in range(depth):
        b = s >= 1.0; out[k] = b
        lo = ~b; x = s[lo]; s[lo] = 2.0 * x / ((1.0 - x) * (1.0 + x))
        x = s[b]; s[b] = 0.5 * (x - 1.0 / x)
    return out
def word(dg, start, m):
    w = np.zeros(dg.shape[1], dtype=np.int64)
    for k in range(start, start + m): w = (w << 1) | dg[k]
    return w
def Hmm(idx, K, N):
    c = np.bincount(idx, minlength=K); nz = c[c > 0]; p = nz / N
    return float(-(p * np.log2(p)).sum()) + (len(nz) - 1) / (2 * N * LN2)
def estimates(s):
    s = s[np.isfinite(s)]; N = len(s); dg = digits(s)
    Dm = {m: m - Hmm(word(dg, 0, m), 2 ** m, N) for m in range(1, 9)}
    push = {n: 6 - Hmm(word(dg, n, 6), 64, N) for n in range(5)}
    H1 = Hmm(word(dg, 0, 7), 128, N) - Hmm(word(dg, 1, 6), 64, N)
    q = np.percentile(s, [25, 50, 75])
    return N, Dm, push, H1, q

# ---------------- LIGO ----------------
def fetch(det, gps):
    path = os.path.join(CACHE, f"{det}-{gps}-{DUR}.hdf5")
    if os.path.exists(path): return TimeSeries.read(path)
    ts = TimeSeries.fetch_open_data(det, gps, gps + DUR, verbose=False); ts.write(path, overwrite=True); return ts
def white(ts):
    w = ts.whiten(fftlength=4, overlap=2).value; sr = int(ts.sample_rate.value)
    return np.asarray(w[sr * 2: -sr * 2], dtype=np.float64)
def iqr(x):
    a, b = np.percentile(x, [25, 75]); return b - a

VER = {}
def check(name, ok):
    VER[name] = VER.get(name, True) and bool(ok)
REL, SMALL, BIG = 0.15, 3e-4, 3e-3
for gps in (1245000000, 1258000000):
    h, l = fetch("H1", gps), fetch("L1", gps)
    sh, sl = hashlib.sha256(h.value.tobytes()).hexdigest(), hashlib.sha256(l.value.tobytes()).hexdigest()
    say(f"\n== Segment {gps}: H1 sha256 {sh}, L1 {sl} ({'as FWD' if (sh, sl) == SHA[gps] else 'DIFFERS FROM FWD'}) ==")
    assert (sh, sl) == SHA[gps]
    H, L = white(h), white(l); n = min(len(H), len(L)) // 2 * 2; H, L = H[:n] / iqr(H[:n]), L[:n] / iqr(L[:n])
    arms = {0: np.abs(L / H), 1: (H * H) / (L * L)}
    for d in (2, 3, 4):
        k = n // d * d
        arms[d] = (H[:k] ** 2).reshape(-1, d).sum(1) / (L[:k] ** 2).reshape(-1, d).sum(1)
    est = {}
    for d in range(5):
        N, Dm, pu, H1, q = estimates(arms[d]); est[d] = Dm
        mD, mP, mH = MODEL[d]
        say(f"d = {d}: N = {N}; quartiles {q[0]:.5f}, {q[1]:.5f}, {q[2]:.5f}")
        say("  D_m, m = 1..8: " + ", ".join(f"{Dm[m]:.5f}" for m in range(1, 9)))
        say("  model:        " + ", ".join(f"{mD[m]:.5f}" for m in range(1, 9)))
        say("  D_6(n), n = 0..4: " + ", ".join(f"{pu[k]:.3e}" for k in range(5)))
        say("  model:            " + ", ".join(f"{mP[k]:.3e}" for k in range(5)))
        say(f"  H_1 = {H1:.6f} bits (model {mH:.6f}; diff {H1 - mH:+.5f})")
        if d == 0:
            ok0 = all(abs(Dm[m]) <= 1e-3 for m in range(1, 9)) and H1 >= 1 - 1e-3
            check("F0", ok0); say(f"  F0 {'held' if ok0 else 'FAILED'}")
            continue
        fails = []
        if abs(Dm[1]) > 1e-3: fails.append("D_1")
        for m in range(2, 9):
            if mD[m] >= BIG and abs(Dm[m] - mD[m]) > REL * mD[m]: fails.append(f"D_{m}")
        check("F1", not fails); say(f"  F1 {'held' if not fails else 'FAILED at ' + ', '.join(fails)}")
        f3 = []
        for k in range(5):
            if mP[k] >= BIG and abs(pu[k] - mP[k]) > REL * mP[k]: f3.append(f"n={k} (off {pu[k] / mP[k] - 1:+.1%})")
            if mP[k] < SMALL and abs(pu[k]) > 1e-3: f3.append(f"n={k} (floor)")
        for k in range(4):
            if pu[k] > 1e-3 and pu[k + 1] > pu[k]: f3.append(f"n={k + 1} rises")
        check("F3", not f3); say(f"  F3 {'held' if not f3 else 'FAILED at ' + ', '.join(f3)}")
        f4 = abs(H1 - mH) <= 0.005 and (d == 3 or H1 < 1 - 0.01)
        check("F4", f4); say(f"  F4 {'held' if f4 else 'FAILED'}")
    order = sorted((est[d][8], d) for d in (1, 2, 3, 4))
    f2 = order[0][1] == 3 and order[1][1] == 2
    check("F2", f2)
    say(f"F2 (order at m = 8): " + " < ".join(f"d={d} ({v:.5f})" for v, d in order) + f": {'held' if f2 else 'FAILED'}")
    say(f"[{time.time() - T0:.0f} s]")

# ---------------- KiDS, reported ----------------
say("\n== KiDS G9, reported ==")
import re
# e1, e2 read from BIT's cache exactly as runs/bit/bit.py's kids() reads them (not imported: importing bit.py runs BIT)
URL = "https://kids.strw.leidenuniv.nl/DR3/KiDS_DR3.1_G9_ugri_shear.fits"; NROWS = 600000
hdr = open(os.path.join(CACHE, "kids-g9-head.bin"), "rb").read()
cards = [hdr[i:i + 80].decode("ascii", "replace") for i in range(0, len(hdr), 80)]
ends = [i for i, c in enumerate(cards) if c.startswith("END")]
ext = cards[ends[0] + 1: ends[1]]
def kw(k): return next(c for c in ext if c.startswith(k.ljust(8) + "="))[10:].split("/")[0].strip().strip("'").strip()
width, nf = int(kw("NAXIS1")), int(kw("TFIELDS"))
SZ = {"E": 4, "D": 8, "J": 4, "K": 8, "I": 2, "B": 1, "L": 1, "A": 1}
DT = {"E": ">f4", "D": ">f8", "J": ">i4", "K": ">i8", "I": ">i2", "B": "u1", "L": "u1"}
cols, off = {}, 0
for k in range(1, nf + 1):
    name, form = kw(f"TTYPE{k}"), kw(f"TFORM{k}"); m_ = re.match(r"(\d*)([A-Z])", form); rep = int(m_.group(1) or 1); t = m_.group(2)
    cols[name] = (off, t, rep); off += SZ[t] * rep
rows = open(os.path.join(CACHE, f"kids-g9-rows-{NROWS}.bin"), "rb").read()
sha = hashlib.sha256(rows).hexdigest(); say(f"KiDS G9 rows sha256 {sha}")
assert sha == "91d89ea8ed066e7e82c436ce087f96c3369adda29ede7aa97226111687290020", "rows differ from ISO run 2"
R = np.frombuffer(rows, dtype=np.uint8).reshape(NROWS, width)
def col(nm):
    o, t, rep = cols[nm]; return R[:, o:o + SZ[t]].copy().view(DT[t]).ravel().astype(np.float64)
e1, e2, wt, fc = col("e1"), col("e2"), col("weight"), col("fitclass")
keep = (wt > 0) & (fc == 0); e1, e2 = e1[keep], e2[keep]; nz = (e1 != 0) & (e2 != 0); e1, e2 = e1[nz], e2[nz]
say(f"KiDS: {len(e1)} galaxies (weight > 0, fitclass = 0, no exact 0)")
r0 = np.abs(e2 / e1)
k2 = len(e1) // 2 * 2
kids_arms = [("d = 0, ties aside", r0[r0 != 1.0], 0), ("d = 0, with ties", r0, 0),
             ("d = 1, ties aside", (r0 * r0)[r0 != 1.0], 1), ("d = 1, with ties", r0 * r0, 1),
             ("d = 2 (consecutive pairs; not predicted)", (e2[:k2] ** 2).reshape(-1, 2).sum(1) / (e1[:k2] ** 2).reshape(-1, 2).sum(1), 2)]
for lab, s, d in kids_arms:
    N, Dm, pu, H1, q = estimates(s); mD, mP, mH = MODEL[d]
    say(f"KiDS {lab}: N = {N}; quartiles {q[0]:.5f}, {q[1]:.5f}, {q[2]:.5f}")
    say("  D_m, m = 1..8: " + ", ".join(f"{Dm[m]:.5f}" for m in range(1, 9)) + "  (model " + ", ".join(f"{mD[m]:.5f}" for m in range(1, 9)) + ")")
    say("  D_6(n), n = 0..4: " + ", ".join(f"{pu[k]:.3e}" for k in range(5)) + "  (model " + ", ".join(f"{mP[k]:.3e}" for k in range(5)) + ")")
    say(f"  H_1 = {H1:.6f} (model {mH:.6f})")

# the model's leans for d = 6 and 8, reported
for d in (6, 8):
    Dm, pu, H1 = model(d)
    say(f"model d = {d}: D_8 = {Dm[8]:.5f}, D_6(n) = " + ", ".join(f"{pu[n]:.3e}" for n in range(5)) + f", H_1 = {H1:.5f}")

say("")
for k in ("F0", "F1", "F2", "F3", "F4"):
    say(f"{k}: {'held on both segments' if VER.get(k) else 'FAILED'}")
say("Kills: KFC " + ("not killed" if VER["F0"] else "KILLED") + "; KFL " + ("not killed" if VER["F1"] and VER["F2"] else "KILLED")
    + "; KFD " + ("not killed" if VER["F3"] else "KILLED") + "; KFE " + ("not killed" if VER["F4"] else "KILLED"))
say(f"[{time.time() - T0:.0f} s]")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(OUT) + "\n")
