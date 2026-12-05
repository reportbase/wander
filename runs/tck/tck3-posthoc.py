"""TCK run 2, post hoc: D2's e = 0.9 gaps with more orbits (is the fitted slope's wobble the cause?)."""
import math, sys
sys.path.insert(0, 'runs/tck')
from tck1 import precession
formula = lambda e: (lambda G2: math.pi / 8 * (1 / G2 ** 2 - 5 / G2 ** 3))(1 - e * e)
f9 = formula(0.9)
for n, orb in ((3200, 120), (6400, 120), (12800, 120)):
    c = precession(0.9, n, orb) / (2 * math.pi / n) ** 2
    print(f"P/{n}, {orb} orbits: C {c:+.3f}  gap {100*(c/f9-1):+.3f}%")
