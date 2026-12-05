"""BLS run 2 (run 1's denominators fixed): Brewster, the thin lens and the Smith chart, read as the exchange.

Exact fractions throughout (plans/bls-plan.md). Run from the repository's root: python3 runs/bls/bls.py
"""
from fractions import Fraction as F
from math import isqrt
import random
import sympy as sp
import mpmath as mp

random.seed(1487)
mp.mp.dps = 50
N = 500
out = []


def say(s=''):
    print(s)
    out.append(s)


def rq(lo=1, hi=30, pos=True):
    p = random.randint(lo, hi)
    q = random.randint(1, hi)
    x = F(p, q)
    return x if pos else (x if random.random() < .5 else -x)


class C:
    """A Gaussian rational a + bi."""
    def __init__(s, a, b=0):
        s.a, s.b = F(a), F(b)
    def __add__(s, o): o = cc(o); return C(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __sub__(s, o): o = cc(o); return C(s.a - o.a, s.b - o.b)
    def __rsub__(s, o): return cc(o) - s
    def __mul__(s, o): o = cc(o); return C(s.a*o.a - s.b*o.b, s.a*o.b + s.b*o.a)
    __rmul__ = __mul__
    def conj(s): return C(s.a, -s.b)
    def n2(s): return s.a*s.a + s.b*s.b
    def __truediv__(s, o):
        o = cc(o); d = o.n2(); r = s*o.conj(); return C(r.a/d, r.b/d)
    def __rtruediv__(s, o): return cc(o)/s
    def __neg__(s): return C(-s.a, -s.b)
    def __eq__(s, o): o = cc(o); return s.a == o.a and s.b == o.b
    def __repr__(s): return f'{s.a}+{s.b}i'


def cc(x): return x if isinstance(x, C) else C(x)


I = C(0, 1)


def w(s): return (1 + I*s)/(1 - I*s)


def issq(x):
    x = F(x)
    if x < 0: return False
    return isqrt(x.numerator)**2 == x.numerator and isqrt(x.denominator)**2 == x.denominator


verdict = {}

# ---------------- the thin lens ----------------
say('== The thin lens ==')
ok1 = ok2 = 0; n1 = 0
for _ in range(N):
    f = rq(); u = rq()
    if u == f: continue
    n1 += 1
    v = 1/(1/f - 1/u)
    s, sp_ = (u - f)/f, (v - f)/f
    m = -v/u
    good = (u - f)*(v - f) == f*f and sp_ == 1/s and m == -1/s and m == -sp_
    ok1 += good
    k = rq()
    u2, f2 = k*u, k*f
    v2 = 1/(1/f2 - 1/u2)
    ok2 += ((u2 - f2)/f2 == s and (v2 - f2)/f2 == sp_ and -v2/u2 == m and v2 == k*v)
say(f'L1 Newton x·x′ = f², s′ = 1/s, m = −1/s = −s′: {ok1}/{n1} (u = f set aside)')
say(f'L2 scaled by k: s, s′, m unchanged, v moved by k: {ok2}/{n1}')
verdict['L1'] = ok1 == n1; verdict['L2'] = ok2 == n1
# L3: separation f(2 + s + 1/s), least at s = 1, symmetric
ss = sp.symbols('s', positive=True)
sep = 2 + ss + 1/ss
crit = sp.solve(sp.diff(sep, ss), ss)
okc = 0
for _ in range(N):
    f = rq(); s = rq()
    u = f*(1 + s); v = f*(1 + 1/s)
    okc += (u + v == f*(2 + s + 1/s)) and (f*(2 + s + 1/s) == f*(2 + (1/s) + 1/(1/s))) and (f*(2 + s + 1/s) >= 4*f)
f0 = F(7, 3)
corner = (1/(1/f0 - 1/(2*f0)) == 2*f0) and (-(2*f0)/(2*f0) == -1)
say(f'L3 critical points of 2 + s + 1/s: {crit}; separation identity and ≥ 4f and s↔1/s: {okc}/{N}; u = 2f gives v = 2f, m = −1: {corner}')
verdict['L3'] = crit == [1] and okc == N and corner


def mat(a, b, c, d): return [[F(a), F(b)], [F(c), F(d)]]
def mm(A, B): return [[A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]],
                      [A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]]]


