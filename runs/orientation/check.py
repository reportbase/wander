# What can give or change a read's orientation? Exact, in fractions.
# A place on the ring is a pair (a, b), share s = b/a; the horizon is (0, 1).
# The sense of three places p, q, r on the ring: sign of d(p,q) d(q,r) d(r,p), d(x,y) = x0*y1 - x1*y0.
# It does not change when a pair is scaled, even by a negative number, so it belongs to the places.
from fractions import Fraction as F
import itertools, random
random.seed(1)
def d(x,y): return x[0]*y[1]-x[1]*y[0]
def sense(p,q,r):
    v=d(p,q)*d(q,r)*d(r,p); return (v>0)-(v<0)
def act(M,p): return (M[0][0]*p[0]+M[0][1]*p[1], M[1][0]*p[0]+M[1][1]*p[1])
def det(M): return M[0][0]*M[1][1]-M[0][1]*M[1][0]
home,nexus,hor=(F(1),F(0)),(F(1),F(1)),(F(0),F(1))
def rnd(): return (F(random.randint(1,40)),F(random.randint(0,40)))
print('1. Every way of composing keeps the sense; the exchange turns it round.')
print('   home -> nexus -> horizon has sense', sense(home,nexus,hor))
relate=lambda t:((F(1),-t),(t,F(1)))           # s -> (s + t)/(1 - s t): (a, b) -> (a - t b, t a + b)
exch=((F(0),F(1)),(F(1),F(0)))                   # a <-> b
kept=flipped=n=0
for _ in range(2000):
    t=F(random.randint(-30,30),random.randint(1,30)); M=relate(t)
    p,q,r=rnd(),rnd(),rnd()
    if sense(p,q,r)==0: continue
    n+=1
    kept+= sense(act(M,p),act(M,q),act(M,r))==sense(p,q,r)
    flipped+= sense(act(exch,p),act(exch,q),act(exch,r))==-sense(p,q,r)
print('   relating by t,', n, 'triples: sense kept', kept, '| exchange: sense turned round', flipped)
print('   det of relating by t is 1 + t^2 > 0; det of the exchange is', det(exch))
# composing relatings is relating, so no chain of them is ever the exchange
M=((F(1),F(0)),(F(0),F(1)))
for _ in range(50):
    R=relate(F(random.randint(-9,9),random.randint(1,9)))
    M=tuple(tuple(sum(R[i][k]*M[k][j] for k in range(2)) for j in range(2)) for i in range(2))
print('   fifty relatings composed: det > 0:', det(M)>0, '| the exchange has det < 0, so it is never reached')
print()
print('2. The handover keeps the sense on either half (s -> 2s/(1 - s^2) and s -> (s - 1/s)/2).')
def h_focus(p):  a,b=p; return (a*a-b*b, 2*a*b)         # s ⊕ s
def h_diffuse(p): a,b=p; return (2*a*b, b*b-a*a)        # (s ⊕ s) ⊕ ∞, i.e. (s - 1/s)/2
ok=[0,0]; m=0
for _ in range(2000):
    xs=sorted(F(random.randint(1,999),1000) for _ in range(3))
    if len(set(xs))<3: continue
    m+=1
    P=[(F(1),x) for x in xs]                              # three places in the focused half, 0 < s < 1
    ok[0]+= sense(*map(h_focus,P))==sense(*P)
    Q=[(F(1),1/x) for x in xs]                            # three in the diffuse half, s > 1
    ok[1]+= sense(*map(h_diffuse,Q))==sense(*Q)
print('   of', m, 'triples: focused half kept, sense kept', ok[0], '| diffuse half kept, sense kept', ok[1])
print('   which half is kept is the paint\'s; either way the next read runs the way this one did')
print()
print('3. A read alone cannot tell its orientation; two reads of one paint tell same or opposite.')
K=8
def edges(K):  # the K equal-weight edges, from the handover's signs alone, are not needed here: tan(j pi/2K) as floats will do
    import math; return [math.tan(j*math.pi/(2*K)) for j in range(1,K)]
E=edges(K)
def slot(s): return sum(s>e for e in E)
paint=[random.lognormvariate(0.3,1.1) for _ in range(20000)]
r1=[slot(s) for s in paint]                    # home all a
r2=[slot(1/s) for s in paint]                  # the same paint, home all b
r3=[slot(1/s) for s in [1/s for s in paint]]   # the mirrored paint, home all b
print('   same paint, opposite orientations: slots j and K-1-j everywhere:', all(a+b==K-1 for a,b in zip(r1,r2)))
print('   mirrored paint read the other way round gives the very same record:', r1==r3)
c1=[r1.count(j) for j in range(K)]; c2=[r2.count(j) for j in range(K)]
print('   counts per slot, home all a :', c1)
print('   counts per slot, home all b :', c2)
print('   so a record of one read fits either orientation, with the paint mirrored; only two reads compared tell which')
print()
print('4. Three members: the turns that keep the octant keep which way round a, b, c run; mirrors turn it round.')
def sense3(P): # sign of the determinant of three directions
    (a,b,c),(d_,e,f),(g,h,i)=P; v=a*(e*i-f*h)-b*(d_*i-f*g)+c*(d_*h-e*g); return (v>0)-(v<0)
base=[(1,0,0),(0,1,0),(0,0,1)]
for perm in itertools.permutations(range(3)):
    img=[tuple(v[k] for k in perm) for v in base]
    print('   members carried', ''.join('abc'[k] for k in perm), ': which way round', '+' if sense3(img)>0 else '-', '(a turn)' if sense3(img)>0 else '(a mirror)')
