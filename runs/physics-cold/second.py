# The physics paper read cold, part 2 (its §4 and §5; plans/physics-cold-2.md). What the points rest on, worked out. It
# checks sentences against known mathematics and physics; it is no test of anything in the world.
#   python3 -I runs/physics-cold/second.py > runs/physics-cold/second.txt
import math
from fractions import Fraction as F
import numpy as np
from mpmath import mp, mpf, matrix, eye, cos, sin, cosh, sinh, tanh, atan, atan2, acos, asin, sqrt, pi, exp, nstr
mp.dps = 40


def head(t):
    print("\n" + t)


def rot(axis, a):
    x, y, z = axis
    c, s = math.cos(a), math.sin(a)
    C = 1 - c
    return np.array([[c + x*x*C, x*y*C - z*s, x*z*C + y*s], [y*x*C + z*s, c + y*y*C, y*z*C - x*s],
                     [z*x*C - y*s, z*y*C + x*s, c + z*z*C]])


def angle(R):
    return math.degrees(math.acos(max(-1, min(1, (np.trace(R) - 1) / 2))))


head("1. TWO QUARTER TURNS AND BACK ABOUT EACH")
q = math.pi / 2
h, v = (1, 0, 0), (0, 0, 1)
loop = rot(v, -q) @ rot(h, -q) @ rot(v, q) @ rot(h, q)
print(f"  about h, about v, back about h, back about v: a turn of {angle(loop):.4f} degrees")
print(f"  the paper's own formula, 4 arcsin(sin^2(45) |sin 90|): {math.degrees(4 * math.asin(math.sin(q/2)**2)):.4f}")
oct_ = rot((0, 1, 0), q) @ rot(h, q) @ rot(v, q)
print(f"  the octant's loop, three quarter turns each about the corner across: {angle(oct_):.4f}, its area pi/2")
for d in (1, 10, 45, 90):
    e = math.radians(d)
    print(f"    turns of {d:2d} degrees: the loop leaves {math.degrees(4*math.asin(math.sin(e/2)**2)):8.4f}; "
          f"the product of the two, as an area, {math.degrees(e*e):8.4f}")

head("2. WHAT A BOOST KEEPS OF THE ANGLES BETWEEN STARS (z -> z/k, k = 2, that is 0.6 of light's speed)")


def to(z):
    d = 1 + abs(z)**2
    return np.array([2*z.real/d, 2*z.imag/d, (1 - abs(z)**2)/d])


def sep(a, b):
    return math.degrees(math.atan2(np.linalg.norm(np.cross(a, b)), a @ b))


k = 2.0
for th in (0.0, 45.0, 90.0, 135.0, 179.0):
    z1 = complex(math.tan(math.radians(th) / 2), 0); z2 = complex(math.tan(math.radians(th + 1.0) / 2), 0)
    print(f"  two stars one degree apart, the first {th:5.1f} from ahead: seen {sep(to(z1/k), to(z2/k)):.4f} degrees apart")
z = [0.4 + 0.2j, 0.4004 + 0.2001j, 0.4001 + 0.2005j]


def corner(p):
    a, b, c = (to(x) for x in p)
    u, w = b - a*(a @ b), c - a*(a @ c)
    return math.degrees(math.acos(u @ w / np.linalg.norm(u) / np.linalg.norm(w)))


print(f"  the corner of a small triangle of stars: {corner(z):.5f} before, {corner([x/k for x in z]):.5f} after")

head("3. TIME TO CONTACT, x/xdot")
for x in (0.01, 0.5, 1.0, 3.0, 10.0):
    print(f"  from the angle instead of the ratio, at x = {x:5.2f}: {math.atan(x)*(1+x*x)/x:7.4f} times the right one")
print("  a thing at 10 closing at 1 and speeding up by 0.1 a tick a tick: x/xdot says 10; it arrives at",
      f"{(-1 + math.sqrt(1 + 2*0.1*10))/0.1:.3f}")
print("  slowing by 0.1 instead: x/xdot says 10 all the same; it stops at", f"{10 - 1/(2*0.1):.0f} and never comes")

