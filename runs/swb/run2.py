"""SWB run 2: a byte from thirty measured swings (plans/swb-plan.md, "Run 2"; Tom, 25 Dec 2026: "yes, find another swing").
    python3 -I runs/swb/run2.py sim DIR     made pendulums, their losses fitted to the widths of the FIRST trial of each setting only
    python3 -I runs/swb/run2.py run DIR     the second and third trials, thirty swings, against the plan's predictions
DIR is raw_data of github.com/EnzeXu/Damped_Pendulum_Dataset at cbf8267 (Apache 2.0).  Five lengths, three rates of dying down (still
air, a small paper baffle, a large one), three trials.  The reads are swb.py's own, untouched; what differs is the sensor, read
100 times a second in steps of 0.18 degrees, so a crossing is found by a line through 9 samples instead of 17 of 1 ms."""
import csv, math, os, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import swb
from swb import sums, table, going, swings, middle, NAMES
LENGTH = [0.236, 0.330, 0.426, 0.518, 0.607]; G = 9.799; BAND = [(20, 45), (8, 20)]; AIR = ['still air', 'small baffle', 'large baffle']
STEP = math.pi / 1000; WHOLE = 24                                              # the sensor's step; whole samples of thirty made

class Swing(swb.Swing):
    def __init__(self, x):
        x = x - (x[-500:].max() + x[-500:].min()) / 2; x = x[np.flatnonzero(np.abs(x) >= 0.999 * np.abs(x).max())[0]:]
        self.home = middle(x); self.x = x = x - self.home; a, b, s = swings(x); self.c, self.sign, self.top, self.rate = [], [], [], []
        for j in range(1, len(a)):
            lo, hi = b[j - 1], a[j]; i = lo + int(np.argmin(np.abs(x[lo:hi + 1]))); W = 4
            if i < W or i + W >= len(x): continue
            k = np.arange(i - W, i + W + 1); p = np.polyfit(k - i, x[k], 1)
            self.c.append(i - p[1] / p[0]); self.rate.append(p[0]); self.sign.append(s[j]); self.top.append(np.abs(x[a[j]:b[j] + 1]).max())
        self.c = np.array(self.c); self.D = np.diff(self.c); self.top = np.degrees(self.top)      # times in samples, 10 ms

def load(where, L, C, trial):
    """The minute the set's own authors keep, 5 to 65 s, in the raw file's digits."""
    r = csv.reader(open(os.path.join(where, f'len{L}_cond{C}_{trial}.csv'), encoding='utf-8-sig')); h = next(r); i, j = h.index('Time (s) Run #1'), h.index('Angle (rad) Run #1'); a = []
    for row in r:
        if row[i] and row[j] and 5 <= float(row[i]) < 65: a.append(float(row[j]))
    return np.array(a)

def losses(where, L, C):
    """What the first trial's widths say of the losses: a rub, one with the rate and one with its square, none below nothing."""
    from scipy.optimize import nnls
    x = load(where, L, C, 1); x = x - (x[-500:].max() + x[-500:].min()) / 2; a, b, s = swings(x)
    A = np.array([np.abs(x[i:j + 1]).max() for i, j in zip(a, b)])[1:-1]; n = np.arange(len(A)); A = np.polyval(np.polyfit(n, A, 4), n)
    acc = lambda v: np.r_[0, np.cumsum((v[1:] + v[:-1]) / 2)]                   # what is lost up to each swing, against 1, A and A squared added up
    f, g, q = nnls(np.c_[n * 0.01, acc(A), acc(A * A)], A[0] - A)[0]; return float(f * 0.01 / 2), float(g * 2 / math.pi), float(q * 3 / 4)

