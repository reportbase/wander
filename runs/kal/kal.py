# KAL run 1: where a read puts its K slots (plans/kal-plan.md). Exact densities; cell integrals in closed form.
# Levels u = ln s; the reader's corner at u = 0 (H = 1).
#   T1c: the even turn at scale c: F(u) = (2/pi) arctan(e^u / c), g = (1/pi) sech(u - ln c).
#        Its antiderivative A(u) = int_{-inf}^u F = (2/pi) Im Li2(i e^(u - ln c))   [d/dw Im Li2(i e^w) = arctan e^w].
#   T2L: u uniform on [-L, L].
# A cell [a, b] with conditional median m costs  int_a^m (F - F(a)) du + int_m^b (F(b) - F) du  (by parts).
import numpy as np, mpmath as mp, sys
from scipy.optimize import minimize_scalar
mp.mp.dps = 30
out = []
def say(*a):
    s = ' '.join(str(t) for t in a); print(s, flush=True); out.append(s)
INF = float('inf')
KS = (8, 32, 128, 512)

class T1:
    def __init__(s, c=1.0): s.c = mp.mpf(c); s.lc = mp.log(s.c); s.name = f'T1(c={float(c):.4g})'
    def F(s, u):
        if u == -INF: return mp.mpf(0)
        if u == INF: return mp.mpf(1)
        return 2 / mp.pi * mp.atan(mp.exp(u - s.lc))
    def A(s, u):                      # int_{-inf}^u F
        return 2 / mp.pi * mp.im(mp.polylog(2, 1j * mp.exp(u - s.lc)))
    def B(s, u):                      # int_u^inf (1 - F)  (the mirror: 1 - F(u) = (2/pi) arctan(c e^-u))
        return 2 / mp.pi * mp.im(mp.polylog(2, 1j * mp.exp(-(u - s.lc))))
    def Finv(s, p):
        if p <= 0.5: return s.lc + mp.log(mp.tan(mp.pi * p / 2))
        return s.lc - mp.log(mp.tan(mp.pi * (1 - p) / 2))
class T2:
    def __init__(s, L): s.L = mp.mpf(L); s.name = f'T2(L={L})'
    def F(s, u):
        if u == -INF: return mp.mpf(0)
        if u == INF: return mp.mpf(1)
        return min(max((u + s.L) / (2 * s.L), mp.mpf(0)), mp.mpf(1))
    def A(s, u):
        if u <= -s.L: return mp.mpf(0)
        if u <= s.L: return (u + s.L)**2 / (4 * s.L)
        return s.L + (u - s.L)
    def B(s, u):
        return s.A(-u)                # symmetric
    def Finv(s, p): return -s.L + 2 * s.L * p

def info(t, bnd):
    F = [t.F(b) for b in bnd]
    p = [F[i + 1] - F[i] for i in range(len(bnd) - 1)]
    return float(-sum(q * mp.log(q, 2) for q in p if q > 0)), p
def err(t, bnd):
    tot = mp.mpf(0)
    for a, b in zip(bnd[:-1], bnd[1:]):
        Fa, Fb = t.F(a), t.F(b)
        if Fb - Fa <= 0: continue
        m = t.Finv((Fa + Fb) / 2)
        lo = (t.A(m) - (0 if a == -INF else t.A(a))) - (0 if a == -INF else Fa * (m - a))
        if b == INF: hi = t.B(m)
        else: hi = Fb * (b - m) - (t.A(b) - t.A(m))
        tot += lo + hi
    return float(tot)

def turn_bnd(thetas):                 # boundaries in u from turns in (0, pi/2)
    return [-INF] + [float(mp.log(mp.tan(th))) for th in thetas] + [INF]
def C(K): return turn_bnd([j * mp.pi / (2 * K) for j in range(1, K)])
def split(K, n):
    near = [j * (mp.pi / 4) / n for j in range(1, n)]
    far = [mp.pi / 4 + j * (mp.pi / 4) / (K - n) for j in range(0, K - n)]
    return turn_bnd(near + far)
def levels(K, Ls): return [-INF] + [-Ls + 2 * Ls * j / K for j in range(1, K)] + [INF]

def best_E_T1(K, it=4000):
    # start from the sqrt-density compander (point density ∝ sech(u)^(1/2)), then Lloyd for absolute error
    u = np.linspace(-60, 60, 400001); w = 1 / np.sqrt(np.cosh(u)); cw = np.cumsum(w); cw /= cw[-1]
    inner = np.interp(np.arange(1, K) / K, cw, u)
    Fn = lambda x: 2 / np.pi * np.arctan(np.exp(x))
    Fi = lambda p: np.log(np.tan(np.pi * p / 2))
    for _ in range(it):
        F = np.concatenate([[0], Fn(inner), [1]])
        m = Fi((F[:-1] + F[1:]) / 2)
        new = (m[:-1] + m[1:]) / 2
        if np.max(np.abs(new - inner)) < 1e-13: inner = new; break
        inner = new
    comp = np.interp(np.arange(1, K) / K, cw, u)
    return [-INF] + list(inner) + [INF], [-INF] + list(comp) + [INF]

