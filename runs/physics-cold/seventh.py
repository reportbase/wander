# The physics paper's section 6.4.4 read cold (plans/physics-cold-7.md): its figures worked again.
# Exact arithmetic is not needed here: doubles throughout. No new data: the Brezno values are runs/fcl/fcl11.py's, read
# from a figure; the Birmingham values are the 17 stations as runs/fcl/fcl13-run.txt prints them (Stray et al. 2022,
# Source Data Fig. 3, CC BY 4.0), to two decimals, with the total errors.
# Run from the repository's root: python3 -I runs/physics-cold/seventh.py
import re, numpy as np
from scipy.optimize import least_squares
from scipy.integrate import quad
G, E = 6.674e-11, 1e-9

def ls(f, p0s, lo=None, hi=None):
    best = None
    for p0 in p0s:
        r = least_squares(f, p0, xtol=1e-14, ftol=1e-14, gtol=1e-14, x_scale='jac',
                          bounds=(lo, hi) if lo is not None else (-np.inf, np.inf))
        if best is None or r.cost < best.cost: best = r
    C = np.linalg.inv(best.jac.T @ best.jac)
    return best.x, np.sqrt(np.diag(C)), 2*best.cost, C

print('1. Brezno: the depth from the width (FCL run 11), and its errors')
src = open('runs/fcl/fcl11.py').read()
arr = lambda n: np.array(eval(re.search(n + r' = np\.array\((\[.*?\])\)', src, re.S).group(1)))
X = np.arange(0, 101, 5.0); MID = {'P1': 16.25, 'P2': 17.25}; BOX = {'P1': (12.5, 20.0), 'P2': (13.5, 21.0)}
line = lambda p, x: p[0] - p[1]*p[3]/((x - p[2])**2 + p[3]**2)
FIT = {}
for n in ('P1', 'P2'):
    y = arr(n)
    p, e, c2, C = ls(lambda q: (line(q, X) - y)/0.004, [[0, .8, 50, d] for d in (8, 16, 30)], [-1, 0, 0, 1], [1, 9, 100, 99])
    k = (c2/17)**.5; FIT[n] = (p, e, C)
    print(f'  {n}: {p[3]:.2f} +- {e[3]:.2f} m against {MID[n]}: {100*(p[3]/MID[n]-1):+.1f}%, {(p[3]-MID[n])/e[3]:+.2f} errors; '
          f'chi2/dof {c2/17:.2f}, errors made as wide as the scatter {k*e[3]:.2f} m, {(p[3]-MID[n])/(k*e[3]):+.2f} of them; '
          f'mass {p[1]*1e-5/(2*6.6743e-11)/1000:.0f} t/m, depth and mass tied {C[1,3]/e[1]/e[3]:.2f}')
d1, d2 = FIT['P1'][0][3], FIT['P2'][0][3]; e1, e2 = FIT['P1'][1][3], FIT['P2'][1][3]
print(f'  the two depths {d1-d2:.1f} m apart, {(d1-d2)/np.hypot(e1,e2):.1f} joint errors, over one tunnel whose own depth there differs by 1.0 m')

print('2. Brezno: the mass from the total (OCD), and where the depth comes from')
ends = (X <= 20) | (X >= 80)
endline = lambda y: y - np.polyval(np.polyfit(X[ends], y[ends], 1), X)
F = lambda d, x0: np.trapezoid(endline(d/((X - x0)**2 + d*d)), X)/np.pi
for n in ('P1', 'P2'):
    y = arr(n); T = -np.trapezoid(y, X)*1e-5/(2*np.pi*6.6743e-11)/1000; p = FIT[n][0]
    print(f'  {n}: the area as it stands {T:.0f} t/m; share kept {F(MID[n],p[2]):.3f} at the built depth, {F(BOX[n][0],p[2]):.3f} roof, {F(BOX[n][1],p[2]):.3f} floor; '
          f'mass {T/F(MID[n],p[2]):.0f} with the built depth, {T/F(p[3],p[2]):.0f} with the depth of its own width')
