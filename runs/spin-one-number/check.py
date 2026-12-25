"""What the papers say of spin: does one number do? (plans/spin-one-number.md)
Exact unless marked: complex numbers with rational parts, no angle, no trig. Seeded."""
from fractions import Fraction as F
import random, math
random.seed(1837)
class C:                                   # a + ib, rational
    def __init__(s,r,i=0): s.r,s.i=F(r),F(i)
    def __add__(s,o): return C(s.r+o.r,s.i+o.i)
    def __sub__(s,o): return C(s.r-o.r,s.i-o.i)
    def __mul__(s,o): return C(s.r*o.r-s.i*o.i,s.r*o.i+s.i*o.r)
    def bar(s): return C(s.r,-s.i)
    def n(s): return s.r*s.r+s.i*s.i
def q(): return F(random.randint(-12,12),random.randint(1,12))
def nz():
    while True:
        x=q()
        if x: return x
def ph():                                  # a rational phase, |u| = 1
    m=q(); d=1+m*m
    return C((1-m*m)/d,2*m/d)
def ip(x,y): return x[0].bar()*y[0]+x[1].bar()*y[1]
def nm(x): return x[0].n()+x[1].n()
def bloch(x):                              # (2Re, 2Im, a2-b2)/norm
    c=x[0].bar()*x[1]; N=nm(x)
    return (2*c.r/N,2*c.i/N,(x[0].n()-x[1].n())/N)
def dot(u,v): return sum(p*r for p,r in zip(u,v))
one=C(1)

# 1. two states, one number: t2 = |z-e|2/|1+conj(e)z|2, the weight 1/(1+t2)
k=0
for _ in range(3000):
    z,e=C(q(),q()),C(q(),q())
    den=(one+e.bar()*z).n()
    if den==0: continue
    t2=(z-e).n()/den
    s,m=(one,z),(one,e)
    p=ip(m,s).n()/(nm(s)*nm(m))
    assert p==1/(1+t2)==(1+dot(bloch(s),bloch(m)))/2; k+=1
print(f"1. {k} pairs of states: the weight is 1/(1+t2), t their one ratio, phases and all")

# 2. but the ratios of A to B and of B to C do not give that of A to C, unless on one ring
bad=on=tot=0; band=0
for _ in range(3000):
    s,t=abs(nz()),abs(nz()); u=random.choice([ph(),ph(),ph(),C(1),C(-1)])
    # B home; A at -s, C at t with a phase u
    A=C(-s); K=C(t)*u
    d=(one+A.bar()*K).n(); x2=None if d==0 else (K-A).n()/d
    wt=lambda y2,dn: F(0) if dn==0 else dn/(dn+y2)
    w=F(0) if d==0 else d/(d+(K-A).n())
    wp=(1-s*t)**2/((1-s*t)**2+(s+t)**2); wm=(1+s*t)**2/((1+s*t)**2+(s-t)**2)
    assert wp<=w<=wm; tot+=1
    # real phase, u = 1: the composition s(+)t exactly; u = -1: s(-)t
    if u.i==0:
        on+=1; assert w==(wp if u.r==1 else wm)
    else: assert wp<w<wm; band+=1
print(f"2. {tot} triples: A-C lies between s(+)t and s(-)t in weight; {band} off one ring, every one strictly inside; {on} on it, at an end")

# 3. every ring through home goes through the one place across; on it K steps reach it (float)
worst=0
for K in range(2,17):
    for _ in range(20):
        u=ph(); uu=complex(u.r,u.i); a=math.pi/(2*K); c,s=math.cos(a),math.sin(a)
        M=[[c,-s*uu.conjugate()],[s*uu,c]]; v=[1,0]
        for j in range(1,2*K+1):
            v=[M[0][0]*v[0]+M[0][1]*v[1],M[1][0]*v[0]+M[1][1]*v[1]]
            want=abs(math.sin(j*a)); worst=max(worst,abs(abs(v[1])-want))
        # after 2K: home, the sign turned
        worst=max(worst,abs(v[0]+1),abs(v[1]))
print(f"3. K = 2..16, 20 rings each: K steps to the place across, K more home with the sign turned; worst {worst:.1e} (float)")

