"""NTS run 3: the crossing (plans/nts-plan.md; predictions committed first, feb5b0a).
ln a = -L/2, ln b = L/2, L an Ornstein-Uhlenbeck walk about 0 (the nexus a = b), step sL, settled spread 1, drawn at the
start from its settled law. RTM's moved-pivot cycle reads u = (2/pi) atan(e^L). The law's depth n*(sL sech(L)/pi) act by
act from the stream alone; both binned by |L| and side. The count is checked exactly: the pivot is a dyadic held exactly
in a float (asserted), and the slot's edges p -/+ 2^-(n+1) are compared with u as floats, which is exact. The control
(crossings of L = 1 or -1) and the nexus-as-edge line were added after the first run, which they leave otherwise unchanged.
4,000,000 acts, the first tenth burned. Run: python3 -I runs/nts/nts3.py | diff - runs/nts/run3.txt  (a few minutes)."""
import numpy as np
ACTS = 4000000; CH = 20000; SEEDS = 10; BURN = ACTS // 10
J = lambda K: 1 - np.sinc(1 / (2 * K)) ** 2
circ = lambda x: (x + 0.5) % 1 - 0.5
nstar = lambda s: -0.25 * np.log2(6) - 0.5 * np.log2(s)
LO, HI = np.sqrt(0.25 - 2 / np.pi ** 2), np.sqrt(1 / 12)
EDGES = np.array([0, 0.25, 0.5, 1, 1.5, 2, 3, np.inf]); NB = len(EDGES) - 1
SL = [1e-2, 3e-3, 1e-3]; sl = np.repeat(SL, SEEDS); R = sl.size
rng = np.random.default_rng(3); kap = sl ** 2 / 2
L = rng.standard_normal(R); n = np.zeros(R, np.int64); p = np.full(R, 0.5); d = np.zeros(R)
NBIN = R * 2 * NB
acc = {k: np.zeros(NBIN) for k in ('cnt', 'n', 'law', 'e2h', 'nh')}
agree = 0; cross = np.zeros(R); xmiss = np.zeros(R); xcnt = np.zeros(R); ymiss = np.zeros(R); ycnt = np.zeros(R); nxa = np.zeros(R); nxe = np.zeros(R); xme = np.zeros(R); miss = np.zeros(R); setl = 0
rows = np.arange(R)
for c0 in range(0, ACTS, CH):
    z = rng.standard_normal((CH, R))
    bn = np.zeros((CH, R), np.int64); nn = np.zeros((CH, R)); lw = np.zeros((CH, R)); e2h = np.zeros((CH, R)); hh = np.zeros((CH, R))
    for i in range(CH):
        t = c0 + i; Lold = L; L = L - kap * L + sl * z[i]
        u = (2 / np.pi) * np.arctan(np.exp(L)); n2 = 2.0 ** n; w = 1 / n2; half = w / 2
        s2 = np.floor(((u - p) % 1) * 2 * n2); hold = (s2 == 0) | (s2 == 2 * n2 - 1)
        lo = (p - half) % 1; hi = (p + half) % 1
        truth = (n == 0) | np.where(lo < hi, (u >= lo) & (u < hi), (u >= lo) | (u < hi))
        agree += int(np.sum(hold == truth))
        e = circ(u - p)
        if t >= BURN:
            setl += 1; xs = np.sign(L) != np.sign(Lold); cross += xs; xcnt += xs; xmiss += xs & ~hold; miss += ~hold
            ed = (lo == 0.5) | (hi == 0.5); nb = np.abs(L) < 0.25; nxa += nb; nxe += nb & ed; xme += xs & ~hold & ed
            ys = (np.sign(L - 1) != np.sign(Lold - 1)) | (np.sign(L + 1) != np.sign(Lold + 1)); ycnt += ys; ymiss += ys & ~hold
            side = (L >= 0).astype(np.int64); b = np.searchsorted(EDGES, np.abs(L), side='right') - 1
            bn[i] = (rows * 2 + side) * NB + b; nn[i] = n; lw[i] = nstar(sl * (1 / np.cosh(L)) / np.pi)
            e2h[i] = np.where(hold, e ** 2 / w ** 2, 0.0); hh[i] = hold
        else:
            bn[i] = -1
        jn = J(n2)
        d = np.where(hold, d + jn / (1 - jn), np.maximum(d - 1, 0.0))
        add = hold & (np.rint(d) > n); drop = ~hold
        p = np.where(add, (p + np.where(e >= 0, 1.0, -1.0) * w / 4) % 1, p)
        n = n + add - drop
    assert np.all(p * 2.0 ** 50 == np.floor(p * 2.0 ** 50))
    m = bn.ravel() >= 0; ix = bn.ravel()[m]
    for k, v in (('cnt', np.ones_like(nn)), ('n', nn), ('law', lw), ('e2h', e2h), ('nh', hh)):
        acc[k] += np.bincount(ix, v.ravel()[m], minlength=NBIN)
