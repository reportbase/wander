"""SWB: a byte from a measured swing (plans/swb-plan.md; Tom, 25 Dec 2026: "Plan the pendulum run").
    python3 -I runs/swb/swb.py sim 0        the made pendulum, 0 to 3: what the plan's predictions and bands were taken from (sim.txt is the four)
    python3 -I runs/swb/swb.py run X.csv    a recording, t and theta as runs/swb/extract.py writes them
A swing goes round the pair's ring once a crossing of its middle.  Home stays at the middle, a read has K = 2 (four places
right round), eight reads make a byte, 512 places right round, as in runs/swing-byte/check.py.  What differs is the pace:
it is not known, and it changes as the swing dies down.  The last route has no clock: home goes on (plans/home-goes-on.md)."""
import sys, math
import numpy as np
R = 512; READS = 8
BANDS = [(90, 150), (45, 90), (20, 45), (8, 20), (2, 8)]
COUNT = 2 * math.pi / 10000                       # the encoder's step

# ── the made pendulum ──
W0 = math.pi / 0.392337                           # PDM run 2's small-swing pace
SEEN = [43, 38, 34, 25, 17, 13, 9, 6, 4, 1]       # PDM run 2's half-swings in each 15 degrees
def make(n, rng, seconds=97, drag=(0.020, 0.0008, 0.0042), spread=0.3, shake=0.0):
    """n pendulums at once: a pull as the sine, a bearing's rub, a loss with the rate and one with its square.  Their sizes are
    set so that the crossings in each 15 degrees come out as PDM run 2 printed them, and varied by a tenth or so."""
    f, g, q = [d * (1 + spread * rng.standard_normal(n)) for d in drag]
    f = f * W0 ** 2 * 0.117; g = g * W0; th = np.radians(149) + 0.01 * rng.standard_normal(n); w = np.zeros(n)
    N = seconds * 1000; out = np.empty((N, n)); h = 0.001
    def acc(x, v): return -W0 ** 2 * np.sin(x) - g * v - q * np.abs(v) * v - f * np.tanh(v / 0.02)
    for i in range(N):
        out[i] = th
        a1 = acc(th, w); a2 = acc(th + h / 2 * w, w + h / 2 * a1); a3 = acc(th + h / 2 * w + h * h / 4 * a1, w + h / 2 * a2)
        a4 = acc(th + h * w + h * h / 2 * a2, w + h * a3)
        th = th + h * w + h * h / 6 * (a1 + a2 + a3); w = w + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
    off = np.radians(0.15) * rng.uniform(-1, 1, n)       # where the encoder's zero stands is not known either
    if shake: out = out + shake * COUNT * rng.standard_normal(out.shape)      # the angle shaken by so many of the encoder's steps
    return np.round((out + off) / COUNT) * COUNT

# ── the recording: its middle, and when it is crossed ──
def swings(x):
    """Pieces between crossings of zero, with half a degree to go before a new one counts."""
    arm = math.radians(0.5); sg = np.where(x > arm, 1, np.where(x < -arm, -1, 0)); k = np.flatnonzero(sg); s = sg[k]
    cut = np.flatnonzero(np.diff(s)); starts = np.r_[k[0], k[cut + 1]]; ends = np.r_[k[cut], k[-1]]
    return starts, ends, sg[starts]
def middle(x):
    """The line half way between the tops: one top against the mean of the two beside it on the other side."""
    a, b, s = swings(x); top = np.array([x[i:j + 1].max() if g > 0 else x[i:j + 1].min() for i, j, g in zip(a, b, s)])
    m = (top[1:-1] + (top[:-2] + top[2:]) / 2) / 2; ok = np.abs(top[1:-1]) > math.radians(5)
    if ok[1:].sum() < 3: ok[:] = True                                                # mended at the run: a swing never over 5 degrees
    return float(np.median(m[1:][ok[1:]]))
