"""SWB run 3: the pace timed there and back, on string pendulums seen by a camera (plans/swb-plan.md, "Run 3"; Tom, 25 Dec 2026: "yes").
    python3 -W ignore -I runs/swb/run3.py sim DIR     whole samples of thirteen made swings, their noise and clock from the two opened swings in DIR
    python3 -W ignore -I runs/swb/run3.py sim DIR right | loud     the same with the app's zero right, or with twice the noise: what fails then
    python3 -W ignore -I runs/swb/run3.py seen DIR    the two opened swings themselves, which decide nothing
    python3 -W ignore -I runs/swb/run3.py run DIR     the thirteen, against the plan's predictions
DIR holds the text files of Zenodo 15569631 (CC BY 4.0; de Souza, Maia and de Andrade 2025, arXiv 2506.07301).  Home is the app's own
zero, set by it from the first three seconds and put right by nobody.  The reads are swb.py's own, untouched.  A line is run between
readings, about 29 a second, and a crossing is found by a straight line through those within a tenth of a second."""
import hashlib, math, os, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import swb
from swb import kept, beforehand, sums, swing_ratio
OPENED = ['dados-sala-esfera-37.3cm.txt', 'dados-sala-cadeado-44.2cm.txt']
TEST = {'dados-quarto-esfera-23.5cm.txt': '59259ac3b0287383ff3e3ae21b1906fb', 'dados-quarto-esfera-28.8cm.txt': '0733fed7acbd6088e8759dfe3152a660', 'dados-quarto-esfera-34.2cm.txt': 'd1b32ddcdea46fcade02292f334278f2',
        'dados-quarto-esfera-37.3cm.txt': '2a47a5cdab92a83d9024b2fbbfa6fefa', 'dados-quarto-esfera-40.2cm.txt': '34648d16a3a169d0d1015eb8d53ddbbb', 'dados-quarto-esfera-46.6cm.txt': '359dfa3a91154f6473636a382dd353aa',
        'dados-quarto-esfera-51.7cm.txt': '272e238bd43ff5accf54c10faa0d0849', 'dados-quarto-esfera-57.3cm.txt': '7d1d5794cd6d38afd55b2880c2e2cc4d', 'dados-quarto-esfera-61.5cm.txt': 'adaeb390ab9acf8c837484ec326f6045',
        'dados-quarto-esfera-63.3_v1cm.txt': 'b2d62ba211ba82a12a35a901798a2899', 'dados-quarto-esfera-63.3_v2cm.txt': 'da82207db36a521239a5f0f7e30ca7d0', 'dados-quarto-esfera-69cm.txt': '58a9e6d48b038b3c4a76eb8f176060e3',
        'L=45.8cm.txt': '6f1bde8f9ffa303591a9fd2e7196f423'}                    # the archive's own md5s
LONG = [.235, .288, .342, .373, .402, .466, .517, .573, .615, .633, .633, .690, .458]; G = 9.782; WHOLE = 24; LEAST = 8; STARTS = 12
ONE, BACK, THREE, FIVE, BEFORE = 'kept, by one crossing', 'kept, there and back', 'kept, by three crossings', 'kept, by five there-and-backs', 'beforehand, by five there-and-backs'; WAYS = (ONE, BACK, THREE, FIVE, BEFORE)

def load(path):
    r = []
    for line in open(path, encoding='utf-8', errors='replace'):
        p = line.replace(',', '.').split()
        try: r.append((float(p[0]), float(p[1])))
        except (ValueError, IndexError): pass
    t, x = np.array(r).T; ok = np.r_[True, np.diff(t) > 0]; return t[ok], x[ok]

class Swing(swb.Swing):
    """Times in ms.  home None is the app's own zero; 'tops' is the line half way between the tops, for S4 alone."""
    def __init__(self, t, x, home=None):
        if home == 'tops':
            T = 2 * np.median(np.diff(self.cross(t, x - np.median(x))[0])); w = [x[(t >= a) & (t < a + T)] for a in np.arange(t[0], t[-1] - T, T / 2)]
            x = x - np.median([(v.max() + v.min()) / 2 for v in w if len(v)])
        c, self.sign = self.cross(t, x); self.c = (c - t[0]) * 1000; self.D = np.diff(self.c); g = np.arange(t[0], t[-1], 0.001); self.x = np.interp(g, t, x)
        self.top = np.array([np.abs(self.x[int(a):int(b) + 1]).max() for a, b in zip(self.c[:-1], self.c[1:])])
    @staticmethod
    def cross(t, x, arm=3.0, half=0.1):
        s = np.where(x > arm, 1, np.where(x < -arm, -1, 0)); k = np.flatnonzero(s); c, sg = [], []
        for j in np.flatnonzero(np.diff(s[k])):
            lo, hi = k[j], k[j + 1]; q = near = t[lo + np.argmin(np.abs(x[lo:hi + 1]))]
            for _ in range(3):
                w = np.abs(t - q) <= half
                if w.sum() < 4: break
                p = np.polyfit(t[w] - q, x[w], 1); q = q - p[1] / p[0]
                if abs(q - near) > half: q = near; break
            c.append(q); sg.append(s[k[j + 1]])
        c, sg = np.array(c), np.array(sg)
        while len(c) > 3 and np.diff(c).min() < 0.3 * np.median(np.diff(c)): i = int(np.argmin(np.diff(c))); c, sg = np.delete(c, [i, i + 1]), np.delete(sg, [i, i + 1])      # a shake there and back is no swing
        cut = np.r_[0, np.flatnonzero(np.diff(c) > 1.5 * np.median(np.diff(c))) + 1, len(c)]; i = int(np.argmax(np.diff(cut)))        # where the camera lost it, the longest stretch without a hole
        return c[cut[i]:cut[i + 1]], sg[cut[i]:cut[i + 1]]

