"""SHF: the field from faced reads alone, in slopes (plans/shf-plan.md). G = c = 1, signature -+++."""
import os, itertools
import numpy as np
import sympy as sp
from scipy import integrate, optimize

out = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)
ok = {}

s1, s2, rho_, w = sp.symbols('s1 s2 rho w', real=True)
a, D, M, b, z, s, beta, r = sp.symbols('a D M b z s beta r', positive=True)

# ---- Y1: the hemisphere in slopes
u = sp.Matrix([s1, s2, 1])/sp.sqrt(1 + s1**2 + s2**2)
J = sp.simplify(u.dot(u.diff(s1).cross(u.diff(s2))))
J_ok = sp.simplify(J - (1 + s1**2 + s2**2)**sp.Rational(-3, 2)) == 0
total = sp.integrate((1 + rho_**2)**sp.Rational(-3, 2)*rho_, (rho_, 0, sp.oo))   # radial part, no pi
hemi = 2*sp.pi*total                                                             # the angle's total, declared
say('Y1 dOmega in slopes =', J, '| = (1+|s|^2)^(-3/2):', J_ok, '| radial total', total, '(no pi); with the angle declared:', hemi)

# a uniform ball (radius a, centre at distance D on the pole) read through the upper hemisphere in slopes:
# read along u: rho0 * chord = rho0 * 2 sqrt(a^2 - D^2 + (u.c)^2), u.c = D/sqrt(1+rho^2); pull along the pole: u_z = 1/sqrt(1+rho^2)
rho0 = M/(sp.Rational(4, 3)*sp.pi*a**3)
# substitute w = 1/(1+rho^2): rho drho = -dw/(2 w^2); integrand rho0*2*sqrt(a^2-D^2+D^2 w)* w^(1/2) * w^(3/2) * 2 pi * rho drho
integrand_w = rho0*2*sp.sqrt(a**2 - D**2 + D**2*w)*w**2*2*sp.pi/(2*w**2)
wmin = (D**2 - a**2)/D**2
Fz = sp.simplify(sp.integrate(integrand_w, (w, wmin, 1)))
pole_ok = sp.simplify(Fz - M/D**2) == 0
say('Y1 ball on the pole, read through one hemisphere in slopes: F =', Fz, '| = M/D^2:', pole_ok, '| pi in F:', Fz.has(sp.pi))

