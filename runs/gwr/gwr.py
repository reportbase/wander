# GWR run 1: gravitational radiation by the read route. Plan: plans/gwr-plan.md.
# Units G = c = 1 for W1-W4 (exact, sympy); SI-free for W5 (time in seconds via T_sun = G M_sun / c^3).
import sympy as sp

out = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)
say('GWR run 1')

s1, s2, q = sp.symbols('s1 s2 q', real=True)
PL = sp.Symbol('PLANE', positive=True)     # the plane's declared total over a hemisphere's slopes (2 pi), kept as a symbol
EP = sp.Symbol('EIGHT_PI', positive=True)  # the flux's normalization 1/(8 pi), put in from the waves' stress-energy

# ------------------------------------------------------------------ W1: the pattern on the stage, any traceless Q'''
a, b, c_, d, e_ = sp.symbols('a b c d e', real=True)
Q = sp.Matrix([[a, b, c_], [b, d, e_], [c_, e_, -a - d]])          # traceless symmetric Q''' (five components)
QQ = sum(Q[i, j]**2 for i in range(3) for j in range(3))

def TT2(n):
    """Q'''TT . Q'''TT along unit n: Q.Q - 2 Q_ik Q_jk n_i n_j + (1/2)(Q_ij n_i n_j)^2."""
    Qn = Q*n
    return QQ - 2*(Qn.T*Qn)[0] + sp.Rational(1, 2)*((n.T*Q*n)[0])**2

def hemi_read(pivot):
    """A pivot's read of dP/dOmega = (1/8pi) TT2(n) over its hemisphere, in its gnomonic slopes about `pivot`."""
    pv = pivot/sp.sqrt((pivot.T*pivot)[0])
    # an orthonormal frame about the pivot
    t = sp.Matrix([1, 0, 0]) if abs(pv[0]) < sp.Rational(9, 10) else sp.Matrix([0, 1, 0])
    e1 = t - (t.T*pv)[0]*pv; e1 = e1/sp.sqrt((e1.T*e1)[0]); e1 = sp.simplify(e1)
    e2 = sp.Matrix([pv[1]*e1[2] - pv[2]*e1[1], pv[2]*e1[0] - pv[0]*e1[2], pv[0]*e1[1] - pv[1]*e1[0]])
    W = 1 + s1**2 + s2**2
    nu = s1*e1 + s2*e2 + pv                          # n * sqrt(W)
    # TT2 is homogeneous of degree 4 in n (Q.Q term times |n|^4 = 1): write it as a degree-4 form over W^2
    form = sp.expand(QQ*W**2 - 2*sp.expand(((Q*nu).T*(Q*nu))[0])*W + sp.Rational(1, 2)*sp.expand(((nu.T*Q*nu)[0])**2))
    # integrand form / W^2 times the hemisphere's weight W^(-3/2): sum of monomials s1^i s2^j / W^(7/2)
    poly = sp.Poly(form, s1, s2)
    total = 0
    for (i, j), coef in poly.terms():
        total += coef*mom(i, j)
    return sp.simplify(total/EP)

r_, ph = sp.symbols('r phi', positive=True)
_mcache = {}
def mom(i, j):
    """∫∫ s1^i s2^j (1 + |s|^2)^(-7/2) ds1 ds2 = [∫0^oo q^(i+j+1) (1+q^2)^(-7/2) dq] * [azimuth: PLANE * avg(cos^i sin^j)]."""
    if (i, j) in _mcache: return _mcache[(i, j)]
    if i % 2 or j % 2:
        v = 0
    else:
        rad = sp.integrate(q**(i + j + 1)*(1 + q**2)**sp.Rational(-7, 2), (q, 0, sp.oo))
        # the azimuth's average of cos^i sin^j (i, j even): (i-1)!!(j-1)!!/(i+j)!!, rational, the turn's share
        avg = sp.factorial2(i - 1)*sp.factorial2(j - 1)/sp.factorial2(i + j)
        v = rad*avg*PL
    _mcache[(i, j)] = v
    return v

