"""QSL: quantum mechanics with arctan replaced by slopes (plans/qsl-plan.md).
Run from the repository root: python3 runs/qsl/qsl.py

The slope path uses Fractions only (Gaussian rationals as pairs, Q(sqrt 2) as pairs). Every trigonometric function and
square root of math and mpmath is wrapped and counted while the slope path runs; the comparisons call the originals,
saved before wrapping, so they are not counted (RG3 run 1's lesson)."""
import math, random
from fractions import Fraction as F
import mpmath as mp

mp.mp.dps = 50
TRIG = ('sin', 'cos', 'tan', 'atan', 'atan2', 'acos', 'asin')
CALLS = {'trig': 0, 'root': 0}
M = {n: getattr(math, n) for n in TRIG + ('sqrt',)}
P = {n: getattr(mp, n) for n in TRIG + ('sqrt',)}
for mod, saved in ((math, M), (mp, P)):
    for n, fn in saved.items():
        def wrap(*a, _fn=fn, _k='root' if n == 'sqrt' else 'trig'):
            CALLS[_k] += 1
            return _fn(*a)
        setattr(mod, n, wrap)

def reset():
    CALLS['trig'] = CALLS['root'] = 0

def counts():
    return (CALLS['trig'], CALLS['root'])

# ---- Gaussian rationals ---------------------------------------------------------------------------------------------
class G:
    __slots__ = ('r', 'i')
    def __init__(s, r, i=0): s.r, s.i = F(r), F(i)
    def __add__(s, o): o = o if isinstance(o, G) else G(o); return G(s.r + o.r, s.i + o.i)
    __radd__ = __add__
    def __sub__(s, o): o = o if isinstance(o, G) else G(o); return G(s.r - o.r, s.i - o.i)
    def __rsub__(s, o): return G(o) - s
    def __neg__(s): return G(-s.r, -s.i)
    def __mul__(s, o): o = o if isinstance(o, G) else G(o); return G(s.r * o.r - s.i * o.i, s.r * o.i + s.i * o.r)
    __rmul__ = __mul__
    def conj(s): return G(s.r, -s.i)
    def n2(s): return s.r * s.r + s.i * s.i
    def __truediv__(s, o):
        o = o if isinstance(o, G) else G(o); d = o.n2(); c = s * o.conj(); return G(c.r / d, c.i / d)
    def __eq__(s, o): o = o if isinstance(o, G) else G(o); return s.r == o.r and s.i == o.i
    def mp(s): return mp.mpc(mp.mpf(s.r.numerator) / s.r.denominator, mp.mpf(s.i.numerator) / s.i.denominator)

I = G(0, 1)
rng = random.Random(1552)

def rq(a=12, b=12):
    return F(rng.randint(-a, a), rng.randint(1, b))

def rg():
    return G(rq(), rq())

def mpf(x): return mp.mpf(x.numerator) / x.denominator

def born0(a, b):
    """weight of |0> for the state (a, b): exact."""
    return a.n2() / (a.n2() + b.n2())

def overlap(s, d):
    """P of finding state s = (a, b) along the direction whose state is d = (c, e): |<d|s>|^2 / (|s|^2 |d|^2)."""
    (a, b), (c, e) = s, d
    ip = c.conj() * a + e.conj() * b
    return ip.n2() / ((a.n2() + b.n2()) * (c.n2() + e.n2()))

OUT = []
def say(*a):
    line = ' '.join(str(x) for x in a); OUT.append(line); print(line)

kills = []
def check(name, ok, detail=''):
    say(f'{name}: {"not killed" if ok else "KILLED"} {detail}')
    if not ok: kills.append(name)

# ---- Q1: measurement ------------------------------------------------------------------------------------------------
def bloch(a, b):
    """the writer's Bloch point, from the angles (comparison only)."""
    a, b = a.mp(), b.mp()
    th = 2 * P['atan2'](abs(b), abs(a))
    ph = P['atan2'](mp.im(b / a), mp.re(b / a)) if abs(a) > 0 and abs(b) > 0 else mp.mpf(0)
    return (P['sin'](th) * P['cos'](ph), P['sin'](th) * P['sin'](ph), P['cos'](th))

