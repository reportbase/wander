"""Does a kick keep as plans/keeper.md says?  Exact checks for plans/kick-keeper.md: fractions; a float step only in 5."""
import random
from fractions import Fraction as F
random.seed(1); Q=lambda:F(random.randint(1,40),random.randint(1,40))*random.choice((1,-1)); M=lambda:F(random.randint(1,40),random.randint(1,9))
D=lambda m:2*m/(1-m*m)                                                 # the handover, a slope added to itself
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
def meet(v1,v2,m1,m2,n,e=1):                                          # a push along n, closing rate along n turned to -e of it
    J=-(1+e)*dot([a-b for a,b in zip(v1,v2)],n)/dot(n,n)*m1*m2/(m1+m2); return [a+J*x/m1 for a,x in zip(v1,n)],[a-J*x/m2 for a,x in zip(v2,n)]
b=[0]*7; N=4000
for _ in range(N):
    m1,m2,m,u,c=M(),M(),Q(),M(),(Q(),Q())
    if abs(m)==1: continue
    T=m1+m2; v1,v2=[m2/T*u,F(0)],[-m1/T*u,F(0)]                        # the pair's own frame: both on one line, home
    w1,w2=meet(v1,v2,m1,m2,(1,m)); back=w1[0]<0
    b[0]+= w1[1]/w1[0]!=D(m) or w2[1]/w2[0]!=D(m)                      # each leaves on the push's line added to itself
    b[1]+= (w1[1]-v1[1])/(w1[0]-v1[0])!=m or (w2[1]-v2[1])/(w2[0]-v2[0])!=m   # what each gained lies on the push's line
    b[2]+= back!=(abs(m)<1)                                            # comes back iff the push is this side of the corner
    x1,_=meet(v1,v2,m1,m2,(1,-1/m)); b[3]+= x1!=[-w1[0],-w1[1]]          # the other half: same line, the other way along it
    p,q=[a+k for a,k in zip(v1,c)],[a+k for a,k in zip(v2,c)]; p2,q2=meet(p,q,m1,m2,(1,m))
    b[4]+= [a-k for a,k in zip(p2,p)]!=[a-k for a,k in zip(w1,v1)]       # carried along by any common motion, the same gain
    r1,r2=meet([u,F(0)],[F(0),F(0)],m1,m2,(1,m)); b[5]+= r2[1]/r2[0]!=m  # a ball struck at rest leaves on the push's line itself
print("1.",N,"kicks, any two masses. Line after = push's line added to itself, wrong",b[0],"; gain on the push's line, wrong",b[1],"; back iff |m|<1, wrong",b[2])
print("   the other half gives the same line the other way, wrong",b[3],"; same gain in any frame, wrong",b[4],"; struck at rest, leaves on m, wrong",b[5])
bad=0                                                                  # in space, and for ANY change that keeps the speed (a pull too): v' any vector as long as v
for _ in range(2000):
    v=[Q(),Q(),Q()]; n=[Q(),Q(),Q()]; k=2*dot(v,n)/dot(n,n); w=[a-k*x for a,x in zip(v,n)]; j=[a-c for a,c in zip(w,v)]
    cv=dot(j,v)**2; sj=dot(j,j)*dot(v,v)-cv; m2_=F(sj,1)/cv if cv else None                     # squares of slopes, to stay in fractions
    if not cv or m2_==1 or dot(w,v)==0: continue
    s2=(dot(w,w)*dot(v,v)-dot(w,v)**2)/dot(w,v)**2; bad+= s2!=4*m2_/(1-m2_)**2 or (dot(w,v)<0)!=(m2_<1)
print("2. in space, any change keeping the speed: line after = gain's line added to itself, wrong",bad)
bad=0                                                                  # 3. with loss: closing rate comes back at e of itself
for _ in range(3000):
    e=F(random.randint(1,20),20); m=Q(); a=F(1); 
    if m*m==e: continue
    w,_x=meet([a,F(0)],[F(0),F(0)],F(1),F(10**9),(1,m),e); w=[1-(1+e)/(1+m*m),-(1+e)*m/(1+m*m)]; o=-e/m; z=[1-(1+e)/(1+o*o),-(1+e)*o/(1+o*o)]
    bad+= w[1]*z[0]!=w[0]*z[1] or (w[0]<0)!=(m*m<e) or (z[0]<0)==(w[0]<0)
print("3. with loss e: two pushes, m and -e/m, still share a line, parted at |m| = sqrt e, wrong",bad)
bad=0                                                                  # 4. a row of kicks: lines s -> (n+n)-s, never s+s again
add=lambda a,b:(a+b)/(1-a*b) if a*b!=1 else None
for _ in range(2000):
    v=[F(1),F(0)]; s=F(0)
    for _k in range(5):
        n=Q(); k=2*dot(v,(1,n))/(1+n*n); v=[v[0]-k,v[1]-k*n]
        d=add(n,n); s=add(d,-s) if d is not None and s is not None else None
        if s is None or v[0]==0: break
        bad+= v[1]/v[0]!=s
print("4. rows of 5 kicks off heavy things: the line is each push doubled, added and taken in turn, wrong",bad)
import math                                                            # 5. a pull: orbit followed in floats
def pull(g):                                                           # g = GM/(b v^2), b = v = 1
    x,y,u,w=-3000.0,1.0,1.0,0.0; u=math.sqrt(1+2*g/math.hypot(x,y)); y=1/u
    a=lambda x,y:(-g*x/(x*x+y*y)**1.5,-g*y/(x*x+y*y)**1.5); ax,ay=a(x,y); v0=(u,w)
    while x*x+y*y<9.1e6:
        r=math.hypot(x,y); h=0.002*r**1.0 if r>0.05 else 1e-4*1.0; h=min(h,0.002*r*math.sqrt(r/(g+r)))
        u+=ax*h/2; w+=ay*h/2; x+=u*h; y+=w*h; ax,ay=a(x,y); u+=ax*h/2; w+=ay*h/2
    return (w-v0[1])/(u-v0[0]),w/u,u<0
print("5. pulls:",end=' ')
for g in (0.3,0.7,1.5,3.0):
    m,s,back=pull(g); print(f"GM/bv2={g}: gain's line {m:+.4f} (1/g = {1/g:.4f}), line after {s:+.4f}, doubled {D(m):+.4f}, back {back}",end='; ')
print()
