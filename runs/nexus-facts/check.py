"""What the nexus does, and which of it is one fact (plans/nexus-facts.md, 27 Dec 2026). Exact, by symbols and in
fractions, but where a line says "computed". Every piece is classical; this shows which statements go together and is
evidence of nothing about the world. Run: python3 -I runs/nexus-facts/check.py"""
from fractions import Fraction as F
from itertools import permutations
from math import acos, atan, log, pi, sqrt
import math
import sympy as sp
from mpmath import mp, mpf, ellipfun, ellipk, findroot

s, t = sp.symbols('s t', positive=True)
al = sp.symbols('alpha', real=True)

print('1. Two facts, "the swap leaves it" and "half way", and the laws under which they are one place')
# laws by which a and b recombine and home and the horizon are the ends: s + t = (s + t + alpha s t)/(1 - s t)
rel = lambda x, y, A=al: (x + y + A * x * y) / (1 - x * y)
mid = sp.solve(sp.denom(sp.together(rel(s, s))), s)
print('   overlap alpha, any: twice the place is the horizon at s =', mid, '; the swap s -> 1/s leaves s =',
      sp.solve(sp.Eq(1 / s, s), s))
T = sp.symbols('T', positive=True)
relT = lambda x, y: (x + y) / (1 - x * y / T**2)
print('   one a counted as T b  : twice the place is the horizon at s =', sp.solve(sp.denom(sp.together(relT(s, s))), s),
      '; the swap leaves s =', sp.solve(sp.Eq(1 / s, s), s), ': one place only if T = 1')

print('2. The nexus as home: what a ratio s is, told from there')
inv = sp.solve(sp.numer(sp.together(rel(s, t))), t)[0]            # what undoes s
back = sp.simplify(rel(s, inv.subs(s, 1)))
print('   with overlap alpha    :', sp.factor(back))
print('   difference over total : (s - 1)/(s + 1), the same only at alpha =',
      sp.solve(sp.numer(sp.together(back - (s - 1) / (s + 1))), al))
swapped = sp.together(back + back.subs(s, 1 / s))
print('   swapping the names only turns its sign, only at alpha =',
      sorted(set(sp.solve(sp.numer(swapped), al)), key=str))
for v in (F(1, 3), F(3), F(5, 7)):
    b, a = v / (1 + v), 1 / (1 + v)
    assert (v - 1) / (1 + v) == b - a
print('   at alpha = 0 it is b - a on the chord a + b = 1, in fractions (1/3 gives -1/2, 3 gives 1/2)')
mp.dps = 25
Q = ellipk(mpf(1) / 2); h = lambda w: ellipfun('cn')(w, m=mpf(1) / 2); S = lambda w: h(Q - w) / h(w)
w = findroot(lambda z: S(z) - 3, Q * mpf('.7'))
print('   the lemniscate rule, which does not recombine a and b: s = 3 told from its nexus is',
      mp.nstr(S(w - Q / 2), 6), 'and not 1/2; the swap still only turns the sign:',
      mp.nstr(S((Q - w) - Q / 2), 6), '(computed)')

print('3. The chord is how the relation space looks from the nexus')
x = sp.symbols('x', real=True)
a, b = (1 - x) / 2, (1 + x) / 2
print('   density per unit of share 1/(a^2 + b^2) =', sp.factor(sp.simplify(1 / (a**2 + b**2))),
      ', x = b - a : the Cauchy with its home at the nexus, 2 there and 1 at each end')

print('4. Total and difference')
A, B = sp.symbols('A B', real=True)
z = sp.expand((A + sp.I * B) * (1 - sp.I))
one = (sp.re(z), sp.im(z)); two = sp.expand(z * (1 - sp.I))
print('   (a, b) told from the nexus: (', one[0], ',', one[1], '), its norm',
      sp.factor(sp.expand(one[0]**2 + one[1]**2)))
print('   told so twice             : (', sp.re(two), ',', sp.im(two), '), the pair again, a quarter turn on, times 2')

