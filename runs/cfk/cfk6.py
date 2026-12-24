"""CFK run 6: what picks the point (plans/cfk-plan.md; predictions committed first, d59523f).
Run 5's nest (cfk5.py), m1 = m2 = 4, the whole's K by its own J. B, closed as handed: the middles' criterion moved by
the whole's count, which keeps log2 q2 + r log2 K3 (r = step on q2 / 0.25); starts chosen so each line meets the ridge
at K3 = 8, 16, 24, 32, and one with the step doubled. C: the middles' criterion the whole's own J, J(K3).
200,000 acts, all runs side by side, the last half settled.
Run: python3 -I runs/cfk/cfk6.py | diff - runs/cfk/run6.txt  (about half a minute)."""
import numpy as np
TAU = 2 * np.pi; ACTS = 200000; M1 = M2 = 4; SEEDS = 5; QLO, QHI = np.log2(1e-4), np.log2(0.95)
J = lambda K: 1 - np.sinc(1 / (2 * K)) ** 2
def own(true, comp, K):
    w = TAU / K; piv = (np.floor((comp % TAU) / w) + 0.5) * w
    s2 = np.floor(((true - piv) % TAU) / (w / 2)); return (s2 == 0) | (s2 == 2 * K - 1)
BSTARTS = [(8, 0.00205, 0.1), (16, 0.0164, 0.1), (24, 0.0568, 0.1), (32, 0.158, 0.1), (16, 0.0164, 0.2)]
BPRED = [8, 16, 24, 32, 14.88]
CCONDS = [(2 ** 16, 0.0, 11.54, 864), (2 ** 20, 0.0, 20.12, 4563), (2 ** 16, 1e-3, 9.75, 1210)]
runs = [('B', b, 0) for b in range(5) for _ in range(SEEDS)] + [('C', c, s) for c in range(3) for s in range(2) for _ in range(SEEDS)]
R = len(runs); isB = np.array([m == 'B' for m, _, _ in runs])
K1 = np.array([2.0 ** 16 if m == 'B' else CCONDS[i][0] for m, i, _ in runs]); SIG = np.array([0.0 if m == 'B' else CCONDS[i][1] for m, i, _ in runs])
dq = np.array([BSTARTS[i][2] if m == 'B' else 0.0 for m, i, _ in runs]); r = dq / 0.25
lK3 = np.array([3.0 if m == 'B' else (1.0, 6.0)[s] for m, i, s in runs])
lq2 = np.array([np.log2(BSTARTS[i][1]) + 0.4 * (np.log2(BSTARTS[i][0]) - 3) if m == 'B' else 0.0 for m, i, _ in runs])  # the start of the line meeting the ridge at K3 with r = 0.4; start 5 the same start as 2, its step doubled
lK2 = np.full(R, 4.0); inv0 = lq2 + r * lK3; dev = np.zeros(R); clip = np.zeros(R, bool)
rng = np.random.default_rng(6)
sK3 = np.zeros(R); sK2 = np.zeros(R); sq2 = np.zeros(R); sJ = np.zeros(R); smiss = np.zeros(R); half = ACTS // 2
for n in range(ACTS):
    t = rng.uniform(-np.pi / 3, np.pi / 3, (R, M2, M1)); h0 = rng.uniform(0, TAU, R)
    w1 = (TAU / K1)[:, None, None]
    M = h0[:, None] + t.sum(2); C = h0[:, None] + (np.round(t / w1) * w1).sum(2)
    K2 = np.maximum(2, np.rint(2 ** lK2)); w2 = (TAU / K2)[:, None]
    W = (np.floor((C % TAU) / w2) + 0.5) * w2 + (C - C % TAU)
    hm = own(M, C, K2[:, None]); nh = hm.sum(1)
    K3 = np.maximum(2, np.rint(2 ** lK3)); j3 = J(K3)
    q2 = np.where(isB, 2 ** lq2, j3)
    lK2 = np.clip(lK2 + (nh * 0.25 * q2 / (1 - q2) - (M2 - nh) * 0.25) / M2, 1.0, 16.0)
    tw = M.sum(1) - (M2 - 1) * h0 + TAU * SIG * rng.standard_normal(R); cw = W.sum(1) - (M2 - 1) * h0
    hw = own(tw, cw, K3)
    nk = lK3 + np.where(hw, 0.25 * j3 / (1 - j3), -0.25); nq = lq2 + np.where(hw, -dq * j3 / (1 - j3), dq)
    clip |= isB & ((nk < 1) | (nk > 16) | (nq < QLO) | (nq > QHI))
    lK3 = np.clip(nk, 1.0, 16.0); lq2 = np.where(isB, np.clip(nq, QLO, QHI), lq2)
    dev = np.maximum(dev, np.where(isB, np.abs(lq2 + r * lK3 - inv0), 0))
    if n >= half:
        sK3 += np.log2(K3); sK2 += np.log2(K2); sq2 += np.log2(q2); sJ += j3; smiss += ~hw
