"""FDC: the model's numbers for plans/fdc-plan.md, computed before the plan was written.

Opens FDD's two LIGO segments (whitened and IQR-scaled exactly as runs/fdd/fdd.py) only to measure each channel's
second moments: its autocovariance at lags 0..3 and, reported, its kurtosis and the H1-L1 correlation. No slope is
read, no digit and no lean of the data is computed here. From those moments alone, three models of each FDD arm:
  F  = F(d, d), FDD's model (equal scales, independent samples);
  Z  = Gaussian with each channel's measured variance, independent samples (lags > 0 set to 0);
  C  = Gaussian with each channel's measured d x d Toeplitz covariance (lags 0..d-1).
The ratio of totals Q_H / Q_L, Q = sum of lambda_j z_j^2 over the covariance's eigenvalues, has
P(Q_H <= s Q_L) = 1/2 - (1/pi) int_0^inf sin(theta(u)) / (u rho(u)) du (Imhof 1961), checked against F(d, d) at
equal unit eigenvalues. Each model's depth-m leans D_m, its lean after n passes D_6(n) and what a pass forgets H_1 by
OBP's cycle (the masses between the undo recursion's edges, as runs/fdd/model.py).
"""
import os, math, hashlib, time
import numpy as np
import mpmath as mp
from scipy.integrate import quad
from scipy.special import betainc
from gwpy.timeseries import TimeSeries

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.environ.get("BIT_CACHE", "/tmp/bit-cache")
OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)
T0 = time.time()
SHA = {1245000000: ("9cd4d190c332edb337b0af605204b63cc12c35ea84a1cbc3926491cfb44e09a4",
                    "9bf16e378db8c3b1c9ab4e432885fb1b02cdc13672d28e5e322d323765034dcb"),
       1258000000: ("1de4aa92ace306652da8c9d2143f37fd0a8142df9a37e5722705858b09ebbe45",
                    "80c78cc647010480fea23b078f68b8b9cad945f477f783dfa481200c6fe435dc")}
DUR, DEPTH = 512, 10

def edges(m):
    mp.mp.dps = 30; e = [mp.mpf(1)]
    for _ in range(m - 1):
        e = [x / (1 + mp.sqrt(1 + x * x)) for x in e] + [mp.mpf(1)] + [x + mp.sqrt(1 + x * x) for x in e]
    return [float(x) for x in e]
E = edges(DEPTH)

def imhof(lh, ll, s):
    c = np.concatenate([np.asarray(lh, float), -s * np.asarray(ll, float)])
    f = lambda u: math.sin(0.5 * np.arctan(c * u).sum()) / (u * np.prod((1 + (c * u) ** 2) ** 0.25)) if u > 0 else 0.5 * c.sum()
    v = quad(f, 0, 1, limit=400, epsabs=1e-13)[0] + quad(f, 1, np.inf, limit=400, epsabs=1e-13)[0]
    return 0.5 - v / math.pi

def leans(cdf):
    v = np.array([0.0] + [cdf(x) for x in E] + [1.0]); p = np.clip(np.diff(v), 0, None); p /= p.sum()
    lev = {DEPTH: p}
    for m in range(DEPTH - 1, 0, -1): lev[m] = lev[m + 1].reshape(-1, 2).sum(1)
    def D(q):
        m = round(math.log2(len(q))); q = q[q > 0]; return float((q * np.log2(q * 2 ** m)).sum())
    Dm = {m: D(lev[m]) for m in range(1, 9)}
    push = {n: D(lev[n + 6].reshape(2 ** n, 64).sum(0)) for n in range(5)}
    H1 = 1 - D(lev[7]) + D(lev[7].reshape(2, 64).sum(0))
    return Dm, push, H1

# the check: Imhof at unit eigenvalues against F(d, d)
for d in (1, 2, 3, 4):
    err = max(abs(imhof([1] * d, [1] * d, s) - betainc(d / 2, d / 2, s / (1 + s))) for s in (0.05, 0.3, 1, 2.7, 19))
    say(f"check: Imhof at unit eigenvalues against F({d}, {d}), largest gap {err:.1e}")
    assert err < 1e-9

def fetch(det, gps):
    path = os.path.join(CACHE, f"{det}-{gps}-{DUR}.hdf5"); return TimeSeries.read(path)
def white(ts):
    w = ts.whiten(fftlength=4, overlap=2).value; sr = int(ts.sample_rate.value)
    return np.asarray(w[sr * 2: -sr * 2], dtype=np.float64)
def iqr(x):
    a, b = np.percentile(x, [25, 75]); return b - a
def acov(x, k): return float(np.mean(x[:len(x) - k] * x[k:])) if k else float(np.mean(x * x))

def show(tag, Dm, push, H1):
    say(f"    {tag}: D_m = " + ", ".join(f"{Dm[m]:.5f}" for m in range(1, 9))
        + " | D_6(n) = " + ", ".join(f"{push[n]:.3e}" for n in range(5)) + f" | H_1 = {H1:.5f}")

