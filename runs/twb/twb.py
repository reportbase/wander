# TWB run 1: two moving bodies by the read sum (plans/twb-plan.md).
# Units G = c = 1. eps marks the first post-Newtonian order (1/c^2).
# The external field of body 2 at a field point y is the 1PN harmonic-gauge metric
#   g00 = -1 + 2U + 2 eps (psi - U^2), g0j = -4 eps U_j, gjk = (1 + 2U) delta_jk,
# each potential a read sum S of its paint: U = S[rho], U_j = S[rho v^j],
# psi = S[rho(3/2 v^2 - U_other)] + (1/2) d^2/dt^2 X, X = S-like superpotential, the arrival term.
# Body 1 is a test body in that field with its own self-terms dropped (point-mass regularization, put in).
import sympy as sp

eps = sp.Symbol('eps')
m1, m2 = sp.symbols('m1 m2', positive=True)
def vec(n): return sp.Matrix(sp.symbols(n + '_x ' + n + '_y ' + n + '_z', real=True))
y, w = vec('y'), vec('w')
x1, x2, v1, v2, A1, A2 = (vec(s) for s in ('x1', 'x2', 'v1', 'v2', 'A1', 'A2'))
body = [(x1, v1, A1), (x2, v2, A2)]

def Dt(f):
    """time derivative through the bodies' motion (field point held fixed)"""
    out = 0
    for x, v, A in body:
        for i in range(3):
            out += sp.diff(f, x[i]) * v[i] + sp.diff(f, v[i]) * A[i]
    return out

def norm(u): return sp.sqrt(u.dot(u))

def lagrangian(g0j=True, arrival=True, ms=m2, xs=x2, vs=v2, mo=m1, xo=x1):
    """test-body Lagrangian per unit mass at (y, w) in the field of body s (other body o's self-field dropped)"""
    d = norm(y - xs)
    U = ms / d
    Uj = ms * vs / d
    psi = ms * (sp.Rational(3, 2) * vs.dot(vs) - mo / norm(xs - xo)) / d
    if arrival:
        X = ms * d
        psi += Dt(Dt(X)) / 2
    L = w.dot(w) / 2 + U + eps * (w.dot(w)**2 / 8 + sp.Rational(3, 2) * U * w.dot(w) + psi - U**2 / 2)
    if g0j:
        L += -4 * eps * Uj.dot(w)
    return L

def accel(L, self_x, self_v, self_A):
    """Euler-Lagrange for the test body, evaluated on body 'self'"""
    Lw = sp.Matrix([sp.diff(L, w[i]) for i in range(3)])
    Ly = sp.Matrix([sp.diff(L, y[i]) for i in range(3)])
    def ddt(f):  # total time derivative along the test body's path and the bodies'
        out = Dt(f)
        for i in range(3):
            out += sp.diff(f, y[i]) * w[i] + sp.diff(f, w[i]) * self_A[i]
        return out
    # d/dt Lw - Ly = 0, Lw = w + eps*P  ->  A = Ly - eps * d/dt P
    P = (Lw - w) / eps
    a = Ly - eps * sp.Matrix([ddt(P[i]) for i in range(3)])
    sub = {y[i]: self_x[i] for i in range(3)}
    sub.update({w[i]: self_v[i] for i in range(3)})
    return a.subs(sub)

def newton_sub():
    r12 = x1 - x2
    d = norm(r12)
    s = {}
    for i in range(3):
        s[A1[i]] = -m2 * r12[i] / d**3
        s[A2[i]] = m1 * r12[i] / d**3
    return s

def pair(g0j=True, arrival=True):
    L1 = lagrangian(g0j, arrival, m2, x2, v2, m1, x1)
    L2 = lagrangian(g0j, arrival, m1, x1, v1, m2, x2)
    a1 = accel(L1, x1, v1, A1)
    a2 = accel(L2, x2, v2, A2)
    ns = newton_sub()
    # the eps terms carry Newtonian accelerations; the order eps^0 part is the Newtonian pull exactly
    # the accelerations are linear in eps already (L is); the bodies are put at x2 = 0, x1 = (R, 0, 0) after
    # differentiation, by rotation and translation covariance, so no square root is left
    at = {x2[i]: 0 for i in range(3)}; at.update({x1[0]: Rr, x1[1]: 0, x1[2]: 0})
    a1 = sp.Matrix([sp.together(sp.expand(sp.sympify(c).subs(ns).subs(at))) for c in a1])
    a2 = sp.Matrix([sp.together(sp.expand(sp.sympify(c).subs(ns).subs(at))) for c in a2])
    return a1, a2

