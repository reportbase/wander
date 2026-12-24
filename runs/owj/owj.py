"""OWJ run 1: two streams, the criterion the cycle's own J (plans/owj-plan.md; predictions committed first, 309f8c6).
The relation of two streams is a place on the ring (the quarter turn joined; ring length 1; the angle the writer's,
R1697); it drifts each act by a Gaussian step of spread sigma. Each act the cycle writes at K (the slot the relation lies
in, read about the pivot as an edge; the pivot moved to its middle), the streams drift, and the cycle counts: read at 2K
about the pivot, a hold when the leftover lies by home. K moves by the count alone, in quarter bits: a miss a step
coarser, a hold q/(1 - q) of a step finer; q chosen, or q = J(K) = 1 - sinc^2(pi/2K) at the K in use. The five seeds of
a setting run side by side. Settled: the last half (K geometric), then the mean over seeds.
Run: python3 -I runs/owj/owj.py | diff - runs/owj/run1.txt  (about two minutes)."""
import numpy as np
STEP = 0.25; SEEDS = 5; CH = 20000
J = lambda K: 1 - np.sinc(1 / (2 * K)) ** 2          # numpy's sinc(x) = sin(pi x)/(pi x)
def run(sigmas, q, acts, seed):
    sig = np.repeat(np.array(sigmas, float), SEEDS); n = sig.size
    rng = np.random.default_rng(seed)
    th = rng.uniform(0, 1, n); p = np.zeros(n); lk = np.full(n, 4.0)
    sumlk = np.zeros(n); miss = np.zeros(n); agree = 0; half = acts // 2
    for c0 in range(0, acts, CH):
        dr = rng.standard_normal((CH, n)) * sig
        for i in range(CH):
            K = np.maximum(2, np.rint(2 ** lk))
            j = np.floor(((th - p) % 1) * K); p = (p + (j + 0.5) / K) % 1                  # write at K
            th = (th + dr[i]) % 1                                                             # the streams drift
            s2 = np.floor(((th - p) % 1) * 2 * K); hold = (s2 == 0) | (s2 == 2 * K - 1)       # the cycle's own count
            d = (th - p + 0.5) % 1 - 0.5; agree += int(np.sum(hold == (np.abs(d) < 0.5 / K)))
            qq = J(K) if q is None else q
            lk = np.clip(lk + np.where(hold, STEP * qq / (1 - qq), -STEP), 1.0, 20.0)
            if c0 + i >= half: sumlk += np.log2(K); miss += ~hold
    Kf = (2 ** (sumlk / half)).reshape(-1, SEEDS).mean(1); mr = (miss / half).reshape(-1, SEEDS).mean(1)
    return Kf, mr, agree, acts * n
c = np.sqrt(2 / np.pi); v = {}; AG = 0; TOT = 0
print("OWJ run 1: a cycle holding two drifting streams, K moved by its own count (means over five seeds)")
print("\nthe criterion chosen; K found against q / (0.798 sigma)")
res = {}
for q in (0.2, 0.1):
    Kf, mr, a, t = run((1e-3, 1e-4), q, 400000, int(1000 * q)); AG += a; TOT += t
    for s, k, m in zip((1e-3, 1e-4), Kf, mr):
        res[(q, s)] = k; print(f"  q {q:<4} sigma {s:.0e}  K {k:8.1f}  predicted {q / (c * s):8.1f}  ratio {k / (q / (c * s)):.3f}  missed {m:.4f}")
    print(f"  q {q}: slope in sigma {np.log(res[(q, 1e-4)] / res[(q, 1e-3)]) / np.log(0.1):.3f}")
v['H1'] = all(abs(res[(q, s)] / (q / (c * s)) - 1) <= 0.15 for q in (0.2, 0.1) for s in (1e-3, 1e-4)) and \
    all(-1.05 <= np.log(res[(q, 1e-4)] / res[(q, 1e-3)]) / np.log(0.1) <= -0.95 for q in (0.2, 0.1))
print("\nthe criterion the cycle's own J(K); K found against the root of 0.798 sigma K = J(K)")
SIG = (1e-3, 1e-4, 1e-5); PRED = (10.09, 21.76, 46.89)
Kf, mr, a, t = run(SIG, None, 2000000, 7); AG += a; TOT += t
for s, k, m, pk in zip(SIG, Kf, mr, PRED):
    print(f"  sigma {s:.0e}  K {k:7.2f}  predicted {pk:6.2f}  ratio {k / pk:.3f}  missed {m:.5f}  J(K found) {J(k):.5f}  ratio {m / J(k):.3f}")
sl = np.polyfit(np.log(SIG), np.log(Kf), 1)[0]
print(f"  slope of log K against log sigma {sl:.3f}")
v['H2'] = all(abs(k / pk - 1) <= 0.10 for k, pk in zip(Kf, PRED))
v['H3'] = -0.38 <= sl <= -0.29
v['H4'] = all(abs(m / J(k) - 1) <= 0.25 for k, m in zip(Kf, mr))
v['H5'] = AG == TOT
print(f"\nthe cycle's own count against the relation still in the kept slot: {AG} of {TOT} acts agree")
print("verdict: " + ", ".join(f"{k} {'held' if x else 'killed'}" for k, x in v.items()))
