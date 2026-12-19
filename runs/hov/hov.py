#!/usr/bin/env python3
"""HOV run 1: the handover's guarantee, proved exactly (plans/hov-plan.md; predictions committed first).

The two routes of browse-cycle.html keep the same slot because the handover h(s) = ½(s − 1/s) lays each half of the K
face, edge onto edge, over the whole face of K/2 slots. This script checks that as follows:

  P1  symbolic identities (sympy, with r² = 1 + t² imposed): the page's middle is half the sum under tangent addition;
      the handover in the group; and the lemma h(mid(a, b)) = mid(h(a), h(b)) in each case the recursion meets.
  P2  the page's own recursion run in exact arithmetic for K = 4 … 32 (and further, beyond the prediction), each value an
      element of Q[y]/(P), where P is the minimal polynomial of y₀ = 2cos(π/2K). Every h(E_K[m]) equals its target
      exactly. Each square root is taken as the field element whose square is 1 + t², and whose value at y₀, in a
      certified ball, is positive. That element is found by a closed-form hint and then checked exactly.
  P3  the same in mpmath (300 digits) and in float64 as the page computes it, K = 4 … 1024.
  P4  the chord's face, exact rationals: its edges are not carried onto edges.
  P5  route B on the chord's middles, exact rationals: the first K at which a middle is read as another slot.

Needs sympy, mpmath and python-flint (pip install python-flint). Run: python3 runs/hov/hov.py > runs/hov/run1.txt
"""
import sys, time, math
from fractions import Fraction as Fr
import sympy as sp
import mpmath as mpm
from flint import fmpq_poly, fmpq, arb, ctx

T0 = time.time()
def say(*a): print(*a); sys.stdout.flush()

# ── P1: the identities ──────────────────────────────────────────────────────────────────────────────────────────────
say('P1. Symbolic identities (sympy; r_a² = 1 + a², r_b² = 1 + b² imposed; a, b > 0)')
a, b, ra, rb = sp.symbols('a b r_a r_b', positive=True)
REL = [ra**2 - 1 - a**2, rb**2 - 1 - b**2]
def red(e):
    """the numerator of e, reduced modulo r_a² = 1 + a², r_b² = 1 + b²: 0 means e = 0 identically"""
    n = sp.numer(sp.together(e))
    _, r = sp.reduced(sp.expand(n), REL, ra, rb, a, b)
    return sp.expand(r)
plus = lambda s, t: (s + t) / (1 - s * t)                  # tangent addition, finite arguments
h = lambda s: (s * s - 1) / (2 * s)                        # the handover, ½(s − 1/s)
mid = lambda A, B, rA, rB: (A * rB + B * rA) / (rA + rB)   # the page's middle of (A, B)
c = mid(a, b, ra, rb)
checks = []
def chk(name, e):
    v = red(e); checks.append((name, v == 0)); say(f'  {name}: {"0" if v == 0 else v}')
chk('H1  mid(a, b) ⊕ mid(a, b) − a ⊕ b', plus(c, c) - plus(a, b))
chk('H1  far: (a + r_a) ⊕ (a + r_a) − a ⊕ ∞, with a ⊕ ∞ = −1/a', plus(a + ra, a + ra) + 1 / a)
chk('H1  betweenness: mid − a − r_a(b − a)/(r_a + r_b)', c - a - ra * (b - a) / (ra + rb))
chk('H1  betweenness: b − mid − r_b(b − a)/(r_a + r_b)', b - c - rb * (b - a) / (ra + rb))
# H2 in pairs (s = p/q, ∞ = (1, 0)): (p₁q₂ + p₂q₁, q₁q₂ − p₁p₂)
p1, q1, p2, q2, p3, q3 = sp.symbols('p1 q1 p2 q2 p3 q3')
P = lambda u, v: (u[0] * v[1] + v[0] * u[1], u[1] * v[1] - u[0] * v[0])
same = lambda u, v: sp.expand(u[0] * v[1] - v[0] * u[1]) == 0
X, Y, Z, O, INF = (p1, q1), (p2, q2), (p3, q3), (0, 1), (1, 0)
for name, ok in [('H2  commutative', same(P(X, Y), P(Y, X))),
                 ('H2  associative', same(P(P(X, Y), Z), P(X, P(Y, Z)))),
                 ('H2  x ⊕ 0 = x', same(P(X, O), X)),
                 ('H2  ∞ ⊕ ∞ = 0', same(P(INF, INF), O)),
                 ('H2  h(x) = (x ⊕ x) ⊕ ∞, as the pair (p² − q², 2pq)', same(P(P(X, X), INF), (p1**2 - q1**2, 2 * p1 * q1))),
                 ('H2  (−1/x) ⊕ (−1/x) = x ⊕ x: the doubling\'s second root', same(P((-q1, p1), (-q1, p1)), P(X, X)))]:
    checks.append((name, ok)); say(f'  {name}: {"holds" if ok else "FAILS"}')
