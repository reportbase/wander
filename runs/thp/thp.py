"""THP: Thomas's 1/2 by the two routes (plans/thp-plan.md). Predictions P1 to P6 were written before this script.

The single vantage's route is the evidence block: boosts held as projective pairs [[1, p], [conj p, 1]] at rational
half-slopes, Gaussian rationals in fractions only. The block's own text is checked for roots, pi and transcendental calls
(P1, P6). The double vantage's route (rapidities, tanh, angles) and the referee are mpmath at 60 digits, outside it.
"""
import re, random, time
from fractions import Fraction as F

SRC = open(__file__).read()
BLOCK = SRC.split('# >>' + '> evidence')[1].split('# <<' + '< evidence')[0]

# >>> evidence
def cm(x, y):
    """Product of two Gaussian rationals (re, im)."""
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])

def cj(x):
    return (x[0], -x[1])

def ca(x, y):
    return (x[0] + y[0], x[1] + y[1])

def neg(x):
    return (-x[0], -x[1])

ONE = (F(1), F(0))

def boost(p):
    """The boost by half-slope p as the projective matrix [[1, p], [conj p, 1]]: no root to normalize it."""
    return ((ONE, p), (cj(p), ONE))

def mm(M, N):
    return tuple(tuple(ca(cm(M[i][0], N[0][j]), cm(M[i][1], N[1][j])) for j in range(2)) for i in range(2))

def apply(M, z):
    """The Moebius map of M at z, in fractions."""
    num = ca(cm(M[0][0], z), M[0][1]); den = ca(cm(M[1][0], z), M[1][1])
    d2 = den[0] ** 2 + den[1] ** 2
    return cm(num, (den[0] / d2, -den[1] / d2))

def inverse(M):
    """Projective inverse of [[A, B], [conj B, conj A]]: [[conj A, -B], [-conj B, A]]."""
    return ((M[1][1], neg(M[0][1])), (neg(M[1][0]), M[0][0]))

def turn(t):
    """The turn of slope t (half the velocity's turn) as the rational unit pair (1 + it)^2 / (1 + t^2)."""
    w = cm((F(1), t), (F(1), t)); n = 1 + t * t
    return (w[0] / n, w[1] / n)

def slope(x):
    return x[1] / x[0]

def gamma(a):
    return (1 + a * a) / (1 - a * a)

def thomas_step(v, t):
    """The velocity v turned by the turn of slope t; the leftover pair of T_v' after T_-v, read from the product."""
    v2 = cm(v, turn(t))
    M = mm(boost(v2), boost(neg(v)))
    return M[0][0], v2

def frame_cycle(a, t, N, marks):
    """The cycle: the frame Lam = T_v R, each step a pure boost in the frame's own terms, w = Lam^-1(v_next), Lam <- Lam T_w.
    The pair kept is Lam's (1,1) entry A, scaled by a positive rational only; returned at each mark."""
    v = (a, F(0)); Lam = boost(v); out = {}
    for k in range(1, N + 1):
        v = cm(v, turn(t))
        w = apply(inverse(Lam), v)
        Lam = mm(Lam, boost(w))
        s = Lam[0][0][0] if Lam[0][0][0] > 0 else -Lam[0][0][0]
        Lam = tuple(tuple((e[0] / s, e[1] / s) for e in row) for row in Lam)
        if k in marks:
            out[k] = (Lam[0][0], Lam[0][1], v)
    return out

def power(x, n):
    r = ONE
    for _ in range(n):
        r = cm(r, x)
    return r
# <<< evidence

exec(BLOCK)
from math import gcd
import mpmath as mp
import sympy as sp
mp.mp.dps = 60
out = []; verdicts = {}
def say(s=''):
    print(s); out.append(s)
def verdict(code, ok, msg):
    verdicts.setdefault(code, []).append(ok)
    say(f"  {code} {'held' if ok else 'KILLED'}: {msg}")

say('THP: Thomas\'s 1/2 by the two routes (plans/thp-plan.md); 60-digit mpmath referee')
code_only = re.sub(r'"""[\s\S]*?"""', '', BLOCK)
code_only = re.sub(r'#.*', '', code_only)
banned = re.findall(r'\b(sqrt|atanh?|atan2|tanh|pi|math|mpmath|sympy|numpy|tan|cos|sin|exp|log|float|mpf)\b', code_only)
say('\nP6 / P1. The evidence block')
verdict('P1', not banned, f"the block names no root, pi or transcendental call (found: {sorted(set(banned)) or 'none'})")

# P1
say('\nP1. The leftover of two boosts is the pair 1 + q conj(p), against the double vantage\'s rapidities and angles')
rng = random.Random(7)
def rq():
    return F(rng.randint(-50, 50), rng.randint(1, 50))
pairs = []
while len(pairs) < 500:
    p = (rq(), rq()); q = (rq(), rq())
    if p[0] ** 2 + p[1] ** 2 < 1 and q[0] ** 2 + q[1] ** 2 < 1 and p != (0, 0) and q != (0, 0):
        pairs.append((p, q))
