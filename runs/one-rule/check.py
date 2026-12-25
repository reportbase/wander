"""One rule for a thing that holds still and one that moves (plans/one-rule.md): the next read's places f times as wide as home's last
step (R1854 has f = 1), against R1856's width by the mean of T steps. K whole, 2 at least. Moves of root mean square 1, the ring 2 pi / m
round, m = 0.0005; no place narrower than 1e-9, so that a machine's figures do. Streams made for it, no evidence about the world."""
import math,random
from fractions import Fraction as Fr
from concurrent.futures import ProcessPoolExecutor
import numpy as np
R=math.pi/.0005
def D(*pv):
    p=np.array([a for a,_ in pv],float); v=np.array([b for _,b in pv],float); p/=p.sum(); return np.cumsum(p),v/(p*v*v).sum()**.5
C={"one size":D((1,1),(1,-1)),"one size or a rest":D((1,1),(1,0)),"+10 one in 11, else -1":D((1,10),(10,-1)),"3 in 100 twenty times larger":D((48.5,1),(48.5,-1),(1.5,20),(1.5,-20)),
 "1 in 1,000 fifty times larger":D((499.5,1),(499.5,-1),(.5,50),(.5,-50)),"one size, rests 90":D((5,1),(5,-1),(90,0)),"one size, rests 99":D((.5,1),(.5,-1),(99,0))}
LAWS=["a bell","even","falls off alike","a bell, rests 90","a bell, rests 99"]+list(C)
def width(w,st,k,q): return np.abs(st)*q if k=="f" else np.sqrt(w*w+(st*st-w*w)/q)
def run(a):
    l,k,q,cap,scale=a; rng=np.random.default_rng(3); N=2500; n=2500; b=rng.uniform(-1,1,N)*scale; w=np.full(N,1.*scale); S=[];B=[];F=[]
    for t in range(n):
        w=R/np.maximum(2,np.round(R/np.maximum(w,1e-9))); i=np.floor(b/w)
        if cap: i=np.clip(i,-cap,cap-1)
        st=(i+.5)*w; d=b-st; w=width(w,st,k,q)
        if l in C: c,v=C[l]; m=v[np.minimum(np.searchsorted(c,rng.random(N)),len(v)-1)]
        elif l=="even": m=(rng.random(N)-.5)*12**.5
        elif l[:5]=="falls": m=rng.laplace(0,.5**.5,N)
        else: r=float(l.split()[-1])/100 if "rests" in l else 0; m=(rng.random(N)>=r)*rng.standard_normal(N)/(1-r)**.5
        b=d+m*scale
        if cap: b=(b+R)%(2*R)-R
        if t>=n//4: S.append(np.mean(w**2)/12); B.append(np.mean(b*b)); F.append(np.where(i<0,-i,i+1)[:500])
    return np.mean(S)/scale**2,np.mean(B)/scale**2,np.percentile(np.concatenate(F),99.9)
def patterns(a):
    "the worst of many patterns, each gone through over and over by 40 things begun at different places"
    k,q,seed=a; r=random.Random(seed); out=[]
    for _ in range(100):
        p=[r.choice((-3,-2,-1,-1,0,0,1,1,2,3)) if r.random()<.5 else r.gauss(0,1) for _ in range(r.randint(1,7))]
        if not any(p): p=[1]
        s=(sum(x*x for x in p)/len(p))**.5; p=[x/s for x in p]; b=np.random.default_rng(seed).uniform(-1,1,40); w=np.full(40,1.); L=0.;B=0.;n=0
        for t in range(700):
            w=R/np.maximum(2,np.round(R/np.maximum(w,1e-9))); st=(np.floor(b/w)+.5)*w; d=b-st; w=width(w,st,k,q); b=d+p[t%len(p)]
            if t>=280: L+=np.mean(w*w)/12; B+=np.mean(b*b); n+=1
        out.append((L/n,B/n,p))
    return out
def still(f,k0,reads):
    "a thing that holds still, exactly: bits each read leaves on the mean, every place it could be in a share of the ring"
    st={(Fr(-1,2),Fr(1,2),k0):Fr(1)}; out=[]
    for _ in range(reads):
        nx={}; h=0.
        for (lo,hi,K),p in st.items():
            s=Fr(1,2*K); i=math.floor(lo/s)
            while i*s<hi:
                a,b=max(lo,i*s),min(hi,(i+1)*s)
                if b>a:
                    q=(b-a)/(hi-lo); h-=float(p)*float(q)*math.log2(q); c=(i+Fr(1,2))*s; key=(a-c,b-c,max(2,round(Fr(1,2)/(f*abs(c))))); nx[key]=nx.get(key,0)+p*q
                i+=1
        st=nx; out.append(h)
    return out
