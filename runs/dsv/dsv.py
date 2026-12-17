# DSV run 1: the plan's rule on Walker et al. 2009's velocities (stars.tsv, epochs.tsv).
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

def rows(p):
    for l in open(p):
        if l[0] == '#' or not l.strip(): continue
        r = [x.strip() for x in l.rstrip('\n').split('\t')]
        if r[0][:3] in VSYS: yield r

stars = {}
for t, n, m, v, e in rows(sys.argv[1]):
    stars[t] = (float(m) if m else -1, float(v) if v else None, float(e) if e else None)
ep = {}
for t, hjd, v, e, m in rows(sys.argv[2]):
    ep.setdefault(t, []).append((float(v), float(e)))

def table(g, n_sub, draws, rng):
    ids = [t for t in ep if t[:3] == g]
    # a star seen once has no e_<HV> in `stars`: its error is its one epoch's e_HV (the plan's rule 1)
    err = lambda t: stars[t][2] if stars[t][2] else (ep[t][0][1] if len(ep[t]) == 1 else None)
    mem = [t for t in ids if stars[t][0] >= 0.95 and stars[t][1] is not None and err(t)]
    v = np.array([stars[t][1] for t in mem]); e = np.array([err(t) for t in mem])
    T = float(ml(v[None], e[None])[0]); Tr = float(read(v[None], e[None])[0])
    # one random epoch per star, per draw
    def pick(pool):
        k = np.array([rng.integers(len(ep[t])) for t in pool])
        return (np.array([ep[t][j][0] for t, j in zip(pool, k)]),
                np.array([ep[t][j][1] for t, j in zip(pool, k)]))
    out = {}
    for name, pool in (('clean', mem), ('window', ids)):
        V, E, fg = [], [], []
        for _ in range(draws):
            v1, e1 = pick(pool)
            ok = np.abs(v1 - VSYS[g]) <= WINDOW
            idx = np.flatnonzero(ok)
            s = rng.choice(idx, n_sub, replace=False)
            V.append(v1[s]); E.append(e1[s])
            if name == 'window':
                fg.append(np.mean([stars[pool[i]][0] < 0.5 for i in idx]))
        V, E = np.array(V), np.array(E)
        rm, bm = score(ml(V, E), T); rr, br = score(read(V, E), T)
        out[name] = (rr / rm, bm, br, float(np.mean(fg)) if fg else None)
    return T, Tr, len(mem), out

PUB = {'Car': 6.6, 'For': 11.7, 'Scl': 9.2, 'Sex': 7.9}
for n_sub, draws in ((N_SUB, 2000), (15, 1000), (50, 1000)):
    rng = np.random.default_rng(20261217)
    print(f"== {n_sub} stars a subsample, {draws} draws")
    for g in VSYS:
        T, Tr, nm, out = table(g, n_sub, draws, rng)
        if n_sub == N_SUB:
            print(f"{g}: T {T:.2f} (published {PUB[g]}), read on the full clean sample {Tr:.2f} ({Tr/T-1:+.3f}), {nm} stars")
        for k, (R, bm, br, fg) in out.items():
            extra = f"  foreground share {fg:.3f}" if fg is not None else ''
            print(f"   {g} {k:6s}: R {R:.3f}  ml bias {bm:+.3f}  read bias {br:+.3f}{extra}")
