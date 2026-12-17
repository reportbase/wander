"""GPD run 1: the Gaussian primes on the dial (plans/gpd-plan.md).

Each Gaussian prime a + bi in the open first quadrant (a, b >= 1, a^2 + b^2 prime, a != b) is read eight times on the
dial in integers: the bit is b >= a (the corner), the handover squares a + bi (below the corner (a^2 - b^2, 2ab), at or
above it (2ab, b^2 - a^2)). No division, no root, no pi. The byte is checked against the angle at 60 digits and in
float64, and the 256 slots are counted at X = 1e5, 1e6, 1e7.
"""
import sys, time, math
import numpy as np
import mpmath
from scipy.stats import chi2

X = 10**7
K = 256
mpmath.mp.dps = 60

def out(*a):
    print(*a); sys.stdout.flush()

t0 = time.time()
sieve = np.ones(X + 1, bool); sieve[:2] = False
for i in range(2, int(X**0.5) + 1):
    if sieve[i]: sieve[i*i::i] = False
r = int(X**0.5)
A, B = np.meshgrid(np.arange(1, r + 1, dtype=np.int64), np.arange(1, r + 1, dtype=np.int64), indexing='ij')
N2 = A*A + B*B
m = (N2 <= X) & (A != B)
m[m] = sieve[N2[m]]
a_s, b_s, n_s = A[m], B[m], N2[m]
out(f'Gaussian primes in the open first quadrant, norm <= {X}: {len(a_s)} '
    f'(primes p = 1 mod 4 up to X: {int(np.count_nonzero(sieve[1::4]))}, twice that {2*int(np.count_nonzero(sieve[1::4]))})')
out(f'sieve and pairs: {time.time()-t0:.1f} s')

def dial(a, b):
    byte = 0
    for _ in range(8):
        if a == b: raise ValueError('edge')
        if b > a:
            byte = 2*byte + 1
            a, b = 2*a*b, b*b - a*a
        else:
            byte = 2*byte
            a, b = a*a - b*b, 2*a*b
    return byte, max(a.bit_length(), b.bit_length())

t0 = time.time()
dial_b = np.empty(len(a_s), np.int64); maxbits = 0
for i, (a, b) in enumerate(zip(a_s.tolist(), b_s.tolist())):
    dial_b[i], bl = dial(a, b)
    maxbits = max(maxbits, bl)
t_dial = time.time() - t0
out(f'the dial: {t_dial:.1f} s for {len(a_s)} bytes; largest integer after the eighth handover {maxbits} bits; no edge met')

t0 = time.time()
flt = np.floor(K * np.arctan2(b_s.astype(float), a_s.astype(float)) / (np.pi / 2)).astype(np.int64)
t_flt = time.time() - t0
out(f'the angle, float64: {t_flt:.3f} s (vectorized); disagreements with the dial: {int(np.count_nonzero(flt != dial_b))}')

t0 = time.time()
q = mpmath.pi / 2; bad = 0
for i, (a, b) in enumerate(zip(a_s.tolist(), b_s.tolist())):
    if int(mpmath.floor(K * mpmath.atan2(b, a) / q)) != dial_b[i]: bad += 1
out(f'the angle, 60 digits: {time.time()-t0:.1f} s; disagreements with the dial: {bad}')
idx = np.nonzero(flt != dial_b)[0]
for i in idx[:10]:
    out(f'  float disagreement: a={a_s[i]} b={b_s[i]} dial {dial_b[i]} float {flt[i]}')

out('\nTHE SLOTS')
devs = {}
for Xs in (10**5, 10**6, 10**7):
    sel = n_s <= Xs
    c = np.bincount(dial_b[sel], minlength=K); n = int(sel.sum()); e = n / K
    chi = float(((c - e)**2 / e).sum()); p = float(chi2.sf(chi, K - 1))
    dev = float(np.max(np.abs(c - e)) / e)
    pr = c / n; H = float(-(pr[pr > 0] * np.log2(pr[pr > 0])).sum())
    miller = (K - 1) / (2 * n * math.log(2))
    devs[Xs] = dev
    out(f'X={Xs:>9}: N={n:>7}, per slot {e:8.1f}, max |dev|/e {dev:.4f} (Poisson sd/e {1/math.sqrt(e):.4f}), '
        f'chi2 {chi:7.1f} (dof 255), p {p:.3g}, shortfall {8-H:.3e} bits, Miller {miller:.3e}')
    if Xs == X: cX, chiX, pX, devX = c, chi, p, dev
bits = [(dial_b >> (7 - k)) & 1 for k in range(8)]
out('share of ones, bits 1..8: ' + ' '.join(f'{float(np.mean(x)):.5f}' for x in bits))
e = len(a_s) / K
z = (cX - e) / math.sqrt(e)
out(f'slot z-scores at X=1e7: sd {np.std(z):.3f}, min {z.min():.2f} (slot {int(z.argmin())}), max {z.max():.2f} (slot {int(z.argmax())})')
out(f'first eight slots (near home) z: ' + ' '.join(f'{v:.2f}' for v in z[:8]))
out(f'last eight slots (near the horizon) z: ' + ' '.join(f'{v:.2f}' for v in z[-8:]))

out('\nVERDICTS')
out(f'G1: dial = 60-digit angle for every prime, no edge: {"held" if bad == 0 else "KILLED"}')
out(f'G2: max |dev|/e at 1e7 = {devX:.4f} < 0.05: {"held" if devX < 0.05 else "KILLED"}')
g3 = devs[10**5] > devs[10**6] > devs[10**7]
out(f'G3: max dev falls {devs[10**5]:.4f} > {devs[10**6]:.4f} > {devs[10**7]:.4f}: {"held" if g3 else "KILLED"}')
out(f'G4: chi2 p at 1e7 = {pX:.3g} > 0.001: {"held" if pX > 0.001 else "KILLED"}')
nf = int(np.count_nonzero(flt != dial_b))
out(f'G5: float64 disagreements {nf} < 10: {"held" if nf < 10 else "KILLED"}')
