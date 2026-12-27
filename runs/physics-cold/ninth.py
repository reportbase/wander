# The figures and identities of the physics paper's section 7, worked again (plans/physics-cold-9.md).
# python3 -I runs/physics-cold/ninth.py   (numpy, scipy, sympy; about 8 s)
import numpy as np, sympy as sp
from math import erf, sqrt, pi, cosh, log, atan, sin
P=lambda *a: print(*a)
P('[1] two reads off a link: B/d = 1/s1 + 1/s2, and s1 s2 = 1 is the circle on the link')
x,d,b,g=sp.symbols('x d b g',positive=True)
s1=d/(x+b); s2=d/(b-x)
P('  1/s1+1/s2 - 2b/d =',sp.simplify(1/s1+1/s2-2*b/d),'; s1 s2 = 1 at d^2 =',sp.solve(sp.Eq(s1*s2,1),d))
P('[2] first-order relative error of the depth, in units of the read\'s scale, link = 2 (b = 1), foot at x')
e=lambda x,d: ((1+((x+1)/d)**2)+(1+((1-x)/d)**2))/(2/d)
P('  on the bisector k + 1/k at k=2:',e(0,2),2*cosh(log(2)))
for X in (0,.5,.8,.95):
    ds=np.linspace(.05,4,400000); v=e(X,ds); i=v.argmin()
    P(f'  x={X}: least {v[i]:.3f} at d={ds[i]:.3f}; on the circle d={sqrt(1-X*X):.3f} it is {e(X,sqrt(1-X*X)):.3f}; sqrt(1+x^2)={sqrt(1+X*X):.3f}')
P('[3] the exact point D = B/conj(wa+wb): |D|/d on the circle, off the bisector')
w=lambda c,g:(c+1j*g)/(1-1j*g*c)
for X in (0,.5,.8):
  for G in (.1,.3):
    D=sqrt(1-X*X); q=2/np.conj(w((X+1)/D,G)+w((1-X)/D,G)); P(f'  x={X} g={G}: |D|/d={abs(q)/D:.4f}, turn/(2 atan g)={np.angle(q)/(2*atan(G)):.4f}')
P('[4] independent repeats: half-interquartile range of the median and the mean of n reciprocal depths, g=0.1, k=1')
r=np.random.default_rng(9)
for n in (1,2,10,100):
    t=.1*np.tan(pi*(r.random((20000,n,2))-.5)); c=(1-t)/(1+t); S=c.sum(2)/2
    h=lambda v:(np.quantile(v,.75)-np.quantile(v,.25))/2
    P(f'  n={n}: mean {h(S.mean(1)):.4f}, median {h(np.median(S,axis=1)):.4f}')
P('[5] two standpoints each over a quarter turn: tail of d, log-log slope of the share past D (2 means density 1/d^3)')
u=np.abs(np.tan(pi*(r.random((4000000,2))-.5))).sum(1); dd=2/u
P('  slope from D=10 to 40:',round(log((dd>10).mean()/(dd>40).mean())/log(4),3))
P('[6] the band of error under one, cosh(ln k) < 1/eps: its edge k over 1/eps')
for ep in (.1,.01,.001): P('  eps',ep,'k eps =',round((1/ep+sqrt(1/ep**2-1))*ep,4),'; far edge d/(B/eps) =',round((1/ep+sqrt(1/ep**2-1))*ep/2,4))
P('[7] apex angle: d(ln d)/d(gamma) = 1/sin gamma = cosh ln k; share at or below nought at f=1:',round(.5*(1-erf(1/sqrt(2))),4))
G=sp.symbols('G',positive=True); dd_=sp.cot(G/2); P('  ',sp.simplify(-sp.diff(dd_,G)/dd_-1/sp.sin(G)))
P('[8] coverage of plus or minus 1.1 sigma: errors 1.1 times the stated',round(erf(1/sqrt(2)),4),'; as stated',round(erf(1.1/sqrt(2)),4))
P('[9] curvature of a circle by three points: 16 Area^2/(a b c)^2 for 3,4,5:',sp.Rational(16*36,3600),'= (2/5)^2')
P('[10] spread of a median, groups of 64 over groups of 4, exact Gaussian samples (sqrt rule says 0.25)')
z=r.standard_normal((200000,4)); z2=r.standard_normal((20000,64)); q=lambda v:np.subtract(*np.quantile(v,[.75,.25]))
P('  ',round(q(np.median(z2,1))/q(np.median(z,1)),3))
P('[11] the error of the depth off the bisector: half the scale is k/2 + (1+x^2)/(2k), so least at k = sqrt(1+x^2)')
X_,K=sp.symbols('X K',positive=True); f=((1+((X_+1)/K)**2)+(1+((1-X_)/K)**2))*K/2
P('  difference from k + (1+x^2)/k:',sp.simplify(f-(K+(1+X_**2)/K)))
P('[12] SPX, share reaching no upper bound against the error model, in binomial standard errors (NGC 6397, f 1-2)')
P('  ',round((.5994-.6271)/sqrt(.6271*.3729/4256),2))
P('[13] at sigma = the parallax: median of the inverse over the positive ones, and over all on the plain line, over the truth')
z=1+r.standard_normal(4000000); P('  ',round(float(np.median(1/z[z>0])),3),round(float(np.median(1/z)),3))
P('[14] mean against median, Student t with nu 2.1, samples of 278: spread (interquartile) of each; and the Cauchy')
for nu in (2.1,1.0):
    for m in (30,278,2780):
        s=r.standard_t(nu,(3000,m)); P(f'  nu={nu} n={m}: mean {q(s.mean(1)):.3f}, median {q(np.median(s,1)):.3f}')
P('[15] two halves of 278 from one Student t with nu 2.4: how often the fitted nu differ by 0.70 or more')
from scipy import stats, optimize
def fit(v):
    g=lambda p:-stats.t.logpdf(v,np.exp(p[0]),scale=np.exp(p[1])).sum()
    return np.exp(optimize.minimize(g,[.9,0],method='Nelder-Mead',options=dict(xatol=1e-3,fatol=1e-3)).x[0])
dn=np.array([abs(fit(r.standard_t(2.4,278))-fit(r.standard_t(2.4,278))) for _ in range(300)])
P('  ',round((dn>=.70).mean(),3))
P('[16] GCP: clusters judged in G5'); import re,os
t=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../gcp/run1.txt')).read()
P('  ',len(re.findall('G5 yes',t)))
P('[17] 47 Tuc without the zero point: median 0.2189 - 0.0228 =',round(.2189-.0228,4),'mas,',round(1/(.2189-.0228),2),'kpc')