# H3 in the group form, and in the direct form the recursion uses: with x > 0, r of h(x) is (x² + 1)/(2x) = r_x²/(2x)
rh = lambda x, rx: rx**2 / (2 * x)
chk('H3  group form: h(c) ⊕ h(c) − h(a) ⊕ h(b)', plus(h(c), h(c)) - plus(h(a), h(b)))
chk('H3  r of h(a): (1 + h(a)²) − (r_a²/2a)²', 1 + h(a)**2 - rh(a, ra)**2)
chk('H3  direct, inner: h(mid(a, b)) − mid(h(a), h(b))', h(c) - mid(h(a), h(b), rh(a, ra), rh(b, rb)))
chk('H3  direct, far: h(a + r_a) − (h(a) + r of h(a)) [= a]', h(a + ra) - (h(a) + rh(a, ra)))
chk('H3  direct, near: h(mid(0, b)) − (h(b) − r of h(b))', h(mid(0, b, 1, rb)) - (h(b) - rh(b, rb)))
s_ = sp.Symbol('s', nonzero=True)
dh = sp.simplify(sp.diff(h(s_), s_)); say(f'  H3  h′(s) = {dh} > 0 for s ≠ 0: h is strictly increasing on each side of home')
say(f'  H3  ends and corner: h(1) = {h(sp.Integer(1))}, h(−1) = {h(sp.Integer(-1))}, h(s) → ∓∞ as s → 0±, h(s) → ±∞ as s → ±∞')
p1_ok = all(ok for _, ok in checks)
say(f'  P1: {"every identity holds" if p1_ok else "KILLED (KHA)"}  ({len(checks)} checks)')

# ── P2: the page's recursion in exact arithmetic ────────────────────────────────────────────────────────────────────
say('\nP2. The page\'s recursion in exact arithmetic, Q[y]/(P), y₀ = 2cos(π/2K)')
def minpoly(K):
    """P_n with P_2 = x, P_n(x) = P_(n−1)(x² − 2): the minimal polynomial of 2cos(2π/2ⁿ), here 2ⁿ = 4K"""
    n = (4 * K).bit_length() - 1
    p = fmpq_poly([0, 1]); sub = fmpq_poly([-2, 0, 1])
    for _ in range(n - 2): p = p(sub)
    return p
class F:
    """the ring Q[y]/(P); equality modulo P implies equality of the values at y₀, which is all the check needs"""
    def __init__(s, K):
        s.K = K; s.P = minpoly(K); ctx.prec = 64 + 8 * K
        s.y0 = 2 * (arb(1) / (2 * K)).cos_pi()
        C = [fmpq_poly([2]), fmpq_poly([0, 1])]
        for j in range(2, 2 * K + 1): C.append((fmpq_poly([0, 1]) * C[-1] - C[-2]) % s.P)
        s.C = C                                            # C_j(y) = 2cos(jθ), θ = π/2K (the hint's closed form only)
    def red(s, f): return f % s.P
    def inv(s, f):
        g, u, v = f.xgcd(s.P)
        assert g.degree() == 0, 'not invertible'
        return s.red(u / g)
    def val(s, f):
        r = arb(0)
        for co in reversed(f.coeffs()): r = r * s.y0 + arb(int(co.p)) / arb(int(co.q))
        return r
    def sqrt(s, t2, j, theta_mult):
        """the root of 1 + t² as an element of the ring: hint sec(j·mult·θ) = 2/C_(j·mult), then checked exactly"""
        cand = s.red(2 * s.inv(s.C[j * theta_mult]))
        if not s.red(cand * cand - 1 - t2).is_zero(): raise AssertionError(f'root hint failed at {j}')
        if not s.val(cand) > 0: raise AssertionError(f'root sign not certain at {j}')
        return cand
