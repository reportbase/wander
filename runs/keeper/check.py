"""A keeper in our own terms.  Exact checks for plans/keeper.md: shares as fractions, a second or so."""
import random
from fractions import Fraction as F
random.seed(1); side=lambda s:int(s>1)
def D(s): return 2*s/(1-s*s) if s<1 else (s*s-1)/(2*s)               # the handover (section 5): either half laid over the whole
turn=lambda s:(s+1)/(1-s)                                              # s + 1, the half turn of the ring of shares, kept in 0..inf below
other=lambda s:turn(s) if s<1 else (s-1)/(s+1)
S=sorted({F(p,q) for p in range(1,61) for q in range(1,61) if p!=q})
bad=[0]*3
for s in S:
    dbl=2*s/(1-s*s); bad[0]+= (dbl<0)!=(s>1)                           # added to itself it passes the join exactly when s is past the nexus
    o=other(s); bad[1]+= D(o)!=D(s) or side(o)==side(s) or o==s        # the two that land together stand one each side of the nexus
print("1.",len(S),"shares: s+s crosses the join iff s is past the nexus, wrong",bad[0],"; two land together, one each side, wrong",bad[1])
# the step on two shares: (s, t) -> (D(s), u), u the half of t on the side s stood on.  Every rational u is used as that half
n=w=0
for s in S[::7]:
    for u in S[::5]:
        if side(u)!=side(s): continue
        n+=1; t=D(u); after=(D(s),u)
        a,b=after[1],after[0]                                          # exchange the two and take the same step
        back=(D(a), s if side(s)==side(a) else other(s)); w+= back!=(t,s)
print("2.",n,"pairs: the same step with the two exchanged gives back the start, wrong",w)
# many writes, places given as the weight below them (0 to 1): nothing lost, newest first
def step(x,y): b=int(x*2>=1); return 2*x-b,(y+b)/2,b
bad=0
for _ in range(300):
    x=F(random.randint(0,10**9-1),10**9); y=F(random.randint(0,10**6-1),10**6); x0,y0=x,y; bits=[]
    for k in range(40): x,y,b=step(x,y); bits.append(b)
    got=[]
    for k in range(40): y,x,b=step(y,x); got.append(b)
    bad+= (x,y)!=(x0,y0) or got!=bits[::-1]
print("3. 300 starts, 40 writes and 40 back: start or order (newest first) wrong",bad)
# a keeper of K places holds the last log2 K, and the next drops the oldest
bad=0
for m in range(1,9):
    K=2**m
    for _ in range(200):
        x,y=F(random.randint(0,10**9-1),10**9),F(random.randint(0,999),1000); j=int(y*K); bits=[]
        for k in range(20):
            x,y,b=step(x,y); bits.append(b); j=j//2+b*K//2             # the keeper by itself, whole numbers
            if k>=m-1: bad+= j!=sum(c<<(m-1-i) for i,c in enumerate(bits[::-1][:m]))
            bad+= j!=int(y*K)
print("4. K = 2 to 256: the place kept is the last log2 K bits, wrong",bad)
# any number of slots a read, not 2 only: the slot is the crossings in K steps, and the keeper takes it as a place
bad=0
for K in range(2,33):
    for _ in range(200):
        x,y=F(random.randint(0,10**6-1),10**6),F(random.randint(0,999),1000); c=int(K*x); X,Y=K*x-c,(y+c)/K
        bad+= int(K*Y)!=c or ((X+int(K*Y))/K,K*Y-int(K*Y))!=(x,y)
print("5. K = 2 to 32 slots at once: crossings in the one = place in the other, and undone, wrong",bad)
# slots of equal weight are carried onto such slots, one to one
for m in (2,4,6):
    N=2**m; im={(2*i%(2*N)+0, (j+N*(i>=N//2))) for i in range(N) for j in range(N)}  # s-slots of 1/N widen to 2/N, t-slots of 1/N narrow to 1/2N
    print(f"6. {N}x{N} slots onto {len({(a%N,b) for a,b in im})} of the same weight",end='; ')
print()
# rings that count each other's crossings
for K,M in ((2,5),(3,4),(10,3)):
    r=[0]*M; seen=set(); k=0
    while tuple(r) not in seen:
        seen.add(tuple(r)); k+=1; i=0
        while i<M:
            r[i]=(r[i]+1)%K
            if r[i]: break
            i+=1
    print(f"7. {M} rings of {K}, each kept by the next: one ring of {k} = {K**M}: {k==K**M and not any(r)}",end='; ')
print()
