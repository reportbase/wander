"""HND run 1, the exact part: the handover's route to a write (plans/hnd-plan.md, X1 to X5).

    python3 runs/hnd/hnd.py > runs/hnd/run1.txt

Slot numbers and turns are whole numbers; the heats along the handover's orbit are fractions, a slope held as a pair
(x, y) so the horizon is a pair like any other and doubling is (x² − y², 2xy). Where a slot's edge is not a fraction
(the L slots even in the writer's turn) the writer's trigonometry is used, and each such place is marked WRITER.
"""
import math
import os
import random
import sys
import time
from fractions import Fraction as F

import numpy as np
import mpmath as mp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit

T0 = time.time()
VERDICTS = []


def say(*a):
    print(*a)


def verdict(name, ok, note=""):
    VERDICTS.append((name, ok))
    say("  %-4s %s%s" % (name, "held" if ok else "KILLED", ("  (" + note + ")") if note else ""))


# ---------------------------------------------------------------------------------------------------------- X1
say("X1  last digit first; the pivot moved is what makes a read a bit")
between, lost, reads = 0, 0, 0
for K1 in range(1, 11):
    L = 2 ** K1
    for m in range(L):
        kept = 0
        for j in range(K1):
            p = L >> (j + 1)                       # the stages: L/2, L/4, ..., 1 passes
            n = (p * (m - kept)) % L               # the read's half-turn, in steps of a half turn over L
            reads += 1
            if n == 0:
                digit = 0                          # at home: heat 1
            elif 2 * n == L:
                digit = 1                          # at the horizon: heat 0
            else:
                between += 1
                digit = 0
            kept += digit << j
        lost += kept != m
say("  L = 2 to 1024, every edge, the pivot moved by the digits kept: %d reads, %d not at home or the horizon, "
    "%d edges not recovered" % (reads, between, lost))


def info_fixed(L):
    """Bits the reads at p = 1, 2, ..., L/2 hold about the edge with no pivot moved (WRITER: heats by cosine)."""
    K1 = L.bit_length() - 1
    heats = [[math.cos(math.pi * (2 ** j) * m / L) ** 2 for j in range(K1)] for m in range(L)]
    tot = {}
    Hc = 0.0
    for m in range(L):
        for rec in range(2 ** K1):
            pr = 1.0
            for j in range(K1):
                c = heats[m][j]
                pr *= c if not (rec >> j) & 1 else 1 - c
            if pr > 1e-300:
                tot[rec] = tot.get(rec, 0.0) + pr / L
                Hc -= pr / L * math.log2(pr)
    Ho = -sum(q * math.log2(q) for q in tot.values() if q > 1e-300)
    return Ho - Hc


want = {4: 1.5, 8: 1.9496, 16: 2.3931, 64: 3.2786}
worst = 0.0
for L, w in want.items():
    b = info_fixed(L)
    worst = max(worst, abs(b - w))
    say("  no pivot moved, L = %-3d  %.5f bits of %d   (plan %.4f)" % (L, b, L.bit_length() - 1, w))
verdict("X1", between == 0 and lost == 0 and worst <= 0.0002, "worst difference from the plan %.5f" % worst)


def info_first(L):
    """First digit first with the pivot moved: reads at p = 1, 2, ..., L/2, each pivot the one of 2L (edges and
    middles, times p) at which the read holds the most about the edge, given the record. Bits held (WRITER)."""
    K1 = L.bit_length() - 1
    ms = np.arange(L)

    def h2(q):
        q = np.clip(q, 1e-300, 1)
        return -(q * np.log2(q)).sum()

    # the bits held: the fall of the edge's entropy, averaged over records, by walking the tree with weights
    def walk(post, weight, j):
        if j == K1:
            return weight * (math.log2(L) - h2(post))
        p = 2 ** j
        best, bc = -1.0, None
        for g in range(2 * L):
            c = np.cos(math.pi * p * (ms - g / 2.0) / L) ** 2
            a = (post * c).sum()
            if a < 1e-15 or a > 1 - 1e-15:
                gain = 0.0
            else:
                gain = h2(post) - a * h2(post * c / a) - (1 - a) * h2(post * (1 - c) / (1 - a))
            if gain > best + 1e-12:
                best, bc = gain, c
        a = (post * bc).sum()
        out = 0.0
        if a > 1e-15:
            out += walk(post * bc / a, weight * a, j + 1)
        if a < 1 - 1e-15:
            out += walk(post * (1 - bc) / (1 - a), weight * (1 - a), j + 1)
        return out

    return walk(np.ones(L) / L, 1.0, 0)


