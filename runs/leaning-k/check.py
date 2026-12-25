"""Answers that lean, at K above 2 (plans/leaning-k.md). The place kept is the slot in which d + e falls: d how far the
thing is from home, e an error drawn by a law alike at every place, its width 1. Home is always an edge. 'Side alone' is
K = 2. The thing wanders by m between reads, no way preferred. Streams made for it: no evidence about the world."""
import math
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.stats import norm, laplace, cauchy, uniform
LAW={"sharp":None,"bell":norm(),"two-sided exponential":laplace(),"Cauchy":cauchy(),"straight, with ends":uniform(-1,2)}
def edges(width): return np.array([-np.inf,0,np.inf]) if width is None else np.concatenate(([-np.inf],np.arange(-round(5/width),round(5/width)+1)*width,[np.inf]))
def table(law,E,d):
    "chance of each slot, the thing at d (rows: slots)"
    d=np.asarray(d,float)
    if law=="sharp": return np.array([(d>=a)&(d<b) for a,b in zip(E[:-1],E[1:])],float)
    F=LAW[law].cdf; return np.diff(np.array([F(e-d) if np.isfinite(e) else np.full(d.shape,float(e>0)) for e in E]),axis=0)
def steps(law,E,m):
    """a step for each slot, home alone kept: the mean of d where that slot is kept, d falling about home by a bell of
    variance V; V is the one at which the mean square step is m^2, so that home neither gains on the thing nor loses it"""
    z=np.linspace(-7,7,2801); q=norm.pdf(z); q/=q.sum(); lo,hi=m*m,4.
    for _ in range(50):
        V=math.sqrt(lo*hi); L=table(law,E,z*math.sqrt(V)); p=L@q; s=(L@(q*z*math.sqrt(V)))/np.maximum(p,1e-300)
        lo,hi=(lo,V) if (p*s*s).sum()>m*m else (V,hi)
    return s
def info(law,E):
    h=1e-4; p=table(law,E,[0.])[:,0]; g=(table(law,E,[h])[:,0]-table(law,E,[-h])[:,0])/(2*h); return float((g[p>1e-12]**2/p[p>1e-12]).sum())
def draw(law,rng,n): return np.zeros(n) if law=="sharp" else LAW[law].rvs(n,random_state=rng)

