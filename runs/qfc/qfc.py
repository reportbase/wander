"""QFC: the quadratic face (plans/qfc-plan.md). G = c = 1, signature -+++."""
import os, itertools
import sympy as sp

out = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)
ok = {}
t = sp.symbols('t', real=True)
js = [sp.Rational(1, 2), 1, sp.Rational(3, 2), 2, 3]

# ---- Q1
q1 = True
for j in js:
    face = ((1 + (1 - t**2)/(1 + t**2))/2)**(2*j)
    g = sp.simplify(face - 1/(1 + t**2)**(2*j)) == 0 and not face.has(sp.pi); q1 &= g
    say(f'Q1 j = {j}: ((1 + cos)/2)^{2*j} = 1/(1 + t^2)^{2*j}:', g)
ok['Q1'] = q1

# ---- Q2
ux, uy, uz = sp.symbols('u_x u_y u_z', real=True); U = sp.Matrix([ux, uy, uz])
phi = (1 + sp.sqrt(5))/2
def dedupe(vs):
    res = []
    for v in vs:
        if all(sp.simplify(v - w) != sp.zeros(3, 1) for w in res): res.append(v)
    return res
def signs(p): return [(p[0]*a, p[1]*b, p[2]*c) for a in (1, -1) for b in (1, -1) for c in (1, -1)]
sets = {
    'pair': [sp.Matrix([0, 0, 1]), sp.Matrix([0, 0, -1])],
    'tetrahedron': [sp.Matrix(v)/sp.sqrt(3) for v in [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]],
    'octahedron': [sp.Matrix(v) for v in [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]],
    'cube': [sp.Matrix(v)/sp.sqrt(3) for v in signs((1, 1, 1))],
    'icosahedron': dedupe([sp.Matrix(v)/sp.sqrt(1 + phi**2) for p in [(0, 1, phi), (1, phi, 0), (phi, 0, 1)] for v in signs(p)]),
    'dodecahedron': dedupe([sp.Matrix(v)/sp.sqrt(3) for v in signs((1, 1, 1))] +
                           [sp.Matrix(v)/sp.sqrt(3) for p in [(0, 1/phi, phi), (1/phi, phi, 0), (phi, 0, 1/phi)] for v in signs(p)]),
}
for k, v in sets.items():
    assert all(sp.simplify(n.dot(n) - 1) == 0 for n in v), k