# clay densities at the tunnel's level (12.5 to 20 m), read by eye off Blecha and Masin's Fig. 3, to about 20 kg/m3
log = [1640, 1660, 1680, 1740, 1750, 1750, 1760, 1750]; wet = [1770, 1770, 1825, 1885, 1850, 1895, 1920, 1930]
lo_, hi_ = lambda r: (r*60.4 - 2300*18.5)/1000, lambda r: (r*62.2 - 2300*16.7)/1000
for nm, a_, b_ in (("OCD's own range, 1950 to 2170", 1950, 2170), ('logged in the borehole', np.mean(log), np.mean(log)),
                   ('soil laboratory, by water content', np.mean(wet), np.mean(wet)), ('rock laboratory, by weighing', 2170, 2170)):
    print(f'  missing mass worked out from the size, the lining and the clay, {nm}: {a_:.0f} to {b_:.0f} kg/m3, {lo_(a_):.0f} to {hi_(b_):.0f} t/m')
print(f'  71.4 and 60.9 against the low end 75.2: {100*(71.4/75.2-1):+.0f}%, {100*(60.9/75.2-1):+.0f}%')

print('3. Birmingham: the depth from the gradient (FCL runs 13 and 14)')
rows = [re.findall(r'[-+]?\d+\.\d+', l) for l in open('runs/fcl/fcl13-run.txt') if '(total' in l]
x, y, s = (np.array([float(r[i]) for r in rows]) for i in (0, 1, 3))
pair = lambda p, xx, b=1.0: p[2]*(p[1]/((xx-p[0])**2 + p[1]**2) - (p[1]+b)/((xx-p[0])**2 + (p[1]+b)**2))/b + p[3]
P0 = [[a, z, A, 0] for a in (-1, .5, 1) for z in (.5, 1.5, 3) for A in (-500, 500)]
lo, hi = [-10, .01, -1e7, -1e5], [10, 20, 1e7, 1e5]
p, e, c2, C = ls(lambda q: (pair(q, x) - y)/s, P0, lo, hi); pd, ed, Cd = p, e, C
k = (c2/13)**.5; w = (p[1]*(p[1]+1))**.5; lam = lambda A: A*E/(2*G)
print(f'  lower sensor to axis {p[1]:.3f} +- {e[1]:.3f} m against 2.0: {100*(p[1]/2-1):+.0f}%, {(p[1]-2)/e[1]:+.2f} errors; chi2 {c2:.1f} on 13; errors as wide as the scatter {k*e[1]:.2f} m')
print(f'  from the ground {p[1]-.5:.2f} against 1.5: {100*((p[1]-.5)/1.5-1):+.0f}%; half-distance of the crossings {w:.2f} m, about {p[0]:+.2f}')
print(f'  the constant fitted {p[3]:+.0f} +- {e[3]:.0f} E: the crossings are of the curve less that. The values as given run {y.min():.0f} to {y.max():.0f} E, told from the station at 0')
print(f'  mass {lam(p[2]):.0f} +- {lam(e[2]):.0f} kg/m; depth and mass tied {C[1,2]/e[1]/e[2]:+.3f}')
def held(D):
    b = None
    for a in np.linspace(-4, 6, 41):
        q, ee, c, _ = ls(lambda q: (pair([q[0], D, q[1], q[2]], x) - y)/s, [[a, A, 0] for A in (-500, 500)], [-10, -1e7, -1e5], [10, 1e7, 1e5])
        if b is None or c < b[2]: b = (q, ee, c)
    return b
