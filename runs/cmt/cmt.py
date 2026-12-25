"""CMT: does what a comet keeps from one passage set its next wait, and to what depth? (plans/cmt-plan.md)
The kick is worked from mechanics alone: the Sun, one planet on a round path, a weightless comet on Halley's path of
today. AU, years, degrees where printed. No date of any passage is in this file."""
import sys
import numpy as np
from multiprocessing import Pool
G=4*np.pi**2; PL={'J':(1/1047.35,5.2026),'S':(1/3497.9,9.5549)}                    # mass over the Sun's, distance
q,ecc=0.5860,0.96714; inc,node,peri=np.radians([162.26,58.42,111.33]); W0=(1-ecc)/q  # W0: one over the half-length
c,s=np.cos,np.sin
P_=np.array([c(node)*c(peri)-s(node)*s(peri)*c(inc), s(node)*c(peri)+c(node)*s(peri)*c(inc), s(peri)*s(inc)])
Q_=np.array([-c(node)*s(peri)-s(node)*c(peri)*c(inc), -s(node)*s(peri)+c(node)*c(peri)*c(inc), c(peri)*s(inc)])
LP=np.arctan2(P_[1],P_[0])                                                         # longitude of the passage
rate=lambda p: np.sqrt(G*(1+PL[p][0])/PL[p][1]**3)
wait=lambda w,M=G: 2*np.pi/np.sqrt(M)*w**-1.5
size=lambda T,M=G: (2*np.pi/np.sqrt(M)/T)**(2/3)
def sky(t,ph,pls):
    """Where the Sun and the planets stand about their middle, and how fast the Sun goes; ph a dict of longitudes."""
    M=1+sum(PL[p][0] for p in pls); r={}; sun=0; sv=0
    for p in pls:
        a=ph[p]+rate(p)*t; r[p]=PL[p][1]*np.stack([c(a),s(a),0*a]); sun=sun-PL[p][0]/M*r[p]; sv=sv-PL[p][0]/M*PL[p][1]*rate(p)*np.stack([-s(a),c(a),0*a])
    return sun,sv,{p:r[p]+sun for p in pls},M
def acc(x,t,ph,pls):
    sun,_,r,_M=sky(t,ph,pls); d=x-sun; rs=np.sqrt(np.sum(d*d,0)); a=-G*d/rs**3; h=.02*np.pi*rs**1.5/np.sqrt(G)
    for p in pls:
        k=x-r[p]; rk=np.sqrt(np.sum(k*k,0)); a=a-G*PL[p][0]*k/rk**3; h=np.minimum(h,.018*rk**1.5/np.sqrt(G*PL[p][0])+1e-4)
    return a,h,rs
def step(x,v,t,ph,pls,way,go,fine=1.):
    a1,h,_=acc(x,t,ph,pls); h=way*h*go*fine; a2=acc(x+h/2*v,t+h/2,ph,pls)[0]; v2=v+h/2*a1; a3=acc(x+h/2*v2,t+h/2,ph,pls)[0]; v3=v+h/2*a2
    a4=acc(x+h*v3,t+h,ph,pls)[0]; v4=v+h*a3; return x+h/6*(v+2*v2+2*v3+v4),v+h/6*(a1+2*a2+2*a3+a4),t+h
def begin(ph,pls,w):
    sun,sv,_,M=sky(0.*ph[pls[0]],ph,pls); return q*P_[:,None]+sun, np.sqrt(G*(2/q-w))*Q_[:,None]+sv, M
def kick(p,n=720,fine=1.):
    """The energy (as one over the half-length) a passage adds, for n places of the planet from the passage's longitude."""
    ph={p:LP+np.arange(n)*2*np.pi/n}; out=[]
    for way in (1,-1):
        x,v,M=begin(ph,[p],W0); t=np.zeros(n); go=np.ones(n,bool)
        while go.any(): x,v,t=step(x,v,t,ph,[p],way,go,fine); go&=np.sqrt(np.sum(x*x,0))<34
        out.append(2/np.sqrt(np.sum(x*x,0))-np.sum(v*v,0)/G/M)
    return out[0]-out[1]
def at(F,a): n=len(F); u=(a%(2*np.pi))/(2*np.pi)*n; i=np.floor(u).astype(int)%n; f=u-np.floor(u); return F[i]*(1-f)+F[(i+1)%n]*f
def made(seed,n=60,passes=30):
    """Made comets carried through 30 passages under the Sun, Jupiter and Saturn: the dates, and the two planets' places."""
    r=np.random.default_rng(seed); ph={p:r.uniform(0,2*np.pi,n) for p in PL}; pls=['J','S']; w=size(r.uniform(74.4,79.3,n)); x,v,_=begin(ph,pls,w)
    t=np.zeros(n); T=np.zeros((passes,n)); k=np.ones(n,int); go=np.ones(n,bool); sun,sv,_,_=sky(t,ph,pls); u=np.sum((x-sun)*(v-sv),0); u[:]=1
    for _ in range(400000):
        X,V,t1=step(x,v,t,ph,pls,1,go); sun,sv,_,_=sky(t1,ph,pls); u1=np.sum((X-sun)*(V-sv),0); hit=go&(u<0)&(u1>=0)
        T[k[hit],np.where(hit)[0]]=(t+(t1-t)*(-u)/(u1-u+1e-300))[hit]; k=k+hit; go=k<passes; out=np.sqrt(np.sum(X*X,0))>90; go=go&~out
        x,v,t,u=X,V,t1,np.where(u1==0,u,u1)
        if not go.any(): break
    ok=k==passes; return T[:,ok],{p:ph[p][ok]+rate(p)*T[:,ok]-LP for p in PL}
