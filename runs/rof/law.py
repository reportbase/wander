"""ROF: what R1812 says of a turning ring of fluid, worked before what was seen is opened (plans/rof-plan.md).
A count of m waves gives way by itself only if something shakes it as dearly as a wave costs. The cost is taken as a
small share f of one wave's motion, half the density times the speed squared times its share of the water; the speed is
the thermal wind's. Heat shakes with kT. The flow forgets a change of setting in about the time warmth takes to cross
the gap, L^2/(pi^2 kappa). The ring's shape bounds the count (Hide and Mason): from pi/4 to 3 pi/4 of (b+a)/(b-a)."""
import math
KT = 1.38e-23*293
def cost(a, b, d, dT, om, m, f=1e-3, alpha=2.1e-4, rho=1000):       # metres, kelvin, rad/s; in units of kT
    u = 9.81*alpha*dT*d/(2*om*(b-a)); v = math.pi*(b*b-a*a)*d/m
    return f*.5*rho*u*u*v/KT, u
def settle(a, b, kappa=1.4e-7): return (b-a)**2/(math.pi**2*kappa)   # seconds
def ends(a, b): r = (b+a)/(b-a); return math.pi/4*r, 3*math.pi/4*r
if __name__ == '__main__':
    print('made-up rings of water (a, b, depth in cm; dT; rad/s; waves): speed mm/s, cost of a wave in kT, settling s, the count bounded by')
    for a, b, d, dT, om, m in ((2.5, 8, 14, 4, 1, 3), (4.5, 12, 13, 8, 1, 4), (9.5, 12, 13, 8, 1, 9), (4.5, 12, 4, .5, 3, 5)):
        c, u = cost(a/100, b/100, d/100, dT, om, m); lo, hi = ends(a, b)
        print(f'  {a} {b} {d}; {dT}; {om}; {m}: {1000*u:.1f}, {c:.1e}, {settle(a/100, b/100):.0f}, {lo:.1f} to {hi:.1f}')
    print('a wait only takes off what costs under ln(attempts x wait): one try a second for the age of the world,', round(math.log(4.3e17), 1), 'kT')
    print('the width between the shape\'s bounds is (pi/2)(b+a)/(b-a) counts, never under', round(math.pi/2, 2))
