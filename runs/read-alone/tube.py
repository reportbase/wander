"""A sealed tube of length l with a sliding wall, a gas on each side at one temperature: where the wall rests (22 Dec 2026).
The ideal gas law, in symbols.  x is the wall's place from a's end as a part of the tube; A the tube's face, q = R T."""
import sympy as sp
a,b,l,q,k=sp.symbols('a b l q k',positive=True); x=sp.symbols('x',positive=True)
push=a*q/(x*l)-b*q/((1-x)*l)                       # a's push toward b's end, less b's back
r=sp.solve(sp.together(push),x); print('the wall rests at',r,'of the tube from a\'s end')
print('slope of the push there:',sp.factor(sp.simplify(sp.diff(push,x).subs(x,r[0]))),'(below 0: it comes back)')
print('both k times as much, the same place:',sp.simplify(sp.solve(sp.together(push.subs({a:k*a,b:k*b},simultaneous=True)),x)[0]-r[0])==0)
# the thumb as the read's centre against the thumb as its unit, for a = 8 and b = 2, in fractions (essay 63).  s is b/a.
from fractions import Fraction as F
s=F(2,8); far,near=(s+1)/(1-s),(s-1)/(1+s)         # a quarter of the ring on, and back, by tangent addition
print('as centre, the nearest half of the read runs from b/a =',near,'to',far,'; as unit, half lies from home to b/a =',s)
import math
w=lambda u,v,c,g:(math.atan((v-c)/g)-math.atan((u-c)/g))/math.pi
turned=lambda u:(u-float(s))/(1+u*float(s))
print('checked by weight: %.12f'%((math.atan(turned(float(far)))-math.atan(turned(float(near))))/math.pi),'and %.12f'%(2*w(0,float(s),0,float(s))))
