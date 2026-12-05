"""TCK run 2: C(e) = (pi/8)(1/G^4 - 5/G^6), G^2 = 1 - e^2, against the leapfrog (KDK, and DKD)."""
import math, sys, numpy as np
sys.path.insert(0, 'runs/tck')
from tck1 import precession

def formula(e):
    G2 = 1 - e * e
    return math.pi / 8 * (1 / G2 ** 2 - 5 / G2 ** 3)

def precession_dkd(e, n, orbits):
    P = 2 * np.pi; h = P / n
    x = np.array([1 - e, 0.0]); v = np.array([0.0, np.sqrt((1 + e) / (1 - e))])
    acc = lambda x: -x / np.linalg.norm(x) ** 3
    stride = max(1, n // 64); ts, ang = [], []
    for i in range(n * orbits):
        x = x + 0.5 * h * v
        v = v + h * acc(x)
        x = x + 0.5 * h * v
        if i % stride == 0:
            r = np.linalg.norm(x); Lz = x[0] * v[1] - x[1] * v[0]
            A = np.array([v[1] * Lz, -v[0] * Lz]) - x / r
            ts.append((i + 1) * h); ang.append(np.arctan2(A[1], A[0]))
    return np.polyfit(np.array(ts), np.unwrap(ang), 1)[0] * P

run1 = {0.05: -1.58340, 0.088: -1.61078, 0.1: -1.62274, 0.2056: -1.80678, 0.3: -2.13105,
        0.5: -3.95446, 0.617: -7.23447, 0.7: -13.25526}
print("D1 (run 1 at P/800, seen):")
worst = 0
for e, c in run1.items():
    f = formula(e); d = c / f - 1; worst = max(worst, abs(d))
    print(f"  e {e:<6} run1 {c:+.5f}  formula {f:+.5f}  {100*d:+.3f}%")
print(f"D1: worst {100*worst:.3f}% (need <= 0.5%) -> {'not killed' if worst <= 0.005 else 'KILLED'}")

print("\nD2 (e = 0.9, unseen):")
f9 = formula(0.9); gaps = {}
for n, orb in ((3200, 30), (6400, 20), (12800, 12)):
    c = precession(0.9, n, orb) / (2 * math.pi / n) ** 2
    gaps[n] = c - f9
    print(f"  P/{n}: C {c:+.3f}  formula {f9:+.3f}  {100*(c/f9-1):+.3f}%")
r = gaps[6400] / gaps[12800]
ok = abs(gaps[12800] / f9) <= 0.01 and 3 <= r <= 5
print(f"D2: at P/12800 {100*abs(gaps[12800]/f9):.3f}% (<= 1%), gap ratio P/6400 -> P/12800 {r:.2f} (3-5) -> {'not killed' if ok else 'KILLED'}")

print("\nD3 (drift-kick-drift, unseen, P/800):")
w3 = 0
for e in (0.2056, 0.5, 0.7):
    c = precession_dkd(e, 800, 300) / (2 * math.pi / 800) ** 2
    d = c / formula(e) - 1; w3 = max(w3, abs(d))
    print(f"  e {e}: DKD {c:+.5f}  formula {formula(e):+.5f}  {100*d:+.3f}%")
print(f"D3: worst {100*w3:.3f}% (need <= 0.5%) -> {'not killed' if w3 <= 0.005 else 'KILLED'}")

print("\nD4 (bounds with the formula):")
MAS = math.pi / (180 * 3600 * 1000)
for nm, P, e, sig in (("Mercury", 87.9691, 0.205630, 0.6 * MAS / 36525), ("double pulsar", 0.10225156248, 0.0877775, 2.6e-5 * 16.899323 * math.pi / 180 / 365.25)):
    hP = math.sqrt(sig * P / abs(formula(e))) / (2 * math.pi)
    print(f"  {nm}: C {formula(e):+.4f}, h/P <= {hP:.2e}, h <= {hP*P*86400:.3g} s")
