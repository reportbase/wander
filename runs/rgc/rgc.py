# RGC: turns of space by their half-slopes, exact. Predictions in plans/rgc-plan.md.
from fractions import Fraction as F
import random
random.seed(1486)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sc(c,a): return tuple(c*x for x in a)
def mm(A,B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)) for i in range(3))
def T(A): return tuple(tuple(A[j][i] for j in range(3)) for i in range(3))
I=tuple(tuple(F(int(i==j)) for j in range(3)) for i in range(3))
def det(A): return (A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])-A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])+A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]))
def R(g):
    G=((0,-g[2],g[1]),(g[2],0,-g[0]),(-g[1],g[0],0)); G2=mm(G,G); c=F(2)/(1+dot(g,g))
    return tuple(tuple(I[i][j]+c*(G[i][j]+G2[i][j]) for j in range(3)) for i in range(3))
def app(A,v): return tuple(sum(A[i][k]*v[k] for k in range(3)) for i in range(3))
def tr(A): return A[0][0]+A[1][1]+A[2][2]
def comp(g1,g2): # R(g2)R(g1)
    d=1-dot(g1,g2); return sc(1/d, add(add(g1,g2),cross(g2,g1)))
def rq(): q=random.randint(1,9); return F(random.randint(-9,9),q)
def rg(): return (rq(),rq(),rq())
pairs=[(rg(),rg()) for _ in range(1000)]
# Q1, Q2
q1=all(mm(T(R(g)),R(g))==I and det(R(g))==1 for g,_ in pairs)
q2=all(app(R(g),g)==g and tr(R(g))==(3-dot(g,g))/(1+dot(g,g)) for g,_ in pairs)
# Q3 both signs
ok=other=skip=0
for g1,g2 in pairs:
    if dot(g1,g2)==1: skip+=1; continue
    P=mm(R(g2),R(g1))
    if P==R(comp(g1,g2)): ok+=1
    d=1-dot(g1,g2)
    if P==R(sc(1/d,add(add(g1,g2),cross(g1,g2)))): other+=1
print('Q1',q1,'Q2',q2); print('Q3 predicted sign holds',ok,'of',1000-skip,'; opposite sign holds',other)
# Q4 parallel
q4=True
for g1,_ in pairs[:300]:
    t=rq(); g2=sc(t,g1)
    if dot(g1,g2)==1: continue
    g=comp(g1,g2); n2=dot(g1,g1)
    # along axis: g = k g1 with k = (1+t)/(1-t n2); tangent addition of a=|g1|, b=t|g1|: (a+b)/(1-ab) = |g1|(1+t)/(1-t n2)
    k=(1+t)/(1-t*n2)
    q4 &= (g==sc(k,g1)) and cross(g1,g2)==(0,0,0)
print('Q4',q4)
# Q5
q5a=q5b=True
for g1,g2 in pairs:
    if dot(g1,g2)==1: continue
    diff=add(comp(g1,g2), sc(-1,comp(g2,g1))); d=1-dot(g1,g2)
    q5a &= diff==sc(2/d,cross(g2,g1))
    commute = mm(R(g2),R(g1))==mm(R(g1),R(g2))
    q5b &= commute==(cross(g1,g2)==(0,0,0))
# add some parallel pairs to exercise the commuting branch
for g1,_ in pairs[:50]:
    g2=sc(F(3,7),g1); q5b &= mm(R(g2),R(g1))==mm(R(g1),R(g2))
print('Q5 difference',q5a,'commute iff cross=0',q5b)
# Q6 horizon
def rank(A):
    M=[list(r) for r in A]; rk=0; rows=3
    for c in range(3):
        p=next((r for r in range(rk,3) if M[r][c]!=0),None)
        if p is None: continue
        M[rk],M[p]=M[p],M[rk]
        for r in range(3):
            if r!=rk and M[r][c]!=0:
                f=M[r][c]/M[rk][c]; M[r]=[a-f*b for a,b in zip(M[r],M[rk])]
        rk+=1
    return rk
q6=True; n6=0
for _ in range(200):
    g1=rg()
    if dot(g1,g1)==0: continue
    # choose g2 with g1.g2 = 1: g2 = g1/|g1|^2 + w with w perpendicular
    w=cross(g1,rg()); g2=add(sc(1/dot(g1,g1),g1),w)
    assert dot(g1,g2)==1
    P=mm(R(g2),R(g1)); n6+=1
    PI=tuple(tuple(P[i][j]+I[i][j] for j in range(3)) for i in range(3))
    q6 &= tr(P)==-1 and rank(PI)==1
print('Q6 half turn at g1.g2=1',q6,'over',n6, '; min trace over finite g is >-1:', all(tr(R(g))>-1 for g,_ in pairs))
# Q7
x=(F(1),F(0),F(0)); y=(F(0),F(1),F(0))
a=comp(x,y); b=comp(y,x)
print('Q7 x then y:',a,' y then x:',b,' |g|^2',dot(a,a),dot(b,b))
cos_axes=dot(a,b)/dot(a,a)  # both norms equal
print('   cos of angle between the two axes',cos_axes)
# Q8 loop
for eps in (F(1,100),F(1,1000)):
    worst=F(0)
    for g1,g2 in pairs[:200]:
        A=sc(eps,g1); B=sc(eps,g2)
        g=comp(comp(comp(A,B),sc(-1,A)),sc(-1,B))   # A, then B, then -A, then -B
        lead=sc(eps*eps,cross(g2,g1))
        err=max(abs(u-v) for u,v in zip(g,lead))
        scale=max(1,max(abs(u) for u in g1+g2))**3
        worst=max(worst, err/(eps**3*scale))
    print('Q8 eps',eps,' max |g - eps^2 (g2 x g1)| / (eps^3 * size^3):',float(worst))
