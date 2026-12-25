"""Can the write find K from home's own last step? (plans/find-k.md). A pair's ring, u once right round = 2 pi, 2K even places right
round, read from home, which is an edge. After a read home goes to the middle of the place kept, a step of d. The next read's
places are made f times as wide as that step: K = pi/(f d), a whole number, 2 at least. Home and its last step are all that is
kept, and the thing's move is not told. Streams made for it: no evidence about the world."""
import math
from concurrent.futures import ProcessPoolExecutor
import numpy as np
W=lambda x:(x+math.pi)%(2*math.pi)-math.pi
Q=lambda K:1-(np.sin(np.pi/(2*K))/(np.pi/(2*K)))**2
def move(law,m,rng,N):
    if law=="a bell": return m*rng.standard_normal(N)
    if law=="one size": return m*rng.choice([-1.,1.],N)
    if law=="even": return m*3**.5*rng.uniform(-1,1,N)
    if law=="falls off alike": return rng.laplace(0,m/2**.5,N)
    if law=="one way, no change": return np.full(N,m)
    q={"rests 9 in 10":.1,"rests 99 in 100":.01}[law]; return (rng.random(N)<q)*m/q**.5*rng.standard_normal(N)
def run(a):
    "rule 'step' (f), or 'stay' (the old rule, up and down by 1.05); near: how many places either side of home there are, 0 all"
    rule,law,m,w,f,near,T,change=a; rng=np.random.default_rng(7); N=4000; d=rng.uniform(-math.pi,math.pi,N); k=np.full(N,2.); out=[]; Ks=[]
    for t in range(T):
        K=np.maximum(2,np.round(k)); s=math.pi/K; x=W(d+(w*rng.standard_normal(N) if w else 0)); i=np.floor(x/s)
        if near: i=np.clip(i,-np.minimum(near,K),np.minimum(near,K)-1)
        st=(i+.5)*s; d=W(d-st); k=math.pi/(f*np.abs(st)) if rule=="step" else np.maximum(2,np.where((i==0)|(i==-1),k*1.05,k/1.05)); k=np.minimum(k,1e12)
        a0=1-np.mean(np.cos(d))**2; d=W(d+move(law,m*(16 if change and t>=T//2 else 1),rng,N)) if m else d
        out.append((a0,1-np.mean(np.cos(d))**2,np.mean(Q(K)))); Ks.append(np.median(K))
    return np.array(out),np.array(Ks)
if __name__=="__main__":
    laws=["a bell","one size","even","falls off alike","one way, no change","rests 9 in 10","rests 99 in 100"]
    A=[("step",l,m,0,1.,0,800,False) for l in laws for m in (.02,.0002)]; S=[("stay",l,.02,0,1.,0,600,False) for l in laws]
    B=[("step",l,.02,0,f,0,600,False) for f in (.25,.5,1.5,1.7) for l in ("a bell","one size","rests 9 in 10")]
    C=[("step","a bell",0,0,f,0,12,False) for f in (1.,.5)]; D=[("step","a bell",.002,0,1.,n,400,True) for n in (0,4,2)]
    E=[("step","a bell",0,w,1.,0,600,False) for w in (.2,.02,.002)]; G=[("step",l,.02,0,1.,n,600,False) for n in (2,4) for l in ("a bell","rests 9 in 10")]
    with ProcessPoolExecutor(4) as ex: R=iter(list(ex.map(run,A+S+B+C+D+E+G,chunksize=1)))
    M=lambda m:m*m; h=lambda o:o[len(o)//2:]
    print("A. The next place as wide as home's last step (f = 1). The loss there, and what is missed before the next read, over the move's mean square M")
    for b in A: o,k=next(R); print(f"   {b[1]:20s} move {b[2]:<7g} K x move {np.median(h(k))*b[2]:7.2f}   loss / M {h(o)[:,2].mean()/M(b[2]):.3f}   missed / M {h(o)[:,1].mean()/M(b[2]):.3f}")
    print("\nB. The old rule for the same things: more places when it stayed beside home, fewer when it left, by 1.05")
    for b in S: o,k=next(R); print(f"   {b[1]:20s} K {k[-1]:12.4g}   loss / M {h(o)[:,2].mean()/M(b[2]):.3f}   missed / M {h(o)[:,1].mean()/M(b[2]):.3f}")
    print("\nC. The place f times the step: the loss over M, between f^2/12 and f^2/(12(1 - f^2/4)); and missed over M")
    for b in B: o,k=next(R); f=b[4]; T=lambda g:f*f/12/(1-g*f*f) if g*f*f<1 else math.inf; print(f"   f = {f:<5g} {b[1]:15s} loss / M {h(o)[:,2].mean()/M(b[2]):.4f}   {T(0):.4f} to {T(1/4):.4f}   missed / M {h(o)[:,1].mean()/M(b[2]):.3f}")
    print("   why: a move of x places, the thing as likely anywhere in its place. The step's mean and mean square, in places, over x and x^2 + p(1 - p), p the part of a place over a half:")
    u=(np.arange(200000)+.5)/200000-.5
    for x in (0,.3,.5,1.7,8.25): c=np.floor(x+u)+.5; p=(x+.5)%1; print(f"   x = {x:<5g} {c.mean():.4f} over {x:.4f}   {(c*c).mean():.4f} over {x*x+p*(1-p):.4f}"); assert abs(c.mean()-x)<1e-4 and abs((c*c).mean()-x*x-p*(1-p))<1e-3
    print("\nD. A thing that holds still: K read by read, and the share missed just after each read")
    for b in C: o,k=next(R); print(f"   f = {b[4]}: K",[int(x) for x in k[:8]]," missed",[f"{x:.1e}" for x in o[:8,0]])
    print("\nE. The move grows 16 times at read 200, from 0.002: K before, and 1, 2, 3, 5, 10 reads after (all places; 4; 2 either side of home)")
    for b in D: o,k=next(R); print(f"   {b[5] or 'all'}:",int(np.median(k[150:200])),[int(k[200+j]) for j in (1,2,3,5,10)],f" loss / M before the change {o[100:200,2].mean()/M(.002):.3f}")
    print("\nF. A thing that holds still, the answer leaning by a bell of width w: K x w, and the loss over the lean's own w^2")
    for b in E: o,k=next(R); print(f"   w = {b[3]:<6g} K x w {np.median(h(k))*b[3]:.2f}   loss / w^2 {h(o)[:,2].mean()/M(b[3]):.3f}")
    print("\nG. Only a few places either side of home, the outermost taking all beyond it")
    for b in G: o,k=next(R); print(f"   {b[5]} either side, {b[1]:15s} loss / M {h(o)[:,2].mean()/M(b[2]):.3f}   missed / M {h(o)[:,1].mean()/M(b[2]):.3f}")
