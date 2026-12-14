"""FDC run 1: does a 16 ms local shuffle bring FDD's second segment back to the block-scaled model? (plans/fdc-plan.md)

FWD's two LIGO segments, whitened and IQR-scaled exactly as runs/fdd/fdd.py. The reference B (Gaussian within each 1 s
block at its measured variance; runs/fdc/model.py) is recomputed here from the same formulas. Arms d = 0 to 4 formed
as FDD from: the series as they are (FDD's), S64 (each channel permuted within windows of 64 samples) and, reported,
S-inf (each channel permuted whole). Each arm's D_m, D_6(n) and H_1 as FDD (tie-named float64 cycle, depth 12,
plug-in with Miller-Madow).
"""
import os, math, hashlib, time
import numpy as np
import mpmath as mp
from scipy.special import betainc
from gwpy.timeseries import TimeSeries

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.environ.get("BIT_CACHE", "/tmp/bit-cache")
OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)
T0 = time.time(); LN2 = math.log(2.0)
SHA = {1245000000: ("9cd4d190c332edb337b0af605204b63cc12c35ea84a1cbc3926491cfb44e09a4",
                    "9bf16e378db8c3b1c9ab4e432885fb1b02cdc13672d28e5e322d323765034dcb"),
       1258000000: ("1de4aa92ace306652da8c9d2143f37fd0a8142df9a37e5722705858b09ebbe45",
                    "80c78cc647010480fea23b078f68b8b9cad945f477f783dfa481200c6fe435dc")}
DUR = 512

# ---------------- the model B (as runs/fdc/model.py) ----------------
MDEPTH = 10
def edges(m):
    mp.mp.dps = 30; e = [mp.mpf(1)]
    for _ in range(m - 1):
        e = [x / (1 + mp.sqrt(1 + x * x)) for x in e] + [mp.mpf(1)] + [x + mp.sqrt(1 + x * x) for x in e]
    return np.array([float(x) for x in e])
E = edges(MDEPTH)
def leans(cdf):
    v = np.concatenate([[0.0], cdf(E), [1.0]]); p = np.clip(np.diff(v), 0, None); p /= p.sum()
    lev = {MDEPTH: p}
    for m in range(MDEPTH - 1, 0, -1): lev[m] = lev[m + 1].reshape(-1, 2).sum(1)
    def D(q):
        m = round(math.log2(len(q))); q = q[q > 0]; return float((q * np.log2(q * 2 ** m)).sum())
    return ({m: D(lev[m]) for m in range(1, 9)}, {n: D(lev[n + 6].reshape(2 ** n, 64).sum(0)) for n in range(5)},
            1 - D(lev[7]) + D(lev[7].reshape(2, 64).sum(0)))
def modelB(H, L, d):
    r = (L.reshape(-1, 4096) ** 2).mean(1) / (H.reshape(-1, 4096) ** 2).mean(1)
    if d == 0: return leans(lambda s: np.array([np.mean(2 / np.pi * np.arctan(x / np.sqrt(r))) for x in s]))
    return leans(lambda s: np.array([np.mean(betainc(d / 2, d / 2, x * r / (1 + x * r))) for x in s]))

# ---------------- the estimates (as runs/fdd/fdd.py) ----------------
DEPTH = 12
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
    return ({m: m - Hmm(word(dg, 0, m), 2 ** m, N) for m in range(1, 9)},
            {n: 6 - Hmm(word(dg, n, 6), 64, N) for n in range(5)},
            Hmm(word(dg, 0, 7), 128, N) - Hmm(word(dg, 1, 6), 64, N))
def arms(H, L):
    n = len(H); a = {0: np.abs(L / H), 1: (H * H) / (L * L)}
    for d in (2, 3, 4):
        k = n // d * d; a[d] = (H[:k] ** 2).reshape(-1, d).sum(1) / (L[:k] ** 2).reshape(-1, d).sum(1)
    return a

def fetch(det, gps): return TimeSeries.read(os.path.join(CACHE, f"{det}-{gps}-{DUR}.hdf5"))
def white(ts):
    w = ts.whiten(fftlength=4, overlap=2).value; sr = int(ts.sample_rate.value)
    return np.asarray(w[sr * 2: -sr * 2], dtype=np.float64)
