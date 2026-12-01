# RLY: the relay as a read-write cycle. Run from the repository root: python3 runs/rly/rly.py
# Predictions in plans/rly-plan.md, committed before this script was written.
import time, numpy as np
import mpmath as mp
from scipy import integrate, optimize, stats

def C(z):  # Cauchy(z) density as an mpmath function
    m, g = mp.re(z), mp.im(z)
    return lambda x: g / (mp.pi * ((x - m) ** 2 + g ** 2))

verdict = {}
# ---------------- Q1 ----------------
mp.mp.dps = 40
t0 = time.time()
z1, z2, z3 = mp.mpc(0, 1), mp.mpc(0.5, 2), mp.mpc(-1, 3)
f1, f2, f3 = C(z1), C(z2), C(z3)
def f12(y):
    return mp.quad(lambda t: f1(t) * f2(y - t), [-mp.inf, 0, y - 0.5, mp.inf])
def f123(x):
    return mp.quad(lambda y: f12(y) * f3(x - y), [-mp.inf, 0.5, x + 1, mp.inf])
fC = C(z1 + z2 + z3)
worst = 0
for x in [-5, -1, 0, mp.mpf('0.7'), 3, 10]:
    a, b = f123(x), fC(x)
    e = abs(a - b) / b
    worst = max(worst, e)
    print(f"Q1 x={mp.nstr(x,3):>5}  relay {mp.nstr(a,20)}  one read {mp.nstr(b,20)}  rel diff {mp.nstr(e,3)}")
verdict['Q1'] = worst < mp.mpf('1e-25')
print(f"Q1 worst {mp.nstr(worst,3)}  ({time.time()-t0:.0f} s) ->", 'not killed' if verdict['Q1'] else 'KILLED')

# ---------------- Q2 ----------------
rng = np.random.default_rng(20261201)
N = 100_000
def relay(heights, feet=None, n=N):
    feet = feet or [0] * len(heights)
    land = np.zeros(n); inc = []
    for m, g in zip(feet, heights):
        step = m + g * np.tan(np.pi * (rng.random(n) - 0.5))
        inc.append(step); land = land + step
    return land, inc
def hiqr(a):
    q1, q3 = np.quantile(a, [0.25, 0.75]); return (q3 - q1) / 2
samples = {}
for hs in [(1, 2, 3), (3, 2, 1), (2, 2, 2), (6,)]:
    samples[hs], inc = relay(list(hs))
    if hs == (1, 2, 3): incs = inc
ok = True
keys = list(samples)
for i in range(len(keys)):
    h = hiqr(samples[keys[i]]); e = abs(h / 6 - 1)
    print(f"Q2 heights {keys[i]}: half IQR {h:.4f} (off {100*e:.2f}%)"); ok &= e < 0.01
    for j in range(i + 1, len(keys)):
        d = stats.ks_2samp(samples[keys[i]], samples[keys[j]]).statistic
        print(f"Q2   KS {keys[i]} vs {keys[j]}: {d:.4f}"); ok &= d < 0.008
for g, a in zip((1, 2, 3), incs):
    h = hiqr(a); e = abs(h / g - 1)
    print(f"Q2 kept write, round gamma {g}: half IQR {h:.4f} (off {100*e:.2f}%)"); ok &= e < 0.02
verdict['Q2'] = ok; print('Q2 ->', 'not killed' if ok else 'KILLED')

# ---------------- Q3 ----------------
mp.mp.dps = 40
g = lambda x: (2 * x + 1) / (x + 3)
ginv = lambda y: (3 * y - 1) / (2 - y)
fY = lambda y: C(mp.mpc(0, 1))(ginv(y)) * 5 / (2 - y) ** 2   # law of g(X1)
fI = C(mp.mpc(0, 1))
gi = (2 * mp.mpc(0, 1) + 1) / (mp.mpc(0, 1) + 3)
print("Q3 g(i) =", mp.nstr(gi, 10))
fP = C(gi + mp.mpc(0, 1))
worst = 0
for x in [-5, -1, 0, mp.mpf('0.7'), 3, 10]:
    a = mp.quad(lambda y: fY(y) * fI(x - y), [-mp.inf, 0.5, 2, x, mp.inf]); b = fP(x)
    e = abs(a - b) / b; worst = max(worst, e)
    print(f"Q3 x={mp.nstr(x,3):>5}  turned relay {mp.nstr(a,20)}  predicted {mp.nstr(b,20)}  rel diff {mp.nstr(e,3)}")
X1 = np.tan(np.pi * (rng.random(N) - 0.5)); X2 = np.tan(np.pi * (rng.random(N) - 0.5))
Y = (2 * X1 + 1) / (X1 + 3) + X2
q = np.quantile(Y, [0.25, 0.75])
print(f"Q3 seeded quartiles {q[0]:.4f} {q[1]:.4f} (predicted -1.0, 2.0)")
verdict['Q3'] = worst < mp.mpf('1e-20') and abs(q[0] + 1) < 0.02 and abs(q[1] - 2) < 0.02
print(f"Q3 worst {mp.nstr(worst,3)} ->", 'not killed' if verdict['Q3'] else 'KILLED')

# ---------------- Q4 ----------------
def voigt_cdf(x):
    v, _ = integrate.quad(lambda t: stats.norm.cdf(x - t) / (np.pi * (1 + t * t)), -np.inf, np.inf,
                          epsabs=1e-13, epsrel=1e-13, limit=400)
    return v
xs = np.linspace(-40, 40, 1601)
FV = np.array([voigt_cdf(x) for x in xs])
def gap(gm):
    return np.max(np.abs(FV - (0.5 + np.arctan(xs / gm) / np.pi)))
res = optimize.minimize_scalar(gap, bounds=(0.5, 4), method='bounded', options={'xatol': 1e-10})
# refine on a fine grid near the worst point
gm = res.x
print(f"Q4 best Cauchy scale {gm:.5f}, largest CDF gap {res.fun:.5f}")
verdict['Q4'] = 0.005 <= res.fun <= 0.05
print('Q4 ->', 'not killed' if verdict['Q4'] else 'KILLED')

# ---------------- Q5 ----------------
ok = True
for n in (1, 4, 16):
    land, _ = relay([1] * n)
    s = np.mean(np.abs(land) <= 1); ex = 2 / np.pi * np.arctan(1 / n)
    print(f"Q5 n={n:>2}: share within gamma1 {s:.4f}, exact {ex:.4f}"); ok &= abs(s - ex) < 0.005
ex2 = [(-1 / (-1 / s)) for s in (0.3, 2.0, -5.0)]
print("Q5 contrast: s -> -1/s twice:", ex2)
verdict['Q5'] = ok; print('Q5 ->', 'not killed' if ok else 'KILLED')

# ---------------- Q6 ----------------
ok = True
for k in (1, 1000):
    land, _ = relay([k * 1, k * 2, k * 3], [k * 0, k * 0.5, k * -1])
    s = np.mean(np.abs(land - k * (-0.5)) <= k * 6)
    print(f"Q6 k={k}: share within one composed half-width {s:.4f} (exact 0.5)"); ok &= abs(s - 0.5) < 0.005
verdict['Q6'] = ok; print('Q6 ->', 'not killed' if ok else 'KILLED')

verdict['Q7'] = verdict['Q1'] and verdict['Q2'] and verdict['Q3'] and verdict['Q5']
print("\nVERDICTS:", {k: ('not killed' if v else 'KILLED') for k, v in verdict.items()})
