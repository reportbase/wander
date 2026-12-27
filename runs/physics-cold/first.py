# The physics paper read cold, part 1 (its front matter, abstract, §1 to §3; plans/physics-cold-1.md). What the points
# rest on, worked out. It checks sentences against known mathematics and physics; it is no test of anything in the world.
#   python3 -I runs/physics-cold/first.py > runs/physics-cold/first.txt
import math
from fractions import Fraction as F
from mpmath import mp, mpf, quad, exp, tan, sqrt, pi, inf, log, cosh
import numpy as np
import sympy as sp
mp.dps = 40


def head(t):
    print("\n" + t)


head("1. IS THE ANGLE TRANSCENDENTAL AT EVERY POINT? (463-470)")
print("  the slope tan(1/2) =", mp.nstr(tan(mpf(1) / 2), 12), "has the angle 1/2, a fraction; tan 1 has the angle 1")
print("  so it is so at every rational slope but home, and a rational angle has a transcendental slope instead")
print("  and the angle is not the only chart with a transcendental coordinate: ln s at s = 2 is", mp.nstr(log(2), 12),
      "(Lindemann), and ln s is a chart §2 uses (391) and the flat one of §2's boosts (480)")
print("  of the four charts of the sentence, slope, chord, half-slope and angle, it is the only one")

head("2. THE DENSITY AT HOME AND AT THE CORNER, by what it is counted per (377, 391, 448)")
for name, f in (("per unit of slope, 1/(1 + s^2)", lambda s: 1 / (1 + s * s)),
                ("per unit of ln s, s/(1 + s^2)", lambda s: s / (1 + s * s)),
                ("per unit of the chord, 1/(h^2 + v^2)", lambda s: (1 + s) ** 2 / (1 + s * s)),
                ("per unit of the turn, 1", lambda s: 1.0)):
    print(f"  {name:38s} home {f(0.0):.3f}  corner {f(1.0):.3f}  a hundred thumbs off {f(100.0):.4f}")
print("  'hottest along the look' is so per unit of slope; over the directions themselves, per unit of turn, it is even")

head("3. HOW FAR A SUM CLOSES: Euler's split, 24 terms of each (464)")
s = sum(F((-1) ** n, 2 * n + 1) * (F(1, 2) ** (2 * n + 1) + F(1, 3) ** (2 * n + 1)) for n in range(24)) * 2
print("  off by", mp.nstr(abs(mpf(s.numerator) / s.denominator - pi / 2), 3))
print("  Machin: 4 of 1/5 is", end=" ")
t = F(1, 5)
t2 = 2 * t / (1 - t * t); t4 = 2 * t2 / (1 - t2 * t2); m = (t4 - F(1, 239)) / (1 + t4 * F(1, 239))
print(t4, "and less 1/239 is", m)

head("4. HOW CLOSE A THING WILL PASS (dictionary, 563 on; §4.1)")
for w in (0.1, 0.5, 1.0, 3.0):
    # a thing at distance d = 1 closing at u = 1, sideways speed w: omega = w, tau = 1
    d_min = abs(w) / math.hypot(1, w)
    print(f"  omega*tau = {w}: the closest approach is {d_min:.4f} of the present distance; how far to the side it is when "
          f"level, {w:.4f}")

head("5. A BOOST AND PSEUDORAPIDITY (dictionary)")
for mass in (0.0, 0.14, 0.94):
    pt, eta, z = 0.5, 1.0, 1.0
    p = pt * math.cosh(eta); pz = pt * math.sinh(eta); E = math.sqrt(p * p + mass * mass)
    pz2 = pz * math.cosh(z) + E * math.sinh(z); eta2 = math.asinh(pz2 / pt)
    print(f"  mass {mass} GeV, pT 0.5, eta 1, a boost of rapidity 1 along the axis: eta moves by {eta2 - eta:.4f}")

