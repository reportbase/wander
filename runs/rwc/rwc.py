"""RWC run 1: gravity as a read-write cycle (plans/rwc-plan.md).

Read (K): each body takes the pull at its place from the others' current writes, v += h*a.
Write (D): each body puts itself down a step on, x += h*v.
Run from the repository's root: python3 runs/rwc/rwc.py
"""
import math
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

out = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)
verdict = {}

# ---------------- C0: one oscillator, exact ----------------
w, h = sp.symbols('w h', positive=True)
K = sp.Matrix([[1, 0], [-w**2*h, 1]])
D = lambda t: sp.Matrix([[1, t], [0, 1]])
M = sp.simplify(D(h/2)*K*D(h/2))
det = sp.simplify(M.det()); tr = sp.simplify(M.trace())
say('C0 leapfrog matrix', M.tolist(), 'det', det, 'trace', tr)
x = sp.symbols('x', positive=True)  # x = w*h
phi = 2*sp.asin(x/2)
ser = sp.series(phi/x - 1, x, 0, 6).removeO()
say('C0 phi/(wh) - 1 =', sp.expand(ser))
cos_ok = sp.simplify(sp.cos(phi) - (1 - x**2/2)) == 0
# rational check at wh^2 = 1/2: cos phi = 3/4
r = sp.Rational(1, 2); cphi = 1 - r/2
Mr = M.subs({w: 1, h: sp.sqrt(r)})
past = sp.Abs((M.trace()).subs({w: 1, h: sp.Rational(21, 10)})) > 2
c0 = det == 1 and sp.simplify(tr - (2 - w**2*h**2)) == 0 and cos_ok and \
     sp.simplify(ser - x**2/24 - sp.Rational(3, 640)*x**4) == 0 and past
say('C0 cos phi at (wh)^2 = 1/2:', cphi, '; |trace| at wh = 2.1:', (M.trace()).subs({w: 1, h: sp.Rational(21, 10)}))
verdict['C0'] = c0

# ---------------- central problem, GM = 1, a = 1, e = 0.5 ----------------
e = 0.5; a = 1.0; P = 2*math.pi
def kepler_state(t):
    Mn = 2*math.pi*t/P; E = Mn
    for _ in range(60): E -= (E - e*math.sin(E) - Mn)/(1 - e*math.cos(E))
    x = a*(math.cos(E) - e); y = a*math.sqrt(1 - e*e)*math.sin(E)
    Ed = (2*math.pi/P)/(1 - e*math.cos(E))
    return np.array([x, y]), np.array([-a*math.sin(E)*Ed, a*math.sqrt(1 - e*e)*math.cos(E)*Ed])
x0, v0 = kepler_state(0.0)

def acc(x):
    r2 = x[0]*x[0] + x[1]*x[1]; r3 = r2*math.sqrt(r2)
    return -x[0]/r3, -x[1]/r3

def run(kind, x, v, h, n, every=None):
    X, Y = float(x[0]), float(x[1]); U, V = float(v[0]), float(v[1])
    rec = []
    for i in range(n):
        if kind == 'KD':
            ax, ay = acc((X, Y)); U += h*ax; V += h*ay; X += h*U; Y += h*V
        elif kind == 'DK':
            X += h*U; Y += h*V; ax, ay = acc((X, Y)); U += h*ax; V += h*ay
        else:  # leapfrog D/2 K D/2
            X += 0.5*h*U; Y += 0.5*h*V; ax, ay = acc((X, Y)); U += h*ax; V += h*ay; X += 0.5*h*U; Y += 0.5*h*V
        if every and (i + 1) % every == 0: rec.append((X, Y, U, V))
    return np.array([X, Y]), np.array([U, V]), rec

# C1: the limit
say('\nC1 position error at T = 3P')
c1 = True
for kind, p in (('KD', 1), ('DK', 1), ('LF', 2)):
    errs = []
    for N in (400, 800, 1600, 3200, 6400):
        h_ = P/N; xe, _ = kepler_state(3*P)
        xf, _, _ = run(kind, x0, v0, h_, 3*N)
        errs.append(np.linalg.norm(xf - xe))
    rat = [errs[i]/errs[i+1] for i in range(len(errs) - 1)]
    say(' ', kind, ['%.3e' % q for q in errs], 'ratios', ['%.4f' % q for q in rat])
    ok = all(abs(q/2**p - 1) < 0.05 for q in rat)
    c1 &= ok
