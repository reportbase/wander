"""HTT run 1: the height sets the law in three dimensions (plans/htt-plan.md).

Norms (sum, length, larger) at N = 100, 200, 400: every triple a, b, c >= 1 under the cutoff, primitive
(gcd 1) and all.  Shares and orderings are integer tests; quantiles are read from integer-binned histograms
(2^20 bins of a/(a+b) and a/(a+b+c), the bin index an exact integer division), so a quantile is off by at
most 2^-21 in the share.

Product at N = 1e5..1e8: triples with abc <= N as pairs (a, b), ab <= N, each weighted by floor(N/(ab)), the
number of c's.  Primitive triples by inclusion-exclusion over the common factor e:
    primitive(N) = sum_e mu(e) [triples e*(a', b', c') with a'b'c' <= N/e^3],
which leaves ln(b/a) unchanged and shifts ln a by ln e.  Histograms of ln(b/a) and ln a, bin width 1e-4.
Usage: python3 htt.py [norms|product|all]
"""
import math, sys, time
import numpy as np

T0 = time.time()
def say(*a):
    print(*a, flush=True)

# ---------------------------------------------------------------- norms
NB = 1 << 20
PRED_PAIR = {'sum': (1/3, 3.0), 'length': (math.tan(math.pi/8), math.tan(3*math.pi/8)), 'larger': (0.5, 2.0)}
PRED_JOINT = {  # median a/(a+b+c), share a^2 >= b^2 + c^2, share a >= b + c  (runs/htt/predict.txt)
    'sum':    (0.29289322, 0.30685282, 0.25),
    'length': (0.31275722, 0.29289322, 0.21634690),
    'larger': (0.33333333, 0.26179939, 0.16666667),
}
K = 256

def qbin(hist, q):
    c = np.cumsum(hist)
    i = int(np.searchsorted(c, q * c[-1]))
    return (i + 0.5) / NB

def slot_law(norm, p, q):
    """Slot (of K equal slots of the 2D law of q/p) for each pair; reported only."""
    if norm == 'sum':        # q/p = s, F = s/(1+s) = q/(p+q)
        return (K * q) // (p + q)
    if norm == 'larger':     # F = s/2 on [0,1], 1 - 1/(2s) beyond
        lo = (K * q) // (2 * p)
        hi = K - (K * p + 2 * q - 1) // (2 * q)
        return np.where(q <= p, lo, hi)
    return np.minimum((K * (2 / np.pi) * np.arctan2(q, p)).astype(np.int64), K - 1)

