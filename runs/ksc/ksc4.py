"""KSC run 4 (plans/ksc-plan.md, R1 to R7 written before this script): the handover's route and a gear in heat.

The facing's address of u > 0 is a(u) = 2A(u) - 1, its bits the signs of h(u), h(h(u)), ... (h(s) = (s - 1/s)/2), read in
mpmath at L + 80 bits and confirmed at L + 144; a point of finite address by inverse handovers y -> y +- sqrt(y^2 + 1).
Arm R: run 3's plays, fixed thumb H = 1/128, K = 2^m (m = 1..20). Arm G: gears moving the address a.
E = |kept turn| - |whole turn|. Values checked to half a unit of their last digit.
"""
from fractions import Fraction as F
from decimal import Decimal
import mpmath as mp, statistics
mp.mp.dps = 40
out = []; verdicts = {}
def say(s=''):
    print(s, flush=True); out.append(s)
def verdict(code, ok, msg):
    verdicts.setdefault(code, []).append(ok)
    say(f"  {code} {'held' if ok else 'KILLED'}: {msg}")
def mpf(q): return mp.mpf(q.numerator) / q.denominator
def within(v, p):
    d = Decimal(p); tol = Decimal(5) * Decimal(10) ** (d.as_tuple().exponent - 1)
    return abs(mp.mpf(v) - mp.mpf(p)) <= mp.mpf(str(tol))
def wrap(x): return x - 2 * mp.pi * mp.nint(x / (2 * mp.pi))
cnt = {'roots': 0, 'transcendental in reads': 0}

t = F(1, 100); H0 = F(1, 128); N = 1000
def pair(a):
    n = 1 + t * t; return (1 - a * a * (1 - t * t) / n, -a * a * 2 * t / n)
