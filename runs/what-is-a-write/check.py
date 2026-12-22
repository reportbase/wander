"""What a read does not hold.  Exact checks for plans/what-is-a-write.md: whole numbers, fractions and symbols, no angle."""
import itertools, random
from fractions import Fraction as Fr
import sympy as sp
random.seed(1)
s=sp.symbols('s',positive=True)
near=2*s/(1-s**2); far=lambda x:(x-1/x)/2; half=(1+s)/(1-s)          # half = s (+) 1, on the read's own ring
print("1. the handover on the read's own ring: far half of s(+)1 is the near half of s:",sp.simplify(far(half)-near)==0,
      "; the share is dropped to a pair {s, s(+)1}")
# K-fold on a ring: a place is x in Z/(KM), what is handed on is x mod M.  A keeping rule names one x over each y.
def breaks(j,K,M):            # j[y] in 0..K-1 names x = y + j[y]M; the step from M-1 to 0 has to add M to be unbroken
    d=[(j[(y+1)%M]-j[y]-(1 if y==M-1 else 0))%K for y in range(M)]; return d
print("2. every keeping rule, tried in full: rules, rules with no break (ring), with none when opened, total of breaks mod K")
for K,M in ((2,4),(2,12),(3,6),(3,9),(4,6),(5,5),(8,4)):
    n=none=opened=0; tot=set()
    for j in itertools.product(range(K),repeat=M):
        d=breaks(j,K,M); n+=1; none+=not any(d); opened+=not any(d[:-1]); tot.add(sum(d)%K)
    print(f"   K={K} M={M}: {n} rules, unbroken on the ring {none}, unbroken with the join opened {opened}, total {sorted(tot)} (= -1)")
# walks: the record changes only at breaks; for a closed walk upstairs-minus-downstairs the change is the same for every rule
bad=badopen=0; diff=0
for _ in range(4000):
    K=random.randint(2,9); M=random.randint(2,12); j1=[random.randrange(K) for _ in range(M)]; j2=[0]*M
    x=x0=random.randrange(K*M); 
    for _ in range(random.randint(1,200)): x=(x+random.choice((-1,1)))%(K*M)
    while (x-x0)%M: x=(x+1)%(K*M)
    r=lambda x,j:(x//M-j[x%M])%K
    bad+=(r(x,j1)-r(x0,j1)-r(x,j2)+r(x0,j2))%K!=0
    z=(x+1)%(K*M); diff+=(r(z,j1)-r(x,j1)-r(z,j2)+r(x,j2))%K!=0
print("3. 4,000 walks that come home below: change in the record differs between rules:",bad,"; one step further, it differs in",diff)
# sizes: (a,b) -> b/a drops a size.  Rules a+b and max are unbroken to the horizon and across the join; a alone short of it
bad=0
for _ in range(3000):
    a,b,k=(Fr(random.randint(1,99),random.randint(1,99)) for _ in range(3))
    for size in (lambda a,b:a+b, lambda a,b:max(a,b), lambda a,b:a):
        bad+= size(k*a,k*b)!=k*size(a,b) or (b/a)!=(k*b)/(k*a)
    bad+= (a+b)/a!=1+b/a                                             # two rules differ by a function of the share alone
print("4. a share drops a size and nothing else; size by three rules scales with the pair; wrong:",bad)
# a size counted in a unit: size = u*2^q*r, 1<=r<2.  r on a ring (2 joined to 1); q crossings; the unit moves q and r
bad=land=0
def split(x):
    q=0
    while x>=2: x/=2;q+=1
    while x<1: x*=2;q-=1
    return q,x
for _ in range(3000):
    x,u=Fr(random.randint(1,999),random.randint(1,999)),Fr(random.randint(1,99),random.randint(1,99)); q,r=split(x/u)
    bad+= u*Fr(2)**q*r!=x or not 1<=r<2; land+= r==1
print("   counted in a unit by doubling: size = u*2^q*r rebuilt, wrong:",bad,"; sizes with nothing left over:",land,"of 3,000")
# the sign: held as pairs and carried on by the nexus, the share is home after four steps and the pair is not
p=(1,0); out=[]
for i in range(8): p=(p[0]-p[1],p[0]+p[1]); out.append(p)
print("5. home (1,0) carried on by the nexus, as pairs:",out,"(share home again at the 4th with the sign turned, at the 8th with it back)")
# adding an amount is one to one: nothing is dropped, so nothing has to be kept to undo it but the amount itself
bad=0
for _ in range(3000):
    x,v,d=(Fr(random.randint(-99,99),random.randint(1,99)) for _ in range(3)); bad+= (x,(v+d)-d)!=(x,v)
print("6. a kick v -> v+d is undone by d alone at every v; wrong:",bad,"; two kicks land together only from one v")
# the parallax: one slope drops the distance along its ray, a second pivot a link away gives it back
bad=0
for _ in range(3000):
    x,y,b=Fr(random.randint(-99,99),7),Fr(random.randint(1,99),7),Fr(random.randint(1,20),3); s1,s2=x/y,(x-b)/y; bad+= (b/(s1-s2),b*s1/(s1-s2))!=(y,x)
print("7. the distance a slope drops, had back from a second pivot a link away; wrong:",bad)
