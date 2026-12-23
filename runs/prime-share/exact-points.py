# Why there are only four exact points. Exact, in whole numbers.
from math import gcd, isqrt
def rel(p,q,T=1): (a,b),(c,d)=p,q; return (a*c-T*b*d, a*d+b*c)      # relating with thumb t, T = t²
def home_after(p,T=1,nmax=60):
    x=p
    for n in range(1,nmax+1):
        if x[1]==0: return n
        x=rel(x,p,T)
        g=gcd(*x); x=(x[0]//g,x[1]//g)
    return None
def name(a,b):
    if b==0: return '0'
    if a==0: return '∞'
    return f'{b}/{a}' if a!=1 else str(b)
R=60
shares=[(a,b) for a in range(0,R+1) for b in range(-R,R+1) if gcd(a,abs(b))==1 and (a>0 or b==1)]
print('1. An exact point is a share that relating by itself brings home. Every share b/a in lowest terms with a, |b| up')
print(f'   to {R} ({len(shares)} of them, the horizon included), related by itself up to 60 times:')
back={name(a,b):home_after((a,b)) for a,b in shares}
print('   the shares that come home:', {k:v for k,v in back.items() if v})
print('   (the count is the steps to home: home at once, the horizon after 2, the nexus either way round after 4)')
print()
print('2. Why: a share comes home only if its relation and its mirror are the same up to a turn, and the nexus is the')
print('   one relation whose mirror is a turn of itself (R1781). So a share that comes home is built of the nexus and turns')
print('   alone, and its length a² + b² is 1 or 2. Over the same shares:')
ok=all((back[name(a,b)] is not None)==(a*a+b*b in (1,2)) for a,b in shares)
print(f'   comes home  ⇔  a² + b² is 1 or 2: {ok}')
odd_prime=lambda n: next((q for q in range(3,isqrt(n)+2,2) if n%q==0 and all(q%r for r in range(3,isqrt(q)+1,2))), n if n>2 and n%2 else None)
def oddpart(n):
    while n%2==0: n//=2
    return n
ok=all(oddpart(a*a+b*b)==1 or all(q%4==1 for q in [f for f in range(3,oddpart(a*a+b*b)+1,2) if oddpart(a*a+b*b)%f==0 and all(f%r for r in range(3,isqrt(f)+1,2))]) for a,b in shares if a*a+b*b<5000)
print(f'   every other share has a prime 4k + 1 in its length, a relation whose mirror is no turn of it: {ok}')
print()
print('3. Relating by a non-exact share never comes home: its powers and its mirror\'s differ by more than a turn.')
print('   For 1/2, 2/3, 1/3, 3/4, 5/12: the first 60 powers of (a, b), each against ± its mirror\'s and the two turns:')
for a,b in ((2,1),(3,2),(3,1),(4,3),(12,5)):
    x=(1,0); y=(1,0); hit=0
    for n in range(1,61):
        x=rel(x,(a,b)); y=rel(y,(a,-b))
        hit+= any(rel(y,u)==x for u in ((1,0),(-1,0),(0,1),(0,-1)))
    print(f'     {name(a,b)}: equal up to a turn {hit} times')
print()
print('4. The count is the thumb\'s. With a thumb t, relating is (s + u)/(1 − t²su); the facings fix t at 1 (R1761) and')
print('   with it four exact points. With t² = 3 the shares that come home are six, and the share 1 is a sixth turn:')
for T in (1,2,3):
    b2={name(a,b):home_after((a,b),T) for a,b in shares if a<=30 and abs(b)<=30}
    print(f'   t² = {T}: ', {k:v for k,v in b2.items() if v})
print('   on shares the steps are halved turns: 4 steps is the eighth turn of a relation, 3 steps the sixth')
