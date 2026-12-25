"""Home takes its last step again (plans/home-goes-on.md). The first page's write leaves home where it is until the next
read. Here home goes on as it last went, one more step the same, and then to the middle of the place kept; the next places
are up to F times as wide as the change in its step. e is how far off the thing is just after a read, r just before one, a
how much the thing's move differs from its last. Then r' = 2e - e_ + a, whatever the thing's steady move. About 40 seconds."""
import math, random, sys
from fractions import Fraction as Q
from multiprocessing import Pool
import numpy as np
wrap=lambda x:x-math.floor(x+.5)

def exact():
    o=["A. A thing that goes round steadily is a thing that holds still (fractions, on the ring, K the nearest whole number by the half)"]
    def ks(V,on,n=14):
        d,K,s,out=Q(371,1009),2,(V if on else Q(0)),[]     # home begins going as the thing goes; from there on every step is its own
        for t in range(n):
            d=d+V-(s if on else 0); d-=math.floor(d+Q(1,2)); w=Q(1,2*K); i=max(-K,min(K-1,math.floor(d/w))); c=(i+Q(1,2))*w; d-=c
            s=s+c if on else c
            out.append(K); K=max(2,round(1/abs(c)))
        return out
    a=ks(Q(0),1); o.append("   goes on, thing still:                 K "+' '.join(map(str,a)))
    for V in (Q(1,8),Q(3,7),Q(-22,71)): o.append(f"   goes on, thing moves {str(V):>6s} of a round: the same K at every read: {ks(V,1)==a}")
    o.append("   stays, thing still:                   K "+' '.join(map(str,ks(Q(0),0)))); o.append("   stays, thing moves 1/8 of a round:    K "+' '.join(map(str,ks(Q(1,8),0))))
    o.append("B. The line for the places, F times the change in home's step (fractions)")
    def go(e2,e1,e0,F,n,upper=True):
        out=[]
        for t in range(n):
            c=2*e1-e2-e0; r=2*e0-e1; w=F*abs(c); q=abs(r)/w; i=math.floor(q); 
            if q==i and i>0 and not upper: i-=1
            e2,e1,e0=e1,e0,r-(1 if r>=0 else -1)*(i+Q(1,2))*w; out.append(e0)
        return out
    o.append("   F = 2/3, misses 1, -1, 1, then: "+' '.join(map(str,go(Q(1),Q(-1),Q(1),Q(2,3),6)))+"   (to and fro without end)")
    z=go(Q(64,81),Q(-8,9),Q(1),Q(3,4),4); o.append("   F = 3/4, misses 64/81, -8/9, 1, then: "+' '.join(map(str,z))+"   (9/8 larger at each read)")
    o.append("   F = 1/2, misses 1, -1, 1/3, then: "+str(go(Q(1),Q(-1),Q(1,3),Q(1,2),1)[0])+"   (5/6 of the largest of the last three, the most there can be)")
    o.append("G. How it goes on from there")
    o.append("   taking also the change again, and the change of the change: the miss of a thing moving by chance is C(2n,n) M: "+', '.join(str(sum(math.comb(n,k)**2 for k in range(n+1))) for n in range(5)))
    for g in (Q(1),Q(1,2)):
        r=[Q(1),Q(1)]; 
        while len(r)<8: r.append((2-g)*r[-1]-r[-2])
        o.append(f"   a home only pushed, {g} of the miss at each read and never stepped, read without loss: "+' '.join(map(str,r))+" ...")
    return '\n'.join(o)

