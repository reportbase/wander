"""NTS run 4: the moved mark (plans/nts-plan.md; predictions committed first, 3421359).
Run 3's streams (ln(b/a) = L an Ornstein-Uhlenbeck walk about the nexus, settled spread 1), read by two of RTM's
moved-pivot cycles side by side, alike but for the pivot's first place: p0 = 1/2 and p0 = u(L = 1) as a float. Crossings
of u through the nexus, u(1) and u(-1); the share of crossing acts missed; whether each point is exactly an edge of the
kept slot; the depth at the nexus against 1.5 < |L| < 2. Counts checked exactly (pivots dyadic over 2^53, asserted).
4,000,000 acts, the first tenth burned. Run: python3 -I runs/nts/nts4.py | diff - runs/nts/run4.txt  (several minutes)."""
import numpy as np
ACTS = 4000000; SEEDS = 10; BURN = ACTS // 10
J = lambda K: 1 - np.sinc(1 / (2 * K)) ** 2
circ = lambda x: (x + 0.5) % 1 - 0.5
nstar = lambda s: -0.25 * np.log2(6) - 0.5 * np.log2(s)
U = lambda x: (2 / np.pi) * np.arctan(np.exp(x))
SL = [1e-2, 3e-3, 1e-3]; R = len(SL) * SEEDS; sl = np.repeat(SL, SEEDS); kap = sl ** 2 / 2
P0 = [0.5, float(U(1.0))]; C = 2 * R; start = np.repeat([0, 1], R)
MK = {'nexus': 0.5, 'L=1': float(U(1.0)), 'L=-1': float(U(-1.0))}
rng = np.random.default_rng(4); L = rng.standard_normal(R)
n = np.zeros(C, np.int64); p = np.array([P0[s] for s in start]); d = np.zeros(C)
agree = 0; xc = {k: np.zeros(C) for k in MK}; xm = {k: np.zeros(C) for k in MK}; miss = np.zeros(C); setl = 0
near = {'nexus': np.zeros(C), 'L=1': np.zeros(C)}; edge = {'nexus': np.zeros(C), 'L=1': np.zeros(C)}
dep = {b: np.zeros(C) for b in ('nx', 'far')}; law = {b: np.zeros(C) for b in ('nx', 'far')}; cnt = {b: np.zeros(C) for b in ('nx', 'far')}
uold = np.tile(U(L), 2)
for t in range(ACTS):
    if t % 100000 == 0: z = rng.standard_normal((100000, R))
    L = L - kap * L + sl * z[t % 100000]
    LL = np.tile(L, 2); u = np.tile(U(L), 2); n2 = 2.0 ** n; w = 1 / n2; half = w / 2
    s2 = np.floor(((u - p) % 1) * 2 * n2); hold = (s2 == 0) | (s2 == 2 * n2 - 1)
    lo = (p - half) % 1; hi = (p + half) % 1
    truth = (n == 0) | np.where(lo < hi, (u >= lo) & (u < hi), (u >= lo) | (u < hi))
    agree += int(np.sum(hold == truth)); e = circ(u - p)
    if t >= BURN:
        setl += 1; miss += ~hold
        for k, m in MK.items():
            x = np.sign(u - m) != np.sign(uold - m); xc[k] += x; xm[k] += x & ~hold
        for k, c in (('nexus', 0.0), ('L=1', 1.0)):
            nb = np.abs(LL - c) < 0.25; near[k] += nb; edge[k] += nb & ((lo == MK[k]) | (hi == MK[k]))
        lw = nstar(np.tile(sl, 2) / np.cosh(LL) / np.pi)
        for b, m in (('nx', np.abs(LL) < 0.25), ('far', (np.abs(LL) >= 1.5) & (np.abs(LL) < 2))):
            dep[b] += np.where(m, n, 0); law[b] += np.where(m, lw, 0.0); cnt[b] += m
    uold = u; jn = J(n2)
    d = np.where(hold, d + jn / (1 - jn), np.maximum(d - 1, 0.0))
    add = hold & (np.rint(d) > n); drop = ~hold
    p = np.where(add, (p + np.where(e >= 0, 1.0, -1.0) * w / 4) % 1, p)
    n = n + add - drop
    if t % 100000 == 99999: assert np.all(p * 2.0 ** 53 == np.floor(p * 2.0 ** 53))
print("NTS run 4: the moved mark; run 3's streams read by two moved-pivot cycles, the pivot starting at 1/2 and at u(L = 1)")
V = dict(Y1=True, Y2=True, Y3=True, Y4=agree == ACTS * C)
for j, s in enumerate(SL):
    print(f"step {s:g}:")
    sh = {}
    for st in (0, 1):
        k = (start == st) & (np.repeat(np.tile(np.arange(len(SL)), 2), SEEDS) == j)
        S = lambda a: a[k].sum()
        sh[st] = {m: S(xm[m]) / S(xc[m]) for m in MK}; eg = {m: S(edge[m]) / S(near[m]) for m in near}
        gap = S(dep['far']) / S(cnt['far']) - S(dep['nx']) / S(cnt['nx']); lgap = S(law['far']) / S(cnt['far']) - S(law['nx']) / S(cnt['nx'])
        print(f"  start {P0[st]:.6f}: crossings missed, nexus {sh[st]['nexus']:.4f}, L=1 {sh[st]['L=1']:.4f}, L=-1 {sh[st]['L=-1']:.4f},"
              f" all acts {S(miss) / (setl * SEEDS):.4f}; crossings per seed {S(xc['nexus']) / SEEDS:.0f}, {S(xc['L=1']) / SEEDS:.0f},"
              f" {S(xc['L=-1']) / SEEDS:.0f}; an exact edge near the nexus {eg['nexus']:.4f}, near L=1 {eg['L=1']:.4f};"
              f" depth at 1.5-2 less at the nexus {gap:+.3f} (law {lgap:+.3f})")
        V['Y3'] &= bool(abs(gap - lgap) <= 0.75)
        if st == 0: V['Y1'] &= bool(eg['nexus'] > 0 and sh[0]['nexus'] > sh[0]['L=-1'])
        else: V['Y1'] &= bool(eg['nexus'] == 0 and eg['L=1'] > 0)
    V['Y2'] &= bool(sh[1]['L=1'] > sh[1]['nexus'] and sh[1]['L=1'] > sh[1]['L=-1'] and sh[0]['nexus'] > sh[0]['L=1'])
print(f"counts agree with the slot in {agree} of {ACTS * C} acts")
print("verdict: " + ", ".join(f"{k} {'held' if x else 'killed'}" for k, x in V.items()))
