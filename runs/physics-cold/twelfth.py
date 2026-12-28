"""Checks for the cold reading of section 10 of Reads and Writes in Physics (plans/physics-cold-12.md).
Run: python3 -I runs/physics-cold/twelfth.py  (numpy, scipy; a few seconds). Output kept in twelfth.txt."""
import math, random
from fractions import Fraction as F
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
print('[1] a contact\'s factor on an aim error, struck by hand: D the centres apart, th the aim off the line of centres')
r=0.5
for D,th in((3.,0.),(3.,.1),(3.,.25),(1.2,.3)):
    g=lambda t: math.asin(D*math.sin(t)/(2*r))-t   # line of centres at contact, against the first line
    e=1e-6; A=(g(th+e)-g(th-e))/(2*e); ph=math.asin(D*math.sin(th)/(2*r)); run=D*math.cos(th)-2*r*math.cos(ph)
    print(f'  D {D} th {th}: by differences {A:.6f}; run/(2r cos phi) {run/(2*r*math.cos(ph)):.6f}; D/(2r cos phi) {D/(2*r*math.cos(ph)):.6f}')
print('  so s is the striker\'s run to contact and not the centres\' distance; at a full hit D/2r - 1 = 1/(h+v) - 1')
print('  one part in 570 (0.1 deg) to one in 16 (3.6 deg): factor',round(math.radians(3.6)/math.radians(.1),1),', digits',round(math.log2(36),2),
      '; tan 0.1 deg = 1/',round(1/math.tan(math.radians(.1))),', tan 3.6 deg = 1/',round(1/math.tan(math.radians(3.6)),1))
print('[2] the two ways to fill one 1: h + v = 1 at h = v:',.5,'; h^2 + v^2 = 1:',round(2**-.5,5))
print('[3] the flight: best launch slope with drag ~ 1 - a beta')
def rng(s,b):
    c=1/math.hypot(1,s); f=lambda t,y:[y[2],y[3],-b*math.hypot(y[2],y[3])*y[2],-1-b*math.hypot(y[2],y[3])*y[3]]
    ev=lambda t,y:y[1]; ev.terminal=True; ev.direction=-1
    return solve_ivp(f,(0,5),[0,0,c,s*c],method='DOP853',rtol=1e-12,atol=1e-14,events=ev).y_events[0][0][0]
for b in(1e-3,3e-3):
    s=brentq(lambda s:rng(s+1e-4,b)-rng(s-1e-4,b),.99,1.0+1e-3,xtol=1e-9); print('  beta',b,'(1 - s*)/beta',round((1-s)/b,4))
def step(s,h=1e-3):
    from scipy.integrate import quad
    c=1/math.hypot(1,s); S=s*c; T=2*S; sp=lambda t:math.hypot(c,S-t)
    x=lambda t:-(T-t)*sp(t)*c; y=lambda t:-(T-t)*sp(t)*(S-t)
    q=lambda f:quad(f,0,S,epsabs=1e-14)[0]+quad(f,S,T,epsabs=1e-14)[0]
    return q(x)+c*q(y)/S
h=1e-3; d1=(step(1+h)-step(1-h))/(2*h); R0=lambda s:2*s/(1+s*s); d2=(R0(1+h)-2*R0(1)+R0(1-h))/h**2
print('  to first order in beta, by quadrature: a =',round(d1/d2,5))
print('[4] Froude: L x4, g kept: time and speed x',4**.5)
print('[5] Boris: slope after a step, the lag, the speed')
o=lambda a,b:(a+b)/(1-a*b)
random.seed(1); ok=okp=tot=0; sq=0
for _ in range(500):
    x,y,t=[F(random.randint(-9,9),random.randint(1,9)) for _ in range(3)]
    if x==0: continue
    S=2*t/(1+t*t); px,py=x+y*t,y-x*t; X,Y=x+py*S,y-px*S      # v' = v + v x t, v+ = v + v' x s, B along z
    sq+=(X*X+Y*Y==x*x+y*y)
    try: m=o(o(y/x,-t),-t); p=o(o(y/x,t),t)
    except ZeroDivisionError: continue
    if X==0: continue
    tot+=1; ok+=(Y/X==m); okp+=(Y/X==p)
