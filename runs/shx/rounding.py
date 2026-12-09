"""SHX Part 2: rounding. Three routes over the same chain of turns:
  pair  : float64 held pair (h, v) -> (h - a v, v + a h), rescaled by exact powers of two, divided once at the end
  angle : float64 theta = atan(s0) + sum atan(a_i), kept in (-pi/2, pi/2] by subtracting float pi, s = tan(theta)
  ref   : the pair in long double (64-bit significand), checked against mpmath at 60 digits on the shorter chains.
Chains: a_i standard-Cauchy float64 slopes; the last turn is chosen from the reference so the chain ends in the bin asked
(home |s| < 0.01, corner 0.1 to 10, horizon > 100), then rounded to float64 and used by all three routes."""
import sys, numpy as np, mpmath as mp
from fractions import Fraction as F
rng = np.random.default_rng(20261209)
LD = np.longdouble
assert np.finfo(LD).nmant >= 63, 'needs an 80-bit long double'

def pow2_rescale(h, v):
    m = np.maximum(np.abs(h), np.abs(v))
    _, ex = np.frexp(m.astype(np.float64))
    return np.ldexp(h, -ex), np.ldexp(v, -ex)   # exact

BINS = {'home': (-4, -2.5), 'corner': (-1, 1), 'horizon': (2.5, 4)}  # log10|s| target range
def run(N, per_bin):
    out = {}
    for name, (lo, hi) in BINS.items():
        M = per_bin
        a = rng.standard_cauchy((N - 1, M))
        h, v = np.ones(M), np.zeros(M)                 # s0 = 0, the look
        hl, vl = np.ones(M, LD), np.zeros(M, LD)
        th = np.zeros(M); calls = 1                    # atan(s0)
        for i in range(N - 1):
            ai = a[i]; ail = ai.astype(LD)
            h, v = h - ai * v, v + ai * h
            hl, vl = hl - ail * vl, vl + ail * hl
            th = th + np.arctan(ai); calls += 1
            th = np.where(th > np.pi / 2, th - np.pi, np.where(th <= -np.pi / 2, th + np.pi, th))
            if i % 8 == 7:
                h, v = pow2_rescale(h, v); hl, vl = pow2_rescale(hl, vl)
        # the last turn: aim the reference at a target slope in the bin
        target = rng.choice([-1, 1], M) * 10 ** rng.uniform(lo, hi, M)
        sref = (vl / hl)
        aN = ((LD(1) * target - sref) / (1 + target * sref)).astype(np.float64)
        aNl = aN.astype(LD)
        h, v = h - aN * v, v + aN * h
        hl, vl = hl - aNl * vl, vl + aNl * hl
        th = th + np.arctan(aN); calls += 1
        th = np.where(th > np.pi / 2, th - np.pi, np.where(th <= -np.pi / 2, th + np.pi, th))
        s_pair = v / h; s_ang = np.tan(th); calls += 1; s_ref = vl / hl
        e_pair = np.abs((s_pair - s_ref) / s_ref).astype(np.float64)
        e_ang = np.abs((s_ang - s_ref) / s_ref).astype(np.float64)
        out[name] = (np.median(e_pair), np.median(e_ang), np.median(np.abs(s_ref).astype(float)))
    return out, calls

# reference check: long double pair against mpmath at 60 digits, on a few chains of 10^3 and 10^4
mp.mp.dps = 60
def mp_check(N, M=4):
    worst = 0
    for _ in range(M):
        a = rng.standard_cauchy(N)
        h, v = mp.mpf(1), mp.mpf(0); hl, vl = LD(1), LD(0)
        for ai in a:
            h, v = h - mp.mpf(ai) * v, v + mp.mpf(ai) * h
            hl, vl = hl - LD(ai) * vl, vl + LD(ai) * hl
            m = max(abs(h), abs(v)); h, v = h / m, v / m
            ml = max(abs(hl), abs(vl)); _, ex = np.frexp(float(ml)); hl, vl = np.ldexp(hl, -ex), np.ldexp(vl, -ex)
        sm = v / h   # the long double read exactly into mpmath through its shortest decimal
        worst = max(worst, float(abs((mp.mpf(str(np.format_float_scientific(vl, unique=True))) / mp.mpf(str(np.format_float_scientific(hl, unique=True))) - sm) / sm)))
    return worst

print('reference check (long double pair vs mpmath 60 digits, worst relative slope error):')
for N in (10**3, 10**4):
    print(f'  N = {N:>6}: {mp_check(N):.2e}')
print()
print(f'{"N":>8} {"bin":>8} {"median |s|":>11} {"pair err":>10} {"angle err":>10} {"ratio":>7}')
x2 = True; worse_at_ends = True; rows = {}
for N, M in ((10**3, 200), (10**4, 200), (10**5, 100), (10**6, 40)):
    out, calls = run(N, M)
    for name in BINS:
        ep, ea, ms = out[name]
        ratio = max(ep, ea) / max(min(ep, ea), 1e-300)
        x2 &= ratio <= 3
        rows[(N, name)] = (ep, ea)
        print(f'{N:>8} {name:>8} {ms:>11.3g} {ep:>10.2e} {ea:>10.2e} {ea/ep:>7.2f}')
    for k in (0, 1):
        worse_at_ends &= rows[(N, 'home')][k] > rows[(N, 'corner')][k] and rows[(N, 'horizon')][k] > rows[(N, 'corner')][k]
    print(f'{"":>8} transcendental calls: pair 0, angle {calls} (N + 2 = {N + 2})')
    sys.stdout.flush()
print()
print('X2 within a factor of 3 in every bin at every N:', 'not killed' if x2 else 'KILLED')
print('X2 both worse at home and at the horizon than at the corner:', 'not killed' if worse_at_ends else 'KILLED')
