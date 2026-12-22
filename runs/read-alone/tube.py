"""A sealed tube of length l with a sliding wall, a gas on each side at one temperature: where the wall rests (22 Dec 2026).
The ideal gas law, in symbols.  x is the wall's place from a's end as a part of the tube; A the tube's face, q = R T."""
import sympy as sp
a,b,l,q,k=sp.symbols('a b l q k',positive=True); x=sp.symbols('x',positive=True)
push=a*q/(x*l)-b*q/((1-x)*l)                       # a's push toward b's end, less b's back
r=sp.solve(sp.together(push),x); print('the wall rests at',r,'of the tube from a\'s end')
print('slope of the push there:',sp.factor(sp.simplify(sp.diff(push,x).subs(x,r[0]))),'(below 0: it comes back)')
print('both k times as much, the same place:',sp.simplify(sp.solve(sp.together(push.subs({a:k*a,b:k*b},simultaneous=True)),x)[0]-r[0])==0)
