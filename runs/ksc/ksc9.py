"""KSC run 9 (plans/ksc-plan.md, "Run 9 plan", predictions W1 to W5 and the values in pred9.txt committed before this).

Run 3's rough play at z = 1, run 8's seven gears from 64 starts H0 = 2^-7 (1 + j/64), carried exactly: the step pairs and
the thumbs in fractions, each bit an exact comparison, the leftover over acts 101 to 1,000 composed in mpmath at 256 bits
(no arctangent, no root). For each gear and start: (p, sigma), the act from which the thumb repeats with the play's period
exactly, the thumb's bits at act 1,000; and the identity zoom = start move at z = 3/4 and 5/7. Every transcendental
function of mpmath and math is trapped while the cycles run; square roots are counted.
"""
import math, re, os
from fractions import Fraction as F
import mpmath as mp
mp.mp.prec = 256
HERE = os.path.dirname(os.path.abspath(__file__))
out = []; verdicts = {}
def say(s=''):
    print(s, flush=True); out.append(s)
def verdict(code, ok, msg):
    verdicts.setdefault(code, []).append(bool(ok))
    say(f"  {code} {'held' if ok else 'KILLED'}: {msg}")
def mpf(q): return mp.mpf(q.numerator) / q.denominator

class Called(Exception): pass
class Trap:
    def __init__(s, name): s.name = name
    def __call__(s, *a, **k): raise Called(s.name)
    def __getattr__(s, k): raise Called(s.name)
    def _r(s, *a): raise Called(s.name)
    __mul__ = __rmul__ = __add__ = __radd__ = __sub__ = __rsub__ = __truediv__ = __rtruediv__ = __float__ = __neg__ = _r
TRANS = ['atan', 'atan2', 'tan', 'sin', 'cos', 'exp', 'log', 'acot', 'asin', 'acos', 'cot', 'sec', 'csc', 'sinh',
         'cosh', 'tanh', 'expj', 'expjpi', 'sinpi', 'cospi', 'ln', 'log10', 'power', 'arg', 'phase', 'polar', 'rect']
saved = {}; roots = {'n': 0}
_sqrt = mp.sqrt; _msqrt = math.sqrt
def counted_sqrt(x): roots['n'] += 1; return _sqrt(x)
def counted_msqrt(x): roots['n'] += 1; return _msqrt(x)
def lock():
    for mod, names in ((mp, TRANS + ['pi', 'e']), (math, ['atan', 'atan2', 'tan', 'sin', 'cos', 'exp', 'log', 'pi', 'e',
                                                            'asin', 'acos', 'log2', 'log10', 'pow', 'sinh', 'cosh', 'tanh'])):
        for n in names:
            if hasattr(mod, n):
                saved[(mod, n)] = getattr(mod, n); setattr(mod, n, Trap(f"{mod.__name__}.{n}"))
    mp.sqrt = counted_sqrt; math.sqrt = counted_msqrt
def unlock():
    for (mod, n), v in saved.items(): setattr(mod, n, v)
    saved.clear(); mp.sqrt = _sqrt; math.sqrt = _msqrt

