"""CFK run 1: a cycle finding its own K (plans/cfk-plan.md; predictions committed first, dcbf0c8).
Each act a new whole of m parts: each turn kept at the parts' K (its slot's middle), the kept turns composed, the whole
kept at Kw; the cycle reads the whole again at 2Kw about the kept middle, the pivot an edge, and counts a hold when the
leftover lies in a slot by home. It moves its K by that count alone: a staircase in quarter bits (2^(1/4)), one step
finer after a miss and 1/r of a step coarser after a hold (r = 4: a fifth; r = 9: a tenth). The K found: the geometric
mean of the K used over the last 2,000 of 4,000 acts, the mean over five seeds. The angle is the writer's (R1697).
Run: python3 -I runs/cfk/cfk.py | diff - runs/cfk/run1.txt  (a few seconds)."""
import numpy as np
TAU = 2 * np.pi; ACTS = 4000; STEP = 0.25                 # bits a step
def act(rng, m, Kp, Kw):
    t = rng.uniform(-np.pi / 3, np.pi / 3, m); h0 = rng.uniform(0, TAU)
    wp = TAU / Kp; true = h0 + t.sum(); comp = h0 + (np.round(t / wp) * wp).sum()
    w = TAU / Kw; j = np.floor((comp % TAU) / w); piv = (j + 0.5) * w
    s2 = np.floor(((true - piv) % TAU) / (w / 2)); own = s2 == 0 or s2 == 2 * Kw - 1     # the cycle's own count
    real = np.floor((true % TAU) / w) == j                                               # the true slot
    return own, real
def staircase(m, Kw, Kp, r, move, seed):
    rng = np.random.default_rng(seed); lk = np.log2(Kp if move == 'parts' else Kw); used = []; agree = 0
    for n in range(ACTS):
        K = max(2, int(round(2 ** lk)))
        own, real = act(rng, m, K, Kw) if move == 'parts' else act(rng, m, Kp, K)
        agree += own == real
        if move == 'parts': lk += -STEP / r if own else STEP            # finer parts after a miss
        else: lk += STEP / r if own else -STEP                           # a finer whole after a hold
        lk = max(1.0, lk); used.append(np.log2(K))
    return 2 ** np.mean(used[ACTS // 2:]), agree
SEEDS = range(5); out = {}; agreeAll = 0; total = 0
print("CFK run 1: K found by a cycle's own count (geometric mean, last 2,000 of 4,000 acts, mean of five seeds)")
print("\nthe parts' K moved; found / (sqrt(m) Kw), against 1.16 (a fifth) and 2.3 (a tenth)")
for r, name in ((4, 'a fifth'), (9, 'a tenth')):
    for Kw in (8, 16):
        row = []
        for m in (4, 16, 64, 256):
            ks = []
            for s in SEEDS:
                k, a = staircase(m, Kw, 8, r, 'parts', 100 * m + Kw + s + 7 * r); ks.append(k); agreeAll += a; total += ACTS
            out[(r, Kw, m)] = np.mean(ks); row.append(f"m {m:<4} K {out[(r, Kw, m)]:7.1f}  c {out[(r, Kw, m)] / (np.sqrt(m) * Kw):.3f}")
        print(f"  {name:8} Kw {Kw:<3} " + " | ".join(row))
print("\nslope of log K against log m (m 4 to 256):", ", ".join(
    f"{name} Kw {Kw}: {np.polyfit(np.log([4, 16, 64, 256]), np.log([out[(r, Kw, m)] for m in (4, 16, 64, 256)]), 1)[0]:.3f}"
    for r, name in ((4, 'a fifth'), (9, 'a tenth')) for Kw in (8, 16)))
print("\nthe whole's K moved, the parts' fixed at 64, a fifth; found against 64 / (1.16 sqrt(m))")
f4 = {}
for m in (4, 16, 64):
    ks = []
    for s in SEEDS:
        k, a = staircase(m, 8, 64, 4, 'whole', 900 + m + s); ks.append(k); agreeAll += a; total += ACTS
    f4[m] = np.mean(ks); print(f"  m {m:<3} Kw found {f4[m]:6.2f}   64 / (1.16 sqrt(m)) {64 / (1.16 * np.sqrt(m)):6.2f}   ratio {f4[m] / (64 / (1.16 * np.sqrt(m))):.3f}")
v = {}
v['F1'] = all(abs(out[(4, Kw, m)] / (1.16 * np.sqrt(m) * Kw) - 1) <= 0.10 for Kw in (8, 16) for m in (4, 16, 64, 256))
v['F2'] = all(0.45 <= np.polyfit(np.log([4, 16, 64, 256]), np.log([out[(4, Kw, m)] for m in (4, 16, 64, 256)]), 1)[0] <= 0.55 for Kw in (8, 16))
v['F3'] = all(abs(out[(9, Kw, m)] / (np.sqrt(m) * Kw) / 2.3 - 1) <= 0.15 for Kw in (8, 16) for m in (4, 16, 64, 256))
v['F4'] = all(abs(f4[m] / (64 / (1.16 * np.sqrt(m))) - 1) <= 0.15 for m in (4, 16, 64))
v['F5'] = agreeAll == total
print(f"\nthe cycle's own count against the true slot: {agreeAll} of {total} acts agree")
print("verdict: " + ", ".join(f"{k} {'held' if x else 'killed'}" for k, x in v.items()))
