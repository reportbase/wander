# The physics paper read cold, part 3 (its §6.1 to §6.3; plans/physics-cold-3.md). What the points rest on, worked out. It
# checks sentences against known mathematics and physics; it is no test of anything in the world.
#   python3 -I runs/physics-cold/third.py [hyg_v38.csv.gz [gcns-table1c.tsv]] > runs/physics-cold/third.txt
# Parts 12 and 13 need the star tables of plans/mag-plan.md and
# plans/gcn-plan.md (not committed); without them they are left out.
import csv, gzip, hashlib, io, math, sys
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar

pi = math.pi


def head(t):
    print("\n" + t)


def slope(f, d, e=1e-5):
    return (math.log(f(d * (1 + e))) - math.log(f(d * (1 - e)))) / (math.log(1 + e) - math.log(1 - e))


head("1. THE BARE LINE'S PAINT FALLS AS 1/d; A RIBBON'S DOES NOT")
print("  a bare line, half-length 1, power 1 per length: per unit of angle along it, 1/(4 pi d)")
for d in (1, 2, 4):
    print(f"    d = {d}: {1/(4*pi*d):.5f}")
w = 1e-3
print(f"  a ribbon of breadth {w}, brightness 1: per unit of angle along it, and per unit of solid angle")
for d in (1, 2, 4):
    across = 2 * math.atan(w / (2 * d))
    print(f"    d = {d}: {across:.3e}, {across/(2*math.atan(w/(2*d))):.3f}   (the breadth's own angle falls as 1/d)")

head("2. LIGHT ON A FLAT RECEIVER COUNTS EACH DIRECTION BY ITS COSINE")
for d in (0.5, 1, 3, 10):
    a = math.atan(1 / d)
    print(f"  disc of radius 1 at {d}: plain solid angle {2*pi*(1-math.cos(a)):.5f}, by the cosine {pi*math.sin(a)**2:.5f}, "
          f"pi/d^2 {pi/d**2:.5f}")

head("3. WHICH COUNTS HAVE THEIR CORNER AT d = a: the share there, the slope there, where the slope is half way")
cases = {
    "disc, by the cosine: a^2/(a^2+d^2)": (lambda d: 1 / (1 + d*d), 0, -2),
    "disc, plain solid angle: 1 - cos": (lambda d: 1 - d / math.sqrt(1 + d*d), 0, -2),
    "line, all directions alike: arctan(b/d)/d": (lambda d: math.atan(1/d) / d, -1, -2),
    "line, on a flat receiver: 1/(d sqrt(d^2+b^2))": (lambda d: 1 / (d * math.sqrt(1 + d*d)), -1, -2),
    "sphere from its surface: 1/(1+gap)^2": (lambda d: 1 / (1 + d)**2, 0, -2),
}
for n, (f, lo, hi) in cases.items():
    mid = brentq(lambda d: slope(f, d) - (lo + hi) / 2, 0.05, 20)
    print(f"  {n:47s} slope at 1 {slope(f, 1):.4f}, half way {(lo+hi)/2}, met at {mid:.4f}")
print(f"  shares of the directions in front at 1: the disc's plain {1-math.cos(pi/4):.4f}, by the cosine {math.sin(pi/4)**2:.4f}; "
      f"the line's, of a half turn, {2/pi*math.atan(1):.4f}")
print("  so a share of directions is not enough: the plain one has 0.2929 at the corner, and its slope is half way elsewhere")

head("4. TWO DISCS FACING: the product gives the distance only far off")
def F12(r1, r2, d):
    X = 1 + (d*d + r2*r2) / (r1*r1)
    return 0.5 * (X - math.sqrt(X*X - 4 * (r2/r1)**2))
for d in (0.5, 1, 3, 10, 100):
    p = F12(1, 2, d) * F12(2, 1, d)
    est = math.sqrt(math.sqrt(pi * pi * 4) / (pi * math.sqrt(p)))
    print(f"  radii 1 and 2 at {d}: ratio {F12(1,2,d)/F12(2,1,d):.6f}, distance from the product {est:.4f}, off by {100*(est/d-1):.1f}%")

