"""Things in the world that go one step toward a side (plans/world-step.md). A: a read that errs, its answer coming by
shares; one fixed step against the whole record. B: a grain in space that catches electrons and ions one at a time, by the
textbook currents (hydrogen, electrons and ions at one temperature). C: a thing that lets go when it is pulled far enough.
Streams made for it: no evidence about the world."""
import math
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import numpy as np

def whole(a):
    "home at the mean of all that is known; thing wanders by m a read; answer 'that side' by the share (1 + d/w)/2"
    m,seed=a; w=1.0; N=150; G=1200; X=3.0; dx=2*X/G; x=(np.arange(G)-G/2)*dx; rng=np.random.default_rng(seed)
    f=np.fft.rfftfreq(G,dx); ker=np.exp(-2*(np.pi*f*m)**2)
    e=np.zeros(N); p=np.tile(np.exp(-x*x/(2*m*w)),(N,1)); p/=p.sum(1,keepdims=True); acc=[]
    T=int(12*w/m)
    for t in range(T):
        # frame of home: home at 0, e the thing
        if t>T//4: acc.append(np.mean(e*e))
        up=rng.random(N)<(1+np.clip(e/w,-1,1))/2
        sh=(1+np.clip(x/w,-1,1))/2; p=p*np.where(up[:,None],sh,1-sh); p/=p.sum(1,keepdims=True)
        q=np.fft.rfft(p,axis=1); mu=(p*x).sum(1)
        p=np.maximum(np.fft.irfft(q*ker*np.exp(2j*np.pi*f*mu[:,None]),G,axis=1),0); p/=p.sum(1,keepdims=True)
        e=e-mu+m*rng.standard_normal(N)
    return np.mean(acc)

def fixed(m,s,seed=1):
    rng=np.random.default_rng(seed); e=np.zeros(20000); acc=[]; T=int(8/s)+200
    for t in range(T):
        if t>T//2: acc.append(np.mean(e*e))
        e=e-s*np.where(rng.random(20000)<(1+np.clip(e,-1,1))/2,1,-1)+m*rng.standard_normal(20000)
    return np.mean(acc)

def grain(N):
    "stationary law of the grain's charge n (electrons aboard), level at N, from the two currents, exactly by balance"
    R=math.sqrt(1836.15); x0=2.5
    for _ in range(60): x0-=(R*math.exp(-x0)-1-x0)/(-R*math.exp(-x0)-1)
    u=x0/N; n=np.arange(-int(3*N)-40,int(4*N)+40); x=n*u
    Ie=np.where(x>0,R*np.exp(-np.maximum(x,0)),R*(1-np.minimum(x,0))); Ii=np.where(x>0,1+x,np.exp(np.minimum(x,0)))
    lp=np.concatenate([[0],np.cumsum(np.log(Ie[:-1])-np.log(Ii[1:]))]); p=np.exp(lp-lp.max())
    p*=(Ie+Ii); p/=p.sum()                       # weighed by arrivals, not by time
    mean=(p*n).sum(); sd=math.sqrt((p*(n-mean)**2).sum())
    g=.5*(1+1/(1+x0))*u                           # how much one step changes the difference of the shares
    return x0,mean,sd,1/g

if __name__=="__main__":
    M=(.1,.05,.02)
    with ProcessPoolExecutor(4) as ex:
        W={m:list(ex.map(whole,[(m,k) for k in range(12)])) for m in M}
    print("A. Answers by shares, (1 + d/w)/2 toward the thing at distance d. Mean square distance over m w")
    for m in M:
        v=np.array(W[m])/m; r=[(c,fixed(m,c*m)/m) for c in (.5,1,2)]
        print(f"   m = {m} w: whole record {v.mean():.3f} +- {v.std(ddof=1)/math.sqrt(len(v)):.3f}; one fixed step of "
              +", ".join(f"{c:g} m: {a:.3f} (exact {(c+1/c)/2:.3f})" for c,a in r))
        assert all(abs(a-(c+1/c)/2)<.04 for c,a in r)
    print("\nB. A grain in space: hydrogen, one temperature. The level is where electrons and ions come alike")
    for N in (10,100,1000,10000):
        x0,mean,sd,w=grain(N)
        print(f"   level {N:6d} electrons (potential {x0:.3f} kT/e): stays within {sd:.2f} steps of it (rms), {sd/math.sqrt(N):.3f} of root N;"
              f" by sqrt(w/2), w = {w:.1f} steps: {math.sqrt(w/2):.2f}")
    print("\nC. Lets go when the thing is h from home, home then coming up with it. The thing wanders, none preferred")
    rng=np.random.default_rng(5); h=1.0; dt=1/2500; e=np.zeros(4000); mv=[];sq=[];last=np.zeros(4000);acts=0;steps=int(12/dt)
    for t in range(steps):
        e+=math.sqrt(dt)*rng.standard_normal(4000); go=np.abs(e)>=h
        if t>steps//4: sq.append(np.mean(e*e)); acts+=go.sum()
        e[go]=0
    print(f"   between acts the thing moves h exactly, so the step is always its own move; mean square distance {np.mean(sq):.3f} h^2 (exact 1/6);"
          f" acts in the time it takes to wander h: {acts/4000/(steps*.75*dt):.2f} (exact 1)")
