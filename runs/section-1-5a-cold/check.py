"""Sections 1 and 5a of Reads and Writes read cold (plans/section-1-5a-cold.md): the points that can be worked.
Exact or by quadrature, no data. Run: python3 -I runs/section-1-5a-cold/check.py > runs/section-1-5a-cold/check.txt"""
from fractions import Fraction as F
from math import atan, atan2, pi, sqrt, cos, sin, degrees, tan
import random
random.seed(1)
q = lambda s: 2/pi*atan(s)                                   # the share of a read's weight from home to s = b/a
def tri(u, v, w):                                            # solid angle of three directions, over an octant's
    n = lambda x: sqrt(sum(i*i for i in x)); d = lambda x, y: sum(i*j for i, j in zip(x, y))
    det = u[0]*(v[1]*w[2]-v[2]*w[1])-u[1]*(v[0]*w[2]-v[2]*w[0])+u[2]*(v[0]*w[1]-v[1]*w[0])
    return 2*atan2(abs(det), n(u)*n(v)*n(w)+d(u, v)*n(w)+d(v, w)*n(u)+d(w, u)*n(v))/(pi/2)
print('1. three members: a > b + c holds %.5f; b < a holds %.5f; a the greatest %.5f' % (tri((1,0,0),(1,1,0),(1,0,1)), tri((1,0,0),(1,1,0),(0,0,1)),
      tri((1,0,0),(1,1,0),(1,1,1))+tri((1,0,0),(1,1,1),(1,0,1))))
print('2. the chord cut in ten even lengths, the read\'s weight in each:', [round(q((i+1)/(9-i))-q(i/(10-i)), 4) if i < 9 else round(1-q(9), 4) for i in range(10)])
print('   per unit of the chord it is 1 at either end and', F(1)/(F(1,2)**2+F(1,2)**2), 'at the nexus: 1/(a^2 + b^2). Even on the chord is the two buckets\' rule, each 0.1.')
def pooled(w, lo=1., hi=4.):
    for _ in range(80):
        x = (lo+hi)/2; lo, hi = (x, hi) if w*q(x)+(1-w)*q(x/4) < .5 else (lo, x)
    return lo
print('3. two streams, medians 1 and 4, the first a share w of the whole: the median of the two laid together', {w: round(pooled(w), 2) for w in (.1, .5, .9)})
print('   a = b is w = 1/2, whatever the two medians are. The median of the two laid together is a value of the streams and not that place.')
print('4. an interferometer turned evenly in phase: the ratio of its two output amplitudes against that of its two counts, at a quarter, a half, three quarters of the weight')
print('   amplitudes', [round(tan(pi/2*k), 4) for k in (.25, .5, .75)], ' counts', [round(tan(pi/2*k)**2, 4) for k in (.25, .5, .75)], ' the read\'s own edges', [round(tan(pi*k/2), 4) for k in (.25, .5, .75)])
print('5. a plank of half length L on a log of radius R: it is level about where it touches at the tilt (L/R)(a - b)/(a + b), and comes back there while cos of that is above 0')
for r, a, b in ((1, 8, 2), (1.5, 100, 1), (pi/2, 1000, 0), (2, 8, 2), (3, 8, 2), (4, 8, 2)):
    th = r*(a-b)/(a+b); print('   L/R %.2f, a : b = %d : %d: tilt %.1f degrees, %s' % (r, a, b, degrees(th), 'comes back' if cos(th) > 1e-9 else 'on the edge' if abs(cos(th)) < 1e-9 else 'does not come back'))
bad = sum((cos(r*(a-b)/(a+b)) <= 0) for r, a, b in ((random.uniform(.1, pi/2), random.uniform(0, 1), random.uniform(0, 1)) for _ in range(20000)))
print('   of 20,000 with L/R up to pi/2, those that do not come back:', bad)
drive = lambda s, m: s/m; step = lambda s, u: (s+u)/(1-s*u)
print('6. a thumb driven to m takes s to s/m, and leaves home (0) where it was:', all(drive(F(0), F(m, 7)) == 0 for m in range(1, 50)), '; a step of home takes 0 to u:', all(step(F(0), F(u, 7)) == F(u, 7) for u in range(1, 50)))
same = 0
for _ in range(2000):
    s, m, u = [F(random.randrange(1, 40), random.randrange(41, 80)) for _ in range(3)]; same += drive(step(s, u), m) == step(drive(s, m), u)
print('   done in the other order they agree in', same, 'of 2000: they are two different changes of a read')
print('7. where the plank rests as a place along it, b/(a + b), and as a ratio of its two parts, b/a: at 8 to 2', F(2, 10), F(2, 8), '; with a\'s size 5 known, b\'s is', F(2, 8)*5, '; scaled alike the same', F(20, 100) == F(2, 10))
print('8. figures of 5a worked again: 2 atan(1/4)/pi is', round(q(F(1, 4)), 4), '; K where a miss counts nine times a hold, over K where it counts once', round(11.095/54.212, 3), '; the most three laws of jitter move K', round(57.76/52.672-1, 4))
print('9. two things on a bar of fixed length, each pushing as its amount over its distance to a power: where they come level from a\'s end, at 8 to 2, and whether the place comes back')
for name, x, back in (('once over the room (the two gases)', F(8, 10), 'yes, the divider is pushed away from each'), ('twice, as light spreads', 1/(1+sqrt(2/8)), 'yes if pushed away from each, no if drawn to each, as by gravity between two masses')):
    print('   %-36s %.4f  %s' % (name, x, back))
print('   the share a/(a + b) is', float(F(8, 10)), 'and the root of a to the root of b gives', round(sqrt(8)/(sqrt(8)+sqrt(2)), 4))
slot = lambda s, K: min(int(q(s)*K), K-1); ev = lambda: tan(pi/2*random.random())
for K in (2, 4, 8):
    n = 40000; print('10. c and d named the other way round, ratios drawn evenly, K = %d: still in the same slot %.3f of the time' % (K, sum(slot(x/m, K) == slot(1/(x*m), K) for x, m in ((ev(), ev()) for _ in range(n)))/n))
print('    b/a = 3 and d/c = 2: at K = 2 the slots', slot(2/3, 2), slot(1/6, 2), '; at K = 8', slot(2/3, 8), slot(1/6, 8))
e = [tan(pi*j/16) for j in range(8)]; c = [s/(1+s) for s in e]+[1.]; w = [c[i+1]-c[i] for i in range(8)]
print('11. the eight slots of K = 8 laid on the chord are from %.4f to %.4f wide, narrowest at the nexus' % (max(w), min(w)))
