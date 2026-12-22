"""Does a relation space of three members force linear recombination?  F carries a pair's share b/a to the slope of an
even turn.  Two members: any increasing F with F(1/x) = 1/F(x) will do.  Three: the reads from the three homes must meet."""
import mpmath as mp, sympy as sp, random
mp.mp.dps=30
# --- the candidates: each has F(0)=0, F(1)=1, F(1/x)=1/F(x), increasing
varpi=2*mp.quad(lambda r:1/mp.sqrt(1-r**4),[0,mp.mpf(1)/2,1])
def lemn(s):                       # share s = sl(u)/cl(u); the turn is u, laid evenly
    r2=mp.findroot(lambda q:q*(1+q)-s**2*(1-q),(mp.mpf('1e-9'),1-mp.mpf('1e-9')),solver='anderson',tol=1e-40)
    r=mp.sqrt(r2); u=mp.quad(lambda x:1/mp.sqrt(1-x**4),[0,r]); return mp.tan(mp.pi/2*u/(varpi/2))
tent=lambda s: mp.tan(mp.pi/2*s/(1+s))            # Bayes-Laplace laid evenly on the chord
F={'relating k=1':lambda s:s,'power k=1/2':mp.sqrt,'power k=2':lambda s:s**2,'power k=1.3':lambda s:s**mp.mpf('1.3'),
   'lemniscate':lemn,'tent':tent}
random.seed(1); pts=[[mp.mpf(random.randint(1,40))/10 for _ in range(3)] for _ in range(40)]
print("two members: |F(x)F(1/x)-1| max;  three: |F(b/a)F(c/b)F(a/c)-1| max over 40 places")
for n,f in F.items():
    e2=max(abs(f(b/a)*f(a/b)-1) for a,b,c in pts); e3=max(abs(f(b/a)*f(c/b)*f(a/c)-1) for a,b,c in pts)
    print(f"  {n:14s} {mp.nstr(e2,3):>10s} {mp.nstr(e3,3):>10s}")
# --- what the powers do: same total, same reads, weight on the pair; behaviour at home
s,k=sp.symbols('s k',positive=True); w=sp.diff(sp.atan(s**k),s)
print("pair's weight for the power k:",sp.simplify(w))
for v in (sp.Rational(1,2),1,2): print("  k =",v,":",sp.simplify(w.subs(k,v)),"; at home:",sp.limit(w.subs(k,v),s,0,'+'))
# --- linear, k=1, exact: an integer rational turn carries (a,b,c) linearly; quarter turns and a (3,4,5) turn, weight kept
x,y=sp.symbols('x y'); R=sp.Matrix([[sp.Rational(3,5),0,-sp.Rational(4,5)],[0,1,0],[sp.Rational(4,5),0,sp.Rational(3,5)]])*sp.Matrix([[sp.Rational(5,13),-sp.Rational(12,13),0],[sp.Rational(12,13),sp.Rational(5,13),0],[0,0,1]])
v=R*sp.Matrix([1,x,y]); X,Y=v[1]/v[0],v[2]/v[0]; J=sp.simplify(sp.diff(X,x)*sp.diff(Y,y)-sp.diff(X,y)*sp.diff(Y,x))
r=sp.simplify(((1+X**2+Y**2)**-3*J**2)/((1+x**2+y**2)**-3)); print("three members, linear turn: (weight kept)^2 ratio =",r)
# --- smoothness for a power: a turn in the (a^k) label, derivative at home
t=sp.symbols('t',positive=True)
for kv in (sp.Rational(1,2),1,2):
    comp=((s**kv+t**kv)/(1-s**kv*t**kv))**(1/sp.Integer(1)/kv); print("  k =",kv,": d(s⊕t)/ds at home =",sp.simplify(sp.limit(sp.diff(comp,s),s,0,'+')))
# --- a general spherical triangle (any three homes): trig Ceva says the bearings' sine ratios multiply to 1; so bearings give a:b:c times constants
rnd=lambda:sp.Matrix([random.randint(-9,9) for _ in range(3)])
ok=0
while ok<200:
    A,B,C=rnd(),rnd(),rnd(); D=sp.Matrix.hstack(A,B,C).det()
    if D==0: continue
    a,b,c=[random.randint(1,30) for _ in range(3)]; P=a*A+b*B+c*C
    d=lambda U,V,W: sp.Matrix.hstack(U,V,W).det()
    assert sp.Rational(d(A,B,P),d(A,P,C))==sp.Rational(c,b) and sp.Rational(d(B,C,P),d(B,P,A))==sp.Rational(a,c) and sp.Rational(d(C,A,P),d(C,P,B))==sp.Rational(b,a); ok+=1
print("any triangle: reads from three homes are b:c, c:a, a:b exactly,",ok,"cases")
# --- which equal-sided triangles close (m about a corner) with a pair's read staying the pair's (m even)
for m in (3,4,5):
    al=2*sp.pi/m; cs=sp.simplify(sp.cos(al)/(1-sp.cos(al))); print("  m =",m,": cos(side) =",sp.nsimplify(sp.simplify(cs)),"; pair's weight 1/(1 + 2s·cos + s²); a pair's read runs on as a pair's:",m%2==0)