def hemi_field(n_axis, c, a_, rho0_):
    """field at the origin from a ball (centre c, radius a_) read through the hemisphere about n_axis, in its slopes:
    polar slopes (rho, phi), rho = q/(1 - q); for each phi the ball's slope interval found by root-finding, then quad."""
    from scipy.optimize import brentq
    n = np.asarray(n_axis, float); n /= np.linalg.norm(n)
    t1 = np.cross(n, [1, 0, 0] if abs(n[0]) < 0.9 else [0, 1, 0]); t1 /= np.linalg.norm(t1); t2 = np.cross(n, t1)
    cc = c @ c
    def parts(q, ph):
        rr = q/(1 - q); x, y = rr*np.cos(ph), rr*np.sin(ph); qq = np.sqrt(1 + rr*rr)
        uu = (x*t1 + y*t2 + n)/qq; uc = uu @ c
        return uu, uc, a_**2 - cc + uc*uc, rr, qq
    def g(q, ph):                                    # > 0 inside the ball's image
        uu, uc, disc, rr, qq = parts(q, ph); return disc if uc > 0 else -1.0
    def inner(ph, k):
        Q = np.linspace(0, 1 - 1e-12, 4001); G = np.array([g(q, ph) for q in Q]); tot = 0.0
        inside = G > 0
        if not inside.any(): return 0.0
        edges = np.flatnonzero(np.diff(inside.astype(int)))
        lo = brentq(g, Q[edges[0]], Q[edges[0] + 1], args=(ph,), xtol=1e-15) if not inside[0] else 0.0
        hi = brentq(g, Q[edges[-1]], Q[edges[-1] + 1], args=(ph,), xtol=1e-15) if not inside[-1] else 1.0
        def f(q):
            uu, uc, disc, rr, qq = parts(q, ph)
            if disc <= 0 or uc <= 0: return 0.0
            return rho0_*2*np.sqrt(disc)*uu[k]/qq**3*rr/(1 - q)**2      # rho drho, drho = dq/(1-q)^2
        return integrate.quad(f, lo, hi, epsabs=1e-13, epsrel=1e-12, limit=200)[0]
    PH = np.linspace(0, 2*np.pi, 2001); has = np.array([max(g(q, ph) for q in np.linspace(0, 1 - 1e-9, 400)) > 0 for ph in PH])
    res = np.zeros(3)
    for k in range(3):
        if has.all(): res[k] = integrate.quad(lambda ph: inner(ph, k), 0, 2*np.pi, epsabs=1e-12, epsrel=1e-11, limit=200)[0]; continue
        # the arc of phi where the ball lies, endpoints refined by bisection on "any inside"
        idx = np.flatnonzero(has); runs_ = np.split(idx, np.flatnonzero(np.diff(idx) > 1) + 1)
        anyin = lambda ph: max(g(q, ph) for q in np.linspace(0, 1 - 1e-9, 2000)) > 0
        def edge(p_in, p_out):
            for _ in range(50):
                mid = (p_in + p_out)/2
                if anyin(mid): p_in = mid
                else: p_out = mid
            return p_in
        for rn in runs_:
            p0 = edge(PH[rn[0]], PH[rn[0] - 1]) if rn[0] > 0 else 0.0
            p1 = edge(PH[rn[-1]], PH[rn[-1] + 1]) if rn[-1] < len(PH) - 1 else 2*np.pi
            res[k] += integrate.quad(lambda ph: inner(ph, k), p0, p1, epsabs=1e-12, epsrel=1e-11, limit=200)[0]
    return res

a_, Dn, Mn = 1.0, 3.0, 1.0; r0 = Mn/(4/3*np.pi*a_**3)
e = np.array([1.0, 2.0, 2.0])/3.0; c = Dn*e
F_t = hemi_field([0, 0, 1], c, a_, r0)                     # tilted, wholly in the upper hemisphere
e2 = np.array([1.0, 0.0, 0.0]); c2 = Dn*e2               # on the equator: half in each hemisphere
F_up = hemi_field([0, 0, 1], c2, a_, r0); F_dn = hemi_field([0, 0, -1], c2, a_, r0)
newton = lambda ee: Mn/Dn**2*ee
err_t = np.max(np.abs(F_t - newton(e))); err_s = np.max(np.abs(F_up + F_dn - newton(e2)))
say(f'Y1 tilted ball, one hemisphere: F = {F_t}, Newton {newton(e)}, max error {err_t:.1e}')
say(f'Y1 ball on the equator: upper {F_up}, lower {F_dn}, sum {F_up + F_dn}, Newton {newton(e2)}, max error {err_s:.1e}')
ok['Y1'] = J_ok and pole_ok and not Fz.has(sp.pi) and not total.has(sp.pi) and err_t < 1e-7 and err_s < 1e-7
say('Y1 holds:', ok['Y1'])

# ---- Y2: faces summed until they cancel
ux, uy, uz = sp.symbols('u_x u_y u_z', real=True); U = sp.Matrix([ux, uy, uz])
phi = (1 + sp.sqrt(5))/2
octa = [sp.Matrix(v) for v in [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]]
tetra = [sp.Matrix(v)/sp.sqrt(3) for v in [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]]
ico = [sp.Matrix(v)/sp.sqrt(1 + phi**2) for p in [(0,1,phi)] for v in
       set(itertools.chain.from_iterable([[(x*sx, y*sy, zz*sz) for sx in (1,-1) for sy in (1,-1) for sz in (1,-1)]
           for (x, y, zz) in [(0,1,phi),(1,phi,0),(phi,0,1)]]))]