head("6. A DISTANCE FROM TWO SLOPES (§2 'Joining reads', §7.1)")
B, x, d = 2.0, 0.7, 5.0  # the ends at 0 and B, the thing over x at height d
print(f"  slopes off the link, d/x and d/(B - x): 1/s1 + 1/s2 = {x / d + (B - x) / d:.4f} = B/d = {B / d:.4f}")
print(f"  slopes off the look square to the link, x/d and (B - x)/d: their sum = {x / d + (B - x) / d:.4f}, and 1/s1 + 1/s2 = "
      f"{d / x + d / (B - x):.4f}")

head("7. WHAT TRAVELS WITH THE PHASOR (424-432): the characteristic function of each kernel, over the phasor it would need")
ks = {"Cauchy": lambda t: exp(-t), "Gaussian": lambda t: exp(-t * t / 2), "sech": lambda t: 1 / cosh(pi * t / 2),
      "Laplace": lambda t: 1 / (1 + t * t), "Student t3": lambda t: exp(-sqrt(3) * t) * (1 + sqrt(3) * t),
      "two Cauchys": lambda t: (exp(-t) + exp(-3 * t)) / 2}
for k, f in ks.items():
    r = [-log(f(mpf(t))) / t for t in (0.5, 1, 2, 4)]
    print(f"  {k:12s} -ln phi(t)/t at t = 1/2, 1, 2, 4:", " ".join(mp.nstr(a, 5) for a in r))

head("8. TURNS AND POINTS (486-493)")
for z, a in ((1j, 0.3), (1j, 2.0), (1 + 1j, 1.0)):
    w = (z + a) / (1 - a * z)
    print(f"  z = {z}, a = {a}: {w.real:.6f} + {w.imag:.6f}i")

head("9. THE EVEN SPREAD OF STATES (abstract 152-154; §8.1)")
rng = np.random.default_rng(27)
n = 400000
a = np.abs(rng.standard_normal((n, 2))); print("  two real parts: the slope's median", round(float(np.median(a[:, 1] / a[:, 0])), 3),
      ", quartile", round(float(np.quantile(a[:, 1] / a[:, 0], .25)), 3), "(the line's Cauchy, 0.414)")
b = rng.standard_normal((n, 3)); r = np.hypot(b[:, 1], b[:, 2]) / np.abs(b[:, 0])
print("  three real parts: half within", round(float(np.median(r)), 3), "(the 2D Cauchy, sqrt 3 = 1.732)")
c = rng.standard_normal((n, 4)); r = np.hypot(c[:, 2], c[:, 3]) / np.hypot(c[:, 0], c[:, 1])
print("  two complex parts: half within", round(float(np.median(r)), 3), "(Born's weight squared, 1)")

head("10. THE PREDICTION'S STANDING (7-10; §12.2)")
for name, m0, s0 in (("Planck 2018", .3153, .0073), ("DESI BAO", .2975, .0086), ("DESI with the CMB", .3027, .0036)):
    print(f"  {name}: 1/pi = {1 / math.pi:.4f} is {(1 / math.pi - m0) / s0:+.1f} of its errors off")

head("11. THE READ'S HALVES AND THE CHORD (447-450)")
for sl in (math.sqrt(2) - 1, 1.0, math.sqrt(2) + 1):
    print(f"  slope {sl:.4f}: the chord's h is {1 / (1 + sl):.4f}, the arc's {1 / math.hypot(1, sl):.4f}, the square's "
          f"{1 / max(1, sl):.4f}")

# parts 12 to 23 check the points a second reader raised
head("12. A MASS THAT ACCELERATES (139-140; §6.4.2's 'at rest but accelerating'), in units of a T^2, T the light-time")
def retarded(path, n=60):
    # the light-time back from the origin's now to a thing at distance about 1 (c = 1), and where it was
    t = -1.0
    for _ in range(n):
        x = path(t); t = -math.hypot(1.0, x)
    return t, path(t)
