"""What could give home a like push toward the thing at each read, and keep it (plans/what-pushes.md).
Home is held by rubbing (R1859): the distance gone is as the square of the push. Streams made for it, no evidence about
the world. A wall: what arrives stays on the side it came to, so the side is told by the wall itself."""
import numpy as np
from multiprocessing import Pool
class Rub:
    def __init__(s, P, R): s.r = (np.arange(2 * R) + .5) / 2; s.u = np.zeros(P); s.p = np.zeros((P, 2 * R))
    def at(s, u): new = np.clip(s.p, u[:, None] - s.r, u[:, None] + s.r); return new, new.sum(1)
    def to(s, u): s.p, x = s.at(u); s.u = u; return x
def run(kind, sig, k=0., P=100, T=1200, seed=5, L=np.inf):
    """wall: a push of one kept for each arrival, the share k of all that is kept lost each read; spring: the wall's going
    back-presses by k for each step gone; sheet: each arrival stays where it fell and pulls alike from any distance, till k reads old"""
    r = np.random.default_rng(seed); y = np.zeros(P); x = np.zeros(P); U = np.zeros(P)
    g = Rub(P, int(40 + 4 * np.sqrt(sig) * T ** .25)); laid = []; out = []
    for t in range(T):
        y = y + sig * r.normal(size=P)
        if L < np.inf: y = np.where(np.abs(y) > L, np.sign(y) * 2 * L - y, y)
        if t > T // 4: out.append(np.mean((y - x) ** 2))
        U = (1 - k) * U + np.sign(y - x) if kind == 'wall' else U + np.sign(y - x)
        if kind == 'wall': x = g.to(U); continue
        if kind == 'sheet':
            laid = (laid + [y])[-int(k):]; S = np.array(laid); F = lambda x: np.sign(S - x).sum(0)
        else: F = lambda x: U - k * x
        a = np.minimum(g.u, F(x)); b = np.maximum(g.u, F(x))
        for _ in range(14):
            m = (a + b) / 2; up = F(g.at(m)[1]) > m; a = np.where(up, m, a); b = np.where(up, b, m)
        x = g.to((a + b) / 2)
    return np.sqrt(np.mean(out)) / sig
if __name__ == '__main__':
    S = (1, 4, 16, 64); jobs = [('Kept for good', 'kept', 'wall', 0, 0)]
    jobs += [('Part of what is kept lost each read; the thing stays within a quarter of the farthest home can go, 1/k^2', f'lost {k}, within {.25 / k ** 2:.0f}', 'wall', k, .25 / k ** 2) for k in (.003, .01, .03, .1)]
    jobs += [('The wall presses back as it goes', f'back by {k} a step', 'spring', k, 0) for k in (.001, .01, .1, 1)]
    jobs += [('Each arrival stays where it fell and pulls alike from any distance', f'the last {k}', 'sheet', k, 0) for k in (1, 3, 10, 30, 100, 1200)]
    with Pool(4) as pool: got = pool.starmap(run, [(j[2], s, j[3], 100, 1200, 5, j[4] or np.inf) for j in jobs for s in S], chunksize=1)
    print('Off before a read, in spreads of the move, at a spread of', S); head = ''
    for i, j in enumerate(jobs):
        if j[0] != head: head = j[0]; print(head)
        print(f'  {j[1]:28s}' + ''.join(f'{v:8.2f}' for v in got[4 * i:4 * i + 4]))
