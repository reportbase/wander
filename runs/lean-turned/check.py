"""An answer that leans, when the next read is along another line.  Places F of home's last steps wide, home on an edge.
A read keeps the place i with a middle m = i + 1/2, in places; the thing is v places along the line, r = v - m is what the
read leaves along it.  plans/lean-turned.md; about forty seconds, four parts at a time."""
import numpy as np, sympy as sp, sys
def exact():
    m,q,F,al,v,Er,Er2=sp.symbols('m q F alpha v Er Er2',real=True); h=sp.Rational(1,2)
    # V = |e|^2 + alpha s^2.  Its change at a read, in w^2 = F^2 s^2, whatever the line:
    ch=(1+al)*Er2-(1-al)*v**2-2*al*v*Er-al/F**2
    print('A. any lean: V = |e|^2 + s^2/2 changes, in squares of a place, by',sp.factor(sp.expand(ch.subs(al,h)-(sp.Rational(3,2)*Er2+Er**2/2-(v+Er)**2/2-1/(2*F**2)))),
          '+ 3/2 E r^2 + (E r)^2/2 - (v + E r)^2/2 - 1/(2 F^2), so by no more than 2 E r^2 - 1/(2F^2)')
    # faults alike to either side, mean square q^2 places: E m = m0, E m^2 = m0^2 + q^2, worst at the near edge v = m0 - 1/2
    g=lambda M,a:(1+a)*(M**2+q**2)-2*M*(M-h)-a/F**2
    s=sp.solve(sp.Eq(g(h,al),g(3*h,al)),al); print('   faults alike to either side: the two worst places ask the same at alpha =',s)
    print('   then V falls for q^2 under',sp.expand(sp.solve(g(h,h),q**2)[0]),'; at F = 1, 3/4, 1/2, 1/4:',[sp.solve(g(h,h).subs(F,x),q**2)[0] for x in(1,sp.Rational(3,4),h,h/2)])
    print('   over the two worst places, places farther out ask less by',[sp.expand(g(h,h)-g(sp.Rational(2*j+1,2),h)) for j in range(5)])
    print('   by the half, next door kept with any chance p up to 1: V falls by at least one part in',[ ((M**2+1)/(-g(M,h).subs({F:h,q:1}))) for M in(h,3*h,5*h,7*h)],'of the mean t^2, at the places 0, 1, 2, 3')
def grow(F,p,kind,N=40000,n=200,skip=40,seed=5):
    "by how much a still thing's mean square step grows a read: many copies, thinned by the square of their steps"
    g=np.random.default_rng(seed); x=g.uniform(-1,1,(N,2)); G=[]
    for k in range(n):
        if kind=='same': u=np.tile([1.,0.],(N,1)); 
        elif kind=='quarter': u=np.tile([1.,0.],(N,1)) if k%2 else np.tile([0.,1.],(N,1))
        elif kind=='by chance': b=g.uniform(0,np.pi,N); u=np.stack([np.cos(b),np.sin(b)],1)
        if kind=='same': x[:,1]=0
        y=(x*u).sum(1)/F; m=np.floor(y)+.5; z=g.random(N); m=m+(z<p/2)-(z>1-p/2)
        t=m*F; x=x-t[:,None]*u; x/=np.abs(t)[:,None]; W=t*t
        G.append(W.mean()); c=np.cumsum(W); x=x[np.searchsorted(c,(np.arange(N)+g.random())*c[-1]/N).clip(0,N-1)]
    return np.exp(np.mean(np.log(G[skip:])))
def growV(F,p,N=60000,n=400,skip=100,seed=5):
    "the same for lines picked against it, by V, whose growth the step's shares while the two keep in step"
    g=np.random.default_rng(seed); R=np.full(N,1.); s=np.ones(N); G=[]
    for k in range(n):
        v=np.where(R>=F*s,1.,0.); z=g.random(N); m=v+.5+(z<p/2)-(z>1-p/2); t=m*F*s; V=R*R+s*s/2
        R=np.sqrt(np.maximum(R*R-2*t*v*F*s+t*t,0)); s=np.abs(t); W=(R*R+s*s/2)/V; G.append(W.mean())
        c=np.cumsum(W); i=np.searchsorted(c,(np.arange(N)+g.random())*c[-1]/N).clip(0,N-1); R,s=R[i]/s[i],np.ones(N)
    return np.exp(np.mean(np.log(G[skip:])))
def edge(f,lo,hi,n=8):
    if f(hi)<1: return '%.2f, never'%hi
    for _ in range(n):
        mid=(lo+hi)/2; lo,hi=(mid,hi) if f(mid)<1 else (lo,mid)
    return '%.3f'%((lo+hi)/2)
def row(F):
        print('   places %.2f of the step  '%F,'  '.join('%s %s'%(k,edge(lambda p:grow(F,p,k),0,1)) for k in('same','quarter','by chance')),'  shown for any lines up to %.4f'%(1/(3*F*F)-.25))
def next1():
    print('B. a still thing, the place next door kept with the chance p, however narrow: the p at which its mean square step stops shrinking'); row(1.)
def next2(): row(.75)
def next3():
    print('   places 0.50 of the step  ','  '.join('%s %.3f'%(k,grow(.5,1.,k)) for k in('same','quarter','by chance')),'  growth at p = 1, all under 1; shown for every p')
    print('   lines picked against it, the whole step: V\'s growth a read at p = 0.06, 0.08, 0.09, 0.12, 0.20:',*['%.4f'%growV(1.,p) for p in(.06,.08,.09,.12,.2)])
def moving():
    print('C. a moving thing, its move a bell of mean square T in all, flat: home\'s step^2/T, the width^2/12 a read/T, home off^2/T')
    n=4000; N=1200
    for F in(1.,.5):
        for name,own,p in(('sharp',0,0),('next door, p = 0.05',0,.05),('next door, p = 0.2',0,.2),('a width of its own, 1 move',1.,0),('a width of its own, 3 moves',3.,0)):
            o=[]
            for kind in('same','quarter','by chance'):
                g=np.random.default_rng(11); e=np.zeros((n,2)); s=np.ones(n); a=g.uniform(0,np.pi,n); A=[]
                for k in range(N):
                    e+=g.normal(size=(n,2))/np.sqrt(2)
                    if kind=='quarter': a=a+np.pi/2
                    if kind=='by chance': a=g.uniform(0,np.pi,n)
                    u=np.stack([np.cos(a),np.sin(a)],1); w=F*s; y=(e*u).sum(1)+own*g.normal(size=n); m=np.floor(y/w)+.5
                    z=g.random(n); m=m+(z<p/2)-(z>1-p/2); t=m*w; e-=t[:,None]*u; s=np.abs(t)
                    if k>N//2: A.append(((s*s).mean(),(w*w).mean()/12,(e**2).sum(1).mean()))
                B=np.mean(A,0); o.append('%s %.2f %.3f %s'%(kind,B[0],B[1],'%.2f'%B[2] if kind!='same' else '-'))
            print('   F = %.1f  %-28s'%(F,name),'   '.join(o))
P={'exact':exact,'next1':next1,'next2':next2,'next3':next3,'moving':moving}
if len(sys.argv)>1: P[sys.argv[1]]()
else:
    import subprocess
    from concurrent.futures import ThreadPoolExecutor as X
    with X(4) as x: print(*x.map(lambda k:subprocess.run([sys.executable,'-I',__file__,k],capture_output=True,text=True,check=True).stdout,P),sep='',end='')