print('  minus t',ok,'of',tot,'; plus t',okp,'(t = 0 and coincidences); speed kept',sq)
t=.05; print('  lag over its first term at t = 0.05:',round((1-math.atan(t)/t)/(t*t/3),5))
print('[6] Taylor\'s table')
rows=[l.split() for l in open(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','tay','taylor1950-table1.tsv')) if l.strip() and l.lstrip()[0].isdigit()]
T=np.array([[float(a) for a in x[:2]] for x in rows]); tm,Rm=T[:,0],T[:,1]
sl=lambda a,b:np.polyfit(np.log(a),np.log(b),1)[0]
early=tm<=15.0001; print('  frames',len(tm),'to 15 ms',early.sum(),'slope',round(sl(tm[early],Rm[early]),4),'without the first',round(sl(tm[early][1:],Rm[early][1:]),4),'all 25',round(sl(tm,Rm),4))
E=1.25*(Rm/1.033)**5/(tm*1e-3)**2/4.184e12; print('  median kt',round(np.median(E[early]),2),'; first frame',round(E[0],2),'; range of the early frames',round(E[early].min(),1),round(E[early].max(),1))
print('  off 16.8, 21, 24.8 (%):',[round(float(100*(np.median(E[early])/x-1)),1) for x in(16.8,21,24.8)])
print('[7] rubble: a cumulative slope 1.578 in D is b =',round(1.578/3,3),'in mass; Dohnanyi 2.5 is',round(2.5/3,3),'; both under 1, so both have mean mass by the largest')
print('[8] cooling a contact a sphere: (1 - e^2)/d of the temperature')
rn=np.random.default_rng(3); n=4_000_000
for d in(2,3):
    # flux-weighted normal speed of a pair, unit temperature: g^2 mean over g e^{-g^2/4}
    g=np.sqrt(-4*np.log(rn.random(n))); q=(g*g).mean()/4   # mean energy lost over (1-e^2)
    print(f'  d {d}: energy lost a contact {q:.4f} (1-e^2)T; a contact a sphere, T falls by {q/2/(d/2):.4f} (1-e^2)')
print('  2D plain at e = 0.9',round((1-.81)/2,4),', 0.95',round((1-.9025)/2,5),'; Nakanishi 0.093 against 0.095:',round(100*(1-.093/.095),1),'% less')
print('  measured -0.09343 and -0.04812 against the plain rate (%):',round(100*(1-.09343/.095),2),round(100*(1-.04812/.04875),2))
print('[9] Vicsek: noise even in the angle by rejection; composing pairs')
a=1.0; P=[]; 
u=rn.random((400000,2)); X=u[:,0]; Y=(2*u[:,1]-1); k=(X*X+Y*Y<=1)&(X>0); X,Y=X[k],Y[k]; k=np.abs(Y)*math.cos(a)<=X*math.sin(a); X,Y=X[k],Y[k]
w=np.arctan2(Y,X); h=np.histogram(w,20,(-a,a))[0]; print('  even in the angle: chi2 on 19',round(((h-h.mean())**2/h.mean()).sum(),1),'; a square root a draw to bring it to unit length')
print('[10] where the walls take a share of the contacts: 443 centres in a room 59 diameters wide')
print('  share of the contact circles past a wall, density even: 4/(59 pi) =',round(100*4/(59*math.pi),2),'% ; HAF found -2.54% of Enskog\'s bulk rate')
print('[11] the pressure at 0.60, three runs in the 100 R box, the first put right by 0.09 for the interpolation')
v=np.array([-1.51,-.10,-.29]); s=np.array([.61,.43,.19]); w=1/s**2; print('  weighted mean',round((v*w).sum()/w.sum(),2),'+-',round(w.sum()**-.5,2))
print('[12] the flock\'s density: N/L^2 for the 1995 sizes',[round(n/l**2,2) for n,l in((40,3.1),(100,5),(400,10),(4000,31.6),(10000,50))])
print('[13] rubble: a slope b from n pieces is known to about b/sqrt(n):',[round(b/163**.5,2) for b in(2.85,2.97)],'; of their difference',round((2.85**2+2.97**2)**.5/163**.5,2))
print('[14] the belt\'s median above a cut D0 on a power law 1.876: D0 x',round(2**(1/1.876),3),'; so 14.5 km for a cut at 10')
print('[15] against the plain (1 - e^2)/2 at e = 0.9 (%): ',[round(100*(1-(1-d/100)*.09436/.095),2) for d in(1.09,1.00,1.74,1.64,1.70,1.38)])
print('[16] 0.60 of the room 198 R wide:',round(.6*198**2/math.pi),'discs, so 99 diameters; lattice',round(100*(87**2/7487-1),2),'% over')
