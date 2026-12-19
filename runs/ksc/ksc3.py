"""KSC run 3 (plans/ksc-plan.md, Y1 to Y6 written before this script): a step that varies.

THP's step at t = 1/100 with its speed a_n varying (smooth: 1/2 + n/4000; rough: 1/2 and 1/4 in blocks of 100), N = 1000.
Kept by the exact record and the steps listed (fractions), Z-fixed's slots (H = 1/128, mpmath at 40 digits) and three
one-bit gears (halving, re-opening, floored at 2^-24; dyadic thumbs, the frame kept as Gaussian integers 2^k - i p).
E = |kept turn| - |whole turn|. Each value is checked to the figures it was predicted to (half a unit of its last digit).
"""
from fractions import Fraction as F
from decimal import Decimal
import mpmath as mp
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

t = F(1, 100)
def pair(a):
    n = 1 + t * t; return (1 - a * a * (1 - t * t) / n, -a * a * 2 * t / n)
plays = {'smooth': lambda n: F(1, 2) + F(n, 4000), 'rough': lambda n: F(1, 2) if ((n - 1) // 100) % 2 == 0 else F(1, 4)}
N = 1000
Y1 = {'smooth': '6.18 5.83 1.08 -0.21 -0.0508 -0.00874 4.53e-4 0.00246 0.00147 6.06e-4 3.1e-4 7.12e-5 -8.67e-5 -2.99e-5 '
                '-2.86e-5 -2.12e-5 -8.67e-6 -2.62e-6 -3.76e-7 -5.01e-7',
      'rough': '-1.53 -1.22 -0.818 0.241 0.096 -0.168 -0.0365 0.0296 0.0212 0.00464 -0.00362 -0.00257 -5.1e-4 -2.48e-4 '
               '-3.79e-4 -1.21e-4 8.42e-6 -5.61e-5 -2.38e-5 -7.71e-6'}
Y2 = {'smooth': '-0.0811 -0.356 -0.858 -1.62 -2.67 -4.06 -5.84 -8.08 -10.9 -14.3',
      'rough': '-0.00518 1.06 1.06 2.13 2.13 3.19 3.19 4.26 4.26 5.33'}
Y3 = {'smooth': '-0.00741 -0.0102 -0.0133 -0.0177 -0.0223 -0.0272 -0.0327 -0.0398 -0.0489 -0.0588',
      'rough': '-0.00418 1.06 1.06 2.13 2.13 3.20 3.20 4.26 4.26 5.33'}
Y4 = {'smooth': Y3['smooth'], 'rough': '-0.00418 0.408 -0.00417 0.408 -0.00417 0.408 -0.00416 0.408 -0.00415 0.408'}
bitsP = {('halve', 'smooth'): 1006, ('halve', 'rough'): 1006, ('reopen', 'smooth'): 18, ('reopen', 'rough'): 202,
         ('floor', 'smooth'): 18, ('floor', 'rough'): 24}
Y5 = {'smooth': (33971, 33743), 'rough': (16288, 15500)}
pred = {'halve': Y2, 'reopen': Y3, 'floor': Y4}
code = {'halve': 'Y2', 'reopen': 'Y3', 'floor': 'Y4'}
calls = {'atan': 0, 'tan': 0}

for name, af in plays.items():
    A = [af(n) for n in range(1, N + 1)]; P = [pair(a) for a in A]; S = [p[1] / p[0] for p in P]
    cum = []; c = mp.mpf(0)
    for s in S: c += 2 * mp.atan(mpf(abs(s))); cum.append(c)
    say(f"\n=== {name}: |s| from {mp.nstr(mpf(min(abs(s) for s in S)), 6)} to {mp.nstr(mpf(max(abs(s) for s in S)), 6)}; "
        f"whole turn {mp.nstr(cum[-1], 10)} rad")

    say('Y1. Z-fixed, H = 1/128, the frame carried step by step')
    H = F(1, 128); y6 = mp.mpf(0)
    for m, p in zip(range(1, 21), Y1[name].split()):
        K = 2 ** m; w = mp.pi / (2 * K); Fr = mp.mpc(1, 0); kept = mp.mpf(0)
        for s in S:
            u = abs(mpf(s)) / mpf(H); j = int(mp.floor(mp.atan(u) / w)); calls['atan'] += 1
            sk = mpf(H) * mp.tan((j + mp.mpf(1) / 2) * w); calls['tan'] += 1
            kept += 2 * mp.atan(sk); Fr = Fr * mp.mpc(1, -sk); Fr /= abs(Fr)
        y6 = max(y6, abs(wrap(-2 * mp.atan2(mp.im(Fr), mp.re(Fr)) - kept)))
        E = kept - cum[-1]
        verdict('Y1', within(E, p), f"K = {K:>7}: E = {mp.nstr(E, 6)} (predicted {p})")
    verdict('Y6', y6 < mp.mpf('1e-30'), f"Z-fixed frame against summed kept steps, all K: {mp.nstr(y6, 3)} rad")

    for kind in ('halve', 'reopen', 'floor'):
        say(f"{code[kind]}. the {kind} gear")
        H = F(1, 128); d = F(1, 256); run = 0; last = 0; lo, hi = F(0), F(1, 64)
        kept = mp.mpf(0); mb = 0; tie = False; Es = []
        fr = (1, 0); fk = 0                       # the frame as a Gaussian integer pair over 2^fk (half-turn pairs)
        for n, s in enumerate(S, 1):
            if kind == 'halve': H = (lo + hi) / 2
            kept += 2 * mp.atan(mpf(H)); tie |= abs(s) == H
            k = H.denominator.bit_length() - 1; q = (H.denominator, -H.numerator)    # 1 - iH, times 2^k
            fr = (fr[0] * q[0] - fr[1] * q[1], fr[0] * q[1] + fr[1] * q[0]); fk += k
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
            mb = max(mb, H.denominator.bit_length() - 1)
            if n % 100 == 0: Es.append(kept - cum[n - 1])
        ok = all(within(e, p) for e, p in zip(Es, pred[kind][name].split()))
        verdict(code[kind], ok and mb == bitsP[(kind, name)],
                f"E at N = 100..1000: {' '.join(mp.nstr(e, 4) for e in Es)}; thumb at most {mb} bits "
                f"(predicted {bitsP[(kind, name)]})")
        sc = max(abs(fr[0]), abs(fr[1])).bit_length()
        ang = -2 * mp.atan2(mp.mpf(fr[1] >> max(0, sc - 200)) if sc > 200 else mp.mpf(fr[1]),
                            mp.mpf(fr[0] >> max(0, sc - 200)) if sc > 200 else mp.mpf(fr[0]))
        dev = abs(wrap(ang - kept))
        verdict('Y6', dev < mp.mpf('1e-30') and not tie,
                f"{kind} frame (integers, {sc} bits a part at N = 1000) against summed kept steps: {mp.nstr(dev, 3)} rad; tie {tie}")
    say('  calls in the gears: none (a comparison of two fractions and a dyadic move each act)')

    say('Y5. what the whole costs')
    E = (F(1), F(0))
    for p in P: E = (E[0] * p[0] - E[1] * p[1], E[0] * p[1] + E[1] * p[0])
    from math import gcd
    den = E[0].denominator * E[1].denominator // gcd(E[0].denominator, E[1].denominator)
    rb = max(int(E[0] * den).bit_length(), den.bit_length()); rb2 = max(rb, abs(int(E[1] * den)).bit_length())
    lb = sum(max(abs(s.numerator).bit_length(), s.denominator.bit_length()) for s in S)
    verdict('Y5', (rb, lb) == Y5[name], f"exact record {rb} bits ({rb2} counting the second part), steps listed {lb} bits "
            f"(predicted {Y5[name]})")
say(f"\ncalls in Z-fixed (2 plays x 20 K x 1,000 steps): {calls}")
say('\nVerdicts: ' + '; '.join(f"{k} {'held' if all(v) else 'KILLED'} ({sum(v)}/{len(v)})" for k, v in verdicts.items()))
open(__file__.replace('ksc3.py', 'run3.txt'), 'w').write('\n'.join(out) + '\n')
