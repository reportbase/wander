"""How much of the record a cycle needs when the thing moves (plans/moving-record.md). A pair's ring; every length in
slots of the read, so a slot is 1. A read lays edges one slot apart, one at home, and one place is kept. Between reads the
thing moves: by at most m (part A, worst case, exact), or by a normal amount of spread m (part B, a stream made for it,
no evidence about the world). Homes go on by moves alone; part C is the handover."""
import sys, math
from fractions import Fraction as F
from concurrent.futures import ProcessPoolExecutor
import numpy as np

def worst_piece(W, off):
    "an interval of width W cut by edges one slot apart, the first edge at off: its widest piece"
    cuts=[F(0)]; x=off
    while x<W:
        if x>0: cuts.append(x)
        x+=1
    cuts.append(W); return max(b-a for a,b in zip(cuts,cuts[1:]))

def part_a():
    print("A. A thing that moves at most m slots between reads. Width it is known to, just after a read, worst case, in slots")
    print("   m      whole record   one step of m   last place alone   no cycle (home fixed)")
    for m in (F(0),F(1,64),F(1,16),F(1,8),F(1,6),F(1,4),F(3,8),F(1,2)):
        W=F(1)+2*m                                   # what is known before the second read
        for _ in range(60):
            best=min(worst_piece(W,F(j,64)*min(W,1)) for j in range(64))   # any home whatever
            mid=worst_piece(W,(W/2)%1)                                     # home at the middle
            assert mid==best or mid-best<F(1,64), (m,W,mid,best)
            W=mid+2*m if m else mid
            W=W.limit_denominator(10**12)
        rec=W-2*m
        # one step of m: before a read home is within 2m of the thing; the last place alone is a step of half a slot
        step=lambda s: s+m
        for s in ((m,) if m else ())+((F(1,2),) if m<=F(1,2) else ()):
            e=[-(s+m),s+m]                            # carried by the rule it stays inside itself, and fills it
            img=[(0-m-s),(s+m)+m-s,(-(s+m))-m+s,0+m+s]
            assert min(img)==e[0] and max(img)==e[1]
        f=lambda x:f"{float(x):.4f}"
        print(f"   {str(m):5s}  {f(rec):12s}   {f(step(m)) if m else 'none':12s}    {f(step(F(1,2))):12s}       1.0000")
        if m: assert abs(rec-min(F(1),2*m))<F(1,10**6)
    print("   So: whole record min(1, 2m); a step of m, 2m; a step of s >= m, s + m; last place alone, 1/2 + m; no cycle, 1.")
    print("   Last place alone within twice the whole record from m = 1/6 on; nothing to gain by any rule from m = 1/2 on.")
    print("   Reads from the first until within a tenth of the best, home at the middle: ",end="")
    for m in (F(1,1024),F(1,256),F(1,64),F(1,16)):
        W=F(1);n=1
        while W>F(22,10)*m: W=(W+2*m)/2;n+=1
        print(f"m = {m}: {n}; ",end="")
    print("about log2(1/m) + 3 less one or two")

L=8; G=2048; DX=L/G                                    # the ring, in slots, and its grid
def windowed(a):
    s,mem,N,T,seed=(*a,0)[:5]
    rng=np.random.default_rng(int(1e6*s)+mem+1000*seed); x=np.arange(G)*DX
    d=np.minimum(x,L-x); ker=np.fft.rfft(np.exp(-d*d/(2*s*s))/np.exp(-d*d/(2*s*s)).sum())
    th=rng.random(N)*L; home=rng.random(N)*L; kept=[]; err=[]; p=np.ones((N,G))/G
    for t in range(T):
        k=np.floor((th-home)%L); lo=(home+k)%L
        ind=(((x[None,:]-lo[:,None])%L)<1).astype(float)
        if mem==0: q=p*ind                             # the whole record
        else:
            kept=(kept+[ind])[-mem:]; q=kept[0]
            for i in kept[1:]: q=np.maximum(np.fft.irfft(np.fft.rfft(q,axis=1)*ker,G,axis=1),0)*i
        tot=q.sum(1,keepdims=True); bad=tot[:,0]<1e-12
        if bad.any(): q[bad]=ind[bad]; tot=q.sum(1,keepdims=True)
        q=np.maximum(np.fft.irfft(np.fft.rfft(q/tot,axis=1)*ker,G,axis=1),0); q/=q.sum(1,keepdims=True); p=q
        z=(q*np.exp(2j*np.pi*x/L)).sum(1); home=(np.angle(z)/(2*np.pi)*L)%L   # the middle of what is left
        th=(th+s*rng.standard_normal(N))%L
        if t>=T//4: err.append(((th-home+L/2)%L)-L/2)
    return math.sqrt(np.mean(np.square(err)))

