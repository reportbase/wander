"""R1856 tried harder before it was recorded (plans/ripples.md): the width a mean of home's steps over T reads, on laws picked to break
the band of a twelfth to a ninth. No move told by the ones before. Streams made for it, no evidence about the world."""
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
sys.path.insert(0,__file__.rsplit("/",1)[0])
from check import R
def D(*pv):
    p=np.array([a for a,_ in pv],float); v=np.array([b for _,b in pv],float); p/=p.sum(); return p,v/(p*v*v).sum()**.5
LAWS={"one size, either side by chance":D((1,1),(1,-1)),"one size or a rest, by chance":D((1,1),(1,0)),"even":None,"+10 one in 11, else -1":D((1,10),(10,-1)),
 "one size, rests 90 in 100":D((5,1),(5,-1),(90,0)),"one size, rests 99 in 100":D((.5,1),(.5,-1),(99,0)),"3 in 100 twenty times larger":D((48.5,1),(48.5,-1),(1.5,20),(1.5,-20)),
 "1 in 1,000 fifty times larger":D((499.5,1),(499.5,-1),(.5,50),(.5,-50))}
def run(a):
    l,T,s=a; rng=np.random.default_rng(100*s+T); N=2500; n=max(3000,25*T); b=rng.uniform(-1,1,N); w2=np.full(N,1.2); S=[];B=[]
    cdf=None if LAWS[l] is None else np.cumsum(LAWS[l][0])
    for t in range(n):
        w=R/np.maximum(2,np.round(R/np.sqrt(np.maximum(w2,1e-300)))); st=(np.floor(b/w)+.5)*w; d=b-st
        u=rng.random(N); m=(u-.5)*12**.5 if cdf is None else LAWS[l][1][np.minimum(np.searchsorted(cdf,u),len(cdf)-1)]
        w2+=(st*st-w2)/T; b=(d+m+R)%(2*R)-R
        if t>=n//3: S.append(np.mean(w*w)/12); B.append(np.mean(b*b))
    return np.mean(S),np.std([x.mean() for x in np.array_split(np.array(S),8)])/8**.5,np.mean(B)
if __name__=="__main__":
    Ts=(1,3,10,30,100); J=[(l,T,1) for l in LAWS for T in Ts]
    with ProcessPoolExecutor(4) as e: O=dict(zip(J,e.map(run,J,chunksize=1)))
    print(f"The loss over M (give or take), and missed before the next read over M; a twelfth {1/12:.4f}, a ninth {1/9:.4f}")
    for l in LAWS: print(f"   {l:33s}"+"  ".join(f"T={T}: {O[l,T,1][0]:.4f} ({O[l,T,1][1]:.4f}) {O[l,T,1][2]:.3f}" for T in Ts))
