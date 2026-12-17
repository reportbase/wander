"""GPD run 5: the crossover (plans/gpd-plan.md, run 5).

All prime ideals of norm <= X (split octant words and mirrors; inert at angle 0; 1 + i left out), 14-bit dial words in
exact integers (16,384 cells). Windows of L cells, L log-spaced 1..2048, moved over every offset. K* where Var/mean
first reaches 0.9. Control: uniform angles, 50 draws.
"""
import sys, time, math, os
import numpy as np
import mpmath
from gmpy2 import mpz
from multiprocessing import Pool

M = 14; C = 1 << M
XS = [10**5, 10**6, 10**7, 10**8]
LS = sorted({max(1, round(2 ** (k / 4))) for k in range(0, 45)})
CACHE = os.environ.get('GPD_CACHE', '/tmp/gpd-cache')

def out(*a):
    print(*a); sys.stdout.flush()

def word(a, b):
    a = mpz(a); b = mpz(b); w = 0
    for _ in range(M):
        if a == b: raise ValueError('edge')
        if b > a: w = 2*w + 1; a, b = 2*a*b, b*b - a*a
        else: w = 2*w; a, b = a*a - b*b, 2*a*b
    return w

def chunk(pairs):
    return np.array([word(a, b) for a, b in pairs], np.int64)

def curve(h):
    N = h.sum(); cs = np.concatenate([[0.0], np.cumsum(np.concatenate([h, h]))]); idx = np.arange(C); r = {}
    for L in LS:
        cnt = cs[idx + L] - cs[idx]
        r[L] = float(np.var(cnt) / (N * L / C))
    return r

def cross(r, level):
    """K where the ratio first reaches level, going up in K (down in L); linear in ln K"""
    Ls = sorted(r, reverse=True)
    for L0, L1 in zip(Ls, Ls[1:]):
        if r[L0] < level <= r[L1]:
            k0, k1 = math.log(C / L0), math.log(C / L1)
            return math.exp(k0 + (level - r[L0]) * (k1 - k0) / (r[L1] - r[L0]))
    return None

