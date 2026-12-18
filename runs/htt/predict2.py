"""HTT run 2 predictions, from Piltz's count and the effective-budget principle; no triple counted.

The principle (read after HTT run 1, checked against HTS run 2's exact 2D formulas): the three logarithms of
(a, b, c) under abc <= N are even on a simplex whose total is the effective budget Lam, the L for which the count's
leading term matches its first two terms: D3(N) = N (Lam^2/2 + ...), so Lam = L + (3 gamma - 1).  In 2D the same
gives Lam = L + 2 gamma - 1 and the quartile (1/2) Lam / L, run 2's exact result; and for coprime pairs
Lam = L + 2 gamma - 1 - 2 zeta'(2)/zeta(2), run 2's c1 again.

Two predictions for the upper quartile q of ln(b/a)/ln N:
  (A) linear: all triples q0 (1 + (3g - 1)/L); primitive q0 (1 + (3g - 1 - 3 z'(3)/z(3))/L);
  (B) Moebius mixture: primitive = sum_e mu(e) [all triples at N/e^3], each piece the even simplex with
      Lam_e = ln(N/e^3) + 3g - 1 and weight N/e^3 P2(ln(N/e^3)); its quartile solved numerically.  For all triples
      (B) is (A).
The calibration lines (run 1's sizes) were computed after run 1 was read; only 3e8 and 1e9 are predictions.
"""
import math
from mpmath import mp, mpf, euler, zeta, diff, stieltjes, findroot, log, sqrt
mp.dps = 30
g = euler; g1 = stieltjes(1)
q0 = 1 - 1 / sqrt(2)
c = 3 * g - 1
r3 = diff(zeta, 3) / zeta(3)
P2 = lambda L: L * L / 2 + c * L + (1 - 3 * g + 3 * g * g - 3 * g1)
def mu(n):
    r, k = 1, 2
    while k * k <= n:
        if n % k == 0:
            n //= k
            if n % k == 0:
                return 0
            r = -r
        k += 1
    return -r if n > 1 else r
def tail(y, Lam):  # P(v - u > y) for (u, v, w) even on the simplex of total Lam
    return mpf(0) if y >= Lam else (1 - y / Lam) ** 2 / 2
def mixture(N):
    L = log(N)
    pieces = []
    e = 1
    while e ** 3 <= N:
        m = mu(e)
        if m:
            Le = log(N / e ** 3)
            pieces.append((m * (N / e ** 3) * P2(Le), Le + c))
        e += 1
    tot = sum(w for w, _ in pieces)
    y = findroot(lambda y: sum(w * tail(y, La) for w, La in pieces) / tot - mpf(1) / 4, q0 * L * mpf('1.05'))
    return y / L
obs = {10**5: (0.31096, 0.31969), 10**6: (0.30782, 0.31572), 10**7: (0.30575, 0.31285), 10**8: (0.30422, 0.31056)}
print(f"q0 = {float(q0):.6f};  3g - 1 = {float(c):.6f};  3g - 1 - 3 z'(3)/z(3) = {float(c - 3 * r3):.6f}")
print("N        all (A)    prim (A)   prim (B)   | run 1 observed all, prim | misfits all(A), prim(A), prim(B)")
for N in [10**5, 10**6, 10**7, 10**8, 3 * 10**8, 10**9]:
    L = log(N)
    a = q0 * (1 + c / L); pa = q0 * (1 + (c - 3 * r3) / L); pb = mixture(mpf(N))
    line = f"{N:.0e}   {float(a):.6f}   {float(pa):.6f}   {float(pb):.6f}"
    if N in obs:
        o = obs[N]
        line += f"   | {o[0]:.5f} {o[1]:.5f} | {o[0] - float(a):+.1e} {o[1] - float(pa):+.1e} {o[1] - float(pb):+.1e}   (calibration, read)"
    else:
        line += "   | prediction"
    print(line)
