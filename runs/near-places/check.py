"""Does 'any two places have one read between them' have to be put in? (plans/near-places.md). Exact.
1. A ring of rings (a torus), its reads the rings of three directions: (1,0), (0,1), (1,1). Everything else on the first
   page's two things for the read holds, and most pairs of places have no read.
2. The ordinary relation space with only the reads the steps of a, b and c reach: K = 1 three reads and no more, K = 2
   more at every go, each with its steps."""
from fractions import Fraction as F
import random, itertools
random.seed(3)
DIR=[(1,0),(0,1),(1,1)]
m=lambda p:(p[0]%1,p[1]%1); add=lambda p,v,t:m((p[0]+t*v[0],p[1]+t*v[1]))
def lab(i,p): d=DIR[i]; return (i,(p[0]*d[1]-p[1]*d[0])%1)            # a read: its direction and the one number it keeps
def joins(p,q): return [i for i in range(3) if lab(i,p)==lab(i,q)]
q=lambda:F(random.randrange(360),360)
places=[(q(),q()) for _ in range(300)]
assert all(len(joins(p,r))<=1 for p in places for r in places if p!=r)
g=[F(i,12) for i in range(12)]; grid=[(x,y) for x in g for y in g]
hist=[0,0]
for r in grid[1:]: hist[len(joins((0,0),r))]+=1
# two reads of different directions cross in one place; of the same direction in none (all solved on the grid of twelfths)
for i,j in itertools.combinations(range(3),2):
    for u in g:
        for v in g: assert sum(lab(i,p)==(i,u) and lab(j,p)==(j,v) for p in grid)==1
for K in range(1,13):
    for i,d in enumerate(DIR):
        step=lambda p:add(p,d,F(1,2*K))
        for p in places[:40]:
            x=[p]
            for _ in range(2*K): x.append(step(x[-1]))
            assert len(set(x[:-1]))==2*K and x[-1]==p and all(lab(i,y)==lab(i,p) for y in x) and x[K]!=p
            for j in range(3): assert lab(j,step(p))[1]==(lab(j,p)[1]+F(d[0]*DIR[j][1]-d[1]*DIR[j][0],2*K))%1   # reads to reads
# members: each across from the others; how many can be
half=[(F(a,2),F(b,2)) for a in (0,1) for b in (0,1)]
assert all(len(joins(p,r))==1 and add(p,DIR[joins(p,r)[0]],F(1,2))==r for p,r in itertools.permutations(half,2))
across={add((F(0),F(0)),d,F(1,2)) for d in DIR}
# the renaming a -> b -> c about d, a move that takes the three directions to one another: (x,y) -> (-y, x-y)
ren=lambda p:m((-p[1],p[0]-p[1])); assert all((not joins(p,r)) or joins(ren(p),ren(r)) for p in places for r in places)
A,B,Cc=half[1],half[2],half[3]; orb=[A,ren(A),ren(ren(A))]; assert set(orb)=={A,B,Cc} and ren(orb[2])==A
print(f"1. three directions on a ring of rings: never two reads between two places; K = 1..12 all have their steps, moves of the whole")
print(f"   of 143 places on the grid of twelfths, {hist[1]} have a read with home and {hist[0]} have none")
print(f"   across from a home: {len(across)} places and no read; {len(half)} places each across from the others, any three alike by a move")
# 2. ordinary space, numbers u + v sqrt2 as pairs of fractions
class R:
    __slots__=('u','v')
    def __init__(s,u,v=0): s.u=F(u); s.v=F(v)
    def __add__(s,o): return R(s.u+o.u,s.v+o.v)
    def __mul__(s,o): return R(s.u*o.u+2*s.v*o.v,s.u*o.v+s.v*o.u)
    def k(s): return (s.u,s.v)
def neg(x): return R(-x.u,-x.v)
def key(p):
    a=tuple(x.k() for x in p); b=tuple(neg(x).k() for x in p); return max(a,b)
def grow(c,s,goes):
    def turn(p,ax,sg):
        i,j=[(1,2),(2,0),(0,1)][ax]; r=list(p); S=s if sg>0 else neg(s); r[i]=c*p[i]+neg(S)*p[j]; r[j]=S*p[i]+c*p[j]; return tuple(r)
    e=[tuple(R(int(i==j)) for j in range(3)) for i in range(3)]          # a read by its axis, the place across from all of it
    seen={key(p):p for p in e}; front=list(e); out=[len(seen)]
    for _ in range(goes):
        nf=[]
        for p in front:
            for ax in range(3):
                for sg in (1,-1):
                    r=turn(p,ax,sg); kk=key(r)
                    if kk not in seen: seen[kk]=r; nf.append(r)
        front=nf; out.append(len(seen))
    return out
print("2. reads reached from the three between a, b and c, by goes: K = 1", grow(R(0),R(1),4), " K = 2", grow(R(0,F(1,2)),R(0,F(1,2)),6))
