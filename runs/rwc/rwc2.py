"""RWC run 2 (plans/rwc-plan.md): C1', C3', C4', C5'. Run from the repository's root."""
import math
import numpy as np
out = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)
v = {}
e = 0.5; P = 2*math.pi
def kep(t):
    Mn = t; E = Mn
    for _ in range(60): E -= (E - e*math.sin(E) - Mn)/(1 - e*math.cos(E))
    Ed = 1/(1 - e*math.cos(E)); b = math.sqrt(1 - e*e)
    return np.array([math.cos(E) - e, b*math.sin(E)]), np.array([-math.sin(E)*Ed, b*math.cos(E)*Ed])
x0, v0 = kep(0.0)
def a(X, Y):
    r3 = math.hypot(X, Y)**3; return -X/r3, -Y/r3
def run(kind, x, vv, h, n, every=None, sync=0.0):
    X, Y = float(x[0]), float(x[1]); U, V = float(vv[0]), float(vv[1]); rec = []
    for i in range(n):
        if kind == 'KD':
            ax, ay = a(X, Y); U += h*ax; V += h*ay; X += h*U; Y += h*V
        elif kind == 'DK':
            X += h*U; Y += h*V; ax, ay = a(X, Y); U += h*ax; V += h*ay
        elif kind == 'KDK':
            ax, ay = a(X, Y); U += h/2*ax; V += h/2*ay; X += h*U; Y += h*V; ax, ay = a(X, Y); U += h/2*ax; V += h/2*ay
        else:
            X += h/2*U; Y += h/2*V; ax, ay = a(X, Y); U += h*ax; V += h*ay; X += h/2*U; Y += h/2*V
        if every and (i + 1) % every == 0:
            ax, ay = a(X, Y); rec.append((X, Y, U + sync*h*ax, V + sync*h*ay))
    return np.array([X, Y]), np.array([U, V]), rec
def ang(s):
    X, Y, U, V = s; L = X*V - Y*U; r = math.hypot(X, Y)
    return math.atan2(-U*L - Y/r, V*L - X/r)
def prec(kind, N, x, vv, sync=0.0, orbits=100):
    _, _, rec = run(kind, x, vv, P/N, N*orbits, every=N, sync=sync)
    A = np.unwrap([ang(s) for s in rec]); return np.polyfit(np.arange(1, len(A) + 1), A, 1)[0]

# C1'
say('C1\' error at T = 3.25P'); ok = True
for kind, p in (('KD', 1), ('DK', 1), ('LF', 2)):
    errs = []
    for N in (400, 800, 1600, 3200, 6400):
        xf, _, _ = run(kind, x0, v0, P/N, int(3.25*N)); errs.append(np.linalg.norm(xf - kep(3.25*P)[0]))
    r = [errs[i]/errs[i+1] for i in range(4)]
    say(' ', kind, ['%.3e' % q for q in errs], ['%.4f' % q for q in r]); ok &= all(abs(q/2**p - 1) < 0.05 for q in r)
v["C1'"] = ok

# C3'
say('\nC3\'')
h = P/400; ax0, ay0 = a(*x0)
w0 = v0 - h/2*np.array([ax0, ay0])
xa, _, _ = run('KD', x0, w0, h, 10000); xb, _, _ = run('KDK', x0, v0, h, 10000)
same = np.linalg.norm(xa - xb)/np.linalg.norm(xb)
say('  KD from (x0, v0 - h a/2) vs KDK from (x0, v0), positions after 10^4 steps: rel %.2e' % same)
ok = same < 1e-12; ratios = []
for sgn, label in ((+0.5, 'sync v + (h/2)a'), (-0.5, 'sync v - (h/2)a, as the prediction wrote')):
    ps = []; pk = []
    for N in (200, 400, 800, 1600):
        hh = P/N; ax, ay = a(*x0); w = v0 - hh/2*np.array([ax, ay])
        ps.append(prec('KD', N, x0, w, sync=sgn)); pk.append(prec('KDK', N, x0, v0))
    rel = max(abs(ps[i]/pk[i] - 1) for i in range(4)); r = [ps[i]/ps[i+1] for i in range(3)]
    say('  %s: KD %s; KDK %s; rel %.2e; ratios %s' % (label, ['%.6e' % q for q in ps], ['%.6e' % q for q in pk], rel, ['%.4f' % q for q in r]))
    ratios.append((rel, r))
