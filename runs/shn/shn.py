"""SHN: a shock through the nest (plans/shn-plan.md).

nested-levels.html's found panel (FKP), carried to Python. Part 1 checks the carrying: mulberry32 and foundAct as the
page has them, run as the page's found() for two of FKP run 1's settings, against run 1's printed values. Part 2 is the
test: the same act, vectorised over many seeds with numpy's generator, settled for T0 acts, then every level's K set to 2
at once (the shock), and followed for T1 acts. It prints, per nest and mode, each level's settled log2 K, the acts until
the seeds' mean log2 K comes within 0.15 of it, the parts' overshoot, the criterion's path, and the whole's miss rate in
windows after the shock; and the same from the composition law's mean field (plans/shn-plan.md, worked first).

Usage: python3 -I runs/shn/shn.py
"""
import math, numpy as np
PI = math.pi

# ── Part 1: the page's engine, as written ──
def wrap(t):
    t = math.fmod(t + PI / 2, PI)
    if t < 0: t += PI
    return t - PI / 2
def slot(t, K): return min(K - 1, math.floor((wrap(t) + PI / 2) / (PI / K)))
def lump(t, K): return -PI / 2 + (slot(t, K) + 0.5) * PI / K
def imul(a, b): return ((a & 0xFFFFFFFF) * (b & 0xFFFFFFFF)) & 0xFFFFFFFF
def rng(seed):
    s = [seed & 0xFFFFFFFF]
    def r():
        s[0] = (s[0] + 0x6D2B79F5) & 0xFFFFFFFF; t = s[0]
        t = imul(t ^ (t >> 15), t | 1)
        t ^= (t + imul(t ^ (t >> 7), t | 61)) & 0xFFFFFFFF
        return ((t ^ (t >> 14)) & 0xFFFFFFFF) / 4294967296
    return r
LKMAX, LQMIN, LQMAX = 20, math.log2(0.005), math.log2(0.5)
def jsround(x): return math.floor(x + 0.5)
def foundKs(lK): return [max(2, jsround(2.0 ** l)) for l in lK]
def foundAct(S, R):
    shape, Ks = S['shape'], foundKs(S['lK']); qL = 2.0 ** S['lq'] if S['mode'] == 'whole' else S['q']
    n = 1
    for m in shape: n *= m
    tr = []; ap = []
    for i in range(n): u = (R() - 0.5) * PI; tr.append(u); ap.append(u)
    up = 0.25; down = 0.25 * qL / (1 - qL)
    for L, m in enumerate(shape):
        K = Ks[L]; Kab = Ks[L + 1] if L + 1 < len(shape) else S['Ktop']; t2 = []; a2 = []; miss = 0; groups = 0
        for i in range(0, len(tr), m):
            st2 = sa = sc = 0.0
            for j in range(m): st2 += tr[i + j]; sa += lump(ap[i + j], K); sc += ap[i + j]
            if slot(sa, Kab) != slot(sc, Kab): miss += 1
            groups += 1; t2.append(wrap(st2)); a2.append(wrap(sa))
        S['lK'][L] = min(LKMAX, max(1, S['lK'][L] + (miss * up - (groups - miss) * down) / groups))
        tr = t2; ap = a2
    wmiss = slot(tr[0], S['Ktop']) != slot(ap[0], S['Ktop'])
    if S['mode'] == 'whole': S['lq'] = min(LQMAX, max(LQMIN, S['lq'] + (-0.1 if wmiss else 0.1 * S['q'] / (1 - S['q']))))
    return wmiss, Ks
def found(shape, Ktop, q, mode, acts, seed):
    S = {'shape': shape, 'Ktop': Ktop, 'q': q, 'mode': mode, 'lK': [1.0] * len(shape), 'lq': math.log2(q)}
    R = rng(seed); h = acts // 2; sK = [0.0] * len(shape); sq = 0.0; w = 0
    for t in range(acts):
        qh = S['lq']; miss, Ks = foundAct(S, R)
        if t >= h:
            for L, k in enumerate(Ks): sK[L] += math.log2(k)
            sq += qh; w += miss
    return [2 ** (s / (acts - h)) for s in sK], (2 ** (sq / (acts - h)) if mode == 'whole' else q), w / (acts - h)

def part1():
    print("Part 1: the page's found() carried to Python, against FKP run 1 (40,000 acts, seeds 1000s + depth)")
    for shape, ref in (([4, 4], '[74.5, 25.3] 0.1614 0.200'), ([2, 2, 2, 2], '[226.4, 103.5, 46.6, 20.1] 0.1508 0.200')):
        rs = [found(shape, 8, 0.2, 'whole', 40000, 1000 * s + len(shape)) for s in (1, 2, 3, 4, 5)]
        Ks = [2 ** (sum(math.log2(r[0][L]) for r in rs) / 5) for L in range(len(shape))]
        qh = 2 ** (sum(math.log2(r[1]) for r in rs) / 5); mi = sum(r[2] for r in rs) / 5
        got = '[' + ', '.join(f'{k:.1f}' for k in Ks) + f'] {qh:.4f} {mi:.3f}'
        print(f"  {'x'.join(map(str, shape))} whole held: {got}  run 1: {ref}  same: {got == ref}")

