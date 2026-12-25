"""SWB run 5: the there-and-back rule on the crane's long pendulum (plans/swb-plan.md, "Run 5"; Tom, 25 Dec 2026: "yes, run the crane test").
    python3 -W ignore -I runs/swb/run5.py sim crane.zip     made swings on the long pendulum's own clock; none of its angles is read
    python3 -W ignore -I runs/swb/run5.py run crane.zip     its 336 swings, against the plan's predictions
Run 4's, mended: the long pendulum has 8 or 9 crossings after the stop, so six reads (128 places) and not eight, begun in the first half of the
third crossing; and each way is scored on the swings it can be read on, waits set beforehand wanting a ninth crossing."""
import math, os, sys, zipfile
import numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run4, swb
from run4 import OFF, START, WAYS, rows, column
from swb import sums, kept
swb.READS = 6; BAND = [(8, 20), (3, 8)]; NEED = START + swb.READS                          # crossings a start wants
def cells(Z):
    import re; out = []
    for c in ('ZV_L2', 'SWF_L2'):
        res = {(r['shaper'], float(r['theta_target_deg']), float(r['l_ctrl_m'])): float(r['res_deg']) for r in rows(Z, f'results/{c}_cells.csv')}
        ends = {r['command_file'][:-4]: (float(r['move_end_s']), res[(r['shaper'], float(r['theta_target_deg']), float(r['l_ctrl_m']))]) for r in rows(Z, f'data/{c}/cells.csv')}
        for n in sorted(Z.namelist()):
            if n.startswith(run4.ROOT + f'data/{c}/runs/') and n.endswith('.csv'): stem = re.sub(r'_\d{14}\.csv$', '', n.split('/')[-1]); out.append((n, stem, *ends[stem]))
    return out
def beforehand(S, t, pace, N=None):
    """swb.beforehand with the waits a crossing and 1/(4N), N reads: 1/32 at eight, as there, and 1/24 at six."""
    N = N or swb.READS; i, u = S.where(t); lo, hi = int(4 * u) / 4, (int(4 * u) + 1) / 4
    for n in range(1, N):
        gone = n * (1 + 1 / (4 * N)); a = int(4 * S.where(t + gone * pace)[1]) / 4 - gone; a += round((lo + hi) / 2 - a - 0.125); l2, h2 = max(lo, a), min(hi, a + 0.25)
        if h2 > l2: lo, hi = l2, h2
    return (lo + hi) / 2
def one(job):
    t, x, seed = job; us = np.random.default_rng(seed).random(24) / 2; out = {}; i, n = START, swb.READS - 1; wide = 0; e = None
    if len(x) < 50 or np.ptp(x) < math.radians(5): return 0, out, None
    try:
        for o in OFF:
            for side in ((1, -1) if o else (1,)):
                S = run4.Load(t, x, side * o); wide = S.wide
                if wide < 3 or len(S.c) < NEED or np.ptp(S.D[:NEED - 1]) > 0.3 * np.median(S.D): return wide, {}, None      # too short, or a crossing missed by the finder
                if not o: y = S.D[:NEED - 1]; k = np.arange(len(y)); e = float(np.median((y[1:-1] - (y[:-2] + y[2:]) / 2) * (-1.0) ** k[1:-1]) / np.median(y) / 2 * S.sign[0]) * math.pi / 2
                for u in us:
                    s = S.c[i] + u * S.D[i]; back = (S.D[i - 1] + S.D[i - 2]) / 2; got = [kept(S, s, p)[0] for p in (S.D[i - 1], back, (S.c[i + n] - S.c[i]) / n)]
                    try: got.append(beforehand(S, s, back))
                    except IndexError: got.append(None)
                    out.setdefault(o, []).append((u, got))
    except (IndexError, ValueError): return wide, {}, None
    return wide, out, e
def table(R):
    T = {}
    for b in BAND:
        G = [r for r in R if r[1] and b[0] <= r[0] < b[1]]; T[(b, 'n')] = len(G); T[(b, 'n set')] = sum(any(g[3] is not None for _, g in r[1][0]) for r in G)
        if not G: continue
        e = [100 * r[2] for r in G]; T[(b, 'uneven')] = (float(np.median(np.abs(e))), float(np.median(e)))
        for o in OFF:
            q = [z for r in G for z in r[1][o]]; both = [z for z in q if z[1][3] is not None]
            for k, n in enumerate(WAYS): T[(b, o, n)] = sums([(u, g[k]) for u, g in q])
            if both: T[(b, o, 'back, where both')], T[(b, o, 'set beforehand')] = (sums([(u, g[k]) for u, g in both]) for k in (1, 3))
    return T
MISS = {(8, 20): (0.8, 4.5), (3, 8): (0.8, 5)}
def judge(T):
    A, B = WAYS[:2]; C, Q = 'back, where both', 'set beforehand'; m = lambda b, o, n, k=0: T[(b, OFF[o], n)][k]
    def both(f, n='n', B=BAND): return None if any(T[(b, n)] < 12 for b in B) else bool(all(f(b) for b in B))
    return {'U1': both(lambda b: m(b, 1, B) < 0.45 * m(b, 1, A)), 'U2': both(lambda b: m(b, 1, B) - m(b, 0, B) < 2.5 and m(b, 1, A) - m(b, 0, A) >= 4),
            'U3': both(lambda b: 4 <= m(b, 2, B) <= 7.5), 'U4': both(lambda b: MISS[b][0] <= m(b, 0, B) <= MISS[b][1] and m(b, 0, B) < 0.9 * m(b, 0, A)),
            'U5': both(lambda b: m(b, 0, C) < 0.8 * m(b, 0, Q), 'n set', BAND[1:])}
