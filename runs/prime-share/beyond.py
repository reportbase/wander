# The laws past the quadratic: which a ring of places tells, and which none does. Exact, about 4 s.
# R1790 checked the quadratic laws: a prime's turns summed with + and -, the p-fold keeping the sum.
# Here the turns are summed in k groups (Gauss's periods), and a law no ring tells is set beside them.
from math import isqrt
def primes(n):
    s=bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,isqrt(n)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
P=primes(20000)

# Polynomials mod p, lists of coefficients, lowest first.
def pmod(a,f,p):
    a=[x%p for x in a]; d=len(f)-1
    while len(a)>d:
        c=a.pop()
        if c:
            for i in range(d): a[len(a)-d+i]=(a[len(a)-d+i]-c*f[i])%p
    return a
def pmul(a,b,f,p):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]+=x*y
    return pmod(r,f,p)
def splits(f,p):
    # f monic, lowest first; True when f has deg f roots at p (x^p = x mod f, f squarefree at p).
    r=[1]; b=[0,1]; e=p
    while e:
        if e&1: r=pmul(r,b,f,p)
        b=pmul(b,b,f,p); e>>=1
    r=r+[0]*(len(f)-1-len(r))
    x=[0,1]+[0]*(len(f)-3)
    return [c%p for c in r]==[c%p for c in x]
def pgcd(a,b,p):
    a=[x%p for x in a]; b=[x%p for x in b]
    def trim(v):
        while v and v[-1]==0: v.pop()
        return v
    a,b=trim(a),trim(b)
    while b:
        inv=pow(b[-1],p-2,p)
        while len(a)>=len(b):
            c=a[-1]*inv%p; sh=len(a)-len(b)
            for i,y in enumerate(b): a[sh+i]=(a[sh+i]-c*y)%p
            a=trim(a)
        a,b=b,a
    return len(a)-1
def squarefree(f,p):
    return pgcd(f,[i*c for i,c in enumerate(f)][1:],p)==0
def disc3(f):
    c,b,a,_=f   # x^3 + a x^2 + b x + c
    return a*a*b*b-4*b**3-4*a**3*c-27*c*c+18*a*b*c