def read(T,pl,F):
    """From the dates (passages down, comets across) and the planets' places at them, the figures of the plan."""
    W=np.diff(T,axis=0); w=size(W); got=w[1:]-w[:-1]; a={p:pl[p][1:-1] for p in PL}; fJ=at(F['J'],a['J']); fS=at(F['S'],a['S'])
    n=W.shape[1]; res={}
    res['side']=np.mean(np.sign(got)==np.sign(fJ),0)
    res['corr']=np.array([np.corrcoef(got[:,i],fJ[:,i])[0,1] for i in range(n)])
    rm=lambda e: np.sqrt(np.mean(e*e,0))
    res['kept wait alone']=rm(W[1:]-W[:-1]); res['even waits']=rm(W[1:]-W.mean(0))
    res['kept and Jupiter']=rm(W[1:]-wait(w[:-1]+fJ)); res['kept, Jupiter, Saturn']=rm(W[1:]-wait(w[:-1]+fJ+fS))
    res['Jupiter alone']=rm(W[1:]-wait(size(W.mean(0))+fJ))
    # run on without looking again: from each of the first starts, passages till Jupiter is told a quarter round wrong
    PJ=2*np.pi/rate('J'); L=[]
    for st in range(0,W.shape[0]-8):
        ww=w[st].copy(); t=T[st+1].copy(); left=np.zeros(n); on=np.ones(n,bool)
        for j in range(st+1,W.shape[0]):
            g={p:pl[p][st+1]+rate(p)*(t-T[st+1]) for p in PL}; ww=ww+at(F['J'],g['J'])+at(F['S'],g['S']); t=t+wait(ww); on&=abs(t-T[j+1])<PJ/4; left+=on
        L.append(np.where(on,np.nan,left))
    L=np.array(L); res['passages told ahead']=np.array([np.nanmedian(L[:,i]) if np.isfinite(L[:,i]).any() else np.nan for i in range(n)])
    return res
if __name__=='__main__':
    F={p:kick(p) for p in PL}; fine=kick('J',72,.5)
    print(f"Steps halved, Jupiter's kick changes by {np.max(abs(fine-F['J'][::10]))/np.max(abs(F['J'])):.0e} of its largest. Today's wait {wait(W0):.1f} years; the passage at longitude {np.degrees(LP)%360:.0f}")
    for p in PL: print(p,f"kick from {F[p].min()*1e3:.2f} to {F[p].max()*1e3:.2f}, spread {F[p].std()*1e3:.2f}, in thousandths of one over the half-length")
    print('The next wait less the last, in years, by where Jupiter stands past the place of the passage:',*(f'{d}:{wait(W0+F["J"][2*d]/2)-wait(W0-F["J"][2*d]/2):.2f}' for d in range(0,360,20)))
    d=np.gradient(F['J'],2*np.pi/720); S=-rate('J')*1.5*wait(W0)/W0*d
    print(f'S, how much the next place answers to this one: under 0 (brought back) at {np.mean(S<0):.2f} of the places, from {S.min():.2f} to {S.max():.1f}; within 0 and -4 at {np.mean((S<0)&(S>-4)):.2f}')
    r=np.random.default_rng(1); n=4000; a=r.uniform(0,2*np.pi,n); w=np.full(n,W0); da=np.ones(n); dw=np.zeros(n); lg=np.zeros(n); dF=d; cnt=0
    for k in range(400):
        w2=w+at(F['J'],a); dw=dw+at(dF,a)*da; ok=(w2>.02); w=np.where(ok,w2,W0); da=da-rate('J')*1.5*wait(w)/w*dw; a=a+rate('J')*wait(w)
        m=np.hypot(da,dw/w); lg+=np.log2(m); da/=m; dw/=m; cnt+=1
        if k==27: print(f'A small gap doubles {np.median(lg)/28:.2f} times a passage over the first 28 (Jupiter alone; the middle of {n} starts; nine in ten {np.percentile(lg,5)/28:.2f} to {np.percentile(lg,95)/28:.2f})')
    with Pool(4) as pool: M=pool.map(made,range(8),chunksize=1)
    R=[read(T,pl,F) for T,pl in M]; print('Made comets that came back 30 times:',sum(T.shape[1] for T,_ in M),'of 480')
    for k in R[0]:
        v=np.concatenate([r_[k] for r_ in R]); print(f'  {k:24s} middle {np.nanmedian(v):6.2f}   95 in 100 from {np.nanpercentile(v,2.5):6.2f} to {np.nanpercentile(v,97.5):6.2f}')
    g=lambda k: np.concatenate([r_[k] for r_ in R]); b=g('kept, Jupiter, Saturn')
    for x in ('kept wait alone','even waits','Jupiter alone','kept and Jupiter'): z=b/g(x); print(f'  all three over {x:18s} middle {np.median(z):.2f}   95 in 100 under {np.percentile(z,95):.2f}, 97.5 under {np.percentile(z,97.5):.2f}')
