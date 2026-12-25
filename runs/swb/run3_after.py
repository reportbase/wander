"""SWB run 3, looked at after the fact (plans/swb-plan.md, "Run 3, run"): no verdict changes by this.
    python3 -W ignore -I runs/swb/run3_after.py DIR
Swing by swing, how far home was from the line the crossings go by, as a part of how wide it swings, against what keeping wins or loses there;
the same for the line half way between the tops; then the thirteen drawn afresh 300 times, and each left out once.  Half a minute."""
import math, os, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run3
from run3 import ONE, BACK, FIVE, BEFORE, STARTS, TEST, sums
part = lambda places: math.sin(math.pi / 2 * places / 512)      # a crossing long by that many places of 512: the line is off by this part of the width to a side
def judged(a):
    got, picks = a; return [(run3.judge(w), run3.ratios(w)) for w in (run3.whole([got[i] for i in p]) for p in picks)]
if __name__ == '__main__':
    with ProcessPoolExecutor(os.cpu_count()) as pool:
        got = list(pool.map(run3.one, [(*run3.load(os.path.join(sys.argv[1], n)), i) for i, n in enumerate(TEST)])); n = len(got); L = []
        for f, g in zip(TEST, got): L.append((part(g[5]), part(g[7]), len(g[0][ONE]) // STARTS, *(sums(g[0][w])[0] for w in (BACK, FIVE, BEFORE)), f))
        print("off the crossings' line, hundredths of the width to a side: home, half way between the tops; crossings begun in; miss there and back, by five kept, by five beforehand")
        for a in sorted(L): print(f'  {100 * a[0]:5.1f} {100 * a[1]:5.1f} {a[2]:4d}   {a[3]:5.1f} {a[4]:5.1f} {a[5]:5.1f}   {"keeping misses less" if a[4] < a[5] else "waits set beforehand miss less":31s} {a[6][:-4]}')
        for name, lo, hi in (('home within a twentieth', 0, 0.05), ('home farther out', 0.05, 1)):
            q = [g for g in got if lo <= part(g[5]) < hi]; k, b = (sums([r for g in q for r in g[0][w]]) for w in (FIVE, BEFORE)); print(f'{name}: {len(q)} swings, by five there-and-backs kept {k[0]:.1f} (bits {k[1]}), beforehand {b[0]:.1f} (bits {b[1]})')
        rng = np.random.default_rng(3); picks = [list(rng.integers(n, size=n)) for _ in range(300)]; V = [v for q in pool.map(judged, [(got, picks[k::8]) for k in range(8)]) for v in q]
        print('the thirteen drawn afresh, 300 times; stands in:', {k: sum(bool(v[0][k]) for v in V) for k in V[0][0]})
        for k in list(V[0][1])[:5]: print(f'  {k}: {np.quantile([v[1][k] for v in V], .05):.2f} to {np.quantile([v[1][k] for v in V], .95):.2f}')
        V = judged((got, [[i for i in range(n) if i != j] for j in range(n)])); print('each left out once; stands in, of 13:', {k: sum(bool(v[0][k]) for v in V) for k in V[0][0]})
