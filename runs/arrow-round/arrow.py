"""An arrow carried round a triangle on a globe, never turned on the way.  Exact, in fractions, with no angle.
Corners are points of the unit globe with fractions for places.  Along a side P to Q the arrow goes with the turn (1 + P.Q ; P x Q), which leaves it as it stood to the way walked.
For the page arrow-round.html, section 10's "Gauss-Bonnet, from no standpoint and from one" and "The relation creates the curve" (C10.12, C10.13).
Run: python3 -I runs/arrow-round/arrow.py
"""
from fractions import Fraction as F
from math import atan, pi, sin, cos, sqrt
import random
dot = lambda p, q: sum(x * y for x, y in zip(p, q)); cross = lambda p, q: (p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0])
def times(p, q): v = cross(p[1:], q[1:]); return (p[0] * q[0] - dot(p[1:], q[1:]), *(p[0] * y + q[0] * x + z for x, y, z in zip(p[1:], q[1:], v)))
side = lambda P, Q: (1 + dot(P, Q), *cross(P, Q))
def turn(A, B, C):  # what the three sides leave: a turn about home; its half-slope, by the arrow alone
    q = times(side(C, A), times(side(B, C), side(A, B))); assert cross(q[1:], A) == (0, 0, 0); return dot(q[1:], A) / q[0]
area = lambda A, B, C: dot(A, cross(B, C)) / (1 + dot(A, B) + dot(B, C) + dot(C, A))  # the half-slope of the area, by the corners alone (Van Oosterom and Strackee)
plus = lambda s, t: (s + t) / (1 - s * t)
R = random.Random(41); r = lambda: F(R.randint(-40, 40), R.randint(9, 40))
def point():
    u, v = r(), r(); n = 1 + u * u + v * v; return (2 * u / n, 2 * v / n, (2 - n) / n)
same = home = back = parts = slip = tries = 0
while tries < 1000:
    A, B, C, D = (point() for _ in range(4))
    try:
        t = turn(A, B, C); ok = (t == area(A, B, C), turn(B, C, A) == t == turn(C, A, B), turn(A, C, B) == -t, plus(plus(turn(A, B, D), turn(B, C, D)), turn(C, A, D)) == t)
        k = F(1, 6); m = B; q = times(side(C, A), times(side(B, C), times((1, *(k * x for x in B)), side(A, B)))); s = dot(q[1:], A) / q[0] == plus(t, k)
    except ZeroDivisionError: continue
    tries += 1; same += ok[0]; home += ok[1]; back += ok[2]; parts += ok[3]; slip += s
print("1,000 triangles on a globe, their corners at random fractions; every comparison exact, in half-slopes")
print("the arrow comes home turned by just the area walked round:", same)
print("the same from whichever corner the walk begins:", home)
print("walked the other way, turned the other way by as much:", back)
print("cut into three by any fourth point, the parts' turns compose to the whole's:", parts)
print("a slip of half-slope 1/6 (about 19 degrees) at the second corner is added to it, whatever the walk:", slip)
E1, E2, E3 = (F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(0), F(0), F(1))
print("an eighth of the globe, three corners a quarter of the way round from each other: half-slope", turn(E1, E2, E3), "which is a quarter turn")
def small(k):  # that eighth, every corner k times as far from its middle
    m = 1 / sqrt(3); mid = (m, m, m); a = atan(sqrt(2)) * k; O = []
    for e in (E1, E2, E3): w = [float(x) - m * m for x in e]; n = sqrt(dot(w, w)); O.append(tuple(cos(a) * c + sin(a) * x / n for c, x in zip(mid, w)))
    A, B, C = O; q = times(side(C, A), times(side(B, C), side(A, B))); return 2 * atan(dot(q[1:], A) / q[0]) * 180 / pi
S = [small(2.0 ** -i) for i in range(7)]
print("every corner half as far from the middle, again and again, in degrees:", ", ".join(f"{x:.4f}" for x in S)); print("each against the one before:", ", ".join(f"{b / a:.4f}" for a, b in zip(S, S[1:])))
print("a slip of 19 degrees beside them stays 19 degrees at every size")
