"""Can one sentence stand for what is put in for the read? (plans/one-sentence.md). Exact, a few seconds.
How much of place p there is at place q is told by (p.q)^2 against |p|^2 |q|^2: all of it at p, none at what lies across."""
from fractions import Fraction as F
from math import isqrt
import random
t=random.Random(3); r=lambda n:[t.randint(-6,6) for _ in range(n)]
dot=lambda p,q:sum(x*y for x,y in zip(p,q)); much=lambda p,q:F(dot(p,q)**2,dot(p,p)*dot(q,q))
def same(p,q): return all(p[i]*q[j]==p[j]*q[i] for i in range(len(p)) for j in range(i))
def mirror(c,x): d=dot(c,c); return [F(2*dot(c,x)*ci,d)-xi for ci,xi in zip(c,x)]          # half a turn about c
cross=lambda p,q:[p[1]*q[2]-p[2]*q[1],p[2]*q[0]-p[0]*q[2],p[0]*q[1]-p[1]*q[0]]

# A. How much, with nothing added, taken by itself: amounts a : b, neither negative. Its moves are a -> ka, b -> lb.
n=ends=0
for _ in range(20000):
    k,l=t.randint(1,99),t.randint(1,99); n+=1; ends+=same([k,0],[1,0]) and same([0,l],[0,1])
print(f'A. how much, and no more: of {n} moves, {ends} leave all a and all b where they are, so no other place can be home')

# B. Every place alike, taken by itself: amplitudes. b's phase turned: how much of a and of b as it was, the way another.
m=lambda u,v:(u[0]*v[0]-u[1]*v[1],u[0]*v[1]+u[1]*v[0]); s2=lambda u:u[0]**2+u[1]**2
n=added=0
while n<20000:
    a,b=(t.randint(-9,9),t.randint(-9,9)),(t.randint(-9,9),t.randint(-9,9))
    if a==(0,0) or b==(0,0): continue
    n+=1; c=m(b,(3,4)); added+=s2(c)==25*s2(b) and m(a,c)!=m((5*a[0],5*a[1]),b)
print(f'B. places alike, and no more: of {n} ways to stand, {added} have another with as much of a and of b')

# C. Any count of members: moves that keep how much there is of each place at each.
for k in(2,3,4,5):
    n=kept=0
    while n<1500:
        c,d,p,q=(r(k) for _ in range(4))
        if not all(map(any,(c,d,p,q))): continue
        g=lambda x:mirror(c,mirror(d,x)); n+=1; kept+=much(g(p),g(q))==much(p,q)
    print(f'C. {k} members: {kept} of {n} moves keep how much there is of the one place at the other')

# D. Three members: a move keeping how much, that keeps every place of the straight read through p and q and takes
#    each place off it to another. So a read through p and q, the only one, has to be the straight one.
n=on=off=turn=0
while n<3000:
    p,q,x=r(3),r(3),r(3); c=cross(p,q)
    if not any(c) or not dot(c,x) or same(c,x): continue
    n+=1; y=[2*i-3*j for i,j in zip(p,q)]; on+=all(same(mirror(c,z),z) for z in(p,q,y)); off+=not same(mirror(c,x),x)
    e=cross(p,x); g=lambda z:mirror(e,mirror(c,z)); turn+=same(g(p),p) and much(p,g(q))==much(p,q) and (same(g(q),q)==(dot(e,q)==0 or same(e,q)))
print(f'D. three members: of {n}, {on} keep the places of the straight read, {off} move the place off it; two such, one after')
print(f'   the other, turn about p in {turn}')

# E. Gaps. By fractions alone home cannot be carried to every place: 1 : 1 has norm 2, and that needs its root.
sq=lambda n:isqrt(n)**2==n; w=[(a,b) for a in range(1,41) for b in range(1,41)]
print(f'E. fractions: of {len(w)} ways a : b, home can be carried to {sum(sq(a*a+b*b) for a,b in w)}, those whose norm is a square')
