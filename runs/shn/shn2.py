"""SHN run 2: why the law runs fast (plans/shn-plan.md, "Run 2").

Three arms on run 1's shock: A, the act as run 1 has it; B, the composition law's miss chance drawn for each group at
that seed's own K's (the spread kept, the grid taken away); D, the act with subtractive dither, each value lumped as
lump(x + d) - d, d even over one place (the act's noise kept, the grid taken away). A tally of arm A's misses against
the law's p at the same K's over acts 0-100 after the shock; and G1, the act at fixed K with every level of 4x4 at 2.

Usage: python3 -I runs/shn/shn2.py
"""
import importlib.util, math, os, re
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('shn', os.path.join(HERE, 'shn.py'))
shn = importlib.util.module_from_spec(spec); spec.loader.exec_module(shn)
PI, LKMAX, LQMIN, LQMAX = shn.PI, shn.LKMAX, shn.LQMIN, shn.LQMAX
slotv, lumpv, wrapv = shn.slotv, shn.lumpv, shn.wrapv

# the composition law's p as a function of K_above/K, and the whole's w of sigma*Ktop, tabulated from shn's own samples
RG = np.exp(np.linspace(math.log(1e-3), math.log(1e3), 4001))
PT = {m: np.array([np.minimum(1, shn.UM[m] * r).mean() for r in RG]) for m in shn.UM}
WT = np.array([np.minimum(1, shn.ZM * r).mean() for r in RG])
def plaw(m, ratio): return np.interp(np.log(ratio), np.log(RG), PT[m])
def wlaw(x): return np.interp(np.log(x), np.log(RG), WT)

def arm(shape, q, mode, seeds, T0, T1, kind, Ktop=8, seed=1, tally=0):
    G = np.random.default_rng(seed); D = len(shape); n = int(np.prod(shape))
    NL = [int(np.prod(shape[L:])) for L in range(D)]
    lK = np.ones((seeds, D)); lq = np.full(seeds, math.log2(q))
    rec_lK = np.zeros((T0 + T1, D)); rec_lq = np.zeros(T0 + T1); rec_w = np.zeros(T0 + T1)
    tal = np.zeros((D, 2))
    for t in range(T0 + T1):
        if t == T0: lK[:] = 1.0
        Ks = np.maximum(2, np.floor(2.0 ** lK + 0.5)); qL = 2.0 ** lq if mode == 'whole' else np.full(seeds, q)
        down = 0.25 * qL / (1 - qL)
        if kind == 'B':
            for L, m in enumerate(shape):
                Kab = Ks[:, L + 1] if L + 1 < D else np.full(seeds, Ktop); g = NL[L] // m
                mf = G.binomial(g, plaw(m, Kab / Ks[:, L])) / g
                lK[:, L] = np.clip(lK[:, L] + mf * 0.25 - (1 - mf) * down, 1, LKMAX)
            sig = np.sqrt(sum(NL[L] / Ks[:, L] ** 2 / 12 for L in range(D)))
            wm = G.random(seeds) < wlaw(sig * Ktop)
        else:
            tr = (G.random((seeds, n)) - 0.5) * PI; ap = tr.copy()
            for L, m in enumerate(shape):
                K = Ks[:, L:L + 1]; Kab = Ks[:, L + 1:L + 2] if L + 1 < D else np.full((seeds, 1), Ktop)
                g = tr.shape[1] // m
                if kind == 'D':
                    d = (G.random(ap.shape) - 0.5) * PI / K; la = lumpv(ap + d, K) - d
                else:
                    la = lumpv(ap, K)
                st2 = tr.reshape(seeds, g, m).sum(2); sa = la.reshape(seeds, g, m).sum(2); sc = ap.reshape(seeds, g, m).sum(2)
                mf = (slotv(sa, Kab) != slotv(sc, Kab)).mean(1)
                if tally and T0 <= t < T0 + tally:
                    tal[L, 0] += (mf * g).sum(); tal[L, 1] += (plaw(m, Kab[:, 0] / K[:, 0]) * g).sum()
                lK[:, L] = np.clip(lK[:, L] + mf * 0.25 - (1 - mf) * down, 1, LKMAX)
                tr = wrapv(st2); ap = wrapv(sa)
            wm = (slotv(tr[:, 0], Ktop) != slotv(ap[:, 0], Ktop))
        if mode == 'whole': lq = np.clip(lq + np.where(wm, -0.1, 0.1 * q / (1 - q)), LQMIN, LQMAX)
        rec_lK[t] = lK.mean(0); rec_lq[t] = lq.mean(); rec_w[t] = wm.mean()
    return (rec_lK, rec_lq, rec_w), tal

