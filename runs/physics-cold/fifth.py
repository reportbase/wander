# The physics paper read cold, part 5 (its §6.4.2; plans/physics-cold-5.md). What the points rest on, worked out. It
# checks sentences against known mathematics and physics; it is no test of anything in the world.
#   python3 -I runs/physics-cold/fifth.py > runs/physics-cold/fifth.txt
import itertools
import math
import numpy as np
import sympy as sp
from scipy.integrate import quad

pi = math.pi


def head(t):
    print("\n" + t)


head("1. WHERE TWO PULLS CANCEL: rho = sqrt(mu) IS OF THE ONE PLACE BETWEEN TWO POINT MASSES AT REST")
mu = 4.0  # the masses' ratio, the second 1, a unit apart
d1 = math.sqrt(mu) / (1 + math.sqrt(mu)); d2 = 1 - d1
print(f"    masses 4 : 1, a unit apart. On the line between, the pulls {mu/d1**2:.6f} and {1/d2**2:.6f}, distances' ratio {d1/d2:.4f} = root of 4")
x = math.sqrt(mu) / (math.sqrt(mu) - 1)
print(f"    outside, where the distances' ratio is 2 as well: {mu/x**2:.4f} and {1/(x-1)**2:.4f}, the same way, so they add")

head("2. A BALL'S RADIUS FROM PULL STRENGTHS: ONE INSIDE AND ONE OUTSIDE; TWO INSIDE GIVE ONLY THE DISTANCES' RATIO")


def g_ball(r, R):  # G rho 4 pi/3 = 1
    return r if r < R else R ** 3 / r ** 2


for R in (1.0, 2.0):
    a, b = g_ball(0.3, R), g_ball(0.6, R)
    o1, o2 = g_ball(3.0, R), g_ball(6.0, R)
    print(f"    radius {R}: at 0.3 and 0.6 inside, ratio {b/a:.4f}; at 3 and 6 outside, ratio {o1/o2:.4f}; 0.6 inside against 3 outside, ratio {b/o1:.4f}")

head("3. ONE PULL'S STRENGTH GIVES GM ONLY WITH A DISTANCE; IN STEPS IT GIVES GM/step^2")
GM = 3.986004418e14; R = 6.371e6
g = GM / R ** 2
print(f"    the Earth: g = {g:.4f} m/s^2 at R = 6371 km gives GM = {g*R*R:.4e}; with R put twice as large, {g*(2*R)**2:.4e}")

head("4. TWO IMAGES: A POINT LENS'S PRODUCT IS -1 AT EVERY PLACE; AN ISOTHERMAL SPHERE'S IS NOT, AND PAST ITS RING IT HAS ONE IMAGE")
for be in (0.2, 0.7, 1.5):
    p = (be + math.sqrt(be * be + 4)) / 2; m = (be - math.sqrt(be * be + 4)) / 2
    s1, s2 = be + 1, be - 1
    print(f"    source {be} off: point lens {p:.4f}, {m:.4f}, product {p*m:+.4f}, brightness ratio over (distances' ratio)^2 "
          f"{abs((1/(1-1/p**4))/(1/(1-1/m**4)))/(p/m)**2:.6f}; isothermal {s1:.2f}, " + (f"{s2:.2f}, product {s1*s2:+.2f}, mean distance {(s1-s2)/2:.2f}" if be < 1 else "one image only"))

head("5. THE POINT LENS'S DELAY: ITS EXTRA PATH 1/2 (q - 1/q) IS NEVER LESS THAN ITS SHAPIRO PART ln q; AN ISOTHERMAL SPHERE'S IS ALL THE SECOND")
for q in (1.0, 1.2, 2.0, 5.0):
    print(f"    q = {q}: path {0.5*(q-1/q):.4f}, Shapiro {math.log(q):.4f}, together {0.5*(q-1/q)+math.log(q):.4f}")
be = sp.symbols("beta", positive=True)
path = sp.simplify(((be + 1 - be) ** 2 - (be - 1 - be) ** 2) / 2)
pot = sp.simplify((be + 1) - (1 - be))
print(f"    isothermal, images at beta + 1 and beta - 1: difference of paths {path}, of potentials {pot}")

