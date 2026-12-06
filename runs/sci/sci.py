"""SCI run 1: the sphere and the Cauchy as inversions (plans/sci-plan.md). Exact (sympy rationals) unless said.
Run from the repository root: python3 runs/sci/sci.py"""
import random, math
import sympy as sp
from sympy import I, Rational as R, sqrt, pi, conjugate, simplify, Quaternion

s, s1, s2, r, a, c = sp.symbols('s s1 s2 r a c', positive=True)
sr = sp.symbols('sr', real=True)
out = []
def say(*x):
    line = ' '.join(str(v) for v in x); print(line); out.append(line)

grid = sorted({R(p, q) for p in range(0, 13) for q in range(1, 7)}) + [R(1000), R(10**6)]
signed = sorted(set(grid + [-g for g in grid]))

sig = lambda t: (1 + I*t) / (1 + t**2)
ell = lambda t: 1 + I*t

# P1: sphere = 1/conj(Cauchy), one sweep and in space (quaternions, Kelvin)
bad = [t for t in signed if sp.simplify(sig(t) - 1/sp.conjugate(ell(t))) != 0]
say('P1 sweep: sigma = 1/conj(ell) fails at', len(bad), 'of', len(signed), 'rational s')
bad3 = 0; n3 = 0
for t in [R(k, 5) for k in range(-6, 7)]:
    ua, ub = (1 - t**2)/(1 + t**2), 2*t/(1 + t**2)           # rational unit direction across the look
    for v in [x for x in signed if abs(x) <= 12]:
        q = Quaternion(1, v*ua, v*ub, 0)
        inv = q.conjugate().inverse()
        kel = [comp / (1 + v**2) for comp in (1, v*ua, v*ub)]   # x/|x|^2, |x|^2 = 1 + v^2
        n3 += 1
        if any(sp.simplify(x - k) != 0 for x, k in zip((inv.a, inv.b, inv.c), kel)) or inv.d != 0: bad3 += 1   # run 1b: exact difference (run 1 used nsimplify, which mangled exact rationals)
        # on the sphere of diameter P..C: |sigma - (1/2,0,0)| = 1/2
        if sp.simplify((kel[0] - R(1, 2))**2 + kel[1]**2 + kel[2]**2 - R(1, 4)) != 0: bad3 += 1
        if sp.simplify(sp.sqrt(1 + v**2) * (1 / sp.sqrt(1 + v**2)) - 1) != 0: bad3 += 1
say('P1 space: 1/qbar = Kelvin inversion, on the sphere, d_s*d_l = 1; failures', bad3, 'of', n3, 'points')

# P2: 2 sigma - 1 = w(s) = (1+is)/(1-is)
say('P2: 2 sigma - 1 - w =', sp.simplify(2*sig(sr) - 1 - (1 + I*sr)/(1 - I*sr)))
say('P2: s=0 ->', sp.simplify(2*sig(0) - 1), '; s->oo ->', sp.limit(2*sig(s) - 1, s, sp.oo), '; s->-oo ->', sp.limit(2*sig(sr) - 1, sr, -sp.oo))

# P3: the exchange s -> 1/s
say('P3 sphere: sigma(1/s) - (1 - conj sigma(s)) =', sp.simplify(sig(1/s) - (1 - sp.conjugate(sig(s)))))
pos = [g for g in grid if g > 0 and g < 100]
iso_s = sum(1 for x in pos for y in pos if x < y and sp.simplify(abs(sig(x) - sig(y)) - abs(sig(1/x) - sig(1/y))) != 0)
iso_l = sum(1 for x in pos for y in pos if x < y and abs(x - y) == abs(1/x - 1/y))
pairs = sum(1 for x in pos for y in pos if x < y)
say('P3: pairs', pairs, '; sphere exchange changes a distance in', iso_s, '; line exchange keeps a distance in', iso_l)
say('P3 line: across r -> 1/r keeps r only at', sp.solve(sp.Eq(r, 1/r), r))

# P4: arc length per unit s on the sphere's circle
d = sp.diff(sig(sr), sr)
say('P4: |dsigma/ds|^2 - 1/(1+s^2)^2 =', sp.simplify(sp.expand(d*sp.conjugate(d)) - 1/(1 + sr**2)**2))
say('P4: circumference = int ds/(1+s^2) over the line =', sp.integrate(1/(1 + sr**2), (sr, -sp.oo, sp.oo)))

# P5: space, the two laws on the plane
cauchy2 = 1/(2*pi*(1 + r**2)**R(3, 2))
alpha = sp.atan(r)                                # the drawing's angle, used only to carry areas
# sphere's even area law carried to the plane along the rays: sphere point (1, r)/(1+r^2) (along, across)
rho = r/(1 + r**2); z = 1/(1 + r**2)
dA_sphere = 2*pi*rho*sp.sqrt(sp.diff(rho, r)**2 + sp.diff(z, r)**2)   # area of the sphere per unit r
sph_even = sp.simplify(dA_sphere / pi / (2*pi*r))  # sphere area pi*1^2 (diameter 1); per unit plane area 2*pi*r dr
say('P5: sphere-even law on the plane =', sp.simplify(sph_even), '; totals', sp.integrate(sph_even*2*pi*r, (r, 0, sp.oo)),
    sp.integrate(cauchy2*2*pi*r, (r, 0, sp.oo)))
