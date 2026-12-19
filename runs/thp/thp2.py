"""THP run 2 (plans/thp-plan.md, Q1 to Q4 written before this script): P4's series with a band scaled to the next term,
at speeds and steps not used in run 1; the t^6 term new; the slope route's identity at the fresh inputs."""
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps = 80
out = []; verdicts = {}
def say(s=''):
    print(s); out.append(s)
def verdict(code, ok, msg):
    verdicts.setdefault(code, []).append(ok)
    say(f"  {code} {'held' if ok else 'KILLED'}: {msg}")

def coeffs(g):
    c2 = -g * (g + 1) / 3
    c4 = g * (g + 1) * (9 * g ** 2 + 4) / 45
    c6 = -g * (g + 1) * (135 * g ** 4 + 72 * g ** 2 + 44) / 945
    return c2, c4, c6

As = [F(1, 20), F(1, 4), F(3, 4), F(19, 20), F(99, 100)]
Ts = [mp.mpf('1e-4'), mp.mpf('1e-5')]
say('THP run 2: the angle route\'s series against the slope route\'s exact ratio; mpmath at 80 digits')
for a in As:
    A = mp.mpf(a.numerator) / a.denominator; g = (1 + A * A) / (1 - A * A); c2, c4, c6 = coeffs(g)
    say(f"\na = {a}, gamma = {mp.nstr(g, 8)}: c2 = {mp.nstr(c2, 10)}, c4 = {mp.nstr(c4, 10)}, c6 = {mp.nstr(c6, 10)}")
    for t in Ts:
        # the angle route: the leftover's angle and the velocity's turn, each by an arctangent
        R = (1 - g) / (1 + g * t * t)
        Om = 2 * mp.atan(R * t); de = 2 * mp.atan(t)
        dep = ((Om / de) / (1 - g) - 1) / t ** 2
        e2 = abs(dep - c2); b2 = 2 * abs(c4) * t ** 2
        verdict('Q1', e2 <= b2, f"t = {mp.nstr(t, 2)}: |dep - c2| = {mp.nstr(e2, 4)} <= 2|c4|t^2 = {mp.nstr(b2, 4)}")
        d4 = (dep - c2) / t ** 2
        e4 = abs(d4 - c4); b4 = 2 * abs(c6) * t ** 2
        verdict('Q2', e4 <= b4, f"t = {mp.nstr(t, 2)}: t^4 estimate {mp.nstr(d4, 12)}, |gap| {mp.nstr(e4, 4)} <= {mp.nstr(b4, 4)}")
        if t == Ts[1]:
            d6 = (d4 - c4) / t ** 2; rel = abs(d6 / c6 - 1)
            verdict('Q3', rel < mp.mpf('1e-3'), f"t^6 estimate {mp.nstr(d6, 12)} against c6, relative {mp.nstr(rel, 4)}")

say('\nQ4. The slope route at the fresh inputs, in fractions')
n = ok = 0
for a in As:
    g = (1 + a * a) / (1 - a * a)
    for t in (F(1, 10 ** 4), F(1, 10 ** 5)):
        w = (1 - t * t, 2 * t)                     # (1 + it)^2
        n2 = 1 + t * t
        al = (1 - a * a * w[0] / n2, -a * a * w[1] / n2)   # 1 - a^2 (1 + it)^2/(1 + t^2)
        n += 1; ok += (al[1] / al[0]) / t == (1 - g) / (1 + g * t * t)
verdict('Q4', ok == n, f"tan(Omega/2)/t = (1 - gamma)/(1 + gamma t^2) exactly in {ok}/{n}")

say('\nVerdicts: ' + '; '.join(f"{k} {'held' if all(v) else 'KILLED'} ({sum(v)}/{len(v)})" for k, v in verdicts.items()))
open(__file__.replace('thp2.py', 'run2.txt'), 'w').write('\n'.join(out) + '\n')
