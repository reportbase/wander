"""A mixed third party, met two ways (R1839's §15 sentences). Exact, in fractions; quantum mechanics put in.
The pair's two ways leave the third party in U+ rho U+^ and U- rho U-^; a later read of it with answers P gives the pair
a contrast 2|tr(P U+ rho U-^)| in that half (not divided by the half's share), so E, the shares times the contrasts, is
the sum of the halves' |tr|. Two meetings with the same overlap a for a pure third party:
  plate: one way passes a half-wave plate, the other nothing (Schwindt, Kwiat and Englert's), U+^U- with no trace;
  turn:  one way turns the third party on, the other back by as much, about the axis square to the ring."""
from fractions import Fraction as F
import random
random.seed(5)
class C:
    def __init__(s,r,i=0): s.r=F(r); s.i=F(i)
    def __add__(s,o): return C(s.r+o.r,s.i+o.i)
    def __mul__(s,o): return C(s.r*o.r-s.i*o.i,s.r*o.i+s.i*o.r)
    def cj(s): return C(s.r,-s.i)
    def n2(s): return s.r*s.r+s.i*s.i
def mul(A,B): return [[A[i][0]*B[0][j]+A[i][1]*B[1][j] for j in (0,1)] for i in (0,1)]
def dag(A): return [[A[j][i].cj() for j in (0,1)] for i in (0,1)]
def tr(A): return A[0][0]+A[1][1]
def half(x,y,z,s=1): return [[C((1+s*z)/2),C(s*x/2,-s*y/2)],[C(s*x/2,s*y/2),C((1-s*z)/2)]]   # (1 + s r.sigma)/2
def rt(q):
    from math import isqrt
    n,d=isqrt(q.numerator),isqrt(q.denominator); assert n*n==q.numerator and d*d==q.denominator; return F(n,d)
I2=[[C(1),C(0)],[C(0),C(1)]]
n=0
for _ in range(400):
    t=F(random.randint(1,40),random.randint(41,90)); a=(1-t*t)/(1+t*t); D=2*t/(1+t*t); p=F(random.randint(0,20),20)
    u=1/(1+t*t)                                          # cos^2 of the half step, U = cos -+ sin (real turn): kept as a square
    # third party starts on the ring's midline, r = (0,0,p); the turn, written with the common factor u taken out
    rho=half(F(0),F(0),p); Tp=[[C(1),C(-t)],[C(t),C(1)]]; Tm=[[C(1),C(t)],[C(-t),C(1)]]
    turn=lambda P:(lambda z:C(z.r*u,z.i*u))(tr(mul(P,mul(Tp,mul(rho,dag(Tm))))))
    # the plate: start at one of the ring's two states, r = p(D,0,a); plate sigma_z takes it to p(-D,0,a)
    rh2=half(p*D,F(0),p*a); Z=[[C(1),C(0)],[C(0),C(-1)]]
    plate=lambda P:tr(mul(P,mul(I2,mul(rh2,dag(Z)))))
    for f,name in ((plate,'plate'),(turn,'turn')):
        un=rt(f(I2).n2()); mid=sum(rt(f(half(F(0),F(0),F(1),s)).n2()) for s in (1,-1))
        sq=[f(half(F(0),F(1),F(0),s)).n2() for s in (1,-1)]; assert sq[0]==sq[1]; sq=rt(4*sq[0])
        if name=='plate': assert (un,mid,sq)==(p*a,1,p)
        else: assert (un,mid,sq)==(a,max(a,p),1)
    # what is told at the corner slots: p D by either meeting
    X=half(F(1),F(0),F(0))
    w=[tr(mul(X,mul(U,mul(r,dag(U))))) for U,r in ((Tp,rho),(Tm,rho))]; assert abs(w[0].r-w[1].r)*u==p*D
    w=[tr(mul(X,mul(U,mul(rh2,dag(U))))) for U in (I2,Z)]; assert abs(w[0].r-w[1].r)==p*D
    n+=1
print(f"{n} third parties of purity p at overlap a, exact; both meetings tell p D at the corner slots")
print("met by a plate in one way:  unsorted p a, the midline gives back 1, the read square to the ring p")
print("turned on by one way and back by the other: unsorted a, the midline max(a, p), the read square to the ring 1")
print("pure, p = 1, the two agree: a, 1, 1")
