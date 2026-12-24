"""TEK, what is worked out first: a K with two ways to fail. m parts, each kept in K slots, composed into a whole read in
KW slots. Too coarse: the whole from the kept parts falls in another slot, chance A(m) KW/K, A(m) = E|sum of m evens on
(-1/2, 1/2)|. Too fine: a part read again, jitter s each time in turns of the ring, falls in another slot, chance
(2/sqrt(pi)) s K. Two rules: 'each' moves K by one at every miss; 'often' moves it by one only when a block of N acts
misses more than q. Run: python3 -I runs/tek/predict.py"""
import math
import numpy as np
KW, Q, N, B = 8, 0.2, 2000, 300
def A(m):                       # E|S| by convolution on a fine grid (m small) or the normal's limit with its next term
    if m > 64: return math.sqrt(m/12)*math.sqrt(2/math.pi)*(1 + 1/(20*m))
    n = 400; u = np.ones(n)/n; p = np.ones(1)
    for _ in range(m): p = np.convolve(p, u)
    x = (np.arange(len(p)) - (len(p)-1)/2)/n
    return float((p*np.abs(x)).sum())
up = lambda K, m, kw=KW: min(1, A(m)*kw/K)
dn = lambda K, s: min(1, 2/math.sqrt(math.pi)*s*K)
def tail(p):                    # chance that a block of N misses more than q
    k = int(round(Q*N)); mu = N*p; sd = math.sqrt(max(N*p*(1-p), 1e-12))
    return 0.5*math.erfc((k + 0.5 - mu)/sd/math.sqrt(2))
def ends(m, s, kw=KW): return A(m)*kw/Q, Q*math.sqrt(math.pi)/2/s
def meet(m, s, kw=KW): return math.sqrt(A(m)*kw*math.sqrt(math.pi)/2/s)
def rest_each(m, s, top=2000):  # the mean K the rule 'each' rests at, exact for a walk of single steps
    a = A(m); lw = [0.0]
    for K in range(2, top): u, d = min(1, a*KW/K), dn(K+1, s); u0, d1 = u*(1-dn(K, s)), d*(1-min(1, a*KW/(K+1))); lw.append(lw[-1] + math.log(max(u0,1e-300)/max(d1,1e-300)))
    w = np.exp(np.array(lw)-max(lw)); K = np.arange(2, top+1); return float((w*K).sum()/w.sum())
def often(start, m, path, top=200):   # the rule 'often' along a path of (jitter, blocks): mean K at the end of each leg
    a = A(m); p = np.zeros(top+1); p[start] = 1; out = []
    for s, b in path:
        U = np.array([0, 0]+[tail(min(1, a*KW/K)) for K in range(2, top+1)]); D = np.array([0, 0]+[tail(dn(K, s)) for K in range(2, top+1)])
        u, d = U*(1-D), D*(1-U); d[2] = 0; u[top] = 0
        for _ in range(b): p = p*(1-u-d) + np.roll(p*u, 1) + np.roll(p*d, -1)
        out.append(float((p*np.arange(top+1)).sum()))
    return out
if __name__ == '__main__':
    print('A(m):', {m: round(A(m), 4) for m in (1, 4, 16, 64)})
    lo, hi = ends(4, .002); print(f'm 4, jitter .002: ends {lo:.1f} and {hi:.1f}, meeting {meet(4, .002):.1f}, root of the ends\' product {math.sqrt(lo*hi):.1f}')
    print("T1 'each', rests at (mean K; where the two chances are equal):")
    for m, s in ((4, .008), (4, .002), (4, .0005), (1, .002), (16, .002), (64, .002)): print(f'  m {m:3d} jitter {s}: {rest_each(m, s):.2f}; {meet(m, s):.2f}')
    print("T2 'often', 300 blocks from", {k: round(often(k, 4, [(.002, B)])[0], 1) for k in (6, 12, 30, 45, 60, 80, 120)})
    P = [(.002, 100), (.006, 100), (.002, 100)]
    print("T3 jitter .002, .006, .002: 'often' from 60", [round(x, 1) for x in often(60, 4, P)], " 'each' rests", [round(rest_each(4, s), 1) for s, _ in P])
    f = lambda m, s: math.sqrt(A(m)*KW*2/math.sqrt(math.pi)*s)
    print('T4 the least the worse of the two chances can be, jitter .002:', {m: round(f(m, .002), 4) for m in (16, 46, 92, 184)})
    print('   largest m that holds:', next(m for m in range(65, 400) if f(m, .002) > Q) - 1, 'at .002;', next((m for m in range(1, 64) if f(m, .004) > Q)) - 1, 'at .004')