print('5. Where a change of ratio crosses the most of the weight')
for n in (2, 3, 4):
    v = sp.symbols('v1:%d' % n, positive=True)
    f = sp.prod(v) / (1 + sum(q**2 for q in v))**sp.Rational(n, 2)
    g = [sp.simplify(sp.diff(sp.log(f), q).subs({r: 1 for r in v})) for q in v]
    H = sp.hessian(sp.log(f).subs({q: sp.exp(q) for q in v}), v).subs({q: 0 for q in v})
    print('  ', n, 'members: per change of the logs of the ratios the weight is the members multiplied together,',
          'level where all are equal:', all(q == 0 for q in g), ', and greatest there:', H.is_negative_definite)

print('6. Three members, from the place where all are equal')
p = sp.Matrix(sp.symbols('a b c', positive=True)); one3 = sp.Matrix([1, 1, 1]) / sp.sqrt(3)
off = p / p.dot(one3) - one3
share = p / sum(p)
print('   the offset from the triple nexus has the parts sqrt(3) (share - 1/3) along a, b and c:',
      sp.simplify(off - sp.sqrt(3) * (share - sp.ones(3, 1) / 3)) == sp.zeros(3, 1))
ways = [sp.Matrix([3 * int(i == j) - 1 for i in range(3)]) / sp.sqrt(6) for j in range(3)]   # square to the nexus, toward each member
print('   so the slope toward each member is (3/sqrt(2)) (share - 1/3):',
      all(sp.simplify(off.dot(ways[j]) - 3 / sp.sqrt(2) * (share[j] - sp.Rational(1, 3))) == 0 for j in range(3)))
def slope(u, v):
    u, v = sp.Matrix(u), sp.Matrix(v); d = u.dot(v)
    return sp.sqrt(sp.Rational(u.dot(u) * v.dot(v), d**2) - 1)
print('   it stands at slope', slope((1, 0, 0), (1, 1, 1)), 'from each member and',
      slope((0, 1, 1), (1, 1, 1)), 'from the nexus of the other two; multiplied they are 1, so those two lie across')
print('   read from a member the way to it holds', round(acos(1 / sqrt(3)) / (pi / 2), 6), 'of the weight, not half')
print('   the renaming a to b to c leaves, with none negative, only a = b = c:',
      [list(v.T) for v in sp.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]]).eigenvects()[0][2]]
      if sp.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]]).eigenvects()[0][0] == 1 else '')
print('   the three lines a = b, b = c, a = c cut the triangle into', len(list(permutations('abc'))),
      'alike pieces, one for each order of a, b and c')
seen = {(u > v, v > w_, w_ > u) for u, v, w_ in permutations((1, 2, 3))}
print('   so three reads at K = 2, one to a pair, leave', len(seen), 'answers of', 2**3,
      ': round in a ring, a over b over c over a, cannot be')

print('7. A plate with a weight at each corner, held at one point; and three pulls on one knot')
A3, B3, C3, x3, y3 = sp.symbols('A B C x y', positive=True)
corners = [sp.Matrix(q) for q in ((0, 0), (1, 0), (sp.Rational(1, 2), sp.sqrt(3) / 2))]
tip = sum((m * (q - sp.Matrix([x3, y3])) for m, q in zip((A3, B3, C3), corners)), sp.zeros(2, 1))
at = sp.solve(list(tip), [x3, y3], dict=True)[0]
sh = [m / (A3 + B3 + C3) for m in (A3, B3, C3)]
want = sum((m * q for m, q in zip(sh, corners)), sp.zeros(2, 1))
print('   the plate tips no way at one point only, the shares laid on it:',
      sp.simplify(sp.Matrix([at[x3], at[y3]]) - want) == sp.zeros(2, 1),
      '; the same at ten times the size:', all(sp.simplify(at[q].subs({A3: 10 * A3, B3: 10 * B3, C3: 10 * C3},
                                               simultaneous=True) - at[q]) == 0 for q in (x3, y3)),
      '; all equal, the middle:', [at[q].subs({A3: 1, B3: 1, C3: 1}) for q in (x3, y3)])
