#!/usr/bin/env python3
"""DCH run 1, the exact part: when a write lands, and how much of one (plans/dch-plan.md, X1 to X4).

A pair (one thing on two paths) is met by a third party, which leaves in one of two states by the path it met.
Those two states stand at a slope s = v/h, h their overlap. With the third party not looked at, the pair's
contrast is multiplied by h = 1/sqrt(1 + s^2); h^2 is the heat at that slope. Meetings compose as products.
For a photon scattered the overlap is the characteristic function of its kick at the paths' separation.

Fractions where the plan says so; mpmath at 40 digits elsewhere; numpy for the seeded draws. The writer's
trigonometric forms are the paper's and are the functions under test.

    python3 runs/dch/dch.py > runs/dch/run1.txt
"""
from fractions import Fraction as F
import math, sys, time
import numpy as np
import mpmath as mp

mp.mp.dps = 40
KILLS = []
T0 = time.time()


def say(*a):
    print(*a)
    sys.stdout.flush()


def verdict(name, ok, note=""):
    say("  => %s: %s%s" % (name, "held" if ok else "KILLED", ("  (" + note + ")") if note else ""))
    if not ok:
        KILLS.append(name)


def H2(p):
    p = mp.mpf(p)
    if p <= 0 or p >= 1:
        return mp.mpf(0)
    return -(p * mp.log(p, 2) + (1 - p) * mp.log(1 - p, 2))


def bits(v):
    """What the best K = 2 read of the third party holds about the path: 1 - H2((1 + v)/2)."""
    return 1 - H2((1 + mp.mpf(v)) / 2)


# ---------------------------------------------------------------------------------------------------------
# X1. One meeting.
# ---------------------------------------------------------------------------------------------------------
say("X1. One meeting: the pair in equal parts, the third party left at slope s = v/h")
TRIPLES = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (12, 35, 37), (9, 40, 41), (28, 45, 53),
           (11, 60, 61), (16, 63, 65), (33, 56, 65), (48, 55, 73)]
ok1 = True
say("   triple        h = overlap    s = v/h     contrast   C^2 + D^2   mixture's contrast   bits in the record")
for (a, b, c) in TRIPLES:
    h, v = F(a, c), F(b, c)
    phiA = (F(1), F(0))
    phiB = (h, v)
    # the pair's reduced state with the third party not looked at: off-diagonal = 1/2 <phiB|phiA>
    off = F(1, 2) * (phiA[0] * phiB[0] + phiA[1] * phiB[1])
    C = 2 * off
    # what can be known of the path from the third party: half the trace norm of |A><A| - |B><B|
    M = [[1 - h * h, -h * v], [-h * v, -v * v]]
    M2 = [[M[0][0] * M[0][0] + M[0][1] * M[1][0], M[0][0] * M[0][1] + M[0][1] * M[1][1]],
          [M[1][0] * M[0][0] + M[1][1] * M[1][0], M[1][0] * M[0][1] + M[1][1] * M[1][1]]]
    D2 = M2[0][0]                      # M^2 = v^2 times the identity, so the two eigenvalues are +v and -v
    okM = (M2[0][1] == 0 and M2[1][0] == 0 and M2[0][0] == M2[1][1] == v * v and M[0][0] + M[1][1] == 0)
    # (b): a whole write with chance q = 1 - h, else nothing
    q = 1 - h
    off_mix = (1 - q) * F(1, 2) + q * F(0)
    good = (C == h) and okM and (C * C + D2 == 1) and (2 * off_mix == C)
    ok1 = ok1 and good
    say("   (%2d,%2d,%2d)   %-12s   %-9s   %-8s   %-9s   %-18s   %s" % (
        a, b, c, h, F(b, a), C, C * C + D2, 2 * off_mix, mp.nstr(bits(mp.mpf(b) / c), 8)))
s = mp.mpf(1)
hC = 1 / mp.sqrt(1 + s * s)
vC = s * hC
IC = bits(vC)
say("   at the corner, s = 1: contrast kept %s, the record holds %s bits" % (mp.nstr(hC, 8), mp.nstr(IC, 8)))
ok1 = ok1 and abs(hC - mp.mpf("0.70711")) < 5e-6 and abs(IC - mp.mpf("0.39912")) < 5e-6
s = mp.mpf(1) / 1024
h_ = 1 / mp.sqrt(1 + s * s)
v_ = s * h_
ratio = bits(v_) / (1 - h_)
say("   at home, s = 1/1024: bits per unit of contrast lost %s; 1/ln 2 = %s; difference %s" % (
    mp.nstr(ratio, 12), mp.nstr(1 / mp.log(2), 12), mp.nstr(ratio - 1 / mp.log(2), 3)))
