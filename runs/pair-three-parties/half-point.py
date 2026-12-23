# Three parties: does the primes' half point follow from the premises? Exact, in fractions.
from fractions import Fraction as F
from math import isqrt, floor
import random, itertools
h=F(1,2)
def qm(p,q):   # quadruple (a; v) composed by Rodrigues/Hamilton
    a1,b1,c1,d1=p; a2,b2,c2,d2=q
    return (a1*a2-b1*b2-c1*c2-d1*d2, a1*b2+b1*a2+c1*d2-d1*c2, a1*c2-b1*d2+c1*a2+d1*b2, a1*d2+b1*c2-c1*b2+d1*a2)
def conj(q): return (q[0],-q[1],-q[2],-q[3])
def N(q): return sum(x*x for x in q)
def f(q): return '('+', '.join(str(F(x)) for x in q)+')'
def rot(q,v): r=qm(qm(q,(0,)+v),conj(q)); return tuple(x/N(q) for x in r[1:])
print('1. The turn that renames the parties a → b → c, with no length changed, is the quadruple (½; ½, ½, ½):')
R=(h,h,h,h)
print('   it carries a\'s leg', f((1,0,0)), 'to', f(rot(R,(1,0,0))), ', b\'s to', f(rot(R,(0,1,0))), ', c\'s to', f(rot(R,(0,0,1))))
p=(1,0,0,0); pw=[]
for k in range(1,7): p=qm(p,R); pw.append(p)
print('   its length', N(R), '; composed with itself 3 times', f(pw[2]), '(home turned round), 6 times', f(pw[5]), '(home)')
print('   In whole parts the nearest is (1; 1, 1, 1), all four alike, the three-party nexus: it renames the same way,')
print('   a\'s leg to', f(rot((F(1),F(1),F(1),F(1)),(1,0,0))), ', but at length', N((1,1,1,1)), '= 2·2. The two-party nexus (1, 1) is at length 2,')
print('   but there the renaming a ↔ b is a mirror, not a turn (§5), so nothing asks it to have length 1.')
print()
print('2. Euclid. A relation divides another leaving a shorter remainder when every point lies within length < 1')
print('   of a whole one. The farthest point from the whole relations:')
print('   two parties (½, ½): length', h*h+h*h, '< 1;  four parts (½, ½, ½, ½): length', 4*h*h, ', not < 1')
random.seed(1)
def nearest(x,half):
    c=[]
    a=tuple(F(round(t)) for t in x); c.append(a)
    if half:
        b=tuple(F(floor(t))+h for t in x); c.append(b)
    return min(c,key=lambda q:N(tuple(s-t for s,t in zip(x,q))))
def euclid(alpha,beta,half):
    nb=N(beta); x=tuple(t/nb for t in qm(alpha,conj(beta)))
    q=nearest(x,half); r=tuple(s-t for s,t in zip(alpha,qm(q,beta)))
    return N(r)<nb
def rnd(half,M=12):
    if half and random.random()<0.5: return tuple(F(random.randint(-M,M))+h for _ in range(4))
    return tuple(F(random.randint(-M,M)) for _ in range(4))
T=20000
g2=sum(1 for _ in range(T) if not euclid((F(random.randint(-30,30)),F(random.randint(-30,30)),0,0),(F(random.randint(1,12)),F(random.randint(-12,12)),0,0),False))
lw=0; hw=0
for _ in range(T):
    a,b=rnd(False),rnd(False)
    if N(b)==0: continue
    lw+=not euclid(a,b,False)
for _ in range(T):
    a,b=rnd(True),rnd(True)
    if N(b)==0: continue
    hw+=not euclid(a,b,True)
print(f'   {T} random divisions each: two parties fail {g2}; whole quadruples fail {lw}; with the half points {hw}')
print('   (whole quadruples fail only where the quotient falls exactly on a half point, so rarely at random, but never')
print('   with the half points)')
print('   the plainest failure: (1; 1, 1, 1) by 2 is the half point, at length 1 from every whole quadruple:',
      not euclid((F(1),F(1),F(1),F(1)),(F(2),F(0),F(0),F(0)),False))
print()
print('3. The turns about the renaming axis, a + b·u with u = (0; 1, 1, 1), u·u =', f(qm((0,1,1,1),(0,1,1,1))))
print('   In whole parts 4 = 2·2 = (1 + u)(1 − u):', f(qm((1,1,1,1),(1,-1,-1,-1))), '; 2 and 1 ± u have length 4 and nothing')
two=[(a,b) for a in range(-3,4) for b in range(-3,4) if a*a+3*b*b==2]
print('   of length 2 divides them (a² + 3b² = 2 has', len(two), 'solutions), and the only lengths-1 turns are ±1: two factorings.')
print('   With the half points, (1 + u)/2 is the renaming turn itself, length 1, so 1 + u = 2 · (½; ½, ½, ½): one factoring:',
      qm((F(2),0,0,0),R)==(1,1,1,1))
print('   and these turns, with the half points, hold the sixth turn: (½; ½, ½, ½) composed with itself 6 times is home.')
print()
def primes(n):
    s=bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,isqrt(n)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
print('4. Every prime is a length here, and splits into p + 1 turns up to the turns of length 1:')
U=[q for q in itertools.product(range(-1,2),repeat=4) if N(q)==1]
UH=U+[tuple(F(s,2) for s in t) for t in itertools.product((1,-1),repeat=4)]
print(f'   turns of length 1: {len(U)} whole, {len(UH)} with the half points')
bad=0; P=[p for p in primes(200) if p>2]
for p in P:
    r=isqrt(p)
    nw=sum(1 for q in itertools.product(range(-r,r+1),repeat=4) if N(q)==p)
    nh=nw+sum(1 for q in itertools.product(range(-r-1,r+1),repeat=4) if sum((2*x+1)**2 for x in q)==4*p)
    if nw!=8*(p+1) or nh!=24*(p+1): bad+=1
print(f'   all {len(P)} odd primes below 200: {8}(p + 1) whole and 24(p + 1) with the half points (Jacobi), exceptions {bad}')
print('   so 3, 7, 11, which on the line came from no relation, are lengths of turns here: 3 = (1; 1, 1, 0) and its kin.')
print()
print('5. So three parties answer both of 3\'s questions (R1789): the quarter turn about a leg, the sixth turn about the')
print('   renaming axis. p is a length of a turn about the axis (x² + xy + y² = p) exactly when 3 divides p − 1 or p = 3,')
Q=primes(100000); bad=0
for p in Q:
    if p<5: continue
    r=isqrt(4*p//3)+1
    ok=any(x*x+x*y+y*y==p for x in range(0,r+1) for y in range(x, r+1)) if p<2000 else None
    if ok is not None and ok!=((p-1)%3==0): bad+=1
print(f'   checked for every prime 5 … 1,999 by search: exceptions {bad}; 3 is a square at p exactly when the two turns')
b2=sum(1 for p in Q if p>3 and (pow(3,(p-1)//2,p)==1)!=(((p-1)%4==0)==((p-1)%3==0)))
print(f'   are both at p or neither (all {len([p for p in Q if p>3])} primes 5 … 99,991, exceptions {b2})')
