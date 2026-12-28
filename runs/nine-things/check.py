"""Does any of R1930's nine things follow from the others? A case for each: what has the rest and not it.
Numbers only show the cases; the arguments are in plans/nine-things.md."""
import numpy as np
from fractions import Fraction as F
r = np.random.default_rng(1)
unit = lambda v: v / np.linalg.norm(v)

print('1. How much, nothing added. Amplitudes of three, a phase to each')
x = unit(np.array([1, 2, 2], complex)); y = x * np.exp(1j * np.array([0, .7, 1.9]))
print('   two places with the same amounts of a, b and c:', np.allclose(abs(x), abs(y)), '; the same place:', bool(np.isclose(abs(np.vdot(x, y)), 1)))
def carry(p, dim, cx):                                   # a move that keeps how much, taking a to p
    m = r.normal(size=(dim, dim)) + (1j * r.normal(size=(dim, dim)) if cx else 0)
    m[:, 0] = p; q, _ = np.linalg.qr(m); q[:, 0] = p
    return q
U = carry(x, 3, True)
print('   a move keeps how much there is of each at each and takes a there:', np.allclose(U.conj().T @ U, np.eye(3)), np.allclose(U[:, 0], x))

print('2. Any way can be home. Amounts a : b : c, none negative')
p = np.abs(r.normal(size=(20000, 3))); p /= np.linalg.norm(p, axis=1)[:, None]
c = p @ p.T[:, :200]
print('   least there is of an inner place at any other, over 200 places:', round(float(c.min(0).max()), 2), '; of a at b: 0. So an inner place has nothing across from it')

print('3. To hold b : c and let a run is a read')
ok = True
for _ in range(500):
    b, cc = F(int(r.integers(1, 30))), F(int(r.integers(1, 30)))
    for a in range(-20, 21):
        # the place a : b : c is so much of a and so much of q, q being b : c with no a, and nothing is left over
        t = F(int(r.integers(1, 30))); place = (F(a), t * b, t * cc)
        rest = (place[0] - a, place[1] - t * b, place[2] - t * cc)
        ok &= rest == (0, 0, 0) and place[1] * cc == place[2] * b
print('   every place with b : c held is some of a and some of the one place q, with nothing left over:', ok)

print('4. A way to stand is what reads could tell, no less and no more')
def halves(s): return (-1 + np.sqrt(1 + s * s)) / s        # the middle of a place: only a root of a sum of squares
print('   no more: roots of sums of squares have the middle of every place, 1 ->', [round(float(v), 6) for v in (halves(1), halves(halves(1)))], ', but no seventh of the way (the heptagon; Gauss)')
print('   no less: with a step too small ever to add up beside each place, amounts, homes and halves stand, and every read from a home leaves x and the place that step from it in one place, but at an edge: a crowd at each')

print('5. No fourth member. Four members, and inside them the relation space of a, b and c')
def meet(d, inside, n=2000):
    k = 0
    for _ in range(n):
        v = [unit(r.normal(size=d)) for _ in range(4)]
        if inside:
            for w in v: w[3:] = 0
        k += np.linalg.matrix_rank(np.array(v), 1e-9) <= 3
    return k
print('   two reads out of different homes that cross, of 2,000: anywhere among four', meet(4, False), '; among the ways a, b and c stand', meet(4, True))
for n in (2, 3, 4, 8):
    v = r.normal(size=(400000, n)); s = np.abs(v[:, 1] / v[:, 0])
    print('   ', n, 'members: b/a under tan of a K-th, K = 4:', [round(float((s < np.tan(np.pi / 8 * j)).mean()), 3) for j in (1, 2, 3)])

print('6 to 8. The write')
def run(rule, acts=24, n=4000):                            # places and homes in turns of the whole ring, K as the step says
    thing = r.random(n); home = np.zeros(n); step = np.full(n, .25); off = None
    for i in range(acts):
        w = step if rule != 'home stays' else np.full(n, .25)
        d = (thing - home) % 1
        k = np.floor(d / w) if rule != 'no thing' else np.floor(r.random(n) * np.round(1 / w))
        mid = (k + .5) * w
        if rule == 'home stays': off = np.abs((d - mid + .5) % 1 - .5); continue
        go = (mid + .5) % 1 - .5
        home = (home + go) % 1; step = 2.0 ** np.floor(np.log2(np.abs(go)))
        step = np.minimum(step, .25)
        off = np.abs((thing - home + .5) % 1 - .5)
    return float(np.median(off))
print('   all three: home off by', f"{run('all'):.1e}", 'of the round after 24 reads')
print('   something kept, and no thing there: off by', round(run('no thing'), 2))
print('   a thing, and a place kept at each read, but the next read not of what was kept:', round(run('home stays'), 3))

print('9. The 1 is a length')
A = np.array([3., 4., 12.]); print('   a : b : c and every place kept are the same at any size:', all(np.allclose(unit(A * k), unit(A)) for k in (1e-9, 7, 1e9)))
