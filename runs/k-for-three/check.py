"""What K would be for three members at once: places on the whole of a, b and c, and not on one read.  plans/k-for-three.md.
   python3 -I runs/k-for-three/check.py > runs/k-for-three/check.txt
A place is a, b, c up to a common factor.  A line through the places is a read, kept here as the three numbers (p, q, r) with
p a + q b + r c = 0.  "Alike" is by a move of the whole that takes reads to reads and the set of places to itself."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product
from math import acos, atan2, cos, factorial, log, log2, pi, sin, sqrt, tan

class Q5:                                                  # x + y√5, exact
    def __init__(s, x, y=0): s.x, s.y = F(x), F(y)
    def __add__(s, o): return Q5(s.x + o.x, s.y + o.y)
    def __sub__(s, o): return Q5(s.x - o.x, s.y - o.y)
    def __mul__(s, o): return Q5(s.x * o.x + 5 * s.y * o.y, s.x * o.y + s.y * o.x)
    def __neg__(s): return Q5(-s.x, -s.y)
    def inv(s): n = s.x * s.x - 5 * s.y * s.y; return Q5(s.x / n, -s.y / n)
    def zero(s): return s.x == 0 and s.y == 0
    def sign(s):
        a, b = (s.x > 0) - (s.x < 0), (s.y > 0) - (s.y < 0)
        if a * b >= 0: return a or b
        return a if s.x * s.x > 5 * s.y * s.y else b
    def key(s): return (s.x, s.y)
O_, I_ = Q5(0), Q5(1)
PHI, IPHI = Q5(F(1, 2), F(1, 2)), Q5(F(-1, 2), F(1, 2))     # the golden ratio, and one over it
def cross(u, v): return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
def dot(u, v): return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]
def norm(u):                                                # one name for a place, whatever the common factor
    lead = next(x for x in u if not x.zero()).inv(); return tuple((x * lead).key() for x in u)
def turn(l, v):                                            # half a turn about l, which on places is the mirror in the read l
    k = (dot(l, v) * dot(l, l).inv()); k = k + k; return tuple(a * k - b for a, b in zip(l, v))
def places(lines):                                         # how many places the reads cut the whole into: 1 + the sum of (reads through a crossing, less one)
    at = {}
    for i, j in combinations(range(len(lines)), 2): at.setdefault(norm(cross(lines[i], lines[j])), set()).update((i, j))
    through = [len(s) for s in at.values()]
    return 1 + sum(m - 1 for m in through), {m: through.count(m) for m in sorted(set(through), reverse=True)}
def side(lines, v):
    s = tuple(dot(l, v).sign() for l in lines); return max(s, tuple(-x for x in s))
def orbit(lines, v):                                       # every place the turns bring one place to
    seen, todo = {norm(v): v}, [v]
    while todo:
        u = todo.pop()
        for l in lines:
            w = turn(l, u)
            if norm(w) not in seen: seen[norm(w)] = w; todo.append(w)
    return list(seen.values())
q = lambda *v: tuple(Q5(x) for x in v)
ones = [q(1, 0, 0), q(0, 1, 0), q(0, 0, 1)]
swaps = [q(1, s, 0) for s in (1, -1)] + [q(0, 1, s) for s in (1, -1)] + [q(s, 0, 1) for s in (1, -1)]
gold = []
for s, t in product((1, -1), repeat=2):
    v = (I_, PHI * Q5(s), IPHI * Q5(t)); gold += [v, (v[2], v[0], v[1]), (v[1], v[2], v[0])]

print('1. Places alike on the whole of three members')
probe = (Q5(F(7, 3)), Q5(F(11, 13)), Q5(F(5, 17)))
for name, lines in (('a, b and c only, each nought', ones), ('and each two of them equal', ones + swaps), ('the golden set', ones + gold)):
    n, thr = places(lines); orb = orbit(lines, probe); met = {side(lines, v) for v in orb}
    print('  ', name.ljust(30), len(lines), 'reads cut', n, 'places; crossings by reads through them', thr, '; turns that keep the set', len(orb),
          '; every place met from one:', len(met) == n)
print('   With whole places held by turns of their own, the counts are the turns over those that keep one place:')
def counts(lines, order):
    out = {order, order // 2}                              # a place with no turn of its own, and one with a mirror
    at = {}
    for i, j in combinations(range(len(lines)), 2): at.setdefault(norm(cross(lines[i], lines[j])), set()).update((i, j))
    return out | {order // (2 * len(s)) for s in at.values()}
six = counts(ones + swaps, 24); sixty = counts(ones + gold, 60)
print('     a, b, c and their swaps', sorted(six), '; golden', sorted(sixty), '; the renaming and the signs alone', sorted({12, 6, 4, 3}))
print('     together', sorted(six | sixty | {12, 6, 4, 3}), '.  All else that is alike goes round one place (the finite turns: Klein 1884).')
three = [set(map(norm, t)) for t in combinations(ones + gold, 3) if all(dot(x, y).zero() for x, y in combinations(t, 2))]
print('   In the golden set', len(three), 'sets of three members each across from the others, each of the', len(ones + gold), 'in one of them:', sum(map(len, three)) == 15 == len(set.union(*three)))
print('   Of its 15 reads, those that have nothing to do with one of a, b, c (and so are a pair\'s):', sum(any(x.zero() for x in l) for l in ones + gold), 'and those are a = 0, b = 0, c = 0')
print('   Swapping a and b keeps the golden set:', {norm((l[1], l[0], l[2])) for l in ones + gold} == {norm(l) for l in ones + gold}, '; renaming a to b to c keeps it:', {norm((l[2], l[0], l[1])) for l in ones + gold} == {norm(l) for l in ones + gold})

# the same in decimals, for reads at any K
def fcross(u, v): return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
def fdot(u, v): return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]
def unit(u): n = sqrt(fdot(u, u)); return tuple(x / n for x in u)
def cut(polys, l):
    out = []
    for p in polys:
        d = [fdot(l, v) for v in p]
        if min(d) > -1e-9 or max(d) < 1e-9: out.append(p); continue
        for s in (1, -1):
            r = []
            for i in range(len(p)):
                a, b, da, db = p[i], p[(i + 1) % len(p)], s * d[i], s * d[(i + 1) % len(p)]
                if da > -1e-9: r.append(a)
                if (da > 1e-9 and db < -1e-9) or (da < -1e-9 and db > 1e-9): r.append(unit(tuple(x + (y - x) * da / (da - db) for x, y in zip(a, b))))
            out.append(r)
    return out
def area3(a, b, c): return 2 * atan2(abs(fdot(a, fcross(b, c))), 1 + fdot(a, b) + fdot(b, c) + fdot(c, a))
def fan(p): return [(p[0], p[i], p[i + 1]) for i in range(1, len(p) - 1)]
def area(p): return sum(area3(*t) for t in fan(p))
def moment(tris, deep):                                    # the weight, and the mean of v v^T over it, by cutting each three-cornered piece in four
    for _ in range(deep):
        nxt = []
        for a, b, c in tris:
            x, y, z = unit(tuple(p + q for p, q in zip(a, b))), unit(tuple(p + q for p, q in zip(b, c))), unit(tuple(p + q for p, q in zip(c, a)))
            nxt += [(a, x, z), (x, b, y), (z, y, c), (x, y, z)]
        tris = nxt
    W, M = 0., [[0.] * 3 for _ in range(3)]
    for t in tris:
        w = area3(*t); W += w; m = unit(tuple(map(sum, zip(*t))))
        for v, k in [(m, .75)] + [(x, 1 / 12) for x in t]:  # middle and corners, right to the next order
            for i in range(3):
                for j in range(3): M[i][j] += w * k * v[i] * v[j]
    return W, M
def kept(polys, deep):                                     # the share of information kept: |mean of v v^T - 1/3|^2 against 2/3, by weight
    top = tot = 0.
    for p in polys:
        W, M = moment(fan(p), deep); m = [[M[i][j] / W - (i == j) / 3 for j in range(3)] for i in range(3)]
        top += W * sum(x * x for r in m for x in r); tot += W
    return top / tot / (2 / 3)
E3 = ((1., 0., 0.), (0., 1., 0.), (0., 0., 1.))
def pairreads(K, which=(0, 1, 2)):                         # the K - 1 edges between home and what lies across, on each pair's read
    out = []
    for j in range(1, K):
        c, s = cos(j * pi / 2 / K), sin(j * pi / 2 / K)
        out += [l for i, l in enumerate(((s, -c, 0.), (0., s, -c), (-c, 0., s))) if i in which]
    return out
def cells(K, which=(0, 1, 2)):
    polys = [list(E3)]
    for l in pairreads(K, which): polys = cut(polys, l)
    return polys

print('\n2. Reads at K, one to each pair, kept together: places in the triangle with none negative (the other three are the same)')
print('   K   reads\' answers  places  3K²-3K+1  met in threes  largest over smallest  bits left   3 log2 K')
for K in (1, 2, 3, 4, 5, 6, 8, 12, 16):
    p = cells(K); A = [area(x) for x in p]; t = [tan(j * pi / 2 / K) for j in range(1, K)]
    T = sum(abs(x * y * z - 1) < 1e-9 for x in t for y in t for z in t); S = sum(A)
    print('  %2d %10d %11d %9d %11d %18.3f %14.3f %10.3f' % (K, K ** 3, len(p), 3 * K * K - 3 * K + 1, T, max(A) / min(A), -sum(x / S * log2(x / S) for x in A), 3 * log2(K)), '' if len(p) == 3 * K * K - 3 * K + 1 - T and abs(S - pi / 2) < 1e-9 else '  !!')
print('   Three edges meet in one place where their three slopes multiply to 1 (Ceva).  In the whole there are four times as many places:')
print('   4, 24, 76, 144, ...  Past K = 2 that is more than sixty, and at least 4(2K² - K), more than the 4K that can touch one place, so they are never alike.')
odd = [K for K in range(2, 61) if sum(abs(round((z := 2 * K / pi * atan2(1, tan(i * pi / 2 / K) * tan(j * pi / 2 / K)))) - z) < 1e-9 for i in range(1, K) for j in range(1, K)) != (0 if K % 2 else 3 * K - 5)]
print('   Met in threes: 3K - 5 for an even K and none for an odd one, tried at every K from 2 to 60; exceptions:', odd or 'none')

print('\n3. One number about one place, at any K')
# the slope told from the nexus, first way toward a, √3 (b - c) / (2a - b - c); its square is a fraction, so it is told by square and sign
lean = lambda a, b, c: ('across' if 2 * a == b + c else (3 * F(b - c) ** 2 / F(2 * a - b - c) ** 2, (F(b - c) / F(2 * a - b - c) > 0) - (F(b - c) / F(2 * a - b - c) < 0)))
print('   about c the number is b/a, and c is not told.  About a = b = c it is √3(b - c)/(2a - b - c), and how far the three are from equal is not told:')
print('     square and sign at a, b, c:', [tuple(map(str, lean(*v))) for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))], ': 0, -√3 and √3, a third of the ring apart')
print('     the same for (1 + t, 1 + 2t, 1 + 4t) at t = 1/10, 1, 100:', len({lean(1 + t, 1 + 2 * t, 1 + 4 * t) for t in (F(1, 10), F(1), F(100))}) == 1)

print('\n4. What a set of places misses of the whole, the quantization loss carried to three (1 less the kept share of a², b², c², ab, bc, ca)')
whole = [[tuple(x * s for x, s in zip(v, (1, s1, s2))) for v in E3] for s1 in (1, -1) for s2 in (1, -1)]
f = lambda v: tuple(x.x.__float__() + sqrt(5) * float(x.y) for x in v)
def pieces(lines, base=None):
    ps = [list(p) for p in (base or whole)]
    for l in lines: ps = cut(ps, unit(l))
    return ps
def missed(groups, deep):
    top = tot = 0.
    for g in groups:
        W, M = moment([t for p in g for t in fan(p)], deep); m = [[M[i][j] / W - (i == j) / 3 for j in range(3)] for i in range(3)]
        top += W * sum(x * x for r in m for x in r); tot += W
    return 1 - top / tot / (2 / 3)
def together(ps, name):                                    # pieces that are one place
    d = {}
    for p in ps:
        m = unit(tuple(map(sum, zip(*p)))); d.setdefault(name(m), []).append(p)
    return list(d.values())
fine = pieces([f(l) for l in swaps]); g60 = pieces([f(l) for l in gold])
pair = lambda K: 1 - (sin(pi / 2 / K) / (pi / 2 / K)) ** 2
def as_pair(x): lo, hi = 1., 500.; [(lo := m) if pair(m) > x else (hi := m) for _ in range(60) for m in [(lo + hi) / 2]]; return lo
rows = [('3, which is greatest', together(fine, lambda m: max(range(3), key=lambda i: abs(m[i])))),
        ('4, on which side of nought', [[p] for p in whole]), ('24, their order and sides', [[p] for p in fine]), ('60, the golden set', [[p] for p in g60])]
for name, g in rows:
    x = missed(g, 4); print('   alike:', name.ljust(28), len(g), 'places miss %.4f' % x, ', a pair\'s at K = %.2f' % as_pair(x) if x < pair(1) else ', more than a pair\'s at K = 1')
for K in (1, 2, 3, 4, 5, 6, 8, 16):
    ps = [[p] for p in cells(K)]; x = missed(ps, 3)
    print('   one read to each pair, K = %2d: %.4f' % (K, x), '; a pair\'s own at that K %.4f' % pair(K), '; times K² %.3f and %.3f' % (x * K * K, pair(K) * K * K))
def about_c(K):                                            # places between two reads through c, the two sides of c = 0 together
    ps = pieces(pairreads(K, (0,)) + [(cos(j * pi / 2 / K), sin(j * pi / 2 / K), 0.) for j in range(1, K)])
    return together(ps, lambda m: int((atan2(m[1], m[0]) % pi) / (pi / 2 / K)))
print('   one read alone, about c:', ', '.join('K = %d %.4f' % (K, missed(about_c(K), 3)) for K in (1, 2, 4, 16)), ': it stops short, since c is not told')

for n in (30, 60):
    x = 1 - 1 / n; print('   a round place one part in %d of the whole misses %.4f' % (n, 1 - (x * (1 + x) / 2) ** 2), '' if n == 60 else ', so thirty or fewer miss more than the sixty do')

print('\n5. A place is no small copy of the whole')
tri = lambda p, q, r: [acos(max(-1, min(1, fdot(unit(fcross(x, y)), unit(fcross(x, z)))))) * 180 / pi for x, y, z in ((p, q, r), (q, r, p), (r, p, q))]
for name, t in (('one of the 4', whole[0]), ('one of the 24', cells(2)[0]), ('one of the 60', g60[0])):
    an = tri(*t); print('  ', name.ljust(14), 'corners', ' '.join('%.1f' % x for x in sorted(an)), '; their sum less 180 is %.1f, its share of the whole one part in %.3f' % (sum(an) - 180, 360 / (sum(an) - 180)))
print('   so a place with the same corners has the same weight (Girard 1629), and none is another made smaller.  On a pair\'s read every place is every other, made longer or shorter.')
mids = [unit(tuple(x + y for x, y in zip(E3[i], E3[j]))) for i, j in ((0, 1), (1, 2), (2, 0))]
print('   the triangle cut at its three nexuses: the middle piece against a corner one %.3f; laid flat, by shares, they are equal' % (area3(*mids) / area3(E3[0], mids[0], mids[2])))
print('   the 24 cut the read from c through a = b = c at %.2f and 90 degrees: no set of places on the whole gives every read its own K places' % (acos(1 / sqrt(3)) * 180 / pi))

print('\n6. Any count of members, a read at K to each pair')
for n in range(2, 7):
    base = [F(3 ** i + i, 7) for i in range(n)]; got = {}
    for s in product((1, -1), repeat=n - 1):
        for p in permutations(range(n)):
            v = [base[p[i]] * ((1,) + s)[i] for i in range(n)]
            got.setdefault(1, set()).add(tuple((v[i] * v[j] > 0) for i, j in combinations(range(n), 2)))
            got.setdefault(2, set()).add(tuple((v[i] * v[j] > 0, abs(v[i]) > abs(v[j])) for i, j in combinations(range(n), 2)))
    print('   n =', n, ': K = 1', len(got[1]), '= 2^(n-1)', len(got[1]) == 2 ** (n - 1), '; K = 2', len(got[2]), '= 2^(n-1) n!', len(got[2]) == 2 ** (n - 1) * factorial(n), '; all met from one place by its renamings and sides, so alike')

print('\n7. The handover, ½(s - 1/s) at K = 2, on each of the three relations of a, b and c')
for a, b, c in ((1, 2, 3), (2, 6, 4), (1, 1, 5), (3, 5, 7)):
    r = [F(b, a), F(c, b), F(a, c)]; h = [(x - 1 / x) / 2 for x in r]
    print('  ', (a, b, c), ': b/a, c/b, a/c', *map(str, r), 'multiply to', r[0] * r[1] * r[2], '; handed over', *map(str, h), 'multiply to', h[0] * h[1] * h[2])
print('   three relations of three members multiply to 1; handed over they do not, so they are no longer three members standing together')

print('\n8. Kinds of place, one read to each pair at K, kept together: places met from one another by renaming a, b and c and by the sides')
print('   K  in the whole  kinds  (k² + 1)/2  most of one kind  two at random alike  largest over smallest  largest over the even share  nearest miss: slopes multiply to')
for K in list(range(1, 13)) + [16, 24]:
    ps = cells(K); A = [area(p) for p in ps]; even = sum(A) / len(A); t = [tan(j * pi / 2 / K) for j in range(1, K)]; kinds = {}
    for p, x in zip(ps, A): kinds.setdefault((len(p), round(x / even, 6), tuple(round(v, 6) for v in sorted(unit(tuple(map(sum, zip(*p))))))), []).append(p)
    size = [4 * len(v) for v in kinds.values()]; k = K if K % 2 else K - 1
    miss = min(((abs(log(x * y * z)), x * y * z) for x, y, z in combinations_with_replacement(t, 3) if x * y * z - 1 > 1e-9), default=(0, 0))[1]
    print('  %2d %12d %7d %11d %17d %20.3f %22.5g %28.3f' % (K, 4 * len(ps), len(kinds), (k * k + 1) // 2, max(size), sum(x * x for x in size) / (4 * len(ps)) ** 2, max(A) / min(A), max(A) / even), '%28.6f' % miss if miss else '', '' if len(kinds) == (k * k + 1) // 2 and max(size) <= 24 else ' !!')
print('   k is K or, for an even K, one less.  A renaming round keeps the middle place and a swap the K places its line goes through, for an odd K; for an even K')
print('   those lines are edges and none is kept.  So of six ways to rename, the kinds are (3K² - 3K + 1 + 3K + 2)/6 and (3K² - 6K + 6)/6, given the counts above.')

print('\n9. Three edges meet, one from each read, only where one slope is 1 and the other two are s and 1/s, at every K')
err = 0
for i in range(1, 40):
    for j in range(1, 40):
        for k in range(1, 40):
            x, y, z = i * pi / 81, j * pi / 83, k * pi / 85; S = x + y + z
            err = max(err, abs(cos(x) * cos(y) * cos(z) - sin(x) * sin(y) * sin(z) - sqrt(2) / 4 * (cos(S - pi / 4) + sum(cos(S - 2 * u + pi / 4) for u in (x, y, z)))))
print('   tan x tan y tan z = 1 is four cosines adding to nothing, of e = x + y + z - π/4 and f, g, h = x + y + z - 2x + π/4 and so on, f + g + h = e + π; widest miss of the identity under 1e-14:', err < 1e-14)
for N in (30, 42):                                         # the angles as multiples of π/N; x is then a multiple of π/(4N), counted in those
    c = [cos(j * pi / N) for j in range(2 * N)]; n = 0; other = set()
    for f, g, h in combinations_with_replacement(range(2 * N), 3):
        e = (f + g + h - N) % (2 * N)
        if abs(c[e] + c[f] + c[g] + c[h]) < 1e-12:
            n += 1; xs = [(2 * (e - u) + N) % (4 * N) for u in (f, g, h)]
            if all(0 < x < 2 * N for x in xs) and N not in xs: other.add(tuple(xs))
    print('   all four multiples of π/%d:' % N, n, 'ways to nothing; with three slopes over 0 and none of them 1:', len(other) or 'none')
print('   Conway and Jones (1976, Theorem 7): the cosines cancel two and two, or are a zero and three a third of the round apart, or are all multiples of π/30 or π/42.')
print('   Two and two leaves a slope of 1; with f + g + h = e + π the zero and three are multiples of π/6, so in the thirty; and the rest is tried above.')
print('   So 3K - 5 meetings for an even K and none for an odd one hold at every K, and with them the counts of sections 2 and 8.')
