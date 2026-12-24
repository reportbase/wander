"""TEK run 1: a K with two ways to fail, drawn and not worked out (plans/tek-plan.md; numbers first in predict.txt).
Parts even on the ring, each read laid about any home. Run: python3 -I runs/tek/tek.py"""
from multiprocessing import Pool
import numpy as np
KW, Q, N = 8, 0.2, 2000
def misses(r, K, m, s, n):      # for each K (one a row), n acts: did the whole miss, did a part read again miss
    K = K[:, None].astype(float); w = np.zeros((len(K), n)); e = np.zeros((len(K), n))
    for _ in range(m):
        x, home = r.random((len(K), n)), r.random((len(K), n))
        kept = (np.floor((x-home)*K) + .5)/K + home; w += x; e += kept
    coarse = np.floor(w*KW) % KW != np.floor(e*KW) % KW
    a = np.floor((x - home + s*r.standard_normal(x.shape))*K) % K; b = np.floor((x - home + s*r.standard_normal(x.shape))*K) % K
    return coarse, a != b
def each(job):
    m, legs, seed = job; r = np.random.default_rng(seed); K = np.full(200, 30); out = []
    for s in legs:
        tot = []
        for t in range(16000):
            c, f = misses(r, K, m, s, 1); K = np.maximum(2, K + c[:, 0] - f[:, 0].astype(int))
            if t >= 4000: tot.append(K.mean())
        out.append(np.mean(tot))
    return out
def often(job):
    starts, m, legs, seed = job; r = np.random.default_rng(seed); K = np.repeat(starts, 12); out = []
    for s, b in legs:
        for _ in range(b):
            c, f = misses(r, K, m, s, N); K = np.maximum(2, K + (c.mean(1) > Q) - (f.mean(1) > Q).astype(int))
        out.append(K.reshape(-1, 12).mean(1))
    return out
def worse(job):
    m, Ks, seed = job; r = np.random.default_rng(seed); c = f = 0
    for _ in range(20): a, b = misses(r, np.array(Ks), m, .002, 5000); c = c + a.mean(1)/20; f = f + b.mean(1)/20
    return c, f
if __name__ == '__main__':
    with Pool(4) as p:
        J = [(4, [.008]), (4, [.002]), (4, [.0005]), (1, [.002]), (16, [.002]), (64, [.002]), (4, [.002, .006, .002])]
        e = p.map_async(each, [(m, l, 10+i) for i, (m, l) in enumerate(J)], 1)
        o2 = p.map_async(often, [([k], 4, [(.002, 300)], 30+k) for k in (6, 12, 30, 45, 60, 80, 120)], 1)
        o3 = p.map_async(often, [([60], 4, [(.002, 100), (.006, 100), (.002, 100)], 50)])
        g = range(40, 161, 8); w = p.map_async(worse, [(46, [74], 60), (184, [105], 61), (46, g, 62), (184, g, 63)], 1)
        e, o2, o3, w = e.get(), o2.get(), o3.get(), w.get()
    print("T1 'each':", [(m, l[0], round(float(x[0]), 2)) for (m, l), x in zip(J[:6], e)])
    print("T2 'often' from 6, 12, 30, 45, 60, 80, 120:", [round(float(x[0][0]), 1) for x in o2])
    print("T3 'often':", [round(float(x[0]), 1) for x in o3[0]], " 'each':", [round(float(x), 1) for x in e[6]])
    for m, (c, f) in zip((46, 184), w[:2]): print(f'T4 {m} parts where they meet: whole {c[0]:.4f}, part {f[0]:.4f}')
    for m, (c, f) in zip((46, 184), w[2:]): print(f'   {m} parts, K 40 to 160 by 8, both under a fifth at:', [k for k, a, b in zip(g, c, f) if max(a, b) < Q])
