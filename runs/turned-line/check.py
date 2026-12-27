"""What the first page's write does when the next read is taken along another line.  Exact parts, then runs.
Places as wide as home's last step (f = 1) unless f is said; home stands on an edge.  plans/turned-line.md"""
import numpy as np, sympy as sp, sys
rng=np.random.default_rng(7)
def read(e,u,w):
    "e: thing less home (n,2); u: line (n,2); w: width (n,).  Returns new e and the step"
    y=(e*u).sum(1); t=(np.floor(y/w)+.5)*w
    return e-t[:,None]*u,np.abs(t)
def lines(kind,n,k,a):
    if kind=='same': return a
    if kind=='quarter': return a+np.pi/2
    if kind=='tenth': return a+np.pi/10
    if kind=='fiftieth': return a+np.pi/50
    if kind=='by chance': return rng.uniform(0,np.pi,n)
U=lambda a:np.stack([np.cos(a),np.sin(a)],1)
def exact():
    m,f,al,c=sp.symbols('m f alpha c',positive=True)
    # step t = m f s, m = j + 1/2, the thing at the near edge of the place: |e|^2 falls by (m^2 - m) f^2 s^2
    g=al+f**2*(m**2-m)-(al+c)*m**2*f**2
    h=sp.factor(g.subs({f:1,al:sp.Rational(3,8),c:sp.Rational(1,8)}))
    print('A. V = |e|^2 + 3/8 s^2 falls by at least t^2/8 at any read, on any line: what is over, in s^2, m = j + 1/2:',h)
    print('   at m = 1/2, 3/2, 5/2, 7/2:',[h.subs(m,sp.Rational(2*j+1,2)) for j in range(4)])
    lo=sp.solve(g.subs({c:0,m:sp.Rational(1,2)}),al)[0]; hi=sp.solve(g.subs({c:0,m:sp.Rational(3,2)}),al)[0]
    print('   places f steps wide: alpha from',sp.factor(lo),'to',sp.factor(hi),'; they meet at f =',sp.solve(sp.Eq(lo,hi),f))
    S=sp.symbols('S',positive=True)
    r=[x for x in sp.Poly(sp.expand((S**2/8-1)**2-4*(S**2/4+(S/2+1)**2)),S).nroots() if x.is_real]
    print('   quarter turns, any moves: home\'s step over the moves, root mean squares, at most',max(r))
    # the two-read round at f just over 2/sqrt 3
    F=2/np.sqrt(3)*1.0005; e=np.array([[3.,1e-4]]); s=1.; big=[]
    a=None
    for k in range(400):
        r=np.hypot(*e[0]); w=F*s; b=np.arctan2(e[0,1],e[0,0])
        want=(1e-9 if k%2==0 else w*(1+1e-9)); u=U(np.array([b+np.arccos(min(1,want/r))]))
        e,t=read(e,u,np.array([w])); s=t[0]; big.append(s)
    print('   f = 1.0005 times 2/sqrt 3, lines picked against it, a still thing: step at reads 1, 2, 399, 400:',*['%.4f'%big[i] for i in (0,1,398,399)])
def still():
    print('B. a still thing, flat: how far home is, start 1 and first step 1; doublings of K a read, the mean from read 10 to 40; middle of 20,000')
    for kind in ('same','quarter','tenth','fiftieth','by chance'):
        n=20000; a=rng.uniform(0,np.pi,n); p=rng.uniform(0,2*np.pi,n); e=U(p)*np.sqrt(rng.uniform(0,1,n))[:,None]; s=np.ones(n)
        V=(e**2).sum(1)+3/8*s**2; bad=0; T=0; out={}
        for k in range(1,61):
            a=lines(kind,n,k,a); e,t=read(e,U(a),s); s=t; v=(e**2).sum(1)+3/8*s**2
            bad+=(v>V-t*t/8+1e-12*(1+V)).sum(); V=v
            if k==10: l0=np.log2(s).mean()
            if k==40: l1=np.log2(s).mean()
            if k in(10,30,60): out[k]=(np.median(np.hypot(*e.T)),np.median(s))
        print('   %-10s'%kind,'  '.join('read %d: off %.1e step %.1e'%(k,*o) for k,o in out.items()),
              '  a read: %.3f'%((l0-l1)/30),' breaks of A:',bad)
    q=[]; n=200000; a=np.zeros(n); e=rng.uniform(-.5,.5,(n,2)); s=np.ones(n); m=[]
    for k in range(40):
        a=a+np.pi/2; e,t=read(e,U(a),s); m.append(t/s); s=t
    m=np.array(m)[5:]; print('   quarter turns: step over the one before:',{float(x):round(float((np.abs(m-x)<1e-6).mean()),3) for x in(.5,1.5,2.5)},' most over three reads: %.4f'%(m[:-2]*m[1:-1]*m[2:]).max())