print("1. A prime's turns summed in k groups (Gauss's periods), exactly in whole numbers")
def periods(q,k):
    g=next(g for g in range(2,q) if all(pow(g,(q-1)//r,q)!=1 for r in range(2,q) if (q-1)%r==0 and all(r%s for s in range(2,r))))
    cos=[[pow(g,i+k*j,q) for j in range((q-1)//k)] for i in range(k)]
    def el(S): v=[0]*q; [v.__setitem__(a,v[a]+1) for a in S]; return v
    def mul(u,v):
        r=[0]*q
        for i,x in enumerate(u):
            if x:
                for j,y in enumerate(v): r[(i+j)%q]+=x*y
        return r
    def whole(v):  # an element of Z[z]/(1+z+...+z^(q-1)) that is a whole number
        assert len(set(v[1:]))==1; return v[0]-v[1]
    E=[el(S) for S in cos]
    coef=[[1]+[0]*(q-1)]  # prod (X - eta_i), built up
    for e in E:
        new=[[0]*q for _ in range(len(coef)+1)]
        for d,c in enumerate(coef):
            new[d+1]=[x+y for x,y in zip(new[d+1],c)]
            m=mul(c,e); new[d]=[x-y for x,y in zip(new[d],m)]
        coef=new
    return [whole(c) for c in coef]
law_rows=[]
for k,qs in [(3,[7,13,19,31,37,43]),(4,[5,13,17,29,37,41]),(5,[11,31,41])]:
    for q in qs:
        f=periods(q,k)
        bad=0; n=0; nsplit=0; rep=[]
        for p in P:
            if p==q: continue
            if not squarefree(f,p): rep.append(p); continue
            n+=1
            kth=pow(p,(q-1)//k,q)==1
            sp=splits(f,p)
            nsplit+=sp; bad+=(kth!=sp)
        law_rows.append((k,q,f))
        nm={3:"cube",4:"fourth power",5:"fifth power"}[k]
        print(f"   k = {k}, q = {q:2d}: {f[::-1]} (highest first); splits at p exactly when p is a {nm} at q: "
              f"{n-bad}/{n} primes below 20,000, {nsplit} split" + (f"; set aside, a root repeated there: {rep}" if rep else ""))

print("\n2. Which laws a ring tells: the least ring (modulus m) on which a prime's place decides whether f splits")
def least_ring(f,M=400):
    d=disc3(f) if len(f)==4 else None
    rows=[(p,splits(f,p)) for p in P if p>3 and (d is None or d%p)]
    for m in range(1,M+1):
        seen={}; ok=True
        for p,s in rows:
            if m%p==0: continue
            r=p%m
            if seen.setdefault(r,s)!=s: ok=False; break
        if ok: return m
    return None
cub=[("x^3 + x^2 - 2x - 1",[-1,-2,1,1]),("x^3 - 3x + 1",[1,-3,0,1]),("x^3 + x^2 - 4x + 1",[1,-4,1,1]),
     ("x^3 + x^2 - 6x - 7",[-7,-6,1,1]),("x^3 - 2",[-2,0,0,1]),("x^3 - x - 1",[-1,-1,0,1]),("x^3 - 3",[-3,0,0,1]),
     ("x^3 + x + 1",[1,1,0,1])]
for name,f in cub:
    d=disc3(f); sq=d>0 and isqrt(d)**2==d
    m=least_ring(f)
    print(f"   {name:20s} discriminant {d:5d} ({'a square: the law commutes' if sq else 'not a square'}): "
          + (f"least ring {m}" if m else "no ring up to 400 tells it"))

print("\n3. A thumb's lengths: is 'p = a^2 + n b^2' told by p's place on a ring of 4n places?")
IDONEAL=[1,2,3,4,5,6,7,8,9,10,12,13,15,16,18,21,22,24,25,28,30,33,37,40,42,45,48,57,58,60,70,72,78,85,88,93]
N=P[-1]; ring=[]
for n in range(1,101):
    rep=set()
    for b in range(0,isqrt(N//n)+1):
        for a in range(0,isqrt(N-n*b*b)+1): rep.add(a*a+n*b*b)
    seen={}; ok=True
    for p in P:
        if (4*n)%p==0: continue
        if seen.setdefault(p%(4*n),p in rep)!=(p in rep): ok=False; break
    if ok: ring.append(n)
print(f"   n told by a ring of 4n places, 1 to 100: {ring}")
print(f"   the same as Euler's idoneal numbers to 100: {ring==IDONEAL}; the first that no ring tells: {min(set(range(1,101))-set(ring))}")
def sqfree(n):
    for d in range(isqrt(n),0,-1):
        if n%(d*d)==0: return n//(d*d)
for c in (1,3):
    cl=[n for n in range(1,101) if sqfree(n)==c]
    print(f"   thumbs with n in the class of {c} (R1787): told {[n for n in cl if n in ring]}, not {[n for n in cl if n not in ring]}")
# Dividing some a^2 + n is a ring's law always (R1776): -n a square at p.
divs=all(len({(p%(4*n)) for p in P if (4*n)%p and pow(-n%p,(p-1)//2,p)==1} & {(p%(4*n)) for p in P if (4*n)%p and pow(-n%p,(p-1)//2,p)==p-1})==0 for n in range(1,101))
print(f"   'p divides some a^2 + n' told by the ring of 4n places for every n to 100: {divs}")

print("\n4. A law past the rings: x^3 - 2 splits at p exactly when p is a length a^2 + 27 b^2 (Gauss)")
rep27=set()
for b in range(0,isqrt(100000//27)+1):
    for a in range(0,isqrt(100000-27*b*b)+1): rep27.add(a*a+27*b*b)
Pb=primes(100000); good=0; n=0; n2=0; never=0
for p in Pb:
    if p<5: continue
    if p%3==1:
        n+=1; good+=(splits([-2,0,0,1],p)==(p in rep27))
    else:
        n2+=1; never+=(not splits([-2,0,0,1],p))
print(f"   p = 3k + 1: {good}/{n} primes 5 ... 99,991 agree")
print(f"   p = 3k + 2: x^3 - 2 splits at none ({never} of {n2}; cubing takes each place to one place)")
ex=[p for p in (7,13,31) if p%3==1]
print(f"   7, 13, 31 all at 1 on the ring of 3 places; split: {[splits([-2,0,0,1],p) for p in ex]}; "
      f"lengths a^2 + 27 b^2: {[p in rep27 for p in ex]} (31 = 2^2 + 27·1^2)")
sp=sum(1 for p in Pb if p%3==1 and p in rep27)
print(f"   primes 3k + 1 below 100,000 split: {sp} of {n} ({sp/n:.4f}; Chebotarev's density 1/3)")
