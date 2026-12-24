"""EUC's family of folds against Giampieri and Isola's (2005; arXiv:math/0308020), in fractions (24 Dec 2026).

The paper's fold is L*s/(1 - s) below the nexus and (s - 1)/L above it. Folded once more by the exchange, onto s in
[0, 1], it is s -> min(y, 1/y), y = L*s/(1 - s). Theirs is F_r on [0, 1]: (2 - r)x/(1 - r x) up to 1/2, F_r(1 - x) past
it, r = 0 the tent map and r = 1 the Farey map, keeping dx/(1 - r + r x). The claim: with r = 2 - L and
x = L*s/(1 + c*s), c = L - 1, they are one map, and their kept density is L/((s + c)(1 + c*s)) per unit of s, L times
the paper's. No float in it.   python3 -I runs/euc/family.py
"""
from fractions import Fraction as F
import random

random.seed(1)
n, wrong_map, wrong_density = 4000, 0, 0
for _ in range(n):
    L = F(random.randint(101, 200), 100)
    r, c = 2 - L, L - 1
    s = F(random.randint(1, 999), 1000)
    x_of = lambda t: L * t / (1 + c * t)
    y = L * s / (1 - s)
    x = x_of(s)
    u = x if x <= F(1, 2) else 1 - x
    if x_of(min(y, 1 / y)) != (2 - r) * u / (1 - r * u):
        wrong_map += 1
    if L / (1 + c * s) ** 2 / (1 - r + r * x) != L / ((s + c) * (1 + c * s)):
        wrong_density += 1
print(f"{n} pairs of a fold and a share, in fractions: the map unlike theirs {wrong_map}, "
      f"the kept density unlike theirs {wrong_density}")
