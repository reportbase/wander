# The weight as a count of places (plans/weight-count.md). K places from home, b/a = 0, to the horizon.
from fractions import Fraction as F
from math import atan,tan,pi,sin,floor
share=lambda s:2/pi*atan(s)
def digits(s,n):
    """whole places of 2^n below the ratio s, in fractions alone: which side of the nexus, then the handover, n times"""
    j=0
    for _ in range(n):
        if s==0: return None            # s is itself an edge
        s=(s-1/s)/2; j=2*j+(s>=0)
    return j
print('1, 2. whole places below a ratio at K = 2^n, in fractions, over K; and the Cauchy\'s share')
for s in (F(3),F(1,2),F(2),F(7,5)):
    r=[digits(s,n)/2**n for n in (2,4,8,14)]
    print(f'   {str(s):>4}',*(f'{x:.6f}' for x in r),f'  {share(s):.6f}', '  within 1/K' if all(0<=share(s)-x<2.0**-n for x,n in zip(r,(2,4,8,14))) else '  NOT')
def count(s,K,step=None):
    """whole places below s, the edges laid one after another by the step t, relations composed: (x+t)/(1-xt)"""
    t=tan(pi/(2*K)); x=0.; j=0
    while j<K-1:
        x=(x+t)/(1-x*t)
        if x>s*(1+1e-12): break
        j+=1
    return j
import random
rng=random.Random(1); S=[tan(pi/2*rng.random()) for _ in range(40)]; Ks=[2,3,5,7,8,9,13,27,31,64,81,127,243,256,499,729,997,1024]
C={(i,K):count(s,K)/K for i,s in enumerate(S) for K in Ks}
print('1. 40 stretches, 18 counts: largest |count(K) - count(M)| over (1/K + 1/M): %.4f'%max(abs(C[i,K]-C[i,M])/(1/K+1/M) for i in range(40) for K in Ks for M in Ks if K<M))
for name,ks in (('doublings',(64,256,1024)),('thirds',(81,243,729)),('primes',(127,499,997))):
    print(f'3. {name:10}: largest K x |count - the Cauchy\'s share|',*('%.3f'%max(K*abs(C[i,K]-share(s)) for i,s in enumerate(S)) for K in ks))
print('4. the same read, its steps drawn out by a stretch c, so that what lies across from s is -c^2/s: the count up to b/a = 3, K = 1024')
for c in (1,2,3): print(f'   c = {c}: {count(3/c,1024)/1024:.4f}   across from 1 is {-c*c}')
print('   a pair with no such clause, steps of 1/(1 + as + s^2): the count up to 3 on home to horizon, against the Cauchy\'s')
for al in (0.,1.):
    d=(1-al*al/4)**.5; g=lambda s:atan((s+al/2)/d)-atan(al/2/d); T=pi/2-atan(al/2/d)
    print(f'   a = {al}: {floor(1024*g(3)/T)/1024:.4f}, {share(3):.4f}')
print('5. the loss of K places against a read M times finer, the paint falling as the count: 1 - (mean over M of the finer places)^2')
import cmath
for K in (2,4,8):
    o=[]
    for M in (2,4,16,256):
        N=2*K*M; m=abs(sum(cmath.exp(2j*pi*(k+.5)/N) for k in range(M))/M); o.append(1-m*m)
    q=pi/(2*K); print(f'   K = {K}:',*('%.5f'%x for x in o),'  the paper\'s %.5f'%(1-(sin(q)/q)**2))
