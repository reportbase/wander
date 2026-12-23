"""Facings are the writes' concern (23 Dec 2026, Tom: "why facings are a write concern, any assembly of facings
resolves to a single relation space"). Three checks:
1. any assembly, any home (a member or a package), any place across: one relation, K = 8 even slots;
2. J the same for every assembly: the thumb told from exact reads against K slots, ratio against sinc^2(pi/2K);
3. the count is the record's: m reads from one home, recorded for many things, have n free directions (rank of
   (1, r1..rm)), exact; lumped into K slots the dependence blurs, the gap closing as K falls and n grows.
4. where it stops: a Gaussian paint moves only the thumb; a paint of non-Gaussian parts leans, less as parts grow;
5. the count is degrees of freedom: one read the t with 1, home against everything across totalled the t with n - 1.
Run: python3 -I runs/facings-write/check.py  (about ten minutes; output in check.txt)."""
import numpy as np
from scipy.optimize import minimize_scalar
rng=np.random.default_rng(1); pi=np.pi
def orth(n,k):  # k orthonormal random directions in n dims
    Q,_=np.linalg.qr(rng.standard_normal((n,n))); return Q[:,:k].T
K=8; e=np.tan(np.arange(K+1)*pi/(2*K))
print('1. any home, any place across, any assembly: weight of each of K=8 slots of |read| (even = 0.125)')
for n in (2,3,5,20):
  for kind in ('a member as home','a package as home'):
    X=rng.standard_normal((n,400000))
    if kind=='a member as home': h=np.eye(n)[0]; u=np.r_[0,orth(n-1,1)[0]] if n>2 else np.array([0,1.])
    else:
      if n==2: continue
      h,u=orth(n,2)
    r=np.abs(u@X/(h@X)); w=np.histogram(r,e)[0]/r.size
    print(f'   n={n:2d} {kind:18s}', ' '.join(f'{x:.4f}' for x in w), f' worst {abs(w-1/K).max():.4f}')

rng=np.random.default_rng(2)
def orth(n,k):
    Q,_=np.linalg.qr(rng.standard_normal((n,n))); return Q[:,:k].T
def reads(n,size):  # |read| from a random home toward a random place across, n facings
    X=rng.standard_normal((n,size)); h,u=orth(n,2); return np.abs(u@X/(h@X))
F=lambda x: 2/pi*np.arctan(x)
print('2. J the same for every assembly: the thumb told from exact reads against K slots;')
print('   variance ratio exact/slots, set against sinc^2(pi/2K) = 1 - J')
T,D=1500,400
for K in (2,4,8):
  e=np.tan(np.arange(K+1)*pi/(2*K)); e[-1]=np.inf
  row=[]
  for n in (2,5,20):
    ex,sl=[],[]
    for _ in range(T):
      th=np.exp(rng.normal(0,.1)); r=th*reads(n,D)
      ex.append(np.log(np.median(r)) if False else minimize_scalar(lambda l: -np.sum(np.log(np.exp(l)/(np.exp(2*l)+r*r))),bounds=(-2,2),method='bounded').x-np.log(th))
      c=np.histogram(r,e)[0]
      def nll(l):
        p=np.diff(F(e/np.exp(l))); return -np.sum(c*np.log(np.maximum(p,1e-300)))
      sl.append(minimize_scalar(nll,bounds=(-2,2),method='bounded').x-np.log(th))
    row.append(np.var(ex)/np.var(sl))
  print(f'   K={K}: n=2 {row[0]:.3f}  n=5 {row[1]:.3f}  n=20 {row[2]:.3f}   sinc^2 {np.sinc(1/(2*K))**2:.3f}')
rng=np.random.default_rng(3)
m=8; D=200000
print('3. the count is the record\'s: m = 8 reads from one home toward 8 places across, recorded for many things;')
print('   the record (1, r1..r8) normalized: singular values s_k/s_1, k = 1..9. One read: always the Cauchy.')
for n in (3,5):
  X=rng.standard_normal((n,D)); U=rng.standard_normal((m,n-1))
  r=U@X[1:]/X[0]
  for K in (None,64,8,2):
    if K is None: q=r; lab='exact'
    else:
      th=np.arctan(r); j=np.clip(np.floor((th+pi/2)/(pi/K)),0,K-1); q=np.tan(-pi/2+(j+.5)*pi/K); lab=f'K={K}'
    V=np.vstack([np.ones(D),q]); V/=np.linalg.norm(V,axis=0)
    s=np.linalg.svd(V,compute_uv=False); s/=s[0]
    print(f'   n={n} {lab:6s}', ' '.join(f'{x:.3f}' for x in s), f'  gap s_{n}/s_{n+1} = {s[n-1]/s[n]:.1f}')

print('4. where it stops: a read toward the even place across, its slots counted in its own thumb (even = 0.125)')
rng=np.random.default_rng(5); D=400000; K=8
e=np.tan(np.arange(K+1)*pi/(2*K))
def show(lab,X):
    n=X.shape[0]; u=np.r_[0,np.ones(n-1)/np.sqrt(n-1)]
    r=np.abs(u@X/X[0]); t=np.median(r); w=np.histogram(r/t,e)[0]/D
    print(f'   {lab:34s} n={n:2d} thumb {t:5.2f}  slots:', ' '.join(f'{x:.3f}' for x in w))
for n in (2,3,20):
    s=rng.uniform(.3,3,n); show('Gaussian paint, members unequal',rng.standard_normal((n,D))*s[:,None])
for n in (2,3,20):
    show('members each even on [-1, 1]',rng.uniform(-1,1,(n,D)))

print('5. one read is the t with 1 degree of freedom (the Cauchy) whatever n; home against every place across totalled,')
print('   times sqrt(n - 1), is the t with n - 1: quartile against the t\'s')
from scipy.stats import t as tdist
rng=np.random.default_rng(6)
for n in (2,3,5,20):
    X=rng.standard_normal((n,D)); one=X[0]/X[1]; tot=X[0]/np.linalg.norm(X[1:],axis=0)*np.sqrt(n-1)
    print(f'   n={n:2d}  one read {np.quantile(one,.75):.3f} (t1 {tdist.ppf(.75,1):.3f})   totalled {np.quantile(tot,.75):.3f} (t{n-1} {tdist.ppf(.75,n-1):.3f})')
