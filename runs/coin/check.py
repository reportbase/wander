# A unit carried in by a coin in a photograph (section 9, "The zero: a unit carried in"; C9.6; section 6, "B = A and B*"), and coin.html (plans/claim-demos.md, section 32). 27 December 2026.
# A camera straight above a table, D away, puts a point (x, y) at height h above the table at (x, y)/(D - h) in the photograph. Things lie flat on the table. A coin of known width gives every one of them a size. All in fractions.
import random
from fractions import Fraction as F
random.seed(32)
q = lambda lo, hi: F(random.randint(lo*360, hi*360), 360)
def photo(p, h, D): return (p[0]/(D - h), p[1]/(D - h))
d2 = lambda a, b: (a[0] - b[0])**2 + (a[1] - b[1])**2
def area(P): return abs(sum(P[i][0]*P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0]*P[i][1] for i in range(len(P))))/2
n = pairs = off = shares = areas = 0
for _ in range(400):
    D = q(1, 5); u = F(random.randint(0, 19), 20); h = u*D; A = q(1, 2)                      # the coin is h up, a share u of the way to the camera, and A wide
    things = [(q(-3, 3), q(-3, 3)) for _ in range(12)]; at = (q(-1, 1), q(-1, 1))
    seen = [photo(p, F(0), D) for p in things]; wide = photo((at[0] + A, at[1]), h, D)[0] - photo(at, h, D)[0]      # how wide the coin comes out in the photograph
    k = A/wide                                                                              # what the coin says a length in the photograph is worth
    n += 1
    for i in range(12):
        for j in range(i): pairs += 1; off += k*k*d2(seen[i], seen[j]) != (1 - u)**2*d2(things[i], things[j])
    if d2(things[0], things[1]): shares += d2(seen[2], seen[3])*d2(things[0], things[1]) != d2(seen[0], seen[1])*d2(things[2], things[3])
    areas += k*k*area(seen[:5]) != (1 - u)**2*area(things[:5])
print('1. %d photographs, the coin from the table (u = 0) to 19/20 of the way up to the camera' % n)
print('   every length comes out 1 - u of itself: wrong in %d of %d. every area (1 - u)^2: wrong in %d of %d' % (off, pairs, areas, n))
print('   how two of the things stand to each other is right whatever u is: wrong in %d of %d, so nothing among them shows it' % (shares, n))
print('   a cube told by its edge: (1 - u)^3. a coin a quarter of the way up: length %s, area %s, volume %s' % tuple((F(3, 4)**k) for k in (1, 2, 3)))
print('2. Any one of the things, known, does as the coin does: with one length measured the rest are right')
bad = 0
for _ in range(400):
    D = q(1, 5); T = [(q(-3, 3), q(-3, 3)) for _ in range(8)]; S = [photo(p, F(0), D) for p in T]
    if not d2(T[0], T[1]): continue
    k2 = d2(T[0], T[1])/d2(S[0], S[1]); bad += any(k2*d2(S[i], S[j]) != d2(T[i], T[j]) for i in range(8) for j in range(i))
print('   wrong in %d of 400' % bad)
print('3. What is put in: a camera not straight above gives no one factor. The table tilted by a slope g = 1/4, lengths across it told by a coin at its middle')
g = F(1, 4); D = F(3)
def tilted(x): return x/(D - g*x)                                                           # along the slope, one side of the table nearer the camera
for x in (-1, F(-1, 2), F(1, 2), 1): e = F(1, 1000); print('   at %5s a short length comes out %.3f of itself' % (x, float((tilted(x + e) - tilted(x - e))/(2*e)*D)))
print('4. The camera moved away with the coin where it is, a quarter up: D times 1, 2, 4, 8 leaves', ', '.join(str(1 - F(1, 4)/m) for m in (1, 2, 4, 8)))
