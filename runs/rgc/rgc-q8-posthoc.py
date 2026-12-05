# Post hoc for RGC Q8 (killed): what the loop's leftover half-slope actually is, to second order.
import importlib.util,sys
spec=importlib.util.spec_from_file_location('r','runs/rgc/rgc.py')
from fractions import Fraction as F
src=open('runs/rgc/rgc.py').read().split('# Q1, Q2')[0]; exec(src)
for eps in (F(1,100),F(1,1000),F(1,10000)):
    rat=set(); worst=0
    for g1,g2 in pairs[:200]:
        c=cross(g2,g1)
        if c==(0,0,0): continue
        A=sc(eps,g1); B=sc(eps,g2)
        g=comp(comp(comp(A,B),sc(-1,A)),sc(-1,B))
        k=dot(g,c)/dot(c,c)/eps**2      # coefficient along g2 x g1
        perp=add(g,sc(-k*eps**2,c)); worst=max(worst,float(max(abs(x) for x in perp)/eps**2))
        rat.add(round(float(k),6))
    print('eps',eps,' coefficient of eps^2 (g2 x g1):',sorted(rat)[:3],'...',sorted(rat)[-3:],' max off-line/eps^2',worst)
