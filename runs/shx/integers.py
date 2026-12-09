"""SHX X3: chains of small-integer turns (a_i from +-1, +-2, +-3), from s0 = 0, the pair (1, 0).
exact : Python integers (Gaussian integers h + iv times 1 + ia), powers of two divided out
pair  : float64 pair, the same turn, powers of two divided out exactly (frexp/ldexp)
angle : float64 theta = atan(0) + sum atan(a_i), s = tan(theta) (wrapped by float pi)
Measured while the exact integers stay below 2^53."""
import math, random
from fractions import Fraction as F
random.seed(20261209)
CH = 10000
chain_exact = 0; chain_n = 0; hit_vals = {}
pair_bad = 0; ang_exact = 0; ang_total = 0; steps_total = 0; frac_agree = True
for _ in range(CH):
    H, V = 1, 0; h, v = 1.0, 0.0; th = 0.0
    for _k in range(60):
        a = random.choice((-3, -2, -1, 1, 2, 3))
        H, V = H - a * V, V + a * H
        # the integers the float turn makes, before the powers of two are taken out (the first run tested after:
        # a check bug, integers-first-run.txt)
        if max(abs(H), abs(V)) >= 2**53: break
        while H % 2 == 0 and V % 2 == 0: H //= 2; V //= 2
        h, v = h - a * v, v + a * h
        m, ex = math.frexp(max(abs(h), abs(v)))
        while (h / 2).is_integer() and (v / 2).is_integer() and max(abs(h), abs(v)) > 1: h /= 2; v /= 2
        th += math.atan(a)
        if th > math.pi / 2: th -= math.pi
        elif th <= -math.pi / 2: th += math.pi
        steps_total += 1
        exact = F(V, H) if H != 0 else None
        if exact is None: continue
        if F(v) / F(h) != exact or (h, v) != (float(H), float(V)): pair_bad += 1
        ang_total += 1
        ang_exact += (F(math.tan(th)) == exact)
        last = (F(math.tan(th)) == exact, exact)
    chain_exact += last[0]; chain_n += 1
    if last[0]: hit_vals[last[1]] = hit_vals.get(last[1], 0) + 1
        # exact fractions: tangent addition in Fraction, from the chain's own slope
    # a separate check that Fraction tangent addition agrees with the pair over a whole chain
print(f'chains {CH}, turns measured {steps_total} (each while the integers stayed below 2^53)')
print(f'pair: turns with any error: {pair_bad}')
print(f'angle: turns where tan(theta) equals the exact slope: {ang_exact} of {ang_total} ({100*ang_exact/ang_total:.3f}%)')
print(f'angle: chains exact at their last measured turn: {chain_exact} of {chain_n} ({100*chain_exact/chain_n:.2f}%)')
print('  the slopes those chains ended on (most common):', sorted(hit_vals.items(), key=lambda x: -x[1])[:6])
# exact fractions against the pair, by tangent addition s -> (s + a)/(1 - a s), on 2000 chains
random.seed(7); agree = 0; n = 0
for _ in range(2000):
    s = F(0); H, V = 1, 0
    for _k in range(25):
        a = random.choice((-3, -2, -1, 1, 2, 3))
        H, V = H - a * V, V + a * H
        if 1 - a * s == 0: s = None; break
        s = (s + a) / (1 - a * s)
        n += 1; agree += (H != 0 and F(V, H) == s)
    # a chain hitting the horizon (h = 0) leaves Fraction with no value; the pair carries on
print(f'fractions vs the integer pair: {agree} of {n} turns agree (a chain stops at the horizon, where s has no value)')
x3 = pair_bad == 0 and chain_exact / chain_n <= 0.01
print('X3:', 'not killed' if x3 else 'KILLED')
