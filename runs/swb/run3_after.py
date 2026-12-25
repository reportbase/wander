"""SWB run 3, looked at after the fact (plans/swb-plan.md, "Run 3, run"): no verdict changes by this.
    python3 -W ignore -I runs/swb/run3_after.py DIR
How firm each verdict is: the thirteen swings drawn afresh 400 times.  Where keeping pays and where it does not: swing by swing, by how far the
app's zero lies from the line on which the crossings are even; and the same swings read again from that line, which is known only from the whole
swing.  The split at a twentieth of the width is run 5's.  Half a minute."""
import os, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run3
from run3 import ONE, BACK, THREE, FIVE, BEFORE, WAYS, Swing, sums
def lean(S):
    D = S.D; n = np.arange(len(D)); s = S.sign[:-1]; return np.linalg.lstsq(np.c_[np.ones(len(D)), n, n * n, s], D, rcond=None)[0][3] / np.median(D) * 512
def even(t, x):
    """The line on which a crossing one way takes as long as one the other: tried at steps of a tenth of a degree, then between two."""
    o = np.arange(-2.5, 2.55, 0.1); v = np.array([lean(Swing(t, x - a)) for a in o]); k = np.flatnonzero(np.sign(v[:-1]) != np.sign(v[1:]))
    if not len(k): return None
    k = k[np.argmin(np.abs(o[k]))]; return o[k] + 0.1 * v[k] / (v[k] - v[k + 1])
def one(job):
    t, x, seed = job; o = even(t, x); S = Swing(t, x); w = np.median(S.top[S.top >= run3.LEAST]); return run3.one(job), o, w, run3.table(Swing(t, x - o), seed) if o is not None else None
def judged(a):
    G, picks = a; return [run3.judge(run3.whole([G[i] for i in p])) for p in picks]
if __name__ == '__main__':
    pool = ProcessPoolExecutor(os.cpu_count()); got = list(pool.map(one, [(*run3.load(os.path.join(sys.argv[1], n)), i) for i, n in enumerate(run3.TEST)]))
    G = [g[0] for g in got]; rng = np.random.default_rng(3); picks = [rng.integers(len(G), size=len(G)) for _ in range(400)]; V = [v for q in pool.map(judged, [(G, picks[k::8]) for k in range(8)]) for v in q]
    print('the thirteen drawn afresh 400 times, stands:', {k: sum(bool(v[k]) for v in V) for k in V[0]})
    lone = [run3.judge(run3.whole(G[:i] + G[i + 1:])) for i in range(len(G))]; print('one swing left out, killed without:', {k: [list(run3.TEST)[i] for i, v in enumerate(lone) if not v[k]] for k in lone[0]})
    print("\nby how far the app's zero is off the even line, in degrees and as a part of the width; the miss by one crossing, there and back, and by five there-and-backs kept and beforehand; then from the even line")
    f = lambda T: ' '.join(f'{sums(T[w])[0]:5.1f}' for w in (ONE, BACK, FIVE, BEFORE)) if T and T[ONE] else ' none'
    for n, (g, o, w, T) in sorted(zip(run3.TEST, got), key=lambda a: abs(a[1][1]) / a[1][2]): print(f'  {n:34s} {o:+.2f} deg, 1/{1 / abs(o / w):.0f} of {w:.1f}   {f(g[0])}   |  {f(T)}')
    part = lambda k, T: ', '.join(f'{w} {sums([r for t in T for r in t[w]])[0]:.1f} ({sums([r for t in T for r in t[w]])[1]} bits, first five {sums([r for t in T for r in t[w]])[2][4]:.2f})' for w in WAYS)
    q = [abs(o) / w for _, o, w, _ in got]
    for name, T in (('zero within 1/20 of the width', [g[0][0] for g, a in zip(got, q) if a < 1 / 20]), ('zero farther out', [g[0][0] for g, a in zip(got, q) if a >= 1 / 20]), ('all, from the even line', [g[3] for g in got])): print(f'{name}, {len(T)} swings:', part(0, T))