verdict['C1'] = c1

# C3: precession of the LRL vector per orbit
def lrl_angle(s):
    X, Y, U, V = s; L = X*V - Y*U; r = math.hypot(X, Y)
    Ax = V*L - X/r; Ay = -U*L - Y/r
    return math.atan2(Ay, Ax)
def precession(kind, N, orbits=100, x=x0, v=v0):
    _, _, rec = run(kind, x, v, P/N, N*orbits, every=N)
    ang = np.unwrap([lrl_angle(s) for s in rec])
    t = np.arange(1, len(ang) + 1)
    return np.polyfit(t, ang, 1)[0]
say('\nC3 precession per orbit (rad)')
c3 = True; prec = {}
for kind in ('LF', 'KD'):
    ps = [precession(kind, N) for N in (200, 400, 800, 1600)]
    prec[kind] = ps
    rat = [ps[i]/ps[i+1] for i in range(3)]
    say(' ', kind, ['%.6e' % q for q in ps], 'ratios', ['%.4f' % q for q in rat])
    c3 &= all(abs(q/4 - 1) < 0.03 for q in rat)
verdict['C3'] = c3

# C4: KD vs DK
say('\nC4')
gaps = []
for N in (400, 800, 1600, 3200):
    a1, _, _ = run('KD', x0, v0, P/N, 3*N); a2, _, _ = run('DK', x0, v0, P/N, 3*N)
    gaps.append(np.linalg.norm(a1 - a2))
grat = [gaps[i]/gaps[i+1] for i in range(3)]
say('  KD-DK gap at 3P', ['%.3e' % g for g in gaps], 'ratios', ['%.4f' % g for g in grat])
h4 = P/400; ax, ay = acc(x0); vk = v0 + h4*np.array([ax, ay])   # K(z0): x unchanged, v kicked
xa, va, _ = run('KD', x0, vk, h4, 10000)                        # KD^n(K z)
ax2, ay2 = acc(xa); vb_pred = va - h4*np.array([ax2, ay2])      # K^-1 applied
xb, vb, _ = run('DK', x0, v0, h4, 10000)                        # DK^n(z)
conj = max(np.linalg.norm(xb - xa)/np.linalg.norm(xb), np.linalg.norm(vb - vb_pred)/np.linalg.norm(vb))
pk = precession('KD', 400, x=x0, v=vk); pd = precession('DK', 400)
say('  conjugacy DK^n(z) vs K^-1 KD^n K(z), rel %.2e' % conj, '; precession KD(from Kz) %.12e DK %.12e rel %.2e' % (pk, pd, abs(pk/pd - 1)))
verdict['C4'] = all(abs(g/2 - 1) < 0.10 for g in grat) and conj < 1e-12 and abs(pk/pd - 1) < 1e-9

# ---------------- N-body for C2, C5, C6 ----------------
def accN(X, m, G=1.0):
    A = np.zeros_like(X)
    for i in range(len(m)):
        for j in range(len(m)):
            if i != j:
                d = X[j] - X[i]; A[i] += G*m[j]*d/np.linalg.norm(d)**3
    return A
def stepN(kind, X, Vv, m, h, n, G=1.0):
    X = X.copy(); Vv = Vv.copy()
    for _ in range(n):
        if kind == 'KD': Vv += h*accN(X, m, G); X += h*Vv
        elif kind == 'DK': X += h*Vv; Vv += h*accN(X, m, G)
        else: X += 0.5*h*Vv; Vv += h*accN(X, m, G); X += 0.5*h*Vv
    return X, Vv
def PL(X, Vv, m):
    Pt = (m[:, None]*Vv).sum(0); Lt = (m*(X[:, 0]*Vv[:, 1] - X[:, 1]*Vv[:, 0])).sum()
    scale = (m*np.linalg.norm(X, axis=1)*np.linalg.norm(Vv, axis=1)).sum()
    return Pt, Lt, scale

# figure eight
f8x = np.array([[0.97000436, -0.24308753], [-0.97000436, 0.24308753], [0.0, 0.0]])
v3 = np.array([-0.93240737, -0.86473146])
f8v = np.array([-v3/2, -v3/2, v3]); f8m = np.ones(3); T8 = 6.32591398
# a binary with drift
bx = np.array([[0.0, 0.0], [1.0, 0.0]]); bm = np.array([1.0, 0.5]); bv = np.array([[0.1, -0.2], [0.3, 0.9]])

