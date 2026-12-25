"""SWB run 6: the long and the short, on a bridge deck let go on springs in a wind tunnel (plans/swb-plan.md, "Run 6"; Tom, 25 Dec 2026: "yes, look for new recordings and plan the test").
    python3 -W ignore -I runs/swb/run6.py sim A.zip     whole samples of made swings, their losses, wind and unevenness fitted to the FIRST deck
    python3 -W ignore -I runs/swb/run6.py sim A.zip loud | wander     the same with rounds twice as uneven, or with the resting place itself wandering: what fails then
    python3 -W ignore -I runs/swb/run6.py seen A.zip    the first deck itself, opened to size this, which decides nothing
    python3 -W ignore -I runs/swb/run6.py run B.zip     the second deck, against the plan's predictions
A.zip and B.zip are 1_RigidDeck_SectionA.zip and 2_RigidDeck_SectionB.zip of doi 10.5281/zenodo.20377039 (Martinez-Lopez and others 2026, CC BY 4.0).  Let go in a bounce or
in a twist, five times at each speed of the fan, 15 s each, read 2000 times a second by lasers.  Home, in the wind, is the lasers' own zero, where the deck rests with hardly any.  The reads are own_home.py's,
untouched.  The waits go by the last five there-and-backs in the calm and by the last one in the wind, where there is room for no more.  Times are in readings."""
import hashlib, io, math, os, sys, zipfile
import numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import swb
from swb import sums
from own_home import kept, beforehand
MD5 = {'A': 'fcc1db077914d70e9c59c4b12e263c1c', 'B': 'cfc7c46f6dc6adb975c730b49af7f71d'}          # the archive's own
HALF = {'bending': 1000 / 1.68, 'torsion': 1000 / 2.61}                                             # half a swing, from the set's own notes
CALM = ['f025', 'f055']; WIND = ['f090', 'f120', 'f145', 'f170']; PUT = [0, 1 / 20, 1 / 10, 1 / 5]; WHOLE = 24; STARTS = 8; MOST = 6; READS = {'calm': 8, 'wind': 6}; PAST = {'calm': 5, 'wind': 1}      # reads to a byte, and the there-and-backs before it that the waits go by
WAYS = ['kept, both sides taken alike', 'kept, by the long and the short', 'beforehand, alike', 'beforehand, by the long and the short']

class Swing:
    """What passes home when, from the first pass after the widest top on; home is a line, x less it."""
    def __init__(self, x, half, home=0.0, frm=None, to=None):
        self.half = half; n = max(3, int(half * 0.02)) | 1; self.x = x = x - home; g = np.ones(n) / n
        if frm is None: s = np.convolve(x, g, 'same'); s[:n] = s[n]; s[-n:] = s[-n - 1]; rest = (np.quantile(s, .98) + np.quantile(s, .02)) / 2; self.smooth = s + home; frm, to = int(np.argmax(np.abs(s - np.median(s)))), len(x)
        else: frm = max(frm, n); s = np.convolve(x[frm - n:to + n], g, 'same')[n:-n]; s = np.r_[np.zeros(frm), s]
        k = frm + np.flatnonzero(s[frm:-1] * s[frm + 1:] < 0); k = k[k < len(x) - n - 1]; c = []; w = np.arange(-n, n + 1); ww = (w * w).sum()
        for i in k: y = x[i - n:i + n + 1]; r = (w @ y) / ww; z = -y.mean() / r if r else 0; c.append(i + (z if abs(z) < n else 0))      # a line through 2n + 1 readings, a twenty-fifth of a half swing
        c = np.array(c); sg = np.array([1 if s[i + 1] > 0 else -1 for i in k], int)
        while len(c) > 2 and np.diff(c).min() < 0.08 * half: j = int(np.argmin(np.diff(c))); c = np.delete(c, [j, j + 1]); sg = np.delete(sg, [j, j + 1])
        self.c, self.sign, self.D = c, sg, np.diff(c); self.top = np.array([np.abs(s[int(p):int(q) + 1]).max() for p, q in zip(c[:-1], c[1:])])
    def where(self, t):
        i = int(np.searchsorted(self.c, t, 'right')) - 1
        if i < 0 or i >= len(self.D): raise IndexError
        return i, (t - self.c[i]) / self.D[i]
    def past(self, t, i, m): k = int(t); return (self.x[k] + (t - k) * (self.x[k + 1] - self.x[k])) * self.sign[i] * (1 - 2 * (m % 2)) > 0
    def room(self, i, reads, past):
        """Enough crossings before and after, every round as long as the deck's own to a fifth: it does pass home all through."""
        D = self.D[max(0, i - 2 * past):i + reads + 3]; return i >= 2 * past and len(D) == reads + 3 + 2 * past and bool(np.all(np.abs((D[1:] + D[:-1]) / (2 * self.half) - 1) < 0.2))
