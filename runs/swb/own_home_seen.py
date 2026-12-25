"""SWB, the reader's own middle on measured swings (plans/swb-plan.md, "The reader's own middle"; Tom, 25 Dec 2026: "yes, work it out").
    python3 -W ignore -I runs/swb/own_home_seen.py sim PEND            whole samples of thirteen made swings, run 3's own, noise from its two opened ones
    python3 -W ignore -I runs/swb/own_home_seen.py run PEND crane.zip   run 3's thirteen and run 5's crane, all opened before, so a check and no test
    python3 -W ignore -I runs/swb/own_home_seen.py long PEND            the 31.2 cm swing, which nobody here had opened, begun in down to 4 degrees
Everything used was had before the byte was begun: the last crossings, or the first ten."""
import hashlib, math, os, sys, zipfile
import numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run3, run5, swb
from own_home import kept, beforehand
from swb import sums
WAYS = ['kept, last there-and-back', 'the same, waits put right', 'kept, five there-and-backs', 'the same, waits put right ', 'the same, home put right', 'beforehand, five', 'beforehand, waits put right', 'beforehand, home put right']
def put(S):
    """Where home goes, once: a quarter of L - S after it goes into the long side, over the first ten crossings."""
    D = S.D[:10]; a, b = D[0::2].mean(), D[1::2].mean(); j = 0 if a > b else 1; return float(np.mean(np.interp(S.c[j:10:2] + abs(a - b) / 4, np.arange(len(S.x)), S.x)))
LONG = '31.2cm.txt', '483675c4fe8a9e4f09862548f0ae0e14'      # and the archive's md5
def off(S): return math.sin(math.pi / 2 * run3.uneven(S)[0] / 512)
def one(job):
    t, x, seed = job; swb.READS = 8; S = run3.Swing(t, x); M = run3.Swing(t, x - put(S)); out = {w: [] for w in WAYS}; rng = np.random.default_rng(seed)
    for i in range(10, min(len(S.D), len(M.D)) - 13):
        if S.top[i] < run3.LEAST: continue
        for u in rng.random(run3.STARTS):
            t = S.c[i] + u * S.D[i]; D = S.D[:i][::-1]; a, b = D[1], D[0]; A, B = D[1:10:2].mean(), D[0:10:2].mean(); p, P = (a + b) / 2, (A + B) / 2
            for w, g in zip(WAYS, (kept(S, t, p, p), kept(S, t, a, b), kept(S, t, P, P), kept(S, t, A, B), None, beforehand(S, t, P, P), beforehand(S, t, A, B))):
                if g is not None: out[w].append((u, g))
            t = M.c[i] + u * M.D[i]; P = (M.c[i] - M.c[i - 10]) / 10; out[WAYS[4]].append((u, kept(M, t, P, P))); out[WAYS[7]].append((u, beforehand(M, t, P, P)))
    return out, off(S), off(M)
def whole(got):
    T = {w: sums([r for g in got for r in g[0][w]]) for w in WAYS}; e = [[sums(g[0][w])[0] for w in WAYS] for g in got if len(g[0][WAYS[0]]) >= 6 * run3.STARTS]
    T['wins'] = [sum(a[k] < a[m] for a in e) for k, m in ((2, 5), (3, 6), (4, 7))] + [len(e)]; T['home'] = sum(g[2] <= 0.02 for g in got), sum(g[2] <= 0.05 for g in got), sum(g[1] <= 0.02 for g in got), len(got); return T
def crane(job):
    t, x, seed = job; swb.READS = 6; out = {}; wide = 0; us = np.random.default_rng(seed).random(24) / 2
    if len(x) < 50 or np.ptp(x) < math.radians(5): return 0, {}
    try:
        for o in run5.OFF:
            for side in ((1, -1) if o else (1,)):
                S = run5.run4.Load(t, x, side * o); wide = S.wide
                if wide < 3 or len(S.c) < run5.NEED or np.ptp(S.D[:run5.NEED - 1]) > 0.3 * np.median(S.D): return wide, {}
                a, b = S.D[0], S.D[1]; p = (a + b) / 2; out.setdefault(o, []).extend((u, [kept(S, S.c[2] + u * S.D[2], *q) for q in ((p, p), (a, b))]) for u in us)
    except (IndexError, ValueError): return wide, {}
    return wide, out
