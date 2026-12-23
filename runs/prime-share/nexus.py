# Why the nexus is the eighth turn. Exact, in whole numbers and fractions; the stage's weight in floats.
import math
from fractions import Fraction as F
from math import isqrt
def rel(p,q): (a,b),(c,d)=p,q; return (a*c-b*d, a*d+b*c)
NEX=(1,1); H=(0,1); HOME=(1,0)
print('1. On the line the nexus is the eighth turn, at the price of a length:')
x=HOME; seq=[]
for k in range(9): seq.append(x); x=rel(x,NEX)
print('   home related to the nexus again and again:', seq)
print('   twice is the horizon at length 2, four times home turned round at 4, eight times home at 16')
r=range(-30,31)
print('   a whole-number relation that squares to the horizon at length 1:',
      [(a,b) for a in r for b in r if rel((a,b),(a,b))==H] or 'none (it would need a = b = 1/√2)')
print('   so the nexus is the eighth turn with length 2 (a² + b² = 2), and every relation of length 2,',
      sorted({rel(u,u) for u in [(1,1),(1,-1),(-1,1),(-1,-1)]}), 'squares to the horizon either way round at 2')
print('   2 is the nexus twice, turned back a quarter:', rel(rel(NEX,NEX),(0,-1)),
      '; and the nexus mirrored is the nexus turned back a quarter:', rel(NEX,(0,-1)), '= (1, −1)')
print()
print('2. On shares the sense is forgotten, so the nexus is a quarter of the shares\' round, s -> (s + 1)/(1 − s):')
INF='∞'
def nx(s):
    if s==INF: return F(-1)
    if s==1: return INF
    return (s+1)/(1-s)
s=F(0); orb=[]
for k in range(5): orb.append(str(s)); s=nx(s)
print('   from home:', ' -> '.join(orb), ': the four exact points are its round, home, the nexus, the horizon, the')
print('   nexus mirrored')
print()
print('3. The stage is the quarter turn from home to the horizon, and the nexus is its middle:')
W=lambda s: 2/math.pi*math.atan(s)                    # the stage's weight below s (the half-Cauchy)
print(f'   weight below the nexus: {W(1):.15f}')
import random; random.seed(7)
mx=0
for _ in range(10000):
    s=random.random()                                 # shares below the nexus
    t=float(nx(F(s).limit_denominator(10**12)))
    mx=max(mx,abs(W(t)-W(s)-0.5))
print(f'   relating any share below the nexus by the nexus moves it on by half the stage\'s weight: largest miss {mx:.1e}')
print()
print('4. At a prime the nexus is 1 + x, x the quarter turn, and (1 + x)·(1 + x) = 2x: the eighth turn at length 2.')
print('   Its length comes out at p exactly when 2 is a square there; a true eighth turn needs 8 | p − 1:')
N=10**5
sv=bytearray([1])*(N+1); sv[0]=sv[1]=0
for i in range(2,isqrt(N)+1):
    if sv[i]: sv[i*i::i]=bytearray(len(sv[i*i::i]))
odd=[p for p in range(3,N+1) if sv[p]]
def qt(p):
    for g in range(2,p):
        if pow(g,(p-1)//2,p)==p-1: return pow(g,(p-1)//4,p)
ok=all((1+qt(p))**2%p==2*qt(p)%p for p in odd if p%4==1)
print(f'   (1 + x)² = 2x at every prime 4k + 1 below 10^5: {ok}')
sq2=lambda p: pow(2,(p-1)//2,p)==1
e8=lambda p: any(pow(g,(p-1)//8,p)**4%p==p-1 for g in range(2,min(p,60))) if (p-1)%8==0 else False
a=sum(sq2(p)==(p%8 in (1,7)) for p in odd)
b=sum(e8(p)==(p%8==1) for p in odd if p<20000)
print(f'   2 a square at p  ⇔  p = 8k ± 1: {a} of {len(odd)} odd primes below 10^5')
print(f'   a turning of order 8 at p  ⇔  p = 8k + 1: {b} of {sum(1 for p in odd if p<20000)} odd primes below 20,000')
for p in (7,17,41,5,13):
    print(f'     {p:2d} = 8k {"+" if p%8<4 else "−"} {min(p%8,8-p%8)}: 2 a square {sq2(p)}, an eighth turn {(p-1)%8==0}')
