# RLY run 1, post hoc (not predictions): were Q1-Q3's kills the relay's or my set-up's?
import numpy as np, mpmath as mp, time
# Q1: the same nested quadrature at x = 0 with more quadrature degree. If the error falls, it was the quadrature.
mp.mp.dps = 40
C = lambda m, g: (lambda x: g / (mp.pi * ((x - m) ** 2 + g ** 2)))
f1, f2, f3 = C(0, 1), C(mp.mpf('0.5'), 2), C(-1, 3)
exact = C(mp.mpf('-0.5'), 6)(0)
for deg in (6, 8):
    t0 = time.time()
    f12 = lambda y: mp.quad(lambda t: f1(t) * f2(y - t), [-mp.inf, -20, 0, y - 0.5, 20, mp.inf], maxdegree=deg)
    a = mp.quad(lambda y: f12(y) * f3(0 - y), [-mp.inf, -20, 0.5, 1, 20, mp.inf], maxdegree=deg)
    print(f"Q1 post hoc maxdegree {deg}: rel diff {mp.nstr(abs(a-exact)/exact,3)} ({time.time()-t0:.0f} s)")
# Q3 seeded: the quartiles' spread over 20 seeds of 1e5.
qs = []
for s in range(20):
    r = np.random.default_rng(1000 + s)
    X1 = np.tan(np.pi * (r.random(100_000) - 0.5)); X2 = np.tan(np.pi * (r.random(100_000) - 0.5))
    qs.append(np.quantile((2 * X1 + 1) / (X1 + 3) + X2, [0.25, 0.75]))
qs = np.array(qs)
print("Q3 post hoc quartiles over 20 seeds: mean", qs.mean(0).round(4), "sd", qs.std(0).round(4), "worst off", np.abs(qs - [-1, 2]).max(0).round(4))
# Q2: the single round's half IQR over 20 seeds.
h = []
for s in range(20):
    r = np.random.default_rng(2000 + s)
    a = 6 * np.tan(np.pi * (r.random(100_000) - 0.5)); q1, q3 = np.quantile(a, [0.25, 0.75]); h.append((q3 - q1) / 2 / 6 - 1)
h = np.array(h); print(f"Q2 post hoc single-round half IQR off: sd {100*h.std():.2f}%, worst {100*np.abs(h).max():.2f}% over 20 seeds")
