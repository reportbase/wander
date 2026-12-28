"""The noise held against the fisheye next to home (R1945): the first K for a noise s. Computed; exact formulas of section 3."""
from math import tan, pi, sqrt
fish = lambda K: sqrt(1 + tan(pi / 2 / K)**2) - 1                         # outer half over inner half, less 1
over = lambda K: tan(pi / 2 / K) - 2 * tan(pi / 4 / K)                    # the same as an amount, home's scale the unit
first = lambda f, s: next(K for K in range(2, 10**6) if f(K) <= s)
print('noise as a share: first K, against pi/sqrt(8 s)')
for s in (.1, .05, .01, .005, .001, .0005, .0001): print(f'   {s:<7} {first(fish, s):4d}  {pi / sqrt(8 * s):7.1f}')
print('noise as an amount, home\'s scale 1: first K, against (pi^3/(32 s))^(1/3)')
for s in (1e-2, 1e-3, 1e-4, 1e-5, 1e-6): print(f'   {s:<7g} {first(over, s):4d}  {(pi**3 / 32 / s)**(1/3):7.1f}')
print('noise halved, K times:', f'{first(fish, 5e-7) / first(fish, 1e-6):.3f} as a share, {first(over, 5e-9) / first(over, 1e-8):.3f} as an amount')
print('16 times the independent parts, noise a quarter, K times:', f'{first(fish, 2.5e-7) / first(fish, 1e-6):.2f} as a share, {first(over, 2.5e-9) / first(over, 1e-8):.2f} as an amount')
