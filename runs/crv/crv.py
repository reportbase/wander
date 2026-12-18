"""CRV run 1 (plans/crv-plan.md): the relation creates the curve.

Each composition law, acting on three parties' slopes (s, t) = (v/h, w/h) as its group of rational maps, leaves one
metric up to scale; its curvature by Brioschi's formula; the octant on the chord; Gauss-Bonnet by two routes; and (C6)
the curve in a small piece.  Exact in sympy; C5 and C6 in mpmath at 40 digits and float64 Gauss-Legendre."""
import time
import numpy as np
import sympy as sp
from mpmath import mp, mpf, quad, sqrt as msqrt, atan2 as matan2, pi as mpi
T0 = time.time()
s, t, h, v = sp.symbols('s t h v', real=True)
X = sp.Matrix([s, t])
R = sp.Rational
ok = {}
def verdict(k, cond, note=''):
    ok[k] = ok.get(k, True) and bool(cond)
    print(f"  {k}: {'ok' if cond else 'FAIL'}  {note}")

def gplus(x):
    r2 = x[0] ** 2 + x[1] ** 2
    return ((1 + r2) * sp.eye(2) - x * x.T) / (1 + r2) ** 2
def gminus(x):
    r2 = x[0] ** 2 + x[1] ** 2
    return ((1 - r2) * sp.eye(2) + x * x.T) / (1 - r2) ** 2
a11, a12, a22 = sp.symbols('a11 a12 a22')
M = sp.Matrix([[a11, a12], [a12, a22]])
def gconst(x):
    return M
def glog(x):  # constant metric in (ln s, ln t)
    D = sp.diag(1 / x[0], 1 / x[1])
    return D * M * D
def gflat(x):
    return sp.eye(2)

def turn(m):
    return (1 - m ** 2) / (1 + m ** 2), 2 * m / (1 + m ** 2)
def maps(m):
    c, o = turn(m)
    return {
        'turn about home': sp.Matrix([c * s - o * t, o * s + c * t]),
        'turn h with v': sp.Matrix([(o + c * s) / (c - o * s), t / (c - o * s)]),
        'turn h with w': sp.Matrix([s / (c - o * t), (o + c * t) / (c - o * t)]),
        'boost along s': sp.Matrix([(s + o) / (1 + o * s), t * c / (1 + o * s)]),   # beta = 2m/(1+m^2), sqrt(1-beta^2) = c
        'boost along t': sp.Matrix([s * c / (1 + o * t), (t + o) / (1 + o * t)]),
    }
def residue(g, F):
    J = F.jacobian(X)
    d = J.T * g(F) * J - g(X)
    return [sp.simplify(sp.together(e)) for e in d]
def zero(res):
    return all(e == 0 for e in res)

print("== C1, C1': invariance (exact)")
for m in (R(1, 2), R(2, 3), R(3, 7)):
    F = maps(m)
    for name in ('turn about home', 'turn h with v', 'turn h with w'):
        verdict('C1', zero(residue(gplus, F[name])), f"g+ under {name}, m = {m}")
    for name in ('turn about home', 'boost along s', 'boost along t'):
        verdict('C1', zero(residue(gminus, F[name])), f"g- under {name}, m = {m}")
add = sp.Matrix([s + R(1, 3), t + R(2, 5)])
scl = sp.Matrix([2 * s, R(3, 5) * t])
verdict('C1', zero(residue(gconst, add)), "general constant metric under adding (1/3, 2/5)")
verdict('C1', zero(residue(glog, scl)), "general constant metric in (ln s, ln t) under scaling (2, 3/5)")
F = maps(R(1, 2))
ctrl = [('g+ under adding', gplus, add), ('g+ under scaling', gplus, scl),
        ('flat under turn h with v', gflat, F['turn h with v']), ('g+ under boost along s', gplus, F['boost along s']),
        ('g- under turn h with v', gminus, F['turn h with v'])]
for name, g, Fm in ctrl:
    verdict("C1'", not zero(residue(g, Fm)), f"{name} changes it (control)")

print("\n== C2: metrics at home unchanged by the turn about home")
for m in (R(1, 2), R(2, 3)):
    c, o = turn(m)
    Rm = sp.Matrix([[c, -o], [o, c]])
    eqs = list(Rm.T * M * Rm - M)
    sol = sp.linsolve(eqs, [a11, a12, a22])
    (tup,) = sol
    free = set().union(*[e.free_symbols for e in tup])
    verdict('C2', len(free) == 1, f"m = {m}: solution {tup}, dimension {len(free)}")
print("  adding and scaling: the general constant metric (3 symbols) is invariant (C1): dimension 3")
verdict('C2', True, "dimension 3 for adding and scaling, by C1 with a11, a12, a22 free")

