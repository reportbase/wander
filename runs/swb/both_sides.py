"""SWB, what is got out of the last few crossings, on the swings of runs 1, 2 and 3 (plans/swb-plan.md, "Four readers"; essay 68).
    python3 -W ignore -I runs/swb/both_sides.py THIRTY WIDE.csv PEND
THIRTY is run 2's folder, WIDE.csv run 1's recording B as extract.py writes it, PEND run 3's folder.  All were read before, so this is a
look and no test.  The reader has its last crossings and nothing else.  It can go by the last one, or by the last two halved, or keep the
two apart, one for each side of home.
  Expected, written before it was run: apart does best where home is off and little is lost (still air, and the wide swing's end), and no
better, or worse, where the swing dies down fast, a side's own last time being older news than the last crossing.  Half wrong: on the
thirty, and at the wide swing's end, it is the same as the two halved.
  Then a fourth was added: apart, and each round to change as the last one changed from the one before, which takes four crossings.
  Expected, again before it was run: it helps where the swing dies down fast, past 45 degrees most, and costs a little in still air, where
the change is small beside the unevenness it is told through.  It did help there, but most from 45 degrees to 20; and in still air it cost
the narrow swings and helped the wider ones."""
import math, os, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run2, run3, swb, own_home
from own_home import kept, beforehand
from swb import sums
WAYS = ['the later one', 'the two halved', 'the two apart', 'apart, changing', 'beforehand, halved', 'beforehand, apart', 'beforehand, changing']; even = own_home.clock
def changing(a, b, r, way, S, t):
    """way, with the round's two crossings a and b long as it begins and each round r times the one before."""
    def clock(a, b, tau): n = math.floor(tau); return sum((b if k % 2 else a) * r ** (k // 2) for k in range(n)) + (tau - n) * (b if n % 2 else a) * r ** (n // 2)
    own_home.clock = clock
    try: return way(S, t, a, b)
    finally: own_home.clock = even
def one(job):
    S, bands, seed, first = job; rng = np.random.default_rng(seed); out = {}
    for i in range(first, len(S.D) - 13):
        w = next((w for w in bands if w[0] <= S.top[i] < w[1]), None)
        if w is None: continue
        a, b = S.D[i - 2], S.D[i - 1]; p = (a + b) / 2; r = (a + b) / (S.D[i - 4] + S.D[i - 3])       # a is of the side the byte begins on, b of the other
        for u in rng.random(24):
            t = S.c[i] + u * S.D[i]; out.setdefault(w, []).append((u, [kept(S, t, *q) for q in ((b, b), (p, p), (a, b))] + [changing(a * r, b * r, r, kept, S, t)] + [beforehand(S, t, *q) for q in ((p, p), (a, b))] + [changing(a * r, b * r, r, beforehand, S, t)]))
    return out
def show(name, rows):
    v = [sums([(u, g[k]) for u, g in rows]) for k in range(7)]; print(f'  {name:28s}{len(rows):6d}   ' + '   '.join(f'{m:5.1f} ({h})' for m, h, _ in v) + '      ' + ' '.join(f'{r[7]:.2f}' for _, _, r in v))
if __name__ == '__main__':
    keys = [(L, C, t) for L in range(1, 6) for C in (1, 2, 3) for t in (2, 3)]; jobs = [(run2.Swing(run2.load(sys.argv[1], *k)), run2.BAND, n, 4) for n, k in enumerate(keys)]
    d = np.loadtxt(sys.argv[2], delimiter=',', skiprows=1); jobs.append((swb.Swing(d[:, 1]), swb.BANDS, 99, 4))
    jobs += [(run3.Swing(*run3.load(os.path.join(sys.argv[3], n))), [(run3.LEAST, 90)], 200 + k, 10) for k, n in enumerate(run3.TEST)]
    with ProcessPoolExecutor(os.cpu_count()) as p: got = list(p.map(one, jobs))
    print('the miss in places of 512 (bits held of 8), eight reads.   bytes   ' + '   '.join(WAYS) + '      the whole byte right, the same seven')
    for w in run2.BAND:
        for c in range(3): show(f'{w[0]}-{w[1]} deg, {run2.AIR[c]}', [r for g, k in zip(got, keys) if k[1] == c + 1 for r in g.get(w, [])])
    for w in swb.BANDS: show(f'the wide one, {w[0]}-{w[1]} deg', got[30].get(w, []))
    show('the thirteen, by a camera', [r for g in got[31:] for v in g.values() for r in v])
    n = [[sums([(u, g[k]) for rows in G.values() for u, g in rows])[0] for k in range(7)] for G in got[:30]]
    print('of the thirty, swings on which keeping misses less than waits set beforehand:', ', '.join(f'{name} {sum(m[a] < m[b] for m in n)}' for name, a, b in (('the later one', 0, 4), ('halved', 1, 4), ('apart', 2, 5), ('changing', 3, 6))))
