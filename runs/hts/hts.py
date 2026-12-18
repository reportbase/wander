# HTS run 1: the height sets the law on slopes (plans/hts-plan.md).
# Every pair a, b >= 1 under each height, kept or not by gcd = 1. Each slope s = b/a is mapped to
# u = F(s), the predicted law's CDF (the exchange: the area law at that N), and counted in M = 2^20
# fine bins. The chord's and the square's bins are found in integers (u rational); the arc's in
# float64 with every value within 1e-9 of a K-slot edge placed again at 50 digits; the corner
# s = 1 placed exactly. K-slot edges (K <= 1024) are fine-bin edges, so slot counts are exact sums.
import sys, time, math
import numpy as np
import mpmath as mp
mp.mp.dps = 50
M = 1 << 20
KS_ = (16, 64, 256, 1024)
out = []
def say(x=""):
    print(x); out.append(x); sys.stdout.flush()

def idx_chord(a, b):   # u = b/(a+b)
    return (M * b) // (a + b)
def idx_square(a, b):  # u = b/(2a) for b <= a, 1 - a/(2b) beyond
    lo = (M * b) // (2 * a)
    hi = M - (-(-(M * a) // (2 * b)))
    return np.where(b <= a, lo, hi)
rechecked = [0]
def idx_arc(a, b):     # u = (2/pi) arctan(b/a)
    u = (2 / np.pi) * np.arctan2(b.astype(float), a.astype(float))
    idx = np.floor(u * M).astype(np.int64)
    x = u * 1024
    near = np.abs(x - np.round(x)) < 1e-9
    near &= (a != b)
    for k in np.nonzero(near)[0]:
        ue = 2 * mp.atan(mp.mpf(int(b[k])) / int(a[k])) / mp.pi
        idx[k] = int(mp.floor(ue * M)); rechecked[0] += 1
    idx[a == b] = M // 2
    return np.minimum(idx, M - 1)

def area(t, N):
    a0 = 1.0 / t; a1 = np.sqrt(N / t)
    lo = np.maximum(a0, 1.0)
    p1 = np.where(a1 > lo, t * (a1**2 - lo**2) / 2 - (a1 - lo), 0.0)
    s_ = np.maximum(a1, 1.0)
    p2 = np.where(N > s_, N * np.log(N / s_) - (N - s_), 0.0)
    return p1 + p2
def idx_exch(a, b, N):
    tot = N * np.log(N) - N + 1
    u = area(b / a, N) / tot
    return np.minimum(np.floor(u * M).astype(np.int64), M - 1)

class Acc:
    def __init__(s):
        s.h = {k: np.zeros(M, np.int64) for k in ("cop", "all")}
        s.less = {"cop": 0, "all": 0}; s.more = {"cop": 0, "all": 0}; s.one = {"cop": 0, "all": 0}
        s.buf = {"cop": [], "all": []}; s.n = 0
    def add(s, a, b, idx, cop):
        for key, m in (("all", np.ones(len(a), bool)), ("cop", cop)):
            aa, bb = a[m], b[m]
            s.less[key] += int((bb < aa).sum()); s.more[key] += int((bb > aa).sum()); s.one[key] += int((bb == aa).sum())
            s.buf[key].append(idx[m])
        s.n += len(a)
        if s.n > 4_000_000: s.flush()
    def flush(s):
        for key in s.buf:
            if s.buf[key]:
                s.h[key] += np.bincount(np.concatenate(s.buf[key]), minlength=M)
            s.buf[key] = []
        s.n = 0

def norms(N):
    acc = {k: Acc() for k in ("chord", "arc", "square")}
    b0 = np.arange(1, N + 1, dtype=np.int64)
    for a_ in range(1, N + 1):
        a = np.full(N, a_, np.int64); cop = np.gcd(a, b0) == 1
        m = a + b0 <= N
        if m.any(): acc["chord"].add(a[m], b0[m], idx_chord(a[m], b0[m]), cop[m])
        m = a * a + b0 * b0 <= N * N
        if m.any(): acc["arc"].add(a[m], b0[m], idx_arc(a[m], b0[m]), cop[m])
        acc["square"].add(a, b0, idx_square(a, b0), cop)
    for v in acc.values(): v.flush()
    return acc

def exchange(N):
    acc = Acc(); r = math.isqrt(N)
    for k in range(1, r + 1):
        # pairs with a = k (b up to N//k), and pairs with b = k and a > r (a up to N//k)
        b = np.arange(1, N // k + 1, dtype=np.int64); a = np.full(len(b), k, np.int64)
        acc.add(a, b, idx_exch(a, b, N), np.gcd(a, b) == 1)
        a2 = np.arange(r + 1, N // k + 1, dtype=np.int64)
        if len(a2):
            b2 = np.full(len(a2), k, np.int64)
            acc.add(a2, b2, idx_exch(a2, b2, N), np.gcd(a2, b2) == 1)
    acc.flush()
    return acc

def cdf(h):
    c = np.concatenate([[0], np.cumsum(h)]); return c / c[-1]
def ks_law(h):
    return float(np.max(np.abs(cdf(h) - np.arange(M + 1) / M)))
def ks_two(h1, h2):
    return float(np.max(np.abs(cdf(h1) - cdf(h2))))
def uq(h, p):   # u at which the count passes p (to 1/M)
    c = cdf(h); return (np.searchsorted(c, p) - 0.5) / M
def var_mean(h, K):
    c = h.reshape(K, M // K).sum(1); return float(c.var(ddof=1) / c.mean())
Finv = {
    "chord": lambda u: u / (1 - u),
    "arc": lambda u: np.tan(np.pi * u / 2),
    "square": lambda u: 2 * u if u <= 0.5 else 1 / (2 * (1 - u)),
}
LAWQ = {"chord": (1/3, 3.0), "arc": (np.tan(np.pi/8), np.tan(3*np.pi/8)), "square": (0.5, 2.0)}
def exch_s(u, N):
    tot = N * np.log(N) - N + 1; lo, hi = -np.log(N), np.log(N)
    for _ in range(200):
        m = (lo + hi) / 2
        if area(np.exp(m), N) / tot < u: lo = m
        else: hi = m
    return lo / np.log(N)

t0 = time.time()
say("HTS run 1, " + time.strftime("%d %b %Y"))
say()
say("== The three norms")
prevks = {}; prevks2 = {}
for N in (10**2, 10**3, 10**4):
    acc = norms(N)
    for name in ("chord", "arc", "square"):
        A = acc[name]
        for key in ("cop", "all"):
            h = A.h[key]; n = int(h.sum())
            q1 = Finv[name](uq(h, .25)); q3 = Finv[name](uq(h, .75))
            ks = ks_law(h)
            line = (f"N={N:6d} {name:6s} {key}: n={n:10d}  below/above/at 1 = {A.less[key]}/{A.more[key]}/{A.one[key]}"
                    f"  q1={q1:.6f} q3={q3:.6f}  rel {abs(q1/LAWQ[name][0]-1):.2e} {abs(q3/LAWQ[name][1]-1):.2e}"
                    f"  KS={ks:.3e} KS*N={ks*N:.3f}")
            if key == "cop":
                line += "  Var/mean " + " ".join(f"{var_mean(h, K):.4f}" for K in KS_)
            say(line)
        k2 = ks_two(A.h["cop"], A.h["all"])
        say(f"    {name} coprime vs all KS={k2:.3e}")
    say(f"  ({time.time()-t0:.0f} s; arc values rechecked at 50 digits so far: {rechecked[0]})")
say()
say("== The exchange")
c6 = 6 / np.pi**2
cc = c6 * (2 * 0.5772156649015329 - 1 - 2 * (-0.5699609930945))
for N in (10**4, 10**5, 10**6, 10**7):
    A = exchange(N)
    for key in ("cop", "all"):
        h = A.h[key]; n = int(h.sum())
        q1 = exch_s(uq(h, .25), N); q3 = exch_s(uq(h, .75), N); ks = ks_law(h)
        line = (f"N={N:9d} {key}: n={n:11d}  below/above/at 1 = {A.less[key]}/{A.more[key]}/{A.one[key]}"
                f"  q of ln s/ln N = {q1:+.4f} {q3:+.4f}  KS to area law={ks:.3e}")
        if key == "cop":
            pred = c6 * N * np.log(N) + cc * N
            line += f"  count/pred={n/pred:.5f}  Var/mean " + " ".join(f"{var_mean(h, K):.3f}" for K in KS_)
        say(line)
    say(f"  ({time.time()-t0:.0f} s)")
say()
say(f"c in the two-term count: {cc:.5f}; time {time.time()-t0:.0f} s")
open("run1.txt", "w").write("\n".join(out) + "\n")
