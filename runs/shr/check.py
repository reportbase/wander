"""SHR: plans/shr-plan.md, S1-S6. The shares of the quarter turn at the slopes that cut it into q equal pieces, found with
no pi: t1 the root in (0, 1) nearest 0 of Re (1 + i t)^q, t_k the k-fold turn of 0 by t1 (tangent addition). All algebra is
exact, in the field Q[x]/(m(x)), m the minimal polynomial of t1 (rational coefficients, no pi). pi enters only in S2's check.
python3 -I runs/shr/check.py"""
from fractions import Fraction as Fr
import sympy as sp, mpmath as mp
mp.mp.dps = 60
x, Om, H = sp.symbols('x Omega H')
out = []
def say(*a):
    s = ' '.join(str(v) for v in a); out.append(s); print(s)
def has_pi(e):
    e = sp.sympify(e); return e.has(sp.pi) or any(e.has(f) for f in (sp.atan, sp.tan, sp.sin, sp.cos, sp.exp, sp.log, sp.asin, sp.acos))

class Field:   # Q[x]/(m): an element is a list of Fractions, low power first
    def __init__(s, m): s.m = sp.Poly(m, x, domain='QQ'); s.d = s.m.degree()
    def el(s, p): p = sp.Poly(p, x, domain='QQ').rem(s.m); return p
    def mul(s, a, b): return (a * b).rem(s.m)
    def inv(s, a):
        u, v, g = sp.gcdex(a.as_expr(), s.m.as_expr(), x); assert sp.simplify(g - 1) == 0; return s.el(u)
    def div(s, a, b): return s.mul(a, s.inv(b))

def reP(q):   # Re (1 + i t)^q, integer coefficients
    return sp.expand(sum(sp.binomial(q, j) * (-1) ** (j // 2) * x ** j for j in range(0, q + 1, 2)))

ok1 = ok2 = ok3 = ok4 = True; worst2 = 0; scan = []
for q in [2, 4, 8, 16, 32, 64, 3, 5, 6, 7, 12]:
    P = reP(q); scan.append(has_pi(P))
    rts = [r for r in sp.Poly(P, x).real_roots() if 0 < r.evalf(30) <= 1]
    t1 = min(rts, key=lambda r: r.evalf(30))
    t1n = mp.mpf(str(sp.N(t1, 70)))
    m = next(f for f, _ in sp.factor_list(P)[1] if abs(sp.N(f.subs(x, t1), 60)) < 1e-40); scan.append(has_pi(m))
    K = Field(m); one = K.el(1); T = K.el(x)
    turn = lambda a, s: K.div(s + a, one - K.mul(a, s))
    ts = [K.el(0)]
    for k in range(1, q):
        ts.append(turn(T, ts[-1]))
    vertical = (one - K.mul(T, ts[-1])).is_zero          # the q-th turn reaches the vertical: its denominator vanishes
    # S1: the turn carrying t_k to t_(k+1) carries t_(k+1) to t_(k+2) (and t_(q-2), t_(q-1) to the vertical)
    s1 = vertical
    for k in range(q - 2):
        a, b, c = ts[k], ts[k + 1], ts[k + 2]
        tau = K.div(b - a, one + K.mul(a, b))
        s1 = s1 and (turn(tau, b) - c).is_zero
    ok1 = ok1 and s1
    # S2: against tan(k pi / 2q), pi only here
    for k in range(1, q):
        val = mp.mpf(0)
        for j, c in enumerate(reversed(ts[k].all_coeffs())): val += mp.mpf(c.p) / mp.mpf(c.q) * t1n ** j
        worst2 = max(worst2, abs(val - mp.tan(k * mp.pi / (2 * q))))
    # S4: t_(q-k) = 1/t_k
    s4 = all((K.mul(ts[q - k], ts[k]) - one).is_zero for k in range(1, q)); ok4 = ok4 and s4
    say(f'q {q:2d}: Re(1+it)^q of degree {sp.degree(P, x)}, t1 of degree {K.d} (minimal polynomial), {q - 1} cuts; '
        f'equal heat by the rational test and the q-th turn vertical: {s1}; t_(q-k) t_k = 1: {s4}')
ok2 = worst2 < mp.mpf('1e-45')
# S3: Omega cancels from every share
s3 = all(sp.simplify(k * (H / Om) / (q * (H / Om))) == sp.Rational(k, q) for q in [2, 3, 5, 64] for k in range(1, q))
say('S1 equal heat in every cut set, exactly:', 'holds' if ok1 else 'KILLED')
say(f'S2 every cut equals tan(k pi/2q): worst {mp.nstr(worst2, 3)}:', 'holds' if ok2 else 'KILLED')
say('S3 the free Omega cancels from every share:', 'holds' if s3 else 'KILLED')
say('S4 inversion, t_(q-k) = 1/t_k in every cut set:', 'holds' if ok4 else 'KILLED')
say('pi or a transcendental in any polynomial used:', any(scan))
# S5: rational slopes m/n, 0 < m, n <= 60: w = (n + i m)/(n - i m) a root of unity of order <= 24 only at b = 1
def gmul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
bad, seen = [], set()
for n in range(1, 61):
    for mm in range(1, 61):
        b = Fr(mm, n)
        if b in seen: continue
        seen.add(b)
        d = n * n + mm * mm; w = (Fr(n * n - mm * mm, d), Fr(2 * mm * n, d))   # (n + i m)^2 / (n^2 + m^2)
        p = (Fr(1), Fr(0))
        for j in range(1, 25):
            p = gmul(p, w)
            if p == (1, 0):
                if b != 1: bad.append((b, j))
                break
say(f'S5 rational slopes checked: {len(seen)}; a root of unity (a rational share) at b other than 1: {bad if bad else "none"}:', 'holds' if not bad else 'KILLED')
say('S6 every cut slope algebraic and nonzero (its minimal polynomial found above), so its total arctan t_k = k pi/2q is transcendental while its share k/q is rational (Hermite-Lindemann); recorded from the theorem')
open(__file__.replace('check.py', 'check.txt'), 'w').write('\n'.join(out) + '\n')
