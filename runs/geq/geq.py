"""GEQ: gravity's equations from faced reads summed (plans/geq-plan.md). G = 1."""
import os, math
import sympy as sp
import mpmath as mp
import numpy as np

out = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)

# ---- G1a: uniform ball, exact
a, D, x = sp.symbols('a D x', positive=True)
# with x = sin(theta): integral of chord*cos over the cap = 2pi * int_0^{a/D} 2 sqrt(a^2 - D^2 x^2) x dx
G1a_val = sp.simplify(2*sp.pi*sp.integrate(2*sp.sqrt(a**2 - D**2*x**2)*x, (x, 0, a/D)))
G1a = sp.simplify(G1a_val - sp.Rational(4, 3)*sp.pi*a**3/D**2) == 0
say('G1a ball: integral of chord(u) u dOmega =', G1a_val, '| = (4pi/3) a^3/D^2:', G1a)

# ---- G1b: Gaussian, 25 digits
mp.mp.dps = 40
def T_read(z):
    z = mp.mpf(z)
    P = lambda c: mp.e**(-z**2*(1 - c**2))*mp.sqrt(mp.pi)/2*mp.erfc(z*c)   # paint: mass met along the ray
    return 2*mp.pi*mp.quad(lambda c: P(c)*c, [-1, 0, 1])
def T_newton(z):
    z = mp.mpf(z)
    Mz = mp.pi**1.5*(mp.erf(z) - 2*z*mp.e**(-z**2)/mp.sqrt(mp.pi))
    return -Mz/z**2
G1b = True
for z in ['0.5', '1.5']:
    r_, n_ = T_read(z), T_newton(z); d = abs(r_ - n_)
    G1b &= d < mp.mpf('1e-25')
    say(f'G1b Gaussian at z = {z}: read-sum {mp.nstr(r_, 30)}, Newton {mp.nstr(n_, 30)}, |diff| {mp.nstr(d, 3)}')
say('G1 holds:', G1a and G1b)

# ---- G2: Gauss's law
X, Y = sp.symbols('X Y', real=True)
face = sp.integrate(sp.integrate(1/(X**2 + Y**2 + 1)**sp.Rational(3, 2), (X, -1, 1)), (Y, -1, 1))
face = sp.simplify(face)
G2a = sp.simplify(face - 2*sp.pi/3) == 0 or abs(sp.N(face - 2*sp.pi/3, 50)) < 1e-45
say('G2 cube face from its centre: flux =', face, '=', sp.N(face, 20), '| = 2pi/3:', G2a, '| six faces:', sp.N(6*face, 20))
G2s = sp.integrate(sp.integrate(sp.sin(sp.Symbol('t')), (sp.Symbol('t'), 0, sp.pi)), (sp.Symbol('f'), 0, 2*sp.pi))
say('G2 sphere about the mass: flux = total solid angle =', G2s)
mp.mp.dps = 30
def cube_flux(q):
    q = [mp.mpf(v) for v in q]; tot = mp.mpf(0)
    for ax in range(3):
        for sgn in (1, -1):
            o = [i for i in range(3) if i != ax]
            def f(u, v):
                pt = [0, 0, 0]; pt[ax] = sgn; pt[o[0]] = u; pt[o[1]] = v
                d = [pt[i] - q[i] for i in range(3)]
                return sgn*d[ax]/(d[0]**2 + d[1]**2 + d[2]**2)**1.5
            tot += mp.quad(f, [-1, 1], [-1, 1])
    return tot
fin, fout = cube_flux(['0.3', '-0.2', '0.1']), cube_flux(['1.7', '0', '0'])
G2b = abs(fin - 4*mp.pi) < mp.mpf('1e-25') and abs(fout) < mp.mpf('1e-25')
say(f'G2 unit cube, mass off centre inside: {mp.nstr(fin, 28)} (4pi = {mp.nstr(4*mp.pi, 28)}); outside: {mp.nstr(fout, 3)}')
G2 = G2a and G2s == 4*sp.pi and G2b
say('G2 holds:', G2)

