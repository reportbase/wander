# KFM run 1: the kept form. Exact checks in sympy (plans/kfm-plan.md, predictions P1-P9), one numerical check (P7).
import sympy as sp, numpy as np

ok_all = True
def check(name, cond, note=''):
    global ok_all
    ok_all &= bool(cond)
    print(f"{'PASS' if cond else 'FAIL'}  {name}  {note}")

a, b, s, t, z = sp.symbols('a b s t z')
m11, m12, m21, m22 = sp.symbols('m11 m12 m21 m22', real=True)
p, q, r, w = sp.symbols('p q r w', real=True)

def Qf(X, A, B):   # kept form: det[(A,B), X(A,B)]
    v = sp.Matrix([A, B]); return sp.expand(sp.Matrix.hstack(v, X*v).det())

# P1 the rate, for every M; the trace drops out
M = sp.Matrix([[m11, m12], [m21, m22]])
X = M - (M.trace()/2)*sp.eye(2)
da, db = M*sp.Matrix([a, b])
rate = sp.simplify(((db*a - da*b)/a**2).subs(b, s*a))
check('P1 ds/dt = Q(1,s), trace drops out', sp.simplify(rate - Qf(X, 1, s)) == 0, f'Q(1,s) = {sp.factor(Qf(X,1,s))}')

# P2 Q kept under e^{tX}: X^2 = Delta I, e^{tX} = cosh(tw) I + sinh(tw)/w X with w^2 = Delta = p^2 + q r
Xg = sp.Matrix([[p, q], [r, -p]])
check('P2a X^2 = Delta I', sp.simplify(Xg*Xg - (p**2 + q*r)*sp.eye(2)) == sp.zeros(2))
rw = (w**2 - p**2)/q                      # so that Delta = w^2
Xw = Xg.subs(r, rw)
E = sp.cosh(t*w)*sp.eye(2) + sp.sinh(t*w)/w*Xw
Ev = E*sp.Matrix([a, b])
diff = sp.simplify((Qf(Xw, Ev[0], Ev[1]) - Qf(Xw, a, b)).rewrite(sp.exp))
check('P2b Q(e^{tX} v) = Q(v)', diff == 0)
check('P2c det e^{tX} = 1', sp.simplify(E.det().rewrite(sp.exp)) == 1)

# P3 the finite map keeps rho = 1/Q(1,s), general X
phi = (E[1,0] + E[1,1]*s)/(E[0,0] + E[0,1]*s)
rho = lambda u: 1/Qf(Xw, 1, u)
inv = sp.simplify((rho(phi)*sp.diff(phi, s) - rho(s)).rewrite(sp.exp))
check('P3a rho(phi_t(s)) phi_t\'(s) = rho(s), general X', inv == 0)
# uniqueness: stationary continuity (rho v)' = 0 forces rho = C/v on each interval
f = sp.Function('rho')
sol = sp.dsolve(sp.Eq(sp.diff(f(s)*Qf(Xg, 1, s), s), 0), f(s))
check('P3b stationary density = C/Q(1,s), no other', sp.simplify(sol.rhs*Qf(Xg, 1, s)).free_symbols <= {sp.Symbol('C1')}, str(sol.rhs))
for nm, Xs in [('rotation', sp.Matrix([[0,-1],[1,0]])), ('shear', sp.Matrix([[0,0],[1,0]])), ('scaling', sp.Matrix([[-sp.Rational(1,2),0],[0,sp.Rational(1,2)]]))]:
    Et = sp.simplify((t*Xs).exp())
    ph = (Et[1,0] + Et[1,1]*s)/(Et[0,0] + Et[0,1]*s)
    rr = lambda u: 1/Qf(Xs, 1, u)
    check(f'P3c finite map keeps 1/Q, {nm}', sp.simplify(rr(ph)*sp.diff(ph, s) - rr(s)) == 0, f'phi = {sp.simplify(ph)}, 1/Q = {sp.simplify(rr(s))}')

# P4 fixed shares are the roots of Q(1,s); discriminant 4 Delta
check('P4 disc of Q(1,s) in s = 4 Delta', sp.expand(sp.discriminant(Qf(Xg, 1, s), s) - 4*(p**2 + q*r)) == 0)