okk = 0; kinds = {'elliptic': 0, 'parabolic': 0, 'hyperbolic': 0}
for i in range(N):
    f = rq()
    d = f*F(random.randint(1, 160), 32) if i % 50 else 4*f
    L = mat(1, 0, -1/f, 1); G = mat(1, d, 0, 1)
    M = mm(L, G)
    tr = M[0][0] + M[1][1]
    det = M[0][0]*M[1][1] - M[0][1]*M[1][0]
    kind = 'elliptic' if abs(tr) < 2 else ('parabolic' if abs(tr) == 2 else 'hyperbolic')
    expect = 'elliptic' if d < 4*f else ('parabolic' if d == 4*f else 'hyperbolic')
    trL = L[0][0] + L[1][1]; trG = G[0][0] + G[1][1]
    okk += (tr == 2 - d/f and det == 1 and kind == expect and trL == 2 and trG == 2)
    kinds[kind] += 1
say(f'L4 lens, gap each trace 2; cell trace 2 − d/f, det 1, kind by d vs 4f: {okk}/{N}  {kinds}')
verdict['L4'] = okk == N
okm = 0
for _ in range(N):
    f = rq(); d = 2*f
    M = mm(mat(1, 0, -1/f, 1), mat(1, d, 0, 1))
    M2 = mm(M, M)
    okm += M2 == mat(-1, 0, 0, -1)
okcos = 0
for _ in range(N):
    f = rq(); d = f*F(random.randint(1, 127), 32)
    M = mm(mat(1, 0, -1/f, 1), mat(1, d, 0, 1))
    okcos += ((M[0][0] + M[1][1])/2 == 1 - d/(2*f))
say(f'L5 d = 2f: cell² = −I exactly: {okm}/{N}; cos of the turn per cell = 1 − d/(2f), rational: {okcos}/{N}')
verdict['L5'] = okm == N and okcos == N

# ---------------- Brewster ----------------
say(); say('== Brewster ==')
a, b = sp.symbols('a b')
t1, t2 = sp.tan(a), sp.tan(b)
rp_angle = sp.tan(a - b)/sp.tan(a + b)
T1, T2 = sp.symbols('T1 T2')
rp_slope = (T1 - T2)*(1 - T1*T2)/((T1 + T2)*(1 + T1*T2))
diff_sym = sp.simplify(sp.expand_trig(rp_angle).subs({sp.tan(a): T1, sp.tan(b): T2}) - rp_slope)
okn = 0
for _ in range(200):
    A = mp.mpf(random.uniform(0.01, 1.5)); B = mp.mpf(random.uniform(0.01, 1.5))
    if abs(A - B) < 1e-6: continue
    lhs = mp.tan(A - B)/mp.tan(A + B)
    x, y = mp.tan(A), mp.tan(B)
    rhs = (x - y)*(1 - x*y)/((x + y)*(1 + x*y))
    okn += abs(lhs - rhs) < mp.mpf(10)**-45
zero = sp.solve(sp.numer(sp.together(rp_slope)), T2)
say(f'B1 r_p slope form minus angle form, simplified: {diff_sym}; numeric agreement at 50 digits: {okn}/200; zeros in T2: {zero}')
verdict['B1'] = diff_sym == 0 and okn == 200 and any(sp.simplify(z - 1/T1) == 0 for z in zero)

