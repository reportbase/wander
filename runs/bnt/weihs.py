# BNT run 2: reading Weihs et al. 1998's raw time tags (Zenodo 7185335). Predictions in plans/bnt-plan.md.
# Usage: python3 -I runs/bnt/weihs.py <dir with Alice/ and Bob/ unzipped>
import sys, os, numpy as np
ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'

def load(side, folder, name):
    base = os.path.join(ROOT, side, 'Timetags', folder, name)
    t = np.fromfile(base + '_V.dat', dtype='>f8')
    c = np.fromfile(base + '_C.dat', dtype='>i2').astype(int)
    n = min(len(t), len(c))
    return t[:n], (c[:n] & 1), ((c[:n] >> 1) & 1)

def diffs(ta, tb, W):
    """time differences ta - tb for all pairs within W"""
    out = []
    j = np.searchsorted(tb, ta)
    for k in range(-4, 4):
        jj = j + k
        ok = (jj >= 0) & (jj < len(tb))
        d = ta[ok] - tb[jj[ok]]
        out.append(d[np.abs(d) <= W])
    return np.concatenate(out)

def offset(ta, tb, W=2e-6, b=0.5e-9):
    d = diffs(ta, tb, W)
    h, e = np.histogram(d, bins=np.arange(-W, W + b, b))
    i = int(np.argmax(h))
    return 0.5 * (e[i] + e[i + 1]), h[i], np.median(h)

def coincide(ta, tb, off, win=3e-9):
    """pairs (i, j) with |ta_i - tb_j - off| <= win, each tag used once (nearest)"""
    j = np.searchsorted(tb, ta - off)
    best = np.full(len(ta), -1); bd = np.full(len(ta), np.inf)
    for k in (-1, 0):
        jj = j + k
        ok = (jj >= 0) & (jj < len(tb))
        d = np.full(len(ta), np.inf); d[ok] = np.abs(ta[ok] - off - tb[jj[ok]])
        m = d < bd; best[m] = jj[m]; bd[m] = d[m]
    keep = bd <= win
    return np.nonzero(keep)[0], best[keep]

if __name__ == '__main__' and len(sys.argv) > 2 and sys.argv[2] == 'peaks':
    for folder, name in [('longtime', 'longtime1'), ('scanblue', 'scanblue0'), ('scanblue', 'scanblue130')]:
        ta, _, _ = load('Alice', folder, name); tb, _, _ = load('Bob', folder, name)
        print(name, len(ta), len(tb), ta[-1], tb[-1])
        for lo, hi in [(0, 0.1), (0.45, 0.55), (0.9, 1.0)]:
            sa = ta[int(lo*len(ta)):int(hi*len(ta))]
            o, pk, md = offset(sa, tb, W=2e-6)
            print(f'   part {lo:.2f}: offset {o*1e9:.1f} ns peak {pk} median {md}')

def pairs_file(folder, name, seg=None):
    ta, oa, sa = load('Alice', folder, name); tb, ob, sb = load('Bob', folder, name)
    tmax = min(ta[-1], tb[-1])
    edges = [0, tmax] if seg is None else list(np.arange(0, tmax, seg)) + [tmax]
    I, J, offs = [], [], []
    for lo, hi in zip(edges[:-1], edges[1:]):
        m = (ta >= lo) & (ta < hi)
        idx = np.nonzero(m)[0]
        if len(idx) == 0: continue
        d = diffs(ta[idx], tb, 2e-6)
        h, e = np.histogram(d, bins=np.arange(-2e-6, 2e-6 + 0.5e-9, 0.5e-9))
        k = int(np.argmax(h)); off = 0.5 * (e[k] + e[k + 1])
        bg = h[np.abs(0.5*(e[1:]+e[:-1]) - off) > 50e-9].mean()
        if h[k] < 5 * max(bg, 0.2): continue
        i, j = coincide(ta[idx], tb, off)
        I.append(idx[i]); J.append(j); offs.append(off)
    I = np.concatenate(I) if I else np.array([], int); J = np.concatenate(J) if J else np.array([], int)
    return dict(t=ta[I], a=oa[I], b=ob[J], sa=sa[I], sb=sb[J], offs=offs)

def corr(p, x, y):
    m = (p['sa'] == x) & (p['sb'] == y)
    n = m.sum(); same = (p['a'][m] == p['b'][m]).sum()
    E = (2*same - n)/n if n else np.nan
    return E, np.sqrt(max(1 - E*E, 1e-9)/n) if n else np.nan, n, same

def tri(x):  # triangle wave, +1 at 0, -1 at pi, linear between
    y = np.mod(x, 2*np.pi)
    return 1 - 2*np.minimum(y, 2*np.pi - y)/np.pi

