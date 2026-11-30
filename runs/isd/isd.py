"""ISD: the inverse square as the stage's height in space (plans/isd-plan.md). mpmath, 50 digits."""
from mpmath import mp, mpf, gamma, pi, quad, atan, sin, cos, tan, sqrt, findroot, inf
mp.dps = 50
Ds = [2, 3, 4, 5]
def c(D): return gamma(mpf(D)/2) / pi**(mpf(D)/2)
def sphere_area(m):   # area of S^(m-1) in R^m
    return 2*pi**(mpf(m)/2)/gamma(mpf(m)/2)
def dens(D, d, r): return c(D)*d/(2*(d*d+r*r)**(mpf(D)/2))
def mass_disc(D, d, R):     # landing mass within radius R on the (D-1)-dim surface
    if D == 2: return 2*quad(lambda r: dens(D, d, r), [0, R])
    return sphere_area(D-1)*quad(lambda r: r**(D-2)*dens(D, d, r), [0, R])
def share_dirs(D, alpha):   # share of S^(D-1) within polar angle alpha of the foot
    w = lambda t: sin(t)**(D-2)
    return quad(w, [0, alpha]) / (2*quad(w, [0, pi/2]))
worst = {}
def rec(k, v): worst[k] = max(worst.get(k, 0), abs(v))
print("Q1  landing law")
for D in Ds:
    d = mpf(3)
    for q in ['0.1', '1', '10']:
        R = mpf(q)*d
        rec('Q1', mass_disc(D, d, R) - share_dirs(D, atan(R/d)))
    tot = mass_disc(D, d, inf); rec('Q1tot', tot - mpf(1)/2)
    print(f"  D={D}: total {mp.nstr(tot, 12)}")
print("  worst mass-share", mp.nstr(worst['Q1'], 3), " total-1/2", mp.nstr(worst['Q1tot'], 3))
print("Q2  height")
for D in Ds:
    h1, h2 = dens(D, mpf(3), 0), dens(D, mpf(6), 0)
    rec('Q2h', h1 - c(D)/(2*mpf(3)**(D-1)))
    print(f"  D={D}: height(d)/height(2d) = {mp.nstr(h1/h2, 15)}  (2^(D-1) = {2**(D-1)})")
    rec('Q2r', h1/h2 - 2**(D-1))
    for k in [mpf(7), mpf('1e-3')]:
        for q in ['0.1', '1', '10']:
            rec('Q2s', mass_disc(D, 3*k, mpf(q)*3*k) - mass_disc(D, mpf(3), mpf(q)*3))
        rec('Q2k', dens(D, 3*k, 0)/dens(D, mpf(3), 0) - k**(-(D-1)))
for key in ['Q2h', 'Q2r', 'Q2s', 'Q2k']: print("  worst", key, mp.nstr(worst[key], 3))
print("Q3  one coordinate's slope (share of landings with |x_i| <= d, of those that land)")
for D in Ds:
    d = mpf(3)
    if D == 2:
        frac = mass_disc(2, d, d) / mpf('0.5')
    else:
        # marginal of x_1: integrate the (D-1)-dim density over the other D-2 coordinates
        m = D - 2
        marg = lambda x: sphere_area(m)*quad(lambda r: r**(m-1)*dens(D, d, sqrt(x*x+r*r)), [0, inf]) if m > 0 else dens(D, d, x)
        frac = 2*quad(marg, [0, d]) / mpf('0.5')
    rec('Q3', frac - mpf(1)/2)
    print(f"  D={D}: {mp.nstr(frac, 20)}")
print("  worst", mp.nstr(worst['Q3'], 3))
print("Q4  radial median of the landings")
for D in [2, 3, 4, 5]:
    th = findroot(lambda t: share_dirs(D, t) - mpf(1)/4, mpf('1.0'))
    print(f"  D={D}: theta {mp.nstr(th*180/pi, 10)} deg, R/d = {mp.nstr(tan(th), 12)}")
print("Q5  Lambert share of a disc, s = d/a")
for D in Ds:
    W = lambda t: cos(t)*sin(t)**(D-2)
    tot = quad(W, [0, pi/2])
    E = lambda s: quad(W, [0, atan(1/s)])/tot
    for s in [mpf('0.1'), mpf('0.5'), mpf(1), mpf(2), mpf(10), mpf(1000)]:
        rec('Q5', E(s) - (1+s*s)**(-mpf(D-1)/2))
    sums = [E(s)+E(1/s) for s in [mpf('0.1'), mpf('0.5'), mpf(1), mpf(3)]]
    far = E(mpf(10)**6)*mpf(10)**(6*(D-1))
    print(f"  D={D}: E(1) = {mp.nstr(E(mpf(1)), 12)};  E(s)+E(1/s) at s=0.1,0.5,1,3: "
          + ", ".join(mp.nstr(v, 10) for v in sums) + f";  s^(D-1)·E at s=1e6: {mp.nstr(far, 12)};  E(1e-3) = {mp.nstr(E(mpf('1e-3')), 10)}")
print("  worst closed form", mp.nstr(worst['Q5'], 3))
