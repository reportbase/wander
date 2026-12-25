"""Can home run away when an answer only leans? (R1862 with R1848.) A read's places are w wide, laid from home; the
thing is x from home; the place kept is any one, i, and home goes to its middle. The next places are at most F times
that step wide. About half a minute, four at a time."""
import numpy as np, random
from math import pi,ceil,erf,sqrt
from multiprocessing import Pool
wrap=lambda a:(a+pi)%(2*pi)-pi
def ring(F,M,lean,N=60000,seed=3,vary=False,skip=1000):
    """on the ring, once round 2 pi, 2K places of pi/K, K the least whole number with places no wider than F steps.
    lean(r,w,K) is by how much the answer is out, so the place kept is the one x + e is in.
    Back: the rms step, the rms gap from the thing to the kept place, the rms miss after a read, how often K is 2, the rms move."""
    r=random.Random(seed); T=0.; H=.3; K=4; a=b=c=k2=mm=0.
    for n in range(N):
        m=r.gauss(0,M) if M else 0.; T+=m; w=pi/K; g=wrap(T-H); y=wrap(g+lean(r,w,K)); i=min(int(abs(y)/w),K-1)
        d=(i+.5)*w*(1 if y>=0 else -1); gap=max(0.,abs(wrap(g-d))-w/2); H=wrap(H+d); f=F*(r.uniform(.05,1) if vary else 1)
        K=max(2,min(10**12,ceil(pi/abs(d)/f-1e-12)))
        if n>=skip: a+=d*d; b+=gap*gap; c+=wrap(T-H)**2; k2+=K==2; mm+=m*m
    n=N-skip; return sqrt(a/n),sqrt(b/n),sqrt(c/n),k2/n,sqrt(mm/n)
bell=lambda s:(lambda r,w,K:r.gauss(0,s))
hard=lambda s:(lambda r,w,K:r.uniform(-s,s)*sqrt(3))
anyw=lambda p:(lambda r,w,K:r.uniform(-pi,pi) if r.random()<p else 0.)
nextd=lambda p:(lambda r,w,K:0. if r.random()>=p else w*r.choice((-1,1)))
bellp=lambda q:(lambda r,w,K:r.gauss(0,q*w))
def tail(r,w,K):                                    # sin^2(pi t)/(pi t)^2 in places, the inverse square, cut by the ring
    while True:
        z=r.uniform(-1,1)
        if r.random()<.5: t=z; q=1.
        else: t=1/z if z else 1e9; q=1/(t*t)
        if r.random()*q<=(np.sinc(t))**2: return float(t)*w
def P(name,q):                                      # chance of the place j on from the right one; v where in its place
    if name=="next": return lambda v:[(0,1-q+0*v),(1,q/2+0*v),(-1,q/2+0*v)]
    J=int(4*q+2); ph=np.vectorize(lambda t:.5*(1+erf(t/sqrt(2)/max(q,1e-9))))
    return lambda v:[(j,ph(j+1-v)-ph(j-v)) for j in range(-J,J+1)]
def grow(F,law,q,vary,n=240,it=160,pw=2):
    """home's mean square step over a read, the thing holding still: by what factor it goes in the long run, for places
    F steps wide at every read, or (vary) the worst that parts up to F can do. Under 1 it is closed in on."""
    p=P(law,q); J=max(j for j,_ in p(np.zeros(1))); um=2*J+1.; u=(np.arange(n)+.5)*um/n; tab=[]
    for f in ([F*k/12 for k in range(1,13)] if vary else [F]):
        X=u/f; i=np.floor(X); v=X-i; rows=[]
        for j,pr in p(v):
            h=(i+j+.5)*f; s=np.abs(h); un=np.abs(u-h)/s; rows.append((pr*s**pw,np.minimum((un/um*n),n-1).astype(int)))
        tab.append(rows)
    v=np.ones(n); g=0.
    for t in range(it):
        new=np.max([sum(c*v[k] for c,k in rows) for rows in tab],0); m=new.max(); v=new/m
        if t>=it-40: g+=np.log(m)
    return float(np.exp(g/40))
def thr(a):
    F,law,vary,hi,n=a[:5]; pw=a[5] if len(a)>5 else 2; lo=0.
    if grow(F,law,hi,vary,n,pw=pw)<1: return hi
    for _ in range(9):
        q=(lo+hi)/2
        if grow(F,law,q,vary,n,pw=pw)<1: lo=q
        else: hi=q
    return lo
def kap(q):                                          # the rms miss after a read, in places, at the worst spot
    v=np.linspace(0,1,201); J=int(5*q+3); ph=np.vectorize(lambda t:.5*(1+erf(t/sqrt(2)/q)))
    return sqrt(max(sum((ph(j+1-v)-ph(j-v))*(v-j-.5)**2 for j in range(-J,J+1))))
