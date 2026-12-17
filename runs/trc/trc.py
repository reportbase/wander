"""TRC run 1 (plans/trc-plan.md): every degree-1 prime ideal of Z[theta], theta = 2cos(2pi/7), to X = 10^8, its
generator put in the two-rectangle domain F by integer tests, its 8 digits written by the dial in integers; the
writer's route at 50 digits (p <= 10^7) and in float64 (all); the triples; Hecke's evenness; the cost.
Run: python3 -I runs/trc/trc.py OUTDIR"""
import sys, os, time, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from multiprocessing import Pool
import geom

X = int(float(sys.argv[2])) if len(sys.argv) > 2 else 10**8; DIG = 8; OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
T0 = time.time()
def log(*a): print(*a, f'[{time.time() - T0:.0f} s]', flush=True)

# ---- T0 in float: 10^6 points, each in exactly one translate
rng = np.random.default_rng(1)
P = rng.uniform(-6, 6, (10**6, 2)); hits = np.zeros(len(P), int)
for m in range(-20, 21):
    for n in range(-20, 21): hits += geom.inF(P - m * geom.XU - n * geom.XV)
log('T0 float: points by number of translates holding them', np.bincount(hits, minlength=3).tolist())

# ---- the split primes
s = np.ones(X + 1, bool); s[:2] = False
for i in range(2, int(X**0.5) + 1):
    if s[i]: s[i*i::i] = False
isprime = s; del s
idx = np.arange(X + 1); split = isprime & ((idx % 7 == 1) | (idx % 7 == 6)); del idx
log('split primes', int(split.sum()))

# ---- the box: |sigma_i| <= e^{max x_i over F} X^{1/3}
th = np.array([2*np.cos(2*np.pi*j/7) for j in (1, 2, 3)])
Bx = np.array([geom.A, geom.D, geom.C]) + 1e-9          # max x1 = a, max x2 = d, max x3 = -(x1 + x2) at (-c, 0) = c
Bd = np.exp(Bx) * X**(1/3) * (1 + 1e-9)
Vm = np.array([[1, t, t*t] for t in th]); Vi = np.linalg.inv(Vm)
cmax = int(np.ceil(np.abs(Vi[2]) @ Bd)); bmax = int(np.ceil(np.abs(Vi[1]) @ Bd))
def nmul(x, y):
    a0, a1, a2 = x; b0, b1, b2 = y
    c0 = a0*b0; c1 = a0*b1 + a1*b0; c2 = a0*b2 + a1*b1 + a2*b0; c3 = a1*b2 + a2*b1; c4 = a2*b2
    return (c0 + c3 - c4, c1 + 2*c3 - c4, c2 - c3 + 3*c4)
def ngal(x): a, b, c = x; return (a - 2*b + 3*c, -c, b - c)
cands = []; npts = 0
bs = np.arange(-bmax, bmax + 1)
for c in range(-cmax, cmax + 1):
    lo = np.max([-Bd[i] - bs*th[i] - c*th[i]**2 for i in range(3)], 0)
    hi = np.min([Bd[i] - bs*th[i] - c*th[i]**2 for i in range(3)], 0)
    lo = np.ceil(lo).astype(np.int64); hi = np.floor(hi).astype(np.int64); ok = hi >= lo
    if not ok.any(): continue
    bb, l, h = bs[ok], lo[ok], hi[ok]; cnt = h - l + 1; npts += int(cnt.sum())
    B = np.repeat(bb, cnt); Aa = np.repeat(l, cnt) + (np.arange(cnt.sum()) - np.repeat(np.cumsum(cnt) - cnt, cnt))
    Cc = np.full(len(Aa), c, np.int64)
    x = (Aa, B, Cc); g1 = ngal(x); g2 = ngal(g1); N = nmul(x, nmul(g1, g2))[0]
    aN = np.abs(N); k = (aN >= 2) & (aN <= X)
    k[k] = split[aN[k]]
    if not k.any(): continue
    a_, b_, c_ = Aa[k], B[k], Cc[k]; NN = N[k]
    e = a_[:, None] + b_[:, None]*th + c_[:, None]*th**2
    xx = np.log(np.abs(e)) - np.log(np.abs(NN))[:, None] / 3
    tol = 1e-7
    x1, x2 = xx[:, 0], xx[:, 1]
    inf = (((-geom.C - tol <= x1) & (x1 < geom.A - geom.C + tol) & (-tol <= x2) & (x2 < geom.D + tol)) |
           ((geom.A - geom.C - tol <= x1) & (x1 < geom.A + tol) & (-tol <= x2) & (x2 < geom.B + tol))) & (e[:, 0] > 0)
    for t in zip(a_[inf].tolist(), b_[inf].tolist(), c_[inf].tolist(), NN[inf].tolist()): cands.append(t)
log(f'box: |c| <= {cmax}, |b| <= {bmax}, {npts} elements; candidates {len(cands)}')

def work(chunk):
    import mpmath as mp
    from gmpy2 import mpz
    import dial, ring
    mp.mp.dps = 50
    tm = [2*mp.cos(2*mp.pi*j/7) for j in (1, 2, 3)]
    def xm(e):
        sv = [e[0] + e[1]*t + e[2]*t*t for t in tm]; l = [mp.log(abs(v)) for v in sv]; m = sum(l)/3; return [l[0]-m, l[1]-m]
    xu, xv = xm(dial.U), xm(dial.V); a, b = xu; c, d = -xv[0], xv[1]
    def inFm(x): return ((-c <= x[0] < a - c) and (0 <= x[1] < d)) or ((a - c <= x[0] < a) and (0 <= x[1] < b))
    def digits_mp(x):
        w = 0
        for _ in range(DIG):
            y = [2*x[0], 2*x[1]]
            for mm, nn in dial.CAND:
                z = [y[0] - mm*xu[0] - nn*xv[0], y[1] - mm*xu[1] - nn*xv[1]]
                if inFm(z): w = w*4 + (mm & 1)*2 + (nn & 1); x = z; break
            else: return -1
        return w
    out = []
    for a0, b0, c0, N in chunk:
        g = (mpz(a0), mpz(b0), mpz(c0))
        if not ring.s1_pos(g): continue
        dial.Counter_.n = 0; dial.Counter_.narrowed = 0
        if not dial.inF(g): continue
        n0, r0 = dial.Counter_.n, dial.Counter_.narrowed
        dial.Counter_.n = 0; dial.Counter_.narrowed = 0
        w = 0
        for d1, d2 in dial.digits(g, DIG): w = w*4 + d1*2 + d2
        wm = digits_mp(xm(g)) if abs(N) <= 10**7 else -2
        out.append((a0, b0, c0, N, w, wm, dial.Counter_.n, dial.Counter_.narrowed, n0, r0))
    return out

if __name__ == '__main__':
    cands.sort(key=lambda t: abs(t[3]))
    chunks = [cands[i::400] for i in range(400)]
    res = []
    with Pool(4) as pool:
        for i, r in enumerate(pool.imap_unordered(work, chunks)):
            res += r
            if i % 40 == 39: log(f'chunks {i + 1}/400, ideals {len(res)}')
    R = np.array(res, dtype=object)
    np.save(os.path.join(OUT, 'ideals.npy'), np.array([[int(v) for v in r] for r in res], dtype=np.int64))
    log('ideals kept', len(res))
