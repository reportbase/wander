"""What acts on a and b, acting n times as hard on a: where the plank and the wall rest (25 Dec 2026), for plank.html's
button.  plank.py and tube.py with that one thing changed, in symbols.  Then tipping.html's, in fractions: one a counted
as n b, and the names of the two piles swapped."""
import sympy as sp
from fractions import Fraction as F
t=sp.symbols('t'); a,b,L,R,g,n,k=sp.symbols('a b L R g n k',positive=True); th=sp.Function('th')(t); T=sp.symbols('T')
def at(u): return sp.Matrix([R*sp.sin(th)+(u-R*th)*sp.cos(th), R*sp.cos(th)-(u-R*th)*sp.sin(th)])
K=V=0
for m,p,u in((a,n,-L),(b,1,L)):                    # m is how much there is, which is what has to be moved; n m is pulled on
    q=at(u); v=q.diff(t); K+=m*sp.simplify(v.dot(v))/2; V+=p*m*g*q[1]
d=sp.diff(th,t); eq=sp.simplify(sp.diff(sp.diff(K-V,d),t)-sp.diff(K-V,th))
l,r=-L-R*th,L-R*th; S=a*l+b*r; P=n*a*l+b*r; I=a*l**2+b*r**2
print('plank: motion, I th" = P g cos th + S R th\'^2, P the pulls about the thumb:',sp.simplify(eq-(I*sp.diff(th,t,2)-P*g*sp.cos(th)-S*R*d**2))==0)
rest=sp.solve(P,th)[0]
print('plank: at rest at',sp.factor(sp.simplify((R*rest+L)/(2*L))),"of it from a's end, where it was b/(a + b)")
c=sp.factor(sp.simplify(sp.diff(V,th).subs(th,T).diff(T).subs(T,rest)))
print('plank: curvature there over its cosine:',sp.simplify(c/sp.cos(rest)),'(above 0: it comes back)')
x,l0,q=sp.symbols('x l0 q',positive=True); push=n*a*q/(x*l0)-b*q/((1-x)*l0); w=sp.solve(sp.together(push),x)[0]
print('tube, a\'s gas n times as hot: the wall rests at',w,"from a's end; slope of the push there",sp.factor(sp.simplify(sp.diff(push,x).subs(x,w))))
print('both k times as much, the same places:',sp.simplify(rest.subs({a:k*a,b:k*b},simultaneous=True)-rest)==0,sp.simplify(w.subs({a:k*a,b:k*b},simultaneous=True)-w)==0)
print('equal amounts, n = 2: plank',sp.simplify(((R*rest+L)/(2*L)).subs({a:b,n:2})),', wall',w.subs({a:b,n:2}),'; n = 1:',sp.simplify(((R*rest+L)/(2*L)).subs({a:b,n:1})))
# the beam: two piles, left and right; the pivot starts at the middle and goes half its last step toward the side that is down
def record(left,right):
    x,h,o=F(1,2),F(1,4),[]
    for _ in range(14):
        p,q=left*x,right*(1-x); o.append(0 if p>q else 1 if q>p else 2)
        if p==q: break
        x+=(1 if q>p else -1)*h; h/=2
    return o,x
same=parted=0; worst=0
for i in range(1,13):
    for j in range(1,13):
        same+=record(i,j)==record(10*i,10*j)       # none preferred: the names do not enter, and neither does the size
        (u,x),(v,y)=record(2*i,j),record(i,2*j)    # one a as two b; a the left pile, and then the right
        parted+=u!=v; worst=max(worst,abs(x-F(j,2*i+j)),abs(y-F(2*j,i+2*j)))
print('beam: 144 pairs of piles; none preferred, ten times as large, the same record:',same,'; one a as two b, names swapped, another record:',parted)
print('beam: each comes to rest within',float(worst),'of right/(2 left + right) and 2 right/(left + 2 right); equal piles 1/3 and 2/3')