head("6. THE RATIO THAT SAYS HOW FAR A SLOW MOTION'S LOOK AND PULL PART")
print("    an even motion: v/c and (v/c)^2, no acceleration in it; an accelerating mass: a r/c^2. All are ratios with no unit.")
print("    larger lengths alone (times kept): v/c x k, a r/c^2 x k^2; lengths and times together: v/c x 1, a r/c^2 x 1")

head("7. THE ROCK, SEEN FROM STRAIGHT ABOVE: y/ydot = t/2 ONLY FROM THE PLACE IT WAS LET GO; AND IT IS GOING AWAY")
g0 = 9.81
for h in (0.0, 0.5, 1.6):  # how far above the hand the vantage is
    row = []
    for t in (0.2, 0.4):
        y = h + g0 * t * t / 2; row.append(y / (g0 * t))
    print(f"    vantage {h} m above the hand: distance over its rate at 0.2 s and 0.4 s: {row[0]:.3f}, {row[1]:.3f} s" + ("   (t/2)" if h == 0 else "   (g and the height are in it)"))
print("    a thing going away has no contact to come: y/ydot is how long ago it would have left at the pace it has now")

head("8. THE READS SUMMED FOR NEWTON'S PULL, AND THE SUM THAT GIVES THE FIELD T/|x - x'|: NOT THE SAME WAY")
D = 3.0  # an even ball of radius 1, density 1, seen from D
M = 4 * pi / 3


def column(c, weight):  # c the cosine off the ball's centre
    disc = 1 - D * D * (1 - c * c)
    if disc <= 0:
        return 0.0
    r1, r2 = D * c - math.sqrt(disc), D * c + math.sqrt(disc)
    return (r2 - r1) if weight == 0 else (r2 ** 2 - r1 ** 2) / 2


c0 = math.sqrt(1 - 1 / D ** 2)
pull = 2 * pi * quad(lambda c: column(c, 0) * c, c0, 1, limit=200)[0]
same = 2 * pi * quad(lambda c: column(c, 0), c0, 1, limit=200)[0]
pot = 2 * pi * quad(lambda c: column(c, 1), c0, 1, limit=200)[0]
print(f"    columns times directions: {pull:.6f}, Newton's M/D^2 = {M/D**2:.6f}")
print(f"    columns alone, summed the same way with no direction: {same:.6f}; it is neither M/D^2 nor M/D = {M/D:.6f}")
print(f"    each length of a column weighed by its distance: {pot:.6f} = M/D")

head("9. THE FLUX OF A PULL IS INWARD: OUTWARD IT IS -4 pi M, AND THE DIVERGENCE -4 pi rho")
print(f"    a ball of radius 1 and density 1: -4 pi M = {-4*pi*M:.3f}, TOY's -52.640 +- 0.077; 'its flux is 4 pi times the mass inside' has the other sign")

head("10. THE 6 pi OF THE ADVANCE: THREE TIMES M/p OF A TURN, THE TURN 2 pi")
MS, c, G = 1.98892e30, 299792458.0, 6.6743e-11
GMs = 1.32712440018e20; a = 0.38709927 * 1.495978707e11; e = 0.20563593; P = 87.9691
dphi = 6 * pi * GMs / (c * c * a * (1 - e * e))
cen = dphi * 36525 / P * 180 / pi * 3600
print(f"    M/p = {GMs/(c*c*a*(1-e*e)):.6e}; 3 M/p of a turn x 2 pi = {3*2*pi*GMs/(c*c*a*(1-e*e)):.6e} rad an orbit, {cen:.2f}'' a century")
print(f"    with beta = -1/4: x 17/12 = {cen*17/12:.2f}''; beta's room: {(1+4.1e-5-1)/7.8e-5:.2f} of its errors, beta = -1/4 {(1.25-4.1e-5)/7.8e-5:.0f}")
r, Ms = sp.symbols("r M", positive=True)
phi2 = Ms ** 2 / (4 * r ** 2)
lap = sp.simplify(sp.diff(r ** 2 * sp.diff(phi2, r), r) / r ** 2 - (Ms / r ** 2) ** 2 / 2)
print(f"    -|grad U|^2/(8 pi) as mass adds M^2/(4 r^2) (check {lap}); g_00 = -1 + 2U + M^2/(2r^2), so -2 beta = 1/2; beta = 1 needs -M^2/r^2, four times it the other way")