class Swing:
    def __init__(self, x):
        rough = x - (x[-5000:].max() + x[-5000:].min()) / 2; far = np.flatnonzero(np.abs(rough) > math.pi); x = x[far[-1] + 1 if len(far) else 0:]
        rough = x - (x[-5000:].max() + x[-5000:].min()) / 2; x = rough[np.flatnonzero(np.abs(rough) >= 0.999 * np.abs(rough).max())[0]:]      # from the widest top on, past any going over the top
        self.home = middle(x); self.x = x = x - self.home; a, b, s = swings(x)
        self.c, self.sign, self.top, self.rate = [], [], [], []
        for j in range(1, len(a)):
            lo, hi = b[j - 1], a[j]; i = lo + int(np.argmin(np.abs(x[lo:hi + 1]))); W = 8
            if i < W or i + W >= len(x): continue
            k = np.arange(i - W, i + W + 1); p = np.polyfit(k - i, x[k], 1)
            self.c.append(i - p[1] / p[0]); self.rate.append(p[0]); self.sign.append(s[j]); self.top.append(np.abs(x[a[j]:b[j] + 1]).max())
        self.c = np.array(self.c); self.D = np.diff(self.c); self.top = np.degrees(self.top)      # times in samples, 1 ms
    def where(self, t):
        i = int(np.searchsorted(self.c, t, 'right')) - 1; return i, (t - self.c[i]) / self.D[i]
    def past(self, t, i, m):
        """The one thing asked: is it past home, on the m-th crossing after the i-th?  From the recording's own angle."""
        k = int(t); v = self.x[k] + (t - k) * (self.x[k + 1] - self.x[k]); return v * self.sign[i] * (1 - 2 * (m % 2)) > 0

def wrap(x): return x - math.floor(x + 0.5)
def kept(S, t, pace):
    """Eight reads, each wait set by the place kept.  The place named, 0 to 1 right round, and when the last read was."""
    i, u = S.where(t); lo, wide, gone = int(4 * u) / 4, 0.25, 0.0
    for n in range(READS - 1):
        step = 1 + wrap(-(lo + wide / 2 + gone)); gone += step; t += step * pace; m = round(lo + wide / 2 + gone); wide /= 2
        if S.past(t, i, m): lo += wide
    return lo + wide / 2, t + pace * (m - (lo + wide / 2 + gone)), m          # and the time at which it is believed to be at home
def beforehand(S, t, pace):
    """Eight reads, every wait a crossing and 1/32: nothing kept sets anything."""
    i, u = S.where(t); lo, hi = int(4 * u) / 4, (int(4 * u) + 1) / 4
    for n in range(1, READS):
        gone = n * (1 + 1 / 32); a = int(4 * S.where(t + gone * pace)[1]) / 4 - gone; a += round((lo + hi) / 2 - a - 0.125)
        l2, h2 = max(lo, a), min(hi, a + 0.25)
        if h2 > l2: lo, hi = l2, h2                                            # a read that leaves nothing is passed over
    return (lo + hi) / 2

def goes_on(S):
    """No clock after the first crossing (plans/home-goes-on.md): one read a crossing, home takes its last step again and is
    put right by the place kept, and the next places are half as wide as that correction, K a whole number from 2 up."""
    h, step, K, out = S.c[1] + S.D[0], S.D[0], 2, []
    while h < S.c[-3]:
        j, u = S.where(h)
        if not 0.5 < step / S.D[j] < 1.5: out.append((S.top[j], 0, R / 2, j)); break   # home has lost the swing, and the run says so
        near = j + (u >= 0.5); i = max(0, min(near, len(S.D) - 1)); k = int(h)
        v = S.x[k] + (h - k) * (S.x[k + 1] - S.x[k])                           # how far past the middle it is, from the angle at that moment
        d = v / S.rate[near] / S.D[i] if abs(h - S.c[near]) < 0.05 * S.D[i] else wrap(u)
        width = 1 / (2 * K); cell = max(-K, min(K - 1, math.floor(d / width))); put = (cell + 0.5) * width
        out.append((S.top[j], K, abs(d) * R, near)); step -= put * step; h += step - put * step; K = max(2, round(1 / abs(put)))
    return out