ok1 = ok1 and abs(ratio - 1 / mp.log(2)) < mp.mpf("1e-3")
say("   down the slopes: s, contrast lost 1 - C, bits, bits/(1 - C)")
for k in (0, 1, 2, 4, 6, 8, 10):
    s = mp.mpf(1) / 2 ** k
    h_ = 1 / mp.sqrt(1 + s * s)
    v_ = s * h_
    say("     1/%-5d %-14s %-14s %s" % (2 ** k, mp.nstr(1 - h_, 8), mp.nstr(bits(v_), 8),
                                         mp.nstr(bits(v_) / (1 - h_), 8)))
verdict("X1", ok1)

# ---------------------------------------------------------------------------------------------------------
# X2. Products, and bits that do not add.
# ---------------------------------------------------------------------------------------------------------
say("")
say("X2. n meetings at one slope s = 1/8")
s = mp.mpf(1) / 8
h8 = 1 / mp.sqrt(1 + s * s)
v8 = s * h8
rng = np.random.default_rng(20261219)
ok2 = True
say("   built: the joint state of the pair and n third parties, each in a frame of its own")
worst = mp.mpf(0)
for n in range(1, 11):
    A = [mp.mpf(1)]
    B = [mp.mpf(1)]
    for i in range(n):
        t = mp.mpf(int(rng.integers(1, 1000))) / mp.mpf(int(rng.integers(1, 1000)))   # a frame, by its slope
        ca, sa = 1 / mp.sqrt(1 + t * t), t / mp.sqrt(1 + t * t)
        fA = (ca, sa)
        fP = (-sa, ca)
        fB = (h8 * fA[0] + v8 * fP[0], h8 * fA[1] + v8 * fP[1])
        A = [x * y for x in A for y in fA]
        B = [x * y for x in B for y in fB]
    C = mp.fsum(x * y for x, y in zip(A, B))          # 2 x the off-diagonal 1/2 <B|A>
    err = abs(C - h8 ** n)
    worst = max(worst, err)
    say("     n = %2d  (%4d amplitudes a path)  contrast %s   h^n %s   difference %s" % (
        n, len(A), mp.nstr(C, 15), mp.nstr(h8 ** n, 15), mp.nstr(err, 3)))
ok2 = ok2 and worst < mp.mpf("1e-30")
I1 = bits(v8)
say("   the record: bits held by n meetings against n times one meeting's (%s)" % mp.nstr(I1, 8))
sub = True
for n in (1, 2, 3, 4, 8, 16, 32, 64, 256, 1024):
    Dn = mp.sqrt(1 - h8 ** (2 * n))
    In = bits(Dn)
    say("     n = %4d  contrast %-12s  bits %-12s  n x one %-12s" % (n, mp.nstr(h8 ** n, 8), mp.nstr(In, 8),
                                                                     mp.nstr(n * I1, 8)))
for n in range(2, 65):
    if not bits(mp.sqrt(1 - h8 ** (2 * n))) < n * I1:
        sub = False
I1024 = bits(mp.sqrt(1 - h8 ** 2048))
say("   less than n times one at every n from 2 to 64: %s;  1 - bits at n = 1,024: %s" % (sub, mp.nstr(1 - I1024, 3)))
ok2 = ok2 and sub and (1 - I1024) < mp.mpf("1e-6")
verdict("X2", ok2)

# ---------------------------------------------------------------------------------------------------------
# X3. The photon's overlap.
# ---------------------------------------------------------------------------------------------------------
say("")
say("X3. A photon scattered: g(x), the characteristic function of the pattern (3/8)(1 + u^2)")


def g(x):
    x = mp.mpf(x)
    return mp.mpf(3) / 2 * (mp.sin(x) / x + mp.cos(x) / x ** 2 - mp.sin(x) / x ** 3)


def g_quad(x):
    x = mp.mpf(x)
    pts = [mp.mpf(-1) + mp.mpf(2) * i / 64 for i in range(65)]
    return mp.quad(lambda u: mp.mpf(3) / 8 * (1 + u * u) * mp.cos(x * u), pts)


ok3 = True
worst = mp.mpf(0)
for x in ("0.01", "0.1", "0.3", "1", "2.744", "4.25", "10", "20"):
    a, b = g(x), g_quad(x)
    worst = max(worst, abs(a - b))
    say("   x = %-6s closed form %-22s by quadrature of the pattern, difference %s" % (x, mp.nstr(a, 18),
                                                                                    mp.nstr(abs(a - b), 3)))
