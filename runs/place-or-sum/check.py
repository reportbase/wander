"""What keeping a place gives that keeping a sum does not (plans/place-or-sum.md). Rings are 1 round. A few seconds."""
import numpy as np
from fractions import Fraction as Fr
from math import erfc,sqrt,log2,pi,atan
import random
Q=lambda z: erfc(z/sqrt(2))/2                                   # the chance past z spreads, one side
# 1. knocks all under half a place: exact
rnd=random.Random(1); bad=0; far=[]
for _ in range(400):
    n=rnd.randint(2,40); w=Fr(1,n); x=s=Fr(rnd.randrange(n),n); x0=x
    for _ in range(200):
        k=Fr(rnd.randint(-499,499),1000)*w; s+=k; x=Fr(round((x+k)/w))*w
    bad+=x!=x0; far.append(float(abs(s-x0)/w))
print(f'1. 400 rings of 2 to 40 places, 200 knocks each under half a place, exact: the place changed in {bad}; the sum ended {np.mean(far):.1f} places off on the mean, {max(far):.1f} at most')
# 2. bell knocks of spread e (parts of a place): put back after each. Spread a knock adds, in knocks
def V(r):                                                       # r: places' width over the spread of one knock
    k=np.arange(1,int(12/r+3)); return sum(2*(j*r)**2*(Q((j-.5)*r)-Q((j+.5)*r)) for j in k)
lo,hi=2.5,5.
for _ in range(60): m=(lo+hi)/2; lo,hi=(m,hi) if V(m)>1 else (lo,m)
print(f'2. A place put back after every knock wanders faster than the sum till it is {lo:.2f} knocks wide; there both add the same. Worst at', max((V(r),r) for r in np.arange(1,4,.05)))
print('   width in knocks: what a knock adds, over the sum\'s:',', '.join(f'{r}: {V(r):.2g}' for r in (2,3,4,5,6,8,10,12)))
def dist(n,e,T,law='bell'):                                     # n places right round, after T knocks each put back
    k=np.arange(-60*n,60*n+1); w=1/n
    if law=='bell': p=np.array([Q((abs(j)-.5)*w/e)-Q((abs(j)+.5)*w/e) if j else 1-2*Q(.5*w/e) for j in k])
    else: p=np.array([(atan((j+.5)*w/e)-atan((j-.5)*w/e))/pi for j in k])
    q=np.bincount(k%n,p,n); q/=q.sum(); f=np.fft.fft(q); return np.clip(np.real(np.fft.ifft(f**T)),1e-300,1)
def held(n,e,T,law='bell'): q=dist(n,e,T,law); return max(0,log2(n)+np.sum(q*np.log2(q)))
G=4096
def summ(e,T,law='bell'):                                       # the sum, told of an even start: bits
    j=np.fft.fftfreq(G,1/G); f=np.exp(-2*(pi*j*e)**2*T) if law=='bell' else np.exp(-2*pi*np.abs(j)*e*T)
    p=np.clip(np.real(np.fft.ifft(f)),1e-300,1); return max(0,log2(G)+np.sum(p*np.log2(p)))
Ts=[1,10,100,1000,10**4,10**6,10**9]; e=.01
for law in ('bell','wide'):
    print(f'3. Bits still held after T knocks, each {"of spread" if law=="bell" else "by a law with far wider ends, half of them within"} a hundredth of a round'); print('   T        '+''.join(f'{T:>9.0e}' for T in Ts))
    print('   the sum  '+''.join(f'{summ(e,T,law):9.2f}' for T in Ts))
    for n in (2,4,8,12,16,32): print(f'   {n:3d} places'+''.join(f'{held(n,e,T,law):9.2f}' for T in Ts))
# 4. the best number of places for a wait, by the mean of the squares: w^2/12 + T V
print('4. Kept for T knocks: the best place, in knocks wide; bits given up against one knock\'s own spread, by the place and by the sum')
for T in Ts[1:]+[10**12,10**40]:
    r=np.arange(3,40,.01); ph=[a*a/12+float(T)*V(a) for a in r]; i=int(np.argmin(ph)); print(f'   {T:.0e}: {r[i]:5.1f} wide; {.5*log2(ph[i]):5.2f}; {.5*log2(T):6.2f}')
# 5. put back only after every m knocks
print('5. 8 places right round, a hundredth a knock, a thousand knocks, put back after every m of them: bits held',', '.join(f'{m}: {held(8,e*sqrt(m),1000//m):.2f}' for m in (1,2,5,10,20,50,100,1000)))
# 6. m keepers for one amount: a row by the handover (x, 2x, 4x ... round the ring), kept as sums or as places; and m plain copies kept as sums
rng=np.random.default_rng(2)
def row(m,T,place,N=20000,n=4):
    x=rng.random(N); y=(x[:,None]*2.**np.arange(m))%1
    if place:
        k=np.floor(y*n)
        q=dist(n,e,T); k=(k+rng.choice(n,(N,m),p=q/q.sum()))%n; y=(k+.5)/n
    else: y=(y+e*sqrt(T)*rng.standard_normal((N,m)))%1
    g=y[:,-1]                                                   # from the finest back to the coarsest
    for j in range(m-2,-1,-1):
        a=g/2; b=a+.5; d=lambda u: np.abs((u-y[:,j]+.5)%1-.5); g=np.where(d(a)<=d(b),a,b)
    off=np.abs((g-x+.5)%1-.5); return np.mean(off<2.**-(m+1))
print('6. A row of 8 keepers, each the one before doubled: how often the byte comes back to within its own width, kept as sums and as 4 places each')
for T in (1,10,100,300,1000,10**4,10**6): print(f'   {T:>8d} knocks: sums {row(8,T,False):.3f}, places {row(8,T,True):.3f}')
print(f'   8 plain copies kept as sums, one knock: off by {e/sqrt(8):.4f}, {log2(sqrt(8)):.1f} bits better than one')
# 7. a home that is knocked is as one whose thing has moved: only the gap between them is in the write
def run(seed,on_home):
    r=random.Random(seed); home=Fr(0); thing=Fr(r.randint(-300,300),1000); step=Fr(1,2); out=[]
    for _ in range(60):
        k=Fr(r.randint(-40,40),1000)
        if on_home: home+=k                                      # a knock to home
        else: thing-=k                                           # the like move of the thing, the other way
        w=step/2; d=thing-home; j=d//w; s=w*(j+Fr(1,2)); home+=s; step=abs(s); out.append((j,s,thing-home))
    return out
print('7. The first page\'s write, 200 runs of 60 reads: a knocked home and a moved thing give the same record and the same gap in',sum(run(i,True)==run(i,False) for i in range(200)))
