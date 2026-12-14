# TWP run 1: the two-body terms by pivots' reads in slopes. Plan: plans/twp-plan.md.
# Units G = c = 1. A uniform ball (mass m, radius b, centre at distance D from the field point y). Along a ray u from y,
# A_k(u) = ∫ rho(y + r u) r^k dr; the rays are laid on two pivots' hemispheres in gnomonic slopes, weight
# ds1 ds2/(1+|s|^2)^(3/2). TWO_PI is the plane's declared total, kept as a symbol in the exact parts.
import sympy as sp
import mpmath as mp
import time, math

out = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)
t0 = time.time()
say('TWP run 1 (sympy ' + sp.__version__ + ', mpmath ' + mp.__version__ + ')')
say('')

# ------------------------------------------------------------------ P0: a ray's read of a ball is a polynomial
r, D, b, m, rho = sp.symbols('r D b m rho', positive=True)
c = sp.symbols('c', real=True)
h = sp.sqrt(b**2 - D**2*(1 - c**2))
r1, r2 = D*c - h, D*c + h
want0 = {1: 2*rho*D*c*h, 2: 2*rho*h*(3*D**2*c**2 + h**2)/3, 3: 2*rho*D*c*h*(D**2*c**2 + h**2)}
A = {}
p0 = True
for k in (1, 2, 3):
    A[k] = sp.integrate(rho*r**k, (r, r1, r2))
    ok = sp.simplify(sp.expand(A[k] - want0[k])) == 0
    p0 = p0 and ok and not A[k].has(sp.atan)
    say('P0  A_%d = ∫ rho r^%d dr over the chord =' % (k, k), sp.factor(sp.expand(A[k])), '| equals the plan\'s form:', ok,
        '| arctangent:', A[k].has(sp.atan))
say('P0  holds:', p0)
say('')

# ------------------------------------------------------------------ P1: the pivot facing the ball, exact
q = sp.symbols('q', positive=True)
TWO_PI = sp.Symbol('TWO_PI', positive=True)
cq = 1/sp.sqrt(1 + q**2)
dc_dq = sp.simplify(sp.diff(cq, q))
w = q/(1 + q**2)**sp.Rational(3, 2)
say('P1  d c/d q =', dc_dq, '; minus the polar-slope weight q/(1+q^2)^(3/2):', sp.simplify(dc_dq + w), '(zero: the weight is -dc)')
ce = sp.sqrt(1 - b**2/D**2)                     # rays with c > ce meet the ball
rho_ball = sp.Rational(3, 4)*m/(sp.pi*b**3)     # the ball's own declared total, 4 pi b^3/3
S = {}
wantS = {1: m/D, 2: m, 3: m*(D + b**2/(5*D))}
p1 = True
for k in (1, 2, 3):
    hh = sp.symbols('hh', positive=True)
    # substitute h: h^2 = b^2 - D^2 + D^2 c^2, h dh = D^2 c dc; c from ce (h = 0) to 1 (h = b)
    integrand = (want0[k]/rho).subs(c, sp.sqrt(hh**2 - b**2 + D**2)/D)*hh/(D**2*sp.sqrt(hh**2 - b**2 + D**2)/D)
    # The first output (run1_first.txt) left sympy's polar_lift(D^2 - b^2) standing in S_2, so D/sqrt(b^2 + D^2 - b^2)
    # was never reduced to 1 and P1 printed False; the wrapper is removed before simplifying (D > b, the
    # field point outside the ball, so D^2 - b^2 > 0 and polar_lift of it is the number itself).
    # The second output (run1_second.txt) removed the wrapper and still left sqrt(D^2 - b^2) sqrt(1/(D^2 - b^2)) unreduced:
    # sympy does not know D > b. The integral is now taken with D = b + g, g > 0, and D put back after.
    g = sp.symbols('g', positive=True)
    pol = sp.integrate(sp.expand(sp.simplify(integrand.subs(D, b + g))), (hh, 0, b))
    pol = sp.factor(sp.simplify(pol.replace(sp.polar_lift, lambda x: x)).subs(g, D - b))
    S[k] = sp.simplify(TWO_PI*rho_ball*pol)
    val = sp.simplify(S[k].subs(TWO_PI, 2*sp.pi))
    ok = sp.simplify(val - wantS[k]) == 0
    p1 = p1 and ok and not val.has(sp.pi)
    say('P1  S_%d: polar part (per unit rho) =' % k, sp.factor(pol), '; x TWO_PI x rho =', S[k], '; with TWO_PI = 2 pi:',
        sp.factor(val), '| expected', wantS[k], ':', ok)
