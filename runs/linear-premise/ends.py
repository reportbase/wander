"""The third condition of R1740: do the first two give it?  A place is a direction (x, y, z); its shares are named
a : b : c = x^m : y^m : z^m, m = 1/k.  The places, the turns and the weight on them are the same for every m."""
import sympy as sp, random
random.seed(2)
Q = sp.Rational
def det(P): return sp.Matrix(P).det()
def on_read(home, across, p, q): return [p*h + q*w for h, w in zip(home, across)]   # places of one straight read
def shares(P, m): return [sp.nsimplify(x)**m for x in P]
def rnd(): return [sp.Integer(random.randint(1, 12)) for _ in range(3)]
homes = {'a': [1, 0, 0], 'b': [0, 1, 0], 'c': [0, 0, 1], 'nexus of three': [1, 1, 1], 'nexus of a, b': [1, 1, 0], '(2, 1, 5)': [2, 1, 5]}
print("Is a read from this home straight in the shares?  (30 reads a home; largest |det| of three places, shares totalling 1)")
for m in (Q(1, 2), Q(1), Q(2), Q(3)):
    row = []
    for n, h in homes.items():
        worst = 0
        for _ in range(30):
            w = rnd(); P = []
            for p, q in ((1, 1), (1, 3), (4, 1)):
                s = shares(on_read(h, w, p, q), m); t = sum(s); P.append([x/t for x in s])
            if m.q == 1: d = abs(det(P))
            else: d = abs(sp.Matrix(P).evalf(40).det()); d = 0 if d < 1e-30 else d
            worst = max(worst, d)
        row.append(f"{n}: {'yes' if worst == 0 else 'no, %.1e' % float(worst)}")
    print(f"  m = {m} (k = {1/m}) ", "; ".join(row))
# how a read through a home off the three members bends in the shares, for every m
p, q, r, B = sp.symbols('p q r B', positive=True)      # along p a^k + q b^k = r c^k, with c = 1; b'' by differentiating
n = sp.symbols('n', positive=True); a = sp.symbols('a', positive=True); f = sp.Function('f')(a)
E = p*a**n + q*f**n - r
d1 = sp.solve(sp.diff(E, a), sp.diff(f, a))[0]; d2 = sp.simplify(sp.diff(d1, a).subs(sp.diff(f, a), d1))
print("bend of a read p·a^k + q·b^k = r·c^k in the shares, b'' =", sp.factor(d2.subs(f, B).subs(n, sp.Symbol('k'))))
# pooling: add two places' shares; does the sum lie on the read through them?
def pooled(m):
    w = 0
    for _ in range(40):
        P, R = rnd(), rnd(); s = [x**m + z**m for x, z in zip(P, R)]; back = [sp.root(x, m) for x in s]
        N = lambda v: [x/sp.sqrt(sum(t*t for t in v)) for x in v]
        w = max(w, abs(sp.Matrix([N(P), N(R), N(back)]).evalf(30).det()))
    return w
for mm in (1, 2, 3): v = pooled(mm); print(f"  k = 1/{mm}: shares of two places added land off the read through them by up to", 0 if v < 1e-25 else '%.3f' % float(v))
# the K = 8 edges: same places, other names
print("K = 8 edges, slope of the place, and its share at k = 1/2:", [(round(float(sp.tan(j*sp.pi/16)), 4), round(float(sp.tan(j*sp.pi/16)**2), 4)) for j in range(1, 8)])
