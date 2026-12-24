"""PBC: a ring whose count K moves by one when more than a share q of a block of n acts fails, worked exactly before any
is drawn (plans/pbc-plan.md). A thing of four parts read in two slots: the whole fails, too coarse, with p = 14/(15 K);
the parts fail, too fine, with p = 2 s K/pi^(1/2). The ends are where each is q: lo = 14/(15 q), hi = q pi^(1/2)/(2 s).
Below lo K goes up at nearly every block, above hi down. set(lo, hi) gives q and s for ends wanted."""
import numpy as np
from math import lgamma, log, exp, pi, sqrt
KS = np.arange(3, 11)
def set(lo, hi): q = 14/(15*lo); return q, q*sqrt(pi)/(2*hi)
def over(n, p, q):                                                   # chance that more than a share q of n acts fail
    k0 = int(np.floor(q*n+1e-9))+1; k = np.arange(k0, n+1)
    lg = np.array([lgamma(n+1)-lgamma(i+1)-lgamma(n-i+1) for i in k]); return float(min(1, np.exp(lg+k*log(p)+(n-k)*log(1-p)).sum()))
def chain(lo, hi, n):
    q, s = set(lo, hi); P = np.zeros((len(KS),)*2)
    for i, K in enumerate(KS):
        u, d = over(n, 14/15/K, q), over(n, 2*s*K/sqrt(pi), q); up, dn = u*(1-d), d*(1-u)
        if i+1 < len(KS): P[i, i+1] = up
        if i: P[i, i-1] = dn
        P[i, i] = 1-P[i].sum()
    return P
def rest(P):
    w = np.linalg.matrix_power(P, 1 << 40); v = w.mean(0); return v/v.sum()
CASES = {'one count between the ends': (4.75, 5.25), 'none': (5.25, 5.75), 'two': (4.5, 6.5)}
NS = {'one count between the ends': (400, 2500, 10000), 'none': (400, 2500, 10000), 'two': (400, 1600, 3600)}
def say(lo, hi, n):
    P = chain(lo, hi, n); v = rest(P); r = 1-np.diag(P); f = v*r; stay = 1/f.sum()
    m2 = (f/f.sum()*(2-r)/r**2).sum(); return v, stay, sqrt(max(0, m2-stay**2))/stay
if __name__ == '__main__':
    print('ends, acts a block: share of the time at 4, 5, 6, 7; mean stay at a count in blocks; its spread over its mean')
    for c, (lo, hi) in CASES.items():
        print(f'{c}: {lo} to {hi}; q {set(lo, hi)[0]:.4f}, jitter {set(lo, hi)[1]:.4f}')
        for n in NS[c]:
            v, stay, cv = say(lo, hi, n); print(f'  {n:6d}:', ' '.join(f'{x:.3f}' for x in v[1:5]), f' {stay:.4g}  {cv:.2f}')
    print('the ends half a count apart, moved from one count to the next, 10,000 acts: share at 5, at 6, mean stay')
    for c in (5, 5.125, 5.25, 5.375, 5.5, 5.625, 5.75, 5.875, 6):
        v, stay, cv = say(c-.25, c+.25, 10000); print(f'  middle {c}: {v[2]:.3f} {v[3]:.3f} {stay:.4g}')
