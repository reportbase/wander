"""Checks for the cold read of section 13 of papers/reads-and-writes-physics.md (28 Dec 2026).
Each part is named in plans/physics-cold-15.md by its number. No dataset is opened."""
import math, random
import numpy as np
from fractions import Fraction as F
rng=np.random.default_rng(15)
print("[1] K = 2^n places by log2 K reads; bits left by one read of K:", {K:math.log2(K) for K in (2,4,64)})
print("[2] a slope given: share arctan(1/2)/(pi/2) =", math.atan(.5)/(math.pi/2))
# 3 median edge shift: chance that votes hold etc: score efficiencies
t=np.linspace(-1,1,2000001)[1:-1]*math.pi/2; s=np.tan(t)
# u = ln|s|, density sech(u)/pi. score for location = tanh(u). info = 1/2. sign info = (2 f(0))^2 = (2/pi)^2
fi=.5; si=(2/math.pi)**2; var=math.pi**2/4
print("[3] ln s under the turn: Fisher %.4f; median eff %.4f; mean eff %.4f; 8/pi^2 %.4f; sqrt(8)/pi %.4f"%(fi,si/fi,1/var/fi,8/math.pi**2,math.sqrt(8)/math.pi))
print("    so the rational score's RMS is %.4f of the median's or mean's, the mean's and the median's tie"%(math.sqrt(8)/math.pi))
print("[4] Pareto split at the geometric middle: share above = 1/(1+q), q=(E2/E1)^((g-1)/2) ; check numerically")
E1,E2,g=8,32,3.1; x=np.linspace(0,1,1000001); 
def cdf(E): return (E1**(1-g)-E**(1-g))/(E1**(1-g)-E2**(1-g))
print("   ",1-cdf(math.sqrt(E1*E2)), 1/(1+(E2/E1)**((g-1)/2)))
print("[5] dipole share: rate 1+r cos(a-p), share of the half centred on 0 minus the other half = (2r/pi)... amplitude:")
r,p=.1,.7; a=np.linspace(-math.pi,math.pi,2000001); f=(1+r*np.cos(a-p))/(2*math.pi); d=a[1]-a[0]
print("    share-1/2 =",f[np.abs(a)<math.pi/2].sum()*d-.5," r cos p/pi =",r*math.cos(p)/math.pi," difference of shares = 2r cos p/pi =",2*r*math.cos(p)/math.pi)
print("[6] exponential: median's efficiency for the scale = ln2^2/(... )", math.log(2)**2/(0.25/ (0.5**2)) )
print("[7] cavity: transmission in u=tan(d/2) against (heat width w)/(heat width 1), w=(1-R)/(1+R)")
R=.9; w=(1-R)/(1+R); u=.37; delt=2*math.atan(u); Fc=4*R/(1-R)**2
print("    Airy",1/(1+Fc*math.sin(delt/2)**2)," ratio (1+u^2)/(1+u^2/w^2)",(1+u*u)/(1+(u/w)**2)," normalised heats' ratio times w", w*(w/(w*w+u*u))/(1/(1+u*u)))
fin=math.pi*math.sqrt(R)/(1-R); print("    contrast",((1+R)/(1-R))**2," 1+(2F/pi)^2",1+(2*fin/math.pi)**2)
print("[8] totals: 1/(h^2+(1-h)^2) over 0..1 =",sum(1/(h*h+(1-h)**2) for h in (np.arange(100000)+.5)/1e5)/1e5, "pi/2",math.pi/2)
print("    poles (1+-i)/2: rho on [-1,1]: z=+-i, rho=1+sqrt2, error a node rho^-2 =",(1+math.sqrt(2))**-2)
h=F(1,3)
print("[9] third derivative of 1/(h^2+(1-h)^2) at 0 and 1 (Simpson's m^-4 term):")
import sympy as sp
H=sp.symbols('h'); e=1/(H**2+(1-H)**2); print("   ",[sp.diff(e,H,3).subs(H,v) for v in (0,1)])
print("[10] 1/sqrt(1-x^2): Gauss-Legendre n=40 on [-1,1], half of it, error:")
x,wt=np.polynomial.legendre.leggauss(40); print("   ",abs((wt/np.sqrt(1-x*x)).sum()/2-math.pi/2), "relative to pi:",abs((wt/np.sqrt(1-x*x)).sum()-math.pi))
print("[11] Eisenstein stage 1/(1+s+s^2) on 0..inf, lower quartile:")
I=lambda z:2/math.sqrt(3)*(math.atan((2*z+1)/math.sqrt(3))-math.pi/6)
T=2/math.sqrt(3)*(math.pi/2-math.pi/6); lo,hi=0,1
for _ in range(60):
    m=(lo+hi)/2; lo,hi=(m,hi) if I(m)<T/4 else (lo,m)
print("   ",lo)
print("[12] 1/(1+5s^2): median on 0..inf",1/math.sqrt(5)); 
eps=(1+math.sqrt(2)); print("    x in [1, eps^2): sqrt? median of dx/x on [1,eps^2) =",eps," on [1,eps) =",math.sqrt(eps))
th=2**(1/3); print("    cubic unit 1/(theta-1)=",1/(th-1), " ^(3/4) =",(1/(th-1))**.75)
print("[13] Rudnick-Waxman 2/lnX: at 1e8 %.4f, 1e7 %.4f, against the slope measured, .092"%(2/math.log(1e8),2/math.log(1e7)))
print("[14] beam's contrast (n-m)/sqrt(n+m), 10000 Poisson pairs of 50:", np.std([(a-b)/math.sqrt(a+b) for a,b in rng.poisson(50,(10000,2))]))
print("[15] lighthouse: integrated over the foot, two flashes D apart give y/(4y^2+D^2) up to a factor; what is left times y^-p:")
for p in (0,1,2):
    g=lambda y:y/(4*y*y+1)*y**-p
    out=[]
    for lo,hi in ((1e-3,1e3),(1e-6,1e6),(1e-9,1e9)):
        ys=np.geomspace(lo,hi,400001); out.append(np.trapezoid(g(ys)*ys,np.log(ys)))
    print("    y^-%d: %.3f %.3f %.3f"%(p,*out),"(settles)" if out[2]-out[1]<1e-3 else "(grows without end)")
print("    at large y, N flashes go as y^(1-N-p): three flashes settle for p = 0, 1 and 2 there; near nought as y^(N-1-p)... settles for N = 3")
print("[16] wrong-way contacts: 75 of 1.29e6 =",75/1.29e6," 95 of 2.04e6 =",95/2.04e6)
print("[17] sphere: the mean polar angle on a hemisphere is 1 rad, tan 1 = %.4f, %.3f of sqrt3"%(math.tan(1),math.tan(1)/math.sqrt(3)))
print("[18] 14 or more of 20 by chance:",sum(math.comb(20,k) for k in range(14,21))/2**20)
print("[19] half-plane Poisson kernel over the subtended angle's density:")
y,xx=1.3,.4; tt=np.linspace(-3,3,7); th=np.arctan((tt-xx)/y); h=1e-6
dth=(np.arctan((tt+h-xx)/y)-np.arctan((tt-h-xx)/y))/(2*h); P=y/(math.pi*(y*y+(tt-xx)**2)); print("   ",np.round(dth/P,6)," pi =",math.pi)
print("[20] wrapped Cauchy: the mean direction's length is rho, so it settles; rho=.5, N=1e2..1e6:")
z0=.5
for N in (100,10000,1000000):
    w=np.exp(1j*rng.uniform(0,2*math.pi,N)); z=(w+z0)/(1+z0*w); print("    ",N,abs(z.mean()))
