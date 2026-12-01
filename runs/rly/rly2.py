# RLY run 2. Predictions in plans/rly-plan.md ("Run 2: predictions"), committed before this script.
import numpy as np, mpmath as mp
from scipy import stats
mp.mp.dps = 40
C = lambda m, g: (lambda x: g / (mp.pi * ((x - m) ** 2 + g ** 2)))
X = [-5, -1, 0, mp.mpf('0.7'), 3, 10]
def conv(fa, ma, fb, mb, x):  # (fa*fb)(x), split at the real parts of both factors' poles
    pts = sorted({mp.mpf(ma), mp.mpf(x) - mp.mpf(mb)})
    return mp.quad(lambda t: fa(t) * fb(x - t), [-mp.inf] + pts + [mp.inf])
v = {}
worst = 0
for name, (fa, ma, fb, mb, fc) in {
        'f1*f2 vs C(0.5+3i)': (C(0, 1), 0, C(mp.mpf('0.5'), 2), mp.mpf('0.5'), C(mp.mpf('0.5'), 3)),
        'C(0.5+3i)*f3 vs C(-0.5+6i)': (C(mp.mpf('0.5'), 3), mp.mpf('0.5'), C(-1, 3), -1, C(mp.mpf('-0.5'), 6))}.items():
    for x in X:
        a, b = conv(fa, ma, fb, mb, x), fc(x); e = abs(a - b) / b; worst = max(worst, e)
        print(f"Q1' {name}  x={mp.nstr(x,3):>5}  rel diff {mp.nstr(e,3)}")
v["Q1'"] = worst < mp.mpf('1e-30'); print(f"Q1' worst {mp.nstr(worst,3)}")

rng = np.random.default_rng(20261202); N = 100_000
def relay(hs):
    land = np.zeros(N); inc = []
    for g in hs:
        s = g * np.tan(np.pi * (rng.random(N) - 0.5)); inc.append(s); land = land + s
    return land, inc
hiqr = lambda a: (lambda q: (q[1] - q[0]) / 2)(np.quantile(a, [0.25, 0.75]))
S = {}; ok = True
for hs in [(1, 2, 3), (3, 2, 1), (2, 2, 2), (6,)]:
    S[hs], inc = relay(hs)
    if hs == (1, 2, 3): incs = inc
ks = list(S)
for i, a in enumerate(ks):
    e = abs(hiqr(S[a]) / 6 - 1); print(f"Q2' {a}: half IQR off {100*e:.2f}%"); ok &= e < 0.015
    for b in ks[i + 1:]:
        d = stats.ks_2samp(S[a], S[b]).statistic; print(f"Q2'   KS {a} vs {b}: {d:.4f}"); ok &= d < 0.008
for g, a in zip((1, 2, 3), incs):
    e = abs(hiqr(a) / g - 1); print(f"Q2' kept write gamma {g}: off {100*e:.2f}%"); ok &= e < 0.015
v["Q2'"] = ok

ginv = lambda y: (3 * y - 1) / (2 - y)
fY = lambda y: C(0, 1)(ginv(y)) * 5 / (2 - y) ** 2   # g(X1) ~ Cauchy(0.5 + 0.5i); its poles' real part 0.5
fP = C(mp.mpf('0.5'), mp.mpf('1.5')); worst = 0
for x in X:
    pts = sorted({mp.mpf('0.5'), mp.mpf(2), mp.mpf(x)})
    a = mp.quad(lambda y: fY(y) * C(0, 1)(x - y), [-mp.inf] + pts + [mp.inf]); b = fP(x)
    e = abs(a - b) / b; worst = max(worst, e); print(f"Q3' x={mp.nstr(x,3):>5} rel diff {mp.nstr(e,3)}")
X1 = np.tan(np.pi * (rng.random(N) - 0.5)); X2 = np.tan(np.pi * (rng.random(N) - 0.5))
q = np.quantile((2 * X1 + 1) / (X1 + 3) + X2, [0.25, 0.75]); print(f"Q3' quartiles {q[0]:.4f} {q[1]:.4f}")
v["Q3'"] = worst < mp.mpf('1e-30') and abs(q[0] + 1) < 0.07 and abs(q[1] - 2) < 0.07
print(f"Q3' worst {mp.nstr(worst,3)}")
v["Q7'"] = v["Q1'"] and v["Q2'"] and v["Q3'"]   # with run 1's Q5, not killed
print("\nVERDICTS:", {k: ('not killed' if b else 'KILLED') for k, b in v.items()})