q, ee, c = held(2.0)
print(f'  the depth held at 2.0 (DEN has mass -343 +- 670 and chi2 75.5): mass {lam(q[1]):.0f} +- {lam(ee[1]):.0f} kg/m, place {q[0]:+.2f}, chi2 {c:.2f}; {(-7454-lam(q[1]))/lam(ee[1]):+.2f} errors from -7454')
r = least_squares(lambda q: (pair([q[0], 2.0, q[1], q[2]], x) - y)/s, [0.5, 500, 0], xtol=1e-15, ftol=1e-15, gtol=1e-15)
print(f"  DEN's own start, one only: place {r.x[0]:+.2f} m, mass {lam(r.x[1]):.0f}, chi2 {2*r.cost:.2f}")

def tunnel(xx, w=2.05, h=2.02, rho=-1800.0):
    gz = lambda xi, hh: quad(lambda z: np.arctan((xi-(.53-w/2))/(z+hh)) - np.arctan((xi-(.53+w/2))/(z+hh)), 1.5-h/2, 1.5+h/2)[0]
    return np.array([2*G*rho*(gz(a, .5) - gz(a, 1.5))/E for a in xx])
W = 1/s**2
def off(m): c = ((y - m)*W).sum()/W.sum(); return (((y - m - c)/s)**2).sum()
sh = lambda D, a: D/((x-a)**2 + D*D) - (D+1)/((x-a)**2 + (D+1)**2)
A74 = -7454*2*G/E; ch, D74 = min((off(A74*sh(D, a)), D) for D in np.linspace(1, 4, 121) for a in np.linspace(-1, 2, 61))
print(f'  the mass held at -7454 and all else free: depth {D74:.2f}, chi2 {ch:.2f}, up {ch-c2:.2f}: {(ch-c2)**.5:.1f} errors, not 2.6; {((ch-c2)/k**2)**.5:.1f} with errors as wide as the scatter')
t = tunnel(x); ks = np.linspace(.3, 1.2, 901); cs = np.array([off(q*t) for q in ks]); b = ks[cs.argmin()]; in1 = ks[cs <= cs.min() + 1]
print(f"  the plans' box in its place, its mass alone free: {b:.2f} +- {(in1[-1]-in1[0])/2:.2f} of the plans', {-7454*b:.0f} kg/m, chi2 {cs.min():.1f}; at the plans' mass {off(t):.1f}")
print(f"  the article's tunnel, 2 m by 2 m inside with 0.2 m walls (2300 against soil at 1800): {-1800*4 + 500*(2.4**2 - 4):.0f} kg/m; DEN's lined figure -4077 puts the wall inside the void; the data {(-3778 + 1800*4 - 500*(2.4**2-4))/1434:+.1f} errors from the first")
print(f"  the authors' density with the tunnel's size and the ground put in, -1.80 +- 0.15 g/cm3: {-1800*4.141:.0f} +- {150*4.141:.0f} kg/m")

print('4. What the 46% is made of')
site, tun = (1.8212, -584.3), (2.1140, -1073.5)
H = lambda t: t[1]/(t[0]*(t[0]+1))
print(f'  height at the foot, A/(D1 D2): site {H(site):.1f} E, tunnel alone {H(tun):.1f} E, ratio {H(site)/H(tun):.3f}; D1 D2 ratio {site[0]*(site[0]+1)/(tun[0]*(tun[0]+1)):.3f}; mass ratio {site[1]/tun[1]:.3f}')
print(f'  half-distance of the crossings, sqrt(D1 D2): {(site[0]*(site[0]+1))**.5:.3f} against {(tun[0]*(tun[0]+1))**.5:.3f}, ratio {((site[0]*(site[0]+1))/(tun[0]*(tun[0]+1)))**.5:.3f}')
print(f'  depth moved {100*(site[0]/tun[0]-1):+.0f}%, {(tun[0]-site[0])/ed[1]:.2f} of the data\'s errors')

