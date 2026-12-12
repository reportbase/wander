"""SPX run 1: what one star's parallax supports (plans/spx-plan.md). Usage: python3 spx.py ngc6397.csv ngc104.csv > spx.txt
The csvs are PLX's queries (runs/plx/query.adql, query2.adql), fetched again; not committed. Selection exactly PLX's."""
import sys, numpy as np
from scipy.stats import norm
from zero_point import zpt
import importlib.metadata as md

K = 1.1
BINS = [(0, 0.1), (0.1, 0.2), (0.2, 0.5), (0.5, 1), (1, 2), (2, np.inf)]
CL = [dict(name="NGC 6397", ref=0.418, ra=265.17538, de=-53.67433, pm=(3.251, -17.650), mem=(2, 15), ctl=(45, 60), prior="long"),
      dict(name="47 Tuc", ref=1 / 4.55, ra=6.023792, de=-72.081306, pm=(5.253, -2.557), mem=(5, 20), ctl=(60, 75), prior="short")]
print(f"gaiadr3-zeropoint {md.version('gaiadr3-zeropoint')}; k fixed at {K}")
zpt.load_tables()
kills = []
def judge(name, cond, text):
    print(f"  {name}: {text} -> {'ok' if cond else 'KILL'}")
    if not cond: kills.append(name)

for c, path in zip(CL, sys.argv[1:3]):
    d = np.genfromtxt(path, delimiter=',', names=True)
    dx = (d['ra'] - c['ra']) * np.cos(np.radians(c['de'])); dy = d['dec'] - c['de']; r = 60 * np.hypot(dx, dy)
    dpm = np.hypot(d['pmra'] - c['pm'][0], d['pmdec'] - c['pm'][1])
    q = (d['ruwe'] < 1.4) & (d['ipd_frac_multi_peak'] <= 2) & (d['astrometric_excess_noise_sig'] <= 2) \
        & (d['visibility_periods_used'] >= 10) & (dpm < 1.5)
    zp = np.full(len(d), -0.017)
    G = d['phot_g_mean_mag']; nu = d['nu_eff_used_in_astrometry']; pc = d['pseudocolour']; sol = d['astrometric_params_solved']
    ok = (G > 6) & (G < 21) & np.isfinite(G)
    ok5 = ok & (sol == 31) & (nu > 1.1) & (nu < 1.9); ok6 = ok & (sol == 95) & (pc > 1.24) & (pc < 1.72)
    for m in (ok5, ok6):
        if m.any(): zp[m] = zpt.get_zpt(G[m], nu[m], pc[m], d['ecl_lat'][m], sol[m], _warnings=False)
    plx = d['parallax'] - zp
    mem = q & (r >= c['mem'][0]) & (r <= c['mem'][1])
    p, s = plx[mem], d['parallax_error'][mem]; f = s / c['ref']
    lo_g, hi_g, med_g = d['r_lo_geo'][mem] / 1000, d['r_hi_geo'][mem] / 1000, d['r_med_geo'][mem] / 1000  # pc -> kpc
    dref = 1 / c['ref']
    print(f"\n== {c['name']}: rows {len(d)}, members {mem.sum()}; d_ref {dref:.3f} kpc; prior side {c['prior']}; "
          f"members with no Bailer-Jones distance {int(np.isnan(med_g).sum())}")
    lo_p, hi_p = p - K * s, p + K * s
    cover_read = (lo_p <= c['ref']) & (c['ref'] <= hi_p)
    to_inf = lo_p <= 0
    hasbj = np.isfinite(lo_g) & np.isfinite(hi_g)
    cover_bj = hasbj & (lo_g <= dref) & (dref <= hi_g)
    shares = {}
    for lo, hi in BINS:
        b = (f >= lo) & (f < hi); N = int(b.sum()); nb = int((b & hasbj).sum())
        print(f" bin f [{lo},{hi}): N {N} (with Bailer-Jones {nb})")
        if N == 0: continue
        cr = cover_read[b].mean(); ti = to_inf[b].mean(); pti = norm.cdf(1 - 1 / (K * f[b])).mean()
        cb = cover_bj[b & hasbj].mean() if nb else np.nan
        # widths in ln d (read: finite only where both ends positive)
        fin = b & (lo_p > 0)
        wr = np.median(np.log(hi_p[fin] / lo_p[fin])) if fin.any() else np.nan
        wb = np.median(np.log(hi_g[b & hasbj] / lo_g[b & hasbj])) if nb else np.nan
        print(f"  read coverage {100*cr:.2f}%; reaches inf {100*ti:.2f}% (predicted {100*pti:.2f}%); "
              f"Bailer-Jones coverage {100*cb:.2f}%; median width in ln d: read {wr:.3f} (finite ones, {100*(1-ti):.1f}% of the bin), "
              f"BJ {wb:.3f}; members with plx <= 0: {int((p[b] <= 0).sum())}")
        if N < 200:
            print("  fewer than 200: reported, not judged"); continue
        if lo >= 0.2:
            shares[(lo, hi)] = cr
            judge('S1', 0.62 <= cr <= 0.74, f"read coverage {100*cr:.2f}% in [62, 74]")
        tol = max(0.03, 3 * np.sqrt(pti * (1 - pti) / N))
        judge('S2', abs(ti - pti) <= tol, f"reaches inf {100*ti:.2f}% vs {100*pti:.2f}% (tol {100*tol:.2f})")
        if lo >= 1:
            judge('S3', abs(cb - 0.68) > 0.15, f"BJ coverage {100*cb:.2f}%, |minus 68| > 15")
            miss = b & hasbj & ~cover_bj
            side = (lo_g[miss] > dref) if c['prior'] == "long" else (hi_g[miss] < dref)
            judge('S4', side.mean() >= 0.80, f"of {int(miss.sum())} BJ misses, {100*side.mean():.1f}% on the prior's side")
        if lo == 0:
            judge('S3', abs(cb - cr) <= 0.15, f"BJ coverage {100*cb:.2f}% within 15 of the read's {100*cr:.2f}%")
    if shares:
        sp = max(shares.values()) - min(shares.values())
        judge('S1', sp <= 0.08, f"spread of read coverage over judged bins f >= 0.2: {100*sp:.2f} points")
    neg = p <= 0
    print(f" members with plx <= 0: {int(neg.sum())}; their BJ r_med_geo median {np.nanmedian(med_g[neg]):.3f} kpc, "
          f"16-84% of those medians {np.nanpercentile(med_g[neg],16):.3f}-{np.nanpercentile(med_g[neg],84):.3f} kpc")

print("\nkills:", sorted(set(kills)) if kills else "none")
