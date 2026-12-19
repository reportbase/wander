#!/usr/bin/env python3
"""UNQ run 1: only the Cauchy keeps the two routes together (plans/unq-plan.md; predictions committed first).

  Q1  the handover's two preimages, the far middle, and the exchange: sympy identities with r^2 = 1 + y^2 imposed.
  Q2  the edge form is rigid: edges forced by preimages from the K = 2 face equal the page's recursion (mpmath, 120
      digits, K = 4 ... 1024), and no power face with sigma != 1 is carried at K = 8.
  Q3  the handover's address A(s) = sum of b_k 2^-k, b_k the sign of h^(k-1)(s), equals 1/2 + arctan(s)/pi
      (380 bits, 10,000 random rationals; the arctangent is the check's, never the definition's).
  Q4  for each face and K = 4 ... 4096: a misplaced middle <=> route B's grouping differs from route A's <=> (K <= 64)
      a three-slot paint parts the page's two routes; dense random paints at K <= 256 where nothing is misplaced.
  Q5  the first K at which each face parts, against K* and 2K* from the plan's table; the chord at 32.

Needs sympy and mpmath. Run: python3 runs/unq/unq.py > runs/unq/run1.txt
"""
import sys, time, random, itertools
from fractions import Fraction as Fr
import sympy as sp
import mpmath as mpm
from mpmath import mpf

T0 = time.time()
def say(*a): print(*a); sys.stdout.flush()
verdict = {}

# ── Q1 ───────────────────────────────────────────────────────────────────────────────────────────────────────────
say('Q1. The two preimages, the far middle and the exchange (sympy, r^2 = 1 + y^2 imposed)')
y, r, x, s = sp.symbols('y r x s')
def hs(t): return (t - 1 / t) / 2
def red(e):
    num = sp.numer(sp.together(e))
    return sp.expand(sp.rem(sp.expand(num), r**2 - 1 - y**2, r))
checks = {
    'h(y + r) - y   (the positive preimage, the page\'s far middle mid(y, inf) = y + r_y)': red(hs(y + r) - y),
    'h(y - r) - y   (the negative preimage)': red(hs(y - r) - y),
    '(y - r)(y + r) + 1   (the two preimages are x and -1/x)': red((y - r) * (y + r) + 1),
    'h(-1/x) - h(x)': sp.simplify(hs(-1 / x) - hs(x)),
    'h(1/s) + h(s)   (the exchange, up to sign)': sp.simplify(hs(1 / s) + hs(s)),
}
ok1 = True
for k, v in checks.items():
    say(f'  {k}: {v}'); ok1 &= (v == 0)
verdict['Q1'] = ok1

# ── the page's face, and the address ───────────────────────────────────────────────────────────────────────────
mpm.mp.dps = 120
INF = mpm.inf
def stage(K):                                   # the page's recursion: positive half, E[0..K], edges even, middles odd
    E = [None] * (K + 1); R = [None] * (K + 1); E[0] = mpf(0); R[0] = mpf(1); E[K] = INF
    st = K
    while st > 1:
        for a_ in range(0, K, st):
            b_ = a_ + st; c_ = a_ + st // 2
            m = mpf(1) if c_ == K // 2 else (E[a_] + R[a_] if E[b_] == INF else (E[a_] * R[b_] + E[b_] * R[a_]) / (R[a_] + R[b_]))
            E[c_] = m; R[c_] = mpm.sqrt(1 + m * m)
        st //= 2
    return E

# ── Q2 ───────────────────────────────────────────────────────────────────────────────────────────────────────────
say('\nQ2. The edge form is rigid')
def pre_pos(v):
    if v == -INF: return mpf(0)
    if v == INF: return INF
    return v + mpm.sqrt(1 + v * v)
