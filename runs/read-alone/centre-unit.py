"""Is the driven thumb the read's centre or its unit?  (22 Dec 2026; plans/centre-or-unit.md.)  Symbols and fractions.
A place is s = b/a, home (all a) at 0, all b at infinity; the weight per unit of s is 1/(1 + s^2).  The driver gives one
place, m = b/a at level.  As CENTRE the ring is turned to stand on m, s -> (s - m)/(1 + ms); as UNIT, s -> s/m."""
import sympy as sp, random
from fractions import Fraction as F
s,m,k=sp.symbols('s m k',positive=True); A,B,C,D=sp.symbols('A B C D',real=True)
W=lambda t:sp.simplify(sp.diff(t,s)/(1+t**2))
turn=(s-m)/(1+m*s); unit=s/m
print('1. weight per unit of s, as centre:',sp.factor(W(turn)),'; as unit:',sp.factor(W(unit)))
cum=lambda w,u:sp.simplify(sp.integrate(w,(s,0,u))/sp.integrate(w,(s,0,sp.oo)))
print('2. of the weight from all a to all b, the part up to the thumb: as unit',cum(W(unit),m),'; as centre',cum(1/(1+s**2),m),'=',sp.N(cum(1/(1+s**2),m).subs(m,sp.Rational(1,4)),5),'at m = 1/4, a half only at m =',sp.solve(sp.Eq(cum(1/(1+s**2),m),sp.Rational(1,2)),m))
f=(A*s+B)/(C*s+D)
print('3. a linear recombination (As + B)/(Cs + D) takes all a to',f.subs(s,0),'and all b to',sp.limit(f.subs({A:2,B:3,C:5,D:7}),s,sp.oo),'= A/C (at A, C = 2, 5); both ends kept needs B = 0 and C = 0, leaving',sp.simplify(f.subs({B:0,C:0})),', one number')
# the ends of a turn: home goes to -m, all b to 1/m
print('   as centre, home goes to',turn.subs(s,0),'and all b to',sp.limit(turn,s,sp.oo))
# b counted in another unit, k to one: do the slots' edges stay the same places?
random.seed(3); same=[0,0]; n=0
for _ in range(4000):
    a,b,q,t=(F(random.randint(1,99),random.randint(1,99)) for _ in range(4)); m0=b/a
    if q==1 or 1-m0*t==0 or 1-q*m0*t==0: continue
    n+=1; same[0]+=(q*m0*t==q*(m0*t)); same[1]+=((q*m0+t)/(1-q*m0*t)==q*(m0+t)/(1-m0*t))
g=s*W(unit); print('   as unit, per unit of ln s the density is',sp.factor(g),', greatest at s =',[r for r in sp.solve(sp.diff(g,s),s)])
print('4. b counted q to one, an edge still the same place: as unit',same[0],'of',n,'; as centre',same[1],'of',n)