# ── Part 2: the shock, vectorised over seeds ──
def lumpv(t, K): return -PI / 2 + (slotv(t, K) + 0.5) * PI / K
def wrapv(t): return np.mod(t + PI / 2, PI) - PI / 2
def slotv(t, K): return np.minimum(K - 1, np.floor((wrapv(t) + PI / 2) / (PI / K)))
def shock(shape, q, mode, seeds, T0, T1, Ktop=8, seed=1):
    G = np.random.default_rng(seed); D = len(shape); n = int(np.prod(shape))
    lK = np.ones((seeds, D)); lq = np.full(seeds, math.log2(q))
    rec_lK = np.zeros((T0 + T1, D)); rec_lq = np.zeros(T0 + T1); rec_w = np.zeros(T0 + T1)
    for t in range(T0 + T1):
        if t == T0: lK[:] = 1.0
        Ks = np.maximum(2, np.floor(2.0 ** lK + 0.5)); qL = 2.0 ** lq if mode == 'whole' else np.full(seeds, q)
        down = 0.25 * qL / (1 - qL)
        tr = (G.random((seeds, n)) - 0.5) * PI; ap = tr.copy()
        for L, m in enumerate(shape):
            K = Ks[:, L:L + 1]; Kab = Ks[:, L + 1:L + 2] if L + 1 < D else np.full((seeds, 1), Ktop)
            g = tr.shape[1] // m
            st2 = tr.reshape(seeds, g, m).sum(2); sa = lumpv(ap, K).reshape(seeds, g, m).sum(2); sc = ap.reshape(seeds, g, m).sum(2)
            mf = (slotv(sa, Kab) != slotv(sc, Kab)).mean(1)
            lK[:, L] = np.clip(lK[:, L] + mf * 0.25 - (1 - mf) * down, 1, LKMAX)
            tr = wrapv(st2); ap = wrapv(sa)
        wm = (slotv(tr[:, 0], Ktop) != slotv(ap[:, 0], Ktop))
        if mode == 'whole': lq = np.clip(lq + np.where(wm, -0.1, 0.1 * q / (1 - q)), LQMIN, LQMAX)
        rec_lK[t] = lK.mean(0); rec_lq[t] = lq.mean(); rec_w[t] = wm.mean()
    return rec_lK, rec_lq, rec_w

# ── the composition law's mean field (worked first, plans/shn-plan.md) ──
MF = np.random.default_rng(7); UM = {m: np.abs((MF.random((400000, m)) - 0.5).sum(1)) for m in (2, 4)}; ZM = np.abs(MF.standard_normal(400000))
def meanfield(shape, q, mode, T0, T1, Ktop=8):
    D = len(shape); lK = [1.0] * D; lq = math.log2(q); NL = [int(np.prod(shape[L:])) for L in range(D)]
    rec_lK = np.zeros((T0 + T1, D)); rec_lq = np.zeros(T0 + T1); rec_w = np.zeros(T0 + T1)
    for t in range(T0 + T1):
        if t == T0: lK = [1.0] * D
        Ks = [max(2, math.floor(2 ** l + 0.5)) for l in lK]; qL = 2 ** lq if mode == 'whole' else q; down = 0.25 * qL / (1 - qL)
        for L in range(D):
            Kab = Ks[L + 1] if L + 1 < D else Ktop; p = float(np.minimum(1, UM[shape[L]] * Kab / Ks[L]).mean())
            lK[L] = min(LKMAX, max(1, lK[L] + p * 0.25 - (1 - p) * down))
        w = float(np.minimum(1, ZM * math.sqrt(sum(NL[L] / Ks[L] ** 2 / 12 for L in range(D))) * Ktop).mean())
        if mode == 'whole': lq = min(LQMAX, max(LQMIN, lq - 0.1 * w + 0.1 * q / (1 - q) * (1 - w)))
        rec_lK[t] = lK; rec_lq[t] = lq; rec_w[t] = w
    return rec_lK, rec_lq, rec_w

WIN = ((0, 100), (100, 300), (300, 1000), (1000, 3000), (3000, 6000))
def measures(rec_lK, rec_lq, rec_w, T0, T1):
    pre = rec_lK[T0 - 2000:T0].mean(0); qpre = rec_lq[T0 - 2000:T0].mean(); wpre = rec_w[T0 - 2000:T0].mean()
    after = rec_lK[T0:]
    T90 = [next((t for t in range(T1) if abs(after[t, L] - pre[L]) <= 0.15), None) for L in range(after.shape[1])]
    over = float((after[:, 0] - pre[0]).max()); tover = int((after[:, 0] - pre[0]).argmax())
    lq = rec_lq[T0:]; qmin = float(lq.min())
    qback = next((t for t in range(T1) if np.all(np.abs(lq[t:t + 300] - qpre) <= 0.15) and t + 300 <= T1), None)
    pback = next((t for t in range(T1) if np.all(np.abs(after[t:t + 300, 0] - pre[0]) <= 0.15) and t + 300 <= T1), None)
    wins = [float(rec_w[T0 + a:T0 + b].mean()) for a, b in WIN if T0 + b <= T0 + T1]
    return pre, 2 ** qpre, wpre, T90, over, tover, qmin, qback, pback, wins

