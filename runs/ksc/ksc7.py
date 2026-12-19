"""KSC run 7 (plans/ksc-plan.md, "Run 7 plan", predictions Q1 to Q5 and the bands in band7.txt committed before this).

Thomas's step at a speed drawn each act, two plays (IID, WALK), 40 test seeds each (1 to 40), carried exactly: the steps
as pairs of fractions, the fixed thumb's slots by the handover's signs and their middles by inverse handovers (mpmath at
256 bits, each read confirmed at 320), the gears by comparing fractions, the error as whole turns p and leftover slope sigma
(R1697). Every transcendental function of mpmath and math is trapped while the cycles run. The statistic: the lower median
of the 40 errors in the unwound order (key p + g/2, g = sigma/(1 + |sigma|)), against its band.
"""
import math, re, os, random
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
saved = {}; roots = {'n': 0, 'read': 0}
_sqrt = mp.sqrt
def counted_sqrt(x): roots['n'] += 1; return _sqrt(x)
def lock():
    for mod, names in ((mp, TRANS + ['pi', 'e']), (math, ['atan', 'atan2', 'tan', 'sin', 'cos', 'exp', 'log', 'pi', 'e',
                                                            'asin', 'acos', 'log2', 'log10', 'pow', 'sinh', 'cosh', 'tanh'])):
        for n in names:
            if hasattr(mod, n):
                saved[(mod, n)] = getattr(mod, n); setattr(mod, n, Trap(f"{mod.__name__}.{n}"))
    mp.sqrt = counted_sqrt
def unlock():
    for (mod, n), v in saved.items(): setattr(mod, n, v)
    saved.clear(); mp.sqrt = _sqrt

t = F(1, 100); H0 = F(1, 128); N = 1000
def step_pair(a):
    n = 1 + t * t; return (1 - a * a * (1 - t * t) / n, -a * a * 2 * t / n)
def draws(play, seed):
    """the same draws as band7.py, in fractions"""
    r = random.Random(seed); a = []
    if play == 'IID':
        for n in range(N): a.append(F(r.randint(24, 40), 64))
    else:
        k = 128
        for n in range(N):
            a.append(F(k, 256))
            k += 1 if r.random() < 0.5 else -1
            if k > 160: k = 158
            if k < 96: k = 98
    return a

def inv(bits):
    y = mp.mpf(0)
    for b in reversed(bits):
        r = mp.sqrt(y * y + 1); y = y + r if b else y - r
    return y
def facing_middle(j, m):
    L = m + 1; num = 2 * j + 1
    c = [(num >> (L - 1 - k)) & 1 for k in range(L)]
    return inv([1] + c[:-1])
def read_facing(u, m):
    j = 0
    for k in range(m):
        u = (u - 1 / u) / 2; j = 2 * j + (1 if u > 0 else 0)
    return j

class Leftover:
    def __init__(s): s.Q = mp.mpc(1, 0); s.p = 0
    def step(s, whole, kept_slope):
        new = s.Q * mp.mpc(*whole) * mp.mpc(1, -kept_slope)
        new /= max(abs(mp.re(new)), abs(mp.im(new)))
        if (mp.re(new) > 0) != (mp.re(s.Q) > 0):
            s.p += 1 if (mp.im(new) > 0) != (mp.re(new) > 0) else -1
        s.Q = new
    def read(s): return s.p, mp.im(s.Q) / mp.re(s.Q)

def keepers(steps):
    """steps: list of (pair, slope) in fractions. Returns {arm: (p, sigma)} and the tie count."""
    res = {}; ties = 0
    whole = [(mpf(x), mpf(y)) for (x, y), s in steps]
    for m in (1, 7, 20):
        L = Leftover(); cache = {}
        for (pr, s), w in zip(steps, whole):
            u = -s / H0
            r0 = roots['n']
            j = read_facing(mpf(u), m)
            if roots['n'] != r0: roots['read'] += 1
            with mp.workprec(320):
                if read_facing(mpf(u), m) != j: ties += 1
            if j not in cache: cache[j] = facing_middle(j, m)
            L.step(w, -mpf(H0) * cache[j])
        res[f'fixed K=2^{m}'] = L.read()
    for kind in ('halve', 'reopen', 'floor24', 'floor18'):
        H = H0; d = H0 / 2; run = 0; last = 0; lo, hi = F(0), F(1, 64); L = Leftover()
        for (pr, s), w in zip(steps, whole):
            if kind == 'halve': H = (lo + hi) / 2
            L.step(w, -mpf(H))
            b = 1 if -s > H else -1
            if kind == 'halve':
                if b > 0: lo = H
                else: hi = H
            else:
                run = run + 1 if b == last else 1
                if last != 0 and b != last: d /= 2
                elif run >= 3: d *= 2; run = 0
                if kind == 'floor24': d = max(d, F(1, 2 ** 24))
                if kind == 'floor18': d = max(d, F(1, 2 ** 18))
                H = H + b * d; last = b
        res[kind] = L.read()
    return res, ties

