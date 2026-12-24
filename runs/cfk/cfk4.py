"""CFK run 4: the bound, its thresholds worked from the law (plans/cfk-plan.md; predictions committed first, fe07e24).
Run 3's nest (cfk3.py): parts m1 = 4 turns kept at K1, middles of m1 parts kept at K2 (moved by their own counts at
q2), the whole of m2 = 4 middles kept at K3, the whole's cycle moving q2 by its own count at q3 = J(K3). The cap on q2
raised from 0.5 to 0.95; K2 capped at 2^16. The parts' K swept across the bound 0.230 sqrt(m1 m2) K3 / J(K3).
Settled: means over the last 50,000 of 100,000 acts (q2, K2 geometric), then over five seeds.
Run: python3 -I runs/cfk/cfk4.py | diff - runs/cfk/run4.txt  (about three minutes)."""
import numpy as np
TAU = 2 * np.pi; ACTS = 100000; M1 = M2 = 4; QCAP = 0.95
J = lambda K: 1 - np.sinc(1 / (2 * K)) ** 2
def snap(x, K): w = TAU / K; return np.round(x / w) * w
def own(true, comp, K):
    w = TAU / K; piv = (np.floor((comp % TAU) / w) + 0.5) * w
    s2 = np.floor(((true - piv) % TAU) / (w / 2)); return (s2 == 0) | (s2 == 2 * K - 1)
def nest(K1, K3, seed):
    q3 = J(K3); rng = np.random.default_rng(seed); lK2 = np.log2(16.0); lq2 = np.log2(0.1)
    sK, sq, wm = [], [], 0
    for n in range(ACTS):
        K2 = max(2, int(round(2 ** lK2))); q2 = 2 ** lq2
        t = rng.uniform(-np.pi / 3, np.pi / 3, (M2, M1)); h0 = rng.uniform(0, TAU)
        M = h0 + t.sum(1); C = h0 + snap(t, K1).sum(1)
        W = (np.floor((C % TAU) / (TAU / K2)) + 0.5) * (TAU / K2) + (C - C % TAU)
        hm = own(M, C, K2)
        lK2 += (np.sum(hm) * 0.25 * q2 / (1 - q2) - np.sum(~hm) * 0.25) / M2
        lK2 = min(max(lK2, 1.0), 16.0)
        tw = M.sum() - (M2 - 1) * h0; cw = W.sum() - (M2 - 1) * h0
        hw = bool(own(np.array([tw]), np.array([cw]), K3)[0])
        lq2 += -0.1 * q3 / (1 - q3) if hw else 0.1
        lq2 = min(max(lq2, np.log2(0.005)), np.log2(QCAP))
        if n >= ACTS // 2: sK.append(np.log2(K2)); sq.append(np.log2(q2)); wm += not hw
    return 2 ** np.mean(sq), 2 ** np.mean(sK), wm / (ACTS // 2)
c = 0.230 ** 2
def law(K1, K3):
    A = np.sqrt(M1 * M2) * K3 / K1; r = J(K3) / A
    return A, (c / np.sqrt(r * r - c) if r * r > c else None)
SWEEP = [(8, 400), (8, 480), (8, 520), (8, 640), (8, 720), (8, 1024), (16, 4000), (16, 5300)]
R = {}
print("CFK run 4: the parts' K swept across the bound; m1 = m2 = 4; means over five seeds")
print("K3  K1    side   | J(K3)    floor    whole misses  /J    /floor | q2 found  law    | K2 found")
for K3, K1 in SWEEP:
    bound = 0.230 * np.sqrt(M1 * M2) * K3 / J(K3); side = 'above' if K1 > bound else 'below'
    rs = [nest(K1, K3, 10 * K1 + K3 + s) for s in range(5)]
    q2 = np.mean([r[0] for r in rs]); K2 = np.mean([r[1] for r in rs]); wm = np.mean([r[2] for r in rs])
    A, lq = law(K1, K3); fl = 0.230 * A; R[(K3, K1)] = (side, wm, fl, J(K3), q2, lq)
    print(f"{K3:<4}{K1:<6}{side:<7}| {J(K3):.5f}  {fl:.5f}  {wm:.5f}     {wm / J(K3):5.2f}  {wm / fl:5.2f} | "
          f"{q2:7.4f}  {('%.3f' % lq) if lq else 'none':>6} | {K2:8.1f}")
print(f"\nbounds: K3 = 8, {0.230 * 4 * 8 / J(8):.1f}; K3 = 16, {0.230 * 4 * 16 / J(16):.1f} (ratio {(16 / J(16)) / (8 / J(8)):.2f})")
ab = [k for k, r in R.items() if r[0] == 'above']; be = [k for k, r in R.items() if r[0] == 'below']
v = {}
v['M1'] = all(abs(R[k][1] / R[k][3] - 1) <= 0.10 for k in ab)
v['M2'] = all(abs(R[k][1] / R[k][2] - 1) <= 0.15 and R[k][1] > R[k][3] for k in be)
v['M3'] = all(R[k][4] > 0.85 for k in be) and all(R[k][4] < 0.75 for k in ab)
v['M4'] = all(abs(R[k][4] / R[k][5] - 1) <= 0.25 for k in ((8, 720), (8, 1024)))
v['M5'] = abs(R[(16, 5300)][1] / R[(16, 5300)][3] - 1) <= 0.10 and R[(16, 4000)][1] > 1.05 * R[(16, 4000)][3] and \
    abs(R[(8, 640)][1] / R[(8, 640)][3] - 1) <= 0.10 and R[(8, 520)][1] > 1.05 * R[(8, 520)][3]
print("\nverdict: " + ", ".join(f"{k} {'held' if x else 'killed'}" for k, x in v.items()))