FIRST = {L: info_first(L) for L in (4, 8, 16, 64)}

# ---------------------------------------------------------------------------------------------------------- X2
say("\nX2  off an edge: the product of the heats along the handover's orbit")
rng = random.Random(20261219)
cases = [(1, 1), (1, 0), (0, 1), (3, 4), (1, 2), (2, 1), (5, 12)]
while len(cases) < 400:
    cases.append((rng.randint(1, 50), rng.randint(-50, 50)))
bad = n2 = horizon = 0
for (x0, y0) in cases:
    for K1 in range(1, 9):
        L = 2 ** K1
        x, y, prod = x0, y0, F(1)
        for j in range(K1):
            if x == 0:
                horizon += 1
            prod *= F(x * x, x * x + y * y)
            x, y = x * x - y * y, 2 * x * y
        n2 += 1
        if y0 == 0:
            closed = F(1)
        elif x0 == 0:
            closed = F(0) if K1 >= 1 else F(1)
        else:
            u2 = F(y0 * y0, x0 * x0)                                   # u², the leftover half-slope squared
            if x == 0:
                closed = (1 + u2) / (L * L * u2)                       # U at the horizon: U²/(1 + U²) = 1
            else:
                U2 = F(y * y, x * x)
                closed = U2 * (1 + u2) / (L * L * u2 * (1 + U2))
        bad += prod != closed
say("  %d rational leftovers, K + 1 = 1 to 8: %d of %d products differ from U²(1 + u²)/(L²u²(1 + U²)); "
    "%d reads stood at the horizon" % (len(cases), bad, n2, horizon))

mp.mp.dps = 60
worst_sum = mp.mpf(0)
rng2 = random.Random(7)
for L in (2, 4, 8, 16, 32, 64, 128, 256):
    K1 = L.bit_length() - 1
    for _ in range(20):
        off = mp.mpf(rng2.random()) - mp.mpf(1) / 2                    # the paint, in slot widths from an edge
        tot = mp.mpf(0)
        for k in range(L):
            u = mp.tan(mp.pi * (off + k) / L)                          # WRITER: an even slot's edge is no fraction
            pr = mp.mpf(1)
            for j in range(K1):
                pr *= 1 / (1 + u * u)
                if j < K1 - 1:
                    u = 2 * u / (1 - u * u)
            tot += pr
        worst_sum = max(worst_sum, abs(tot - 1))
say("  the chances over the L slots, 20 offsets each, L = 2 to 256: farthest from 1 by %s" % mp.nstr(worst_sum, 3))
verdict("X2", bad == 0 and worst_sum < mp.mpf(10) ** -30)

# ---------------------------------------------------------------------------------------------------------- X3
say("\nX3  the sharpness is N/(N + 1)")


def kernel(K1):
    """The product of cos²(2^j·δ/2), j = 0 to K: its coefficients on powers of e^(iδ), as fractions (WRITER)."""
    poly = {0: F(1)}
    for j in range(K1):
        s = 2 ** j
        nxt = {}
        for e, c in poly.items():
            for de, w in ((0, F(1, 2)), (s, F(1, 4)), (-s, F(1, 4))):
                nxt[e + de] = nxt.get(e + de, F(0)) + c * w
        poly = nxt
    return poly


ok3 = True
SHARP = {}
for K1 in range(1, 11):
    L = 2 ** K1
    P = kernel(K1)
    S = L * P[1]                                                       # the mean of (1 − u²)/(1 + u²), paint even
    one = L * P[0]
    SHARP[L] = S
    ok3 &= S == F(L - 1, L) and one == 1
    N = L - 1
    VH = 1 / (S * S) - 1
    ok3 &= VH == F(2 * N + 1, N * N)
    if K1 <= 6 or K1 == 10:
        say("  L = %-5d N = %-5d sharpness %s   V_H = %s = (2N + 1)/N²: the pair (%d, √%d) on %d"
            % (L, N, S, VH, N, 2 * N + 1, N + 1))
