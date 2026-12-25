"""R1857 checked from scratch by a second Claude, 25 December 2026, and what it found run here again (plans/one-rule.md). Next places f times
home's last step. Whole numbers where a thing rests, since its places narrow past what a machine's figures hold. No evidence about the world."""
import math,random
from concurrent.futures import ProcessPoolExecutor
import numpy as np
S=1<<1500; ONE=S>>40          # a move of 1 is 2^1460, the ring 2 pi 2^40 / 1000 round
fl=lambda z: (z>>1400)/2.**60
def few(a):
    "A. a thing that rests, then moves by a bell, with P places kept on each side of home; whole numbers"
    rule,P,rest,seed=a; r=random.Random(seed); R=int(math.pi*2**50)*(S>>50)//1000; w=ONE; W=ONE*ONE; b=0; N=60000 if rest<.95 else 150000; X=M=0.
    for t in range(N):
        K=max(2,(2*R+w)//(2*w)); w=R//K; k=max(-P,min(P-1,b//w)); st=k*w+w//2; b-=st
        if rule=="mean of ten": W+=(st*st-W)//10; w=math.isqrt(W)
        else: w=max(1,abs(st)//rule)
        if r.random()>=rest:
            j=r.gauss(0,1); b+=int(j*2**50)*(ONE>>50); M+=j*j*(t>500)
        if t>500: X+=fl(b)**2
    return X/M
def fro(f,big,small,n=20000):
    "B. to and fro, each move fitted to the places so that the thing lands just past the edge of place `big` or `small` (counted from 0)"
    w=1.;r=0.;s=1;M=L=X=0.;m=[]
    for i in range(n):
        j=big if w<1 else small; x=s*(j+1e-6)*w; m.append(x-r); L+=w*w/12; X+=x*x; d=s*(j+.5)*w; r=x-d; w=f*abs(d); s=-s
    m=np.abs(m[50:]); q=np.mean(m*m)**.5; return L/n/q**2,X/n/q**2,m.min()/q,m.max()/q
def two(f,a,n=4000):
    "two moves, 1 one way and a the other, over and over; the worst of 60 beginnings"
    b=np.random.default_rng(1).uniform(-1,1,60); w=np.full(60,1.); L=X=0.; M=(1+a*a)/2; 
    for t in range(n):
        st=(np.floor(b/w)+.5)*w; b=b-st; w=f*np.abs(st); b=b+(1. if t%2 else -a)
        if t>=n//2: L=L+w*w/12; X=X+b*b
    return (L.max()/(n/2)/M if hasattr(L,'max') else 0),X.max()/(n/2)/M
def bits(a):
    "C. a bell: bits a read leaves by the place kept, given all the places before (the spread followed on 40 points), the loss, and 1/width on the mean"
    kind,v=a; rng=np.random.default_rng(4); n=400; J=40; u=(np.arange(J)+.5)/J-.5; r=np.zeros(n); w=np.full(n,v if kind=="fixed" else .5); W=np.ones(n); p=np.full((n,J),1./J); pw=w.copy(); H=L=I=X=0.; c=0
    for t in range(560):
        x=r+rng.standard_normal(n); d=(np.floor(x/w)+.5)*w; y=d[:,None]+u*w[:,None]; z=y[:,:,None]-(u*pw[:,None])[:,None,:]
        q=(np.exp(-z*z/2)*p[:,None,:]).sum(2)*.3989422804*w[:,None]/J; tot=q.sum(1); p=q/tot[:,None]; r=x-d
        if t>=60: H-=np.log2(tot).mean(); L+=(w*w).mean()/12; I+=(1/w).mean(); X+=(x*x).mean(); c+=1
        pw=w
        if kind=="step": w=v*np.abs(d)
        elif kind=="mean": W=W+(d*d-W)/10; w=v*np.sqrt(W)
    return H/c,L/c,I/c,X/c
def worst(f,seed):
    "D. moves of mean zero, none told by the ones before, drawn from laws of four sizes picked at random: least and most loss and miss"
    r=np.random.default_rng(seed); N=300; o=[]
    v=r.standard_normal((N,1,4))*10**r.uniform(-1.5,1.5,(N,1,4)); p=r.dirichlet([.5]*4,N)[:,None,:]; v=v-(v*p).sum(2,keepdims=True); M=(p*v*v).sum(2)[:,0]; c=np.cumsum(p[:,0,:],1); B=200
    b=np.zeros((N,B))+r.uniform(-1,1,(N,B)); w=np.ones((N,B)); L=X=0.; G=0.
    for t in range(3000):
        st=(np.floor(b/w)+.5)*w; b=b-st; w=np.maximum(f*np.abs(st),1e-12); k=np.minimum((r.random((N,B,1))>c[:,None,:]).sum(2),3); m=np.take_along_axis(np.broadcast_to(v,(N,B,4)),k[:,:,None],2)[:,:,0]; b=b+m
        if t>300: L=L+(w*w).mean(1); X=X+(b*b).mean(1); G=G+(m*m).mean(1)
    return (L/12/G).min(),(L/12/G).max(),(X/G).min(),(X/G).max()
if __name__=="__main__":
    J=[(r,P,q,s) for q in (.9,.99) for P in (4,) for r in (1,2,"mean of ten") for s in range(6)]; BJ=[("step",1.),("step",.5),("fixed",.70),("fixed",.30),("mean",.72),("mean",.30)]
    with ProcessPoolExecutor(4) as e:
        A=e.map(few,J); C=e.map(bits,BJ); W=e.map(worst,(1.,.5,1.,.5),(1,1,2,2)); A=list(A); C=list(C); W=list(W)
    print("A. Four places kept on each side of home, a thing that rests and then moves by a bell: missed before a read over M, give or take")
    for i in range(0,len(J),6):
        x=A[i:i+6]; m=sum(x)/6; g=(sum((y-m)**2 for y in x)/30)**.5; r=J[i][0]; print(f"   rests {100*J[i][2]:.0f} in 100, "+("the mean of ten steps" if r=="mean of ten" else f"places 1/{r} of the step")+f": {m:.2f} +- {g:.2f}")
    print("\nB. Moves chosen against the rule: loss over M, missed over M, and the least and most move over the root mean square")
    for f,j in ((.5,(2,1)),(1.,(1,0))): print(f"   to and fro, fitted to the places, f = {f:g}: "+" ".join(f"{x:.4f}" for x in fro(f,*j)))
    x=max((two(.5,a) for a in np.linspace(1,20,39)),key=lambda z:z[1]); print(f"   two moves over and over, f = 0.5: missed at most {x[1]:.2f}, with a loss of {x[0]:.4f}")
    print("\nC. A bell's moves: bits a read, loss over M, 1/width on the mean, missed over M")
    for (k,v),x in zip(BJ,C): print(f"   {dict(step='the last step times',fixed='one width all along,',mean='the mean of ten steps times')[k]} {v:g}: {x[0]:.2f}  {x[1]:.4f}  {x[2]:.2f}  {x[3]:.3f}")
    print("\nD. 600 laws of four sizes, of mean zero, no move told by the ones before: loss over M, least and most; missed over M, least and most")
    for f,i in ((1.,(0,2)),(.5,(1,3))): z=[W[k] for k in i]; print(f"   f = {f:g}: {min(a[0] for a in z):.4f} to {max(a[1] for a in z):.4f}; {min(a[2] for a in z):.3f} to {max(a[3] for a in z):.3f}")
    print(f"   proved at 1/2: the loss between M/72 = {1/72:.4f} and M/24 = {1/24:.4f}, the miss no more than 9/8; for any moves at all M/108 = {1/108:.4f}, M/12 = {1/12:.4f} and 9/4")