head("11. CASSINI, AND THE DOUBLE PULSAR")
print(f"    gamma = 1: {2.1/2.3:.2f} errors off; gamma = 0: {(1+2.1e-5)/2.3e-5:.3e}; gamma = -1: {(2+2.1e-5)/2.3e-5:.3e}")
Ts = 4.925490947e-6
mA, mB, Pb, ec = 1.338185, 1.248868, 0.1022515592973 * 86400, 0.087777023
Mt = mA + mB; eta = mA * mB / Mt ** 2
om = 3 * (2 * pi / Pb) ** (5 / 3) * (Ts * Mt) ** (2 / 3) / (1 - ec ** 2) * 180 / pi * 365.25 * 86400
print(f"    eta = {eta:.6f}; advance {om:.4f} deg/yr by these masses; x (1 - 8 eta/3) = {om*(1-8*eta/3):.2f}, x (1 + eta/6) = {om*(1+eta/6):.2f}")
fe = (1 + 73 / 24 * ec ** 2 + 37 / 96 * ec ** 4) / (1 - ec ** 2) ** 3.5
pd = -192 * pi / 5 * (2 * pi / Pb) ** (5 / 3) * fe * mA * mB * Ts ** (5 / 3) / Mt ** (1 / 3)
print(f"    decay to leading order {pd:.6e}; measured -1.247782e-12: {1.247782e-12/abs(pd):.5f} of it; of general relativity's with its next orders, -1.247827e-12: {1.247782/1.247827:.6f}")

head("12. HOW MANY FACES A SPIN-1 AND A SPIN-2 FACE NEED: A SET THAT IS A SPHERICAL 2- AND 4-DESIGN")


def worst(points, power):  # spread of the sum of ((1 + n.u)/2)^power over directions
    P_ = np.array(points, float); P_ /= np.linalg.norm(P_, axis=1)[:, None]
    rng = np.random.default_rng(5); u = rng.normal(size=(4000, 3)); u /= np.linalg.norm(u, axis=1)[:, None]
    s = (((1 + u @ P_.T) / 2) ** power).sum(1)
    return (s.max() - s.min()) / s.mean()


g_ = (1 + math.sqrt(5)) / 2
tet = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
square = [(1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0)]
pair = [(0, 0, 1), (0, 0, -1)]
tri = [(1, 0, 0), (-0.5, math.sqrt(3) / 2, 0), (-0.5, -math.sqrt(3) / 2, 0)]
octa = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
cube = list(itertools.product((1, -1), repeat=3))
ico = [p for s in (1, -1) for t in (1, -1) for p in ((0, s, t * g_), (s, t * g_, 0), (t * g_, 0, s))]
for n, pts in (("a pair", pair), ("three in a plane", tri), ("four in a plane", square), ("tetrahedron", tet), ("octahedron", octa), ("cube", cube), ("icosahedron", ico)):
    print(f"    {n:17s} spin 1/2 {worst(pts,1):.1e}   spin 1 {worst(pts,2):.1e}   spin 2 {worst(pts,4):.1e}   spin 3 {worst(pts,6):.1e}")
print("    every set here is balanced; spin 1 needs four or more, the tetrahedron the fewest; spin 2 twelve or more, the icosahedron the fewest")

head("13. THE SPIN'S ENERGY: 5.04e-3 eV IS THE PART TO EACH SIDE; TURNED ROUND, IT COSTS TWICE THAT")
VN, V_E = 5.04e-3, 939.0e6 * 6.96e-10
bs = 0.62e-22 + 2 * 1.30e-22
print(f"    a face's weight 1/2 (1 + cos), its mean set to Newton's: -mc^2 Phi (1 + cos), from 0 to twice; toward against away {2*VN:.3e} eV (electron, Sun), {2*V_E:.2f} eV (nucleon, Earth, {V_E:.2f} to each side)")
print(f"    orders excluded: {math.log10(VN/bs):.1f} (the Sun), {math.log10(V_E/2.2e-21):.1f} (the Earth), {math.log10(2/2.4e-21):.1f} (the galactic centre)")