# 4. the eraser off the ring: marker states m+- = (+-D,0,a); a read of the marker along r
def erase(a,D,r):
    """the pair's off part, sorted by the two answers: (a +- (r_z +- ..))/2; contrast weighted, squared pieces"""
    outs=[]
    for sg in (1,-1):
        P=[[C((1+sg*r[2])/2),C(sg*r[0]/2,-sg*r[1]/2)],[C(sg*r[0]/2,sg*r[1]/2),C((1-sg*r[2])/2)]]
        outs.append(P)
    return outs
def go(h,r):
    # marker kets about the midline: |m+->=(1,+-h)/N, overlap a=(1-h2)/(1+h2), D=2h/(1+h2)
    N=1+h*h; mp,mm=(C(1),C(h)),(C(1),C(-h)); a=(1-h*h)/N; D=2*h/N
    res=[];S=C(0)
    for P in erase(a,D,r):
        ap=lambda x:(P[0][0]*x[0]+P[0][1]*x[1],P[1][0]*x[0]+P[1][1]*x[1])
        off=mm[0].bar()*ap(mp)[0]+mm[1].bar()*ap(mp)[1]; off=C(off.r/N,off.i/N)
        gp=ip(mp,ap(mp)).r/N; gm=ip(mm,ap(mm)).r/N
        res.append((off,gp,gm)); S=S+off
    return a,D,res,S
def rat(n):                                # is n a rational square, and its root
    from math import isqrt
    x,y=isqrt(n.numerator),isqrt(n.denominator)
    return F(x,y) if x*x==n.numerator and y*y==n.denominator else None
full=0
for _ in range(500):
    h=abs(nz()); m1,m2=q(),q()
    # rational direction r
    dd=1+m1*m1+m2*m2; r=(2*m1/dd,2*m2/dd,(1-m1*m1-m2*m2)/dd)
    a,D,res,S=go(h,r)
    assert S.r==a and S.i==0               # unsorted the pair is as it was, any r
    for (off,gp,gm),sg in zip(res,(1,-1)):
        assert off.r==(a+sg*r[2])/2 and off.i==-sg*D*r[1]/2
        assert off.n()==gp*gm              # each half on the arc, any r
    a,D,res,S=go(h,(F(0),F(1),F(0)))       # the read square to the ring of the marker's two states
    E=sum(rat(o.n()) for o,_,_ in res); I=sum(abs(p-m) for _,p,m in res)/2
    assert E==1 and I==0 and D*D+a*a==1 and all(o.i!=0 for o,_,_ in res); full+=1
print(f"4. {full} markers: unsorted unchanged and each half on the arc at every read; read square to the ring: all given back (E = 1), nothing told")
#    halves' fringes at the ring's midline are half a period apart, at the square read they are turned by the overlap's own arc
h=F(1,2); a,D,res,S=go(h,(F(0),F(1),F(0)))
print("   a, D =",a,D,"; the halves' off parts",[(str(o.r),str(o.i)) for o,_,_ in res])
cE=[]
for m in [F(i,12) for i in range(-24,25)]: # on the ring: E = max(|c|,a), as the paper has it
    d=1+m*m; r=(2*m/d,F(0),(1-m*m)/d); a,D,res,S=go(h,r)
    E=sum(abs(o.r) for o,_,_ in res); assert E==max(abs(r[2]),a)
    I=sum(abs(p-q_) for _,p,q_ in res)/2; assert I==abs(D*r[0])
print("   on the ring, 49 pivots: E = max(|c|, a) and I = D|w|, as the paper has it")
ok=0
for _ in range(500):                       # every read with equal shares, c = 0, on the ring or off it
    h=abs(nz()); m=q(); d=1+m*m; r=(2*m/d,(1-m*m)/d,F(0)); a,D,res,S=go(h,r)
    e=[o.n() for o,_,_ in res]; assert e[0]==e[1]; I=sum(abs(p-q_) for _,p,q_ in res)/2
    assert 4*e[0]+I*I==1; ok+=1
