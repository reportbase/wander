# The physics paper read cold, part 6 (its §6.4.3; plans/physics-cold-6.md). What the points rest on, worked out. It
# checks sentences against known mathematics and physics, and against the runs' own outputs; it is no test of anything in
# the world.
#   python3 -I runs/physics-cold/sixth.py > runs/physics-cold/sixth.txt      (from the repository's root)
import cmath
import itertools
import math
import re
import statistics as st

import mpmath as mp
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import k1

pi = math.pi


def head(t):
    print("\n" + t)


head("1. ONE CURVE: THE WIDTHS ARE OF THE PART OF THE PULL SQUARE TO THE PLANE; THE WHOLE PULL'S ARE OTHERS")
hw = lambda f: brentq(lambda x: f(x) / f(0) - 0.5, 1e-9, 50)
line_v = lambda x: 1 / (1 + x * x); line_t = lambda x: 1 / math.sqrt(1 + x * x)
pt_v = lambda x: (1 + x * x) ** -1.5; pt_t = lambda x: 1 / (1 + x * x)
print(f"    half-widths, in depths. A line of mass: square part {hw(line_v):.4f}, whole pull {hw(line_t):.4f}. A point: square part "
      f"{hw(pt_v):.4f} (depth = {1/hw(pt_v):.3f} half-widths), whole pull {hw(pt_t):.4f}")
print(f"    totals of the square part: a line of mass per length L, 2GL times {quad(line_v,-np.inf,np.inf)[0]:.6f} = 2 pi G L; a point, GM times "
      f"{2*pi*quad(lambda r: r*pt_v(r),0,np.inf)[0]:.6f} = 2 pi GM, half of 4 pi GM")
print("    height = total over spread: 2 pi G L/(pi c) = 2GL/c, spread pi c; 2 pi GM/(2 pi d^2) = GM/d^2, spread 2 pi d^2")
R = lambda up, dn: 2 * pi * (dn - up)
print(f"    mass on both sides of the plane: 3 below and 1 above gives {R(1,3)/pi:.0f} pi G where 4 below gives {R(0,4)/pi:.0f} pi G")

head("2. A HALF-WIDTH IS A LENGTH: ITS NUMBER MOVES WITH THE UNIT (R1902)")
print(f"    a depth of 30 m has a half-width of {30*hw(pt_v):.2f} m, or {30*hw(pt_v)/0.3048:.2f} ft; in steps of 0.75 m, {30*hw(pt_v)/0.75:.2f} steps, whatever the unit")

head("3. SIZE: A BALL SHOWS NONE, FROM ANY PLANE THAT MISSES IT; TWO MASSES DO, BY THE SQUARE OF THEIR SPREAD OVER THE DEPTH")
for a in (0.1, 0.2, 0.4):
    al = lambda x: 0.5 * ((1 + (x - a) ** 2) ** -1.5 + (1 + (x + a) ** 2) ** -1.5)
    ac = lambda x: (1 + x * x + a * a) ** -1.5
    print(f"    two equal masses at +-{a} of the depth: half-width along them {hw(al):.4f}, across {hw(ac):.4f}, one point {hw(pt_v):.4f}")

head("4. TWO SUMS, NOT ONE: THE PULL AT A PLACE, OVER THE DIRECTIONS THERE; AND THE TOTAL THROUGH A SURFACE, OVER THE DIRECTIONS FROM THE MASS")


def pair(a, b, c):  # Van Oosterom and Strackee: D + iN for the triangle a, b, c seen from the origin; tan(Omega/2) = N/D
    a, b, c = (np.array(v, float) for v in (a, b, c)); la, lb, lc = (np.linalg.norm(v) for v in (a, b, c))
    return complex(la * lb * lc + a @ b * lc + a @ c * lb + b @ c * la, a @ np.cross(b, c))


def join(tris):  # product of the pairs, and the running half-angle Omega/2
    ang = 0.0; w = 1 + 0j
    for t in tris:
        p = pair(*t); ang += cmath.phase(p); w *= p / abs(p)
    return w, ang


def octa(cen, r):  # an octahedron, corners at centre +- r on the axes, faces outward; seen from the origin
    cen = np.array(cen, float); out = []
    for s in itertools.product((1, -1), repeat=3):
        v = [cen + r * s[i] * np.eye(3)[i] for i in range(3)]
        if np.dot(np.cross(v[1] - v[0], v[2] - v[0]), np.array(s)) < 0: v[1], v[2] = v[2], v[1]
        out.append(v)
    return out