# On a ball of radius R and not on a point: the plate, of no weight and no thickness, rolls with no slipping. It rests
# only where its loads' middle is plumb with the place it touches at; both lie in the plate, so they are one place unless
# the plate stands upright. Then, at tilt T, roll it e from there in any direction (ph) and ask how high the middle is.
R_, e, ph = sp.symbols('R e phi', positive=True); T_ = sp.symbols('T', real=True)
n = sp.Matrix([sp.sin(T_), 0, sp.cos(T_)])
d = sp.cos(ph) * sp.Matrix([sp.cos(T_), 0, -sp.sin(T_)]) + sp.sin(ph) * sp.Matrix([0, 1, 0])
n1, d1 = n * sp.cos(e / R_) + d * sp.sin(e / R_), d * sp.cos(e / R_) - n * sp.sin(e / R_)
high = sp.series((R_ * n1 - e * d1)[2], e, 0, 3).removeO()
print('   on a ball it rests there by itself: rolled e off, any way, its loads rise by',
      sp.simplify(high - R_ * sp.cos(T_)), ', more than nothing for any tilt under a right angle')
# With a weight W of its own, on its middle, it rests on the line from there to the shares, W/(W + the three) of the way back.
W_ = sp.symbols('W', positive=True); mid = sum(corners, sp.zeros(2, 1)) / 3; three = A3 + B3 + C3
own = (three * want + W_ * mid) / (three + W_)
print('   with a weight W of its own it rests so much of the way back to its middle:',
      sp.factor(sp.simplify((own - want)[0] / (mid - want)[0])), ', the same up as along:',
      sp.simplify((own - want)[0] / (mid - want)[0] - (own - want)[1] / (mid - want)[1]) == 0,
      '; all three ten times as large:', sp.factor(W_ / (10 * three + W_)))
def told(p_, q_, r_):                       # the knot at rest: the pulls close into a triangle, its corners tell them
    ang = lambda o, u, v: acos((u * u + v * v - o * o) / (2 * u * v))
    return [pi - ang(p_, q_, r_), pi - ang(q_, p_, r_), pi - ang(r_, p_, q_)]
for p3 in ((1, 1, 1), (5, 5, 5), (3, 4, 5), (6, 8, 10)):
    print('   pulls', p3, ': the angles between the other two strings, in degrees', [round(v * 180 / pi, 3) for v in told(*p3)])
def solid(u, v, w_):                        # van Oosterom and Strackee 1983
    u, v, w_ = [sp.Matrix(q) / sp.sqrt(sum(i * i for i in q)) for q in (u, v, w_)]
    return 2 * atan(float(abs(sp.Matrix.hstack(u, v, w_).det()) / (1 + u.dot(v) + v.dot(w_) + u.dot(w_))))
over = solid((1, 0, 0), (1, 1, 0), (1, 0, 1)) / (pi / 2)
print('   one member more than the other two together:', round(over, 5), 'of the weight each; the knot rests in the other',
      round(1 - 3 * over, 5), ', the middle, a quarter of the triangle by its area')

print('8. For how many members is the place where all are equal an edge of a read from one of them?')
# cos^2 = 1/n, so cos of twice the turn is 2/n - 1, rational; a part of the round only at 0, 1/2, 1 (Niven)
ok = [n for n in range(2, 10001) if abs(F(2, n) - 1) in (F(0), F(1, 2), F(1))]
print('   n up to 10,000:', ok, '; n = 2 half way (every even K), n = 4 two thirds of the way (K = 3, 6, 9, ...),',
      'and no other at any K')