if __name__ == '__main__' and len(sys.argv) > 2 and sys.argv[2] == 'run':
    from scipy.optimize import least_squares
    import glob, re
    hs = sorted(glob.glob(os.path.join(ROOT, 'Alice', 'Timetags', 'scanblue', '*_H.txt')))
    rows = []; dropped = 0
    for h in hs:
        name = os.path.basename(h)[:-6]
        B = float(re.search(r'Bias:\s*(-?[\d.]+)', open(h, errors='replace').read()).group(1))
        p = pairs_file('scanblue', name)
        if len(p['t']) == 0: dropped += 1; continue
        for x in (0, 1):
            for y in (0, 1):
                E, s, n, _ = corr(p, x, y)
                if n > 0: rows.append((B, x, y, E, s, n))
    R = np.array(rows)
    print(f'scan files {len(hs)}, dropped {dropped}, points {len(R)}, coincidences {int(R[:,5].sum())}')
    Bv, X, Y, E, S = R[:,0], R[:,1].astype(int), R[:,2].astype(int), R[:,3], R[:,4]
    pi = X*2 + Y
    def model(par, f):
        k = par[0]; v = par[1:5]; ph = par[5:9]
        return v[pi]*f(k*Bv + ph[pi])
    res = {}
    for nm, f in (('cos', np.cos), ('tri', tri)):
        best = None
        for k0 in np.linspace(0.002, 0.06, 30):
            for ph0 in (0, np.pi/2, np.pi, 3*np.pi/2):
                x0 = np.r_[k0, [0.9]*4, [ph0, ph0+np.pi/2, ph0+np.pi/2, ph0+np.pi]]
                r = least_squares(lambda q: (model(q, f) - E)/S, x0)
                if best is None or r.cost < best.cost: best = r
        c2 = 2*best.cost; dof = len(E) - 9
        res[nm] = best
        q = best.x
        print(f'{nm}: chi2 {c2:.1f} on {dof}, chi2/dof {c2/dof:.2f}; kappa {q[0]:.5f} rad/V, swept {q[0]*200:.2f} rad;'
              f' v {np.round(np.abs(q[1:5]),3)}; phases(deg) {np.round(np.degrees(np.mod(q[5:9],2*np.pi)),1)}')
    q = res['cos'].x
    ph = np.mod(q[5:9] + np.pi*(q[1:5] < 0), 2*np.pi)
    def dphi(a, b): return np.degrees(np.angle(np.exp(1j*(ph[a] - ph[b]))))
    print('Q3 phase gaps (deg): Alice settings at Bob 0:', round(dphi(2, 0), 1), ' at Bob 1:', round(dphi(3, 1), 1),
          '; Bob settings at Alice 0:', round(dphi(1, 0), 1), ' at Alice 1:', round(dphi(3, 2), 1))
    print('delta chi2 (tri - cos):', round(2*(res['tri'].cost - res['cos'].cost), 1))

    # Q4, Q5: longtime, offsets per 10 s segment (the clocks drift, found after the plan, from counts alone)
    p = pairs_file('longtime', 'longtime1', seg=10.0)
    print(f'longtime: coincidences {len(p["t"])}, segments {len(p["offs"])}, offset range {min(p["offs"])*1e9:.1f} to {max(p["offs"])*1e9:.1f} ns')
    T = p['t'].max()
    for blk in (0.25, 1.0, 4.0):
        nb = int(T // blk); allz = []; sds = []; Ns = []
        for x in (0, 1):
            for y in (0, 1):
                m = (p['sa'] == x) & (p['sb'] == y)
                tt = p['t'][m]; same = (p['a'][m] == p['b'][m]).astype(float)
                pbar = same.mean()
                k = np.minimum((tt // blk).astype(int), nb - 1)
                n = np.bincount(k, minlength=nb); s = np.bincount(k, weights=same, minlength=nb)
                ok = n >= 5
                f = s[ok]/n[ok]
                z = (f - pbar)/np.sqrt(pbar*(1-pbar)/n[ok])
                allz.append(z); sds.append(f.std(ddof=1)); Ns.append(n[ok].mean())
                if blk == 1.0: print(f'  pair ({x},{y}) share {pbar:.4f}, blocks {ok.sum()}, mean N {n[ok].mean():.1f}')
        z = np.concatenate(allz)
        from scipy.stats import kurtosis
        print(f' block {blk:>4} s: var(z) {z.var(ddof=1):.3f}, excess kurtosis {kurtosis(z):.3f}, max |z| {np.abs(z).max():.2f},'
              f' mean sd {np.mean(sds):.4f}, mean N {np.mean(Ns):.1f}')
        if blk == 0.25: sd0, N0 = np.mean(sds), np.mean(Ns)
        if blk == 4.0: sd2, N2 = np.mean(sds), np.mean(Ns)
    print('Q5 slope log sd / log N, 0.25 s to 4 s:', round(np.log(sd2/sd0)/np.log(N2/N0), 3))
