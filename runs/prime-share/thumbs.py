# Which thumbs give exact points. Exact, in fractions.
from fractions import Fraction as F
from math import gcd, isqrt
INF='∞'
def comp(s,u,T):                                  # relating with a thumb t, T = t²: (s + u)/(1 − T s u)
    if s==INF and u==INF: return F(0)
    if s==INF: return INF if u==0 else F(-1)/(T*u)
    if u==INF: return comp(u,s,T)
    d=1-T*s*u
    return INF if d==0 else (s+u)/d
def steps(s,T,nmax=30):
    x=s
    for n in range(1,nmax+1):
        if x==0: return n
        x=comp(x,s,T)
    return None
R=40
shares=[INF]+sorted({F(b,a) for a in range(1,R+1) for b in range(-R,R+1)})
def sqfree(T):
    n=T.numerator*T.denominator; f=1; k=2
    while k*k<=n:
        while n%(k*k)==0: n//=k*k
        k+=1
    return n
def show(s): return s if s==INF else str(s)
print(f'1. Every share b/a with a, |b| up to {R} ({len(shares)} with the horizon), related by itself up to 30 times,')
print('   under thumbs t² = T; the shares that come home, with their steps:')
Ts=[F(1),F(2),F(3),F(4),F(5),F(6),F(7),F(12),F(27),F(1,3),F(1,4),F(4,3),F(3,4),F(1,12),F(2,3),F(9,4)]
rows=[]
for T in Ts:
    ex={show(s):steps(s,T) for s in shares if steps(s,T)}
    rows.append((T,len(ex),sqfree(T)))
    print(f'   T = {str(T):5s} (square class {sqfree(T)}): {len(ex)} exact points', {k:v for k,v in ex.items()})
print()
print('2. The count is set by T\'s square class alone: 4 when T is a square, 6 when T is 3 times a square, else 2.')
allT=sorted({F(p,q) for p in range(1,31) for q in range(1,13)})
sh2=[INF]+sorted({F(b,a) for a in range(1,25) for b in range(-24,25)})
bad=[]
for T in allT:
    c=sum(1 for s in sh2 if steps(s,T,12))
    want=4 if sqfree(T)==1 else (6 if sqfree(T)==3 else 2)
    if c!=want: bad.append((T,c))
print(f'   thumbs T = p/q, p ≤ 30, q ≤ 12 ({len(allT)} of them), shares with a, |b| up to 24: exceptions {bad or "none"}')
st=sorted({steps(s,T,12) for T in allT for s in sh2 if steps(s,T,12)})
print(f'   the steps to home that occur, over all of them: {st}')
print('   on shares, k steps home is a relation turned by 1/(2k) of a turn: 2 the quarter turn, 3 the sixth, 4 the eighth,')
print('   6 the twelfth; no thumb gives a turn of any other order')
print()
print('3. Naming a as b and b as a turns a thumb t into 1/t (R1761). The count is the same for t and 1/t, since T and 1/T')
print('   share a square class; the one thumb the naming leaves where it is, t = 1/t, is t = 1:')
print('   ', [(str(T), str(1/T), sqfree(T)==sqfree(1/T)) for T in (F(3),F(4),F(2),F(12))], '; t = 1/t only at t = 1')
print('   so the six-point stages come in pairs the naming swaps, √3 and 1/√3, and the four-point stage of t = 1 is the')
print('   only stage, of any count, that the naming leaves alone. With t² = 4 there are four exact points as well, at')
print('   ±1/2, but t = 2 is moved to 1/2 by the naming')
