"""What sand ripples suggest for R1854 (plans/ripples.md): the places as wide as the steps are on the mean, not as the last one.
A thing moves on a ring by moves of root mean square 1, in units where the ring is 2 pi / m round, m = 0.001. A read lays places w wide
from home, home an edge; home goes to the middle of the place kept, a step d. Then w^2 goes 1/T of the way to (f d)^2 [T = 1: R1854], or
to (f move)^2 ["felt": the moves make the places, as strokes make ripples]. Streams made for it, no evidence about the world."""
import math
from concurrent.futures import ProcessPoolExecutor
import numpy as np
R=math.pi/.001
pat=lambda a:np.array(a,float)/np.mean(np.square(np.array(a,float)))**.5
P={"to and fro":pat([1,-1]),"always one way":pat([1]),"one way, 1 then 3":pat([1,3]),"+ + - and three rests":pat([1,1,-1,0,0,0])}
LAWS=["a bell","rests 90 in 100","rests 99 in 100","3 in 100 twenty times larger"]+list(P)
def mv(l,t,rng,N):
    if l=="a bell": return rng.standard_normal(N)
    if l.startswith("rests"): q=float(l.split()[1])/100; return (rng.random(N)>q)*rng.standard_normal(N)/(1-q)**.5
    if l[0]=="3": v=np.array([1,-1,20,-20.])/(.97+.03*400)**.5; return rng.choice(v,N,p=[.485,.485,.015,.015])
    v=P[l]; return np.full(N,v[t%len(v)])
def run(a):
    l,T,f,felt=a; rng=np.random.default_rng(7); N=3000; n=max(600,30*T); b=rng.uniform(-1,1,N); w2=np.full(N,1.); L=[];B=[]
    for t in range(n):
        w=R/np.maximum(2,np.round(R/np.sqrt(np.maximum(w2,1e-300)))); st=(np.floor(b/w)+.5)*w; d=b-st; m=mv(l,t,rng,N)
        w2+=((f*(m if felt else st))**2-w2)/T; b=(d+m+R)%(2*R)-R
        if t>=n//2: L.append(np.mean(w*w)/12); B.append(np.mean(b*b))
    e=np.std([x.mean() for x in np.array_split(np.array(L),6)])/6**.5
    return np.mean(L),e,np.mean(B)
def still(T,n):
    "bits a read for a thing that holds still: how fast w narrows"
    return -.5*math.log2(1-.75/T)
if __name__=="__main__":
    Ts=(1,3,10,30,100); J=[(l,T,1.,False) for l in LAWS for T in Ts]+[(l,30,f,True) for f in (.65,1.63) for l in LAWS]
    with ProcessPoolExecutor(4) as e: O=dict(zip(J,e.map(run,J,chunksize=2)))
    print(f"A. The loss over the move's mean square M, by the reads T the width is a mean over; a twelfth {1/12:.4f}, a ninth {1/9:.4f}")
    print("   "+" "*30+"".join(f"T={T:<8d}" for T in Ts))
    for l in LAWS: print(f"   {l:30s}"+"".join(f"{O[l,T,1.,False][0]:<10.4f}" for T in Ts)+"  +- "+f"{max(O[l,T,1.,False][1] for T in Ts):.4f}")
    print("\nB. Missed just before the next read, over M")
    for l in LAWS: print(f"   {l:30s}"+"".join(f"{O[l,T,1.,False][2]:<10.3f}" for T in Ts))
    a={l:O[l,30,1.,False] for l in LAWS}; assert all(1/12-3*x[1]<x[0]<1/9+3*x[1] for l,x in a.items() if l!="to and fro")
    print("   To and fro is outside: the width comes to twice the move and stays, two places and the thing now in one, now in the other; 4/12 =",round(1/3,4))
    print("\nC. A thing that holds still: bits a read, half log2 of 1/(1 - 3/(4T))"); print("   "+"  ".join(f"T={T}: {still(T,0):.3f}" for T in Ts))
    print("\nD. The places made by the moves themselves, f of the move on the mean: loss over M, against f^2/12; and missed, against 1 + f^2/12")
    for f in (.65,1.63):
        for l in LAWS: x=O[l,30,f,True]; assert abs(x[0]-f*f/12)<4*x[1]+.002; print(f"   f={f:<5g}{l:30s}{x[0]:.4f}  {f*f/12:.4f}    {x[2]:.3f}  {1+f*f/12:.3f}")
    print("\nE. With the width held, the place in a place goes round by a turn, e -> e + m - w/2 (mod w), whatever the moves m: an even spread stays even (exact)")
    rng=np.random.default_rng(1); e=(np.arange(100000)+.5)/1e5-.5
    for m in pat([1,1,-1,0,0,0])*.37: x=e+m; e=x-(np.floor(x)+.5)
    h=np.histogram(e,20,(-.5,.5))[0]; print("   100,000 places after six moves of a pattern, in twenty parts: least and most",h.min(),h.max()); assert h.max()-h.min()<=2
    print("\nF. R1849's layer: piece L breaks at its middle; the step of a grain's home and the next places, over L:",1/4,(1/2)/2)