# a direct check of the c-integral without the substitution, at D = 3, b = 1
for k in (1, 2, 3):
    direct = sp.integrate((want0[k]/rho).subs({D: 3, b: 1}), (c, sp.sqrt(sp.Rational(8, 9)), 1))
    sub = (S[k]/(TWO_PI*rho_ball)).subs({D: 3, b: 1})
    say('    S_%d at D = 3, b = 1 by the c-integral directly: %s; by the substitution: %s; equal: %s'
        % (k, sp.nsimplify(sp.simplify(direct)), sp.simplify(sp.unpolarify(sub)), sp.simplify(sp.unpolarify(direct - sub)) == 0))
say('P1  far pivot: no ray of its hemisphere meets the ball (c < 0 there), read 0. P1 holds:', p1)
say('')

# ------------------------------------------------------------------ P2: the paints
v = sp.Matrix(sp.symbols('v_x v_y v_z', real=True))
Uo = sp.Symbol('U_other')
U_read = S[1].subs(TWO_PI, 2*sp.pi)
Uj_read = v*U_read                              # rho v^j, v constant across a rigid ball: v^j times the S_1 read
kin_read = sp.Rational(3, 2)*v.dot(v)*U_read
X_read = S[3].subs(TWO_PI, 2*sp.pi)
say('P2  momentum paint reads U_j =', list(Uj_read), '; kinetic paint reads', sp.factor(kin_read))
say('    mutual paint (point limit, TWB\'s regularization, put in): m U_other(x_ball)/D')
say('    arrival: S_1 - d/dt S_2 + (1/2) d^2/dt^2 S_3; S_2 =', S[2].subs(TWO_PI, 2*sp.pi), '(constant: the middle term is zero)')
say('')

