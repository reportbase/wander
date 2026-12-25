"""Can the write find K by J? (plans/j-write.md). A pair's ring, u once right round = 2 pi, 2K even places right round, read
from home, which is an edge. The write keeps home and K. After a read home goes to the middle of the place kept. If that
place was one of the two beside home, K goes up by the share r; if not, down by the share r^c. K is a whole number, 2 at
least. Nothing else is told it. Streams made for it: no evidence about the world."""
import math
from concurrent.futures import ProcessPoolExecutor
import numpy as np
J=lambda K:1-(np.sin(np.pi/(2*K))/(np.pi/(2*K)))**2
def run(a):
    "m, w: root mean square of the thing's move, and of the answer's error; r, c the shares; T reads; change: m x 16 half way"
    m,w,r,c,T,change,fix,seed=a; rng=np.random.default_rng(seed); N=3000; d=rng.uniform(-math.pi,math.pi,N); k=np.full(N,2. if not fix else float(fix)); W=lambda x:(x+math.pi)%(2*math.pi)-math.pi
    out=[]; Ks=[]
    for t in range(T):
        mm=m*16 if change and t>=T//2 else m
        K=np.maximum(2,np.round(k)); s=math.pi/K; x=W(d+(w*rng.standard_normal(N) if w else 0)); i=np.floor(x/s)
        inn=(i==0)|(i==-1); d=W(d-(i+.5)*s)
        if not fix: k=np.maximum(2,np.where(inn,k*r,k/r**c))
        a0=d.copy(); d=W(d+mm*rng.standard_normal(N)) if mm else d
        out.append((1-np.mean(np.cos(a0))**2,1-np.mean(np.cos(d))**2,np.mean(inn),np.mean(J(K)))); Ks.append(np.median(K))
    return np.array(out),np.array(Ks)
if __name__=="__main__":
    print("A. 1 - J is (one place's straight width / its curved width)^2")
    for K in (2,4,16): a=math.pi/K; print(f"   K = {K:2d}: {(2*math.sin(a/2)/a)**2:.6f}  {1-J(K):.6f}")
    ms=(.2,.02,.002); M=lambda m:1-math.exp(-m*m); jobs=[]
    B=[(m,0,1,1,60,False,K,1) for m in (.2,) for K in (2,4,8,16,32,64)]; C=[(m,0,1.5,c,500,False,0,2) for c in (1,3,9) for m in ms]
    D=[(.002,0,1.5,3,400,True,0,3)]; E=[(0,0,r,3,12,False,0,4) for r in (1.5,2)]; F=[(0,w,1.5,c,500,False,0,5) for c in (3,) for w in (.2,.02,.002)]
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(run,B+C+D+E+F))
    it=iter(R); print("\nB. A thing whose move is 0.2 (the ring 6.28 round), K held fixed. Missed just before the next read, against 1 - (1 - J)(1 - M); M =",f"{M(.2):.4f}")
    for b in B:
        o,_=next(it); K=b[6]; print(f"   K = {K:2d}: J {J(K):.4f}  missed {o[20:,1].mean():.4f}  {1-(1-J(K))*(1-M(.2)):.4f}")
    print("\nC. K found by the write. c: how many times larger the share down than the share up (1.5)")
    print("   c   the thing's move   K found   K x move   J there / M   beside home   missed before the next read / M")
    for b in C:
        o,k=next(it); o=o[200:]; m=b[0]; print(f"   {b[3]}   {m:<16g} {np.median(k[200:]):8.0f}   {np.median(k[200:])*m:.2f}       {o[:,3].mean()/M(m):.3f}         {o[:,2].mean():.2f}          {o[:,1].mean()/M(m):.3f}")
    o,k=next(it); print("\nD. The move grows 16 times at read 200 (c = 3): K before, and 2, 5, 10, 20, 100 reads after:",[int(k[199])]+[int(k[200+j]) for j in (2,5,10,20,100)])
    print("\nE. A thing that holds still, sharp answers: K after 1, 2, 3, 6, 12 reads, and the share missed just after the read")
    for b in E: o,k=next(it); print(f"   up by {b[2]}: K",[int(k[j]) for j in (0,1,2,5,11)]," missed",[f"{o[j,0]:.1e}" for j in (0,1,2,5,11)]," J",[f"{o[j,3]:.1e}" for j in (0,1,2,5,11)])
    print("\nF. A thing that holds still, answers that lean by a bell of width w (c = 3): K found, K x w, J there over the lean's own share L")
    for b in F: o,k=next(it); w=b[1]; print(f"   w = {w:<6g} K {np.median(k[200:]):6.0f}   {np.median(k[200:])*w:.2f}   {o[200:,3].mean()/M(w):.3f}")
    G=[(m,w,r,1,int(T),False,0,6) for m,w in ((.002,0),(.02,0),(0,.02)) for r,T in ((1.05,1200),(1.2,600),(1.5,500),(2,500),(3,500))]
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(run,G))
    print("\nG. Up and down by the same share, so K settles where the thing is beside home as often as not (c = 1)")
    print("   what blurs it      share   beside home   K found x blur   J there / what the blur takes   missed before the next read / that")
    for b,(o,k) in zip(G,R):
        m,w,r=b[:3]; h=b[4]//2; o=o[h:]; x=m or w; print(f"   {'move' if m else 'lean'} {x:<13g} {r:<7g} {o[:,2].mean():.2f}          {np.median(k[h:])*x:.2f}             {o[:,3].mean()/M(x):.3f}                           "+(f"{o[:,1].mean()/M(x):.3f}" if m else "-"))
