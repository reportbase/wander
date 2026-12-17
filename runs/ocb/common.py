"""OCB's selection (plans/ocb-plan.md), shared by bands.py and ocb.py: per cluster, PLX's quality cuts, the members and
the control, the zero point; the bright set (G < 17) gives the truth, its median parallax; the test set (G >= 17) is
returned with its parallaxes, which only ocb.py reads. Never a cut on a parallax."""
import os, csv, numpy as np
from zero_point import zpt

K = 1.1
BINS = [(0, 0.2), (0.2, 0.5), (0.5, 1), (1, 2), (2, 5), (5, np.inf)]
JUDGED = [2, 3, 4, 5]
GCUT = 17.0

def sep(ra, dec, ra0, de0):
    """angular distance in arcmin"""
    a, d, a0, d0 = map(np.radians, (ra, dec, ra0, de0))
    h = np.sin((d - d0)/2)**2 + np.cos(d)*np.cos(d0)*np.sin((a - a0)/2)**2
    return np.degrees(2*np.arcsin(np.sqrt(h))) * 60

_loaded = False
def zero_point(d):
    global _loaded
    if not _loaded: zpt.load_tables(); _loaded = True
    zp = np.full(len(d), -0.017)
    G = d['phot_g_mean_mag']; nu = d['nu_eff_used_in_astrometry']; pc = d['pseudocolour']; sol = d['astrometric_params_solved']
    ok = (G > 6) & (G < 21) & np.isfinite(G)
    ok5 = ok & (sol == 31) & (nu > 1.1) & (nu < 1.9)
    ok6 = ok & (sol == 95) & (pc > 1.24) & (pc < 1.72)
    for m in (ok5, ok6):
        if m.any(): zp[m] = zpt.get_zpt(G[m], nu[m], pc[m], d['ecl_lat'][m], sol[m], _warnings=False)
    return zp, int((ok5 | ok6).sum())

def load(folder):
    kept, dropped = [], []
    for c in csv.DictReader(open(os.path.join(folder, 'clusters.csv'))):
        for k in ('ra', 'dec', 'pmra', 'pmdec', 'b', 'dist', 'r50', 'rout', 'c1', 'c2'): c[k] = float(c[k])
        d = np.genfromtxt(os.path.join(folder, 'stars', c['name'].replace(' ', '').upper() + '.csv'), delimiter=',', names=True)
        if d.size < 2: dropped.append((c['name'], 'no stars')); continue
        r = sep(d['ra'], d['dec'], c['ra'], c['dec'])
        dpm = np.hypot(d['pmra'] - c['pmra'], d['pmdec'] - c['pmdec'])
        q = (d['ruwe'] < 1.4) & (d['ipd_frac_multi_peak'] <= 2) & (d['astrometric_excess_noise_sig'] <= 2) \
            & (d['visibility_periods_used'] >= 10) & (dpm < 1.0) & np.isfinite(d['phot_g_mean_mag'])
        mem = q & (r <= c['rout']); ctl = q & (r >= c['c1']) & (r <= c['c2'])
        G = d['phot_g_mean_mag']
        bright, test = mem & (G < GCUT), mem & (G >= GCUT)
        area = c['rout']**2 / (c['c2']**2 - c['c1']**2)
        nb, nt, field = int(bright.sum()), int(test.sum()), float((ctl & (G >= GCUT)).sum()) * area
        if nb < 20: dropped.append((c['name'], f'{nb} bright members < 20')); continue
        zpb, _ = zero_point(d[bright])
        pb, sb = d['parallax'][bright] - zpb, d['parallax_error'][bright]
        truth = float(np.median(pb)); terr = 1.2533 * float(np.median(sb)) / np.sqrt(nb)
        if not truth > 0 or terr > 0.05 * truth:
            dropped.append((c['name'], f'truth {truth:.4f} mas, its error {terr:.4f} > 5%')); continue
        if nt < 30: dropped.append((c['name'], f'{nt} test members < 30')); continue
        if field > 0.05 * nt: dropped.append((c['name'], f'field {field:.1f} of {nt} test members > 5%')); continue
        m = d[test]; zp, nz = zero_point(m)
        kept.append(dict(name=c['name'], dist=c['dist'], b=c['b'], ref=truth, terr=terr, nb=nb, bsig=sb, n=nt,
                         field=field, nzp=nz, plx=m['parallax'] - zp, sig=m['parallax_error'], G=m['phot_g_mean_mag'],
                         lo=m['r_lo_geo'] / 1000, hi=m['r_hi_geo'] / 1000))
    return kept, dropped

def binof(f):
    out = np.full(len(f), -1)
    for i, (a, b) in enumerate(BINS): out[(f >= a) & (f < b)] = i
    return out
