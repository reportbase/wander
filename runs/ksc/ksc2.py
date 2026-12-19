"""KSC run 2 (plans/ksc-plan.md, Z1 to Z4 written before this script): the slots placed by a thumb at the step's scale.

Each act takes the kept frame as its pivot; the step's leftover relative to it is THP's pair alpha (half-turn slope
s1 = -40/6001, the same every step). The read is laid in the step's facing on u = |s|/H.
Z-fixed: H = 1/128, K equal-heat slots of width pi/2K in arctan u; the slot's middle kept; frame turned by the pair of
  half-turn slope -H u_mid. mpmath at 40 digits; calls counted.
Z-geared: K = 2, H the midpoint of an interval from [0, 1/64]; the bit (|s1| above or below H) keeps the half holding
  |s1|; the kept step is the thumb; the frame kept as the product of the full-turn pairs (1 - i H_n)^2, in fractions.
Errors: Z-fixed |N Omega_1 - kept|; Z-geared signed, |kept| - N|Omega_1|, as the plan's numbers were worked.
"""
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps = 40
out = []; verdicts = {}
def say(s=''):
    print(s); out.append(s)
def verdict(code, ok, msg):
    verdicts.setdefault(code, []).append(ok)
    say(f"  {code} {'held' if ok else 'KILLED'}: {msg}")
def mpf(q): return mp.mpf(q.numerator) / q.denominator

a, t = F(1, 2), F(1, 100)
n_ = 1 + t * t
al = (1 - a * a * (1 - t * t) / n_, -a * a * 2 * t / n_)
s1 = al[1] / al[0]
O1 = 2 * mp.atan2(mpf(al[1]), mpf(al[0]))
alm = mp.mpc(mpf(al[0]), mpf(al[1]))
say(f"KSC run 2: step pair {al[0]} + ({al[1]}) i; half-turn slope s1 = {s1}; Omega_1 = {mp.nstr(O1, 20)}")
marks = (10, 100, 1000)

say('\nZ1, Z2. Z-fixed: H = 1/128, K = 2^m, m = 1 to 20, the cycle run step by step to N = 1,000')
H = F(1, 128); say(f"  u1 = |s1|/H = {mp.nstr(mpf(abs(s1) / H), 10)}; arctan u1 = {mp.nstr(mp.atan(mpf(abs(s1) / H)), 10)}")
run1 = [13.3309] * 7 + [11.2128, 1.05907, 1.05907, 1.05907, 0.474913, 0.292077, 0.0914178, 0.0914178,
                        0.00445596, 0.00445596, 0.00445596, 0.00445596, 0.00153615]
pred = [6.86, 2.89, 0.508, 0.831, 0.147, 0.184, 0.0192, 0.0637, 0.0222, 0.00147, 0.00888, 0.00371, 0.00112,
        1.74e-4, 4.73e-4, 1.49e-4, 1.23e-5, 6.86e-5, 2.81e-5, 7.90e-6]
calls = {'atan': 0, 'tan': 0}
def fixed(K, N):
    w = mp.pi / (2 * K); Fr = mp.mpc(1, 0); rec = {}; keep = None
    for n in range(1, N + 1):
        z = alm                                     # the leftover relative to the pivot (the kept frame)
        s = mp.im(z) / mp.re(z)
        u = abs(s) / mpf(H)
        j = int(mp.floor(mp.atan(u) / w)); calls['atan'] += 1
        um = mp.tan((j + mp.mpf(1) / 2) * w); calls['tan'] += 1
        sk = mp.sign(s) * mpf(H) * um
        Fr = Fr * mp.mpc(1, sk); Fr /= abs(Fr)
        keep = 2 * mp.atan(sk)
        if n in marks: rec[n] = (2 * mp.atan2(mp.im(Fr), mp.re(Fr)), j, um)
    return rec, keep
