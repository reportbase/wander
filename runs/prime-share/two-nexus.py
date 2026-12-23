# Why 2 comes from the nexus. Exact, in whole numbers and on rings of p places.
import random
from math import gcd, isqrt
random.seed(13)
def rel(p,q): (a,b),(c,d)=p,q; return (a*c-b*d, a*d+b*c)
NEX=(1,1); MIR=(1,-1); H=(0,1); UNITS=[(1,0),(0,1),(-1,0),(0,-1)]
print('1. At 2 turning round is nothing: −1 = 1 there. So every relation is its own mirror at 2:')
ok=all((b-(-b))%2==0 for b in range(-500,501))
print(f'   (a, b) and (a, −b) agree at 2 for every b from −500 to 500: {ok}')
print('   On the line, one relation is its own mirror up to a turn, the nexus: (1, 1) turned back a quarter is',
      rel(NEX,(0,-1)), '; among the relations of length 5, 10, 13, 25:')
for n in (5,10,13,25):
    rs=[(a,b) for a in range(1,isqrt(n)+1) for b in range(1,isqrt(n)+1) if a*a+b*b==n and gcd(a,b)==1]
    own=[r for r in rs if any(rel(r,u)==(r[0],-r[1]) for u in UNITS)]
    print(f'     {n:2d}: {rs}, its own mirror up to a turn: {own or "none"}')
print()
print('2. Where the horizon lands at each prime: the zeros of 1 + s² on the ring of p places, with how often each counts:')
def zeros(p):
    out=[]
    for s in range(p):
        if (1+s*s)%p==0:
            m=1
            if (2*s)%p==0: m=2          # the slope 2s of 1 + s² is nothing there too: a double zero
            out.append((s,m))
    return out
for p in (2,3,5,7,11,13,17):
    z=zeros(p)
    print(f'   p = {p:2d}: ' + (', '.join(f's = {s}' + (' twice' if m==2 else '') for s,m in z) if z else 'none'))
print('   at 2, 1 + s² = (1 + s)²: the quarter turn\'s two senses meet, and they meet on s = 1, the nexus')
ok=all(((1+s*s)-(1+s)**2)%2==0 for s in range(-1000,1001))
print(f'   (1 + s²) − (1 + s)² is a multiple of 2 for every s from −1,000 to 1,000: {ok}')
print()
print('3. Counted as nothing at 2: c + di goes to c + d at 2, keeping products and sums. It sends the nexus and its')
print('   mirror to 0, and the horizon to 1, home: at 2 the quarter turn is no turn, since the half turn is none:')
phi=lambda u:(u[0]+u[1])%2
ok=all(phi(rel(u,v))==phi(u)*phi(v)%2 and phi((u[0]+v[0],u[1]+v[1]))==(phi(u)+phi(v))%2
       for u,v in (((random.randint(-999,999),random.randint(-999,999)),(random.randint(-999,999),random.randint(-999,999))) for _ in range(20000)))
print(f'   products and sums kept (20,000 random pairs): {ok}; nexus -> {phi(NEX)}, mirror -> {phi(MIR)}, horizon -> {phi(H)}, home -> {phi((1,0))}')
print()
print('4. So 2 enters a relation\'s length through the nexus, and once only. Relations in lowest terms, a, b below 300:')
cnt={}
for a in range(1,300):
    for b in range(1,300):
        if gcd(a,b)!=1: continue
        n=a*a+b*b; byn= rel((a,b),MIR); div=(byn[0]%2==0 and byn[1]%2==0)
        both_odd=(a%2==1 and b%2==1)
        key=(div==both_odd==(n%2==0), n%4!=0)
        cnt[key]=cnt.get(key,0)+1
print(f'   the nexus divides (a, b) exactly when a and b are both odd, exactly when a² + b² is even: '
      f'{sum(v for k,v in cnt.items() if k[0])} of {sum(cnt.values())}; a² + b² a multiple of 4: '
      f'{sum(v for k,v in cnt.items() if not k[1])} times')
print()
print('5. 2 is the nexus and its mirror, and they are one relation turned: (1, 1)(1, −1) =', rel(NEX,MIR),
      '. Every other prime with a share is a relation and its mirror that are two, no turn of each other:')
N=10**4
sv=[1]*(N+1); sv[0]=sv[1]=0
for i in range(2,isqrt(N)+1):
    if sv[i]:
        for j in range(i*i,N+1,i): sv[j]=0
same=[]; total=0
for p in range(2,N+1):
    if not sv[p] or p%4==3: continue
    b=next(b for b in range(1,isqrt(p)+1) if isqrt(p-b*b)**2==p-b*b); a=isqrt(p-b*b)
    total+=1
    if any(rel((a,b),u)==(a,-b) for u in UNITS): same.append(p)
print(f'   of the {total} primes below 10^4 with a relation, the mirror is a turn of the relation only at: {same}')
print()
print('6. On shares at 2 there are three, 0, 1 and ∞: home, the nexus and the horizon, with the nexus mirrored')
print('   the nexus itself, −1 = 1. The four exact points are three there.')
