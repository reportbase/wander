#!/usr/bin/env python3
"""EUC run 1: Euclid's fold, the cycle that ends on a fraction.

plans/euc-plan.md holds the predictions E0 to E8 and their kills, committed before this file existed.
Integers and fractions for every identity; numpy int64 for the slots' ends and float64 for their heats;
mpmath at 40 digits for E0 and E8.  python3 runs/euc/euc.py | tee runs/euc/run1.txt
"""
import math, random, sys, time
from fractions import Fraction as F
from math import gcd
import numpy as np
from mpmath import mp, mpf, quad, log as mlog, pi as mpi, catalan

mp.dps = 40
T0 = time.time()
KILLED = []


def verdict(name, ok, note=''):
    print(f'  => {name}: {"held" if ok else "KILLED"}{("  (" + note + ")") if note else ""}')
    if not ok:
        KILLED.append(name)


def h2(x):
    return 0.0 if x <= 0 or x >= 1 else -(x * math.log2(x) + (1 - x) * math.log2(1 - x))


# ---------------------------------------------------------------- E0
print('E0. BIT\'s limit in closed form (not blind)')
p = lambda a: (2 / mpi) / (a * a + (1 - a) ** 2)
lim = quad(lambda a: p(a) * mlog(p(a), 2), [0, mpf(1) / 2, 1])
closed = (4 * catalan / mpi - mlog(mpi)) / mlog(2)
print(f'  integral            {mp.nstr(lim, 32)}')
print(f'  (4G/pi - ln pi)/ln2 {mp.nstr(closed, 32)}')
verdict('E0', abs(lim - closed) < mpf(10) ** -30, f'difference {mp.nstr(abs(lim - closed), 3)}')


# ---------------------------------------------------------------- E1
def word(a, b):
    """The kept bits of the slope b/a under Euclid's fold, on the counts: 0 below the corner, 1 above."""
    w = []
    while a != b:
        if b < a:
            w.append(0); a -= b          # s -> s/(1 - s)
        else:
            w.append(1); b -= a          # s -> s - 1
    return w, a                          # a = b = the common unit at the end