for name, cen in (("round the mass", (0, 0, 0)), ("round a place 2 off, not round the mass", (2, 0, 0))):
    w, ang = join(octa(cen, 1.0))
    print(f"    a closed surface {name}: the join ends {w.real:+.6f}{w.imag:+.0e}i, half-angle {ang/pi:+.4f} pi")
print("    and the pull at that place, 2 off a unit mass, is GM/4, not none: the join is not the sum at the place")

head("5. THE JOIN'S HORIZON: PASSED ONCE BY tan(Omega/4), TWICE BY N/D = tan(Omega/2); AND A RIM IN A PLANE THROUGH THE MASS HAS TO GO ROUND IT")
print("    once round, Omega = 4 pi: Omega/4 = pi, through pi/2 once; Omega/2 = 2 pi, through pi/2 and 3 pi/2")
ring = [(3, 0, 0), (0, 4, 0), (-5, 0, 0), (0, -3, 0)]; off = [(3, 0, 0), (12, 5, 0), (8, 15, 0), (4, 3, 0)]
for name, poly, ap in (("round the mass", ring, (0, 0, 2)), ("beside it", off, (6, 6, 7))):
    tris = [(ap, poly[i], poly[(i + 1) % 4]) for i in range(4)]
    w, ang = join(tris)
    print(f"    a cap whose rim lies in the mass's plane, {name}: ends {w.real:+.6f}{w.imag:+.0e}i, half-angle {ang/pi:+.4f} pi")
V = [1.5, -2.5, 3.5, -4.5, 5.5, -6.5]
pts = [(0.5 + i, 1 / 3 + j, 0.25 + k) for i, j, k in itertools.product((-1, 0, 1), repeat=3)]
ends = {"all": 0, "none": 0, "half": 0}
for p in pts:
    f = []
    for s in itertools.product((0, 1), repeat=3):
        v = [np.eye(3)[i] * V[2 * i + s[i]] - np.array(p) for i in range(3)]
        n = np.cross(v[1] - v[0], v[2] - v[0])
        if n @ (v[0] + np.array(p)) < 0: v[1], v[2] = v[2], v[1]
        f.append(v)
    a = join(f)[1] / pi
    ends["all" if abs(a - 2) < 1e-6 else "none" if abs(a) < 1e-6 else "half"] += 1
print(f"    run 3's 27 masses, worked again: {ends}. The half was a mass put on a face by itself")

head("6. A SMEAR AND A ROW: WHERE THEY PART BY A TENTH, AND WHERE BY THE SMEAR'S WHOLE ERROR (ACT RUN 1'S OUTPUT, AND WORKED AGAIN)")
txt = open("runs/act/act-run1.txt").read()
for m in re.findall(r"N=(\d+): .*?K <= N failing A4: (\[.*?\]); K_part (\d+)", txt):
    print(f"    N = {m[0]}: apart by over a tenth at K = {m[1]} among K up to N; by the whole of the smear's error first at K = {m[2]}")
print("    so the bound foretold them within a tenth up to K = N, and they were a tenth apart EARLIER than that, not later")

L1, L2, c, d = -3.0, 5.0, 1.0, 1.5


def Ec(m, K, c=c, d=d):  # a rod's error on a read of K places, complex (GAR); unit mass
    z = m + 1j * c; a = np.conj(-(z - 1j * d) / (z + 1j * d)); e = (-1) ** (K + 1)
    return (1 + a) ** 2 * e * a ** (K - 1) / (1 - e * a ** K) / d


def law(L1, L2, c, d):
    e = L2 if abs(L2) >= abs(L1) else L1
    z = e + 1j * c; up = np.conj(2j * d / (z * z + d * d))
    F = lambda k: abs(k * (L2 - L1) * up / 2 / cmath.sinh(k * (L2 - L1) * up / 2) - 1) - 1
    k = 0.05
    while F(k) < 0: k += 0.01
    return brentq(F, k - 0.01, k), up


