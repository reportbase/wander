"""GCP's selection (plans/gcp-plan.md), shared by bands.py and gcp.py: per cluster, PLX's quality cuts, the member
annulus and the control, the zero point; never a cut on parallax. Returns each kept cluster's members as arrays."""
import os, csv, math, numpy as np
from zero_point import zpt

K = 1.1
BINS = [(0, 0.2), (0.2, 0.5), (0.5, 1), (1, 2), (2, 5), (5, np.inf)]
JUDGED = [2, 3, 4, 5]

def sep(ra, dec, ra0, de0):
    """angular distance in arcmin (haversine, the cones reach 1.5 degrees)"""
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
    """every cluster's members after the plan's selection; the kept ones and the dropped ones with the reason"""
    kept, dropped = [], []
    for c in csv.DictReader(open(os.path.join(folder, 'clusters.csv'))):
        for k in ('ra', 'dec', 'pmra', 'pmdec', 'b', 'Rsun', 'rh', 'rt', 'rin', 'rout', 'c1', 'c2'): c[k] = float(c[k])
        fn = os.path.join(folder, 'stars', c['name'].replace(' ', '').upper() + '.csv')
        d = np.genfromtxt(fn, delimiter=',', names=True)
        if d.size < 2: dropped.append((c['name'], 'no stars')); continue
        r = sep(d['ra'], d['dec'], c['ra'], c['dec'])
        dpm = np.hypot(d['pmra'] - c['pmra'], d['pmdec'] - c['pmdec'])
        q = (d['ruwe'] < 1.4) & (d['ipd_frac_multi_peak'] <= 2) & (d['astrometric_excess_noise_sig'] <= 2) \
            & (d['visibility_periods_used'] >= 10) & (dpm < 1.5)
        mem = q & (r >= c['rin']) & (r <= c['rout'])
        ctl = q & (r >= c['c1']) & (r <= c['c2'])
        area = (c['rout']**2 - c['rin']**2) / (c['c2']**2 - c['c1']**2)
        nm, nc = int(mem.sum()), float(ctl.sum()) * area
        if nm < 30: dropped.append((c['name'], f'{nm} members < 30')); continue
        if nc > 0.05 * nm: dropped.append((c['name'], f'field {nc:.1f} of {nm} members > 5%')); continue
        zp, nz = zero_point(d[mem])
        m = d[mem]
        kept.append(dict(name=c['name'], Rsun=c['Rsun'], b=c['b'], ref=1.0 / c['Rsun'], n=nm, field=nc, nzp=nz,
                         plx=m['parallax'] - zp, sig=m['parallax_error'], G=m['phot_g_mean_mag'],
                         lo=m['r_lo_geo'] / 1000, hi=m['r_hi_geo'] / 1000, med=m['r_med_geo'] / 1000))
    return kept, dropped

def binof(f):
    out = np.full(len(f), -1)
    for i, (a, b) in enumerate(BINS): out[(f >= a) & (f < b)] = i
    return out
