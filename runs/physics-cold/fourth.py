# The physics paper read cold, part 4 (its §6.4's opening and §6.4.1; plans/physics-cold-4.md). What the points rest on,
# worked out. It checks sentences against known mathematics and physics; it is no test of anything in the world.
#   python3 -I runs/physics-cold/fourth.py > runs/physics-cold/fourth.txt
import math
import numpy as np
from scipy.integrate import quad, dblquad

pi = math.pi


def head(t):
    print("\n" + t)


# ---- a Kepler orbit, G M = a = 1, so the period is 2 pi ----
def acc(x, y):
    r3 = (x * x + y * y) ** 1.5
    return -x / r3, -y / r3


def run(kind, e, n, orbits):
    """n steps an orbit; kind 'KD' (read then write), 'DK', or 'DKD' (a read between two half writes)."""
    h = 2 * pi / n
    x, y, u, v = 1 - e, 0.0, 0.0, math.sqrt((1 + e) / (1 - e))
    E0 = 0.5 * (u * u + v * v) - 1 / math.hypot(x, y)
    L0 = x * v - y * u
    worst = far = Lw = 0.0
    for _ in range(int(n * orbits)):
        if kind == "KD":
            a, b = acc(x, y); u += h * a; v += h * b; x += h * u; y += h * v
        elif kind == "DK":
            x += h * u; y += h * v; a, b = acc(x, y); u += h * a; v += h * b
        else:
            x += h * u / 2; y += h * v / 2; a, b = acc(x, y); u += h * a; v += h * b; x += h * u / 2; y += h * v / 2
        E = 0.5 * (u * u + v * v) - 1 / math.hypot(x, y)
        worst = max(worst, abs(E - E0)); far = max(far, math.hypot(x, y)); Lw = max(Lw, abs(x * v - y * u - L0))
    return worst, far, Lw


head("1. THE ENERGY'S BAND: IN THE STEP FOR READ THEN WRITE, IN THE STEP SQUARED ONLY WITH THE WRITE IN TWO HALVES")
print("  e = 0.5, 20 orbits; the most the energy is off by")
for kind, name in (("KD", "read, then write"), ("DK", "write, then read"), ("DKD", "half a write, read, half a write")):
    w = [run(kind, 0.5, n, 20)[0] for n in (400, 800, 1600)]
    print(f"    {name:32s} P/400 {w[0]:.3e}  P/800 {w[1]:.3e}  P/1600 {w[2]:.3e}   ratios {w[0]/w[1]:.2f}, {w[1]/w[2]:.2f}")

head("2. THE BAND IS NOT THERE AT EVERY STEP; THE ANGULAR MOMENTUM IS KEPT AT EVERY STEP")
for n in (200, 50, 20, 10, 6):
    w, far, L = run("DKD", 0.5, n, 200)
    print(f"    P/{n:<4d} energy off by up to {w:9.3e} (it is -0.5), farthest {far:8.2f} (Newton's 1.5), angular momentum off {L:.1e}")

head("3. ONE OSCILLATOR: A TURN ONLY WHILE THE STEP IS UNDER 2/omega")
for wh in (0.5, 1.0, 1.99, 2.0, 2.1):
    c = 1 - wh * wh / 2
    print(f"    omega h = {wh}: 1 - (omega h)^2/2 = {c:+.4f}  " + ("a turn" if abs(c) < 1 else "no turn"))

head("4. NEWTON'S PULL FROM THE PRESENT PLACE, ALONE, LEAVES THE ORBIT NO DECAY; THE DOUBLE PULSAR'S DECAYS")
pdot, err, gr = -1.247752e-12, 7.9e-17, -1.247827e-12
print(f"    measured {pdot:.6e} +- {err:.1e} (Kramer et al. 2021), general relativity {gr:.6e}, Newton's 0")
print(f"    off Newton's by {abs(pdot)/err:.0f} of its errors, {abs(pdot)/(3*err):.0f} times the allowance (three errors) TCK used")
print(f"    off general relativity's by {abs(pdot-gr)/err:.2f}")

head("5. TCK'S BOUNDS ON A TICK ARE AT ONE ERROR; ITS ALLOWANCE ON THE AIMED READ IS AT THREE")


def C(e):
    g2 = 1 - e * e
    return pi / 8 * (1 / g2 ** 2 - 5 / g2 ** 3)


print(f"    C(e) = (pi/8)(1/G^4 - 5/G^6): {C(0):.4f} at 0, {C(0.2056):.4f} at Mercury's, {C(0.5):.4f} at 1/2: never above 0")
as_ = pi / 180 / 3600
for name, e, P, per in (("Mercury", 0.2056, 87.9693 * 86400, 0.6e-3 * as_ * 87.9693 / 36525),
                        ("double pulsar", 0.0877775, 8834.535, 2.6e-5 * math.radians(16.899323) * 8834.535 / (365.25 * 86400))):
    for k in (1, 3):
        s = math.sqrt(k * per / abs(C(e))) / (2 * pi)
        print(f"    {name:14s} at {k} error(s): h/P < {s:.2e}, h < {s*P:.3f} s")