def show(T):
    f = lambda v: f'{np.median(v):5.2f}' + (f' ({min(v):.2f} to {max(v):.2f})' if len(v) > 1 else '')
    for b in BAND:
        print(f'{b[0]}-{b[1]} deg, {int(np.median([t[(b, "n")] for t in T]))} swings, {int(np.median([t[(b, "n set")] for t in T]))} with room for waits set beforehand')
        for o in OFF:
            print(f'  the line {"where the tops put it" if not o else "off by 1/%d of the width" % round(1 / o)}')
            for n in WAYS + ['back, where both', 'set beforehand']:
                v = [t[(b, o, n)] for t in T if (b, o, n) in t]
                if v: print(f'     {n:17s} miss {f([x[0] for x in v])}  bits held {int(np.median([x[1] for x in v]))}  first b right:', ' '.join(f'{r:.2f}' for r in np.median([x[2][:6] for x in v], 0)))
            print('     there and back over one crossing', f([t[(b, o, WAYS[1])][0] / t[(b, o, WAYS[0])][0] for t in T if (b, o, WAYS[0]) in t]))
        v = [t[(b, 'uneven')] for t in T if (b, 'uneven') in t]; print('  the line the crossings go by, off the tops\' in hundredths of the width: a swing', f([x[0] for x in v]), '; with its side', f([x[1] for x in v]))
def made(C, clocks, late, step, rng, loose, stop):
    """Each cell let go as wide as it was left; stop: anywhere in its swing, or with the middle just passed, as the short pendulum's were."""
    W = math.sqrt(9.81 / 0.32); cross = math.pi / W; at = {s: (r, 0.5 + (rng.random() if not stop else 0.12 * rng.random()), rng.random() < 0.5) for _, s, _, r in C}; h = 0.002; N = 3300; out = []
    A = np.array([math.radians(at[s][0]) * (1 + 0.05 * rng.standard_normal()) for _, s, _, _ in C]); z = run4.ZETA * (1 + 0.1 * rng.standard_normal(len(C))); th, w = A.copy(), np.zeros(len(C)); X = np.empty((N, len(C)))
    acc = lambda x, v: -W * W * np.sin(x) - 2 * z * W * v
    for i in range(N):
        X[i] = th; a1 = acc(th, w); a2 = acc(th + h / 2 * w, w + h / 2 * a1); a3 = acc(th + h / 2 * w + h * h / 4 * a1, w + h / 2 * a2); a4 = acc(th + h * w + h * h / 2 * a2, w + h * a3)
        th = th + h * w + h * h / 6 * (a1 + a2 + a3); w = w + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
    for j, ((_, s, _, _), t) in enumerate(zip(C, clocks)):
        true = np.polyval(np.polyfit(np.arange(len(t)), t, 1), np.arange(len(t))) if late else t
        if loose: true = true + loose * rng.standard_normal(len(t))
        x = np.interp(true - t[0] + at[s][1] * cross, np.arange(N) * h, X[:, j]) * (1 if at[s][2] else -1) + math.radians(step) * rng.uniform(-1, 1)
        out.append((t, np.round(x / math.radians(step)) * math.radians(step), int(rng.integers(1 << 30))))
    return out
if __name__ == '__main__':
    Z = zipfile.ZipFile(sys.argv[2]); C = cells(Z)
    with ProcessPoolExecutor(os.cpu_count()) as pool:
        if sys.argv[1] == 'sim':
            rng = np.random.default_rng(28); clocks = [(lambda t, e: t[t >= e + 0.15])(column(Z, n, 't_s')[:, 0], e) for n, _, e, _ in C]
            for name, late, step, loose in (('read when stamped, steps of 0.01 deg', 0, 0.01, 0), ('read on an even beat and stamped late, steps of 0.01 deg', 1, 0.01, 0), ('a clock loose by 12 ms besides, to see whether the predictions can fail', 1, 0.01, 0.012)):
                T = [table(list(pool.map(one, made(C, clocks, late, step, rng, loose, k % 2), chunksize=16))) for k in range(12 if not loose else 6)]; V = [judge(t) for t in T]
                print('====', name, f'; {len(T)} whole samples of {len(C)}, half of them stopped with the middle just passed'); show(T); print('   stand, killed, void:', {k: [sum(v[k] is w for v in V) for w in (True, False, None)] for k in V[0]})
        else:
            jobs = []
            for k, (n, _, e, _) in enumerate(C): t, x = column(Z, n, 't_s', 'pend_j1_deg').T; a = t >= e + 0.15; jobs.append((t[a], np.radians(x[a]), k))
            R = list(pool.map(one, jobs, chunksize=16)); T = table(R); print(len(C), 'swings of the long pendulum;', sum(r[0] >= 3 for r in R), 'of 3 degrees or more at the third crossing,', sum(bool(r[1]) for r in R), 'read')
            show([T]); [print(k, {True: 'stands', False: 'KILLED', None: 'void'}[v]) for k, v in judge(T).items()]
