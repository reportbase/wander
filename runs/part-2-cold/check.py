#!/usr/bin/env python3
"""Part II of Reads and Writes, read cold: the calculations behind the list in plans/part-2-cold.md.

27 December 2026 (Tom: "yes, read Part II cold"). Each part answers one or more points of the list, which
names it by its number in brackets. Nothing here is a test of the world: it asks whether sentences of sections 7 to 11
are true as they stand.

    python3 -I runs/part-2-cold/check.py > runs/part-2-cold/check.txt        (a few seconds; numpy, scipy)
"""
import math
from fractions import Fraction as F

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.spatial.transform import Rotation as Ro


def head(n, s):
    print(f"\n[{n}] {s}")


def relate(s, t):
    """s ⊕ t in fractions; None is the horizon."""
    if s is None:
        return None if t == 0 else F(-1) / t
    d = 1 - s * t
    return None if d == 0 else (s + t) / d


head(1, "a step taken again and again: does it land on the corner or the horizon?")
hit = {}
for q in range(1, 25):
    for p in range(1, 60):
        if math.gcd(p, q) == 1:
            t, s = F(p, q), F(p, q)
            for n in range(2, 13):
                s = relate(s, t)
                if s is None or s in (0, 1):
                    hit[str(t)] = ("the horizon" if s is None else "home" if s == 0 else "the corner", n)
                    break
print("  rational steps p/q, q up to 24, that land on home, the corner or the horizon within 12:", hit)
for name, t in (("√2 − 1", math.sqrt(2) - 1), ("1/√3", 1 / math.sqrt(3))):
    print(f"  the step {name} is not rational: twice {2*t/(1-t*t):.6f}, three times its turn is "
          f"{3*math.atan(t)/(math.pi/2):.6f} of a quarter turn")
print("  the direction of slope 1, taken eight times, (1 + i)^8 =", (1 + 1j) ** 8, "which is home again")

head(2, "Mercator's chart against a chart drawn at another scale north than east")
lat = math.radians(60)
print(f"  at 60° north Mercator draws east and north alike, {1/math.cos(lat):.3f} and {1/math.cos(lat):.3f} times, "
      "so a course keeps its bearing: c = 1")
print(f"  tan ψ′ = tan ψ/c at c = 2 and ψ = 45° draws a course at {math.degrees(math.atan(0.5)):.2f}°, not 45°")
for d in (70, 72, 75):
    print(f"  area drawn at {d}° north: {1/math.cos(math.radians(d))**2:.1f} times")
print(f"  Africa's 30.4 million km² over Greenland's 2.17: {30.4/2.17:.1f}")

head(3, "slots: what each way of laying them does (KAL's own output, in brief)")
K = 512
even, best = 0.00834, 0.00427
print(f"  at K = {K}: the even slots' error {even}, the least there is {best}, ratio {even/best:.2f}; "
      f"(ln K)/K is {math.log(K)/K:.4f}, 2.18/K is {2.18/K:.5f}")

head(4, "two density maps laid over each other: one peak or two?")
for sep in (1.0, 1.15, 1.16, 2.0):
    x = np.linspace(-4, 4, 400001)
    f = 1 / (1 + (x - sep / 2) ** 2) + 1 / (1 + (x + sep / 2) ** 2)
    print(f"  centres {sep} widths apart: {int(((f[1:-1] > f[:-2]) & (f[1:-1] >= f[2:])).sum())} peak(s)")
print(f"  the change comes at 2/√3 = {2/math.sqrt(3):.4f} widths")

head(5, "is it the value 1 at t = 0 that marks the Cauchy's transform?")
for name, p in (("Cauchy", lambda x: 1 / (math.pi * (1 + x * x))),
                ("Gaussian", lambda x: math.exp(-x * x / 2) / math.sqrt(2 * math.pi)),
                ("sech", lambda x: 1 / (math.pi * math.cosh(x)) if abs(x) < 700 else 0.0)):
    print(f"  {name}: the transform at t = 0 is {2*quad(p, 0, np.inf)[0]:.9f}")
print("  so every density has it; what the Cauchy alone has among these is one pure e^(izt) at every t > 0")

head(6, "the frame's two bounds")
for N in (4, 8, 16, 32):
    th = (2 * np.arange(N) + 1) * math.pi / N
    ph = np.linspace(-math.pi, math.pi, 4001)[:-1] + 1e-9
    k = np.array([np.sin(N * (ph - t) / 2) / (N * np.tan((ph - t) / 2)) for t in th])
    ev = np.linalg.eigvalsh(k @ k.T / len(ph) * N)
    print(f"  N = {N}: {ev.min():.6f} and {ev.max():.6f}")
print("  a frame is called tight when the two are equal")

head(7, "how far off: reads taken every way round, and reads ahead only")
rng = np.random.default_rng(1)
a, b = rng.standard_cauchy(4_000_000), rng.standard_cauchy(4_000_000)
d = 1 / (a + b)
print("  every way round: quartiles", np.round(np.quantile(d, [.25, .75]), 3), "; P(|d| > D)·D at D = 10, 100:",
      [round(float(np.mean(abs(d) > D) * D), 3) for D in (10, 100)], "(settles: a tail of 1/d², the Cauchy's)")
d = 1 / (abs(a) + abs(b))
print("  ahead only: P(d > D)·D² at D = 10, 50:", [round(float(np.mean(d > D) * D * D), 3) for D in (10, 50)],
      f"(settles at 2/π² = {2/math.pi**2:.3f}: a tail of 1/d³)")

head(8, "the least error along a link, both reads a step ε off in turn")


def err(h, x):
    p, q = math.atan2(h, x), math.atan2(h, 1 - x)
    return math.hypot(1 / math.sin(p) ** 2, 1 / math.sin(q) ** 2) / (1 / math.tan(p) + 1 / math.tan(q))


