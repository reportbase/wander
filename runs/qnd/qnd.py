#!/usr/bin/env python3
"""QND run 1, the exact part (plans/qnd-plan.md, X1 to X5).

    python3 runs/qnd/qnd.py > runs/qnd/run1.txt

X1 to X4 in 40 digits (mpmath) or by enumerating every record; X5 by enumerating the counts at each pivot in
float64. The slots' chances are written in the writer's chart (angles), as the plan's model states them.
"""
import itertools, math, random, sys
import numpy as np
from mpmath import mp, mpf, sqrt, cos, pi, log

mp.dps = 40
K = 8
kills = []
def verdict(name, ok, note=''):
    print('  %s: %s %s' % (name, 'held' if ok else 'KILLED', note))
    if not ok: kills.append(name)

def H2(p):
    p = mpf(p)
    if p <= 0 or p >= 1: return mpf(0)
    return -(p * log(p, 2) + (1 - p) * log(1 - p, 2))

def chance(n, j, c, pivots=4):
    """first outcome's chance for slot n at pivot j: 1/2 + (c/2) cos(n pi/4 - j pi/4)"""
    return mpf(1) / 2 + mpf(c) / 2 * cos((n - j) * pi / 4)

def bc(p, q):
    return sqrt(p * q) + sqrt((1 - p) * (1 - q))

# ---------------------------------------------------------------- X1
print('X1  a read holds a slope\'s size and not its side (full contrast)')
random.seed(11)
worst = mpf(0); worst_low = mpf(0); same_gap = mpf(0); mir_gap = mpf(0)
def rnd():
    return mpf(random.randint(1, 400)) / random.randint(1, 400)
for kind in ('same side', 'opposite sides', 'mirrored'):
    for _ in range(200):
        a = rnd(); b = rnd()
        if kind == 'opposite sides': b = -b
        if kind == 'mirrored': b = -a
        p = 1 / (1 + a * a); q = 1 / (1 + b * b)
        o = bc(p, q)
        f1 = (1 + abs(a) * abs(b)) / sqrt((1 + a * a) * (1 + b * b))
        t = (abs(a) - abs(b)) / (1 + abs(a) * abs(b)); f2 = 1 / sqrt(1 + t * t)
        own = abs(1 + a * b) / sqrt((1 + a * a) * (1 + b * b))        # the two states' own overlap h
        worst = max(worst, abs(o - f1), abs(o - f2))
        worst_low = max(worst_low, own - o)
        if kind == 'same side': same_gap = max(same_gap, abs(o - own))
        if kind == 'mirrored': mir_gap = max(mir_gap, abs(o - 1))
print('  600 pairs: largest gap from the formula %s; the read\'s overlap under the pair\'s own h by at most %s'
      % (mp.nstr(worst, 3), mp.nstr(worst_low, 3)))
print('  same side: the read\'s overlap is the pair\'s own h to %s; mirrored: it is 1 to %s'
      % (mp.nstr(same_gap, 3), mp.nstr(mir_gap, 3)))
verdict('X1', worst < mpf(10) ** -30 and worst_low < mpf(10) ** -30)

# ---------------------------------------------------------------- X2
print('\nX2  eight slots; one pivot and four')
p1 = [chance(n, 0, 1) for n in range(K)]
classes = []
for n in range(K):
    for cl in classes:
        if abs(p1[cl[0]] - p1[n]) < mpf(10) ** -30: cl.append(n); break
    else: classes.append([n])
print('  one pivot: classes', classes)
mir = max(abs(bc(p1[n], p1[K - n]) - 1) for n in (1, 2, 3))
print('  mirrored pairs at overlap 1 to', mp.nstr(mir, 3))
def bits_one_pivot(R):
    # slot flat; the record is the count k of R reads
    from mpmath import binomial
    tot = mpf(0)
    Pk = [sum(binomial(R, k) * p ** k * (1 - p) ** (R - k) for p in p1) / K for k in range(R + 1)]
    Hk = -sum(x * log(x, 2) for x in Pk if x > 0)
    Hc = mpf(0)
    for p in p1:
        for k in range(R + 1):
            x = binomial(R, k) * p ** k * (1 - p) ** (R - k)
            if x > 0: Hc -= x * log(x, 2) / K
    return Hk - Hc
b1 = [bits_one_pivot(R) for R in (4, 16, 64)]
print('  one pivot, flat paint: the record holds %s bits at 4, 16 and 64 reads (log2 5 = %s)'
      % (', '.join(mp.nstr(x, 6) for x in b1), mp.nstr(log(5, 2), 6)))
