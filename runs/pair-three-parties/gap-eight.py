# The gap at eight: is choosing the half points a preference among the parties? Exact.
from fractions import Fraction as F
from itertools import combinations, product
import random
random.seed(1)
T=[(i,(i%7)+1,((i+2)%7)+1) for i in range(1,8)]       # Fano triads e_i e_(i+1) = e_(i+3)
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
            else: s,k=tab[(i,j)]; r[k]+=s*v
    return tuple(r)
N=lambda x: sum(t*t for t in x)
def hnf(rows):
    rows=[list(r) for r in rows if any(r)]; B=[]; col=0
    while rows and col<8:
        piv=[r for r in rows if r[col]!=0]
        if not piv: col+=1; continue
        while len(piv)>1:
            piv.sort(key=lambda r:abs(r[col])); p=piv[0]
            for r in piv[1:]:
                q=r[col]//p[col]
                for t in range(8): r[t]-=q*p[t]
            piv=[r for r in piv if r[col]!=0]
        p=piv[0]
        if p[col]<0: p[:]=[-t for t in p]
        B.append(p); rows=[r for r in rows if r is not p and any(r)]
        col+=1
    return B
def member(v,B):
    v=list(v)
    for b in B:
        c=next(t for t in range(8) if b[t])
        if v[c]%b[c]: return False
        q=v[c]//b[c]; v=[s-q*t for s,t in zip(v,b)]
    return not any(v)
Z8=[[2 if k==i else 0 for k in range(8)] for i in range(8)]
def closure(seeds):
    B=hnf(Z8+[list(s) for s in seeds])
    while True:
        new=[]
        for a in B:
            for b in B:
                w=[2*t for t in om(tuple(F(t,2) for t in a),tuple(F(t,2) for t in b))]
                if any(t.denominator!=1 for t in w): return None
                w=[int(t) for t in w]
                if not member(w,B): new.append(w)
        if not new: break
        B=hnf(B+new)
    for a in B:                                              # lengths whole, as an order's must be
        for b in B:
            if (sum(s*t for s,t in zip(a,b)))%2: return None
        if sum(t*t for t in a)%4: return None
    return B
cls=lambda B: frozenset(c for c in product((0,1),repeat=8) if member(list(c),B))
def units(B):
    U=[tuple(1 if k==i else 0 for k in range(8)) for i in range(8)]
    U+= [tuple(-t for t in u) for u in U]
    U+= [tuple(F(sg[S.index(k)],2) if k in S else F(0) for k in range(8)) for S in combinations(range(8),4) for sg in product((1,-1),repeat=4)]
    return [u for u in U if member([int(2*t) for t in u],B)]
print('1. Every way to close the whole octets with half points: one half point on four parts at a time, all 70 choices,')
print('   closed under composing, kept if every length stays whole.')
orders={}
for S in combinations(range(8),4):
    B=closure([[1 if k in S else 0 for k in range(8)]])
    if B: orders.setdefault(cls(B),B)
big=[(c,B) for c,B in orders.items() if len(units(B))==240]
print(f'   {len(orders)} distinct orders; {len(big)} of them with 240 turns of length 1; the others with',
      sorted({len(units(B)) for c,B in orders.values() if len(units(B))!=240}) if False else sorted({len(units(B)) for B in orders.values() if len(units(B))!=240}))
print()
sig=lambda c:(c[0],)+tuple(c[((i-2)%7)+1] for i in range(1,8))
idx={c:k for k,(c,B) in enumerate(big)}
perm=[idx.get(frozenset(sig(x) for x in c)) for c,B in big]
print('2. Renaming the seven parties, e_i → e_(i+1), carries the 240-orders to one another as', perm)
orbit=[0]; 
while perm[orbit[-1]] not in orbit: orbit.append(perm[orbit[-1]])
print(f'   one cycle through {len(orbit)} of them: no 240-order is left where it was, so choosing any one prefers a party')
print()
print('3. Can two of them be had together? The order closed from two of them at once:')
c0,B0=big[0]; c1,B1=big[1]
both=closure([list(v) for v in B0]+[list(v) for v in B1])
print('   ', 'none: composing leaves the half points or a length stops being whole' if both is None else f'{len(units(both))} turns')
inter=[c for c in big[0][0] if all(c in cc for cc,_ in big)]
shared=[c for c in inter if any(c)]
print(f'   what all {len(big)} share: the whole octets and {len(shared)} half-point class besides,', ['(' + ', '.join('½' if t else '0' for t in c) + ')' for c in shared])
print()
print('4. What renaming leaves alone. The orders among the', len(orders), 'that renaming carries to themselves:')
fixed=[(c,B) for c,B in orders.items() if frozenset(sig(x) for x in c)==c]
print('   ', 'none' if not fixed else fixed)
allh=closure([[1]*8])
print('   the all-alike half point (½, …, ½), length 2, the octet of no preferred party, closes to',
      'nothing' if allh is None else f'an order with {len(units(allh))} turns of length 1, {len(cls(allh))} classes')
def nearest(x,cs):
    best=None
    for c in cs:
        s=tuple(F(t,2) for t in c); q=tuple(F(round(t-u))+u for t,u in zip(x,s)); d=N(tuple(a-b for a,b in zip(x,q)))
        if best is None or d<best[0]: best=(d,q)
    return best[1]
def fails(B,cs,n=3000):
    f=0
    for _ in range(n):
        def rel():
            v=[0]*8
            for b in B:
                m=random.randint(-4,4); v=[s+m*t for s,t in zip(v,b)]
            return tuple(F(t,2) for t in v)
        x,y=rel(),rel(); ny=N(y)
        if not ny: continue
        z=tuple(t/ny for t in om(x,(y[0],)+tuple(-t for t in y[1:]))); q=nearest(z,cs)
        f+= N(tuple(a-b for a,b in zip(x,om(q,y))))>=ny
    return f
if allh:
    x=(F(1),F(1),F(1),F(1),F(0),F(0),F(0),F(0)); y=(F(2),)+(F(0),)*7
    z=tuple(t/4 for t in om(x,y)); q=nearest(z,cls(allh)); r=tuple(a-b for a,b in zip(x,om(q,y)))
    print(f'   but its farthest point is at length 1, as with whole quadruples (R1791): (1, 1, 1, 1, 0, 0, 0, 0) by 2 leaves')
    print(f'   a remainder of length {N(r)}, not shorter than 2\'s {N(y)}; in a 240-order the same division leaves',
          N(tuple(a-b for a,b in zip(x,om(nearest(z,big[0][0]),y)))))
    print(f'   (at random such failures are rare, {fails(allh,cls(allh))} of 3,000, since only points exactly at length 1 fail)')
