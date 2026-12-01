# RGZ run 1: is one read genus 0? Predictions in plans/rgz-plan.md, committed before this script. Run: python3 runs/rgz/rgz.py
import mpmath as mp
V = {}
mp.mp.dps = 90
TOL = lambda: mp.mpf(10) ** -60
def share_star(rho, a, b):      # region containing the look, boundary rho(phi), phi in [a, b]
    return mp.quad(lambda f: 1 - 1 / mp.sqrt(1 + rho(f) ** 2), [a, (a + b) / 2, b]) / (2 * mp.pi)

# G1
s1 = share_star(lambda f: mp.mpf(1), 0, 2 * mp.pi)
print('G1 disc about the look, r = 1:', mp.nstr(s1, 20), ' - (1 - 1/sqrt2):', mp.nstr(s1 - (1 - 1 / mp.sqrt(2)), 3))
V['G1'] = abs(s1 - (1 - 1 / mp.sqrt(2))) < TOL()

# G2: a round cone of tan(alpha) = 1/2 about the screen point (px, py)
def cone_share(px, py, tanal):
    u = mp.matrix([px, py, 1]); u = u / mp.norm(u)
    k = 1 / (1 + mp.mpf(tanal) ** 2)                 # cos^2 alpha
    w = mp.sqrt(u[0] ** 2 + u[1] ** 2); uz = u[2]; phi0 = mp.atan2(u[1], u[0])
    psim = mp.acos(mp.sqrt(k - uz ** 2) / w)
    def g(t):                                        # psi = psim * sin t, t in [-pi/2, pi/2]
        psi = psim * mp.sin(t)
        A = w ** 2 * mp.cos(psi) ** 2 - k; B = 2 * w * mp.cos(psi) * uz; C = uz ** 2 - k
        d = max(B * B - 4 * A * C, 0)
        r1 = (B - mp.sqrt(d)) / (2 * abs(A)); r2 = (B + mp.sqrt(d)) / (2 * abs(A))
        return (1 / mp.sqrt(1 + r1 ** 2) - 1 / mp.sqrt(1 + r2 ** 2)) * psim * mp.cos(t)
    return mp.quad(g, [-mp.pi / 2, 0, mp.pi / 2]) / (2 * mp.pi)
target = 1 - 2 / mp.sqrt(5)
c1 = cone_share(1, 0, mp.mpf(1) / 2); c2 = cone_share(mp.mpf(3) / 2, 1, mp.mpf(1) / 2)
print('G2 cone tan(alpha)=1/2 about (1,0):', mp.nstr(c1, 20), ' about (3/2,1):', mp.nstr(c2, 20), ' 1 - 2/sqrt5:', mp.nstr(target, 20))
print('   gaps', mp.nstr(c1 - target, 3), mp.nstr(c2 - target, 3))
V['G2'] = abs(c1 - target) < TOL() and abs(c2 - target) < TOL()

# G3: the square and a triangle
sq = 8 * mp.quad(lambda f: 1 - mp.cos(f) / mp.sqrt(1 + mp.cos(f) ** 2), [0, mp.pi / 8, mp.pi / 4]) / (2 * mp.pi)
print('G3 square |x|,|y| <= 1:', mp.nstr(sq, 20), ' - 1/3:', mp.nstr(sq - mp.mpf(1) / 3, 3))
P = [mp.matrix([0, 0, 1]), mp.matrix([2, 0, 1]), mp.matrix([1, 3, 1])]
dot = lambda a, b: sum(a[i] * b[i] for i in range(3))
cross = lambda a, b: mp.matrix([a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]])
r = [mp.norm(p) for p in P]
num = abs(dot(P[0], cross(P[1], P[2])))
den = r[0] * r[1] * r[2] + dot(P[0], P[1]) * r[2] + dot(P[0], P[2]) * r[1] + dot(P[1], P[2]) * r[0]
Om = 2 * mp.atan2(num, den)
fmax = mp.atan2(3, 1)
def rho_tri(f):                                       # the ray from (0,0) meets the side (2,0)-(1,3): x = 2 - t, y = 3t
    t = 2 * mp.sin(f) / (3 * mp.cos(f) + mp.sin(f)); return mp.sqrt((2 - t) ** 2 + (3 * t) ** 2)
tri = share_star(rho_tri, 0, fmax) + 0                # the look at a vertex: the region is the wedge [0, fmax] up to the side
print('G3 triangle quadrature:', mp.nstr(tri, 20), ' Van Oosterom-Strackee Omega/2pi:', mp.nstr(Om / (2 * mp.pi), 20), ' gap', mp.nstr(tri - Om / (2 * mp.pi), 3))
rel3 = mp.pslq([tri * mp.pi, mp.atan2(num, den)], maxcoeff=10 ** 8, maxsteps=10 ** 6)
print('   PSLQ [share*pi, atan(num/den)]:', rel3, ' num, den:', mp.nstr(num, 8), mp.nstr(den, 12))
V['G3'] = abs(sq - mp.mpf(1) / 3) < TOL() and abs(tri - Om / (2 * mp.pi)) < TOL() and rel3 in ([1, -1], [-1, 1])

# G4: a circle on the screen off the look
def off_circle(c, a):
    return share_star(lambda f: c * mp.cos(f) + mp.sqrt(a * a - c * c * mp.sin(f) ** 2), 0, mp.pi) * 2
def basis(v):
    s2, s5, s13 = mp.sqrt(2), mp.sqrt(5), mp.sqrt(13)
    return [v, 1, mp.pi, 1 / mp.pi, s2, s5, s13, mp.pi * s2, mp.pi * s5, mp.pi * s13, mp.log(2), mp.log(3), mp.log(5), mp.log(13)]
mp.mp.dps = 220
g4 = off_circle(mp.mpf(1) / 2, 1)
mp.mp.dps = 200
rel = mp.pslq(basis(g4), maxcoeff=10 ** 12, maxsteps=10 ** 6)
print('G4 circle centre (1/2,0) radius 1: share', mp.nstr(g4, 20), ' relation:', rel)
ok = True
if rel is not None and rel[0] != 0:
    mp.mp.dps = 420; v = off_circle(mp.mpf(1) / 2, 1); res = abs(sum(c * b for c, b in zip(rel, basis(v))))
    print('   residual at 400 digits:', mp.nstr(res, 5)); ok = res > mp.mpf(10) ** -380
V['G4'] = ok
V['G5'] = all(V.values())
print('verdicts:', {k: ('not killed' if v else 'KILLED') for k, v in V.items()})
