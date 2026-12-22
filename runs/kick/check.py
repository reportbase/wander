"""What a kick does.  Exact checks for plans/kick.md: fractions, whole numbers and signs; a float step only in 3 and 4."""
import random
from fractions import Fraction as F
random.seed(1); R=lambda:F(random.randint(-60,60),random.randint(1,20)); M=lambda:F(random.randint(1,40),random.randint(1,10))
def kick(m1,m2,v1,v2,e=1): J=(1+e)*m1*m2/(m1+m2)*(v2-v1); return v1+J/m1,v2-J/m2,J
b=[0]*6; graz=0
for _ in range(5000):
    m1,m2,v1,v2,k=M(),M(),R(),R(),M(); w1,w2,J=kick(m1,m2,v1,v2)
    b[0]+= m1*w1+m2*w2!=m1*v1+m2*v2 or w1-w2!=-(v1-v2)               # total kept; the pair's rate has its sign turned
    b[1]+= kick(m1,m2,w1,w2)[:2]!=(v1,v2)                             # the same kick again undoes it
    b[2]+= kick(m1,m1,v1,v2)[:2]!=(v2,v1)                             # equal balls: each leaves with what the other brought
    b[3]+= kick(m1,m2,k*v1,k*v2)!=(k*w1,k*w2,k*J)                     # scale test: the kick scales, the shares do not
    x=R(); b[4]+= kick(m1,m2,v1+x,v2+x)[2]!=J                         # carried along by any common motion, the same kick
print("1. head on, two masses, 5,000: total or sign wrong",b[0],"; undone by the same kick, wrong",b[1],"; equal balls swap, wrong",b[2],
      "; scaled, wrong",b[3],"; the kick moves with the common motion, wrong",b[4])
# one ball after: whatever it leaves with, many arrivals would have given it (what the other brought makes up the rest)
bad=0
for _ in range(2000):
    m1,m2,w1,v1=M(),M(),R(),R(); v2=((m1+m2)*w1-(m1-m2)*v1)/(2*m2); bad+= kick(m1,m2,v1,v2)[0]!=w1
print("2. one ball leaving at any w could have come at any v, the other to match; no match found:",bad,"of 2,000")
# contact as a pair (x pressed, u rate): any push that only pushes back.  Count the share x/u through its join
def contact(f,u,h,cap=10**6):
    x=0.0; n=0; s=1
    while n<cap:
        u-=f(x)*h/2; x+=u*h
        u-=f(x)*h/2; n+=1
        if (u<0)!=(s<0): s=-s; cross.append(x)
        if x<=0 or x>=2: return x,u
    return x,u
import math
laws={'linear':lambda x:9*x,"Hertz x^1.5":lambda x:9*max(x,0)**1.5,'cube':lambda x:9*x**3+x,'steep':lambda x:math.sinh(5*x)}
for n,f in laws.items():
    out=[]
    for u in (0.2,0.7,1.3):
        cross=[]; x,v=contact(f,u,1e-4); out.append((round(v/u,3),len(cross)))
    print(f"3. {n:12s} (leaves at/came at, times through the join):",out)
hill=lambda x:0.5*math.pi*math.sin(math.pi*x)                         # a soft lump of height 1, x from 0 to 2
print("4. a soft lump, height 1, passed over at rate sqrt 2:",end=' ')
for u in (1.0,1.41,1.414,1.4143,1.42,2.0):
    cross=[]; x,v=contact(hill,u,1e-4); print(f"{u}: {'back' if x<=0 else 'over'} {v/u:+.3f}, {len(cross)}",end='; ')
print()
# with loss: the sign can be reached through sticking, so the size runs without a jump and the sign has its tie at e=0
print("5. with loss, J/(mu u) = 1+e for e from 1 to -1:",[str(1+F(e,4)) for e in (4,2,0,-2,-4)],"; sign turned for e>0, stuck at 0, passed for e<0")
# bounces one after another between a ball and a wall: signs only, whole numbers
print("6. heavy, light and wall, M/m = 100^k, kicks until none is left:",end=' ')
for k in range(5):
    m1,m2=100**k,1; p1,p2,D,n=-1,0,m1+m2,0                            # velocities as whole numbers over D^n, kept as a pair
    while True:
        if p1<p2: p1,p2=(m1-m2)*p1+2*m2*p2,(m2-m1)*p2+2*m1*p1
        elif p2<0: p2=-p2
        else: break
        n+=1
        if n>40: 
            s=max(abs(p1),abs(p2)).bit_length()-400
            if s>0: p1>>=s; p2>>=s                                    # kept to 400 bits; the signs are all that is asked
    print(n,end=' ')
print()
# two kicks in a row (ball on ball, then the wall), each speed weighed by the root of its mass, which is s = sqrt(m/M)
bad=0
for _ in range(2000):
    s=F(random.randint(1,99),100); m1,m2=1,s*s; P,Q=R(),R()
    if P*P+Q*Q==0: continue
    a,b_,_J=kick(m1,m2,P,Q/s); b_=-b_; p,q=a,b_*s                      # weighed pair after the two
    dot,cr=P*p+Q*q,P*q-Q*p
    bad+= p*p+q*q!=P*P+Q*Q or cr*(1-s*s)!=dot*(-2*s)                  # same length, turned by the slope 2s/(1-s^2)
print("7. two kicks make one turn, of slope 2s/(1-s^2), s = sqrt(m/M); wrong:",bad,"of 2,000")
# stuck (e=0): the two leave alike, and many arrivals leave the same way
m1,m2=F(1),F(3); print("8. stuck: arrivals (4,0), (1,1), (-2,2) all leave as",{kick(m1,m2,F(a),F(b),0)[:2] for a,b in((4,0),(1,1),(-2,2))})