# ------------------------------------------------------------------ P3: the pivot tilted so the ball straddles the border
mp.mp.dps = 40
def hemi_read(k, C, nvec, sign):
    """hemisphere of pivot sign*n, the ball (m = 1, b = 1) centred at C, field point at the origin: ∫∫ A_k ds1 ds2/(1+s^2)^(3/2)"""
    Dv = mp.norm(C); ch = C/Dv
    pn = sign*nvec
    beta = mp.fsum(pn[i]*ch[i] for i in range(3))
    perp = ch - beta*pn
    A0 = mp.norm(perp)                       # a(phi) = A0 cos(phi), e1 along the centre's projection
    ce = mp.sqrt(1 - 1/Dv**2)
    rhov = 3/(4*mp.pi)
    def Ak(cv):
        hv2 = 1 - Dv**2*(1 - cv**2)
        if hv2 <= 0: return mp.mpf(0)
        hv = mp.sqrt(hv2)
        if k == 1: return 2*rhov*Dv*cv*hv
        if k == 2: return 2*rhov*hv*(3*Dv**2*cv**2 + hv2)/3
        return 2*rhov*Dv*cv*hv*(Dv**2*cv**2 + hv2)
    def inner(ph):
        a = A0*mp.cos(ph)
        g = lambda qq: (a*qq + beta)/mp.sqrt(1 + qq**2)
        inside = lambda qq: (a*qq + beta) > 0 and g(qq) > ce
        f = lambda qq: Ak(g(qq))*qq/(1 + qq**2)**mp.mpf(1.5) if inside(qq) else mp.mpf(0)
        Aq, Bq, Cq = a**2 - ce**2, 2*a*beta, beta**2 - ce**2
        pts = [mp.mpf(0)]
        if Aq != 0:
            disc = Bq**2 - 4*Aq*Cq
            if disc >= 0:
                for rt in ((-Bq - mp.sqrt(disc))/(2*Aq), (-Bq + mp.sqrt(disc))/(2*Aq)):
                    if rt > 0: pts.append(rt)
        pts = sorted(pts) + [mp.inf]
        tot = mp.mpf(0)
        for lo, hi in zip(pts[:-1], pts[1:]):
            mid = (lo + 1) * 2 if hi == mp.inf else (lo + hi)/2
            if inside(mid): tot += mp.quad(f, [lo, hi])
        return tot
    # azimuths that meet the ball: a^2 + beta^2 >= ce^2 with a > 0 where needed; |phi| <= phim
    if A0**2 + beta**2 < ce**2: return mp.mpf(0)
    kap = mp.sqrt(max(ce**2 - beta**2, 0))/A0
    phim = mp.acos(kap) if kap <= 1 else mp.mpf(0)
    if beta > ce:                            # the pivot's own line meets the ball: every azimuth
        return 2*mp.quad(inner, [0, mp.pi])
    return 2*mp.quad(inner, [0, phim])       # symmetric in phi; the azimuth's 2 pi is the quadrature's

nvec = mp.matrix([3, 0, 1]); nvec = nvec/mp.norm(nvec)
C0 = mp.matrix([0, 0, 2])                    # D/b = 2, the centre along z; the pivot 71.6 degrees off it
Dv = mp.mpf(2)
wantn = {1: 1/Dv, 2: mp.mpf(1), 3: Dv + 1/(5*Dv)}
p3 = True
for k in (1, 2, 3):
    nr = hemi_read(k, C0, nvec, 1); fr = hemi_read(k, C0, nvec, -1)
    d = abs(nr + fr - wantn[k])
    p3 = p3 and d < mp.mpf(10)**-25 and nr > 0 and fr > 0
    say('P3  S_%d tilted: near share %s, far share %s, sum %s; expected %s; |diff| %s'
        % (k, mp.nstr(nr, 30), mp.nstr(fr, 30), mp.nstr(nr + fr, 35), mp.nstr(wantn[k], 35), mp.nstr(d, 3)))
say('    (%.0f s)' % (time.time() - t0))
# the mass shares' rates: the ball moved along the pivot's line by +-delta (a unit velocity along n)
delta = mp.mpf(10)**-12
rates = []
for sign in (1, -1):
    up = hemi_read(2, C0 + delta*nvec, nvec, sign); dn = hemi_read(2, C0 - delta*nvec, nvec, sign)
    rates.append((up - dn)/(2*delta))
say('P3  rate of each hemisphere\'s mass share, the ball moving along the pivot\'s line at unit speed: near %s, far %s; sum %s'
    % (mp.nstr(rates[0], 20), mp.nstr(rates[1], 20), mp.nstr(rates[0] + rates[1], 3)))
p3r = abs(rates[0]) > mp.mpf(10)**-3 and abs(rates[1]) > mp.mpf(10)**-3 and abs(rates[0] + rates[1]) < mp.mpf(10)**-20
say('P3  holds (sums to 1e-25, shares positive, each rate nonzero, rates cancel to 1e-20):', p3 and p3r, ' (%.0f s)' % (time.time() - t0))
say('')