ico = [v for i, v in enumerate(ico) if all(sp.simplify(v - ico[j]) != sp.zeros(3,1) for j in range(i))]
dode_raw = [(x, y, zz) for x in (1,-1) for y in (1,-1) for zz in (1,-1)] + \
    [p for (x, y, zz) in [(0, 1/phi, phi), (1/phi, phi, 0), (phi, 0, 1/phi)] for p in
     {(x*sx, y*sy, zz*sz) for sx in (1,-1) for sy in (1,-1) for sz in (1,-1)}]
dode = []
for v in dode_raw:
    m = sp.Matrix(v)/sp.sqrt(3)
    if all(sp.simplify(m - d) != sp.zeros(3,1) for d in dode): dode.append(m)
say('Y2 counts: tetra', len(tetra), 'octa', len(octa), 'ico', len(ico), 'dode', len(dode))
spin_ok = True
for name, S in [('tetra', tetra), ('octa', octa), ('ico', ico), ('dode', dode)]:
    W = sp.simplify(sum(((1 + n.dot(U))/2 for n in S), sp.Integer(0)))
    good = sp.simplify(W - sp.Rational(len(S), 2)) == 0; spin_ok &= good
    say(f'Y2 spin faces, {name} (sum of n = 0): weight =', W, '| = N/2 in every direction:', good)
# unbalanced: three faces along +x, +y, +z; a point mass at direction e reads W(e) M/D^2
S3 = [sp.Matrix([1,0,0]), sp.Matrix([0,1,0]), sp.Matrix([0,0,1])]
W3 = sp.expand(sum(((1 + n.dot(U))/2 for n in S3), sp.Integer(0)))
nsum = sum(S3, sp.zeros(3,1))
dip_ok = sp.simplify(W3 - (sp.Rational(3, 2) + nsum.dot(U)/2)) == 0
say('Y2 unbalanced (+x,+y,+z): weight =', W3, '| = N/2 + (sum n . e)/2, the dipole term on M/D^2:', dip_ok)
# Lambert faces: spread of sum max(0, n.u) over u
def lam_spread(S):
    V = np.array([[float(x) for x in n] for n in S])
    g = lambda q: np.maximum(0, V @ (q/np.linalg.norm(q))).sum()
    rng = np.random.default_rng(1); P = rng.normal(size=(200000, 3)); P /= np.linalg.norm(P, axis=1)[:, None]
    vals = np.maximum(0, P @ V.T).sum(1)
    lo = min((optimize.minimize(g, P[i], method='Nelder-Mead', options={'xatol': 1e-13, 'fatol': 1e-15}).fun for i in np.argsort(vals)[:20]))
    hi = -min((optimize.minimize(lambda q: -g(q), P[i], method='Nelder-Mead', options={'xatol': 1e-13, 'fatol': 1e-15}).fun for i in np.argsort(-vals)[:20]))
    return hi, lo, hi/lo
rad = {'octa': 3**0.5, 'ico': 1.17557, 'dode': 1.09545}
lam_ok = True
for name, S in [('octa', octa), ('ico', ico), ('dode', dode)]:
    hi, lo, sp_ = lam_spread(S)
    good = sp_ > 1 and abs(sp_ - rad[name]) < 5e-5*rad[name]; lam_ok &= good
    say(f'Y2 Lambert faces, {name}: weight from {lo:.6f} to {hi:.6f}, spread {sp_:.6f} (RAD {rad[name]:.5f}) | residue, matches RAD to 5 digits: {good}')
ok['Y2'] = spin_ok and dip_ok and lam_ok
say('Y2 holds:', ok['Y2'])

# ---- Y3: the reader's own slope
eta = sp.diag(-1, 1, 1, 1)
paints = {'tensor': sp.diag(2*M/r, 2*M/r, 2*M/r, 2*M/r),
          'g00 alone': sp.diag(2*M/r, 0, 0, 0),
          'Nordstrom': -2*M/r*eta}
