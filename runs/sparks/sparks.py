"""Sparks thrown alike every way from one height above a floor: how far out half of them land, and how far along a line, the rest left free.
Beside runs/space-read/check.py, whose laws these are.  For the page sparks.html, section 10's "How this stands to section 2" (C10.4, R1772).
Alike every way: out, the share within r is 1 - 1/sqrt(1 + r^2); along any line, the share within x is (2/pi) arctan x.
Averaged instead: which way round and how far tipped each even, so out it is (2/pi) arctan r, and along a line r |cos| of an even angle.
Run: python3 -I runs/sparks/sparks.py   (about 2 seconds; seed 10)
"""
import math
import numpy as np
def root(f, lo, hi):
    for _ in range(200):
        m = (lo + hi) / 2; lo, hi = (m, hi) if f(m) < .5 else (lo, m)
    return lo
n = 4000; ph = (np.arange(n) + .5) * math.pi / 2 / n
along_avg = lambda x: float(np.mean(np.arctan(x / np.cos(ph)))) * 2 / math.pi
print(f"alike every way: half within {root(lambda r: 1 - 1 / math.sqrt(1 + r * r), 0, 9):.6f} out (sqrt 3 = {math.sqrt(3):.6f}), {root(lambda x: 2 / math.pi * math.atan(x), 0, 9):.6f} along any line")
print(f"   within 1 height out {1 - 1 / math.sqrt(2):.4f} of them, along a line 0.5; within sqrt 3 along a line {2 / math.pi * math.atan(math.sqrt(3)):.4f}")
print(f"averaged round: half within {root(lambda r: 2 / math.pi * math.atan(r), 0, 9):.6f} out, {root(along_avg, 0, 9):.6f} along any line")
rng = np.random.default_rng(10); N = 1_000_000
for name, z in (("alike every way", 1 - rng.random(N)), ("averaged round", np.cos(rng.random(N) * math.pi / 2))):
    r = np.sqrt(1 - z * z) / z; f = rng.random(N) * 2 * math.pi
    m = [np.median(np.abs(r * np.cos(f - math.radians(d)))) for d in range(0, 180, 15)]
    print(f"a million drawn, {name}: out {np.median(r):.4f}; along 12 lines {min(m):.4f} to {max(m):.4f}")
for N in (50, 500, 5000):
    w = []; u = []
    for _ in range(400):
        z = 1 - rng.random(N); r = np.sqrt(1 - z * z) / z; f = rng.random(N) * 2 * math.pi; w.append(np.median(r)); u.append(np.median(np.abs(r * np.cos(f))))
    print(f"   of {N:4d} sparks the middle spreads by {np.std(w):.3f} out and {np.std(u):.3f} along; out is the farther in {np.mean(np.array(w) > np.array(u)):.3f} of 400 throws")
