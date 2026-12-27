# The floor and the place on the measured germanium wafer, with a film and without, for plans/physics-cold-8.md (by the second reader).
# python3 -I runs/physics-cold/eighth-ge.py DIR   DIR holding ge.dat, Nunley.yml, Aspnes.yml and Jellison.yml, the files plans/abr-plan.md names.
import sys, numpy as np
sys.path.insert(0,'runs/abr')
from abr2 import *
D=sys.argv[1]
E=load_ellips(D+'/ge.dat'); T={m:load_nk(f'{D}/{m}.yml') for m in('Nunley','Aspnes','Jellison')}
from scipy.optimize import minimize_scalar, brentq
def rho_film(N,th,d,lam,NF=1.60):
    c0,s0=np.cos(th),np.sin(th)
    def ci(n):
        w=np.sqrt(n*n-s0*s0+0j); return (w if w.imag>=0 else -w)/n
    c1,c2=ci(NF),ci(N)
    rp=lambda na,ca,nb,cb:(nb*ca-na*cb)/(nb*ca+na*cb)
    rs=lambda na,ca,nb,cb:(na*ca-nb*cb)/(na*ca+nb*cb)
    ph=np.exp(2j*2*np.pi*d/lam*NF*c1)
    def tot(r):
        a,b=r(1.,c0,NF,c1),r(NF,c1,N,c2); return (a+b*ph)/(1+a*b*ph)
    return tot(rp)/tot(rs), tot(rp)
def cross(f):
    th=np.radians(np.linspace(60,89.,2000)); v=np.array([f(x).real for x in th])
    i=np.where(np.sign(v[:-1])!=np.sign(v[1:]))[0][0]
    return np.degrees(brentq(lambda x:f(x).real,th[i],th[i+1]))
def mn(f):
    th=np.radians(np.linspace(60,89.,2000)); v=np.array([abs(f(x)) for x in th]); i=np.argmin(v)
    m=minimize_scalar(lambda x:abs(f(x)),bounds=(th[i-2],th[i+2]),method='bounded',options=dict(xatol=1e-10)); return np.degrees(m.x),abs(f(m.x))
print('lam kap  |loss only floor(rho) film-only floor both | sum  quad | place(cross): real-index arctan n, bare, +film, meas')
res=[]
for lam,b in E.items():
    N=T['Nunley'](lam)
    if N is None: continue
    kap=N.imag/N.real; th=b[:,1]; r=np.tan(np.radians(b[:,2]))*np.exp(1j*np.radians(b[:,3]))
    mc,mv,mval=place_depth(th,r)
    if not(0.01<=kap<=0.3 and mc is not None and 75<=mc<=79): continue
    d=4.56
    fb=lambda x:rho(N,x); f0=lambda x:rho_film(complex(N.real,0),x,d,lam)[0]; f1=lambda x:rho_film(N,x,d,lam)[0]
    pb,ab=mn(fb); p0,a0=mn(f0); p1,a1=mn(f1)
    cb,c0,c1=cross(fb),cross(f0),cross(f1)
    # Rp least place, bare and film
    rpb=lambda x:rho_film(N,x,1e-9,lam)[1]; rpf=lambda x:rho_film(N,x,d,lam)[1]
    Pb,Ab=mn(rpb); Pf,Af=mn(rpf)
    res.append((lam,kap,ab,a0,a1,ab+a0,np.hypot(ab,a0),np.degrees(np.arctan(N.real)),cb,c1,mc,mval if mval else np.nan,Pb,Pf,Ab,Af,pb,p1))
R=np.array(res)
for x in R[::12]: print('%5.0f %.4f | %.4f %.4f %.4f | %.4f %.4f | %.3f %.3f %.3f %.3f | Rp place bare %.3f film %.3f'%(*x[:11],x[12],x[13]))
print('both/sum  range',(R[:,4]/R[:,5]).min(),(R[:,4]/R[:,5]).max()); print('both/quad range',(R[:,4]/R[:,6]).min(),(R[:,4]/R[:,6]).max())
print('n scored',len(R),R[0,0],R[-1,0],'kappa',R[:,1].min(),R[:,1].max(),'vertex n',np.isfinite(R[:,11]).sum(), R[np.isfinite(R[:,11])][:,0].min(),R[np.isfinite(R[:,11])][:,0].max())
ks=R[:,8]-R[:,7]; fs=R[:,9]-R[:,8]
print('shift of crossing by kappa (deg): median %.4f max %.4f'%(np.median(ks),ks[np.argmax(abs(ks))]),' by film: median %.4f max %.4f min %.4f'%(np.median(fs),fs.max(),fs.min()))
print('meas-bare median %.3f worst %.3f'%(np.median(R[:,10]-R[:,8]),max(R[:,10]-R[:,8],key=abs)),' meas-arctan n: median %.3f worst %.3f'%(np.median(R[:,10]-R[:,7]),max(R[:,10]-R[:,7],key=abs)),' meas-film median %.3f worst %.3f'%(np.median(R[:,10]-R[:,9]),max(R[:,10]-R[:,9],key=abs)))
print('Rp place shift by film: median %.3f range %.3f %.3f'%(np.median(R[:,13]-R[:,12]),(R[:,13]-R[:,12]).min(),(R[:,13]-R[:,12]).max()),' |rho| min shift by film median %.3f'%np.median(R[:,17]-R[:,16]))
print('kappa shift in Rp place: median %.4f max %.4f'%(np.median(R[:,12]-R[:,7]),(R[:,12]-R[:,7]).max()))
g=np.isfinite(R[:,11]); q=R[g][:,11]/R[g][:,2]; print('meas/bare |rho| floor median %.2f range %.2f-%.2f; squared median %.2f range %.2f-%.2f'%(np.median(q),q.min(),q.max(),np.median(q**2),(q**2).min(),(q**2).max()))
print('film/bare Rp floor (power) ratio model: median %.2f range %.2f %.2f'%(np.median((R[:,15]/R[:,14])**2),((R[:,15]/R[:,14])**2).min(),((R[:,15]/R[:,14])**2).max()))
print('spread of arctan n over scored: %.2f-%.2f'%(R[:,7].min(),R[:,7].max()))