def width():
    print('C. quarter turns, a still thing, places f steps wide: the worst step left at read 400 of 20,000 (first step 1)')
    for f in(1,1.15,1.3,1.38,1.39,1.41,1.5,1.7,1.9):
        n=20000; a=np.zeros(n); e=rng.uniform(-1,1,(n,2)); s=np.ones(n)
        for k in range(400):
            a=a+np.pi/2; e,t=read(e,U(a),f*s); s=np.maximum(t,1e-60)
        print('   f = %-5s %.1e'%(f,s.max()),end='')
    print()
def moving():
    print('D. a moving thing, small beside the ring; T the move\'s mean square, both ways together, none told by the ones before')
    print('   lines       moves     loss/T   step^2/T   home off^2/T, along and in all')
    n=4000; N=1500
    for law in('bell','rests 9 in 10','one way only'):
        for kind in('same','quarter','tenth','fiftieth','by chance'):
            a=rng.uniform(0,np.pi,n) if law!='one way only' else np.full(n,.3); e=np.zeros((n,2)); s=np.ones(n); L=[];O=[];Al=[]
            for k in range(N):
                g=rng.normal(size=(n,2))/np.sqrt(2)
                if law=='rests 9 in 10': g*=(rng.random(n)<.1)[:,None]*np.sqrt(10)
                if law=='one way only': g=np.stack([rng.normal(size=n),np.zeros(n)],1)
                e=e+g; a=lines(kind,n,k,a); u=U(a); w=s; e,t=read(e,u,w); s=t
                if k>=N//2: L.append((w*w).mean()/12); O.append((e**2).sum(1).mean()); Al.append(((e*u).sum(1)**2).mean())
            print('   %-10s %-14s %.4f   %.3f   %.3f  %.3f%s'%(kind,law,np.mean(L),12*np.mean(L),np.mean(Al),np.mean(O),' (grows without end)' if kind=='same' and law!='one way only' else ''))
def away():
    print('E. quarter turns, moves of size 1 picked against home (best of 24 ways, 3 reads ahead by chance): home\'s step, root mean square')
    n=3000; e=np.zeros((n,2)); s=np.ones(n); a=np.zeros(n); S=[]; best=0
    th=np.linspace(0,2*np.pi,24,endpoint=False)
    for trial in('greedy step','greedy V'):
        e=rng.normal(size=(n,2)); s=np.ones(n); a=np.zeros(n); S=[]
        for k in range(600):
            a=a+np.pi/2; u=U(a); top=np.full(n,-1.); ee=e.copy(); ss=s.copy()
            for x in th:
                e1,t1=read(e+np.array([np.cos(x),np.sin(x)]),u,s)
                q=t1+1e-3*rng.random(n) if trial=='greedy step' else (e1**2).sum(1)+3/8*t1**2+.05*rng.random(n)
                b=q>top; ee[b]=e1[b]; ss[b]=t1[b]; top[b]=q[b]
            e,s=ee,ss
            if k>200: S.append(s**2)
        print('   %-12s worst %.2f, mean %.2f'%(trial,np.sqrt(np.mean(S,0)).max(),np.sqrt(np.mean(S))))
def ball():
    print('F. from the start, on the whole relation space of three (directions, a turn halved), a still thing anywhere, first K = 2 or 8')
    n=20000
    for K0 in(2,8):
        for kind in('same','quarter','tenth','by chance'):
            x=rng.normal(size=(n,3)); x/=np.linalg.norm(x,axis=1)[:,None]
            h=np.tile([0,0,1.],(n,1)); c=np.tile([1.,0,0],(n,1)); K=np.full(n,K0); off={}
            for k in range(1,81):
                if k>1:
                    r=dict(same=0,quarter=np.pi/2,tenth=np.pi/10).get(kind); r=np.full(n,r) if r is not None else rng.uniform(0,np.pi,n)
                    c=np.cos(r)[:,None]*c+np.sin(r)[:,None]*np.cross(h,c)
                ph=np.arctan2((x*c).sum(1),(x*h).sum(1)); ph=(ph+np.pi/2)%np.pi-np.pi/2
                w=np.pi/2/K; t=(np.floor(ph/w)+.5)*w
                h,c=np.cos(t)[:,None]*h+np.sin(t)[:,None]*c,-np.sin(t)[:,None]*h+np.cos(t)[:,None]*c
                h/=np.linalg.norm(h,axis=1)[:,None]; c-=(c*h).sum(1)[:,None]*h; c/=np.linalg.norm(c,axis=1)[:,None]
                K=np.clip(np.ceil(np.pi/2/np.abs(t)-1e-9),2,2**40)
                if k in(10,20,40,80): d=np.linalg.norm(np.cross(x,h),axis=1); off[k]=(np.median(d),d.max())
            print('   K %d %-10s'%(K0,kind),'  '.join('read %d: %.1e, worst %.1e'%(k,*o) for k,o in off.items()))
P={'exact':exact,'still':still,'width':width,'moving':moving,'away':away,'ball':ball}
if len(sys.argv)>1: P[sys.argv[1]]()
else:   # every part at once, each in a process of its own, printed in order
    import subprocess
    from concurrent.futures import ThreadPoolExecutor as X
    with X(3) as x: print(*x.map(lambda k:subprocess.run([sys.executable,'-I',__file__,k],capture_output=True,text=True,check=True).stdout,P),sep='',end='')
