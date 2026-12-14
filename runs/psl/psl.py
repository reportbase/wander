# PSL run 1: the perihelion in slopes. Plan: plans/psl-plan.md.
# Units G = c = 1 for L0-L5 (M = 1 where a paint scales as M or M^2); SI for L6.
# A reader at distance D from the centre of a uniform ball (mass 1, radius R). Two pivots: one facing the centre (near),
# one facing away (far). Each reads its hemisphere in its own gnomonic slopes s = (u1, u2)/u0 about the pivot, measure
# ds1 ds2/(1 + |s|^2)^(3/2), no constant. Along a ray u the read is A(u) = ∫ P(x + r u) r dr. With the pivot on the
# centre's line the read depends only on the polar slope q = |s|; the azimuth's total, 2*pi, is declared (written TWO_PI
# below, so the ledger can see it). c = x_hat . u, the cosine to the outward line: far c = +1/sqrt(1+q^2), near -1/sqrt(1+q^2).
import sympy as sp
import mpmath as mp
import time, math

out = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)

say('PSL run 1')
t0 = time.time()
r, q, D, R = sp.symbols('r q D R', positive=True)
c = sp.symbols('c', real=True)
TWO_PI = sp.Symbol('TWO_PI', positive=True)   # the azimuth's declared total, kept as a symbol until the end

# --------------------------------------------------------------- L0: first order, mass paint, one hemisphere
rho = sp.Rational(3, 4)/(sp.pi*R**3)          # uniform ball of mass 1: rho = 3/(4 pi R^3), the ball's own declared total
cosq = 1/sp.sqrt(1 + q**2); sinq = q/sp.sqrt(1 + q**2)
half = sp.sqrt(R**2 - D**2*sinq**2)           # half the chord a near ray cuts in the ball
r1, r2 = D*cosq - half, D*cosq + half
A_mass = sp.simplify(rho*(r2**2 - r1**2)/2)   # ∫_{r1}^{r2} rho r dr
qedge = R/sp.sqrt(D**2 - R**2)                # rays with q < qedge meet the ball
w = q/(1 + q**2)**sp.Rational(3, 2)           # the hemisphere's even measure in the polar slope (azimuth taken out)
pol0 = sp.simplify(sp.integrate(sp.simplify(A_mass*w), (q, 0, qedge)))
L0 = sp.simplify(TWO_PI*pol0)
L0v = sp.simplify(L0.subs(TWO_PI, 2*sp.pi))
say('L0  first order, mass paint through the near pivot: polar part =', pol0, '; with the azimuth', L0v,
    '| expected 1/D (sympy):', sp.simplify(L0v - 1/D) == 0, '; far pivot: no ray meets the ball, read 0')
mp.mp.dps = 50
f0 = sp.lambdify((q, D, R), A_mass*w, 'mpmath')
for Dv in (2, 3, 10):
    v = 2*mp.pi*mp.quad(lambda qq: f0(qq, Dv, 1), [0, 1/mp.sqrt(Dv**2 - 1)])
    say('    L0 at D/R = %d: %s; 1/D = %s; |diff| = %s' % (Dv, mp.nstr(v, 30), mp.nstr(mp.mpf(1)/Dv, 30), mp.nstr(abs(v - mp.mpf(1)/Dv), 3)))

# --------------------------------------------------------------- L1: the ray's read of the outside paint carries an angle
# The first output (run1_first.txt) took sympy's indefinite integral with c symbolic, which drops the arctangent term
# (its derivative is off by -c/(2(1-c^2)Q)); the antiderivative is written out here and checked by differentiation.
# D = 1, Q = r^2 + 2 c r + 1, s2 = 1 - c^2 (> 0 off the centre's line):
#   ∫ r/Q^2 dr = -1/(2Q) - c [ (r + c)/(2 s2 Q) + atan((r + c)/sqrt(s2)) / (2 s2^(3/2)) ]
s2s = sp.symbols('s2', positive=True)
Qs = r**2 + 2*c*r + 1
Gh = -1/(2*Qs) - c*((r + c)/(2*(1 - c**2)*Qs) + sp.atan((r + c)/sp.sqrt(1 - c**2))/(2*(1 - c**2)**sp.Rational(3, 2)))
chk = sp.simplify(sp.diff(Gh, r) - r/Qs**2)
say('L1  antiderivative of r/(r^2 + 2 c r + 1)^2 (D = 1), written out:', Gh)
say('    its derivative minus the integrand:', chk, '; the arctangent\'s coefficient -c/(2(1-c^2)^(3/2)), zero only at c = 0')
has_atan = Gh.has(sp.atan) and chk == 0
say('    carries an arctangent (the angle the ray subtends at the centre):', has_atan)
cq = sp.Rational(1, 3)
dq = sp.integrate(r/(r**2 + 2*cq*r + 1)**2, (r, 0, sp.oo))
say('    at c = 1/3 (a far ray), sympy\'s definite read:', dq)
say('    sympy\'s indefinite integral with c symbolic (the first output\'s):', sp.simplify(sp.integrate(r/Qs**2, r)), '(no arctangent: wrong)')