# P5 total over the whole line finite iff Delta < 0; centre, scale = Re z, Im z; z the eigenvector's share
qq, nu = sp.symbols('qq nu', positive=True)
Qd = Qf(Xg, 1, s).subs({q: qq, r: -(p**2 + nu**2)/qq})          # Delta = -nu^2 < 0
tot = sp.simplify(sp.integrate(1/(-Qd), (s, -sp.oo, sp.oo)))
check('P5a definite: total finite', tot.is_finite, f'total = {tot}')
zr = [x for x in sp.solve(Qd, s) if sp.im(x) != 0]
zz = [x for x in zr if sp.simplify(sp.im(x)) .is_positive][0]
cauchy = (sp.im(zz)/sp.pi)/((s - sp.re(zz))**2 + sp.im(zz)**2)
check('P5b law = Cauchy at z (root of Q(1,z) in upper half-plane)', sp.simplify(cauchy - (1/(-Qd))/tot) == 0, f'z = {sp.simplify(zz)}')
Xd = Xg.subs({q: qq, r: -(p**2 + nu**2)/qq})
ev = [v for (lam, mult, vecs) in Xd.eigenvects() for v in vecs if sp.im(lam).is_positive]
check('P5c z = share of X\'s eigenvector (eigenvalue +i nu)', sp.simplify(ev[0][1]/ev[0][0] - zz) == 0)
eps = sp.symbols('eps', positive=True)
check('P5d square (Q = a^2... (s-s0)^2): integral to the fixed share diverges', sp.integrate(1/(s**2), (s, eps, 1)).limit(eps, 0) == sp.oo)
check('P5e product: integral to a fixed share diverges', sp.integrate(1/s, (s, eps, 1)).limit(eps, 0) == sp.oo)

# P6 three laws, three kept forms; Jeffreys is none
Xrot = sp.Matrix([[0,-1],[1,0]]); Xtr = sp.Matrix([[1,1],[-1,-1]]); Xsc = sp.Matrix([[-sp.Rational(1,2),0],[0,sp.Rational(1,2)]])
check('P6a rotation keeps a^2+b^2 -> 1/(1+s^2)', sp.factor(Qf(Xrot, a, b)) == a**2 + b**2)
check('P6b transfer keeping the total keeps (a+b)^2 -> 1/(1+s)^2', sp.factor(-Qf(Xtr, a, b)) == (a + b)**2,
      f'Delta = {(Xtr[0,0]**2 + Xtr[0,1]*Xtr[1,0])}, total on s>=0 = {sp.integrate(1/(1+s)**2, (s, 0, sp.oo))}')
check('P6c scaling keeps ab -> 1/s', sp.factor(Qf(Xsc, a, b)) == a*b)
jef = sp.sqrt(s)*(1 + s)
check('P6d Jeffreys: 1/Q(1,s) for no quadratic Q', not jef.is_polynomial(s))

# P7 damped oscillator: x'/x Cauchy at -gamma + i omega_d
g, w0 = sp.symbols('gamma omega0', positive=True)
Mo = sp.Matrix([[0, 1], [-w0**2, -2*g]])
Qo = Qf(Mo - (Mo.trace()/2)*sp.eye(2), 1, s)
check('P7a Q(1,s) = -(s^2 + 2 gamma s + omega0^2)', sp.expand(Qo + s**2 + 2*g*s + w0**2) == 0)
roots = sp.solve(Qo, s)
check('P7b z = eigenvalue -gamma + i omega_d', any(sp.simplify(x - (-g + sp.I*sp.sqrt(w0**2 - g**2))) == 0 for x in roots), str(roots))
# numeric: integrate the ODE with RK4, sample evenly over whole half-periods
gam, om0 = 0.3, 2.0; omd = np.sqrt(om0**2 - gam**2)
half = np.pi/omd; nh = 20; N = 10**6; T = nh*half
dt = T/N
def f(y): return np.array([y[1], -om0**2*y[0] - 2*gam*y[1]])
y = np.array([1.0, 0.0]); xs = np.empty(N); vs = np.empty(N)
for i in range(N):
    xs[i], vs[i] = y
    k1 = f(y); k2 = f(y + dt/2*k1); k3 = f(y + dt/2*k2); k4 = f(y + dt*k3)
    y = y + dt/6*(k1 + 2*k2 + 2*k3 + k4)
sh = vs/xs
qs = np.quantile(sh, [0.25, 0.5, 0.75])
pred = np.array([-gam - omd, -gam, -gam + omd])
err = np.max(np.abs(qs - pred))/omd
check('P7c quartiles of x\'/x = -gamma -/+ omega_d (RK4, 1e6 even samples, 20 half-periods)', err < 1e-3,
      f'quartiles {qs.round(6)} vs {pred.round(6)}, max err {err:.2e} omega_d')