verdict("X3", ok3)

# ---------------------------------------------------------------------------------------------------------- X4
say("\nX4  the median and the mean part")
ok4a = True
for K1 in range(1, 11):
    L = 2 ** K1
    # (w^L − 1)/(w + 1) by whole-number division: the leftover's u² times the chance is |quotient|²/L² (WRITER)
    num = [0] * (L + 1)
    num[L], num[0] = 1, -1
    q = [0] * L
    r = num[:]
    for d in range(L, 0, -1):
        q[d - 1] = r[d]
        r[d - 1] -= r[d]
        r[d] = 0
    mean_u2 = F(sum(c * c for c in q), L)
    ok4a &= r[0] == 0 and all(abs(c) == 1 for c in q) and mean_u2 == 1
    capped = (1 - SHARP[L]) / 2
    ok4a &= capped == F(1, 2 * L)
say("  L = 2 to 1024: the mean of u² is 1 at every L and the mean of u²/(1 + u²) is 1/(2L): %s" % ok4a)

GX, GW = np.polynomial.legendre.leggauss(24)


def integ(f, a, b, pieces):
    """Gauss–Legendre on equal pieces of [a, b]."""
    e = np.linspace(a, b, pieces + 1)
    h = (e[1:] - e[:-1]) / 2
    c = (e[1:] + e[:-1]) / 2
    x = c[:, None] + h[:, None] * GX[None, :]
    return float((f(x) * GW[None, :] * h[:, None]).sum())


def chance(t, L):
    """The chance of the slot whose edge is t slot widths from the paint (WRITER)."""
    d = 2 * np.pi * t / L
    with np.errstate(divide='ignore', invalid='ignore'):
        out = (np.sin(L * d / 2) / (L * np.sin(d / 2))) ** 2
    return np.where(np.abs(np.sin(d / 2)) < 1e-300, 1.0, out)


def cum(m, L):
    """The share of records whose leftover is within m slot widths."""
    n = max(1, int(math.ceil(m)))
    return 2 * integ(lambda t: chance(t, L), 0.0, m, 2 * n)


def median(L, share=0.5):
    lo, hi = 0.0, L / 2.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if cum(mid, L) < share:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def entropy(L, nx=2000):
    xs = (np.arange(nx) + 0.5) / nx
    k = np.arange(L)
    tot = 0.0
    for x in xs:
        p = chance(k - x, L)
        p = p[p > 0]
        tot -= (p * np.log2(p)).sum()
    return tot / nx


want_share = {8: 0.77631, 64: 0.77374, 1024: 0.77370}
want_med = {8: 0.27012, 64: 0.27049, 1024: 0.27049}
want_bits = {8: 1.0433, 64: 1.1974, 1024: 1.2185}
want_mean = {2: 0.6366, 4: 0.4244, 8: 0.2668, 16: 0.1609, 64: 0.0540, 256: 0.01695, 1024: 0.005099}
w_share = w_med = w_bits = w_mean = 0.0
say("  L      nearest edge kept   within 1.5   median, slot widths (L·u)   90% point   bits short of K + 1")
ENT = {}
for L in (8, 64, 1024):
    sh, sh15, md, p90 = cum(0.5, L), cum(1.5, L), median(L), median(L, 0.9)
    ENT[L] = entropy(L)
    w_share = max(w_share, abs(sh - want_share[L]))
    w_med = max(w_med, abs(md - want_med[L]))
    w_bits = max(w_bits, abs(ENT[L] - want_bits[L]))
    say("  %-5d  %.5f             %.5f      %.5f (%.4f)            %.4f       %.4f"
        % (L, sh, sh15, md, L * math.tan(math.pi * md / L), p90, ENT[L]))
say("  the mean of |u| (the plan's in brackets):")
row = "   "
for L, w in want_mean.items():
    mean = 2 * integ(lambda t: np.tan(np.pi * t / L) * chance(t, L), 0.0, L / 2.0, 4 * L)
    w_mean = max(w_mean, abs(mean / w - 1))
    row += " L = %d: %.5g (%.4g);" % (L, mean, w)
