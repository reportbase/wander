"""The heights of a relation-space toolbar's buttons, unclipped (R1941). A computation, no prediction.

two-toolbars.html lays K buttons (K odd) of one width across the bar; button m, from -(K-1)/2 to (K-1)/2, holds the
slopes from tan((m - 1/2)pi/K) to tan((m + 1/2)pi/K), each 1/K of the Cauchy's weight. Drawn as tall as the span it
holds, with home's button the unit, its height is (tan((m + 1/2)x) - tan((m - 1/2)x)) / (2 tan(x/2)), x = pi/K; the end
buttons hold everything out to the horizon and have no top. Checked two ways: the formula against the span between
the page's own edges (built by tangent addition, as edges() does), and the first button off home against 1 + x^2.
"""
import math

def heights(K):
    x = math.pi / K
    return [(math.tan((m + .5) * x) - math.tan((m - .5) * x)) / (2 * math.tan(x / 2)) for m in range((K - 1) // 2)]

def page_edges(K):                       # edges() of two-toolbars.html, by tangent addition, x H
    h = math.tan(math.pi / (2 * K)); t1 = 2 * h / (1 - h * h); H = 1 / t1; cen = [0.0]; ed = []
    for m in range(1, (K - 1) // 2 + 1):
        p = cen[-1]; cen.append((p + t1) / (1 - p * t1))
    for q in cen:
        d = 1 - q * h; ed.append(math.inf if d <= 1e-12 else H * (q + h) / d)
    return ed

ok = True
for K in (5, 15, 21, 41, 101):
    hs, ed = heights(K), page_edges(K)
    spans = [2 * ed[0]] + [ed[a] - ed[a - 1] for a in range(1, len(ed))]
    worst = max(abs(s / spans[0] - hh) / hh for s, hh in zip(spans, hs))
    x = math.pi / K
    near = hs[1] - 1 if len(hs) > 1 else float('nan')
    half = (K - 1) // 4
    print(f"K = {K:3d}: off home {hs[1] if len(hs) > 1 else float('nan'):.4f} (1 + x^2 = {1 + x * x:.4f}),"
          f" half way (m = {half}) {hs[half]:.3f}, three quarters (m = {3 * (K - 1) // 8}) {hs[3 * (K - 1) // 8]:.2f},"
          f" last full (m = {len(hs) - 1}) {hs[-1]:.1f}; end: no top (page edge {ed[-1]});"
          f" page spans agree to {worst:.1e}")
    ok &= worst < 1e-9 and math.isinf(ed[-1])
print("held" if ok else "FAILED")
raise SystemExit(0 if ok else 1)