# ------------------------------------------------------------------ P4: the point limit and what the ball brings
Upt = sp.limit(U_read, b, 0); Xpt = sp.limit(X_read, b, 0)
say('P4  point limit: U =', Upt, ', X =', Xpt, '; the ball\'s own term in X:', sp.simplify(X_read - Xpt))
GM = 1.32712440018e20; cl = 299792458.0
Pb = 0.1022515592973*86400; Mtot = 2.5914
a_m = (GM*Mtot*(Pb/(2*math.pi))**2)**(1/3)
b_m = 12e3                                   # a neutron star's radius, about 12 km (assumed, not measured here)
say('P4  double pulsar: separation a = %.4e m; (b/a)^2 = %.2e, the ball term\'s size relative to the 1PN part (b = 12 km assumed)'
    % (a_m, (b_m/a_m)**2))
say('')

# ------------------------------------------------------------------ P5: TWB's Lagrangian step with the read potentials
eps = sp.Symbol('eps')
m1, m2 = sp.symbols('m1 m2', positive=True)
def vec(n): return sp.Matrix(sp.symbols(n + '_x ' + n + '_y ' + n + '_z', real=True))
y, wv = vec('y'), vec('w')
x1, x2, v1, v2, A1, A2 = (vec(s) for s in ('x1', 'x2', 'v1', 'v2', 'A1', 'A2'))
body = [(x1, v1, A1), (x2, v2, A2)]
def Dt(f):
    o = 0
    for x, vv_, AA in body:
        for i in range(3):
            o += sp.diff(f, x[i])*vv_[i] + sp.diff(f, vv_[i])*AA[i]
    return o
def norm(u): return sp.sqrt(u.dot(u))
Ufun = sp.Lambda((m, D), Upt)                 # the read's U, point limit: m/D
Xfun = sp.Lambda((m, D), Xpt)                 # the read's X, point limit: m D
say('P5  the read\'s potentials put in: U(m, D) =', Ufun(m, D), '; X(m, D) =', Xfun(m, D))
def lagrangian(ms, xs, vs, mo, xo):
    d = norm(y - xs)
    U = Ufun(ms, d)
    Uj = vs*Ufun(ms, d)
    psi = sp.Rational(3, 2)*vs.dot(vs)*Ufun(ms, d) + Ufun(ms, d)*(-Ufun(mo, norm(xs - xo)))
    psi += Dt(Dt(Xfun(ms, d)))/2
    L = wv.dot(wv)/2 + U + eps*(wv.dot(wv)**2/8 + sp.Rational(3, 2)*U*wv.dot(wv) + psi - U**2/2)
    L += -4*eps*Uj.dot(wv)
    return L
def accel(L, sx, sv, sA):
    Lw = sp.Matrix([sp.diff(L, wv[i]) for i in range(3)])
    Ly = sp.Matrix([sp.diff(L, y[i]) for i in range(3)])
    def ddt(f):
        o = Dt(f)
        for i in range(3):
            o += sp.diff(f, y[i])*wv[i] + sp.diff(f, wv[i])*sA[i]
        return o
    P = (Lw - wv)/eps
    a = Ly - eps*sp.Matrix([ddt(P[i]) for i in range(3)])
    sub = {y[i]: sx[i] for i in range(3)}; sub.update({wv[i]: sv[i] for i in range(3)})
    return a.subs(sub)
Rr = sp.Symbol('R', positive=True)
def newton_sub():
    r12 = x1 - x2; d = norm(r12); s = {}
    for i in range(3):
        s[A1[i]] = -m2*r12[i]/d**3; s[A2[i]] = m1*r12[i]/d**3
    return s
