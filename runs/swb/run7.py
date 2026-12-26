"""SWB run 7: a phone hung flat in two loops of string, let go, and left to swing (plans/swb-plan.md, "Run 7"; Tom, 26 Dec 2026: "yes").
    python3 -W ignore -I runs/swb/run7.py gate            a made phone read by a perfect sensor and by a browser's: is a browser fine enough?
    python3 -W ignore -I runs/swb/run7.py sim             how often the predictions stand on made phones, left alone and pushed about
    python3 -W ignore -I runs/swb/run7.py make FILE       three made swings in a file of the page's form, to try the page and the run on
    python3 -W ignore -I runs/swb/run7.py run FILE...     recordings saved by phone-swing.html
What a browser gives is taken from its makers' own source (read 26 Dec 2026): a timer sixty times a second hands over the last reading the sensor
had (Chromium device_sensor_event_pump, WebKit WebCoreMotionManager), its rate rounded to a tenth of a degree a second (sensor_util; the W3C text
asks it of all).  So a reading is late by anything up to one of the sensor's own steps, and by an amount that wanders as the two clocks slide.
The reads are the ones of runs 1 to 6, untouched."""
import hashlib, json, math, os, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import swb
from swb import sums
from own_home import kept, beforehand
from both_sides import changing
BANDS = [(45, 90), (20, 45), (8, 20)]; WAYS = ['the last crossing', 'the last two', 'the last four', 'beforehand, by the two', 'beforehand, by the four']; G = 9.81; LONG = 180; STARTS = 24; ROCK = 1.0

# ── the recording: three rates in degrees a second and the time in ms of each, as phone-swing.html saves them, and worked out as it does ──
def lobes(t, w):
    """The angle added up, and where the rate changes side; a lobe that goes less than a fifth as far as one beside it is a shake at a top."""
    X = np.r_[0, np.cumsum((w[1:] + w[:-1]) / 2 * np.diff(t) / 1000)]; k = np.flatnonzero((w[:-1] < 0) != (w[1:] < 0)); f = w[k] / (w[k] - w[k + 1])
    z = list(t[k] + f * (t[k + 1] - t[k])); x = list(X[k] + w[k] * f * (t[k + 1] - t[k]) / 2000)
    while len(z) > 3:
        s = np.abs(np.diff(x)); near = np.maximum(np.r_[0, s[:-1]], np.r_[s[1:], 0]); r = s / np.maximum(near, 1e-9); q = int(np.argmin(np.where(r < 0.2, s, np.inf)))
        if r[q] >= 0.2: break
        del z[q:q + 2], x[q:q + 2]
    return X, np.array(z), np.array(x)
def run_of(x):
    """The swing itself: the most lobes in a row that each go nearly as far as the one before.  What was before it was let go, and after it was caught, is not."""
    s = np.abs(np.diff(x)); ok = (s[1:] > 0.7 * s[:-1]) & (s[1:] < 1.1 * s[:-1]); best = (0, 0); at = 0
    for k in range(len(s)):
        if k and not ok[k - 1]: at = k
        if k - at > best[1] - best[0]: best = (at, k)
    return best[0], best[1] + 1                                                            # the first top and the last
