"""PLX run 2: the same test on 47 Tucanae (plans/plx-plan.md, Run 2). Usage: python3 plx2.py ngc104.csv > plx2.txt
(the csv from query2.adql, fetched in eight parts by MOD(random_index, 8) since the archive returns at most 50,000 rows a query; not committed)."""
import sys, numpy as np
from scipy.stats import norm
from zero_point import zpt
import importlib.metadata as md

REF, SREF = 1/4.55, 0.0035       # Thompson et al. 2020, eclipsing binaries, mas
RA0, DE0 = 6.023792, -72.081306
PM0 = (5.253, -2.557)
BINS = [(0, 0.1), (0.1, 0.2), (0.2, 0.5), (0.5, 1), (1, 2), (2, np.inf)]

d = np.genfromtxt(sys.argv[1], delimiter=',', names=True)
print(f"rows {len(d)}; gaiadr3-zeropoint {md.version('gaiadr3-zeropoint')}")
# angular distance from the centre, in arcmin (a small cone; the flat-sky form is used, as a slope pair)
dx = (d['ra'] - RA0) * np.cos(np.radians(DE0)); dy = d['dec'] - DE0
r = 60 * np.hypot(dx, dy)
dpm = np.hypot(d['pmra'] - PM0[0], d['pmdec'] - PM0[1])
q = (d['ruwe'] < 1.4) & (d['ipd_frac_multi_peak'] <= 2) & (d['astrometric_excess_noise_sig'] <= 2) \
    & (d['visibility_periods_used'] >= 10) & (dpm < 1.5)

# zero point (Lindegren et al. 2021) where valid, else the global -0.017 mas
zpt.load_tables()
zp = np.full(len(d), -0.017)
G = d['phot_g_mean_mag']; nu = d['nu_eff_used_in_astrometry']; pc = d['pseudocolour']; sol = d['astrometric_params_solved']
ok = (G > 6) & (G < 21) & np.isfinite(G)
ok5 = ok & (sol == 31) & (nu > 1.1) & (nu < 1.9)
ok6 = ok & (sol == 95) & (pc > 1.24) & (pc < 1.72)
for m in (ok5, ok6):
    if m.any():
        zp[m] = zpt.get_zpt(G[m], nu[m], pc[m], d['ecl_lat'][m], sol[m], _warnings=False)
plx = d['parallax'] - zp
print(f"zero point: package {int((ok5|ok6).sum())} stars, global {int((~(ok5|ok6)).sum())}; median zp {np.median(zp):.4f}")

mem = q & (r >= 5) & (r <= 20)
ctl = q & (r >= 60) & (r <= 75)
area = (20**2 - 5**2) / (75**2 - 60**2)
p, s = plx[mem], d['parallax_error'][mem]; f = s / REF
rgeo = d['r_med_geo'][mem]
print(f"members {mem.sum()}, control {ctl.sum()} (area factor {area:.4f})")

med = np.median(p); z = (p - med) / s
k_all = 1.4826 * np.median(np.abs(z - np.median(z)))
se_med = 1.2533 * k_all * np.median(s) / np.sqrt(len(p))
print(f"median parallax {med:.4f} mas, se {se_med:.4f}; k (all) {k_all:.3f}")

kills = []
def judge(name, cond, text):
    print(f"  {name}: {text} -> {'ok' if cond else 'KILL'}")
    if not cond: kills.append(name)

