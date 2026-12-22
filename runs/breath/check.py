"""A breath in and a breath out: exact checks for plans/breath.md.  Fractions throughout; the common 1/pi or 2/pi is left off."""
import random, math
from fractions import Fraction as F
random.seed(2); P=lambda n=40:F(random.randint(1,n),random.randint(1,n)); Q=lambda:P()*random.choice((1,-1))
f=lambda s,c,w:w/((s-c)**2+w*w)                                        # the Cauchy at place c, width w
N=4000; b=[0]*4
for _ in range(N):
    k,s=P(),P()
    if k==1 or s==1: continue
    b[0]+= f(1/s,0,k)/s**2!=f(s,0,1/k)                                  # the exchange takes width k to width 1/k
    b[1]+= f(F(1),0,k)!=f(F(1),0,1/k) or f(F(1),0,k)!=k/(1+k*k)        # the two are equal at the nexus
    b[2]+= f(s,0,k)==f(s,0,1/k)                                        # and nowhere else
    b[3]+= (1/k)*(k)!=1                                                # medians k and 1/k: their middle by ratio is 1
print("1. in k, out 1/k:",N,"cases. exchange carries one to the other, wrong",b[0],"; equal at the nexus, wrong",b[1],"; equal elsewhere",b[2])
g=lambda s:2/(1+s)**3; h=lambda s:1/(1+s)**2                            # a lopsided law and an even-in-shares one
bad=[0,0,0]
for _ in range(N):
    s,k=P(),P(); bad[0]+= g(1/s)/s**2==g(s) and s!=1; bad[1]+= h(1/s/k)/k/s**2!=h(s*k)*k
print("   lopsided law: its inverse equal at 1:",g(F(1))==g(F(1))/1,"; same law elsewhere",bad[0],"; law 1/(1+s)^2, in and out inverse too, wrong",bad[1])
def cm(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cd(a,b): n=b[0]**2+b[1]**2; return ((a[0]*b[0]+a[1]*b[1])/n,(a[1]*b[0]-a[0]*b[1])/n)
bad=0
for _ in range(N):                                                     # 2. a turn by t keeps the family: place and width go as one complex slope
    c,w,t,s=Q(),P(),Q(),Q()
    if 1+s*t==0: continue
    x=(s-t)/(1+s*t); jac=(1+t*t)/(1+s*t)**2                              # s = x (+) t
    z=cd((c+t,w),(1-c*t,-w*t)); bad+= f(x,c,w)*jac!=f(s,z[0],z[1])
print("2. a breath in at home turned to any place is a breath in there, wrong",bad)
D=lambda m:2*m/(1-m*m)
def H(c,w): z=(c,w); q=cm(z,z); return cd((2*c,2*w),(1-q[0],-q[1]))      # the handover of place and width together
bad=[0,0,0,0]
for _ in range(N):
    c,w,s=Q(),P(),Q()
    if abs(s)==1: continue
    o=-1/s; y=D(s)
    J=lambda s:abs((1-s*s)**2/(2*(1+s*s)))                # ds/dy
    z=H(c,w); A,B=f(s,c,w)*J(s),f(o,c,w)*J(o)
    bad[0]+= A+B!=f(y,*z)                                              # 3. out: the handover keeps the family
    p=A/(A+B); bad[1]+= not 0<p<1 or f(y,*z)*p!=A                       # in: halve, side taken at chance p, gives back the start
    p1=f(s,F(0),F(1))*J(s)/(f(s,F(0),F(1))*J(s)+f(o,F(0),F(1))*J(o)); bad[3]+= p1!=F(1,2)
print("3. out by the handover: a Cauchy goes to a Cauchy, wrong",bad[0],"; in by halving with the side put back, wrong",bad[1],"; on the stage the side is even, wrong",bad[3])
print("4. handovers for a breath at home to come within 1% of the stage:",end=' ')
for e in (4,8,16,32):
    c,w=0.0,2.0**-e; n=0
    while abs(w-1)>.01 or abs(c)>.01:
        z=complex(c,w); q=2*z/(1-z*z); c,w=q.real,q.imag; n+=1
    print(f"width 2^-{e}: {n}",end='; ')
print()
# 5. the ring in u = s (+) s: width k small is weight at the join, 1/k is weight at the nexus
r=lambda s,k:f(D(s),0,k)*2*(1+s*s)/(1-s*s)**2                             # density in s on the ring, two halves folded
ns=F(999,1000); print("5. on the ring, density over the stage's, at the join and by the nexus:",[(str(k),float(r(F(1,1000),k)*(1+F(1,1000)**2)/2),float(r(ns,k)*(1+ns*ns)/2)) for k in (F(1,8),F(1),F(8))])
