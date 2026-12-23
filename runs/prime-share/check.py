# Prime shares and the one relation. Exact, in whole numbers and fractions.
from fractions import Fraction as F
from math import gcd, isqrt
def comp(p,q): (a,b),(c,d)=p,q; return (a*c-b*d, a*d+b*c)      # relating, held as pairs (thumb 1)
def share(p):  a,b=p; return None if a==0 else F(b,a)
N=10**5
sieve=bytearray([1])*(N+1); sieve[0]=sieve[1]=0
for i in range(2,isqrt(N)+1):
    if sieve[i]: sieve[i*i::i]=bytearray(len(sieve[i*i::i]))
primes=[p for p in range(2,N+1) if sieve[p]]
print('1. A relation composed with its own mirror (a and b exchanged) leaves the horizon, carrying a^2 + b^2:')
ok=0; tot=0
for a in range(1,200):
    for b in range(1,200):
        tot+=1; ok+= comp((a,b),(b,a))==(0,a*a+b*b)
print(f'   (a, b)(b, a) = (0, a^2 + b^2) for {ok} of {tot} pairs')
print()
print('2. Which primes are left so, by a relation in lowest terms, and by how many:')
reps={}
for a in range(1,isqrt(N)+1):
    for b in range(1,a+1):
        if gcd(a,b)!=1: continue
        n=a*a+b*b
        if n<=N and sieve[n]: reps.setdefault(n,[]).append((a,b))
c1=[p for p in primes if p%4==1]; c3=[p for p in primes if p%4==3]
print(f'   2: {reps.get(2)}  (the nexus, its own mirror)')
print(f'   primes 4k+1 below 10^5: {len(c1)}, each left by exactly one relation (b < a):', all(len(reps.get(p,[]))==1 for p in c1))
print(f'   primes 4k+3 below 10^5: {len(c3)}, left by none:', all(p not in reps for p in c3))
print()
print('3. The two prime shares of such a prime are one relation read from its two ends, b/a and a/b,')
print('   and they differ by an exact point: composing one with the other\'s mirror gives the horizon.')
for p in [5,13,17,29,37,41]:
    a,b=reps[p][0]; s=F(b,a)
    print(f'   {p:3d} = {a}^2 + {b}^2: shares {s} and {1/s}; {s} composed with {s} mirrored lands on', 'the horizon' if comp((a,b),(b,a))[0]==0 else '?')
print()
print('4. A relation (a, b) in lowest terms is two others composed, neither an exact point, exactly when')
print('   a^2 + b^2 with its 2s taken out is not a prime. Every divisor tried: (c, d) divides (a, b) under relating')
print('   when (a, b) composed with (c, -d) is a whole multiple of c^2 + d^2.')
def isprime(n): return n>1 and all(n%k for k in range(2,isqrt(n)+1))
def odd(n):
    while n%2==0: n//=2
    return n
def divides(c,d,a,b):
    n=c*c+d*d; x,y=a*c+b*d, b*c-a*d
    return x%n==0 and y%n==0
agree=bad=0
for a in range(1,120):
    for b in range(1,120):
        if gcd(a,b)!=1 or a*a+b*b<=2: continue
        M=a*a+b*b; r=isqrt(M)
        composed=any(divides(c,d,a,b) and c*c+d*d not in (1,2,M,M//2 if M%2==0 else -1)
                     for c in range(0,r+1) for d in range(-r,r+1) if 2<c*c+d*d<M)
        agree+= isprime(odd(M)) != composed; bad+= isprime(odd(M)) == composed
print(f'   {agree} agree, {bad} disagree (a, b below 120)')
