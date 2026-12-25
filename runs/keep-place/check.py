# The numbers of keep-place.html by another route. The page works out how much is still told from the waves of a knock; here the
# places are walked by their chances of being left, and 40,000 needles are knocked. Run: python3 -I runs/keep-place/check.py (about 20 s)
import numpy as np
from math import erf,sqrt,pi,sin,cos,exp
SIZES=[2**(-8+i/2) for i in range(12)]; LARGE=0.01; rng=np.random.default_rng(1)
def chance(kind,s,K):                                            # of ending j places along after one knock and a putting back
    P=2*K; p=np.zeros(P)
    if kind=='bell':
        e=s/sqrt(3); F=lambda x:.5*(1+erf(x/e/sqrt(2)))
        for j in range(-8*P,8*P+1): p[j%P]+=F((j+.5)/P)-F((j-.5)/P)
    else:
        for j in range(-P,P+1): p[j%P]+=max(0,min(s,(j+.5)/P)-max(-s,(j-.5)/P))/(2*s)
        if kind=='rare': p=(1-LARGE)*p+LARGE/P
    return p
def places(kind,s,K,n):                                          # the whole ring walked, by repeated squaring
    P=2*K; p=chance(kind,s,K); T=np.array([[p[(j-i)%P] for j in range(P)] for i in range(P)]); q=np.linalg.matrix_power(T,n)[0]
    c=sum(q[j]*cos(2*pi*j/P) for j in range(P)); x=pi/P; return (sin(x)/x*c)**2
def knock(kind,s,N):
    if kind=='bell': return rng.normal(0,s/sqrt(3),N)
    d=rng.uniform(-s,s,N)
    if kind=='rare': w=rng.random(N)<LARGE; d[w]=rng.random(w.sum())
    return d
def drawn(kind,s,K,back,n,N=40000):                              # needles set every way round, knocked: with clicks, and without
    a=rng.random(N); P=2*K; R=a.copy(); L=np.round(a*P)/P
    for i in range(1,n+1):
        d=knock(kind,s,N); L+=d; R+=d
        if back and i%back==0: L=np.round(L*P)/P
    f=lambda x: np.hypot(np.cos(2*pi*(x-a)).mean(),np.sin(2*pi*(x-a)).mean())**2
    return f(L),f(R)
if __name__=='__main__':
    print('1. With clicks, put back after every knock: what is still told, the ring walked')
    print('   kind  K  size as 2^-x   knocks 1, 16, 256, 4096, 65536')
    for kind in ('even','bell','rare'):
        for K in (2,4,8,16):
            for i in (4,6,8,9): print('  ',kind,'%2d'%K,'%4.1f'%(8-i/2),' '.join('%.4f'%places(kind,SIZES[i],K,n) for n in (1,16,256,4096,65536)))
    print('2. Forty thousand needles, K = 4: with clicks put back every 1, 4, 16, never; and without')
    for kind in ('even','bell','rare'):
        for i in (6,8):
            for n in (16,64,256):
                v=[drawn(kind,SIZES[i],4,b,n) for b in (1,4,16,0)]
                print('  ',kind,'%4.1f'%(8-i/2),'%4d'%n,' '.join('%.3f'%x[0] for x in v),' | %.3f'%v[0][1])
    print('3. The loss paid at the start, 1 - sinc2(pi/2K):',' '.join('%.4f'%(1-places('even',1e-9,K,1)) for K in (2,4,8,16)))