if __name__ == '__main__':
    XMAX = XS[-1]
    sieve = np.ones(XMAX + 1, bool); sieve[:2] = False
    for i in range(2, int(XMAX**0.5) + 1):
        if sieve[i]: sieve[i*i::i] = False
    A, B = [], []
    for a in range(2, math.isqrt(XMAX) + 1):
        if a*a >= XMAX: break
        bmax = min(a - 1, math.isqrt(XMAX - a*a))
        b = np.arange(1, bmax + 1, dtype=np.int64); k = sieve[a*a + b*b]
        A.append(np.full(int(k.sum()), a, np.int64)); B.append(b[k])
    A = np.concatenate(A); B = np.concatenate(B); NORM = A*A + B*B
    ps = np.nonzero(sieve[:math.isqrt(XMAX) + 1])[0]; inert = ps[ps % 4 == 3].astype(np.int64)
    del sieve

    os.makedirs(CACHE, exist_ok=True); cf = os.path.join(CACHE, 'words14.npy')
    t0 = time.time()
    if os.path.exists(cf) and len(np.load(cf)) == len(A):
        W = np.load(cf); out('words from the cache')
    else:
        pairs = list(zip(A.tolist(), B.tolist()))
        with Pool(4) as pool:
            W = np.concatenate(pool.map(chunk, [pairs[i:i+5000] for i in range(0, len(pairs), 5000)], chunksize=1))
        np.save(cf, W)
    out(f'{len(A)} octant split ideals to 1e8, 14-bit words: {time.time()-t0:.1f} s; no edge met')
    c12 = os.path.join(CACHE, 'words12.npy')
    if os.path.exists(c12):
        out(f'14-bit words shifted to 12 bits against run 2\'s cached words: {int(np.count_nonzero((W >> 2) != np.load(c12)))} differ')

    t0 = time.time(); mpmath.mp.dps = 50; q = mpmath.pi / 2; bad = 0
    sel = np.nonzero(NORM <= 10**6)[0]
    for i in sel:
        if int(mpmath.floor(C * mpmath.atan2(int(B[i]), int(A[i])) / q)) != W[i]: bad += 1
    out(f'S6 check: {len(sel)} words to 1e6 against the 50-digit angle: {bad} differ; {time.time()-t0:.1f} s')

    res, ctl, Ks = {}, {}, {}
    for X in XS:
        s = NORM <= X; w = W[s]
        ni = int((inert*inert <= X).sum())
        h = (np.bincount(w, minlength=C) + np.bincount(C - 1 - w, minlength=C)).astype(float); h[0] += ni
        res[X] = (h.sum(), curve(h))
        cv = {L: [] for L in LS}
        for sd in range(50):
            u = np.floor(C * np.random.default_rng(500 + sd).uniform(0, 0.5, len(w))).astype(np.int64)
            hc = (np.bincount(u, minlength=C) + np.bincount(C - 1 - u, minlength=C)).astype(float); hc[0] += ni
            rr = curve(hc)
            for L in LS: cv[L].append(rr[L])
        ctl[X] = {L: (float(np.mean(v)), float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))) for L, v in cv.items()}
        Ks[X] = {lv: cross(res[X][1], lv) for lv in (0.5, 0.75, 0.9)}

    out('\nVar/mean against K (control mean [95%] beside each X)')
    out('K        ' + ''.join(f'| X={X:.0e} (N {int(res[X][0])})            ' for X in XS))
    for L in sorted(LS, reverse=True):
        out(f'{C/L:<8.0f} ' + ''.join(f'| {res[X][1][L]:.3f}  ctl {ctl[X][L][0]:.3f} [{ctl[X][L][1]:.2f},{ctl[X][L][2]:.2f}] ' for X in XS))

    out('\nTHE CROSSINGS')
    for X in XS:
        N = res[X][0]; sx, sn = math.sqrt(X), math.sqrt(N)
        koff = math.exp((0.9*math.log(X) + 4.5)/2)
        parts = []
        for lv in (0.5, 0.75, 0.9):
            k = Ks[X][lv]
            parts.append(f'{lv}: ' + (f'K {k:.0f} (K/sqrtX {k/sx:.2f}, K/sqrtN {k/sn:.2f})' if k else 'not reached'))
        out(f'X={X:.0e} sqrtX {sx:.0f} sqrtN {sn:.0f} K_edge {math.pi/2*sx:.0f} K_off {koff:.0f}; ' + '; '.join(parts))
    for lv in (0.5, 0.75, 0.9):
        pts = [(math.log(X), math.log(Ks[X][lv])) for X in XS if Ks[X][lv]]
        if len(pts) >= 2:
            al = float(np.polyfit([p[0] for p in pts], [p[1] for p in pts], 1)[0])
            out(f'exponent of K* in X at level {lv}: {al:.3f} over {len(pts)} X')

    out('\nVERDICTS')
    s1 = all(Ks[X][0.9] for X in XS[:3])
    out(f'S1: 0.9 reached at 1e5, 1e6, 1e7: {"held" if s1 else "KILLED"}')
    reached = [X for X in XS if Ks[X][0.9]]
    s2v = [Ks[X][0.9] / math.sqrt(X) for X in reached]
    out(f'S2: K*/sqrtX = {" ".join(f"{v:.2f}" for v in s2v)} in [0.79, 3.1]: {"held" if s2v and all(0.79 <= v <= 3.1 for v in s2v) else "KILLED"}')
    s3v = [Ks[X][0.9] / math.exp((0.9*math.log(X) + 4.5)/2) if Ks[X][0.9] else None for X in XS[:3]]
    v8 = res[10**8][1][1]
    s3 = all(v is not None and 1/1.5 <= v <= 1.5 for v in s3v) and 0.70 <= v8 <= 0.90
    out(f'S3: K*/K_off = {" ".join(f"{v:.2f}" if v else "-" for v in s3v)}; 1e8 at K=16384 = {v8:.3f}: {"held" if s3 else "KILLED"}')
    mx = max(res[X][1][L] for X in XS for L in LS)
    out(f'S4: largest Var/mean {mx:.3f} <= 1.1: {"held" if mx <= 1.1 else "KILLED"}')
    cm = [ctl[X][L][0] for X in XS for L in LS if C / L >= 64]
    out(f'S5: control means at K >= 64: {min(cm):.3f} to {max(cm):.3f}: {"held" if min(cm) >= 0.9 and max(cm) <= 1.1 else "KILLED"}')
    out(f'S6: {bad} differ, no edge: {"held" if bad == 0 else "KILLED"}')
