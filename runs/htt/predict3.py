"""HTT run 3 predictions: the pair read on its own chord, r = ln b / (ln a + ln b), under abc <= N (and ab <= N
for a pair alone).  No triple or pair counted.

Why this statistic (Tom, 18 Dec 2026: "but do you notice that more h means less v.   it must be a relation space."):
under the product the logarithms share one budget, ln a + ln b + ln c <= ln N, so more of one is less of the others;
runs 1 and 2 measured the pair against that whole budget, (ln b - ln a)/ln N, and the third party moved it (1/2 to
1 - 1/sqrt 2).  Read on the pair's own chord, r and 1 - r sum to 1 whatever the third party does.

Leading order: the logarithms are even on a simplex (Dirichlet(1,...,1) with the unused budget as a part), and a
pair's share of its own total is Beta(1,1) there, independent of the other parts: r is even on [0, 1] in two parties
and in three, quartiles 1/4 and 3/4.  The third party does not move the pair.

First order, a mass model (each step argued in the plan): the log of a whole number weighted 1/a carries
du + gamma delta_0 (the harmonic sum ln x + gamma), so the rows a = 1 and b = 1 put a lump gamma at r = 1 and r = 0;
the floors of the count take (1 - gamma) per unit of the hypotenuse in 3D (1 in 2D), spread evenly in r.
  3D, all:  interior L^2/2 - (1-gamma) L, lumps gamma L at each end;  q1 = (L - 2 gamma - 2) / (4 (L - 2 + 2 gamma))
            = 1/4 - gamma/L + O(1/L^2)
  2D, all:  interior L - 1, lumps gamma at each end;  q1 = 1/4 - gamma / (2 (L - 1))  = 1/4 - gamma/(2L) + O(1/L^2)
  3D, lowest terms: the Moebius mixture sum_e mu(e) [the model at N/e^3, ln a and ln b shifted by ln e], solved
            numerically.
Totals check: 3D interior + lumps = L^2/2 + (3 gamma - 1) L (Piltz's first two terms); 2D = L + 2 gamma - 1.
The pair (a, b) = (1, 1) has no r and is left out (mass ~ 2/L^2 in 3D, 1/(NL) in 2D, below the order modelled).
"""
from mpmath import mp, mpf, euler, log, quad, findroot
mp.dps = 30
g = euler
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
def piece_F(q, Le, le):
    """mass of the model at budget Le, shift le, with r = (v + le)/(u + v + 2 le) <= q (q < 1/2)."""
    k = q / (1 - q); c = (1 - 2 * q) * le / (1 - q)      # r <= q  <=>  v <= k u - c
    # interior: area of {u, v >= 0, u + v <= Le, v <= k u - c}
    u0 = c / k                                            # where k u - c = 0
    us = (Le + c) / (1 + k)                               # where k u - c = Le - u
    area = mpf(0)
    if u0 < Le:
        a1 = quad(lambda u: k * u - c, [u0, min(us, Le)]) if us > u0 else mpf(0)
        a2 = quad(lambda u: Le - u, [max(us, u0), Le]) if us < Le else mpf(0)
        area = a1 + a2
    # lump on v = 0 (b' = 1): density gamma in u, r = le/(u + 2 le) <= q  <=>  u >= le (1 - 2q)/q
    ul = le * (1 - 2 * q) / q
    lump_v0 = g * max(mpf(0), Le - ul)
    # lump on u = 0 (a' = 1): r = (v + le)/(v + 2 le) >= 1/2 > q: none below q
    # floors: (1 - gamma) per unit of u along u + v = Le, r = (Le - u + le)/(Le + 2 le) <= q <=> u >= Le + le - q (Le + 2 le)
    uh = Le + le - q * (Le + 2 * le)
    deficit = (1 - g) * max(mpf(0), min(Le, Le - uh))
    return area + lump_v0 - deficit
def piece_T(Le):
    return Le * Le / 2 + (3 * g - 1) * Le
def q3d_prim(N):
    pieces = []
    e = 1
    while e ** 3 <= N:
        m = mu(e)
        if m:
            pieces.append((m * mpf(N) / e ** 3, log(mpf(N) / e ** 3), log(e)))
        e += 1
    tot = sum(w * piece_T(Le) for w, Le, _ in pieces)
    f = lambda q: sum(w * piece_F(q, Le, le) for w, Le, le in pieces) / tot - mpf(1) / 4
    return findroot(f, mpf('0.24'))
def q3d_all_model(N):
    L = log(mpf(N)); return (L - 2 * g - 2) / (4 * (L - 2 + 2 * g))
def q2d_all_model(N):
    L = log(mpf(N)); return mpf(1) / 4 - g / (2 * (L - 1))
# self-check: the numerical piece at le = 0 against the closed form
for N in (10**6, 10**9):
    L = log(mpf(N))
    qn = findroot(lambda q: piece_F(q, L, 0) / piece_T(L) - mpf(1) / 4, mpf('0.24'))
    print(f"self-check N = {N:.0e}: numeric {float(qn):.10f}  closed {float(q3d_all_model(N)):.10f}")
print("\nN       L        | 3D all q1: model    first-order | 2D all q1: model    first-order | 3D prim q1 (mixture) | band 2/L^2")
for N in (10**6, 10**7, 10**8, 10**9):
    L = log(mpf(N))
    print(f"{N:.0e}  {float(L):7.4f}  |  {float(q3d_all_model(N)):.6f}   {float(mpf(1)/4 - g/L):.6f}   |  "
          f"{float(q2d_all_model(N)):.6f}   {float(mpf(1)/4 - g/(2*L)):.6f}   |  {float(q3d_prim(N)):.6f}             |  {float(2/L**2):.6f}")
print("\nupper quartiles are 1 - q1 (the swap a <-> b sends r to 1 - r).")