if __name__=="__main__":
    pool=Pool(4)
    print("A. The kept place is the right one for another point, e from the thing. So home follows that point, whose moves are")
    print("   m + e' - e, and the bound for a certain answer holds of it: rms step <= C (rms move + 2 rms e), C = 6 by the")
    print("   step, 2 by the half. e is the gap from the thing to the kept place, 0 where that is the one it is in.")
    leans=[("bell, 0.05",bell(.05)),("hard ends, 0.05",hard(.05)),("anywhere, 1 in 100",anyw(.01)),("next door, 3 in 10",nextd(.3)),("next door, 6 in 10",nextd(.6)),("bell, 1 place",bellp(1.)),("anywhere, 1 in 2",anyw(.5))]
    for F,C in ((1.,6),(.5,2)):
        w=0
        for nm,l in leans:
            for M in (0,.003,.1,1.):
                for vy in (0,1):
                    s,e,_,_,m=ring(F,M,l,12000,vary=vy,skip=0); w=max(w,s/(m+2*e+1/110))
        print(f"   no part over {F}: over 56 streams the step came to at most {w:.2f} of that, where {C} is allowed")
    print("B. A lean with a width of its own, 0.01 of the ring's unit, whatever the places. rms, in leans:")
    print("   lean               places             thing holds still: step, home's miss     moves by 1 lean: step, miss")
    for nm,l in (("bell",bell(.01)),("hard ends",hard(.01))):
        for F,vy,t in ((1.,0,"the step"),(1.,1,"any up to the step"),(.5,0,"half")):
            a=ring(F,0,l,vary=vy); b=ring(F,.01,l,vary=vy); print(f"   {nm:18s} {t:20s} {a[0]*100:5.2f} {a[2]*100:6.2f} {b[0]*100:28.2f} {b[2]*100:6.2f}")
    print("C. A lean that goes with the places: the place next door kept with the chance p, half to each side, however")
    print("   narrow the places. The p at which a still thing's mean square step stops shrinking (computed, two grids)")
    Fs=(.5,.75,1.,1.25); jobs=[(F,"next",v,1.,n) for F in Fs for v in (0,1) for n in (240,480)]; r=pool.map(thr,jobs,1)
    for k,F in enumerate(Fs): print(f"   places {F:4.2f} of the step: {r[4*k]:.3f} {r[4*k+1]:.3f}    any part up to it, at worst: {r[4*k+2]:.3f} {r[4*k+3]:.3f}")
    r=pool.map(thr,[(1.,"next",0,1.,n,1e-3) for n in (240,480)],1)
    print(f"   places 1.00 of the step, and not the mean square but the usual still thing (the mean of the log): closed in on up to {r[0]:.3f} {r[1]:.3f}")
    print("   by the half, proved: home's rms miss after a read is at most sqrt(1/4 + p) of a place, under 1 for p under 3/4")
    v=np.linspace(0,1,1001); print("   that miss at the worst spot, p = 2/3:",f"{sqrt(max((1/3)*(v-.5)**2+(1/3)*(v-1.5)**2+(1/3)*(v+.5)**2)):.4f}, and sqrt(1/4+2/3) = {sqrt(11/12):.4f}")
    print("   (the right place is kept more often than either next door for p under 2/3)")
    print("D. By a bell q places wide. The q at which it stops shrinking; and the q up to which the proof reaches, which is")
    print("   where home's rms miss after a read is 1/(2F) of a place")
    jobs=[(F,"bell",v,3.,n) for F in Fs for v in (0,1) for n in (240,480)]; r=pool.map(thr,jobs,1)
    qs=np.linspace(.02,2.5,125); ks=[kap(q) for q in qs]
    for k,F in enumerate(Fs):
        ok=[q for q,c in zip(qs,ks) if c*2*F<1]; print(f"   places {F:4.2f} of the step: {r[4*k]:.3f} {r[4*k+1]:.3f}    any part up to it: {r[4*k+2]:.3f} {r[4*k+3]:.3f}    proved up to "+(f"{max(ok):.2f}" if ok else "none"))
    print("E. On the ring, a thing that moves by 0.001: the rms step in moves, and how often K is back at 2")
    for F,t in ((1.,"the step"),(.5,"half"),(.25,"a quarter")):
        for nm,l in (("sharp",nextd(0)),("next door, p = 0.4",nextd(.4)),("next door, p = 0.6",nextd(.6)),("next door, p = 0.9",nextd(.9)),("bell, 1 place",bellp(1.)),("bell, 2 places",bellp(2.)),("inverse square",tail),("anywhere, 1 in 10",anyw(.1))):
            a=[ring(F,.001,l,40000,seed=q) for q in (1,2)]; print(f"   {t:10s} {nm:20s} {a[0][0]*1e3:9.1f} {a[1][0]*1e3:9.1f}    K = 2 at {100*(a[0][3]+a[1][3])/2:6.2f} reads in 100")