def run_norm(norm, N):
    acc = {}
    for kind in ('prim', 'all'):
        acc[kind] = dict(n=0, h_ba=np.zeros(NB, np.int64), h_ca=np.zeros(NB, np.int64), h_cb=np.zeros(NB, np.int64),
                         h_a3=np.zeros(NB, np.int64), cone=0, chord=0, ords=np.zeros(6, np.int64), ties=0,
                         below=0, above=0, corner=0, slots=np.zeros(K, np.int64))
    r = np.arange(1, N + 1, dtype=np.int64)
    B, C = np.meshgrid(r, r, indexing='ij')
    B = B.ravel(); C = C.ravel()
    for a in range(1, N + 1):
        if norm == 'sum':
            m = a + B + C <= N
        elif norm == 'length':
            m = a * a + B * B + C * C <= N * N
        else:
            m = np.ones(B.shape, bool)
        if not m.any():
            continue
        b = B[m]; c = C[m]
        A = np.full(b.shape, a, np.int64)
        prim = np.gcd(np.gcd(A, b), c) == 1
        for kind, sel in (('all', slice(None)), ('prim', prim)):
            x, y, z = A[sel], b[sel], c[sel]
            d = acc[kind]
            d['n'] += x.size
            d['h_ba'] += np.bincount((NB * x) // (x + y), minlength=NB)[:NB]
            d['h_ca'] += np.bincount((NB * x) // (x + z), minlength=NB)[:NB]
            d['h_cb'] += np.bincount((NB * y) // (y + z), minlength=NB)[:NB]
            d['h_a3'] += np.bincount((NB * x) // (x + y + z), minlength=NB)[:NB]
            d['cone'] += int(np.count_nonzero(x * x >= y * y + z * z))
            d['chord'] += int(np.count_nonzero(x >= y + z))
            perms = [(x, y, z), (x, z, y), (y, x, z), (y, z, x), (z, x, y), (z, y, x)]
            for k, (p, q, s) in enumerate(perms):
                d['ords'][k] += int(np.count_nonzero((p < q) & (q < s)))
            d['ties'] += int(np.count_nonzero((x == y) | (y == z) | (x == z)))
            d['below'] += int(np.count_nonzero(y < x)); d['above'] += int(np.count_nonzero(y > x))
            d['corner'] += int(np.count_nonzero((x == y) & (y == z)))
            d['slots'] += np.bincount(slot_law(norm, x, y), minlength=K)[:K]
    out = {}
    for kind, d in acc.items():
        n = d['n']
        quart = {}
        for nm in ('h_ba', 'h_ca', 'h_cb'):
            # ratio q/p = (1-h)/h, h = p/(p+q): its lower quartile is h's upper quartile
            h75, h25 = qbin(d[nm], 0.75), qbin(d[nm], 0.25)
            quart[nm] = ((1 - h75) / h75, (1 - h25) / h25)
        med3 = qbin(d['h_a3'], 0.5)
        sl = d['slots']; m = sl.mean()
        out[kind] = dict(n=n, quart=quart, joint=(med3, d['cone'] / n, d['chord'] / n), ords=d['ords'].tolist(),
                         ties=d['ties'], below=d['below'], above=d['above'], corner=d['corner'],
                         vm=float(((sl - m) ** 2).mean() / m))
    return out

def norms():
    res = {}
    for norm in ('sum', 'length', 'larger'):
        for N in (100, 200, 400):
            t = time.time()
            res[norm, N] = o = run_norm(norm, N)
            say(f"\n{norm}, N = {N}  ({time.time() - t:.1f} s)")
            for kind in ('prim', 'all'):
                r = o[kind]
                pl, pu = PRED_PAIR[norm]
                qs = '  '.join(f"{nm[2:]} {lo:.6f} {hi:.6f}" for nm, (lo, hi) in r['quart'].items())
                perr = max(max(abs(lo / pl - 1), abs(hi / pu - 1)) for lo, hi in r['quart'].values())
                jerr = max(abs(o_ - p_) for o_, p_ in zip(r['joint'], PRED_JOINT[norm]))
                say(f"  {kind:4s} n = {r['n']:,}  orderings {r['ords']}  ties {r['ties']:,}  b<a {r['below']:,} b>a {r['above']:,}"
                    f"  a=b=c {r['corner']}")
                say(f"       pair quartiles: {qs}   largest rel. error {perr:.2e}")
                say(f"       joint: median a/(a+b+c) {r['joint'][0]:.6f}  cone {r['joint'][1]:.6f}  a>=b+c {r['joint'][2]:.6f}"
                    f"   largest abs. error {jerr:.2e}   (2/N = {2 / N:.2e})")
                say(f"       K = {K} slots of the 2D law, Var/mean {r['vm']:.4f}")
                r['perr'], r['jerr'] = perr, jerr
    # verdicts
    say("\n== norms: verdicts")
    ok1 = all(len(set(res[k][kd]['ords'])) == 1 and res[k][kd]['below'] == res[k][kd]['above'] for k in res for kd in ('prim', 'all')) \
        and all(res[k]['prim']['corner'] == 1 for k in res)
    say(f"H1 orderings equal, pair medians 1, (1,1,1) alone: {'held' if ok1 else 'KILLED'}")
    for H, key in (('H2', 'perr'), ('H3', 'jerr')):
        good = True
        for norm in ('sum', 'length', 'larger'):
            e400, e100 = res[norm, 400]['prim'][key], res[norm, 100]['prim'][key]
            g = e400 <= 2 / 400 and e400 < e100
            good &= g
            say(f"{H} {norm:7s}: error at 400 {e400:.2e} (band {2/400:.1e}), at 100 {e100:.2e}: {'held' if g else 'KILLED'}")
    for norm in ('sum', 'length', 'larger'):
        p, a = res[norm, 400]['prim'], res[norm, 400]['all']
        diffs = [abs(x / y - 1) for (pl, pu), (al, au) in zip(p['quart'].values(), a['quart'].values()) for x, y in ((pl, al), (pu, au))]
        diffs += [abs(x - y) for x, y in zip(p['joint'], a['joint'])]
        say(f"H4 {norm:7s}: largest primitive/all difference at 400 {max(diffs):.2e}: {'held' if max(diffs) < 2/400 else 'KILLED'}")

# ---------------------------------------------------------------- product
W = 1e-4                       # bin width in ln
def product(Ns=(10**5, 10**6, 10**7, 10**8), verdicts=True):
    from math import log, isqrt
    def mu(n):
        r, k = 1, 2
        while k * k <= n:
            if n % k == 0:
                n //= k
                if n % k == 0:
                    return 0
                r = -r
            k += 1
        return -r if n > 1 else r
    PRED_HEUR = {}
    q0 = 1 - 1 / math.sqrt(2)
    g = 0.5772156649015329
    r3 = -0.16482268  # zeta'(3)/zeta(3), predict.txt
    two_d = {}
    for N in Ns:
        L = log(N)
        PRED_HEUR[N] = (q0 * (1 + 3 * (g - 0.5) / L), q0 * (1 + (3 * (g - 0.5) - 3 * r3) / L))
        two_d[N] = (0.5 + (g - 0.5) / L, 0.5 + 0.647177 / L)
    count_pred = {10**5: (7.518346e6, 6.703925e6), 10**6: (1.060286e8, 9.364671e7),
                  10**7: (1.421756e9, 1.246648e9), 10**8: (1.836245e10, 1.600937e10)}
    LOG_GRID = {N: 2 * int(log(N) / 0.02 / 2 + 1) for N in Ns}
    res = {}
    for N in Ns:
        t = time.time()
        L = log(N)
        nb = int(2 * L / W) + 4
        off = nb // 2
        na = int(L / W) + 4
        G = 50
        hs = {kd: np.zeros(nb) for kd in ('all', 'prim')}
        ha = {kd: np.zeros(na) for kd in ('all', 'prim')}
        hj = {kd: np.zeros(G * G) for kd in ('all', 'prim')}
        cnt = {'all': 0, 'prim': 0}
        es = [e for e in range(1, int(round(N ** (1 / 3))) + 2) if e ** 3 <= N and mu(e) != 0]
        for e in es:
            M = N // e ** 3          # floor(N/e^3): a'b'c' <= N/e^3 <=> a'b'c' <= floor(N/e^3)
            sgn = mu(e); le = log(e)
            kinds = (('prim', sgn), ('all', 1)) if e == 1 else (('prim', sgn),)
            s = isqrt(M)
            def add(a, b):
                w = (M // (a * b)).astype(np.float64)
                la = np.log(a); lb = np.log(b)
                ib = np.floor((lb - la) / W).astype(np.int64) + off
                ia = np.floor((la + le) / W).astype(np.int64)
                u = np.minimum(((la + le) / L / 0.02).astype(np.int64), G - 1)
                v = np.minimum(((lb + le) / L / 0.02).astype(np.int64), G - 1)
                hb_ = np.bincount(ib, w, nb); ha_ = np.bincount(ia, w, na); hj_ = np.bincount(u * G + v, w, G * G)
                tot = w.sum()
                for kd, sg in kinds:
                    hs[kd] += sg * hb_; ha[kd] += sg * ha_; hj[kd] += sg * hj_; cnt[kd] += sg * tot
            CH = 1 << 23
            for a in range(1, s + 1):            # a <= sqrt(M), b any
                top = M // a
                for b0 in range(1, top + 1, CH):
                    b = np.arange(b0, min(top, b0 + CH - 1) + 1, dtype=np.int64)
                    add(np.full(b.size, a, np.int64), b)
            for b in range(1, s + 1):            # b <= sqrt(M) < a
                top = M // b
                for a0 in range(s + 1, top + 1, CH):
                    a = np.arange(a0, min(top, a0 + CH - 1) + 1, dtype=np.int64)
                    add(a, np.full(a.size, b, np.int64))
        out = {}
        for kd in ('all', 'prim'):
            c = np.cumsum(hs[kd]); i = int(np.searchsorted(c, 0.75 * c[-1]))
            q3 = ((i - off) + 0.5) * W / L
            i1 = int(np.searchsorted(c, 0.25 * c[-1])); q1 = ((i1 - off) + 0.5) * W / L
            ca = np.cumsum(ha[kd]); j = int(np.searchsorted(ca, 0.5 * ca[-1])); ma = (j + 0.5) * W / L
            # joint (ln a, ln b)/L against the even triangle u, v >= 0, u + v <= 1 (cell masses by a fine subgrid)
            sub = 40
            uu = (np.arange(G * sub) + 0.5) / (G * sub) * (G * 0.02)
            U, V = np.meshgrid(uu, uu, indexing='ij')
            inside = (U + V <= 1).astype(float)
            ev = inside.reshape(G, sub, G, sub).sum(axis=(1, 3)).ravel(); ev /= ev.sum()
            ob = hj[kd] / hj[kd].sum()
            tv = 0.5 * np.abs(ob - ev).sum()
            out[kd] = dict(q1=q1, q3=q3, ma=ma, count=cnt[kd], tv=tv)
        res[N] = out
        say(f"\nproduct, N = {N:.0e}  ({time.time() - t:.0f} s, {len(es)} squarefree e)")
        for k, kd in ((0, 'all'), (1, 'prim')):
            o = out[kd]
            say(f"  {kd:4s} quartiles of ln(b/a)/ln N {o['q1']:+.5f} {o['q3']:+.5f}   median ln a/ln N {o['ma']:.5f}"
                f"   heuristic {PRED_HEUR[N][k]:.5f} (off {o['q3'] - PRED_HEUR[N][k]:+.5f})   2D {two_d[N][k]:.5f}")
            say(f"       count {o['count']:.6e} against Piltz {count_pred.get(N, (math.nan,) * 2)[k]:.6e} (rel. {o['count'] / count_pred.get(N, (math.nan,) * 2)[k] - 1:+.2e})"
                f"   joint (ln a, ln b)/L against the even triangle, total variation {o['tv']:.4f}")
    if not verdicts:  # run 2 (htt2.py) judges its own predictions
        return res
    say("\n== product: verdicts")
    q0 = 1 - 1 / math.sqrt(2)
    Ns = sorted(res)
    for kd, k in (('all', 0), ('prim', 1)):
        big = [N for N in Ns if N >= 10**6]
        h5 = all(abs(res[N][kd]['q3'] - q0) <= 0.03 and abs(res[N][kd]['ma'] - q0) <= 0.03 for N in big) \
            and abs(res[Ns[-1]][kd]['q3'] - q0) < abs(res[Ns[0]][kd]['q3'] - q0) \
            and all(two_d[N][k] - res[N][kd]['q3'] >= 0.15 for N in Ns)
        say(f"H5 {kd:4s}: {'held' if h5 else 'KILLED'}")
        h6 = all(abs(res[N][kd]['q3'] - PRED_HEUR[N][k]) <= 0.004 for N in Ns if N >= 10**7)
        say(f"H6 {kd:4s} within 0.004 of the heuristic at 1e7, 1e8: {'held' if h6 else 'KILLED'}")
        h7 = all(abs(res[N][kd]['count'] / count_pred[N][k] - 1) <= 1e-3 for N in Ns if N >= 10**6)
        say(f"H7 {kd:4s} count within 1e-3 of Piltz: {'held' if h7 else 'KILLED'}")
    h6s = all(res[N]['prim']['q3'] > res[N]['all']['q3'] for N in Ns)
    say(f"H6 primitive above all at every N: {'held' if h6s else 'KILLED'}")

if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if what in ('norms', 'all'):
        norms()
    if what in ('product', 'all'):
        product()
    say(f"\n{time.time() - T0:.0f} s")