def stage(Fd, K, mult):
    """the page's buildStage for a face of K slots, in the ring; mult = the field's K over this K (θ scale)"""
    E = [None] * (K + 1); R = [None] * (K + 1); E[0] = fmpq_poly([0]); R[0] = fmpq_poly([1])
    st = K
    while st > 1:
        for a_ in range(0, K, st):
            b_ = a_ + st; c_ = a_ + st // 2
            if c_ == K // 2: m = fmpq_poly([1])
            elif E[b_] is None: m = Fd.red(E[a_] + R[a_])
            else: m = Fd.red((E[a_] * R[b_] + E[b_] * R[a_]) * Fd.inv(R[a_] + R[b_]))
            E[c_] = m; R[c_] = Fd.sqrt(Fd.red(m * m), c_, mult)
        st //= 2
    return E
P2_K = [4, 8, 16, 32]; EXTRA_K = [64, 128, 256]
p2_ok = True
for K in P2_K + EXTRA_K:
    t = time.time(); Fd = F(K)
    EK = stage(Fd, K, 1); EH = stage(Fd, K // 2, 2)
    n = bad = 0
    for m in range(1, K):
        if m == K // 2: continue
        v = EK[m]; hv = Fd.red((v * v - 1) * Fd.inv(2 * v))
        mm = m - K // 2
        if abs(mm) == K // 2: continue
        tgt = EH[mm] if mm > 0 else -EH[-mm]
        n += 1; bad += not Fd.red(hv - tgt).is_zero()
    tag = '' if K in P2_K else '  (beyond the prediction)'
    say(f'  K = {K:4d}: {n - bad} of {n} handed-over edges and middles equal the K/2 face\'s exactly; '
        f'degree of P {Fd.P.degree()}; {time.time() - t:.1f} s{tag}')
    if bad and K in P2_K: p2_ok = False
say(f'  P2: {"every one exact" if p2_ok else "KILLED (KHB)"}')

# ── P3: high precision and float64 ──────────────────────────────────────────────────────────────────────────────────
say('\nP3. The same check in mpmath (300 digits) and in float64 as the page computes it')
def stage_num(K, sqrt, one, inf):
    E = [None] * (K + 1); R = [None] * (K + 1); E[0] = 0 * one; R[0] = one; E[K] = inf
    st = K
    while st > 1:
        for a_ in range(0, K, st):
            b_ = a_ + st; c_ = a_ + st // 2
            m = one if c_ == K // 2 else (E[a_] + R[a_] if E[b_] == inf else (E[a_] * R[b_] + E[b_] * R[a_]) / (R[a_] + R[b_]))
            E[c_] = m; R[c_] = sqrt(1 + m * m)
        st //= 2
    return E
mpm.mp.dps = 300
worst_mp = worst_f = 0
for K in [4, 8, 16, 32, 64, 128, 256, 512, 1024]:
    for (sq, one, inf, which) in [(mpm.sqrt, mpm.mpf(1), mpm.inf, 'mp'), (math.sqrt, 1.0, float('inf'), 'f')]:
        EK = stage_num(K, sq, one, inf); EH = stage_num(K // 2, sq, one, inf); w = 0
        for m in range(1, K):
            mm = m - K // 2
            if mm == 0 or abs(mm) == K // 2: continue
            v = EK[m]; hv = (v * v - 1) / (2 * v); tgt = EH[mm] if mm > 0 else -EH[-mm]
            w = max(w, abs(hv - tgt) / max(1, abs(tgt)))
        if which == 'mp': worst_mp = max(worst_mp, w)
        else: worst_f = max(worst_f, w)
say(f'  largest relative deviation, K = 4 … 1024: mpmath {mpm.nstr(worst_mp, 3)}, float64 {worst_f:.2e}')
p3_ok = worst_mp <= mpm.mpf('1e-280') and worst_f <= 1e-13
say(f'  P3: {"within both bounds" if p3_ok else "KILLED (KHB)"}')

# ── P4: the chord's face ────────────────────────────────────────────────────────────────────────────────────────────
say('\nP4. The chord\'s face (equal shares of 1/(1 + s): edges j/(K/2 − j), all rational), exact')
hF = lambda s: (s * s - 1) / (2 * s)
e1 = Fr(1, 3); h1 = hF(e1); h2 = hF(h1)
say(f'  K = 8: the chord\'s edge 1/3 should go home in two handovers: h(1/3) = {h1}, h(h(1/3)) = {h2}')
say(f'  K = 4: the chord\'s middle 1/3 goes to {h1}; the K = 2 face\'s middle there is −1')
paint = Fr(2, 5)
def address(s, K):
    bits = []
    for _ in range(K.bit_length() - 1):
        if s == 0: return None
        bits.append(1 if s > 0 else 0); s = hF(s)
    return int(''.join(map(str, bits)), 2)
def chord_slot(s, K):
    """slot of s on the chord's two-sided face of K slots (0 at the left horizon)"""
    half = K // 2
    if s > 0:
        i = 0
        while i + 1 < half and s >= Fr(i + 1, half - i - 1): i += 1
        return half + i
    i = 0
    while i + 1 < half and -s >= Fr(i + 1, half - i - 1): i += 1
    return half - 1 - i
say(f'  K = 8: paint at s = 2/5 (between 1/3 and √2 − 1) is in the chord\'s slot {chord_slot(paint, 8)}; '
    f'route B reads it as slot {address(paint, 8)}')
p4_ok = h1 == Fr(-4, 3) and h2 == Fr(-7, 24) and chord_slot(paint, 8) != address(paint, 8)
say(f'  P4: {"as predicted" if p4_ok else "KILLED (KHC)"}')

# ── P5: route B on the chord's middles ──────────────────────────────────────────────────────────────────────────────
say('\nP5. Route B on the chord\'s middles, exact rationals: is each middle read as its own slot?')
first = None
for K in [4, 8, 16, 32, 64, 128, 256, 512, 1024]:
    half = K // 2; wrong = []
    for j in range(K):
        i = j - half if j >= half else half - 1 - j        # slot i from home on its side
        hc = Fr(2 * i + 1, K)                              # the middle's share of 1/(1 + s) from home
        s = hc / (1 - hc) if j >= half else -hc / (1 - hc)
        if address(s, K) != j: wrong.append(j)
    say(f'  K = {K:4d}: {K - len(wrong)} of {K} middles read as their own slot' + (f'; not: {wrong[:8]}{" …" if len(wrong) > 8 else ""}' if wrong else ''))
    if wrong and first is None: first = (K, wrong)
pred = [1, 128 // 2 - 2, 128 // 2 + 1, 128 - 2]
p5_ok = first is not None and first[0] == 128 and sorted(first[1]) == sorted(pred)
say(f'  first disagreement: K = {first[0] if first else None}, slots {sorted(first[1]) if first else None}; predicted K = 128, slots {sorted(pred)}')
say(f'  P5: {"as predicted" if p5_ok else "KILLED (KHD)"}')

say(f'\nverdict: P1 {"held" if p1_ok else "killed"}, P2 {"held" if p2_ok else "killed"}, P3 {"held" if p3_ok else "killed"}, '
    f'P4 {"held" if p4_ok else "killed"}, P5 {"held" if p5_ok else "killed"}; {time.time() - T0:.0f} s')
