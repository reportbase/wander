"""OCT plan: the predictions derived before any run (singularity places, the limit and finite-K deficits under the even
weight, the simplex total). Theory only; no data, no quadrature race. Output quoted in plans/oct-plan.md."""
import mpmath as mp, math
mp.mp.dps=30
# Bernstein rho for a singularity at x (complex) relative to [-1,1]
def rho(x):
    x=mp.mpc(x); r=x+mp.sqrt(x*x-1); return max(abs(r),1/abs(r))
# simplex, Duffy: h=u, v=(1-u)w. u-slices: |x|^2 = u^2 + c(1-u)^2, c=w^2+(1-w)^2 in [1/2,1]
worst=10
for c in [0.5,0.6,0.75,0.9,1.0]:
    u=1j*mp.sqrt(c)/(1+1j*mp.sqrt(c)); worst=min(worst,rho(2*u-1))
print('simplex u-slices worst rho',worst)
# w-slices at fixed u: |x|^2 = u^2+(1-u)^2 (w^2+(1-w)^2): zeros where w^2+(1-w)^2 = -u^2/(1-u)^2
wr=10
for u in [0.01,0.1,0.3,0.5,0.7,0.9,0.99]:
    a=-(u/(1-u))**2  # 2w^2-2w+1 = a -> w = (2 ± sqrt(4-8(1-a)))/4
    w=(2+mp.sqrt(4-8*(1-a)))/4; wr=min(wr,rho(2*w-1))
print('simplex w-slices worst rho (u small -> poles of 2D chord)',wr)
print('half-slope q on [0,1]: rho', rho(2*(1j)-1))
# exact octant total check
f=lambda h,v: 1/(h*h+v*v+(1-h-v)**2)**1.5
print('simplex total', mp.quad(lambda h: mp.quad(lambda v: f(h,v),[0,1-h]),[0,1]), mp.pi/2)
# KL limit (bits) of equal-area cells vs even weight
Om=mp.pi/2
kl=mp.quad(lambda h: mp.quad(lambda v: (f(h,v)/Om)*mp.log(f(h,v)/Om/2,2),[0,1-h]),[0,1])
print('simplex limit deficit bits',kl)
g=lambda r: 4/(1+r*r)**2   # half-slope quarter disk, area pi/4, uniform density 4/pi
kl2=mp.quad(lambda r: (g(r)/Om)*mp.log(g(r)/Om/(4/mp.pi),2)*r*mp.pi/2,[0,1])
print('half-slope disk (equal t-area) limit deficit bits',kl2)
# exact finite-K deficits: simplex cut into m^2 equal triangles
def tri_cells(m):
    cells=[]
    for i in range(m):
        for j in range(m-i):
            cells.append(((i,j),(i+1,j),(i,j+1)))
            if i+j<m-1: cells.append(((i+1,j),(i+1,j+1),(i,j+1)))
    return cells
def tri_int(T,m):
    (a,b,c)=[(p[0]/m,p[1]/m) for p in T]
    # map unit triangle (s,t) -> a + s(b-a) + t(c-a), area factor
    J=abs((b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1]))
    return J*mp.quad(lambda s: mp.quad(lambda t: f(a[0]+s*(b[0]-a[0])+t*(c[0]-a[0]), a[1]+s*(b[1]-a[1])+t*(c[1]-a[1])),[0,1-s]),[0,1])
for m in (2,3,4):
    sh=[tri_int(T,m)/Om for T in tri_cells(m)]
    K=len(sh); H=-sum(p*mp.log(p,2) for p in sh)
    print('simplex m',m,'K_oct',K,'sum',mp.nstr(sum(sh),12),'deficit',mp.nstr(mp.log(K,2)-H,6),'max/min',mp.nstr(max(sh)/min(sh),4))
# 2D chord azimuth with K_az equal chord steps: deficit (BIT exact): chord j/(K-j) slopes
for K in (2,3,4):
    e=[0]+[mp.mpf(j)/(K-j) for j in range(1,K)]+[mp.inf]
    F=lambda x: 1 if x==mp.inf else 2/mp.pi*mp.atan(x)
    sh=[F(b)-F(a) for a,b in zip(e,e[1:])]
    print('chord azimuth K',K,'deficit',mp.nstr(mp.log(K,2)+sum(p*mp.log(p,2) for p in sh),6))