def state():
    k = rng.random()
    if k < 0.02: return (G(0), G(1))           # zeta = infinity
    if k < 0.04: return (G(1), G(0))           # zeta = 0
    return (G(1), rg())                         # (1, zeta)

worst, inrange, compl, cnt = mp.mpf(0), True, True, (0, 0)
for _ in range(2000):
    s, d = state(), state()
    reset()
    p = overlap(s, d)
    c, e = d
    q = overlap(s, (-e.conj(), c.conj()))      # the opposite direction: the state orthogonal to d
    cnt = tuple(x + y for x, y in zip(cnt, counts()))
    inrange &= (0 <= p <= 1)
    compl &= (p + q == 1)
    n1, n2 = bloch(*s), bloch(*d)
    dot = sum(x * y for x, y in zip(n1, n2))
    dot = max(min(dot, mp.mpf(1)), mp.mpf(-1))
    ref = P['cos'](P['acos'](dot) / 2) ** 2
    worst = max(worst, abs(mpf(p) - ref))
check('Q1', inrange and compl and worst < mp.mpf('1e-45') and cnt == (0, 0),
      f'(2000 pairs; in [0,1]: {inrange}; P + P(opposite) = 1 exactly: {compl}; worst against cos^2(Theta/2): '
      f'{mp.nstr(worst, 3)}; slope path trig, roots: {cnt})')

# ---- Q2: gates by Rodrigues vectors ---------------------------------------------------------------------------------
AXES = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (F(1, 3), F(2, 3), F(2, 3)), (F(2, 7), F(3, 7), F(6, 7)), (F(2, 11), F(6, 11), F(9, 11))]
for ax in AXES:
    assert sum(F(x) * F(x) for x in ax) == 1

def apply(q, s):
    """U = w I - i (v . sigma), q = (w, v) rational; s = (a, b) Gaussian."""
    w, (x, y, z) = q
    a, b = s
    u00 = G(w, -z); u01 = G(-y, -x); u10 = G(y, -x); u11 = G(w, z)
    return (u00 * a + u01 * b, u10 * a + u11 * b)

def qmul(q2, q1):
    """q2 after q1: (w2 w1 - v2.v1, w2 v1 + w1 v2 + v2 x v1)."""
    w2, v2 = q2; w1, v1 = q1
    cr = (v2[1] * v1[2] - v2[2] * v1[1], v2[2] * v1[0] - v2[0] * v1[2], v2[0] * v1[1] - v2[1] * v1[0])
    return (w2 * w1 - sum(a * b for a, b in zip(v2, v1)),
            tuple(w2 * a + w1 * b + c for a, b, c in zip(v1, v2, cr)))

def rodrigues(g1, g2):
    """g1 first, then g2: (g1 + g2 + g2 x g1)/(1 - g1.g2); None at a half turn."""
    d = 1 - sum(a * b for a, b in zip(g1, g2))
    if d == 0: return None
    cr = (g2[1] * g1[2] - g2[2] * g1[1], g2[2] * g1[0] - g2[0] * g1[2], g2[0] * g1[1] - g2[1] * g1[0])
    return tuple((a + b + c) / d for a, b, c in zip(g1, g2, cr))

def trig_gate(t, ax, s):
    al = 2 * P['atan'](mpf(t))
    c, sn = P['cos'](al / 2), P['sin'](al / 2)
    x, y, z = (mpf(F(v)) for v in ax)
    a, b = s
    return (mp.mpc(c, -sn * z) * a + mp.mpc(-sn * y, -sn * x) * b, mp.mpc(sn * y, -sn * x) * a + mp.mpc(c, sn * z) * b)