def Gm(rv, cv, s2):
    """∫ r/(r^2 + 2cr + 1)^2 dr at r = rv (D = 1); s2 = 1 - c^2 passed exactly."""
    Q = rv**2 + 2*cv*rv + 1
    return -1/(2*Q) - cv*((rv + cv)/(2*s2*Q) + mp.atan((rv + cv)/mp.sqrt(s2))/(2*s2**mp.mpf(1.5)))
def Gm_inf(cv, s2):
    return -cv*(mp.pi/2)/(2*s2**mp.mpf(1.5))
Hs = sp.integrate((r**2 + 2*D*c*r + D**2)*r, r)/R**6
Hf = sp.lambdify((r, D, c, R), Hs, 'mpmath')

def ray_out(Dv, cv, Rv, s2):
    # The second output (run1_second.txt) evaluated this at the working precision alone: on the pivot's own line
    # (q -> 0, s2 -> 0) the written-out read cancels as 1/s2^(3/2), and tanh-sinh's nodes reach q of 1e-100 and below,
    # where 80 digits leave garbage that the weight q does not suppress. The precision now grows with -log10(s2).
    # The direction (cv, s2) must be computed inside the raised precision too: the callers pass functions of q.
    s2v = s2() ; extra = int(2*max(0, -mp.log10(s2v))) + 20 if s2v > 0 else 0
    with mp.extradps(extra):
        return +_ray_out(Dv, cv(), Rv, s2())
def _ray_out(Dv, cv, Rv, s2):
    """Outside paint M^2/r'^4 (M = 1) read along a ray of cosine cv to the outward line: ∫ r dr/(r^2+2Dcr+D^2)^2,
    = (1/D^2) ∫ t dt/(t^2+2ct+1)^2 with r = D t."""
    if cv < 0 and Dv**2*s2 < Rv**2:           # meets the ball: skip [r1, r2]
        h = mp.sqrt(Rv**2 - Dv**2*s2)
        a, b = (-Dv*cv - h)/Dv, (-Dv*cv + h)/Dv
        return ((Gm(a, cv, s2) - Gm(0, cv, s2)) + (Gm_inf(cv, s2) - Gm(b, cv, s2)))/Dv**2
    return (Gm_inf(cv, s2) - Gm(0, cv, s2))/Dv**2
def ray_in(Dv, cv, Rv, s2):
    cv, s2 = cv(), s2()
    if cv < 0 and Dv**2*s2 < Rv**2:
        h = mp.sqrt(Rv**2 - Dv**2*s2)
        a, b = -Dv*cv - h, -Dv*cv + h
        return Hf(b, Dv, cv, Rv) - Hf(a, Dv, cv, Rv)
    return mp.mpf(0)

mp.mp.dps = 80
def hemi(Dv, Rv, side, ray):
    """Polar part of a hemisphere's read, untilted pivot: ∫ A(q) q/(1+q^2)^(3/2) dq, q from 0 to oo."""
    sg = 1 if side == 'far' else -1
    f = lambda qq: ray(Dv, lambda: sg/mp.sqrt(1 + qq**2), Rv, lambda: qq**2/(1 + qq**2))*qq/(1 + qq**2)**mp.mpf(1.5)
    pts = [0, Rv/mp.sqrt(Dv**2 - Rv**2), mp.inf] if side == 'near' else [0, 1, mp.inf]
    return mp.quad(f, pts)

# far coefficient, exact attempt: D = 1, c = 1/sqrt(1+q^2)
Ffar = sp.simplify((sp.limit(Gh, r, sp.oo) - Gh.subs(r, 0)).subs(c, cosq))
import signal
def _alarm(*a): raise TimeoutError
signal.signal(signal.SIGALRM, _alarm); signal.alarm(180)
try:
    pf_exact = sp.simplify(sp.integrate(sp.simplify(Ffar*w), (q, 0, sp.oo)))