def table(S, seed):
    rng = np.random.default_rng(seed); D = S.D; out = {w: [] for w in WAYS}
    for i in range(10, len(D) - 13):
        if S.top[i] < LEAST: continue
        for u in rng.random(STARTS):
            t = S.c[i] + u * D[i]; by = lambda n: (S.c[i] - S.c[i - n]) / n      # the pace: the last n crossings, shared out
            for w, g in ((ONE, kept(S, t, by(1))[0]), (BACK, kept(S, t, by(2))[0]), (THREE, kept(S, t, by(3))[0]), (FIVE, kept(S, t, by(10))[0]), (BEFORE, beforehand(S, t, by(10)))): out[w].append((u, g))
    return out
def uneven(S):
    """Half the difference of a crossing one way and the next, and the scatter of a crossing's time, in places of 512."""
    D = S.D; n = np.arange(len(D)); A = np.c_[np.ones(len(D)), n, n * n, (-1.0) ** n]; q = np.linalg.lstsq(A, D, rcond=None)[0]; T = np.median(D)
    return abs(q[3]) / T * 512, (D - A @ q).std() / math.sqrt(2) / T * 512
def one(job):
    t, x, seed = job; S = Swing(t, x); M = Swing(t, x, 'tops'); return table(S, seed), {w: v for w, v in table(M, seed).items() if w in (ONE, BACK)}, float(S.top.max()), float(S.top.min()), len(S.D), *uneven(S), uneven(M)[0]
def whole(got):
    pool = lambda k, w: sums([r for g in got for r in g[k][w]]); out = {w: pool(0, w) for w in WAYS}; out[ONE + ', middle put right'], out[BACK + ', middle put right'] = pool(1, ONE), pool(1, BACK)
    each = [(sums(g[0][ONE])[0], sums(g[0][BACK])[0]) for g in got if len(g[0][ONE]) >= 6 * STARTS]; out['better'] = sum(b < a for a, b in each), len(each); return out

def ratios(w):
    return {'there and back over one crossing': w[BACK][0] / w[ONE][0], 'three over there and back': w[THREE][0] / w[BACK][0], 'one crossing, middle put right over not': w[ONE + ', middle put right'][0] / w[ONE][0],
            'there and back, middle put right over not': w[BACK + ', middle put right'][0] / w[BACK][0], 'by five, kept over beforehand': w[FIVE][0] / w[BEFORE][0], 'by five, first five bits right, kept': w[FIVE][2][4], 'and beforehand': w[BEFORE][2][4],
            'swings where there and back misses less': w['better'][0] / w['better'][1]}
def judge(w):
    r = ratios(w)
    return {'S1': r['there and back over one crossing'] <= HALF and r['swings where there and back misses less'] >= 5 / 6, 'S2': r['three over there and back'] > THIRD, 'S3': r['by five, kept over beforehand'] < 1 and r['by five, first five bits right, kept'] > r['and beforehand'],
            'S4': SAME[0] <= r['there and back, middle put right over not'] <= SAME[1] and r['one crossing, middle put right over not'] <= PUT, 'S5': MISS[0] <= w[BACK][0] <= MISS[1]}
HALF, THIRD, SAME, PUT, MISS = 0.5, 1.0, (0.6, 1.15), 0.8, (3, 11)

def left(t, x):
    """What is left of an opened swing once a sine that dies down is taken off it, with the shape the camera gives every round alike: the
    noise of its angle and of its clock."""
    P0 = 2 * np.median(np.diff(Swing.cross(t, x)[0])); best = None; z = t / t[-1]
    for P in np.linspace(0.99 * P0, 1.01 * P0, 401):
        a = 2 * math.pi * t / P; A = np.c_[[f * z ** k for k in range(4) for f in (np.cos(a), np.sin(a))] + [f(n * a) for n in range(2, 7) for f in (np.cos, np.sin)] + [np.ones_like(t), z]].T; r = x - A @ np.linalg.lstsq(A, x, rcond=None)[0]
        if best is None or r.std() < best.std(): best = r
    return best
