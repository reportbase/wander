"""Why should any two places have a read between them? (plans/why-one-read.md). Places as a : b : c. A few seconds."""
from fractions import Fraction as F
from itertools import product
import random, math
random.seed(5)
R=range(-6,7); norm=lambda p:tuple(F(x)/next(y for y in p if y) for x in p)
P=sorted({norm(p) for p in product(R,repeat=3) if any(p)})

# A. Home a. Sort every other place by b : c. Is each on one read out of a, and is each class one line with a on it?
cls={}
for p in P:
    if p[1] or p[2]: cls.setdefault(norm(p[1:]),[]).append(p)
bad=0
for bc,ps in cls.items():
    bad+=any(p[1]*bc[1]!=p[2]*bc[0] for p in ps)                    # all on the line through a that b : c names
print(f'A. {len(P)-1} places beside a, on {len(cls)} reads out of a, one for each b : c; off their read {bad}')

# B. How b and c stand and how c and a stand, both held: how many places? (c not 0)
t=random.Random(1); seen={}
for p in P:
    if p[2]: seen.setdefault((p[1]/p[2],p[0]/p[2]),[]).append(p)
print('B. places told by b/c and a/c together: most to one pair of ratios',max(map(len,seen.values())))

# C. The ring of rings, reads in three directions: which places has a home a read with?
n=101; j=sum((x==0)+(y==0)+(x==y)>0 for x in range(n) for y in range(n) if x or y)
print(f'C. ring of rings, {n} by {n}: a home has a read with {j} of {n*n-1} places, and none with {n*n-1-j}')

# D. Reads out of a, b and c only. Places on a grid with a read between them; and do the steps keep the three homes?
q=[p for p in P if all(p)]; pr=[t.sample(q,2) for _ in range(20000)]
joined=lambda p,r:any(p[i]*r[k]==p[k]*r[i] for i,k in((0,1),(1,2),(2,0)))
print(f'D. reads out of a, b and c alone: every place has one with each of the three; of 20000 pairs of others {sum(joined(*x) for x in pr)} have one')
for K in (1,2,3):
    C,S=math.cos(math.pi/2/K),math.sin(math.pi/2/K); key=lambda v:(lambda s:tuple(round(x*s,6)+0. for x in v))(next((1 if x>0 else -1) for x in v if abs(x)>1e-7))
    H={key(v) for v in((1,0,0),(0,1,0),(0,0,1))}; row=[]
    T=[[t.gauss(0,1) for _ in range(3)] for _ in range(200)]; T=[[x/math.hypot(*v) for x in v] for v in T]
    for go in range(7):
        far=max(math.acos(min(1,max(abs(sum(x*y for x,y in zip(v,h))) for h in H))) for v in T); row.append((len(H),round(far/(math.pi/2),3)))
        N=set(H)
        for v in H:
            for i,k in((0,1),(1,2),(2,0)):
                for s in(S,-S):
                    w=list(v); w[i],w[k]=C*v[i]-s*v[k],s*v[i]+C*v[k]; N.add(key(w))
        H=N
    print(f'   K = {K}: homes that every place has a read with, after 0 to 6 goes, and the farthest of 200 places from one, in quarter turns',row)