ok2 = len(classes) == 5 and mir < mpf(10) ** -30 and all(x < log(5, 2) for x in b1)
geo = {}
allunder = True
for n in range(K):
    for m in range(n + 1, K):
        g = mpf(1)
        for j in range(4): g *= bc(chance(n, j, 1), chance(m, j, 1))
        g = g ** (mpf(1) / 4)
        geo[(n, m)] = g
        if not g < 1 - mpf(10) ** -30: allunder = False
nb = [[bc(chance(n, j, 1), chance((n + 1) % K, j, 1)) for j in range(4)] for n in range(K)]
nbmin = min(min(r) for r in nb); nbmax = max(max(r) for r in nb)
print('  four pivots: all 28 pairs under 1: %s; neighbours at each pivot between %s and %s (cos(pi/8) = %s)'
      % (allunder, mp.nstr(nbmin, 12), mp.nstr(nbmax, 12), mp.nstr(cos(pi / 8), 12)))
print('  overlap a read, slots 1 to 4 apart: ' + ', '.join(mp.nstr(geo[(0, d)], 6) for d in (1, 2, 3, 4)))
ok2 = ok2 and allunder and abs(nbmin - cos(pi / 8)) < mpf(10) ** -30 and abs(nbmax - cos(pi / 8)) < mpf(10) ** -30
verdict('X2', ok2)

# ---------------------------------------------------------------- X3
print('\nX3  two routes, one weight (no writes by the stream)')
def poisson_folded(lam):
    w = [mpf(0)] * K
    for m in range(0, 80): w[m % K] += mp.e ** (-mpf(lam)) * mpf(lam) ** m / mp.factorial(m)
    s = sum(w); return [x / s for x in w]
paints = {'flat': [mpf(1) / K] * K, 'Poisson 3.8 folded': poisson_folded('3.8'),
          '1 to 8': [mpf(n + 1) / 36 for n in range(K)]}
worst3 = mpf(0)
for name, w in paints.items():
    for c in ('1', '0.8', '0.5'):
        P = [[chance(n, j, c) for n in range(K)] for j in range(4)]
        # the record started from the paint; walk the tree of records, carrying the unnormalized joint
        level = [list(w)]
        for r in range(12):
            j = r % 4; nxt = []
            for v in level:
                nxt.append([v[n] * P[j][n] for n in range(K)])
                nxt.append([v[n] * (1 - P[j][n]) for n in range(K)])
            level = nxt
            # sum over records of P(record) * share_n = sum over records of joint_n: must be w_n
            for n in range(K):
                tot = mpf(0)
                for v in level:
                    s = sum(v)
                    if s > 0: tot += s * (v[n] / s)
                worst3 = max(worst3, abs(tot - w[n]))
print('  enumeration, R = 1 to 12, three paints, three contrasts: the averaged share is the paint to', mp.nstr(worst3, 3))
rng = np.random.default_rng(3)
N, R, c = 100000, 200, 0.8
w = np.array([float(x) for x in paints['Poisson 3.8 folded']])
n = rng.choice(K, size=N, p=w)
lp = np.zeros((N, K))
for r in range(R):
    j = r % 4
    p = 0.5 + 0.5 * c * np.cos((np.arange(K) - j) * math.pi / 4)
    d = rng.random(N) < p[n]
    lp += np.where(d[:, None], np.log(p)[None, :], np.log1p(-p)[None, :])
kept = lp.argmax(axis=1)
share = np.array([(kept == k).mean() for k in range(K)])
se = np.sqrt(w * (1 - w) / N)
z = (share - w) / se
print('  simulation, 100,000 sequences of 200 reads at c = 0.8, record from a flat start:')
print('    paint  ' + ' '.join('%.4f' % x for x in w))
print('    kept   ' + ' '.join('%.4f' % x for x in share))
print('    in standard errors ' + ' '.join('%+.2f' % x for x in z) + '; kept slot is the stream\'s in %.4f' % (kept == n).mean())
verdict('X3', worst3 < mpf(10) ** -30 and np.all(np.abs(z) < 4))

# ---------------------------------------------------------------- X4
print('\nX4  the bits a read holds (flat paint, mean over the pivot cycle)')
def bits_one(c):
    I = mpf(0)
    for j in range(4):
        ps = [chance(n, j, c) for n in range(K)]
        I += (H2(sum(ps) / K) - sum(H2(p) for p in ps) / K) / 4
    return I
