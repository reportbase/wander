# Where composition stops. Exact, in fractions.
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt
import random
random.seed(1)
# --- Doubling (Cayley–Dickson): a relation of 2n parts is a pair of relations of n parts.
def cj(x):
    if len(x)==1: return x
    n=len(x)//2; return cj(x[:n])+tuple(-t for t in x[n:])
def mul(x,y):
    if len(x)==1: return (x[0]*y[0],)
    n=len(x)//2; a,b,c,d=x[:n],x[n:],y[:n],y[n:]
    p=tuple(s-t for s,t in zip(mul(a,c),mul(cj(d),b)))
    q=tuple(s+t for s,t in zip(mul(d,a),mul(b,cj(c))))
    return p+q
N=lambda x: sum(t*t for t in x)
def rv(n,M=3): return tuple(random.randint(-M,M) for _ in range(n))
print('1. Each doubling keeps less. Exact, on 2,000 random whole relations of each size (parts −3 … 3):')
print('   parts  length kept  commutes     brackets free     x(xy) = (xx)y')
for n in (1,2,4,8,16):
    kept=comm=assoc=alt=True
    for _ in range(2000):
        x,y,z=rv(n),rv(n),rv(n)
        if N(mul(x,y))!=N(x)*N(y): kept=False
        if mul(x,y)!=mul(y,x): comm=False
        if mul(mul(x,y),z)!=mul(x,mul(y,z)): assoc=False
        if mul(x,mul(x,y))!=mul(mul(x,x),y): alt=False
    yn=lambda b:'yes' if b else 'no '
    print(f'   {n:5d}  {yn(kept):11s}  {yn(comm):11s}  {yn(assoc):16s}  {yn(alt)}')
e=lambda i,n:tuple(1 if k==i else 0 for k in range(n))
add=lambda x,y:tuple(s+t for s,t in zip(x,y)); sub=lambda x,y:tuple(s-t for s,t in zip(x,y))
zd=None
for i,j,k,l in product(range(1,16),repeat=4):
    if i<j and k<l:
        for s in (1,-1):
            x=add(e(i,16),e(j,16)); y=add(e(k,16),tuple(s*t for t in e(l,16)))
            if not any(mul(x,y)): zd=(i,j,k,l,s); break
        if zd: break
i,j,k,l,s=zd
print(f'   At 16 two relations of length 2 compose to nothing: (e{i} + e{j})(e{k} {"+" if s>0 else "−"} e{l}) = 0.')
print('   So length is kept at 1, 2, 4 and 8 parts and no further (Hurwitz 1898): 4 gives up commuting, 8 free')
print('   bracketing (keeping x(xy) = (xx)y), 16 length itself.')
print()
# --- Eight parts with the Fano triads e_i e_(i+1) = e_(i+3), indices 1 … 7 mod 7: the renaming i → i + 1 is built in.
T=[(i,(i%7)+1,((i+2)%7)+1) for i in range(1,8)]
tab={}
for (a,b,c) in T:
    for (x,y,z) in ((a,b,c),(b,c,a),(c,a,b)):
        tab[(x,y)]=(1,z); tab[(y,x)]=(-1,z)
def om(x,y):
    r=[F(0)]*8
    for i in range(8):
        if not x[i]: continue
        for j in range(8):
            if not y[j]: continue
            v=x[i]*y[j]
            if i==0: r[j]+=v
            elif j==0: r[i]+=v
            elif i==j: r[0]-=v
            else:
                s,k=tab[(i,j)]; r[k]+=s*v
    return tuple(r)
oc=lambda x:(x[0],)+tuple(-t for t in x[1:])
ok=all(N(om(x,y))==N(x)*N(y) for x,y in ((rv(8),rv(8)) for _ in range(500)))
print('2. Eight parts, with the seven parties e1 … e7 related in the Fano triads e_i e_(i+1) = e_(i+3): length kept', ok)
# the order the primes ask for: close whole octets with one half point, in half-integer coordinates (×2)
def hnf(rows):
    rows=[list(r) for r in rows if any(r)]; B=[]; col=0
    while rows and col<8:
        rows=[r for r in rows if any(r)]
        piv=[r for r in rows if r[col]!=0]
        if not piv: col+=1; continue
        while len(piv)>1:
            piv.sort(key=lambda r:abs(r[col])); p=piv[0]
            for r in piv[1:]:
                q=r[col]//p[col]
                for t in range(8): r[t]-=q*p[t]
            piv=[r for r in piv if r[col]!=0]
        p=piv[0]
        if p[col]<0: p=[-t for t in p]
        B.append(p); rows=[r for r in rows if r[col]==0 and any(r) and r is not piv[0]]
        col+=1
    return B
def member(v,B):
    v=list(v)
    for b in B:
        c=next(t for t in range(8) if b[t]); 
        if v[c]%b[c]: return False
        q=v[c]//b[c]; v=[s-q*t for s,t in zip(v,b)]
    return not any(v)
