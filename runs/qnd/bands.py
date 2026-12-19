#!/usr/bin/env python3
"""QND: bands from simulated whole samples (R1668), run before any measured value is read.

The model is the plan's (plans/qnd-plan.md): K slots stand as K even directions; a read is a K = 2 read at one of
the pivots, 1 with chance p0 + (c/2)·cos(n·2π/K − φ_j); the pivots are cycled; the paint is Poisson of mean nbar0,
folded on K; the stream writes by itself (a photon lost at rate n(1 + nth)/Tc, gained at (n + 1)·nth/Tc) across
the R reads spread evenly over Tseq; the record is the product of the reads' likelihoods from a flat start.

    python3 runs/qnd/bands.py --c 0.8 --R 110 --nbar 3.8 --Tc 0.13 --Tseq 0.026 --nth 0.05 --nseq 2000

Every argument is a number the paper states; nothing here reads a measured point. Seeds are fixed.
"""
import argparse, math
import numpy as np

def run(a, nsim, seed):
    rng = np.random.default_rng(seed)
    K, R = a.K, a.R
    ph = np.array([float(x) for x in a.pivots.split(',')]) * math.pi
    n = rng.poisson(a.nbar, nsim)
    n0 = n.copy()
    lp = np.zeros((nsim, K)); lp1 = np.zeros((nsim, K)); lp2 = np.zeros((nsim, K))
    dirs = np.arange(K) * 2 * math.pi / K
    first = np.full(nsim, -1)
    dt = a.Tseq / R
    half = R // 2
    for r in range(R):
        # the stream's own writes, before the read
        if a.Tc > 0:
            lose = rng.random(nsim) < n * (1 + a.nth) * dt / a.Tc
            gain = rng.random(nsim) < (n + 1) * a.nth * dt / a.Tc
            n = n - lose + gain
        j = r % len(ph)
        p = a.p0 + 0.5 * a.c * np.cos(dirs - ph[j])            # by slot
        p = np.clip(p, 1e-12, 1 - 1e-12)                        # a record that rules every slot out stays finite
        pt = p[n % K]
        d = rng.random(nsim) < pt
        inc = np.where(d[:, None], np.log(p)[None, :], np.log1p(-p)[None, :])
        lp += inc
        (lp1 if r < half else lp2).__iadd__(inc)
        m = lp.max(axis=1, keepdims=True)
        post = np.exp(lp - m); post /= post.sum(axis=1, keepdims=True)
        hit = (post.max(axis=1) >= a.thr) & (first < 0)
        first[hit] = r + 1
    kept = lp.argmax(axis=1)
    m = lp.max(axis=1, keepdims=True); post = np.exp(lp - m); post /= post.sum(axis=1, keepdims=True)
    return dict(kept=kept, first=first, n0=n0, nend=n, top=post.max(axis=1),
                mean=(post * np.arange(K)).sum(axis=1), k1=lp1.argmax(axis=1), k2=lp2.argmax(axis=1))

def main():
    P = argparse.ArgumentParser()
    P.add_argument('--K', type=int, default=8); P.add_argument('--c', type=float, default=0.8)
    P.add_argument('--p0', type=float, default=0.5); P.add_argument('--pivots', default='0,0.25,0.5,0.75')
    P.add_argument('--R', type=int, default=110); P.add_argument('--nbar', type=float, default=3.8)
    P.add_argument('--Tc', type=float, default=0.13); P.add_argument('--Tseq', type=float, default=0.026)
    P.add_argument('--nth', type=float, default=0.05); P.add_argument('--nseq', type=int, default=2000)
    P.add_argument('--thr', type=float, default=0.9); P.add_argument('--samples', type=int, default=400)
    a = P.parse_args()
    K = a.K
    print('parameters:', vars(a))
    o = run(a, a.nseq * a.samples, 20261219)
    kept = o['kept'].reshape(a.samples, a.nseq)
    w = np.stack([(kept == k).mean(axis=1) for k in range(K)], axis=1)       # samples x K
    q = lambda x, p: np.quantile(x, p)
    print('\nkept slot, share of sequences (mean over samples; central 98% of a sample of nseq):')
    for k in range(K):
        print('  slot %d  %.4f   %.4f to %.4f' % (k, w[:, k].mean(), q(w[:, k], 0.01), q(w[:, k], 0.99)))
    mk = kept.mean(axis=1)
    print('mean kept slot %.4f, central 98%% of a sample: %.4f to %.4f' % (mk.mean(), q(mk, 0.01), q(mk, 0.99)))
    for name, t in (('start', 0.0), ('middle', 0.5), ('end', 1.0)):
        lam = a.nbar * math.exp(-t * a.Tseq / a.Tc) if a.Tc > 0 else a.nbar
        pw = np.zeros(K)
        for m in range(0, 60): pw[m % K] += math.exp(-lam) * lam**m / math.factorial(m)
        print('  Poisson folded at the %s of the reading (mean %.4f): %s; mean slot %.4f'
              % (name, lam, ' '.join('%.4f' % x for x in pw), (pw * np.arange(K)).sum()))
    pm = o['mean']
    print('mean of the record\'s mean (sum n P(n)): %.4f' % pm.mean())
    f = o['first']
    got = f[f > 0]
    print('\nreads to a write (first read at which the top slot holds %.2f): reached in %.4f of sequences' % (a.thr, (f > 0).mean()))
    print('  quantiles of the count among those reached: 1%% %d, 5%% %d, 25%% %d, 50%% %d, 75%% %d, 95%% %d, 99%% %d'
          % tuple(q(got, p) for p in (0.01, 0.05, 0.25, 0.5, 0.75, 0.95, 0.99)))
    print('  top slot at the end: share above 0.9 %.4f, above 0.5 %.4f' % ((o['top'] > 0.9).mean(), (o['top'] > 0.5).mean()))
    print('  kept slot = the stream\'s slot at the end %.4f, at the start %.4f'
          % ((o['kept'] == o['nend'] % K).mean(), (o['kept'] == o['n0'] % K).mean()))
    ag = (o['k1'] == o['k2']).reshape(a.samples, a.nseq).mean(axis=1)
    print('\nthe two halves of the reads name the same slot: %.4f, central 98%% of a sample %.4f to %.4f'
          % (ag.mean(), q(ag, 0.01), q(ag, 0.99)))
    nojump = (o['n0'] == o['nend'])
    print('  where the stream did not write: %.4f (share of sequences with no write %.4f)'
          % ((o['k1'] == o['k2'])[nojump].mean(), nojump.mean()))

if __name__ == '__main__':
    main()
