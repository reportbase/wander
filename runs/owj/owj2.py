"""OWJ run 2: the first-passage law, written first (plans/owj-plan.md; predictions committed first, a02efaf).
The cycle of run 1 with its criterion its own J, the relation drifting by steps of a symmetric stable law: the Gaussian
(sigma its spread), index 3/2 and the Cauchy (sigma their scale; Chambers, Mallows and Stuck 1976). Misses within ten
acts of the relation's previous miss are counted. Five seeds side by side; the last half settled.
Run: python3 -I runs/owj/owj2.py | diff - runs/owj/run2.txt  (about five minutes)."""
import numpy as np
STEP = 0.25; SEEDS = 5; CH = 20000; ACTS = 2000000
J = lambda K: 1 - np.sinc(1 / (2 * K)) ** 2
def steps(rng, alpha, shape):
    if alpha == 2: return rng.standard_normal(shape)
    V = rng.uniform(-np.pi / 2, np.pi / 2, shape)
    if alpha == 1: return np.tan(V)
    W = rng.exponential(1.0, shape)
    return np.sin(alpha * V) / np.cos(V) ** (1 / alpha) * (np.cos(V - alpha * V) / W) ** ((1 - alpha) / alpha)
def run(alpha, sigmas, seed):
    sig = np.repeat(np.array(sigmas, float), SEEDS); n = sig.size; rng = np.random.default_rng(seed)
    th = rng.uniform(0, 1, n); p = np.zeros(n); lk = np.full(n, 4.0); half = ACTS // 2
    sumlk = np.zeros(n); miss = np.zeros(n); near = np.zeros(n); after = np.zeros(n); last = np.full(n, -1); agree = 0
    for c0 in range(0, ACTS, CH):
        dr = steps(rng, alpha, (CH, n)) * sig
        for i in range(CH):
            t = c0 + i; K = np.maximum(2, np.rint(2 ** lk))
            j = np.floor(((th - p) % 1) * K); p = (p + (j + 0.5) / K) % 1
            th = (th + dr[i]) % 1
            s2 = np.floor(((th - p) % 1) * 2 * K); hold = (s2 == 0) | (s2 == 2 * K - 1)
            d = (th - p + 0.5) % 1 - 0.5; agree += int(np.sum(hold == (np.abs(d) < 0.5 / K)))
            m = ~hold
            if t >= half:
                sumlk += np.log2(K); miss += m
                seen = m & (last >= 0); after += seen; near += seen & (t - last <= 10)
            last = np.where(m, t, last)
            qq = J(K); lk = np.clip(lk + np.where(hold, STEP * qq / (1 - qq), -STEP), 1.0, 20.0)
    r = lambda x: x.reshape(-1, SEEDS)
    Kf = r(2 ** (sumlk / half)).mean(1); mr = r(miss / half).mean(1)
    nr = r(near).sum(1) / np.maximum(1, r(after).sum(1))
    return Kf, mr, nr, agree, ACTS * n
v = {}; AG = TOT = 0; slope = {}; R = {}
print("OWJ run 2: the criterion the cycle's own J, three drift laws (means over five seeds)")
for alpha, name, sigs in ((2, 'Gaussian', (1e-3, 3e-4, 1e-4, 3e-5, 1e-5)), (1.5, 'index 3/2', (1e-3, 1e-4, 1e-5)),
                          (1, 'Cauchy', (1e-3, 1e-4, 1e-5))):
    Kf, mr, nr, a, t = run(alpha, sigs, int(10 * alpha)); AG += a; TOT += t
    print(f"\n{name}: predicted slope {-alpha / (alpha + 2):.3f}")
    for s, k, m, b in zip(sigs, Kf, mr, nr):
        R[(alpha, s)] = (k, m, b)
        print(f"  sigma {s:.0e}  K {k:8.2f}  missed {m:.6f}  J(K) {J(k):.6f}  ratio {m / J(k):.3f}  misses within ten acts of the last {b:.3f}")
    sel = [s for s in sigs if s in (1e-3, 1e-4, 1e-5)]
    slope[alpha] = np.polyfit(np.log(sel), np.log([R[(alpha, s)][0] for s in sel]), 1)[0]
    print(f"  slope of log K against log sigma (1e-3 to 1e-5) {slope[alpha]:.3f}")
print(f"\nGaussian, drifts not used in run 1: K {R[(2, 3e-4)][0]:.2f} against 23.11 (ratio {R[(2, 3e-4)][0] / 23.11:.3f}), "
      f"{R[(2, 3e-5)][0]:.2f} against 73.10 (ratio {R[(2, 3e-5)][0] / 73.10:.3f})")
v['I1'] = -0.56 <= slope[2] <= -0.465 and -0.465 <= slope[1.5] <= -0.385 and -0.385 <= slope[1] <= -0.28 and slope[2] < slope[1.5] < slope[1]
v['I2'] = abs(R[(2, 3e-4)][0] / 23.11 - 1) <= 0.10 and abs(R[(2, 3e-5)][0] / 73.10 - 1) <= 0.10
v['I3'] = all(R[(2, s)][2] < 0.05 for s in (1e-3, 3e-4, 1e-4, 3e-5, 1e-5))
v['I4'] = all(abs(m / J(k) - 1) <= 0.25 for (k, m, b) in R.values())
v['I5'] = AG == TOT
print(f"\nthe cycle's own count against the relation still in the kept slot: {AG} of {TOT} acts agree")
print("verdict: " + ", ".join(f"{k} {'held' if x else 'killed'}" for k, x in v.items()))