say(row)
tail = 1024 * (1 - cum(1024 / 4.0, 1024))                              # |u| > 1 is a leftover past a quarter turn
say("  the tail: L·P(|u| > 1) at L = 1024 is %.5f; 1/π is %.5f" % (tail, 1 / math.pi))
ok4b = (w_share <= 0.00002 and w_med <= 0.00002 and w_bits <= 0.0002 and w_mean <= 0.001
        and abs(tail - 1 / math.pi) <= 0.001)
verdict("X4", ok4a and ok4b, "worst: share %.6f, median %.6f, bits %.5f, means %.5f of their size"
        % (w_share, w_med, w_bits, w_mean))

# ---------------------------------------------------------------------------------------------------------- X5
say("\nX5  the rebuilt scheme (not blind)")
w5 = 0.0
for K in range(6):
    N, VH = kit.exact(1, K)
    w5 = max(w5, abs(VH - (2 * N + 1) / N ** 2))
    say("  M = 1, N = %-3d every record: V_H = %.10f   (2N + 1)/N² = %.10f" % (N, VH, (2 * N + 1) / N ** 2))
for K in range(5):
    N, VH = kit.exact(2, K)
    w5 = max(w5, abs(VH - 2.0 / N))
    say("  M = 2, N = %-3d every record: V_H = %.10f   2/N        = %.10f" % (N, VH, 2.0 / N))
rs = np.random.default_rng(20261219 + 1000)
diff = np.concatenate([kit.estimates(20000, 6, 8, rs) for _ in range(10)])
N8 = 6 * (2 ** 9 - 1)
r8 = math.sqrt(kit.holevo(diff)) * N8 / math.pi
say("  M = 6, K = 8 (N = %d), 200,000 simulated estimates: √V_H·N/π = %.4f   (the paper's 1.56 at large N)" % (N8, r8))
verdict("X5", w5 <= 1e-8 and 1.50 <= r8 <= 1.62, "worst difference %.1e" % w5)

# ------------------------------------------------------------------------------------------------- reported only
say("\nReported only")
say("  bits a read. QND, the pivot moved alone: 0.176 at its contrast, 0.45 at full contrast.")
say("    here, the paint on an edge: 1 a read; the paint anywhere, one read a digit: " +
    ", ".join("%.3f at L = %d" % ((L.bit_length() - 1 - ENT[L]) / (L.bit_length() - 1), L) for L in ENT))
say("  first digit first with the pivot moved (each pivot the one of 2L that holds the most), bits held:")
say("    " + ", ".join("%.4f of %d at L = %d" % (FIRST[L], L.bit_length() - 1, L) for L in FIRST))
say("  √V_H·N/π, and the leftover's median and 90% point as half-slopes times N/π, 100,000 simulated estimates:")
say("    M   K   N      √V_H·N/π   median·N/π   90%·N/π   share of the squared slope beyond the 90% point")
rr = np.random.default_rng(20261219 + 2000)
for M in (1, 2, 3, 4, 6):
    for K in (0, 2, 4, 6, 8):
        d = np.concatenate([kit.estimates(20000, M, K, rr) for _ in range(5)])
        N = M * (2 ** (K + 1) - 1)
        u = np.abs(np.tan(((d + np.pi) % (2 * np.pi) - np.pi) / 2))    # WRITER: a leftover turn to its half-slope
        cap = u * u / (1 + u * u)
        q50, q90 = np.quantile(u, [0.5, 0.9])
        say("    %d   %d   %-5d  %7.3f    %7.3f      %7.3f   %.3f"
            % (M, K, N, math.sqrt(kit.holevo(d)) * N / math.pi, 2 * q50 * N / math.pi, 2 * q90 * N / math.pi,
               cap[u > q90].sum() / cap.sum()))
say("    (a half-slope is doubled there, so the columns are in the deviation's units)")
say("  the paper's limit, tan(π/(N + 2)), is the first edge of the stage's K = (N + 2)/2 slots, tan(π/2K): one form.")
say("    N = 6: %.5f; N = 378: %.5f (WRITER)" % (math.tan(math.pi / 8), math.tan(math.pi / 380)))

say("\nVerdicts: " + ", ".join("%s %s" % (n, "held" if ok else "KILLED") for n, ok in VERDICTS))
print("%.0f s" % (time.time() - T0), file=sys.stderr)