# B2: Snell + t1 t2 = 1 -> t1 = n; directions square
okb = 0; nb = 0
for _ in range(N):
    n = rq()
    if n == 1: continue
    nb += 1
    t1v = n; t2v = 1/n
    # Snell in slopes: sin θ = t/√(1+t²); check n²·sin²θ2 = sin²θ1 exactly in squares
    s1sq = t1v**2/(1 + t1v**2); s2sq = t2v**2/(1 + t2v**2)
    snell = (n*n*s2sq == s1sq)
    # incident direction (sin, cos) ∝ (t1, 1); reflected (−t1, 1)·… reflected leaves at the incident angle on the same side:
    # reflected ∝ (t1, −1) taking the normal as y; refracted ∝ (t2, 1) going down → use (t2, −1)·(−1) … check square:
    refl = (t1v, F(1)); refr = (t2v, F(-1))
    square = refl[0]*refr[0] + refl[1]*refr[1] == 0
    okb += snell and square
say(f'B2 t1 = n, t2 = 1/n satisfies Snell exactly and reflected ⟂ refracted: {okb}/{nb} (n = 1 set aside)')
verdict['B2'] = okb == nb
nn = sp.symbols('n', positive=True)
tt1, tt2 = sp.symbols('t1 t2', positive=True)
snell_eq = nn**2*tt2**2/(1 + tt2**2) - tt1**2/(1 + tt1**2)
sol = sp.solve([snell_eq, tt1*tt2 - 1], [tt1, tt2], dict=True)
say(f'   solving Snell with t1·t2 = 1 symbolically: {sol}')
verdict['B2'] = verdict['B2'] and sol == [{tt1: nn, tt2: 1/nn}]

# B3: r_s at Brewster
rs_angle = -sp.sin(a - b)/sp.sin(a + b)
rs_slope = -(T1 - T2)/(T1 + T2)  # sin(a−b)/sin(a+b) = (tan a − tan b)/(tan a + tan b)
d3 = sp.simplify(sp.expand_trig(rs_angle).subs({sp.sin(a): sp.sin(a), }) - 0)
chk_rs = sp.simplify((sp.sin(a - b)/sp.sin(a + b)) - (sp.tan(a) - sp.tan(b))/(sp.tan(a) + sp.tan(b)))
rsB = sp.simplify(rs_slope.subs({T1: nn, T2: 1/nn}))
say(f'B3 sin(a−b)/sin(a+b) − (ta − tb)/(ta + tb): {chk_rs}; r_s at Brewster: {rsB}; R_s: {sp.factor(rsB**2)}')
verdict['B3'] = chk_rs == 0 and sp.simplify(rsB - (1 - nn**2)/(1 + nn**2)) == 0
ok4 = 0
for _ in range(N):
    n = rq()
    R = ((n - 1)/(n + 1))**2; Rr = ((1/n - 1)/(1/n + 1))**2
    T = 1 - R
    th = mp.tanh(mp.log(mp.mpf(n.numerator)/n.denominator)/2)**2
    ok4 += (R == Rr and T == 4*n/(1 + n)**2 and abs(th - mp.mpf(R.numerator)/R.denominator) < mp.mpf(10)**-45
            and n*(1/n) == 1)
say(f'B4 other side: Brewster slope 1/n (n·(1/n) = 1, complementary); R(n) = R(1/n) = tanh²(½ ln n); T = 4n/(1+n)²: {ok4}/{N}')
verdict['B4'] = ok4 == N
rat = 0; tot = 0
for _ in range(N):
    n = rq(); t = rq()
    if n == 1: continue
    D = n*n*(1 + t*t) - t*t
    if D <= 0: continue
    tot += 1
    rat += issq(D)
brew_sq = all(issq(n*n*(1 + n*n) - n*n) for n in [rq() for _ in range(100)])
share = rat/tot
say(f'B5 rational refracted slope from a random rational (n, t1): {rat}/{tot} = {share:.4f}; at Brewster always: {brew_sq}')
verdict['B5'] = share < 0.05 and brew_sq