def made(fits, rng):
    """WHOLE samples of thirty: each setting twice, let go from 16 to 44 degrees, the losses varied by a seventh."""
    L = np.repeat(np.arange(5), 3 * 2 * WHOLE); C = np.tile(np.repeat(np.arange(3), 2 * WHOLE), 5); S = np.tile(np.arange(WHOLE), 30)
    f, g, q = np.array([fits[l][c] for l, c in zip(L, C)]).T * (1 + 0.15 * rng.standard_normal((3, len(L)))); W = np.sqrt(G / np.array(LENGTH)[L])
    f = f * W * W; g = g * W; th = np.radians(rng.uniform(16, 44, len(L))); w = np.zeros(len(L)); h = 0.002; out = []
    acc = lambda x, v: -W * W * np.sin(x) - g * v - q * np.abs(v) * v - f * np.tanh(v / 0.02)
    for i in range(30000):
        if i % 5 == 0: out.append(th)
        a1 = acc(th, w); a2 = acc(th + h / 2 * w, w + h / 2 * a1); a3 = acc(th + h / 2 * w + h * h / 4 * a1, w + h / 2 * a2); a4 = acc(th + h * w + h * h / 2 * a2, w + h * a3)
        th = th + h * w + h * h / 6 * (a1 + a2 + a3); w = w + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
    X = np.array(out) + STEP * rng.uniform(-1, 1, len(L)); return np.round(np.round(X / STEP) * STEP, 3), C, S

def one(job):
    """One swing: its places named, by width, and home going on."""
    x, seed = job; S = Swing(x); T = table(S, np.random.default_rng(seed)); G_ = swb.goes_on(S)
    return {(n, b): [r for k, v in T.items() if k[0] == n and k[1] == b for r in v] for n in NAMES for b in BAND}, [(g[0], g[1], g[2]) for g in G_], float(S.top.max()), len(S.D)

def whole(got, C):
    """Thirty swings together: for each rate of dying down and each width, the miss and the bits, and home going on."""
    out = {}
    for c in range(3):
        for b in BAND:
            for n in NAMES:
                rows = [r for (t, _, _, _), k in zip(got, C) if k == c for r in t[(n, b)]]
                if len(rows) >= 6 * 24: out[(c, b, n)] = sums(rows)
            on = [g for (_, o, _, _), k in zip(got, C) if k == c for g in o if b[0] <= g[0] < b[1]]
            if on: out[(c, b, 'on')] = (float(np.mean([g[1] >= 256 for g in on])), float(np.median([g[2] for g in on])), len(on))
    out['lost'] = sum(any(g[1] == 0 for g in o) for _, o, _, _ in got); return out

def show(cells, spread):
    for b in BAND:
        for c in range(3):
            print(f'{b[0]}-{b[1]} deg, {AIR[c]}')
            for n in NAMES:
                v = [w[(c, b, n)] for w in cells if (c, b, n) in w]
                if v: m = [x[0] for x in v]; print(f'   {n:30s} miss {np.median(m):5.2f}' + (f' ({min(m):.2f} to {max(m):.2f})' if spread else '') + f'  bits held {int(np.median([x[1] for x in v]))}' + (f' ({min(x[1] for x in v)} to {max(x[1] for x in v)})' if spread else ''), '  first b right:', ' '.join(f'{r:.2f}' for r in np.median([x[2] for x in v], 0)))
            v = [w[(c, b, 'on')] for w in cells if (c, b, 'on') in w]
            if v: p = [x[0] for x in v]; print(f'   home goes on                   a byte or more at {np.median(p):.2f}' + (f' ({min(p):.2f} to {max(p):.2f})' if spread else '') + f' of reads, off before a read by {np.median([x[1] for x in v]):.2f}')

def ratios(w):
    """What the plan's comparisons rest on."""
    m = lambda c, b, n: w[(c, BAND[b], NAMES[n])][0]
    return {'large baffle over still air, 20-45': m(2, 0, 0) / m(0, 0, 0), 'small baffle over still air, 20-45': m(1, 0, 0) / m(0, 0, 0), 'put right over not, large baffle, 20-45': m(2, 0, 2) / m(2, 0, 0),
            'put right over not, still air, 8-20': m(0, 1, 2) / m(0, 1, 0), 'large baffle, 20-45 over 8-20': m(2, 0, 0) / m(2, 1, 0),
            'bits kept less beforehand, least of six': min(w[(c, b, NAMES[0])][1] - w[(c, b, NAMES[1])][1] for c in range(3) for b in BAND)}