def closure(seed):
    B=hnf([[2 if k==i else 0 for k in range(8)] for i in range(8)]+[seed])
    while True:
        new=[]
        for a in B:
            for b in B:
                p=om(tuple(F(t,2) for t in a),tuple(F(t,2) for t in b))
                w=[2*t for t in p]
                if any(t.denominator!=1 for t in w): return None
                w=[int(t) for t in w]
                if not member(w,B): new.append(w)
        if not new: return B
        B=hnf(B+new)
units=[e(i,8) for i in range(8)]+[tuple(-t for t in e(i,8)) for i in range(8)]
half=[tuple(F(sg[S.index(k)],2) if k in S else F(0) for k in range(8)) for S in combinations(range(8),4) for sg in product((1,-1),repeat=4)]
best=None
for S in combinations(range(8),4):
    if 0 not in S: continue
    B=closure([1 if k in S else 0 for k in range(8)])
    if not B: continue
    U=[u for u in units+half if member([int(2*t) for t in u],B)]
    if best is None or len(U)>len(best[1]): best=(S,U,B)
S,U,B=best
print(f'   whole octets have {len(units)} turns of length 1; closing them with the half point on parts {S} gives an')
print(f'   order with {len(U)} (Dickson 1923; Coxeter 1946), the half points on {len(set(tuple(k for k in range(8) if u[k]) for u in U if any(t.denominator==2 for t in u)))} sets of four parts')
cos=[c for c in product((0,1),repeat=8) if member(list(c),B)]
print(f'   it is the whole octets and {len(cos)-1} half-point classes besides')
def nearest(x,half_ok):
    reps=[tuple(F(t,2) for t in c) for c in cos] if half_ok else [(F(0),)*8]
    best=None
    for c in reps:
        q=tuple(F(round(t-s))+s for t,s in zip(x,c))
        d=N(sub(x,q))
        if best is None or d<best[0]: best=(d,q)
    return best[1]
def euclid(x,y,h):
    ny=N(y); z=tuple(t/ny for t in om(x,oc(y))); q=nearest(z,h)
    return N(sub(x,om(q,y)))<ny
def rel(h):
    v=[0]*8
    for b in (B if h else [[2 if k==i else 0 for k in range(8)] for i in range(8)]):
        m=random.randint(-4,4); v=[s+m*t for s,t in zip(v,b)]
    return tuple(F(t,2) for t in v)
fw=fh=0
for _ in range(5000):
    x,y=rel(False),rel(False)
    if N(y): fw+=not euclid(x,y,False)
    x,y=rel(True),rel(True)
    if N(y): fh+=not euclid(x,y,True)
print(f'   Euclid: the farthest point from whole octets, all eight parts ½, lies at length {N((F(1,2),)*8)}; of 5,000 random')
print(f'   divisions {fw} fail in whole octets and {fh} with the half points')
print()
def primes(n):
    s=bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,isqrt(n)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
def count(c,p):   # vectors z + c/2 with z whole and length p, by the 4× squared parts
    dp={0:1}
    for k in range(8):
        nd={}
        for s,w in dp.items():
            r=0
            while True:
                vals=[2*r] if c[k]==0 else [2*r+1]
                sq=vals[0]**2
                if s+sq>4*p: break
                mult=(1 if (c[k]==0 and r==0) else 2)
                nd[s+sq]=nd.get(s+sq,0)+w*mult
                r+=1
        dp=nd
    return dp.get(4*p,0)
bad=0; P=[p for p in primes(50) if p>2]
for p in P:
    nw=count((0,)*8,p); nh=sum(count(c,p) for c in cos)
    if nw!=16*(1+p**3) or nh!=240*(1+p**3): bad+=1
print(f'3. Every odd prime p below 50 is the length of 16(1 + p³) whole octets and 240(1 + p³) with the half points,')
print(f'   exceptions {bad}: the counts are the cube of p, where four parts gave p itself, 24(p + 1)')
print()
from functools import reduce
def order(u):
    p=u
    for k in range(1,13):
        if p==(1,0,0,0,0,0,0,0): return k
        p=om(p,u)
    return None
print('4. The renaming. The turns of length 1 have orders', sorted({order(u) for u in U}), '— only rational turns, as with')
print('   one, two and four parts (R1787).')
sig=lambda x:(x[0],)+tuple(x[((i-2)%7)+1] for i in range(1,8))
iso=all(sig(om(x,y))==om(sig(x),sig(y)) for x,y in ((rv(8),rv(8)) for _ in range(300)))
print(f'   Renaming the seven parties e_i → e_(i+1) keeps every composition: {iso}; it has order 7.')
hit=0
for u in U:
    ui=oc(u)
    for br in (0,1):
        ok=all((om(om(u,e(i,8)),ui) if br else om(u,om(e(i,8),ui)))==e((i%7)+1,8) for i in range(1,8))
        hit+=ok
print(f'   Of the {len(U)} turns of length 1, how many carry each e_i to e_(i+1) by u·e·ū, either bracketing: {hit}.')
print('   In four parts the renaming of three parties is the half point itself, u·e·ū (R1791); in eight the renaming')
print('   of seven is a symmetry of the composition and no relation in it: a renaming of order 7, and no turn of length 1')
print('   of order 7.')