K3f = 2 ** (sK3 / half); K2f = 2 ** (sK2 / half); q2f = 2 ** (sq2 / half); ratio = smiss / sJ
idx = {}
for i, key in enumerate(runs): idx.setdefault(key, []).append(i)
print("CFK run 6: what picks the point; m1 = m2 = 4")
print("\nB, closed as handed, K1 = 2^16: each start's kept line against the ridge")
print("start (line meets K3)  step  | K3 by seed                              | predicted | q2 mean  K2 mean  | misses/J | line kept to   bound reached")
for b in range(5):
    ii = idx[('B', b, 0)]
    print(f"{b + 1} ({BPRED[b]:5.2f})            {BSTARTS[b][2]:<4}  | " + " ".join(f"{K3f[i]:7.2f}" for i in ii) +
          f" | {BPRED[b]:8.2f}  | {np.mean(q2f[ii]):.4f}  {np.mean(K2f[ii]):7.0f}  | {np.mean(ratio[ii]):6.3f}   | {max(dev[ii]):.1e}       {'yes' if clip[ii].any() else 'no'}")
print("\nC, the middles' criterion the whole's own J")
print("cond K1       sigma  start | K3 by seed                              | K3 law | K2 mean  K2 law | misses/J")
for c in range(3):
    for s in range(2):
        ii = idx[('C', c, s)]
        print(f"C{c + 1}   {int(CCONDS[c][0]):<9}{CCONDS[c][1]:<7.0e}{s + 1:<6}| " + " ".join(f"{K3f[i]:7.2f}" for i in ii) +
              f" | {CCONDS[c][2]:6.2f} | {np.mean(K2f[ii]):7.0f}  {CCONDS[c][3]:6d} | {np.mean(ratio[ii]):6.3f}")
Bi = [i for i in range(R) if isB[i]]; Ci = [i for i in range(R) if not isB[i]]
rg = lambda ii: (min(K3f[ii]), max(K3f[ii]))
v = {}
v['W1'] = max(dev[Bi]) < 1e-9 and not clip[Bi].any()
v['W2'] = all(abs(K3f[i] / BPRED[b] - 1) <= 0.10 for b in range(5) for i in idx[('B', b, 0)])
v['W3'] = all(abs(ratio[i] - 1) <= 0.15 for i in range(R))
v['W4'] = all(rg(idx[('C', c, 0)])[0] <= rg(idx[('C', c, 1)])[1] and rg(idx[('C', c, 1)])[0] <= rg(idx[('C', c, 0)])[1] for c in range(3))
v['W5'] = all(abs(K3f[i] / CCONDS[c][2] - 1) <= 0.10 and abs(K2f[i] / CCONDS[c][3] - 1) <= 0.15
              for c in range(3) for s in range(2) for i in idx[('C', c, s)])
print("\nverdict: " + ", ".join(f"{k} {'held' if x else 'killed'}" for k, x in v.items()))