say('KAL run 1: where a read puts its K slots'); say('')
t1 = T1(1.0)
# ---- P1 ----
say('P1  the split n near, K - n far (even in the turn within each field); best n by I and by E')
for t in (t1, T2(2), T2(5), T2(10)):
    for K in KS:
        ns = range(1, K) if K <= 128 else sorted(set(list(range(1, K, 8)) + list(range(K // 2 - 8, K // 2 + 9)) + [K - 1]))
        Is = {n: info(t, split(K, n))[0] for n in ns}
        Es = {n: err(t, split(K, n)) for n in ns}
        bI = max(Is, key=Is.get); bE = min(Es, key=Es.get)
        say(f'    {t.name:12s} K={K:3d}: best n by I {bI} ({Is[bI]:.6f} bits), by E {bE} (E {Es[bE]:.6f});'
            f' n=K-1: I {Is[K - 1]:.6f}, E {Es[K - 1]:.6f}; n=1: I {Is[1]:.6f}, E {Es[1]:.6f}'
            + ('' if K <= 128 else '  [n scanned: every 8th and K/2 +- 8]'))
        if t is t1:
            say(f'        predicted all-near I = 1 + log2(K-1)/2 = {1 + np.log2(K - 1) / 2:.6f};'
                f' monotone away from K/2 (I, E): {all(Is[a] <= Is[b] + 1e-12 for a, b in zip(sorted(ns)[:-1], sorted(ns)[1:]) if b <= K // 2) and all(Is[a] >= Is[b] - 1e-12 for a, b in zip(sorted(ns)[:-1], sorted(ns)[1:]) if a >= K // 2)},'
                f' {all(Es[a] >= Es[b] - 1e-12 for a, b in zip(sorted(ns)[:-1], sorted(ns)[1:]) if b <= K // 2) and all(Es[a] <= Es[b] + 1e-12 for a, b in zip(sorted(ns)[:-1], sorted(ns)[1:]) if a >= K // 2)}')
# the all-near floor: (1/2) E[|u - m| : u > 0], m = ln(1 + sqrt 2)
m = mp.log(1 + mp.sqrt(2)); half = T1(1.0)
floor = mp.quad(lambda u: abs(u - m) * 2 / mp.pi / mp.cosh(u), [0, m, mp.inf]) / 2
say(f'    the all-near floor (1/2) E[|u - ln(1+sqrt2)| : u > 0] = {float(floor):.6f}')
say('')
# ---- P2 ----
say('P2  a target at scale c, read with H = 1: n* below the corner and the information lost')
for c in (mp.e, mp.e**2):
    t = T1(c)
    for K in KS:
        eq = [-INF] + [float(t.lc + mp.log(mp.tan(j * mp.pi / (2 * K)))) for j in range(1, K)] + [INF]
        nstar = sum(1 for b in eq[1:-1] if b < 0)
        pred = K * 2 / mp.pi * mp.atan(1 / c)
        Ieq = info(t, eq)[0]; IC = info(t, C(K))[0]
        ns = range(1, K) if K <= 128 else range(1, K, 1)
        Is = {n: info(t, split(K, n))[0] for n in ns}; bI = max(Is, key=Is.get)
        say(f'    c={float(c):.4f} K={K:3d}: equal-mass slots below the corner {nstar} (predicted {float(pred):.3f});'
            f' best split n by I {bI} ({Is[bI]:.6f}); I of those slots {Ieq:.9f} (log2 K {np.log2(K):.0f});'
            f' C at H=1 {IC:.6f}, short {np.log2(K) - IC:.6f}')
say('')
# ---- P3 ----
say('P3  under T1: information and error in levels of C, the sqrt-density compander and the best (Lloyd)')
prevr = None
for K in KS:
    IC, p = info(t1, C(K)); EC = err(t1, C(K))
    best, comp = best_E_T1(K)
    Eb = err(t1, best); Ec = err(t1, comp); Ib = info(t1, best)[0]
    r = EC / Eb
    say(f'    K={K:3d}: C I {IC:.9f} (log2 K {np.log2(K):.0f}, off {abs(IC - np.log2(K)):.1e}); E_C {EC:.6f}, K*E_C/ln K {K * EC / np.log(K):.4f};'
        f' best E {Eb:.6f}, K*E_best {K * Eb:.4f}, its I {Ib:.6f}; compander E {Ec:.6f}; E_C/E_best {r:.4f}')
say('')
# ---- P4 ----
say('P4  under T2: C against levels (L* best for each criterion)')
for L in (2, 5, 10):
    t = T2(L)
    for K in KS:
        IC = info(t, C(K))[0]; EC = err(t, C(K))
        rI = minimize_scalar(lambda Ls: -info(t, levels(K, Ls))[0], bounds=(0.05, 3 * L), method='bounded', options={'xatol': 1e-9})
        rE = minimize_scalar(lambda Ls: err(t, levels(K, Ls)), bounds=(0.05, 3 * L), method='bounded', options={'xatol': 1e-9})
        say(f'    L={L:2d} K={K:3d}: levels I {-rI.fun:.6f} (L* {rI.x:.4f}), E {rE.fun:.6f} (L* {rE.x:.4f});'
            f' C I {IC:.6f} (short of log2 K by {np.log2(K) - IC:.4f}), E {EC:.6f}')
open(__file__.replace('kal.py', 'kal.txt'), 'w').write('\n'.join(out) + '\n')
