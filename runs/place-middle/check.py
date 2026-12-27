"""The middle of a place (Reads and Writes §5, "What the next read is"; C5.68). Exact at K = 2 and 4, in surds;
by quadrature and in floats to K = 16. Relating ratios is composition: s relative to t is (s - t)/(1 + st)."""
import math
import sympy as sp
from scipy.integrate import quad

rel = lambda s, t: sp.simplify((s - t) / (1 + s * t))           # s as seen from t
print('1. K = 2 and K = 4, exact: the place, the point that stands to its two ends alike, half its turn, '
      'the middle of its two ratios')
for K in (2, 4):
    for j in range(K):
        a = sp.tan(sp.pi * j / (2 * K))
        b = sp.tan(sp.pi * (j + 1) / (2 * K)) if j + 1 < K else sp.oo
        m = sp.Symbol('m', positive=True)
        if b is sp.oo:                                         # far end the horizon: s relative to it is -1/s
            eq = sp.Eq(rel(m, a), 1 / m)
        else:
            eq = sp.Eq(rel(m, a), rel(b, m))
        sol = [sp.nsimplify(sp.radsimp(x)) for x in sp.solve(eq, m) if x.is_positive and
               (sp.N(x) > sp.N(a)) and (b is sp.oo or sp.N(x) < sp.N(b))]
        half = sp.tan(sp.pi * (2 * j + 1) / (4 * K))
        assert len(sol) == 1 and sp.simplify(sol[0] - half) == 0
        rm = 'none' if b is sp.oo else sp.nsimplify((a + b) / 2)
        print(f'   K = {K}, place {j + 1}: alike to both ends {sp.radsimp(half)} = {float(half):.6f}; '
              f'the ratios\' middle {rm}')
print('2. That point is the middle of the place\'s weight 1/(1 + s^2), and the exchange s -> 1/s takes it to the '
      'middle of the place\'s mirror; K = 2 to 16, every place')
worst_w = worst_x = 0.0
diff = []
for K in range(2, 17):
    for j in range(K):
        a, b = math.tan(math.pi * j / (2 * K)), (math.tan(math.pi * (j + 1) / (2 * K)) if j + 1 < K else math.inf)
        h = math.tan(math.pi * (2 * j + 1) / (4 * K))
        lo = quad(lambda s: 1 / (1 + s * s), a, h)[0]
        hi = quad(lambda s: 1 / (1 + s * s), h, b)[0]
        worst_w = max(worst_w, abs(lo - hi))
        mirror = math.tan(math.pi * (2 * (K - 1 - j) + 1) / (4 * K))
        worst_x = max(worst_x, abs(1 / h - mirror) / mirror)
        if b < math.inf:
            diff.append(((a + b) / 2 - h) / (b - a))
print(f'   the two halves\' weights differ by at most {worst_w:.1e}; 1/middle against the mirror\'s middle, '
      f'at most {worst_x:.1e} apart')
print(f'   the ratios\' middle lies past it, toward the horizon, in every place with two ends: by {min(diff):.4f} to '
      f'{max(diff):.4f} of the place\'s width')
