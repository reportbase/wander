"""GPD run 1, worked out after the run on the same counts (not predicted): the mirror, the octant's chi2 and its
lower tail, the max |z| expected by chance over 128 slots, and the axis (inert primes, norm p^2) left out."""
import numpy as np, math
from scipy.stats import chi2, norm
X, K = 10**7, 256
sieve = np.ones(X + 1, bool); sieve[:2] = False
for i in range(2, int(X**0.5) + 1):
    if sieve[i]: sieve[i*i::i] = False
r = int(X**0.5)
A, B = np.meshgrid(np.arange(1, r+1), np.arange(1, r+1), indexing='ij'); N2 = A*A + B*B
m = (N2 <= X) & (A != B); m[m] = sieve[N2[m]]
a, b = A[m].astype(float), B[m].astype(float)
byte = np.floor(K*np.arctan2(b, a)/(np.pi/2)).astype(int)   # equal to the dial's in run 1, every prime
c = np.bincount(byte, minlength=K)
print('mirror: c[j] == c[255-j] for every j:', bool(np.all(c == c[::-1])))
o = c[:128]; n = o.sum(); e = n/128
chi = ((o-e)**2/e).sum()
print(f'first octant: N={n}, 128 slots, chi2 {chi:.1f} on 127 dof; upper p {chi2.sf(chi,127):.4f}; lower p (this even or more) {chi2.cdf(chi,127):.2e}')
print(f'variance of counts / Poisson: {np.var(o)/e:.3f}')
for Xs in (10**5, 10**6):
    s = (A[m]**2 + B[m]**2) <= Xs
    cc = np.bincount(byte[s], minlength=K)[:128]; ee = cc.sum()/128
    print(f'  X={Xs}: variance / Poisson {np.var(cc)/ee:.3f}')
z = (o-e)/math.sqrt(e)
p_one = 2*norm.sf(2.73)
print(f'slot 0 z {z[0]:.2f}; chance that the largest |z| of 128 Poisson slots exceeds 2.73: {1-(1-p_one)**128:.2f}; '
      f'that it exceeds G2\'s 5% (z {0.05*math.sqrt(e):.2f}): {1-(1-2*norm.sf(0.05*math.sqrt(e)))**128:.2f}')
inert = [p for p in range(3, r+1) if sieve[p] and p % 4 == 3]
print(f'inert primes p = 3 mod 4 with p^2 <= X (Gaussian primes on the axis, angle 0): {len(inert)}; '
      f'slot 0 with them, z {((o[0]+len(inert))-(n+len(inert))/128)/math.sqrt((n+len(inert))/128):.2f}')