MOD = {}
for gps in (1245000000, 1258000000):
    h, l = fetch("H1", gps), fetch("L1", gps)
    sh, sl = hashlib.sha256(h.value.tobytes()).hexdigest(), hashlib.sha256(l.value.tobytes()).hexdigest()
    assert (sh, sl) == SHA[gps]
    H, L = white(h), white(l); n = min(len(H), len(L)) // 2 * 2; H, L = H[:n] / iqr(H[:n]), L[:n] / iqr(L[:n])
    say(f"\n== Segment {gps} (sha256 as FWD), the moments ==")
    g = {}
    for nm, x in (("H1", H), ("L1", L)):
        g[nm] = [acov(x, k) for k in range(4)]
        kurt = float(np.mean(x ** 4) / np.mean(x ** 2) ** 2)
        q = x * x - np.mean(x * x); cq = [float(np.mean(q[:len(q) - k] * q[k:]) / np.mean(q * q)) for k in (1, 2, 3)]
        say(f"  {nm}: variance {g[nm][0]:.5f} (normal at unit IQR {1 / 1.3489795 ** 2:.5f}); lag-1..3 correlations "
            + ", ".join(f"{g[nm][k] / g[nm][0]:+.5f}" for k in (1, 2, 3)) + f"; kurtosis {kurt:.4f} (normal 3)")
        say(f"      squares' lag-1..3 correlations " + ", ".join(f"{cq[i]:+.5f}" for i in range(3))
            + " (Gaussian with these lags: " + ", ".join(f"{(g[nm][k] / g[nm][0]) ** 2:+.5f}" for k in (1, 2, 3)) + ")")
        z = x[: len(x) // 4096 * 4096].reshape(-1, 4096); vs = (z * z).mean(1)
        say(f"      variance over 1 s blocks: spread (sd/mean) {vs.std() / vs.mean():.4f} (iid Gaussian about {math.sqrt(2 / 4096):.4f}); largest/median {vs.max() / np.median(vs):.3f}")
    say(f"  H1-L1 correlation at lag 0: {float(np.mean(H * L) / math.sqrt(g['H1'][0] * g['L1'][0])):+.5f}")
    for d in (1, 2, 3, 4):
        lam = {}
        for nm in ("H1", "L1"):
            S = np.array([[g[nm][abs(i - j)] for j in range(d)] for i in range(d)])
            lam[nm] = np.linalg.eigvalsh(S)
        nu = {nm: lam[nm].sum() ** 2 / (lam[nm] ** 2).sum() for nm in lam}
        say(f"  d = {d}: eigenvalues H1 " + ", ".join(f"{x:.4f}" for x in lam["H1"]) + "; L1 "
            + ", ".join(f"{x:.4f}" for x in lam["L1"]) + f"; Satterthwaite d_eff {nu['H1']:.3f}, {nu['L1']:.3f}")
        rF = leans(lambda s: betainc(d / 2, d / 2, s / (1 + s)))
        rZ = leans(lambda s: imhof([g["H1"][0]] * d, [g["L1"][0]] * d, s))
        rC = leans(lambda s: imhof(lam["H1"], lam["L1"], s))
        show("F", *rF); show("Z", *rZ); show("C", *rC)
        MOD[(gps, d)] = {"F": rF, "Z": rZ, "C": rC}
    # B: Gaussian within each 1 s block at that block's measured variance, independent samples: a scale mixture of
    # F(d, d) over the 508 blocks, H1's and L1's blocks paired in time (the reference for the local shuffle)
    bh = (H.reshape(-1, 4096) ** 2).mean(1); bl = (L.reshape(-1, 4096) ** 2).mean(1); r = bl / bh
    for d in (1, 2, 3, 4):
        rB = leans(lambda s: float(np.mean(betainc(d / 2, d / 2, s * r / (1 + s * r)))))
        say(f"  d = {d}, block-scaled:"); show("B", *rB); MOD[(gps, d)]["B"] = rB
    rB0 = leans(lambda s: float(np.mean(2 / np.pi * np.arctan(s / np.sqrt(r)))))
    rZ0 = leans(lambda s: 2 / math.pi * math.atan(s * math.sqrt(g["H1"][0] / g["L1"][0])))
    say("  d = 0 (|L/H|):"); show("Z = C", *rZ0); MOD[(gps, 0)] = {"F": ({m: 0.0 for m in range(1, 9)}, {n: 0.0 for n in range(5)}, 1.0), "Z": rZ0, "C": rZ0, "B": rB0}
    say("  d = 0, block-scaled:"); show("B", *rB0)
say(f"\n[{time.time() - T0:.0f} s]")
open(os.path.join(HERE, "model.txt"), "w").write("\n".join(OUT) + "\n")