a_ = 1e-5
def lw_pull(path, vel):
    # the field of an opposite charge at the reader, Lienard-Wiechert; reader at (0, 0), thing at (x(t), 1)
    t, x = retarded(path); v = np.array([vel(t), 0.0]); acc = np.array([a_, 0.0])
    r = np.array([0.0, 0.0]) - np.array([x, 1.0]); R = np.linalg.norm(r); n_ = r / R
    k = 1 - n_ @ v; g2 = 1 / (1 - v @ v)
    near = (n_ - v) / (g2 * k ** 3 * R ** 2)
    w = n_ - v
    # n x (w x acc) in the plane = w (n.acc) - acc (n.w)
    far = (w * (n_ @ acc) - acc * (n_ @ w)) / (k ** 3 * R)
    E = -(near + far)                      # an opposite charge pulls
    return E[0] / E[1]
for name, path, vel in (("at rest now", lambda t: .5 * a_ * t * t, lambda t: a_ * t),
                        ("from rest one light-time ago, speeding up", lambda t: .5 * a_ * (t + 1) ** 2, lambda t: a_ * (t + 1))):
    now = path(0.0); t, x = retarded(path)
    print(f"  {name}: looked at {(x - now) / a_:+.3f}, an opposite charge's pull {(lw_pull(path, vel) - now) / a_:+.3f}, "
          "a mass's pull +3.500")
print("  the mass's 7/2 is §6.4.2's, taken from there (first post-Newtonian order, and first order in the acceleration)")
print("  both measured from where it is now, along its acceleration: 'seven times as far' is so of a mass at rest now, and")
print("  of one speeding up the look falls behind and the pull ahead")

head("13. MULTIPLYING THE LENGTHS ALONE (125-126, 262-273)")
kL, kM, kT = sp.symbols("k_L k_M k_T", positive=True)
dims = {"a distance": (1, 0, 0), "a mass": (0, 1, 0), "a lifetime": (0, 0, 1), "a frequency": (0, 0, -1),
        "a speed": (1, 0, -1), "a ratio of distances": (0, 0, 0), "a Reynolds number": (0, 0, 0)}
for k, (l, m_, t_) in dims.items():
    f = kL ** l * kM ** m_ * kT ** t_
    print(f"  {k:22s} lengths alone: x {str(f.subs({kM: 1, kT: 1})):8s} every base unit its own: x {f}")
print("  a ball bouncing to height A under one pull g takes P = sqrt(8A/g): the whole four times as large, the pull kept, P is",
      sp.sqrt(4), "times as many ticks (§4.1); the unit of length changed instead, the ticks are the same")

head("14. AN EXTENT IS NO FUNCTION OF THE SLOPES' RATIO (120, 197, 264, 549)")
for s1, s2 in ((1, 1), (2, 2), (3, 6), (1, 2)):
    print(f"  slopes {s1} and {s2}, ratio {F(s1, s2)}: d/B = {1 / (F(1, s1) + F(1, s2))}")

head("15. THE GRADIENT OF THE HEAT, BY CHART (339-341)")
s_ = sp.symbols("s", positive=True)
h1 = 1 / (1 + s_ ** 2)
for name, e in (("d/ds of 1/(1 + s^2)", sp.diff(h1, s_)), ("d/d ln s of 1/(1 + s^2)", s_ * sp.diff(h1, s_)),
                ("d/d ln s of s/(1 + s^2), the density per ln s", s_ * sp.diff(s_ * h1, s_))):
    e = sp.factor(e)
    st = sp.solve(sp.numer(sp.together(sp.diff(e, s_) if "density" not in name else e)), s_)
    print(f"  {name}: {e}; at the corner {e.subs(s_, 1)};", "zero at" if "density" in name else "steepest at", st)

