"""SML: the smallest faced thing (spin-1/2) and the faceless state as facings summed (plans/sml-plan.md)."""
import os, itertools
import sympy as sp
import numpy as np

out = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)

th, ph, r, t = sp.symbols('theta phi r t', positive=True)
I2 = sp.eye(2)
sx = sp.Matrix([[0, 1], [1, 0]]); sy = sp.Matrix([[0, -sp.I], [sp.I, 0]]); sz = sp.Matrix([[1, 0], [0, -1]])
def proj(v):  # |n><n| = (I + n.sigma)/2
    return (I2 + v[0]*sx + v[1]*sy + v[2]*sz)/2

# P1: facing n = z, direction u at angle th in the xz-plane
n = (0, 0, 1); u = (sp.sin(th), 0, sp.cos(th))
p = sp.simplify((proj(n)*proj(u)).trace())
P1a = sp.simplify(p - (1 + sp.cos(th))/2) == 0 and sp.simplify(p - sp.cos(th/2)**2) == 0
p_t = sp.simplify(p.subs(th, 2*sp.atan(t)))
P1b = sp.simplify(p_t - 1/(1 + t**2)) == 0
# also with a general facing: (1 + n.u)/2
a, b = sp.symbols('a b', real=True)
ng = (sp.sin(a)*sp.cos(b), sp.sin(a)*sp.sin(b), sp.cos(a))
pg = sp.simplify((proj(ng)*proj(u)).trace())
P1c = sp.simplify(pg - (1 + sum(x*y for x, y in zip(ng, u)))/2) == 0
P1 = P1a and P1b and P1c
say('P1 prob = (1 + cos th)/2 = cos^2(th/2):', P1a, '| in t = tan(th/2):', p_t, P1b, '| general facing (1 + n.u)/2:', P1c, '| holds:', P1)

# P2: stereographic radius from the pole n is tan(th/2); spinor (cos th/2, sin th/2) = (1, t)/sqrt(1+t^2)
x = sp.sin(th)/(1 + sp.cos(th))            # projection from the antipode onto the tangent plane at n
P2a = sp.simplify((x - sp.tan(th/2)).rewrite(sp.tan)) == 0 and sp.simplify(x.subs(th, 2*sp.atan(t)) - t) == 0   # the first run's bare simplify left it unreduced
spinor = sp.Matrix([sp.cos(th/2), sp.sin(th/2)]).subs(th, 2*sp.atan(t))
P2b = sp.simplify(spinor*sp.sqrt(1 + t**2) - sp.Matrix([1, t])) == sp.zeros(2, 1)
P2 = P2a and P2b
say('P2 stereographic r = tan(th/2):', P2a, '| spinor = (1, t)/sqrt(1+t^2):', P2b, '| holds:', P2)

# P3: average over every facing
rho = sp.zeros(2, 2)
nn = (sp.sin(th)*sp.cos(ph), sp.sin(th)*sp.sin(ph), sp.cos(th))
P = proj(nn)
for i in range(2):
    for j in range(2):
        rho[i, j] = sp.integrate(sp.integrate(sp.simplify(P[i, j])*sp.sin(th), (th, 0, sp.pi)), (ph, 0, 2*sp.pi))/(4*sp.pi)
P3 = sp.simplify(rho - I2/2) == sp.zeros(2, 2)
say('P3 average over facings =', rho.tolist(), '| = I/2:', P3)

# P4: stereographic chart: weight 1/(1+r^2), dOmega = 4 r dr dphi/(1+r^2)^2
integrand = sp.simplify(1/(1 + r**2)*4*r/(1 + r**2)**2)
radial = sp.integrate(integrand, (r, 0, sp.oo))
full = radial*2*sp.pi
P4 = integrand.is_rational_function(r) and radial == 1 and sp.simplify(full/(4*sp.pi) - sp.Rational(1, 2)) == 0
say('P4 integrand =', integrand, '| radial total =', radial, '| times 2pi =', full, '| over the declared 4pi =', sp.simplify(full/(4*sp.pi)), '| holds:', P4)

# P5: balanced finite sets
def mix(vs):
    M = sp.zeros(2, 2)
    for v in vs: M += proj(v)
    return sp.simplify(M/len(vs))
two = [(0, 0, 1), (0, 0, -1)]
octa = [v for v in itertools.product([-1, 0, 1], repeat=3) if sum(abs(c) for c in v) == 1]
P5a = mix(two) == I2/2 and mix(octa) == I2/2
g = (1 + 5**0.5)/2
ico = []
for s1 in (1, -1):
    for s2 in (1, -1):
        ico += [(0, s1, s2*g), (s1, s2*g, 0), (s2*g, 0, s1)]
dode = list(itertools.product([-1, 1], repeat=3))
for s1 in (1, -1):
    for s2 in (1, -1):
        dode += [(0, s1/g, s2*g), (s1/g, s2*g, 0), (s2*g, 0, s1/g)]
X = np.array([[0, 1], [1, 0]], complex); Y = np.array([[0, -1j], [1j, 0]]); Z = np.array([[1, 0], [0, -1]], complex)
def mixn(vs):
    V = np.array(vs, float); V /= np.linalg.norm(V, axis=1)[:, None]
    M = sum((np.eye(2) + v[0]*X + v[1]*Y + v[2]*Z)/2 for v in V)/len(V)
    return np.abs(M - np.eye(2)/2).max()
e12, e20 = mixn(ico), mixn(dode)
P5 = P5a and e12 < 1e-14 and e20 < 1e-14
say('P5 two opposite, octahedron 6: exactly I/2:', P5a, f'| icosahedron 12: max dev {e12:.1e}; dodecahedron 20: {e20:.1e} | holds:', P5)

# P6: random facings
rng = np.random.default_rng(2026)
Ns = [10, 100, 1000, 10000]; means = []
for N in Ns:
    S = np.empty(2000)
    for k in range(2000):
        V = rng.normal(size=(N, 3)); V /= np.linalg.norm(V, axis=1)[:, None]
        S[k] = np.linalg.norm(V.sum(0))/N
    means.append(S.mean())
c0 = (8/(3*np.pi))**0.5
slope = np.polyfit(np.log(Ns), np.log(means), 1)[0]
consts = [m*N**0.5 for m, N in zip(means, Ns)]
P6 = abs(slope + 0.5) <= 0.03 and all(abs(c/c0 - 1) <= 0.03 for c, N in zip(consts, Ns) if N >= 100)
for N, m, c in zip(Ns, means, consts):
    say(f'P6 N = {N}: mean polarization {m:.5f}, times sqrt N {c:.4f} (predicted {c0:.4f}, off {100*(c/c0 - 1):+.2f}%)')
say(f'P6 fitted exponent {slope:.4f} | holds: {P6}')
say('KS killed:', not (P1 and P2 and P3 and P4 and P5 and P6))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sml.txt'), 'w').write('\n'.join(out) + '\n')
