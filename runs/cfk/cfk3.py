"""CFK run 3: a nest with no chosen number (plans/cfk-plan.md; predictions committed first, 88275d3).
Run 2's nest (cfk2.py) with the whole's criterion its own J: q3 = J(K3) = 1 - sinc^2(pi/2K3). Parts m1 turns kept at K1;
middles kept at K2, moved by the middles' own counts at q2; the whole of m2 middles kept at K3; the whole's cycle moves
q2 by its own count at q3. Settled: means over the last 50,000 of 100,000 acts (q2, K2 geometric), then over five seeds.
Run: python3 -I runs/cfk/cfk3.py | diff - runs/cfk/run3.txt  (about two minutes)."""
import numpy as np
TAU = 2 * np.pi; ACTS = 100000
J = lambda K: 1 - np.sinc(1 / (2 * K)) ** 2
def snap(x, K): w = TAU / K; return np.round(x / w) * w
def own(true, comp, K):
    w = TAU / K; piv = (np.floor((comp % TAU) / w) + 0.5) * w
    s2 = np.floor(((true - piv) % TAU) / (w / 2)); return (s2 == 0) | (s2 == 2 * K - 1)
def nest(K1, m1, m2, K3, seed):
    q3 = J(K3); rng = np.random.default_rng(seed); lK2 = np.log2(16.0); lq2 = np.log2(0.1)
    sK, sq, wm = [], [], 0
    for n in range(ACTS):
        K2 = max(2, int(round(2 ** lK2))); q2 = 2 ** lq2
        t = rng.uniform(-np.pi / 3, np.pi / 3, (m2, m1)); h0 = rng.uniform(0, TAU)
        M = h0 + t.sum(1); C = h0 + snap(t, K1).sum(1)
        W = (np.floor((C % TAU) / (TAU / K2)) + 0.5) * (TAU / K2) + (C - C % TAU)
        hm = own(M, C, K2)
        lK2 += (np.sum(hm) * 0.25 * q2 / (1 - q2) - np.sum(~hm) * 0.25) / m2
        lK2 = min(max(lK2, 1.0), 16.0)
        tw = M.sum() - (m2 - 1) * h0; cw = W.sum() - (m2 - 1) * h0
        hw = bool(own(np.array([tw]), np.array([cw]), K3)[0])
        lq2 += -0.1 * q3 / (1 - q3) if hw else 0.1
        lq2 = min(max(lq2, np.log2(0.005)), np.log2(0.5))
        if n >= ACTS // 2: sK.append(np.log2(K2)); sq.append(np.log2(q2)); wm += not hw
    return 2 ** np.mean(sq), 2 ** np.mean(sK), wm / (ACTS // 2)
c = 0.230 ** 2
def pred(K1, m1, m2, K3):
    A = np.sqrt(m1 * m2) * K3 / K1; r = J(K3) / A
    return c / np.sqrt(r * r - c) if r * r > c else None
NESTS = {'a': (1024, 4, 4, 8), 'b': (2048, 16, 4, 8), 'c': (512, 4, 4, 8), 'd': (8192, 4, 4, 16)}
R = {}
print("CFK run 3: the whole's criterion its own J(K3), the middles' handed down; means over five seeds")
print("nest  K1    m1  m2  K3  | J(K3)    whole misses ratio | q2 found  predicted  ratio | K2 found  predicted")
for name, (K1, m1, m2, K3) in NESTS.items():
    rs = [nest(K1, m1, m2, K3, 1000 * ord(name) + s) for s in range(5)]
    q2 = np.mean([r[0] for r in rs]); K2 = np.mean([r[1] for r in rs]); wm = np.mean([r[2] for r in rs]); p = pred(K1, m1, m2, K3)
    R[name] = (q2, K2, wm, p, J(K3))
    pk = p * K1 / (0.230 * np.sqrt(m1)) if p else None
    print(f"{name:<6}{K1:<6}{m1:<4}{m2:<4}{K3:<4}| {J(K3):.5f}  {wm:.5f}  {wm / J(K3):5.2f} | {q2:8.4f}  "
          f"{('%.4f' % p) if p else 'none':>9}  {('%.3f' % (q2 / p)) if p else '–':>5} | {K2:8.1f}  {('%.1f' % pk) if pk else '–':>9}")
v = {}
v['L1'] = all(abs(R[n][2] / R[n][4] - 1) <= 0.15 for n in 'abd')
v['L2'] = all(abs(R[n][0] / R[n][3] - 1) <= 0.25 for n in 'abd')
v['L3'] = abs(R['a'][0] / R['b'][0] - 1) <= 0.15
v['L4'] = abs(R['d'][0] / R['a'][0] - 1) <= 0.15
v['L5'] = R['c'][0] > 0.45 and R['c'][2] >= 3 * R['c'][4]
print("\nverdict: " + ", ".join(f"{k} {'held' if x else 'killed'}" for k, x in v.items()))