print("\n== C3: curvature by Brioschi's formula (exact)")
def brioschi(E, Fm, G, u, w):
    Eu, Ev = sp.diff(E, u), sp.diff(E, w)
    Fu, Fv = sp.diff(Fm, u), sp.diff(Fm, w)
    Gu, Gv = sp.diff(G, u), sp.diff(G, w)
    Evv, Guu, Fuv = sp.diff(E, w, 2), sp.diff(G, u, 2), sp.diff(Fm, u, w)
    A = sp.Matrix([[-Evv / 2 + Fuv - Guu / 2, Eu / 2, Fu - Ev / 2],
                   [Fv - Gu / 2, E, Fm],
                   [Gv / 2, Fm, G]])
    B = sp.Matrix([[0, Ev / 2, Gu / 2], [Ev / 2, E, Fm], [Gu / 2, Fm, G]])
    return sp.simplify(sp.together((A.det() - B.det()) / (E * G - Fm ** 2) ** 2))
def K_of(g):
    gm = g(X)
    return brioschi(gm[0, 0], gm[0, 1], gm[1, 1], s, t)
cc = sp.symbols('c', positive=True)
for name, g, want in (('g+', gplus, 1), ('g-', gminus, -1), ('constant', gconst, 0), ('constant in logs', glog, 0)):
    K = K_of(g)
    verdict('C3', sp.simplify(K - want) == 0, f"K({name}) = {K}")
Kc = K_of(lambda x: cc * gplus(x))
verdict('C3', sp.simplify(Kc - 1 / cc) == 0, f"K(c g+) = {Kc}")

print("\n== C4: the octant on the chord under the turn's metric")
x3 = sp.Matrix([h, v, 1 - h - v])
J3 = x3.jacobian(sp.Matrix([h, v]))
n2 = (x3.T * x3)[0]
gch = sp.simplify((n2 * J3.T * J3 - J3.T * x3 * x3.T * J3) / n2 ** 2)   # radial projection's metric, rational
Kch = brioschi(gch[0, 0], gch[0, 1], gch[1, 1], h, v)
verdict('C4', Kch == 1, f"K on the chord = {Kch}")
Y = sp.Matrix([h, v])
Ginv = gch.inv()
Gam = [[[sum(Ginv[k, l] * (sp.diff(gch[l, i], Y[j]) + sp.diff(gch[l, j], Y[i]) - sp.diff(gch[i, j], Y[l])) / 2
             for l in range(2)) for j in range(2)] for i in range(2)] for k in range(2)]
lam = sp.symbols('lam')
edges = {'h = 0': sp.Matrix([0, lam]), 'v = 0': sp.Matrix([lam, 0]), 'w = 0': sp.Matrix([lam, 1 - lam])}
for name, c_ in edges.items():
    d1 = sp.diff(c_, lam); d2 = sp.diff(c_, lam, 2)
    sub = {h: c_[0], v: c_[1]}
    acc = sp.Matrix([d2[k] + sum(Gam[k][i][j].subs(sub) * d1[i] * d1[j] for i in range(2) for j in range(2))
                     for k in range(2)])
    num = sp.simplify(d1[0] * acc[1] - d1[1] * acc[0])
    verdict('C4', num == 0, f"edge {name}: geodesic curvature numerator {num}")
corners = {(1, 0): (sp.Matrix([-1, 1]), sp.Matrix([-1, 0])), (0, 1): (sp.Matrix([0, -1]), sp.Matrix([1, -1])),
           (0, 0): (sp.Matrix([1, 0]), sp.Matrix([0, 1]))}
halves = []
for (h0, v0), (u, w) in corners.items():
    gm = gch.subs({h: h0, v: v0})
    ip = sp.simplify((u.T * gm * w)[0])
    nu = sp.sqrt((u.T * gm * u)[0]); nw = sp.sqrt((w.T * gm * w)[0])
    wedge = sp.sqrt(gm.det()) * abs(u[0] * w[1] - u[1] * w[0])
    half = sp.nsimplify(sp.simplify((nu * nw - ip) / wedge))
    halves.append(half)
    verdict('C4', ip == 0 and half == 1, f"corner {(h0, v0)}: inner product {ip}, half-slope {half}")
Wp = sp.expand(sp.prod([1 + sp.I * x for x in halves]))
verdict('C4', Wp == -2 + 2 * sp.I, f"W = {Wp}; excess half-slope {sp.simplify(sp.im(Wp / sp.I) / sp.re(Wp / sp.I))}")

