"""CFK run 7: the J flowing down over a third level (plans/cfk-plan.md; predictions committed first, fd2b440).
Parts kept at K1; level 2 of four parts kept at K2, its criterion J(K3); level 3 of four level-2 units kept at K3, its
criterion J(K4); the whole of four level-3 units kept at K4, its criterion its own J(K4). Each level's K moves by its own
count (step 0.25 in log2 K: coarser after a miss, finer after a hold by q/(1 - q)), averaged over its units. Fresh
turns each act, no jitter. K1 = 2^16, 2^20, 2^24; the whole started at K4 = 2 and 64, the lower levels at K2 = 1024 and
K3 = 64; five seeds; all thirty runs side by side; 600,000 acts, the last 300,000 settled.
Run: python3 -I runs/cfk/cfk7.py | diff - runs/cfk/run7.txt  (a few minutes)."""
import numpy as np
TAU = 2 * np.pi; ACTS = 600000; M = 4; SEEDS = 5
J = lambda K: 1 - np.sinc(1 / (2 * K)) ** 2
def own(true, comp, K):
    w = TAU / K; piv = (np.floor((comp % TAU) / w) + 0.5) * w
    s2 = np.floor(((true - piv) % TAU) / (w / 2)); return (s2 == 0) | (s2 == 2 * K - 1)
def write(C, K): w = TAU / K; return (np.floor((C % TAU) / w) + 0.5) * w + (C - C % TAU)
LAW = {16: (178.3, 25.44, 3.490), 20: (633.4, 54.01, 4.540), 24: (2238.4, 114.92, 5.869)}
runs = [(b, s) for b in (16, 20, 24) for s in range(2) for _ in range(SEEDS)]; R = len(runs)
K1 = np.array([2.0 ** b for b, _ in runs]); lK4 = np.array([(1.0, 6.0)[s] for _, s in runs])
lK3 = np.full(R, 6.0); lK2 = np.full(R, 10.0)
rng = np.random.default_rng(7); half = ACTS // 2
S = {k: np.zeros(R) for k in ('K2', 'K3', 'K4', 'm2', 'm3', 'm4', 'q2', 'q3', 'q4')}
step = lambda lk, nh, n, q: np.clip(lk + (nh * 0.25 * q / (1 - q) - (n - nh) * 0.25) / n, 1.0, 40.0)
for n in range(ACTS):
    K2 = np.maximum(2, np.rint(2 ** lK2)); K3 = np.maximum(2, np.rint(2 ** lK3)); K4 = np.maximum(2, np.rint(2 ** lK4))
    q2 = J(K3); q3 = J(K4); q4 = q3
    t = rng.uniform(-np.pi / 3, np.pi / 3, (R, M, M, M)); h0 = rng.uniform(0, TAU, R)
    w1 = (TAU / K1)[:, None, None, None]
    hh = h0[:, None, None]
    M2 = hh + t.sum(3); C2 = hh + (np.round(t / w1) * w1).sum(3)            # level 2: (R, 4, 4)
    h2 = own(M2, C2, K2[:, None, None]); W2 = write(C2, K2[:, None, None])
    h1 = h0[:, None]
    M3 = h1 + (M2 - hh).sum(2); C3 = h1 + (W2 - hh).sum(2)                 # level 3: (R, 4)
    h3 = own(M3, C3, K3[:, None]); W3 = write(C3, K3[:, None])
    tw = h0 + (M3 - h1).sum(1); cw = h0 + (W3 - h1).sum(1)                 # the whole
    h4 = own(tw, cw, K4)
    n2 = h2.sum((1, 2)); n3 = h3.sum(1)
    lK2 = step(lK2, n2, M * M, q2); lK3 = step(lK3, n3, M, q3)
    lK4 = np.clip(lK4 + np.where(h4, 0.25 * q4 / (1 - q4), -0.25), 1.0, 40.0)
    if n >= half:
        S['K2'] += np.log2(K2); S['K3'] += np.log2(K3); S['K4'] += np.log2(K4)
        S['m2'] += 1 - n2 / (M * M); S['m3'] += 1 - n3 / M; S['m4'] += ~h4; S['q2'] += q2; S['q3'] += q3; S['q4'] += q4
K = {k: 2 ** (S[k] / half) for k in ('K2', 'K3', 'K4')}; rat = {k: S['m' + k] / S['q' + k] for k in '234'}
idx = {}
for i, key in enumerate(runs): idx.setdefault(key, []).append(i)
print("CFK run 7: each level's criterion the J of the level above, three written levels; m = 4 at each; five seeds")
print("K1    start | K4 by seed                         law   | K3 mean  law     | K2 mean  law     | misses/criterion: L2   L3    whole")
for (b, s), ii in idx.items():
    L = LAW[b]
    print(f"2^{b}  {s + 1:<6}| " + " ".join(f"{K['K4'][i]:6.3f}" for i in ii) + f"  {L[2]:5.3f} | {np.mean(K['K3'][ii]):7.2f}  {L[1]:6.2f} | "
          f"{np.mean(K['K2'][ii]):7.1f}  {L[0]:6.1f} | {np.mean(rat['2'][ii]):5.3f} {np.mean(rat['3'][ii]):5.3f} {np.mean(rat['4'][ii]):5.3f}")
m4 = {b: np.mean([K['K4'][i] for s in range(2) for i in idx[(b, s)]]) for b in (16, 20, 24)}
x = np.log([2.0 ** b for b in (16, 20, 24)]); slope = np.polyfit(x, np.log([m4[b] for b in (16, 20, 24)]), 1)[0]
print(f"\nslope of log K4 against log K1 (means of ten runs): {slope:.4f}  (law 0.0937; 1/11 = 0.0909; two levels' fifth root 0.2)")
v = {}
v['T1'] = all(abs(K['K4'][i] / LAW[b][2] - 1) <= 0.10 and abs(K['K3'][i] / LAW[b][1] - 1) <= 0.10 and abs(K['K2'][i] / LAW[b][0] - 1) <= 0.15
              for (b, s), ii in idx.items() for i in ii)
rg = lambda ii: (min(K['K4'][ii]), max(K['K4'][ii]))
v['T2'] = all(rg(idx[(b, 0)])[0] <= rg(idx[(b, 1)])[1] and rg(idx[(b, 1)])[0] <= rg(idx[(b, 0)])[1] for b in (16, 20, 24))
v['T3'] = abs(slope - 0.0937) <= 0.02
v['T4'] = all(abs(rat[k][i] - 1) <= 0.15 for k in '234' for i in range(R))
print("verdict: " + ", ".join(f"{k} {'held' if x else 'killed'}" for k, x in v.items()))
