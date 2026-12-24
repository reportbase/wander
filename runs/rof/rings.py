"""ROF: each published ring worked from how it was run, before what was seen is opened (runs/rof/inputs.md).
Settling: warmth across the gap where the ring is heated (law.settle), the spin-up H/(2 (nu Omega)^(1/2)) where it is
not. Cost of a wave in kT at a thousandth of its motion; the speed is the thermal wind's where heated, else as put in."""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from law import cost, settle, ends, KT
def spin(H, om, nu=1e-6): return H/(2*math.sqrt(nu*om))
def by_speed(a, b, d, u, m, rho=1000, f=1e-3): return f*.5*rho*u*u*math.pi*(b*b-a*a)*d/m/KT
heated = {'A': (.045, .12, .135, 7.5, .5, 3), 'B': (.095, .12, .135, 6.7, 2.4, 9), 'C': (.045, .12, .135, 8, 1, 3),
          'E': (.045, .12, .135, 2.5, .5, 3), 'L': (.045, .12, .05, 5, .84, 4), 'M': (.025, .08, .14, 6.5, 2, 3)}
other = {'F': (.108, .432, .187, 9.42, .1, 2), 'G': (.0625, .125, .25, 2, .02, 2), 'I': (.0045, .008, 1.5e-7, None, .001, 5),
         'J': (.05, .0572, .2009, None, .1, 5)}
if __name__ == '__main__':
    print('ring: cost of a wave in kT; settling, and five of them (h); (b+a)/(b-a); the count bounded by (heated rings)')
    for k, (a, b, d, dT, om, m) in heated.items():
        c, u = cost(a, b, d, dT, om, m); s = settle(a, b); lo, hi = ends(a, b)
        print(f'  {k}: {c:.0e}; {s:.0f} s, {5*s/3600:.1f} h; {(b+a)/(b-a):.2f}; {lo:.1f} to {hi:.1f}')
    for k, (a, b, d, om, u, m) in other.items():
        s = f'{spin(d, om):.0f} s' if om else 'not worked'
        print(f'  {k}: {by_speed(a, b, d, u, m):.0e}; {s}; {(b+a)/(b-a):.2f}; speed put in')
