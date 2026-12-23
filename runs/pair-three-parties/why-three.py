# Why three parties. Exact.
from fractions import Fraction as F
from itertools import permutations
import random
random.seed(1)
def det(M):
    n=len(M); M=[[F(x) for x in r] for r in M]; d=F(1)
    for c in range(n):
        p=next((r for r in range(c,n) if M[r][c]!=0),None)
        if p is None: return F(0)
        if p!=c: M[c],M[p]=M[p],M[c]; d=-d
        d*=M[c][c]
        for r in range(c+1,n):
            f=M[r][c]/M[c][c]; M[r]=[a-f*b for a,b in zip(M[r],M[c])]
    return d
print('1. Renaming the parties a → b → … → a, as a table on their legs: a turn when it keeps the sense (det +1),')
print('   a mirror when it reverses it (det −1):')
ren={}
for n in range(2,10):
    M=[[1 if j==(i+1)%n else 0 for j in range(n)] for i in range(n)]
    ren[n]=det(M)
    print(f'   {n} parties: det {int(ren[n]):+d}, {"a turn" if ren[n]==1 else "a mirror"}')
print('   A turn exactly when the count is odd: the renaming is a turn at 3, 5, 7, 9 and a mirror at 2, 4, 6, 8.')
print()
print('2. Are the turns themselves relations, a sphere that composes keeping length as the line\'s relations do?')
print('   The relations that compose keeping length come in 1, 2, 4, 8 parts (R1792), so their spheres of length 1 have')
print('   0, 1, 3, 7 free directions, and the one of 7 does not bracket freely (R1792), so it composes as no turns do.')
print('   The turns of n parties have n(n − 1)/2 free directions:')
sph={0,1,3}
for n in range(2,10):
    k=n*(n-1)//2
    print(f'   {n} parties: {k:2d}{"   = a composing sphere" if k in sph else ""}')
print('   So the turns are relations at 2 and 3 parties only.')
def qm(p,q):
    a1,b1,c1,d1=p; a2,b2,c2,d2=q
    return (a1*a2-b1*b2-c1*c2-d1*d2, a1*b2+b1*a2+c1*d2-d1*c2, a1*c2-b1*d2+c1*a2+d1*b2, a1*d2+b1*c2-c1*b2+d1*a2)
def rot(q):
    a,b,c,d=q; n=a*a+b*b+c*c+d*d
    return [[F(a*a+b*b-c*c-d*d,n),F(2*(b*c-a*d),n),F(2*(b*d+a*c),n)],
            [F(2*(b*c+a*d),n),F(a*a-b*b+c*c-d*d,n),F(2*(c*d-a*b),n)],
            [F(2*(b*d-a*c),n),F(2*(c*d+a*b),n),F(a*a-b*b-c*c+d*d,n)]]
def mm(A,B): return [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
ok=True
for _ in range(500):
    p=tuple(random.randint(-6,6) for _ in range(4)); q=tuple(random.randint(-6,6) for _ in range(4))
    if not any(p) or not any(q): continue
    R=rot(p)
    if rot(qm(p,q))!=mm(rot(p),rot(q)) or det(R)!=1 or mm(R,[list(r) for r in zip(*R)])!=[[1,0,0],[0,1,0],[0,0,1]]: ok=False
print(f'   At 3 the check: a quadruple read as a turn of the three legs is a turn (det 1, lengths kept), and composing')
print(f'   quadruples composes the turns, on 500 random whole quadruples: {ok}')
print()
print('3. Both at once:')
for n in range(2,10):
    a=ren[n]==1; b=n*(n-1)//2 in sph
    print(f'   {n} parties: renaming a turn {"yes" if a else "no "}, turns are relations {"yes" if b else "no "}{"   ← both" if a and b else ""}')
print('   Three alone has both: the renaming is a turn, and the turn is a relation, so it can have length 1 (R1791).')
print('   At 2 the renaming is a mirror; at 5, 7, 9 it is a turn but the turns are not relations, and at 7 the parties\'')
print('   own composition holds the renaming as a symmetry and not a relation (R1793).')
print()
print('4. What three parties\' turns keep that the parties\' legs do not: the renaming three times brings every leg home and')
R=(F(1,2),)*4; p=(1,0,0,0); seq=[]
for k in range(6): p=qm(p,R); seq.append(p)
print('   the relation turned round:', tuple(str(x) for x in seq[2]), '; six times, home:', tuple(str(x) for x in seq[5]))
print('   The same for the half turn about a leg, (0; 1, 0, 0), twice:', qm((0,1,0,0),(0,1,0,0)), '— a full round is the relation')
print('   turned round, two rounds bring it home. On the line, (a, b) and (−a, −b) are one share (§5): the same sign,')
print('   which a turn keeps and a read does not see.')
