"""How the two ways to K stand (plans/k-two-ways.md): the first count at which the fisheye next to home is too small to matter
(R1870), and places no wider than home's last step (R1862). Slopes are from home, in thumbs; for the streams once round the ring
is 2 pi, so a place is pi/K and its slope tan(pi/2K). Streams made for it: no evidence about the world."""
import math, random
from fractions import Fraction as F
import numpy as np
random.seed(26)
W = lambda x: (x + math.pi) % (2 * math.pi) - math.pi
slope = lambda K: math.tan(math.pi / (2 * K))
add = lambda s, t: (s + t) / (1 - s * t)
halves = lambda t: math.hypot(1, t) - 1                                        # the outer half over the inner, less 1
def over(t): return add(t, t) / t - 2 if t < 1 else math.inf                   # the next place over the one next to home, less 1
amount = lambda t: t - 2 * t / (1 + math.hypot(1, t))                          # the outer half less the inner, in thumbs
def first(ok, K=2):
    while not ok(K): K += 1
    return K

print("T1, T2. The least K by the clause, and the first at which the fisheye next to home is no more than the last step's own")
off = {"halves": 0, "next over": 0, "amount": 0}; n = 4000
for _ in range(n):
    d = 10 ** random.uniform(-2.7, 0.5); K = first(lambda k: slope(k) <= d)
    for name, f in (("halves", halves), ("next over", over), ("amount", amount)):
        off[name] += first(lambda k: f(slope(k)) <= f(d)) != K if (name != "next over" or d < 1) else 0
print(f"   {n} steps from 0.002 to 3 thumbs: cases where they differ, by each measure of the fisheye:", off)
print("   step   K by the clause   fisheye there   the last step's own   K if a hundredth is too small to matter")
for d in (.5, .1, .01, .001):
    K = first(lambda k: slope(k) <= d); print(f"   {d:<6g} {K:6d} {halves(slope(K)):18.2g} {halves(d):18.2g} {first(lambda k: halves(slope(k)) <= .01):18d}")

def least(name, c, d):
    "the least K a rule allows after a step of d (a turn, d an array); the widest place it allows is found and K made whole upward"
    s = np.tan(d / 2)
    if name == "step": w = c * d                                               # places no wider than c steps
    elif name == "fixed": w = np.full_like(d, 2 * math.atan(math.sqrt((1 + c) ** 2 - 1)))
    elif name == "share": w = 2 * np.arctan(np.sqrt((1 + c * d) ** 2 - 1))     # the fisheye no more than c times the step
    elif name == "square": w = 2 * np.arctan(np.sqrt((1 + c * d * d) ** 2 - 1))# ... than c times its square
    elif name == "length":                                                     # the fisheye as an amount no more than c times the step's length
        lo, hi = np.zeros_like(d), np.full_like(d, 1e9)
        for _ in range(200):
            m = np.sqrt(np.maximum(lo, 1e-300) * hi); g = m - 2 * m / (1 + np.hypot(1, m)) <= c * s; lo, hi = np.where(g, m, lo), np.where(g, hi, m)
        w = 2 * np.arctan(lo)
    return np.maximum(2, np.ceil(np.pi / w - 1e-9))
def run(name, c, move, T, N=3000, law="bell"):
    rng = np.random.default_rng(5); x = rng.uniform(-math.pi, math.pi, N); K = np.full(N, 2.); rows = []
    for _ in range(T):
        w = math.pi / K; j = np.floor(x / w); st = (j + .5) * w; x = W(x - st)
        rows.append((np.median(K), np.mean(1 / np.cos(w / 2) - 1) if K.min() > 1 else 0, np.mean(1 - np.sinc(1 / (2 * K)) ** 2), np.mean(1 - np.cos(x)) * 2, np.mean(st ** 2)))
        K = np.minimum(least(name, c, np.abs(st)), 1e12)
        if move: x = W(x + move * (rng.standard_normal(N) if law == "bell" else rng.choice([-1., 1.], N) if law == "one size" else (rng.random(N) < .1) * 10 ** .5 * rng.standard_normal(N)))
    return np.array(rows)

print("\nT3, T4. A thing that holds still: K read by read, and where it stops")
for name, c, says in (("step", 1, "places no wider than the step"), ("step", .5, "than half of it"), ("fixed", .1, "a fixed share, a tenth"), ("fixed", .01, "a hundredth"),
                      ("share", 1, "the share no more than the step"), ("share", .05, "than a twentieth of it"), ("length", 1, "the amount no more than the step's length"), ("length", .01, "than a hundredth of it"),
                      ("square", .49, "the share no more than 0.49 of the step's square"), ("square", .125, "than an eighth of it"), ("square", .51, "than 0.51 of it")):
    r = run(name, c, 0, 60); stop = {"share": f"4c = {4 * c:g}", "length": f"root 8c = {math.sqrt(8 * c):.3g}"}.get(name, "")
    print(f"   {says:50s} K {[int(k) for k in r[:7, 0]]} at read 60: {r[59, 0]:.4g}, a place {math.pi / r[59, 0]:.3g} {stop and '(' + stop + ')'}  loss {r[59, 2]:.3g}" + (f", over the share {r[59, 2] / c:.2f}, over the fisheye at that K {r[59, 2] / r[59, 1]:.3f}" if name == "fixed" else ""))

print("\nT5. A thing that moves by 0.02, no move told by the ones before: the fisheye next to home over the move's mean square M")
for f, lo, hi in ((.5, .032, .035), (1, .13, .18)):
    for law in ("bell", "one size", "rests 9 in 10"):
        h = run("step", f, .02, 700, law=law)[350:]; M = .02 ** 2; e = h[:, 1].mean() / M
        print(f"   places no wider than {f:g} of the step, {law:14s} fisheye / M {e:.4f} (said {lo} to {hi})   loss / M {h[:, 2].mean() / M:.4f}   the two {h[:, 1].mean() / h[:, 2].mean():.3f}   fisheye over the step's square {h[:, 1].mean() / h[:, 4].mean():.4f}")

print("\nT6. Home goes j places and a half: can the clause be kept with K as it is?")
bad = sum((F(1) <= j + F(1, 2)) != (j >= 1) for j in range(0, 2000)); print(f"   j = 0 no, every other yes; cases off in 2000: {bad}.   The least K after K = 60 and j = 0 to 5:", [math.ceil(F(60) / (j + F(1, 2))) for j in range(6)])

print("\nT7. A kept place, its two halves, from the old home and from the new, in fractions")
bad = same = m = 0
while m < 3000:
    s, u = F(random.randint(-60, 60), random.randint(1, 30)), F(random.randint(1, 99), random.randint(100, 3000))
    if s * u in (1,) or 1 - s * add(u, u) == 0: continue
    mid, far = add(s, u), add(s, add(u, u)); m += 1
    bad += (add(s, -mid), add(far, -mid)) != (-u, u); same += s == 0 and (far - mid) ** 2 != (1 + far * far) * (mid - s) ** 2
print(f"   {m} places by chance: from the new home the edges are at -u and u in all but {bad}; next to the old home the outer is wider by the fisheye in all but {same}.")
