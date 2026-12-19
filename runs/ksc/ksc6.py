"""KSC run 6: run 5 with the kept step taken as the short one (run 5 V2 killed on the whole-turn count). Run 5 (plans/ksc-plan.md, "Run 5 plan", predictions V1 to V8 written and merged before this script).

Runs 1 to 3 carried again act by act with no transcendental call in a read or a write (R1697). Every frame is a pair. The
whole turn's K slots are the whole line's K equal-heat slots of the pair's half-turn slope y/x, home (slope 0) at address
1/2; a read is the signs of xy along the handover on pairs, (x, y) -> (2xy, y^2 - x^2), rescaled by its larger part; a
kept middle is had by inverse handovers, y -> y +- sqrt(y^2 + 1): square roots only. Errors are carried as the leftover
Q = whole x conj(kept), read as whole turns p and a half-turn slope sigma. While the cycles run, every transcendental
function of mpmath and math is replaced by a trap that stops the run; square roots are counted. The arctangent comes back
only afterwards, for the writer's check: the slots against the angle route's and E = 2 p pi + 2 arctan(sigma) against
the radians recorded in run1.txt to run3.txt.
"""
import math, re, os
from fractions import Fraction as F
import mpmath as mp

PREC = 256
mp.mp.prec = PREC
HERE = os.path.dirname(os.path.abspath(__file__))
out = []; verdicts = {}
def say(s=''):
    print(s, flush=True); out.append(s)
def verdict(code, ok, msg):
    verdicts.setdefault(code, []).append(bool(ok))
    say(f"  {code} {'held' if ok else 'KILLED'}: {msg}")
def mpf(q): return mp.mpf(q.numerator) / q.denominator

# ---------------------------------------------------------------- the instrument
class Called(Exception): pass
class Trap:
    def __init__(s, name): s.name = name
    def __call__(s, *a, **k): raise Called(s.name)
    def __getattr__(s, k): raise Called(s.name)
    def _r(s, *a): raise Called(s.name)
    __mul__ = __rmul__ = __add__ = __radd__ = __sub__ = __rsub__ = __truediv__ = __rtruediv__ = __float__ = __neg__ = _r
TRANS = ['atan', 'atan2', 'tan', 'sin', 'cos', 'exp', 'log', 'acot', 'asin', 'acos', 'cot', 'sec', 'csc', 'sinh',
         'cosh', 'tanh', 'expj', 'expjpi', 'sinpi', 'cospi', 'ln', 'log10', 'power', 'arg', 'phase', 'polar', 'rect']
saved = {}
roots = {'n': 0}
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

# ---------------------------------------------------------------- the pieces, in pairs
t = F(1, 100); H0 = F(1, 128); N = 1000
def step_pair(a):
    n = 1 + t * t; return (1 - a * a * (1 - t * t) / n, -a * a * 2 * t / n)
