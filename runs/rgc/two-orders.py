# Two turns of space in the two orders: which pairs come to the same, and how far apart the others end. Exact, in whole numbers and fractions.
# For section 10, "Turns of space by their half-slopes", and book-turns.html (plans/claim-demos.md, section 30). 27 December 2026.
# A turn about the line n is held as the pair (1, g), g = n tan(half the turn), and the half turn as (0, n) (Cayley 1846). Pairs in proportion are one turn.
from fractions import Fraction as F
from itertools import product
from math import atan2, sqrt, degrees
def mul(p, q): a, b, c, d = p; e, f, g, h = q; return (a*e - b*f - c*g - d*h, a*f + b*e + c*h - d*g, a*g - b*h + c*e + d*f, a*h + b*g - c*f + d*e)
def pair(n, t): return (0,) + tuple(n) if t is None else (1,) + tuple(t*x for x in n)
def same(p, r): return all(p[i]*r[j] == p[j]*r[i] for i in range(4) for j in range(4))
dot = lambda a, b: sum(x*y for x, y in zip(a, b)); par = lambda a, b: all(a[i]*b[j] == a[j]*b[i] for i in range(3) for j in range(3))
lines = [n for n in product(range(-2, 3), repeat=3) if n > (0, 0, 0)]                          # every line through small whole numbers, one way along it
sizes = [F(0), F(1, 5), F(-1, 3), F(1, 2), F(1), F(-2), F(5), None]                             # half-slopes; None is the half turn
said = wrong = agree = halves = 0
for m, n in product(lines, repeat=2):
    for s, t in product(sizes, repeat=2):
        one = same(mul(pair(n, t), pair(m, s)), mul(pair(m, s), pair(n, t))); said += 1; agree += one
        rule = par(m, n) or s == 0 or t == 0 or (s is None and t is None and dot(m, n) == 0); wrong += one != rule
        halves += one and not par(m, n) and s != 0 and t != 0
print('pairs of turns', said, 'about', len(lines), 'lines; the two orders the same in', agree)
print('the same just for one line, no turn, or two half turns about lines square to each other: wrong in', wrong, '; pairs of the last kind', halves)
def apart(p, r): d = mul(p, (r[0], -r[1], -r[2], -r[3])); return 2*atan2(sqrt(d[1]**2 + d[2]**2 + d[3]**2), abs(d[0]))
x, y = (1, 0, 0), (0, 1, 0)
A, B = pair(x, F(1)), pair(y, F(1)); P, R = mul(B, A), mul(A, B)
print('two quarter turns about square lines: x then y', P, ' y then x', R, ' the turn between', mul(P, (R[0], -R[1], -R[2], -R[3])), '=', round(degrees(apart(P, R)), 9), 'degrees')
from math import tan, pi
last = None
for j in range(8):                                                                             # both turns a quarter, then halved again and again
    t = tan(pi/4/2**j); g = apart(mul(pair(y, t), pair(x, t)), mul(pair(x, t), pair(y, t))); print('  each', 90/2**j, 'degrees: apart', round(degrees(g), 5), '' if last is None else ' of the last %.4f' % (g/last)); last = g
print('a half turn and a quarter, about square lines: apart', round(degrees(apart(mul(pair(y, 1), pair(x, None)), mul(pair(x, None), pair(y, 1)))), 6), 'degrees')
