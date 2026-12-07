"""QRC post hoc (not counted): Kolmogorov-Smirnov of every sampled case against its exact law, seed as run 1."""
import numpy as np
from scipy import stats
rng = np.random.default_rng(20261207); out=[]
for d in (2,3,5):
    for kind in ('real','complex'):
        n=10**6
        g = rng.standard_normal((n,d)) if kind=='real' else (rng.standard_normal((n,d))+1j*rng.standard_normal((n,d)))
        g/=np.linalg.norm(g,axis=1,keepdims=True); zeta=g[:,1]/g[:,0]; pw=np.abs(g[:,0])**2
        if kind=='real':
            kz=stats.kstest(zeta.real, stats.cauchy.cdf); kp=stats.kstest(pw, stats.beta(0.5,(d-1)/2).cdf)
        else:
            kz=stats.kstest(np.abs(zeta)**2, lambda x: x/(1+x)); kp=stats.kstest(pw, stats.beta(1,d-1).cdf)
        out.append(f'd={d} {kind:7s}: ratio KS p {kz.pvalue:.3f}, Born weight KS p {kp.pvalue:.3f}')
print('\n'.join(out)); open('runs/qrc/qrc-posthoc.txt','w').write('\n'.join(out)+'\n')
