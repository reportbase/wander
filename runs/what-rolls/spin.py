"""What rolls the place across for a thing that spins about home (plans/what-rolls.md). The act is that of
runs/place-across/check.py at K = 2, copied unchanged; between acts the place across is rolled about home by the spin
times the wait, w * dt. Made-up waits, seed 27; no data. Prints each prediction's verdict."""
import numpy as np
rng = np.random.default_rng(27)

def points(n):
    v = rng.normal(size=(n, 3)); v[:, 0] = np.abs(v[:, 0]); return v/np.linalg.norm(v, axis=1)[:, None]
def frame(ph, z):
    r = np.sqrt(np.maximum(1-z*z, 0)); c, s = np.cos(ph), np.sin(ph)
    return np.stack([r*c, r*s, z], 1), np.stack([-s, c, 0*z], 1), np.stack([-z*c, -z*s, r], 1)
def roll(v, g):
    c, s = np.cos(g), np.sin(g); return np.stack([v[:, 0], c*v[:, 1]+s*v[:, 2], -s*v[:, 1]+c*v[:, 2]], 1)
def act(x, K=2):
    ph = np.arctan2(x[:, 1], x[:, 0]); q = np.floor(K*ph/np.pi+.5); return ph, q.astype(int) % K, K*ph-q*np.pi
def narrowing(rule, K=2, n=4000, burn=50, T=600):
    x = points(n); v = rng.normal(size=(n, 3)); v -= (v*x).sum(1)[:, None]*x; tot = np.zeros(n)
    for m in range(burn+T):
        ph, j, p2 = act(x, K); z = x[:, 2]; _, t, h = frame(ph, z); y, t2, h2 = frame(p2, z)
        v = K*(v*t).sum(1)[:, None]*t2+(v*h).sum(1)[:, None]*h2; g = rule(j, m, K); x, v = roll(y, g), roll(v, g)
        x /= np.linalg.norm(x, axis=1)[:, None]; L = np.linalg.norm(v, axis=1); v /= L[:, None]
        if m >= burn: tot += np.log(L)/np.log(K)
    w = 1-tot/T; return w.mean(), w.std()/n**.5
def record(rule, K=2, acts=10, n=1_000_000):
    x = points(n); w = np.zeros(n, int)
    for m in range(acts):
        ph, j, p2 = act(x, K); x = roll(frame(p2, x[:, 2])[0], rule(j, m, K)); w = w*K+j
    c = np.bincount(w, minlength=K**acts); e = n/len(c); return ((c-e)**2/e).sum()

TAU = 1.0                                                   # the mean wait; only w * TAU matters
def spin(w, waits):                                         # roll = spin times this act's wait, one wait a place
    return lambda j, m, K: w*waits(len(j))
even = lambda n: np.full(n, TAU)
expo = lambda n: rng.exponential(TAU, n)
jit = lambda d: (lambda n: TAU*(1+rng.uniform(-d, d, n)))
fixed = lambda g: (lambda j, m, K: 0*j+g)
OUT = 0.3757                                                # rolled at random from outside, runs/place-across/check.txt
Q = np.pi/2
ok = lambda b: 'held' if b else 'KILLED'

print('W1. Even waits: the spin gives a fixed roll, w * dt taken by the half turn; same share as that fixed roll')
for deg in (90, 30, 200):
    g = np.radians(deg); a, ea = narrowing(spin(g/TAU, even)); b, eb = narrowing(fixed(g % np.pi))
    print(f'   w dt = {deg} deg: spinning {a:.4f} +- {ea:.4f}, fixed {deg % 180} deg {b:.4f} +- {eb:.4f}: '
          f'{ok(abs(a-b) < 4*np.hypot(ea, eb))}')
print('W2. Waits at random (exponential), w * mean wait = 4 pi: the roll as if drawn from outside, within 0.01 of', OUT)
a, ea = narrowing(spin(4*np.pi/TAU, expo)); print(f'   {a:.4f} +- {ea:.4f}: {ok(abs(a-OUT) < 0.01)}')
print('W3. Waits even on the mean, a quarter turn long, each off by up to d of itself')
for d in (0.0, 0.5, 1.0):
    a, ea = narrowing(spin(Q/TAU, jit(d)))
    want = abs(a-0.4914) < 0.002 if d == 0 else (OUT-0.01 < a < 0.4914 if d == 0.5 else abs(a-OUT) < 0.01)
    print(f'   d = {d}: {a:.4f} +- {ea:.4f}: {ok(want)}')
print('W4. A slow spin, waits at random, w * mean wait = 0.05: under 0.1')
a, ea = narrowing(spin(0.05/TAU, expo)); print(f'   {a:.4f} +- {ea:.4f}: {ok(a < 0.1)}')
print('W5. The records cannot tell any of these apart: ten acts, a million places, chi2 on 1023 within 843 to 1203')
for nm, r in (('even, a quarter', spin(Q/TAU, even)), ('random, 4 pi', spin(4*np.pi/TAU, expo)),
              ('jittered by 1, a quarter', spin(Q/TAU, jit(1.0))), ('slow, 0.05', spin(0.05/TAU, expo))):
    c = record(r); print(f'   {nm:26s} {c:6.0f}: {ok(843 < c < 1203)}')