T = F(1, 100); N = 1000; W0 = 100; PERIOD = 200
ARMS = ['reopen', 'floor24', 'floor18', 'rel17', 'rel11', 'log11', 'log7']
STARTS = [F(1, 128) * (1 + F(j, 64)) for j in range(64)]
def a_of(n): return F(1, 2) if (n // 100) % 2 == 0 else F(1, 4)
def pair(a):
    q = 1 + T * T; return (1 - a * a * (1 - T * T) / q, -a * a * 2 * T / q)
PAIRS = [pair(a_of(n)) for n in range(N)]
SLOPES = [-y / x for x, y in PAIRS]
MPAIRS = [(mpf(x), mpf(y)) for x, y in PAIRS]

class Leftover:
    def __init__(s): s.Q = mp.mpc(1, 0); s.p = 0
    def step(s, whole, kept_slope):
        new = s.Q * mp.mpc(*whole) * mp.mpc(1, -kept_slope)
        new /= max(abs(mp.re(new)), abs(mp.im(new)))
        if (mp.re(new) > 0) != (mp.re(s.Q) > 0):
            s.p += 1 if (mp.im(new) > 0) != (mp.re(new) > 0) else -1
        s.Q = new
    def read(s): return s.p, mp.im(s.Q) / mp.re(s.Q)

def gear(kind, H0, z=F(1), carry=True):
    H = H0; d = F(1, 2) if kind.startswith('log') else H0 / 2; run = 0; last = 0; Hs = []; L = Leftover(); ties = 0
    for n in range(N):
        if carry and n >= W0: L.step(MPAIRS[n], -mpf(H))
        s = SLOPES[n] * z
        if s == H: ties += 1
        b = 1 if s > H else -1
        run = run + 1 if b == last else 1
        if last != 0 and b != last: d /= 2
        elif run >= 3: d *= 2; run = 0
        if kind == 'floor24': d = max(d, F(1, 2 ** 24))
        if kind == 'floor18': d = max(d, F(1, 2 ** 18))
        if kind == 'rel17': d = max(d, H / 2 ** 17)
        if kind == 'rel11': d = max(d, H / 2 ** 11)
        if kind == 'log11': d = max(d, F(1, 2 ** 11))
        if kind == 'log7': d = max(d, F(1, 2 ** 7))
        if kind.startswith('log'): H = H * (1 + d) if b > 0 else H / (1 + d)
        else: H = H + b * d
        last = b; Hs.append(H)
    per = None
    for n0 in range(N - PERIOD - 1, -1, -1):
        if Hs[n0] != Hs[n0 + PERIOD]: break
        per = n0 + 1
    bits = max(Hs[-1].numerator.bit_length(), Hs[-1].denominator.bit_length())
    return L.read(), per, bits, ties, Hs

# ================================================================ the cycles, locked
lock(); called = None; R = {}; IDN = {}
try:
    for kind in ARMS:
        for j, H0 in enumerate(STARTS):
            (p, sg), per, bits, ties, _ = gear(kind, H0)
            R[(kind, j)] = (p, sg, per, bits, ties)
        for z in (F(3, 4), F(5, 7)):
            A = gear(kind, F(1, 128), z, carry=False)[4]; B = gear(kind, F(1, 128) / z, F(1), carry=False)[4]
            IDN[(kind, z)] = next((n + 1 for n in range(N) if A[n] != z * B[n]), None)
except Called as c:
    called = str(c)
unlock()

say('KSC run 9: the rough play at z = 1, seven gears from 64 starts; gears in fractions, leftover in mpmath at 256 bits')
ties = sum(r[4] for r in R.values())
say(f"\nW5: transcendental call while the cycles ran: {called or 'none'}; square roots {roots['n']}; ties {ties}")
verdict('W5', called is None and roots['n'] == 0 and ties == 0, 'no call, no root, no tie')
if called is not None:
    open(os.path.join(HERE, 'run9.txt'), 'w').write('\n'.join(out) + '\n'); raise SystemExit(1)

pred = {}; idp = {}
for line in open(os.path.join(HERE, 'pred9.txt')):
    m_ = re.match(r"(\w+) j=(\d+): \(([+-]\d+), (\S+)\) periodic (\w+) bits (\d+)", line)
    if m_:
        pred[(m_.group(1), int(m_.group(2)))] = (int(m_.group(3)), mp.mpf(m_.group(4)),
                                                 None if m_.group(5) == 'never' else int(m_.group(5)), int(m_.group(6)))
    i_ = re.match(r"(\w+): z = 3/4: (.+); z = 5/7: (.+)$", line.strip())
    if i_ and i_.group(1) in ARMS:
        for z, txt in ((F(3, 4), i_.group(2)), (F(5, 7), i_.group(3))):
            g = re.search(r"act (\d+)", txt); idp[(i_.group(1), z)] = int(g.group(1)) if g else None

code = {'floor24': 'W1', 'floor18': 'W1', 'log11': 'W1', 'log7': 'W1', 'rel17': 'W2', 'rel11': 'W2', 'reopen': 'W3'}
for kind in ARMS:
    bad = []; gaps = []
    for j in range(64):
        p, sg, per, bits, _ = R[(kind, j)]; pp, ps, pper, pbits = pred[(kind, j)]
        tol = mp.mpf('1e-12') if abs(ps) < mp.mpf('1e-7') else abs(ps) * mp.mpf('1e-5')
        gaps.append(abs(sg - ps) / max(abs(ps), mp.mpf('1e-300')))
        if p != pp or abs(sg - ps) > tol or per != pper or bits != pbits: bad.append(j)
    sgs = [R[(kind, j)][1] for j in range(64)]; pers = [R[(kind, j)][2] for j in range(64)]
    verdict(code[kind], not bad,
            f"{kind}: 64 starts, sigma {mp.nstr(min(sgs), 6)} to {mp.nstr(max(sgs), 6)} (range {mp.nstr(max(sgs) - min(sgs), 4)}); "
            f"p {sorted(set(R[(kind, j)][0] for j in range(64)))}; repeats with the play {sum(x is not None for x in pers)}/64"
            + (f" (latest from act {max(x for x in pers if x is not None)})" if any(x is not None for x in pers) else '')
            + f"; bits {min(R[(kind, j)][3] for j in range(64))} to {max(R[(kind, j)][3] for j in range(64))}; "
            f"largest relative gap to pred9 {mp.nstr(max(gaps), 3)}" + (f"; starts off: {bad}" if bad else ''))

say('\nW4: the gear on the play zoomed by z from 2^-7 against z times the gear from 2^-7/z, at every act')
for kind in ARMS:
    for z in (F(3, 4), F(5, 7)):
        got = IDN[(kind, z)]; want = idp[(kind, z)]
        verdict('W4', got == want, f"{kind}, z = {z}: " + ('the same at every act' if got is None else f'first differs at act {got}')
                + f" (predicted {'the same' if want is None else 'act ' + str(want)})")

say('\nVerdicts: ' + '; '.join(f"{k} {'held' if all(v) else 'KILLED'} ({sum(v)}/{len(v)})" for k, v in verdicts.items()))
open(os.path.join(HERE, 'run9.txt'), 'w').write('\n'.join(out) + '\n')