ks, up = law(L1, L2, c, d)
gx, gw = np.polynomial.legendre.leggauss(400)
xs = np.concatenate([(a + b) / 2 + (b - a) / 2 * gx for a, b in ((-3, -1), (-1, 1), (1, 3), (3, 5))]); ws = np.concatenate([gw] * 4)
print(f"    |x/sinh x - 1| = 1 at K = {ks:.4f} N, x = 4 (K/N) u' complex, u' = {up.real:.4f}{up.imag:+.4f}i")
for N in (16, 32, 64, 128):
    ms = L1 + (np.arange(N) + 0.5) * 8 / N; K = 2
    while True:
        s = np.sum(ws * Ec(xs, K)) / 8; r = np.sum(Ec(ms, K)) / N
        if abs(r - s) >= abs(s): break
        K += 1
    print(f"    N = {N}: first apart by the smear's own error at K = {K}, {K/N:.3f} N, against {ks*N:.1f}")
six = [law(*g)[0] for g in ((-3, 5, 1, 1.5), (-3, 5, 2, 1.5), (-3, 5, 1, 4), (-1, 3, 0.5, 1), (-10, 2, 1, 1.5), (0, 20, 1, 1))]
print("    the six layouts' K over N: " + ", ".join(f"{k:.2f}" for k in six))

head("7. THE ROWS ARE OF RODS SEEN END ON, NOT OF POINT MASSES IN SPACE")
mp.mp.dps = 30
for u in (0.5, 1.0, 2.0, 2.5):
    rod = 1 / math.sinh(2 * pi * u)
    b = lambda f: mp.nsum(lambda n: u / (u * u + (n - f) ** 2) ** mp.mpf(1.5), [-mp.inf, mp.inf])
    hi, lo = b(0), b(mp.mpf(1) / 2)
    print(f"    u = {u}: half-ripple over the mean, rods {rod:.3e} = 1/sinh(2 pi u); point masses {float((hi-lo)/(hi+lo)):.3e}, "
          f"{float((hi-lo)/(hi+lo))/rod:.2f} times as much (first term 4 pi u K1(2 pi u) = {4*pi*u*k1(2*pi*u):.3e})")


def parting(N, point, c=c, d=d):  # run 1's measure: the first K at which the largest gap over 20 K is the largest error's
    q = np.longdouble; Kmax = 330; big = 1200
    ms = q(L1) + (np.arange(N, dtype=q) + q(0.5)) * 8 / N
    if point:
        f = lambda x: np.sum(c / ((x[:, None] - ms) ** 2 + c * c) ** q(1.5), axis=1) / N
        A = lambda x, L: (L - x) / (c * np.sqrt((L - x) ** 2 + c * c))
        g = lambda x: (A(x, L2) - A(x, L1)) / 8
    else:
        f = lambda x: np.sum(2 * c / ((x[:, None] - ms) ** 2 + c * c), axis=1) / N
        g = lambda x: 2 * (np.arctan((L2 - x) / c) - np.arctan((L1 - x) / c)) / 8
    pil = 4 * np.arctan(q(1)); at = lambda K: d * np.tan(((np.arange(K, dtype=q) + q(0.5)) / K - q(0.5)) * pil)
    Rf, Rg = f(at(big)).sum() / big, g(at(big)).sum() / big
    gap, err = [], []
    for K in range(2, Kmax):
        x = at(K); e, h = f(x).sum() / K - Rf, g(x).sum() / K - Rg
        gap.append(abs(e - h)); err.append(abs(h))
    for i in range(Kmax - 22):
        if max(gap[i:i + 20]) >= max(err[i:i + 20]): return i + 2


print("    run 1's measure of parting, N = 4, 8, 16, 32, 64: rods at K = " + ", ".join(str(parting(N, False)) for N in (4, 8, 16, 32, 64)))


def smear_err(K, big=4000):  # an even smear of point masses in space, the read the same K places along the line
    f = lambda x: ((L2 - x) / np.hypot(L2 - x, c) - (L1 - x) / np.hypot(L1 - x, c)) / 8
    at = lambda K: d * np.tan(((np.arange(K) + 0.5) / K - 0.5) * pi)
    return math.fsum(f(at(K))) / K - math.fsum(f(at(big))) / big


e = [smear_err(K) for K in (100, 200, 400)]
print(f"    for point masses in space the smear's own error at K = 100, 200, 400 is {e[0]:.2e}, {e[1]:.2e}, {e[2]:.2e}: down by {e[0]/e[1]:.1f} and {e[1]/e[2]:.1f} at a doubling,")
print("    a power of K (1/K^4) and not tanh(D/2)^K: their pull falls as the cube of the distance, which is not smooth across the horizon on this line. So the law in K/N is the rods'")
print("    first K with row and smear apart by the smear's error, over 20 K, point masses, N = 4, 16, 64 (none = not by K = 308): " + ", ".join(str(parting(N, True)) for N in (4, 16, 64)))
mp.mp.dps = 30