def named(S, i, u, past):
    t = S.c[i] + u * S.D[i]; B = S.D[i - 2 * past:i]; a, b = float(B[0::2].mean()), float(B[1::2].mean()); p = (a + b) / 2; return [kept(S, t, p, p), kept(S, t, a, b), beforehand(S, t, p, p), beforehand(S, t, a, b)]
def share(S, i): p, q = S.top[i - 1], S.top[i]; return abs(p - q) / (p + q)                                 # how far home is off the middle, as a part of the width to a side
def one(job):
    """A recording: calm, home put off the middle by each share, both ways; in the wind, home as the lasers have it."""
    x, kind, speed, seed = job; half = HALF[kind]; rng = np.random.default_rng(seed); out = {}; S = Swing(x, half); s = S.smooth
    if speed in CALM:
        swb.READS = READS['calm']; past = PAST['calm']; mid = Swing(x, half, float(np.median(s[-int(8 * half):]))); widest = mid.top[:2].mean() if len(mid.top) > 1 else 0; ii = [i for i in range(2 * past, len(mid.D)) if mid.top[i] > widest / 4 and mid.room(i, swb.READS, past)]
        for i in ii[::max(1, math.ceil(len(ii) / MOST))]:
            a, z = int(mid.c[i - 2 * past]), int(mid.c[i + swb.READS + 3] + half); q = s[int(mid.c[i - 1]):int(mid.c[i + 1])]; line, w = (q.max() + q.min()) / 2, (q.max() - q.min()) / 2; us = rng.random(STARTS)
            for o in PUT:
                for side in ((1, -1) if o else (1,)):
                    T = Swing(x, half, line + side * o * w, a - int(0.5 * half), min(z + int(half), len(x) - 60)); j = int(np.argmin(np.abs(T.c - mid.c[i]))) if len(T.c) else 0
                    if not T.room(j, swb.READS, past): out.setdefault('lost', []).append(o); continue
                    try: out.setdefault(o, []).extend([(u, named(T, j, u, past)) for u in us])
                    except IndexError: out.setdefault('lost', []).append(o)
    else:
        swb.READS = READS['wind']; past = PAST['wind']; widest = (S.top[0] + S.top[1]) / 2 if len(S.top) > 1 else 0; ii = [i for i in range(2, len(S.D)) if (S.top[i - 1] + S.top[i]) / 2 > widest / 4 and S.room(i, swb.READS, past)]
        for i in ii[::max(1, math.ceil(len(ii) / MOST))]:
            try: out.setdefault('wind', []).extend([(u, named(S, i, u, past), share(S, i), share(S, i + swb.READS)) for u in rng.random(STARTS)])
            except IndexError: pass
    return out
def load(path, deck):
    import h5py
    assert hashlib.md5(open(path, 'rb').read()).hexdigest() == MD5[deck], 'not the archive\'s file'
    Z = zipfile.ZipFile(path); R = []
    for kind in HALF:
        f = h5py.File(io.BytesIO(Z.read(next(n for n in Z.namelist() if n.endswith(f'_FDs_{kind}.h5')))), 'r')
        for v in CALM + WIND:
            for r in sorted(f[v]) if v in f else []:
                g = f[v][r]; q = lambda n: g[n][()].ravel(); assert q('fs_Hz')[0] > 1999
                R.append((q('laser_center') if kind == 'bending' else np.degrees(np.arctan((q('laser_upstr') - q('laser_downstr')) / (2 * q('Arm_laser_mm')[0]))), kind, v, len(R)))
    return R

