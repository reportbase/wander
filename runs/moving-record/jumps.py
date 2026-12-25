"""Does one step tell a moving thing as closely as the whole record, whatever the law of its moves? (R1845, R1846, R1848 put
right, 25 December 2026.) K = 2, the side of home. The root mean square of a move is 1 (m). A bell's moves, and a thing that
rests nine reads in ten and jumps on the tenth. The answer sharp, or leaning by the share (1 + d/w)/2 with w = 30, the
grain's. The whole record: the exact filter on a grid, home at its mean, its mean square distance off read as the filter's own
spread. One step: s toward the side told. Streams made for it, no evidence about the world."""
import numpy as np
from concurrent.futures import ProcessPoolExecutor
L,n=60.,2400; x=(np.arange(n)-n//2)*(2*L/n); h=x[1]-x[0]
def record(a):
    jump,w,seed=a; g=np.random.default_rng(seed); sg=10**.5 if jump else 1.
    k=np.exp(-x**2/2/sg**2); kf=np.fft.rfft(np.fft.ifftshift(k/k.sum())); p=np.exp(-x**2/2); p/=p.sum(); z=0.; o=[]
    for t in range(6000):
        m=(p*x).sum(); r=np.clip((1+(x-m)/w)/2,0,1) if w else (x>m)*1.; q=min(1,max(0,(1+(z-m)/w)/2)) if w else float(z>m)
        p=p*(r if g.random()<q else 1-r); p/=p.sum(); q=np.maximum(np.fft.irfft(np.fft.rfft(p)*kf,n),0); p=.9*p+.1*q if jump else q; p/=p.sum()
        z+=g.standard_normal()*sg*((g.random()<.1) if jump else 1)
        m=(p*x).sum(); c=int(round(m/h)); p=np.roll(p,-c); z-=c*h
        if t>300: o.append((p*x*x).sum()-(p*x).sum()**2)
    return np.mean(o)
def step(a):
    jump,w,s=a; g=np.random.default_rng(5); N=12000; d=np.zeros(N); o=0.; T=2500
    for t in range(T):
        q=np.clip((1+d/w)/2,0,1) if w else (d>0)*1.; d=d-s*np.where(g.random(N)<q,1,-1)
        mv=g.standard_normal(N); d+=mv*(g.random(N)<.1)*10**.5 if jump else mv
        if t>=500: o+=np.mean(d*d)
    return o/(T-500)
if __name__=="__main__":
    C=[(j,w) for w in (0,30) for j in (0,1)]; S=(1,1.05,1.2,1.4)
    with ProcessPoolExecutor(4) as e:
        R=e.map(record,[c+(s,) for c in C for s in range(3)]); Q=e.map(step,[c+(s,) for c in C for s in S]); R=list(R); Q=list(Q)
    print("how far off home stands before a read, root mean square, in the thing's own moves")
    for i,(j,w) in enumerate(C):
        v=np.array(R[3*i:3*i+3]); print(f"   {'leaning, w = 30' if w else 'sharp':16s} {'jumps one read in ten' if j else 'a bell':22s} the whole record {v.mean()**.5:.3f} (+- {v.std(ddof=1)/3**.5/2/v.mean()**.5:.3f})   one step of "+", ".join(f"{s}: {q**.5:.3f}" for s,q in zip(S,Q[4*i:4*i+4])))
