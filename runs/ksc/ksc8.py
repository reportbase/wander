"""KSC run 8 (plans/ksc-plan.md, "Run 8 plan", predictions Z1 to Z6 and the values in pred8.txt committed before this).

Run 3's rough play zoomed by z (every step slope times z, the step pair (x, z*y)), z = 2^-12, 2^-8, 2^-4, 1, carried
exactly: the step pairs in fractions, each gear's thumb a fraction and its bit an exact comparison, the leftover composed
in mpmath at 256 bits from the exact pairs (no arctangent, no root). The leftover over acts 101 to 1,000 as whole turns p
and leftover slope sigma (R1697), reported as (p, sigma/z); the whole run at z = 1 for reopen and floor24 against run 6's
V7; the thumb's bits at act 1,000; a float64 gear run beside for where its bits part from the exact gear's. Every
transcendental function of mpmath and math is trapped while the cycles run, and square roots are counted.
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

T = F(1, 100); N = 1000; W0 = 100
ZOOMS = [(-12, F(1, 2 ** 12)), (-8, F(1, 2 ** 8)), (-4, F(1, 2 ** 4)), (0, F(1))]
ARMS = ['reopen', 'floor24', 'floor18', 'rel17', 'rel11', 'log11', 'log7']
def a_of(n): return F(1, 2) if (n // 100) % 2 == 0 else F(1, 4)
def pair(a, z):
    q = 1 + T * T; return (1 - a * a * (1 - T * T) / q, z * (-a * a * 2 * T / q))

class Leftover:
    def __init__(s): s.Q = mp.mpc(1, 0); s.p = 0
    def step(s, whole, kept_slope):
        new = s.Q * mp.mpc(*whole) * mp.mpc(1, -kept_slope)
        new /= max(abs(mp.re(new)), abs(mp.im(new)))
        if (mp.re(new) > 0) != (mp.re(s.Q) > 0):
            s.p += 1 if (mp.im(new) > 0) != (mp.re(new) > 0) else -1
        s.Q = new
    def read(s): return s.p, mp.im(s.Q) / mp.re(s.Q)

def gear(kind, z, exact=True):
    one = F(1) if exact else 1.0
    H = one / 128; d = one / 2 if kind.startswith('log') else one / 256; run = 0; last = 0
    L = Leftover(); Lw = Leftover(); bits = []; ties = 0
    for n in range(N):
        w = pair(a_of(n), z)
        s = -w[1] / w[0] if exact else -float(w[1]) / float(w[0])
        if exact:
            wm = (mpf(w[0]), mpf(w[1])); L.step(wm, -mpf(H))
            if n >= W0: Lw.step(wm, -mpf(H))
            if s == H: ties += 1
        b = 1 if s > H else -1; bits.append(b)
        run = run + 1 if b == last else 1
        if last != 0 and b != last: d /= 2
        elif run >= 3: d *= 2; run = 0
        if kind == 'floor24': d = max(d, one / 2 ** 24)
        if kind == 'floor18': d = max(d, one / 2 ** 18)
        if kind == 'rel17': d = max(d, H / 2 ** 17)
        if kind == 'rel11': d = max(d, H / 2 ** 11)
        if kind == 'log11': d = max(d, one / 2 ** 11)
        if kind == 'log7': d = max(d, one / 2 ** 7)
        if kind.startswith('log'): H = H * (1 + d) if b > 0 else H / (1 + d)
        else: H = H + b * d
        last = b
    return L, Lw, bits, H, ties

# ================================================================ the cycles, locked
lock(); called = None; R = {}
try:
    for kind in ARMS:
        for e, z in ZOOMS:
            L, Lw, bits, H, ties = gear(kind, z)
            fbits = gear(kind, z, exact=False)[2]
            R[(kind, e)] = dict(whole=L.read(), win=Lw.read(), H=H, ties=ties,
                                same=sum(x == y for x, y in zip(bits, fbits)))
except Called as c:
    called = str(c)
unlock()

say('KSC run 8: the rough play zoomed by z; one-bit gears in fractions; leftover in mpmath at 256 bits, no arctangent')
say(f"\nZ6: transcendental call while the cycles ran: {called or 'none'}; square roots {roots['n']}; "
    f"ties {sum(r['ties'] for r in R.values())}")
verdict('Z6', called is None and roots['n'] == 0 and all(r['ties'] == 0 for r in R.values()), 'no call, no root, no tie')
if called is not None:
    open(os.path.join(HERE, 'run8.txt'), 'w').write('\n'.join(out) + '\n'); raise SystemExit(1)

# the predicted values, read from pred8.txt
pred = {}; whole_pred = {}
for line in open(os.path.join(HERE, 'pred8.txt')):
    m_ = re.match(r"\s*(\w+): (z=.*)", line)
    if m_ and m_.group(1) in ARMS:
        for part in m_.group(2).split('; '):
            g = re.match(r"z=2\^(-?\d+): \(([+-]\d+), (\S+)\) float64 bits the same (\d+)/1000, thumb (\d+) bits", part)
            pred[(m_.group(1), int(g.group(1)))] = (int(g.group(2)), mp.mpf(g.group(3)), int(g.group(4)), int(g.group(5)))
    w_ = re.match(r"whole run, z = 1, (\w+): \(([+-]\d+), (\S+)\)", line)
    if w_: whole_pred[w_.group(1)] = (int(w_.group(2)), mp.mpf(w_.group(3)))

code = {'reopen': 'Z1', 'rel17': 'Z1', 'rel11': 'Z1', 'floor24': 'Z2', 'floor18': 'Z2', 'log11': 'Z3', 'log7': 'Z3'}
for kind in ARMS:
    say(f'\n{kind}')
    for e, z in ZOOMS:
        r = R[(kind, e)]; p, sg = r['win']; v = sg / mpf(z); pp, pv, psame, pbits = pred[(kind, e)]
        rel = abs(v - pv) / abs(pv)
        verdict(code[kind], p == pp and rel <= mp.mpf('1e-5'),
                f"z = 2^{e}: (p, sigma/z) = ({p:+d}, {mp.nstr(v, 10)}), predicted ({pp:+d}, {mp.nstr(pv, 9)}); "
                f"relative gap {mp.nstr(rel, 3)}")
        tb = max(r['H'].numerator.bit_length(), r['H'].denominator.bit_length())
        verdict('Z4', tb == pbits and r['same'] == psame,
                f"z = 2^{e}: thumb {tb} bits at act 1,000 (predicted {pbits}); float64 gear's bits the same "
                f"{r['same']}/1000 (predicted {psame})")

say('\nZ5: the whole run at z = 1 against pred8.txt and run 6 (V7)')
run6 = {}
for line in open(os.path.join(HERE, 'run6.txt')):
    m_ = re.search(r"\('rough', '(reopen|floor)'\): whole turns ([+-]\d+), sigma (\S+)", line)
    if m_: run6['reopen' if m_.group(1) == 'reopen' else 'floor24'] = (int(m_.group(2)), mp.mpf(m_.group(3)))
for kind in ('reopen', 'floor24'):
    p, sg = R[(kind, 0)]['whole']; pp, pv = whole_pred[kind]; q6, s6 = run6[kind]
    verdict('Z5', p == pp == q6 and abs(sg - pv) / abs(pv) <= mp.mpf('1e-5') and abs(sg - s6) / abs(s6) <= mp.mpf('1e-7'),
            f"{kind}: ({p:+d}, {mp.nstr(sg, 10)}); pred8 ({pp:+d}, {mp.nstr(pv, 9)}); run 6 ({q6:+d}, {mp.nstr(s6, 8)})")

say('\nThe reading, by the writer after the run (not killed on): spread of sigma/z over the four zooms, and over the three')
say('zoomed-in ones (2^-12, 2^-8, 2^-4), as (largest - least) / |least in size|')
for kind in ARMS:
    vs = [R[(kind, e)]['win'][1] / mpf(z) for e, z in ZOOMS]
    def spread(xs): return (max(xs) - min(xs)) / min(abs(x) for x in xs)
    say(f"  {kind:>8}: all four {mp.nstr(spread(vs), 3)}; zoomed in {mp.nstr(spread(vs[:3]), 3)}; "
        f"p {[R[(kind, e)]['win'][0] for e, _ in ZOOMS]}")

say('\nVerdicts: ' + '; '.join(f"{k} {'held' if all(v) else 'KILLED'} ({sum(v)}/{len(v)})" for k, v in verdicts.items()))
open(os.path.join(HERE, 'run8.txt'), 'w').write('\n'.join(out) + '\n')
