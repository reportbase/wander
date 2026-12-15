"""HLR model: the beam's tail meter raced against Hill's estimator (plans/hlr-plan.md). Written with the plan, before
any data are read for it.

Both read the tail index alpha of the same stream of slopes s (the law of y = ln s falls as e^(-alpha |y|), so s and 1/s
have Pareto tails of index alpha). Arms as TIX: T (the turn, |L/H|, alpha 1), d1 to d4 (F(d, d), alpha d/2).
- The beam (TIX's W4: step ln 2/16, band 4 ln 2, b = 16 exact): starts at the corner H = 1, 500,000 cycles, the first
  20,000 dropped. Its meter is self-contained, unlike TIX's: the variance of ln H about its own mean over the other
  480,000 cycles (two running sums of the exact count K and K^2), alpha_B = delta / (2 Var). It needs no median and no
  call; it stores the pivot, the band's two edges, K and the two sums.
- Hill (1975), on the same 480,000 values folded by the exchange, z = max(s, 1/s) (one comparison and at most one
  division a value): alpha_H(k) = k / sum_{i<=k} ln(z_(i) / z_(k+1)), the k largest kept in a heap of k + 1 as the stream
  passes; k + 1 logarithms at the end. k = 4, 16, 64, 256, 1024, 4096.
1,000 streams of each arm's exact law (the beam and Hill reading the same draws); bands 0.5th to 99.5th percentile.
Reported: each method's alpha_hat / alpha by arm, and the race's measure, the RMS over the five arms of the relative
error alpha_hat / alpha - 1, the distribution of that over pairs of segments (ten arm-streams, two independent draws a
arm, as the data will give).
"""
import numpy as np, time, os
T0 = time.time(); OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)
L2 = np.log(2.0); D = L2 / 16; W = 4 * L2
ALPHA = {"T": 1.0, "d1": 0.5, "d2": 1.0, "d3": 1.5, "d4": 2.0}; arms = list(ALPHA)
KS = [4, 16, 64, 256, 1024, 4096]; KMAX = max(KS) + 1
rng = np.random.default_rng(20261224)
R = 1000; B = 100; N = 500_000; BURN = 20_000; CH = 10_000
def draw(arm, size):
    if arm == "T": return np.log(np.abs(np.tan(np.pi * (rng.random(size) - 0.5))))
    k = int(arm[1]); return np.log(rng.f(k, k, size))
aB = np.zeros((len(arms), R)); aH = np.zeros((len(KS), len(arms), R))
say("HLR model: the beam's meter against Hill's, on the exact laws; seed 20261224")
for b0 in range(0, R, B):
    e = np.zeros((len(arms), B)); s1 = np.zeros_like(e); s2 = np.zeros_like(e); n = 0
    top = np.full((len(arms), B, KMAX), -np.inf)
    for i0 in range(0, N, CH):
        Y = np.stack([draw(a, (B, CH)) for a in arms])
        for t in range(CH):
            y = Y[:, :, t]; up = y > e + W; dn = y < e - W
            e += D * (up.astype(float) - dn.astype(float))
            if i0 + t >= BURN: s1 += e; s2 += e * e; n += 1
        if i0 >= BURN:
            z = np.concatenate([top, np.abs(Y)], axis=2)
            top = -np.partition(-z, KMAX - 1, axis=2)[:, :, :KMAX]
    var = s2 / n - (s1 / n) ** 2; aB[:, b0:b0 + B] = D / (2 * var)
    top = -np.sort(-top, axis=2)
    for ik, k in enumerate(KS):
        aH[ik, :, b0:b0 + B] = k / np.sum(top[:, :, :k] - top[:, :, k:k + 1], axis=2)
    say(f"   streams {b0 + B} of {R} [{time.time() - T0:.0f} s]")
q = lambda v, f=".3f": f"{np.percentile(v, 0.5):{f}}-{np.percentile(v, 99.5):{f}}"
al = np.array([ALPHA[a] for a in arms])[:, None]
say("\nalpha_hat / alpha by arm: median (band)")
say("   beam:   " + "; ".join(f"{a} {np.median(aB[i] / al[i]):.3f} ({q(aB[i] / al[i])}), alpha_hat band {q(aB[i])}" for i, a in enumerate(arms)))
for ik, k in enumerate(KS):
    say(f"   Hill {k:4d}: " + "; ".join(f"{a} {np.median(aH[ik, i] / al[i]):.3f} ({q(aH[ik, i] / al[i])}), alpha_hat band {q(aH[ik, i])}" for i, a in enumerate(arms)))
say("\nThe race's measure: RMS over ten arm-streams (five arms, two independent draws each) of alpha_hat/alpha - 1")
P = R // 2
def rms10(A):   # A: arms x R -> P values, pairing replicate j with j + P
    r = np.concatenate([A[:, :P] / al - 1, A[:, P:2 * P] / al - 1], axis=0); return np.sqrt(np.mean(r ** 2, axis=0))
rb = rms10(aB); say(f"   beam: median {np.median(rb):.4f}, band {q(rb, '.4f')}")
for ik, k in enumerate(KS):
    rh = rms10(aH[ik]); w = np.mean(rh < rb)
    say(f"   Hill {k:4d}: median {np.median(rh):.4f}, band {q(rh, '.4f')}; Hill below the beam in {w:.3f} of pairs; "
        f"ratio Hill/beam median {np.median(rh / rb):.3f}, band {q(rh / rb)}")
say(f"\n[{time.time() - T0:.0f} s]")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "model.txt"), "w").write("\n".join(OUT) + "\n")
