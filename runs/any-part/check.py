"""Has the part to be fixed? (R1860) Places of the next read are w = f d, d home's last step, and here f may be another
at every read, chosen by whatever is worst, so long as it is never over a line F. A thing x from home before a read is
in place i, i w <= x <= (i+1) w; home steps d = (i + 1/2) w; it is then |x - d| off. Six seconds."""
import numpy as np, random
from math import pi,ceil,sin
print("A. The number L = max(d, 1.5 x, 1.5 (d - x)), d the last step and x how far off a thing that holds still is.")
print("   Claimed: never larger after a read for any part up to 2, and after two reads at most max(1/2, F/2) of it.")
def step(d,x,w,side):
    i=int(x/w+1e-12)
    if side and i>0 and abs(x-i*w)<1e-9*max(w,1): i-=1
    e=(i+.5)*w; return e,abs(x-e)
Lf=lambda d,x: max(d,1.5*x,1.5*(d-x))
rnd=random.Random(1)
def part(d,x,F):
    t=rnd.random()
    if t<.35: return F
    if t<.8 and x>0:
        f=x/d/rnd.choice((1,1,1,2,3)); return f if 1e-6<f<=F else F
    return F*rnd.uniform(.02,1)
for F in (.5,1.,1.25,1.5,1.9,2.):
    w1=w2=0
    for t in range(60000):
        d=1.; x=rnd.choice((0,1,1/3,2/3,.5,rnd.random(),rnd.random(),3*rnd.random())); a=Lf(d,x)
        d,x=step(d,x,part(d,x,F)*d,t&1); b=Lf(d,x); d,x=step(d,x,part(d,x,F)*d,t&2); c=Lf(d,x)
        w1=max(w1,b/a); w2=max(w2,c/a)
    print(f"   F = {F:4.2f}: after one read at most {w1:.4f}, after two {w2:.4f}; claimed {max(.5,F/2):.4f}")
print("B. The worst that moves and parts together can do: home's mean square step over M (computed on a grid)")
def worst(F,n=48):
    h=1/n; s=np.arange(0,n+1)*h; y=np.arange(0,6*n+1)*h; w=np.arange(2,int(round(F*n))+1)*h
    Y,W=np.meshgrid(y,w,indexing='ij'); q=Y/W; i0=np.floor(q+1e-9); i1=np.maximum(np.ceil(q-1e-9)-1,0)
    D=[(i+.5)*W for i in (i0,i1)]; U=[np.minimum(np.abs(Y-d)/d,1) for d in D]
    def finite(L):
        cost=L*(y[None,:]-s[:,None])**2; v=np.zeros(n+1)
        for k in range(300):
            g=np.maximum(*[(d*d*(1+np.interp(u,s,v))).max(1) for d,u in zip(D,U)]); new=(g[None,:]-cost).max(1)
            if new.max()>3e4: return False
            if np.abs(new-v).max()<1e-6*(1+new.max()): return True
            v=new
        return True
    lo,hi=1.,1500.
    for _ in range(11):
        m=(lo*hi)**.5
        if finite(m): hi=m
        else: lo=m
    return hi
for F in (.5,.75,1.,1.25,1.5,1.75):
    r=[worst(F,n) for n in (24,48)]
    print(f"   F = {F:4.2f}: {r[0]:7.2f} {r[1]:7.2f}   proved: at most "+(f"{1/(1-F)**2:.1f} (1/(1-F)^2)" if F<1 else f"{9/(1-F/2)**2:.0f} (9/(1-F/2)^2)"),flush=True)
print("C. On the ring itself, K a whole number, moves of any size up to right across. 2K places of pi/K.")
def ring(Kof,move,N=40000,seed=2):
    r=random.Random(seed); T=0.; H=.3; K=4; sd=sm=sl=0; back=0
    for n in range(N):
        m=move(r,n); T+=m; m=(m+pi)%(2*pi)-pi; g=(T-H+pi)%(2*pi)-pi; w=pi/K; i=min(int(abs(g)/w),K-1); d=(i+.5)*w
        H+=d if g>=0 else -d; H=(H+pi)%(2*pi)-pi; K=Kof(d,r)
        if n>=500: sd+=d*d; sm+=m*m; sl+=1-(sin(w/2)/(w/2))**2
    return sd/sm,sl/sm
mv={"a bell, 0.01":lambda r,n:r.gauss(0,.01),"a bell, 0.3":lambda r,n:r.gauss(0,.3),"a bell, 1.5":lambda r,n:r.gauss(0,1.5),"rests 9 in 10, 0.5":lambda r,n:r.gauss(0,.5) if r.random()<.1 else 0.,"to and fro, 0.4":lambda r,n:.4*(-1)**n,"on and on, 0.2":lambda r,n:.2}
ks={"half, nearest whole":lambda d,r:max(2,round(2*pi/d)),"no wider than half":lambda d,r:max(2,ceil(2*pi/d-1e-12)),"no wider than the step":lambda d,r:max(2,ceil(pi/d-1e-12)),
"any part up to the step":lambda d,r:max(2,ceil(pi/d/r.uniform(.05,1))),"half or the whole step, by chance":lambda d,r:max(2,ceil(pi/d*r.choice((1,2))-1e-12))}
print("   home's mean square step over M, and the loss over M (the loss itself, 1 - sinc^2, not its small form; from the 500th read)")
for a in mv:
    print("   "+a)
    for b in ks:
        u,l=ring(ks[b],mv[a]); print(f"      {b:34s} {u:6.3f}  {l:7.4f}")
print("D. The nearest whole number is itself a part that is not fixed: the widest places over f d, any d: ",end="")
z=np.linspace(1.5,60,2000001); print(f"{(z/np.maximum(2,np.round(z))).max():.4f}, so it is under 2 for f under {2/(z/np.maximum(2,np.round(z))).max():.3f}")
print("E. Parts that go up to 2, each under it: f_n = 2 - 1/(n+1)^2. A thing that holds still, last step after 3, 30, 3000 reads:",end="")
out=[]
prod=1.
for n in range(1,3001):
    prod*=(2-1/(n+1)**2)/2
    if n in (3,30,3000): out.append(prod)
print(" always the first place, so times",*(f"{p:.4f}" for p in out))
