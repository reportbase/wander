"""What keeps a write.  Exact checks for plans/keeping.md: whole numbers and fractions, seconds to run."""
import random
from fractions import Fraction as F
from itertools import permutations
from collections import Counter
random.seed(1); R=lambda:F(random.randint(-60,60),random.randint(1,20)); M=lambda:F(random.randint(1,40),random.randint(1,10))
def kick(m1,m2,v1,v2): J=2*m1*m2/(m1+m2)*(v2-v1); return v1+J/m1,v2-J/m2
# 1. a kick keeps a share.  A ball of mass 1 strikes one of mass s^2 at rest; each speed weighed by the root of its mass
bad=Counter(); n=0
for q in range(1,41):
    for p in range(1,81):
        s=F(p,q); n+=1; w1,w2=kick(F(1),s*s,F(1),F(0)); a,b=w1,w2*s
        bad['share']+= (a,b)!=((1-s*s)/(1+s*s),2*s/(1+s*s)); bad['arc']+= a*a+b*b!=1
        bad['whole']+= (a==0)!=(s==1); bad['same if s inverted']+= abs(kick(F(1),1/(s*s),F(1),F(0))[0])!=abs(a)
print("1. a ball keeps a=(1-s^2)/(1+s^2) of its weighed speed and passes on b=2s/(1+s^2), s^2 the masses' ratio;",n,"cases, wrong:",dict(bad))
print("   passed on, s = 1/10 1/4 1/2 1 2 10:",[str(2*s/(1+s*s)) for s in (F(1,10),F(1,4),F(1,2),F(1),F(2),F(10))])
# 2. can the struck ball alone say what the other brought?  Only if how it stood before is known, or if the two are equal
c=Counter()
for _ in range(3000):
    m1,m2,v1,v2,d=M(),M(),R(),R(),M(); w=kick(m1,m2,v1,v2)[1]
    u1=v1+d; u2=((m1+m2)*w-2*m1*u1)/(m2-m1) if m1!=m2 else None        # another arrival, the same leaving
    if m1!=m2: c['unequal, another arrival leaves it the same']+= kick(m1,m2,u1,u2)[1]==w; c['unequal']+=1
    c['its start known, told exactly']+= ((m1+m2)*w-(m2-m1)*v2)/(2*m1)==v1; c['equal, told exactly']+= kick(m1,m1,v1,v2)[1]==v1
print("2. of 3,000 kicks:",dict(c))
# 3. a keeper that took a mark on top of what it had: K places, mark x, keeper's start k, left at k+x
bad=0
for K in range(2,65):
    for x in range(K):
        left=Counter((k+x)%K for k in range(K)); bad+= set(left.values())!={1}                 # start not known: x leaves no trace in it
        bad+= any(((k+x)%K-k)%K!=x for k in range(K))                                           # with its start: x exactly
print("3. K = 2 to 64: start not known, the keeper alone tells nothing; with its start it tells all; wrong:",bad)
# 4. to stay put: a thing of m places must end in one place wherever it began, nothing lost.  How many places must the rest have?
for m,r in ((2,1),(2,2),(2,3),(3,1),(3,2),(3,3)):
    S=[(t,o) for t in range(m) for o in range(r)]
    if len(S)<=8: ok=any(all(p[S.index((t,0))][0]==0 for t in range(m)) for p in permutations(S))
    else: ok=r>=m                                                                            # m starts into r places, one each
    print(f"4. {m} places, rest {r}: can settle {ok}",end='; ')
print()
# 5. it comes back when the others come round.  A thing with 1, others with 0, met in turn round a loop of N; a share s passed at each
def go(s,N,steps):
    a,b=(1-s*s)/(1+s*s),2*s/(1+s*s); t,o=F(1),[F(0)]*N; out=[t]
    for k in range(steps):
        t,o[k%N]=a*t+b*o[k%N],b*t-a*o[k%N]; out.append(t)
        assert t*t+sum(x*x for x in o)==1
    return out,a,b
for N in (3,10,30):
    out,a,b=go(F(1,1),N,2*N+2); back=[k for k,x in enumerate(out) if x==1]
    print(f"5. loop of {N}, whole passed on at the first: with the thing again after",back,end=' ')
    out,a,b=go(F(1,2),N,N+1); print("; in part (4/5 passed): fresh others leave a^n",all(out[k]==a**k for k in range(N+1)),f", just before {float(out[N]):.1e}, just after {float(out[N+1]):+.3f}, a^(N+1)+b^2 {out[N+1]==a**(N+1)+b*b}")
# 6. the others hand it on among themselves: a whole-number world, nothing lost, every start comes back (a shuffle of places)
def first(n,seed):
    r=random.Random(seed); p=list(range(n)); r.shuffle(p); x=p[0]; k=1
    while x: x=p[x]; k+=1
    return k
for n in (10,100,1000,10000): 
    L=[first(n,s) for s in range(300)]; print(f"6. {n} places shuffled: never fails to come back; mean wait {sum(L)/300:.0f}",end='; ')
print()