rel, r = ratios[1]  # the prediction as written
v["C3'"] = ok and rel < 1e-9 and all(abs(q/4 - 1) < 0.03 for q in r)
v["C3' (sign corrected, post hoc)"] = ok and ratios[0][0] < 1e-9 and all(abs(q/4 - 1) < 0.03 for q in ratios[0][1])

# C4'
say('\nC4\''); gaps = []
for N in (400, 800, 1600, 3200):
    p1, _, _ = run('KD', x0, v0, P/N, int(3.25*N)); p2, _, _ = run('DK', x0, v0, P/N, int(3.25*N)); gaps.append(np.linalg.norm(p1 - p2))
r = [gaps[i]/gaps[i+1] for i in range(3)]
say('  gap', ['%.3e' % g for g in gaps], ['%.4f' % q for q in r])
h = P/400; ax0, ay0 = a(*x0); vm = v0 - h*np.array([ax0, ay0])     # K^-1(z)
xa, va, _ = run('KD', x0, vm, h, 10000); axa, aya = a(*xa); vaK = va + h*np.array([axa, aya])   # K after
xb, vb, _ = run('DK', x0, v0, h, 10000)
conj = max(np.linalg.norm(xb - xa)/np.linalg.norm(xb), np.linalg.norm(vb - vaK)/np.linalg.norm(vb))
# precessions, each velocity synchronised to the position's moment: KD's v is half a kick behind, DK's half ahead
pK = prec('KD', 400, x0, vm, sync=+0.5); pD = prec('DK', 400, x0, v0, sync=-0.5)
say('  DK(z) vs K(KD(K^-1 z)): rel %.2e; precession KD %.12e DK %.12e rel %.2e' % (conj, pK, pD, abs(pK/pD - 1)))
v["C4'"] = all(abs(q/2 - 1) < 0.10 for q in r) and conj < 1e-12 and abs(pK/pD - 1) < 1e-9

# C5'
f8x = np.array([[0.97000436, -0.24308753], [-0.97000436, 0.24308753], [0.0, 0.0]])
v3 = np.array([-0.93240737, -0.86473146]); f8v = np.array([-v3/2, -v3/2, v3]); m = np.ones(3)
def accN(X, mm):
    A = np.zeros_like(X)
    for i in range(3):
        for j in range(3):
            if i != j: d = X[j] - X[i]; A[i] += mm[j]*d/np.linalg.norm(d)**3
    return A
def stepN(kind, X, V, mm, h, n):
    X = X.copy(); V = V.copy()
    for _ in range(n):
        if kind == 'KD': V += h*accN(X, mm); X += h*V
        else: X += h/2*V; V += h*accN(X, mm); X += h/2*V
    return X, V
say('\nC5\''); ok = True
for k in (3.0, 1e-3):
    for kind in ('KD', 'LF'):
        Xa, Va = stepN(kind, f8x, f8v, m, 0.01, 2000); Xb, Vb = stepN(kind, k*f8x, k*f8v, k**3*m, 0.01, 2000)
        rel = max(np.abs(Xb - k*Xa).max()/(k*np.abs(Xa).max()), np.abs(Vb - k*Va).max()/(k*np.abs(Va).max()))
        say('  k=%g %s rel %.2e' % (k, kind, rel)); ok &= rel < 1e-12
v["C5'"] = ok
say('\nverdicts:', ', '.join('%s %s' % (kk, 'not killed' if vv else 'KILLED') for kk, vv in v.items()))
open('runs/rwc/rwc-run2.txt', 'w').write('\n'.join(out) + '\n')