class Swing(swb.Swing):
    def __init__(self, t, R):
        def way(R):
            v = np.ones(3); C = R.T @ R
            for _ in range(60): v = C @ v; v /= np.linalg.norm(v)
            return v
        a, b = t[0], t[-1]
        for _ in range(2):                                                                  # the axis it swings about: of everything first, then of the swing alone
            g = (t >= a) & (t <= b); w = R @ way(R[g]); X, z, x = lobes(t, w); lo, hi = run_of(x); z, x = z[lo:hi + 1], x[lo:hi + 1]; a, b = z[0], z[-1]
        m = (x[1:-1] + (x[:-2] + x[2:]) / 2) / 2; m = np.array([np.median(m[max(0, i - 4):i + 5]) for i in range(len(m))])      # home, half way between the tops all along: what the rate's own nought is off by makes it drift
        y = X - np.interp(t, z[1:-1], m); W = np.median(np.diff(z)) / 10; self.c, self.sign, self.top = [], [], []
        for j in range(len(z) - 1):
            k = np.flatnonzero((t > z[j]) & (t < z[j + 1])); s = np.sign(x[j + 1] - x[j]); k = k[s * y[k] < 0]
            if not len(k) or k[-1] + 1 >= len(t): self.c = []; self.sign = []; self.top = []; continue
            k = k[-1]; e = t[k] - y[k] * (t[k + 1] - t[k]) / (y[k + 1] - y[k]); g = np.abs(t - e) < max(W, 55); p = np.polyfit(t[g] - e, y[g], 3); r = 0.0
            for _ in range(4): r -= np.polyval(p, r) / np.polyval(np.polyder(p), r)
            self.c.append(e + r); self.sign.append(s); self.top.append(abs(x[j + 1] - np.interp(z[j + 1], z[1:-1], m)))
        self.at = np.arange(math.ceil(a), int(b)); self.x = np.interp(self.at, t, y); self.c = np.array(self.c) - self.at[0]; self.D = np.diff(self.c); self.top = np.array(self.top)

def bytes_(S, rng, bands=BANDS):
    out = {}
    for i in range(5, len(S.D) - 13):
        w = next((w for w in bands if w[0] <= S.top[i] < w[1]), None)
        if w is None: continue
        a, b = S.D[i - 2], S.D[i - 1]; p = (a + b) / 2; r = (a + b) / (S.D[i - 4] + S.D[i - 3])       # a is of the side the byte begins on, b of the other
        for u in rng.random(STARTS):
            t = S.c[i] + u * S.D[i]; out.setdefault(w, []).append((u, [kept(S, t, b, b), kept(S, t, a, b), changing(a * r, b * r, r, kept, S, t), beforehand(S, t, a, b), changing(a * r, b * r, r, beforehand, S, t)]))
    return out
def tell(got): return {(w, k): sums([(u, g[k]) for u, g in rows]) for w, rows in got.items() for k in range(len(WAYS)) if len(rows) >= 8 * STARTS}

# ── the made phone ──
def made(n, rng, widest=(45, 80), let=1, kick=0.0):
    """n phones on strings, half a metre to two: a loss with the rate's square, as the air on an edge and four strings gives, half to twice
    that; a small one with the rate; and the phone rocking in its loops at first, by up to a degree."""
    each = lambda v: np.repeat(v, let); m = n // let; L = each(np.exp(rng.uniform(math.log(0.5), math.log(2.0), m))); W = np.sqrt(G / L); q = 0.6 * 1.5e-3 * (1 + L * 1.2) * L / 0.2 * each(np.exp(rng.uniform(-0.7, 0.7, m))); g = W * each(np.exp(rng.uniform(math.log(2e-4), math.log(2e-3), m)))
    th = np.radians(rng.uniform(*widest, n)); w = np.zeros(n); h = 0.002; N = LONG * 500; out = np.empty((N, n)); acc = lambda x, v: -W * W * np.sin(x) - g * v - q * np.abs(v) * v
    push = kick * 0.012 * np.radians(60) * W * np.sqrt(h * W)                       # a draught, a push of any size to either side at each step
    for i in range(N):
        if kick: w = w + push * rng.standard_normal(n)
        out[i] = w; a1 = acc(th, w); a2 = acc(th + h / 2 * w, w + h / 2 * a1); a3 = acc(th + h / 2 * w + h * h / 4 * a1, w + h / 2 * a2); a4 = acc(th + h * w + h * h / 2 * a2, w + h * a3)
        th = th + h * w + h * h / 6 * (a1 + a2 + a3); w = w + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
    t = np.arange(N) * h; f = rng.uniform(2, 5, n) * 2 * math.pi; rock = np.radians(rng.uniform(0, ROCK, n)) * f * np.cos(np.outer(t, f) + rng.uniform(0, 6, n)) * np.exp(-np.outer(t, 1 / rng.uniform(3, 20, n)))
    return t, np.degrees(out + rock), L