say('\nC2 momentum and angular momentum')
c2 = True
for name, X, Vv, m in (('binary', bx, bv, bm), ('figure eight', f8x, f8v, f8m)):
    for kind in ('KD', 'DK', 'LF'):
        for h_ in (0.01, 0.002):
            P0, L0, s0 = PL(X, Vv, m); X1, V1 = stepN(kind, X, Vv, m, h_, 10000)
            P1, L1, s1 = PL(X1, V1, m)
            dev = max(np.abs(P1 - P0).max(), abs(L1 - L0))/max(s0, s1)
            c2 &= dev < 1e-12
            say('  %s %s h=%g  dev %.2e' % (name, kind, h_, dev))
def energy(X, U, V, Y): return 0.5*(U*U + V*V) - 1/math.hypot(X, Y)
def band(N, orbits):
    h_ = P/N; X, Y = x0; U, V = v0; E0 = energy(X, U, V, Y)
    first = last = 0.0; n = N*orbits
    for i in range(n):
        X += 0.5*h_*U; Y += 0.5*h_*V; r3 = math.hypot(X, Y)**3; U -= h_*X/r3; V -= h_*Y/r3; X += 0.5*h_*U; Y += 0.5*h_*V
        d = abs(energy(X, U, V, Y) - E0)
        if i < 100*N: first = max(first, d)
        if i >= n - 100*N: last = max(last, d)
    return first, last
f200, l200 = band(200, 10000); f400, _ = band(400, 100)
say('  energy band LF P/200: first 100 orbits %.4e, last 100 of 10^4 %.4e; P/400 %.4e; ratio %.4f' % (f200, l200, f400, f200/f400))
c2 &= abs((f200/f400)/4 - 1) < 0.10 and l200/f200 < 1.5 and f200/l200 < 1.5
verdict['C2'] = c2

# C5 the scale test
say('\nC5')
c5 = True
for k in (3.0, 1e-3):
    for kind in ('KD', 'LF'):
        Xa, Va = stepN(kind, f8x, f8v, f8m, 0.01, 2000)
        Xb, Vb = stepN(kind, k*f8x, f8v.copy(), k**3*f8m, 0.01, 2000)
        rel = max(np.abs(Xb - k*Xa).max()/k, np.abs(Vb - Va).max())
        c5 &= rel < 1e-12*max(1, np.abs(Xa).max())*100
        say('  k=%g %s rel %.2e' % (k, kind, rel))
# directions read unchanged
d1 = f8x[1] - f8x[0]; dk = 3*f8x[1] - 3*f8x[0]
du = np.abs(d1/np.linalg.norm(d1) - dk/np.linalg.norm(dk)).max()
Xc, _ = stepN('LF', 3*f8x, f8v.copy(), f8m, 0.01, 2000); Xa, _ = stepN('LF', f8x, f8v, f8m, 0.01, 2000)
moved = np.abs(Xc - 3*Xa).max()
say('  unit vectors unchanged by k=3: %.1e; lengths x3 masses kept: moved %.3e' % (du, moved))
c5 &= du < 1e-15 and moved > 1e-3
verdict['C5'] = c5

# C6 figure eight against a reference
def rhs(t, y):
    X = y[:6].reshape(3, 2); Vv = y[6:].reshape(3, 2)
    return np.concatenate([Vv.ravel(), accN(X, f8m).ravel()])
ref = solve_ivp(rhs, (0, T8), np.concatenate([f8x.ravel(), f8v.ravel()]), method='DOP853', rtol=1e-13, atol=1e-15)
Xref = ref.y[:6, -1].reshape(3, 2)
errs = []
for N in (500, 1000, 2000, 4000, 8000):
    Xf, _ = stepN('LF', f8x, f8v, f8m, T8/N, N); errs.append(np.abs(Xf - Xref).max())
rat = [errs[i]/errs[i+1] for i in range(4)]
say('\nC6 figure eight LF error at T', ['%.3e' % q for q in errs], 'ratios', ['%.4f' % q for q in rat])
verdict['C6'] = all(abs(q/4 - 1) < 0.05 for q in rat)

say('\nverdicts:', ', '.join('%s %s' % (kk, 'not killed' if vv else 'KILLED') for kk, vv in verdict.items()))
open('runs/rwc/rwc-run1.txt', 'w').write('\n'.join(out) + '\n')