head("16. SPREADS WHOSE WIDTHS ADD AS SQUARES (147-148, 530-531)")
u = rng.uniform(-1, 1, (2, 400000)); z_ = u.sum(0); k4 = np.mean((z_ - z_.mean()) ** 4) / z_.var() ** 2 - 3
print(f"  two uniform spreads: variances {u[0].var():.4f} + {u[1].var():.4f} = {u[0].var() + u[1].var():.4f}, their sum's "
      f"{z_.var():.4f}; its excess kurtosis {k4:.2f}, a Gaussian's 0")

head("17. STACKING: WHAT THE THREE CLAUSES LEAVE FREE (502-507)")
print("  phi = 1 (all the weight at the foot) has phi_a(t) = phi(at), is real, and phi(at) phi(bt) = phi((a + b)t)")
for g in (0.5, 1, 3):
    print(f"  phi = exp(-{g}|t|): phi(1) phi(2) - phi(3) = {math.exp(-g) * math.exp(-2 * g) - math.exp(-3 * g):.1e}, the scale from "
          f"height a being {g}a")

head("18. ONE SIDE, BOTH SIDES, AND THE PLANE (391-397, 487-489)")
print("  a turn by the slope 0.5 takes home to 0.5 and the slope 1 to", (1 + .5) / (1 - .5), "and carries the slope 3 past the horizon to",
      (3 + .5) / (1 - 1.5), ": the half line does not stay, the whole line does")
one = quad(lambda s: 2 / (pi * (1 + s * s)), [0, 1, inf])
pl = quad(lambda r: r / (1 + r * r) ** mpf(1.5), [0, 1, inf])
print("  2/(pi(1 + s^2)) over one side is", mp.nstr(one, 6), "and over both", mp.nstr(2 * one, 6), "; 1/(2 pi (1 + r^2)^(3/2)) over the "
      "plane is", mp.nstr(pl, 6), "and where both shares are positive", mp.nstr(pl / 4, 6))
t1, t2 = rng.uniform(-math.pi / 2, math.pi / 2, (2, 400000))
print("  two even turns, one after the other: within sqrt 3 of the look", round(float(np.mean(np.hypot(np.tan(t1), np.tan(t2)) < math.sqrt(3))), 3),
      "; every direction in front alike", 0.5)

head("19. HOW SMALL THE RIPPLE IS (241-242)")
for H in (0.5, 1, 2, 8):
    print(f"  the thumb {H} spacings of the writes: about {2 * math.exp(-2 * math.pi * H):.2g} of the mean")

head("20. FRESNEL AT NORMAL INCIDENCE, n = 1.5 (444)")
n_ = 1.5; r_ = (1 - n_) / (1 + n_); t_ = 2 / (1 + n_)
print(f"  r^2 + t^2 = {r_ * r_ + t_ * t_:.2f}; r^2 + n t^2 = {r_ * r_ + n_ * t_ * t_:.2f}")

head("21. ONE TURN OF AN ELLIPTICITY (588)")
for deg in (0, 45, 90, 180):
    print(f"  the galaxy turned by {deg}: (e1, e2) = ({math.cos(2 * math.radians(deg)):+.0f}, {math.sin(2 * math.radians(deg)):+.0f}); a "
          f"vector ({math.cos(math.radians(deg)):+.2f}, {math.sin(math.radians(deg)):+.2f})")

head("22. THE CHORD'S AND THE ARC'S hv (409)")
for sl in (0.5, 1.0, 2.0):
    print(f"  slope {sl}: the arc's hv = {sl / (1 + sl * sl):.3f} = sech(ln s)/2 = {0.5 / math.cosh(math.log(sl)):.3f}; the chord's {sl / (1 + sl) ** 2:.3f}")

head("23. WHAT PART OF THE COUNT DIPOLE FOLLOWS THE SLICE (277-279, 5.2)")
for tot in (5.3, 6.6):
    print(f"  {tot} beta in all: 2 beta of it the directions', {100 * (tot - 2) / tot:.0f}% the paint's")