for name, pv in (('pivot along z', sp.Matrix([0, 0, 1])), ('pivot tilted by slope 1/2', sp.Matrix([sp.Rational(1, 2), 0, 1]))):
    up = hemi_read(pv); down = hemi_read(-pv)
    tot = sp.simplify(up + down)
    tot_v = sp.simplify(tot.subs({PL: 2*sp.pi, EP: 8*sp.pi}))
    up_v = sp.simplify(up.subs({PL: 2*sp.pi, EP: 8*sp.pi}))
    say('W1  %s: one pivot reads' % name, up, '; with PLANE = 2 pi, EIGHT_PI = 8 pi:', up_v)
    say('    half of (1/5) Q.Q:', sp.simplify(up_v - QQ/10) == 0, '; opposite pivot the same:', sp.simplify(up - down) == 0,
        '; sum = (1/5) Q.Q:', sp.simplify(tot_v - QQ/5) == 0, '; has pi:', tot_v.has(sp.pi))

# ------------------------------------------------------------------ W2: the circular binary, pivot on the normal
M, mu, A, w, t = sp.symbols('M mu a omega t', positive=True)
x = A*sp.cos(w*t); y = A*sp.sin(w*t)
Iij = mu*sp.Matrix([[x*x, x*y, 0], [x*y, y*y, 0], [0, 0, 0]])
Qc = Iij - sp.eye(3)*Iij.trace()/3
Q3 = sp.simplify(sp.diff(Qc, t, 3))
QQc = sp.simplify(sum(Q3[i, j]**2 for i in range(3) for j in range(3)))
nq = sp.Matrix([s1, 0, 1])/sp.sqrt(1 + s1**2)                     # pivot on the normal; by symmetry azimuth phi = 0
Qn = Q3*nq
tt = sp.simplify(QQc - 2*(Qn.T*Qn)[0] + sp.Rational(1, 2)*((nq.T*Q3*nq)[0])**2)
# average over time (one period of the 2 omega pattern): exact
tt_avg = sp.simplify(sp.integrate(tt, (t, 0, 2*sp.pi/w))*w/(2*sp.pi))
cq = sp.Symbol('cq', positive=True)
pat = sp.simplify(tt_avg.subs(s1, sp.sqrt(1 - cq**2)/cq))
say('W2  circular binary: <Q.Q TT> along the polar slope, in c = 1/sqrt(1+q^2):', sp.factor(pat))
shape = sp.simplify(pat/(pat.subs(cq, 0)))
say('    shape relative to the orbital plane:', sp.expand(shape), '| expected 1 + 6c^2 + c^4:', sp.expand(shape - (1 + 6*cq**2 + cq**4)) == 0)
# the two pivots' reads: ∫ pattern/(8pi) over the plane of slopes, each hemisphere, c = 1/sqrt(1+q^2)
patq = sp.simplify(pat.subs(cq, 1/sp.sqrt(1 + q**2)))
one = sp.simplify(sp.integrate(sp.simplify(patq*q/(1 + q**2)**sp.Rational(3, 2)), (q, 0, sp.oo)))
Ptot = sp.simplify(2*one*PL/EP)                                     # two pivots, the azimuth's total PLANE each
Pv = sp.simplify(Ptot.subs({PL: 2*sp.pi, EP: 8*sp.pi}).subs(w, sp.sqrt(M/A**3)))
say('    two pivots\' reads:', Ptot, '=', Pv, '| expected (32/5) mu^2 M^3/a^5:', sp.simplify(Pv - sp.Rational(32, 5)*mu**2*M**3/A**5) == 0)

