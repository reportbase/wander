"""MBY: the moving byte (plans/mby-plan.md; predictions committed first, 2be2639).
A cycle holds n bits, a kept slot of width 2^-n of the equal-heat share u. Each act the stream moves by a Gaussian step
of spread sigma in u; the cycle reads it one bit finer about the kept middle (its own count); after a hold a credit d
rises by J(2^n)/(1 - J(2^n)), after a miss it falls by 1, and the cycle holds rint(d) bits, adding one (a read at K = 2
inside the kept slot) or dropping its finest, one an act. Six drifts, five seeds, thirty runs side by side; 4,000,000
acts, the last 2,000,000 settled; every bit's writing and dropping kept.
Run: python3 -I runs/mby/mby.py | diff - runs/mby/run1.txt  (a few minutes)."""
import numpy as np
ACTS = 4000000; CH = 20000; SEEDS = 5; NB = 40
J = lambda K: 1 - np.sinc(1 / (2 * K)) ** 2
SIGS = [1e-2, 1e-3, 1e-4, 1e-5, 6.23e-6, 1e-6]
nstar = lambda s: -0.25 * np.log2(6) - 0.5 * np.log2(s)
sig = np.repeat(np.array(SIGS), SEEDS); R = sig.size; rows = np.arange(R)
rng = np.random.default_rng(1)
u = rng.uniform(0, 1, R); n = np.zeros(R, np.int64); b = np.zeros(R, np.int64); d = np.zeros(R)
wt = np.zeros((R, NB), np.int64); life = np.zeros((R, NB)); cnt = np.zeros((R, NB))
sn = np.zeros(R); sm = np.zeros(R); sJ = np.zeros(R); agree = 0; half = ACTS // 2
for c0 in range(0, ACTS, CH):
    dr = rng.standard_normal((CH, R)) * sig
    for i in range(CH):
        t = c0 + i
        u = (u + dr[i]) % 1
        n2 = 2.0 ** n
        truth = np.floor(u * n2) == b
        mid = (b + 0.5) / n2; s2 = np.floor(((u - mid) % 1) * 2 * n2)
        hold = (s2 == 0) | (s2 == 2 * n2 - 1)
        agree += int(np.sum(hold == truth))
        jn = J(n2)
        if t >= half: sn += n; sm += ~hold; sJ += jn
        d = np.where(hold, d + jn / (1 - jn), np.maximum(d - 1, 0.0))
        add = hold & (np.rint(d) > n); drop = ~hold
        if add.any():
            r = rows[add]; wt[r, n[r] + 1] = t
        if drop.any():
            r = rows[drop]
            if t >= half: life[r, n[r]] += t - wt[r, n[r]]; cnt[r, n[r]] += 1
        bit = np.floor(u * 2 * n2).astype(np.int64) & 1
        b = np.where(add, 2 * b + bit, np.where(drop, b // 2, b)); n = n + add - drop
rs = lambda x: x.reshape(len(SIGS), SEEDS)
depth = rs(sn / half); mr = rs(sm / sJ)
print("MBY: the moving byte; bits held by the cycle's own count at its own J (five seeds a drift)")
print("sigma     n* (law)  | mean bits held by seed                 mean   found - n* | misses / J")
D = []
for k, s in enumerate(SIGS):
    m = depth[k].mean(); D.append(m)
    print(f"{s:<9.2e} {nstar(s):6.2f}    | " + " ".join(f"{x:6.3f}" for x in depth[k]) + f"  {m:6.3f}  {m - nstar(s):+6.3f}    | {mr[k].mean():.3f}")
slope = np.polyfit(np.log2(SIGS), D, 1)[0]
print(f"\nslope of mean bits held against log2 sigma: {slope:.4f} (law -0.5)")
L = life.reshape(len(SIGS), SEEDS, NB).sum(1); C = cnt.reshape(len(SIGS), SEEDS, NB).sum(1)
print("\nmean lifetime of each bit, from its writing to its dropping (settled half; drops counted)")
for k, s in enumerate(SIGS):
    cells = [f"bit {j}: {L[k, j] / C[k, j]:9.0f} ({int(C[k, j])})" for j in range(1, NB) if C[k, j] >= 20][:6]
    print(f"{s:<9.2e} " + "  ".join(cells))
k3 = SIGS.index(1e-3); lt = [L[k3, j] / C[k3, j] for j in (1, 2, 3)]
r12, r23 = lt[0] / lt[1], lt[1] / lt[2]
print(f"\nat sigma 1e-3: bit 1 / bit 2 {r12:.3f}, bit 2 / bit 3 {r23:.3f} (four predicted)")
print(f"the cycle's own count against the stream's address: {agree} of {ACTS * R} acts agree")
v = {}
v['Y1'] = all(-0.5 <= D[k] - nstar(s) <= 0.25 for k, s in enumerate(SIGS))
v['Y2'] = abs(slope + 0.5) <= 0.05
v['Y3'] = agree == ACTS * R
v['Y4'] = abs(r12 / 4 - 1) <= 0.25 and abs(r23 / 4 - 1) <= 0.25
print("verdict: " + ", ".join(f"{k} {'held' if x else 'killed'}" for k, x in v.items()))
