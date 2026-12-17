"""ZBW run 1: the Z boson's peak, read by votes and fitted (plans/zbw-plan.md).

Data: uproot-Zmumu.root from scikit-hep-testdata 0.6.9 (sha256 8290ddc1...ad64), path in ZMUMU or the package's cache.
The read: pivots moved by one bit an event (M > m or not), step halved on a reversal, in a window of +-W GeV about
the median pivot, the window moved until the median pivot is the median of its own window.
The fit: Breit-Wigner convolved with a Gaussian (Voigt), normalized over the same window, maximum likelihood.
"""
import hashlib, os, sys
import numpy as np
import uproot
from scipy.special import voigt_profile
from scipy.optimize import minimize, brentq
from scipy.integrate import quad

PDG_M, PDG_G = 91.18787, 2.4955
PATH = os.environ.get('ZMUMU', '/root/.local/skhepdata/uproot-Zmumu.root')
SHA = '8290ddc1f2b1f866f30df016558936da27107f7f5b87e574c741f2baab1bad64'

def out(*a):
    print(*a); sys.stdout.flush()

h = hashlib.sha256(open(PATH, 'rb').read()).hexdigest()
out('file', os.path.basename(PATH), 'sha256', h, 'ok' if h == SHA else 'MISMATCH')
t = uproot.open(PATH)['events']
a = t.arrays(['E1', 'px1', 'py1', 'pz1', 'E2', 'px2', 'py2', 'pz2', 'M', 'Type'], library='np')
M = a['M'].astype(float)
m2 = (a['E1'] + a['E2'])**2 - (a['px1'] + a['px2'])**2 - (a['py1'] + a['py2'])**2 - (a['pz1'] + a['pz2'])**2
Mc = np.sqrt(np.clip(m2, 0, None))
out('events', len(M), 'max |M - M(four-vectors)|', f'{np.max(np.abs(M - Mc)):.2e}', 'GeV')
out('types', {str(k): int(v) for k, v in zip(*np.unique(a['Type'], return_counts=True))})
out('M range', f'{M.min():.2f}', 'to', f'{M.max():.2f}', 'GeV')

def vote(x, frac, start, step=1.0, tol=1e-6):
    """The pivot moved by bits: each pass, the share of events above it against 1 - frac decides one step up or down;
    the step halves when the direction turns. Returns the pivot and the count of steps (each a bit of the whole batch)."""
    m, d0, n = start, 0, 0
    while step > tol:
        up = np.count_nonzero(x > m) > (1 - frac) * len(x)
        d = 1 if up else -1
        if d0 and d != d0: step /= 2
        m += d * step; d0 = d; n += 1
    return m, n

def read(x, W, start=90.0):
    m = start
    for it in range(50):
        w = x[np.abs(x - m) <= W]
        m2_, n = vote(w, 0.5, m)
        if abs(m2_ - m) < 1e-5: m = m2_; break
        m = m2_
    w = x[np.abs(x - m) <= W]
    q1, n1 = vote(w, 0.25, m)
    q3, n3 = vote(w, 0.75, m)
    return m, q1, q3, len(w), it + 1, n + n1 + n3

W = 10.0
med, q1, q3, nw, its, bits = read(M, W)
b = (q3 - q1) / 2
out(f'\nTHE READ (window +-{W} GeV, self-centred in {its} moves, {bits} bit-steps in the last pass)')
out(f'events in window {nw}; median {med:.4f}; q1 {q1:.4f}; q3 {q3:.4f}; b {b:.4f} GeV')
w = M[np.abs(M - med) <= W]
out(f'check against numpy: median {np.median(w):.4f}, quartiles {np.quantile(w, .25):.4f} {np.quantile(w, .75):.4f}')

rng = np.random.default_rng(1)
bm, bb = [], []
for _ in range(1000):
    s = rng.choice(w, len(w))
    bm.append(np.median(s)); bb.append((np.quantile(s, .75) - np.quantile(s, .25)) / 2)