print(f"   {ok} reads with even shares, turned any way about the midline: E2+I2 = 1 at every one, I from nothing to D")
# off the ring, E from the general form (float), E2+I2 = 1 more widely?
eq=0; mx=0
for _ in range(20000):
    x=[random.gauss(0,1) for _ in range(3)]; L=math.sqrt(sum(v*v for v in x)); r=[v/L for v in x]
    a_,D_=0.6,0.8
    E=sum(math.hypot(a_+s*r[2],D_*r[1]) for s in (1,-1))/2; I=D_*abs(r[0]); mx=max(mx,E*E+I*I); assert E*E+I*I<1+1e-12
print(f"   20000 reads every way round, a = 0.6: E2+I2 at most {mx:.6f} (float)")

# 4b. a record met again, a third party not pure: off the ring (the off part from the general form, contrast = its size)
#     a fourth party at overlap G on the third's two corner slots multiplies r_y and r_z by G; purity p multiplies r_y D, r_z
def off(a,D,G,p,r): return [math.hypot(p*a+s*G*r[2],G*p*D*r[1])/2 for s in (1,-1)]
# built whole, to check that form: pair x third x fourth, the third and fourth as kets, the read projecting the third
def built(h,G,r):
    N=1+h*h; root=math.sqrt(N); mp=(1/root,h/root); mm=(1/root,-h/root)
    k=math.sqrt((1+G)/2),math.sqrt((1-G)/2); g=[(k[0],k[1]),(k[0],-k[1])]          # overlap G
    c=[(1/math.sqrt(2),1/math.sqrt(2)),(1/math.sqrt(2),-1/math.sqrt(2))]            # the corner slots
    def met(m): return [[sum((m[0]*c[j][0]+m[1]*c[j][1])*c[j][x]*g[j][y] for j in (0,1)) for y in (0,1)] for x in (0,1)]
    A,B=met(mp),met(mm); out=[]
    for sg in (1,-1):
        P=[[(1+sg*r[2])/2,complex(sg*r[0],-sg*r[1])/2],[complex(sg*r[0],sg*r[1])/2,(1-sg*r[2])/2]]
        out.append(abs(sum(B[x][y]*P[x][z]*A[z][y] for x in (0,1) for z in (0,1) for y in (0,1))))
    return out
worst=0
for _ in range(500):
    h,G=random.random(),random.random(); a=(1-h*h)/(1+h*h); D=2*h/(1+h*h)
    x=[random.gauss(0,1) for _ in range(3)]; L=math.sqrt(sum(v*v for v in x)); r=[v/L for v in x]
    worst=max(worst,*(abs(p-q_) for p,q_ in zip(built(h,G,r),off(a,D,G,1,r))))
    assert sum(built(h,G,(0,1,0)))>a or G==0
print(f"4b. a fourth party at overlap G: the form checked on 500 whole states, worst {worst:.0e} (float)")
a,D,G=0.6,0.8,0.5
ring=max(sum(off(a,D,G,1,(math.sin(x/999),0,math.cos(x/999)))) for x in range(0,3139))
print(f"   a = 0.6, G = 0.5: the best pivot on the ring gives back {ring:.4f}, the read square to it {sum(off(a,D,G,1,(0,1,0))):.4f} = sqrt(a2 + G2 D2)")
print(f"   a third party of purity 0.5: at the midline {sum(off(a,D,1,.5,(0,0,1))):.4f} given back, square to the ring {sum(off(a,D,1,.5,(0,1,0))):.4f}")

# 5. equal sizes is a whole ring of polarizations; light along a line has no round part (bloch[1] = 0)
seen=set(); lines=0
for _ in range(300):
    b=bloch((one,ph())); assert b[2]==0 and b[0]**2+b[1]**2==1; seen.add(b)
print(f"5. |Ex| = |Ey|: {len(seen)} different polarizations drawn, {sum(1 for b in seen if b[1]!=0)} of them not along a line")

# 6. a round trip: on one ring the leftover is a sign; round a cone it is b2 of a turn (float for the cone)
import cmath
for _ in range(500):
    u=ph(); S=[(C(q()),C(q())*u) for _ in range(random.randint(3,9))]
    if any(nm(s)==0 for s in S): continue
    g=C(1)
    for i in range(len(S)): g=g*ip(S[i],S[(i+1)%len(S)])
    assert g.i==0
