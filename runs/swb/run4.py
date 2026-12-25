"""SWB run 4: the there-and-back rule, put to a load under a crane (plans/swb-plan.md, "Run 4"; Tom, 25 Dec 2026: "yes, run the crane test").
    python3 -I runs/swb/run4.py sim crane.zip     made swings on the set's own clock, let go as wide as its results say; no angle is read
    python3 -I runs/swb/run4.py run crane.zip     the measured swings of the short pendulum, against the plan's predictions
crane.zip is DFOR_damped_crane_data.zip of doi 10.5281/zenodo.23877854 (AlSaibie, Alfares, Alhazza; CC BY 4.0).  The byte's reads are swb.py's
own, untouched.  After the crane stops there are 5.2 s, 10 or 11 crossings, so a swing has room for one byte: two crossings to time it
by, and eight reads from the third on.  The angle is read about 50 times a second at uneven times, so times are the stamps, in seconds."""
import csv, io, math, os, re, sys, zipfile
import numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import swb
from swb import sums, swings, middle, wrap
ROOT = 'DFOR_damped_crane_data/'; L, G, ZETA = 0.22, 9.81, 0.011                # the set's own notes
BAND = [(20, 60), (8, 20), (3, 8)]; OFF = [0, 1 / 50, 1 / 20]                    # widths in degrees; how far off the line is put on purpose, as a part of the width
WAYS = ['one crossing', 'there and back', 'told afterward']; START = 2; WHOLE = 24

class Load:
    """A swing after the crane stops: its middle half way between its tops, as in runs 1 and 2, or put off that on purpose."""
    def __init__(self, t, x, off=0.0):
        self.t = t; x = x - (x.max() + x.min()) / 2; x = x - middle(x); a, b, s = swings(x); w = np.array([np.abs(x[i:j + 1]).max() for i, j in zip(a, b)])
        self.c, self.sign, self.top = self.cross(x); self.wide = np.degrees(self.top[START]) if len(self.c) > START else 0.0
        if off and self.wide: x = x - off * math.radians(self.wide); self.c, self.sign, _ = self.cross(x)
        self.x = x; self.D = np.diff(self.c)
    def cross(self, x):
        a, b, s = swings(x); c, sign, top = [], [], []
        for j in range(1, len(a)):
            lo, hi = b[j - 1], a[j]; i = lo + int(np.argmin(np.abs(x[lo:hi + 1]))); W = 2
            if i < W or i + W >= len(x): continue
            k = slice(i - W, i + W + 1); p = np.polyfit(self.t[k] - self.t[i], x[k], 1); c.append(self.t[i] - p[1] / p[0]); sign.append(s[j]); top.append(np.abs(x[a[j]:b[j] + 1]).max())
        return np.array(c), sign, top
    def where(self, t):
        i = int(np.searchsorted(self.c, t, 'right')) - 1
        if i < 0 or i >= len(self.D): raise IndexError
        return i, (t - self.c[i]) / self.D[i]
    def past(self, t, i, m):
        if t > self.t[-1]: raise IndexError
        return float(np.interp(t, self.t, self.x)) * self.sign[i] * (1 - 2 * (m % 2)) > 0

def byte(S, u):
    """One start at u of the third crossing: the place named by each pace, and by waits set beforehand on the there-and-back."""
    i = START; t = S.c[i] + u * S.D[i]; pace = [S.D[i - 1], (S.D[i - 1] + S.D[i - 2]) / 2, (S.c[i + 7] - S.c[i]) / 7]
    return [swb.kept(S, t, p)[0] for p in pace] + [swb.beforehand(S, t, pace[1])]

def one(job):
    t, x, seed = job; rng = np.random.default_rng(seed); out = {}; us = rng.random(24); wide = 0; uneven = None
    if x.max() - x.min() < math.radians(5): return 0, {}, None                                # never 3 degrees wide: no width of the plan's
    for o in OFF:
        for side in ((1, -1) if o else (1,)):
            try: S = Load(t, x, side * o)
            except (IndexError, ValueError, np.linalg.LinAlgError): return 0, {}, None
            wide = S.wide
            if wide < BAND[-1][0] or len(S.c) < START + 8: return wide, {}, None
            if not o: n = np.arange(9); y = S.D[:9]; uneven = float(np.median((y[1:-1] - (y[:-2] + y[2:]) / 2) * (-1.0) ** n[1:len(y) - 1]) / np.median(y) / 2 * S.sign[0])      # long one way and short the other, as a part of a crossing
            for u in us:
                try: got = byte(S, u)
                except IndexError: continue                                                   # the recording ends before the last read
                out.setdefault(o, []).append((u, got, S.sign[START] * side))
    return wide, out, uneven

