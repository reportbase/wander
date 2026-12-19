"""KSC run 9's predicted values, computed and committed with the plan before the exact run (plans/ksc-plan.md, "Run 9 plan").

Run 3's rough play at z = 1 (Thomas's step at t = 1/100, a = 1/2 for acts 1 to 100, 1/4 for 101 to 200, and so on, N = 1,000).
The keepers are run 8's seven gears, each from one of 64 starts H0 = 2^-7 (1 + j/64), j = 0 to 63 (one octave of starts),
with the starting step d0 = H0/2 for the gears that add (run 8's 1/256 at j = 0) and d0 = 1/2 for the gears in the log:
  reopen; floor24, floor18 (amounts); rel17, rel11 (ratios of the thumb); log11, log7 (in the log of the thumb).
Each gear only compares the step's slope with its thumb, both fractions; the leftover over acts 101 to 1,000 (whole turns p,
leftover slope sigma, R1697) is composed here in float64 from the exact thumbs, no arctangent. For each gear and start:
sigma, p, the act from which the thumb repeats with the play's period exactly (H at act n + 200 equal to H at act n, as
fractions, for every n from there to 800), or never, and the thumb's bits at act 1,000. Also, for each gear, whether
the gear on the play zoomed by z (every slope times z) from H0 = 2^-7 is z times the gear on the play from H0/z, act by act.
"""
import os
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__))
T = F(1, 100); N = 1000; W0 = 100; PERIOD = 200
ARMS = ['reopen', 'floor24', 'floor18', 'rel17', 'rel11', 'log11', 'log7']
STARTS = [F(1, 128) * (1 + F(j, 64)) for j in range(64)]
def a_of(n): return F(1, 2) if (n // 100) % 2 == 0 else F(1, 4)
def pair(a):
    q = 1 + T * T; return (1 - a * a * (1 - T * T) / q, -a * a * 2 * T / q)
PAIRS = [pair(a_of(n)) for n in range(N)]
SLOPES = [-y / x for x, y in PAIRS]
FPAIRS = [(float(x), float(y)) for x, y in PAIRS]

class Left:
    def __init__(s): s.Q = complex(1, 0); s.p = 0
    def step(s, w, k):
        new = s.Q * complex(w[0], w[1]) * complex(1, -k)
        new /= max(abs(new.real), abs(new.imag))
        if (new.real > 0) != (s.Q.real > 0): s.p += 1 if (new.imag > 0) != (new.real > 0) else -1
        s.Q = new

def gear(kind, H0, z=F(1), thumbs=False):
    H = H0; d = F(1, 2) if kind.startswith('log') else H0 / 2; run = 0; last = 0; Hs = []; Lw = Left(); ties = 0
    for n in range(N):
        if n >= W0: Lw.step(FPAIRS[n], -float(H))
        s = SLOPES[n] * z
        if s == H: ties += 1
        b = 1 if s > H else -1
        run = run + 1 if b == last else 1
        if last != 0 and b != last: d /= 2
        elif run >= 3: d *= 2; run = 0
        if kind == 'floor24': d = max(d, F(1, 2 ** 24))
        if kind == 'floor18': d = max(d, F(1, 2 ** 18))
        if kind == 'rel17': d = max(d, H / 2 ** 17)
        if kind == 'rel11': d = max(d, H / 2 ** 11)
        if kind == 'log11': d = max(d, F(1, 2 ** 11))
        if kind == 'log7': d = max(d, F(1, 2 ** 7))
        if kind.startswith('log'): H = H * (1 + d) if b > 0 else H / (1 + d)
        else: H = H + b * d
        last = b; Hs.append(H)
    # the first act n0 from which H at n equals H at n + 200 for every n from n0 to 799 (acts counted from 1)
    per = None
    for n0 in range(N - PERIOD - 1, -1, -1):
        if Hs[n0] != Hs[n0 + PERIOD]: break
        per = n0 + 1
    if thumbs: return Hs
    bits = max(Hs[-1].numerator.bit_length(), Hs[-1].denominator.bit_length())
    return Lw.p, Lw.Q.imag / Lw.Q.real, per, bits, ties

if __name__ == '__main__':
    lines = []
    def say(x=''): print(x, flush=True); lines.append(x)
    say('KSC run 9 predicted values: the rough play at z = 1, 64 starts H0 = 2^-7 (1 + j/64); leftover over acts 101 to 1,000')
    say('per start j: (p, sigma), periodic-from act or never, thumb bits at act 1,000')
    for kind in ARMS:
        res = [gear(kind, H0) for H0 in STARTS]
        for j, (p, sg, per, bits, ties) in enumerate(res):
            say(f'{kind} j={j}: ({p:+d}, {sg:.9g}) periodic {per if per is not None else "never"} bits {bits} ties {ties}')
        sgs = [r[1] for r in res]; pers = [r[2] for r in res]
        say(f'{kind} summary: sigma from {min(sgs):.6g} to {max(sgs):.6g} (range {max(sgs) - min(sgs):.4g}); '
            f'p values {sorted(set(r[0] for r in res))}; periodic {sum(p is not None for p in pers)}/64'
            + (f', latest from act {max(p for p in pers if p is not None)}' if any(p is not None for p in pers) else '')
            + f'; bits {min(r[3] for r in res)} to {max(r[3] for r in res)}; ties {sum(r[4] for r in res)}')
    say('zoom as a move of the start: the gear at zoom z from start H0 against z times the gear at z = 1 from H0/z,')
    say('every act, as fractions; H0 = 2^-7, z = 3/4 and 5/7 (not powers of two)')
    for kind in ARMS:
        row = []
        for z in (F(3, 4), F(5, 7)):
            A = gear(kind, F(1, 128), z, thumbs=True); B = gear(kind, F(1, 128) / z, F(1), thumbs=True)
            first = next((n + 1 for n in range(N) if A[n] != z * B[n]), None)
            row.append(f'z = {z}: ' + ('the same at every act' if first is None else f'first differs at act {first}'))
        say(f'{kind}: ' + '; '.join(row))
    open(os.path.join(HERE, 'pred9.txt'), 'w').write('\n'.join(lines) + '\n')
