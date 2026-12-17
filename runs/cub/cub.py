"""CUB run 1: Z[cbrt2] on the dial (plans/cub-plan.md).

gamma = a + b theta + c theta^2, theta^3 = 2, held as the triple (a, b, c). Every test is the sign of an integer: the
sign of sigma1 is the sign of the norm; U >= 0 is the sign of N(2bc, ab, ac); Im sigma2's sign is that of b^3 - 2c^3;
Re sigma2's that of N(2a, -b, -c). The scale part squares and turns back by theta - 1 = 1/eps; the angle part squares on
the half turn. No cbrt2, no sqrt3, no pi, no logarithm.
"""
import sys, time, math, cmath
import numpy as np
from gmpy2 import mpz
from multiprocessing import Pool
import mpmath

XMAX = 10**8
M = 10; C = 1 << M
KS = [16, 32, 64, 128, 256]; GR = [4, 8, 16, 32]
def out(*a): print(*a); sys.stdout.flush()

def N(a, b, c): return a*a*a + 2*b*b*b + 4*c*c*c - 6*a*b*c
def sg(v): return (v > 0) - (v < 0)
def s1(a, b, c): return sg(N(a, b, c))
def mul(x, y):
    a, b, c = x; d, e, f = y
    return (a*d + 2*(b*f + c*e), a*e + b*d + 2*c*f, a*f + b*e + c*d)
def sq(a, b, c): return a*a + 4*b*c, 2*a*b + 2*c*c, b*b + 2*a*c
def tm(a, b, c): return -a + 2*c, a - b, b - c          # times theta - 1 = 1/eps
def te(a, b, c): return a + 2*(b + c), a + b + 2*c, a + b + c   # times eps
def u0(a, b, c): return s1(2*b*c, a*b, a*c)              # sign of U(gamma)
def im(a, b, c): return sg(b*b*b - 2*c*c*c)
def re(a, b, c): return s1(2*a, -b, -c)

def normal(a, b, c):
    """True when U(gamma) in [0, 1) exactly"""
    return u0(a, b, c) >= 0 and u0(*tm(a, b, c)) < 0

def word(a, b, c):
    a, b, c = mpz(a), mpz(b), mpz(c)
    assert s1(a, b, c) > 0 and normal(a, b, c)
    g = (a, b, c); ws = 0
    for _ in range(M):
        g = sq(*g); d = tm(*g); t = u0(*d)
        if t == 0: raise ValueError('scale edge')
        ws = 2*ws + (t > 0)
        if t > 0: g = d
    g = (a, b, c) if im(a, b, c) > 0 else (-a, -b, -c); wa = 0
    if im(*g) == 0: raise ValueError('angle edge')
    for _ in range(M):
        r = re(*g)
        if r == 0: raise ValueError('angle edge')
        wa = 2*wa + (r < 0)
        g = sq(*g)
        t = im(*g)
        if t == 0: raise ValueError('angle edge')
        if t < 0: g = (-g[0], -g[1], -g[2])
    return ws, wa

def chunk(pts):
    return np.array([word(*t) for t in pts], np.int64).reshape(-1, 2)

T = 2 ** (1/3); W3 = cmath.exp(2j*math.pi/3); EPS = 1 + T + T*T; P3 = XMAX ** (1/3) * (1 + 1e-9)
SQ3 = math.sqrt(3)

def enum(cs):
    A, B, Cc = [], [], []
    bmax = int(1.6 * P3) + 3
    b = np.arange(-bmax, bmax + 1, dtype=np.int64)
    for c in cs:
        t = b*T + c*T*T
        ii = SQ3/2 * T * (b - c*T)
        k = np.abs(ii) <= P3
        h = np.sqrt(np.maximum(P3*P3 - ii*ii, 0))
        lo = np.ceil(np.maximum(-t, t/2 - h)).astype(np.int64) - 2
        hi = np.floor(np.minimum(EPS*P3 - t, t/2 + h)).astype(np.int64) + 2
        k &= hi >= lo
        bb, lo, hi = b[k], lo[k], hi[k]
        n = hi - lo + 1
        if n.sum() == 0: continue
        bs = np.repeat(bb, n)
        aa = np.repeat(lo - np.r_[0, np.cumsum(n)[:-1]], n) + np.arange(n.sum())
        nn = aa**3 + 2*bs**3 + 4*c**3 - 6*aa*bs*c
        kk = (nn >= 5) & (nn <= XMAX)
        kk[kk] = SIEVE[nn[kk]]
        aa, bs = aa[kk], bs[kk]
        s1f = aa + bs*T + c*T*T
        z = aa + bs*T*W3 + c*T*T*W3*W3
        uf = np.log(s1f*s1f / np.abs(z)**2) / (3*math.log(EPS))
        kk = (s1f > 0) & (uf > -1e-6) & (uf < 1 + 1e-6)
        for x, y in zip(aa[kk].tolist(), bs[kk].tolist()):
            if normal(x, y, c):
                A.append(x); B.append(y); Cc.append(c)
    return A, B, Cc