def table(R):
    """By width and by how far off the line was put: the miss, the bits held, and the bits right, by each way."""
    out = {}
    for b in BAND:
        for o in OFF:
            rows = [r for w, g, _ in R if b[0] <= w < b[1] for r in g.get(o, [])]
            if len(rows) < 100: continue
            for k, n in enumerate(WAYS + ['set beforehand']): out[(b, o, n)] = sums([(u, g[k]) for u, g, _ in rows])
            out[(b, o, 'n')] = (sum(1 for w, g, _ in R if b[0] <= w < b[1] and o in g), len(rows))
        e = [e * math.pi / 2 for w, g, e in R if b[0] <= w < b[1] and g]; out[(b, 'uneven')] = (float(np.median(np.abs(e))), float(np.median(e))) if e else None
    return out
def show(T):
    """T a list of tables: one for the measured, many whole samples for the made."""
    f = lambda v: f'{np.median(v):6.2f}' + (f' ({min(v):.2f} to {max(v):.2f})' if len(v) > 1 else '')
    for b in BAND:
        for o in OFF:
            v = [t for t in T if (b, o, 'n') in t]
            if not v: continue
            print(f'{b[0]}-{b[1]} deg, the line {"where the tops put it" if not o else "off by 1/%d of the width" % round(1 / o)}: {int(np.median([t[(b, o, "n")][0] for t in v]))} swings')
            for n in WAYS + ['set beforehand']: print(f'   {n:15s} miss {f([t[(b, o, n)][0] for t in v])}  bits held {f([t[(b, o, n)][1] for t in v])[:6].strip()}  first b right:', ' '.join(f'{r:.2f}' for r in np.median([t[(b, o, n)][2] for t in v], 0)))
            print(f'   there and back over one crossing {f([t[(b, o, WAYS[1])][0] / t[(b, o, WAYS[0])][0] for t in v])}')
        v = [t[(b, 'uneven')] for t in T if t.get((b, 'uneven')) is not None]
        if v: print(f'   the line the crossings go by is off the tops\' by {f([100 * e[0] for e in v])} hundredths of the width, a swing; taken together, with its side, {f([100 * e[1] for e in v])}')

def judge(T):
    """The plan's predictions: True (stands), False (KILLED), None (void, a width with fewer than 12 swings)."""
    W, N = BAND[0], BAND[1:]; A, B, _, Q = WAYS + ['set beforehand']; ok = lambda b: T.get((b, OFF[2], 'n'), (0,))[0] >= 12 and T[(b, 0, 'n')][0] >= 12
    m = lambda b, o, n, k=0: T[(b, OFF[o], n)][k]; both = lambda f: None if not all(map(ok, N)) else bool(all(f(b) for b in N))
    return {'T1': both(lambda _: all(m(b, 1, B) < 0.4 * m(b, 1, A) for b in N + ([W] if ok(W) else []))),
            'T2': both(lambda b: m(b, 1, B) - m(b, 0, B) < 2 and m(b, 1, A) - m(b, 0, A) >= 5),
            'T3': both(lambda b: 5 <= m(b, 2, B) <= 7.5 and m(b, 2, B, 1) <= m(b, 2, Q, 1)),
            'T4': both(lambda b: MISS[b][0] <= m(b, 0, B) <= MISS[b][1] and m(b, 0, B) < MISS[b][2] * m(b, 0, A)),
            'T5': both(lambda b: m(b, 0, B) < 0.95 * m(b, 0, Q))}
MISS = {(8, 20): (1.7, 5, 1.15), (3, 8): (1, 6, 0.8)}                               # the miss, least and most, and its part of the one-crossing miss

def rows(Z, n): return list(csv.DictReader(io.TextIOWrapper(Z.open(ROOT + n), encoding='utf-8-sig')))
def cells(Z):
    """Every run of the short pendulum: its name, when its move ends, and how wide the set's own results say it was left swinging."""
    out = []
    for c in ('ZV_L1', 'SWF_L1'):
        res = {(r['shaper'], float(r['theta_target_deg']), float(r['l_ctrl_m'])): float(r['res_deg']) for r in rows(Z, f'results/{c}_cells.csv')}
        ends = {r['command_file'][:-4]: (float(r['move_end_s']), res[(r['shaper'], float(r['theta_target_deg']), float(r['l_ctrl_m']))]) for r in rows(Z, f'data/{c}/cells.csv')}
        for n in sorted(Z.namelist()):
            if n.startswith(ROOT + f'data/{c}/runs/') and n.endswith('.csv'): stem = re.sub(r'_\d{14}\.csv$', '', n.split('/')[-1]); out.append((n, stem, *ends[stem]))
    return out