head("5. A SOURCE WITH THE FOOT OUTSIDE IT: does E(d) = E(c^2/d)?")
def E_poly(P, d):
    # the light of an evenly bright flat polygon (vertices in the plane) on a patch facing it a distance d over the origin
    d = np.atleast_1d(np.asarray(d, float)); s = np.zeros(len(d)); P = np.asarray(P, float)
    for (ax, ay), (bx, by) in zip(P, np.roll(P, -1, axis=0)):
        nx, ny, nz = d*(ay - by), d*(bx - ax), ax*by - ay*bx
        m = np.sqrt(nx*nx + ny*ny + nz*nz)
        s += np.arctan2(m, ax*bx + ay*by + d*d) * nz / np.maximum(m, 1e-300)
    return s / (2 * pi)
def miss(P):
    ds = np.exp(np.linspace(-3, 3, 61)); top = E_poly(P, np.exp(np.linspace(-1, 2, 301))).max()
    f = lambda c: abs(E_poly(P, c*ds) - E_poly(P, c/ds)).max()
    c0 = min(np.exp(np.linspace(0, 1.6, 81)), key=f)
    o = minimize_scalar(f, bounds=(c0*0.96, c0*1.04), method="bounded", options={"xatol": 1e-7})
    return o.fun / top, o.x, top
n = 720
circle = [(3 + 2*math.cos(2*pi*k/n), 2*math.sin(2*pi*k/n)) for k in range(n)]
for name, P in (("disc, radius 2, centre 3 off", circle[::6]), ("square, side 4, centre 3 off", [(1, -2), (5, -2), (5, 2), (1, 2)]),
                ("triangle beside the foot", [(1, 0), (5, -1), (4, 3)])):
    m, c, top = miss(P)
    print(f"  {name}: best c {c:.3f}, worst miss {100*m:.2f}% of its greatest light {top:.4f}")
print(f"  the disc's tangent length, sqrt(9 - 4) = {math.sqrt(5):.4f} (its circle drawn with 120 sides)")

head("6. WHICH SHAPES PAIR: the square and the ellipse 1 : 2, foot at the centre")
def dev(rho):
    ph = (np.arange(4000) + 0.5) * 2 * pi / 4000; r2 = rho(ph)**2; c = math.exp(np.mean(np.log(r2)) / 2)
    x = np.log(r2) / 2 - math.log(c)
    ts = np.exp(np.linspace(0, 4.6, 120))[:, None]
    f = lambda q: abs((r2/((c*q*ts)**2 + r2) + r2/((c*q/ts)**2 + r2)).mean(1) - 1).max()
    best = minimize_scalar(f, bounds=(0.99, 1.01), method="bounded", options={"xatol": 1e-9}).fun
    return c, f(1.0), best, np.mean(x**3)
for name, rho in (("square, half-side 1", lambda p: 1/np.maximum(abs(np.cos(p)), abs(np.sin(p)))),
                  ("ellipse 1 : 2", lambda p: 1/np.sqrt(np.cos(p)**2 + np.sin(p)**2/4))):
    c, g, b, m3 = dev(rho)
    print(f"  {name}: middle {c:.4f}, the worst miss with c there {g:.2e} of pi L, with c moved to make it least {b:.2e}; "
          f"over the third moment {m3:.2e}: {g/m3:.3f} and {b/m3:.3f}")

head("7. THE GROUNDED BALL (radius 1, a charge 1 at 2 on the axis; the image -1/2 at 1/2)")
D = 2.0
def sigma(u):
    return -(D*D - 1) / (4*pi*(1 + D*D - 2*D*u)**1.5)
def induced(x):
    # the potential on the axis at x of the charge gathered on the ball
    return quad(lambda u: 2*pi*sigma(u) / math.sqrt(1 + x*x - 2*x*u), -1, 1, limit=200)[0]
for x in (1.5, 4.0, 8.0, 0.3):
    print(f"  at {x}: the charge itself {1/abs(D-x):.5f}, the ball's gathered charge {induced(x):+.5f}, the image {-0.5/abs(x-0.5):+.5f}")
print(f"  on the ball the whole is 0: {1/abs(D-1) + induced(1+1e-9):+.6f}; all the gathered charge {2*pi*quad(sigma,-1,1)[0]:+.5f}")

head("8. THE SPHERE THROUGH THE STANDPOINT, AND THE THUMB'S SPHERE")
for s in (0.001, 0.5, 1, 3, 30):
    t = math.atan(s); f = math.cos(t)
    area = f*f / f                       # area per solid angle of r = cos t: r^2 over the cosine of its slant, which is cos t
    even = 1 / pi                        # the sphere of diameter 1 has area pi
    print(f"  slope {s:6}: even directions over the sphere's even law {(1/(2*pi)/area)/even:.5f}, sqrt(1+s^2)/2 = {math.sqrt(1+s*s)/2:.5f}")
