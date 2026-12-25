"""What could be the thing that stays put (plans/what-stays.md). Lengths in knocks to home, spread 1 a read. Seconds."""
import numpy as np
from scipy.special import ndtr
from scipy.integrate import quad
from multiprocessing import Pool
def record(a):
    """The record weighed as a whole, K = 2, told from a start that is itself knocked by r a read. As a thing that moves by r (R1868)."""
    seed,r=a; R=np.random.default_rng(seed); n=200; T=1200 if r<.02 else 400; g=min(.2,np.sqrt(r)/4) if r else .05; w=4.
    Z=w+4+5*r*np.sqrt(T); G=np.arange(-Z,Z+g/2,g); x=R.uniform(-w,w,n); p=np.repeat((np.abs(G)<=w)[None,:]*1.,n,0); H=np.exp(-2*(np.pi*np.fft.rfftfreq(2*len(G),g)*r)**2); s=[]
    for t in range(T):
        x=x+r*R.standard_normal(n); p=np.clip(np.fft.irfft(np.fft.rfft(p,2*len(G),axis=1)*H,2*len(G),axis=1)[:,:len(G)],0,None); p/=p.sum(1,keepdims=True)
        m=p@G; up=x>m+R.standard_normal(n); q=ndtr(G[None,:]-m[:,None]); p*=np.where(up[:,None],q,1-q); p/=p.sum(1,keepdims=True)
        if t>=T//2: s.append(np.mean((x-p@G)**2))
    return np.sqrt(np.mean(s))
def tied(d,r,N):
    """Things each tied to its next ones by like springs and shaken: mean square of how far two, r apart along a row, are out of step. Spring and shaking 1."""
    k=2*np.pi*np.arange(N)/N; c=2-2*np.cos(k)
    if d==1: L=c; e=c
    if d==2: L=c[:,None]+c[None,:]
    if d==3: L=c[:,None,None]+c[None,:,None]+c[None,None,:]
    f=2-2*np.cos(k*r); f=f.reshape((-1,)+(1,)*(d-1)); L=L.copy(); L.flat[0]=np.inf
    return float((f/L).sum()/N**d)
if __name__=='__main__':
    rs=(.3,.1,.03,.01)
    with Pool(4) as p: E=p.map(record,[(7,r) for r in rs])
    print('1. A start that is knocked too, r of what home is. The record off by, and (pi/2)^(1/4) root r')
    for r,e in zip(rs,E): print(f'   r = {r:5.2f}: {e:.3f}   {(np.pi/2)**.25*np.sqrt(r):.3f}')
    print('2. Things tied each to the next and shaken: mean square out of step, for two r apart')
    print('   r       '+'  '.join(f'{r:6d}' for r in (1,4,16,64)))
    for d,N,nm in ((1,8192,'a row  '),(2,2048,'a sheet'),(3,256,'a block')):
        print('   '+nm+' '+'  '.join(f'{tied(d,r,N):6.3f}' for r in (1,4,16,64)))
    print('3. Knocks that pass between the members: a hundred bodies, unlike in mass, ten thousand kicks, each giving to one what it takes from another')
    R=np.random.default_rng(3); m=R.uniform(1,5,100); x=np.zeros(100)
    for _ in range(10000):
        i,j=R.choice(100,2,replace=False); q=R.standard_normal(); x[i]+=q/m[i]; x[j]-=q/m[j]
    print(f'   one body is off by {np.sqrt(np.mean(x**2)):.2f}, their common middle by {abs((m*x).sum()/m.sum()):.1e}')
    print('4. A place kept by a hold h times the shaking: a crossing about once in e^h tries.  h = 10, 20, 40, 60:',[f'{np.exp(h):.1e}' for h in (10,20,40,60)],
      '\n   at ten thousand million tries a second, years:',[f'{np.exp(h)/1e10/3.156e7:.1e}' for h in (10,20,40,60)])
