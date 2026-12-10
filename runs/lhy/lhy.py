# LHY run 1: the prior on the lighthouse's distance (plans/lhy-plan.md).
# Three priors on (x0, y), uniform in x0: G uniform in y (Gull 1988), S uniform in log y (dy/y, right Haar, dkappa/kappa),
# H hyperbolic dy/y^2 (Mobius-invariant; Jeffreys joint).
import numpy as np, sympy as sp
out = []
def say(*a):
    s = ' '.join(str(t) for t in a); print(s, flush=True); out.append(s)
say('LHY run 1: the prior on the lighthouse distance y')
say('')

# ---------- P1: propriety, exact for N = 1, 2; exponents for N = 3 ----------
y, x0, d = sp.symbols('y x0 d', positive=True)
lik1 = y / (y**2 + x0**2)
I1 = sp.simplify(sp.integrate(lik1, (x0, -sp.oo, sp.oo)))
say('P1  N=1: integral over x0 of y/(y^2+(x-x0)^2) =', I1, '(constant in y)')
lik2 = y**2 / ((y**2 + x0**2) * (y**2 + (x0 - d)**2))
# sympy's general integral here did not finish in 20 minutes (run 1's first attempt); the closed form is the
# convolution of two Cauchys (Cauchy 1853), checked against quadrature below before it is used.
I2 = 2 * sp.pi * y / (4 * y**2 + d**2)
from scipy.integrate import quad as _q
for yv, dv in ((0.3, 1.0), (1.0, 2.5), (4.0, 0.7)):
    num = _q(lambda t: yv**2 / ((yv**2 + t**2) * (yv**2 + (t - dv)**2)), -float("inf"), float("inf"), limit=400, epsabs=0, epsrel=1e-12)[0]
    say(f'    check N=2 closed form at y={yv}, d={dv}: quadrature {num:.12f}, closed {float(I2.subs({y: yv, d: dv})):.12f}')
say('P1  N=2: integral over x0 of the likelihood =', I2)
for name, pr in (('G', 1), ('S', 1 / y), ('H', 1 / y**2)):
    for N, I in ((1, I1), (2, I2)):
        f = sp.simplify(I * pr)
        lo = sp.limit(f * y, y, 0)          # f ~ y^a at 0: integrable iff a > -1, i.e. f*y -> 0
        hi = sp.limit(f * y, y, sp.oo)      # integrable at infinity iff f*y -> 0 (power law)
        say(f'P1  prior {name}, N={N}: y*f(y) -> {lo} at y->0, {hi} at y->oo; proper: {lo == 0 and hi == 0}')
# N = 3: the exponents numerically (x0 integral by quadrature), slopes of log f against log y at both ends
from scipy.integrate import quad
xs3 = np.array([0.0, 1.0, 3.0])
def I3(yv):
    g = lambda t: np.prod(yv / (yv**2 + (xs3 - np.tan(t))**2)) / np.cos(t)**2
    pts = list(np.arctan(xs3))
    return quad(g, -np.pi / 2, np.pi / 2, points=pts, limit=400, epsabs=0, epsrel=1e-10)[0]
for end, (ya, yb) in (('y->0', (1e-4, 1e-5)), ('y->oo', (1e4, 1e5))):
    sl = (np.log(I3(yb)) - np.log(I3(ya))) / (np.log(yb) - np.log(ya))
    say(f'P1  N=3: slope of log(integral over x0) against log y as {end}: {sl:.4f}')
say('    (integrable against prior y^-k iff slope - k > -1 at 0 and slope - k < -1 at infinity)')
say('')

# ---------- P2, P4: coverage and middles ----------
rng = np.random.default_rng(20261210)
T = np.linspace(-np.pi / 2, np.pi / 2, 1203)[1:-1]
U = np.linspace(-14, 14, 301)
priors = {'G': 0, 'S': 1, 'H': 2}   # prior y^-k
def analyse(x):
    m = np.median(x)
    q75, q25 = np.percentile(x, [75, 25])
    # run 1's first output (lhy_first.txt) set s from the farthest flash too: with N = 30 one far flash made s
    # hundreds of y and the x0 grid coarser than the posterior, so every prior's coverage fell together. s is now the
    # half interquartile range alone (about y for the Cauchy), and the x0 grid finer.
    s = max((q75 - q25) / 2, 1e-12)
    X0 = m + s * np.tan(T)[:, None]
    Y = s * np.exp(U)[None, :]
    ll = np.zeros((T.size, U.size))
    for xi in x:
        ll += np.log(Y) - np.log(Y**2 + (xi - X0)**2)
    res = {}
    for name, k in priors.items():
        lw = ll + (1 - k) * np.log(Y) - 2 * np.log(np.cos(T))[:, None]   # jacobians: dx0 = s sec^2 dt, dy = y du
        w = np.exp(lw - lw.max())
        mt = w.sum(1)
        edge = (w[:, 0].sum() + w[:, -1].sum()) / w.sum()               # mass at the y-grid's ends: improper if large
        c = np.cumsum(mt); c /= c[-1]
        tq = np.interp([0.025, 0.5, 0.975], c, T)
        xq = m + s * np.tan(tq)
        res[name] = (xq[0] <= 0 <= xq[2], xq[1], edge)
    return res
say('P2  95% equal-tailed credible interval for x0, coverage of the true x0 = 0 (y = 1), by prior;')
say('    P4  mean |posterior median| and mean |sample mean| (true x0 = 0), and N * mean |median_S - median_G|')
for N in (2, 3, 5, 10, 30):
    M = 4000
    cov = {k: 0 for k in priors}; med = {k: [] for k in priors}; edges = {k: [] for k in priors}; smean = []
    for _ in range(M):
        x = rng.standard_cauchy(N)
        r = analyse(x)
        for k in priors:
            cov[k] += r[k][0]; med[k].append(r[k][1]); edges[k].append(r[k][2])
        smean.append(abs(x.mean()))
    se = np.sqrt(0.95 * 0.05 / M)
    line = f'    N={N:2d}: '
    for k in priors:
        line += f'{k} {cov[k] / M:.4f} ({(cov[k] / M - 0.95) / se:+.1f} se, edge mass {np.median(edges[k]):.1e})  '
    say(line)
    dSG = np.mean(np.abs(np.array(med['S']) - np.array(med['G'])))
    say(f'           |median| G {np.mean(np.abs(med["G"])):.3f} S {np.mean(np.abs(med["S"])):.3f} '
        f'H {np.mean(np.abs(med["H"])):.3f}; |sample mean| median over samples {np.median(smean):.3f}, '
        f'mean {np.mean(smean):.1f}; N*|med_S - med_G| {N * dSG:.3f}')
say('    (se = sqrt(0.95*0.05/4000) = %.4f; edge mass: share of posterior weight in the y-grid end columns)' % np.sqrt(0.95 * 0.05 / 4000))
say('')
say('P3  with y known the prior on y is a constant factor and cancels: the x0 posterior is the same under G, S and H')
say('    (exact; Gull\'s Case 1, his Figure 3, unchanged).')
open(__file__.replace('lhy.py', 'lhy.txt'), 'w').write('\n'.join(out) + '\n')
