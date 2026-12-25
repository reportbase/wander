"""After the fact (plans/growing-body.md): where G5 settles, a largest hit, and the step taken from home's last step alone. Seconds."""
import numpy as np
from fractions import Fraction as F
R=np.random.default_rng(2); rms=lambda x: float(np.sqrt(np.mean(np.square(x))))
s=[]
for _ in range(40):                                   # sizes in order, the i-th largest as (i-th arrival)^(-6/5): the law with no end
    m=np.cumsum(R.exponential(size=(500,20000)),1)**(-6/5); s.append(((m**2).sum(1)/m.sum(1)**2).mean())
print(f'1. No end to the hits: off by {np.sqrt(np.mean(s)):.3f}, foretold {np.sqrt(1/6):.3f}')
print('2. A largest hit, a thousand or a million times the least. Off by, after 100, 1,000, 10,000 hits, and as so many like hits')
for top in (1e3,1e6):
    o=[]
    for n in (100,1000,10000):
        lo=top**(-5/6); m=(lo+(1-lo)*R.random((1000,n)))**(-6/5); o.append(np.sqrt(((m**2).sum(1)/m.sum(1)**2).mean()))
    print(f'   {top:9.0f}: '+' '.join(f'{x:.3f}' for x in o)+'   '+' '.join(f'{1/x**2:.0f}' for x in o))
a=b=F(1); ok=True                                     # steps in shares of the push: 1/(i+1), and the next from the last alone
for i in range(1,200): a=a/(1+a); ok&=(a==F(1,i+1))
print('3. The next step from the last alone, s to s/(1 + s), is 1/n in fractions:',ok)
c=np.sqrt(np.pi/2); v=R.standard_normal(4000); st=c
for i in range(1000): st=st/(1+st/c); v+=st*np.sign(R.standard_normal(4000)-v)
print(f'   so home and its last step, told the side only, are off after 1,000 by {rms(v):.4f}; the record weighed, {np.sqrt(np.pi/2000):.4f}')
print('4. Knocked between hits as well. Off by, after 10, 100, 1,000, 10,000 hits')
for nm,push in (('by a push of one, which a heavy body feels less',1),('by one in speed, whatever its weight',0)):
    v=R.standard_normal(4000); o=[]
    for i in range(1,10001):
        v+=R.standard_normal(4000)/(i if push else 1); v+=(R.standard_normal(4000)-v)/(i+1)
        if i in (10,100,1000,10000): o.append(rms(v))
    print(f'   {nm:50}'+' '.join(f'{x:7.3f}' for x in o))
print('5. The same body, its hits taken in another order: the same speed to the last figure in fractions:',end=' ')
u=[F(int(x),50) for x in R.integers(-99,99,60)]
def body(u):
    v,M=u[0],F(1)
    for x in u[1:]: M+=1; v+=(x-v)/M
    return v
print(body(u)==body(sorted(u)),'; so no hit can be told from the body afterwards')