head("14. WHAT THE TABLE'S FIRST COLUMN MIXES: ONE READ'S FIGURES AND ONE VANTAGE'S")
one = quad(lambda s: 1 / (1 + s * s), 0, np.inf)[0]
hem = 2 * pi * quad(lambda s: s / (1 + s * s) ** 1.5, 0, np.inf)[0]
print(f"    one read's density 1/(1 + s^2): total {one:.6f} = pi/2, half of it by s = 1: {quad(lambda s: 1/(1+s*s), 0, 1)[0]/one:.4f}")
print(f"    one vantage's, (1 + s^2 + s2^2)^(-3/2): total {hem:.6f} = 2 pi, half of it by distance 1: {1-1/math.sqrt(2):.4f}, by sqrt 3: {1-1/2:.4f}")

head("15. HOW A PULL MOVES WHEN THE WORLD IS MADE k TIMES LARGER: x k AT ONE DENSITY, x 1/k^2 WITH THE MASSES KEPT")
for k in (2, 3):
    print(f"    k = {k}: at one density {k**3/k**2:.4f}, masses kept {1/k**2:.4f}")

head("16. WHAT A BENT RAY SHOWS: THE PULL ACROSS IT, SUMMED ALL ALONG IT, AND TWICE THAT; A PLUMB LINE'S IS AT ONE PLACE")
b = 1.0
along = quad(lambda z: b / (b * b + z * z) ** 1.5, -np.inf, np.inf)[0]
near = quad(lambda z: b / (b * b + z * z) ** 1.5, -b, b)[0]
print(f"    a point mass at distance b: the pull across, summed along the whole ray, {along:.4f} M/b; within b of the nearest point {near/along:.3f} of it; the bend is twice the sum, 4M/b")
print("    a column alike all round the line of sight: only what lies inside bends the ray. Not alike round it:")
# a ring of matter in the sky's plane, half of it only, outside the ray's distance: 2-D pull 1/r
half = quad(lambda t: (2 * math.cos(t) - 0.5) / ((2 * math.cos(t) - 0.5) ** 2 + (2 * math.sin(t)) ** 2), -pi / 2, pi / 2)[0] / pi
full = quad(lambda t: (2 * math.cos(t) - 0.5) / ((2 * math.cos(t) - 0.5) ** 2 + (2 * math.sin(t)) ** 2), 0, 2 * pi)[0] / (2 * pi)
print(f"    a whole ring of radius 2, the ray at 0.5: {full:+.4f}; half of that ring: {half:+.4f} (of its mass, in units of 1/r)")

head("17. A CAUCHY READING A CAUCHY: THE THREE MISSES ARE ONE MADE CASE'S, NOT SIZES OF THE RULE")


def kern(a_, rr):
    return a_ / (2 * pi * (a_ * a_ + rr * rr) ** 1.5)


# the reader straight over a mass 1 at depth c below the plane, reader's height 1: heat-weighted median of the painted g_z
for c_ in (0.25, 1.0, 4.0):
    # g_z falls with distance from the foot, so its median stands at the heat's median distance sqrt 3
    med = c_ / (c_ ** 2 + 3) ** 1.5; true = 1 / (1 + c_) ** 2
    print(f"    depth {c_}: the median of the painted pulls against the pull at the reader: off by {abs(med/true-1)*100:.0f}%")

head("18. A MASS AT REST FOR THE MOMENT AND SPEEDING UP: WHERE ITS LIGHT, A CHARGE'S PULL AND ITS GRAVITY POINT, FROM ITS PLACE NOW")
# the place at x0 = r (cos psi, sin psi), the source at the origin now, z(t) = a t^2/2 along y'; c = GM = 1
r0, a0 = 1.0, 1e-4
for psi in (30, 90):
    n = np.array([math.sin(math.radians(psi)), math.cos(math.radians(psi))]); acc_ = np.array([0.0, a0])
    look = a0 * r0 ** 2 / 2  # where the light left, along a
    charge = -n / r0 ** 2 + (acc_ + acc_.dot(n) * n) / (2 * r0)          # the slow expansion of Lienard and Wiechert
    grav = -n / r0 ** 2 + (3.5 * acc_ + 0.5 * acc_.dot(n) * n) / r0      # the first post-Newtonian terms (ACC)
    out = []
    for f in (charge, grav):
        # the place along a that the pull points to: x0 + k f = (0, y)
        k = -r0 * n[0] / f[0]; out.append((r0 * n[1] + k * f[1]) / (a0 * r0 ** 2))
    print(f"    {psi} degrees off the motion's line: the look {look/(a0*r0**2):.4f}, a charge's pull {out[0]:.4f}, gravity {out[1]:.4f}, all in a T^2 from its place now; gravity past its light's place by {out[1]-0.5:.4f}")

