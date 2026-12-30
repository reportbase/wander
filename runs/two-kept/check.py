"""Jayant's rule in the cycle: the next width from the place kept and the old width apart, against home's last step alone (plans/two-kept.md).
T is the memory: w'^2/f^2 is a mean of home's steps squared, W <- W + (s^2 - W)/T. T = 1 the last step, T = 2 Jayant's, T = 10 what section 5 took.
Bits are what the place kept leaves given every place before it, the spread followed on J pieces of the place, as runs/one-rule/samebits.py
counts them. Cost = bits + half log2 of the loss over the moves' mean square. On a line, for moves small beside the ring, every place there.
Streams made for it, no evidence about the world. About a minute."""
import math,os,sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","one-rule"))
from samebits import LAWS,MS
def count(a):
    nm,T,f,every,seed=a; parts,atoms=LAWS[nm]; g0=1/math.sqrt(sum(s*MS[k] for s,k in parts)+sum(s*v*v for s,v in atoms)); r0=np.random.default_rng(seed)
    n=200; J=24; long="99" in nm or "1,000" in nm; T0,T1=60,(1060 if long else 460)
    P=np.array([s for s,_ in parts]+[s for s,_ in atoms]); cut=np.cumsum(P/P.sum()); u=np.arange(J+1)/J-.5; c=(u[1:]+u[:-1])/2
    r=r0.uniform(-.25,.25,n); w=np.full(n,f); pw=w.copy(); W=np.ones(n); p=np.full((n,J),1./J); H=[];L=[];B=[]
    for t in range(T1):
        size=1. if not every or (t//every)%2==0 else 16.; g=g0*size
        which=np.minimum(np.searchsorted(cut,r0.random(n)),len(P)-1); m=np.zeros(n)
        for i,(s,q) in enumerate(parts): m=np.where(which==i,{"n":r0.standard_normal(n),"l":r0.laplace(0,1,n),"u":r0.uniform(-1,1,n)}[q],m)
        for i,(s,v) in enumerate(atoms): m=np.where(which==i+len(parts),v,m)
        x=r+g*m; d=(np.floor(x/w)+.5)*w; hi=d[:,None]+u*w[:,None]; lo=u*pw[:,None]; q=np.zeros((n,J))
        for s,kd in parts:
            if kd=="u":
                G=lambda z: np.where(z>1,z,np.where(z<-1,0.,(z+1)**2/4)); z=(hi[:,:,None]-lo[:,None,:])/g; D=G(z); Q=(D[:,1:,:-1]-D[:,1:,1:]-D[:,:-1,:-1]+D[:,:-1,1:])/(pw[:,None,None]/J/g)
            else:
                z=(d[:,None]+c*w[:,None])[:,:,None]/g-(c*pw[:,None])[:,None,:]/g; Q=(np.exp(-z*z/2)*.3989422804 if kd=="n" else np.exp(-abs(z))/2)*(w[:,None,None]/J/g)
            q+=s*(Q*p[:,None,:]).sum(2)
        for s,v in atoms:
            b=lo+g*v; O=np.minimum(hi[:,1:,None],b[:,None,1:])-np.maximum(hi[:,:-1,None],b[:,None,:-1]); q+=s*(np.clip(O,0,None)*p[:,None,:]).sum(2)/(pw[:,None]/J)
        tot=np.maximum(q.sum(1),1e-300); p=np.where(tot[:,None]>1e-250,q/tot[:,None],1./J); r=x-d
        pw=w; W=W+(d*d-W)/T; w=np.maximum(f*np.sqrt(W),1e-12)
        if t>=T0: H.append(-np.log2(np.maximum(tot,1e-15)).mean()); L.append((pw*pw).mean()/12/size**2); B.append((w>np.abs(d)*(1+1e-9)).mean())
    h,l=np.mean(H),np.mean(L); return h,l,h+math.log2(l)/2,np.mean(B)
def ring(a):
    "a strict to and fro, or a bell, on the ring, K whole; cost by log2 K, since each place is one of 2K alike"
    kind,T,f,m=a; r=np.random.default_rng(2); x=0.; h=.13; w=.25; W=w*w; lk=l=o=0.; n=60000; z=r.standard_normal(n)*m; q=0
    for t in range(n):
        x+=z[t] if kind=="bell" else (m if t%2 else -m); d=(x-h+1)%2-1; K=max(2,math.ceil(1/w-1e-9)); v=1/K; s=(math.floor(d/v)+.5)*v; h+=s; W+=(s*s-W)/T; w=max(f*math.sqrt(W),1e-9)
        if t>200: lk+=math.log2(K); l+=v*v/12/m/m; o+=(d-s)**2/m/m; q+=1
    return lk/q,l/q,lk/q+math.log2(l/q)/2,o/q
def still(a):
    "a thing that holds still, exact fractions of its square where T is whole: bits of narrowing a read, over 40 reads and many starts"
    T,f=a; r=np.random.default_rng(3); x=r.uniform(-.5,.5,4000).astype(np.longdouble); W=np.ones(4000,np.longdouble); n=16 if T==1 else 40
    for t in range(n): w=f*np.sqrt(W); s=(np.floor(x/w)+.5)*w; x=x-s; W=W+(s*s-W)/T
    return float(-np.log2(W).mean()/2/n)
if __name__=="__main__":
    Ts=(1,2,10); J=[(nm,T,f,0,4) for nm in LAWS for f in (1.,.5) for T in Ts]; Js=[("a bell",T,f,0,s) for f in (1.,.5) for T in (1.5,3,5,30) for s in (4,)]
    Jc=[("a bell",T,f,e,4) for e in (20,5,60) for f in (1.,.5) for T in Ts]; Jr=[("a bell",T,1.,0,s) for T in Ts for s in (5,6)]; R=[(k,T,f,m) for k in ("to and fro","bell") for m in (.01,.1) for f in (1.,.5) for T in Ts]
    with ProcessPoolExecutor(4) as e: A=dict(zip(J+Js+Jc+Jr,e.map(count,J+Js+Jc+Jr))); O=dict(zip(R,e.map(ring,R)))
    print("1, 2. No move told by the ones before. Cost in bits a read at the same loss, less is better: last step, Jayant's, mean of ten; then what Jayant's saves")
    for f in (1.,.5):
        print(f"  places {f} of a steady step")
        for nm in LAWS: c=[A[nm,T,f,0,4] for T in Ts]; print(f"    {nm:30s} "+"  ".join(f"{x[2]:6.2f}" for x in c)+f"   saves {c[0][2]-c[1][2]:+.2f}   (bits {c[0][0]:.2f} {c[1][0]:.2f} {c[2][0]:.2f}; loss {c[0][1]:.4f} {c[1][1]:.4f} {c[2][1]:.4f})")
    print("   a bell again, two other seeds, at 1: "+"; ".join("  ".join(f"{A['a bell',T,1.,0,s][2]:.3f}" for T in Ts) for s in (5,6)))
    for f in (1.,.5): print(f"   a bell by memory, at {f}: "+"  ".join(f"T={T}: {A['a bell',T,f,0,4][2]:.2f}" for T in (1,1.5,2,3,5,10,30)))
    print("3. A thing that holds still, bits of narrowing a read: "+"; ".join(f"at {f}: "+", ".join(f"T={T} {still((T,f)):.3f}" for T in Ts) for f in (1.,.5))+f"; worked for T=2, half its step always: {-math.log2(.625)/2:.3f}, {-math.log2(.53125)/2:.3f}")
    print("4. On the ring, K whole, cost by log2 K: last step, Jayant's, mean of ten")
    for k in ("to and fro","bell"):
        for m in (.01,.1):
            for f in (1.,.5): print(f"    {k:11s} move {m:4} at {f}: "+"  ".join(f"{O[k,T,f,m][2]:6.2f}" for T in Ts)+"   (log2 K "+" ".join(f"{O[k,T,f,m][0]:.2f}" for T in Ts)+"; home off after a read, mean square over the move's "+" ".join(f"{O[k,T,f,m][3]:.4f}" for T in Ts)+")")
    print("5. A bell whose size goes sixteenfold up and down: last step, Jayant's, mean of ten")
    for e_ in (5,20,60):
        for f in (1.,.5): print(f"    every {e_:2d} reads, at {f}: "+"  ".join(f"{A['a bell',T,f,e_,4][2]:6.2f}" for T in Ts))
    print("6. Reads after which the next places are wider than home's last step, by a bell, at 1: "+", ".join(f"T={T} {A['a bell',T,1.,0,4][3]:.2f}" for T in Ts)+"; at 0.5: "+", ".join(f"T={T} {A['a bell',T,.5,0,4][3]:.2f}" for T in Ts))
    # 7. Home cannot run away, whatever the memory: r^2 + (T/2)W falls, at 1, by at least w^2/8 less the moves' own mean square, r home's miss after a read.
    # With y the near edge of the kept place in places, the fall in w^2 is a + y^2 - 1/4 - a(y+1/2)^2 with a = 1/2, that is (2y-1)^2/8, least 1/8 at y = 0 and 1.
    from fractions import Fraction as F
    a=F(1,2); print("7. The fall in parts of w^2 for y = 0..5 (exact): "+" ".join(str(a+y*y-F(1,4)-a*(y+F(1,2))**2) for y in range(6))+"; so the mean of w^2 is at most 8 moves' mean square, the loss at most 2/3 of it, at any T")