ok3 = ok3 and worst < mp.mpf("1e-30")
x = mp.mpf("0.1")
ser = 1 - x ** 2 / 5 + 3 * x ** 4 / 280
say("   at x = 0.1: g - (1 - x^2/5 + 3x^4/280) = %s" % mp.nstr(g(x) - ser, 3))
ok3 = ok3 and abs(g(x) - ser) < mp.mpf("1e-8")
z = mp.findroot(g, mp.mpf("2.744"))
say("   first zero at x = %s, d/lambda = %s" % (mp.nstr(z, 10), mp.nstr(z / (2 * mp.pi), 8)))
ok3 = ok3 and abs(z / (2 * mp.pi) - mp.mpf("0.437")) < mp.mpf("0.001")
xm = mp.findroot(lambda t: mp.diff(g, t), mp.mpf("4.25"))
say("   past it the largest |g| = %s at x = %s, d/lambda = %s" % (mp.nstr(abs(g(xm)), 8), mp.nstr(xm, 8),
                                                                  mp.nstr(xm / (2 * mp.pi), 6)))
ok3 = ok3 and abs(abs(g(xm)) - mp.mpf("0.335")) < mp.mpf("0.003") and abs(xm / (2 * mp.pi) - mp.mpf("0.68")) < mp.mpf("0.01")
say("   Poisson: the sum over the number scattered against exp(-nbar (1 - e^(ix) g))")
worst = mp.mpf(0)
for nbar in ("0.9", "2.6", "8.2"):
    for dl in ("0.06", "0.16", "0.437", "0.68", "1.3"):
        x = 2 * mp.pi * mp.mpf(dl)
        w = mp.expj(x) * g(x)
        nb = mp.mpf(nbar)
        tot = mp.nsum(lambda n: mp.exp(-nb) * nb ** n / mp.factorial(n) * w ** n, [0, mp.inf])
        closed = mp.exp(-nb * (1 - w))
        worst = max(worst, abs(tot - closed), abs(abs(closed) - mp.exp(-nb * (1 - g(x) * mp.cos(x)))))
say("     largest difference over three nbar and five separations: %s" % mp.nstr(worst, 3))
ok3 = ok3 and worst < mp.mpf("1e-30")
per = []
for dl in ("0.06", "0.13", "0.16"):
    x = 2 * mp.pi * mp.mpf(dl)
    per.append(1 - g(x) * mp.cos(x))
    say("     d/lambda = %s: x = %s, g = %s, per photon 1 - g cos x = %s" % (dl, mp.nstr(x, 8), mp.nstr(g(x), 8),
                                                                              mp.nstr(per[-1], 8)))
for got, want in zip(per, ("0.0965", "0.4036", "0.5668")):
    ok3 = ok3 and abs(got - mp.mpf(want)) < mp.mpf("0.0005")
verdict("X3", ok3)

# ---------------------------------------------------------------------------------------------------------
# X4. One event, two writes.
# ---------------------------------------------------------------------------------------------------------
say("")
say("X4. One event, two writes: the kick added and the contrast kept")
N = 10 ** 6
rng = np.random.default_rng(48)
u = np.empty(0)
while u.size < N:                                   # the pattern (3/8)(1 + u^2) on [-1, 1], by rejection
    c = rng.uniform(-1, 1, 2 * N)
    keep = rng.uniform(0, 2, 2 * N) < 1 + c * c
    u = np.concatenate([u, c[keep]])
u = u[:N]
ok4 = True
var = u.var()
se_var = math.sqrt((np.mean((u - u.mean()) ** 4) - var ** 2) / N)
say("   %d draws: the kick (1 - u) k0 has mean %.5f k0 and variance %.5f k0^2 (2/5 = 0.4; %.2f standard errors)" % (
    N, 1 - u.mean(), var, (var - 0.4) / se_var))
ok4 = ok4 and abs(var - 0.4) < 4 * se_var
for xs in ("0.3", "1", "2.744", "4.25"):
    x = float(xs)
    zz = np.exp(1j * (1 - u) * x)
    m = zz.mean()
    want = complex(mp.expj(x) * g(x))
    se_r, se_i = zz.real.std() / math.sqrt(N), zz.imag.std() / math.sqrt(N)
    dr, di = (m.real - want.real) / se_r, (m.imag - want.imag) / se_i
    say("   x = %-6s mean of the pair's turned relation %+.5f %+.5fi; e^(ix) g = %+.5f %+.5fi; off by %+.2f and %+.2f standard errors; size %.5f against |g| %.5f" % (
        xs, m.real, m.imag, want.real, want.imag, dr, di, abs(m), abs(want)))
    ok4 = ok4 and abs(dr) < 4 and abs(di) < 4


