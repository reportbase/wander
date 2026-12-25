"""Does the paper need sharp reads? (plans/sharp-reads.md). A read whose answer leans gives 'that side' with the share
(1 + g(d))/2, d how far off the thing is, g odd and rising to 1. Sharp: g is the sign of d. Lengths in slots or in m, the
thing's own move between reads. Streams made for it: no evidence about the world."""
import math
from concurrent.futures import ProcessPoolExecutor
import numpy as np
LEAN={"sharp":lambda d,w:np.sign(d)+(d==0),"straight":lambda d,w:np.clip(d/w,-1,1),"tanh":lambda d,w:np.tanh(d/w),
      "error law":lambda d,w:d/np.sqrt(d*d+w*w)}

def fixed(a):
    "one fixed step c m, wander m = 1: mean of d g(d), and root mean square of d"
    name,w,c,seed=a; g=LEAN[name]; rng=np.random.default_rng(seed); e=np.zeros(8000); A=B=0.; n=0
    T=int(400+30*max(w,1)/min(c,1))
    for t in range(T):
        G=g(e,w)
        if t>T//3: A+=np.mean(e*G); B+=np.mean(e*e); n+=1
        e=e-c*np.where(rng.random(8000)<(1+G)/2,1,-1)+rng.standard_normal(8000)
    return A/n,math.sqrt(B/n)

def whole(a):
    "home at the mean of all that is known; wander m = 1 (or still, m = 0, for depth by the number of reads)"
    name,w,m,T,seed=a; g=LEAN[name]; rng=np.random.default_rng(seed); N=120; G=1024
    X=12*max(1,math.sqrt(w)) if m else 1.0; dx=2*X/G; x=(np.arange(G)-G/2+.5)*dx; f=np.fft.rfftfreq(G,dx); ker=np.exp(-2*(np.pi*f*m)**2)
    e=rng.standard_normal(N) if m else None; p=np.tile(np.exp(-x*x/2),(N,1)); p/=p.sum(1,keepdims=True); acc=[]
    for t in range(T):
        if t>T//3: acc.append(np.mean(e*e))
        up=rng.random(N)<(1+g(e,w))/2; sh=(1+g(x,w))/2; p=p*np.where(up[:,None],sh,1-sh); p/=p.sum(1,keepdims=True)
        mu=(p*x).sum(1); p=np.maximum(np.fft.irfft(np.fft.rfft(p,axis=1)*ker*np.exp(2j*np.pi*f*mu[:,None]),G,axis=1),0); p/=p.sum(1,keepdims=True)
        e=e-mu+rng.standard_normal(N)
    return np.mean(acc)

def still(a):
    "a thing that holds still somewhere in a slot; edge blurred over w; home at the middle of what is known; rms left after n reads"
    w,seed=a; rng=np.random.default_rng(seed); N=300; G=20001; x=np.linspace(-.5,.5,G); out=[]
    th=rng.random(N)-.5; lp=np.zeros((N,G)); 
    for t in range(1,33):
        p=np.exp(lp-lp.max(1,keepdims=True)); p/=p.sum(1,keepdims=True); mu=(p*x).sum(1); 
        if t-1 in (1,2,4,6,8,16,32): out.append(math.sqrt(np.mean((th-mu)**2)))
        d=th-mu; up=rng.random(N)<(1+np.clip(d/w,-1,1))/2; s=(1+np.clip((x[None]-mu[:,None])/w,-1,1))/2
        lp+=np.log(np.where(up[:,None],s,1-s)+1e-300)
    p=np.exp(lp-lp.max(1,keepdims=True)); p/=p.sum(1,keepdims=True); out.append(math.sqrt(np.mean((th-(p*x).sum(1))**2))); return out

def halved(a):
    "R1847's rule, each step half way from the last to m, from a thing anywhere in a slot; rms of d after n reads, in slots"
    m,w=a; rng=np.random.default_rng(5); N=4000; d=rng.random(N)-.5; s=.25+m/2; out=[]
    for t in range(1,3001):
        d=d-s*np.where(rng.random(N)<(1+np.clip(d/w,-1,1))/2,1,-1); s=(s+m)/2
        if t in (3,10,30,100,300,1000,3000): out.append(math.sqrt(np.mean(d*d)))
        d=d+m*rng.standard_normal(N)
    return out

