"""Do reads out of any two homes cross in one place, near reads near by? (plans/crossing-homes.md). A few seconds."""
from fractions import Fraction as F
import random, math
t=random.Random(7); r=lambda n=12:F(t.randint(-n,n),t.randint(1,6))

# A. Places a surface, one read to any two, joined without a jump, and nothing else like the ordinary space: Moulton's
# bent reads. A read is ('v', x) or (m, c): y = m x + c, but for m < 0 twice as steep where x > 0.
at=lambda R,x:R[0]*x*(2 if R[0]<0 and x>0 else 1)+R[1]
def cross(R,S):                                                     # every place the two share, far ones told as ('far', m)
    if R==S: return None
    if R[0]=='v' or S[0]=='v':
        if R[0]==S[0]: return {('far','v')}
        V,O=(R,S) if R[0]=='v' else (S,R); return {(V[1],at(O,V[1]))}
    if R[0]==S[0]: return {('far',R[0])}
    out=set()
    for side in(-1,1):
        m,n=(q[0]*(2 if q[0]<0 and side>0 else 1) for q in(R,S))
        if m!=n:
            x=(S[1]-R[1])/(m-n)
            if x*side>=0: out.add((x,at(R,x)))
    return out
def out_of(p,m): return ('v',p[0]) if m=='v' else (m,p[1]-at((m,F(0)),p[0]))
bad=n=0
while n<20000:
    p,q=(r(),r()),(r(),r()); R,S=(out_of(z,'v' if t.random()<.05 else r(5)) for z in(p,q))
    if p==q or R==S: continue
    n+=1; bad+=len(cross(R,S))!=1
print(f'A. bent reads, two homes anywhere: {n} pairs of reads, {bad} that do not cross in exactly one place')
worst=0
for e in(F(1,100),F(1,1000),F(1,10000)):
    s=random.Random(1); far=[]
    for _ in range(4000):
        p,q=[(F(s.randint(-12,12),4),F(s.randint(-12,12),4)) for _ in 'pq']; m,k=[F(s.randint(-8,8),4) for _ in 'mk']
        if p==q or abs(m-k)<F(1,2): continue
        (x,y),=cross(out_of(p,m),out_of(q,k)); (u,v),=cross(out_of(p,m+e),out_of(q,k-e)); far.append(float(max(abs(u-x),abs(v-y))))
    print(f'   both reads nudged by {e}: the crossing goes at most {max(far):.4f}')

# B. A fourth member: two reads through one place of a : b : c : d, one of them nudged at one of its homes.
def rank(M):
    M=[list(map(F,x)) for x in M]; k=0
    for c in range(len(M[0])):
        i=next((i for i in range(k,len(M)) if M[i][c]),None)
        if i is None: continue
        M[k],M[i]=M[i],M[k]
        for j in range(k+1,len(M)):
            f=M[j][c]/M[k][c]; M[j]=[a-f*b for a,b in zip(M[j],M[k])]
        k+=1
    return k
n=miss=0
for _ in range(3000):
    x,p,q=[[r() for _ in range(4)] for _ in range(3)]
    if rank([x,p,q])<3: continue
    n+=1; y=[a+F(t.randint(-9,9),10000) for a in x]; miss+=rank([p,x,q,y])==4      # reads px and qy
print(f'B. a fourth member: reads px and qy, y within 1/1000 of x: {miss} of {n} do not cross at all')

# C. Two reads through some places: rings of one size on a flat stage. Two that touch, one nudged.
n=miss=0
for _ in range(2000):
    w=t.uniform(0,2*math.pi); d=[2*math.cos(w)+t.uniform(-1e-3,1e-3),2*math.sin(w)+t.uniform(-1e-3,1e-3)]; n+=1; miss+=math.hypot(*d)>2
print(f'C. rings of one size, two that touch, one nudged by 1/1000: {miss} of {n} do not cross')
