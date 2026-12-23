"""What a record of acts leaves untold about time. Every scene here is made by hand; no data. Seed 23.
A record gives, act by act, the shares (angles) read from vantages among the things. How far apart in time the acts are is not given:
the acts' times are unknowns beside the places, the motions and the masses, and we count what is left free, and how much of it is time's."""
import numpy as np
rng = np.random.default_rng(23)
print('1. THE ORDER ALONE. two things that repeat, a at rate 1 and b at rate 0.6180339887; the record: whose round ends next')
r = (5**.5-1)/2; n = 100000
A, B = np.arange(1, n+1)*1., np.arange(1, int(n*r)+1)/r
order = lambda A, B: np.argsort(np.r_[A, B], kind='stable') >= len(A)
w = order(A, B)
for nm, g in (('spaced as t^3', lambda t: t**3), ('as log(1 + t)', np.log1p), ('as t + 0.9 sin t', lambda t: t+.9*np.sin(t))):
    print(f'   {nm:<18} places where the order differs: {(order(g(A), g(B)) != w).sum()}')
for k in (100, 1000, 10000, 100000):
    b = w[:k].sum(); print(f'   first {k:>6} ends: b/a = {b/(k-b):.6f}, off by {abs(b/(k-b)-r):.1e}')
print('2. WHAT IS LEFT FREE when the acts\' times are unknown (small changes; two or three vantages among the things)')
iu = lambda k: np.triu_indices(k, 1)
def shares(X, P):
    """cosines between the things seen from each vantage, X (things, 3)"""
    out = []
    for p in P:
        d = np.delete(X, p, 0)-X[p]; d = d/np.sqrt((d*d).sum(1))[:, None]; i, j = iu(len(d)); out.append((d[i]*d[j]).sum(1))
    return np.concatenate(out)
def jac(f, x, h=1e-30):                                   # complex step: exact to rounding
    J = []
    for i in range(len(x)):
        y = x.astype(complex); y[i] += 1j*h; J.append(f(y).imag/h)
    return np.array(J).T
def count(f, x, nt, t):
    """free numbers left, and those of them that move the times; the times' part set against 1, t, t^2"""
    J = jac(f, x); J = J/np.linalg.norm(J, axis=0).clip(1e-300); sc = np.linalg.norm(jac(f, x), axis=0).clip(1e-300)
    u, s, vt = np.linalg.svd(J); s = np.r_[s, np.zeros(len(x)-len(s))]; k = (s < 1e-9*s[0]).sum(); gap = s[len(x)-k-1]/max(s[len(x)-k], 1e-300)
    N = vt[len(x)-k:]/sc                                  # back to the unknowns' own units
    if not nt: return k, 0, gap, ''
    T = N[:, -nt:]; q = np.linalg.svd(T)[1]; kt = (q > 1e-7*q[0]).sum(); basis = np.linalg.svd(T)[2][:kt]; fit = []
    for p in range(3):
        v = t**p/np.linalg.norm(t**p); fit.append(np.linalg.norm(v-basis.T@(basis@v)) < 1e-6)
    return k, kt, gap, ', '.join(nm for nm, ok in zip(('start', 'pace', 't^2'), fit) if ok)
t = np.sort(rng.uniform(0, 1.6, 8)); X0 = rng.normal(size=(6, 3))*2; V0 = rng.normal(size=(6, 3))*.6
def free(x, P=(0, 1), link=False):
    X, V, T = x[:18].reshape(6, 3), x[18:36].reshape(6, 3), x[36:]
    if link: V = V.copy(); V[1] = V[0]                    # two of the things keep their distance: a length carried
    return np.concatenate([shares(X+V*s, P) for s in T])
def fall(x, rate=0., P=(0, 1, 2), n=5, steps=40):
    X, V, m, T = x[:3*n].reshape(n, 3), x[3*n:6*n].reshape(n, 3), x[6*n:7*n], x[7*n:]
    def a(X):
        d = X[None]-X[:, None]; r2 = (d*d).sum(2)+np.eye(n); return ((m[None]*(1-np.eye(n))/r2**1.5-rate*m[None]*0+rate*(1-np.eye(n)))[..., None]*d).sum(1)
    out, now = [], 0
    for s in T:
        h = (s-now)/steps; now = s
        for _ in range(steps):
            k1, l1 = V, a(X); k2, l2 = V+h/2*l1, a(X+h/2*k1); k3, l3 = V+h/2*l2, a(X+h/2*k2); k4, l4 = V+h*l3, a(X+h*k3)
            X = X+h/6*(k1+2*k2+2*k3+k4); V = V+h/6*(l1+2*l2+2*l3+l4)
        out.append(shares(X, P))
    return np.concatenate(out)
print(f'   {"":<52}{"left free":>10}{"of them time\'s":>16}   which')
k = count(lambda x: shares(x.reshape(6, 3), (0, 1)), X0.ravel(), 0, t)
print(f'   {"things that move anyhow, eight acts":<52}{str(k[0])+" an act":>10}{"all eight":>16}   (the times enter nowhere; gap {k[2]:.0e})')
x = np.r_[X0.ravel(), V0.ravel(), t]
rows = [('things left to themselves, going evenly', free, x)]
rows.append(('the same, seen from three vantages', lambda x: free(x, (0, 1, 2)), x))
g = lambda y: free(np.r_[y[:21], y[18:21], y[21:]], link=True)          # V1 = V0 dropped from the unknowns
rows.append(('the same, two of them keeping their distance', g, np.r_[x[:21], x[24:]]))
xm = np.r_[X0[:5].ravel(), V0[:5].ravel(), np.array([1., .7, 1.4, .9, 1.2]), t]
rows.append(('things that pull on each other', fall, xm))
rows.append(('the same, and a push outward with a rate of its own', lambda x: fall(x, .8), xm))
for nm, f, y in rows:
    k, kt, gap, which = count(f, y, 8, t); print(f'   {nm:<52}{k:>10}{kt:>16}   {which}; gap {gap:.0e}')
print('3. THE THIRD NUMBER. things going evenly, and the same with t -> t/(1 + ct), every distance divided by 1 + ct')
c = .7; T2 = t/(1+c*t); X2 = X0; V2 = V0-c*X0            # (X0 + V0 t)/(1 + ct) = X0 + (V0 - c X0) t/(1 + ct)
a = np.array([shares(X0+V0*s, range(6)) for s in t]); b = np.array([shares(X2+V2*s, range(6)) for s in T2])
print(f'   largest change in any share, all six vantages, eight acts: {np.abs(a-b).max():.1e}')
print(f'   the first gaps between acts {np.round(np.diff(t)[:4], 3)}, the second {np.round(np.diff(T2)[:4], 3)}: ratios {np.round((np.diff(T2)/np.diff(t))[:4], 3)}')
