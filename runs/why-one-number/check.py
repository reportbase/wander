"""Why one number should tell how a and b stand (plans/why-one-number.md). Exact, a few seconds."""
from fractions import Fraction as F
from math import isqrt
import random
t=random.Random(5)

# A. Where two numbers tell it: amplitudes, a pair of whole complex numbers (x + iy as a pair), up to a common factor.
mul=lambda u,v:(u[0]*v[0]-u[1]*v[1],u[0]*v[1]+u[1]*v[0]); size=lambda u:u[0]**2+u[1]**2
same=lambda p,q:mul(p[0],q[1])==mul(p[1],q[0])                       # one way to stand: b/a the same
n=moved=home=kept=0
for _ in range(20000):
    a,b=[(t.randint(-9,9),t.randint(-9,9)) for _ in 'ab']
    if a==(0,0) or b==(0,0): continue
    n+=1; w=[(a,b)]
    for _ in range(4): w.append((w[-1][0],mul(w[-1][1],(0,1))))       # b goes a quarter round its phase, a as it was
    kept+=all(size(p[0])==size(a) and size(p[1])==size(b) for p in w)
    moved+=not any(same(w[i],w[j]) for i in range(4) for j in range(i)); home+=same(w[0],w[4])
print(f'A. two numbers: of {n} ways, a turn of the phase keeps how much of a and of b in {kept}, goes through 4 different')
print(f'   ways in {moved}, and is home after 4 goes in {home}: so none of the 4 has more of b to a than another')

# B. One number, one side of home: a move that keeps home, what lies across and which has more is s -> f(s), f rising.
back=n=0
for _ in range(20000):
    k,c=F(t.randint(1,40),t.randint(1,40)),F(t.randint(0,20),t.randint(1,20)); s=s0=F(t.randint(1,40),t.randint(1,40))
    f=lambda s:k*s*(s+c)/(s+1) if c<1 else k*s                      # rising from 0 without end, for 0 <= c < 1 and for c = 1
    if f(s)==s: continue
    n+=1
    for _ in range(5):
        s=f(s)
        if s==s0: back+=1; break
print(f'B. one number: {n} such moves that move a place, {back} bring it home within 5 goes (none ever can: more stays more)')

# C. Two ways to stand on one ring are told apart by halvings, K = 2, 4, 8, ...: which half, then the turn doubled.
def bits(a,b,n):
    out=[]
    for _ in range(n):
        if b<0 or b==0 and a<0: a,b=-a,-b
        out.append(int(a<=0)); a,b=a*a-b*b,2*a*b
    return out
n=0; worst=0
while n<3000:
    p,q=[(t.randint(-40,40),t.randint(0,40)) for _ in 'pq']
    if p==(0,0) or q==(0,0) or p[0]*q[1]==p[1]*q[0]: continue
    n+=1; u,v=bits(*p,14),bits(*q,14); worst=max(worst,next(i for i in range(14) if u[i]!=v[i])+1)
print(f'C. {n} pairs of different ways with parts up to 40: all told apart, by K = 2^{worst} at the latest')

# D. Gaps: the fractions have the nexus, and no place half way to it (2s/(1 - s^2) = 1, so s^2 + 2s = 1).
d=2*2+4; print(f'D. half way to the nexus takes the root of {d}, a whole number\'s square: {isqrt(d)**2==d}; so at K = 4 the fractions have a gap')
