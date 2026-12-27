"""Does the read force the write's third clause? (plans/clause-forced.md). Lengths are parts of half the round, so a place of K is 1/K. Seconds."""
from fractions import Fraction as F
from math import ceil, log2
import numpy as np

# A. Next places of 1/L, home an edge. How many lie wholly within a step s of home, both ways together?
n=bad=0
for K in range(2,41):
    for j in range(1,K+1):
        s=(j-F(1,2))/K                                  # home goes to the middle of the j-th place
        for L in range(2,121):
            inside=2*(s//F(1,L)); n+=1
            bad+=(inside>=2)!=(F(1,L)<=s)
print(f'A. two places or more within a step of home, just where a place is no wider than the step: {n} cases, {bad} against')

# B. In the place beside home the step is half a place, 1/2K. The least whole L with 1/L no more than f times that.
print('B. a still thing in the place beside home, K from 2 to 2,000: the next K by the least whole number for places f steps wide')
for f in (F(1,2),F(1),F(11,10),F(3,2),F(19,10),F(2)):
    r=[(K,ceil(2*K/f)) for K in range(2,2001)]
    print(f'   f = {float(f):4}: grows every time {all(b>a for a,b in r)}, doubles or more every time {all(b>=2*a for a,b in r)}')

# C. Places as wide as the step, a thing that holds still, once it is in a place beside home: is the record one read of K, 2K, 4K, ...?
R=np.random.default_rng(1); ok=True; runs=0
for _ in range(400):
    K=int(R.integers(2,12)); x=F(int(R.integers(1,10**9)),10**9)*F(1,K)   # beside home, home at 0
    home=F(0); lo,hi=-F(1,K),F(1,K); k=K
    for i in range(12):
        w=F(1,k); side=1 if x>home else -1; p=(home,home+w) if side>0 else (home-w,home)
        ok&=(p[0]>=lo and p[1]<=hi); lo,hi=p                       # the kept place lies wholly in the last
        ok&=(p[0]*k).denominator==1                                # and is a place of a read of k from the first home
        home=(lo+hi)/2; k*=2
    runs+=1
print(f'C. {runs} still things, 12 reads: every kept place lies in the last one and is a place of one read of K, 2K, 4K, ... from the first home: {ok}')

# D. News of a still thing at each read, places f steps wide, no K made whole: how much the place shrinks, in bits, in the long run
print('D. bits a read of a still thing, places f steps wide (100,000 things, 60 reads, the last 40 counted)')
for f in (0.1,0.25,1/3,0.4,0.5,0.6,0.7,0.8,0.9,0.95,1,1.05,1.1,1.25,1.5,1.75,1.9):
    u=R.uniform(-1,1,100000); t=0                                  # how far off the thing is, in steps
    for i in range(60):
        a=np.abs(u); j=np.maximum(np.ceil(a/f),1); st=(j-.5)*f; u=(a-st)/st
        if i>=20: t+=-np.log2(st).mean()/40
    print(f'   f = {f:5.3f}: {t:.3f}'+(f'   by hand log2(2/f) = {log2(2/f):.3f}' if f>=1 else ''))

# E. K held: clauses one and two kept, the third not. What all the kept places leave of a still thing.
o=set()
for K in (2,3,8):
    for q in range(1,2000,7):
        x=F(q,2000*K)*K+F(1,10**7); home=F(0); lo,hi=F(-1),F(1); worst=0; rec=[]
        for i in range(12):
            a=abs(x-home); jj=a//F(1,K); sg=1 if x>home else -1
            p=sorted((home+sg*jj*F(1,K),home+sg*(jj+1)*F(1,K))); lo,hi=max(lo,p[0]),min(hi,p[1]); new=(p[0]+p[1])/2
            if i: worst+=F(1,K)>last
            last=abs(new-home); home=new; rec.append(hi-lo)
        o.add((K,rec[1]*K==F(1,2),rec[-1]==rec[1],worst))
print('E. K held at 2, 3 and 8: (K, half a place left after two reads, never less after, reads of 11 against the third clause)')
print('  ',sorted(o))
