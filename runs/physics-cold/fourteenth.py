"""The physics paper's section 12 read cold (28 Dec 2026): the figures worked again.
python3 -I runs/physics-cold/fourteenth.py   (numpy, sympy; no network; a few seconds)"""
import math, numpy as np, sympy as sp
print('[1] a constant offset z in parallax: the factor on 1/parallax, true 10, 5, 1, 0.2 mas, z = -0.02 mas')
print('   ', [round(p/(p-0.02),4) for p in (10,5,1,0.2)], ' an additive shift, no common factor')
print('    a factor k in the light standard moves every distance alike: 10^(dM/5), dM = 0.1 ->', round(10**0.02,4))
print('[2] theta/theta-dot over distance/speed, theta the half angle R/D = tan theta: at the corner',
      round((math.pi/4)*2/1,4), '= pi/2;  the whole angle gives the same')
print('[3] contrast 2ab/(a^2+b^2) = sech(ln(a/b)):', sp.simplify((2*sp.Symbol('k',positive=True)/(1+sp.Symbol('k',positive=True)**2))-sp.sech(sp.log(sp.Symbol('k',positive=True))).rewrite(sp.exp)))
print('[4] VGT run 1, from runs/vgt/run1.txt')
import os, re
root=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
rows=[]
for l in open(root+'/runs/vgt/run1.txt'):
    m=re.match(r'(R\d+) (\d+)K (\d+)T:.*\(([\d.]+) of GD\).*SS L/a ([\d.]+)',l)
    if m: rows.append((m[1],int(m[2]),int(m[3]),float(m[4]),float(m[5])))
print('    recordings',len(rows),'; free Gaussian not at zero from 500 Torr up:',[r[:4] for r in rows if r[2]>=500 and r[3]>0])
for T in (250,295,320):
    g=[r[3] for r in rows if r[1]==T and r[2] in (50,100)]
    print('    ',T,'K, 50 and 100 Torr: below Doppler by',round(100*(1-max(g))),'to',round(100*(1-min(g))),'%')
g=[r for r in rows if r[2]>=250]; print('     from 250 Torr a plain Lorentzian fits better than the layered fit in',sum(r[4]<1 for r in g),'of',len(g))
print('[5] precision bounds of the five runs, kept or killed (a list made by hand from the verdicts in the plans)')
B=[('FWD F1 F2 5%, two segments',1),('FWD F3 2%',1),('FWD F5 15%',1),('FWD F6 4%',1),('ISO G1 2%, KiDS',1),('ISO G4 15%/4%, KiDS',1),
('ISO G4 15%, SDSS',0),('GSC C0 0.5%',1),('GSC C1 1%',1),('VGT V1 4%',1),('VGT V2 10%',0),('VGT V4 3%',1),('VGT V5 4%',1),('VGT W1 5%',1),('VGT W2 10%',1),
('VGT W3 5%',0),('VGT W4 5%',1),('VGT D1 3%',0),('VGT D2 3%',0),('VGT D3 2%',1),('VGT E1 3%',1),('VGT E2 3%',1),('VGT E3 2%',1),('VGT E4 3%',1),('GRH U1 6 mGal',0),('GRH U5 4 mGal',0)]
print('    kept',sum(v for _,v in B),'killed',sum(1-v for _,v in B),':',[n for n,v in B if not v])
print('[6] DRV: a slope at which the heat is not rational: 1/(1+s^2) at s = 2^(1/4) =',sp.nsimplify(1/(1+sp.sqrt(2))),
      '; at s = sqrt(2) it is 1/3, with s irrational')
print('[7] share of [0, 1/2]: arctan(1/2)/(pi/2) =', round(math.atan(.5)/(math.pi/2),6),
      '  irrational (Niven), and then transcendental (Gelfond-Schneider): the constant C cancels, pi does not')
print('[8] sphere: median spread 1/(2 g(sqrt3)) =', sp.nsimplify(1/(2*sp.sqrt(3)/8)), '= 4/sqrt3; tan 1 / sqrt 3 =',round(math.tan(1)/math.sqrt(3),4))
r,q=sp.symbols('r q',positive=True)
print('[9] octant:', sp.integrate(4*r/(1+r**2)**2,(r,0,1)), 'x', sp.integrate(2/(1+q**2),(q,0,1)))
print('[10] steel ball: 2/1.343 =', round(2/1.343,5))
# late pull, two circular bodies: torque gain per orbit
for m1,m2 in((.5,.5),(.25,.75)):
    print('[11] late pull, masses',m1,m2,': dL/L an orbit / (v/c) = 4 pi mu/M =',round(4*math.pi*m1*m2,4))
def carried(m1,m2,b):          # circle, G=M=a=1, omega=1; partner's late place carried by its late velocity
    T=0
    for (mi,ri,mj,rj) in ((m1,m2,m2,m1),(m2,m1,m1,m2)):   # radii about the centre of mass
        x=np.array([ri,0.]); t=1.
        c=1/b
        for _ in range(200):
            a=math.pi-t/c; p=rj*np.array([math.cos(a),math.sin(a)]); t=np.hypot(*(p-x))*1.
        a=math.pi-t/c; p=rj*np.array([math.cos(a),math.sin(a)])+rj*(t/c)*np.array([-math.sin(a),math.cos(a)])
        d=p-x; F=mi*mj*d/np.hypot(*d)**3; T+=x[0]*F[1]
    return T*2*math.pi/(m1*m2)
for b in(.01,.02): print('     carried aim, equal masses, v/c',b,': dL/L /(v/c)^3 =',round(carried(.5,.5,b)/b**3,4),' pi/3 =',round(math.pi/3,4),
                       ';  1:3 ->',round(carried(.25,.75,b)/b**3,4))
print('     for any masses it is (4 pi mu/3M)(v/c)^3: 1:3 ->',round(4*math.pi*.1875/3,4))
print('[12] PIT: 10 + 10 + 14 + 7 =',41,'of 39: a result can hold a declared V and a convention; one more (U9) is a total of another law')
print('[13] OCT, 4 slots an octant and 16: log2 K kept to 0.0012 and 0.0024 bits of spread: 4e-4 is inside the noise')
print('[14] SHR: degree of the first cut tan(pi/2q), the factor of Re(1+it)^q it is a root of')
t=sp.Symbol('t')
for n in (32,47,53,59,61,64):
    p=sp.Poly(sum(sp.binomial(n,k)*(-1)**(k//2)*t**k for k in range(0,n+1,2)),t); x=math.tan(math.pi/2/n)
    d=[h.degree() for h,_ in sp.factor_list(p)[1] if abs(float(h.as_expr().subs(t,sp.tan(sp.pi/2/n)).evalf(60)))<1e-25]
    print('     q',n,'degree',d)