def steps(a):
    s,st=a; rng=np.random.default_rng(7); e=np.zeros(20000); acc=[]
    n=int(600+40/s)
    for t in range(n):
        k=np.floor(e/1.0)
        e=e-(st*np.sign(k+.5) if st<.5 else k+.5)+s*rng.standard_normal(20000)
        if t>n/2: acc.append(np.mean(e*e))
    return math.sqrt(np.mean(acc))

def part_b(ex):
    S=(1/64,1/16,1/4,1.0); M=(1,2,3,4,6,8,12,0); N,T=60,80
    jobs=[(s,m,N,T) for s in S for m in M]
    r=dict(zip([(j[0],j[1]) for j in jobs],ex.map(windowed,jobs)))
    sj=[(s,c*s) for s in S for c in (.25,.5,.75,1,1.5,2,4) if c*s<.5]+[(s,.5) for s in S]
    q=dict(zip(sj,ex.map(steps,sj)))
    print("\nB. A thing that wanders by a normal amount, spread m slots, between reads. How far it is from home just before a")
    print("   read (root mean square), over m, by how many of the last kept places set home")
    print("   m       "+"".join(f"{('last '+str(m)) if m else 'all':>9s}" for m in M)+"   no cycle")
    for s in S:
        print(f"   {s:<7.4f} "+"".join(f"{r[s,m]/s:9.2f}" for m in M)+f"{math.sqrt(1/12+s*s)/s:11.2f}")
    v=np.square(list(ex.map(windowed,[(1/16,0,100,200,k) for k in range(1,25)])))*256
    u=np.mean([steps((1/16,1/16))**2,])*256; a,b=v.mean(),v.std(ddof=1)/math.sqrt(len(v))
    print(f"   More finely at m = 1/16: all, {math.sqrt(a):.3f} +- {b/2/math.sqrt(a):.3f}; one fixed step of m, {math.sqrt(u):.3f}")
    rng=np.random.default_rng(3); e=np.zeros(20000); got=[]
    for c in (.5,1,2):
        for law in (lambda n:rng.standard_normal(n), lambda n:rng.uniform(-3**.5,3**.5,n)):
            acc=[]
            for t in range(1500):
                e=e-c*np.sign(e+1e-300)+law(20000)
                if t>300: acc.append(np.abs(e).mean())
            got.append((c,np.mean(acc))); assert abs(np.mean(acc)-(c+1/c)/2)<.02
    print("   Mean distance from home by one fixed step s, exactly (s/m + m/s)/2 of m whatever the law of the moves:",
          ", ".join(f"{c:g}: {v:.3f}" for c,v in got))
    print("   One fixed step toward the kept side, and nothing else kept, by the step's size over m")
    for s in S:
        row=[(st/s,v) for (a,st),v in q.items() if a==s and st!=.5]
        if row: print(f"   {s:<7.4f} "+", ".join(f"{c:g}: {v/s:.2f}" for c,v in row)+f"; last place alone: {q[s,.5]/s:.2f}")
        else: print(f"   {s:<7.4f} last place alone: {q[s,.5]/s:.2f}")

def part_c():
    print("\nC. The handover at K = 2, 4, 16: each stretches what the thing moves by K. Handovers until a move of m slots at the")
    print("   first read is half the ring either way (K slots), when a read tells nothing of where it was")
    for m in (1/1024,1/64,1/16,1/4):
        print(f"   m = {m:<9.4g}"+", ".join(f"K = {K}: {max(0,math.log(K/2/m)/math.log(K)):.1f}" for K in (2,4,16)))

if __name__=="__main__":
    part_a(); sys.stdout.flush()
    with ProcessPoolExecutor(4) as ex: part_b(ex)
    part_c()