k = sp.Matrix([1, 0, 0, beta])                      # speed beta along z
want = {'tensor': 2*M/r*(1 + beta**2), 'g00 alone': 2*M/r, 'Nordstrom': 2*M/r*(1 - beta**2)}
bend_want = {'tensor': (1 + beta**2)*2*M/(b*beta**2), 'g00 alone': 2*M/(b*beta**2), 'Nordstrom': (1 - beta**2)*2*M/(b*beta**2)}
y3 = True
for name, h in paints.items():
    c_ = sp.simplify((k.T*h*k)[0])
    ang = sp.simplify(-1/(2*beta**2)*sp.integrate(sp.diff(c_.subs(r, sp.sqrt(b**2 + z**2)), b), (z, -sp.oo, sp.oo)))
    g1 = sp.simplify(c_ - want[name]) == 0 and sp.simplify(ang - bend_want[name]) == 0; y3 &= g1
    say(f'Y3 {name}: coupling h_mn k k =', sp.factor(c_), '| bend =', sp.factor(ang), '| at the corner beta = 1:', sp.simplify(ang.subs(beta, 1)), '| as predicted:', g1)
hbar = sp.diag(4*M/r, 0, 0, 0); kn = sp.Matrix([1, 0, 0, 1])
null_ok = sp.simplify((kn.T*hbar*kn)[0] - (kn.T*paints['tensor']*kn)[0]) == 0
say('Y3 null reader: hbar_mn k k = h_mn k k (the trace reversal drops out):', null_ok)
ok['Y3'] = y3 and null_ok
say('Y3 holds:', ok['Y3'], '| the reading (marked): tensor 1 + s^2, Nordstrom 1 - s^2, s = beta; light at s = 1')

# ---- Y4: along the ray in slopes
bend_int = sp.simplify(sp.diff(1/sp.sqrt(b**2 + z**2), b).subs(z, b*s)*b)          # dz = b ds
anti = s/sp.sqrt(1 + s**2)
y4a = sp.simplify(bend_int + (1/b)*(1 + s**2)**sp.Rational(-3, 2)) == 0
y4b = sp.simplify(sp.diff(anti, s) - (1 + s**2)**sp.Rational(-3, 2)) == 0
tot = sp.limit(anti, s, sp.oo) - sp.limit(anti, s, -sp.oo)
shap = sp.integrate((1 + s**2)**sp.Rational(-1, 2), s)
y4 = y4a and y4b and tot == 2 and not tot.has(sp.pi) and not shap.has(sp.pi)
say('Y4 bend integrand in slopes =', bend_int, '| antiderivative', anti, '(algebraic) | total', tot, '| Shapiro antiderivative', shap, '| holds:', y4)
ok['Y4'] = y4

# ---- Y5: pi's ledger, a point mass of given M
steps = {'field M/r^2': M/r**2,
         'h_mn (tensor)': paints['tensor'],
         'coupling (Y3)': want['tensor'],
         'bend at beta = 1': sp.simplify(bend_want['tensor'].subs(beta, 1)),
         'ray total (Y4)': tot,
         'slope measure (Y1)': J,
         'radial total (Y1)': total,
         'ball on the pole in M (Y1)': Fz}
clean = all(not sp.sympify(v).has(sp.pi) for v in steps.values())
for kname, v in steps.items(): say(f'Y5 {kname}: pi?', sp.sympify(v).has(sp.pi))
flux_hemi = M*hemi; flux_sphere = 2*flux_hemi; Mball = sp.Rational(4, 3)*sp.pi*a**3*sp.Symbol('rho0')
declared = flux_hemi.has(sp.pi) and flux_sphere.has(sp.pi) and Mball.has(sp.pi)
say('Y5 declared totals: hemisphere flux', flux_hemi, '; sphere flux (Gauss)', flux_sphere, '; ball mass from density', Mball, '| pi there:', declared)
ok['Y5'] = clean and declared
say('Y5 holds:', ok['Y5'])
say('KY killed:', not all(ok.values()))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shf.txt'), 'w').write('\n'.join(out) + '\n')