if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex:
        print("A. One fixed step s, a thing that wanders by m. Mean of d g(d), over m, against (s/m + m/s)/2 for any lean at all")
        J=[(n,w,c,3) for n,w in (("sharp",1),("straight",3),("tanh",3),("error law",3),("error law",30)) for c in (.5,1,2)]
        R=dict(zip(J,ex.map(fixed,J)))
        for n,w in dict.fromkeys((j[0],j[1]) for j in J):
            print(f"   {n:10s} w = {w:2d} m: "+", ".join(f"s = {c:g} m {R[n,w,c,3][0]:.3f} ({(c+1/c)/2:.3f})" for c in (.5,1,2)))
            assert all(abs(R[n,w,c,3][0]-(c+1/c)/2)<.02 for c in (.5,1,2))
        print("\nB. One fixed step of m against the whole record: how far home is from the thing (rms, in m)")
        cs=[("sharp",1)]+[("error law",w) for w in (.3,1,3,10,30)]
        F=list(ex.map(fixed,[(n,w,1,k) for n,w in cs for k in range(4)])); H=list(ex.map(whole,[(n,w,1.,int(250+25*w),k) for n,w in cs for k in range(8)]))
        for i,(n,w) in enumerate(cs):
            h=np.array(H[8*i:8*i+8]); f=math.sqrt(np.mean([q[1]**2 for q in F[4*i:4*i+4]]))
            print(f"   {n if n=='sharp' else 'leaning, w = '+format(w,'g')+' m':22s} one step {f:.3f}   whole record {math.sqrt(h.mean()):.3f} +- {h.std(ddof=1)/math.sqrt(8)/2/math.sqrt(h.mean()):.3f}")
        print("\nC. A thing that holds still, home at the middle of all that is known. What is left (rms, in slots) after n reads")
        S=list(ex.map(still,[(w,1) for w in (1e-9,.01,.1,.5)])); print("   edge blurred over   n = 1, 2, 4, 6, 8, 16, 32 (0.00002 is the grid)")
        for w,s in zip((0,.01,.1,.5),S): print(f"   {w:<6g}            "+"  ".join(f"{v:.5f}" for v in s))
    ph=(np.arange(200000)+.5)/200000*math.pi; u=2*ph
    c2=np.cos(ph)**2; Hb=-(c2*np.log2(c2)+(1-c2)*np.log2(1-c2)); keep=lambda f:2*(np.mean(f*np.cos(u))/np.mean(f))**2+2*(np.mean(f*np.sin(u))/np.mean(f))**2
    print("\nD. K = 2 on a pair's ring, the even weight. What one read tells of the thing, and what it misses (J)")
    print(f"   sharp: 1 bit, J = {1-keep((np.cos(u)>0)*1.):.4f}. By a^2/(a^2 + b^2), one photon's law: {1-Hb.mean():.4f} bit (1/ln 2 - 1 = {1/math.log(2)-1:.4f}), J = {1-keep(c2):.4f}")
    print("   K places from home to across, 2K right round, all leaning alike: the share kept is |mean of e^(iu) in a place|^2")
    rng=np.random.default_rng(2)
    for K in (2,3,4,8):
        c=lambda f:abs(np.mean(f*np.exp(1j*u))/np.mean(f))**2
        sh=((u+math.pi/(2*K))%(2*math.pi)<math.pi/K)*1.; best=0
        for _ in range(300):                              # any lean f, 0 <= f <= 1, its mean 1/2K
            f=np.repeat(rng.random(400)**rng.uniform(.2,30),500); f=f/f.mean()/(2*K); f=np.minimum(f,1); f=f+(1/(2*K)-f.mean())*(1-f)/(1-f).mean()
            best=max(best,c(f))
        ex=(math.sin(math.pi/(2*K))/(math.pi/(2*K)))**2; assert abs(c(sh)-ex)<1e-3 and best<ex
        print(f"   K = {K}: sharp J = {1-c(sh):.4f} (1 - sinc^2(pi/2K) = {1-ex:.4f}), the least of any lean; the least of 300 drawn {1-best:.2f}")
    d=1e-4; fi=(np.cos(ph+d)**2-np.cos(ph-d)**2)**2/(4*d*d)/(c2*(1-c2)); print(f"   photon's law: how finely one answer tells a small turn is the same wherever home stands: {fi[1000:-1000].min():.4f} to {fi[1000:-1000].max():.4f}, but at the ends")
    print("\nE. The handover, digits each wrong with chance q and none put right: digits right in a row before the first wrong one, on the mean")
    for q in (0,.01,.1,.25): print(f"   q = {q}: "+("without end" if q==0 else f"{(1-q)/q:.0f}"))
    print("\nF. Each step half way from the last to m (R1847), the lean straight and w wide, a slot = 1: rms of d after n reads")
    print("   m      w      n = 3, 10, 30, 100, 300, 1000, 3000          settled, sqrt(wm)")
    J=[(.01,1e-9),(.01,.03),(.01,.1),(.01,.5),(0.,1e-9),(0.,.1)]
    with ProcessPoolExecutor(4) as ex:
        for (m,w),o in zip(J,ex.map(halved,J)): print(f"   {m:<6g} {w if w>1e-6 else 0:<6g} "+"  ".join(f"{v:.4f}" for v in o)+(f"   {math.sqrt(w*m):.4f}" if m and w>1e-6 else ""))
