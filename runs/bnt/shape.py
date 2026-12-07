"""BNT run 4: the Bell correlation's shape on Dehlinger and Mitchell 2002's scans (plans/bnt-plan.md).
Points read from the arXiv source's EPS vectors (runs/bnt/dm-fig3.json, dm-fig6.json; marker centres and error bars,
axes from the tick marks). Run from the root: python3 runs/bnt/shape.py"""
import json, numpy as np
from scipy.stats import chi2
def scans():
    out = []
    for f, lab in (('runs/bnt/dm-fig3.json', {('a','open'):0,('a','filled'):45,('b','open'):90,('b','filled'):135}),
                   ('runs/bnt/dm-fig6.json', {('a','open'):0,('a','filled'):90,('b','open'):45,('b','filled'):135})):
        d = json.load(open(f))
        for (pn, kd), al in lab.items():
            pts = sorted((x['beta'], round(x['N']), x['sigma']) for x in d if x['panel']==pn and x['kind']==kd)
            out.append((f.split('/')[-1][3:7] + f' alpha={al}', np.array(pts)))
    return out
tri = lambda x: 1 - 2*np.abs(((x + np.pi) % (2*np.pi)) - np.pi)/np.pi      # 1 at 0, -1 at pi, linear between
def lsq(cols, y, s):
    A = np.array(cols).T / s[:,None]; c, *_ = np.linalg.lstsq(A, y/s, rcond=None)
    r = (A @ c - y/s); cov = np.linalg.inv(A.T @ A); return c, float(r @ r), cov
DEL = np.linspace(-np.pi, np.pi, 72001)
def fit(shape, b, y, s, third=False):
    best = None
    for d in DEL[::20] if not third else DEL[::20]:
        pass
    # coarse then fine grid in delta
    def chi(d):
        x = 2*np.radians(b) - d
        cols = [np.ones_like(x), shape(x)] + ([np.cos(3*x)] if third else [])
        return lsq(cols, y, s)
    g = DEL[::40]; vals = [chi(d)[1] for d in g]; d0 = g[int(np.argmin(vals))]
    fine = np.linspace(d0 - 0.01, d0 + 0.01, 2001); vals = [chi(d)[1] for d in fine]
    d = fine[int(np.argmin(vals))]; c, x2, cov = chi(d)
    return d, c, x2, cov
rows = []; tot = {'cos':0,'tri':0}; worse_all = True; ratios = []
for name, P in scans():
    b, y, s = P[:,0], P[:,1], P[:,2]
    n = len(b); dof = n - 3
    dc, cc, xc, _ = fit(np.cos, b, y, s)
    dt, ct, xt, _ = fit(tri, b, y, s)
    if cc[1] < 0: pass
    pc = chi2.sf(xc, dof) if dof > 0 else float('nan')
    tot['cos'] += xc; tot['tri'] += xt; worse_all &= xt > xc
    if n > 4:
        d3, c3, x3, cov3 = fit(np.cos, b, y, s, third=True)
        r = c3[2]/c3[1]; sr = abs(r)*np.sqrt(cov3[2,2]/c3[2]**2 + cov3[1,1]/c3[1]**2 - 2*cov3[1,2]/(c3[1]*c3[2])) if c3[2] != 0 else np.sqrt(cov3[2,2])/abs(c3[1])
        ratios.append((r, sr))
    else: r = sr = float('nan')
    rows.append((name, n, xc, pc, xt, chi2.sf(xt, dof) if dof > 0 else float('nan'), r, sr))
out = []
for r in rows: out.append('%-16s n=%2d  cos chi2 %7.2f (p %.3g)   tri chi2 %8.2f (p %.3g)   c/b %s' % (r[0], r[1], r[2], r[3], r[4], r[5], 'n/a' if np.isnan(r[6]) else '%+.4f ± %.4f' % (r[6], r[7])))
w = np.array([1/s**2 for _, s in ratios]); m = float(np.sum(w*np.array([r for r, _ in ratios]))/np.sum(w)); sm = float(1/np.sqrt(np.sum(w)))
out.append('Q1 every cosine fit p > 0.001: %s' % all((np.isnan(r[3]) or r[3] > 0.001) for r in rows))
out.append('Q2 triangle worse on every scan: %s; summed chi2 cos %.2f, tri %.2f, difference %.2f' % (worse_all, tot['cos'], tot['tri'], tot['tri'] - tot['cos']))
out.append('Q3 c/b over the Fig. 3 scans: %+.4f ± %.4f; from 0: %.2f sigma; below 1/9 by %.2f sigma' % (m, sm, m/sm, (1/9 - m)/sm))
print('\n'.join(out)); open('runs/bnt/run4.txt','w').write('\n'.join(out)+'\n')
