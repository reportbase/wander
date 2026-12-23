# What turns a relation space needs to count each prime. Exact.
from math import isqrt, comb
def primes(n):
    s=bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,isqrt(n)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
def leg(a,p):
    a%=p
    return 0 if a==0 else (1 if pow(a,(p-1)//2,p)==1 else -1)
Q=[3,5,7,11,13]
# Sums of q-th turns: coefficient lists c[0..q-1] for c0 + c1·z + … with z a q-th turn (z^q = 1).
# Two such sums are the same number exactly when their difference has all coefficients equal (1 + z + … + z^(q−1) = 0).
def mul(u,v,q,m=None):
    w=[0]*q
    for i,x in enumerate(u):
        if x:
            for j,y in enumerate(v):
                if y: w[(i+j)%q]+=x*y
    return [x%m for x in w] if m else w
def same(u,v,m=None):
    d=[a-b for a,b in zip(u,v)]
    if m: d=[x%m for x in d]
    return len(set(d))==1
def pw(u,e,q,m):
    r=[1]+[0]*(q-1)
    while e:
        if e&1: r=mul(r,u,q,m)
        u=mul(u,u,q,m); e>>=1
    return r
print("1. Each prime's square root is a sum of its own turns. With z a q-th turn, g = Σ (a | q)·z^a, the turns")
print("   counted + where a is a square at q and − where not (Gauss 1805–1811); in whole numbers g·g = ±q, + for 4k + 1:")
G={}
for q in Q:
    g=[0]+[leg(a,q) for a in range(1,q)]; G[q]=g
    qs=q if q%4==1 else -q
    print(f"   q = {q:2d}: g·g = {qs:+d}: {same(mul(g,g,q),[qs]+[0]*(q-1))}")
print("   and for 2 the same with the eighth turn: z + 1/z squares to 2 (R1779), the nexus's length.")
print()
print("2. At a prime p the p-fold sends z to z^p. It keeps g exactly when ±q is a square at p, exactly when p is a")
print("   square at q, which is reciprocity: q is counted at p by q's turns, and by nothing else in this account.")
P=[p for p in primes(10000) if p>2]
for q in Q:
    qs=q if q%4==1 else -q; bad=0; n=0
    for p in P:
        if p==q: continue
        n+=1; kept=same(pw(G[q],p,q,p),G[q],p)
        if kept!=(leg(qs,p)==1) or kept!=(leg(p,q)==1): bad+=1
    print(f"   q = {q:2d}: all {n} odd primes p ≠ q below 10,000, exceptions {bad}")
print()
print("3. Which turns the line holds. A relation (a, b) holds a q-th turn if some multiple of its angle is a q-th of a")
print("   turn, so its 4q-fold is real. Of every relation with |a|, |b| ≤ 40, those with a real 4q-fold:")
N=40
for q in [2]+Q:
    n=k=0
    for a in range(-N,N+1):
        for b in range(-N,N+1):
            if a==0 and b==0: continue
            x,y=1,0; p4=None
            for j in range(1,4*q+1):
                x,y=x*a-y*b,x*b+y*a
                if j==4: p4=(y==0)
            if y==0:
                n+=1; k+=p4
    print(f"   q = {q:2d}: {n} with a real {4*q}-fold, {k} of them real at the 4-fold already")
print("   So the line's whole relations hold the eighth turns and no others: it counts 2 (and −1, the horizon) alone.")
print()
print("4. Where q's turns are held. The ring of p places holds a q-th turn exactly when q divides p − 1; the least:")
for q in Q:
    p=next(p for p in primes(1000) if (p-1)%q==0)
    z=next(x for x in range(2,p) if pow(x,q,p)==1)
    print(f"   q = {q:2d}: the ring of {p} places, z = {z}, z^{q} = 1 there")
print("   and the stage lays them as the edges of q slots, the shares tan(kπ/q), at the cost φ(q) = q − 1 that §6a gives;")
print("   the edges of q slots are the shares the q-fold sends home. In whole numbers, the polynomial they solve:")
for q in Q:
    # tan(qθ) = 0: Im((1 + i t)^q) / t, degree q − 1
    c=[(-1)**k*comb(q,2*k+1) for k in range((q+1)//2)]
    print(f"   q = {q:2d}: degree {2*(len(c)-1)} =", " + ".join(f"({x})t^{2*k}" for k,x in enumerate(c)))
