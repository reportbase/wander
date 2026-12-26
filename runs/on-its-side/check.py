"""Turned on its side (on-its-side.html): what a preferred name does to the K places.  25 Dec 2026.

A shape is s = b/a, how high against how wide.  Turned on its side it is 1/s.  With one a counted as t of b, a thumb
of t, the inner cuts of a read of K are s = t tan(j pi/2K), j = 1 .. K - 1.  A shape is told alike when the place it is
in, counted from all a, is the place of 1/s counted from all b.

1. All shapes are told alike only if the cuts turned over are the cuts.  The K - 1 cuts multiply to t^(K - 1), and
   turned over to 1/t^(K - 1), so t = 1; and at t = 1 they are, tan x tan(pi/2 - x) being 1.  Checked to 60 places.
2. The K places of a thumb t are alike under a step of their own, s -> (s + t e)/(1 - s e/t), e = tan(pi/2K), which has K
   steps from all a to all b.  So a preferred name leaves K places alike, and takes away the turning over alone.
3. The share of shapes, even round the turn, told alike, for the page's 17 thumbs and 10 Ks, from the overlap of
   places and not from the page's way.  Written for the page to be held against (share.json).
Run: python3 -I check.py > check.txt
"""
import json, os
from mpmath import mp, mpf, tan, atan, pi, almosteq
mp.dps = 60
KS = [2, 3, 4, 5, 6, 7, 8, 10, 12, 16]
TS = [mpf(2) ** (mpf(i) / 4) for i in range(-8, 9)]
cuts = lambda K, t: [t * tan(j * pi / (2 * K)) for j in range(1, K)]
eps = mpf(10) ** -50

worst, same = mpf(0), []
for K in KS:
    for t in TS:
        c = cuts(K, t); p = mpf(1)
        for x in c: p *= x
        worst = max(worst, abs(p / t ** (K - 1) - 1))
        if all(abs(x * y - 1) < eps for x, y in zip(c, reversed(c))): same.append((K, t == 1))
print("1. the cuts multiply to t^(K-1): worst", mp.nstr(worst, 2), "; turned over they are themselves in", len(same), "of", len(KS) * len(TS), "cases, thumb 1 in", sum(b for _, b in same))

worst = mpf(0)
for K in KS:
    e = tan(pi / (2 * K))
    for t in TS:
        s, c = mpf(0), cuts(K, t)
        for x in c:
            s = (s + t * e) / (1 - s * e / t); worst = max(worst, abs(s / x - 1))
        worst = max(worst, abs(1 - s * e / t))            # the last step goes to all b: 1/s = 0
print("2. a step of its own takes each cut to the next and the last to all b: worst", mp.nstr(worst, 2))

out, full = {}, 0
for K in KS:
    for i, t in enumerate(TS):
        u = [mpf(0)] + [atan(x) * 2 / pi for x in cuts(K, t)] + [mpf(1)]        # place k is u[k] to u[k + 1]
        d = [1 - x for x in u]                                                  # turned over, place k is d[k + 1] to d[k]
        v = sum(max(mpf(0), min(u[k + 1], d[K - 1 - k]) - max(u[k], d[K - k])) for k in range(K))   # place k and place K - 1 - k of the turned
        out[f"{K},{i}"] = float(v); full += abs(v - 1) < eps
print("3. all shapes told alike in", full, "of", len(out), "cases, one for each K, at thumb 1")
for t, n in ((12, "one a as two b"), (16, "one a as four b"), (9, "one a as 1.19 b")):
    print("   ", n, ": share told alike", ", ".join(f"K={K} {out[f'{K},{t}']:.3f}" for K in KS))
print("    thumb t and 1/t alike:", all(abs(out[f"{K},{i}"] - out[f"{K},{16 - i}"]) < 1e-12 for K in KS for i in range(17)))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "share.json"), "w"))