head("4. ONE SLOPE COMPOSED WITH ITSELF: which land on the corner or the horizon")
hits = []
for den in range(1, 13):
    for num in range(-3*den, 3*den + 1):
        if num == 0 or math.gcd(num, den) != 1:
            continue
        a, b = 1, 0
        for n in range(1, 121):
            a, b = a*den - b*num, a*num + b*den
            g = math.gcd(a, b); a //= g; b //= g
            if a == 0 or abs(a) == abs(b):
                hits.append((F(num, den), n)); break
print("  of the fractions from -3 to 3 with denominators to 12, over 120 steps:", [f"{s} at step {n}" for s, n in hits])

head("5. THE LIGHT-CONE PAIR UNDER A BOOST THAT IS NOT ALONG THE MOTION (m = 1, p = 1, k = 2)")
m, p, k = 1.0, 1.0, 2.0
E = math.hypot(m, p); g, gb = (k + 1/k)/2, (k - 1/k)/2
for name, pl, pt in (("along the motion", p, 0.0), ("square to it", 0.0, p)):
    E2 = g*E - gb*pl; pl2 = g*pl - gb*E; P2 = math.hypot(pl2, pt)
    print(f"  {name:17s} E + pc goes from {E + p:.4f} to {E2 + P2:.4f} (over k it would be {(E + p)/k:.4f}); "
          f"the product stays {(E2 + P2)*(E2 - P2):.4f}")

head("6. IS 1/gamma^2 A PRODUCT UNDER COMPOSITION? two speeds of 0.6")
s = F(3, 5); c = 2*s/(1 + s*s)
print(f"  1/gamma^2 of each {1 - s*s}, their product {(1-s*s)**2} = {float((1-s*s)**2):.4f}; of the composed speed {c}: "
      f"{1 - c*c} = {float(1-c*c):.4f}, the product over (1 + sa)^2 = {(1+s*s)**2}")

head("7. THE TWO SIDES OF THE ENERGY CIRCLE ARE NOT SHARES")
for name, x in (("corner, pc = mc^2", 1.0), ("pc = 3 mc^2/4", 0.75)):
    E = math.hypot(1, x)
    print(f"  {name:18s} pc/E + mc^2/E = {(x + 1)/E:.4f}; their squares add to {(x*x + 1)/E**2:.4f}")

head("8. THE WIDTH AND THE FADING (1/(damping)) OF A LINE: a phase fading as exp(-gamma t), gamma = 1")
w = np.linspace(-60, 60, 1200001); S = 1/(w*w + 1)
hw = w[S >= 0.5]
print(f"  the line's half width at half its height {hw[-1]:.4f} = gamma; its full width Gamma {hw[-1]-hw[0]:.4f} = 2 gamma")
print("  the state empties as the square, exp(-2 gamma t): tau = 1/(2 gamma), and Gamma tau = 1; gamma tau is 1/2")
print("  sodium: 1/(2 pi 16.237 ns) =", f"{1/(2*math.pi*16.237e-9)/1e6:.4f} MHz, the full width")
pion = 6.582e-22 / 7.80e-6
print(f"  the pion: 6.582e-22 MeV s over a width of 7.80 eV = {pion:.2e} s")

head("9. THE FIVE LINES: how far each is from 1, and together")
L = (("sodium", 1.0010, .0025), ("pion", 1.076, .037), ("cadmium", 1.19, .10), ("krypton", 1.06, .14), ("dysprosium", .964, .055))
for n, a, e in L:
    print(f"  {n:11s} {a} +- {e}: {(a-1)/e:+.2f} of its errors")
print(f"  sum of squares {sum(((a-1)/e)**2 for _, a, e in L):.2f}")

head("10. THE QUASAR DIPOLE'S COLOUR SLICES, with the errors the run's own check gives")
print("  the run's errors from Poisson resampling 0.0017, from leaving out a twelfth of the sky at a time 0.0029: ratio",
      f"{0.0029/0.0017:.2f}")