e = [mpf(0), INF]                               # K = 2: the positive edges 0 and inf (home and the horizon)
worst = mpf(0); K = 2
while K < 1024:
    T = [-e[K // 2 - i] for i in range(K // 2)] + [e[i - K // 2] for i in range(K // 2, K + 1)]   # two-sided edges
    e = [pre_pos(v) for v in T]                 # the 2K face's positive edges, forced
    K *= 2
    E = stage(K)
    for m in range(K // 2 + 1):
        a_, b_ = e[m], E[2 * m]
        if a_ == INF or b_ == INF:
            if a_ != b_: worst = INF
            continue
        worst = max(worst, abs(a_ - b_) / max(1, abs(b_)))
say(f'  forced edges against the page\'s recursion, K = 4 ... 1024: largest relative deviation {mpm.nstr(worst, 3)}')
SIGMAS = []
for m in range(1, 8): SIGMAS += [1 + Fr(1, 2**m), 1 - Fr(1, 2**m)]
carried = []
top = 1 + mpm.sqrt(2)
for sg in SIGMAS:
    v = top ** (mpf(sg.numerator) / sg.denominator)
    d = (v - 1 / v) / 2 - 1
    if abs(d) < mpf(10) ** -100: carried.append(sg)
say(f'  power faces carried at K = 8 (h((sqrt2 + 1)^sigma) = 1): {carried if carried else "none"} of {len(SIGMAS)}; '
    f'e.g. sigma = 1.5 gives h = {mpm.nstr(((top**1.5) - 1/(top**1.5))/2, 8)}')
verdict['Q2'] = worst <= mpf(10) ** -100 and not carried

# ── Q3 ───────────────────────────────────────────────────────────────────────────────────────────────────────────
say('\nQ3. The address A(s) from 380 sign bits against 1/2 + arctan(s)/pi')
mpm.mp.dps = 260
rng = random.Random(19122026)
worst3 = mpf(0); NB = 380
for i in range(10000):
    u = rng.uniform(-5, 5); den = 10**12
    q = Fr(round(10**u * den), den) * (1 if rng.random() < 0.5 else -1)
    t = mpf(q.numerator) / q.denominator
    A = mpf(0); w = mpf(1)
    z = t
    for k in range(NB):
        w /= 2
        if z > 0: A += w
        z = (z - 1 / z) / 2
    worst3 = max(worst3, abs(A - (mpf(1) / 2 + mpm.atan(t) / mpm.pi)))
say(f'  10,000 points over ten decades, both signs: largest |A - (1/2 + arctan/pi)| = {mpm.nstr(worst3, 3)} '
    f'(2^-360 = {mpm.nstr(mpf(2)**-360, 3)})')
verdict['Q3'] = worst3 <= mpf(2) ** -360

# ── Q4 and Q5 ──────────────────────────────────────────────────────────────────────────────────────────────────
mpm.mp.dps = 120
say('\nQ4, Q5. The faces: misplaced middles, groupings, paints, and the first K at which the routes part')
KMAX = 4096
def middles(face, K):
    h = K // 2
    if face == 'chord':
        pos = [mpf(2 * q + 1) / (K - 2 * q - 1) for q in range(h)]
    else:
        E = STAGES[K]
        pos = [E[2 * q + 1] for q in range(h)]
        if face != 'cauchy':
            sg = mpf(face.numerator) / face.denominator
            pos = [p ** sg for p in pos]
    return [-pos[h - 1 - j] for j in range(h)] + pos        # slot j = 0 ... K - 1 from the left horizon
STAGES = {}
K = 4
while K <= KMAX: STAGES[K] = stage(K); K *= 2

def bits(v, nb):                                # the handover's address: the signs of v, h(v), h(h(v)), ...
    out = 0
    for _ in range(nb):
        out = 2 * out + (1 if v > 0 else 0)
        v = (v - 1 / v) / 2
    return out

def tip(held):                                  # route A, as the page: the beams tip at once
    K = len(held); S = [0.0] * (2 * K); down = [0] * K
    for j in range(K): S[K + j] = held[j]
    for i in range(K - 1, 0, -1):
        S[i] = S[2 * i] + S[2 * i + 1]; down[i] = 1 if S[2 * i + 1] > S[2 * i] else 0
    i = 1
    while i < K: i = 2 * i + down[i]
    return i - K
def routeB(held, addr, nb):                     # route B, as the page: reads at K = 2, the kept handed over (the signs precomputed)
    nodes = [(j, held[j]) for j in range(len(held))]; k = 0
    while len(nodes) > 1 and k < nb:
        sh = nb - 1 - k
        a = sum(v for j, v in nodes if not (addr[j] >> sh) & 1); b = sum(v for j, v in nodes if (addr[j] >> sh) & 1)
        bit = 1 if b > a else 0
        nodes = [(j, v) for j, v in nodes if ((addr[j] >> sh) & 1) == bit]; k += 1
    return nodes[0][0]
def clusters(keys, nb):
    out = set()
    for l in range(1, nb):
        g = {}
        for j, kk in enumerate(keys): g.setdefault(kk >> (nb - l), []).append(j)
        for v in g.values():
            if len(v) >= 2: out.add(frozenset(v))
    return out

def sparse_pick(items, keyf, nb):               # either route on a paint held in a few slots (the empty ones change nothing)
    k = 0
    while len(items) > 1 and k < nb:
        sh = nb - 1 - k
        a = sum(v for j, v in items if not (keyf(j) >> sh) & 1); b = sum(v for j, v in items if (keyf(j) >> sh) & 1)
        bit = 1 if b > a else 0
        items = [(j, v) for j, v in items if ((keyf(j) >> sh) & 1) == bit]; k += 1
    return items[0][0]

PLAN_KSTAR = {Fr(3, 2): 16, Fr(1, 2): 8, Fr(5, 4): 32, Fr(3, 4): 32, Fr(9, 8): 64, Fr(7, 8): 64, Fr(17, 16): 128,
              Fr(15, 16): 128, Fr(33, 32): 256, Fr(31, 32): 256, Fr(65, 64): 512, Fr(63, 64): 512, Fr(129, 128): 1024,
              Fr(127, 128): 1024}
faces = ['cauchy', 'chord'] + SIGMAS
ok4 = True; ok5 = True; rows = []
W = (0.40, 0.33, 0.27)
for face in faces:
    first = None; line = []
    K = 4
    while K <= KMAX:
        n = K.bit_length() - 1; nb = n + 30
        mids = middles(face, K)
        addr = [bits(v, nb) for v in mids]
        mis = [j for j in range(K) if addr[j] >> 30 != j]
        c1 = bool(mis)
        idx = [j << 30 for j in range(K)]       # route A's keys, the slot's own bits (then zeros)
        c2 = clusters(addr, nb) != clusters(idx, nb)
        c3 = None
        if K <= 64:
            c3 = False
            def paints():
                if mis:                         # a misplaced middle's slot, with any two others
                    for a_ in mis:
                        for b_, c_ in itertools.combinations([j for j in range(K) if j != a_], 2): yield (a_, b_, c_)
                else:                           # nothing misplaced: every three-slot paint
                    yield from itertools.combinations(range(K), 3)
            for t3 in paints():
                for ws in sorted(set(itertools.permutations(W))):
                    items = list(zip(t3, ws))
                    if sparse_pick(items, lambda j: idx[j], nb) != sparse_pick(items, lambda j: addr[j], nb):
                        held = [0.0] * K
                        for j, v in items: held[j] = v
                        ta, tb = tip(held), routeB(held, addr, nb)       # the witness, on the page's own routes
                        if ta != tb: c3 = (items, ta, tb); break
                if c3: break
        dense_bad = 0
        if not mis and K <= 256:
            rr = random.Random(K * 7919 + 13)
            for _ in range(2000):
                held = [rr.random() for _ in range(K)]
                if tip(held) != routeB(held, addr, nb): dense_bad += 1
        agree = (c1 == c2) and (c3 is None or bool(c3) == c1) and dense_bad == 0
        ok4 &= agree
        if face == 'cauchy' and c1: ok4 = False
        if c1 and first is None: first = K
        line.append(f'K={K}: {len(mis)} misplaced' + ('' if c3 is None else (', witness' if c3 else ', no witness'))
                    + ('' if agree else ' DISAGREE'))
        K *= 2
    name = face if isinstance(face, str) else f'sigma={float(face):g}'
    if face == 'cauchy':
        exp = 'never'; good = first is None
    elif face == 'chord':
        exp = '32'; good = first == 32
    else:
        ks = PLAN_KSTAR[face]; exp = f'{ks} or {2 * ks}'; good = first in (ks, 2 * ks)
        if first is not None and first < ks: good = False
    ok5 &= good
    say(f'  {name}: first parts at K = {first}; predicted {exp}: {"held" if good else "KILLED"}')
    say('     ' + '; '.join(line))
verdict['Q4'] = ok4; verdict['Q5'] = ok5

say(f'\nverdict: ' + ', '.join(f'{k} {"held" if v else "killed"}' for k, v in verdict.items()) + f'; {time.time() - T0:.0f} s')