def lean(f):
    "an answer that leans: the place kept is the one a blurred thing falls in, blur 1; a thing that holds still"
    rng=np.random.default_rng(8); b=rng.uniform(-50,50,4000); w=np.full(4000,50.); L=[]
    for t in range(3000):
        w=R/np.maximum(2,np.round(R/w)); st=(np.floor((b+rng.standard_normal(4000))/w)+.5)*w; b=b-st; w=f*np.abs(st)
        if t>1000: L.append(np.mean(w*w)/12)
    return np.mean(L)
def grow(f):
    "the move grows sixteen times at a read: the width against what it comes to, 1, 2, 3, 4 reads after"
    rng=np.random.default_rng(9); b=rng.uniform(-1,1,20000); w=np.full(20000,1.); o=[]
    for t in range(60):
        st=(np.floor(b/w)+.5)*w; b=b-st+rng.standard_normal(20000)*(16 if t>=40 else 1); w=f*np.abs(st); o.append(np.mean(w*w)**.5)
    e=np.mean(o[52:]); return [x/e for x in o[40:45]]
if __name__=="__main__":
    RU=[("f",1.),("f",.75),("f",.5),("f",.25),("T",10)]
    J=[(l,k,q,0,1.) for k,q in RU for l in LAWS]; CP=[(k,q) for k,q in RU if q!=.75 and q!=.25]; CL=["a bell","falls off alike"]; X=[(l,k,q,c,1.) for k,q in CP for c in (2,4,8,16) for l in CL]+[("a bell","f",.5,0,s) for s in (100.,.01)]
    PJ=[(k,q,s) for k,q in RU for s in range(4)]
    with ProcessPoolExecutor(4) as e:
        P=e.map(patterns,PJ); O=dict(zip(J+X,e.map(run,J+X,chunksize=2))); P=dict(zip(PJ,P))
    print("A. Twelve laws, no move told by the ones before: loss over M, least and most; missed before the next read over M; the farthest place kept, 999 reads in 1,000. And 400 patterns gone through over and over")
    for k,q in RU:
        r=[O[l,k,q,0,1.] for l in LAWS]; p=sum((P[k,q,s] for s in range(4)),[]); a=sorted(x[0] for x in p)
        print(f"   {k} = {q:<5g} loss {min(x[0] for x in r):.4f} to {max(x[0] for x in r):.4f}, most over least {max(x[0] for x in r)/min(x[0] for x in r):.2f}; missed {min(x[1] for x in r):.3f} to {max(x[1] for x in r):.3f}; place {max(x[2] for x in r[:3]):.0f} (first three laws) | patterns: loss {a[0]:.4f} to {a[-1]:.4f}, 99 in 100 under {a[395]:.4f}; missed at most {max(x[1] for x in p):.2f}")
    print("   by law, f = 1, 1/2: "+"; ".join(f"{l} {O[l,'f',1.,0,1.][0]:.4f}, {O[l,'f',.5,0,1.][0]:.4f}" for l in LAWS))
    print("\nB. A thing that holds still: bits a read on the mean, exact, begun at K = 2")
    for f in (Fr(1),Fr(3,4),Fr(1,2),Fr(1,4)): x=still(f,2,11 if f>=Fr(1,2) else 8); print(f"   f = {float(f):<5g}"," ".join(f"{v:.2f}" for v in x),f"  all {sum(x):.1f}")
    print("\nC. Fewer places kept, 2, 4, 8 or 16 either side of home: missed over M. A thing that rests is in second.py, since no width here goes under 1e-9 and there it matters")
    for l in CL:
        for k,q in CP: print(f"   {l:29s}{k} = {q:<4g} "+"  ".join(f"{c}: {O[l,k,q,c,1.][1]:.3f}" for c in (2,4,8,16)))
    print("\nD. The move a hundred times larger or smaller, f = 1/2: loss over M"," ".join(f"{O['a bell','f',.5,0,s][0]:.4f}" for s in (100.,1.,.01)))
    print("E. An answer that leans, a thing that holds still: loss over the lean's square"," ".join(f"f={f}: {lean(f):.4f}" for f in (1.,.5)))
    print("F. The move grows sixteen times: the width over what it comes to, the reads after"," ".join(f"f={f}: "+" ".join(f"{x:.2f}" for x in grow(f)) for f in (1.,.5)))