def column(Z, n, *names):
    q = [l.split(',') for l in Z.read(n).decode('utf-8-sig').split('\n') if l.strip()]; h = [w.strip() for w in q[0]]; return np.array([[float(r[h.index(k)]) for k in names] for r in q[1:]])

def made(C, clocks, late, step, rng, loose=0.0):
    """The same swings made: each cell let go as wide as it was left, from anywhere in its swing, a take a twentieth different."""
    W = math.sqrt(G / L); start = {s: (r, rng.random()) for _, s, _, r in C}; out = []; h = 0.002; N = 2700
    A = np.array([math.radians(start[s][0]) * (1 + 0.05 * rng.standard_normal()) for _, s, _, _ in C]); z = ZETA * (1 + 0.1 * rng.standard_normal(len(C))); th, w = A.copy(), np.zeros(len(C)); X = np.empty((N + 300, len(C)))
    acc = lambda x, v: -W * W * np.sin(x) - 2 * z * W * v
    for i in range(N + 300):
        X[i] = th; a1 = acc(th, w); a2 = acc(th + h / 2 * w, w + h / 2 * a1); a3 = acc(th + h / 2 * w + h * h / 4 * a1, w + h / 2 * a2); a4 = acc(th + h * w + h * h / 2 * a2, w + h * a3)
        th = th + h * w + h * h / 6 * (a1 + a2 + a3); w = w + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
    for j, ((_, s, _, _), t) in enumerate(zip(C, clocks)):
        true = t if not late else np.polyval(np.polyfit(np.arange(len(t)), t, 1), np.arange(len(t)))      # read when stamped, or read on an even beat and stamped late
        if loose: true = true + loose * rng.standard_normal(len(t))                              # and a clock worse than the set's
        x = np.interp(true - t[0] + start[s][1] * 0.45, np.arange(N + 300) * h, X[:, j]) * (1 if start[s][1] * 1e4 % 1 < 0.5 else -1) + math.radians(step) * rng.uniform(-1, 1)
        out.append((t, np.round(x / math.radians(step)) * math.radians(step), int(rng.integers(1 << 30))))
    return out

if __name__ == '__main__':
    Z = zipfile.ZipFile(sys.argv[2]); C = cells(Z)
    after = lambda t, e: t >= e + 0.15                                                        # the set's own cut, 0.15 s after the move
    with ProcessPoolExecutor(os.cpu_count()) as pool:
        if sys.argv[1] == 'sim':
            rng = np.random.default_rng(27); clocks = []
            for n, _, e, _ in C: t = column(Z, n, 't_s')[:, 0]; clocks.append(t[after(t, e)])
            worlds = [('read when stamped, steps of 0.09 deg', 0, 0.09, 0), ('read on an even beat and stamped late, steps of 0.09 deg', 1, 0.09, 0), ('read on an even beat and stamped late, steps of 0.36 deg', 1, 0.36, 0), ('a clock loose by 12 ms besides, to see whether the predictions can fail', 1, 0.36, 0.012)]
            for name, late, step, loose in worlds:
                T = [table(list(pool.map(one, made(C, clocks, late, step, rng, loose), chunksize=16))) for _ in range(WHOLE // 3 if not loose else 4)]; V = [judge(t) for t in T]
                print('====', name, f'; {len(T)} whole samples of {len(C)} let go'); show(T); print('   stand, killed, void:', {k: [sum(v[k] is w for v in V) for w in (True, False, None)] for k in V[0]})
        else:
            jobs, still, rest = [], [], []
            for k, (n, _, e, _) in enumerate(C):
                t, x, v = column(Z, n, 't_s', 'pend_j1_deg', 'vel_y_mmps').T; a = after(t, e); jobs.append((t[a], np.radians(x[a]), k)); still.append(np.abs(v[a]).max())
            R = list(pool.map(one, jobs, chunksize=16)); T = table(R); s = np.unique(np.round(np.abs(np.diff(np.concatenate([np.degrees(j[1]) for j in jobs]))), 5))
            print(len(C), 'swings of the short pendulum;', sum(w >= 3 for w, _, _ in R), 'of 3 degrees or more at the third crossing,', sum(bool(g) for _, g, _ in R), 'with room for a byte;  the sensor\'s least step', s[s > 0][:3], 'deg;  the trolley after the cut, mm/s, middle and most', round(float(np.median(still)), 2), round(max(still), 2))
            show([T])
            for k, v in judge(T).items(): print(k, {True: 'stands', False: 'KILLED', None: 'void'}[v])