Rr = sp.Symbol('R', positive=True)
# The relative frame, by rotation and translation covariance: x2 = 0, x1 = (R, 0, 0), so n = (1, 0, 0), r = R,
# rdot = vx. The centre of mass at rest at Newtonian order in the eps terms: v1 = (m2/M) v, v2 = -(m1/M) v.
vx, vy, vz = sp.symbols('vx vy vz', real=True)
M = m1 + m2
eta = m1 * m2 / M**2
vr = sp.Matrix([vx, vy, vz])
nn = sp.Matrix([1, 0, 0]); r = Rr; rdot = vx; vv = vr.dot(vr)

def order1(c):
    """the eps^0 and eps^1 parts (everything here is a rational function, eps^2 dropped)"""
    return c.subs(eps, 0) + eps * sp.diff(c, eps).subs(eps, 0)

def relative(a1, a2):
    sub = {v1[i]: m2 / M * vr[i] for i in range(3)}
    sub.update({v2[i]: -m1 / M * vr[i] for i in range(3)})
    return sp.Matrix([sp.together(c) for c in (a1 - a2).subs(sub)])

kidder = -(M / r**2) * nn + eps * (M / r**2) * (
    nn * ((4 + 2 * eta) * M / r - (1 + 3 * eta) * vv + sp.Rational(3, 2) * eta * rdot**2)
    + (4 - 2 * eta) * rdot * vr)

def zero(e):
    return sp.simplify(sp.together(sp.expand(e))) == 0

out = []
def say(*a):
    s = ' '.join(str(t) for t in a)
    print(s, flush=True); out.append(s)

say('TWB run 1: two moving bodies by the read sum (exact, sympy ' + sp.__version__ + ')')
say('')

# ---------- P1 ----------
a1, a2 = pair(True, True)
arel = relative(a1, a2)
diff = arel - kidder
p1 = all(zero(diff[i]) for i in range(3))
say('P1  relative acceleration minus Kidder 1995 Eq. (2.2a) at 1PN, all three components exactly zero:', p1)

# energy: dE/dt along the acceleration, in a general position (E is a scalar; use X, Y, Z here)
X, Y, Z = sp.symbols('X Y Z', real=True)
# the acceleration at a general position is the aligned one rotated; check instead in the aligned frame, where
# d/dt of r is vx, d/dt of vx is a_x + (vy^2 + vz^2)/r (the turning of n), d/dt of v^2 is 2 v.a
E = vv / 2 - M / r + eps * (sp.Rational(3, 8) * (1 - 3 * eta) * vv**2
                           + M / (2 * r) * ((3 + eta) * vv + eta * rdot**2 + M / r))
Ef = lambda rr, V2, rd: V2 / 2 - M / rr + eps * (sp.Rational(3, 8) * (1 - 3 * eta) * V2**2
                                                + M / (2 * rr) * ((3 + eta) * V2 + eta * rd**2 + M / rr))
rr_, V2_, rd_ = sp.symbols('rr V2_ rd_', positive=True)
Eg = Ef(rr_, V2_, rd_)
dE = (sp.diff(Eg, rr_) * vx + sp.diff(Eg, V2_) * 2 * vr.dot(arel)
      + sp.diff(Eg, rd_) * (arel[0] + (vy**2 + vz**2) / r))
dE = dE.subs({rr_: r, V2_: vv, rd_: vx})
p1e = zero(order1(sp.together(dE)))
say('P1  dE/dt along that acceleration, eps^0 and eps^1 parts, exactly zero:', p1e)
say('')