def cauchy_cf(d, gam=mp.mpf(1)):
    """2 x the integral from 0 of cos(k d) gam / (pi (k^2 + gam^2)) dk, by quadrature (the first half period in pieces)."""
    d = mp.mpf(d)
    f = lambda k: mp.cos(k * d) * gam / (mp.pi * (k * k + gam * gam))
    L = mp.pi / d
    pts = [mp.mpf(0)]
    b = gam / 2
    while b < L:
        pts.append(b)
        b *= 4
    pts.append(L)
    head = mp.quad(f, pts)
    tail = mp.quadosc(f, [L, mp.inf], omega=d)
    return 2 * (head + tail)


say("   Cauchy kicks of scale 1: the contrast against e^(-d), and n kicks at d against one at n d")
worst = mp.mpf(0)
for d in ("0.001", "0.1", "1", "10", "30"):
    c = cauchy_cf(d)
    worst = max(worst, abs(c - mp.exp(-mp.mpf(d))))
    say("     d = %-6s by quadrature %-24s e^(-d) %-24s difference %s" % (d, mp.nstr(c, 20), mp.nstr(mp.exp(-mp.mpf(d)), 20),
                                                                         mp.nstr(abs(c - mp.exp(-mp.mpf(d))), 3)))
c1 = cauchy_cf("0.1")
c8 = cauchy_cf("0.8")
say("     eight kicks at d = 0.1: %s; one at d = 0.8: %s; difference %s" % (mp.nstr(c1 ** 8, 18), mp.nstr(c8, 18),
                                                                            mp.nstr(abs(c1 ** 8 - c8), 3)))
worst = max(worst, abs(c1 ** 8 - c8))
ok4 = ok4 and worst < mp.mpf("1e-15")
a = g("0.3") ** 8
b = mp.exp(-8 * mp.mpf("0.09") / 5)
say("   the dipole's kicks, eight at x = 0.3: g^8 = %s; the Gaussian of the same variance %s; difference %s" % (
    mp.nstr(a, 10), mp.nstr(b, 10), mp.nstr(a - b, 3)))
ok4 = ok4 and abs(a - b) < mp.mpf("1e-3")
a = g(1) ** 8
b = mp.exp(-mp.mpf(8) / 5)
say("   eight at x = 1: g^8 = %s; the Gaussian %s; under it by %s%%" % (mp.nstr(a, 10), mp.nstr(b, 10),
                                                                       mp.nstr(100 * (1 - a / b), 4)))
ok4 = ok4 and mp.mpf("0.05") < 1 - a / b < mp.mpf("0.10")
say("   the level start: 1 - |g| over x^2/5 at x = 0.01, 0.1, 0.3: %s, %s, %s; for Cauchy kicks 1 - e^(-d) over d at 0.01: %s" % (
    mp.nstr((1 - g("0.01")) / (mp.mpf("0.01") ** 2 / 5), 8), mp.nstr((1 - g("0.1")) / (mp.mpf("0.1") ** 2 / 5), 8),
    mp.nstr((1 - g("0.3")) / (mp.mpf("0.3") ** 2 / 5), 8), mp.nstr((1 - mp.exp(-mp.mpf("0.01"))) / mp.mpf("0.01"), 8)))
verdict("X4", ok4)

# ---------------------------------------------------------------------------------------------------------
# R. Reported.
# ---------------------------------------------------------------------------------------------------------
say("")
say("R. Reported, no prediction")
say("   one photon at Kokorowski's separations: overlap |g|, contrast lost, the record's bits, bits per unit lost")
for dl in ("0.06", "0.13", "0.16", "0.25", "0.437", "0.68", "1.0", "1.4"):
    x = 2 * mp.pi * mp.mpf(dl)
    h_ = abs(g(x))
    v_ = mp.sqrt(1 - h_ * h_)
    say("     d/lambda = %-6s |g| = %-10s 1 - |g| = %-10s bits = %-10s bits/(1 - |g|) = %s; slope s = %s" % (
        dl, mp.nstr(h_, 6), mp.nstr(1 - h_, 6), mp.nstr(bits(v_), 6), mp.nstr(bits(v_) / (1 - h_), 6),
        mp.nstr(v_ / h_, 6) if h_ > 0 else "inf"))
say("   ZNO's ion: contrast 0.8158 after 960 s is -ln C = %s of a whole write's worth over every meeting in that time" %
    mp.nstr(-mp.log(mp.mpf("0.8158")), 5))

say("")
say("kills: %s" % (", ".join(KILLS) if KILLS else "none"))
say("%.0f s" % (time.time() - T0))