for m in range(1, 21):
    K = 2 ** m; rec, keep = fixed(K, 1000)
    ok1 = keep != 0
    for N in marks:
        kt = rec[N][0]; kt += 4 * mp.pi * mp.nint((N * keep - kt) / (4 * mp.pi))
        ok1 &= abs(kt / (N * keep) - 1) < mp.mpf('1e-30')
    err = abs(1000 * O1 - 1000 * keep)
    e3 = float(mp.nstr(err, 3)); ok2 = e3 == pred[m - 1] and float(err) < run1[m - 1]
    say(f"  K = {K:>7}: slot {rec[1000][1]:>7}, u_mid {mp.nstr(rec[1000][2], 8):>11}; kept turn {mp.nstr(keep, 10):>14}; "
        f"error at N = 1000 {mp.nstr(err, 6):>12} rad (run 1: {run1[m - 1]})")
    verdict('Z1', ok1, f"K = {K}: kept turn nonzero, cycle = N x kept turn to 1e-30 at N = 10, 100, 1000")
    verdict('Z2', ok2, f"K = {K}: error {mp.nstr(err, 3)} (predicted {pred[m - 1]}), below run 1's")
say(f"  calls in Z-fixed (20 K x 1,000 steps): {calls}")

say('\nZ3, Z4. Z-geared: K = 2, the thumb halved toward the step, fractions to N = 1,000, the turn to N = 10,000')
lo, hi = F(0), F(1, 64); P = (F(1), F(0)); S = mp.mpf(0); ok4 = True; signed = {}; tie = False; marks3 = (1, 10, 60, 1000, 10000)
Hs = []
for n in range(1, 10001):
    Hn = (lo + hi) / 2; Hs.append(Hn)
    ok4 &= Hn.denominator == 2 ** (n + 6)
    tie |= Hn == abs(s1)
    if abs(s1) > Hn: lo = Hn
    else: hi = Hn
    S += 2 * mp.atan(mpf(Hn))                         # the writer's check of the kept turn's size
    if n <= 1000:
        q = (1 - Hn * Hn, -2 * Hn)                       # the full-turn pair (1 - i H)^2
        P = (P[0] * q[0] - P[1] * q[1], P[0] * q[1] + P[1] * q[0])
        if n == 1000: P1000 = P
    signed[n] = S - n * abs(O1)
    if n == 1000: S1000 = S
pred3 = {1: mp.mpf('0.00229377'), 10: mp.mpf('-0.00516769'), 60: mp.mpf('-0.0051797408136'),
         1000: mp.mpf('-0.0051797408136'), 10000: mp.mpf('-0.0051797408136')}
for N in marks3:
    say(f"  N = {N:>5}: thumb {mp.nstr(mpf(Hs[N - 1]), 12)}; signed error {mp.nstr(signed[N], 14)} rad")
tol = {1: mp.mpf('5e-9'), 10: mp.mpf('5e-9')}
ok3 = all(abs(signed[N] - pred3[N]) <= tol.get(N, mp.mpf('1e-12')) for N in marks3) and abs(signed[1000] - signed[10000]) <= mp.mpf('1e-12')
flat = max(abs(signed[N] - signed[10000]) for N in range(60, 10001))
verdict('Z3', ok3, f"N = 1, 10 to their 6 figures; N = 60, 1000, 10000 within 1e-12 of -0.0051797408136; "
        f"|E(1000) - E(10000)| = {mp.nstr(abs(signed[1000] - signed[10000]), 3)}; largest spread over N = 60 to 10,000 {mp.nstr(flat, 3)}")
# the fraction product's turn agrees with the sum of the kept steps
argP = mp.atan2(mpf(P1000[1]), mpf(P1000[0]))
dd = (-S1000) - argP; dd -= 2 * mp.pi * mp.nint(dd / (2 * mp.pi))
say(f"  frame in fractions at N = 1,000: turn agrees with the summed kept steps to {mp.nstr(abs(dd), 3)} rad; "
    f"pair denominator {P1000[0].denominator.bit_length()} bits")
verdict('Z4', ok4 and not tie, f"thumb denominator 2^(n + 6) at every step to 10,000 ({Hs[999].denominator.bit_length() - 1} bits at N = 1000); no tie")
say('  calls in Z-geared: none (each read a comparison of two fractions, each write a halving)')

say('\nVerdicts: ' + '; '.join(f"{k} {'held' if all(v) else 'KILLED'} ({sum(v)}/{len(v)})" for k, v in verdicts.items()))
open(__file__.replace('ksc2.py', 'run2.txt'), 'w').write('\n'.join(out) + '\n')
