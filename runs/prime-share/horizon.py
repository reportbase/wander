# Why the quarter turn is the horizon. Exact, in whole numbers.
import random
from math import isqrt
random.seed(5)
def rel(p,q): (a,b),(c,d)=p,q; return (a*c-b*d, a*d+b*c)      # relating, held as pairs, thumb 1
H=(0,1); HOME=(1,0); NEX=(1,1)
print('1. On the line the horizon is the quarter turn of relating:')
x=HOME; seq=[]
for k in range(5): seq.append(x); x=rel(x,H)
print('   home, then related to the horizon again and again:', seq)
print('   twice it is home turned round, (−1, 0); four times home again. The nexus is the eighth turn:',
      'nexus with nexus =', rel(NEX,NEX), '(the horizon, length 2)')
ok=all(rel(p,q)[0]**2+rel(p,q)[1]**2==(p[0]**2+p[1]**2)*(q[0]**2+q[1]**2)
       for p,q in ((tuple(random.randint(-99,99) for _ in 'ab'),tuple(random.randint(-99,99) for _ in 'ab')) for _ in range(20000)))
print(f'   relating multiplies a² + b² (20,000 random pairs): {ok}')
unit=[(a,b) for a in range(-3,4) for b in range(-3,4) if a*a+b*b==1]
print('   relations with a² + b² = 1:', unit, '; those whose square is home turned round:',
      [u for u in unit if rel(u,u)==(-1,0)])
print('   so the horizon, either way round, is the only quarter turn relating has, and it keeps the sense (det +1);')
print('   the exchange (a, b) -> (b, a) is the horizon with b turned round, and reverses it (det −1)')
print()
print('2. On shares the sense is forgotten, so the horizon is half of that: s -> −1/s, twice s again.')
from fractions import Fraction as F
ss=[F(random.randint(1,50),random.randint(1,50)) for _ in range(1000)]
print('   −1/(−1/s) = s for 1,000 shares:', all(-1/(-1/s)==s for s in ss))
print()
print('3. At a prime 4k + 1, take its relation (a, b) as nothing: c + di goes to c + d·x at p, with x = b/a there.')
print('   That is a relating-and-adding map onto the ring of p places, and it sends the horizon to x, the quarter turn:')
def gp(p):
    for b in range(1,isqrt(p//2)+1):
        a=isqrt(p-b*b)
        if a*a+b*b==p: return a,b
N=10**4
sv=[1]*(N+1); sv[0]=sv[1]=0
for i in range(2,isqrt(N)+1):
    if sv[i]:
        for j in range(i*i,N+1,i): sv[j]=0
P1=[p for p in range(5,N+1) if sv[p] and p%4==1]; P3=[p for p in range(3,N+1) if sv[p] and p%4==3]
good=0
for p in P1:
    a,b=gp(p); x=b*pow(a,-1,p)%p
    phi=lambda u: (u[0]+u[1]*x)%p
    ok = phi((a,b))==0 and phi(H)==x and x*x%p==p-1
    ok2= (a - b*x)%p!=0                                     # the mirror (a, −b) is not nothing there
    for _ in range(30):
        u=(random.randint(-500,500),random.randint(-500,500)); v=(random.randint(-500,500),random.randint(-500,500))
        ok = ok and phi(rel(u,v))==phi(u)*phi(v)%p and phi((u[0]+v[0],u[1]+v[1]))==(phi(u)+phi(v))%p
    xm=(p-x)%p; phim=lambda u:(u[0]+u[1]*xm)%p
    ok = ok and ok2 and phim((a,-b))==0 and phim(H)==xm
    good+=ok
print(f'   {good} of {len(P1)} primes 4k + 1 below 10^4: (a, b) goes to 0, the horizon to x, products and sums kept;')
print('   taken at the mirror (a, −b) instead, the horizon goes to −x, the quarter turn the other way round')
for p in (5,13,17):
    a,b=gp(p); x=b*pow(a,-1,p)%p
    print(f'     {p}: (a, b) = ({a}, {b}); the horizon lands on {x}, and {x}·{x} = {x*x} = −1 at {p}')
print()
print('4. At a prime 4k + 3 there is no such map: the horizon has nowhere to land on the ring of p places. It lands')
print('   on the ring of p² places, c + di with c, d taken at p, which stays whole (every relation but nothing has an')
print('   inverse there); at 4k + 1 that ring breaks, the relation and its mirror both nothing:')
def broken(p):
    inv=0
    for c in range(p):
        for d in range(p):
            if (c,d)==(0,0): continue
            n=(c*c+d*d)%p
            inv+= n!=0
    return p*p-1-inv
for cls,ps in ((3,[p for p in P3 if p<200]),(1,[p for p in P1 if p<200])):
    res={p:broken(p) for p in ps}
    print(f'   4k + {cls}, primes below 200 ({len(ps)}): relations with no inverse besides nothing:',
          'none at every one' if all(v==0 for v in res.values()) else ('2(p − 1) at every one' if all(v==2*(p-1) for p,v in res.items()) else res))
print('   and in the ring of p² places the horizon is a quarter turn at every p: (0, 1)·(0, 1) = (−1, 0)')