worst2, cnt2, same, rod_ok, halfturns = mp.mpf(0), (0, 0), True, True, 0
for seq in range(200):
    s0 = (G(1), rg())
    gates = [(rq(9, 9), rng.choice(AXES)) for _ in range(30)]
    reset()
    s, q, g = s0, (F(1), (F(0), F(0), F(0))), (F(0), F(0), F(0))
    for t, ax in gates:
        gi = tuple(t * F(v) for v in ax)
        s = apply((F(1), gi), s)
        q = qmul((F(1), gi), q)
        if g is not None:
            g = rodrigues(g, gi)
            if g is None: halfturns += 1
    one = apply(q, s0)
    cnt2 = tuple(x + y for x, y in zip(cnt2, counts()))
    same &= (one[0] * s[1] == one[1] * s[0])                    # the same ray, exactly
    if g is not None and q[0] != 0:
        rod_ok &= all(gv == qv / q[0] for gv, qv in zip(g, q[1]))
    m = (s0[0].mp(), s0[1].mp())
    for t, ax in gates:
        m = trig_gate(t, ax, m)
    ref = abs(m[0]) ** 2 / (abs(m[0]) ** 2 + abs(m[1]) ** 2)
    worst2 = max(worst2, abs(mpf(born0(*s)) - ref))
check('Q2', same and rod_ok and worst2 < mp.mpf('1e-40') and cnt2 == (0, 0),
      f'(200 sequences of 30 gates; one composite gate gives the same ray exactly: {same}; stepwise Rodrigues = the '
      f'composite: {rod_ok}; half turns met by Rodrigues: {halfturns}; worst Born weight against cos/sin: '
      f'{mp.nstr(worst2, 3)}; slope path trig, roots: {cnt2})')

# ---- quarter-turn angles, as RGH ------------------------------------------------------------------------------------
def norm(n, A, B):
    while not (A > 0 and B >= 0):
        A, B, n = B, -A, n + 1
    return (n, A, B)

def factor(t):
    """1 + it as (n, A, B) with the remainder's argument in [0, pi/2): a negative step is n = -1 (run 1b; run 1 took it
    as three quarter turns forward, which counts the turn only up to whole turns)."""
    return norm(0, F(1), t) if t >= 0 else norm(-1, -t, F(1))

def amul(x, y):
    n1, A1, B1 = x; n2, A2, B2 = y
    return norm(n1 + n2, A1 * A2 - B1 * B2, A1 * B2 + B1 * A2)

# ---- Q3: Mach-Zehnder -----------------------------------------------------------------------------------------------
def mz(c, sv):
    """phase step e^{i phi} with half-slope sv/c, kept projective as (c, sv); the bright port's weight."""
    p0, p1 = G(c, -sv), G(c, sv)                 # diag(1 - it, 1 + it), scaled by c
    out0, out1 = p0 + p1, p0 - p1                # H . diag . H |0>, unnormalized
    return out0.n2() / (out0.n2() + out1.n2())

worst3, cnt3, okinf = mp.mpf(0), (0, 0), None
for _ in range(1000):
    t = rq(30, 10)
    reset(); w = mz(F(1), t); cnt3 = tuple(x + y for x, y in zip(cnt3, counts()))
    worst3 = max(worst3, abs(mpf(w) - mpf(1 / (1 + t * t))), abs(mpf(w) - P['cos'](P['atan'](mpf(t))) ** 2))
reset(); okinf = mz(F(0), F(1)) == 0; cnt3 = tuple(x + y for x, y in zip(cnt3, counts()))
qt_ok, worst3b = True, mp.mpf(0)
for _ in range(300):
    ts = [rq(20, 5) for _ in range(rng.randint(1, 12))]
    reset()
    Z = (0, F(1), F(0))
    for t in ts:
        Z = amul(Z, factor(t))
    n, A, B = Z
    wk = (A * A if n % 2 == 0 else B * B) / (A * A + B * B)   # cos^2 of the whole argument (run 1 read the remainder's)
    cnt3 = tuple(x + y for x, y in zip(cnt3, counts()))
    half = sum(P['atan'](mpf(t)) for t in ts)        # phi/2
    qt_ok &= (n == int(mp.floor(half / (mp.pi / 2))))
    worst3b = max(worst3b, abs(mpf(wk) - P['cos'](half) ** 2))
