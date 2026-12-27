"""How much a read misses in all when its answer leans.  The quantization loss is what a sharp read of K places misses; the
lean misses more.  plans/lean-loss.md; about twenty seconds, three parts at a time."""
import numpy as np, sympy as sp, sys
def exact():
    # K places home to across, 2K right round, each w = pi/K; the place i off the right one kept with chance f_i.  What is kept: |mean of e^(ix) over the thing, given the kept place|^2
    print('A. by itself, the thing as likely anywhere: what a read misses in all, counted out, and 1 - sinc^2(pi/2K) (1 - p(1 - cos(pi/K)))^2, next door kept with the chance p')
    for K in(2,3,4,8,32):
        r=[]
        for p in(0,1/12,.2,.5):
            w=np.pi/K; x=(np.arange(200000)+.5)/200000*w-w/2; c=np.exp(1j*x).mean(); f=(1-p)*c+p/2*c*np.exp(1j*w)+p/2*c*np.exp(-1j*w)
            r.append('%.5f %.5f'%(1-abs(f)**2,1-(np.sinc(1/(2*K))*(1-p*(1-np.cos(w))))**2))
        print('   K = %-2d  p = 0, 1/12, 0.2, 0.5:  '%K,'   '.join(r))
    w,p,q=sp.symbols('w p q',positive=True)
    k=(sp.sin(w/2)/(w/2))**2; tot=1-k*(1-p*(1-sp.cos(w)))**2
    print('   for a small place w:',sp.series(tot,w,0,4).removeO().factor(),' the quantization loss alone:',sp.series(1-k,w,0,4).removeO())
    F=sp.symbols('F',positive=True)
    print('   R1912, q^2 < 1/(3F^2) - 1/4, said by what is missed: the lean\'s part over the quantization loss, 12 q^2, under',sp.expand(12*(1/(3*F**2)-sp.Rational(1,4))),
          '; at F = 1, 3/4, 1/2, 1/4:',[(4/x**2-3) for x in(sp.Integer(1),sp.Rational(3,4),sp.Rational(1,2),sp.Rational(1,4))])
    print('   by one photon\'s law at K = 2 the whole miss is 0.5: kept 8/pi^2 times pi^2/16 = %.4f; the lean\'s share by itself misses %.4f'%(8/np.pi**2*np.pi**2/16,1-np.pi**2/16))
def cycle():
    print('B. in the cycle, a bell\'s moves, mean square 1 along the line (one line) or 1 in all (quarter turns); F the places in home\'s last steps.')
    print('   the quantization loss w^2/12; the lean\'s part, q^2 w^2 or its own width squared; the two together; and how far off home is along the line after a read, mean square')
    n=6000; N=1500
    for kind in('one line','quarter'):
        for name,own,p in(('sharp',0,0),('next door, 1 in 20',0,.05),('next door, 1 in 5',0,.2),('own width, 1 move',1.,0),('own width, 3 moves',3.,0)):
            for F in(1.,.75,.5,.25):
                g=np.random.default_rng(3); e=np.zeros((n,2)); s=np.ones(n); A=[]
                for k in range(N):
                    if kind=='one line': e[:,0]+=g.normal(size=n); i=0
                    else: e+=g.normal(size=(n,2))/np.sqrt(2); i=k%2
                    w=F*s; y=e[:,i]+own*g.normal(size=n); m=np.floor(y/w)+.5; z=g.random(n); m=m+(z<p/2)-(z>1-p/2)
                    t=m*w; e[:,i]-=t; s=np.abs(t)
                    if k>N//2: A.append(((w*w).mean()/12,p*(w*w).mean()+own**2,(e[:,i]**2).mean(),(s*s).mean()))
                a=np.mean(A,0); print('   %-9s %-19s F %.2f   loss %.3f   lean %.3f   together %.3f   home off %.3f   step^2 %.2f'%(kind,name,F,a[0],a[1],a[0]+a[1],a[2],a[3]))
def still():
    print('C. a thing that holds still, one line: doublings of K a read (the mean of the log); next door kept with the chance p')
    n=40000
    for p in(0,1/12,.2,.4,2/3):
        o=[]
        for F in(1.,.5,.25):
            g=np.random.default_rng(4); e=g.uniform(-1,1,n); s=np.ones(n); L=[]
            for k in range(60):
                w=F*s; m=np.floor(e/w)+.5; z=g.random(n); m=m+(z<p/2)-(z>1-p/2); t=m*w; e=e-t; s=np.abs(t);
                if k in(9,59): L.append(np.log2(s).mean())
            o.append('F %.2f: %.2f'%(F,(L[0]-L[1])/50))
        print('   p = %.3f  '%p,'  '.join(o))
P={'exact':exact,'cycle':cycle,'still':still}
if len(sys.argv)>1: P[sys.argv[1]]()
else:
    import subprocess
    from concurrent.futures import ThreadPoolExecutor as X
    with X(3) as x: print(*x.map(lambda k:subprocess.run([sys.executable,'-I',__file__,k],capture_output=True,text=True,check=True).stdout,P),sep='',end='')