def mp_words(pts):
    mpmath.mp.dps = 50
    t = mpmath.cbrt(2); w = mpmath.exp(2j*mpmath.pi/3); le = 3*mpmath.log(1 + t + t*t); r = []
    for a, b, c in pts:
        s = a + b*t + c*t*t; z = a + b*t*w + c*t*t*w*w
        U = mpmath.log(s*s / abs(z)**2) / le
        F = mpmath.fmod(mpmath.arg(z) + 2*mpmath.pi, mpmath.pi) / mpmath.pi
        r.append((int(mpmath.floor(C*U)), int(mpmath.floor(C*F))))
    return r

def var1(cells, N):
    h = np.bincount(cells, minlength=C).astype(float)
    cs = np.concatenate([[0], np.cumsum(np.r_[h, h])]); o = []
    for K in KS:
        L = C // K; e = N / K
        cnt = cs[np.arange(C) + L] - cs[np.arange(C)]
        o.append(float(np.mean((cnt - e)**2) / e))
    return o

def var2(cu, cf, N):
    o = []
    for g in GR:
        h = np.bincount((cu * g // C) * g + cf * g // C, minlength=g*g).astype(float); e = N / (g*g)
        o.append(float(np.mean((h - e)**2) / e))
    return o

SIEVE = np.ones(XMAX + 1, bool); SIEVE[:2] = False
for i in range(2, math.isqrt(XMAX) + 1):
    if SIEVE[i]: SIEVE[i*i::i] = False

if __name__ == '__main__':
    t0 = time.time()
    cmax = int(1.3 * P3) + 3
    cs = list(range(-cmax, cmax + 1))
    with Pool(4) as pool:
        got = pool.map(enum, [cs[i::16] for i in range(16)])
    A = np.array(sum((g[0] for g in got), []), dtype=object)
    B = np.array(sum((g[1] for g in got), []), dtype=object)
    Cc = np.array(sum((g[2] for g in got), []), dtype=object)
    Pn = np.array([N(int(a), int(b), int(c)) for a, b, c in zip(A, B, Cc)], np.int64)
    o = np.argsort(Pn, kind='stable'); A, B, Cc, Pn = A[o], B[o], Cc[o], Pn[o]
    out(f'generators: {len(Pn)} ({time.time()-t0:.1f} s)')

    pr = np.nonzero(SIEVE)[0]; pr = pr[pr >= 5]
    cube = np.array([q % 3 == 1 and pow(2, (q - 1) // 3, q) == 1 for q in pr.tolist()])
    want = np.where(pr % 3 == 2, 1, np.where(cube, 3, 0))
    have = np.zeros(len(pr), np.int64)
    idx = np.searchsorted(pr, Pn); assert np.all(pr[idx] == Pn)
    np.add.at(have, idx, 1)
    for Xs in (10**5, 10**6, 10**7, 10**8):
        s = pr <= Xs
        out(f'Q2 X={Xs:.0e}: {int(have[s].sum())} ideals, residue count {int(want[s].sum())}; primes whose count differs: {int((have[s] != want[s]).sum())}')
    Q2 = bool(np.all(have == want))

    t0 = time.time(); bad3 = 0; ks = [0, 0, 0]
    trip = np.nonzero(want == 3)[0]
    start = np.searchsorted(Pn, pr[trip])
    for j, q in zip(start.tolist(), pr[trip].tolist()):
        g = (1, 0, 0)
        for i in range(j, j + 3):
            assert Pn[i] == q
            g = mul(g, (int(A[i]), int(B[i]), int(Cc[i])))
        ok = False
        for k in range(3):
            if g[1] == 0 and g[2] == 0 and abs(g[0]) == q:
                ok = True; ks[k] += 1; break
            g = tm(*g)
        bad3 += not ok
    out(f'Q3: {len(trip)} fully split p, products ±p eps^k with k = 0, 1, 2: {ks}; not of that form: {bad3} ({time.time()-t0:.1f} s)')
    Q3 = bad3 == 0

    t0 = time.time()
    pts = list(zip(A.tolist(), B.tolist(), Cc.tolist()))
    with Pool(4) as pool:
        got = pool.map(chunk, [pts[i:i + 20000] for i in range(0, len(pts), 20000)])
    Wd = np.concatenate(got); WU, WF = Wd[:, 0], Wd[:, 1]
    out(f'the dial, 10 + 10 bits: {time.time()-t0:.1f} s; no edge met')

    t0 = time.time()
    sel = [pts[i] for i in np.nonzero(Pn <= 10**7)[0]]
    with Pool(4) as pool:
        got = pool.map(mp_words, [sel[i:i + 5000] for i in range(0, len(sel), 5000)])
    mw = np.array(sum(got, []), np.int64); n7 = len(sel)
    bad = int(np.any(mw != Wd[:n7], axis=1).sum())
    af = A.astype(float); bf = B.astype(float); cf = Cc.astype(float)
    s1f = af + bf*T + cf*T*T; z = af + bf*T*W3 + cf*T*T*W3*W3
    Uf = np.log(s1f*s1f / np.abs(z)**2) / (3*math.log(EPS)); Ff = (np.angle(z) % math.pi) / math.pi
    fl = np.c_[np.floor(C*Uf), np.floor(C*Ff)].astype(np.int64)
    out(f'Q1: {n7} words to 1e7 against the 50-digit route: {bad} differ ({time.time()-t0:.1f} s); float64 on all {len(Wd)}: '
        f'{int(np.any(fl != Wd, axis=1).sum())} differ')
    Q1 = bad == 0

    devs = {'U': [], 'Phi': [], '2D': []}
    for Xs in (10**5, 10**6, 10**7):
        s = Pn <= Xs; n = int(s.sum())
        for name, cnt, m in (('U', np.bincount(WU[s] >> 2, minlength=256), 256), ('Phi', np.bincount(WF[s] >> 2, minlength=256), 256),
                             ('2D', np.bincount((WU[s] >> 6) * 16 + (WF[s] >> 6), minlength=256), 256)):
            e = n / m; d = float(np.max(np.abs(cnt - e)) / e); devs[name].append(d)
            zz = (cnt - e) / math.sqrt(e); j = int(np.argmax(np.abs(zz)))
            out(f'bytes {name} X={Xs:.0e} N={n}: max |dev|/e {d:.4f} (Poisson sd/e {1/math.sqrt(e):.4f}), at slot {j} (z {zz[j]:.2f})')
    Q4 = all(v[0] > v[1] > v[2] for v in devs.values())

    r = EPS ** (1.5 * Uf); med = float(np.median(r))
    sq1 = math.tan(math.pi * float(np.quantile(Ff, .25)))
    out(f'Q5: median of r {med:.6f} (eps^3/4 {EPS**0.75:.6f}; even in r {(1 + EPS**1.5)/2:.6f}); slope at Phi\'s lower quartile {sq1:.6f} (the corner 1)')
    Q5 = 2.743968 <= med <= 2.750206 and 0.996788 <= sq1 <= 1.002898
    cr = float(np.corrcoef(Uf, Ff)[0, 1])
    out(f'Q6: correlation of U and Phi {cr:.6f}')
    Q6 = -0.001140 <= cr <= 0.001052

    ctl = {10**7: ([0.494, 0.622, 0.725, 0.804, 0.846], [0.480, 0.612, 0.745, 0.826, 0.862], [0.415, 0.687, 0.807, 0.900]),
           10**8: ([0.524, 0.642, 0.755, 0.822, 0.882], [0.532, 0.587, 0.730, 0.802, 0.870], [0.406, 0.684, 0.831, 0.914])}
    Q7 = True
    for Xs in (10**7, 10**8):
        s = Pn <= Xs; n = float(s.sum())
        for name, v, c, ks_ in (('U', var1(WU[s], n), ctl[Xs][0], KS), ('Phi', var1(WF[s], n), ctl[Xs][1], KS),
                                ('2D', var2(WU[s], WF[s], n), ctl[Xs][2], [g*g for g in GR])):
            out(f'Q7 X={Xs:.0e} {name}: ' + '  '.join(f'K={K} {x:.3f}' + ('' if x < y else '(NOT below)') for K, x, y in zip(ks_, v, c)))
            Q7 &= all(x < y for x, y in zip(v, c))
    out('\n' + '  '.join(f'{k}: {"held" if v else "KILLED"}' for k, v in
        (('Q1', Q1), ('Q2', Q2), ('Q3', Q3), ('Q4', Q4), ('Q5', Q5), ('Q6', Q6), ('Q7', Q7))))