head("19. THE TERM FOR THE DELAY OF ARRIVAL BELONGS TO THE COORDINATES: THE SAME PULL WITH EVERY SUM TAKEN AT ONE MOMENT")
import sympy as sp
t = sp.symbols("t", real=True); X_ = sp.symbols("x y z", real=True); m2 = sp.symbols("m", positive=True)
path = [sp.Function(f"p{i}")(t) for i in range(3)]                       # the other body's place, any motion
r_ = sp.sqrt(sum((X_[i] - path[i]) ** 2 for i in range(3)))
vel = [sp.diff(q, t) for q in path]; nv = sum((X_[i] - path[i]) * vel[i] for i in range(3)) / r_
V_ = [m2 * w / r_ for w in vel]; W_ = [m2 * (X_[i] - path[i]) * nv / r_ ** 2 for i in range(3)]
chi = m2 * r_                                                            # the superpotential
# harmonic: g_00 holds d2X/dt2 and g_0j = -4 V_j.  Standard: no such term, g_0j = -(7/2) V_j - (1/2) W_j
import random
random.seed(5)
def at(e):
    """the value at one made point, the path and its rates given fractions"""
    sub = []
    for i, q in enumerate(path):
        for k in (3, 2, 1): sub.append((sp.diff(q, t, k), vals[i][k]))
        sub.append((q, vals[i][0]))
    return sp.nsimplify(sp.simplify(e.subs(sub).subs(dict(zip(X_, place))).subs(m2, 1)))
worst = 0
for trial in range(3):
    vals = [[sp.Rational(random.randint(-9, 9), 7) for _ in range(4)] for _ in range(3)]
    place = [sp.Rational(random.randint(10, 30), 7) for _ in range(3)]
    dg = [-sp.Rational(7, 2) * V_[i] - W_[i] / 2 + 4 * V_[i] for i in range(3)]          # standard less harmonic, g_0i
    for i in range(3):
        harm = sp.diff(chi, t, 2, X_[i]) / 2                                             # half the slope of d2X/dt2
        stand = -sp.diff(dg[i], t)
        worst = max(worst, abs(at(harm - stand)))
        for j in range(3):
            if i != j: worst = max(worst, abs(at(sp.diff(dg[i], X_[j]) - sp.diff(dg[j], X_[i]))))
print(f"    harmonic (with the delay's term) less standard (every sum at one moment, g_0j = -(7/2)V - W/2): greatest difference in the pull {worst}, in fractions, at three made places")
print("    so leaving the term out of the harmonic form is no form of general relativity, and that is what 17.8 errors refuse")

head("20. CRC'S TWO OTHER MISSES, FROM THE RUN'S OWN PRINTED PULLS: THE LARGEST PART, AS THE RUN HAS IT, AND THE WHOLE")
for name, R, g in (("a mass between", (0.075756697, -0.045560093, 0.063595221), (0.63583588, -0.20558272, -0.76332577)),
                   ("a mass above", (0.030218012, -0.03254904, -0.059026357), (0.173847, -0.073585895, 0.2170797))):
    d_ = [a_ - b_ for a_, b_ in zip(R, g)]; size = math.sqrt(sum(c_ * c_ for c_ in g))
    print(f"    {name}: largest part off by {max(map(abs, d_))/size:.4f} of the pull; |R - g|/|g|, as the plan said it, {math.sqrt(sum(c_*c_ for c_ in d_))/size:.4f}")

head("21. A MASS AT REST: THE SUM IS THE SAME FOR ALL THREE PAINTS, AND THE RULE FROM SUM TO METRIC IS WHAT DIFFERS")
M_, rr = sp.symbols("M r", positive=True)
hb = sp.diag(4 * M_ / rr, 0, 0, 0); eta_ = sp.diag(-1, 1, 1, 1); tr = sum(eta_[i, i] * hb[i, i] for i in range(4))
h_ = hb - eta_ * tr / 2
print(f"    four times the sum: 4M/r in 00 and nothing else; the trace put back: h_00 = {h_[0,0]}, h_11 = {h_[1,1]}")