exact = 0; worst = mp.mpf(0); calls = {'atanh': 0, 'tanh': 0, 'atan2': 0, 'sqrt': 0}
for p, q in pairs:
    M = mm(boost(q), boost(p))
    alpha = ca(ONE, cm(q, cj(p)))
    exact += M[0][0] == alpha and M[1][1] == cj(alpha)
    # the double vantage's route: speeds to rapidities, the angle between, TWG's formula
    P = mp.mpc(mp.mpf(p[0].numerator) / p[0].denominator, mp.mpf(p[1].numerator) / p[1].denominator)
    Q = mp.mpc(mp.mpf(q[0].numerator) / q[0].denominator, mp.mpf(q[1].numerator) / q[1].denominator)
    bp = 2 * abs(P) / (1 + abs(P) ** 2); bq = 2 * abs(Q) / (1 + abs(Q) ** 2); calls['sqrt'] += 2
    z1 = mp.atanh(bp); z2 = mp.atanh(bq); calls['atanh'] += 2
    A = mp.tanh(z1 / 2); B = mp.tanh(z2 / 2); calls['tanh'] += 2
    phi = mp.atan2(mp.im(Q), mp.re(Q)) - mp.atan2(mp.im(P), mp.re(P)); calls['atan2'] += 2
    twg = A * B * mp.sin(phi) / (1 + A * B * mp.cos(phi))
    pr = mp.mpf(alpha[1].numerator) / alpha[1].denominator / (mp.mpf(alpha[0].numerator) / alpha[0].denominator)
    worst = max(worst, abs(pr - twg))
verdict('P1', exact == len(pairs), f"product's diagonal is (1 + q conj p, its conjugate) exactly in {exact}/{len(pairs)}")
verdict('P1', worst < mp.mpf('1e-50'), f"slope of the pair against TWG's formula by the angle route: worst {mp.nstr(worst, 3)}")

# P2
say('\nP2. Thomas\'s step: tan(Omega/2)/t = (1 - gamma)/(1 + gamma t^2), exactly, at any direction of the velocity')
As = [F(k, 10) for k in range(1, 10)]; Ts = [F(1, 2), F(1, 3), F(1, 10), F(1, 100), F(1, 1000)]
dirs = [None, F(1, 2), F(2, 3), F(3)]
n = ok = 0
for a in As:
    for t in Ts:
        for u in dirs:
            v = (a, F(0)) if u is None else cm((a, F(0)), turn(u))
            alpha, _ = thomas_step(v, t)
            g = gamma(a)
            n += 1; ok += slope(alpha) / t == (1 - g) / (1 + g * t * t)
verdict('P2', ok == n, f"{ok}/{n} exact (9 speeds x 5 steps x 4 directions)")
a, t = F(1, 2), F(1, 100)
al, _ = thomas_step((a, F(0)), t)
say(f"  e.g. a = 1/2, t = 1/100: leftover pair {al[0]} + {al[1]} i, slope/t = {slope(al) / t} = (1 - 5/3)/(1 + (5/3)/10^4)")

# P3
say('\nP3. The 1/2')
ok = 0
for a in As:
    g = gamma(a); b = 2 * a / (1 + a * a)
    ok += (g - 1) / b ** 2 == g * g / (g + 1) == (1 + a * a) ** 2 / (2 * (1 - a * a))
verdict('P3', ok == len(As), f"(gamma - 1)/beta^2 = gamma^2/(gamma + 1) = (1 + a^2)^2/(2(1 - a^2)) exactly at {ok}/{len(As)} speeds")
x = sp.symbols('a')
e = (1 + x ** 2) ** 2 / (2 * (1 - x ** 2))
lim = sp.limit(e, x, 0); ser = sp.series(e, x, 0, 4).removeO()
verdict('P3', lim == sp.Rational(1, 2) and sp.expand(ser - sp.Rational(1, 2) - sp.Rational(3, 2) * x ** 2) == 0,
        f"limit at a -> 0: {lim}; series {ser}")

# P4
say('\nP4. The angle route reaches 1 - gamma only as t -> 0: ((Omega/delta)/(1 - gamma) - 1)/t^2 against -gamma(1 + gamma)/3')
tt = mp.mpf('1e-4'); worst = mp.mpf(0)
for a in As:
    A = mp.mpf(a.numerator) / a.denominator; g = (1 + A * A) / (1 - A * A)
    al = 1 - A * A * (1 + 1j * tt) ** 2 / (1 + tt * tt)
    Om = 2 * mp.atan(mp.im(al) / mp.re(al)); de = 2 * mp.atan(tt)
    dep = ((Om / de) / (1 - g) - 1) / tt ** 2; pred = -g * (1 + g) / 3
    worst = max(worst, abs(dep - pred))
    say(f"  a = {a}: {mp.nstr(dep, 12)} against {mp.nstr(pred, 12)}")
verdict('P4', worst < mp.mpf('1e-6'), f"worst gap {mp.nstr(worst, 3)} (band 1e-6)")