# ── the made ones: a thing on a spring that loses alike at every width, pushed about by the wind at random, its resting place off by a steady push ──
def fit(R):
    """From the first deck, for each way of letting go and each speed: the width at the start, the loss a crossing, the resting place, and the scatter of a round."""
    F = {}
    for kind in HALF:
        for v in CALM + WIND:
            G = []
            for x, k, s, _ in R:
                if (k, s) != (kind, v): continue
                rest = float(x[-int(8 * HALF[kind]):].mean()); S = Swing(x, HALF[kind], rest); w = (S.top[:-1] + S.top[1:]) / 2; tail = np.std(x[-int(8 * HALF[kind]):] - rest) * math.sqrt(2)
                n = max(5, int(np.argmax(np.r_[w < max(w[0] / 4, 1.5 * tail), True]))); n = min(n, len(w)); r = (S.D[:-1] + S.D[1:])[:n]; G.append((w[0], -np.polyfit(np.arange(n), np.log(w[:n]), 1)[0], rest, np.std(np.diff(r)) / np.median(r), np.median(r) / 2))
            F[kind, v] = np.median(np.array(G), 0)
    return F
def swing(p, half, n, rng, push):
    w, loss, rest, _, h = p; N = 26000; W = math.pi / h; g = loss / h; W0 = math.hypot(W, g); X = np.empty((N, n)); a = w * np.exp(0.1 * rng.standard_normal(n)); x, y = a.copy(), np.zeros(n)      # y the rate, over W0
    co, si, d = math.cos(W), math.sin(W), math.exp(-g); f = push * w * rng.standard_normal((N, n))
    for i in range(N): X[i] = x; x, y = d * (co * x + si * y), d * (co * y - si * x) + f[i]
    return X
def scatter(X, h):
    r = []
    for x in X.T: D = Swing(x, h).D; q = (D[:-1] + D[1:])[:10]; r.append(np.std(np.diff(q)) / np.median(q))
    return float(np.median(r))