print("\n== C5: Gauss-Bonnet, two routes")
mp.dps = 40
f = lambda H, V: 1 / (H * H + V * V + (1 - H - V) ** 2) ** mpf('1.5')
area = quad(lambda H: quad(lambda V: f(H, V), [0, 1 - H]), [0, 1])
d30 = abs(area - mpi / 2)
verdict('C5', d30 < mpf('1e-25'), f"area at 40 digits {mp.nstr(area, 32)}; off pi/2 by {mp.nstr(d30, 3)}")
def gl(n):
    x, w = np.polynomial.legendre.leggauss(n)
    u = (x + 1) / 2; wu = w / 2
    U, Yy = np.meshgrid(u, u, indexing='ij'); WU = np.outer(wu, wu)
    H = U; V = (1 - U) * Yy
    return float(np.sum(WU * (1 - U) / (H * H + V * V + (1 - H - V) ** 2) ** 1.5))
named = 1.5707963267948966
first = None
for n in (8, 16, 32, 48, 64, 96, 128):
    e = abs(gl(n) - named)
    if first is None and e <= 1e-15:
        first = n
    print(f"    Gauss-Legendre n = {n:3d}: {gl(n):.17f}  off {e:.2e}")
verdict('C5', abs(gl(64) - named) <= 1e-12, f"n = 64 within 1e-12 (first n at 1e-15: {first})")

print("\n== C6, C6': the curve in a small piece")
mp.dps = 40
def excess(P):
    vs = [[mpf(1), mpf(a), mpf(b)] for a, b in P]
    dot = lambda x, y: sum(p * q for p, q in zip(x, y))
    det = lambda a, b, c: (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0])
                           + a[2] * (b[0] * c[1] - b[1] * c[0]))
    tot = mpf(0)
    for i in range(3):
        A, B, C = vs[i], vs[(i + 1) % 3], vs[(i + 2) % 3]
        re = dot(A, A) * dot(B, C) - dot(A, B) * dot(A, C)
        im = msqrt(dot(A, A)) * abs(det(A, B, C))
        tot += matan2(im, re)
    return tot - mpi
def area_tri(P, weight=True):
    (x0, y0), (x1, y1), (x2, y2) = [(mpf(a), mpf(b)) for a, b in P]
    jac = abs((x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0))
    def fw(u, w):
        S = x0 + u * (x1 - x0) + w * (x2 - x0); T = y0 + u * (y1 - y0) + w * (y2 - y0)
        return (1 + S * S + T * T) ** mpf('-1.5') if weight else mpf(1)
    return jac * quad(lambda u: quad(lambda w: fw(u, w), [0, 1 - u]), [0, 1])
for (s0, t0) in ((R(1, 3), R(1, 5)), (R(2), R(3, 2))):
    lim = (1 + mpf(s0) ** 2 + mpf(t0) ** 2) ** mpf('1.5')
    prevE = None; facs = []
    for k in range(2, 8):
        d = R(1, 2 ** k)
        P = [(s0 + d, t0), (s0, t0 + d), (s0 - d, t0 - d)]
        E = excess(P); A = area_tri(P); Af = area_tri(P, weight=False)
        r = E / A
        fac = prevE / E if prevE is not None else None
        if fac is not None:
            facs.append(fac)
        prevE = E
        verdict('C6', abs(r - 1) < mpf('1e-25'), f"centre ({s0}, {t0}), d = {d}: excess {mp.nstr(E, 12)}, "
                f"excess/area - 1 = {mp.nstr(r - 1, 3)}" + (f", halving factor {mp.nstr(fac, 6)}" if fac else '')
                + f"; flat area/excess {mp.nstr(Af / E, 6)}")
    verdict('C6', all(abs(fc - 4) <= mpf('0.05') for fc in facs[-3:]), f"last three halving factors within 4 +- 0.05")
    last = Af / E
    verdict("C6'", abs(last / lim - 1) <= mpf('0.01') and abs(last - 1) > mpf('0.1'),
            f"flat area/excess at the smallest size {mp.nstr(last, 6)} against (1 + s0^2 + t0^2)^(3/2) = {mp.nstr(lim, 6)}")

print("\n== reported: the two-party weights the groups leave on a line")
for name, wgt, law in (('turn', 1 / (1 + s ** 2), (s + t) / (1 - s * t)), ('boost', 1 / (1 - s ** 2), (s + t) / (1 + s * t)),
                       ('adding', sp.Integer(1), s + t), ('scaling', 1 / s, s * t)):
    # invariance of w(s) ds under s -> law(s, t0): w(F) F' = w(s)
    t0 = R(1, 3)
    Fm = law.subs(t, t0)
    resid = sp.simplify(wgt.subs(s, Fm) * sp.diff(Fm, s) - wgt)
    print(f"  {name:7s}: weight {wgt}, unchanged by its own law at t = 1/3: {resid == 0}")

print("\n== verdicts")
for k in ('C1', "C1'", 'C2', 'C3', 'C4', 'C5', 'C6', "C6'"):
    print(f"{k}: {'held' if ok.get(k) else 'KILLED'}")
print(f"\n{time.time() - T0:.0f} s")