if __name__ == '__main__':
    mode, where = sys.argv[1:3]; f = lambda v, p=1: f'{np.median(v):.{p}f}' + (f' ({min(v):.{p}f} to {max(v):.{p}f})' if len(v) > 1 else '')
    if mode == 'long':
        n = os.path.join(where, LONG[0]); assert hashlib.md5(open(n, 'rb').read()).hexdigest() == LONG[1]; run3.LEAST = 4; t, x = run3.load(n); S = run3.Swing(t, x); g = one((t, x, 0)); q = len(g[0][WAYS[0]]) // run3.STARTS
        print(f'31.2 cm: {t[-1] - t[0]:.0f} s, {len(t)} readings, widest {S.top.max():.1f}, narrowest {S.top.min():.1f} deg, {len(S.D)} crossings, {q} to begin a byte in; home off by {100 * g[1]:.1f} hundredths of the width, once put right {100 * g[2]:.1f}')
        for w in WAYS: print(f'  {w:30s} miss {sums(g[0][w])[0]:.1f}   bits held {sums(g[0][w])[1]}')
        sys.exit()
    with ProcessPoolExecutor(os.cpu_count()) as pool:
        if mode == 'sim':
            run3.WHOLE = 12; seen = [(t, run3.left(t, x)) for t, x in (run3.load(os.path.join(where, n)) for n in run3.OPENED)]; jobs = [(t, x, j) for j, (t, x) in enumerate(run3.made(seen, np.random.default_rng(31)))]
            got = list(pool.map(one, jobs, chunksize=4)); T = [whole(got[13 * k:13 * k + 13]) for k in range(run3.WHOLE)]
        else: got = list(pool.map(one, [(*run3.load(os.path.join(where, n)), i) for i, n in enumerate(run3.TEST)])); T = [whole(got)]
        print(len(T), 'made samples of thirteen' if mode == 'sim' else "sample: run 3's thirteen, opened before")
        for w in WAYS: print(f'  {w:30s} miss {f([t[w][0] for t in T])}   bits held {f([t[w][1] for t in T], 0)}')
        for k, n in enumerate(('pace alone', 'waits put right', 'home put right')): print(f'  keeping misses less than waits set beforehand, {n}: {f([t["wins"][k] for t in T], 0)} of {f([t["wins"][3] for t in T], 0)}')
        print(f'  home within a fiftieth of the width: at first {f([t["home"][2] for t in T], 0)}, put right {f([t["home"][0] for t in T], 0)}, and within a twentieth {f([t["home"][1] for t in T], 0)}, of 13')
        if mode == 'run':
            print('  swing by swing, home off at first and once put right, hundredths of the width; kept against beforehand, pace alone, waits put right, home put right')
            for n, g in zip(run3.TEST, got): m = [sums(g[0][w])[0] for w in WAYS]; print(f'    {100 * g[1]:5.1f} {100 * g[2]:5.1f}   {m[2]:5.1f} {m[5]:5.1f}   {m[3]:5.1f} {m[6]:5.1f}   {m[4]:5.1f} {m[7]:5.1f}   {n[:-4]}')
            Z = zipfile.ZipFile(sys.argv[3]); jobs = []
            for k, (n, _, e, _) in enumerate(run5.cells(Z)): t, x = run5.column(Z, n, 't_s', 'pend_j1_deg').T; a = t >= e + 0.15; jobs.append((t[a], np.radians(x[a]), k))
            R = list(pool.map(crane, jobs, chunksize=16)); print("run 5's crane, opened before, six reads, by the last there-and-back: pace alone, waits put right")
            for lo, hi in run5.BAND:
                G = [r[1] for r in R if r[1] and lo <= r[0] < hi]
                for o in run5.OFF: q = [z for g in G for z in g[o]]; a, b = (sums([(u, v[k]) for u, v in q]) for k in (0, 1)); print(f'    {lo}-{hi} deg, {len(G)} swings, line off by {o:.2f}: {a[0]:.1f} (bits {a[1]}), {b[0]:.1f} (bits {b[1]})')