# ---------- periastron advance from a relative acceleration ----------
f, e_, p_ = sp.symbols('f e p', positive=True)
def periastron(arel):
    pert = sp.Matrix([sp.together(sp.diff(c, eps).subs(eps, 0)) for c in arel])
    newton = sp.simplify(arel.subs(eps, 0) + (M / r**2) * nn)
    assert newton == sp.zeros(3, 1)
    rr = p_ / (1 + e_ * sp.cos(f))
    rd = sp.sqrt(M / p_) * e_ * sp.sin(f)
    rt = sp.sqrt(M / p_) * (1 + e_ * sp.cos(f))
    pe = pert.subs({Rr: rr, vx: rd, vy: rt, vz: 0})
    Rp, Sp = pe[0], pe[1]   # radial and transverse, n along x and the motion's turn along y
    dw = rr**2 / (e_ * M) * (-Rp * sp.cos(f) + Sp * (1 + rr / p_) * sp.sin(f))
    dw = sp.expand(sp.simplify(dw))
    return sp.simplify(sp.integrate(dw, (f, 0, 2 * sp.pi)))

dw_full = periastron(arel)
say('P2  periastron advance per orbit (the 2 pi a declared total, R1603):', dw_full)
p2 = sp.simplify(dw_full - 6 * sp.pi * M / p_) == 0
say('P2  equals 6 pi M / p, the eta terms cancelling:', p2)
say('')

# ---------- centre-of-mass (boost) check ----------
al, be = sp.symbols('alpha beta')
def boost_check(a1, a2):
    """is there G = sum m_a x_a (1 + eps(alpha v_a^2 + beta m_other/r)) with d2G/dt2 = 0 to first order in eps?
    Lorentz invariance at 1PN gives such a G (the energy-weighted centroid, alpha = 1/2, beta = -1/2)."""
    r12 = norm(x1 - x2)
    G = m1 * x1 * (1 + eps * (al * v1.dot(v1) + be * m2 / r12)) + m2 * x2 * (1 + eps * (al * v2.dot(v2) + be * m1 / r12))
    at = {x2[i]: 0 for i in range(3)}; at.update({x1[0]: Rr, x1[1]: 0, x1[2]: 0})
    full = {A1[i]: a1[i] for i in range(3)}; full.update({A2[i]: a2[i] for i in range(3)})
    # d2G/dt2: the eps part of dG/dt carries the accelerations, whose own rate (the jerk) enters at order eps; so
    # the accelerations in that part are put in as Newtonian functions of position before the second derivative.
    # (The first output, twb_symbolic_first.txt, differentiated twice with the accelerations held as constants,
    # dropping the jerk: a fault in the check, which then found no G even for the full paint.)
    newt = newton_sub()
    G1 = [Dt(G[i]) for i in range(3)]
    G2 = []
    for i in range(3):
        g0 = G1[i].subs(eps, 0)
        g1 = sp.diff(G1[i], eps).subs(newt)
        c = Dt(g0) + eps * Dt(g1)
        G2.append(order1(sp.together(c.subs(at).subs(full))))
    eqs = []
    for c in G2:
        num = sp.numer(sp.together(sp.expand(c)))
        eqs += sp.Poly(sp.expand(num), Rr, eps, m1, m2, *v1, *v2).coeffs()
    sol = sp.solve(eqs, [al, be], dict=True)
    return sol

sol_full = boost_check(a1, a2)
say('Boost (centre of mass) check, full paint: G = sum m x (1 + alpha v^2 + beta m_other/r) with d2G/dt2 = 0, solutions:', sol_full)
say('')

for label, flags in (('P3  no momentum paint (g0j dropped)', (False, True)),
                     ('P4  summed at the moment (arrival term dropped)', (True, False))):
    b1, b2 = pair(*flags)
    ar = relative(b1, b2)
    sol = boost_check(b1, b2)
    say(label + ': boost check solutions:', sol, '(an empty list: no such G, the check fails)')
    d = sp.Matrix([sp.factor(sp.simplify(sp.diff(c, eps).subs(eps, 0))) for c in (ar - kidder)])
    say('    its relative acceleration minus EIH, per eps, n part (x):', d[0])
    say('    and transverse part (y):', d[1])
    dw = periastron(ar)
    say('    its periastron advance per orbit:', sp.factor(dw), '; ratio to 6 pi M/p:', sp.factor(sp.simplify(dw / (6 * sp.pi * M / p_))))
    say('')

open(__file__.replace('twb.py', 'twb_symbolic.txt'), 'w').write('\n'.join(out) + '\n')