A = {k: v.reshape(len(SL), SEEDS, 2, NB).sum(1) for k, v in acc.items()}  # step, side, bin
names = [f"{EDGES[b]:g}-{EDGES[b + 1]:g}" for b in range(NB)]
print("NTS run 3: the crossing; RTM's moved-pivot cycle on the share u = (2/pi) atan(b/a), ln(b/a) a walk held about the nexus")
print("depth - law by |ln(b/a)|, below the nexus (a > b) / above it (b > a); in brackets the law's mean depth, both sides pooled")
V = dict(X1=True, X2=True, X3=True, X4=agree == ACTS * R)
for j, s in enumerate(SL):
    print(f"step {s:g}: " + "  ".join(
        f"{names[b]} {A['n'][j, 0, b] / A['cnt'][j, 0, b] - A['law'][j, 0, b] / A['cnt'][j, 0, b]:+.3f}/"
        f"{A['n'][j, 1, b] / A['cnt'][j, 1, b] - A['law'][j, 1, b] / A['cnt'][j, 1, b]:+.3f}"
        f" ({A['law'][j, :, b].sum() / A['cnt'][j, :, b].sum():.3f})" for b in range(NB) if A['cnt'][j, :, b].min() > 0))
    for sd in (0, 1):
        for b in range(NB - 1):
            off = A['n'][j, sd, b] / A['cnt'][j, sd, b] - A['law'][j, sd, b] / A['cnt'][j, sd, b]
            V['X1'] &= bool(-0.5 <= off <= 0.25)
    dep = lambda b: A['n'][j, :, b].sum() / A['cnt'][j, :, b].sum(); law = lambda b: A['law'][j, :, b].sum() / A['cnt'][j, :, b].sum()
    gap, lgap = dep(4) - dep(0), law(4) - law(0)
    rms = lambda b: np.sqrt(A['e2h'][j, :, b].sum() / A['nh'][j, :, b].sum())
    sh = A['cnt'][j, :, :].sum(0) / A['cnt'][j].sum()
    print(f"  depth at 1.5-2 less at the nexus {gap:+.3f} (law {lgap:+.3f}); rms e/w held: nexus {rms(0):.4f}, 1.5-2 {rms(4):.4f};"
          f" settled acts by bin " + ", ".join(f"{x:.3f}" for x in sh))
    V['X2'] &= bool(gap > 0 and abs(gap - lgap) <= 0.75); V['X3'] &= bool(LO <= rms(0) <= HI and LO <= rms(4) <= HI)
    k = slice(j * SEEDS, (j + 1) * SEEDS)
    print(f"  crossings per seed {cross[k].mean():.0f}; misses in acts that cross {xmiss[k].sum() / xcnt[k].sum():.4f}"
          f" against {miss[k].sum() / (setl * SEEDS):.4f} in all settled acts; control, acts that cross ln(b/a) = 1 or -1:"
          f" {ymiss[k].sum() / ycnt[k].sum():.4f}")
    print(f"  the nexus an edge of the kept slot in {nxe[k].sum() / nxa[k].sum():.3f} of settled acts with |L| < 0.25;"
          f" of the misses in acts that cross it, {xme[k].sum() / max(xmiss[k].sum(), 1):.3f}")
print(f"count agrees with the slot in {agree} of {ACTS * R} acts; the bin past |L| = 3 is reported, not tested")
print("verdict: " + ", ".join(f"{k} {'held' if x else 'killed'}" for k, x in V.items()))