out(f'bootstrap (1000, seed 1): median +- {np.std(bm):.4f}, b +- {np.std(bb):.4f} GeV')
for Wx in (5.0, 15.0):
    r = read(M, Wx)
    out(f'window +-{Wx}: events {r[3]}, median {r[0]:.4f}, b {(r[2]-r[1])/2:.4f}')
out(f'share of all events below 81 GeV: {np.mean(M < 81):.4f}')

lo, hi = med - W, med + W
def nll(p, fixG):
    if fixG: Mz, sg = p; G = PDG_G
    else: Mz, G, sg = p
    if sg <= 0.01 or G <= 0.01: return 1e12
    norm = quad(lambda m: voigt_profile(m - Mz, sg, G / 2), lo, hi, limit=200)[0]
    return -np.sum(np.log(voigt_profile(w - Mz, sg, G / 2) / norm))

def errs(f, p):
    p = np.array(p, float); k = len(p); H = np.zeros((k, k)); e = 1e-3
    for i in range(k):
        for j in range(k):
            pp = [p.copy() for _ in range(4)]
            pp[0][i] += e; pp[0][j] += e; pp[1][i] += e; pp[1][j] -= e
            pp[2][i] -= e; pp[2][j] += e; pp[3][i] -= e; pp[3][j] -= e
            H[i, j] = (f(pp[0]) - f(pp[1]) - f(pp[2]) + f(pp[3])) / (4 * e * e)
    return np.sqrt(np.diag(np.linalg.inv(H)))

fa = minimize(lambda p: nll(p, True), [med, 1.0], method='Nelder-Mead', options={'xatol': 1e-6, 'fatol': 1e-8})
ea = errs(lambda p: nll(p, True), fa.x)
fb = minimize(lambda p: nll(p, False), [med, PDG_G, 1.0], method='Nelder-Mead', options={'xatol': 1e-6, 'fatol': 1e-8, 'maxiter': 4000})
eb = errs(lambda p: nll(p, False), fb.x)
out('\nTHE FIT (Voigt, maximum likelihood, normalized over the window)')
out(f'(a) Gamma fixed {PDG_G}: M {fa.x[0]:.4f} +- {ea[0]:.4f}, sigma {fa.x[1]:.4f} +- {ea[1]:.4f} GeV')
out(f'(b) all free: M {fb.x[0]:.4f} +- {eb[0]:.4f}, Gamma {fb.x[1]:.4f} +- {eb[1]:.4f}, sigma {fb.x[2]:.4f} +- {eb[2]:.4f} GeV')

# Z5: the Voigt quartile half-width with PDG Gamma and fit (a)'s sigma, over the same window (truncated, as b is)
Mz, sg = fa.x
pdf = lambda m: voigt_profile(m - Mz, sg, PDG_G / 2)
Z = quad(pdf, lo, hi, limit=200)[0]
cdf = lambda x: quad(pdf, lo, x, limit=200)[0] / Z
vq1 = brentq(lambda x: cdf(x) - .25, lo, hi); vq3 = brentq(lambda x: cdf(x) - .75, lo, hi)
vb = (vq3 - vq1) / 2
out(f'Voigt (PDG Gamma, fit sigma) quartile half-width in the window: {vb:.4f} GeV; the Breit-Wigner alone: {PDG_G/2:.4f}')

out('\nVERDICTS')
v = [('Z1', abs(med - PDG_M), 0.5, 'median - PDG'),
     ('Z2', abs(fa.x[0] - PDG_M), 0.5, 'fit (a) M - PDG'),
     ('Z3', abs(med - fa.x[0]), 0.3, 'median - fit (a) M')]
for k, d, tol, what in v:
    out(f'{k}: |{what}| = {d:.4f} GeV, tolerance {tol}: {"held" if d <= tol else "KILLED"}')
out(f'Z4: b = {b:.4f}, band (1.248, 2.5): {"held" if 1.248 < b < 2.5 else "KILLED"}')
r5 = abs(vb - b) / b
out(f'Z5: |Voigt b - b| / b = {r5:.4f}, tolerance 0.10: {"held" if r5 <= 0.10 else "KILLED"}')
