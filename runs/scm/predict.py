"""SCM: what is worked out before the run. A write is read again; the two reads' places differ by z s sech(u), z the jitter's difference, s its
spread, u the log of how far the place lies from the nexus (a place off the nexus turns less for the same jitter). A miss: another slot."""
import numpy as np
Z = {}
def z(law, n=200000):
    """the difference of two reads' jitters, each the difference of two streams' (c and d), as a size: spread 1 a stream, so 2; the half turn per log
    halves it, so 1. Drawn evenly by quantiles for the even spread, by a fixed seed for the sums."""
    if law not in Z:
        r = np.random.default_rng(0)
        d = {'normal': lambda: r.standard_normal((4, n)), 'even': lambda: r.uniform(-3**.5, 3**.5, (4, n)), 'peaked': lambda: r.laplace(0, 2**-.5, (4, n))}[law]()
        Z[law] = np.abs(d[0]-d[1]-d[2]+d[3])/2
    return Z[law]
def missed(K, s, u=0., law='normal', wander=.2):
    return np.mean([np.minimum(1, z(law)*s/np.cosh(v)*K/(np.pi/2)).mean() for v in u+np.linspace(-wander, wander, 9)])
def settles(s, u=0., law='normal', r=1):
    lo, hi = 1., 1e7
    while hi/lo > 1.0001:
        K = (lo*hi)**.5
        if missed(K, s, u, law) < 1/(1+r): lo = K
        else: hi = K
    return K
def chain(s, u=0., law='normal', r=1):
    """the mean K the count rests at, from the chances of a hold and a miss at every whole K"""
    n = int(max(40, 2.6*settles(s, u, law, r))); K = np.arange(2, n); g = np.unique(np.geomspace(2, n, 60)); q = np.interp(K, g, [missed(k, s, u, law) for k in g])
    A = np.zeros((len(K), len(K))); i = np.arange(len(K))
    np.add.at(A, (np.minimum(i+1, len(K)-1), i), 1-q); np.add.at(A, (np.maximum(i-r, 0), i), q)
    w = np.linalg.solve(A-np.eye(len(K))+np.ones_like(A), np.ones(len(K))); return float((w*K).sum()/w.sum())
def climb(s, K, share=.9):
    """acts for K to come from where it starts to within a tenth of where it settles, one a time, by the mean step"""
    E = settles(s); q = np.array([missed(E*x, s) for x in np.linspace(0, 12, 241)]); n = 0
    up = K < E
    while (K < share*E) if up else (K > (2-share)*E): K += 1-2*np.interp(K/E, np.linspace(0, 12, 241), q); n += 1
    return n
def kept(K, s):
    """bits a write and its second reading have in common, and the most any K could give"""
    d = z('normal')*s*K/(np.pi/2); k = np.arange(0, int(d.max())+3)
    p = np.array([np.maximum(0, 1-np.abs(d-j)).mean() if j == 0 else (np.maximum(0, 1-np.abs(d-j))).mean() for j in k]); p[1:] /= 2
    H = -(p[0]*np.log2(p[0])+2*np.sum(p[1:][p[1:] > 0]*np.log2(p[1:][p[1:] > 0])))
    return np.log2(K)-H, np.log2((np.pi/2)/(s*(2*np.pi*np.e)**.5))
if __name__ == '__main__':
    f = lambda d: {k: round(float(v), 3) for k, v in d.items()}
    print('where holds and misses are equal, K times the jitter:', f({l: settles(.005, law=l)*.005 for l in ('normal', 'even', 'peaked')}))
    print('S1 mean K by jitter:', f({s: chain(s) for s in (.1, .03, .01, .003)}))
    print('S2 mean K at 0.02 by the jitter\'s law:', f({l: chain(.02, law=l) for l in ('normal', 'even', 'peaked')}))
    print('S3 mean K at 0.02, the thumb taken anew for the second reading:', round(chain(.02*2**.5), 2))
    print('S4 mean K at 0.02, d/c over b/a at 1, 2, 5, 20:', f({k: chain(.02, np.log(k)) for k in (1, 2, 5, 20)}))
    print('S5 mean K at 0.02, r fewer after a miss:', f({r: chain(.02, r=r) for r in (1, 2, 4, 9)}))
    print('S6 acts to within a tenth, jitter 0.005: from 2,', climb(.005, 2), '; from ten times too fine,', climb(.005, 10*settles(.005)))
    m, K = kept(1e6, .005)[1], settles(.005)
    print('S7 bits short of the most any K holds, jitter 0.005: r', f({r: m-kept(settles(.005, r=r), .005)[0] for r in (1, 2, 4, 9)}), ' at 2 and 4 times the K of r = 1:', f({x: m-kept(x*K, .005)[0] for x in (2, 4)}))
    print('the slot\'s own spread over one reading\'s jitter at the settled K:', round((np.pi/2)/(12**.5*K)/(.005/2**.5), 3))
