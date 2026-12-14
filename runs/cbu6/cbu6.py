"""CBU run 6 (plans/cbu6-plan.md): the number system's shape, and what the read cannot do without a root.
Predictions and kills KC6S, KC6Q, KC6I committed before this script (PR 1136).

Run from the repository's root:  python3 runs/cbu6/cbu6.py   (needs python-flint for Part F)
Part S: fractions.Fraction for S1-S2; mpmath at 50 digits for S3 (the edges tan(j pi / 2K) the writer's referee, named);
SymPy for S4: the rational edges are the linear factors over Q of Im((1 + i x)^(2K)), whose roots are tan(k pi / 2K).
Part Q: SymPy factorization over Q of Im((1 + i s)^k) - y Re((1 + i s)^k) (irreducible in Q[y][s] iff in Q(y)[s],
Gauss). Part I': SymPy. Part F: float64 chains; the share at 170 bits (about 51 digits) in python-flint's arb, the
writer's referee, named.
"""
import os, math, random
from fractions import Fraction as Fr
import numpy as np
import sympy as sp
import mpmath as mp

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
HERE = os.path.dirname(os.path.abspath(__file__))
V = {}
say("CBU run 6"); say("")

def add(x, y):                         # run 5's tangent addition on the half-line
    if x * y == 1: return x * 0
    q = (x + y) / (1 - x * y)
    return -1 / q if x * y > 1 else q

# ================================================================ Part S
say("Part S: the structure")
rng = random.Random(20261215)
def rat(): return Fr(rng.randint(0, 10**6), rng.randint(1, 10**6))
bad = {"zero": 0, "inverse": 0, "commute": 0, "assoc": 0}
for _ in range(10_000):
    a, b, c = rat(), rat(), rat()
    if add(a, 0) != a: bad["zero"] += 1
    if a != 0 and add(a, 1 / a) != 0: bad["inverse"] += 1
    if add(a, b) != add(b, a): bad["commute"] += 1
    if add(add(a, b), c) != add(a, add(b, c)): bad["assoc"] += 1
S1 = all(v == 0 for v in bad.values())
say(f"S1: 10^4 random rational triples, exact: failures {bad}: {S1}")
s2a = add(Fr(1), Fr(1)) == 0
def turn(a):
    if a == 1: return Fr(0)
    q = (a + 1) / (1 - a)
    return -1 / q if a > 1 else q
s2b = all(add(Fr(1), a) == turn(a) for a in [rat() for _ in range(10_000)] + [Fr(0), Fr(1), Fr(3), Fr(1, 3)])
S2 = s2a and s2b
say(f"S2: 1 (+) 1 = 0: {s2a}; 1 (+) a = the corner's turn (a + 1)/(1 - a), wrapped, on 10^4 rationals: {s2b}")
mp.mp.dps = 50
def addm(x, y):
    p = x * y
    if abs(p - 1) < mp.mpf(10)**-45: return mp.mpf(0)
    q = (x + y) / (1 - p)
    return -1 / q if p > 1 else q
def near(x, e):                        # x equals edge e (0 also matches a huge x, the horizon)
    if e == 0: return abs(x) < mp.mpf(10)**-40 or abs(x) > mp.mpf(10)**40
    return abs(x - e) / e < mp.mpf(10)**-40
S3 = True; worst = 0
for K in range(1, 33):
    E = [mp.mpf(0)] + [mp.mpf(1) if 4 * j == 2 * K else mp.tan(j * mp.pi / (2 * K)) for j in range(1, K)]
    for i in range(K):
        for j in range(K):
            if not near(addm(E[i], E[j]), E[(i + j) % K]): S3 = False
        x = mp.mpf(0)
        for _ in range(K): x = addm(x, E[i])
        if not near(x, mp.mpf(0)): S3 = False