head("6. A CUBE'S LIGHT IS B TIMES ITS OWN D AT EVERY DISTANCE; IT IS THE PULL THAT IS NO FIXED AMOUNT TIMES D")


def cubeD(d):  # the near face, half-breadth 1/2, square on, each direction by its cosine
    f = lambda y, x: d * d / (d * d + x * x + y * y) ** 2
    return 4 * dblquad(f, 0, .5, 0, .5, epsabs=1e-12)[0]


def cubeg(d):  # G rho = 1; the face-on pull of a unit cube, slab by slab
    slab = lambda z: 4 * math.atan(0.25 / (z * math.sqrt(z * z + 0.5)))
    return quad(slab, d, d + 1, epsabs=1e-12)[0]


r = {}
for d in (0.5, 2, 20):
    r[d] = cubeg(d) / cubeD(d)
    print(f"    {d:>4} sides off: D {cubeD(d):.6f}, light over B D = 1 (each direction met has the brightness B), pull over D {r[d]:.4f}")
print(f"    pull over D moves by {100*(r[20]/r[0.5]-1):.0f}%;  D of a ball, pi (R/d)^2, is an angle: its share of the hemisphere is (R/d)^2")

head("7. THE SAME TOTAL THROUGH EVERY SURFACE DOES NOT MAKE IT EVEN OVER DIRECTIONS")
for lam in (0, 1):
    tot = 2 * pi * quad(lambda c: (1 + lam * c), -1, 1)[0]
    print(f"    a push of (1 + {lam} cos)/r^2 from a point: through every ball round it {tot/pi:.3f} pi; ahead {1+lam}, behind {1-lam}")

head("8. OPPOSITE DIRECTIONS CANCEL IN ANY REGION ALIKE ON BOTH SIDES OF THE PLACE, NOT ONLY IN A BALL")
rng = np.random.default_rng(4)
k = 400000
box = rng.uniform(-1, 1, (k, 3)) * np.array([3.0, 1.0, 0.5])
for name, p in (("a box 6 by 2 by 1 centred on the place", box), ("the same box, its centre 0.4 along", box + np.array([0.4, 0, 0]))):
    q = np.vstack([p, -p]) if "centred" in name else p
    rr = np.linalg.norm(q, axis=1)
    m = 12.0 / len(q)
    g = (m * q / rr[:, None] ** 3).sum(0)
    print(f"    {name:42s} pull along its length {g[0]:+.3f}")

head("9. A PULL ADDED UP FROM POINTS THROWN AT RANDOM ROUND THE PLACE HAS NO STANDARD ERROR")
print("    the mean of the square of one point's pull, points nearer than r0 left out: (4 pi/3)(1/r0 - 1/R), without end as r0 -> 0")
want = 4 * pi / 3
for c in (2, -3):
    out = []
    for s in range(60):
        g = np.random.default_rng(1000 + s)
        p = g.normal(size=(400000, 3)); p *= (10 * g.random(400000) ** (1 / 3) / np.linalg.norm(p, axis=1))[:, None]
        p[:, 0] += c
        rr = np.linalg.norm(p, axis=1)
        out.append(want * 1000 / 400000 * (p[:, 0] / rr ** 3).sum())
    out = np.array(out)
    print(f"    a ball of 10, its centre {c:+d} off, 400,000 points, 60 throws: median {np.median(out):+.2f} (exact {want*c:+.3f}), "
          f"middle two thirds +-{(np.quantile(out,5/6)-np.quantile(out,1/6))/2:.2f}, farthest {np.max(np.abs(out-want*c)):.2f}")

head("10. PULL OVER LIGHT IS 4 PI G TIMES THE MASS-TO-LIGHT RATIO")
G, rho, B, R = 1.0, 2.0, 3.0, 0.7
M, Lum = 4 / 3 * pi * R ** 3 * rho, 4 * pi * R * R * pi * B
print(f"    G rho (4R/3)/B = {G*rho*4*R/3/B:.6f};  M/L = {M/Lum:.6f};  4 pi G M/L = {4*pi*G*M/Lum:.6f}")

head("11. THE EVEN SPREAD ON A FLAT RECEIVER: HALF THE CAUCHY, AND WHERE ITS HALVES ARE")
for D in (2, 3, 4, 5):
    cD = math.gamma(D / 2) / pi ** (D / 2)
    area = lambda n: 2 * pi ** (n / 2) / math.gamma(n / 2)
    dens = lambda r: area(D - 1) * r ** (D - 2) * 0.5 * cD / (1 + r * r) ** (D / 2)
    tot = quad(dens, 0, np.inf)[0]
    lo, hi = 0.1, 10.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if quad(dens, 0, mid)[0] < tot / 2: lo = mid
        else: hi = mid
    print(f"    D = {D}: total {tot:.6f}, height at the foot times d^{D-1} {0.5*cD:.6f}, half within {mid:.4f} d of the foot")