SENSORS = {'60 a second, as the timer': (60.0, False), '50': (50.0, False), '100': (100.0, False), '200': (200.0, False), '60, with its own times': (60.0, True)}
def handled(t, w, rng):
    """The same with what a hand does before and after: carried and turned over some seconds, held, let go, and at the end caught.  About all three axes."""
    d = t[1] - t[0]; n0, n1, n2 = (int(v / d) for v in (rng.uniform(2, 6), rng.uniform(1, 5), 2.0)); a = np.arange(n0) * d; car = sum(np.outer(np.sin(2 * math.pi * f * a + rng.uniform(0, 6)) * np.sin(math.pi * a / a[-1]), rng.normal(0, 60, 3)) for f in rng.uniform(0.2, 1.5, 3))
    h = np.arange(n1) * d; hold = sum(np.outer(np.sin(2 * math.pi * f * h + rng.uniform(0, 6)), rng.normal(0, 1.2, 3)) for f in rng.uniform(1, 9, 4)); v = rng.standard_normal(3); v /= np.linalg.norm(v); u = np.cross(v, rng.standard_normal(3)); u /= np.linalg.norm(u)
    e = np.arange(n2) * d; f, g = rng.uniform(0.3, 1.0, 2); go = np.outer(w, v) + np.outer(rng.uniform(0, 6) * np.sin(2 * math.pi * f * t) * np.exp(-t / 40), u) + np.outer(rng.uniform(0, 6) * np.sin(2 * math.pi * g * t) * np.exp(-t / 40), np.cross(u, v))      # some twist, and some sway to the side
    end = np.outer(w[-1] * np.exp(-e / 0.05), v) + sum(np.outer(np.sin(2 * math.pi * q * e), rng.normal(0, 60, 3)) for q in (0.5, 1.1)); R = np.vstack([car, hold, go, end]); return np.arange(len(R)) * d, R, (n0 + n1) * d * 1000
def browser(t, R, how, rng):
    """What a page is handed: the last reading there was, at each of the timer's ticks, and the time of the tick, in ms."""
    own, told = how; own = own * (1 + 1e-3 * rng.standard_normal()); s = np.arange(0.3 / own, t[-1], 1 / own); v = np.array([np.interp(s, t, R[:, k]) for k in range(3)]).T
    v = np.round((v + rng.uniform(-0.5, 0.5, 3) + 0.07 * rng.standard_normal(v.shape)) * 10) / 10; N = int(t[-1] * 60)
    late = 0.0008 * rng.exponential(1, N) + np.where(rng.random(N) < 0.005, rng.uniform(0.005, 0.030, N), 0); tick = np.maximum.accumulate((np.arange(N) + 1.5) / 60 + late); tick = tick[tick < t[-1]]; tick = tick[np.r_[True, np.diff(tick) > 0]]
    k = np.searchsorted(s, tick - 0.001, 'right') - 1
    if told: k = np.unique(k); return np.round(s[k] * 1000, 1), v[k]                            # Chrome on Android: the Gyroscope object says when each reading was taken
    q = np.round(tick * 1000); g = np.r_[True, np.diff(q) > 0]; return q[g], v[k][g]                                                          # and Safari's times are whole ms
def one(job):
    t, w, how, seed = job; rng = np.random.default_rng(seed); t, R, _ = handled(t, w, rng)
    S = Swing(t[::3] * 1000, R[::3]) if how is None else Swing(*browser(t, R, how, rng)); return bytes_(S, np.random.default_rng(seed + 1)), S.c + S.at[0], S.top, len(S.D)
def pool(jobs):
    with ProcessPoolExecutor(os.cpu_count()) as p: return list(p.map(one, jobs))
