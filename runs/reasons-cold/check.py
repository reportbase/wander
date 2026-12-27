"""The points of plans/reasons-cold.md that arithmetic settles. A second or two."""
from fractions import Fraction as F
from math import pi, tan
# [1] Places alike, a quarter round changes only the names, the weight even: and not the Cauchy till crossing names them.
def lem(x, n=20000):                                   # time from the middle to height x of the swing whose pull is its cube
    import math                                        # x = sin u takes out the root at the top: dt = du / sqrt(1 + x^2)
    U = math.asin(x); return sum(1/math.sqrt(1 + math.sin(U*(i + .5)/n)**2) for i in range(n))*U/n
T = lem(1.0)
def height(t, lo=0.0, hi=1.0):
    for _ in range(40):
        m = (lo + hi)/2; lo, hi = (m, hi) if lem(m, 2000) < t else (lo, m)
    return (lo + hi)/2
print('[1] K = 8, edges 1 to 3. the cubic swing, height now over height a quarter round on:',
      [round(height(T*j/8)/height(T*(8 - j)/8), 3) for j in (1, 2, 3)], ' the Cauchy:', [round(tan(pi*j/16), 3) for j in (1, 2, 3)])
# [2] The weight that a stretch without end keeps need not lie where it draws the places.
step = lambda p: (4*p[0], p[1], p[2]/4)
def norm(p): s = sum(map(abs, p)); return tuple(x/s for x in p)
p = (F(1), F(1), F(1))
for _ in range(20): p = norm(step(p))
print('[2] a:b:c to 4a:b:c/4, twenty times from 1:1:1:', [round(float(x), 6) for x in p], '; all a and all b stay:',
      norm(step((F(1), F(0), F(0)))) == (1, 0, 0), norm(step((F(0), F(1), F(0)))) == (0, 1, 0))
# [3] b:c and c:a tell a place only where c is there.
cr = lambda u, v: u[0]*v[1] == u[1]*v[0]
P = [(F(1), F(k), F(0)) for k in range(1, 6)]
print('[3] five places with no c: b:c the same for all', all(cr(p[1:], P[0][1:]) for p in P), ', c:a the same', all(cr((p[2], p[0]), (P[0][2], P[0][0])) for p in P))
# [4] Two places of a ring change places without meeting: half round. So "two can change places" rules out a ring too.
q = lambda t: (t + F(1, 2)) % 1
print('[4] on a ring half a round changes 0 and 1/2 over:', q(F(0)) == F(1, 2), q(F(1, 2)) == 0, '; on the way they stay half a round apart')
# [5] Four goes that come home do not stop a move from turning a row round; two goes keep the order either way.
r = lambda x: -x
print('[5] a move that turns a row round, x to -x: home after two goes and after four', r(r(3)) == 3, r(r(r(r(3)))) == 3, ', and it moves 3', r(3) != 3)
# [6] The flat stage: slides take any place to any other and keep a weight, and no slide's steps come home.
print('[6] slides by 1/7: home after some count up to 10,000?', any(F(n, 7) == 0 for n in range(1, 10001)))
