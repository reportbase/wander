"""R1857 and R1856 at the same bits a read, with every place there (25 December 2026; plans/wsc-plan.md found it, plans/one-rule.md has it).
A: the twelve laws of check.py, no move told by the ones before; the bits are what the place kept leaves, given every place before it,
as second.py counts them, the spread followed on J pieces of the place. B: moves told by the ones before, where a strict to and fro is
the exception; bits by the one code of runs/wsc/machine.py. Streams made for it, no evidence about the world. Twenty seconds."""
import math,os,sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","wsc"))
from machine import follow,nearer,CURVE
# a law: (parts, atoms) before scaling; a part (share, kind), kind n a bell, l falls off alike, u even; an atom (share, move)
LAWS={"a bell":([(1,"n")],[]),"even up to a most":([(1,"u")],[]),"falls off alike":([(1,"l")],[]),"a bell, rests 90":([(.1,"n")],[(.9,0)]),"a bell, rests 99":([(.01,"n")],[(.99,0)]),
 "one size":([],[(.5,1),(.5,-1)]),"one size or a rest":([],[(.5,1),(.5,0)]),"+10 one in 11, else -1":([],[(1/11,10),(10/11,-1)]),"3 in 100 twenty times larger":([],[(.485,1),(.485,-1),(.015,20),(.015,-20)]),
 "1 in 1,000 fifty times larger":([],[(.4995,1),(.4995,-1),(.0005,50),(.0005,-50)]),"one size, rests 90":([],[(.05,1),(.05,-1),(.9,0)]),"one size, rests 99":([],[(.005,1),(.005,-1),(.99,0)])}
MS={"n":1,"u":1/3,"l":2}
def count(a):
    "bits a read leaves, the loss over M, and the mean square of home's own miss after a read"
    nm,kind,f=a; parts,atoms=LAWS[nm]; g=1/math.sqrt(sum(s*MS[k] for s,k in parts)+sum(s*v*v for s,v in atoms)); r0=np.random.default_rng(4)
    n=240; J=24; T0,T=60,460 if "99" not in nm and "1,000" not in nm else 1060
    P=np.array([s for s,_ in parts]+[s for s,_ in atoms]); cut=np.cumsum(P/P.sum()); u=np.arange(J+1)/J-.5; c=(u[1:]+u[:-1])/2
    r=r0.uniform(-.25,.25,n); w=np.full(n,.5); pw=w.copy(); W=np.ones(n); p=np.full((n,J),1./J); H=L=X=0.; k=0
    for t in range(T):
        which=np.minimum(np.searchsorted(cut,r0.random(n)),len(P)-1); m=np.zeros(n)
        for i,(s,q) in enumerate(parts): m=np.where(which==i,{"n":r0.standard_normal(n),"l":r0.laplace(0,1,n),"u":r0.uniform(-1,1,n)}[q],m)
        for i,(s,v) in enumerate(atoms): m=np.where(which==i+len(parts),v,m)
        x=r+g*m; d=(np.floor(x/w)+.5)*w; hi=d[:,None]+u*w[:,None]; lo=u*pw[:,None]; q=np.zeros((n,J))
        for s,kd in parts:
            if kd=="u":                                  # its edges are sharp, so taken whole over each old piece
                G=lambda z: np.where(z>1,z,np.where(z<-1,0.,(z+1)**2/4)); z=(hi[:,:,None]-lo[:,None,:])/g; D=G(z); Q=(D[:,1:,:-1]-D[:,1:,1:]-D[:,:-1,:-1]+D[:,:-1,1:])/(pw[:,None,None]/J/g)
            else:
                z=(d[:,None]+c*w[:,None])[:,:,None]/g-(c*pw[:,None])[:,None,:]/g; Q=(np.exp(-z*z/2)*.3989422804 if kd=="n" else np.exp(-abs(z))/2)*(w[:,None,None]/J/g)
            q+=s*(Q*p[:,None,:]).sum(2)
        for s,v in atoms:                                # the old pieces moved whole, and how much of each lies in each new one
            a=lo+g*v; O=np.minimum(hi[:,1:,None],a[:,None,1:])-np.maximum(hi[:,:-1,None],a[:,None,:-1]); q+=s*(np.clip(O,0,None)*p[:,None,:]).sum(2)/(pw[:,None]/J)
        tot=q.sum(1); tot=np.maximum(tot,1e-300); p=np.where(tot[:,None]>1e-250,q/tot[:,None],1./J); r=x-d
        if t>=T0: H-=np.log2(np.maximum(tot,1e-15)).mean(); L+=(w*w).mean()/12; X+=(r*r).mean(); k+=1
        pw=w
        if kind=="last": w=f*np.abs(d)
        elif kind=="mean": W=W+(d*d-W)/10; w=f*np.sqrt(W)
        w=np.maximum(w,1e-12)
    return H/k,L/k,X/k