def gate():
    rng = np.random.default_rng(7); n = 8; t, w, L = made(n, rng, (60, 80)); names = ['a perfect sensor'] + list(SENSORS); jobs = [(t, w[:, j], how, 100 * j) for how in [None] + list(SENSORS.values()) for j in range(n)]; got = pool(jobs)
    print(f'{n} made phones on strings of', ' '.join(f'{v:.2f}' for v in L), 'm, let go from 60 to 80 degrees, three minutes.  The miss in places of 512, the middle one of the eight (bits held)')
    print(' ' * 32 + '   '.join(f'{w:24s}' for w in WAYS))
    for b in BANDS:
        print(f'{b[0]}-{b[1]} degrees')
        for k, name in enumerate(names):
            T = [tell(g[0]) for g in got[k * n:(k + 1) * n]]; print(f'  {name:30s}' + '   '.join(f'{np.median([m[(b, v)][0] for m in T if (b, v) in m]):5.1f} ({np.median([m[(b, v)][1] for m in T if (b, v) in m]):.0f}){"":15s}' for v in range(len(WAYS))))
    print('how far a crossing is told from where the perfect one has it, one crossing against the next, in ms:')
    for k, name in enumerate(names[1:], 1):
        e = []
        for j in range(n):
            a, b = got[j][1] , got[k * n + j][1]; a = np.sort(a); i = np.searchsorted(a, b).clip(1, len(a) - 1); d = b - np.where(b - a[i - 1] < a[i] - b, a[i - 1], a[i]); e.append(np.std(np.diff(d[np.abs(d - np.median(d)) < 100])))
        print(f'  {name:30s}', ' '.join(f'{v:.2f}' for v in e))
def sample(got, rng):
    """All of one hanger-up's bytes together."""
    out = {}
    for g in got:
        for w, v in g[0].items(): out.setdefault(w, []).extend(v)
    return tell(out)
PRED = [('G1', 0, 2, 0, 'the last four miss less than the last crossing alone, 45 to 90 degrees'), ('G2', 0, 4, 3, 'so do waits set beforehand by the last four, against the last two, 45 to 90'), ('G3', 1, 1, 3, 'waits set by the place kept miss less than waits set beforehand, both by the last two, 20 to 45')]
def judge(T):
    """The ratio each prediction hangs on, and True (stands, under 1), False (killed) or None (void, fewer than eight crossings there)."""
    out = {}
    for n, b, i, j, _ in PRED:
        v = T[(BANDS[b], i)][0] / T[(BANDS[b], j)][0] if (BANDS[b], i) in T else None; out[n] = (v, None if v is None else bool(v < 1))
    return out
def show(T, what='miss'):
    for b in BANDS:
        if (b, 0) not in T: print(f'  {b[0]}-{b[1]} degrees: fewer than eight crossings'); continue
        print(f'  {b[0]}-{b[1]} degrees')
        for k, way in enumerate(WAYS): m, h, r = T[(b, k)]; print(f'    {way:26s}{m:6.1f}   bits held {h}   the whole byte right {r[7]:.2f}')
def load(name):
    """The swings of a file saved by phone-swing.html, form 1: for each, the time in ms and three rates in degrees a second."""
    d = json.load(open(name)); assert d.get('page') == 'phone-swing' and d.get('form') == 1, 'not a file of phone-swing.html, form 1'
    out = []
    for g in d['swings']:
        t = np.array(g['t'], float); k = np.r_[True, t[1:] > np.maximum.accumulate(t)[:-1]]; out.append((t[k], np.array([g['x'], g['y'], g['z']], float).T[k], g.get('how', '')))      # a reading no later than the one before it is dropped, as the page does
    return out