plays = {'const': lambda n: F(1, 2), 'smooth': lambda n: F(1, 2) + F(n, 4000),
         'rough': lambda n: F(1, 2) if ((n - 1) // 100) % 2 == 0 else F(1, 4)}
def steps(name, a_const=None):
    return [step_pair(a_const if a_const is not None else plays[name](n)) for n in range(1, N + 1)]

def inv(bits, sqrt):
    """the slope whose handover signs are bits (then 1, then the end at 0): inverse handovers, roots only"""
    y = 0.0 if sqrt in (_msqrt, counted_msqrt) else mp.mpf(0)
    for b in reversed(bits):
        r = sqrt(y * y + 1); y = y + r if b else y - r
    return y

def full_middle(j, K, sqrt, one):
    """the kept middle of whole-line slot j (j in [-K/2, K/2)) as a pair: address 1/2 + j/K"""
    if j == 0: return (one, 0 * one)
    if j == -K // 2: return (0 * one, one)                     # the vertical
    A = F(1, 2) + F(j, K)
    L = A.denominator.bit_length() - 1; num = A.numerator
    c = [(num >> (L - 1 - k)) & 1 for k in range(L)]
    while c and c[-1] == 0: c.pop()
    return (one, inv(c[:-1], sqrt))
def facing_middle(j, m, sqrt, one):
    """facing slot j of K = 2^m: address (2j + 1)/2K; slope u by inverse handovers"""
    L = m + 1; num = 2 * j + 1
    c = [(num >> (L - 1 - k)) & 1 for k in range(L)]
    while c and c[-1] == 0: c.pop()
    return one if not c else inv([1] + c[:-1], sqrt)

def read_whole(x, y, nb):
    """first nb bits of the whole-line address of slope y/x: signs of xy along the pair handover; no call, no root"""
    a = 0
    for k in range(nb):
        if x * y == 0: return None                                 # on an edge: a tie
        a = 2 * a + (1 if (x * y > 0) else 0)
        x, y = 2 * x * y, y * y - x * x
        s = max(abs(x), abs(y)); x, y = x / s, y / s
    return a
def whole_slot(x, y, m):
    """centred slot j of K = 2^m about home: j = round((A - 1/2) K), from m + 1 address bits"""
    K = 2 ** m; a = read_whole(x, y, m + 1)
    if a is None: return None
    j = (a + 1) // 2 - K // 2
    return j - K if j >= K // 2 else j
def read_facing(u, m):
    j = 0
    for k in range(m):
        if u == 0: return None
        u = (u - 1 / u) / 2; j = 2 * j + (1 if u > 0 else 0)
    return j

class Leftover:
    def __init__(s): s.Q = mp.mpc(1, 0); s.p = 0
    def step(s, whole, kept):
        """whole and kept are the step's pairs; Q times whole times conj(kept), rescaled, passes of the vertical counted"""
        new = s.Q * mp.mpc(*whole) * mp.conj(mp.mpc(*kept))
        new /= max(abs(mp.re(new)), abs(mp.im(new)))
        if (mp.re(new) > 0) != (mp.re(s.Q) > 0):
            s.p += 1 if (mp.im(new) > 0) != (mp.re(new) > 0) else -1
        s.Q = new
    def read(s): return s.p, mp.im(s.Q) / mp.re(s.Q)

def cmul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def conjmul(a, b): return (a[0] * b[0] + a[1] * b[1], a[1] * b[0] - a[0] * b[1])   # a x conj(b)

# ---------------------------------------------------------------- arm W: run 1's cycle round the whole turn
def cycle_whole(m, al, n_acts, exact=True, log=None):
    K = 2 ** m; J = 0
    one = mp.mpf(1) if exact else 1.0
    sq = mp.sqrt if exact else math.sqrt
    alm = (mpf(al[0]), mpf(al[1])) if exact else (float(al[0]), float(al[1]))
    L = Leftover() if exact else None; Js = []; rmax = 0; ties = 0
    def centred(J): j = J % K; return j - K if j >= K // 2 else j
    mid = full_middle(0, K, sq, one)
    for n in range(1, n_acts + 1):
        z = cmul(mid, alm)
        r0 = roots['n']
        jn = whole_slot(z[0], z[1], m)
        assert roots['n'] == r0, 'a root in a read'
        if exact:
            with mp.workprec(PREC + 64):                          # the read confirmed at 64 bits more
                mid2 = full_middle(centred(J), K, mp.sqrt, mp.mpf(1)); roots['n'] -= 0
                z2 = cmul(mid2, (mpf(al[0]), mpf(al[1])))
                jn2 = whole_slot(z2[0], z2[1], m)
            if jn2 != jn: ties += 1
        if jn is None: ties += 1; jn = centred(J)
        jc = centred(J)
        d = ((jn - jc + K // 2) % K) - K // 2
        Jn = J + d
        r0 = roots['n']; mid_new = full_middle(centred(Jn), K, sq, one); rmax = max(rmax, roots['n'] - r0)
        if exact:
            ks = conjmul(mid_new, mid)                            # kept step: new middle against old, the short one
            if ks[0] < 0: ks = (-ks[0], -ks[1])                   # (run 6: a slope drops the sign; take the step on one sheet)
            L.step((alm[0], alm[1]), ks)
            if log is not None: log.append((z, jn))
        J = Jn; mid = mid_new; Js.append(J)
    return Js, L, rmax, ties

# ---------------------------------------------------------------- arm F: the fixed thumb
def cycle_facing(name, m, exact=True, log=None):
    K = 2 ** m; L = Leftover() if exact else None; cache = {}; js = []; rmax = 0; ties = 0
    one = mp.mpf(1) if exact else 1.0; sq = mp.sqrt if exact else math.sqrt
    for al in steps(name):
        s = al[1] / al[0]; u = abs(s) / H0
        uu = mpf(u) if exact else float(u)
        r0 = roots['n']; j = read_facing(uu, m)
        assert roots['n'] == r0, 'a root in a read'
        if exact:
            with mp.workprec(PREC + 64):
                if read_facing(mpf(u), m) != j: ties += 1
        if j is None: ties += 1; j = 0
        if j not in cache:
            r0 = roots['n']; cache[j] = facing_middle(j, m, sq, one); rmax = max(rmax, roots['n'] - r0)
        if exact:
            k = (-1 if s < 0 else 1) * mpf(H0) * cache[j]
            L.step((mpf(al[0]), mpf(al[1])), (mp.mpf(1), k))
            if log is not None: log.append((u, j))
        js.append(j)
    return js, L, rmax, ties

# ---------------------------------------------------------------- arm G: the gears (fractions; no root, no call)
def slope_gear(name, kind, stop=()):
    H = F(1, 128); d = F(1, 256); run = 0; last = 0; lo, hi = F(0), F(1, 64); L = Leftover(); res = {}
    for n, al in enumerate(steps(name), 1):
        s = al[1] / al[0]
        if kind == 'halve': H = (lo + hi) / 2
        L.step((mpf(al[0]), mpf(al[1])), (mp.mpf(1), -mpf(H)))
        b = 1 if abs(s) > H else -1
        if kind == 'halve':
            if b > 0: lo = H
            else: hi = H
        else:
            run = run + 1 if b == last else 1
            if last != 0 and b != last: d /= 2
            elif run >= 3: d *= 2; run = 0
            if kind == 'floor': d = max(d, F(1, 2 ** 24))
            H = H + b * d; last = b
        if n in stop: res[n] = L.read()
    return L, res

# ================================================================ the cycles, locked
lock()
called = None
R = {}
try:
    al = step_pair(F(1, 2))
    W = {}
    for m in range(1, 21):
        log = []; r_before = roots['n']
        Js, L, rmax, ties = cycle_whole(m, al, N, True, log)
        Jf, _, _, _ = cycle_whole(m, al, N, False)
        W[m] = dict(Js=Js, L=L.read(), rmax=rmax, ties=ties, log=log, float_same=sum(a == b for a, b in zip(Js, Jf)))
    K5 = {}
    for a2 in (F(1, 10), F(1, 4), F(1, 2)):
        al2 = step_pair(a2)
        for m in range(1, 25):
            Js, _, _, _ = cycle_whole(m, al2, 10, True)
            if Js[-1] != 0: K5[a2] = 2 ** m; break
    Fz = {}
    for name in ('const', 'smooth', 'rough'):
        for m in range(1, 21):
            log = []
            js, L, rmax, ties = cycle_facing(name, m, True, log)
            jf, _, _, _ = cycle_facing(name, m, False)
            Fz[(name, m)] = dict(js=js, L=L.read(), rmax=rmax, ties=ties, log=log, float_same=sum(a == b for a, b in zip(js, jf)))
    G = {}; r0 = roots['n']
    L, _ = slope_gear('const', 'halve'); G[('const', 'halve')] = L.read()
    for name, kind in (('smooth', 'halve'), ('rough', 'halve'), ('smooth', 'reopen'), ('rough', 'reopen'), ('rough', 'floor')):
        L, res = slope_gear(name, kind, (200,)); G[(name, kind)] = L.read()
        if (name, kind) == ('rough', 'floor'): G['floor200'] = res[200]
    G_roots = roots['n'] - r0
except Called as e:
    called = str(e)
finally:
    total_roots = roots['n']; unlock()

say('KSC run 6 (run 5, the kept step on one sheet): runs 1 to 3 again with no arctangent (R1697); every transcendental call trapped during the cycles')
say(f"  transcendental calls during the cycles: {'none' if called is None else 'STOPPED at ' + called}; square roots: {total_roots}")
if called is not None:
    verdict('V1', False, f"a call was made: {called}")
    open(os.path.join(HERE, 'run6.txt'), 'w').write('\n'.join(out) + '\n'); raise SystemExit(1)

# ---------------------------------------------------------------- the writer's check, the arctangent back
def within(v, s):
    s = s.strip(); m_ = re.match(r'^-?(\d+)(?:\.(\d*))?(?:e([-+]?\d+))?$', s)
    dec = len(m_.group(2) or ''); ex = int(m_.group(3) or 0)
    return abs(mp.mpf(v) - mp.mpf(s)) <= mp.mpf(5) * mp.mpf(10) ** (ex - dec - 1) * (1 + mp.mpf('1e-12'))
def six(v, s):
    """v within half a unit of the sixth figure of the predicted s (trailing zeros dropped)"""
    v = mp.mpf(v); x = mp.mpf(s)
    if x == 0: return v == 0
    e = int(mp.floor(mp.log10(abs(x))))
    return abs(v - x) <= mp.mpf(5) * mp.mpf(10) ** (e - 6) * (1 + mp.mpf('1e-12'))
def E_of(p, sg): return 2 * p * mp.pi + 2 * mp.atan(sg)

rec1 = {int(a): b for a, b in re.findall(r"K =\s+(\d+): n_K =\s+-?\d+; slot at N = 1000:\s+-?\d+; error\s+(\S+) rad",
                                         open(os.path.join(HERE, 'run1.txt')).read())}
rec2 = {int(a): b for a, b in re.findall(r"K =\s+(\d+): slot\s+\d+, u_mid\s+\S+; kept turn\s+\S+; error at N = 1000\s+(\S+) rad",
                                         open(os.path.join(HERE, 'run2.txt')).read())}
y1 = re.findall(r"Y1 \w+: K =\s+(\d+): E = (\S+)", open(os.path.join(HERE, 'run3.txt')).read())
rec3 = {'smooth': {int(a): b for a, b in y1[:20]}, 'rough': {int(a): b for a, b in y1[20:40]}}

nK_pred = {m: 0 for m in range(1, 8)}
nK_pred.update(dict(zip(range(8, 21), (-1, -1, -2, -4, -9, -17, -35, -70, -139, -278, -556, -1112, -2225))))
P1 = {1: (-2, '-0.402049'), 2: (-2, '-0.402049'), 3: (-2, '-0.402049'), 4: (-2, '-0.402049'), 5: (-2, '-0.402049'),
      6: (-2, '-0.402049'), 7: (-2, '-0.402049'), 8: (2, '-0.803376'), 9: (0, '-0.585291'), 10: (0, '-0.585291'),
      11: (0, '-0.585291'), 12: (0, '0.242023'), 13: (0, '-0.147086'), 14: (0, '0.0457408'), 15: (0, '0.0457408'),
      16: (0, '-0.00222798'), 17: (0, '-0.00222798'), 18: (0, '-0.00222798'), 19: (0, '-0.00222798'), 20: (0, '0.000768076')}
P4 = dict(zip(range(1, 21), [(-1, '-0.296053'), (0, '-7.93024'), (0, '-0.259598'), (0, '0.440901'), (0, '0.0736827'),
          (0, '-0.0921717'), (0, '-0.00961383'), (0, '0.0318696'), (0, '0.0110959'), (0, '0.000734175'), (0, '-0.0044414'),
          (0, '-0.00185402'), (0, '-0.000560029'), (0, '8.70466e-5'), (0, '-0.000236498'), (0, '-7.47273e-5'),
          (0, '6.15924e-6'), (0, '-3.42841e-5'), (0, '-1.40625e-5'), (0, '-3.95162e-6')]))
P5 = dict(zip(range(1, 21), [(1, '-0.0540913'), (1, '-0.228101'), (0, '0.602319'), (0, '-0.105202'), (0, '-0.0254215'),
          (0, '-0.00437007'), (0, '0.000226719'), (0, '0.00122753'), (0, '0.000736773'), (0, '0.000302862'),
          (0, '0.000154801'), (0, '3.55792e-5'), (0, '-4.33737e-5'), (0, '-1.49673e-5'), (0, '-1.42814e-5'),
          (0, '-1.05839e-5'), (0, '-4.33364e-6'), (0, '-1.31075e-6'), (0, '-1.88159e-7'), (0, '-2.50319e-7')]))
P6 = dict(zip(range(1, 21), [(0, '-0.956728'), (0, '-0.702302'), (0, '-0.43327'), (0, '0.121064'), (0, '0.0480193'),
          (0, '-0.0842244'), (0, '-0.0182654'), (0, '0.0147995'), (0, '0.0105848'), (0, '0.00231954'), (0, '-0.00181005'),
          (0, '-0.0012872'), (0, '-0.000254793'), (0, '-0.00012396'), (0, '-0.000189381'), (0, '-6.0319e-5'),
          (0, '4.21248e-6'), (0, '-2.80533e-5'), (0, '-1.19204e-5'), (0, '-3.85398e-6')]))

say('\nArm W: run 1 round the whole turn, a = 1/2, t = 1/100, N = 1,000, carried act by act')
for m in range(1, 21):
    K = 2 ** m; w = W[m]; nK = nK_pred[m]
    moves = all(J == n * nK for n, J in enumerate(w['Js'], 1))
    # the writer's check: each read's slot against the angle route's, 2 atan2 of the composed pair, in slots
    ang_ok = all(int(mp.nint(2 * mp.atan2(z[1], z[0]) * K / (2 * mp.pi))) % K == jn % K for z, jn in w['log'])
    verdict('V1', moves and ang_ok and w['ties'] == 0 and w['rmax'] <= m,
            f"K = 2^{m}: slot moves {nK} an act at every act to 1,000 ({'yes' if moves else 'NO'}); slots as the angle route's "
            f"{'1,000/1,000' if ang_ok else 'NOT ALL'}; ties {w['ties']}; most roots in a write {w['rmax']} (bound {m})")
    p, sg = w['L']; pp, ss = P1[m]; E = E_of(p, sg)
    verdict('V2', p == pp and six(sg, ss) and within(abs(E), rec1[K]),
            f"K = 2^{m}: whole turns {p:+d}, sigma {mp.nstr(sg, 8)} (predicted {pp:+d}, {ss}); writer's translation "
            f"|E| = {mp.nstr(abs(E), 8)} rad against run 1's {rec1[K]}")
say('\nRun 1\'s K5 by the handover: the first K at which the slot moves in 10 acts')
for a2, Kp in ((F(1, 10), 8192), (F(1, 4), 2048), (F(1, 2), 256)):
    verdict('V3', K5.get(a2) == Kp, f"a = {a2}: first moving K = {K5.get(a2)} (predicted {Kp})")

say('\nArm F: the fixed thumb, H = 1/128, carried act by act')
for name, P, code in (('const', P4, 'V4'), ('smooth', P5, 'V5'), ('rough', P6, 'V6')):
    for m in range(1, 21):
        K = 2 ** m; f = Fz[(name, m)]
        ang_ok = all(int(mp.floor(2 * mp.atan(mpf(u)) / mp.pi * K)) == j for u, j in f['log'])
        p, sg = f['L']; pp, ss = P[m]; E = E_of(p, sg)
        recd = rec2[K] if name == 'const' else rec3[name][K]
        rec_ok = within(abs(E), recd) if name == 'const' else within(E, recd)
        verdict(code, p == pp and six(sg, ss) and rec_ok,
                f"{name}, K = 2^{m}: whole turns {p:+d}, sigma {mp.nstr(sg, 8)} (predicted {pp:+d}, {ss}); writer's "
                f"translation {mp.nstr(E, 8)} rad against {recd}")
        verdict('V6', ang_ok and f['ties'] == 0 and f['rmax'] <= m + 1,
                f"{name}, K = 2^{m}: slots as the arctangent's {'1,000/1,000' if ang_ok else 'NOT ALL'}; ties {f['ties']}; "
                f"most roots for a new middle {f['rmax']} (bound {m + 1})")

say('\nArm G: the gears, errors as slopes')
for key, (pp, ss) in ((('const', 'halve'), (0, '-0.00258988')), (('smooth', 'halve'), (-2, '-1.15467')),
                      (('rough', 'halve'), (1, '-0.518128')), (('smooth', 'reopen'), (0, '-0.0293893')),
                      (('rough', 'reopen'), (1, '-0.517493')), (('rough', 'floor'), (0, '0.206809')), ('floor200', (0, '0.206796'))):
    p, sg = G[key]
    verdict('V7', p == pp and six(sg, ss), f"{key}: whole turns {p:+d}, sigma {mp.nstr(sg, 8)} (predicted {pp:+d}, {ss}); "
            f"writer's translation {mp.nstr(E_of(p, sg), 8)} rad")
verdict('V7', G_roots == 0, f"square roots in the gears: {G_roots}")

say('\nArm D: float64 against the exact cycle')
for m in range(1, 21):
    verdict('V8', W[m]['float_same'] == N, f"whole turn, K = 2^{m}: float64 slots the same at {W[m]['float_same']}/1,000 acts")
for name in ('const', 'smooth', 'rough'):
    same = [Fz[(name, m)]['float_same'] for m in range(1, 21)]
    verdict('V8', all(s == N for s in same), f"fixed thumb, {name}: float64 slots the same at every act for K = 2 to 2^20 "
            f"(least {min(same)}/1,000)")

say('\nVerdicts: ' + '; '.join(f"{k} {'held' if all(v) else 'KILLED'} ({sum(v)}/{len(v)})" for k, v in verdicts.items()))
open(os.path.join(HERE, 'run6.txt'), 'w').write('\n'.join(out) + '\n')