head("8. DAMPNEY'S STAND-INS ARE POINT MASSES ON A PLANE, NOT A ROW: THE TWO WARNINGS ARE THEN NOT EACH OTHER'S SQUARE")


def plane(u, M=8):  # one point mass a station on a square grid u spacings deep, unending: eigenvalues sum exp(-2 pi u |k + G|)
    n = np.arange(-M, M + 1); X, Y = np.meshgrid(n, n)
    lam = lambda kx, ky: math.fsum(np.exp(-2 * pi * u * np.hypot(X + kx, Y + ky)).ravel())
    cond = lam(0, 0) / lam(0.5, 0.5)
    G = np.exp(-2 * pi * u * np.hypot(X, Y)); hi = G.sum(); lo = (G * (-1.0) ** (X + Y)).sum()
    G[M, M] = 0; diff = (G * (1 - (-1.0) ** (X + Y))).sum()
    return cond, diff / (hi + lo)


for u in (1.0, 2.5, 6.0):
    rr, rc = 1 / math.sinh(2 * pi * u), math.cosh(pi * u); pc, pr = plane(u)
    print(f"    u = {u}: a row, half-ripple {rr:.2e}, condition {rc:.3g}, half-ripple x condition^2 = {rr*rc*rc:.4f};  a plane grid, {pr:.2e}, {pc:.3g}, {pr*pc*pc:.3g}")
print("    the row's condition number is of an unending or closed row with an even number of masses to the period; with an odd number:")
for n in (5, 9, 65):
    lam = lambda k, u: math.fsum(math.exp(-2 * pi * u * abs(k + j)) for j in range(-30, 31))
    print(f"      {n} masses to the period, u = 1: {lam(0,1.0)/lam((n-1)/2/n,1.0):.4f} against cosh(pi) = {math.cosh(pi):.4f}")

head("9. EVEN STATIONS: x/sin x PARTS AT 0.6034 STATIONS A MASS; THE 1,234 AT ONE STATION A MASS IS ONE CASE'S")
xs_ = brentq(lambda x: x / math.sin(x) - 2, 1, 3)
print(f"    x/sin x - 1 = 1 at x = {xs_:.4f}, {xs_/pi:.4f} stations a mass")
mp.mp.dps = 40


def acs(N, ratio, c=1, d=4):  # row's error over the smear's at `ratio` stations a mass
    L = mp.mpf(8); s = L / N; D = s / ratio; c, d = mp.mpf(c), mp.mpf(d); I = mp.mpc(0, 1)

    def E(m):
        ps = [I * d, -I * d, m + I * c, m - I * c]; tot = 0
        for p in ps:
            den = mp.mpf(1)
            for q in ps:
                if q is not p: den *= p - q
            tot += -mp.pi * (2 * c * d / mp.pi / den) * mp.cot(mp.pi * p / D)
        return mp.re(tot) - 2 * (c + d) / (m * m + (c + d) ** 2)
    row = mp.fsum(E(-3 + (j + mp.mpf(1) / 2) * s) for j in range(N)) / N
    edges = [mp.mpf(-3) + L * k / (2 * N) for k in range(2 * N + 1)]
    sm = mp.quad(E, edges, maxdegree=4) / L
    return row / sm


for N in (32, 64, 96):
    print(f"    N = {N}, one station a mass: row's error over the smear's {float(acs(N, 1)):.0f}")
print("    the first-order term i (r'/r)(s/2)(cot x - 1/x), r = the residue at an end e, in layout e + i, height 4:")
for e in (0.0, 0.5, -3.0, 5.0):
    p = e + 1j; rr = -2 * p / (p * p + 16)
    print(f"      end {e:+.1f} off the foot: r'/r = {rr.real:+.3f}{rr.imag:+.3f}i" + ("  (turns the phase)" if abs(rr.imag) < 0.2 * abs(rr.real) else "  (changes the size)"))
t3 = open("runs/acs/acs-run3.txt").read()
print("    run 3's own words: " + " | ".join(l.strip()[:150] for l in t3.splitlines() if l.startswith(("F1", "F2"))))

