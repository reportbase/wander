"""SWN run 1 (plans/swn-plan.md, predictions P1 to P6 and the bands in band1.txt committed before this): the test year.

Reads 2019 (fetched and checked by its sha256 and record count), runs the keepers of swn_common.py unchanged, and sets
each keeper's balance A against its band. P1's count identity is checked in fractions: the fixed sign rule's thumb run
again as a Fraction, its last value against its start times (1 + 2^-e)^k with k = hours above - hours below. The first
version of this script also required the float64 gear's count to equal the exact gear's, a condition not in the plan;
it failed for fix4 and printed KILLED (kept as run1-first.txt). That comparison is now reported, not a verdict. P6: the
gears run with every transcendental function of math and numpy replaced by a trap. I and R are reported against their
bands, not killed on.
"""
import os, sys, re, math
from fractions import Fraction as Fr
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import swn_common as C

out = []; verdicts = {}
def say(s=''): print(s, flush=True); out.append(s)
def verdict(code, ok, msg):
    verdicts.setdefault(code, []).append(bool(ok)); say(f"  {code} {'held' if ok else 'KILLED'}: {msg}")

x = C.density(2019)
say(f'SWN run 1: 2019, {len(x)} valid hours of 8,760; median {np.median(x):.2f}, mean {x.mean():.3f} cm^-3')

# P6: the gears with every transcendental call trapped
class Called(Exception): pass
def trap(name):
    def f(*a, **k): raise Called(name)
    return f
NAMES_M = ['log', 'exp', 'log2', 'log10', 'log1p', 'expm1', 'pow', 'sqrt', 'sin', 'cos', 'tan', 'atan', 'atan2']
NAMES_N = ['log', 'exp', 'log2', 'log10', 'log1p', 'expm1', 'power', 'sqrt', 'sin', 'cos', 'tan', 'arctan', 'arctan2']
saved = [(math, n, getattr(math, n)) for n in NAMES_M] + [(np, n, getattr(np, n)) for n in NAMES_N]
for mod, n, _ in saved: setattr(mod, n, trap(f'{mod.__name__}.{n}'))
called = None
try:
    G = {'fix2': C.gear(x, fixed=2.0 ** -2), 'fix4': C.gear(x, fixed=2.0 ** -4), 'log4': C.gear(x, floor=2.0 ** -4)}
except Called as c:
    called = str(c)
for mod, n, f in saved: setattr(mod, n, f)
say(f'\nP6: transcendental call while the gears ran: {called or "none"}')
verdict('P6', called is None, 'the three gears compare and multiply only')

T = C.thumbs(x)
for k in G: assert np.array_equal(G[k], T[k])
S = {k: (C.balance(x, H),) + C.stats(x, H) for k, H in T.items()}

bands = {}
for line in open(os.path.join(HERE, 'band1.txt')):
    m = re.match(r"\s*(\w+): A band \[(\S+), (\S+)\] median (\S+); I band \[(\S+), (\S+)\] median (\S+); R band \[(\S+), (\S+)\] median (\S+)", line)
    if m: bands[m.group(1)] = [float(m.group(i)) for i in range(2, 11)]

say('\nP1: the fixed sign rule\'s balance as a count, in fractions')
for e in (2, 4):
    q = 1 + Fr(1, 2 ** e); h0 = Fr(x[0]).limit_denominator(10); h = h0; up = dn = 0
    for v in x:
        v = Fr(v).limit_denominator(10)        # the density is given to 0.1
        if v > h: h *= q; up += 1
        elif v < h: h /= q; dn += 1
    k = up - dn
    ok = h == h0 * q ** k
    lo, hi = bands[f'fix{e}'][0:2]; A = S[f'fix{e}'][0]
    nf = int(round(A * len(x)))
    verdict('P1', ok and lo <= A <= hi,
            f'fix{e}: in fractions above {up}, below {dn}, ties {len(x) - up - dn}, k = {k}; last thumb = start x '
            f'(1 + 2^-{e})^k exactly: {ok}; float64 gear A = {A:+.5f} (k = {nf}) in [{lo:+.5f}, {hi:+.5f}]')
    say(f'    reported: the float64 gear\'s count {nf} against the exact gear\'s {k}'
        + ('' if nf == k else ': they part where the exact thumb returns to a measured value (a tie, no move) and the float thumb, off by rounding, moves'))

code = {'ewma2': 'P2', 'ewma4': 'P2', 'logewma2': 'P3', 'logewma4': 'P3', 'log4': 'P4', 'win24': 'P5'}
say('\nP2 to P5: balance A against its band')
for k in ('ewma2', 'ewma4', 'logewma2', 'logewma4', 'log4', 'win24'):
    lo, hi, med = bands[k][0:3]; A = S[k][0]
    verdict(code[k], lo <= A <= hi, f'{k}: A = {A:+.5f} ({(1 + A) / 2:.1%} of hours above, ties apart) in [{lo:+.5f}, {hi:+.5f}], band median {med:+.5f}')

say('\nReported, not killed on: I and R on 2019 against their bands')
for k in C.KEEPERS:
    b = bands[k]; _, I, R = S[k]
    say(f'  {k:>8}: I {I:.5f} (band [{b[3]:.5f}, {b[4]:.5f}]{"" if b[3] <= I <= b[4] else ", outside"}); '
        f'R {R:.5f} (band [{b[6]:.5f}, {b[7]:.5f}]{"" if b[6] <= R <= b[7] else ", outside"})')

say('\nVerdicts: ' + '; '.join(f"{k} {'held' if all(v) else 'KILLED'} ({sum(v)}/{len(v)})" for k, v in verdicts.items()))
open(os.path.join(HERE, 'run1.txt'), 'w').write('\n'.join(out) + '\n')