def table(S, rng, starts=24):
    """Starts anywhere in every crossing, by how wide the swing is: where it was, and the place named."""
    out = {}
    for i in range(1, len(S.D) - 13):
        band = next((b for b in BANDS if b[0] <= S.top[i] < b[1]), None)
        if band is None: continue
        law = S.D[i - 1] * swing_ratio(S.top[i]) / swing_ratio(S.top[i - 1])      # the last crossing, put right for the width
        for u in rng.random(starts):
            t = S.c[i] + u * S.D[i]; pace = S.D[i - 1]
            for name, got in (('kept', kept(S, t, pace)[0]), ('beforehand', beforehand(S, t, pace)), ('kept, put right for the width', kept(S, t, law)[0])): out.setdefault((name, band), []).append((u, got))
    return out
def swing_ratio(deg):
    a, b = 1.0, math.cos(math.radians(deg) / 2)
    for _ in range(40): a, b = (a + b) / 2, math.sqrt(a * b)
    return 1 / a
def going(S):
    G = goes_on(S); out = {}
    for b in BANDS:
        r = [g for g in G if b[0] <= g[0] < b[1]]
        if r: K = np.array([max(1, g[1]) for g in r]); out[b] = (len(r), float(np.median(np.log2(K))), float(np.mean(K >= 256)), float(np.median([g[2] for g in r])), float(max(g[2] for g in r)))
    return out, G
def bits(rows, b): return np.mean([math.floor(u * 2 ** (b + 1)) == math.floor((g % 1) * 2 ** (b + 1)) for u, g in rows])
def sums(rows):
    miss = np.median([abs(wrap(g - u)) for u, g in rows]) * R; right = [bits(rows, b) for b in range(1, 9)]
    held = max([b for b in range(1, 9) if right[b - 1] >= 0.5] or [0]); return miss, held, right
NAMES = ('kept', 'beforehand', 'kept, put right for the width')

def judge(T, on, lost):
    """The plan's predictions, each True (stands), False (killed) or None (void)."""
    m = {k: sums(v) for k, v in T.items() if len(v) >= 6 * 24}; out = {}
    def say(name, bands, ok): out[name] = None if any(b is None for b in bands) else bool(ok())
    k = lambda name, b: m.get((name, b)); W = BANDS
    say('B1', [k('kept', b) for b in W[1:4]], lambda: all(lo <= k('kept', b)[0] <= hi for b, (lo, hi) in zip(W[1:4], MISS)))
    say('B2', [k('kept', W[1]), k('kept', W[3])], lambda: k('kept', W[1])[0] >= 3 * k('kept', W[3])[0])
    say('B3', [k('kept', W[3])], lambda: k('kept', W[3])[1] > k('beforehand', W[3])[1] and k('kept', W[3])[2][5] >= 0.5 > k('beforehand', W[3])[2][5])
    say('B4', [k('kept', b) for b in W[1:3]], lambda: all(k(NAMES[2], b)[0] < 0.9 * k('kept', b)[0] for b in W[1:3]))
    say('B5', [on.get(b) for b in W[1:4]], lambda: not lost and all(on[b][2] >= 0.5 for b in W[1:4]))
    return out
MISS = [(6, 18), (2, 8), (0.9, 3.2)]          # of 1/512, for 45-90, 20-45 and 8-20 degrees: the made runs, a quarter or so wider

