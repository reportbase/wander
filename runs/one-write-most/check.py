# One write for a K that has a most (plans/one-write-most.md). Made-up moves on a ring, once round 2 pi, narrowest place w.
import numpy as np
from math import pi
UP,DN=1.33,.7
def law(kind,r,n,t,rng,st={}):
    if kind=='bell': return rng.normal(0,r,n)
    if kind=='rests 9 in 10': return np.where(rng.random(n)<.1,rng.normal(0,r*10**.5,n),0.)
    if kind=='steady': return np.full(n,r)
    if kind=='to and fro': return np.full(n,r*(-1)**t)
    if kind=='ten on, ten back': return np.full(n,r*(-1)**(t//10))
def step(d,s,side,J,rule):
    """one read: d the thing from home, s home's last step, side the last side kept"""
    w=pi/J; K=np.clip(np.ceil(pi/np.maximum(s,1e-300)-1e-9),2,J); p=pi/K
    sg=np.where(d>=0,1.,-1.); k=np.minimum(np.floor(np.abs(d)/p),K-1); mid=(k+.5)*p
    sh=np.minimum(np.where(sg==side,UP,DN)*s,w/2); fine=(k==0)&(s<=w*(1+1e-9))
    if rule=='middle': g=mid
    elif rule=='shares': g=np.minimum(np.where(sg==side,UP,DN)*s,pi/2)
    else: g=np.where(fine,sh,mid)
    return d-sg*g,g,sg,p
wrap=lambda d:(d+pi)%(2*pi)-pi
def run(rule,kind,J,r,T=700,B=300,N=3000):
    rng=np.random.default_rng(7); w=pi/J; d=rng.uniform(-w,w,N); s=np.full(N,w); side=np.zeros(N); a=0.
    for t in range(T):
        d,s,side,p=step(wrap(d+law(kind,r*w,N,t,rng)),s,side,J,rule)
        if t>=B: a+=np.mean(d*d)
    return a/(T-B)/(r*w)**2
R=(.01,.1,.3,.5,1,2,4,8)
for kind,Js in (('bell',(2,4,64,1024)),('rests 9 in 10',(1024,)),('steady',(1024,)),('to and fro',(1024,)),('ten on, ten back',(1024,))):
    for J in Js:
        print(f'{kind}, most K {J}: mean square miss after a read over the move\'s mean square'); print('   r/w    middle    shares  one rule')
        for r in R:
            if r/J>.13: continue
            print(f'{r:6}'+''.join(f'{run(q,kind,J,r):10.3f}' for q in('middle','shares','one')))
print('after a rest, then a steady move of w/10: the worst miss, in w')
for n in (10,40,160,640):
    o=[]
    for rule in ('middle','shares','one'):
        rng=np.random.default_rng(3); J=1024; w=pi/J; d=rng.uniform(-w,w,2000); s=np.full(2000,w); side=np.zeros(2000); m=0
        for t in range(n+400):
            d,s,side,p=step(wrap(d+(w/10 if t>=n else 0)),s,side,J,rule)
            if t>=n: m=max(m,np.abs(d).max()/w)
        o.append(m)
    print(f'  rest {n:4}'+''.join(f'{x:9.3f}' for x in o))
print('a thing that holds still: bits of home\'s miss won a read, reads 40 to 200, by the median')
rng=np.random.default_rng(5); J=4; w=pi/J; d=rng.uniform(-w,w,4000); s=np.full(4000,w); side=np.zeros(4000); h={}
for t in range(201):
    d,s,side,p=step(d,s,side,J,'one'); h[t]=np.median(np.log2(np.abs(d)+1e-300))
print('  %.3f'%((h[40]-h[200])/160))
print('300 laws of move, each its own mix of sizes, a way preferred and runs: rms step over rms move + w, early and late; and the bound by hand')
rng=np.random.default_rng(11); L=300; J=2**20; w=pi/J; d=np.zeros(L); s=np.full(L,w); side=np.zeros(L)
sc=10**rng.uniform(-1.5,2,(3,L))*w; pr=rng.dirichlet((1,1,1),L).T; hold=rng.uniform(0,.98,L); lean=rng.uniform(0,1,L)
x=np.zeros(L); E=[np.zeros(L),np.zeros(L)]; M=np.zeros(L); worst=0; T=20000
for t in range(T):
    u=rng.random(L); i=(u>pr[0]).astype(int)+(u>pr[0]+pr[1]); new=sc[i,np.arange(L)]*np.where(rng.random(L)<.5+lean/2,1,-1)
    x=np.where(rng.random(L)<hold,x,new); d,s,side,p=step(wrap(d+x),s,side,J,'one')
    E[t>=T//2]+=s*s; M+=x*x; worst=max(worst,(np.abs(d)/np.maximum(w,p/2)).max())
q=[np.sqrt(e/(T/2))/(np.sqrt(M/T)+w) for e in E]
print('  largest %.2f early, %.2f late; largest miss over max(w, half the place kept) %.4f'%(q[0].max(),q[1].max(),worst))
