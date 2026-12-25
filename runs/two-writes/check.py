"""The first page's write (home and its last step) beside one that keeps its record, when home is knocked (plans/two-writes.md).
On a line, in knocks: every knock to home has the spread 1. The thing begins anywhere in 64 either side of the start. Half a minute."""
import numpy as np
from scipy.special import ndtr
from multiprocessing import Pool
N=4000; Rs=(10,30,100,300,1000)
rms=lambda x: np.sqrt(np.mean(x*x,-1))
def first(seed,anchored,sm=0.,knock=1.,n=N,T=1000,wrong=None,stop=None):
    """Home and its last step, places half as wide as the step. Told is where home was sent to, by its steps alone, from the start."""
    r=np.random.default_rng(seed); x=r.uniform(-64,64,n); home=np.zeros(n); told=np.zeros(n); st=np.full(n,64.); gap=np.zeros((T,n)); off=np.zeros((T,n)); aft=np.zeros((T,n))
    for t in range(T):
        k=knock*r.standard_normal(n); x=x+sm*r.standard_normal(n)
        if anchored: home=told+k                                 # put back against the start each time, one knock off
        else: home=home+k                                        # goes on from where it is
        gap[t]=x-home
        if stop is None or t<stop:
            w=np.maximum(st/2,1e-12); d=x-home; s=w*(np.floor(d/w)+.5)
            if wrong==t: s=-s
            home=home+s; told=told+s; st=np.abs(s)
        off[t]=x-told; aft[t]=x-home
    return gap,off,aft
def nested(seed,sm=0.,knock=1.,n=N,T=1000,wrong=None):
    """K = 2, every kept place taken as sure: what they leave together is halved each time. Home put to its middle from the start."""
    r=np.random.default_rng(seed); x=r.uniform(-64,64,n); lo=np.full(n,-64.); hi=np.full(n,64.); off=np.zeros((T,n))
    for t in range(T):
        x=x+sm*r.standard_normal(n); m=(lo+hi)/2; up=x>m+knock*r.standard_normal(n)
        if wrong==t: up=~up
        lo=np.where(up,m,lo); hi=np.where(up,hi,m); off[t]=x-(lo+hi)/2
    return None,off
def weighed(seed,sm=0.,n=100,T=1000,wide=64,g=.1):
    """K = 2, the whole record weighed by how often such knocks (and moves) come, both spreads put in. Home put to its middle from the start."""
    r=np.random.default_rng(seed); x=r.uniform(-wide,wide,n); G=np.arange(-80,80+g/2,g); p=np.repeat((np.abs(G)<=wide)[None,:]*1.,n,0); off=np.zeros((T,n))
    if sm: j=np.fft.rfftfreq(2*len(G),g); H=np.exp(-2*(np.pi*j*sm)**2)
    for t in range(T):
        if sm: x=x+sm*r.standard_normal(n); p=np.clip(np.fft.irfft(np.fft.rfft(p,2*len(G),axis=1)*H,2*len(G),axis=1)[:,:len(G)],0,None)
        p/=p.sum(1,keepdims=True); m=p@G; up=x>m+r.standard_normal(n); q=ndtr(G[None,:]-m[:,None]); p*=np.where(up[:,None],q,1-q); p/=p.sum(1,keepdims=True); off[t]=x-p@G
    return None,off
def job(a): f,kw=a; return f(**kw)
if __name__=='__main__':
    J=[(first,dict(seed=1,anchored=False)),(first,dict(seed=1,anchored=True)),(nested,dict(seed=1))]+[(weighed,dict(seed=s)) for s in (1,2,3)]
    mv=(.03,.1,.3,1.); J+=[(first,dict(seed=3,anchored=False,sm=s)) for s in mv]+[(first,dict(seed=3,anchored=True,sm=s)) for s in mv]+[(weighed,dict(seed=4,sm=s,T=300,wide=8,n=300,g=.2)) for s in mv]
    J+=[(first,dict(seed=5,anchored=False,knock=0.,T=40,wrong=4)),(nested,dict(seed=5,knock=0.,T=40,wrong=4)),(first,dict(seed=6,anchored=False,stop=100))]
    with Pool(4) as p: R=p.map(job,J,chunksize=1)
    row=lambda a: '  '.join(f'{rms(a[t-1]):7.2f}' for t in Rs)
    print('Root mean square, in knocks. Reads'+' '*28+'  '.join(f'{t:7d}' for t in Rs)); W=np.concatenate([R[i][1] for i in (3,4,5)],1)
    print('1. A thing that holds still, home knocked once a read')
    print('   first page, home goes on from where it is: home off the thing, before a read ',row(R[0][0]))
    print('      where its steps say the thing is, from the start                          ',row(R[0][1]))
    print('   first page, home put back against the start: the same                        ',row(R[1][1]))
    print('   the record, each place taken as sure                                         ',row(R[2][1]), f'  middle one {np.median(abs(R[2][1][-1])):.2f}, worst of a hundred {np.percentile(abs(R[2][1][-1]),99):.1f}')
    print('   the record, weighed as a whole                                               ',row(W)); print('      root of pi/2n                                                             ','  '.join(f'{np.sqrt(np.pi/2/t):7.2f}' for t in Rs))
    print('2. The thing moves by chance, spread a read:',mv); a=6
    q=lambda x: f'{np.sqrt(np.mean(x[100:300]**2)):.2f}'
    print('   How far off the thing is told to be, just after a read (read 100 to 300)')
    print('   first page, from where home is:                    ',[q(R[a+i][2]) for i in range(4)])
    print('   first page, by its steps from the start, at read 300:',[f'{rms(R[a+i][1][299]):.2f}' for i in range(4)])
    print('   first page put back against the start:             ',[q(R[a+4+i][1]) for i in range(4)])
    print('   the record weighed as a whole:                     ',[q(R[a+8+i][1]) for i in range(4)])
    print('3. Nothing knocked, the fifth place kept wrong. Off after reads 5, 6, 8, 10, 20, 40:'); f5=(4,5,7,9,19,39)
    print('   first page:',[f'{rms(R[-3][1][t]):.3g}' for t in f5]); print('   the record, each place taken as sure:',[f'{rms(R[-2][1][t]):.3g}' for t in f5])
    print('4. A hundred reads, and then none; home still knocked. Home off the thing after 0, 10, 100, 900 more:',[f'{rms(R[-1][0][t]):.1f}' for t in (100,110,200,999)])