def quotients(n, d):
    """Partial quotients of n/d."""
    q = []
    while d:
        q.append(n // d); n, d = d, n % d
    return q


print('\nE1. The fold ends on every fraction, and the kept bits are the fraction (a + b <= 1,000)')
n_pairs = fails_end = fails_len = fails_back = fails_exch = 0
longest = 0
for a in range(1, 1000):
    for b in range(1, 1001 - a):
        if gcd(a, b) != 1:
            continue
        n_pairs += 1
        w, unit = word(a, b)
        if unit != 1:
            fails_end += 1
        if len(w) != sum(quotients(b, a)) - 1:
            fails_len += 1
        x, y = 1, 1                      # written back from the corner by the inverse branches
        for bit in reversed(w):
            if bit == 0:
                x += y                   # s -> s/(1 + s)
            else:
                y += x                   # s -> s + 1
        if (x, y) != (a, b):
            fails_back += 1
        if a < b:
            w2, _ = word(b, a)
            if w2 != [1 - t for t in w]:
                fails_exch += 1
        longest = max(longest, len(w))
print(f'  coprime pairs {n_pairs:,}; corner not reached {fails_end}; passes != quotients\' sum - 1: {fails_len};')
print(f'  not written back {fails_back}; exchange not the word turned over {fails_exch}; longest word {longest}')
verdict('E1', fails_end + fails_len + fails_back + fails_exch == 0)


# ---------------------------------------------------------------- E2
def tree(N):
    """Every coprime pair with a + b <= N, as the Stern-Brocot tree from (1, 1), level by level.
    A child's word is its parent's with one bit put in front: (a + b, b) for 0, (a, a + b) for 1."""
    a = np.array([1], dtype=np.int64); b = np.array([1], dtype=np.int64)
    first = np.array([-1], dtype=np.int8); runs = np.array([0], dtype=np.int16)
    cnt, sumL, sumR, depth, peak = 1, 0, 0, 0, 1
    while a.size:
        depth += 1
        k0 = (a + 2 * b) <= N
        k1 = (2 * a + b) <= N
        s = a + b
        r0 = runs[k0] + (first[k0] != 0)
        r1 = runs[k1] + (first[k1] != 1)
        na = np.concatenate([s[k0], a[k1]]); nb = np.concatenate([b[k0], s[k1]])
        first = np.concatenate([np.zeros(r0.size, np.int8), np.ones(r1.size, np.int8)])
        runs = np.concatenate([r0, r1]).astype(np.int16)
        a, b = na, nb
        cnt += a.size; sumL += depth * a.size; sumR += int(runs.sum(dtype=np.int64))
        peak = max(peak, a.size)
    return cnt, sumL / cnt, sumR / cnt, (sumR + (cnt - 1) // 2 + 1) / cnt, depth - 1, peak


print('\nE2. The record is long')
c1 = 6 / math.pi ** 2; c2 = 12 * math.log(2) / math.pi ** 2
predL = lambda N: c1 * math.log(N) ** 2 + 0.953 * math.log(N) - 1.833
predR = lambda N: c2 * math.log(N) - 0.454
print('       N        fractions  log2    mean word  predicted   mean runs  predicted  division steps  word/log2')
rows = {}
for N in (100, 1000, 3000, 10 ** 4, 3 * 10 ** 4):
    cnt, L, R, steps, deepest, peak = tree(N)
    rows[N] = (cnt, L, R)
    print(f'  {N:>7,} {cnt:>14,} {math.log2(cnt):7.3f} {L:10.3f} {predL(N):10.3f} {R:10.3f} {predR(N):10.3f}'
          f' {steps:12.3f} {L / math.log2(cnt):11.3f}')
print('  (N = 100, 1,000, 3,000 were seen before the plan: 15.451, 33.751, 44.771 and 3.924, 5.868, 6.793 steps)')
ratios = [rows[N][1] / math.log2(rows[N][0]) for N in sorted(rows)]
ok = (abs(rows[10 ** 4][1] - 58.51) <= 0.25 and abs(rows[3 * 10 ** 4][1] - 72.60) <= 0.40
      and abs(rows[10 ** 4][2] - 7.308) <= 0.01 and abs(rows[3 * 10 ** 4][2] - 8.234) <= 0.01
      and all(x < y for x, y in zip(ratios, ratios[1:])) and ratios[3] > 2.3)
verdict('E2', ok, f'word {rows[10**4][1]:.3f} against 58.51 +- 0.25, {rows[3*10**4][1]:.3f} against 72.60 +- 0.40; '
        f'runs {rows[10**4][2]:.4f} against 7.308, {rows[3*10**4][2]:.4f} against 8.234, +- 0.01')


# ---------------------------------------------------------------- E3
def minkowski(x):
    """?(x) for a fraction x in (0, 1), by the series over its partial quotients (apart from the fold)."""
    q = quotients(x.numerator, x.denominator)[1:]
    tot, s, sign = F(0), 0, 1
    for aj in q:
        s += aj
        tot += sign * F(1, 2 ** s)
        sign = -sign
    return 2 * tot


print('\nE3. Minkowski\'s map carries Euclid\'s fold to the doubling (a + b <= 300)')
n3 = bad3 = bad3b = 0
for a in range(1, 300):
    for b in range(1, 301 - a):
        if gcd(a, b) != 1:
            continue
        n3 += 1
        w, _ = word(a, b)
        val = sum(F(bit, 2 ** (i + 1)) for i, bit in enumerate(w)) + F(1, 2 ** (len(w) + 1))
        g = minkowski(F(b, a + b))
        if val != g:
            bad3 += 1
        if a != b:                       # g(E(s)) = 2 g(s) mod 1
            a2, b2 = (a - b, b) if b < a else (a, b - a)
            if minkowski(F(b2, a2 + b2)) != (2 * g) % 1:
                bad3b += 1
print(f'  fractions {n3:,}; word as 0.b1...bn1 != ?(b/(a + b)): {bad3}; g(E(s)) != 2 g(s) mod 1: {bad3b}')
verdict('E3', bad3 == 0 and bad3b == 0)


# ---------------------------------------------------------------- E4
print('\nE4. Each paint is a fold\'s kept law (200 rational points, in fractions)')
rng = random.Random(20261218)
ys = []
while len(ys) < 200:
    y = F(rng.randint(1, 50), rng.randint(1, 50))
    if y != 1 and y not in ys:
        ys.append(y)
ts = []
while len(ts) < 200:
    t = F(rng.randint(1, 49), 50)
    t = F(t.numerator, t.denominator + rng.randint(0, 40))
    if 0 < t < 1 and t not in ts:
        ts.append(t)

# the doubling: y = D(t) so that both preimages are fractions (1 + y^2 a rational square)
cauchy = lambda s: 1 / (1 + s * s)
bad = 0
for t in ts:
    y = 2 * t / (1 - t * t)
    x1, x2 = t, (1 + t) / (1 - t)
    assert 2 * x1 / (1 - x1 * x1) == y and (x2 * x2 - 1) / (2 * x2) == y
    d1 = 2 * (1 + x1 * x1) / (1 - x1 * x1) ** 2
    d2 = (x2 * x2 + 1) / (2 * x2 * x2)
    bad += cauchy(x1) / d1 + cauchy(x2) / d2 != cauchy(y)
print(f'  the doubling keeps ds/(1 + s^2): failures {bad} of 200')
ok4 = bad == 0

for lam in (F(3), F(2), F(3, 2), F(5, 4), F(9, 8), F(1)):
    c = lam - 1
    rho = (lambda s: 1 / ((s + c) * (1 + c * s)))
    bad = 0
    for y in ys:
        x1, x2 = y / (lam + y), lam * y + 1
        assert lam * x1 / (1 - x1) == y and (x2 - 1) / lam == y and x1 < 1 < x2
        bad += rho(x1) / (lam / (1 - x1) ** 2) + rho(x2) / (1 / lam) != rho(y)
    name = {F(2): '  = ds/(1 + s)^2, the sum\'s paint', F(1): '  = ds/s, Euclid\'s fold, the product\'s paint'}.get(lam, '')
    print(f'  E_lambda at lambda = {str(lam):>4} keeps ds/((s + c)(1 + cs)), c = {str(c):>4}: failures {bad} of 200{name}')
    ok4 = ok4 and bad == 0


def Q(s):
    if s <= F(1, 2):
        return 2 * s
    if s < 1:
        return 1 / (2 * (1 - s))
    return 1 / Q(1 / s)


line = lambda s: F(1) if s < 1 else 1 / (s * s)
bad = 0
for y in ys:
    if y < 1:
        pre = [(y / 2, F(2)), (2 / (2 - y), None)]
    else:
        pre = [(1 - 1 / (2 * y), None), (2 * y, F(1, 2))]
    tot = F(0)
    for x, d in pre:
        assert Q(x) == y
        if d is None:
            d = 1 / (2 * (1 - x) ** 2) if x < 1 else 2 / (x * x)
        tot += line(x) / d
    bad += tot != line(y)
print(f'  the square\'s fold Q keeps the line\'s law (ds below the corner, ds/s^2 above): failures {bad} of 200')
ok4 = ok4 and bad == 0

for pw in (0, 1, 2):
    rho = (lambda s: 1 / s ** pw)
    holds = sum(rho(y / (1 + y)) / (1 + y) ** 2 + rho(y + 1) == rho(y) for y in ys)
    print(f'  Euclid\'s fold and ds/s^{pw}: kept at {holds} of 200 points')
    ok4 = ok4 and holds == (200 if pw == 1 else 0)
verdict('E4', ok4)


# ---------------------------------------------------------------- slots
def children(M):
    p, q, r, u = M
    return (np.concatenate([p + q, p]), np.concatenate([q, p + q]),
            np.concatenate([r + u, r]), np.concatenate([u, r + u]))


ROOT = tuple(np.array([v], dtype=np.int64) for v in (1, 0, 0, 1))     # s = (p t + q)/(r t + u), t = E^n(s)
TWO_PI = 2 / math.pi

# ---------------------------------------------------------------- E5
print('\nE5. With no total the heat drains to the ends: the heat in 1/2 <= s <= 2 after n passes')
M = ROOT
mid_bl, mid_c = [], []
for n in range(0, 21):
    p, q, r, u = (v.astype(np.float64) for v in M)
    mid_bl.append(float(np.sum(3.0 / ((2 * p + q + 2 * r + u) * (p + 2 * q + r + 2 * u)))))
    mid_c.append(float(np.sum(TWO_PI * np.arctan(3.0 / ((2 * r + u) * (r + 2 * u) + (2 * p + q) * (p + 2 * q))))))
    if n < 20:
        M = children(M)
print('   n   from Bayes-Laplace   from the Cauchy   ln2/heat - ln n (BL)')
for n in range(0, 21):
    extra = f'{math.log(2) / mid_bl[n] - math.log(n):10.3f}' if n else '         -'
    print(f'  {n:2d}   {mid_bl[n]:.6f}            {mid_c[n]:.6f}        {extra}')
g1 = TWO_PI * math.atan(0.5); g2 = 1 - g1
target = TWO_PI * math.atan(0.75)
dbl = []
for n in range(0, 13):
    j = np.arange(2 ** n, dtype=np.float64)
    s1 = np.tan(math.pi / 2 * (j + g1) / 2 ** n); s2 = np.tan(math.pi / 2 * (j + g2) / 2 ** n)
    dbl.append(float(np.sum(s2 / (1 + s2) - s1 / (1 + s1))))
print(f'  the doubling from Bayes-Laplace, n = 0, 1, 2, 4, 8, 12: '
      + ', '.join(f'{dbl[n]:.8f}' for n in (0, 1, 2, 4, 8, 12)) + f'   (the Cauchy\'s {target:.8f})')
falls = all(x > y for x, y in zip(mid_bl, mid_bl[1:])) and all(x > y for x, y in zip(mid_c, mid_c[1:]))
hand = abs(mid_bl[0] - 1 / 3) < 1e-9 and abs(mid_bl[1] - 0.3000) < 5e-5 and abs(mid_bl[2] - 0.2786) < 5e-5
band = 0.11 <= mid_bl[20] <= 0.22 and 0.11 <= mid_c[20] <= 0.22 and abs(mid_bl[20] - mid_c[20]) <= 0.02
verdict('E5', falls and hand and band and abs(dbl[12] - target) < 1e-5,
        f'falls at every pass: {falls}; hand values: {hand}; at n = 20 {mid_bl[20]:.4f} and {mid_c[20]:.4f} in '
        f'[0.11, 0.22], apart {abs(mid_bl[20] - mid_c[20]):.4f}; the doubling off by {abs(dbl[12] - target):.1e}')

# ---------------------------------------------------------------- E6, E7
print('\nE6. Euclid\'s bits under a law with a heat; E7. the slots\' heat  (n to 24; the half below the corner)')
fib = [0, 1]
while len(fib) < 60:
    fib.append(fib[-1] + fib[-2])
M = tuple(np.array([v], dtype=np.int64) for v in (1, 0, 1, 1))        # the slot below the corner: s = t/(1 + t)
H_bl, H_c, lo, hi, n_lo, n_hi = [0.0], [0.0], {}, {}, {}, {}
for n in range(1, 25):
    p, q, r, u = M
    m_bl = 1.0 / ((p + r).astype(np.float64) * (q + u).astype(np.float64))
    dot = u * r + q * p                                               # a1 a2 + b1 b2
    m_c = TWO_PI * np.arctan(1.0 / dot.astype(np.float64))
    assert abs(m_bl.sum() - 0.5) < 1e-9 and abs(m_c.sum() - 0.5) < 1e-9
    H_bl.append(float(-2 * np.sum(m_bl * np.log2(m_bl))))
    H_c.append(float(-2 * np.sum(m_c * np.log2(m_c))))
    lo[n], hi[n] = int(dot.min()), int(dot.max())
    n_lo[n], n_hi[n] = int((dot == lo[n]).sum()), int((dot == hi[n]).sum())
    if n < 24:
        M = children(M)
    del m_bl, m_c, dot
dH_bl = [H_bl[n] - H_bl[n - 1] for n in range(1, 25)]
dH_c = [H_c[n] - H_c[n - 1] for n in range(1, 25)]
print('   n   bit n holds (BL)  (Cauchy)   shortfall n - H_n (BL)  (Cauchy)   (BL) x ln n   least dot  greatest dot  F_2n')
for n in range(1, 25):
    print(f'  {n:2d}     {dH_bl[n-1]:.6f}      {dH_c[n-1]:.6f}        {n - H_bl[n]:8.4f}          {n - H_c[n]:8.4f}'
          f'      {dH_bl[n-1] * math.log(n):7.4f}  {lo[n]:8d}  {hi[n]:12d}  {fib[2 * n]:12d}')
print(f'  asymptote for (bit n holds) x ln n: pi^2/(6 ln 2) = {math.pi ** 2 / (6 * math.log(2)):.4f} (reported, not a kill)')
falls6 = all(x > y for x, y in zip(dH_bl, dH_bl[1:])) and all(x > y for x, y in zip(dH_c, dH_c[1:]))
hand6 = (abs(dH_bl[0] - 1) < 1e-9 and abs(dH_c[0] - 1) < 1e-9 and abs(dH_bl[1] - 0.918296) < 1e-4
         and abs(dH_bl[2] - 0.864502) < 1e-4 and abs(dH_c[1] - 0.9763) < 1e-4 and abs(dH_c[2] - 0.9189) < 1e-4)
band6 = 0.40 <= dH_bl[23] <= 0.75 and 4 <= 24 - H_bl[24] <= 10
above = all(dH_c[n - 1] > dH_bl[n - 1] for n in range(2, 25))
near = all(abs(dH_c[n - 1] - dH_bl[n - 1]) <= 0.1 for n in range(6, 25))
verdict('E6', falls6 and hand6 and band6 and above and near,
        f'falls: {falls6}; hand values: {hand6}; bit 24 holds {dH_bl[23]:.4f} in [0.40, 0.75], shortfall '
        f'{24 - H_bl[24]:.3f} in [4, 10]; the Cauchy\'s above: {above}, within 0.1 from n = 6: {near} '
        f'(largest gap {max(abs(dH_c[n-1] - dH_bl[n-1]) for n in range(6, 25)):.4f})')

# the doubling's own slots under Bayes-Laplace, for the contrast
for n in (8, 12, 16):
    j = np.arange(2 ** n + 1, dtype=np.float64)
    g = j / 2 ** n
    x = np.empty_like(g); s = np.tan(math.pi / 2 * g[:-1]); x[:-1] = s / (1 + s); x[-1] = 1.0
    m = np.diff(x)
    print(f'  the doubling\'s 2^{n} slots under Bayes-Laplace: shortfall {n + float(np.sum(m * np.log2(m))):.5f} bits, '
          f'greatest over least heat {m.max() / m.min():.5f}')
    if n == 12:
        factor12 = m.max() / m.min()
ok7 = all(lo[n] == n and hi[n] == fib[2 * n] and n_lo[n] == 1 and n_hi[n] == 1 for n in range(2, 25))
# the alternating word's slot, made apart from the search
alt_ok = True
for n in range(2, 25):
    pm, qm, rm, um = 1, 0, 0, 1
    for i in range(n):
        if i % 2 == 0:
            pm, qm, rm, um = pm + qm, qm, rm + um, um
        else:
            pm, qm, rm, um = pm, pm + qm, rm, rm + um
    alt_ok = alt_ok and um * rm + qm * pm == fib[2 * n]
print(f'  least dot = n with one slot (the end slot, heat (2/pi) arctan(1/n)): '
      f'{all(lo[n] == n and n_lo[n] == 1 for n in range(2, 25))}; greatest = F_2n with one slot: '
      f'{all(hi[n] == fib[2 * n] and n_hi[n] == 1 for n in range(2, 25))}; that slot the alternating word\'s: {alt_ok}')
print(f'  at n = 24 the end slot holds {TWO_PI * math.atan(1 / 24):.5f} of the heat, the alternating '
      f'{TWO_PI * math.atan(1 / fib[48]):.3e}: {fib[48] / 24:.3e} to 1')
verdict('E7', ok7 and alt_ok and 1.9 < factor12 <= 2.0, f'the doubling\'s factor at 2^12 slots {factor12:.5f}')

# ---------------------------------------------------------------- E8
print('\nE8. Along the family the bit a pass goes as the total comes')


def total_q(c):
    pts = sorted({mpf(0), c, mp.sqrt(c), mpf(1) / 2, mpf(1)})
    return 2 * quad(lambda s: 1 / ((s + c) * (1 + c * s)), pts)


def I(c):
    pts = sorted({mpf(0), c, mp.sqrt(c), mpf(1) / 2, mpf(1)})
    return quad(lambda s: -2 * mlog(1 - s) / ((s + c) * (1 + c * s)), pts)


total = lambda c: mpf(1) if c == 1 else 2 * mlog(1 / c) / (1 - c * c)
ok8 = True
for c in (mpf(1) / 2, mpf(1) / 4, mpf(1) / 16):
    d = abs(total_q(c) - total(c))
    print(f'  total at c = {mp.nstr(c, 5):>7}: closed form {mp.nstr(total(c), 22)}, quadrature off by {mp.nstr(d, 3)}')
    ok8 = ok8 and d < mpf(10) ** -20
h1 = I(mpf(1)) / total(mpf(1))
print(f'  h(1) = {mp.nstr(h1, 25)}; ln 2 = {mp.nstr(mlog(2), 25)}; off by {mp.nstr(abs(h1 - mlog(2)), 3)}')
ok8 = ok8 and abs(h1 - mlog(2)) < mpf(10) ** -20
hs = [(c, I(c) / total(c)) for c in (mpf(1), mpf(1) / 2, mpf(1) / 4, mpf(1) / 8, mpf(1) / 16)]
print('  h(c) in bits at c = 1, 1/2, 1/4, 1/8, 1/16: ' + ', '.join(mp.nstr(h / mlog(2), 8) for _, h in hs))
ok8 = ok8 and all(x[1] > y[1] for x, y in zip(hs, hs[1:]))
for k, tol in ((10, mpf('0.02')), (20, mpf(10) ** -4), (40, mpf(10) ** -8)):
    c = mpf(2) ** -k
    ratio = I(c) / total(c) * mlog(1 / c) / (mpi ** 2 / 6)
    print(f'  c = 2^-{k}: I(c) = {mp.nstr(I(c), 15)} (pi^2/3 = {mp.nstr(mpi ** 2 / 3, 15)}); '
          f'h ln(1/c)/(pi^2/6) = 1 {"+" if ratio >= 1 else "-"} {mp.nstr(abs(ratio - 1), 3)}  (tolerance {mp.nstr(tol, 2)})')
    ok8 = ok8 and abs(ratio - 1) <= tol
verdict('E8', ok8)

print(f'\nKilled: {", ".join(KILLED) if KILLED else "none"}.   {time.time() - T0:.0f} s')