def made(seen, rng, wide=(10, 22), which=None, wrong=1.0, noise=1.0):
    """WHOLE samples of thirteen: each length once, let go from 10 to 22 degrees, dying down as the opened two do or a third faster or slower,
    the app's zero off by a chance amount, and noise and clock cut from one of the opened two.  To see what fails: wrong 0 puts the zero right,
    and noise 2 doubles the noise."""
    L = np.tile(LONG, WHOLE); n = len(L); W = np.sqrt(G / L); g = 2 * 0.005 * np.exp(0.33 * rng.standard_normal(n)); th = np.radians(rng.uniform(*wide, n)); w = np.zeros(n); h = 0.002; N = int(64 / h); X = np.empty((N, n))
    for i in range(N): X[i] = th; w = w + h * (-W * W * np.sin(th) - g * w); th = th + h * w      # a step that keeps the energy but for the loss
    off = wrong * np.repeat(rng.uniform(0.35, 0.85, WHOLE), len(LONG)) * rng.standard_normal(n); out = []
    for j in range(n):
        t0, r0 = seen[rng.integers(2) if which is None else which]; steps = np.diff(t0); k = rng.integers(len(steps)); t = np.r_[0, np.cumsum(np.resize(np.roll(steps, -k), 1799))]; t = t[t < 60]
        r = noise * np.resize(np.roll(r0, -k), len(t)) * rng.choice([-1, 1]) * (math.exp(0.25 * rng.standard_normal()) if which is None else 1); out.append((t, np.degrees(np.interp(t + rng.uniform(0, 2), np.arange(N) * h, X[:, j])) + off[j] + r))
    return out
def show(cells, spread):
    f = lambda v, p: f'{np.median(v):.{p}f}' + (f' ({min(v):.{p}f} to {max(v):.{p}f})' if spread else '')
    for k in (*WAYS, ONE + ', middle put right', BACK + ', middle put right'): v = [w[k] for w in cells]; print(f'  {k:42s} miss {f([a[0] for a in v], 1)}  bits held {f([a[1] for a in v], 0)}   first b right:', ' '.join(f'{q:.2f}' for q in np.median([a[2] for a in v], 0)))
    R = [ratios(w) for w in cells]
    for k in R[0]: print(f'  {k}: {f([r[k] for r in R], 2)}')

if __name__ == '__main__':
    mode, where = sys.argv[1:3]; kind = sys.argv[3] if len(sys.argv) > 3 else ''
    with ProcessPoolExecutor(os.cpu_count()) as pool:
        if mode == 'sim':
            seen = [(t, left(t, x)) for t, x in (load(os.path.join(where, f)) for f in OPENED)]; print('left over on the two opened swings, degrees:', [round(float(r.std()), 2) for _, r in seen])
            rng = np.random.default_rng(27); jobs = [(t, x, j) for j, (t, x) in enumerate(made(seen, rng, **{'': {}, 'right': dict(wrong=0.0), 'loud': dict(noise=2.0)}[kind]))]; got = list(pool.map(one, jobs, chunksize=4)); cells = [whole(got[13 * k:13 * k + 13]) for k in range(WHOLE)]
            for k, f in enumerate(OPENED if not kind else []):
                m = [one((t, x, 0)) for t, x in made(seen, np.random.default_rng(k), [(20, 21), (14, 15)][k], k)[:26]]; print(f'  made as wide as {f}, with its noise: scatter of a crossing {np.median([g[6] for g in m]):.1f} places')
            print(f'{WHOLE} whole samples of thirteen made swings{dict(right=", the zero right", loud=", twice the noise").get(kind, "")}; long and short by, scatter of a crossing, in places:', *[f'{np.median([g[k] for g in got]):.1f} ({np.quantile([g[k] for g in got], .05):.1f} to {np.quantile([g[k] for g in got], .95):.1f})' for k in (5, 6)]); show(cells, True)
            V = [judge(w) for w in cells]; print('the plan\'s predictions on these, stand of', WHOLE, {k: sum(bool(v[k]) for v in V) for k in V[0]})
        else:
            names = OPENED if mode == 'seen' else list(TEST)
            if mode == 'run':
                for n in names: assert hashlib.md5(open(os.path.join(where, n), 'rb').read()).hexdigest() == TEST[n], n
            got = list(pool.map(one, [(*load(os.path.join(where, n)), i) for i, n in enumerate(names)]))
            for n, g in zip(names, got): print(f'{n:36s} widest {g[2]:.1f}, narrowest {g[3]:.1f} deg, {g[4]} crossings; long and short by {g[5]:.1f} places, middle put right {g[7]:.1f}; scatter {g[6]:.1f}; miss', ', '.join(f'{sums(g[0][w])[0]:.1f}' if g[0][w] else '-' for w in WAYS))
            w = whole(got); show([w], False)
            if mode == 'run':
                n = len(got); few = sum(len(g[0][ONE]) >= 6 * STARTS for g in got); print('swings with six crossings or more to begin a byte in:', few, 'of', n)
                for k, v in judge(w).items(): print(k, 'void' if few < 7 else 'stands' if v else 'KILLED')
