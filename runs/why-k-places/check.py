"""Why does every read have its K places? (plans/why-k-places.md). A place is a line (a, b, c) up to a factor. Seconds."""
from fractions import Fraction as F
from itertools import product
import random
import numpy as np
random.seed(1); R=np.random.default_rng(1)
mul=lambda A,B:[[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
app=lambda A,v:[sum(A[i][k]*v[k] for k in range(3)) for i in range(3)]
T=lambda A:[list(r) for r in zip(*A)]
cross=lambda u,v:[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]]
same=lambda u,v:not any(cross(u,v))
def turn():                                                         # a turn in fractions, from four whole numbers
    while True:
        w,x,y,z=[random.randint(-6,6) for _ in range(4)]; n=w*w+x*x+y*y+z*z
        if n: break
    return [[F(w*w+x*x-y*y-z*z,n),F(2*(x*y-w*z),n),F(2*(x*z+w*y),n)],[F(2*(x*y+w*z),n),F(w*w-x*x+y*y-z*z,n),F(2*(y*z-w*x),n)],
            [F(2*(x*z-w*y),n),F(2*(y*z+w*x),n),F(w*w-x*x-y*y+z*z,n)]]

# A. The turns: which places of a read stay put under every turn that keeps the read and its home? The turns that do are four.
bad=n=0
for _ in range(400):
    Q=turn(); h=app(Q,[1,0,0]); q=app(Q,[0,1,0])                    # a home, and the place a quarter turn along the read
    keep=[mul(mul(Q,[[s[i] if i==j else 0 for j in range(3)] for i in range(3)]),T(Q)) for s in product((1,-1),repeat=3) if s[0]*s[1]*s[2]==1]
    for _ in range(20):
        u,v=random.randint(-9,9),random.randint(-9,9)
        if (u,v)==(0,0): continue
        p=[u*h[i]+v*q[i] for i in range(3)]; put=all(same(app(M,p),p) for M in keep); n+=1
        bad+=put!=(same(p,h) or same(p,q))
print(f'A. by the turns home marks one other place on its read, the place across: {n} places tried, {bad} against')

# B. Every move that takes reads to reads: one keeps home and the read and takes any other place of it to any other.
bad=0
for _ in range(2000):
    s,t=F(random.randint(-20,20),random.randint(1,9)),F(random.randint(-20,20),random.randint(1,9))
    M=[[1,t-s,0],[0,1,0],[0,0,1]]                                   # home (1,0,0); (s,1,0) goes to (t,1,0)
    bad+=not(same(app(M,[1,0,0]),[1,0,0]) and same(app(M,[s,1,0]),[t,1,0]) and app(M,[s,1,0])[2]==0)
print(f'B. by all the moves home marks no other place on its read: 2000 tried, {bad} against')

# C. K places for every K: on a read through any two places, a turn whose K-th step is the place across and 2K-th is home.
bad=0
for K in range(2,41):
    u,v=R.normal(size=(2,3)); u/=np.linalg.norm(u); w=np.cross(u,v); w/=np.linalg.norm(w); x=np.cross(w,u)
    c,s=np.cos(np.pi/2/K),np.sin(np.pi/2/K); X=np.array([[0,-w[2],w[1]],[w[2],0,-w[0]],[-w[1],w[0],0]]); M=np.eye(3)+s*X+(1-c)*X@X
    p=np.linalg.matrix_power(M,K)@u; bad+=np.linalg.norm(np.cross(p,x))>1e-9 or np.linalg.norm(np.cross(np.linalg.matrix_power(M,2*K)@u,u))>1e-9
print(f'C. K from 2 to 40, a read through two places drawn: K steps to the place across and 2K home, {bad} against')

# D. A weight and a move that stretches without end. Moves g to the n, 100,000 places by the even weight: the share left away from a read and a place.
P=R.normal(size=(100000,3)); P/=np.linalg.norm(P,axis=1)[:,None]
for name,g in (('a turn',np.array([[.6,-.8,0],[.8,.6,0],[0,0,1.]])),('a stretch',np.diag([1.2,1,1/1.2])),('a shear',np.array([[1,.3,0],[0,1,.3],[0,0,1.]]))):
    out=[]
    for m in (0,10,40,160):
        q=P@np.linalg.matrix_power(g,m).T; q/=np.linalg.norm(q,axis=1)[:,None]; out.append(round(float((np.abs(q[:,0])<.9).mean()),3))
    print(f'D. {name}: the share of the weight not near one place, after 0, 10, 40, 160 goes: {out}')
