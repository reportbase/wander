"""A body that grows by what hits it (plans/growing-body.md): does it weigh its own record? In knocks, a hit's scatter being 1. Seconds."""
import random
from fractions import Fraction as F
import numpy as np
rms=lambda x: float(np.sqrt(np.mean(np.square(x)))); Ns=(10,100,1000,10000)
def like(R,n):                                        # G1
    v=R.standard_normal(4000); o={}
    for i in range(1,n+1):
        v+=(R.standard_normal(4000)-v)/(i+1)
        if i in Ns: o[i]=rms(v)
    return o
def met(R,n):                                         # G2: hits drawn in proportion to how fast they close
    v=R.standard_normal(4000); o={}
    for i in range(1,n+1):
        u=np.empty(4000); need=np.arange(4000)
        while len(need):
            z=R.uniform(-6,6,len(need)); w=np.abs(z-v[need])*np.exp(-z*z/2); ok=R.uniform(0,3.2+np.abs(v[need]),len(need))<w; u[need[ok]]=z[ok]; need=need[~ok]
        v+=(u-v)/(i+1)
        if i in Ns: o[i]=rms(v)
    return o
def side(R,n,c,start=None):                           # G3, G4: each hit tells its side only, a push c over the weight
    v=R.standard_normal(4000) if start is None else np.full(4000,float(start)); o={}
    for i in range(1,n+1):
        v+=c/(i+1)*np.sign(R.standard_normal(4000)-v)
        if i in Ns: o[i]=rms(v) if start is None else float(np.mean(v))
    return o
def unlike(R,n):                                      # G5
    o={}
    for k in Ns:
        if k<=n:
            m=R.random((2000,k+1))**(-6/5); o[k]=rms((m*R.standard_normal((2000,k+1))).sum(1)/m.sum(1))
    return o
def moves(R,n,r):                                     # G6
    v=R.standard_normal(4000); x=np.zeros(4000); o={}
    for i in range(1,n+1):
        x+=r*R.standard_normal(4000); v+=(x+R.standard_normal(4000)-v)/(i+1)
        if i in Ns: o[i]=rms(v-x)
    return o
def level(R,n,W,r):                                   # G7
    v=R.standard_normal(4000); x=np.zeros(4000); s=[]
    for i in range(n):
        x+=r*R.standard_normal(4000); v+=(x+R.standard_normal(4000)-v)/(W+1)
        if i>n//2: s.append(np.mean((v-x)**2))
    return float(np.sqrt(np.mean(s)))
def show(nm,o,law=None): print(f'{nm:58}'+' '.join(f'{o[k]:8.4f}' for k in Ns if k in o)+('' if law is None else '\n'+' '*46+'foretold    '+' '.join(f'{law(k):8.4f}' for k in Ns if k in o)))
if __name__=='__main__':
    q=random.Random(1); ok=0
    for _ in range(100):
        us=[F(q.randint(-99,99),50) for _ in range(40)]; v,M=us[0],F(1)
        for u in us[1:]: s=(u-v)/(M+1); v+=s; M+=1
        ok+=(v==sum(us)/len(us))
    print('G1. In fractions, the body\'s speed is the plain mean of its hits, no time entering:',ok,'of 100')
    print('    Off by, after hits'+' '*36+' '.join(f'{k:8d}' for k in Ns)); R=np.random.default_rng(1)
    show('    like hits',like(R,10000),lambda k:1/np.sqrt(k+1))
    show('G2. as they are met',met(R,1000),lambda k:np.sqrt(2/3/(k+1)))
    c=np.sqrt(np.pi/2); show('G3. only the side, push 1.25',side(R,10000,c),lambda k:np.sqrt(np.pi/2/k))
    show('    a quarter of that push',side(R,10000,c/4)); show('    four times that push',side(R,10000,4*c))
    show('G4. only the side, from 64 off: where it is',side(R,10000,c,64),lambda k:64-c*np.log(k))
    show('G5. unlike hits, sizes as broken rock, no largest',unlike(R,10000),lambda k:np.sqrt(1/6))
    show('G6. a swarm that moves, r = 0.1',moves(R,10000,.1),lambda k:.1*np.sqrt(k/3))
    print('G7. a body kept at W hits\' weight. W, still, foretold 1/sqrt(2W), and with r = 0.1:'); 
    for W in (5,10,20): print(f'    {W:3d}  {level(R,1000,W,0):.3f}  {1/np.sqrt(2*W):.3f}  {level(R,1000,W,.1):.3f}')
