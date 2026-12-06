# SCI run 3 (SPN R1514): one read a direction, two parallax, three curvature. Exact, rational (sympy Rationals), no pi.
import sympy as sp
from sympy import Rational as Q, Matrix, eye
ok = True
def check(name, cond):
    global ok; ok &= bool(cond); print(('ok   ' if cond else 'FAIL ') + name)
# (2) parallax (an identity: the slopes are built from the thing's place): two slopes a step B apart give the distance, 1/(d/B) = 1/s1 + 1/s2 (both read inward toward the thing)
d, B = Q(37, 3), 1
s1, s2 = d / Q(2, 5), d / (B - Q(2, 5))          # thing at (2/5 along the step, d out): slopes read from each end
check('parallax: B/d = 1/s1 + 1/s2', sp.simplify(Q(1, 1) / (d / B) - (1 / s1 + 1 / s2)) == 0)
# (3a) a curve: three rational points on a circle of radius R; Menger curvature squared = 16 Area^2/(a^2 b^2 c^2) = 1/R^2
R = Q(7, 2)
pt = lambda t: Matrix([R * (1 - t**2) / (1 + t**2), 2 * R * t / (1 + t**2)])
for ts in [(Q(0), Q(1, 3), Q(2)), (Q(-1, 5), Q(1, 7), Q(9, 4)), (Q(1, 2), Q(3, 5), Q(5, 7))]:
    P = [pt(t) for t in ts]
    A2 = ((P[1] - P[0])[0] * (P[2] - P[0])[1] - (P[1] - P[0])[1] * (P[2] - P[0])[0])**2 / 4
    sq = lambda u: u.dot(u)
    k2 = 16 * A2 / (sq(P[0] - P[1]) * sq(P[1] - P[2]) * sq(P[2] - P[0]))
    check(f'three points {ts}: curvature^2 = 1/R^2 exactly ({k2})', k2 == 1 / R**2)
P = [Matrix([Q(0), Q(1)]), Matrix([Q(2), Q(3)]), Matrix([Q(5), Q(6)])]     # collinear: no curvature
A2 = ((P[1] - P[0])[0] * (P[2] - P[0])[1] - (P[1] - P[0])[1] * (P[2] - P[0])[0])**2
check('three collinear points: curvature 0', A2 == 0)
# (3b) a surface: three reads in a loop on the unit sphere (rational points from half-slopes), each carried to the next by
# the turn about their cross product, R = I + [v]x + [v]x^2/(1 + c), rational. The loop comes back turned about a by E.
def sph(p, q):                      # inverse stereographic: rational point of the unit sphere
    n = 1 + p**2 + q**2
    return Matrix([2 * p / n, 2 * q / n, (1 - p**2 - q**2) / n])
def cross(u):
    return Matrix([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]])
def carry(a, b):
    v, c = a.cross(b), a.dot(b); X = cross(v)
    return eye(3) + X + X * X / (1 + c)
for (pa, pb, pc) in [((Q(0), Q(0)), (Q(1, 2), Q(0)), (Q(0), Q(1, 3))), ((Q(1, 5), Q(-1, 4)), (Q(2, 3), Q(1, 7)), (Q(-1, 2), Q(3, 5)))]:
    a, b, c = sph(*pa), sph(*pb), sph(*pc)
    M = carry(c, a) * carry(b, c) * carry(a, b)          # a -> b -> c -> a
    check('  loop fixes a', sp.simplify(M * a - a) == sp.zeros(3, 1))
    u = Matrix([1, 0, 0]); u = u - u.dot(a) * a           # a tangent vector at a
    w = M * u
    cosE = sp.simplify(w.dot(u) / u.dot(u)); sinE = sp.simplify(a.dot(u.cross(w)) / u.dot(u))
    tanhalf_loop = sp.nsimplify(sp.simplify(sinE / (1 + cosE)))
    tanhalf_vos = sp.simplify(abs(a.dot(b.cross(c))) / (1 + a.dot(b) + b.dot(c) + c.dot(a)))   # Van Oosterom-Strackee
    print('  tan(E/2) loop', tanhalf_loop, ' triangle', tanhalf_vos)
    check('three-read loop: leftover turn = the triangle\'s excess (tan of half, rational)', sp.simplify(abs(tanhalf_loop) - tanhalf_vos) == 0)
    E = 2 * sp.atan(tanhalf_vos)
    print(f'  excess E = {sp.N(E, 12)}; on a sphere of radius R the area is E*R^2 (Girard): the curvature in thumbs')
print('ALL OK' if ok else 'SOME FAILED')