print("  a glowing sphere of radius H lights the flat screen that touches it as the two-dimensional Cauchy of scale H:")
def lambert(rho, n=1200):
    u = -1 + (np.arange(n) + 0.5) * 2 / n; ph = (np.arange(n) + 0.5) * 2 * pi / n
    u, ph = np.meshgrid(u, ph); q = np.sqrt(1 - u*u); x, y = q*np.cos(ph), q*np.sin(ph)
    px, py, pz = rho - x, -y, 1 - u; r2 = px*px + py*py + pz*pz
    return 4*pi*np.mean(np.clip(x*px + y*py + u*pz, 0, None) * pz / r2**2)
for rho in (0.5, 1, 2):
    print(f"    {rho} thumbs across: {lambert(rho):.4f} against pi/(1+r^2)^1.5 = {pi/(1+rho*rho)**1.5:.4f}")

head("9. ROUND THE LOOK: the share of the front within r thumbs, 1 - 1/sqrt(1+r^2)")
for r in (1, math.sqrt(3)):
    print(f"  r = {r:.4f}: {1-1/math.sqrt(1+r*r):.4f}")

head("10. A LAW WITH 4 pi IN IT AND NO SPHERE")
print(f"  h/4pi over hbar/2 = {(1/(4*pi)) / ((1/(2*pi))/2):.4f}: the 4 pi of the uncertainty rule is twice a full turn of phase")

head("11. COUNTS BY FLUX: the exponent is unmoved, the count is not")
def N(S, unit=1.0, reach=math.inf):
    return sum(w * 4/3*pi*min(math.sqrt(L/(4*pi*S*unit)), reach)**3 for L, w in ((1, .7), (30, .3)))
print(f"  even spread without end: slope {(math.log(N(2e-3))-math.log(N(1e-3)))/math.log(2):.4f}; the same number S in a unit twice as large: "
      f"N falls to {N(1e-3, 2)/N(1e-3):.4f} of itself")
print(f"  the same spread ending at 20: slope {(math.log(N(2e-4, reach=20))-math.log(N(1e-4, reach=20)))/math.log(2):.4f} among the faint")

def layer(R, s0, s1):
    # a flat even layer, half as thick as 1, seen from its middle: how many lie within R, in the latitudes sin b = s0 to s1
    u = np.linspace(s0, s1, 4001); return np.trapezoid(np.minimum(R, 1/np.maximum(u, 1e-9))**3 / 3, u)
print("  an even flat layer seen from its middle, one brightness; the exponent by how far the count reaches (half-thicknesses)")
for name, lo, hi in (("all round", 0, 1), ("within 10 degrees of the plane", 0, math.sin(math.radians(10))), ("past 60 degrees", math.sin(math.radians(60)), 1)):
    print(f"    {name:31s}" + "  ".join(f"{R}: {math.log(layer(R*1.01, lo, hi)/layer(R/1.01, lo, hi))/math.log(1.01**2)/2:.2f}" for R in (0.5, 1, 2, 4, 8)))

