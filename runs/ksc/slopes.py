"""KSC's errors restated as leftover slopes (Tom, 19 Dec 2026: "why arctangent that make me uncomfortable", then "yes,
correct the records and restate the errors as slopes").

Every frame is a pair. The whole (the exact record, the step pairs multiplied in) and the kept frame (each act's kept pair
multiplied in) are carried side by side; their leftover is Q = whole x conj(kept). Its half-turn slope sigma = Im Q / Re Q
is the error read as a slope, and p counts the times Q has passed the vertical (Re Q = 0), upward or downward: the whole
turns of the leftover, a count. So an error is (p, sigma): p whole turns and a slope. No angle and no arctangent anywhere in
this arithmetic; square roots only where the kept middle is a root (the slots' middles, the heat gear's thumb), built by
inverse handovers as in run 4. The radians each run recorded are given beside it as the writer's translation,
E = 2 p pi + 2 arctan(sigma), computed once at the end only to tie each line to the number already recorded.
"""
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps = 50
out = []
def say(s=''):
    print(s, flush=True); out.append(s)
def mpf(q): return mp.mpf(q.numerator) / q.denominator
t = F(1, 100); H0 = F(1, 128); N = 1000
def pair(a):
    n = 1 + t * t; return (1 - a * a * (1 - t * t) / n, -a * a * 2 * t / n)
