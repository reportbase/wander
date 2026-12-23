# Why 3, 7, 11, ... have no share. Exact, in whole numbers, on the ring of p places.
from math import isqrt
N=10**5
sv=bytearray([1])*(N+1); sv[0]=sv[1]=0
for i in range(2,isqrt(N)+1):
    if sv[i]: sv[i*i::i]=bytearray(len(sv[i*i::i]))
odd=[p for p in range(3,N+1) if sv[p]]
def share(p):                      # the prime share b/a with b < a, or None
    for b in range(1,isqrt(p//2)+1):
        a=isqrt(p-b*b)
        if a*a+b*b==p: return (a,b)
def order(x,p):
    k,y=1,x%p
    while y!=1: y=y*x%p; k+=1
    return k
def quarter(p):                    # a turning that is a quarter turn: x with x^2 = -1 at p
    for g in range(2,p):           # x = g^((p-1)/4) for a g that is not a square
        if pow(g,(p-1)//2,p)==p-1: return pow(g,(p-1)//4,p)
print('1. A prime has a share exactly when its ring of turnings holds a quarter turn, a turning x with x·x = −1,')
print('   which is exactly when 4 divides p − 1 (odd primes below 10^5):')
r=[]
for p in odd:
    has=share(p) is not None
    qt=any(x*x%p==p-1 for x in range(1,p)) if p<3000 else (pow(-1%p,(p-1)//2,p)==1)   # brute force below 3000, Euler above
    r.append(has==qt==((p-1)%4==0))
print(f'   share ⇔ quarter turn ⇔ 4 | p − 1: {sum(r)} of {len(r)}')
print('   the ring of p has p − 1 turnings in one cycle; its half turn is −1 (order 2) for every odd p;')
print('   for 3, 7, 11, 19, 23: p − 1 =', [p-1 for p in (3,7,11,19,23)], 'is twice an odd number, so no turning has order 4')
print()
print('2. The prime share, taken at its own prime, is the quarter turn; read from the other end, the quarter turn the')
print('   other way round:')
ok=0; c1=[p for p in odd if p%4==1]
for p in c1:
    a,b=share(p); s=b*pow(a,-1,p)%p; t=a*pow(b,-1,p)%p
    ok+= s*s%p==p-1 and t*t%p==p-1 and (s+t)%p==0 and order(s,p)==4 if p<5000 else (s*s%p==p-1 and (s+t)%p==0)
for p in (5,13,17,29):
    a,b=share(p); s=b*pow(a,-1,p)%p
    print(f'   {p:3d}: share {b}/{a} is {s} at {p}, and {s}·{s} = {s*s} = −1 there; {a}/{b} is {(p-s)%p}')
print(f'   all {ok} of {len(c1)} primes 4k + 1 below 10^5')
print()
print('3. Back: from the quarter turn alone the share is found, by Euclid on (p, x) stopped below √p (Brillhart 1972):')
ok=0
for p in c1:
    x=quarter(p); r0,r1=p,x
    while r1*r1>p: r0,r1=r1,r0%r1
    a=r1; b=isqrt(p-a*a); ok+= a*a+b*b==p
print(f'   {ok} of {len(c1)}')
print()
print('4. Relating at p, s ↦ (s + u)/(1 − us) on the p + 1 shares (the horizon included), u any share but home:')
print('   shares left where they were, over every u, primes below 300:')
def fixed(p):
    out=set()
    for u in range(1,p):
        for s in range(p):
            d=(1-u*s)%p; n=(s+u)%p
            if d!=0 and n*pow(d,-1,p)%p==s: out.add(s)
        # the horizon goes to -1/u, never itself
    return out
for cls in (3,1):
    ps=[p for p in odd if p<300 and p%4==cls]
    counts={len(fixed(p)) for p in ps}
    print(f'   p = 4k + {cls}: {len(ps)} primes, shares left in place: {counts}')
print('   the two left in place at 4k + 1 are the quarter turns, ±x; at 4k + 3 none, and the total is proper')
print()
print('5. With a thumb t (a whole number not divisible by p) the same primes split, as a² + t²b²:')
for t in (2,3,5):
    ok=all(((p-1)%4==0) == any((a*a+t*t*b*b)%p==0 for a in range(1,p) for b in range(1,2)) for p in odd if p<2000 and p%t)
    print(f'   t = {t}: a² + t² ≡ 0 at p exactly when 4 | p − 1, every prime below 2,000 not dividing t: {ok}')
