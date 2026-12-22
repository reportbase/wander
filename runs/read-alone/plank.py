"""A thin plank on a round log, two loads at its ends, rolling without slipping: where it rests (22 Dec 2026).  In symbols.
u is a place along the plank from its middle, R the log's radius, th the plank's tilt; it touches the log at u = R*th."""
import sympy as sp
t=sp.symbols('t'); a,b,L,R,g=sp.symbols('a b L R g',positive=True); th=sp.Function('th')(t); T=sp.symbols('T')
def at(u): return sp.Matrix([R*sp.sin(th)+(u-R*th)*sp.cos(th), R*sp.cos(th)-(u-R*th)*sp.sin(th)])
K=V=0
for m,u in((a,-L),(b,L)):
    p=at(u); v=p.diff(t); K+=m*sp.simplify(v.dot(v))/2; V+=m*g*p[1]
d=sp.diff(th,t); eq=sp.simplify(sp.diff(sp.diff(K-V,d),t)-sp.diff(K-V,th))
S=a*(-L-R*th)+b*(L-R*th); I=a*(-L-R*th)**2+b*(L-R*th)**2
print('motion, I th" = S (g cos th + R th\'^2):',sp.simplify(eq-(I*sp.diff(th,t,2)-S*(g*sp.cos(th)+R*d**2)))==0)
dV=sp.diff(V,th); rest=sp.solve(S,th)[0]
print('at rest where it touches at u =',sp.factor(R*rest),'; share of the plank from a\'s end:',sp.simplify((R*rest+L)/(2*L)))
print('no push there:',sp.simplify(dV.subs(th,rest))==0,'; curvature there:',sp.factor(sp.simplify(sp.diff(V,th).subs(th,T).diff(T).subs(T,rest))),'(above 0 for a tilt under a right angle)')
k=sp.symbols('k',positive=True); acc=S*(g*sp.cos(th)+R*d**2)/I
print('both loads k times: the same motion:',sp.simplify(acc.subs({a:k*a,b:k*b},simultaneous=True)-acc)==0)
