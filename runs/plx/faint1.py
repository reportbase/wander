"""PLX run 2, P7: run 1's members' median parallax by G (NGC 6397). Usage: python3 faint1.py ngc6397.csv > faint1.txt"""
import sys, numpy as np
from zero_point import zpt
d = np.genfromtxt(sys.argv[1], delimiter=',', names=True)
RA0, DE0 = 265.17538, -53.67433; PM0=(3.251,-17.650)
r = 60*np.hypot((d['ra']-RA0)*np.cos(np.radians(DE0)), d['dec']-DE0)
dpm = np.hypot(d['pmra']-PM0[0], d['pmdec']-PM0[1])
q = (d['ruwe']<1.4)&(d['ipd_frac_multi_peak']<=2)&(d['astrometric_excess_noise_sig']<=2)&(d['visibility_periods_used']>=10)&(dpm<1.5)
zpt.load_tables(); zp=np.full(len(d),-0.017)
G=d['phot_g_mean_mag']; nu=d['nu_eff_used_in_astrometry']; pc=d['pseudocolour']; sol=d['astrometric_params_solved']
ok=(G>6)&(G<21)&np.isfinite(G); ok5=ok&(sol==31)&(nu>1.1)&(nu<1.9); ok6=ok&(sol==95)&(pc>1.24)&(pc<1.72)
for m in (ok5,ok6): zp[m]=zpt.get_zpt(G[m],nu[m],pc[m],d['ecl_lat'][m],sol[m],_warnings=False)
p=(d['parallax']-zp); mem=q&(r>=2)&(r<=15)
p,s,G,sol=p[mem],d['parallax_error'][mem],G[mem],sol[mem]
ref=np.median(p[G<19]); print("median G<19", round(ref,4), (G<19).sum())
for lo,hi in [(12,17),(17,18),(18,19),(19,19.5),(19.5,20),(20,20.5),(20.5,21),(21,22)]:
  b=(G>=lo)&(G<hi); N=b.sum()
  if N<50: continue
  se=1.2533*1.4826*np.median(np.abs(p[b]-np.median(p[b]))/s[b])*np.median(s[b])/np.sqrt(N)
  print(f"G[{lo},{hi}) N {N} 6p-share {np.mean(sol[b]==95):.2f} median {np.median(p[b]):.4f} off {np.median(p[b])-ref:+.4f} se {se:.4f}")
b=(G>=19.5)&(G<21); N=b.sum(); se=1.2533*1.4826*np.median(np.abs(p[b]-np.median(p[b]))/s[b])*np.median(s[b])/np.sqrt(N)
print(f"G[19.5,21) N {N} off {np.median(p[b])-ref:+.4f} se {se:.4f}")
