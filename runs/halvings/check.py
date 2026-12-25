"""J and the halvings (plans/halvings.md). J(K) = 1 - sinc^2(pi/2K). A place is pi/K wide, the ring 2 pi round. Exact, but for D and E."""
import math
import numpy as np, sympy as sp
J=lambda K:1-(math.sin(math.pi/(2*K))/(math.pi/(2*K)))**2
rng=np.random.default_rng(1)
print("A. held at K = held at 2K x cos^2(home's step), the step pi/4K, from the middle of a place to the middle of either half")
for K in (2,3,4,8):
    s=math.pi/(4*K); p=1.
    for i in range(40): p*=math.cos(s/2**i)**2
    print(f"   K = {K}: held {1-J(K):.6f}   one halving {(1-J(2*K))*math.cos(s)**2:.6f}   all the steps still to come {p:.6f}"); assert abs(p-1+J(K))<1e-12
x=sp.symbols('x',positive=True); assert sp.simplify(sp.expand_trig(sp.sin(2*x)/(2*x)-sp.cos(x)*sp.sin(x)/x))==0
print("   the same in ratios: 1/(1 + T^2) each, T half the place about to be cut as its edge sees it, halved each time by one square root")
for K in (2,3,8):
    T=math.tan(math.pi/(4*K)); p=1.
    for i in range(25): p/=1+T*T; T=T/(1+math.sqrt(1+T*T))
    print(f"   K = {K}: first T {math.tan(math.pi/(4*K)):.6f}   product {p:.6f}"); assert abs(p-1+J(K))<1e-12
print("B. held x pi^2, a number had with roots alone, on its way to pi^2 = %.6f"%math.pi**2)
for K in (2,3,4,6,8,16):
    v=sp.nsimplify(sp.sqrtdenest(sp.radsimp((2*K*sp.sin(sp.pi/(2*K)))**2))); v=sp.simplify(v.rewrite(sp.sqrt)) if K<=8 else v
    print(f"   K = {K:2d}: {float(v):.6f}  {v if K<=6 else ''}")
print("C. fine reads: J against the sum of the squares of the steps still to come, and the part of J the next halving takes")
for K in (2,4,16,64):
    s=math.pi/(4*K); print(f"   K = {K:2d}: J {J(K):.7f}   sum {s*s*4/3:.7f}   next halving takes {1-J(2*K)/J(K):.4f}")
print("D. the sides still untold are even and say nothing of each other: a million places, K = 2, the first six halvings")
u=rng.uniform(-math.pi/4,math.pi/4,10**6); h=np.zeros(u.size); S=[]
for i in range(6): g=np.where(u>h,1.,-1.); S.append(g); h+=g*math.pi/8/2**i
C=np.corrcoef(S); print("   largest correlation of two sides %.4f"%np.abs(C-np.eye(6)).max(),"  means of cos: 'where in the place' %.5f, its product %.5f"%(np.mean(np.cos(u)),math.sqrt(1-J(2))))
print("E. K = 2, home alone, one step s = m toward the side told, a bell's move m: missed before the next read, over M; and home at the middle of the place kept")
for m in (.2,.02):
    d=rng.uniform(-3*m,3*m,40000); q=[]
    for t in range(1500):
        d=d-m*np.sign(d)+m*rng.standard_normal(d.size)
        if t>300: q.append(np.mean(np.cos(d)))
    M=1-math.exp(-m*m); print(f"   m = {m}: a step of m {(1-np.mean(q)**2)/M:.3f}   middle of the place, K = 2: {(1-(1-J(2))*(1-M))/M:.2f}   K without end 1")
print("F. a thing that jumps by 0.2 one read in ten and else rests, K found with shares 1.5 up and down: K after 50, 100, 200 reads")
N=4000; d=rng.uniform(-math.pi,math.pi,N); k=np.full(N,2.); out=[]
for t in range(200):
    K=np.maximum(2,np.round(k)); s=math.pi/K; i=np.floor(d/s); inn=(i==0)|(i==-1); d=d-(i+.5)*s; k=np.maximum(2,np.where(inn,k*1.5,k/1.5))
    d=d+.2*rng.standard_normal(N)*(rng.random(N)<.1); d=(d+math.pi)%(2*math.pi)-math.pi
    if t+1 in (50,100,200): out.append("%.2g"%np.median(k))
print("  ",out)
print("G. the balance of plans/j-write.md for small shares, J over M, by the law of moving (the root of its mean square 1)")
from scipy import stats
from scipy.integrate import quad
from scipy.optimize import brentq
for nm,F in (("bell",stats.norm.cdf),("one size",lambda x:.5*(x>=-1)+.5*(x>=1)),("even",stats.uniform(-3**.5,2*3**.5).cdf),("falling off alike",stats.laplace(0,2**-.5).cdf)):
    E_=lambda s,n:np.mean([F(n*s-e)-F(-n*s-e) for e in (np.arange(4001)+.5)/4001*s-s/2])-.5
    r=[brentq(lambda s:E_(s,n),.02,4) for n in (1,2)]; print(f"   {nm:18s} one place either side as beside home: width {r[0]:.3f} J/M {r[0]**2/12:.4f}   two: {r[1]**2/12:.4f}")
print("H. K = 2, sharp, one step s: the mean of d^2 against s, over that at s = m")
def msq(s,jump,T=3000,N=20000):
    g=np.random.default_rng(7); d=np.zeros(N); a=0.
    for t in range(T):
        d=d-s*np.where(d>0,1,-1); mv=g.standard_normal(N)
        if jump: mv=mv*(g.random(N)<.1)*10**.5
        d+=mv
        if t>=500: a+=np.mean(d*d)
    return a/(T-500)
from concurrent.futures import ProcessPoolExecutor
if __name__=="__main__":
    S=(.9,1,1.05,1.1,1.2,1.4,1.6)
    with ProcessPoolExecutor(4) as ex: V=list(ex.map(msq,S*2,[False]*7+[True]*7))
    for j,nm in enumerate(("a bell's move","jumps one read in ten")): print(f"   {nm:22s}","  ".join(f"{s}: {v/V[7*j+1]:.3f}" for s,v in zip(S,V[7*j:])))
