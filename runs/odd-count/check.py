"""What an odd count of places right round each read leaves (plans/odd-count.md). Exact, but for part 3's check to 40 digits.
1. Three places right round a read, by a move of the whole: the law between neighbours, and no step to what lies across.
2. Two such moves, about two centres, make a half turn, so what lies across comes out though no step lands on it.
3. The same for every odd count to 99: (n-1)/2 goes about each of two centres.
4. Why the saddle's edge and a stretched read are shut out: they mark one or two places of a read, and steps of 3 or
   more keep no set of one or two."""
import sympy as sp, mpmath as mp
s=sp.symbols('s',real=True); M=sp.Matrix
# 1. on one read a place is (a,b) up to size and sign; the step takes a to b and b to b-a (order 3 on places)
T=M([[0,-1],[1,1]]); step=lambda x:sp.cancel((T*M([1,x]))[1]/(T*M([1,x]))[0])
assert T**3==-sp.eye(2) and T**2!=sp.eye(2) and T**2!=-sp.eye(2)
w=1/(1+s+s**2); d=sp.diff(step(s),s); assert sp.simplify(d*(1)-1/s**2)==0 and sp.simplify(w.subs(s,step(s))*d-w)==0   # the step keeps the law
assert sp.solve(sp.Eq(step(s),s),s)==[]                              # s is real: the step keeps no place
# in the ratio t in which the step is a turn, the same law is the Cauchy: t = (s + 1/2)/(sqrt3/2)
t=(2*s+1)/sp.sqrt(3); assert sp.simplify(sp.diff(t,s)/(1+t**2)-sp.sqrt(3)/2*w)==0
print("1. three places right round: steps a -> b -> b-a -> a; neighbours' law 1/(1+s+s^2), the Cauchy in t = (2s+1)/sqrt3")
print("   across from a is where t = -1/t:", sp.solve(sp.Eq(t*sp.Rational(1)/sp.sqrt(3),-1),s), "; the places are s = 0, oo, -1: none of them")
# 2. the renaming a -> b -> c, and the renaming back with a's sign turned
P=M([[0,0,1],[1,0,0],[0,1,0]]); D=sp.diag(-1,1,1); Q=D*P**2*D
assert P**3==Q**3==sp.eye(3) and P.det()==Q.det()==1
H=P*Q; assert H!=sp.eye(3) and H**2==sp.eye(3) and H.det()==1
print("2. the renaming and the renaming back with one sign turned, together, are a half turn:",H.tolist())
# 3. every odd count
mp.mp.dps=40
def turn(u,th):
    c,z=mp.cos(th),mp.sin(th); x,y,k=u
    R=mp.matrix([[0,-k,y],[k,0,-x],[-y,x,0]]); I=mp.eye(3); return I+z*R+(1-c)*(R*R)
worst=0
for n in range(3,100,2):
    j=(n-1)//2; th=2*mp.pi*j/n; co=mp.cot(th/2)**2; assert co<1
    A=turn((0,0,1),th); B=turn((mp.sqrt(1-co**2),0,co),th); E=(A*B)**2-mp.eye(3)
    e=max(abs(x) for x in E); worst=max(worst,e); assert mp.mnorm(A*B-mp.eye(3))>0.5 and mp.mnorm(turn((0,0,1),2*mp.pi/n)**n-mp.eye(3))<1e-35
print("3. counts 3, 5, ..., 99: (n-1)/2 goes about each of two centres make a half turn; worst miss",mp.nstr(worst,2))
# 4. places a move of the whole keeps on a read: a stretch keeps two, a slide one; n steps with n >= 3 keep no such set
for name,A,k in (("stretch",M([[2,0],[0,1]]),2),("slide",M([[1,0],[1,1]]),1)):
    assert len(A.eigenvals())==k and sum(len(v[2]) for v in A.eigenvects())==k
for n in range(2,10):
    small=[k for k in (1,2) if k%n==0]
    print("4." if n==2 else "  ",f"count {n}: sets of one or two places its steps can keep:",small or "none") if n in (2,3,4,5) else None