worst=0
for s in (0.2,0.5,0.8,1.0,1.7):
    N=20000; g=0j; w=0
    st=lambda j:(1,s*cmath.exp(2j*math.pi*j/N)); tot=0
    for j in range(N):
        x,y=st(j),st(j+1); o=x[0]*y[0]+x[1].conjugate()*y[1]; tot+=cmath.phase(o)
    worst=max(worst,abs(tot/(2*math.pi)-s*s/(1+s*s)))
print(f"6. closed walks on one ring: the leftover a sign, never anything between (exact); round five cones s2/(1+s2) of a turn, worst {worst:.0e} (float)")

# 7. a weak value is one number when both states are on the ring with what is measured, two when not
def weak(i,f):
    x=f[0].bar()*i[0]-f[1].bar()*i[1]; d=ip(f,i); w=x*d.bar(); return w.r/d.n(),w.i/d.n()
c=0
for _ in range(500):
    u=ph(); i,f=(one,C(q())*u),(one,C(q())*u); v=C(nz())*C(0,1)
    if ip(f,i).n(): assert weak(i,f)[1]==0
    g=(one,v*u)
    if i[1].n() and ip(g,i).n(): assert weak(i,g)[1]!=0; c+=1
print(f"7. weak values: on one ring no second part; with a quarter turn of phase between the states, one every time ({c})")

# 8. no shared phase: the sizes are left; a turn has no rule on the sizes, mixing over the phase has the buckets'
for _ in range(500):
    s=(one,C(q(),q())); b=bloch(s); m=[bloch((s[0],s[1]*u)) for u in (C(1),C(0,1),C(-1),C(0,-1))]
    assert [sum(x[j] for x in m)/4 for j in range(3)]==[0,0,b[2]]
print("8. 500 states averaged over the phase: a2 - b2 kept, the rest gone")

# 9. two meetings, whole: the third parties' overlaps multiply, sizes too
for _ in range(500):
    A,B=[(C(q(),q()),C(q(),q())) for _ in range(2)],[(C(q(),q()),C(q(),q())) for _ in range(2)]
    J=lambda k:[x*y for x in A[k] for y in B[k]]
    o=C(0)
    for x,y in zip(J(0),J(1)): o=o+x.bar()*y
    assert o.n()==ip(A[0],A[1]).n()*ip(B[0],B[1]).n()
print("9. 500 pairs of meetings: the joint overlap's size is the product of the two sizes, whatever the phases")

# 10. two spins, singlet, E(m, n) = -m.n: on one ring CHSH's most; another test wants more than one ring (float)
v=lambda th:(math.sin(th),0,math.cos(th)); E_=lambda m,n:-dot(m,n); P=math.pi
S=abs(E_(v(0),v(P/4))+E_(v(P/2),v(P/4))+E_(v(P/2),v(3*P/4))-E_(v(0),v(3*P/4)))
X=[(1,1,1,-1),(1,1,-1,1),(1,-1,1,1)]                       # Gisin's elegant form: 3 settings against 4
def best(plane,tries=60):
    top=0
    for _ in range(tries):
        def unit():
            x=[random.gauss(0,1),0 if plane else random.gauss(0,1),random.gauss(0,1)]; L=math.sqrt(dot(x,x)); return [y/L for y in x]
        A=[unit() for _ in range(3)]
        for _ in range(400):
            B=[[sum(X[i][k]*A[i][d] for i in range(3)) for d in range(3)] for k in range(4)]
            B=[[y/(math.sqrt(dot(b,b)) or 1) for y in b] for b in B]
            A=[[sum(X[i][k]*B[k][d] for k in range(4)) for d in range(3)] for i in range(3)]
            val=sum(math.sqrt(dot(a,a)) for a in A); A=[[y/(math.sqrt(dot(a,a)) or 1) for y in a] for a in A]
        top=max(top,val)
    return top
print(f"10. settings on one ring: CHSH {S:.4f} = 2 sqrt 2; the elegant form {best(True):.4f} on one ring, {best(False):.4f} = 4 sqrt 3 with the ball")