say(f"S3: K = 1..32, the K edges closed under (+) (every sum an edge, at 50 digits) and K (x) e = 0 for each: {S3}")
x = sp.symbols("x", real=True)
S4 = True; found = []
for K in range(1, 33):
    P = sp.expand(sp.im(sp.expand((1 + sp.I * x)**(2 * K))))
    _, facs = sp.factor_list(P)
    roots = sorted(sp.Rational(-f.as_poly(x).all_coeffs()[1], f.as_poly(x).all_coeffs()[0]) for f, _m in facs if sp.degree(f, x) == 1)
    nonneg = [r for r in roots if r >= 0]          # the half-line's edges, home to below the horizon
    found.append((K, nonneg))
    S4 &= set(nonneg) <= {0, 1} and (1 in nonneg) == (K % 2 == 0) and 0 in nonneg
say("S4: rational edges tan(j pi / 2K) >= 0 (linear factors of Im((1 + ix)^2K) over Q), K = 1..32: "
    + "; ".join(f"K={K}: {r}" for K, r in found if K <= 8) + " ...; only home and the corner: " + str(S4))
V["S1"] = S1; V["S2"] = S2; V["S3"] = S3; V["S4"] = S4
KC6S = S1 and S2 and S3 and S4
say("")

# ================================================================ Part Q
say("Part Q: what the read cannot do without a root")
s, y = sp.symbols("s y", real=True)
disc = sp.discriminant(sp.Poly((1 - s**2) * y - 2 * s, s))
_, fl = sp.factor_list(sp.factor(disc / 4))
q1 = sp.expand(disc - 4 * (1 + y**2)) == 0 and all(m % 2 == 1 for _f, m in fl) and sp.degree(sp.Mul(*[f for f, _m in fl]), y) == 2
say(f"Q1: discriminant in s of (1 - s^2) y - 2s = {sp.factor(disc)}; 1 + y^2 squarefree over Q, so not a square in Q(y): {q1}")
Q2 = True
for k in (2, 3, 4, 5):
    z = sp.expand((1 + sp.I * s)**k)
    F = sp.expand(sp.im(z) - y * sp.re(z))
    _, facs = sp.factor_list(F)
    irr = len(facs) == 1 and facs[0][1] == 1 and sp.degree(facs[0][0], s) == k
    Q2 &= irr
    say(f"Q2 k = {k}: Im((1 + is)^k) - y Re((1 + is)^k) = {F}: irreducible over Q, degree {sp.degree(F, s)} in s: {irr}")
Q2 &= q1
mp.mp.dps = 50
g = lambda a: mp.tan(mp.pi / 4 * (2 / mp.pi * mp.atan(a)))
say(f"Q3 (illustration only): the halving branch a -> slope of share phi(a)/2 at a = 1e-30: {mp.nstr(g(mp.mpf('1e-30')), 5)}, "
    f"at a = 1e30: {mp.nstr(g(mp.mpf('1e30')), 5)}; home and the horizon are one point of the circle, so the branch jumps by 1 there")
V["Q1"] = q1; V["Q2"] = Q2
KC6Q = q1 and Q2
say("")

# ================================================================ Part I'
say("Part I': the invariance, again")
yy, c = sp.symbols("y c", positive=True)
hc = lambda t: 2 / (sp.pi * (1 + t**2))
s1 = (yy - c) / (1 + yy * c); d1 = (1 + c**2) / (1 + c * yy)**2
s2 = (1 + yy * c) / (c - yy); d2 = (1 + c**2) / (c - yy)**2
i1a = sp.simplify(sp.diff(s1, yy) - d1) == 0 and sp.simplify(hc(s1) * d1 - hc(yy)) == 0
i1b = sp.simplify(sp.diff(s2, yy) - d2) == 0 and sp.simplify(hc(s2) * d2 - hc(yy)) == 0
say(f"I1': ds/dy in factored form checked against the derivative; the push equals the half-Cauchy: branch y >= c {i1a}, the wrap y < c {i1b}")
cau = lambda t: 1 / (sp.pi * (1 + t**2))
I3 = True
for k in (2, 3, 4, 5):
    z = sp.expand((1 + sp.I * s)**k); Tk = sp.im(z) / sp.re(z); dTk = sp.together(sp.diff(Tk, s))
    poly = sp.Poly(sp.expand(sp.im(z) - y * sp.re(z)), s)
    Lf = sp.simplify(sp.RootSum(poly, sp.Lambda(s, cau(s) / dTk)))
    ok = sp.simplify(Lf - cau(y)) == 0; I3 &= ok
    say(f"I3 k = {k}: the whole-line transfer of tan(k arctan s) (k preimages, RootSum) keeps C(0, 1): {ok}")
