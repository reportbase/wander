# The Cauchy is the read's mechanism, said as a weight (R1878; Reads and Writes §3), and what the composition allows of K
# (R1879; §6a).
#
# 1. Take a law's weight and nothing else, and join the two ends of its line. The moves of the ring that keep the weight,
#    make no jump and turn nothing round are the steps along it by a share of the whole, one for each share, whatever the
#    law. Do those steps keep crossings (the ratio of ratios of four places)? Then a place can be read as a ratio b/a and
#    every step is relations composed. Four laws are tried.
# 2. The Cauchy's own step, in fractions: it is s to (s + t)/(1 - st), what lies across is -1/s, and K steps of a K-th of
#    the way come to it, at every K from 2 to 40.
# 3. Cut the join. A move of the open line that keeps the order and the weight below each place moves nothing.
# 4. Maps that keep the composition: a factor K on the way round. Whole K keeps it at every pair; a K between two whole
#    ones tears the ring at the join, and misses there by the same part of a round, whatever the pair.
# Made up from the premises: no evidence about the world.
import math
import random
from fractions import Fraction as Q
from statistics import NormalDist

N = NormalDist()
laws = [
    ('the Cauchy', lambda p: math.tan(math.pi * (p - .5))),
    ('the normal law', N.inv_cdf),
    ('the logistic law', lambda p: math.log(p / (1 - p))),
    ('two buckets', lambda p: (2 * p - 1) / (1 - abs(2 * p - 1))),
]


def cross(a, b, c, d):
    return (a - c) * (b - d) / ((a - d) * (b - c))


print('1. steps that keep the weight, the ends joined: do they keep crossings?')
for name, place in laws:
    random.seed(1)
    worst, n = 0, 0
    while n < 2000:
        c = random.uniform(.03, .97)
        p = [random.uniform(.02, .98) for _ in range(4)]
        q = [(x + c) % 1 for x in p]
        if min(q) < .01 or max(q) > .99 or min(abs(p[i] - p[j]) for i in range(4) for j in range(i)) < .03:
            continue
        n += 1
        a, b = cross(*map(place, p)), cross(*map(place, q))
        worst = max(worst, abs(a - b) / max(1, abs(a)))
    print(f'   {name:17s}', 'kept in all 2000' if worst < 1e-9 else f'not kept, off by up to {worst:.1f} times')


def step(s, t):  # None is the horizon
    if s is None and t is None:
        return 0
    if s is None:
        return None if t == 0 else -1 / t
    if t is None:
        return None if s == 0 else -1 / s
    return None if s * t == 1 else (s + t) / (1 - s * t)


print('2. the Cauchy\'s own step')
random.seed(2)
R = [Q(random.randint(-30, 30), random.randint(1, 30)) for _ in range(300)]
same = sum(step(step(s, t), None) == step(s, step(t, None)) and step(step(s, None), None) == s
           for s, t in zip(R, R[1:]))
print(f'   across, then across again, is home, and across goes along with every step: {same} of {len(R) - 1}, in fractions')
off = 0
for K in range(2, 41):
    s = 0.
    for _ in range(K - 1):
        s = step(s, math.tan(math.pi / 2 / K))
    off = max(off, abs(s * math.tan(math.pi / 2 / K) - 1))  # one step short, the next divides by nothing
print('   K steps from home end at the horizon, K = 2 to 40:', off < 1e-9)

print('3. the join cut: a move that keeps the order and the weight below each place')
for name, place in laws:
    # The share below the image of s has to be the share below s, and a law with weight all along has one place to a share.
    ps = [i / 1000 for i in range(1, 1000)]
    print(f'   {name:17s} one place to each share:', all(place(a) < place(b) for a, b in zip(ps, ps[1:])))

print('4. a factor K on the way round, as a map that keeps the composition')
random.seed(3)
P = [(Q(random.randint(0, 359), 360), Q(random.randint(0, 359), 360)) for _ in range(2000)]
for K in (Q(1), Q(2), Q(3), Q(7), Q(-1), Q(3, 2), Q(5, 2), Q(7, 3)):
    miss = {((K * ((x + y) % 1)) - K * x - K * y) % 1 for x, y in P}
    miss.discard(0)
    n = sum(((K * ((x + y) % 1)) - K * x - K * y) % 1 == 0 for x, y in P)
    print(f'   K = {str(K):4s} kept at {n} of 2000 pairs' + (f', missed by {min(miss)} of a round' if miss else ''))