# ------------------------------------------------------------------ W3: the eccentric orbit in the half-slope t = tan(phi/2)
e, p, T = sp.symbols('e p T', positive=True)
# Kepler: r = p/(1 + e cos phi); phi' = sqrt(M p)/r^2. The power of a binary in terms of r, phi and their rates
# (Peters & Mathews): P = (8/15) mu^2 M^2/r^4 (12 v^2 - 11 vr^2), v^2 = vr^2 + r^2 phi'^2. Put in, as the formula's own.
cphi = (1 - T**2)/(1 + T**2); sphi = 2*T/(1 + T**2)
r = p/(1 + e*cphi)
phid = sp.sqrt(M*p)/r**2
vr = sp.sqrt(M/p)*e*sphi
v2 = vr**2 + (r*phid)**2
Pinst = sp.Rational(8, 15)*mu**2*M**2/r**4*(12*v2 - 11*vr**2)
dtdT = sp.simplify(r**2/sp.sqrt(M*p)*2/(1 + T**2))              # dt = r^2 dphi/sqrt(Mp), dphi = 2 dT/(1+T^2)
integrand = sp.simplify(Pinst*dtdT)
say('W3  integrand in t is rational in t:', sp.simplify(integrand*sp.sqrt(M*p)/sp.sqrt(M*p)).is_rational_function(T))
num = sp.integrate(sp.factor(integrand), (T, -sp.oo, sp.oo))
num = sp.simplify(num)
say('    its total over t (one orbit):', num, '; names pi:', num.has(sp.pi))
a_ = p/(1 - e**2)
Pb = 2*sp.pi*sp.sqrt(a_**3/M)                                     # Kepler's period: the orbit's declared full turn
avgP = sp.simplify(num/Pb)
fe = (1 + sp.Rational(73, 24)*e**2 + sp.Rational(37, 96)*e**4)/(1 - e**2)**sp.Rational(7, 2)
target = sp.Rational(32, 5)*mu**2*M**3/a_**5*fe
say('    <P> over the orbit =', sp.factor(avgP))
# The first output (run1_first.txt) asked sympy to simplify avgP - target to zero; it writes (1 - e^2)^(3/2) as
# sqrt(-1/(e^6 - 3e^4 + 3e^2 - 1)) and does not close the difference. Checked instead as a ratio with (1 - e^2) named u,
# and exactly at rational e in (0, 1).
u = sp.symbols('u', positive=True)
ratio = sp.simplify((avgP/target).subs(e, sp.sqrt(1 - u)))
eqs = [sp.nsimplify(sp.simplify((avgP/target).subs(e, ev))) for ev in (sp.Rational(1, 10), sp.Rational(1, 2), sp.Rational(617, 1000), sp.Rational(9, 10))]
say('    <P>/((32/5) mu^2 M^3/a^5 f(e)) with u = 1 - e^2:', ratio, '; at e = 1/10, 1/2, 617/1000, 9/10:', eqs)
say('    equals (32/5) mu^2 M^3/a^5 f(e) (Peters-Mathews):', ratio == 1 and all(x == 1 for x in eqs), '; has pi:', avgP.has(sp.pi))

# ------------------------------------------------------------------ W4: pi's ledger, the period's decay in P_b
Pb_s, eta = sp.symbols('P_b eta', positive=True)
# dE/dt = -<P>; E = -mu M/(2a); P_b = 2 pi sqrt(a^3/M) => Pdot_b/P_b = -(3/2) adot/a ... written in P_b:
aa = sp.symbols('aa', positive=True)
E = -mu*M/(2*aa)
Pb_a = 2*sp.pi*sp.sqrt(aa**3/M)
adot = -(sp.Rational(32, 5)*mu**2*M**3/aa**5*fe)/sp.diff(E, aa)
Pbdot = sp.simplify(sp.diff(Pb_a, aa)*adot)
asol = sp.solve(sp.Eq(Pb_a, Pb_s), aa)[0]
Pbdot_P = sp.simplify(Pbdot.subs(aa, asol).subs(mu, eta*M))
target4 = -sp.Rational(192, 5)*sp.pi*eta*(2*sp.pi*M/Pb_s)**sp.Rational(5, 3)*fe
say('W4  <P> in a, M, mu, e has pi:', target.has(sp.pi))
say('    Pdot_b in P_b:', Pbdot_P, '| equals -(192 pi/5) eta (2 pi M/P_b)^(5/3) f(e):', sp.simplify(Pbdot_P/target4 - 1) == 0,
    '; has pi:', Pbdot_P.has(sp.pi), '; power of pi:', sp.simplify(Pbdot_P/Pbdot_P.subs(sp.pi, 1)))