# P5
say('\nP5. The cycle at a = 1/2, t = 1/100: each step a pure boost in the frame\'s own terms, the leftover kept')
a, t = F(1, 2), F(1, 100); marks = (250, 500, 1000)
t0 = time.time(); cyc = frame_cycle(a, t, 1000, set(marks)); tc = time.time() - t0
al, _ = thomas_step((a, F(0)), t)
A_ = mp.mpf(1) / 4; T_ = mp.mpf(1) / 100
alm = 1 - A_ * (1 + 1j * T_) ** 2 / (1 + T_ * T_)
Om1 = 2 * mp.atan2(mp.im(alm), mp.re(alm))
def tom(x):
    return mp.mpc(mp.mpf(x[0].numerator) / x[0].denominator, mp.mpf(x[1].numerator) / x[1].denominator)
def bits(x):
    den = x[0].denominator * x[1].denominator // gcd(x[0].denominator, x[1].denominator)
    re_, im_ = x[0] * den, x[1] * den
    g = gcd(gcd(int(re_), int(im_)), den)
    return max(int(re_ // g).bit_length(), int(im_ // g).bit_length(), (den // g).bit_length())
b = {}
for N in marks:
    Apair, Bent, v = cyc[N]
    eqpow = slope(Apair) == slope(power(al, N)) and (Apair[0] > 0) == (power(al, N)[0] > 0)
    z = tom(Apair); z = z / abs(z)
    ref = mp.mpc(mp.cos(N * Om1 / 2), mp.sin(N * Om1 / 2))
    gap = abs(z - ref); b[N] = bits(Apair)
    say(f"  N = {N}: frame pair = alpha^N exactly: {eqpow}; against (cos, sin)(N Omega_1/2): {mp.nstr(gap, 3)}; "
        f"pair {b[N]} bits; velocity still at |v| = 1/2: {v[0] ** 2 + v[1] ** 2 == F(1, 4)}")
    verdict('P5a', eqpow and gap < mp.mpf('1e-50'), f"N = {N}")
say(f"  the fraction cycle took {tc:.1f} s; Omega_1 = {mp.nstr(Om1, 15)}, N Omega_1 at 1000 = {mp.nstr(1000 * Om1, 15)}")
r = (b[1000] / 1000) / (b[500] / 500)
verdict('P5bits', abs(r - 1) < 0.05, f"bits/N: {b[250] / 250:.3f} at 250, {b[500] / 500:.3f} at 500, {b[1000] / 1000:.3f} at 1000; ratio 1000:500 {r:.4f}")

import math
ref = 1000 * Om1
# (b) float pairs, no call: alpha^N multiplied, rescaled by the larger part
x = (float(al[0]), float(al[1])); y = (1.0, 0.0)
for _ in range(1000):
    y = (y[0] * x[0] - y[1] * x[1], y[0] * x[1] + y[1] * x[0]); s = max(abs(y[0]), abs(y[1])); y = (y[0] / s, y[1] / s)
# its angle, for the comparison only, unwrapped against the reference
angb = 2 * mp.atan2(y[1], y[0]); angb += 4 * mp.pi * mp.nint((ref - angb) / (4 * mp.pi))
errb = abs(angb - ref)
# (c) float angles: the velocity turned by angle, each step's leftover by one atan2, summed
calls_c = {'atan': 1, 'cos': 0, 'sin': 0, 'atan2': 0}
de = 2 * math.atan(0.01); psi = 0.0; tot = 0.0
for _ in range(1000):
    v0 = (0.5 * math.cos(psi), 0.5 * math.sin(psi)); psi += de
    v1 = (0.5 * math.cos(psi), 0.5 * math.sin(psi)); calls_c['cos'] += 2; calls_c['sin'] += 2
    re_ = 1 - (v1[0] * v0[0] + v1[1] * v0[1]); im_ = -(v1[1] * v0[0] - v1[0] * v0[1])
    tot += 2 * math.atan2(im_, re_); calls_c['atan2'] += 1
errc = abs(mp.mpf(tot) - ref)
verdict('P5b', mp.mpf('1e-16') < errb < mp.mpf('1e-11'), f"float pairs, no call: error in Omega_N {mp.nstr(errb, 3)} rad")
verdict('P5c', mp.mpf('1e-16') < errc < mp.mpf('1e-11'), f"float angles: error in Omega_N {mp.nstr(errc, 3)} rad")

say('\nP6. The calls (counted, not banded)')
say(f"  single vantage (P1, P2, P5a, P5b): no root, no transcendental call (the block's text, P1)")
say(f"  double vantage, P1 over 500 compositions: {calls}")
say(f"  double vantage, P5c over 1000 steps: {calls_c}")

say('\nVerdicts: ' + '; '.join(f"{k} {'held' if all(v) else 'KILLED'}" for k, v in verdicts.items()))
open(__file__.replace('thp.py', 'run1.txt'), 'w').write('\n'.join(out) + '\n')