rng = np.random.default_rng(1)
def group_iqr_ratio(v, est):
    v = rng.permutation(v); out = []
    for n in (4, 64):
        g = v[:len(v)//n*n].reshape(-1, n); m = est(g, axis=1); qq = np.percentile(m, [25, 75]); out.append(qq[1]-qq[0])
    return out[1]/out[0]
def hill(x, k):
    x = np.sort(x)[::-1]; return 1/np.mean(np.log(x[:k]/x[k]))

fc = d['parallax_error'][ctl] / REF
for lo, hi in BINS:
    b = (f >= lo) & (f < hi); N = int(b.sum())
    nctl = ((fc >= lo) & (fc < hi)).sum() * area
    print(f"\nbin f [{lo},{hi}): N {N}, field estimate {nctl:.1f} ({100*nctl/max(N,1):.2f}%)")
    if N < 200:
        print("  fewer than 200: reported, not judged"); 
        if N: print(f"  median {np.median(p[b]):.4f}")
        continue
    pb, sb, zb = p[b], s[b], z[b]
    k = 1.4826 * np.median(np.abs(zb - np.median(zb)))
    out3 = np.mean(np.abs(zb - np.median(zb)) > 3*k)
    judge('P1', 1.0 <= k <= 1.4 and out3 <= 0.015, f"k {k:.3f}, share |z|>3k {100*out3:.2f}%")
    neg = np.mean(pb <= 0); pred = np.mean(norm.cdf(-med/(k_all*sb)))
    tol = max(0.02, 3*np.sqrt(pred*(1-pred)/N))
    judge('P2', abs(neg-pred) <= tol, f"share <=0 {100*neg:.2f}%, predicted {100*pred:.2f}% (tol {100*tol:.2f})")
    if lo >= 1:
        h = hill(np.abs(1/pb), max(50, N//10))
        judge('P3', 0.75 <= h <= 1.25, f"Hill index of |1/plx| {h:.3f}")
    if lo == 0:
        rr = 1/pb
        judge('P3', (pb <= 0).sum() == 0 and rr.max() < 2*np.median(rr), f"non-positive {int((pb<=0).sum())}, max/median of 1/plx {rr.max()/np.median(rr):.3f}")
    if lo >= 1 and N >= 1000:
        rm = group_iqr_ratio(1/pb, np.mean); rd = group_iqr_ratio(pb, np.median)
        judge('P4', rm > 0.5 and rd < 0.45, f"IQR ratio 64/4: mean of 1/plx {rm:.3f}, median of plx {rd:.3f}")
    if lo == 0:
        rm = group_iqr_ratio(1/pb, np.mean)
        judge('P4', rm < 0.45, f"IQR ratio 64/4, mean of 1/plx {rm:.3f}")
    seb = 1.2533 * k * np.median(sb) / np.sqrt(N); mb = np.median(pb)
    judge('P5', abs(mb - med) <= 3*seb + 0.015, f"bin median {mb:.4f} (se {seb:.4f}), off the all-member median by {mb-med:+.4f}")
    if lo >= 0.5:
        naive = np.mean(1/pb[pb > 0])
        judge('P6a', naive > 1.3/REF, f"mean of 1/plx over plx>0 {naive:.3f} kpc vs {1/REF:.3f}  ({100*(naive*REF-1):+.1f}%)")
    g = rgeo[b]; g = g[np.isfinite(g)] / 1000
    if len(g):
        dev = np.median(g)*REF - 1
        txt = f"Bailer-Jones r_med_geo median {np.median(g):.3f} kpc ({100*dev:+.1f}%), {len(g)} stars"
        if hi <= 0.1: judge("P6b'", abs(dev) <= 0.05, txt)
        elif lo >= 1: judge("P6b'", abs(dev) > 0.15, txt)
        elif lo >= 0.2: judge("P6b'", abs(dev) > 0.05, txt)
        else: print(f"  {txt}, not judged")

print("\nall members:")
tot = np.sqrt(SREF**2 + 0.011**2 + se_med**2)
judge('P5', abs(med - REF) <= 2*tot, f"median {med:.4f} vs Thompson {REF:.4f}: diff {med-REF:+.4f}, bound {2*tot:.4f}")
# the identity: median on the line closed through infinity (a non-positive parallax past the vertical)
key = np.where(p > 0, 1/np.where(p > 0, p, 1), np.inf)   # order 1/plx with plx<=0 beyond +inf, as on the projective line
x = np.sort(p)[::-1]; n = len(x)
if n % 2:
    print(f"  identity: 1/median(plx) {1/np.median(p):.12f}; median(1/plx), projective order {1/x[n//2]:.12f}")
print(f"  inverse-variance mean parallax (Luri et al.'s route), not judged: {np.sum(p/s**2)/np.sum(1/s**2):.4f} mas")
# P7: run 1's faint offset (+0.0376 +- 0.0103 mas at 19.5 <= G < 21 against G < 19) repeated here?
Gm = G[mem]; Gc = G[ctl]
def mse(v, sv):
    m = np.median(v); return m, 1.2533*1.4826*np.median(np.abs(v - m)/sv)*np.median(sv)/np.sqrt(len(v))
fb = (Gm >= 19.5) & (Gm < 21); br = Gm < 19
m1, e1 = mse(p[fb], s[fb]); m0, e0 = mse(p[br], s[br]); D2 = m1 - m0; se2 = np.hypot(e1, e0)
cf = ((Gc >= 19.5) & (Gc < 21)).sum() * area / fb.sum()
print(f"\nP7: faint {fb.sum()} members, median {m1:.4f}; bright {br.sum()}, median {m0:.4f}; field share faint {100*cf:.2f}%")
for lo, hi in [(12,17),(17,18),(18,19),(19,19.5),(19.5,20),(20,20.5),(20.5,21)]:
    b = (Gm >= lo) & (Gm < hi)
    if b.sum() >= 50:
        m, e = mse(p[b], s[b]); print(f"  G [{lo},{hi}): N {b.sum()}, median {m:.4f} (se {e:.4f}), off {m-m0:+.4f}")
if cf < 0.03:
    judge('P7', D2 > 0 and abs(D2 - 0.0376) <= 3*np.hypot(0.0103, se2), f"Delta2 {D2:+.4f} (se {se2:.4f}) vs run 1 +0.0376 (0.0103)")
else:
    print(f"  Delta2 {D2:+.4f} (se {se2:.4f}): field over 3%, reported, not judged")
print(f"\nkilled: {sorted(set(kills)) or 'none'}")
