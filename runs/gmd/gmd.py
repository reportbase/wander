# GMD: the geometric median as a take with no falloff. Predictions in plans/gmd-plan.md.
import random, mpmath as mp
from fractions import Fraction as F
mp.mp.dps=60
random.seed(1486)
def wz(P,x0=None,tol=mp.mpf('1e-48')):
    n=len(P); x=x0 or [sum(p[0] for p in P)/n, sum(p[1] for p in P)/n]
    for it in range(200000):
        num=[mp.mpf(0),mp.mpf(0)]; den=mp.mpf(0)
        for p in P:
            d=mp.sqrt((x[0]-p[0])**2+(x[1]-p[1])**2)
            if d<mp.mpf('1e-40'): return x,'onpoint'
            num[0]+=p[0]/d; num[1]+=p[1]/d; den+=1/d
        nx=[num[0]/den,num[1]/den]
        if mp.sqrt((nx[0]-x[0])**2+(nx[1]-x[1])**2)<tol: return nx,it
        x=nx
    return x,'slow'
def grad(x,P):
    gx=gy=mp.mpf(0)
    for p in P:
        d=mp.sqrt((x[0]-p[0])**2+(x[1]-p[1])**2); gx+=(x[0]-p[0])/d; gy+=(x[1]-p[1])/d
    return mp.sqrt(gx*gx+gy*gy)
def dist(a,b): return mp.sqrt((a[0]-b[0])**2+(a[1]-b[1])**2)
res={}
for n in (3,5,7,12):
    sets=[[[mp.mpf(random.uniform(-1,1)),mp.mpf(random.uniform(-1,1))] for _ in range(n)] for _ in range(200)]
    g1=g2=0; g3=0; g5=0; used=0; onpt=0; worstg1=mp.mpf(0); worstg2=mp.mpf(0); worstg5=mp.mpf(0); slow=0
    for P in sets:
        m,it=wz(P)
        if it=='onpoint': onpt+=1; continue
        if it=='slow': slow+=1; continue
        used+=1
        c=[sum(p[0] for p in P)/n,sum(p[1] for p in P)/n]
        i=0
        for lam in (mp.mpf('0.1'),mp.mpf(10),mp.mpf(1000),mp.mpf('1e9')):
            Q=[p[:] for p in P]; Q[i]=[m[0]+lam*(P[i][0]-m[0]), m[1]+lam*(P[i][1]-m[1])]
            # the old median balances Q exactly (G1 is then uniqueness/convexity); check the balance and a fresh solve
            worstg1=max(worstg1,grad(m,Q))
            c2=[sum(p[0] for p in Q)/n,sum(p[1] for p in Q)/n]
            exp=[c[0]+(lam-1)*(P[i][0]-m[0])/n, c[1]+(lam-1)*(P[i][1]-m[1])/n]
            worstg2=max(worstg2,dist(c2,exp))
        # fresh solve at lam=10 from the centroid, to confirm it returns to m
        Q=[p[:] for p in P]; Q[i]=[m[0]+10*(P[i][0]-m[0]), m[1]+10*(P[i][1]-m[1])]
        m2,_=wz(Q); worstg1=max(worstg1,dist(m2,m))
        # G3: move along ray from the centroid
        Q=[p[:] for p in P]; Q[i]=[c[0]+10*(P[i][0]-c[0]), c[1]+10*(P[i][1]-c[1])]
        m3,_=wz(Q)
        if dist(m3,m)>mp.mpf('1e-3'): g3+=1
        # G5: scale about m and about origin
        k=mp.mpf(7)
        Qm=[[m[0]+k*(p[0]-m[0]),m[1]+k*(p[1]-m[1])] for p in P]; worstg5=max(worstg5,grad(m,Qm))
        Qo=[[k*p[0],k*p[1]] for p in P]; worstg5=max(worstg5,grad([k*m[0],k*m[1]],Qo))
    res[n]=(used,onpt,slow,worstg1,worstg2,g3,worstg5)
    print(f'n={n}: sets used {used}, median on a point {onpt}, slow {slow}; G1 worst {mp.nstr(worstg1,3)}; G2 worst {mp.nstr(worstg2,3)}; G3 moved {g3}/{used}; G5 worst {mp.nstr(worstg5,3)}')
# G6: 1D
g6=True
for n in range(3,22,2):
    for _ in range(200):
        xs=[F(random.randint(-1000,1000),random.randint(1,50)) for _ in range(n)]
        s=sorted(xs); med=s[n//2]
        f=lambda x: sum(abs(x-v) for v in xs)
        best=min(xs,key=f)   # minimiser of a convex piecewise-linear sum lies at a data point
        g6 &= (best==med) and f(med)<f(med+F(1,10**9)) and f(med)<f(med-F(1,10**9))
print('G6 1D: minimiser is the order median, exactly:',g6)
# G7: halfspace depth of the geometric median, n=7
random.seed(7)
low=0;tot=0
for _ in range(200):
    P=[[mp.mpf(random.uniform(-1,1)),mp.mpf(random.uniform(-1,1))] for _ in range(7)]
    m,it=wz(P)
    if it in ('onpoint','slow'): continue
    tot+=1
    angs=sorted(float(mp.atan2(p[1]-m[1],p[0]-m[0])) for p in P)
    import math
    # depth: min over half-planes through m of points in the closed half-plane; test edge directions just past each point's angle
    best=7
    cands=[]
    for a in angs:
        for d in (-1e-9,1e-9): cands.append(a+math.pi/2+d); cands.append(a-math.pi/2+d)
    for th in cands:
        nx,ny=math.cos(th),math.sin(th)
        cnt=sum(1 for p in P if (float(p[0]-m[0])*nx+float(p[1]-m[1])*ny)>=0)
        best=min(best,cnt)
    if best<4: low+=1
print(f'G7 n=7: depth below 4 in {low}/{tot} sets ({100*low/tot:.1f}%)')