def ordered(nm,n=40000,m=.0005):
    r=np.random.default_rng(5)
    if nm.startswith("told"):
        a=float(nm.split()[-1]); z=r.standard_normal(n); x=np.zeros(n)
        for t in range(1,n): x[t]=a*x[t-1]+z[t]
    else: x=np.resize(np.array({"to and fro":(1,-1),"to and fro by 1 and 3":(1,-3),"one way":(1,),"one way by 1 and 3":(1,3),"on, on, back, three rests":(1,1,-1,0,0,0)}[nm],float),n)
    M=(x*x).mean(); x=(x*m/math.sqrt(M)).tolist(); w=follow(x,"write",.5); C=[follow(x,"mean",f) for f in CURVE["mean"]]; v,e=nearer(w,C,1)
    return w[0],4**w[1]/m/m,C[CURVE["mean"].index(.5)][0],4**C[CURVE["mean"].index(.5)][1]/m/m,-v,e
B=["told in part by the last 0.5","told in part by the last 0.9","told against the last -0.5","one way","one way by 1 and 3","on, on, back, three rests","to and fro","to and fro by 1 and 3"]
if __name__=="__main__":
    J=[(nm,k,f) for nm in LAWS for k,f in (("last",.5),("mean",.5),("mean",.3))]
    with ProcessPoolExecutor(4) as e: A=list(e.map(count,J)); O=list(e.map(ordered,B))
    print("A. No move told by the ones before: bits a read leaves, the loss over M, home's own mean square miss after a read over M\n"+" "*32+"half the last step       half the mean of ten     0.3 of the mean of ten")
    for i in range(0,len(J),3): print(f"{J[i][0]:30s}  "+"   ".join(f"{b:5.2f} {l:.4f} {x:.4f}" for b,l,x in A[i:i+3]))
    print("(no width goes under 1e-12, so where a thing rests 99 reads in 100 half the last step leaves at least the bits shown)")
    E=0.5772156649/math.log(2); d=[A[3*i][0]-A[3*i+1][0] for i in (1,0,2)]
    print("\nWorked, for places far narrower than the moves: what a width that follows one step pays against one held, half log2 of the steps' mean\nsquare less their mean log2, bits a read; and what it paid above against half the mean of ten")
    for nm,x,y in zip(("steps spread evenly","a bell's","steps that fall off alike"),(1/math.log(2)-math.log2(3)/2,(E+1)/2,.5+E),d): print(f"{nm:30s}  {x:.2f}  {y:.2f}")
    print("\nB. Moves told by the ones before: bits by one code, home's own mean square miss after a read over M; last, by how many bits a read\nthe mean of ten is nearer at the same bits (a bit is half the gap), negative where it is farther; >= where its curve starts later\n"+" "*32+"half the last step       half the mean of ten")
    for nm,(b,l,b2,l2,v,e) in zip(B,O): print(f"{nm:30s}  {b:5.2f} {l:.4f}             {b2:5.2f} {l2:.4f}         {'>= ' if e<0 else '<= ' if e>0 else '   '}{v:+.2f}")