def worst(a):
    """the most the largest of three misses can be after n reads, by any parts up to F and any steady move, the worst kept and changed"""
    F,A=a; rng=np.random.default_rng(5); N,T=(40000,36) if A else (120000,12)
    def one(e2,e1,e0,f,side,m0,m1):
        c=2*e1-e2-e0+m0; r=2*e0-e1+m1; w=np.maximum(f*np.abs(c),1e-300); q=np.abs(r)/w; i=np.floor(q+1e-12); i=np.where((np.abs(q-np.round(q))<1e-9)&side&(np.round(q)>0),np.round(q)-1,i)
        return r-np.where(r>=0,1,-1)*(i+.5)*w
    X=rng.uniform(-1,1,(N,3)); X[:N//2]=np.sign(X[:N//2])*rng.choice([1,1,.5,1/3,.75],(N//2,3)); P=np.where(rng.random((N,T))<.6,F,F*rng.uniform(.02,1,(N,T))); S=rng.random((N,T))<.5; m=A*rng.choice([-1,1],(N,T+1)); best=np.zeros(T); big=0
    for it in range(14):
        X=X*0 if A else X/np.maximum(np.abs(X).max(1,keepdims=True),1e-9)
        a,b,c=X.T; o=[]
        for t in range(T):
            n=one(a,b,c,P[:,t],S[:,t],m[:,t],m[:,t+1]); old=np.maximum(np.maximum(np.abs(a),np.abs(b)),np.abs(c)); a,b,c=b,c,n; o.append(np.maximum(np.maximum(np.abs(a),np.abs(b)),np.abs(c)))
            if A: big=max(big,float((np.abs(n)-(5*old+3*A)/6).max()))
        o=np.array(o); best=np.maximum(best,o.max(1)); keep=np.unique(np.concatenate([np.argsort(-o[t])[:1500] for t in range(T)])); j=rng.choice(keep,N); s=rng.choice([0,.3,.05,.005],(N,1))
        X=X[j]+s*rng.normal(size=(N,3)); P=np.clip(P[j]+(rng.random((N,T))<.25)*F*rng.normal(0,.2,(N,T)),.01*F,F); S=S[j]^(rng.random((N,T))<.1); m=np.where(rng.random((N,T+1))<.1,-1,1)*m[j]
    if A: return f"   F = {F}, no miss to begin with and each move up to A = {A:.0f} from the last: the largest miss after a read found in 36 reads {best.max():.2f}; at most 3 by the argument, whose step (5E + 3A)/6 is {'never passed' if big<1e-9 else 'PASSED by '+str(big)}"
    return f"   F = {F:.4f}: "+' '.join(f'{b:.3f}' for b in best)

def laws(n):
    m=1/n
    return {'holds still':lambda r,t,p:0.,'steady':lambda r,t,p:m*1.0317,'steady, pace 1% to and fro':lambda r,t,p:m*(1+.01*math.sin(t/5)),'steady, pace 10% to and fro':lambda r,t,p:m*(1+.1*math.sin(t/5)),'by chance, a bell':lambda r,t,p:r.gauss(0,m),'half told by the last':lambda r,t,p:.5*p+r.gauss(0,m*math.sqrt(.75)),'0.9 told by the last':lambda r,t,p:.9*p+r.gauss(0,m*math.sqrt(.19)),'rests 9 in 10':lambda r,t,p:r.gauss(0,m*math.sqrt(10)) if r.random()<.1 else 0.,'a strict to and fro':lambda r,t,p:m*(-1)**t}
def run(law,rule,N,seed,cap=2**45,skip=200,K0=2):
    r=random.Random(seed); x=wrap(r.random()); K=K0; s=0.; p=0.; miss=mv=ls=0.; kk=[]; on=False
    for t in range(N):
        m=law(r,t,p); p=m; x=wrap(x+m-(s if on else 0.)); w=1/(2*K); i=max(-K,min(K-1,math.floor(x/w))); c=(i+.5)*w
        if t>=skip: miss+=x*x; mv+=m*m; ls+=(math.pi*w)**2/3
        kk.append(math.log2(K)); x-=c; n=c+(s if on else 0.); ch=abs(n-s); x+=(r.random()-.5)*w*2**-30
        if rule=='stays': wid,on=abs(n),False
        elif rule=='goes on': wid,on=ch,True
        else: on=ch<abs(n); wid=min(ch,abs(n))
        s=wrap(n); K=min(cap,max(2,round(1/max(wid,1e-30))))
    n=N-skip; return miss/n,ls/n,mv/n,kk
RULES=('stays','goes on','the nearer')
def rate(rule_law):
    rule,name=rule_law; f=laws(8)[name]; z=[run(f,rule,40,s,2**200)[3] for s in range(1500)]
    return f"   {name:12s} {rule:11s} K after 5, 10, 20, 39 reads, in doublings, the middle one: "+' '.join(f'{sorted(k[j] for k in z)[750]:5.1f}' for j in (5,10,20,39))+f";  the least at 39: {min(k[39] for k in z):.1f}"
def stream(name):
    o=f"   {name:28s}"
    for rule in RULES:
        miss,ls,mv,kk=run(laws(16)[name],rule,30000,2); k=sorted(kk[200:])[len(kk)//2]
        o+=f" | miss {miss/mv:6.3f} loss {ls/mv/(2*math.pi)**2:7.4f} K 2^{k:4.1f}" if mv else f" | {'told without end':>25s} K 2^{k:4.1f}"
    return o
def told(rho):
    f=lambda r,t,p: rho*p+r.gauss(0,math.sqrt(1-rho*rho)/40); v=[(lambda z:z[0]/z[2])(run(f,k,60000,3)) for k in RULES]
    return f"   {rho:4.2f}: stays {v[0]:.3f}   goes on {v[1]:.3f} (2(1 - rho) 48/43 = {2*(1-rho)*48/43:.3f})   the nearer {v[2]:.3f}"
def near(a):
    """the third rule, parts up to F: starts by chance, then the worst kept and changed"""
    F=a; rng=np.random.default_rng(3); N,T=30000,60
    def new(n):
        P=np.where(rng.random((n,T))<.5,F,F*rng.uniform(.02,1,(n,T))); k=rng.random(n)<.3; P[k]=(F*rng.uniform(.3,1,k.sum()))[:,None]; V=rng.choice([0,.1,.5,1,3],n)*rng.choice([1.,1.,.77],n)
        return [rng.uniform(-1,1,n),V+rng.uniform(-1,1,n),rng.uniform(.05,1.5,n),V,P,rng.random((n,T))<.5,rng.random(n)<.5]
    def go(E,S,W,V,P,B,On):
        e,s,w,on=E,S,W,On; z=[]
        for t in range(T):
            x=e+V-np.where(on,s,0); q=np.abs(x)/w; i=np.floor(q); i=np.where((np.abs(q-np.round(q))<1e-9)&(np.round(q)>0)&B[:,t],np.round(q)-1,i); c=np.where(x>=0,1,-1)*(i+.5)*w
            e=x-c; n=c+np.where(on,s,0); ch=np.abs(n-s); on=ch<np.abs(n); w=np.maximum(P[:,t]*np.minimum(ch,np.abs(n)),1e-12); s=n; z.append(np.abs(e))
        return np.max(z[-6:],0)
    Z=new(N); best=0; first=None
    for it in range(12):
        l=go(*Z); first=(l>1e-3).mean() if first is None else first; best=max(best,l.max()); j=rng.choice(np.argsort(-l)[:3000],N-N//5); Y=[a[j].copy() for a in Z]; M=rng.random(Y[4].shape)<.1; Y[4]=np.clip(np.where(M,Y[4]+F*rng.normal(0,.2,M.shape),Y[4]),.02*F,F); s=rng.choice([0,.02,.2],j.size)
        Y[0]=Y[0]+s*rng.normal(size=s.size); Y[1]=Y[1]+s*rng.normal(size=s.size); Z=[np.concatenate(q) for q in zip(Y,new(N//5))]
    return f"   F = {F:.3f}: the worst miss found after 60 reads {best:.1e}, from 1; of starts by chance, still over 1/1000: {first:.4f}"
if __name__=='__main__':
    with Pool() as p:
        W=p.map_async(worst,[(.25,0),(.5,0),(.625,0),(2/3,0),(.5,1.)],1); R=p.map_async(rate,[(r,n) for n in ('holds still','steady') for r in RULES],1); S=p.map_async(stream,list(laws(16)),1); D=p.map_async(told,[0,.25,.5,.55,.75,.9],1); H=p.map_async(near,[.5,2/3,1.],1)
        head,tail=exact().split("G. "); print(head,end=''); w=W.get()
        print("C. The largest of three misses in a row, at the worst, 1 to 12 reads after it was 1; any parts up to F, any steady move"); print('\n'.join(w))
        print("D. How fast each way closes in, by the half; a steady move is an eighth of a round"); print('\n'.join(R.get()))
        print("E. Streams made for it, by the half: the square missed before a read and the loss, over M, the move's mean square"); print(' '*31+''.join(f" | {r:34s}" for r in RULES)); print('\n'.join(S.get()))
        print("F. Moves told by the one before to a share rho: what is missed before a read, over M"); print('\n'.join(D.get()))
        print("G. "+tail)
        print("H. The third way, home doing whichever would have brought it nearer at the read just gone; places up to F of the smaller length"); print('\n'.join(H.get()))
        print(f"   by the half and narrow places, moves by chance on a bell are missed by 1 + (atan 2 + 2/5)/pi = {1+(math.atan(2)+.4)/math.pi:.3f} M")
