# Where can a read's orientation come from? Exact, over every way of carrying the members onto each other.
import itertools, random
from fractions import Fraction as F
def det(M):
    n=len(M)
    if n==1: return M[0][0]
    return sum((-1)**j*M[0][j]*det([r[:j]+r[j+1:] for r in M[1:]]) for j in range(n))
def signed_perms(n):
    for p in itertools.permutations(range(n)):
        for s in itertools.product((1,-1),repeat=n):
            yield [[s[i] if p[i]==j else 0 for j in range(n)] for i in range(n)]
print('1. Inside n members, a pair\'s orientation is set by the members outside it, against the whole\'s handedness.')
print('   For every turn or mirror of the members (signed permutations), the sense the pair (a, b) is carried to,')
print('   times the sense of the members outside it, equals the sense of the whole.')
for n in (3,4,5):
    ok=tot=0
    for M in signed_perms(n):
        # images of the members; the pair is members 0 and 1, the rest 2..n-1
        img=[[M[i][j] for i in range(n)] for j in range(n)]          # column j = image of member j
        whole=det([[img[j][i] for j in range(n)] for i in range(n)])
        # where do the pair's images lie? split coordinates by the pair's own plane after the map
        rows=sorted({i for j in (0,1) for i in range(n) if img[j][i]!=0})
        rest=[i for i in range(n) if i not in rows]
        pair=det([[img[j][i] for j in (0,1)] for i in rows])
        outside=det([[img[j][i] for j in range(2,n)] for i in rest]) if n>2 else 1
        # sign of the coordinate shuffle that puts the pair's coordinates first
        perm=rows+rest; shuffle=det([[1 if perm[i]==j else 0 for j in range(n)] for i in range(n)])
        tot+=1; ok+= pair*outside*shuffle==whole
    print(f'   n = {n}: {ok} of {tot}')
print('   So with three members the axis carries which way the pair runs (R1738), and the whole\'s handedness is the')
print('   one thing left; it is kept by every turn and turned round by every mirror, as the pair\'s is by itself (R1769).')
print()
print('2. Between two reads only same or opposite is a fact, and only where they share paint.')
random.seed(2)
K=8
import math
E=[math.tan(j*math.pi/(2*K)) for j in range(1,K)]
slot=lambda s: sum(s>e for e in E)
shared=[random.lognormvariate(0.2,1.0) for _ in range(5000)]
r1=[slot(s) for s in shared]
r2_same=[slot(s) for s in shared]; r2_opp=[slot(1/s) for s in shared]
print('   one paint, read twice: same orientations give equal slots:', r1==r2_same,
      '| opposite give j and K-1-j:', all(a+b==K-1 for a,b in zip(r1,r2_opp)))
p1=[random.lognormvariate(0.2,1.0) for _ in range(5000)]; p2=[random.lognormvariate(0.2,1.0) for _ in range(5000)]
A=[slot(s) for s in p1]; B_same=[slot(s) for s in p2]; B_opp_mirrored=[slot(1/s) for s in [1/s for s in p2]]
print('   two paints, nothing shared: the second read the other way round, its paint mirrored, leaves the same pair of records:',
      (A,B_same)==(A,B_opp_mirrored))
print('   so with no paint in common nothing tells whether the two reads face the same way')
