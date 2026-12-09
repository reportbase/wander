# RCP: the reimagined Cauchy proved with no pi, no angle and no total; the constant fixed only by the total.
import sympy as sp
s, a, C = sp.symbols('s a C', real=True)
ok = True
def step(name, expr_list, good):
    global ok
    has_pi = any(sp.sympify(e).has(sp.pi) for e in expr_list)
    ok &= bool(good) and not has_pi
    print(f"{'ok ' if good and not has_pi else 'BAD'} {name}{'  [pi present]' if has_pi else ''}")
# ---- the line
g = (s + a) / (1 - a * s); f = lambda x: 1 / (1 + x**2)
lhs = sp.simplify(f(g) * sp.diff(g, s))
step('line, existence: f(g_a(s)) g_a\'(s) = f(s) for every a', [g, lhs], sp.simplify(lhs - f(s)) == 0)
gen = sp.diff(g, a).subs(a, 0)                          # the small turn's generator, 1 + s^2
F = sp.Function('F')
sol = sp.dsolve(sp.Eq(sp.diff(gen * F(s), s), 0), F(s))  # invariance of a density under the flow: d/ds[gen * F] = 0
step(f'line, uniqueness: generator {gen}; invariant density {sol.rhs}', [gen, sol.rhs],
     sp.simplify(sol.rhs * (1 + s**2)).free_symbols - {s} != set() and sp.simplify(sp.diff(sol.rhs * (1 + s**2), s)) == 0)
Cs = sp.solve(sp.Eq(sp.integrate(C / (1 + s**2), (s, -sp.oo, sp.oo)), 1), C)
print(f"    the constant, only from the total: C = {Cs[0]}  (pi enters here: {sp.sympify(Cs[0]).has(sp.pi)})")
ok &= sp.sympify(Cs[0]).has(sp.pi)
# ---- the plane: turns of space written with Cayley's rational parametrization R = (I - K)^-1 (I + K), no angle.
# The three one-parameter turns (K with one parameter each) generate every turn; existence is checked on each.
p, s1, s2, rho = sp.symbols('p s1 s2 rho', real=True)
I3 = sp.eye(3)
def cayley(axis):
    K = sp.zeros(3); i, j = [(1, 2), (2, 0), (0, 1)][axis]; K[i, j], K[j, i] = -p, p
    return sp.simplify((I3 - K).inv() * (I3 + K))
f2 = lambda x, y: (1 + x**2 + y**2)**sp.Rational(-3, 2)
gens = []
for axis in range(3):
    R = cayley(axis)
    assert sp.simplify(R.T * R - I3) == sp.zeros(3) and sp.simplify(R.det() - 1) == 0
    v = R * sp.Matrix([s1, s2, 1]); t1, t2 = sp.simplify(v[0] / v[2]), sp.simplify(v[1] / v[2])
    J = sp.simplify(sp.Matrix([[sp.diff(t1, s1), sp.diff(t1, s2)], [sp.diff(t2, s1), sp.diff(t2, s2)]]).det())
    d = sp.simplify((f2(t1, t2) * J)**2 - f2(s1, s2)**2)     # squares: rational functions, both sides positive near p = 0
    step(f'plane, existence under the Cayley turn about axis {axis}', [R, J, d], d == 0)
    gens.append((sp.simplify(sp.diff(t1, p).subs(p, 0)), sp.simplify(sp.diff(t2, p).subs(p, 0))))
print('    generators (small turns):', gens)
# uniqueness: div(f X) = 0 for every generator. The turn about the screen's normal (axis 2) forces f to depend on rho = s1^2 + s2^2.
G = sp.Function('G')
Xn = gens[2]; ff = sp.Function('ff')(s1, s2)
dn = sp.expand(sp.diff(ff * Xn[0], s1) + sp.diff(ff * Xn[1], s2))
print('    the turn about the normal gives', dn, '= 0: f unmoved along circles about the look, so f = G(s1^2 + s2^2)')
Xt = gens[0]   # a tilt
Gr = G(s1**2 + s2**2)
dt = sp.simplify(sp.diff(Gr * Xt[0], s1) + sp.diff(Gr * Xt[1], s2))
print('    a tilt gives', sp.factor(dt), '= 0')
y = sp.Function('y')
ode = sp.Eq(2 * (1 + rho) * y(rho).diff(rho) + 3 * y(rho), 0)
check = sp.simplify(dt + 2 * s2 * (2 * (1 + s1**2 + s2**2) * sp.Subs(sp.Derivative(G(rho), rho), rho, s1**2 + s2**2).doit() + 3 * Gr))
sol2 = sp.dsolve(ode, y(rho))
step(f'plane, uniqueness: the tilt\'s condition is -2 s2 [2(1 + rho) G\' + 3G] = 0 (checked: difference {check}); G = {sol2.rhs}', [ode.lhs, sol2.rhs],
     sp.simplify(sol2.rhs * (1 + rho)**sp.Rational(3, 2)).free_symbols - {rho} != set() and sp.simplify(sp.diff(sol2.rhs * (1 + rho)**sp.Rational(3, 2), rho)) == 0)
divs = [sp.simplify(sp.diff(f2(s1, s2) * X[0], s1) + sp.diff(f2(s1, s2) * X[1], s2)) for X in gens]
step('plane, f2 satisfies div(f X) = 0 for all three small turns', divs, all(dd == 0 for dd in divs))
rr, th = sp.symbols('rr th', positive=True)
tot = sp.integrate(sp.integrate(C * (1 + rr**2)**sp.Rational(-3, 2) * rr, (rr, 0, sp.oo)), (th, 0, 2 * sp.pi))
Cp = sp.solve(sp.Eq(tot, 1), C)
print(f"    the constant, only from the total over the plane: C = {Cp[0]}  (pi enters here: {sp.sympify(Cp[0]).has(sp.pi)})")
ok &= sp.sympify(Cp[0]).has(sp.pi)
print('ALL OK' if ok else 'SOME BAD')