# ------------------------------------------------------------------ W5: the pulsars (values read in the run)
import mpmath as mpm
mpm.mp.dps = 30
Tsun = mpm.mpf('4.925490947e-6')                                  # G M_sun / c^3, s (IAU 2015 nominal)
def pbdot(m1, m2, Pb_days, ecc):
    m1, m2, ecc = mpm.mpf(m1), mpm.mpf(m2), mpm.mpf(ecc)
    Mt = (m1 + m2)*Tsun; et = m1*m2/(m1 + m2)**2
    Pbs = mpm.mpf(Pb_days)*86400
    f = (1 + mpm.mpf(73)/24*ecc**2 + mpm.mpf(37)/96*ecc**4)/(1 - ecc**2)**mpm.mpf(3.5)
    return -mpm.mpf(192)/5*mpm.pi*et*(2*mpm.pi*Mt/Pbs)**(mpm.mpf(5)/3)*f
# B1913+16: Weisberg & Huang 2016 (arXiv:1606.02744, sha256 5461a5ed...e0c1), Table 2 and eqs. 21-22:
# e = 0.6171340(4), P_b = 0.322997448918(3) d, m1 = 1.438(1), m2 = 1.390(1); Pdot_b,GR = (-2.40263 +- 0.00005)e-12;
# Pdot_b,intr = (-2.398 +- 0.004)e-12.
ht = pbdot('1.438', '1.390', '0.322997448918', '0.6171340')
ht_gr = mpm.mpf('-2.40263e-12'); ht_m, ht_s = mpm.mpf('-2.398e-12'), mpm.mpf('0.004e-12')
# Double pulsar: Kramer et al. 2021 (arXiv:2112.06795, sha256 9d1b5b4d...c6a4), Table and eqs. 36-37, 42-48:
# P_b = 0.1022515592973(10) d, e_T = 0.087777023(61), m_A = 1.338185, m_B = 1.248868;
# Pdot_b,GR(2.5PN, the quadrupole formula) = -1.247810e-12 (eq. 45); with 3.5PN -1.247827e-12 (eq. 47);
# Pdot_b,GW = -1.247782(79)e-12 (eq. 44, intrinsic less the spin-down mass loss).
dp = pbdot('1.338185', '1.248868', '0.1022515592973', '0.087777023')
dp_gr = mpm.mpf('-1.247810e-12'); dp_m, dp_s = mpm.mpf('-1.247782e-12'), mpm.mpf('0.000079e-12')
r_ht = abs(ht/ht_gr - 1); r_dp = abs(dp/dp_gr - 1)
say('W5  B1913+16: read route %s; paper GR %s; rel diff %s (tol 1e-3): %s' % (mpm.nstr(ht, 8), mpm.nstr(ht_gr, 6), mpm.nstr(r_ht, 3), r_ht < 1e-3))
say('    measured/read route = %s, %s sigma (within 2: %s)' % (mpm.nstr(ht_m/ht, 6), mpm.nstr((ht_m/ht - 1)/(ht_s/abs(ht)), 3), abs((ht_m/ht - 1)/(ht_s/abs(ht))) < 2))
say('    double pulsar: read route %s; paper GR (quadrupole, eq. 45) %s; rel diff %s (tol 1e-4): %s' % (mpm.nstr(dp, 8), mpm.nstr(dp_gr, 7), mpm.nstr(r_dp, 3), r_dp < 1e-4))
say('    measured/read route = %s, %s sigma (within 2: %s); against eq. 47 with 3.5PN the paper has 0.999963(63)' % (mpm.nstr(dp_m/dp, 8), mpm.nstr((dp_m/dp - 1)/(dp_s/abs(dp)), 3), abs((dp_m/dp - 1)/(dp_s/abs(dp))) < 2))
open('runs/gwr/run1.txt', 'w').write('\n'.join(out) + '\n')
