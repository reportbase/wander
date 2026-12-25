"""SWB, can a reader put its own middle right?  Worked out on made swings, no data in it (plans/swb-plan.md, "The reader's own middle"; Tom, 25 Dec 2026: "yes, work it out").
    python3 -I runs/swb/own_home.py
Home off the middle makes the crossings long and short by turns, L and S.  Two ways to use that, neither with a size or an angle in it:
  the waits    home stays, and each crossing is taken to be as long as the same one was last time round;
  the home     a quarter of L - S after the thing goes into its long side it is at the middle, and home goes to where it stands then."""
import math, os, sys
import numpy as np
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import swb
from swb import sums, wrap
def clock(a, b, tau):
    """How long after the crossing began it is at tau crossings, whole ones a, b, a, b ... long."""
    n = math.floor(tau); return (n + 1) // 2 * a + n // 2 * b + (tau - n) * (b if n % 2 else a)
def kept(S, t, a, b):
    """swb.kept, with the crossing it begins in taken to be a long, and the next b."""
    i, u = S.where(t); lo, wide, gone = int(4 * u) / 4, 0.25, 0.0
    for n in range(swb.READS - 1):
        mid = lo + wide / 2; gone += 1 + wrap(-(mid + gone)); m = round(mid + gone); wide /= 2
        if S.past(t + clock(a, b, m) - mid * a, i, m): lo += wide
    return lo + wide / 2
def beforehand(S, t, a, b):
    """run5.beforehand, every wait the same, what each read leaves reckoned by the long and the short."""
    i, u = S.where(t); lo, hi = int(4 * u) / 4, (int(4 * u) + 1) / 4; N = swb.READS
    for n in range(1, N):
        g = n * (1 + 1 / (4 * N)) * (a + b) / 2; q = int(4 * S.where(t + g)[1]) / 4
        l2, h2 = min((((clock(a, b, j + q) - g) / a, (clock(a, b, j + q + 0.25) - g) / a) for j in range(max(0, n - 1), n + 3)), key=lambda p: abs((p[0] + p[1]) / 2 - (lo + hi) / 2)); l2, h2 = max(lo, l2), min(hi, h2)
        if h2 > l2: lo, hi = l2, h2
    return (lo + hi) / 2
class Even:
    """A steady swing of pace 1, home off by e of its width to a side; loss, each crossing shorter by that share than the one before."""
    def __init__(s, e, n=40, loss=0.0, grow=0.0):
        d = 2 * math.asin(e) / math.pi; w = np.array([(1 + (d if k % 2 else -d) * (1 + grow) ** k) * (1 - loss) ** k for k in range(n)]); s.c = np.r_[0, np.cumsum(w)]; s.D = np.diff(s.c)
    def where(s, t): i = int(np.searchsorted(s.c, t, 'right')) - 1; return i, (t - s.c[i]) / s.D[i]
    def past(s, t, i, m): return (s.where(t)[0] - i - m) % 2 == 0
def pendulum(deg, e, lean=0.0, moves=1):
    """A swing let go at so many degrees, at any width: how far home still is from the middle after going there, as a part of the width.
    lean: the pull stronger on one side.  There the middle is where the crossings come even, and is told by L/S and not by a place."""
    A = math.radians(deg); h = 0.0005; N = 80000; X = np.empty(N); th, w = A, 0.0; f = lambda x: -math.sin(x) * (1 + lean * x)
    for k in range(N): X[k] = th; w += h / 2 * f(th); th += h * w; w += h / 2 * f(th)
    home = e * A; rs = []
    for _ in range(moves + 1):
        x = X - home; k = np.flatnonzero(x[:-1] * x[1:] < 0); c = k + x[k] / (x[k] - x[k + 1]); D = np.diff(c); j = 1 + int(D[2] > D[1]); L, S = D[j], D[3 - j]; rs.append(L / S)      # c[j] is where it goes into the long side
        off, home = home / A, float(np.interp(c[j] + (L - S) / 4, np.arange(N), X))
    return off, rs
if __name__ == '__main__':
    print('one move of home, and how far off it still is, in parts of the width to a side:')
    for deg in (5, 60, 150):
        print(f'  let go from {deg:3d} deg:', '  '.join(f'off {e:.2f}, L/S {r[0]:.3f}, then {abs(o):.5f}' for e in (0.02, 0.05, 0.2, 0.5) for o, r in [pendulum(deg, e)]))
    print('a lopsided swing, the pull 1 + x/5 as strong at x, let go from 40 deg; L/S before, and after each move of home:', '  '.join(f'off {e:.2f}: ' + ' '.join(f'{v:.4f}' for v in pendulum(40, e, 0.2, 3)[1]) for e in (0.05, 0.2)))
    print('what being off costs a read of two places, in bits, were the long and short known:', '  '.join(f'{e:.2f}: {1 + p * math.log2(p) + (1 - p) * math.log2(1 - p):.4f}' for e in (0.05, 0.1, 0.2, 0.5) for p in [0.5 + math.asin(e) / math.pi]))
    rng = np.random.default_rng(1); U = rng.random(700); G = rng.standard_normal((1400, 3))
    def miss(e, noise=0.0, loss=0.0, grow=0.0):
        s = Even(e, 40, loss, grow); o = Even(0.0, 40, loss); r = [[] for _ in range(6)]
        for n, (i, u) in enumerate((i, u) for i in (12, 13) for u in U):
            c = s.c[i - 2:i + 1] + noise / 512 * G[n]; a, b = c[1] - c[0], c[2] - c[1]; p = (a + b) / 2; t = s.c[i] + u * s.D[i]
            for k, g in enumerate((kept(s, t, p, p), kept(s, t, a, b), beforehand(s, t, p, p), beforehand(s, t, a, b))): r[k].append((u, g))
            put = Even(min(0.99, abs(math.sin(math.pi * noise / 512 * (G[n] @ (-0.25, 0.5, 0.75))))), 40, loss) if noise else o; j = 12; t = put.c[j] + u * put.D[j]; c = put.c[j - 2:j + 1] + noise / 512 * G[n][::-1]; p = (c[2] - c[0]) / 2
            r[4].append((u, kept(put, t, p, p))); r[5].append((u, beforehand(put, t, p, p)))
        return [sums(q)[0] for q in r]
    for n in (6, 8):
        swb.READS = n; print(f'{n} reads, the miss in places of 512.  Kept: pace alone, the waits put right, home put right; waits set beforehand: the same three')
        for name, kw, es in (('steady, the clock exact', {}, (0, .02, .05, .1, .2, .5)), ('each crossing told to 3 places', dict(noise=3), (0, .01, .02, .05, .1, .2)), ('each crossing a thousandth shorter than the last', dict(loss=0.001), (0, .05, .2))):
            print('  ' + name)
            for e in es: m = miss(e, **kw); print(f'    off by {e:.2f}   {m[0]:5.1f} {m[1]:5.1f} {m[4]:5.1f}      {m[2]:5.1f} {m[3]:5.1f} {m[5]:5.1f}')