for n in (2, 3, 4, 5): print('     n =', n, ': slope sqrt(%d),' % (n - 1), round(atan(sqrt(n - 1)) / (pi / 2), 6), 'of the way')
print('9. What the plate can tell of its own faults (made for essay 70)')
f_ = sp.symbols('f', positive=True); part = lambda *v: [q / sum(v) for q in v]
once = part(f_ * A3, B3, C3)                # f times too hard: move every weight round one corner, and count the shares back
for name, moved in (('on whatever stands at one corner', part(f_ * C3, A3, B3)), ('on a itself, wherever it stands', part(C3, f_ * A3, B3))):
    off = [sp.simplify(p - q) for p, q in zip(once, (moved[1], moved[2], moved[0]))]
    print('   acting f times as hard', name, ': the weights moved round one corner give the same shares:',
          'at any f' if all(o == 0 for o in off) else 'only at f = ' + str(sp.solve(off, f_)[0][0]),
          '; and all three ten times as large, at any f')
print('10. A read whose home is the nexus (Tom: "proceed")')
told = lambda p, h: (p[0] * h[0] + p[1] * h[1], p[1] * h[0] - p[0] * h[1])      # (a, b) told with the pair h as home; its slope is second over first
HA, HN = (1, 0), (1, 1); sgn = lambda x: (x > 0) - (x < 0)
every = [(a, b) for a in range(-20, 21) for b in range(-20, 21) if (a, b) != (0, 0)]; inside = [(a, b) for a, b in every if a * b and a * a != b * b]
print('   homes the swap of names leaves, b/a =', *sorted({F(b, a) for a, b in every if a * a == b * b}), '; told from the nexus the swap turns the sign and nothing else:',
      all((lambda x, y: x[0] * y[1] == -x[1] * y[0])(told((a, b), HN), told((b, a), HN)) for a, b in every))
print('   told from the nexus a and b are at', *(F(*reversed(told(h, HN))) for h in ((1, 0), (0, 1))), ', and told from a the nexus and what lies across from it are at 1 and -1: each two are the nexuses of the other')
side = lambda p, h: (lambda x, y: x * y > 0)(*told(p, h)); far = lambda p, h: (lambda x, y: y * y > x * x)(*told(p, h))      # side of home; past the K = 2 edge
print('   two answers, the side of home and the K = 2 place, over', len(inside), 'pairs:')
print('     from a:      the side is "a and b of one sign":', all(side(p, HA) == (p[0] * p[1] > 0) for p in inside), '; the place is "b the greater":', all(far(p, HA) == (p[1] ** 2 > p[0] ** 2) for p in inside))
print('     from the nexus: the side is "b the greater":', all(side(p, HN) == (p[1] ** 2 > p[0] ** 2) for p in inside), '; the place is "a and b of opposite sign":', all(far(p, HN) == (p[0] * p[1] < 0) for p in inside))
print('   edges right round, home at a and home at the nexus, and places left when each leaves its place of K and not its side:')
for K in range(1, 9):
    M = 8 * K; ea = {4 * j for j in range(2 * K)}; en = {(2 * K + 4 * j) % M for j in range(2 * K)}      # M parts right round, 2K to a thumb
    slot = lambda x, h: min((x - h) % M, (h - x) % M) // 4
    print('     K =', K, ':', 'the same edges' if ea == en else 'half a place apart, none the same' if not ea & en else 'other', '; told apart', len({(slot(x, 0), slot(x, 2 * K)) for x in range(1, M, 2)}), 'of', len(ea | en))
hand = all((b * b - a * a) * (x * x - y * y) == 2 * a * b * 2 * x * y for a, b in every for x, y in [told((a, b), HN)])
print('   the handover ½(s - 1/s) is the slope told from the nexus and doubled:', hand)
p_, q_, k_ = sp.symbols('p q k', positive=True); u = sp.symbols('u', real=True)
shapes = sp.solve(sp.expand((p_ - k_ * u) * u - (-k_ + q_ * u)), u)        # x -> (p x - k y, q y - k x), a shape (1, u) kept
print('   two things joined, each pulled back by its own p or q and by the other through k: the two shapes kept multiply to', sp.simplify(shapes[0] * shapes[1]),
      ', so they lie across; handed over each is', *{sp.simplify((v - 1 / v) / 2) for v in shapes}, '; alike, p = q, they are at', *sorted(sp.simplify(v.subs(q_, p_)) for v in shapes))
