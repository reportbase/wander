# Why 3 is not counted the way 2 is. Exact.
from math import isqrt
def primes(n):
    s=bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,isqrt(n)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
def sq(a,p): return pow(a%p,(p-1)//2,p)==1
P=[p for p in primes(100000) if p>3]
print('1. 3 is a square at p exactly when p = 12k ± 1, and that is the horizon at p held against the sixth turn at p:')
bad=0; cls={}
for p in P:
    three=sq(3,p); quarter=(p-1)%4==0; sixth=(p-1)%3==0
    # the quarter turn: x·x = −1 at p; the sixth turn: y·y − y + 1 = 0 at p, i.e. −3 a square
    assert quarter==sq(-1,p) and sixth==sq(-3,p)
    if three!=(p%12 in (1,11)) or three!=(quarter==sixth): bad+=1
    cls.setdefault(p%12,[0,quarter,sixth,three])[0]+=1
print(f'   all {len(P)} primes 5 … 99,991: exceptions {bad}')
for r in sorted(cls):
    n,q,s,t=cls[r]; print(f'   p = 12k + {r:2d}: {n:5d} primes; quarter turn {"yes" if q else "no "}, sixth turn {"yes" if s else "no "}, 3 a square {"yes" if t else "no"}')
print('   So whether 3 is a square is two questions, and the line answers one: the quarter turn is the horizon (R1777);')
print('   the sixth turn is no relation\'s.')
print()
print('2. On the line no relation is a sixth or a twelfth turn at any length: every relation (a, b) with |a|, |b| ≤ 60')
print('   whose 12-fold is real (lands on home or home turned round) is already real at the 4-fold, an eighth turn:')
N=60; n12=n4=0
for a in range(-N,N+1):
    for b in range(-N,N+1):
        if a==0 and b==0: continue
        z=complex(a,b)
        # exact: powers of a Gaussian integer
        x,y=1,0
        pw=[]
        for k in range(12):
            x,y=x*a-y*b,x*b+y*a; pw.append((x,y))
        if pw[11][1]==0:
            n12+=1
            if pw[3][1]==0: n4+=1
print(f'   {n12} relations real at the 12-fold, {n4} of them real at the 4-fold')
print('   (the 2-fold is real only for home and the horizon, the 4-fold also for the nexus: the eighth turns)')
print()
print('3. At a prime both turns are there: the ring of p² places holds a twelfth turn z, and z + 1/z squares to 3;')
print('   the p-fold keeps z + 1/z exactly when it carries z to itself or back, p = 12k ± 1:')
def f2(p):
    n=next(n for n in range(2,p) if not sq(n,p))       # p² places: c + d·w, w·w = n
    mul=lambda u,v:((u[0]*v[0]+n*u[1]*v[1])%p,(u[0]*v[1]+u[1]*v[0])%p)
    def pw(u,e):
        r=(1,0)
        while e:
            if e&1: r=mul(r,u)
            u=mul(u,u); e>>=1
        return r
    inv=lambda u:pw(u,p*p-2)
    for c in range(1,p):
        for d in range(1,p):
            z=pw((c,d),(p*p-1)//12)
            if pw(z,4)!=(1,0) and pw(z,6)!=(1,0): break
        else: continue
        break
    zi=inv(z); s=((z[0]+zi[0])%p,(z[1]+zi[1])%p)
    s2=mul(s,s); zp=pw(z,p)
    kept=pw(s,p)==s
    return s2==(3,0), kept, zp in (z,zi)
bad=0; Q=[p for p in primes(10000) if p>3]
for p in Q:
    ok3,kept,back=f2(p)
    if not ok3 or kept!=back or kept!=sq(3,p) or kept!=(p%12 in (1,11)): bad+=1
print(f'   all {len(Q)} primes 5 … 9,973: exceptions {bad}')
print('   For 2 the same step has a form on the line, the nexus turned p times (R1779); for 3 it has none, since no')
print('   relation is the twelfth turn. Reciprocity says the same: 3 at p is p at 3, turned by the horizon at p,')
print('   (3/p) = (p/3)·(−1)^((p−1)/2):')
bad=sum(1 for p in P if sq(3,p)!=((p%3==1)==((p-1)%4==0)))
print(f'   all {len(P)} primes 5 … 99,991: exceptions {bad}')
print()
print('4. What the line counts. The line\'s exact turns are the eighth turns, and the squares they count at p are')
print('   −1, 2 and −2 (8 divides the count). For 2 and −2:')
bad=0
for p in P:
    if sq(2,p)!=(p%8 in (1,7)) or sq(-2,p)!=(p%8 in (1,3)): bad+=1
print(f'   2 a square exactly at 8k ± 1, −2 exactly at 8k + 1, 8k + 3: exceptions {bad} of {len(P)}')
print('   3 and −3 need 12; of these only −1, the horizon, is in both counts.')