MISS = {(0, 0): (0.9, 2.2), (1, 0): (2.2, 4.7), (2, 0): (3.3, 6.2), (0, 1): (0.6, 4.0), (1, 1): (1.1, 2.4), (2, 1): (1.4, 2.6)}      # (rate of dying down, width): the made runs, a fifth wider
def judge(w):
    """The plan's predictions, Q1 to Q5: stands, KILLED, or void where a cell has under 144 bytes."""
    m = lambda c, b, n=0: w[(c, BAND[b], NAMES[n])]; six = [(c, b) for b in (0, 1) for c in range(3)]
    def say(name, need, ok): print(name, 'void' if any((c, BAND[b], NAMES[0]) not in w for c, b in need) else 'stands' if ok() else 'KILLED')
    for c, b in six: say(f'Q1 {BAND[b][0]}-{BAND[b][1]} deg, {AIR[c]}:', [(c, b)], lambda: MISS[(c, b)][0] <= m(c, b)[0] <= MISS[(c, b)][1])
    say('Q2', [(0, 0), (1, 0), (2, 0)], lambda: m(0, 0)[0] < m(1, 0)[0] < m(2, 0)[0] and m(2, 0)[0] >= 2 * m(0, 0)[0])
    have = [k for k in six if (k[0], BAND[k[1]], NAMES[0]) in w]; say('Q3', [], lambda: all(m(c, b)[1] > m(c, b, 1)[1] for c, b in have))
    say('Q4', [(2, 0), (0, 1)], lambda: m(2, 0, 2)[0] < 0.9 * m(2, 0)[0] and m(0, 1, 2)[0] > 0.85 * m(0, 1)[0])
    say('Q5', [], lambda: w['lost'] == 0 and all(w[(c, BAND[b], 'on')][0] >= 0.5 for c, b in have if (c, b) != (2, 0)))

if __name__ == '__main__':
    rng = np.random.default_rng(26); where = sys.argv[2]
    with ProcessPoolExecutor(os.cpu_count()) as pool:
        if sys.argv[1] == 'sim':
            fits = [[losses(where, L, C) for C in (1, 2, 3)] for L in range(1, 6)]
            print('losses fitted to the first trials (rub, with the rate, with its square), by length then rate of dying down'); [print('  ', [tuple(round(v, 5) for v in f) for f in row]) for row in fits]
            X, C, S = made(fits, rng); got = list(pool.map(one, [(X[:, j], j) for j in range(X.shape[1])], chunksize=8))
            cells = [whole([g for g, s in zip(got, S) if s == k], [c for c, s in zip(C, S) if s == k]) for k in range(WHOLE)]
            print(f'{WHOLE} whole samples of thirty made swings'); show(cells, True); print('lost, of thirty:', sorted(w['lost'] for w in cells)); r = [ratios(w) for w in cells]
            for k in r[0]: v = [x[k] for x in r]; print(f'{k}: {np.median(v):.2f} ({min(v):.2f} to {max(v):.2f})')
        else:
            keys = [(L, C, t) for L in range(1, 6) for C in (1, 2, 3) for t in (2, 3)]
            got = list(pool.map(one, [(load(where, *k), i) for i, k in enumerate(keys)])); w = whole(got, [k[1] - 1 for k in keys])
            print('thirty swings, the second and third trials; widest and crossings:', ' '.join(f'{L}{C}{t}:{g[2]:.0f}/{g[3]}' for (L, C, t), g in zip(keys, got))); show([w], False); print('lost, of thirty:', w['lost'])
            for k, v in ratios(w).items(): print(f'{k}: {v:.2f}')
            judge(w)
