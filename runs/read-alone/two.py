"""Two streams, each with a median of its own, brought together (R1753's follow-up; Tom, 22 Dec 2026: "a and b both have their own
nexus or median. bring a and b together into a relation space creates a new nexus between a and b").  Exact or by
quadrature; no data."""
from fractions import Fraction as F
import random, math
random.seed(7)
# 1. a pooled record's median lies between the two records' own, whatever the amounts
bad=0; moved=0
for _ in range(4000):
    n,m=random.randrange(1,40)*2+1,random.randrange(1,40)*2+1
    c=random.choice([0,3,10]); A=sorted(random.randrange(100) for _ in range(n)); B=sorted(random.randrange(100)+c for _ in range(m))
    med=lambda L:(F(L[(len(L)-1)//2])+L[len(L)//2])/2
    a,b,p=med(A),med(B),med(sorted(A+B)); bad+=not(min(a,b)<=p<=max(a,b))
print('1. pooled median outside the two own medians:',bad,'of 4000')
# 2. the same two medians, different amounts: the pooled median is not settled by them
def pooled(wa,ma,mb):                      # two half-Cauchys of medians ma, mb with amounts wa, 1-wa
    lo,hi=ma,mb
    for _ in range(80):
        x=(lo+hi)/2; h=(wa*math.atan(x/ma)+(1-wa)*math.atan(x/mb))*2/math.pi
        lo,hi=(x,hi) if h<.5 else (lo,x)
    return lo
print('2. own medians 1 and 4; pooled median at amounts 1/10, 1/2, 9/10 of the first:',[round(pooled(w,1,4),4) for w in(.1,.5,.9)])
# 3. the nexus a = b asks nothing of either median: scale both, the share is the same, exactly
print('3. share unmoved by scaling both:',all(F(b,a+b)==F(k*b,k*a+k*b) for a,b,k in[(random.randrange(1,99),random.randrange(1,99),random.randrange(2,99)) for _ in range(4000)]))
# 4. each stream measured in its own median: which is greater then falls half and half when each is symmetric in ln about its median
def pgreater(fa,Fb,n=20000):               # P(b/mb > a/ma), a's density per unit of ln, b's cdf in ln
    L=40; d=2*L/n; return sum(fa(-L+(i+.5)*d)*(1-Fb(-L+(i+.5)*d))*d for i in range(n))
sech=lambda t:1/(math.pi*math.cosh(t)); Fc=lambda t:2/math.pi*math.atan(math.exp(t))
sl=lambda t:.5*math.exp(-abs(t)); Fl=lambda t:.5*math.exp(t) if t<0 else 1-.5*math.exp(-t)
ln2=math.log(2)
ex=lambda t:0. if t>8 else ln2*math.exp(t-ln2*math.exp(t))
uni=lambda t:0. if t>ln2 else .5*math.exp(t); Fu=lambda t:1. if t>ln2 else .5*math.exp(t); Fe=lambda t:1. if t>8 else 1-math.exp(-ln2*math.exp(t))
print('4. P(b over a), each in its own median: Cauchy/Cauchy %.6f, Laplace/Cauchy %.6f, exponential/uniform %.6f, exponential/exponential %.6f'%(pgreater(sech,Fc),pgreater(sl,Fc),pgreater(ex,Fu),pgreater(ex,Fe)))
# 5. a plank: the level point is between, divides the link as b : a, is the middle only when a = b, and grouping three does not matter
ok=mid=0
for _ in range(4000):
    a,b,c=[random.randrange(1,60) for _ in range(3)]; x,y,z=0,F(random.randrange(1,50)),F(random.randrange(50,99))
    P=lambda m,p,n,q:(m+n,F(m*p+n*q)/(m+n)); t=P(a,x,b,y); ok+=(0<t[1]<y) and (t[1]-x)*a==(y-t[1])*b and P(*t,c,z)==P(a,x,*P(b,y,c,z)); mid+=(t[1]==y/2)==(a==b)
print('5. level point between, dividing as b : a, grouping free:',ok,'of 4000; the middle exactly when a = b:',mid,'of 4000')
