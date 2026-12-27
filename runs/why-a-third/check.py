"""Why should a third be possible? (plans/why-a-third.md). A pair's ring of places, joined by a third standing anywhere,
and its ratios named by joining and crossing alone. Fractions but for B and C. A few seconds."""
from fractions import Fraction as F
import random, math
random.seed(3)
def cross(u,v): return (u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
def norm(p):
    k=next(x for x in p if x); return tuple(x/k for x in p)
join=meet=lambda u,v:norm(cross(u,v))
det=lambda a,b,c:sum(x*y for x,y in zip(a,cross(b,c)))
rnd=lambda:tuple(F(random.randint(-9,9)) for _ in range(3))
def free(*L):                                                       # a place on none of the reads L
    while True:
        p=rnd()
        if any(p) and all(sum(x*y for x,y in zip(p,l)) for l in L): return p
def add(x,y,O,I):                                                   # x + y on the read OI, by joining and crossing alone
    l=join(O,I); Z=free(l); m=join(I,Z); W=free(l,m,join(O,Z)); n=join(W,O)     # m, a read through the place across
    A=meet(join(O,Z),join(I,W)); B=meet(join(x,Z),join(I,W)); C=meet(join(y,A),m); return meet(join(B,C),l)
def mult(x,y,O,U,I):                                                # x times y, U being named 1
    l=join(O,I); Z=free(l); W=free(l,join(O,Z),join(I,Z)); m=join(O,Z)
    A=meet(join(U,Z),join(O,W)); B=meet(join(x,Z),join(O,W)); k=join(I,Z)
    C=meet(join(y,A),k); return meet(join(B,C),l)
def tries(f):
    while True:
        try: return f()
        except StopIteration: pass                                  # two places drawn alike: draw again

# A. The places of a pair's ring gone round by a like step, t its slope. The third stands anywhere: any frame for the whole.
bad=n=0
for _ in range(300):
    while True:
        P=[rnd() for _ in range(3)]
        if det(*P): break
    t=F(random.randint(1,8),random.randint(9,17)); a,b=F(1),F(0); ring=[]
    for k in range(3): ring.append((a,b)); a,b=a-t*b,b+t*a          # home, one step, two steps
    at=lambda p:norm(tuple(p[0]*P[0][i]+p[1]*P[1][i] for i in range(3)))
    O,I,U=at((F(1),F(0))),at((F(0),F(1))),at((F(1),F(1)))
    x,y=at(ring[1]),at(ring[2])
    # two steps make y, so by the pair's own ring y(1 - x*x) = x + x, that is y = x + x + y*x*x
    r=tries(lambda:add(add(x,x,O,I),mult(y,mult(x,x,O,U,I),O,U,I),O,I)); n+=1; bad+=r!=y
print(f'A. a third put anywhere, ratios named by crossing: two steps are one step related with itself, {n} rings, {bad} against')

# B. One ring, eight like places to what lies across; three ways to name them. Does crossing give the names it is given?
def lem(K):                                                         # height a quarter round on over height now, pull as the cube
    h,v,dt=1.0,0.0,1e-4; H=[h]
    acc=lambda h:-h**3
    while h>0:
        def d(h,v): return v,acc(h)
        k1=d(h,v);k2=d(h+dt/2*k1[0],v+dt/2*k1[1]);k3=d(h+dt/2*k2[0],v+dt/2*k2[1]);k4=d(h+dt*k3[0],v+dt*k3[1])
        h+=dt/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); v+=dt/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); H.append(h)
    T=len(H)-1+H[-2]/(H[-2]-H[-1])-1
    f=lambda x:(lambda i,u:H[i]*(1-u)+H[min(i+1,len(H)-1)]*u)(int(x*T),x*T-int(x*T))
    return [f(1-j/K)/f(j/K) for j in range(1,K//2+1)]
names={'crossing':[math.tan(j*math.pi/16) for j in (1,2,3,4)],'the cubic swing':lem(8),'steps counted, j to 8 - j':[j/(8-j) for j in (1,2,3,4)]}
for k,s in names.items():
    r=[(s[i]+s[j])/(1-s[i]*s[j]) for i,j in ((0,0),(0,1),(0,2))]
    print(f'B. {k}: edges {[round(x,3) for x in s]}; named by relating the first with each {[round(x,3) for x in r]}')

# C. Counted steps do not come home: j/(8 - j) carried on to 16 steps; the ratio by crossing does.
print('C. at 16 steps, home again: by crossing',round(math.tan(math.pi),3),', by steps counted',16/(8-16))