for f in (1.0, 1.7):
    x2 = 16.5 / f**2
    print(f"  errors times {f}: chi^2 {x2:.2f} on 2, p = {math.exp(-x2/2):.2g}")
print(f"  brightness slices' speed over the background's: 3.31/1.2336 = {3.31/1.2336:.2f}; with the catalogue makers' own recipe "
      f"0.01558/5.971/0.0012336 = {0.01558/5.971/0.0012336:.2f}")

head("11. A TETRAHEDRON WITH A FRACTION FOR 36V^2 AND NO RATIONAL COORDINATES")
print("  three edges from one corner, square to each other, of squared lengths 1, 3, 3: 36V^2 = 1*3*3 = 9, its root 3")
print("  rational coordinates would need the first a rational unit vector, so the other two in a rational plane like the")
print("  plain one, and 3 = x^2 + y^2 in fractions: X^2 + Y^2 = 3Z^2 in whole numbers with no common factor")
sq = {a*a % 3 for a in range(3)}
print("  squares leave", sorted(sq), "on division by 3, so X and Y both divide by 3, then Z too: none. A search to Z = 400:",
      sum(1 for Z in range(1, 401) for X in range(0, 700) if 3*Z*Z >= X*X and math.isqrt(3*Z*Z - X*X)**2 == 3*Z*Z - X*X))

head("12. THE SMALL LOOP OF BOOSTS LEAVES A BOOST AS WELL AS A TURN")
I2 = eye(2)
sx, sy, sz = matrix([[0, 1], [1, 0]]), matrix([[0, -1j], [1j, 0]]), matrix([[1, 0], [0, -1]])


def B(z, ph):
    return cosh(z/2)*I2 + sinh(z/2)*(cos(ph)*sz + sin(ph)*sx)


for ph in (mpf(60), mpf(90), mpf(120)):
    f = ph*pi/180
    for e in (mpf('0.1'), mpf('0.01')):
        M = B(e, 0)*B(e, f)*B(-e, 0)*B(-e, f)
        H = M*M.transpose_conj()
        eta = mp.acosh((H[0, 0] + H[1, 1]).real/2)        # M = P U, P = exp(eta/2 ...), M M* = P^2
        # P from H: P = (H + 1)/sqrt(tr H + 2)
        P = (H + I2)/sqrt((H[0, 0] + H[1, 1]).real + 2)
        U = P**-1*M
        Om = 2*asin(sqrt(sum(abs((s_*U)[0, 0] + (s_*U)[1, 1])**2 for s_ in (sx, sy, sz)))/2)
        c4 = (Om/(e*e*sin(f)) - 1)/e**2
        print(f"  angle {nstr(ph,3):>5s}, steps {nstr(e,2):>5s}: turn/(e^2 sin) = {nstr(Om/(e*e*sin(f)),8)}, next coefficient "
              f"{nstr(c4,6)} (1/3 + cos/4 = {nstr(mpf(1)/3 + cos(f)/4,6)}); boost left {nstr(eta,4)} = {nstr(eta/e**3,4)} e^3")

head("13. HYDROGEN'S 2P INTERVAL")
al, Ry, me_mp = 7.2973525693e-3, 3.2898419602508e15, 5.44617021487e-4


def dirac(kap):
    n = 2
    return 1/math.sqrt(1 + (al/(n - kap + math.sqrt(kap*kap - al*al)))**2)


mc2h = 2*Ry/al**2
inf_ = mc2h*(dirac(2) - dirac(1))/1e6
meas = 9911.200 + 1057.845
ae = 1.15965218e-3
print(f"  Dirac's value for a proton that never moves {inf_:.2f} MHz; measured {meas:.3f}, over it {meas/inf_:.5f}")
print(f"  the electron's moment adds 2 a_e = {2*ae:.6f}; the proton's own motion takes off m/M = {me_mp:.6f}; "
      f"together {1 + 2*ae - me_mp:.5f}")