# ---- G3: Poisson
r = sp.symbols('r', positive=True)
Mr = sp.pi**sp.Rational(3, 2)*(sp.erf(r) - 2*r*sp.exp(-r**2)/sp.sqrt(sp.pi))
g = -Mr/r**2
div = sp.simplify(sp.diff(r**2*g, r)/r**2)
G3 = sp.simplify(div + 4*sp.pi*sp.exp(-r**2)) == 0
say('G3 div T =', div, '| = -4 pi rho:', G3)

# ---- G4: Gauss's law in the toy
rng = np.random.default_rng(20261211)
def unit(v): return v/np.linalg.norm(v, axis=-1, keepdims=True)
def frame(n):
    a_ = np.where(np.abs(n[:, :1]) < 0.9, np.array([[1., 0, 0]]), np.array([[0., 1, 0]]))
    e1 = unit(np.cross(n, a_)); e2 = np.cross(n, e1); return e1, e2
def addresses(n, K):
    P = n.shape[0]; U = rng.random((P, K)); c = 2*np.sqrt(U) - 1
    s = np.sqrt(np.clip(1 - c*c, 0, None)); f = 2*math.pi*rng.random((P, K)); e1, e2 = frame(n)
    return c[..., None]*n[:, None, :] + s[..., None]*(np.cos(f)[..., None]*e1[:, None, :] + np.sin(f)[..., None]*e2[:, None, :])
def paint_ball(p, u, S):
    d = S - p[:, None, :]; b = (u*d).sum(-1); c = (d*d).sum(-1) - 1.0; disc = b*b - c
    return np.where((disc > 0) & (b > 0), 2*np.sqrt(np.clip(disc, 0, None)), 0.0)
def composite_field(c0, S, Npairs=500, K=1000):
    v = unit(rng.normal(size=(Npairs, 3))); rr = 0.1*rng.random(Npairs)**(1/3)
    p = np.repeat(c0 + v*rr[:, None], 2, 0); n = unit(rng.normal(size=(Npairs, 3)))
    n = np.stack([n, -n], 1).reshape(-1, 3)
    R = np.empty((len(p), 3))
    for i in range(0, len(p), 250):
        u = addresses(n[i:i+250], K)
        R[i:i+250] = (2*math.pi/K)*(paint_ball(p[i:i+250], u, S)[..., None]*u).sum(1)
    N = len(p)
    return R.sum(0)/(0.5*N), R.std(0, ddof=1)*math.sqrt(N)/(0.5*N)
m = 100; Rs = 3.0
k = np.arange(m) + 0.5; th = np.arccos(1 - 2*k/m); ph = math.pi*(1 + 5**0.5)*k
pts = Rs*np.stack([np.sin(th)*np.cos(ph), np.sin(th)*np.sin(ph), np.cos(th)], 1)
M = 4*math.pi/3; dA = 4*math.pi*Rs**2/m
G4 = True
for label, S, target in [('inside', np.zeros(3), -4*math.pi*M), ('outside', np.array([5., 0, 0]), 0.0)]:
    flux = 0.0; var = 0.0
    for q in pts:
        g_, se = composite_field(q, S); nhat = q/Rs
        flux += (g_ @ nhat)*dA; var += ((se*nhat)**2).sum()*dA**2
    se_f = math.sqrt(var); z = (flux - target)/se_f
    ok = abs(z) < 3 and (target == 0 or abs(flux/target - 1) < 0.03); G4 &= ok
    rel = f', ratio {flux/target:.4f}' if target else ''
    say(f'G4 toy, ball {label}: flux {flux:.4f} +/- {se_f:.4f}, target {target:.4f}{rel}, z {z:+.2f}; ok {ok}')
say('G4 holds:', G4)
say('KG killed:', not (G1a and G1b and G2 and G3 and G4))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'geq.txt'), 'w').write('\n'.join(out) + '\n')