check('Q3', worst3 < mp.mpf('1e-45') and worst3b < mp.mpf('1e-45') and okinf and qt_ok and cnt3 == (0, 0),
      f'(1000 single steps, worst {mp.nstr(worst3, 3)}; 300 composed phases, worst {mp.nstr(worst3b, 3)}, '
      f'quarter-turn counts right: {qt_ok}; t = infinity gives weight 0 exactly: {okinf}; slope path trig, roots: {cnt3})')

# ---- Q4: mixing, Rabi, and Q7's count -------------------------------------------------------------------------------
worst4a, worst4b, cnt4a, roots_each = mp.mpf(0), mp.mpf(0), (0, 0), set()
for _ in range(500):
    D, V = rq(20, 7), rq(20, 7)
    if V == 0: V = F(1, 3)
    reset()
    s22 = 4 * V * V / (D * D + 4 * V * V)
    cnt4a = tuple(x + y for x, y in zip(cnt4a, counts()))
    reset()
    R = mp.sqrt(mpf(D * D + 4 * V * V))
    zeta = (R - mpf(D)) / (2 * mpf(V))
    roots_each.add(counts())
    two = P['atan2'](2 * mpf(V), mpf(D))
    worst4a = max(worst4a, abs(mpf(s22) - P['sin'](two) ** 2))
    worst4b = max(worst4b, abs(zeta - P['tan'](two / 2)) / max(1, abs(zeta)))

PYTH = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (-3, 4, 5), (-12, 5, 13), (9, -40, 41)]
worst4c, cnt4c = mp.mpf(0), (0, 0)
for Dn, V2, Rn in PYTH:
    D, V = F(Dn), F(V2, 2)
    zeta = (F(Rn) - D) / (2 * V)                 # rational: R is
    for _ in range(20):
        tau = rq(9, 9)
        n = rng.randint(1, 15)
        reset()
        p, q = G(1), G(1)
        for _ in range(n):
            p, q = p * G(1, -tau), q * G(1, tau)
        z = G(zeta)
        c1 = z * (p - q)
        c0 = p + z * z * q
        P1 = c1.n2() / (c0.n2() + c1.n2())
        s22 = 4 * V * V / (D * D + 4 * V * V)
        cnt4c = tuple(x + y for x, y in zip(cnt4c, counts()))
        ref = mpf(s22) * P['sin'](n * P['atan'](mpf(tau))) ** 2
        worst4c = max(worst4c, abs(mpf(P1) - ref))
check('Q4', worst4a < mp.mpf('1e-45') and worst4b < mp.mpf('1e-45') and worst4c < mp.mpf('1e-40')
      and cnt4a == (0, 0) and roots_each == {(0, 1)} and cnt4c == (0, 0),
      f'(500 mixings: sin^2 2theta worst {mp.nstr(worst4a, 3)}, slope path {cnt4a}; zeta worst (relative) '
      f'{mp.nstr(worst4b, 3)}, trig and roots each {sorted(roots_each)}; Rabi evolution, 8 Pythagorean mixings x 20, '
      f'exact, worst {mp.nstr(worst4c, 3)}, slope path {cnt4c})')

reset()
Om, t_amount = mp.mpf(5), mp.mpf('0.37')
tau = mp.tan(Om * t_amount / 2)                  # a time carried in as an amount: its half-slope
q7 = counts()
check('Q7', q7 == (1, 0), f'(at rational tau the slope path took {cnt4c}; at the given time t = 0.37 the half-slope '
      f'took trig, roots {q7})')

# ---- Q5: resonance --------------------------------------------------------------------------------------------------
worst5, cnt5, steps, at0 = mp.mpf(0), (0, 0), [], None
g = F(3, 4)
prev = None
for k in range(-20, 21):
    E = F(k, 4)
    reset()
    x = 0 - E                                   # E0 - E, with E0 = 0
    n, A, B = norm(0, x, g)
    s2 = g * g / (x * x + g * g)
    cnt5 = tuple(u + v for u, v in zip(cnt5, counts()))
    if prev is not None and n != prev: steps.append((E, n - prev))
    prev = n
    if x == 0: at0 = s2
    ref = mp.mpf(1) if x == 0 else P['sin'](P['atan'](mpf(g) / mpf(x))) ** 2
    worst5 = max(worst5, abs(mpf(s2) - ref))
