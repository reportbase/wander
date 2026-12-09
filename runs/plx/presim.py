# Before any Gaia value is read: the stated error model (Gaussian parallax errors about one true parallax)
# simulated to set P3's and P4's bands. Seed 1.
import numpy as np
rng = np.random.default_rng(1)
def hill(x, k):
    x = np.sort(x)[::-1]; return 1/np.mean(np.log(x[:k]/x[k]))
for f_lo, f_hi, N in [(1,2,500),(1,2,2000),(2,6,500),(2,6,2000)]:
    hs=[]; rs=[]; rm=[]
    for t in range(300):
        f = rng.uniform(f_lo, f_hi, N)
        x = 1 + f*rng.standard_normal(N)            # parallax in units of the true one
        r = np.abs(1/x); k = max(50, N//10)
        hs.append(hill(r, k))
        def iqr(est, n):
            v=[est(rng.choice(1/x, n)) for _ in range(400)]; q=np.percentile(v,[25,75]); return q[1]-q[0]
        if t < 30:
            rs.append(iqr(np.mean,400)/iqr(np.mean,25))
            def medpar(s): return np.median(1/s)
            rm.append(iqr(lambda s: np.median(s), 400)/iqr(lambda s: np.median(s), 25))
    print(f"f in [{f_lo},{f_hi}) N={N}: Hill 5-95% {np.percentile(hs,[5,50,95]).round(3)}; mean IQR ratio 400/25 {np.percentile(rs,[5,50,95]).round(3)}; median(1/x) ratio {np.percentile(rm,[5,50,95]).round(3)}")

# P4 by disjoint groups (no resampling): IQR of group means at n=64 over that at n=4; finite variance gives 0.25.
print("disjoint groups:")
def ratio(v, est):
    v = rng.permutation(v); out=[]
    for n in (4, 64):
        g = v[:len(v)//n*n].reshape(-1, n); m = est(g, axis=1); q = np.percentile(m,[25,75]); out.append(q[1]-q[0])
    return out[1]/out[0]
for f_lo, f_hi, N in [(1,2,1000),(1,2,2000),(2,6,1000),(0.02,0.1,2000)]:
    a=[];b=[]
    for t in range(500):
        f = rng.uniform(f_lo, f_hi, N); x = 1 + f*rng.standard_normal(N)
        a.append(ratio(1/x, np.mean)); b.append(ratio(x, np.median))
    print(f"f in [{f_lo},{f_hi}) N={N}: mean(1/x) {np.percentile(a,[5,50,95]).round(3)}; median(x) {np.percentile(b,[5,50,95]).round(3)}")
