"""When the thing's own moves bring the reads, does that beat set the place across? (plans/beat-across.md). The act is
that of runs/place-across/check.py at K = 2, copied unchanged, as in runs/what-rolls/spin.py; between acts the place
across is rolled about home by a spin times the wait. The waits are a thing's on a line, x = v t + sigma B(t), a read
each time it has gone one place (width 1) either way from where the last read found it; drawn from a table of such
waits made once per motion (time step 1e-3) and independent of the direction placed. Seed 28; no data."""
import numpy as np, cmath
rng = np.random.default_rng(28)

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

def waits(v, s2, n=200_000, dt=1e-3):                       # one place either way from where the last read found it
    if s2 == 0: return np.full(n, 1.0/v)
    out = np.empty(n); left = np.arange(n); x = np.zeros(n); t = np.zeros(n); sd = np.sqrt(s2*dt)
    while left.size:
        x[left] += v*dt+sd*rng.normal(size=left.size); t[left] += dt
        done = np.abs(x[left]) >= 1; out[left[done]] = t[left[done]]; left = left[~done]
    return out
def spin(w, table):                                         # roll = spin times a wait from the table, one a place
    return lambda j, m, K: w*rng.choice(table, len(j))
ok = lambda b: 'held' if b else 'KILLED'
OUT, Q4, J5 = 0.3757, 0.4914, 0.4526                         # place-across's random roll and quarter; what-rolls' d = 1/2
harm = lambda tb: abs(np.exp(1j*np.pi*tb/tb.mean()).mean()) # the roll's harmonic mod a half turn, a quarter on the mean

wander = waits(0.0, 1.0)
drift = {c: waits(1.0, c) for c in (0.01, 0.1, 0.3, 1.0)}
M0 = (1+0.5826*np.sqrt(1e-3))**2                            # steps of 1e-3 move the edge out by 0.5826 sd (Broadie, Glasserman, Kou 1997)
print(f'B0. The tables: wander mean wait {M0:.4f} (1, its edge moved by the step) within 1%; harmonics within 0.02 of the exact 0.349 and 0.642')
h0 = abs(1/cmath.cosh(cmath.sqrt(-2j*np.pi)))
print(f'   wander: mean {wander.mean():.4f}, var/mean^2 {wander.var()/wander.mean()**2:.3f} (exact 2/3), harmonic '
      f'{harm(wander):.4f} (exact {h0:.4f}): {ok(abs(wander.mean()/M0-1) < .01 and abs(harm(wander)-h0) < .02)}')
hd = abs(cmath.exp(10*(1-cmath.sqrt(1-2j*np.pi/10))))
print(f'   drift, sigma^2/v = 0.1: harmonic {harm(drift[0.1]):.4f} (exact {hd:.4f}): {ok(abs(harm(drift[0.1])-hd) < .02)}')
for c in (0.01, 0.3, 1.0): print(f'   drift, sigma^2/v = {c}: harmonic {harm(drift[c]):.4f}, var/mean^2 {drift[c].var()/drift[c].mean()**2:.3f}')

steady = np.full(10, 1.0)
print('B1. Going on steadily: the quarter roll, within 0.002 of', Q4)
a, ea = narrowing(spin(np.pi/2, steady)); print(f'   {a:.4f} +- {ea:.4f}: {ok(abs(a-Q4) < .002)}')
print('B2. Going on with noise, a quarter on the mean: shares fall as sigma^2/v grows; at 0.01 within 0.01 of', Q4)
sh = []
for c in (0.01, 0.1, 0.3, 1.0):
    tb = drift[c]; a, ea = narrowing(spin(np.pi/2/tb.mean(), tb)); sh.append(a); print(f'   sigma^2/v = {c}: {a:.4f} +- {ea:.4f}')
print(f'   falling: {ok(all(sh[i] > sh[i+1] for i in range(3)))}; first: {ok(abs(sh[0]-Q4) < .01)}')
print('B3. Wandering, a quarter on the mean: between', OUT, 'and', J5)
a, ea = narrowing(spin(np.pi/2/wander.mean(), wander)); print(f'   {a:.4f} +- {ea:.4f}: {ok(OUT < a < J5)}')
print('B4. Wandering, spin 4 pi a mean wait: within 0.01 of', OUT)
a, ea = narrowing(spin(4*np.pi/wander.mean(), wander)); print(f'   {a:.4f} +- {ea:.4f}: {ok(abs(a-OUT) < .01)}')
print('B5. Records: ten acts, a million places, chi2 on 1023 within 843 to 1203')
for nm, r in (('steady, a quarter', spin(np.pi/2, steady)), ('wander, a quarter', spin(np.pi/2/wander.mean(), wander)),
              ('wander, 4 pi', spin(4*np.pi/wander.mean(), wander))):
    c = record(r); print(f'   {nm:20s} {c:6.0f}: {ok(843 < c < 1203)}')