def run(*names):
    """Every swing in the files, but one of fewer than twenty crossings, which is named and set aside."""
    got = []
    for name in names:
        print(f'{os.path.basename(name)}  sha256 {hashlib.sha256(open(name, "rb").read()).hexdigest()}')
        for n, (t, R, how) in enumerate(load(name)):
            try: S = Swing(t, R)
            except Exception as e: print(f'  swing {n + 1}: could not be worked out ({type(e).__name__}), set aside'); continue
            few = len(S.D) < 20; e = S.D[-20:].mean(); print(f'  swing {n + 1}: {len(t)} readings by the {how}, {1000 * (len(t) - 1) / (t[-1] - t[0]):.1f} a second; {len(S.D)} crossings, from {S.top[0]:.0f} degrees to {S.top[-1]:.0f}, the last {e:.0f} ms long, as on a string of {G * (e / 1000 / math.pi) ** 2:.2f} m or so' + (', set aside: fewer than twenty' if few else ''))
            if not few: got.append((bytes_(S, np.random.default_rng(100 * len(got) + 7)),))
    T = sample(got, None); print(f'\n{len(got)} swings together.  The miss in places of 512'); show(T); print()
    for (n, b, i, j, what), (v, ok) in zip(PRED, judge(T).values()): print(f'  {n}  {"VOID" if ok is None else "stands" if ok else "KILLED"}   ' + ('' if v is None else f'{v:.2f}, to be under 1:  ') + what)
def sim(N=20, let=3):
    """N who hang a phone up, each letting it go three times from 60 to 80 degrees on the same strings, two minutes a time."""
    global LONG
    LONG = 120
    for name, kick, seed in (('as made', 0.0, 26), ('pushed about: at every moment a draught, so that a crossing changes by chance about as much as it does by dying down', 1.0, 27)):
        rng = np.random.default_rng(seed); t, w, L = made(N * let, rng, (60, 80), let, kick); hows = [list(SENSORS.values())[j % len(SENSORS)] for j in range(N)]
        got = pool([(t, w[:, j], hows[j // let], 1000 + j) for j in range(N * let)]); T = [sample(got[let * j:let * (j + 1)], rng) for j in range(N)]; J = [judge(x) for x in T]
        print(f'\n{name}: {N} hung up, on strings of {L.min():.1f} to {L.max():.1f} m, let go three times each.  The miss, places of 512: the middle one of them, the least and the most')
        for b in BANDS:
            have = [x for x in T if (b, 0) in x]; print(f'  {b[0]}-{b[1]} degrees, {len(have)} of them;  crossings there {np.median([sum((b[0] <= g[2][4:g[3] - 13]) & (g[2][4:g[3] - 13] < b[1])) for g in got]):.0f} a time')
            for k, way in enumerate(WAYS): v = [x[(b, k)][0] for x in have]; print(f'    {way:26s}{np.median(v):6.1f}  ({min(v):.1f} to {max(v):.1f})   bits held {np.median([x[(b, k)][1] for x in have]):.0f}   the whole byte right {np.median([x[(b, k)][2][7] for x in have]):.2f}')
        for k in J[0]: v = [x[k][0] for x in J if x[k][0] is not None]; print(f'  {k:3s} {np.median(v):.2f} ({min(v):.2f} to {max(v):.2f})   stands in {sum(x[k][1] is True for x in J)}, killed in {sum(x[k][1] is False for x in J)}, void in {sum(x[k][1] is None for x in J)}   ({next(p[4] for p in PRED if p[0] == k)})')
def make(name):
    rng = np.random.default_rng(11); t, w, L = made(3, rng, (60, 75), 3); g = []
    for j, how in enumerate(('60 a second, as the timer', '60, with its own times', '200')):
        T, R, _ = handled(t, w[:, j], rng); a, b = browser(T, R, SENSORS[how], rng); g.append(dict(how='gyroscope' if SENSORS[how][1] else 'event', t=[round(float(v), 1) for v in a - a[0]], **{k: [round(float(v), 2) for v in b[:, n]] for n, k in enumerate('xyz')}))
    json.dump(dict(page='phone-swing', form=1, swings=g), open(name, 'w'), separators=(',', ':'))
if __name__ == '__main__':
    {'gate': gate, 'sim': sim, 'run': run, 'make': make}[sys.argv[1]](*sys.argv[2:])