def iqr(x):
    a, b = np.percentile(x, [25, 75]); return b - a
def fmt(r):
    Dm, pu, H1 = r
    return (", ".join(f"{Dm[m]:.5f}" for m in range(1, 9)) + " | " + ", ".join(f"{pu[n]:.3e}" for n in range(5))
            + f" | {H1:.5f}")

VER = {}
def check(k, ok): VER[k] = VER.get(k, True) and bool(ok)
def nearB(r, b):
    bad = []
    for m in range(2, 9):
        if abs(r[0][m] - b[0][m]) > max(0.05 * b[0][m], 3e-4): bad.append(f"D_{m}")
    for n in range(5):
        if abs(r[1][n] - b[1][n]) > max(0.05 * b[1][n], 3e-4): bad.append(f"D_6({n})")
    if abs(r[2] - b[2]) > 0.002: bad.append("H_1")
    return bad

say("FDC run 1: a 16 ms local shuffle against the block-scaled model B")
say("each line: D_m, m = 1..8 | D_6(n), n = 0..4 | H_1")
for gps in (1245000000, 1258000000):
    h, l = fetch("H1", gps), fetch("L1", gps)
    sh, sl = hashlib.sha256(h.value.tobytes()).hexdigest(), hashlib.sha256(l.value.tobytes()).hexdigest()
    assert (sh, sl) == SHA[gps]
    H, L = white(h), white(l); n = min(len(H), len(L)) // 2 * 2; H, L = H[:n] / iqr(H[:n]), L[:n] / iqr(L[:n])
    assert n % 4096 == 0 and n % 64 == 0
    say(f"\n== Segment {gps} (sha256 as FWD), {n} samples a channel ==")
    H64 = np.random.default_rng(20261214).permuted(H.reshape(-1, 64), axis=1).ravel()
    L64 = np.random.default_rng(20261215).permuted(L.reshape(-1, 64), axis=1).ravel()
    Hall = np.random.default_rng(20261216).permutation(H); Lall = np.random.default_rng(20261217).permutation(L)
    assert np.array_equal(np.sort(H64[:64]), np.sort(H[:64])) and not np.array_equal(H64, H)
    A0, A64, Aall = arms(H, L), arms(H64, L64), arms(Hall, Lall)
    lab = "L1" if gps == 1258000000 else "L2"
    for d in range(5):
        b = modelB(H, L, d); r0, r64, rall = estimates(A0[d]), estimates(A64[d]), estimates(Aall[d])
        say(f"d = {d}:")
        say(f"  B (model)   {fmt(b)}"); say(f"  as is (FDD) {fmt(r0)}"); say(f"  S64         {fmt(r64)}")
        say(f"  S-inf       {fmt(rall)}  (reported)")
        if d >= 2:
            bad = nearB(r64, b); check(lab, not bad)
            say(f"  {lab}: S64 against B " + ("held" if not bad else "FAILED at " + ", ".join(bad)))
            bad0 = nearB(r0, b); say(f"  (as is against B, reported: " + ("within" if not bad0 else "outside at " + ", ".join(bad0)) + ")")
        else:
            dev = max([abs(r64[0][m] - r0[0][m]) for m in range(1, 9)] + [abs(r64[1][k] - r0[1][k]) for k in range(5)])
            dh = abs(r64[2] - r0[2]); ok = dev <= 3e-4 and dh <= 1e-3; check("L3", ok)
            say(f"  L3: S64 against as is, largest change {dev:.2e} in D, {dh:.2e} in H_1: " + ("held" if ok else "FAILED"))
    say(f"[{time.time() - T0:.0f} s]")
say("")
for k in ("L1", "L2", "L3"): say(f"{k}: {'held' if VER.get(k) else 'FAILED'}")
say(f"KLS: {'not killed' if VER.get('L1') else 'KILLED'}")
say(f"KLC: {'not killed' if VER.get('L2') and VER.get('L3') else 'KILLED'}")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(OUT) + "\n")