head("14. THE SPEED'S OTHER NAME: asinh(s) against the lay it is compared with, s to 1 and 1 + ln s after")
for s in (0.1, 1.0, 10.0, 1e6):
    lay = s if s <= 1 else 1 + math.log(s)
    print(f"  s = {s:9.1f}: rapidity {math.asinh(s):8.4f}, that lay {lay:8.4f}, apart {lay - math.asinh(s):.4f} (1 - ln 2 = {1-math.log(2):.4f}); "
          f"the read's share arctan {math.atan(s):.4f}")

head("15. LEEK ET AL.'S SLOPE")
print(f"  1.013 +- 0.003 is {0.013/0.003:.1f} of its errors from 1; the figure's axes, read off a picture, are good to about 1%")

head("16. TWO BOOSTS, tan^2(Omega/2) FOR a = 1/5, b = 2/3")
for c in (F(2, 3), F(0), F(1, 2)):
    ab = F(1, 5)*F(2, 3)
    print(f"  the angle between them with cosine {str(c):>3s}: {ab*ab*(1 - c*c)/(1 + ab*c)**2}")
print("  so the angle has to be said for the figure to follow")

head("17. TWO TURNS OF HALF-SLOPES 2 AND 3/4, axes of cosine 2/3: joined, and gone there and back")


def qm(p, q):
    a, u, b, w = p[0], np.array(p[1:]), q[0], np.array(q[1:])
    return np.concatenate([[a*b - u @ w], a*w + b*u + np.cross(u, w)])


n1, n2 = np.array([1.0, 0, 0]), np.array([2/3, math.sqrt(5)/3, 0])
def turn(t, n):
    return np.concatenate([[1.0], t*n])/math.sqrt(1 + t*t)


inv = np.array([1, -1, -1, -1])
p, q_ = turn(2, n1), turn(0.75, n2)
print(f"  joined: cos(Theta/2) = {qm(p, q_)[0]:.6f}, a half turn; there and back: {qm(qm(p, q_), qm(p*inv, q_*inv))[0]:.6f} = 17/25")
print("  the two boosts of the same sentence are joined, not taken there and back (part 16)")

head("18. THE PHASE NO PURITY MOVES: at what solid angle? each pure state has half the angle, one plus and one minus")
for Om_, name in ((math.pi, "pi, a quarter of the sphere"), (2*math.pi, "2 pi, a hemisphere")):
    row = []
    for r in (1.0, 0.5, 0.13):
        z_ = (1 + r)/2*np.exp(1j*Om_/2) + (1 - r)/2*np.exp(-1j*Om_/2)
        row.append(f"{abs(math.degrees(np.angle(z_))):.1f} (visibility {abs(z_):.2f})")
    print(f"  {name:28s}: purity 1, 0.5, 0.13 give {', '.join(row)}")

head("19. THE LAW EVERY TURN LEAVES ALONE is the Cauchy on both sides of home; one side of it, turned by a slope of 0.7")
th = np.linspace(0, math.pi/2, 200001) + math.atan(0.7)
print(f"  its share past the horizon {np.mean(th > math.pi/2):.3f}; so the even law's median is home, and the corner halves one side of it")

head("20. S2, AGAINST THE PAPER IT IS SET BESIDE")
print(f"  distance 8.6/8.32 = {8.6/8.32:.3f}; mass 4.6/4.28 = {4.6/4.28:.3f}, and against its S2 elements 4.6/4.45 = {4.6/4.45:.3f}")

head("21. HOW MUCH TOO LARGE A SPEED THE COUNTS GIVE, read as directions alone")
f = (5.786, 5.281, 5.407, 6.562)
print("  the four slices' factors over 2:", ", ".join(f"{x/2:.2f}" for x in f), "; the paint's part of each:", ", ".join(f"{1-2/x:.2f}" for x in f))
print("  against the background's speed itself:", ", ".join(f"{d/2/0.0012336:.1f}" for d in (.0183, .0231, .0199, .0192)))

head("22. HOW MANY POWERS OF TEN OF TIME")
print(f"  from the pion's {pion:.1e} s to sodium's 1.62e-08 s: {math.log10(1.6237e-8/pion):.2f}")
