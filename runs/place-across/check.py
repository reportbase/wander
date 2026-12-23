"""What sets which place lies across from one act to the next? Home a = (1, 0, 0); the hemisphere in front, evenly
weighted. An act at K = 2: cut the line through home toward the place across at one thumb (near 0, far 1), keep the
side, lay it over the whole again (angle doubled about the axis, brought back in front by a half turn about the axis).
Then a rule rolls the place across about home. Seed 12; fixed sizes, no data."""
import numpy as np
import sympy as sp
rng = np.random.default_rng(12)

def points(n):
    v = rng.normal(size=(n, 3)); v[:, 0] = np.abs(v[:, 0]); return v/np.linalg.norm(v, axis=1)[:, None]
def frame(ph, z):
    r = np.sqrt(np.maximum(1-z*z, 0)); c, s = np.cos(ph), np.sin(ph)
    return np.stack([r*c, r*s, z], 1), np.stack([-s, c, 0*z], 1), np.stack([-z*c, -z*s, r], 1)
def roll(v, g):
    c, s = np.cos(g), np.sin(g); return np.stack([v[:, 0], c*v[:, 1]+s*v[:, 2], -s*v[:, 1]+c*v[:, 2]], 1)
def act(x, K=2):
    ph = np.arctan2(x[:, 1], x[:, 0]); q = np.floor(K*ph/np.pi+.5); return ph, q.astype(int) % K, K*ph-q*np.pi
Q = np.pi/2
RULES = {
 'never rolled':                      lambda j, m, K: 0*j,
 'an eighth roll every act':          lambda j, m, K: 0*j+Q/2,
 'a quarter roll every act':          lambda j, m, K: 0*j+Q,
 'a third of a half roll every act':  lambda j, m, K: 0*j+np.pi/3,
 'one radian every act':              lambda j, m, K: 0*j+1.0,
 'a quarter roll when far is kept':   lambda j, m, K: j*Q,
 'a quarter roll when near is kept':  lambda j, m, K: (1-j)*Q,
 'rolled at random, from outside':    lambda j, m, K: rng.uniform(0, np.pi, len(j)),
}
def narrowing(rule, K=2, n=4000, burn=50, T=600, slot=False):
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
    c = np.bincount(w, minlength=K**acts); e = n/len(c); return ((c-e)**2/e).sum(), len(c)-1

print('1. NOTHING IN THE PAIR REACHES THE THIRD MEMBER (symbols; c is the third)')
a, b, c, t = sp.symbols('a b c t', positive=True); r = sp.sqrt(a*a+b*b); S = a*a+b*b+c*c
for name, (p, q, w) in {'relate by t': ((a-b*t)/sp.sqrt(1+t*t), (b+a*t)/sp.sqrt(1+t*t), c), 'the exchange': (b, a, c),
                        'the handover': ((a*a-b*b)/r, 2*a*b/r, c), 'read back a quarter': (b, -a, c)}.items():
    print(f'   {name}: whole kept {sp.simplify(p*p+q*q+w*w-S) == 0}, c untouched {w == c}')

print('2. THE RECORD CANNOT TELL THE RULE. Ten acts, a million places, chi2 on 1023 (sd 45): every record alike')
for k, f in RULES.items(): print(f'   {k:34s} {record(f)[0]:7.0f}')

print('3. WHAT THE RULE DOES CHANGE. Each act halves what is left. Its share across the narrower way (0 never placed, 1/2 evenly)')
for k, f in RULES.items(): w, e = narrowing(f); print(f'   {k:34s} {w:.4f} +- {e:.4f}')

print('4. THE KEPT SLOT AS A POINTER: slot j of K points at the place across j/K of the way round (a half turn in all)')
for K in (2, 3, 4, 5, 8, 16):
    f = lambda j, m, K: j*np.pi/K; g = lambda j, m, K: 0*j+Q; h = lambda j, m, K: rng.uniform(0, np.pi, len(j))
    acts = {2: 10, 3: 6, 4: 5, 5: 4, 8: 3, 16: 2}[K]; x2, d = record(f, K, acts)
    print(f'   K = {K:2d}: records chi2 {x2:.0f} on {d}; narrower way {narrowing(f, K, 2000, 50, 300)[0]:.4f}; a quarter roll every act {narrowing(g, K, 2000, 50, 300)[0]:.4f}; from outside {narrowing(h, K, 2000, 50, 300)[0]:.4f}')

print('5. PAST THE HORIZON, three ways to bring (-p, b, c) back into the wedge by a turn')
for nm, M in {'about c (the axis)': [[0,1,0],[-1,0,0],[0,0,1]], 'about b (the across)': [[0,0,1],[0,1,0],[-1,0,0]], 'about a (home): the half turn about b = c': [[-1,0,0],[0,0,1],[0,1,0]]}.items():
    M = sp.Matrix(M); print(f'   {nm}: a turn {M.det() == 1}, (-p, b, c) ->', tuple(M*sp.Matrix([-sp.Symbol("p"), b, c])))
def fold(n=1_000_000, acts=10):
    x = np.abs(points(n)); w = np.zeros(n, int)
    for m in range(acts):
        ph = np.arctan2(x[:, 1], x[:, 0]); y = frame(2*ph, x[:, 2])[0]; j = (y[:, 0] < 0).astype(int); w = 2*w+j
        x = np.where(j[:, None] == 1, y[:, [0, 2, 1]]*[-1, 1, 1], y)
    q = np.bincount(w, minlength=2**acts); e = n/len(q); return ((q-e)**2/e).sum()
def foldn(n=4000, burn=50, T=600):
    x = np.abs(points(n)); v = rng.normal(size=(n, 3)); v -= (v*x).sum(1)[:, None]*x; tot = np.zeros(n)
    for m in range(burn+T):
        ph = np.arctan2(x[:, 1], x[:, 0]); z = x[:, 2]; _, s, h = frame(ph, z); y, s2, h2 = frame(2*ph, z)
        v = 2*(v*s).sum(1)[:, None]*s2+(v*h).sum(1)[:, None]*h2; f = (y[:, 0] < 0)[:, None]
        x = np.where(f, y[:, [0, 2, 1]]*[-1, 1, 1], y); v = np.where(f, v[:, [0, 2, 1]]*[-1, 1, 1], v)
        x = np.abs(x)/np.linalg.norm(x, axis=1)[:, None]; L = np.linalg.norm(v, axis=1); v /= L[:, None]
        if m >= burn: tot += np.log2(L)
    return 1-(tot/T).mean()
print(f'   brought back about home, so b and c change over each time far is kept: chi2 {fold():.0f} on 1023; narrower way {foldn():.4f}')

print('6. FIXED ROLLS, every act, K = 2 (degrees: share across the narrower way; the same at 180 less the roll)')
print('   ' + ', '.join(f'{d}: {narrowing(lambda j, m, K: 0*j+np.radians(d), 2, 1500, 40, 300)[0]:.4f}' for d in (5, 15, 30, 45, 60, 70, 80, 85, 90, 95, 120)))
print('7. A RULE THAT LOOKS AT THE PLACE ITSELF: the place across always turned to where the thing lies')
x = points(1_000_000); w = 0
for m in range(10):
    x = roll(x, np.arctan2(x[:, 2], x[:, 1])); ph, j, p2 = act(x); x = frame(p2, x[:, 2])[0]; w = w*2+j
    if m == 0: print(f'   the first act keeps near {np.mean(j == 0):.4f} of the time, not half')
q = np.bincount(w, minlength=1024); e = 1e6/1024; print(f'   ten acts: chi2 {((q-e)**2/e).sum():.0f} on 1023, the record leans')
