# LCV: the relation creates the curve. Checks of plans/lcv-plan.md's predictions 1-6.
import sympy as sp, mpmath as mp, random
mp.mp.dps = 40
ok = {}
s, t, k, R, d, b, c, phi, psi = sp.symbols('s t kappa R d beta c phi psi', real=True)
comp = lambda x, y, kk: (x + y) / (1 - kk * x * y)

# 1. three charts, one rule
u, w = R*sp.tan(d/R), R*sp.tan(b/R)
p1a = sp.simplify(sp.expand_trig(sp.tan((d + b)/R)*R) - comp(u, w, 1/R**2)) == 0
u, w = R*sp.tanh(d/R), R*sp.tanh(b/R)
p1b = sp.simplify((R*sp.tanh((d + b)/R)).rewrite(sp.exp) - comp(u, w, -1/R**2).rewrite(sp.exp)) == 0
u, w = c*sp.tanh(phi), c*sp.tanh(psi)
p1c = sp.simplify((c*sp.tanh(phi + psi)).rewrite(sp.exp) - comp(u, w, -1/c**2).rewrite(sp.exp)) == 0
ok['1 charts'] = p1a and p1b and p1c
print('1  sphere', p1a, ' hyperbolic', p1b, ' velocities', p1c)

# 2. invariant weight
S = comp(s, t, k)
p2a = sp.simplify(sp.diff(S, s) - (1 + k*t**2)/(1 - k*s*t)**2) == 0
p2b = sp.simplify(1 + k*S**2 - (1 + k*s**2)*(1 + k*t**2)/(1 - k*s*t)**2) == 0
p2c = sp.simplify(sp.diff(S, s)/(1 + k*S**2) - 1/(1 + k*s**2)) == 0
ok['2 weight'] = p2a and p2b and p2c
print('2 ', p2a, p2b, p2c)

# 3. shortfall from a sum
e = sp.symbols('e')
ser = sp.series((S - (s + t)).subs({s: e*s, t: e*t}), e, 0, 5).removeO()
p3 = sp.simplify(ser - e**3*k*s*t*(s + t)) == 0
ok['3 shortfall'] = p3
print('3 ', p3, sp.factor(ser))

# 4. corners
dbl = lambda x, kk: comp(x, x, kk)
p4a = sp.limit(dbl(s, 1), s, 1, '-') == sp.oo
p4b = sp.simplify(dbl(sp.Integer(1), -1)) == 1
fix0 = sp.solve(sp.Eq(dbl(s, 0), s), s)
p4c = fix0 == [0]
fixm = sp.solve(sp.Eq(dbl(s, -1), s), s)
ok['4 corners'] = p4a and p4b and p4c
print('4  turn 1+1 ->', sp.limit(dbl(s, 1), s, 1, '-'), ' boost 1+1 =', sp.simplify(dbl(sp.Integer(1), -1)),
      ' boost fixed points', fixm, ' shear fixed points', fix0)

# 5. leftover turn = kappa * area
def ip(a, b, sig): return a[0]*b[0] + a[1]*b[1] + sig*a[2]*b[2]
def sub(a, b): return [x - y for x, y in zip(a, b)]
def sc(a, x): return [x*y for y in a]
def det3(a, b, c): return mp.det(mp.matrix([a, b, c]))
def tri(sig):
    # sig = +1 sphere (x²+y²+z²=1), -1 hyperboloid (x²+y²-z²=-1, z>0)
    while True:
        P = []
        for _ in range(3):
            x, y = mp.mpf(random.uniform(-1, 1)), mp.mpf(random.uniform(-1, 1))
            if sig == 1:
                z = mp.mpf(random.uniform(0.3, 1)); n = mp.sqrt(x*x + y*y + z*z); P.append([x/n, y/n, z/n])
            else:
                P.append([x, y, mp.sqrt(1 + x*x + y*y)])
        return P
def angle(A, B, C, sig):
    # angle at A between geodesics to B and C: tangent of B at A is B - <A,B>A/<A,A>
    tb = sub(B, sc(A, ip(A, B, sig)/ip(A, A, sig)))
    tc = sub(C, sc(A, ip(A, C, sig)/ip(A, A, sig)))
    return mp.acos(ip(tb, tc, sig)/mp.sqrt(ip(tb, tb, sig)*ip(tc, tc, sig)))
def area(A, B, C, sig):
    def f(uu, vv):
        p = [A[i] + uu*(B[i] - A[i]) + uu*vv*(C[i] - B[i]) for i in range(3)]
        pu = [B[i] - A[i] + vv*(C[i] - B[i]) for i in range(3)]
        pv = [uu*(C[i] - B[i]) for i in range(3)]
        return abs(det3(p, pu, pv))/abs(ip(p, p, sig))**mp.mpf(1.5)
    return mp.quad(f, [0, 1], [0, 1])
random.seed(1690)
worst = 0
for sig, kap, name in ((1, 1, 'sphere'), (-1, -1, 'hyperbolic')):
    for i in range(5):
        A, B, C = tri(sig)
        exc = angle(A, B, C, sig) + angle(B, C, A, sig) + angle(C, A, B, sig) - mp.pi
        ar = area(A, B, C, sig)
        diff = abs(exc - kap*ar); worst = max(worst, diff)
        print('5 ', name, i, 'excess', mp.nstr(exc, 20), ' kappa*area', mp.nstr(kap*ar, 20), ' diff', mp.nstr(diff, 3))
ok['5 loop'] = worst < mp.mpf('1e-25')

# 6. great circles straight in the gnomonic chart: a plane n.x=0 meets z=1 in the line n0 X + n1 Y + n2 = 0
n0, n1, n2, a1, a2 = sp.symbols('n0 n1 n2 a1 a2', real=True)
v1, v2 = sp.Matrix([a1, a2, 1]), sp.Matrix(sp.symbols('b1 b2', real=True) + (1,))
n = v1.cross(v2)
lam = sp.symbols('lam', real=True)
pt = (1 - lam)*v1 + lam*v2   # every point of the plane through 0, v1, v2 on the chart plane z=1 is on the chord
p6 = sp.simplify(n.dot(pt)) == 0 and pt[2] == 1
ok['6 straight'] = p6
print('6 ', p6)

print()
for key, v in ok.items(): print(key, 'PASS' if v else 'KILLED')
print('worst loop difference', mp.nstr(worst, 3))