def home_alone(a):
    law,width,m,kind,seed=a; E=edges(width); rng=np.random.default_rng(seed); N=6000; T=int(1200)
    if kind=="score": s=steps(law,E,m)
    elif kind=="odd": s=m*np.sign(np.arange(len(E)-1)-(len(E)-2)/2)*(1+np.abs(np.arange(len(E)-1)-(len(E)-2)/2))/2  # any steps at all
    else: s=m*kind*np.where(np.arange(len(E)-1)<(len(E)-1)//2,-1.,1.)                                               # one size, by the side
    d=np.zeros(N); A=B=C=0.; n=0; H=np.zeros(N)
    for t in range(T):
        x=s[np.searchsorted(E,d+draw(law,rng,N),side="right")-1]
        if t>=T//3: A+=np.mean(d*x); B+=np.mean(x*x); C+=np.mean(d*d); n+=1
        d=d-x+m*rng.standard_normal(N)
    return A/n,B/n,math.sqrt(C/n)

def whole(a):
    "home at the mean of all that is known"
    law,width,m,seed=a; E=edges(width); rng=np.random.default_rng(seed); N=160; G=512; T=900
    X=6 if law!="sharp" else 8*m; dx=2*X/G; x=(np.arange(G)-G/2+.5)*dx; L=table(law,E,x); f=np.fft.rfftfreq(G,dx); ker=np.exp(-2*(np.pi*f*m)**2)
    v=.3 if law!="sharp" else m; p=np.tile(np.exp(-x*x/2/v**2),(N,1)); p/=p.sum(1,keepdims=True); d=v*rng.standard_normal(N); P=Q=0.; n=0
    for t in range(T):
        k=np.searchsorted(E,d+draw(law,rng,N),side="right")-1; V0=np.mean(d*d)
        p=p*L[k]; p/=p.sum(1,keepdims=True); mu=(p*x).sum(1)
        if t>=T//4: P+=V0; Q+=np.mean(mu*mu); n+=1
        p=np.maximum(np.fft.irfft(np.fft.rfft(p,axis=1)*ker*np.exp(2j*np.pi*f*mu[:,None]),G,axis=1),0); p/=p.sum(1,keepdims=True)
        d=d-mu+m*rng.standard_normal(N)
    return P/n,Q/n

if __name__=="__main__":
    m=.1; W=(None,2,1,.5); name=lambda w:"side alone" if w is None else f"slots {w:g} wide"
    laws=list(LAW)[1:]; cs=[("sharp",None)]+[(l,w) for l in laws for w in W]
    with ProcessPoolExecutor(4) as ex:
        wh=ex.map(whole,[(l,w,m,k) for l,w in cs for k in range(6)])
        j1=[(l,w,m,kind,7) for l,w in (("bell",1),("Cauchy",1),("straight, with ends",.5)) for kind in ("odd",.5,2)]; r1=ex.map(home_alone,j1)
        r2=ex.map(home_alone,[(l,w,m,"score",k) for l,w in cs[1:] for k in range(2)]); r3=ex.map(home_alone,[(l,None,m,1,9+k) for l in laws for k in range(2)])
        wh,r1,r2,r3=map(list,(wh,r1,r2,r3))
    print(f"m = {m}, the lean's width 1\nA. Any step for each place, at any K: mean of d times the step, against (mean square step + m^2)/2")
    for j,(a,b,c) in zip(j1,r1):
        print(f"   {j[0]:22s} {name(j[1]):16s} {'steps growing with the place' if j[3]=='odd' else 'one size, '+format(j[3],'g')+' m':30s} {a:.5f}  {(b+m*m)/2:.5f}"); assert abs(a/((b+m*m)/2)-1)<.02
    print("\nB. Home at the mean of all that is known: its step's root mean square, over m. By a step for each place, home alone kept")
    print("   lean                   places           step/m         home off, whole record   home alone, a step a place   gain on side alone: here; for m very small")
    q=0; base={}
    for i,(l,w) in enumerate(cs):
        a=np.array(wh[6*i:6*i+6]); V=a[:,0]; Q=a[:,1]; se=V.std(ddof=1)/math.sqrt(6); r=math.sqrt(V.mean())
        s=f"   {l:22s} {name(w):16s} {math.sqrt(Q.mean())/m:.3f}+-{Q.std(ddof=1)/math.sqrt(6)/2/math.sqrt(Q.mean())/m:.3f}   {r/m:.3f}+-{se/2/r/m:.3f}"
        if i:
            h=math.sqrt(np.mean([z[2]**2 for z in r2[2*(i-1):2*i]])); I=info(l,edges(w)); base.setdefault(l,(I,r)); s+=f"           {h/m:.3f}                {base[l][1]/r:.2f}; "+("no most" if l[0]=="s" and w is not None and w<2 else f"{(I/base[l][0])**.25:.2f}")
        print(s); assert abs(math.sqrt(Q.mean())/m-1)<.03
    print("\nC. One step of m by the side alone, home off (over m): "+", ".join(f"{l} {math.sqrt((r3[2*i][2]**2+r3[2*i+1][2]**2)/2)/m:.3f}" for i,l in enumerate(laws)))
    print("\nD. The most any number of places can gain over the side alone, a wide lean: (I/I side)^(1/4)")
    print(f"   two-sided exponential 1; Cauchy {(.5*math.pi**2/4)**.25:.3f}; bell {(math.pi/2)**.25:.3f}; straight with ends: no most")
