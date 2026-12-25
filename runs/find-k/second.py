"""R1854 run again after a second Claude checked it from scratch (25 December 2026; plans/find-k.md, "What the second check found").
The rule: the next read's places f times as wide as home's last step, f = 1; K whole, 2 at least, places no narrower than 1e-200. Moves of
root mean square 1 in units where the ring is 2 pi / m round, m = 0.002. Streams made for it, no evidence about the world."""
import math
from fractions import Fraction as Fr
from concurrent.futures import ProcessPoolExecutor
import numpy as np
m=.002; PI=math.pi
def mix(*pv):
    p=np.array([a for a,_ in pv],float); v=np.array([b for _,b in pv],float); mu=(p*v).sum(); r=((p*v*v).sum())**.5; return p/p.sum(),v/r,mu
BIG=mix((.97,0),(.015,20),(.015,-20)); BIG1=mix((.485,1),(.485,-1),(.015,20),(.015,-20)); LOP=mix((1/11,10),(10/11,-1))
pat=lambda a:np.array(a,float)/np.mean(np.square(np.array(a,float)))**.5
PAT={"to and fro":pat([1,-1]),"one way, 1 then 3":pat([1,3]),"+ + - and three rests":pat([1,1,-1,0,0,0])}
def mv(l,t,rng,N):
    if l=="a bell": return rng.standard_normal(N)
    if l.startswith("rests"): q=float(l.split()[1])/100; return (rng.random(N)>q)*rng.standard_normal(N)/(1-q)**.5
    if l=="falls off alike, resting 7 in 10": return (rng.random(N)<.3)*rng.laplace(0,(1/.6)**.5,N)
    if l=="3 in 100 twenty times larger": p,v,_=BIG1; return rng.choice(v,N,p=p)
    if l=="+10 one in 11, else -1": p,v,_=LOP; return rng.choice(v,N,p=p)
    v=PAT[l]; return np.full(N,v[t%len(v)])
def run(a):
    l,f,k0,fix,T,seed=a; rng=np.random.default_rng(seed); N=8000; R=PI/m; b=rng.uniform(-R,R,N) if k0!=1000 else rng.uniform(-2,2,N); k=np.full(N,float(k0)); L=[];B=[];A=[];I=[];Km=[]
    for t in range(T):
        K=np.maximum(2,np.round(k)); s=R/K; i=np.floor(b/s); st=(i+.5)*s; d=b-st
        if not fix: k=R/(f*np.maximum(np.abs(st),1e-200))
        b=d+mv(l,t,rng,N); b=(b+R)%(2*R)-R
        if t>=T//3: L.append(np.mean(s*s)/12); A.append(np.mean(d*d)); B.append(np.mean(b*b)); I.append(np.clip(i[:2000],-60,60)); Km.append(np.median(K))
    c=np.unique(np.concatenate(I),return_counts=True)[1]; c=c/c.sum(); n=len(L); g=np.array_split(np.array(L),10)
    return np.mean(L),np.std([x.mean() for x in g])/10**.5,np.mean(B),-(c*np.log2(c)).sum(),np.median(Km),max(Km)
def still(k0,reads=9):
    "a thing that holds still, exactly: every place it could be in, as a share of the ring; bits each read leaves on the mean, the side in it"
    st=[(Fr(-1,2),Fr(1,2),k0,Fr(1))]; out=[]
    for r in range(reads):
        nx=[]; h=0.
        for lo,hi,K,w in st:
            s=Fr(1,2*K); i=math.floor(lo/s)
            while i*s<hi:
                a,b=max(lo,i*s),min(hi,(i+1)*s)
                if b>a: q=(b-a)/(hi-lo); h-=float(w)*float(q)*math.log2(q); c=(i+Fr(1,2))*s; nx.append((a-c,b-c,max(2,round(Fr(1,2)/abs(c))),w*q))
                i+=1
        D={}
        for a,b,K,w in nx: D[(a,b,K)]=D.get((a,b,K),0)+w
        st=[(*x,w) for x,w in D.items()]; out.append(round(h,2))
    return out
if __name__=="__main__":
    laws=["a bell","rests 90","rests 93","falls off alike, resting 7 in 10","+10 one in 11, else -1","3 in 100 twenty times larger"]+list(PAT)
    J=[(l,1.,2,False,1500,1) for l in laws]+[("rests 99",1.,2,False,1500,1)]+[(l,f,2,False,1000,2) for f in (.5,.75) for l in ("a bell","rests 90")]+[(l,1.,K,True,300,3) for l in ("a bell","rests 90") for K in (100000,)]+[("a bell",f,k0,False,1200,4) for f in (1.6,1.7) for k0 in (2,1000)]
    with ProcessPoolExecutor(4) as e: R=iter(list(e.map(run,J,chunksize=1)))
    it=iter(J)
    print(f"A. The loss over the move's mean square M; a twelfth is {1/12:.4f}, a ninth {1/9:.4f}; and missed before the next read, over M; the bits the place kept has at most (places past 60 taken together)")
    for _ in range(10): a=next(it); r=next(R); print(f"   {a[0]:34s} {r[0]:.4f} +- {r[1]:.4f}   missed {r[2]:.3f}   bits {r[3]:.2f}   median K {r[4]:.3g}, largest median {r[5]:.3g}")
    print("\nB. Places f times the step: the loss over M, and f^2/(12(1 - f^2/4))")
    for _ in range(4): a=next(it); r=next(R); f=a[1]; print(f"   f = {f:<5g} {a[0]:10s} {r[0]:.4f} +- {r[1]:.4f}   {f*f/12/(1-f*f/4):.4f}")
    print("\nC. K held at 100,000: missed over M, and bits at most (places past 60 taken together)")
    for _ in range(2): a=next(it); r=next(R); print(f"   {a[0]:10s} {r[2]:.3f}   {r[3]:.2f}")
    print("\nD. f of 1.6 and 1.7, begun at K = 2, and at K = 1,000 with home already near the thing: median K")
    for _ in range(4): a=next(it); r=next(R); print(f"   f = {a[1]} from {a[2]}: {r[4]:.3g}")
    print("\nE. A thing that holds still: the bits each read leaves on the mean, right round, the side of home among them, by the K begun with")
    for k0 in (2,3,4,8): print(f"   K = {k0}:",still(k0))
    n=20000001; print("\nF. A move of half a place: the step's mean square in places squared, the thing even over one of the next read's places, and over two of them (as after a step of half a place)")
    for w in (1,2): u=(np.arange(n//10)+.5)/(n//10)*w-w/2; c=np.floor(.5+u)+.5; print(f"   over {w}: {np.mean(c*c):.4f}")