except Exception as e:
    pf_exact = 'not closed (%s)' % type(e).__name__
signal.alarm(0)
say('L2  far pivot, polar part exact (sympy):', pf_exact)

# --------------------------------------------------------------- L2, L3: both hemispheres, outside paint and inside paint
rows = []
for Dv in (2, 3, 10):
    Dv = mp.mpf(Dv); Rv = mp.mpf(1)
    far = hemi(Dv, Rv, 'far', ray_out); near = hemi(Dv, Rv, 'near', ray_out)
    tot = 2*mp.pi*(far + near)
    want = 4*mp.pi/(Rv*Dv) - 2*mp.pi/Dv**2
    inn = 2*mp.pi*hemi(Dv, Rv, 'near', ray_in)
    want_in = 4*mp.pi/(5*Rv*Dv)
    rows.append((Dv, far, near, tot, want, inn, want_in))
    say('L3  D/R = %s: far polar %s (x D^2 = %s), near polar %s' % (mp.nstr(Dv, 3), mp.nstr(far, 20), mp.nstr(far*Dv**2, 30), mp.nstr(near, 20)))
    say('    two hemispheres x 2 pi = %s; PRH 4pi/(RD) - 2pi/D^2 = %s; |diff| = %s' % (mp.nstr(tot, 30), mp.nstr(want, 30), mp.nstr(abs(tot - want), 3)))
    say('    inside paint, near pivot x 2 pi = %s; 4pi/(5RD) = %s; |diff| = %s' % (mp.nstr(inn, 30), mp.nstr(want_in, 30), mp.nstr(abs(inn - want_in), 3)))
cfar = rows[0][1]*rows[0][0]**2
say('L2  far coefficient (polar part x D^2, the same at every D/R):', mp.nstr(cfar, 30), '; positive:', cfar > 0,
    '; spread over D/R:', mp.nstr(max(abs(rw[1]*rw[0]**2 - cfar) for rw in rows), 3))
say('    identify(far polar x D^2):', mp.identify(cfar, ['pi']), '; with the azimuth, c_far = 2 pi x that =', mp.nstr(2*mp.pi*cfar, 25))
L3ok = all(abs(rw[3] - rw[4]) < mp.mpf(10)**-30 and abs(rw[5] - rw[6]) < mp.mpf(10)**-30 for rw in rows)
say('L3  holds to 1e-30 at D/R = 2, 3, 10:', L3ok, ' (%.0f s)' % (time.time() - t0))

# --------------------------------------------------------------- L4: the pivot tilted by slope 1/2, D/R = 2
# Frame: x_hat = (0, 0, 1) is the outward line, the centre at -D z. Near pivot n = normalize((1/2, 0, -1)), far = -n.
mp.mp.dps = 80
Dv, Rv = mp.mpf(2), mp.mpf(1)
def tilted(sign, ray, Nphi):
    n = mp.matrix([mp.mpf(1)/2, 0, -1]); n = n/mp.norm(n); n = sign*n
    e2 = mp.matrix([0, 1, 0])
    e1 = mp.matrix([e2[1]*n[2] - e2[2]*n[1], e2[2]*n[0] - e2[0]*n[2], e2[0]*n[1] - e2[1]*n[0]])
    cedge = -mp.sqrt(1 - (Rv/Dv)**2)
    tot = mp.mpf(0)
    for k in range(Nphi):                     # periodic in phi: the trapezoid rule converges geometrically
        ph = 2*mp.pi*k/Nphi
        a = e1[2]*mp.cos(ph) + e2[2]*mp.sin(ph); b = n[2]   # c(q) = (a q + b)/sqrt(1+q^2)
        cf = lambda qq: (a*qq + b)/mp.sqrt(1 + qq**2)
        f = lambda qq: ray(Dv, lambda: cf(qq), Rv, lambda: 1 - cf(qq)**2)*qq/(1 + qq**2)**mp.mpf(1.5)
        # breakpoints where c crosses the ball's edge: (a q + b)^2 = cedge^2 (1 + q^2), with a q + b < 0
        A2 = a**2 - cedge**2; B2 = 2*a*b; C2 = b**2 - cedge**2
        pts = [mp.mpf(0)]
        if abs(A2) > 0:
            disc = B2**2 - 4*A2*C2
            if disc >= 0:
                for rt in ((-B2 - mp.sqrt(disc))/(2*A2), (-B2 + mp.sqrt(disc))/(2*A2)):
                    if rt > 0 and a*rt + b < 0: pts.append(rt)
        pts = sorted(pts) + [mp.inf]
        tot += mp.quad(f, pts)
    return tot*2*mp.pi/Nphi                   # here the azimuth is a sum over phi, its 2 pi the trapezoid's weight