plays = {'smooth': lambda n: F(1, 2) + F(n, 4000), 'rough': lambda n: F(1, 2) if ((n - 1) // 100) % 2 == 0 else F(1, 4),
         'const': lambda n: F(1, 2)}
def steps(name): return [(lambda p: p[1] / p[0])(pair(plays[name](n))) for n in range(1, N + 1)]

def addr1(u, L, extra):
    with mp.workprec(L + extra):
        x = mp.mpf(u.numerator) / u.denominator; bits = 0
        for k in range(L):
            x = (x - 1 / x) / 2; bits = 2 * bits + (1 if x > 0 else 0)
    return bits
unconfirmed = [0]
def addr(u, L):
    b = addr1(u, L, 80)
    if b != addr1(u, L, 144): unconfirmed[0] += 1
    return b
def point(num, L):
    """the point whose facing address is num/2^L, by inverse handovers; roots counted"""
    c = [(num >> (L - 1 - k)) & 1 for k in range(L)]
    while c and c[-1] == 0: c.pop()
    if not c: return mp.mpf(1)
    y = mp.mpf(0)
    for b in reversed([1] + c[:-1]):
        r = mp.sqrt(y * y + 1); cnt['roots'] += 1; y = y + r if b else y - r
    return y

Y1run3 = {'smooth': '6.18 5.83 1.08 -0.21 -0.0508 -0.00874 4.53e-4 0.00246 0.00147 6.06e-4 3.1e-4 7.12e-5 -8.67e-5 -2.99e-5 '
                    '-2.86e-5 -2.12e-5 -8.67e-6 -2.62e-6 -3.76e-7 -5.01e-7',
          'rough': '-1.53 -1.22 -0.818 0.241 0.096 -0.168 -0.0365 0.0296 0.0212 0.00464 -0.00362 -0.00257 -5.1e-4 -2.48e-4 '
                   '-3.79e-4 -1.21e-4 8.42e-6 -5.61e-5 -2.38e-5 -7.71e-6'}
R2p = {'smooth': (42, 55, 63), 'rough': (53, 53.5, 54)}
say('Arm R: the slot by the handover\'s signs, the middle by roots (fixed thumb H = 1/128, K = 2 to 2^20)')
for name in ('smooth', 'rough'):
    S = steps(name); say(f"\n=== {name}")
    us = [abs(s) / H0 for s in S]
    A20 = [addr(u, 20) for u in us]
    same = 0
    for u, b in zip(us, A20):
        for m in range(1, 21):
            jt = int(mp.floor(mp.atan(mpf(u)) / (mp.pi / 2 ** (m + 1))))     # the writer's check
            same += (b >> (20 - m)) == jt
    verdict('R1', same == 20000, f"slots equal to the arctangent's: {same} of 20,000; reads used no call and no root")
    depth = []; fmis = 0
    for u in us:
        ex = addr(u, 64); x = float(u); fb = 0; d = 64
        for k in range(64):
            x = (x - 1 / x) / 2; fb = 2 * fb + (1 if x > 0 else 0)
            if fb != (ex >> (63 - k)): d = k; break
        depth.append(d); fmis += d < 20
    st = (min(depth), statistics.median(depth), max(depth))
    verdict('R2', fmis == 0 and st == R2p[name], f"float64 agrees for the first {st[0]} to {st[2]} bits (median {st[1]}); "
            f"misreads to K = 2^20: {fmis}")
    r0 = cnt['roots']; dev = mp.mpf(0); okE = True; okR = True; y7 = mp.mpf(0)
    whole = sum(2 * mp.atan(mpf(abs(s))) for s in S)
    for m, p in zip(range(1, 21), Y1run3[name].split()):
        K = 2 ** m; kept_r = mp.mpf(0); kept_t = mp.mpf(0); Fr = mp.mpc(1, 0); cache = {}
        for b in A20:
            j = b >> (20 - m)
            if j not in cache:
                c0 = cnt['roots']; pm = point(2 * j + 1, m + 1); cache[j] = (pm, cnt['roots'] - c0)
            else:
                cnt['roots'] += cache[j][1]                          # a root paid every act, as the write does
            pm = cache[j][0]; q = mp.tan((j + mp.mpf(1) / 2) * mp.pi / (2 * K))
            dev = max(dev, abs(pm / q - 1))
            sk = mpf(H0) * pm; kept_r += 2 * mp.atan(sk); kept_t += 2 * mp.atan(mpf(H0) * q)
            Fr = Fr * mp.mpc(1, -sk); Fr /= abs(Fr)
        y7 = max(y7, abs(wrap(-2 * mp.atan2(mp.im(Fr), mp.re(Fr)) - kept_r)))
        E = kept_r - whole
        okE &= abs(kept_r - kept_t) < mp.mpf('1e-30') and within(E, p)
    roots = cnt['roots'] - r0
    verdict('R3', dev < mp.mpf('1e-35') and okE and roots == 230000,
            f"middles by roots against tan: {mp.nstr(dev, 3)} relative; run 3's Y1 errors reproduced to 1e-30 at all 20 K: "
            f"{okE}; roots {roots}")
    verdict('R7', y7 < mp.mpf('1e-30'), f"arm R frames against summed kept steps: {mp.nstr(y7, 3)} rad")

say('\nArm G: gears moving the facing address a')
P = {('const', 'halve'): ('0.002293768066 -0.007103302224 -0.007116084781', 1000, 500500),
     ('smooth', 'reopen'): ('-0.007676 -0.01068 -0.01417 -0.01801 -0.02214 -0.02655 -0.03171 -0.03851 -0.04628 -0.05606', 13, 10467),
     ('smooth', 'floor24'): ('-0.007676 -0.01068 -0.01417 -0.01801 -0.02214 -0.02655 -0.03171 -0.03851 -0.04628 -0.05606', 13, 10467),
     ('smooth', 'floor18'): ('-0.007676 -0.01068 -0.01417 -0.01801 -0.02214 -0.02655 -0.03171 -0.03851 -0.04628 -0.05606', 13, 10467),
     ('rough', 'reopen'): ('-0.005201 1.061 1.061 2.128 2.128 3.194 3.194 4.261 4.261 5.327', 184, 111362),
     ('rough', 'floor24'): ('-0.005201 0.5922 -0.01742 0.5800 -0.02964 0.5678 -0.04185 0.5556 -0.05407 0.5433', 24, 19937),
     ('rough', 'floor18'): ('-0.005206 0.4003 -0.01743 0.3881 -0.02965 0.3758 -0.04187 0.3636 -0.05410 0.3514', 18, 17303)}
code = {'halve': 'R4', 'reopen': 'R5', 'floor24': 'R6', 'floor18': 'R6'}
for (name, kind), (pv, bitsP, rootsP) in P.items():
    S = steps(name); whole = []; c = mp.mpf(0)
    for s in S: c += 2 * mp.atan(mpf(abs(s))); whole.append(c)
    a = F(1, 2); d = F(1, 4); lo, hi = F(0), F(1); run = 0; last = 0; kept = mp.mpf(0); Fr = mp.mpc(1, 0)
    Es = {}; mb = 0; tie = 0; r0 = cnt['roots']; u0 = unconfirmed[0]
    for n, s in enumerate(S, 1):
        if kind == 'halve': a = (lo + hi) / 2
        L = a.denominator.bit_length() - 1
        T = point(a.numerator, L) if L > 0 else mp.mpf(1)
        sk = mpf(H0) * T; kept += 2 * mp.atan(sk); Fr = Fr * mp.mpc(1, -sk); Fr /= abs(Fr)
        u = abs(s) / H0
        tie += (u == 1 and a == F(1, 2))
        b = 1 if (L == 0 or addr(u, L) >= a.numerator) else -1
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
        mb = max(mb, a.denominator.bit_length() - 1)
        Es[n] = kept - whole[n - 1]
    roots = cnt['roots'] - r0
    if kind == 'halve':
        pl = pv.split()
        ok = abs(Es[1] - mp.mpf(pl[0])) <= mp.mpf('5e-13') and abs(Es[10] - mp.mpf(pl[1])) <= mp.mpf('5e-13') \
            and all(abs(Es[n] - mp.mpf(pl[2])) <= mp.mpf('1e-12') for n in [60] + list(range(100, 1001, 100)))
        shown = f"N = 1: {mp.nstr(Es[1], 13)}; 10: {mp.nstr(Es[10], 13)}; 60: {mp.nstr(Es[60], 13)}; 1000: {mp.nstr(Es[1000], 13)}"
    else:
        vals = [Es[n] for n in range(100, 1001, 100)]
        ok = all(within(v, p) for v, p in zip(vals, pv.split()))
        shown = 'N = 100..1000: ' + ' '.join(mp.nstr(v, 5) for v in vals)
    verdict(code[kind], ok and mb == bitsP and roots == rootsP,
            f"{name}, {kind}: {shown}; address at most {mb} bits (predicted {bitsP}); roots {roots} (predicted {rootsP})")
    y7 = abs(wrap(-2 * mp.atan2(mp.im(Fr), mp.re(Fr)) - kept))
    verdict('R7', y7 < mp.mpf('1e-30') and tie == 0 and unconfirmed[0] == u0,
            f"{name}, {kind}: frame against summed kept steps {mp.nstr(y7, 3)} rad; ties {tie}; reads unconfirmed {unconfirmed[0] - u0}")
say(f"\nall reads by signs confirmed at 64 more bits: {unconfirmed[0] == 0}; no transcendental call in any read")
say('\nVerdicts: ' + '; '.join(f"{k} {'held' if all(v) else 'KILLED'} ({sum(v)}/{len(v)})" for k, v in verdicts.items()))
open(__file__.replace('ksc4.py', 'run4.txt'), 'w').write('\n'.join(out) + '\n')