def cell(job):
    """One way of letting go at one speed, WHOLE fives of it, the push of the wind set so that a round's scatter is the first deck's."""
    p, kind, v, seed, odd = job; rng = np.random.default_rng(seed); h = p[4]; push = 1e-4
    for _ in range(2): push *= p[3] * (2 if odd == 'loud' else 1) / max(1e-6, scatter(swing(p, h, 12, rng, push), h))
    X = swing(p, h, 5 * WHOLE, rng, push); off = np.repeat(p[2] * rng.uniform(0.5, 1.5, WHOLE), 5)
    if odd == 'wander': k = np.cumsum(rng.standard_normal((len(X) // 50 + 2, X.shape[1])), 0) * 0.15 * p[0] / math.sqrt(4 * h / 50); X += np.array([np.interp(np.arange(len(X)), 50 * np.arange(len(k)), z) for z in k.T]).T      # by a seventh of the width or so in two rounds
    return [one((X[:, j] + off[j] + 0.001 * p[0] * rng.standard_normal(len(X)), kind, v, seed * 1000 + j)) for j in range(5 * WHOLE)]

BINS = [(0.05, 0.15), (0.15, 0.3), (0.3, 0.6)]; FAR = (0.15, 0.6)
def whole(got):
    T = {}
    for o in PUT:
        q = [z for _, g in got for z in g.get(o, [])]; T[o] = [sums([(u, v[k]) for u, v in q]) for k in range(4)] if q else None
        e = [[sums([(u, v[k]) for u, v in g[o]])[0] for k in range(4)] for _, g in got if g.get(o)]; T[o, 'swings'] = (sum(a[1] < a[3] for a in e), sum(a[0] < a[2] for a in e), sum(a[1] < a[0] for a in e), len(e))
    for b in BINS + [FAR]:
        G = [[z for z in g.get('wind', []) if b[0] <= z[2] < b[1]] for _, g in got]; q = [z for g in G for z in g]; T[b] = [sums([(z[0], z[1][k]) for z in q]) for k in range(4)] if q else None
        e = [[sums([(z[0], z[1][k]) for z in g])[0] for k in range(4)] for g in G if g]; T[b, 'swings'] = (sum(a[1] < a[3] for a in e), sum(a[0] < a[2] for a in e), sum(a[1] < a[0] for a in e), len(e)); T[b, 'then'] = float(np.median([z[3] for z in q])) if q else float('nan')
    T['lost'] = [sum(g.get('lost', []).count(o) for _, g in got) for o in PUT]; return T
def ratios(T):
    m = lambda key, k: T[key][k][0] if T[key] else float('nan'); a, l, _, B = range(4)
    return {'calm, off by 1/5 over not off, taken alike': m(1 / 5, a) / m(0, a), 'calm, off by 1/5, kept over set beforehand, taken alike': m(1 / 5, a) / m(1 / 5, 2), 'calm, off by 1/5 over not off, by the long and the short': m(1 / 5, l) / m(0, l), 'calm, off by 1/5, by the long and the short over alike': m(1 / 5, l) / m(1 / 5, a),
            'calm, off by 1/20, 1/10 and 1/5 together, kept over set beforehand, by the long and the short': sum(m(o, l) for o in PUT[1:]) / sum(m(o, B) for o in PUT[1:]), 'wind, home off by 0.15 to 0.6, by the long and the short over alike': m(FAR, l) / m(FAR, a), 'wind, by the long and the short, home off by 0.3 to 0.6 over 0.05 to 0.15': m(BINS[2], l) / m(BINS[0], l)}
def judge(T):
    r = list(ratios(T).values()); n = [T[1 / 5, 'swings'][3], T[FAR, 'swings'][3], min(T[b, 'swings'][3] for b in (BINS[0], BINS[2]))]; say = lambda ok, room: bool(ok) if room else None
    return {'V1': say(r[0] >= 1.8 and r[1] > 1, n[0] >= 12), 'V2': say(r[2] <= 1.7 and r[3] <= 0.6, n[0] >= 12), 'V3': say(r[4] < 1, n[0] >= 12), 'V4': say(r[5] <= 0.8, n[1] >= 8), 'V5': say(r[6] > 1.2, n[2] >= 4)}
def show(cells):
    f = lambda v, p=1: f'{np.median(v):.{p}f}' + (f' ({min(v):.{p}f} to {max(v):.{p}f})' if len(v) > 1 else '')
    for key, name in [(o, f'calm, home put off by {o:.2f}') for o in PUT] + [(b, f'wind, home off by {b[0]} to {b[1]} of the width') for b in BINS + [FAR]]:
        C = [w for w in cells if w[key]]; print(f'{name}: {f([w[key, "swings"][3] for w in C], 0) if C else 0} swings' + (f', off by {f([w[key, "then"] for w in C], 2)} when the reads end' if key in BINS and C else ''))
        if not C: continue
        for k, n in enumerate(WAYS): print(f'    {n:40s} miss {f([w[key][k][0] for w in C])}   bits held {f([w[key][k][1] for w in C], 0)}')
        print('    of the swings: keeping misses less than waits set beforehand, by the long and the short', f([w[key, 'swings'][0] for w in C], 0) + ', both alike', f([w[key, 'swings'][1] for w in C], 0) + '; the long and the short miss less than alike', f([w[key, 'swings'][2] for w in C], 0))
    for k in ratios(cells[0]): print(f'  {k}: {f([ratios(w)[k] for w in cells], 2)}')
    print('bytes with home put off where it was not passed all through:', [f([w['lost'][k] for w in cells], 0) for k in range(len(PUT))])
if __name__ == '__main__':
    mode, path = sys.argv[1:3]; R = load(path, 'B' if mode == 'run' else 'A')
    with ProcessPoolExecutor(os.cpu_count()) as pool:
        if mode == 'sim':
            F = fit(R)
            for k, p in F.items(): print(f'{k[0]:8s}{k[1]}  width {p[0]:5.2f}, loses {100 * p[1]:4.1f} hundredths a crossing, rests {p[2]:5.2f} off, a round differs from the next by {512 * p[3]:4.1f} places, half a swing {p[4] / 2:.0f} ms')
            got = list(pool.map(cell, [(p, *k, 7 + j, sys.argv[3] if len(sys.argv) > 3 else '') for j, (k, p) in enumerate(F.items())])); cells = [whole([(k, g[5 * n + r]) for k, g in zip(F, got) for r in range(5)]) for n in range(WHOLE)]; print(WHOLE, 'made samples of sixty swings', *sys.argv[3:])
        else: got = list(pool.map(one, R, chunksize=2)); cells = [whole(list(zip([r[1:3] for r in R], got)))]; print(len(R), 'swings')
        show(cells)
        V = [judge(w) for w in cells]
        if mode == 'sim': print("the plan's predictions on these, stand of", WHOLE, {k: sum(v[k] is True for v in V) for k in V[0]}, 'void', {k: sum(v[k] is None for v in V) for k in V[0]})
        else: print({k: 'void' if v is None else 'stands' if v else 'KILLED' for k, v in V[0].items()}, '' if mode == 'run' else '(opened, so no evidence)')
