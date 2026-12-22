"""A record kept in part.  Checks for plans/record-in-part.md: exact in fractions, then one table of points already read by ERA.
A pair (one thing on two paths, even) is met by a third party, left as A=(1,0) by one path and B=(a,b) by the other, a^2+b^2=1."""
from fractions import Fraction as F
arc=lambda t:((1-t*t)/(1+t*t),2*t/(1+t*t))                            # a, b with no root
T=[F(p,q) for q in range(2,40) for p in range(1,q)]
bad=[0]*5
for t in T:
    a,b=arc(t)
    # what the pair keeps to itself, what the third party alone tells: the arc; whole-or-none by chance: the chord
    bad[0]+= a*a+b*b!=1 or not a+b>1
    # each alone is left equally mixed: same trace, same determinant
    pair=(F(1,2),a/2,F(1,2)); third=((1+a*a)/2,a*b/2,b*b/2); det=lambda m:m[0]*m[2]-m[1]**2
    bad[1]+= det(pair)!=det(third) or pair[0]+pair[2]!=third[0]+third[2]
    # the two together lose nothing: sorted by A+B and A-B the halves have even paths, so full contrast each, in shares (1+a)/2, (1-a)/2
    for sg in (1,-1):
        d=(1+sg*a,sg*b); A=d[0]; B=d[0]*a+d[1]*b; n=d[0]**2+d[1]**2
        bad[2]+= A*A!=B*B or (A*A+B*B)/n/2!=(1+sg*a)/2
    # a read never wrong but sometimes silent: outcomes across B and across A (each fires for one path only), weighed as far as allowed
    # E1 = k|b,-a><b,-a|, E2 = k|0,1><0,1|, 1-E1-E2 has determinant 0 at k = 1/(1+a)
    k=1/(1+a); m=(1-k*b*b, k*a*b, 1-k*a*a-k); bad[3]+= m[0]*m[2]-m[1]**2!=0 or k*b*b!=1-a
    # a chance f of a whole write and none otherwise: contrast at most 1-f, telling at most f.  At the same contrast it tells 1-a, less than b
    bad[4]+= not 1-a<b
print(f"1. {len(T)} slopes, exact. arc, and beyond the chord: wrong {bad[0]}; the two left equally mixed: wrong {bad[1]}; sorted halves at full contrast: wrong {bad[2]};",
      f"never-wrong read tells 1-a: wrong {bad[3]}; whole-or-none tells less: wrong {bad[4]}")
print("2. many meetings, each leaving the third party at half-slope 1/10 (a = 99/101): contrast left after",end=' ')
a=F(99,101)
for n in (1,10,100,1000): print(f"{n}: {float(a**n):.3g}",end='; ')
print("never nought")
print("3. Schwindt, Kwiat and Englert 1999, Fig. 2, as ERA run 1 read it (runs/era/run1-data.txt): plate, V kept, K told, V+K, V^2+K^2")
P=((0,.980,.013),(7.51,.947,.260),(15,.843,.495),(22.51,.690,.707),(30,.475,.869),(37.51,.242,.967),(45,.045,.998))
for g,V,K in P: print(f"   {g:5}: {V:.3f} {K:.3f}  {V+K:.3f}  {V*V+K*K:.3f}")
print("   whole-or-none by chance allows V+K up to 1; beyond it by more than 0.03:",sum(V+K>1.03 for _,V,K in P),"of 7; most, by",f"{max(V+K for _,V,K in P)-1:.3f}")