def bits_cycle(c):
    # four reads, one at each pivot: 16 records
    Hrec = mpf(0); Hc = mpf(0)
    P = [[chance(n, j, c) for n in range(K)] for j in range(4)]
    for rec in itertools.product((0, 1), repeat=4):
        pn = []
        for n in range(K):
            x = mpf(1)
            for j in range(4): x *= P[j][n] if rec[j] else 1 - P[j][n]
            pn.append(x)
        pr = sum(pn) / K
        if pr > 0: Hrec -= pr * log(pr, 2)
        for x in pn:
            if x > 0: Hc -= x * log(x, 2) / K
    return Hrec - Hc
ok4 = True
for c, want in (('1', '0.4496'), ('0.8', '0.2553'), ('0.5', '0.0933')):
    b = bits_one(c); cy = bits_cycle(c)
    print('  c = %s: one read %s bits (plan: %s); 3 bits need at least %s reads; a cycle of four holds %s, four times one read %s'
          % (c, mp.nstr(b, 6), want, mp.nstr(3 / b, 4), mp.nstr(cy, 6), mp.nstr(4 * b, 6)))
    ok4 = ok4 and abs(b - mpf(want)) < mpf('0.00005') and cy < 4 * b
small = mpf(1) / 64
r = bits_one(small) / small ** 2; lim = 1 / (4 * log(2))
print('  c = 1/64: bits/c^2 = %s; 1/(4 ln 2) = %s; off by %s' % (mp.nstr(r, 8), mp.nstr(lim, 8), mp.nstr(abs(r / lim - 1), 3)))
ok4 = ok4 and abs(r / lim - 1) < mpf('0.001')
verdict('X4', ok4)

# ---------------------------------------------------------------- X5
print('\nX5  the cost of a write (flat paint; the kept slot wrong, by enumeration over the counts at each pivot)')
from math import lgamma
def perr(R, c):
    r4 = R // 4
    ks = np.arange(r4 + 1)
    p = np.clip(0.5 + 0.5 * c * np.cos((np.arange(K)[:, None] - np.arange(4)[None, :]) * math.pi / 4), 0.0, 1.0)  # slot x pivot
    lb = np.array([lgamma(r4 + 1) - lgamma(k + 1) - lgamma(r4 - k + 1) for k in ks])
    with np.errstate(divide='ignore', invalid='ignore'):
        lpk = np.where(p[:, :, None] > 0, ks[None, None, :] * np.log(np.where(p > 0, p, 1.0))[:, :, None], np.where(ks[None, None, :] == 0, 0.0, -np.inf)) \
            + np.where(p[:, :, None] < 1, (r4 - ks)[None, None, :] * np.log(np.where(p < 1, 1 - p, 1.0))[:, :, None], np.where((r4 - ks)[None, None, :] == 0, 0.0, -np.inf))
    # lpk[n, j, k]: log likelihood (without the binomial) of count k at pivot j for slot n
    G = np.meshgrid(ks, ks, ks, ks, indexing='ij')
    L = np.stack([lpk[n, 0][G[0]] + lpk[n, 1][G[1]] + lpk[n, 2][G[2]] + lpk[n, 3][G[3]] for n in range(K)], axis=0)
    logB = lb[G[0]] + lb[G[1]] + lb[G[2]] + lb[G[3]]
    mx = L.max(axis=0)
    ties = (L == mx[None]).sum(axis=0)
    err = 0.0
    for n in range(K):
        prob = np.exp(L[n] + logB)                        # chance of this count vector when the slot is n
        right = np.where(L[n] == mx, 1.0 / ties, 0.0)      # ties shared evenly
        err += (prob * (1 - right)).sum() / K
    return err
ok5 = True
for c, band in ((1.0, 0.15), (0.8, 0.25), (0.5, None)):
    rho = 1.0
    for j in range(4):
        p = 0.5 + 0.5 * c * math.cos((0 - j) * math.pi / 4); q = 0.5 + 0.5 * c * math.cos((1 - j) * math.pi / 4)
        rho *= math.sqrt(max(p * q, 0)) + math.sqrt(max((1 - p) * (1 - q), 0))
    rho **= 0.25
    P40, P80, P120 = perr(40, c), perr(80, c), perr(120, c)
    slope = math.log(P80 / P120) / 40
    off = slope / (-math.log(rho)) - 1
    print('  c = %.1f: rho = %.5f, -ln rho = %.5f; wrong at 40, 80, 120 reads: %.4g, %.4g, %.4g; ln(P(80)/P(120))/40 = %.5f, %+.1f%% from -ln rho%s'
          % (c, rho, -math.log(rho), P40, P80, P120, slope, 100 * off, '' if band else ' (reported only)'))
    if band: ok5 = ok5 and abs(off) < band
verdict('X5', ok5)

print('\nKilled:', ', '.join(kills) if kills else 'none')
