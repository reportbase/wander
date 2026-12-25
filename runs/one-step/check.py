"""One rule for home's step, for a thing that moves and for one that holds still (plans/one-step.md).

Lengths in slots of the read. The thing moves at most m slots between reads, 0 <= m <= 1/2. Exact, in fractions.
Rule: each step is half way between the last step and m, starting at (1 + 2m)/4.
A made-up stream: it shows what the rule does and is no evidence about the world."""
from fractions import Fraction as F
import random

random.seed(25)


def run(m, n, kind):
    """Return (home always the middle of the whole record, widths told just after each read, steps)."""
    x = F(random.randrange(1, 10**9), 10**9)          # the first read keeps the slot from 0 to 1
    lo, hi = F(0) - m, F(1) + m                       # what the record tells before the next read
    h, s, ok, widths, steps = F(1, 2), (1 + 2 * m) / 4, True, [], []
    for _ in range(n):
        x += {'random': m * F(random.randrange(-10**6, 10**6 + 1), 10**6), 'one way': m,
              'to and fro': m * random.choice((-1, 1))}[kind]
        ok &= h == (lo + hi) / 2 and lo <= x <= hi and (hi - lo) / 2 <= 1
        if x >= h:
            lo, h = h, h + s
        else:
            hi, h = h, h - s
        widths.append(hi - lo)
        steps.append(s)
        lo, hi, s = lo - m, hi + m, (s + m) / 2
    return ok and h == (lo + hi) / 2, widths, steps


print('1. Home by the rule is the middle of all the record tells, at every read (exact, 200 streams each of 40 reads)')
for m in (F(0), F(1, 64), F(1, 16), F(1, 5), F(1, 3), F(1, 2)):
    good = all(run(m, 40, k)[0] for k in ('random', 'one way', 'to and fro') for _ in range(200))
    _, w, s = run(m, 40, 'random')
    print(f'   m = {str(m):5} {good}   steps {", ".join(f"{float(v):.4f}" for v in s[:6])} ...  '
          f'told to {float(w[-1]):.4g} (2m = {float(2 * m):.4g})')

print('2. Reads until the thing is told to within 3m, by the rule')
for m in (F(1, 64), F(1, 256), F(1, 1024)):
    w = run(m, 40, 'random')[1]
    print(f'   m = {m}: {next(i for i, v in enumerate(w, 1) if v <= 3 * m)} reads after the first;'
          f' a fixed step may need {1 / (2 * m)}')