NESTS = ([4, 4], [4, 4, 4], [2, 2, 2, 2], [2] * 6, [2] * 8)
def part2(SEEDS=400, T0=8000, T1=6000):
    print(f"Part 2: the shock; q 0.2, the whole's K 8; {SEEDS} seeds; settled {T0} acts, then every level's K set to 2, followed {T1}")
    print("  T90: acts until the mean log2 K is within 0.15 of its settled value, parts first; over: the parts' highest mean log2 K above settled (at act)")
    print("  back: acts until the mean stays within 0.15 for 300 acts (parts' log2 K; the criterion's log2 q_h); whole missed in acts " + ', '.join(f'{a}-{b}' for a, b in WIN))
    R = {}
    for shape in NESTS:
        for mode in ('level', 'whole'):
            for kind in ('law', 'run'):
                rec = meanfield(shape, 0.2, mode, T0, T1) if kind == 'law' else shock(shape, 0.2, mode, SEEDS, T0, T1, seed=17 + len(shape))
                pre, qh, wpre, T90, over, tover, qmin, qback, pback, wins = measures(*rec, T0, T1)
                R[(tuple(shape), mode, kind)] = (T90, over, qback, pback, wins, wpre)
                s = (f"  {'x'.join(map(str, shape)):11s} {mode:5s} {kind}: settled log2 K [{', '.join(f'{x:.2f}' for x in pre)}] whole {wpre:.3f}"
                     f"; T90 [{', '.join(str(x) for x in T90)}]; parts over {over:+.2f} (act {tover}), back {pback}")
                if mode == 'whole': s += f"; q_h {qh:.4f}, lowest {2 ** qmin:.4f}, back {qback}"
                print(s + "; whole missed " + ' '.join(f'{x:.3f}' for x in wins))
    return R

def verdicts(R):
    D = [len(s) for s in NESTS]; get = lambda s, mode, kind: R[(tuple(s), mode, kind)]
    lv = [get(s, 'level', 'run') for s in NESTS]; lvl = [get(s, 'level', 'law') for s in NESTS]
    wh = [get(s, 'whole', 'run') for s in NESTS]; whl = [get(s, 'whole', 'law') for s in NESTS]
    Tp = [r[0][0] for r in lv]; i4, i8, i2 = D.index(4), D.index(8), D.index(2)
    # S1: own limit, a level adds a fixed time: the parts' T90 at depth 8 over depth 4 between 1.4 and 2.5 (law 1.76)
    r1 = Tp[i8] / Tp[i4] if Tp[i8] and Tp[i4] else float('nan'); s1 = 1.4 <= r1 <= 2.5
    # S2: own limit: every level's T90 within 40% of the law's
    s2 = all(a is not None and b and abs(a - b) <= 0.4 * b for r, l in zip(lv, lvl) for a, b in zip(r[0], l[0]))
    # S3: handed: the parts overshoot their settled log2 K by more than 1 at every nest, depth 8 by more than twice depth 2
    s3 = all(r[1] > 1 for r in wh) and wh[i8][1] > 2 * wh[i2][1]
    # S4: handed: the whole misses over acts 100-300 under 0.15 at depth 3 and deeper, under 0.2 at depth 2
    s4 = all(r[4][1] < (0.2 if d == 2 else 0.15) for r, d in zip(wh, D))
    # S5: handed: the parts come back more than twice as late as to their own limit, and the criterion within 40% of the law's
    s5 = all(w[3] is not None and l[3] is not None and w[3] > 2 * l[3] for w, l in zip(wh, lv)) and \
        all(w[2] is not None and l[2] and abs(w[2] - l[2]) <= 0.4 * l[2] for w, l in zip(wh, whl))
    print(f"  own limit: parts' T90 depth 8 over depth 4 {r1:.2f}; top's T90 by depth " + ', '.join(f'{d}: {r[0][-1]}' for d, r in zip(D, lv)))
    print("  handed: parts' overshoot by depth " + ', '.join(f'{d}: {r[1]:+.2f}' for d, r in zip(D, wh)) +
          "; parts back, handed over own limit " + ', '.join(f'{d}: {w[3] / l[3]:.2f}' if w[3] and l[3] else f'{d}: none' for d, w, l in zip(D, wh, lv)))
    print('  ' + ' '.join(f"S{i + 1} {'held' if v else 'killed'}" for i, v in enumerate((s1, s2, s3, s4, s5))))

if __name__ == '__main__':
    part1(); R = part2(); verdicts(R)
