"""The next read's places as wide as home's last step, K the first count that keeps the clause (plans/first-count.md).
Once right round is 2 pi and K places are half of it. Streams made for it, no evidence about the world."""
import math,sys
from fractions import Fraction as Fr
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.optimize import linprog
sys.path.insert(0,__file__.rsplit("/",2)[0]+"/one-rule")
from check import LAWS,C
def still(f,k0,reads,up):
    "a thing that holds still, exactly, in parts of the ring: bits each read leaves, and home's steps over the place's width"
    st={(Fr(-1,2),Fr(1,2),k0):Fr(1)}; bits=[]; steps=[]
    for _ in range(reads):
        nx={}; h=0.; r=set()
        for (lo,hi,K),p in st.items():
            s=Fr(1,2*K); i=math.floor(lo/s)
            while i*s<hi:
                a,b=max(lo,i*s),min(hi,(i+1)*s)
                if b>a:
                    q=(b-a)/(hi-lo); h-=float(p*q)*math.log2(q); c=(i+Fr(1,2))*s; x=Fr(1,2)/(f*abs(c)); r.add(abs(c)/s)
                    key=(a-c,b-c,max(2,math.ceil(x) if up else round(x))); nx[key]=nx.get(key,0)+p*q
                i+=1
        st=nx; bits.append(h); steps.append(sorted(map(str,r)))
    return bits,steps,sorted({k for *_,k in st})
def run(a):
    "loss, what is missed before a read and after it, over M; the root mean square move is r, once round 2 pi; moves of any size"
    l,f,r=a; rng=np.random.default_rng(5); N=2000; n=2400; pi=math.pi; b=rng.uniform(-pi,pi,N); w=np.full(N,pi/2); o=[]
    for t in range(n):
        i=np.floor(b/w); st=(i+.5)*w; d=b-st; w=pi/np.maximum(2,np.ceil(pi/np.maximum(f*np.abs(st),1e-9)-1e-9))
        if l in C: c,v=C[l]; m=v[np.minimum(np.searchsorted(c,rng.random(N)),len(v)-1)]
        elif l=="even": m=(rng.random(N)-.5)*12**.5
        elif l[:5]=="falls": m=rng.laplace(0,.5**.5,N)
        else: q=float(l.split()[-1])/100 if "rests" in l else 0; m=(rng.random(N)>=q)*rng.standard_normal(N)/(1-q)**.5
        b=(d+m*r+pi)%(2*pi)-pi
        if t>n//4: o.append((np.mean(w*w)/12,np.mean(b*b),np.mean(d*d),np.mean(st*st)))
    return np.mean(o,0)/r**2
def bound(f):
    "moves of mean zero, none told by the ones before: the least c with home's mean square step never over c M, by V = A s^2 + x^2 - B s|x|"
    G=[];g=[]
    for j in range(200):
        for u in np.linspace(j,j+1,41 if j<8 else 3)*f:
            t=(j+.5)*f; e=abs(u-t)          # step s = 1, places f wide, the thing u off: the next step t, the thing then e off
            G.append([-(1-t*t),(u-t*e),t*t]); g.append(u*u-e*e)
    s=linprog([0,0,-1],A_ub=G,b_ub=g,bounds=[(0,None),(0,None),(0,None)]); return s.x,1/s.x[2]
if __name__=="__main__":
    print("A. A thing that holds still, begun at K = 2: bits each read leaves; home's steps as parts of the place; the K's at the end")
    for f,up in ((Fr(1),1),(Fr(1),0),(Fr(1,2),1)):
        b,s,k=still(f,2,9,up); print(f"   part {f}, K the {'first' if up else 'nearest'}:"," ".join(f"{x:.3f}" for x in b),"| steps",s[0],s[1],s[-1],"| K",k[:4])
    print("B. The loss of a read of K against home's own steps after the next one, pi/4K, pi/8K, ...: 1 - the product of their cos^2")
    for K in (2,4,64):
        x=math.pi/2/K; p=1.
        for n in range(1,40): p*=math.cos(x/2**n)**2
        print(f"   K = {K}: {1-p:.12f}  1 - sinc^2 {1-(math.sin(x)/x)**2:.12f}")
    print("C. One jump J, then rest: over J^2, the losses together and home's misses after a read together")
    for f in (Fr(1),Fr(1,2)):
        s=Fr(1);x=Fr(0);L=0;m=0
        for _ in range(60):
            w=f*s; L+=w*w/12; i=0 if x==0 else math.ceil(abs(x)/w)-1; c=(i+Fr(1,2))*w; x=abs(abs(x)-c); m+=x*x; s=c
        print(f"   part {f}: {float(L):.5f} {float(m):.5f}")
    J=[(l,f,r) for f in (1.,.5) for r in (.003,.3,1.) for l in LAWS]
    with ProcessPoolExecutor(4) as e: O=dict(zip(J,e.map(run,J,chunksize=2)))
    print("D. Twelve laws, K the first count, no move told by the ones before, over M: loss; missed before a read; after it; home's mean square step")
    for f in (1.,.5):
        for r in (.003,.3,1.):
            q=np.array([O[l,f,r] for l in LAWS]); print(f"   part {f:g}, root mean square move {r:g}: "+"; ".join(f"{a:.4f} to {b:.4f}" for a,b in zip(q.min(0),q.max(0))))
    print("E. Moves of mean zero, none told by the ones before, small beside the ring: a ceiling over any such law")
    for f in (1.,.75,.5):
        x,c=bound(f); print(f"   part {f:g}: home's mean square step at most {c:.3f} M, the loss at most {f*f*c/12:.4f} M  (A {x[0]:.4f}, B {x[1]:.4f})")
    ok=True; V=lambda s,x: s*s/6+x*x-Fr(2,3)*s*x
    for j in range(60):
        t=j+Fr(1,2); z=[V(Fr(1),j+Fr(i,40))-V(t,abs(j+Fr(i,40)-t))-t*t/6 for i in range(41)]; ok&=min(z)>=0 and z[0]==Fr(2,3)*j*(j-1)
    print("   part 1 in whole numbers, V = s^2/6 + x^2 - 2 s|x|/3 less home's step squared over 6: never grows by a read, and at the place's near edge j falls by 2j(j - 1)/3:",ok)