say('Q2 sizes:', {k: len(v) for k, v in sets.items()})
designs = {'pair': 1, 'tetrahedron': 2, 'octahedron': 3, 'cube': 3, 'icosahedron': 5, 'dodecahedron': 5}
def on_sphere(expr):
    """reduce a polynomial in u modulo |u|^2 = 1 to a canonical form (degree < 2 in u_z)."""
    P = sp.Poly(sp.expand(expr), uz)
    red = sp.Integer(0)
    for (m,), cf in P.terms():
        red += cf*(1 - ux**2 - uy**2)**(m//2)*uz**(m % 2)
    # coefficients in Q(sqrt 3, sqrt 5), where zero is decidable
    Q = sp.Poly(sp.expand(red), ux, uy, uz, extension=[sp.sqrt(3), sp.sqrt(5)])
    return Q.as_expr()
q2 = True
table = []
for j in js:
    row = []
    for name, S in sets.items():
        tot = sum((((1 + n.dot(U))/2)**(2*j) for n in S), sp.Integer(0))
        c = sp.Rational(len(S), 1)/(2*j + 1)
        resid = sp.simplify(on_sphere(tot - c))
        faceless = resid == 0
        want = designs[name] >= 2*j
        q2 &= (faceless == want); row.append(('✓' if faceless else '✗') + ('' if faceless == want else '!'))
    table.append(row)
    say(f'Q2 j = {j} (degree {2*j}):', dict(zip(sets, row)))
say('Q2 (✓ faceless, ✗ residue, ! against the prediction); faceless constant N/(2j + 1)')
ok['Q2'] = q2

# ---- Q3, Q4
M, b, qq = sp.symbols('M b q', positive=True); tt = sp.symbols('tau', real=True)
eta = sp.diag(-1, 1, 1, 1)
# speed held inside (-1, 1) by a rational chart: v = (1 - q^2)/(1 + q^2), gamma = (1 + q^2)/(2q), gamma (1 - v) = q
v = (1 - qq**2)/(1 + qq**2)
gam = (1 + qq**2)/(2*qq)
k = sp.Matrix([1, 0, 0, 1])                 # light along z; ray (t, b, 0, t)
x = sp.Matrix([b, 0, tt])
def bend(vel, paint):
    vel = sp.Matrix(vel); us = gam*sp.Matrix([1, *vel]) if vel.norm() != 0 else sp.Matrix([1, 0, 0, 0])
    g_ = gam if vel.norm() != 0 else 1
    dx = x - vel*tt
    vhat = vel/vel.norm() if vel.norm() != 0 else sp.zeros(3, 1)
    rp = sp.sqrt(dx.dot(dx) + (g_**2 - 1)*(vhat.dot(dx))**2)
    if paint == 'tensor':
        ul = eta*us; pref = sp.simplify((k.T*(4*M*ul*ul.T)*k)[0])     # null reader: h k k = hbar k k = pref/r'
    else:                                        # Nordstrom: h = -(2M/r') eta
        pref = sp.simplify((k.T*(-2*M*eta)*k)[0])
    hkk = pref/rp
    # r'^2 = b^2 + c^2 tau^2 in every case; read c off and integrate in tau = b x / c
    c2 = sp.simplify((rp**2 - b**2).subs(tt, 1))
    assert sp.simplify(rp**2 - b**2 - c2*tt**2) == 0
    X = sp.symbols('x', real=True)
    inner = sp.integrate(sp.diff(1/sp.sqrt(b**2 + c2*tt**2), b), (tt, -sp.oo, sp.oo))
    inner = sp.simplify(inner)
    a = sp.simplify(sp.factor(-sp.Rational(1, 2)*pref*inner, deep=True))
    return hkk, a
cases = [('at rest', [0, 0, 0], 4*M/b), ('along the ray', [0, 0, v], 4*M/b*gam*(1 - v)), ('across the ray (y)', [0, v, 0], 4*M/b*gam)]
q3 = True
for name, vel, want in cases:
    hkk, a = bend(vel, 'tensor')
    us = gam*sp.Matrix([1, *vel]) if any(vel) else sp.Matrix([1, 0, 0, 0])
    face = sp.simplify(((eta*us).T*k)[0]**2)
    g1 = sp.simplify(a - want) == 0; q3 &= g1
    say(f'Q3 tensor, mass {name}: (u_s.k)^2 =', face, '| h k k =', hkk, '| bend =', a, '| = (4M/b) gamma (1 - v_z):', g1)
long_ = sp.simplify(gam*(1 - v) - sp.sqrt((1 - v)/(1 + v))) == 0
hh = (1 - v)/2; vv = (1 + v)/2
chord = sp.simplify(sp.sqrt(hh/vv) - gam*(1 - v)) == 0
w = sp.Rational(1, 2)*sp.log(vv/hh)
rap = sp.simplify(sp.exp(-w) - gam*(1 - v)) == 0
say('Q3 longitudinal factor gamma(1 - v) = sqrt((1 - v)/(1 + v)):', long_, '| = sqrt(h/v) on the boost chord:', chord, '| = e^(-w), w = (1/2) ln(v/h):', rap)
ok['Q3'] = q3 and long_ and chord and rap
q4 = True
for name, vel, _ in cases:
    hkk, a = bend(vel, 'nordstrom'); g1 = sp.simplify(hkk) == 0 and sp.simplify(a) == 0; q4 &= g1
    say(f'Q4 Nordstrom, mass {name}: h k k =', hkk, '| bend =', a, '| zero:', g1)
ok['Q4'] = q4
for kname in ('Q1', 'Q2', 'Q3', 'Q4'): say(kname, 'holds:', ok[kname])
say('KQ killed:', not all(ok.values()))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'qfc.txt'), 'w').write('\n'.join(out) + '\n')