say('P5: Cauchy / sphere-even =', sp.simplify(sp.powsimp(sp.factor(cauchy2 / sph_even.subs(sp.sqrt(4*r**2 + (r**2 - 1)**2), 1 + r**2)))), '(sqrt(4r^2+(r^2-1)^2) = 1 + r^2)')
say('P5: check', sp.expand(4*r**2 + (r**2 - 1)**2 - (1 + r**2)**2))

# P6: the line plus one point is the sphere
say('P6: s from sigma: Im/Re =', sp.simplify(sp.im(sig(sr)) / sp.re(sig(sr))), '(so one to one)')
say('P6: limits at +oo, -oo:', sp.limit(sig(s), s, sp.oo), sp.limit(sig(sr), sr, -sp.oo))

# P7: any place, any size (floats, seeded)
rnd = random.Random(1509); worst = 0.0
def rot():
    q = [rnd.gauss(0, 1) for _ in range(4)]; n = math.sqrt(sum(x*x for x in q)); w, x, y, zq = (v/n for v in q)
    return [[1-2*(y*y+zq*zq), 2*(x*y-w*zq), 2*(x*zq+w*y)], [2*(x*y+w*zq), 1-2*(x*x+zq*zq), 2*(y*zq-w*x)], [2*(x*zq-w*y), 2*(y*zq+w*x), 1-2*(x*x+y*y)]]
for _ in range(50):
    M = rot(); T = [rnd.uniform(-1e6, 1e6) for _ in range(3)]; k = 10**rnd.uniform(-6, 6); H = k
    v = rnd.uniform(0, 50); phi = rnd.uniform(0, 2*math.pi)
    local_l = [v*math.cos(phi), v*math.sin(phi), 1.0]; local_s = [x/(1 + v*v) for x in local_l]
    world = lambda p: [T[i] + H*sum(M[i][j]*p[j] for j in range(3)) for i in range(3)]
    P = world([0, 0, 0]); L = world(local_l); S = world(local_s)
    dl = math.dist(P, L); ds = math.dist(P, S)
    worst = max(worst, abs(dl*ds/H**2 - 1), abs(dl/H - math.sqrt(1 + v*v)) / math.sqrt(1 + v*v))
say('P7: 50 placements, worst relative error', '%.1e' % worst, '(offsets to 1e6 with H to 1e-6: rounding ~ |T|/H * 2^-52)')
# run 1b: the same with the offset in units of H (|T|/H <= 1e6), and exactly in rationals
worst2 = 0.0
for _ in range(50):
    M = rot(); H = 10**rnd.uniform(-6, 6); T = [H*rnd.uniform(-1e3, 1e3) for _ in range(3)]
    v = rnd.uniform(0, 50); phi = rnd.uniform(0, 2*math.pi)
    local_l = [v*math.cos(phi), v*math.sin(phi), 1.0]; local_s = [x/(1 + v*v) for x in local_l]
    world = lambda p: [T[i] + H*sum(M[i][j]*p[j] for j in range(3)) for i in range(3)]
    P = world([0, 0, 0]); dl = math.dist(P, world(local_l)); ds = math.dist(P, world(local_s))
    worst2 = max(worst2, abs(dl*ds/H**2 - 1))
say('P7b: offsets within 1e3 thumbs, worst', '%.1e' % worst2)
Hq = R(7, 3); Tq = [R(10**9), R(-3, 7), R(5)]; vq = R(5, 2); lq = [Hq*vq*R(3, 5), Hq*vq*R(4, 5), Hq]; sq = [x/(1 + vq**2) for x in lq]
d2l = sum(x*x for x in lq); d2s = sum(x*x for x in sq)
say('P7b exact: translated by (1e9, -3/7, 5), H = 7/3: d_s^2*d_l^2/H^4 - 1 =', d2l*d2s/Hq**4 - 1)

# P8: the two splits
say('P8: distance split: max d_sphere =', sp.maximum(1/sp.sqrt(1 + r**2), r, sp.Interval(0, sp.oo)), ', min d_line =',
    sp.minimum(sp.sqrt(1 + r**2), r, sp.Interval(0, sp.oo)), '(both at s = 0, C)')
say('P8: slope split on the sphere at along =', sp.re(sig(1)), '(the equator); on the line across =', sp.im(ell(1)))
half = sp.integrate(1/(pi*(1 + sr**2)), (sr, -1, 1))
say('P8: one sweep, share within |s| <= 1 =', sp.simplify(half))
say('P8: hemisphere, share within s <= 1 =', sp.simplify(sp.integrate(cauchy2*2*pi*r, (r, 0, 1))))

# P9: surfaces of revolution about the look, d = f(alpha), where the read lands evenly by area:
# area per solid angle = f*sqrt(f^2 + f'^2) must be constant (= c)
f = sp.Function('f')
lem = sp.sqrt(c*sp.sin(2*a))
say('P9: sphere about P, f = sqrt(c):', sp.simplify(sp.sqrt(c)*sp.sqrt(c) - c))
say('P9: f^2 = c sin(2 alpha) (a lemniscate of revolution): f*sqrt(f^2+f\'^2) - c =',
    sp.simplify(sp.sqrt(sp.simplify(lem**2*(lem**2 + sp.diff(lem, a)**2))) - c))
with open('runs/sci/run1b.txt', 'w') as fh: fh.write('\n'.join(out) + '\n')