V["I1'"] = i1a and i1b; V["I3"] = I3
KC6I = i1a and i1b and I3
say("")

# ================================================================ Part F
say("Part F: a chain of tangent additions in float64 (10^4 chains, seed 20261215; the share at 170 bits in arb)")
import flint
flint.ctx.prec = 170
PI = flint.arb.pi(); TWO_PI = 2 / PI
def frac(a):
    m, e = a.mid().man_exp(); return Fr(int(m)) * (Fr(2)**int(e))
NC = 10_000; NMAX = 10_000; CHECK = [10, 30, 100, 300, 1000, 3000, 10000]
r = np.random.default_rng(20261215)
X = np.abs(r.standard_cauchy((NMAX, NC)))
t = np.zeros(NC); acc = [flint.arb(0)] * NC
res = {}
for n in range(1, NMAX + 1):
    xs = X[n - 1]
    with np.errstate(divide="ignore", invalid="ignore"):
        p = t * xs; q = (t + xs) / (1 - p)
        t = np.where(p == 1.0, 0.0, np.where(p > 1.0, -1.0 / q, q))
    acc = [a + flint.arb.atan(flint.arb(float(v))) for a, v in zip(acc, xs)]
    if n in CHECK:
        errs = []; wrong_at = []
        for a, tv in zip(acc, t):
            fe = frac(a * TWO_PI); fe -= math.floor(fe)
            ff = frac(flint.arb.atan(flint.arb(float(tv))) * TWO_PI); ff -= math.floor(ff)
            d = ff - fe
            if d > Fr(1, 2): d -= 1
            if d < Fr(-1, 2): d += 1
            errs.append(abs(float(d)))
            m = 1
            while m <= 64 and math.floor(ff * 2**m) == math.floor(fe * 2**m): m += 1
            wrong_at.append(m)
        errs = np.array(errs); wrong_at = np.array(wrong_at)
        depth = int(wrong_at.min())            # the first m at which 1 chain in 10^4 is wrong
        res[n] = (errs.mean(), depth)
        say(f"  n = {n:5d}: E|delta| = {errs.mean():.3e} = {errs.mean() / (2**-53 * math.sqrt(n)):.3f} x 2^-53 sqrt(n); "
            f"max {errs.max():.2e}; first wrong digit (1 chain in 10^4) at m = {depth}; median first wrong {int(np.median(wrong_at))}")
ns = np.array(CHECK, float); es = np.array([res[n][0] for n in CHECK])
sl = float(np.polyfit(np.log2(ns), np.log2(es), 1)[0])
F1 = abs(sl - 0.5) <= 0.1
F2 = all(0.05 <= res[n][0] / (2**-53 * math.sqrt(n)) <= 1 for n in CHECK)
F3 = all(abs(res[n][1] - (40 - 0.5 * math.log2(n))) <= 2 for n in (100, 1000, 10000))
say(f"F1: slope of log2 E|delta| on log2 n, n = 10..10^4: {sl:.3f} (0.5 +- 0.1): {F1}")
say(f"F2: E|delta| / (2^-53 sqrt n) within 0.05..1 at every n: {F2}")
say("F3: depth at n = 100, 1000, 10000: " + ", ".join(f"{res[n][1]} (predicted {40 - 0.5 * math.log2(n):.1f} +- 2)" for n in (100, 1000, 10000)) + f": {F3}")
V["F1"] = F1; V["F2"] = F2; V["F3"] = F3
say("")
for k, v in V.items(): say(f"{k}: {'held' if v else 'KILLED'}")
say(f"KC6S: {'not killed' if KC6S else 'KILLED'}")
say(f"KC6Q: {'not killed' if KC6Q else 'KILLED'}")
say(f"KC6I: {'not killed' if KC6I else 'KILLED'}")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
