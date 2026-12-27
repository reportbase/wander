# The figures of sections 6.5 to 6.8 of papers/reads-and-writes-physics.md worked again, for plans/physics-cold-8.md.
# Run from the repository's root: python3 -I runs/physics-cold/eighth.py   (sympy, mpmath, numpy; seconds)
import re, sympy as sp, mpmath as mp, numpy as np
print('1. Two charts: where the best point is')
k,s,x=sp.symbols('k s x',positive=True)
u=(sp.sqrt(k)-1/sp.sqrt(k))/2
print('   4k/(1+k)^2 - 1/(1+u^2) =',sp.simplify(4*k/(1+k)**2-1/(1+u**2)),'; u at k=1:',u.subs(k,1),
      '; k where u=1:',sp.nsimplify(sp.solve(sp.Eq(u,1),k)[0]))
print('   lens, 2+s+1/s: least at s =',sp.solve(sp.diff(2+s+1/s,s),s),'; the same at s and 1/s:',sp.simplify((2+s+1/s)-(2+1/s+s))==0)
print('2. An absorbing surface: the breaking, the floor, and what joins them')
mp.mp.dps=40
def rp(n,kap,t):
    e=(n*(1+1j*kap))**2; c=1/mp.sqrt(1+t*t); sn=t*c; w=mp.sqrt(e-sn*sn); return (e*c-w)/(e*c+w)
for n in (mp.mpf("1.5"),mp.mpf(2),mp.mpf("3.5"),mp.mpf(4)):
    kap=mp.mpf('1e-4'); f=lambda t:abs(rp(n,kap,t))**2
    t0=mp.findroot(lambda t:mp.diff(f,t),n,tol=1e-30,verify=False)
    e=(n*(1+1j*kap))**2; t2=t0/mp.sqrt(e+(e-1)*t0*t0); br=abs(t0*t2-1)
    rs=(n*n-1)/(n*n+1)
    print('   n=%s: breaking/kappa %s, floor/kappa^2 %s, floor/breaking^2 %s = R_s/4 %s, shift/kappa^2 %s'%tuple(mp.nstr(v,6) for v in (n,br/kap,f(t0)/kap**2,f(t0)/br**2,rs**2/4,(t0-n)/kap**2)))
print('3. The scattering counts: 15 deg over 150 deg, silver %.0f, gold %.0f'%(105400/22.2,132000/33.1))
print('4. The Cayley step and the half turn')
a=sp.Matrix(sp.symbols('a1:4')); A=sp.Matrix([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]]); I=sp.eye(3)
print('   (I-A)^-1(I+A) = I+2(A+A^2)/(1+|a|^2):',sp.simplify((I-A).inv()*(I+A)-(I+2*(A+A*A)/(1+a.dot(a))))==sp.zeros(3))
print('   tan(theta/4) at a half turn %.0f, at a full turn no value; tan(theta/2) at a half turn no value'%mp.tan(mp.pi/4))
print('5. Euler angles near their corner: error with an offset over the error with none (runs/drn/gimbal.txt)')
rows=[]
for l in open('runs/drn/gimbal.txt'):
    m=re.match(r'((?:in|out)door_\S+)\s+(.*)',l)
    if m:
        v=[float(q) for q in m[2].split()]
        for i in (3,6): rows.append((v[i+1]/v[1],m[1],v[i],v[1],v[i+1]))
for q in sorted(rows,reverse=True)[:6]: print('   %-18s pitch %.2f  %.2e -> %.2e  x %.1e'%(q[1],q[2],q[3],q[4],q[0]))
print('6. Three laws on the detector chord')
h,e=sp.symbols('h eta',positive=True); v=1-h
print('   turn, dtheta/dh = 1/sqrt(h v):',sp.simplify(sp.diff(sp.acos(1-2*h),h)**2-1/(h*v))==0,'(a root, not rational); sech 1.8 = %.3f, sech^2 = %.3f'%(1/np.cosh(1.8),1/np.cosh(1.8)**2))
print('   the boost weight between two places h1, h2: a logarithm, (1/2)ln(h(1-h)^-1); check',sp.simplify(sp.diff(sp.log(h/v)/2,h)-1/(2*h*v))==0)
print('   ALICE 5.02 pp, density at 1.5 over at 0.1: %.3f; at 3.375 over at 0.1: %.3f'%(5.980/5.519,5.691/5.519))
print('7. The loss and a film on the dip, |r_p/r_s| at its least (index 1.60, 4.56 nm; made-up round values near germanium\'s)')
def rho(n,kk,d,lam,th):
    N0,N1,N2=1,1.6,n+1j*kk; s_=np.sin(th)
    c=[np.sqrt(1-(s_/N)**2+0j) for N in (N0,N1,N2)]
    p=lambda a,b,ca,cb:(b*ca-a*cb)/(b*ca+a*cb); q=lambda a,b,ca,cb:(a*ca-b*cb)/(a*ca+b*cb)
    ph=np.exp(4j*np.pi*d/lam*N1*c[1])
    f=lambda g:(g(N0,N1,c[0],c[1])+g(N1,N2,c[1],c[2])*ph)/(1+g(N0,N1,c[0],c[1])*g(N1,N2,c[1],c[2])*ph)
    return f(p)/f(q)
th=np.radians(np.linspace(70,82,120001))
for lam,n,kk in ((800,4.7,.35),(1000,4.45,.13),(1200,4.32,.09),(1500,4.2,.055)):
    A,B,C=[abs(rho(n,a_,d_,lam,th)).min() for a_,d_ in ((kk,0),(0,4.56),(kk,4.56))]
    print('   %d nm: loss %.4f, film %.4f, both %.4f; their sum %.4f, root of squares %.4f'%(lam,A,B,C,A+B,np.hypot(A,B)))
print('8. Rutherford: the law\'s own free power of s at 30, 22.5 and 15 degrees: %.2f'%np.polyfit(*(lambda t:(np.log(t),np.log((1+t*t)**2/t**4)))(np.tan(np.radians([30,22.5,15])/2)),1)[0])
q=np.array([28.8140,31.3278,29.1937,27.5329,28.9782,29.8125,30.7759,35.2298,35.0009,39.5463,38.3146]); print('   gold, quotient over its median: %.4f to %.4f'%(q.min()/np.median(q),q.max()/np.median(q)))
print('9. The product and the part: 4hv at h+v=1, k=v/h, less 4k/(1+k)^2 =',sp.simplify(4*(1/(1+k))*(k/(1+k))-4*k/(1+k)**2),'; the matched load has', sp.Rational(1,2),'of what the source gives')
print('   light: (z-1)/(z+1) at the wave impedance z=1/n, less (1-n)/(1+n) =',sp.simplify((1/k-1)/(1/k+1)-(1-k)/(1+k)))
print('10. Drone: the fewest steps', min(int(l.split()[1]) for l in open('runs/drn/drn.txt') if re.match(r'(in|out)door_\S+\s+\d+ ',l)),'; one Cayley step at 10 rad/s and 2 ms is off by %.1e rad'%(0.02-2*np.arctan(0.01)))
