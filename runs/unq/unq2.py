#!/usr/bin/env python3
"""UNQ run 2: the corrected criterion (plans/unq-plan.md, run 2's prediction committed first).

Run 1's Q4 was killed: a middle may stray into its sibling's slot without parting the routes, since route B reads on
until a pair is separated. Run 2 tests U4': the routes agree at K for every paint exactly when every middle j lies in the
Cauchy slot floor(j/2) of the K/2 face ("in its pair").

  R1  for each face and K = 4 ... 4096: a middle out of its pair <=> route B's grouping differs from route A's <=>
      (K <= 64) a three-slot paint parts the page's two routes; dense random paints at K <= 256 where none is out.
  R2  twelve new power faces: the first K with a middle out of its pair is K* or 2K*, never before K*.
  R3  the Cauchy face: nothing out of its pair, nothing misplaced, K up to 4096.
  R4  run 1's faces under the corrected criterion (a consistency check, values known from run 1).

The face, the address and the two routes are run 1's code, unchanged. Needs mpmath. Run: python3 runs/unq/unq2.py > runs/unq/run2.txt
"""
import sys, time, random, itertools
from fractions import Fraction as Fr
import mpmath as mpm
from mpmath import mpf

T0 = time.time()
def say(*a): print(*a); sys.stdout.flush()
verdict = {}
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

# ── Q4 and Q5 ──────────────────────────────────────────────────────────────────────────────────────────────────
mpm.mp.dps = 120
say('R1 to R4. The faces: middles out of their pairs, groupings, paints, and the first K at which the routes part')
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

RUN1_FIRST = {'chord': 32, Fr(3, 2): 16, Fr(1, 2): 16, Fr(5, 4): 32, Fr(3, 4): 32, Fr(9, 8): 64, Fr(7, 8): 64,
              Fr(17, 16): 128, Fr(15, 16): 128, Fr(33, 32): 256, Fr(31, 32): 256, Fr(65, 64): 512, Fr(63, 64): 512,
              Fr(129, 128): 1024, Fr(127, 128): 1024}
NEW_KSTAR = {Fr(11, 8): 16, Fr(5, 8): 16, Fr(19, 16): 32, Fr(13, 16): 32, Fr(35, 32): 64, Fr(29, 32): 64,
             Fr(67, 64): 128, Fr(61, 64): 128, Fr(131, 128): 256, Fr(125, 128): 256, Fr(259, 256): 512, Fr(253, 256): 512}
SIGMAS = []
for m in range(1, 8): SIGMAS += [1 + Fr(1, 2**m), 1 - Fr(1, 2**m)]
faces = ['cauchy'] + list(NEW_KSTAR) + ['chord'] + SIGMAS
ok1 = True; ok2 = True; ok3 = True; ok4 = True
W = (0.40, 0.33, 0.27)
for face in faces:
    first = None; line = []
    K = 4
    while K <= KMAX:
        n = K.bit_length() - 1; nb = n + 30
        mids = middles(face, K)
        addr = [bits(v, nb) for v in mids]
        mis = [j for j in range(K) if addr[j] >> 30 != j]
        out = [j for j in range(K) if addr[j] >> 31 != j >> 1]
        c1 = bool(out)
        idx = [j << 30 for j in range(K)]
        c2 = clusters(addr, nb) != clusters(idx, nb)
        c3 = None
        if K <= 64:
            c3 = False
            def paints():
                if out:
                    for a_ in out:
                        for b_, c_ in itertools.combinations([j for j in range(K) if j != a_], 2): yield (a_, b_, c_)
                else:
                    yield from itertools.combinations(range(K), 3)
            for t3 in paints():
                for ws in sorted(set(itertools.permutations(W))):
                    items = list(zip(t3, ws))
                    if sparse_pick(items, lambda j: idx[j], nb) != sparse_pick(items, lambda j: addr[j], nb):
                        held = [0.0] * K
                        for j, v in items: held[j] = v
                        if tip(held) != routeB(held, addr, nb): c3 = True; break
                if c3: break
        dense_bad = 0
        if not out and K <= 256:
            rr = random.Random(K * 7919 + 13)
            for _ in range(2000):
                held = [rr.random() for _ in range(K)]
                if tip(held) != routeB(held, addr, nb): dense_bad += 1
        agree = (c1 == c2) and (c3 is None or c3 == c1) and dense_bad == 0
        ok1 &= agree
        if face == 'cauchy' and (out or mis): ok3 = False
        if c1 and first is None: first = K
        line.append(f'K={K}: {len(out)} out of pair ({len(mis)} misplaced)' + ('' if c3 is None else (', parts' if c3 else ', no parting'))
                    + ('' if agree else ' DISAGREE'))
        K *= 2
    name = face if isinstance(face, str) else f'sigma={face}'
    if face == 'cauchy':
        exp = 'never'; good = first is None; ok3 &= good
    elif face in NEW_KSTAR:
        ks = NEW_KSTAR[face]; exp = f'{ks} or {2 * ks} (R2)'; good = first in (ks, 2 * ks); ok2 &= good
    else:
        exp = f'{RUN1_FIRST[face]} (R4, from run 1)'; good = first == RUN1_FIRST[face]; ok4 &= good
    say(f'  {name}: first parts at K = {first}; expected {exp}: {"held" if good else "KILLED"}')
    say('     ' + '; '.join(line))
verdict['R1'] = ok1; verdict['R2'] = ok2; verdict['R3'] = ok3; verdict['R4'] = ok4
say(f'\nverdict: ' + ', '.join(f'{k} {"held" if v else "killed"}' for k, v in verdict.items()) + f'; {time.time() - T0:.0f} s')