def record_bits(steps):
    x, y = F(1), F(0)
    for (a, b), s in steps:
        x, y = x * a - y * b, x * b + y * a
    g = y / x
    return max(g.numerator.bit_length(), g.denominator.bit_length()) + 1

ARMS = ['fixed K=2^1', 'fixed K=2^7', 'fixed K=2^20', 'halve', 'reopen', 'floor24', 'floor18']
lock(); called = None; R = {}
try:
    for play in ('IID', 'WALK'):
        R[play] = {'err': {a: [] for a in ARMS}, 'ties': 0, 'bits': []}
        for seed in range(1, 41):
            A = draws(play, seed)
            steps = []
            for a in A:
                pr = step_pair(a); steps.append((pr, pr[1] / pr[0]))
            res, ties = keepers(steps)
            for a in ARMS: R[play]['err'][a].append(res[a])
            R[play]['ties'] += ties
            R[play]['bits'].append(record_bits(steps))
except Called as e:
    called = str(e)
finally:
    unlock()

say('KSC run 7: a step drawn at random, 40 test seeds a play, carried exactly; bands from band7.txt')
say(f"  transcendental calls during the cycles: {'none' if called is None else 'STOPPED at ' + called}; square roots "
    f"{roots['n']}, reads that took a root {roots['read']}")
verdict('Q5', called is None and roots['read'] == 0, 'no call, no root in a read')
if called is not None:
    open(os.path.join(HERE, 'run7.txt'), 'w').write('\n'.join(out) + '\n'); raise SystemExit(1)

def key(p, sg): return p + sg / (1 + abs(sg)) / 2
bands = {}; play = None
for line in open(os.path.join(HERE, 'band7.txt')):
    if line.strip() in ('IID', 'WALK'): play = line.strip(); continue
    m_ = re.match(r"\s+(.+?): median \(p, sigma\) band \[\(([+-]\d+), (\S+)\), \(([+-]\d+), (\S+)\)\]", line)
    if m_: bands[(play, m_.group(1))] = ((int(m_.group(2)), mp.mpf(m_.group(3))), (int(m_.group(4)), mp.mpf(m_.group(5))))
code = {'fixed K=2^1': 'Q3', 'fixed K=2^7': 'Q3', 'fixed K=2^20': 'Q3', 'halve': 'Q4'}
for play in ('IID', 'WALK'):
    say(f"\n{play}: ties {R[play]['ties']}; exact record {sorted(R[play]['bits'])[19]} bits (lower median over seeds)")
    for a in ARMS:
        errs = sorted(R[play]['err'][a], key=lambda e: key(*e))
        med = errs[19]; (lp, ls), (hp, hs) = bands[(play, a)]
        ok = key(lp, ls) <= key(*med) <= key(hp, hs)
        share = sum(1 for p, s in errs if p == 0) / 40
        c = code.get(a, 'Q1' if play == 'IID' else 'Q2')
        verdict(c, ok, f"{play}, {a}: lower median (p, sigma) = ({med[0]:+d}, {mp.nstr(med[1], 6)}) in band "
                f"[({lp:+d}, {mp.nstr(ls, 6)}), ({hp:+d}, {mp.nstr(hs, 6)})]; share p = 0: {share:.3f}; "
                f"spread ({errs[0][0]:+d}, {mp.nstr(errs[0][1], 4)}) to ({errs[-1][0]:+d}, {mp.nstr(errs[-1][1], 4)})")

say('\nVerdicts: ' + '; '.join(f"{k} {'held' if all(v) else 'KILLED'} ({sum(v)}/{len(v)})" for k, v in verdicts.items()))
open(os.path.join(HERE, 'run7.txt'), 'w').write('\n'.join(out) + '\n')