def sim(n, shake, dies, rng):
    X = make(n, rng, shake=shake, **({} if dies else dict(drag=(0, 0, 0)))); all_, count, on, gone, V = [], [], [], [], []
    for j in range(n):
        S = Swing(X[:, j]); T = table(S, rng); o, G = going(S); lost = any(g[1] == 0 for g in G)
        all_.append({k: sums(v) for k, v in T.items()}); on.append(o); gone.append(lost); V.append(judge(T, o, lost))
        count.append([int(((S.top >= a) & (S.top < a + 15)).sum()) for a in range(0, 150, 15)])
    print(f'{n} made, {"dying down" if dies else "never dying down"}, the angle shaken by {shake:g} of the encoder\'s steps.  Crossings in each 15 degrees:', np.round(np.mean(count, 0), 1).tolist(), ' PDM run 2:', SEEN)
    lo_hi = lambda v, f='.2f': f'{np.median(v):{f}} ({min(v):{f}} to {max(v):{f}})'
    for name in NAMES:
        print(name)
        for band in BANDS:
            got = [a[(name, band)] for a in all_ if (name, band) in a]
            if got: print(f'  {band[0]:3d}-{band[1]:3d} deg  miss {lo_hi([g[0] for g in got])} of 1/512   bits held {lo_hi([g[1] for g in got], ".0f")}   first b right:', ' '.join(f'{v:.2f}' for v in np.median([g[2] for g in got], 0)))
    print('home goes on, no clock; lost in', sum(gone), 'of', n)
    for band in BANDS:
        g = [o[band] for o in on if band in o]
        if g: print(f'  {band[0]:3d}-{band[1]:3d} deg  bits at a read {lo_hi([x[1] for x in g], ".1f")}   a byte or more at {lo_hi([x[2] for x in g])} of reads   off before a read by {lo_hi([x[3] for x in g])} of 1/512, at most {max(x[4] for x in g):.1f}')
    if dies: print('the miss at 45-90 over the miss at 8-20:', lo_hi([a[('kept', BANDS[1])][0] / a[('kept', BANDS[3])][0] for a in all_ if ('kept', BANDS[3]) in a]), '  put right over not, at 45-90 and 20-45:', *[lo_hi([a[(NAMES[2], b)][0] / a[('kept', b)][0] for a in all_]) for b in BANDS[1:3]])
    print('the plan\'s predictions on these (stand, killed, void):', {k: [sum(v[k] is w for v in V) for w in (True, False, None)] for k in V[0]}, '\n')

if __name__ == '__main__':
    rng = np.random.default_rng(25)
    if sys.argv[1] == 'sim': sim(*[(40, 0.0, True), (20, 1.0, True), (12, 4.0, True), (6, 0.0, False)][int(sys.argv[2])], rng)
    else:
        d = np.loadtxt(sys.argv[2], delimiter=',', skiprows=1); every = max(1, round(0.001 / np.median(np.diff(d[:, 0]))))      # read at 1 ms, however fast it was recorded
        S = Swing(d[::every, 1]); T = table(S, rng); on, G = going(S); lost = any(g[1] == 0 for g in G)
        print('crossings', len(S.D), ' the widest', round(S.top.max(), 1), 'deg, the narrowest', round(S.top.min(), 1), ';  in each 15 degrees', [int(((S.top >= a) & (S.top < a + 15)).sum()) for a in range(0, 150, 15)])
        for name in NAMES:
            print(name)
            for band in BANDS:
                if (name, band) in T: m, h, r = sums(T[(name, band)]); print(f'  {band[0]:3d}-{band[1]:3d} deg  {len(T[(name, band)]):5d} bytes  miss {m:6.2f} of 1/512  bits held {h}  first b right:', ' '.join(f'{v:.2f}' for v in r))
        print('home goes on, no clock;', 'LOST' if lost else 'never lost')
        for band in on: print(f'  {band[0]:3d}-{band[1]:3d} deg  {on[band][0]:3d} reads  bits at a read {on[band][1]:.1f}  a byte or more at {on[band][2]:.2f}  off before a read by {on[band][3]:.2f} of 1/512, at most {on[band][4]:.1f}')
        V = judge(T, on, lost); small = float(np.median([x / swing_ratio(w) for x, w in zip(S.D, S.top)])); print('a small swing\'s crossing', round(small, 2), 'ms; PDM run 2 had 392.34')
        if abs(small / 392.337 - 1) > 0.01: V['B1'] = None                      # another arm, or a cart that moved: the numbers were not sized for it
        for k, v in V.items(): print(k, {True: 'stands', False: 'KILLED', None: 'void'}[v])