plays = {'const': lambda n: F(1, 2), 'smooth': lambda n: F(1, 2) + F(n, 4000),
         'rough': lambda n: F(1, 2) if ((n - 1) // 100) % 2 == 0 else F(1, 4)}
def stepslopes(name): return [(lambda p: p[1] / p[0])(pair(plays[name](n))) for n in range(1, N + 1)]

def inv(bits):
    """the slope whose handover signs are bits (then 1, then the end at 0), by inverse handovers: roots only"""
    y = mp.mpf(0)
    for b in reversed(bits):
        r = mp.sqrt(y * y + 1); y = y + r if b else y - r
    return y
def facing_point(num, L):
    c = [(num >> (L - 1 - k)) & 1 for k in range(L)]
    while c and c[-1] == 0: c.pop()
    return mp.mpf(1) if not c else inv([1] + c[:-1])
def full_point(A):
    """slope at full-line heat address A (dyadic, 0 < A < 1): the bits of A, the last 1 the end"""
    L = A.denominator.bit_length() - 1; num = A.numerator
    c = [(num >> (L - 1 - k)) & 1 for k in range(L)]
    while c and c[-1] == 0: c.pop()
    return inv(c[:-1])

class Leftover:
    def __init__(s): s.Q = mp.mpc(1, 0); s.p = 0
    def step(s, whole_slope, kept_slope):
        """the step's whole pair (1 + i w) times the conjugate of its kept pair (1 + i k)"""
        new = s.Q * mp.mpc(1, whole_slope) * mp.mpc(1, -kept_slope)
        new /= max(abs(mp.re(new)), abs(mp.im(new)))          # rescaled; no root
        if (mp.re(new) > 0) != (mp.re(s.Q) > 0):              # passed the vertical
            s.p += 1 if (mp.im(new) > 0) != (mp.re(new) > 0) else -1
        s.Q = new
    def read(s): return s.p, mp.im(s.Q) / mp.re(s.Q)
def show(label, L, recorded):
    p, sg = L.read()
    E = 2 * p * mp.pi + 2 * mp.atan(sg)                       # writer's translation, once
    say(f"  {label}: whole turns {p:+d}, leftover slope sigma = {mp.nstr(sg, 6)}   [writer's translation {mp.nstr(E, 6)} rad; "
        f"recorded {recorded}]")
    return E

# run 1: the slot write round the whole turn; the kept step's half-turn slope is the slot step n_K pi/K, by inverse handovers
say('Run 1 (slots round the whole turn), N = 1,000')
S = stepslopes('const')
for m, rec in ((2, '13.3309'), (7, '13.3309'), (8, '11.2128'), (9, '1.05907'), (16, '0.00445596'), (20, '0.00153615')):
    K = 2 ** m
    # n_K = round(Omega_1 K / 2 pi) was found in run 1 by the angle; here it is the slot the step's own signs give:
    # the step's half-turn slope s1 lies in the full-line slot of width 1/K about home, nearest middle at n_K/K of a half turn
    A = None
    # the nearest dyadic address to the step's own address, from its signs (no call)
    s1 = S[0]; bits = []; x = mpf(s1)
    with mp.workprec(m + 120):
        x = mp.mpf(s1.numerator) / s1.denominator
        for k in range(m + 40):
            bits.append(1 if x > 0 else 0); x = (x - 1 / x) / 2
    a = sum(b * F(1, 2 ** (k + 1)) for k, b in enumerate(bits))      # address to m + 40 bits
    nK = round((a - F(1, 2)) * K)                                      # nearest whole slot step, in K-ths of a half turn
    ks = mp.mpf(0) if nK == 0 else full_point(F(1, 2) + F(nK, K))
    L = Leftover()
    for s in S: L.step(mpf(s), ks)
    show(f"K = {K:>7} (n_K = {nK})", L, '|E| ' + rec)

def zfixed(name, m):
    K = 2 ** m; L = Leftover(); cache = {}
    for s in stepslopes(name):
        u = abs(s) / H0
        with mp.workprec(m + 80):
            x = mp.mpf(u.numerator) / u.denominator; j = 0
            for k in range(m):
                x = (x - 1 / x) / 2; j = 2 * j + (1 if x > 0 else 0)
        if j not in cache: cache[j] = facing_point(2 * j + 1, m + 1)
        L.step(mpf(s), -mpf(H0) * cache[j])
    return L
say('\nRun 2, Z-fixed (H = 1/128), N = 1,000')
for m, rec in ((1, '-6.86'), (7, '-0.0192'), (14, '-1.74e-4'), (20, '-7.90e-6')):
    show(f"K = {2 ** m:>7}", zfixed('const', m), f"|E| {rec[1:]}")
def slope_gear(name, kind, n_stop):
    H = F(1, 128); d = F(1, 256); run = 0; last = 0; lo, hi = F(0), F(1, 64); L = Leftover(); res = {}
    for n, s in enumerate(stepslopes(name), 1):
        if kind == 'halve': H = (lo + hi) / 2
        L.step(mpf(s), -mpf(H))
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
        if n in n_stop: res[n] = (L.p, L.Q)
    return L, res
say('\nRun 2, Z-geared (halving), N = 1,000')
L, _ = slope_gear('const', 'halve', ()); show('halving', L, '-0.0051797408136')
say('\nRun 3, N = 1,000')
for name, rec in (('smooth', '-5.01e-7'), ('rough', '-7.71e-6')):
    show(f"{name}, Z-fixed K = 2^20", zfixed(name, 20), rec)
for name, kind, rec in (('smooth', 'halve', '-14.28'), ('rough', 'halve', '5.327'), ('smooth', 'reopen', '-0.05876'),
                        ('rough', 'reopen', '5.328'), ('rough', 'floor', '0.4079')):
    L, res = slope_gear(name, kind, (200,))
    show(f"{name}, {kind}", L, rec)
    if name == 'rough' and kind == 'floor':
        p, Q = res[200]; say(f"    at N = 200 (after the first jump): whole turns {p:+d}, sigma = {mp.nstr(mp.im(Q) / mp.re(Q), 6)}  [recorded 0.4078]")
def heat_gear(name, kind):
    a = F(1, 2); d = F(1, 4); lo, hi = F(0), F(1); run = 0; last = 0; L = Leftover()
    for n, s in enumerate(stepslopes(name), 1):
        if kind == 'halve': a = (lo + hi) / 2
        Lb = a.denominator.bit_length() - 1
        T = facing_point(a.numerator, Lb) if Lb > 0 else mp.mpf(1)
        L.step(mpf(s), -mpf(H0) * T)
        u = abs(s) / H0
        if Lb == 0: b = 1
        else:
            with mp.workprec(Lb + 80):
                x = mp.mpf(u.numerator) / u.denominator; au = 0
                for k in range(Lb):
                    x = (x - 1 / x) / 2; au = 2 * au + (1 if x > 0 else 0)
            b = 1 if au >= a.numerator else -1
        if kind == 'halve':
            if b > 0: lo = a
            else: hi = a
        else:
            run = run + 1 if b == last else 1
            if last != 0 and b != last: d /= 2
            elif run >= 3: d *= 2; run = 0
            if kind == 'floor24': d = max(d, F(1, 2 ** 24))
            if kind == 'floor18': d = max(d, F(1, 2 ** 18))
            a = a + b * d; last = b
            a = min(max(a, F(1, 2 ** 40)), 1 - F(1, 2 ** 40))
    return L
say('\nRun 4, gears in heat, N = 1,000')
for name, kind, rec in (('const', 'halve', '-0.007116084781'), ('smooth', 'reopen', '-0.05606'),
                        ('rough', 'floor24', '0.5433'), ('rough', 'floor18', '0.3514')):
    show(f"{name}, {kind}", heat_gear(name, kind), rec)
open(__file__.replace('slopes.py', 'slopes.txt'), 'w').write('\n'.join(out) + '\n')