check('Q5', worst5 < mp.mpf('1e-45') and steps == [(F(0), 1)] and at0 == 1 and cnt5 == (0, 0),
      f'(41 energies; worst {mp.nstr(worst5, 3)}; quarter-turn steps at (E, by): {[(str(e), d) for e, d in steps]}; '
      f'sin^2 delta at E0: {at0}; slope path {cnt5})')

# ---- Q6: Bell, CHSH by slopes ---------------------------------------------------------------------------------------
class R2:
    """a + b sqrt 2."""
    __slots__ = ('a', 'b')
    def __init__(s, a, b=0): s.a, s.b = F(a), F(b)
    def __add__(s, o): o = o if isinstance(o, R2) else R2(o); return R2(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __sub__(s, o): o = o if isinstance(o, R2) else R2(o); return R2(s.a - o.a, s.b - o.b)
    def __rsub__(s, o): return R2(o) - s
    def __neg__(s): return R2(-s.a, -s.b)
    def __mul__(s, o): o = o if isinstance(o, R2) else R2(o); return R2(s.a * o.a + 2 * s.b * o.b, s.a * o.b + s.b * o.a)
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = o if isinstance(o, R2) else R2(o); d = o.a * o.a - 2 * o.b * o.b
        return s * R2(o.a / d, -o.b / d)
    def __eq__(s, o): o = o if isinstance(o, R2) else R2(o); return s.a == o.a and s.b == o.b
    def __repr__(s): return f'{s.a} + {s.b}*sqrt2'

def corr(ma, mb):
    return 2 * (1 + ma * mb) * (1 + ma * mb) / ((1 + ma * ma) * (1 + mb * mb)) - 1

def chsh(a, a2, b, b2):
    return corr(a, b) + corr(a, b2) + corr(a2, b) - corr(a2, b2)

reset()
S1 = chsh(F(0), F(1), F(2, 5), F(-2, 5))
r = R2(-1, 1)
S2 = chsh(R2(0), R2(1), r, -r)
conv = []
for b in (F(2, 5), F(5, 12), F(12, 29), F(29, 70)):
    S = chsh(F(0), F(1), b, -b)
    conv.append((b, S, S == (2 + 4 * b - 2 * b * b) / (1 + b * b)))
cnt6 = counts()
TS = 2 * P['sqrt'](mp.mpf(2))
conv_ok = all(ok and mpf(S) < TS for _, S, ok in conv) and all(TS - mpf(S) < mp.mpf('1e-3') for b, S, _ in conv[1:])
conv_ok &= all(mpf(conv[i][1]) < mpf(conv[i + 1][1]) for i in range(3))
best, over = F(-10), 0
for _ in range(100000):
    sl = [F(rng.randint(-3000, 3000), rng.randint(1, 1000)) for _ in range(4)]
    S = chsh(*sl)
    if mpf(S) >= TS: over += 1
    best = max(best, S)
check('Q6', S1 == F(82, 29) and S2 == R2(0, 2) and conv_ok and over == 0 and cnt6 == (0, 0),
      f'(S at 0, 1 | 2/5, -2/5: {S1}; at 0, 1 | sqrt2-1, 1-sqrt2: {S2}; convergents: '
      f'{[(str(b), mp.nstr(TS - mpf(S), 3)) for b, S, _ in conv]} (2sqrt2 - S); random 10^5: none at or above 2sqrt2: '
      f'{over == 0}, best {mp.nstr(mpf(best), 8)}; slope path {cnt6})')

say('killed:', kills if kills else 'none')
with open('runs/qsl/qsl-out.txt', 'w') as f:
    f.write('\n'.join(OUT) + '\n')
