from fractions import Fraction as F
from itertools import product
def turn(p,q): return (p[0]*q[0]-p[1]*q[1], p[0]*q[1]+p[1]*q[0])
def back(p):            # quarter turns off until a>0,b>=0 (all b = all a, the join)
    n=0
    while not (p[0]>0 and p[1]>=0):
        p=(p[1],-p[0]); n+=1
        assert n<5
    return F(p[1],p[0]),n
P=[(a,b) for a in range(1,8) for b in range(0,12)]
ok=bad=0
for p,q in product(P,P):
    s,t=F(p[1],p[0]),F(q[1],q[0]); r=turn(p,q); u,n=back(r)
    if s*t==1: c=(u==0 and n==1)
    else:
        w=(s+t)/(1-s*t); c=(u==(w if w>=0 else -1/w)) and n==(1 if s*t>=1 else 0)
    ok+=c; bad+=not c
print('read back by -1/w, one crossing exactly when st>=1:',ok,'wrong',bad)
R=[(1,0),(1,2),(1,1),(3,1),(2,5),(1,7)]
b=0
for p,q,r in product(P,P,R):
    a1,n1=back(turn(p,q)); x,n2=back(turn((a1.denominator,a1.numerator),r))
    a2,m1=back(turn(q,r)); y,m2=back(turn(p,(a2.denominator,a2.numerator)))
    b+= (x,n1+n2)!=(y,m1+m2)
print('grouping does not matter, wrong',b)
for s in (F(1,2),F(-2),F(3)):
    w=2*s/(1-s*s); print(s,'+itself =',w,'-> read back',w if w>=0 else -1/w)
b=0
for a,c in P:
    s=F(c,a)
    if s>1: w=2*s/(1-s*s); b+= -1/w!=(s-1/s)/2
print('far half: read back = half(s-1/s), wrong',b)
