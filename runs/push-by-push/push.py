"""Push after push: a round table given n pushes, all of one crooked kind and none told by the ones before.  Where its mark points goes even, whatever the kind,
and the same places as ratios s = tan(half the turn), the side of home counted, go to the Cauchy.  Classical (Levy 1939; Kawada and Ito 1940).
Exact on 240 places to a round.  "Off even" is the share of tables that would have to be moved for all 24 slots to hold alike.
For the page push-by-push.html, section 5's "The cycle as a system" (C5.81).   Run: python3 -I runs/push-by-push/push.py
"""
import numpy as np
from math import erf, sqrt, pi
M, B, N = 240, 24, 64; Q = M // B; AT = [1, 2, 4, 8, 16, 32, 64]
KINDS = {'one way': {i: 9 - i for i in range(1, 9)}, 'short or long': {1: 8, 2: 8, 10: 4.8, 11: 4.8}, 'both ways': {-6: 1, -5: 2, -4: 1, 1: 3, 2: 4, 3: 3}}
def law(k):
    p = np.zeros(M)
    for i, h in k.items(): p[np.arange(i * Q, i * Q + Q) % M] += h
    return p / p.sum()
def catches(p):
    c = np.zeros(M); at = (np.floor((np.arange(M) + .5) / 60 + .5).astype(int) * 60) % M; np.add.at(c, at, p); return c
off = lambda p: .5 * np.abs(np.roll(p, Q // 2).reshape(B, Q).sum(1) - 1 / B).sum()                 # home in the middle of a slot
def after(p, n): return np.maximum(np.fft.ifft(np.fft.fft(p) ** n).real, 0)
print("off even after", *[f"{n:>7d}" for n in AT], "   pushes    the largest |c_k|, its k")
for name, k in KINDS.items():
    p = law(k); c = np.abs(np.fft.fft(p))[1:M // 2]; print(f"{name:14s}", *[f"{off(after(p, n)):7.4f}" for n in AT], f"             {c.max():.4f}, {c.argmax() + 1}")
    n = 40; print(f"{'':14s} by |c|^n: the last forty pushes' fall a push {(off(after(p, 60)) / off(after(p, 20))) ** (1 / 40):.4f}")
for name, k in KINDS.items(): p = catches(law(k)); print(f"{name:14s} four catches:", *[f"{off(after(p, n)):.4f}" for n in AT], " in how many places:", int((after(p, 64) > 1e-9).sum()))
R = np.random.default_rng(7); worst = 0
for _ in range(2000):
    h = R.random(B) ** R.uniform(.3, 8); p = np.repeat(h, Q) / h.sum() / Q; worst = max(worst, off(after(p, N)))
print(f"2,000 kinds drawn at random, after {N} pushes: the farthest off even {worst:.5f}")
p = law({3: 1}); print("the slowest that can be drawn, one bar of the 24: off even after 64", f"{off(after(p, 64)):.3f}, after 1,000 {off(after(p, 1000)):.4f}, after 5,000 {off(after(p, 5000)):.6f}")
# the same pushes along a straight track: no even to go to; the middle goes on, the spread grows, the shape goes to a bell
print("on a straight track, in rounds of the table: how far on, how spread, and the share off a bell of that place and spread")
for name, k in KINDS.items():
    lo = min(k); p = np.zeros((max(k) - lo + 1) * Q)
    for i, h in k.items(): p[(i - lo) * Q:(i - lo + 1) * Q] = h
    p /= p.sum(); x = (np.arange(p.size) + .5) / M + lo / B; m = (p * x).sum(); v = (p * (x - m) ** 2).sum() + 1 / 12 / M ** 2; q = p.copy(); row = []
    for n in range(1, N + 1):
        if n > 1: q = np.convolve(q, p)
        if n in AT:
            e = (np.arange(q.size + 1) + (n - 1) / 2) / M + n * lo / B; F = np.array([.5 * (1 + erf((t - n * m) / sqrt(2 * n * v))) for t in e]); row.append(f"{n * m:.2f} {sqrt(n * v):.2f} {.5 * np.abs(q - np.diff(F)).sum() + .5 * (F[0] + 1 - F[-1]):.3f}")
    print(f"{name:14s}", " | ".join(row))
# as ratios: 24 even slots of the round against the Cauchy's own shares, both sides of home
s = np.tan(np.linspace(-pi / 2, pi / 2, B + 1)[1:-1]); F = np.r_[0, .5 + np.arctan(s) / pi, 1]; print("the Cauchy gives each of the 24 slots, as ratios, 1/24:", bool(np.allclose(np.diff(F), 1 / B)))
a, b = .7, 2.1; print("relating two ratios is adding their turns: (s + t)/(1 - st) =", f"{(np.tan(a / 2) + np.tan(b / 2)) / (1 - np.tan(a / 2) * np.tan(b / 2)):.6f}, tan of half the sum {np.tan((a + b) / 2):.6f}")