head("10. WRITES AT THE WHOLE NUMBERS: THE HALF-RIPPLE, AND WHAT 'CANNOT TELL' ASKS")
for H in (1, 2, 8):
    print(f"    {H} writes a thumb: half-ripple {1/math.sinh(2*pi*H):.2e}, 2exp(-2 pi H) = {2*math.exp(-2*pi*H):.2e}")
for t in (1e-2, 1e-3, 1e-6):
    print(f"    a ripple of {t:g} of the mean is what is left at {math.asinh(1/t)/(2*pi):.2f} writes a thumb")
print("    where a row's masses stop being told apart, foretold as ln(1/s)/pi, s the noise as a share of the largest pull:")
for s, u in ((1e-6, 5.0), (1e-3, 2.75)):
    print(f"      s = {s:g}: ln(1/s)/pi = {math.log(1/s)/pi:.2f}, found {u}, later by {u-math.log(1/s)/pi:.2f} spacings")

head("11. A CHAIN OF BLURS IS ONE OF HEIGHT h1 + (h2 + h3)/M ONLY WHERE EACH BLUR IS A CAUCHY")
u = 0.3 + (0.3 + 0.3) / 10
print(f"    Cauchys of 0.3, 0.3, 0.3 with a magnification of 10: one of {u:.2f}. Bells of the same: {math.sqrt(0.3**2+(0.3**2+0.3**2)/100):.4f}, squares adding, not {u:.2f}")
mtf = lambda v: 2 / pi * (math.acos(v) - v * math.sqrt(1 - v * v)) if v < 1 else 0.0
print(f"    a round lens at its sharpest passes {mtf(0.25):.3f}, {mtf(0.5):.3f}, {mtf(0.9):.3f}, {mtf(1.1):.0f} of a ripple at 0.25, 0.5, 0.9 and 1.1 of its cut-off, where a Cauchy that starts "
      f"alike passes {math.exp(-1/pi):.3f}, {math.exp(-2/pi):.3f}, {math.exp(-3.6/pi):.3f}, {math.exp(-4.4/pi):.3f}: not a Cauchy, and no layer in the run was a measured lens")

head("12. TWO LINES APART: THE BOUND HANGS ON THE HALF-PLANE DISTANCE AND ON THE SHARES")


def bound(z1, z2, w):  # Cramer-Rao bound on the share w of the first, for one count drawn; places and widths unknown
    C = lambda x, z: z.imag / (pi * ((x - z.real) ** 2 + z.imag ** 2))
    n = 20000; th = (np.arange(n) + 0.5) * pi / n - pi / 2; x = np.tan(th); J = 1 + x * x
    f = w * C(x, z1) + (1 - w) * C(x, z2); g = []
    for z, a in ((z1, w), (z2, 1 - w)):
        q = (x - z.real) ** 2 + z.imag ** 2; k = C(x, z)
        g += [a * k * 2 * (x - z.real) / q, a * k * (1 / z.imag - 2 * z.imag / q)]
    g = np.array([C(x, z1) - C(x, z2)] + g); F = (g * J / f) @ g.T * pi / n
    return math.sqrt(np.linalg.inv(F)[0, 0])


def pairz(D, r):  # widths' ratio r, mean width 1, half-plane distance D
    g1, g2 = 1 / math.sqrt(r), math.sqrt(r); q = 2 * (math.cosh(D) - 1) - (g1 - g2) ** 2
    s = math.sqrt(q); return complex(-s / 2, g1), complex(s / 2, g2)


for D in (1.5, 3.0):
    for w in (0.5, 0.25, 0.1):
        print(f"    distance {D}, shares {w:g} and {1-w:g}: bound on the share, one count, " + ", ".join(f"{bound(*pairz(D, r), w):.4f}" for r in (1, 2, 4)) + "  (widths 1, 2, 4 to 1)")
print("    noise laid evenly on channels, the same pair with all its lengths made larger (SEP run 4's post hoc output):")
for l in open("runs/sep/sep4-posthoc-out.txt").read().splitlines():
    m = re.match(r"carried ([\d.]+) from i: turn-laid ([\d.]+), even in frequency ([\d.]+), counts ([\d.]+)", l)
    if m: print(f"      carried {m[1]}: even in the turn {float(m[2]):.2f}, even in frequency {float(m[3]):.2f}, counted {float(m[4]):.2f}")

