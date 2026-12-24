"""CFK run 2: the criterion handed down a nest of cycles (plans/cfk-plan.md; predictions committed first, d6b1db3).
Parts: m1 turns kept at K1 (fixed). Middles: m1 parts composed, kept at K2. Whole: m2 middles' kept values composed,
kept at K3 = 8 (fixed), criterion q3 chosen. Each count is the cycle's own: the leftover read at twice the K about the
kept middle, by home or not. The middles' cycle moves K2 by the middles' counts (coarser after a miss, q2/(1 - q2) of a
step finer after a hold); the whole's cycle moves q2 by the whole's count (up after a miss, q3/(1 - q3) of a step down
after a hold). Settled: means over the last 10,000 of 20,000 acts (q2, K2 geometric), then over five seeds.
Run: python3 -I runs/cfk/cfk2.py | diff - runs/cfk/run2.txt  (about a minute)."""
import numpy as np
TAU = 2 * np.pi; ACTS = 20000; K3 = 8
def snap(x, K): w = TAU / K; return np.round(x / w) * w                       # kept at its slot's middle
def own(true, comp, K):                                                     # the cycle's own count: a hold?
    w = TAU / K; piv = (np.floor((comp % TAU) / w) + 0.5) * w
    s2 = np.floor(((true - piv) % TAU) / (w / 2)); return (s2 == 0) | (s2 == 2 * K - 1)
def nest(K1, m1, m2, q3, seed):
    rng = np.random.default_rng(seed); lK2 = np.log2(16.0); lq2 = np.log2(0.1)
    sK, sq, wm = [], [], 0
    for n in range(ACTS):
        K2 = max(2, int(round(2 ** lK2))); q2 = 2 ** lq2
        t = rng.uniform(-np.pi / 3, np.pi / 3, (m2, m1)); h0 = rng.uniform(0, TAU)
        M = h0 + t.sum(1); C = h0 + snap(t, K1).sum(1)                       # each middle: true, composed of kept parts
        W = (np.floor((C % TAU) / (TAU / K2)) + 0.5) * (TAU / K2) + (C - C % TAU)   # each middle kept at K2
        hm = own(M, C, K2)                                                   # the middles' own counts
        lK2 += (np.sum(hm) * 0.25 * q2 / (1 - q2) - np.sum(~hm) * 0.25) / m2
        lK2 = min(max(lK2, 1.0), 16.0)
        tw = M.sum() - (m2 - 1) * h0; cw = W.sum() - (m2 - 1) * h0           # the whole, true and composed of kept middles
        hw = bool(own(np.array([tw]), np.array([cw]), K3)[0])
        lq2 += -0.1 * q3 / (1 - q3) if hw else 0.1
        lq2 = min(max(lq2, np.log2(0.005)), np.log2(0.5))
        if n >= ACTS // 2: sK.append(np.log2(K2)); sq.append(np.log2(q2)); wm += not hw
    return 2 ** np.mean(sq), 2 ** np.mean(sK), wm / (ACTS // 2)
c = 0.230 ** 2
pred = lambda K1, m1, m2, q3: (lambda A: c / np.sqrt((q3 / A) ** 2 - c) if (q3 / A) ** 2 > c else None)(np.sqrt(m1 * m2) * K3 / K1)
NESTS = {'a': (256, 16, 4), 'b': (256, 4, 16), 'c': (256, 4, 4), 'd': (64, 16, 16)}
R = {}
print("CFK run 2: the middles' criterion q2 found from the whole's count; K3 = 8; means over five seeds")
print("nest  K1   m1  m2  q3    | whole misses | q2 found  predicted  ratio | K2 found")
for name, (K1, m1, m2) in NESTS.items():
    for q3 in (0.2, 0.1):
        rs = [nest(K1, m1, m2, q3, 1000 * ord(name) + int(100 * q3) + s) for s in range(5)]
        q2 = np.mean([r[0] for r in rs]); K2 = np.mean([r[1] for r in rs]); wm = np.mean([r[2] for r in rs]); p = pred(K1, m1, m2, q3)
        R[(name, q3)] = (q2, K2, wm, p)
        print(f"{name:<6}{K1:<5}{m1:<4}{m2:<4}{q3:<6}|  {wm:10.3f}  | {q2:8.4f}  {('%.4f' % p) if p else 'none':>9}  {('%.3f' % (q2 / p)) if p else '–':>5} | {K2:7.1f}")
v = {}
v['G1'] = all(abs(R[(n, q)][2] - q) <= 0.02 for n in 'abc' for q in (0.2, 0.1))
v['G2'] = all(abs(R[(n, q)][0] / R[(n, q)][3] - 1) <= 0.25 for n in 'abc' for q in (0.2, 0.1))
v['G3'] = all(abs(R[('a', q)][0] / R[('b', q)][0] - 1) <= 0.15 for q in (0.2, 0.1))
v['G4'] = all(R[(n, 0.1)][0] > R[(n, 0.2)][0] for n in 'abc')
v['G5'] = all(R[('d', q)][0] > 0.45 and R[('d', q)][2] >= 0.3 for q in (0.2, 0.1))
print("\nverdict: " + ", ".join(f"{k} {'held' if x else 'killed'}" for k, x in v.items()))