def g1(N=400000, seed=5):
    G = np.random.default_rng(seed); K = np.full((N, 1), 2.0)
    tr = (G.random((N, 16)) - 0.5) * PI; ap = tr
    for L in range(2):
        g = ap.shape[1] // 4; sa = lumpv(ap, K).reshape(N, g, 4).sum(2); sc = ap.reshape(N, g, 4).sum(2)
        Kab = K if L == 0 else np.full((N, 1), 8.0)
        miss = (slotv(sa, Kab) != slotv(sc, Kab)).mean(1)
        ap = wrapv(sa)
    vals = np.unique(np.round(wrapv(lumpv((G.random((N, 4)) - 0.5) * PI, np.full((N, 1), 2.0)).sum(1)) / PI, 9))
    return int(miss.sum()), vals

def run1_T90():
    out = {}
    for line in open(os.path.join(HERE, 'run1.txt')):
        m = re.match(r'\s+(\S+)\s+(level|whole) run: .*T90 \[([^\]]*)\]', line)
        if m: out[(m.group(1), m.group(2))] = [None if x.strip() == 'None' else int(x) for x in m.group(3).split(',')]
    return out

def main(SEEDS=400, T0=4000, T1=3000):
    print("Part 1 (G1): the act at fixed K, every level of 4x4 at 2, 400,000 draws")
    c, vals = g1()
    print(f"  the top missed {c} times; the inputs above the parts, in turns of pi: {', '.join(f'{v:g}' for v in vals)}")
    print(f"Part 2: run 1's shock; q 0.2, the whole's K 8; {SEEDS} seeds; settled {T0} acts, followed {T1}; arms A (the act),"
          " B (the law, each seed's noise), D (the act dithered), and the law")
    R1 = run1_T90(); R = {}; TAL = {}
    for shape in shn.NESTS:
        name = 'x'.join(map(str, shape))
        for mode in ('level', 'whole'):
            for kind in ('law', 'A', 'B', 'D'):
                if kind == 'law':
                    rec = shn.meanfield(shape, 0.2, mode, T0, T1)
                else:
                    rec, tal = arm(shape, 0.2, mode, SEEDS, T0, T1, kind, seed=29 + len(shape) + (kind == 'B') * 100 + (kind == 'D') * 200,
                                   tally=100 if (kind == 'A' and mode == 'level') else 0)
                    if kind == 'A' and mode == 'level': TAL[name] = tal
                pre, qh, wpre, T90, over, tover, qmin, qback, pback, wins = shn.measures(*rec, T0, T1)
                R[(name, mode, kind)] = (T90, over, qback, pback, wins)
                s = (f"  {name:11s} {mode:5s} {kind:3s}: settled log2 K [{', '.join(f'{x:.2f}' for x in pre)}] whole {wpre:.3f}"
                     f"; T90 [{', '.join(str(x) for x in T90)}]; parts over {over:+.2f}, back {pback}")
                if mode == 'whole': s += f"; q_h lowest {2 ** qmin:.4f}, back {qback}"
                print(s, flush=True)
    print("Tally, arm A, each to its own limit, acts 0-100 after the shock: misses over the law's at the same K's, parts first")
    for name, tal in TAL.items():
        print(f"  {name:11s} " + ', '.join(f'{a / b:.3f}' if b else 'none' for a, b in tal))

    names = ['x'.join(map(str, s)) for s in shn.NESTS]
    rel = lambda a, b, f: a is not None and b and abs(a - b) <= f * b
    c1 = c == 0
    c2 = all(all(TAL[n][L, 0] < TAL[n][L, 1] for L in range(1, len(TAL[n]))) and rel(TAL[n][0, 0], TAL[n][0, 1], 0.10) for n in names)
    c3 = all(rel(a, b, 0.10) for n in names for k in ('B', 'D') for a, b in zip(R[(n, 'level', k)][0], R[(n, 'level', 'law')][0]))
    c4 = all(rel(R[(n, 'whole', k)][3], R[(n, 'whole', 'law')][3], 0.15) for n in names for k in ('B', 'D'))
    c5 = all(rel(a, b, 0.10) for n in names for mode in ('level', 'whole') for a, b in zip(R[(n, mode, 'A')][0], R1[(n, mode)]))
    print("  own limit, T90 over the law's, by level (parts first): " + '; '.join(
        f"{n} " + '/'.join(','.join(f'{a / b:.2f}' if a and b else '-' for a, b in zip(R[(n, 'level', k)][0], R[(n, 'level', 'law')][0])) for k in ('A', 'B', 'D'))
        for n in names) + "  (A/B/D)")
    print("  handed, parts back over the law's: " + '; '.join(
        f"{n} " + '/'.join(f"{R[(n, 'whole', k)][3] / R[(n, 'whole', 'law')][3]:.2f}" if R[(n, 'whole', k)][3] else '-' for k in ('A', 'B', 'D'))
        for n in names) + "  (A/B/D)")
    print('  ' + ' '.join(f"G{i + 1} {'held' if v else 'killed'}" for i, v in enumerate((c1, c2, c3, c4, c5))))

if __name__ == '__main__':
    main()
