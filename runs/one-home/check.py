"""One home read between two still things, A and B a gap g apart, by the first page's write: each read's places as wide
as home's last step, home to the middle of the kept place.  Reads go A, B, A, B, ...  Against it, two homes, one a thing,
each read in its turn, and one home on one thing.  On a line, places even, for moves small beside the round.
`plans/one-home.md`.   Run: python3 -I runs/one-home/check.py [paths]
"""
import math, random, statistics as st, sys
from fractions import Fraction as F

def read(h, w, x):
    """places w wide, home at an edge; home goes to the middle of the place x is in"""
    j = math.floor((x - h) / w); e = h + (j + F(1, 2) if isinstance(w, F) else j + .5) * w; return e, abs(e - h)

def one_home(g, a, s0, n):
    things = (a, a + g); h, s = a, s0; err, wid = [], []
    for i in range(n):
        x = things[i % 2]; wid.append(s); h, s = read(h, s, x); err.append(abs(h - x))
    return err, wid

def two_homes(g, a, s0, n):
    H = [[a, s0], [a + g, s0]]; things = (a, a + g); err = []
    for i in range(2 * n):
        k = i % 2; h, s = read(H[k][0], H[k][1], things[k]); H[k] = [h, s]; err.append(abs(h - things[k]))
    return err

def main(paths=200, n=2000):
    r = random.Random(37); draws = [(r.random(), 10 ** r.uniform(-1, 1)) for _ in range(paths)]
    print(f'{paths} paths, {n} reads each; A at a random place, the first step 0.1 to 10 gaps\n')
    print('1. One home read between A and B, by gap g (all over g)')
    keep = {}
    for g in (1 / 64, 1., 64.):                                  # powers of two: floats scale exactly
        W, E, E0, close = [], [], [], 0
        for a, s0 in draws:
            e, w = one_home(g, a * g, s0 * g, n); W += w[1000:]; E += e[1000:]; E0 += e[100:200]; close += sum(x < .01 * g for x in e[1000:])
        mw, me, me0 = st.median(W) / g, st.median(E) / g, st.median(E0) / g; keep[g] = (mw, me)
        print(f'   g = {g:8.5g}: median place {mw:.3f} g, median off {me:.3f} g (reads 100-200: {me0:.3f} g, late over early {me / me0:.3f}), told within 0.01 g on {close / len(E):.4f} of reads')
    v = list(keep.values()); print(f'   the same over every g, to 1e-9: {all(abs(x[0] - v[0][0]) < 1e-9 and abs(x[1] - v[0][1]) < 1e-9 for x in v)}')
    print('\n2. Controls, in fractions, 30 reads of each thing')
    worst2 = worst1 = 0
    for a, s0 in draws[:50]:
        A, S = F(a).limit_denominator(10 ** 6), F(s0).limit_denominator(10 ** 6)
        worst2 = max(worst2, max(two_homes(F(1), A, S, 30)[-2:]))
        worst1 = max(worst1, one_home(F(0), A, S, 30)[0][-1])
    print(f'   two homes, one a thing, read in turn: worst off after 30 reads each {float(worst2):.2e} g')
    print(f'   one home on one thing: worst off after 30 reads {float(worst1):.2e} g')

if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 200)