print('11. The names taken off, and the two changed over (made for essay 72)')
print('   answers left when an answer and what the swap of names makes of it are taken as one:')
for K in range(1, 9):
    M = 8 * K; parts = range(1, M, 2)      # as above: a at 0, the nexus at 2K, b at 4K; the swap takes x to 4K - x
    say = lambda x, h: (((x - h) % M) < M // 2, min((x - h) % M, (h - x) % M) // 4)
    sets = {n: {frozenset((say(x, h), say((4 * K - x) % M, h))) for x in parts} for n, h in (('a', 0), ('n', 2 * K))}
    cut = lambda h: {frozenset(x for x in parts if frozenset((say(x, h), say((4 * K - x) % M, h))) == s) for s in sets['a' if h == 0 else 'n']}
    print('     K =', K, ': from a', len(sets['a']), ', from the nexus', len(sets['n']), ', of 2K =', 2 * K, '; the same parts of the ring:', cut(0) == cut(2 * K))
s_, h_, l_ = sp.symbols('s h l', positive=True)
at = lambda v, h: (v - h) / (1 + v * h); both = lambda t, r: sp.factor(sp.simplify((t + r) / (1 - t * r)))
print('   home a step off, at h, the two changed over: s and 1/s told from it relate to', both(at(s_, h_), at(1 / s_, h_)), ', whatever s is; at h = 1, the nexus:', both(at(s_, 1), at(1 / s_, 1)))
print('   one side counted l times, told from the nexus: they relate to', both(at(l_ * s_, 1), at(l_ / s_, 1)), ', which goes with s; as ratios from a they are l*s and l/s, their product', sp.simplify(l_ * s_ * l_ / s_), 'and their quotient', sp.simplify(l_ * s_ / (l_ / s_)))
off_ = F(21, 20); tell = lambda v: F(v - 1, v + 1); rel = lambda t, r: (t + r) / (1 - t * r)
deg = lambda t: math.degrees(math.atan(float(t)))      # the hanger's tilt, a writer's
print('   a side counted', off_, 'times, the hanger\'s tilt before and after the two are changed over, and the two tilts together, in degrees:')
for v in (F(1), F(2), F(5), F(20)):
    t1, t2 = tell(off_ * v), tell(off_ / v); print(f'     s = {v}: {deg(t1):+.2f} and {deg(t2):+.2f}, together {deg(rel(t1, t2)):.2f}')
hoff = sp.solve(sp.Eq((1 - h_**2) / (2 * h_), sp.Rational(*(lambda q: (q.numerator, q.denominator))(rel(tell(off_), tell(off_))))), h_)
print('   the home that is as far off for two that are level: h =', *hoff, '; for it the two together are the same at every s')
print('   homes that leave one same pair of kept places, the two changed over between the reads, lie at most this far apart, in places, up to the other end of the same read:', end=' ')
u = 12; most = []      # u parts to a place; home e parts from the nexus, the first thing at x2/2 parts and at -x2/2 once the two are changed over
for K in range(2, 9):
    R = 2 * K * u; H = R // 2; kept = {}
    for e in range(H):
        for x2 in range(1, 2 * R, 2): kept.setdefault((((x2 - 2 * e) % (2 * R)) // (2 * u), ((-x2 - 2 * e) % (2 * R)) // (2 * u)), set()).add(e)
    most.append(max(H - max((b - a) % H or H for a, b in zip(q, q[1:] + q[:1])) for q in map(sorted, kept.values())))
print(*sorted({F(m, u) for m in most}), 'at every K from 2 to 8, home taken in twelfths of a place, so under one place')