if len(sys.argv) > 1:
    head("12. THE STARS' SLOPES, WITH THEIR ERRORS (4,000 resamplings; HYG v3.8, plans/mag-plan.md, plans/cnt-plan.md)")
    raw = open(sys.argv[1], "rb").read()
    print("  sha256", hashlib.sha256(raw).hexdigest()[:16], "(the plan's is 9e914eb4544c1d8f)")
    K = math.log2(10) / 2.5; S = []; allv = []
    for r in csv.DictReader(io.TextIOWrapper(gzip.GzipFile(fileobj=io.BytesIO(raw)), encoding="utf-8")):
        if r["hip"] and r["mag"]:
            allv.append((float(r["mag"]), float(r["ra"]) * 15, float(r["dec"])))
        if not r["hip"] or not r["dist"] or not r["mag"] or r["var"].strip():
            continue
        d = float(r["dist"])
        if 0 < d < 100000:
            S.append((d, float(r["mag"]), r["spect"].replace(" ", "")))
    giant = lambda s: s.startswith("K0III") and not s.startswith("K0III-IV")
    dwarf = lambda s: len(s) >= 3 and s[0] == "G" and s[1] in "012345" and (
        s[2:].startswith("V") or (s[2] == "." and "V" in s[3:5] and "IV" not in s[3:6]))
    fit = lambda x, y: ((x-x.mean())*(y-y.mean())).sum() / ((x-x.mean())**2).sum()
    rng = np.random.default_rng(1)
    def rep(name, sel):
        a = np.array([(math.log2(d), -K*m) for d, m, _ in sel]); n = len(a)
        b = [fit(*a[i].T) for i in rng.integers(0, n, (4000, n))]
        print(f"  {name}: {n} stars, slope {fit(*a.T):.3f} +- {np.std(b):.3f}")
    g = [t for t in S if giant(t[2]) and 20 <= t[0] <= 140]
    rep("K0 III, 20 to 140 pc", g); rep("  of them no fainter than V 7.3", [t for t in g if t[1] <= 7.3])
    print(f"  fainter than V 7.3, where the catalogue stops being complete: {sum(t[1] > 7.3 for t in g)} of {len(g)}")
    dw = [t for t in S if dwarf(t[2]) and t[0] <= 23]
    rep("G0-G5 V within 23 pc", dw); rep("  without the nearest, 1.3 pc off", [t for t in dw if t[0] > 3])
    v = np.array(allv); ra, dec = np.radians(v[:, 1]), np.radians(v[:, 2])
    ra0, de0 = np.radians(192.85948), np.radians(27.12825)
    b = np.degrees(np.arcsin(np.sin(dec)*np.sin(de0) + np.cos(dec)*np.cos(de0)*np.cos(ra - ra0)))
    steps = np.arange(4, 7.3 + 1e-9, 0.1)
    def cs(m):
        c = np.searchsorted(np.sort(m), steps, "right"); return fit(K*steps, np.log2(c))
    for name, sel in (("plane, |b| < 10", abs(b) < 10), ("poles, |b| > 60", abs(b) > 60)):
        m = v[sel, 0]; m = m[m <= 7.3]
        bs = [cs(m[rng.integers(0, len(m), len(m))]) for _ in range(200)]
        print(f"  counts by light, V 4 to 7.3, {name}: {len(m)} stars, {cs(m):.3f} +- {np.std(bs):.3f}")

if len(sys.argv) > 2:
    head("13. NUMBER BY DISTANCE, 25 TO 100 PC, ON THE NEARBY STARS (a fresh copy of the plan's table; no RUWE cut)")
    lines = [l for l in open(sys.argv[2], encoding="utf-8").read().split("\n") if l.strip() and not l.startswith("#")][3:]
    A = []
    for l in lines:
        f = [x.strip() for x in l.split("\t")]
        if len(f) < 8 or not (f[4] and f[5] and f[6] and f[7]) or float(f[2]) < 10 or float(f[2]) < 10 * float(f[3]):
            continue
        A.append((float(f[0]), float(f[1]), float(f[2]), float(f[4]), float(f[5]) - float(f[6])))
    ra, dec, plx, G, col = np.array(A).T; ra, dec = np.radians(ra), np.radians(dec); D = 1000 / plx
    b = np.degrees(np.arcsin(np.sin(dec)*np.sin(de0) + np.cos(dec)*np.cos(de0)*np.cos(ra - ra0)))
    band = abs(G + 5 + 5*np.log10(plx/1000) - 3.4*col - 1.9) <= 1.5
    xs = np.arange(math.log2(25), math.log2(100) + 1e-9, 0.05)
    def grow(d):
        return fit(xs, np.log2(np.searchsorted(np.sort(np.log2(d)), xs, "right")))
    def show(name, k):
        d = D[k]; e = np.std([grow(d[rng.integers(0, len(d), len(d))]) for _ in range(40)])
        return f"{name} {grow(d):.3f} +- {e:.3f}"
    print(f"  {len(lines)} rows"); four = np.zeros(len(D), bool)
    for name, lo, hi in (("G", .75, .95), ("K", 1., 1.5), ("early M", 2., 2.5), ("late M", 2.5, 3.)):
        k = band & (col >= lo) & (col < hi); four |= k
        print("  " + show(f"{name:8s}", k) + show(";  plane", k & (abs(b) < 15)) + show(", poles", k & (abs(b) > 45)))
    print("  " + show("the four  plane", four & (abs(b) < 15)) + show(", poles", four & (abs(b) > 45)))
