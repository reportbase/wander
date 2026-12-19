"""KSC run 8's predicted values, computed and committed with the plan before the exact run (plans/ksc-plan.md, "Run 8 plan").

The play: run 3's rough play (Thomas's step at t = 1/100, a = 1/2 for acts 1 to 100, 1/4 for 101 to 200, and so on in
blocks of 100, N = 1,000), zoomed: every step slope multiplied by z (the step pair (x, z*y)), z = 2^-12, 2^-8, 2^-4, 1.
The keepers: one-bit gears on the slope, each started at H = 1/128 (the gear's own pick, not the play's):
  reopen  : H moves by d toward the bit, d from 1/256, halved on a flip, doubled after three moves the same way (run 3);
  floor24 : reopen with d never below 2^-24 (an amount, run 3's floor);
  floor18 : reopen with d never below 2^-18 (an amount, run 7's);
  rel17   : reopen with d never below H * 2^-17 (a ratio of the thumb);
  rel11   : reopen with d never below H * 2^-11;
  log11   : the gear in the log of the thumb: H times (1 + d) on a bit up, divided by (1 + d) on a bit down, d from 1/2,
            halved on a flip, doubled after three moves the same way, never below 2^-11;
  log7    : the same, d never below 2^-7.
The error: the leftover over acts 101 to 1,000 (after the first block, so the gear's start is left out), as whole turns p
and leftover slope sigma (R1697): Q = whole x conj(kept) carried from act 101, p counting Q's passes through the vertical.
Reported as (p, sigma / z), sigma in the zoomed play's own units. Also the whole run (acts 1 to 1,000) at z = 1 for reopen
and floor24, which must be run 6's V7 values. The gears' thumbs are carried in fractions (a gear only compares, so its
bits are exact here and in the run); the leftover is composed in float64 from them, no arctangent. float64 thumbs are
run beside, to report where a float gear's bits part from the exact gear's.
"""
import os
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__))
t = 1 / 100; N = 1000; W0 = 100
ZOOMS = [(-12, 2.0 ** -12), (-8, 2.0 ** -8), (-4, 2.0 ** -4), (0, 1.0)]
ARMS = ['reopen', 'floor24', 'floor18', 'rel17', 'rel11', 'log11', 'log7']
def a_of(n): return 0.5 if (n // 100) % 2 == 0 else 0.25
def pair(a, z):
    q = 1 + t * t; return (1 - a * a * (1 - t * t) / q, z * (-a * a * 2 * t / q))

class Left:
    def __init__(s): s.Q = complex(1, 0); s.p = 0
    def step(s, w, k):                     # w the whole's step pair, k the kept step's slope
        new = s.Q * complex(w[0], w[1]) * complex(1, -k)
        new /= max(abs(new.real), abs(new.imag))
        if (new.real > 0) != (s.Q.real > 0): s.p += 1 if (new.imag > 0) != (new.real > 0) else -1
        s.Q = new

def slope_exact(a, z):
    """|the step's slope| in fractions: the gear compares it with its thumb exactly"""
    a = F(a); tt = F(1, 100); q = 1 + tt * tt
    return F(z) * (a * a * 2 * tt / q) / (1 - a * a * (1 - tt * tt) / q)

def gear(kind, z, exact=True):
    """the thumb carried in fractions (exact=True) or float64 (exact=False); the leftover always in float64 from it"""
    one = F(1) if exact else 1.0
    H = one / 128; d = one / 2 if kind.startswith('log') else one / 256; run = 0; last = 0
    L = Left(); Lw = Left(); bits = []
    for n in range(N):
        w = pair(a_of(n), z); s = slope_exact(a_of(n), z) if exact else abs(w[1] / w[0])
        L.step(w, -float(H))
        if n >= W0: Lw.step(w, -float(H))
        b = 1 if s > H else -1; bits.append(b)
        if exact and s == H: raise SystemExit(f'tie at act {n + 1}, {kind}, z = {z}')
        run = run + 1 if b == last else 1
        if last != 0 and b != last: d /= 2
        elif run >= 3: d *= 2; run = 0
        if kind == 'floor24': d = max(d, one / 2 ** 24)
        if kind == 'floor18': d = max(d, one / 2 ** 18)
        if kind == 'rel17': d = max(d, H / 2 ** 17)
        if kind == 'rel11': d = max(d, H / 2 ** 11)
        if kind == 'log11': d = max(d, one / 2 ** 11)
        if kind == 'log7': d = max(d, one / 2 ** 7)
        if kind.startswith('log'): H = H * (1 + d) if b > 0 else H / (1 + d)
        else: H = H + b * d
        last = b
    return L, Lw, bits, H

if __name__ == '__main__':
    lines = []
    def say(x=''): print(x, flush=True); lines.append(x)
    say('KSC run 8 predicted values (the gears\' thumbs in fractions, the leftover in float64): the rough play zoomed by z; leftover over acts 101 to 1,000 as (p, sigma/z)')
    for kind in ARMS:
        row = []
        for e, z in ZOOMS:
            L, Lw, bits, Hx = gear(kind, z)
            fbits = gear(kind, z, exact=False)[2]
            same = sum(a == b for a, b in zip(bits, fbits))
            tb = max(Hx.numerator.bit_length(), Hx.denominator.bit_length())
            row.append(f'z=2^{e}: ({Lw.p:+d}, {Lw.Q.imag / Lw.Q.real / z:.9g}) float64 bits the same {same}/1000, thumb {tb} bits at act 1,000')
        say(f'{kind:>8}: ' + '; '.join(row))
    for kind in ('reopen', 'floor24'):
        L, _, _, _ = gear(kind, 1.0)
        say(f'whole run, z = 1, {kind}: ({L.p:+d}, {L.Q.imag / L.Q.real:.9g})')
    open(os.path.join(HERE, 'pred8.txt'), 'w').write('\n'.join(lines) + '\n')
