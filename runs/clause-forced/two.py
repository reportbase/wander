"""Are the write's second and third clauses one? (plans/clause-forced.md, section 5). Lengths are parts of half the round. Seconds."""
from fractions import Fraction as F
from math import ceil
import numpy as np
fit=lambda s: max(2,ceil(1/s))                                   # the least whole K whose places are no wider than s

# F. A place 1/K wide is kept. Home anywhere inside it, at a part h of its width; two places have to lie in it, one each side.
n=bad=0
for K in range(2,61):
    mid=fit(F(1,2*K)); bad+=mid!=2*K
    for q in range(3,60):
        for p in range(1,q):
            h=F(p,q)
            if h==F(1,2): continue
            n+=1; bad+=fit(min(h,1-h)/K)<=mid
print(f'F. the least K is 2K, with home at the middle and nowhere else: {n} other homes, {bad} against')

# G. A place far from home: the third clause held to the step, and to half the kept place.
print('G. K = 8, the j-th place kept: the next K by the step, and by the kept place')
print('  ',[(j,fit(F(2*j-1,16)),fit(F(1,16))) for j in range(1,9)])

# H. A thing that moves by chance between reads, on the ring: the K by each rule over 24 reads, exact.
R=np.random.default_rng(2); up=down=0; end=[]
for _ in range(300):
    x=F(int(R.integers(-10**6,10**6)),10**6); h1=h2=F(0); k1=k2=4; ok=True
    for i in range(24):
        x+=F(int(R.integers(-3*10**4,3*10**4)),10**6)
        out=[]
        for h,k in ((h1,k1),(h2,k2)):
            d=(x-h+1)%2-1; j=min(int(abs(d)*k),k-1); s=F(2*j+1,2*k); out.append((h+(s if d>=0 else -s),s,k))
        n1=fit(out[0][1]); n2=fit(F(1,2*k2)); down+=n1<k1; up+=n2>=2*k2
        h1,k1,h2,k2=out[0][0],n1,out[1][0],n2
    end.append((k1,k2))
print(f'H. 300 things, 24 reads: by the step K came down at {down} of 7200 reads, and ended from {min(e[0] for e in end)} to {max(e[0] for e in end)}; by the kept place it doubled at {up} of 7200, to {end[0][1]:,}')
