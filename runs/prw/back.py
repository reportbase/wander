# P1: a path of 200 contacts sent back, at 60 decimal places. Exact figures of the turn by halving, no angle.
from mpmath import mp, mpf, sqrt
import random,sys
mp.dps=int(sys.argv[1]); random.seed(5)
SP=mpf(22)/10; H=sqrt(mpf(3))/2
L=[(SP*(i+mpf(j)/2),SP*H*j) for i in range(-5,6) for j in range(-5,6) if (i or j) and i*i+i*j+j*j<=16]
def tab(K):
    c,s=mpf(0),mpf(1); m=2*K
    while m>1: c2=sqrt((1+c)/2); c,s=c2,s/(2*c2); m//=2
    o=[]; C,Z=mpf(1),mpf(0)
    for j in range(2*K+1): o.append((C,Z)); C,Z=C*c-Z*s,C*s+Z*c
    return o[0::2],o[1::2]
def fly(x,u):
    b=None
    for l in L:
        dx,dy=x[0]-l[0],x[1]-l[1]; p=dx*u[0]+dy*u[1]
        if p>=0: continue
        h=dx*u[1]-dy*u[0]; q=1-h*h
        if q<=0: continue
        t=-p-sqrt(q)
        if t>mpf(10)**-20 and (b is None or t<b[0]): b=(t,l)
    t,l=b; return (x[0]+t*u[0]-l[0],x[1]+t*u[1]-l[1]),l
def hit(x,u,ed,mi):
    w=(-u[0],-u[1]); c=w[0]*x[0]+w[1]*x[1]; s=w[0]*x[1]-w[1]*x[0]; g=1 if s>=0 else -1; s=abs(s)
    j=max(i for i in range(len(mi)) if s*ed[i][0]-c*ed[i][1]>=0)
    C,Z=mi[j]; Z*=g; n=(w[0]*C-w[1]*Z,w[1]*C+w[0]*Z); d=u[0]*n[0]+u[1]*n[1]
    o=(u[0]-2*d*n[0],u[1]-2*d*n[1]); r=sqrt(o[0]**2+o[1]**2); return (o[0]/r,o[1]/r),g*(j+1)
for K in (1,2,4,8,16,32):
    ed,mi=tab(K); worst=mpf(0); same=0
    for _ in range(2):
        a,b=mpf(random.random())-mpf(.5),mpf(random.random()); r=sqrt(a*a+b*b); u=(a/r,b/r); p=mpf(random.random())*2-1; q=sqrt(1-p*p)
        x=(q*u[0]-p*u[1],q*u[1]+p*u[0]); x0,u0=x,u; rec=[]; pos=[mpf(0),mpf(0)]
        for i in range(200):
            x,l=fly(x,u); pos[0]+=l[0]; pos[1]+=l[1]; un,pl=hit(x,u,ed,mi); rec.append(pl); last=u; u=un
        # turned round just after the last contact: it comes in as it left
        v=(-u[0],-u[1]); back=[]
        for i in range(200):
            v,pl=hit(x,v,ed,mi); back.append(pl); x,l=fly(x,v); pos[0]+=l[0]; pos[1]+=l[1]
        worst=max(worst,abs(x[0]-x0[0])+abs(x[1]-x0[1])+abs(v[0]+u0[0])+abs(v[1]+u0[1])+abs(pos[0])+abs(pos[1]))
        same+=[abs(z) for z in back]==[abs(z) for z in rec[::-1]]
    print('places',mp.dps,'P1 K',K,'2 paths of 200 contacts and back: farthest from the start',mp.nstr(worst,3),'; same places kept backwards',same,'of 2')
