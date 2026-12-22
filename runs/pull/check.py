"""What a pull does.  Checks for plans/pull.md: 1 and 2 exact; 3, 4 and 5 step a path in floats."""
import random, math
from fractions import Fraction as F
random.seed(2); R=lambda:F(random.randint(-60,60),random.randint(1,20)); M=lambda:F(random.randint(1,40),random.randint(1,10))
turn=lambda s:((1-s*s)/(1+s*s),2*s/(1+s*s))                            # the turn whose half has slope s: no root, no angle
rot=lambda t,v:(t[0]*v[0]-t[1]*v[1],t[1]*v[0]+t[0]*v[1])
w=[0]*4
for _ in range(3000):
    m1,m2,s=M(),M(),M(); v1,v2=(R(),R()),(R(),R()); T=m1+m2
    c=[(m1*a+m2*b)/T for a,b in zip(v1,v2)]; u=[a-b for a,b in zip(v1,v2)]; z=rot(turn(s),u)
    x1=[c[i]+m2/T*z[i] for i in(0,1)]; x2=[c[i]-m1/T*z[i] for i in(0,1)]
    p1=[m1*(x1[i]-v1[i]) for i in(0,1)]; p2=[m2*(x2[i]-v2[i]) for i in(0,1)]
    w[0]+= p1!=[-a for a in p2]                                       # what one gains the other loses
    E=lambda m,v:m*(v[0]**2+v[1]**2)/2
    w[1]+= E(m1,x1)-E(m1,v1)!=-(E(m2,x2)-E(m2,v2))                    # and so with the energy, before to after
    d=[z[i]-u[i] for i in(0,1)]
    w[2]+= d[0]*z[0]+d[1]*z[1]!=-(d[0]*u[0]+d[1]*u[1]) or -d[1]*z[0]+d[0]*z[1]!=-d[1]*u[0]+d[0]*u[1]
    t=M()                                                             # one bend after another: slopes add as tangents do
    if s*t!=1:
        a=rot(turn(t),z); b=rot(turn((s+t)/(1-s*t)),u); w[3]+= a!=b
print("1. two bodies pass, 3,000: motion not passed on",w[0],"; energy not passed on",w[1],"; along its own push not turned over, or across it not kept",w[2],"; bends not composed by tangent addition",w[3])
print("2. bend for share s = GM/(b v^2), its cosine:",{str(s):str(turn(s)[0]) for s in(F(0),F(1,2),F(1),F(2),F(100))})
def path(acc,b,v=1.0,far=1e6,h0=4e-3,cap=4*10**6):
    x,y,p,q=-far,b,v,0.; n=0; P=[]
    def f(x,y): r=math.hypot(x,y); a=acc(r)/r; return -a*x,-a*y
    ax,ay=f(x,y); rmin=(1e9,0,0); th=0; ang=math.atan2(y,x); e=0
    while n<cap:
        r=math.hypot(x,y); h=h0*r/max(1,math.hypot(p,q))
        # one step of fourth order (Yoshida), so the ends can be believed to six places or so
        for k in (1.3512071919596578,-1.7024143839193153,1.3512071919596578):
            p+=ax*h*k/2;q+=ay*h*k/2;x+=p*h*k;y+=q*h*k;ax,ay=f(x,y);p+=ax*h*k/2;q+=ay*h*k/2
        n+=1; P.append((x,y,p,q)); r2=math.hypot(x,y); a2=math.atan2(y,x); d=a2-ang; d-=2*math.pi*round(d/(2*math.pi)); th+=d; ang=a2
        if r2<rmin[0]: rmin=(r2,x,y)
        if r2>far and x*p+y*q>0: break
    return P,rmin,th
def report(acc,b):
    P,rm,th=path(acc,b); nx,ny=rm[1]/rm[0],rm[2]/rm[0]; s=[1 if p*nx+q*ny>0 else -1 for _,_,p,q in P]
    return P,sum(a!=c for a,c in zip(s,s[1:])),th
inv=lambda k:(lambda r:k/r**2)
print("3. pulls: law, b: slope of half the bend, times round for the motion toward the nearest point (speed after/before)")
for name,acc,bs in (("no pull",lambda r:0.,(1.,)),("inverse square, slope should be 1/b",inv(1.),(4.,2.,1.,.5,.2,.01)),("a push, inverse square",inv(-1.),(2.,1.,.5)),
        ("softened",lambda r:r/(r*r+1)**1.5,(2.,.5)),("dying off",lambda r:math.exp(-r)*(1+1/r)/r,(2.,.5)),
        ("inverse cube, k=1",lambda r:1/r**3,(2.,1.1,1.01,1.001))):
    out=[]
    for b in bs:
        P,c,th=report(acc,b); bend=abs(th)-math.pi
        out.append(f"{b}: {math.tan(bend/2):.5f} x{c} ({math.hypot(*P[-1][2:]):.6f})")
    print("  ",name,"|",'; '.join(out))
print("   inverse cube, whole turns swept past straight on, 1/(2 sqrt(1-1/b^2)) - 1/2:",[round(.5/math.sqrt(1-1/b**2)-.5,3) for b in(2.,1.1,1.01,1.001)])
print("4. thrown straight up from r=1 against 1/r^2; it is back or gone:",end=' ')
for v in (.5,1.,1.4,1.41,1.4143,1.5,2.):
    r,u,n=1.,v,0; top=None
    while r>=1 and r<1e5:
        h=1e-3*r**1.5; u-=h/2/r**2; r+=h*u; u-=h/2/r**2
        if u<0 and n==0: n=1
    print(f"{v}: {'back '+format(u/v,'+.3f') if n else 'gone'}, {n}",end='; ')
print()
print("5. an orbit let run for one period (start r=1, across at v):",end=' ')
for v in (.8,1.,1.2):
    x,y,p,q=1.,0.,0.,v; a=1/(2-v*v); N=40000; h=2*math.pi*a**1.5/N; tot=0; ang=0; mx=0; g=lambda x,y:(x*x+y*y)**-1.5
    P0=(x,y,p,q); s=1; c=0
    for _ in range(N):
        k=g(x,y); p-=x*k*h/2; q-=y*k*h/2; x+=p*h; y+=q*h; k=g(x,y); p-=x*k*h/2; q-=y*k*h/2
        d=math.atan2(q,p)-math.pi/2-ang; d-=2*math.pi*round(d/2/math.pi); ang+=d
        mx=max(mx,math.hypot(p-P0[2],q-P0[3]))
    print(f"v={v}: off by {max(abs(a-b) for a,b in zip((x,y,p,q),P0)):.0e}, motion turned {ang/2/math.pi:.4f} times, passed on at most {mx:.2f} and then all of it back",end='; ')
print()
