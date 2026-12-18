# HTS run 2 (plans/hts-plan.md, "Run 2, planned"): the product height at N = 3e7 and 1e8, never counted before.
# Every pair a, b >= 1 with ab <= N, coprime and all; x = ln(b/a)/ln N counted in M = 2^20 bins on (-1, 1);
# rows longer than 1e7 split into blocks. Quartiles and deciles from the counts.
import math, sys, time
import numpy as np
M = 1 << 20; BLK = 10_000_000
g = 0.5772156649015329; zr = -0.5699609930945   # zeta'(2)/zeta(2)
c1 = g - 0.5 - zr; z2 = math.pi**2 / 6
out = []
def say(x=""):
    print(x); out.append(x); sys.stdout.flush()
def run(N):
    L = math.log(N); r = math.isqrt(N)
    h = {"cop": np.zeros(M, np.int64), "all": np.zeros(M, np.int64)}
    less = {"cop": 0, "all": 0}; more = dict(less); one = dict(less)
    def add(a, b):
        cop = np.gcd(a, b) == 1
        x = np.log(b / a) / L
        idx = np.clip(((x + 1) / 2 * M).astype(np.int64), 0, M - 1)
        for key, m in (("all", None), ("cop", cop)):
            aa, bb, ii = (a, b, idx) if m is None else (a[m], b[m], idx[m])
            less[key] += int((bb < aa).sum()); more[key] += int((bb > aa).sum()); one[key] += int((bb == aa).sum())
            h[key] += np.bincount(ii, minlength=M)
    for k in range(1, r + 1):
        hi = N // k
        for lo in range(1, hi + 1, BLK):                      # a = k, b in [1, N//k]
            b = np.arange(lo, min(hi, lo + BLK - 1) + 1, dtype=np.int64)
            add(np.full(len(b), k, np.int64), b)
        for lo in range(r + 1, hi + 1, BLK):                  # b = k, a in (r, N//k]
            a = np.arange(lo, min(hi, lo + BLK - 1) + 1, dtype=np.int64)
            add(a, np.full(len(a), k, np.int64))
    return h, less, more, one, L
def q(hh, p):
    c = np.cumsum(hh) / hh.sum(); j = np.searchsorted(c, p)
    return (j + 0.5) / M * 2 - 1
t0 = time.time()
say("HTS run 2, " + time.strftime("%d %b %Y"))
say(f"c1 = {c1:.6f}")
for N in (30_000_000, 100_000_000):
    h, less, more, one, L = run(N)
    for key in ("cop", "all"):
        n = int(h[key].sum())
        pred_n = (N / z2) * (L + 2 * c1) if key == "cop" else N * (L + 2 * g - 1)
        cq = c1 if key == "cop" else g - 0.5
        q1, q3 = q(h[key], .25), q(h[key], .75)
        pq = 0.5 + cq / L
        say(f"N={N:11d} {key}: n={n:12d} count/pred={n/pred_n:.7f}  below/above/at 1 = {less[key]}/{more[key]}/{one[key]}")
        say(f"    quartiles {q1:+.5f} {q3:+.5f}  predicted ±{pq:.5f}  off {abs(-q1-pq):.2e} {abs(q3-pq):.2e}")
        dec = []
        for p in (0.1, 0.9):
            up = 1 - p if p > 0.5 else p
            pr = ((1 - 2 * up) * L + (2 - 4 * up) * cq) / L
            pr = pr if p > 0.5 else -pr
            dec.append(f"p={p}: {q(h[key], p):+.5f} (formula {pr:+.5f})")
        say("    deciles " + "; ".join(dec))
    say(f"  ({time.time()-t0:.0f} s)")
open("run2.txt", "w").write("\n".join(out) + "\n")