for Nphi in (64, 128):
    tn = tilted(1, ray_out, Nphi); tf = tilted(-1, ray_out, Nphi)
    say('L4  tilted pivot, D/R = 2, %d azimuths: near %s, far %s, sum %s' % (Nphi, mp.nstr(tn, 25), mp.nstr(tf, 25), mp.nstr(tn + tf, 32)))
want = 4*mp.pi/(Rv*Dv) - 2*mp.pi/Dv**2
dL4 = abs(tn + tf - want)
say('    against PRH: |diff| = %s; untilted split near %s, far %s' % (mp.nstr(dL4, 3), mp.nstr(2*mp.pi*rows[0][2], 25), mp.nstr(2*mp.pi*rows[0][1], 25)))
say('L4  holds to 1e-25:', dL4 < mp.mpf(10)**-25, ' (%.0f s)' % (time.time() - t0))

# --------------------------------------------------------------- L5: beta = 1 from the hemispheres' read
# The hemispheres' read of |grad U|^2 (M = 1, outside), verified in L3: polar parts summing to 2/(R D) - 1/D^2 (rational),
# times the azimuth's TWO_PI. tau00 = -(7/(8 pi)) |grad U|^2, tau^kk = -(1/(8 pi)) |grad U|^2 (PRH, general relativity's).
Mm, rr = sp.symbols('M r', positive=True)
S_hemi = TWO_PI*(2/(R*rr) - 1/rr**2)*Mm**2    # the two pivots' read, polar parts from L3
pi8 = sp.Symbol('EIGHT_PI', positive=True)    # the source's normalization 1/(8 pi), Gauss's 4 pi, put in
tau00_read = -sp.Rational(7, 1)/pi8*S_hemi
tautr_read = -1/pi8*S_hemi
h00 = 4*Mm/rr + 4*tau00_read
hkk = 4*tautr_read
e_ = sp.symbols('e_')
G00 = -1 - h00.subs(Mm, e_*Mm); detG = G00*(1 - hkk.subs(Mm, e_*Mm))
g00 = sp.series(1/(G00/sp.sqrt(-detG)), e_, 0, 3).removeO().subs(e_, 1)
g00 = sp.expand(g00)
ratio = sp.Symbol('ratio')                   # TWO_PI/EIGHT_PI, set to 1/4 by pi = pi
g00r = sp.expand(g00.subs(TWO_PI, ratio*pi8))
c2 = sp.simplify(g00r.coeff(rr, -2))
say('L5  g_00 coefficient of 1/r^2 with the ledger kept (ratio = azimuth 2pi / source 8pi):', c2)
c2v = sp.simplify(c2.subs(ratio, sp.Rational(1, 4)))
beta = sp.simplify(-c2v/(2*Mm**2))
say('    with 2pi/8pi = 1/4: coefficient', c2v, '; beta =', beta, '| expected 1:', beta == 1)
g00_final = sp.expand(g00r.subs(ratio, sp.Rational(1, 4)))
say('    g_00 has pi:', g00_final.has(sp.pi), '(the 2 pi and 8 pi enter only as their ratio)')

# --------------------------------------------------------------- L6: the advance as a share of a turn
GM = 1.32712440018e20; cl = 299792458.0; au = 149597870700.0
a = 0.38709927*au; e = 0.20563593; P_days = 0.2408467*365.25
p = a*(1 - e**2)
share = 3*GM/(cl**2*p)                         # (2 + 2 gamma - beta) M/p of a turn, gamma = beta = 1
orbits = 36525.0/P_days
adv = share*1296000*orbits                     # a turn is 1,296,000 arcseconds, a count
prh = 6*math.pi*GM/(cl**2*p)*orbits*180*3600/math.pi
say('L6  share of a turn per orbit 3M/p = %.6e; Mercury %.6f arcsec/century; PRH %.6f; relative diff %.1e'
    % (share, adv, prh, abs(adv - prh)/prh))
say('L6  holds (1e-10):', abs(adv - prh)/prh < 1e-10)
say('done in %.0f s' % (time.time() - t0))
open('runs/psl/run1.txt', 'w').write('\n'.join(out) + '\n')
