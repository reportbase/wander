"""CMT, after the fact: (1) the comparison D3 described, with Saturn's place as well; (2) what a loss would do. Changes no verdict."""
import sys; sys.path.insert(0,'runs/cmt')
from run import *
T,pl=(J/365.25)[:,None],{p:(lon(p,J)-LP)[:,None] for p in PL}
for nm,k in (('all 30',0),('from 837',14)):
    W=np.diff(T[k:,0]); aJ,aS=(pl[p][k:][1:-1,0] for p in 'JS'); f=at(F['J'],aJ)+at(F['S'],aS); r=lambda e: np.sqrt(np.mean(e*e)); full=r(W[1:]-wait(size(W[:-1])+f))
    m=r(W[1:]-wait(size(W.mean())+f)); print(f'{nm}: both planets with the mean wait in place of the kept one, miss {m:.2f}; all three over it {full/m:.2f}')
    e=W[1:]-wait(size(W[:-1])+f); print(f'   what is missed leans by {e.mean():+.2f} years; about that lean it is {e.std():.2f}')
# w is what is kept (off the size at which Jupiter comes back to the same place), a share l of it lost each passage
rJ=rate('J'); w0=size(2*np.pi*6/rJ); k=rJ*1.5*wait(w0)/w0; dF=np.gradient(F['J'],2*np.pi/720); S=-k*dF[5:15].mean()   # slow end, a few degrees off
print(f'Six of Jupiter\'s rounds make a wait of {wait(w0):.2f} years. At the slow end S = {S:.2f}')
r=np.random.default_rng(3); n=2000
for l in (0,.03,.1,.3):
    ev=np.linalg.eigvals(np.array([[1-l,dF[5:15].mean()],[-k*(1-l),1+S]])); a=r.uniform(np.radians(5),np.radians(60),n); w=np.zeros(n); out=[]
    for i in range(400):
        w=(1-l)*w+at(F['J'],a); a=(a+rJ*(wait(w0+w)-wait(w0))+np.pi)%(2*np.pi)-np.pi
        if i+1 in (10,30,100,400): out.append(f'{i+1}: {np.degrees(np.median(abs(a))):.3f}')
    print(f'  lost each passage {l:4.2f}: what is off is multiplied by {abs(ev).max():.4f} (root of 1 - l is {np.sqrt(1-l):.4f}); degrees off, the middle of {n}, after passages',', '.join(out))
