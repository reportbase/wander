"""CFK run 5: the closed nest (plans/cfk-plan.md; predictions committed first, 9b83404).
Run 4's nest (cfk4.py): parts m1 = 4 turns kept at K1, middles of m1 parts kept at K2, the whole of m2 = 4 middles,
fresh turns each act; between the write and the check the stream moves by a Gaussian jitter of spread sigma turns.
The whole's K moves by its own count with its own J as the criterion (OWJ's cycle, step 0.25 in log2 K). Closed two ways:
B, the middles' criterion handed down from the whole's count (run 3's cycle, cap 0.95); A, the middles' criterion their
own J. Three conditions, two starts, five seeds, all runs side by side; means over the last 50,000 of 100,000 acts.
Run: python3 -I runs/cfk/cfk5.py | diff - runs/cfk/run5.txt  (a few minutes)."""
import numpy as np
TAU = 2 * np.pi; ACTS = 100000; M1 = M2 = 4; SEEDS = 5; QLO, QHI = np.log2(0.005), np.log2(0.95)
J = lambda K: 1 - np.sinc(1 / (2 * K)) ** 2
def own(true, comp, K):
    w = TAU / K; piv = (np.floor((comp % TAU) / w) + 0.5) * w
    s2 = np.floor(((true - piv) % TAU) / (w / 2)); return (s2 == 0) | (s2 == 2 * K - 1)
CONDS = [(2 ** 16, 0.0), (2 ** 16, 1e-3), (2 ** 20, 0.0)]
STARTS = [(1.0, np.log2(0.005)), (6.0, np.log2(0.9))]
runs = [(c, mode, s) for c in range(3) for mode in 'AB' for s in range(2) for _ in range(SEEDS)]
R = len(runs)
K1 = np.array([CONDS[c][0] for c, _, _ in runs], float); SIG = np.array([CONDS[c][1] for c, _, _ in runs])
B = np.array([m == 'B' for _, m, _ in runs]); lK3 = np.array([STARTS[s][0] for _, _, s in runs])
lq2 = np.array([STARTS[s][1] for _, _, s in runs]); lK2 = np.full(R, 4.0)
rng = np.random.default_rng(5)
sK3 = np.zeros(R); sK2 = np.zeros(R); sq2 = np.zeros(R); sJ = np.zeros(R); smiss = np.zeros(R); half = ACTS // 2
for n in range(ACTS):
    t = rng.uniform(-np.pi / 3, np.pi / 3, (R, M2, M1)); h0 = rng.uniform(0, TAU, R)
    w1 = (TAU / K1)[:, None, None]
    M = h0[:, None] + t.sum(2); C = h0[:, None] + (np.round(t / w1) * w1).sum(2)
    K2 = np.maximum(2, np.rint(2 ** lK2)); w2 = (TAU / K2)[:, None]
    W = (np.floor((C % TAU) / w2) + 0.5) * w2 + (C - C % TAU)
    hm = own(M, C, K2[:, None]); nh = hm.sum(1)
    q2 = np.where(B, 2 ** lq2, J(K2))
    lK2 = np.clip(lK2 + (nh * 0.25 * q2 / (1 - q2) - (M2 - nh) * 0.25) / M2, 1.0, 16.0)
    tw = M.sum(1) - (M2 - 1) * h0 + TAU * SIG * rng.standard_normal(R); cw = W.sum(1) - (M2 - 1) * h0
    K3 = np.maximum(2, np.rint(2 ** lK3)); hw = own(tw, cw, K3); j3 = J(K3)
    lK3 = np.clip(lK3 + np.where(hw, 0.25 * j3 / (1 - j3), -0.25), 1.0, 16.0)
    lq2 = np.where(B, np.clip(lq2 + np.where(hw, -0.1 * j3 / (1 - j3), 0.1), QLO, QHI), lq2)
    if n >= half:
        sK3 += np.log2(K3); sK2 += np.log2(K2); sq2 += np.log2(q2); sJ += j3; smiss += ~hw
K3f = 2 ** (sK3 / half); K2f = 2 ** (sK2 / half); q2f = 2 ** (sq2 / half); ratio = smiss / sJ
LAW = {'ceil': (38.82, 10.09, 97.82), 'K2': (48.91, 48.91, 123.25), 'K3': (4.412, 4.406, 6.019)}
print("CFK run 5: the closed nest; m1 = m2 = 4; the whole's K by its own J; A level by level, B handed")
print("cond K1       sigma  nest start | K3 by seed                              | K2 mean   q2 mean  | misses/J")
idx = {}
for i, (c, m, s) in enumerate(runs): idx.setdefault((c, m, s), []).append(i)
for (c, m, s), ii in idx.items():
    print(f"{c + 1:<5}{int(CONDS[c][0]):<9}{CONDS[c][1]:<7.0e}{m:<5}{s + 1:<6}| " + " ".join(f"{K3f[i]:7.2f}" for i in ii)
          + f" | {np.mean(K2f[ii]):8.1f}  {np.mean(q2f[ii]):7.4f}  | {np.mean(ratio[ii]):5.3f}")
print("\nlaws: ceiling 38.82, 10.09, 97.82; A's K2 48.91, 48.91, 123.25; A's K3 4.41, 4.41, 6.02")
rg = lambda c, m, s: (min(K3f[idx[(c, m, s)]]), max(K3f[idx[(c, m, s)]]))
ov = lambda c, m: rg(c, m, 0)[0] <= rg(c, m, 1)[1] and rg(c, m, 1)[0] <= rg(c, m, 0)[1]
v = {}
v['N1'] = all(abs(K2f[i] / LAW['K2'][c] - 1) <= 0.10 and abs(K3f[i] / LAW['K3'][c] - 1) <= 0.10
              for c in range(3) for s in range(2) for i in idx[(c, 'A', s)])
v['N2'] = all(ov(c, 'A') for c in range(3))
v['N3'] = all(abs(ratio[i] - 1) <= 0.15 for c in range(3) for s in range(2) for i in idx[(c, 'B', s)])
v['N4'] = all(K3f[i] <= 1.10 * LAW['ceil'][c] for c in range(3) for s in range(2) for i in idx[(c, 'B', s)])
v['N5'] = all(not ov(c, 'B') for c in range(3))
v['N6'] = all(min(K3f[idx[(c, 'B', s)]]) > max(K3f[idx[(c, 'A', s2)]]) for c in range(3) for s in range(2) for s2 in range(2))
print("\nverdict: " + ", ".join(f"{k} {'held' if x else 'killed'}" for k, x in v.items()))