print('5. Does a neighbour leave the width alone? One rod at depth 1, another beside it, the sum fitted as one rod and a constant')
xx = np.arange(-6, 6.01, .1); rod = lambda a, d, m: m*d/((xx-a)**2 + d*d)
for a, d, m in ((0.0, 3, 1), (1.0, 1, .3), (1.5, 1, .3), (3.0, 1, .3), (3.0, 1, -.3), (6.0, 1, 1), (0.0, 0.3, .1), (0.0, 30, 100)):
    yy = rod(0, 1, 1) + rod(a, d, m)
    q, _, c, _ = ls(lambda q: q[2]*q[1]/((xx-q[0])**2 + q[1]**2) + q[3] - yy, [[a0, d0, 1, 0] for a0 in (0, .5) for d0 in (.5, 1, 2)], [-6, .01, -99, -99], [6, 50, 999, 99])
    print(f'  neighbour of {m} of its mass, {a} to the side, {d} deep: depth {100*(q[1]-1):+.0f}%, mass {100*(q[2]-1):+.0f}%, height {100*(q[2]/q[1]-1):+.0f}%')

# the reader's example: two walls where the authors' model has them, past the stations' ends, their density put in (it is not published)
def slab(xx, x0, w, z1, z2, rho):
    gz = lambda xi, hh: quad(lambda z: np.arctan((xi-(x0-w/2))/(z+hh)) - np.arctan((xi-(x0+w/2))/(z+hh)), z1, z2)[0]
    return np.array([2*G*rho*(gz(a, .5) - gz(a, 1.5))/E for a in xx])
def rod(yy):
    best = (1e99,)
    for D in np.linspace(1.2, 3.6, 241):
        for a in np.linspace(0, 1, 41):
            M = np.c_[sh(D, a), np.ones(len(x))]; q = np.linalg.lstsq(M, yy, rcond=None)[0]; c = ((M@q - yy)**2).sum()
            if c < best[0]: best = (c, D, q[0]*E/(2*G))
    return best[1:]
bare = tunnel(x); wl = slab(x, -5.16, .35, 0, 5, 600) + slab(x, 6.75, .4, 0, 10.83, 600); add = 600*(.35*5 + .4*10.83)
for nm, yy, m in (('the tunnel alone', bare, -7454), ('with the two walls, 600 kg/m3 over the soil', bare + wl, -7454 + add)):
    D, l = rod(yy); print(f"  Birmingham, {nm}: all the mass there {m:.0f} kg/m, read as one rod {l:.0f}, depth {D:.2f}")
print("6. S2's mass in suns needs no G: a cubed over P squared, in the Sun-Earth distance and years")
a, P = 1060.4, 16.079
print(f'  {a**3/P**2:.4g} suns; at 125.5 mas, 8320 pc, 16.0 yr: {(0.1255*8320)**3/16.0**2:.4g}; distance {8629/8320-1:+.1%}, mass {4.612/4.45-1:+.1%} and {4.612/4.28-1:+.1%}')
for nm, u, v in (('e, places and dates', .8796, .8839), ('size, mas', 123.2, 125.5), ('period', 16.08, 16.0), ('e, all', .8798, .8839), ('size, all', 122.88, 125.5)):
    print(f'  {nm}: {u} against {v}, {100*(u/v-1):+.1f}%')

print("7. Medford's cave, the counter-case (FCL run 11): 7.1 +- 1.6 ft against 24 ft:", f'{7.1/24:.2f} of it')

print('8. Inside a shell: the chord and Gauss')
rng = np.random.default_rng(7); worst = 0
for _ in range(1000):
    p = rng.normal(size=3); p *= rng.random()/np.linalg.norm(p); u = rng.normal(size=3); u /= np.linalg.norm(u)
    b = p @ u; D = (b*b - p @ p + 1)**.5; c1, c2_ = abs((p + (-b+D)*u) @ u), abs((p + (-b-D)*u) @ u); worst = max(worst, abs(c1 - c2_))
print(f'  the two ends of 1,000 chords, difference of the slants {worst:.0e}')