a1 = accel(lagrangian(m2, x2, v2, m1, x1), x1, v1, A1)
a2 = accel(lagrangian(m1, x1, v1, m2, x2), x2, v2, A2)
ns = newton_sub()
at = {x2[i]: 0 for i in range(3)}; at.update({x1[0]: Rr, x1[1]: 0, x1[2]: 0})
a1 = sp.Matrix([sp.together(sp.expand(sp.sympify(cc).subs(ns).subs(at))) for cc in a1])
a2 = sp.Matrix([sp.together(sp.expand(sp.sympify(cc).subs(ns).subs(at))) for cc in a2])
vx, vy, vz = sp.symbols('vx vy vz', real=True)
M = m1 + m2; eta = m1*m2/M**2
vr = sp.Matrix([vx, vy, vz]); nn = sp.Matrix([1, 0, 0]); rdot = vx; vv = vr.dot(vr)
sub = {v1[i]: m2/M*vr[i] for i in range(3)}; sub.update({v2[i]: -m1/M*vr[i] for i in range(3)})
arel = sp.Matrix([sp.together(cc) for cc in (a1 - a2).subs(sub)])
kidder = -(M/Rr**2)*nn + eps*(M/Rr**2)*(nn*((4 + 2*eta)*M/Rr - (1 + 3*eta)*vv + sp.Rational(3, 2)*eta*rdot**2)
                                        + (4 - 2*eta)*rdot*vr)
p5a = all(sp.simplify(sp.together(sp.expand(arel[i] - kidder[i]))) == 0 for i in range(3))
say('P5  relative acceleration minus Kidder 1995 Eq. (2.2a), all three components exactly zero:', p5a, ' (%.0f s)' % (time.time() - t0))
f, e_, p_ = sp.symbols('f e p', positive=True)
pert = sp.Matrix([sp.together(sp.diff(cc, eps).subs(eps, 0)) for cc in arel])
rr = p_/(1 + e_*sp.cos(f)); rd = sp.sqrt(M/p_)*e_*sp.sin(f); rt = sp.sqrt(M/p_)*(1 + e_*sp.cos(f))
pe = pert.subs({Rr: rr, vx: rd, vy: rt, vz: 0})
dw = rr**2/(e_*M)*(-pe[0]*sp.cos(f) + pe[1]*(1 + rr/p_)*sp.sin(f))
dw = sp.simplify(sp.integrate(sp.expand(sp.simplify(dw)), (f, 0, 2*sp.pi)))
p5b = sp.simplify(dw - 6*sp.pi*M/p_) == 0
say('P5  periastron advance per orbit (the orbit\'s 2 pi a declared total):', dw, '; equals 6 pi M/p:', p5b,
    '; as a share of a turn:', sp.simplify(dw/(2*sp.pi)))
say('')

# ------------------------------------------------------------------ P6: the double pulsar (TWB's sourced values)
Pb_d = 0.1022515592973; e = 0.087777023; wdot_m = 16.899323
r_us, r_s = 6.162, 0.021; Rq, Rq_s = 1.0714, 0.0011; T_sun = 4.925490947e-6; yr = 365.25*86400
mB = r_us*1e-6/T_sun; mA = Rq*mB; Mp = mA + mB
dM = Mp*((r_s/r_us)**2 + (Rq_s/(1 + Rq))**2)**0.5
share = 3*(T_sun*Mp)**(2/3)*(Pb_d*86400/(2*math.pi))**(-2/3)/(1 - e*e)   # 3M/p of a turn per orbit
wd = share*360*(yr/(Pb_d*86400))                                            # a turn is 360 degrees, a count
dwd = wd*(2/3)*dM/Mp
say('P6  double pulsar: M = %.4f +- %.4f; share of a turn per orbit 3M/p = %.6e; wdot = %.4f +- %.4f deg/yr; measured %.6f; %+.2f sigma'
    % (Mp, dM, share, wd, dwd, wdot_m, (wd - wdot_m)/dwd))
p6 = abs(wd - wdot_m) < 2*dwd
say('P6  holds (within 2 sigma):', p6)
say('')
say('KTP killed:', not (p0 and p1 and p3 and p3r and p5a and p5b and p6), ' done in %.0f s' % (time.time() - t0))
open('runs/twp/run1.txt', 'w').write('\n'.join(out) + '\n')