e0 = err(.5, .5)
print("  over the link's middle, k = distance in half-links:",
      [(k, round(err(k / 2, .5) / e0, 4), round((k + 1 / k) / 2, 4)) for k in (.25, .5, 1, 2, 4)])
print("  on the circle on the link, where s₁·s₂ = 1, away from the middle:",
      [(x, round(err(math.sqrt(x * (1 - x)), x) / e0, 3)) for x in (.5, .3, .1, .02)])

head(9, "numbers left free by two vantages in space")


def left(m, Q, seed=2):
    r = np.random.default_rng(seed)
    P, n = r.normal(size=(m, 3)) * 2 + 5, len(Q)

    def f(u):
        p, q, w = u[:3 * m].reshape(m, 3), u[3 * m:3 * m + 3 * n].reshape(n, 3), u[3 * m + 3 * n:].reshape(n, 3)
        out = []
        for i in range(n):
            v = (p - q[i]) @ Ro.from_rotvec(w[i]).as_matrix()
            out.append((v / np.linalg.norm(v, axis=1)[:, None]).ravel())
        return np.concatenate(out)
    u0 = np.concatenate([P.ravel(), np.array(Q, float).ravel(), r.normal(size=3 * n) * .5])
    J = [(f(u0 + h) - f(u0 - h)) / 2e-6 for h in np.eye(len(u0)) * 1e-6]
    sv = np.linalg.svd(np.array(J).T, compute_uv=False)
    return len(u0) - int((sv > 1e-6 * sv[0]).sum())


for m in (5, 8, 20):
    print(f"  {m} things: standing apart {left(m, [[0, 0, 0], [1, .3, .2]])}, at one place "
          f"{left(m, [[0, 0, 0], [0, 0, 0]])}")

head(10, "a Möbius map of the screen's law in two dimensions")
print("  the screen's law (1 + r²)^(−3/2)/2π under r ↦ 1/r becomes 1/(2π·r·(1 + r²)^(3/2)); near home:",
      [round(1 / (2 * math.pi * r * (1 + r * r) ** 1.5), 2) for r in (.1, .01, .001)], "against the screen's 0.16")

head(11, "every doubling given its share of the density")
tot = sum(1 / math.cosh(k * math.log(2)) for k in range(-60, 61))
print(f"  all of them, without end either way, come to {tot:.4f} times the middle one; π/ln 2 = {math.pi/math.log(2):.4f}")

head(12, "marks on a sphere, all alike under its turns")
for n in (7, 100):
    g = [Ro.from_rotvec([0, 0, 2 * math.pi * j / n]) for j in range(n)]
    g += [r * Ro.from_rotvec([math.pi, 0, 0]) for r in g]
    v = np.array([r.apply([.6, .3, math.sqrt(1 - .45)]) for r in g])
    print(f"  {n} turns about one axis and the half turns across it: {len(np.unique(v.round(9), axis=0))} marks in one orbit")

head(13, "the cube of dots, twelve a side, read from one near its middle (heat-cube.html)")
g = np.stack(np.meshgrid(*[np.arange(12)] * 3, indexing="ij"), -1).reshape(-1, 3) - 5
d = np.sort(np.linalg.norm(g, axis=1))[1:]
A = (d[435] + d[436]) / 2
w = 1 / np.cosh(np.log(d / A))
print(f"  thumb between {d[435]:.3f} and {d[436]:.3f} dots: {int((d < A).sum())} nearer, {int((d > A).sum())} farther; "
      f"the nearer hold {w[d < A].sum()/w.sum():.3f} of the dots' weight by distance, not half")
print("  along one direction without end each side of a thumb holds",
      round(quad(lambda u: 1 / math.cosh(u) / math.pi, -40, 0)[0], 6))

head(14, "a turn and an unequal stretch: where does the loop close?")
for al, c in ((.3, 2.), (1., 2.), (math.pi, 2.), (math.pi, 7.), (.3, 1.)):
    S = np.diag([1, c])
    R = np.array([[math.cos(al), -math.sin(al)], [math.sin(al), math.cos(al)]])
    M = np.linalg.inv(R) @ np.linalg.inv(S) @ R @ S
    print(f"  turn {al:.4f}, stretch {c}: off home by {abs(M - np.eye(2)).max():.1e}")

head(15, "things that pull on each other: is a pace that slows told from a whole that shrinks?")


def carried(p, c=.3, T=2.):
    m = np.array([1., 1.3, .7])
    x0 = np.array([[0, 0, 0], [2, .3, .1], [.4, 2.2, -.5]])
    v0 = np.array([[0, .1, 0], [-.1, .3, .1], [.2, -.1, .05]])

    def f(_, y):
        x, acc = y[:9].reshape(3, 3), np.zeros((3, 3))
        for i in range(3):
            for j in range(3):
                if i != j:
                    r = x[j] - x[i]
                    acc[i] += m[j] * r / np.linalg.norm(r) ** (p + 1)
        return np.concatenate([y[9:], acc.ravel()])
    kw = dict(rtol=1e-11, atol=1e-12, dense_output=True)
    one = solve_ivp(f, (0, T), np.concatenate([x0.ravel(), v0.ravel()]), **kw).sol
    two = solve_ivp(f, (0, T / (1 + c * T)), np.concatenate([x0.ravel(), (v0 - c * x0).ravel()]), **kw).sol
    return max(abs(two(t / (1 + c * t))[:9] - one(t)[:9] / (1 + c * t)).max() for t in np.linspace(.2, T, 6))


for p in (2, 3):
    print(f"  a pull falling as the distance to the power {p}: t to t/(1 + ct), all distances over 1 + ct, "
          f"misses the law's own motion by {carried(p):.1e}")