# ---------------- The Smith chart ----------------
say(); say('== The Smith chart ==')
G = lambda z: (z - 1)/(z + 1)
ok = (G(C(1)) == 0 and G(C(0)) == C(-1))
# open: z = [1 : 0] projectively -> Γ = (1 − 0)/(1 + 0) = 1
open_ok = (C(1) - 0)/(C(1) + 0) == C(1)
okr = 0
for _ in range(N):
    x = rq(pos=False)
    g = G(I*x)
    okr += g.n2() == 1 and g == -1/w(x)
say(f'S1 Γ(1) = 0, Γ(0) = −1, Γ(∞) = +1: {ok and open_ok}; reactance on |Γ| = 1 with Γ(ix) = −1/w(x): {okr}/{N}')
verdict['S1'] = ok and open_ok and okr == N
oks = okg = okc = 0
for _ in range(N):
    x = rq(pos=False); t = rq(pos=False)
    if x*t == 1: continue
    z = I*x
    z2 = (z + I*t)/(1 + I*z*t)
    oks += z2 == I*((x + t)/(1 - x*t))
    r = rq(); zz = C(r, rq(pos=False))
    zz2 = (zz + I*t)/(1 + I*zz*t)
    okg += G(zz2) == G(zz)*(1/w(t))
    t_ = rq(pos=False)
    if t*t_ == 1: continue
    once = (zz + I*t)/(1 + I*zz*t); twice = (once + I*t_)/(1 + I*once*t_)
    comb = (t + t_)/(1 - t*t_)
    okc += twice == (zz + I*comb)/(1 + I*zz*comb)
say(f'S2 reactance x ↦ (x + t)/(1 − xt): {oks}; Γ′ = Γ·w(t)⁻¹ for any load: {okg}; two lines = one of slope t ⊕ t′: {okc} (of ~{N})')
verdict['S2'] = oks >= N - 5 and okg >= N - 5 and okc >= N - 10
okq = 0
for _ in range(N):
    zz = C(rq(), rq(pos=False))
    # t = ∞ as [1 : 0]: multiply num and den of (z + it)/(1 + izt) by 1/t and let 1/t → 0: z' = i/(iz) = 1/z
    zq = I/(I*zz)
    okq += zq == 1/zz and G(zq) == -G(zz) and 1/zq == zz
say(f'S3 quarter-wave z ↦ 1/z, Γ ↦ −Γ, twice back to z: {okq}/{N}; z = 1 fixed: {1/C(1) == C(1)}')
verdict['S3'] = okq == N
ok5 = 0
for _ in range(N):
    Z = C(rq()*10, rq(pos=False)*10); Z0 = rq()*10; k = rq()
    same = G(Z/Z0) == G((k*Z)/(k*Z0))
    moved = k == 1 or not (G((k*Z)/Z0) == G(Z/Z0))
    ok5 += same and moved
say(f'S4 Z, Z0 scaled together leave z, Γ; Z alone moves them: {ok5}/{N}')
verdict['S4'] = ok5 >= N - 5
ok6 = 0
for _ in range(N):
    r = rq(); x = rq(pos=False)
    g = G(C(r)); g2 = G(C(F(1)/r))
    vswr = max(r, 1/r)
    gm = abs(g.a)
    ok6 += (1 - g.n2() == 4*r/(1 + r)**2 and g.n2() == g2.n2() and (1 + gm)/(1 - gm) == vswr
            and 1 - G(C(r, x)).n2() == 4*r/((1 + r)**2 + x*x))
say(f'S5 1 − |Γ|² = 4r/(1+r)², unchanged by r ↦ 1/r, SWR max(r, 1/r), with reactance 4r/((1+r)² + x²): {ok6}/{N}')
verdict['S5'] = ok6 == N

say(); say('== Verdicts ==')
for k_, v_ in verdict.items():
    say(f'{k_}: {"not killed" if v_ else "KILLED"}')
open('runs/bls/run2.txt', 'w').write('\n'.join(out) + '\n')