head("13. THE MEASURED LINES, FROM THE RUNS' OUTPUTS")
rows = [l.split() for l in open("runs/sep/sep6-out.txt").read().splitlines() if re.match(r"\s*\d+\.\d+ \(", l)]
dat = [(float(r[7]), float(r[5])) for r in rows]
far = [q for D, q in dat if D > 1.4]; near = [q for D, q in dat if D <= 1.4]
print(f"    X-ray doublets: all {len(dat)}, median {st.median(q for _, q in dat):.3f}; the {len(far)} past 1.4 apart, median {st.median(far):.3f}, from {min(far):.3f} to {max(far):.3f}; "
      f"the {len(near)} nearer, {', '.join(f'{q:.2f}' for q in near)}")
print("    with nothing held fixed (run 5): " + re.search(r"median ratio [\d.]+", open("runs/sep/sep5-out.txt").read())[0])
s3 = open("runs/sep/sep3-out.txt").read()
for k in ("N2 M1", "N2 M2", "N4: methods", "N1:", "N2:", "N3:", "N5:"):
    print("    ethanol: " + next(l for l in s3.splitlines() if l.startswith(k)))

head("14. A READ'S OWN PLACES HAVE A PEAK TOO; THE LAW WANTS ONE END FARTHER OFF; AND THE RODS NEARER THAN THE STANDPOINT")
six_l = ((-3, 5, 1, 1.5), (-3, 5, 2, 1.5), (-3, 5, 1, 4), (-1, 3, 0.5, 1), (-10, 2, 1, 1.5), (0, 20, 1, 1))


def pts(L1, L2, n=400, parts=8):
    g, w = np.polynomial.legendre.leggauss(n); h = (L2 - L1) / parts
    return np.concatenate([L1 + h * (k + (g + 1) / 2) for k in range(parts)]), np.concatenate([w] * parts) / (2 * parts)


print("    row's error over the smear's at a read's own even places, x complex, its largest over K, 32 rods; and |x/sinh x| there:")
for i, (a_, b_, c_, d_) in enumerate(six_l):
    N = 32; ms = a_ + (np.arange(N) + 0.5) * (b_ - a_) / N; X, W = pts(a_, b_); up_ = law(a_, b_, c_, d_)[1]; best = (0, 0)
    for K in range(8, int(2.2 * six[i] * N)):
        r = np.sum(Ec(ms, K, c_, d_)) / N; t = np.sum(W * Ec(X, K, c_, d_))
        if abs(t) < 1e-13: break
        if abs(r / t) > best[0]: best = (abs(r / t), K)
    x = best[1] / N * (b_ - a_) * up_ / 2
    print(f"      layout {i+1}: {best[0]:.2f} times at K = {best[1]/N:.2f} N, x = {x.real:.2f}{x.imag:+.2f}i, |x/sinh x| = {abs(x/cmath.sinh(x)):.2f}" + ("" if abs(best[1] - int(2.2 * six[i] * N) + 1) > 1 else "  (still rising or level where the count stops: no peak)"))
print("    a stretch with its two ends alike, -4 to 4: the law's K is " + f"{law(-4, 4, 1, 1.5)[0]:.2f} N; first apart by the smear's own error at K =", end=" ")
for a_, b_ in ((-4, 4), (-3.9, 4.1)):
    X, W = pts(a_, b_); o = []
    for N in (64, 128, 256):
        ms = a_ + (np.arange(N) + 0.5) * (b_ - a_) / N
        for K in range(2, 2000):
            t = np.sum(W * Ec(X, K)); r = np.sum(Ec(ms, K)) / N
            if abs(np.real(r - t)) >= abs(np.real(t)) if (a_ == -4) else abs(r - t) >= abs(t): break
        o.append(K)
    print(", ".join(map(str, o)) + (" for 64, 128, 256 rods (their real parts, which is what is read)" if a_ == -4 else f" where the law gives {law(a_, b_, 1, 1.5)[0]:.2f} N = " + ", ".join(f"{law(a_, b_, 1, 1.5)[0]*N:.0f}" for N in (64, 128, 256))))
    if a_ == -4: print("      and with one end a little farther, -3.9 to 4.1, at K =", end=" ")
print("    even stations, 32 rods 1 deep, row's error over the smear's at 0.32, 0.64 and 1 station a rod:")
for d_ in (0.5, 0.7, 1.5, 4):
    print(f"      read from {d_} up: " + ", ".join(f"{float(acs(32, q, 1, d_)):.3f}" for q in (0.32, 0.64, 1)))
