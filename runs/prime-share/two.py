# Why 2 is a square at p = 8k ± 1. Exact, in whole numbers and on the rings of p and p² places.
import random
from math import isqrt
random.seed(11)
N=10**5
sv=bytearray([1])*(N+1); sv[0]=sv[1]=0
for i in range(2,isqrt(N)+1):
    if sv[i]: sv[i*i::i]=bytearray(len(sv[i*i::i]))
odd=[p for p in range(3,N+1) if sv[p]]
sq2=lambda p: pow(2,(p-1)//2,p)==1                       # Euler's criterion
pm1=lambda p: p%8 in (1,7)
def rel(p,q): (a,b),(c,d)=p,q; return (a*c-b*d, a*d+b*c)
print('1. On the line. The nexus\'s length, √2, is the eighth turn and the eighth turn back added together. Turn the')
print('   nexus p times and add its mirror turned p times: the result is +2^((p+1)/2), the length kept, exactly when')
print('   p = 8k ± 1, and −2^((p+1)/2), the length turned round, when p = 8k ± 3 (whole numbers, odd p below 2,000):')
ok=0; tot=0
for p in range(3,2000,2):
    u=(1,0); v=(1,0)
    for _ in range(p): u=rel(u,(1,1)); v=rel(v,(1,-1))
    s=u[0]+v[0]; assert u[1]+v[1]==0
    tot+=1; ok+= s==(2**((p+1)//2) if p%8 in (1,7) else -2**((p+1)//2))
print(f'   {ok} of {tot} odd numbers')
print()
print('2. At a prime the p-fold keeps exactly the values of the ring of p places (Fermat). On the ring of p² places')
print('   there is always an eighth turn z; z + 1/z squares to 2; and the p-fold keeps z + 1/z exactly when it')
print('   carries z to itself or back, p = 8k ± 1. So 2 is a square at p exactly then (odd primes below 10^4):')
def fp2(p):
    n=next(n for n in range(2,p+1) if pow(n,(p-1)//2,p)==p-1)    # a non-square at p: places u + v√n
    mul=lambda x,y: ((x[0]*y[0]+n*x[1]*y[1])%p, (x[0]*y[1]+x[1]*y[0])%p)
    def pw(x,e):
        r=(1,0)
        while e:
            if e&1: r=mul(r,x)
            x=mul(x,x); e>>=1
        return r
    return mul,pw
ok=0; ps=[p for p in odd if p<10**4]
for p in ps:
    mul,pw=fp2(p)
    while True:
        z=pw((random.randrange(p),random.randrange(p)),(p*p-1)//8)
        if pw(z,4)==(p-1,0): break
    zi=pw(z,8-1); r=((z[0]+zi[0])%p,(z[1]+zi[1])%p)
    keeps= pw(r,p)==r
    ok+= mul(r,r)==(2,0) and keeps==pm1(p)==sq2(p) and (pw(z,p)==z or pw(z,p)==zi)==pm1(p)
print(f'   {ok} of {len(ps)}')
print()
print('3. Where the horizon is at p (p = 4k + 1), 2 is the nexus twice over the horizon, (1 + x)²/x, so 2 is a square')
print('   exactly when the quarter turn is a square, when it halves into an eighth turn, p = 8k + 1 (below 10^5):')
def qt(p):
    for g in range(2,p):
        if pow(g,(p-1)//2,p)==p-1: return pow(g,(p-1)//4,p)
c1=[p for p in odd if p%4==1]; ok=0
for p in c1:
    x=qt(p); two=(1+x)**2*pow(x,-1,p)%p
    xsq= pow(x,(p-1)//2,p)==1
    ok+= two==2 and (xsq==sq2(p)==(p%8==1))
print(f'   {ok} of {len(c1)}')
print()
print('4. Doubling counts it too (Gauss\'s lemma): double each of the near half 1 … (p − 1)/2 at p; the number carried')
print('   past the middle is even exactly when 2 is a square, p = 8k ± 1:')
ok=sum(((sum(1 for k in range(1,(p-1)//2+1) if (2*k)%p>p//2))%2==0)==sq2(p)==pm1(p) for p in odd if p<20000)
ok2=sum((((p-1)//2-(p-1)//4)%2==0)==sq2(p) for p in odd)
print(f'   counted: {ok} of {sum(1 for p in odd if p<20000)} below 20,000; by the count\'s closed form, (p − 1)/2 − ⌊(p − 1)/4⌋: {ok2} of {len(odd)}')