# P8 relations outside geometry, sorted by what they keep
def cls(Mx):
    Xx = Mx - (Mx.trace()/2)*sp.eye(2)
    D = sp.simplify(Xx[0,0]**2 + Xx[0,1]*Xx[1,0])
    k = 'definite' if D.is_negative else ('square' if D == 0 else ('two lines' if D.is_positive else '?'))
    return k, sp.factor(Qf(Xx, a, b))
om, m, Cc, Ll, Om, rho_, kap, u_, c_, r1, r2, sq = sp.symbols('omega m C L Omega rho kappa u c r1 r2 r_sq', positive=True)
p0 = sp.Rational(2, 5); q0 = 1 - p0
examples = [
    ('oscillator (x, p/m omega)', sp.Matrix([[0, om], [-om, 0]]), 'definite'),
    ('LC circuit (sqrt(C) v, sqrt(L) i)', sp.Matrix([[0, -1/sp.sqrt(Ll*Cc)], [1/sp.sqrt(Ll*Cc), 0]]), 'definite'),
    ('spin amplitudes, field across (Rabi, real)', sp.Matrix([[0, -Om/2], [Om/2, 0]]), 'definite'),
    ('polarization rotator (Ex, Ey)', sp.Matrix([[0, -rho_], [rho_, 0]]), 'definite'),
    ('coupled oscillators (A1, i A2)', sp.Matrix([[0, -kap], [kap, 0]]), 'definite'),
    ('Galilean boost (t, x)', sp.Matrix([[0, 0], [1, 0]]), 'square'),
    ('free particle (p, x)', sp.Matrix([[0, 0], [1/m, 0]]), 'square'),
    ('transfer keeping the total', sp.Matrix([[1, 1], [-1, -1]]), 'square'),
    ('Lorentz boost (ct, x)', sp.Matrix([[0, 1], [1, 0]]), 'two lines'),
    ('Bayesian odds update', sp.Matrix([[-sp.Rational(1,2), 0], [0, sp.Rational(1,2)]]), 'two lines'),
    ('two populations growing at r1 > r2', sp.Matrix([[r1 + r2, 0], [0, r2]]), 'two lines'),
    ('squeezing (x, p)', sp.Matrix([[-sq, 0], [0, sq]]), 'two lines'),
    ('mixing toward share 3/2', sp.Matrix([[-q0, p0], [q0, -p0]]), 'two lines'),
]
for nm, Mx, want in examples:
    k, Qx = cls(Mx)
    check(f'P8 {nm}: {want}', k == want, f'keeps {Qx}')
Xmix = sp.Matrix([[-q0, p0], [q0, -p0]])
check('P8 mixing fixed at the target share and at -1', set(sp.solve(Qf(Xmix, 1, s), s)) == {q0/p0, -1})
x_, tau = sp.symbols('x tau', real=True)
ZL = sp.I*x_; Zin = (ZL + sp.I*tau)/(1 + sp.I*ZL*tau)     # Z0 = 1
check('P8 transmission line: x_in = (x + tan bl)/(1 - x tan bl)', sp.simplify(Zin/sp.I - (x_ + tau)/(1 - x_*tau)) == 0)
be, uu = sp.symbols('beta u', real=True)
check('P8 Lorentz: weight 1/(1-beta^2) is flat in rapidity', sp.simplify(sp.diff(sp.atanh(be), be) - 1/(1 - be**2)) == 0)

# P9 velocities are odds
k = lambda B: sp.sqrt((1 + B)/(1 - B))
check('P9a Doppler factors multiply when boosts compose', sp.simplify((k((be + uu)/(1 + be*uu)) - k(be)*k(uu)).subs({be: sp.Rational(1,3), uu: sp.Rational(2,7)})) == 0
      and sp.simplify(k((be + uu)/(1 + be*uu))**2 - (k(be)*k(uu))**2) == 0)
P = (1 + be)/2
check('P9b k^2 = odds of (1+beta)/2', sp.simplify(k(be)**2 - P/(1 - P)) == 0)
check('P9c rapidity = half the log-odds', sp.simplify(sp.atanh(be) - sp.log(P/(1 - P))/2) == 0 or
      sp.simplify((sp.atanh(be) - sp.log(P/(1 - P))/2).rewrite(sp.log)) == 0)

print('\nALL PASS' if ok_all else '\nSOME FAILED')