head("12. READS FROM THE RETARDED PLACE: LAPLACE'S GAIN IS A SHARE OF THE ANGULAR MOMENTUM (equal masses)")
print(f"    4 pi (mu/M)(v/c) = {4*pi*0.25*0.005:.5e} at v/c = 0.005 (RWC run 3: Delta L 3.92706e-3 with L 0.25: {3.92706e-3/0.25:.5e})")

head("13. THE FIXED TICK'S TURN IN CLK: THE LAST ANGLE, WRAPPED TO HALF A TURN, WAS DIVIDED BY 1,000 ORBITS")


def turned(e, n, orbits):
    h = 2 * pi / n
    x, y, u, v = 1 - e, 0.0, 0.0, math.sqrt((1 + e) / (1 - e))
    a, b = acc(x, y)
    tot = last = 0.0
    for i in range(n * orbits):
        u += h * a / 2; v += h * b / 2; x += h * u; y += h * v; a, b = acc(x, y); u += h * a / 2; v += h * b / 2
        if (i + 1) % n == 0:
            r = math.hypot(x, y); L = x * v - y * u
            w = math.atan2(-u * L - y / r, v * L - x / r)
            tot += (w - last + pi) % (2 * pi) - pi; last = w
    return tot, last


tot, last = turned(0.88, 400, 1000)
print(f"    e = 0.88, 400 steps an orbit, 1,000 orbits: last angle {last:+.4f} (CLK's 1.368); the whole turn {tot:+.3f}, "
      f"{tot/1000:+.2e} an orbit")
for n, orb in ((800, 100), (1600, 100), (3200, 50)):
    t = turned(0.88, n, orb)[0] / orb
    print(f"    {n:5d} steps an orbit: {t:+.3e} an orbit; C(e)(2 pi h/P)^2 = {C(0.88)*(2*pi/n)**2:+.3e}")
print(f"      400 steps an orbit: C(e)(2 pi h/P)^2 = {C(0.88)*(2*pi/400)**2:+.3e}")

head("14. A CYCLE WHOSE STEP FOLLOWS THE ORBIT KEEPS ITS ENERGY AND ITS AXIS AT ANY NUMBER OF STEPS")
for n in (10, 40):
    e, B, h = 0.88, 0.5, 2 * pi / n
    x, y, u, v = 1 - e, 0.0, 0.0, math.sqrt((1 + e) / (1 - e))
    worst = turn = 0.0
    for i in range(100 * n):
        k = (h / 2) / (0.5 * (u * u + v * v) + B); x += k * u; y += k * v
        r = math.hypot(x, y); u -= h * x / r ** 2; v -= h * y / r ** 2
        k = (h / 2) / (0.5 * (u * u + v * v) + B); x += k * u; y += k * v
        r = math.hypot(x, y)
        worst = max(worst, abs(0.5 * (u * u + v * v) - 1 / r + 0.5))
        L = x * v - y * u; turn = max(turn, abs(math.atan2(-u * L - y / r, v * L - x / r)))
    print(f"    e = 0.88, {n} steps an orbit, 100 orbits: energy off by {worst:.1e}, axis turned by {turn:.1e}")

head("15. OVER A SHEET THE PULL SQUARE TO IT HAS A LIMIT; THE SUM OF THE MAGNITUDES HAS NONE")
for R in (10, 1e4, 1e8):
    print(f"    G sigma = 1, d = 1, R = {R:.0e}: square to it {2*pi*(1-1/math.sqrt(1+R*R)):.4f}, magnitudes {pi*math.log(1+R*R):.1f}")

head("16. LATE AND AIMED READS: WHAT IS SAID OF THE MOMENTUM FOR UNEQUAL MASSES (RWC run 3's own figures)")
m = (1.25e-5, 5.00e-5, 2.00e-4)
print(f"    aimed by velocity, masses 1 : 3, as v/c doubles: {m[0]:.2e}, {m[1]:.2e}, {m[2]:.2e}: x{m[1]/m[0]:.1f}, x{m[2]/m[1]:.1f}: second order")

head("17. A CAP OF EVEN PULL ABOUT THE PLACE, NO FACE IN IT, PULLS BY pi/(1 + s^2)")
for s in (0.5, 1, 2):
    al = math.atan(1 / s)
    print(f"    edge at s = {s}: {2*pi*quad(lambda t: math.cos(t)*math.sin(t), 0, al)[0]:.6f}, pi/(1+s^2) = {pi/(1+s*s):.6f}")
