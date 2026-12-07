"""ENH: entanglement as the read's heat per ratio (plans/enh-plan.md). Run from the repository root:
python3 runs/enh/enh.py

E1 runs on Fractions with every trigonometric function and square root of math and mpmath wrapped and counted; the
comparison calls the originals, saved before wrapping. E2-E4 use numpy (float64)."""
import math, random
from fractions import Fraction as F
import mpmath as mp
import numpy as np

mp.mp.dps = 50
TRIG = ('sin', 'cos', 'tan', 'atan', 'atan2', 'acos', 'asin', 'sinh', 'cosh', 'tanh', 'sech', 'exp', 'log')
CALLS = {'trig': 0, 'root': 0}
saved_math = {n: getattr(math, n) for n in TRIG + ('sqrt',) if hasattr(math, n)}
saved_mp = {n: getattr(mp, n) for n in TRIG + ('sqrt',) if hasattr(mp, n)}
for mod, saved in ((math, saved_math), (mp, saved_mp)):
    for n, fn in saved.items():
        def wrap(*a, _fn=fn, _k='root' if n == 'sqrt' else 'trig'):
            CALLS[_k] += 1
            return _fn(*a)
        setattr(mod, n, wrap)

OUT, kills = [], []
def say(*a):
    line = ' '.join(str(x) for x in a); OUT.append(line); print(line, flush=True)
def check(name, ok, detail):
    say(f'{name}: {"not killed" if ok else "KILLED"} {detail}')
    if not ok: kills.append(name)

# ---- E1: exact ----------------------------------------------------------------------------------------------------------
rnd = random.Random(1557)
ss = [F(0), F(1)] + [F(rnd.randint(0, 50), rnd.randint(1, 50)) for _ in range(1998)]
CALLS['trig'] = CALLS['root'] = 0
ok_sym = ok_max = ok_bell = ok_two = ok_circle = True
Cs = []
for s in ss:
    C = 2 * s / (1 + s * s)
    Cs.append(C)
    if s != 0:
        ok_sym &= (2 * (1 / s) / (1 + (1 / s) ** 2) == C)
    ok_max &= (C <= 1) and ((C == 1) == (s == 1))
    q = 1 + C * C                                    # (S_max/2)^2
    ok_bell &= (4 * q <= 8) and ((4 * q == 8) == (s == 1))
    ok_two &= ((q == 1) == (s == 0))
    P = (1 - s * s) / (1 + s * s)
    ok_circle &= (C * C + P * P == 1)
exact_calls = (CALLS['trig'], CALLS['root'])
worst = mp.mpf(0)
for s, C in zip(ss, Cs):
    if s == 0: continue
    x = saved_mp['log'](mp.mpf(s.numerator) / s.denominator)
    worst = max(worst, abs(mp.mpf(C.numerator) / C.denominator - saved_mp['sech'](x)))
check('E1', ok_sym and ok_max and ok_bell and ok_two and ok_circle and exact_calls == (0, 0) and worst < mp.mpf('1e-45'),
      f'(2,000 rational s: C(1/s) = C(s): {ok_sym}; C <= 1, = 1 only at s = 1: {ok_max}; S_max^2 <= 8, = 8 only at s = 1: '
      f'{ok_bell}; S_max = 2 only at s = 0: {ok_two}; C^2 + P^2 = 1: {ok_circle}; trig, roots on the exact path: '
      f'{exact_calls}; against sech(ln s) at 50 digits: {mp.nstr(worst, 3)})')

# ---- E2: states in arbitrary frames ------------------------------------------------------------------------------------
rng = np.random.default_rng(1557)
X = np.array([[0, 1], [1, 0]], complex); Y = np.array([[0, -1j], [1j, 0]]); Z = np.array([[1, 0], [0, -1]], complex)
SIG = [X, Y, Z]
YY = np.kron(Y, Y)

def haar2():
    G = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    Q, R = np.linalg.qr(G)
    return Q * (np.diag(R) / np.abs(np.diag(R)))

w_pure = w_mixed = w_sv = w_bloch = w_circle = 0.0
for _ in range(10000):
    psi = rng.normal(size=4) + 1j * rng.normal(size=4)
    psi /= np.linalg.norm(psi)
    psi = np.kron(haar2(), haar2()) @ psi
    M = psi.reshape(2, 2)
    sv = np.linalg.svd(M, compute_uv=False)
    s = sv[1] / sv[0]
    C = 2 * s / (1 + s * s)
    w_pure = max(w_pure, abs(abs(psi @ YY @ psi) - C))
    rho = np.outer(psi, psi.conj())
    R = rho @ YY @ rho.conj() @ YY
    lam = np.sort(np.sqrt(np.abs(np.linalg.eigvals(R).real)))[::-1]
    w_mixed = max(w_mixed, abs(max(0.0, lam[0] - lam[1] - lam[2] - lam[3]) - C))
    T = np.array([[np.real(np.trace(rho @ np.kron(a, b))) for b in SIG] for a in SIG])
    tv = np.linalg.svd(T, compute_uv=False)
    w_sv = max(w_sv, np.max(np.abs(tv - np.array([1, C, C]))))
    rA = M @ M.conj().T
    r = np.array([np.real(np.trace(rA @ a)) for a in SIG])
    P = abs(1 - s * s) / (1 + s * s)
    w_bloch = max(w_bloch, abs(np.linalg.norm(r) - P))
    w_circle = max(w_circle, abs(C * C + np.linalg.norm(r) ** 2 - 1))
check('E2', w_pure < 1e-12 and w_mixed < 1e-6 and w_sv < 1e-12 and w_bloch < 1e-12 and w_circle < 1e-12,
      f'(10^4 states: Wootters pure form against 2s/(1 + s^2) worst {w_pure:.1e}; spin-flip form {w_mixed:.1e}; T\'s singular '
      f'values against (1, C, C) {w_sv:.1e}; reduced Bloch length against |1 - s^2|/(1 + s^2) {w_bloch:.1e}; C^2 + r^2 = 1 '
      f'{w_circle:.1e})')

# ---- E3, E4: even spreads ----------------------------------------------------------------------------------------------
N = 10 ** 6
def ks(x, cdf):
    x = np.sort(x); n = len(x); Fx = cdf(x)
    return max(np.max(np.arange(1, n + 1) / n - Fx), np.max(Fx - np.arange(n) / n))

EDGES = np.arange(-5.025, 5.03, 0.05)
def densest(x, side):
    h, e = np.histogram(x, EDGES)
    c = (e[:-1] + e[1:]) / 2
    m = (c > 0.025) if side > 0 else (c < -0.025) if side < 0 else np.ones_like(c, bool)
    k = np.argmax(np.where(m, h, -1))
    return c[k]

# one qubit
xr = np.log(np.abs(rng.normal(size=N) / rng.normal(size=N)))
c0 = rng.normal(size=N) + 1j * rng.normal(size=N); c1 = rng.normal(size=N) + 1j * rng.normal(size=N)
xc = np.log(np.abs(c1) / np.abs(c0))
ks_r = ks(xr, lambda x: 2 / np.pi * np.arctan(np.exp(x)))
ks_c = ks(xc, lambda x: (1 + np.tanh(x)) / 2)
m_r, m_c = densest(xr, 0), densest(xc, 0)
check('E3', ks_r < 0.002 and ks_c < 0.002 and abs(m_r) <= 0.2 and abs(m_c) <= 0.2,
      f'(10^6 each: real-valued KS {ks_r:.5f}, densest bin at {m_r:+.3f}; complex KS {ks_c:.5f}, densest bin at {m_c:+.3f})')

# two qubits, the Schmidt slope (unordered)
def schmidt_x(complex_):
    if complex_:
        A = rng.normal(size=(N, 2, 2)) + 1j * rng.normal(size=(N, 2, 2))
    else:
        A = rng.normal(size=(N, 2, 2))
    sv = np.linalg.svd(A, compute_uv=False)
    x = np.log(sv[:, 1] / sv[:, 0])
    return x * rng.choice([-1, 1], size=N)

x4c, x4r = schmidt_x(True), schmidt_x(False)
cdf_c = lambda x: 0.5 + 0.5 * np.tanh(x) ** 3
cdf_r = lambda x: np.where(x <= 0, 0.5 / np.cosh(x), 1 - 0.5 / np.cosh(x))
ks4c, ks4r = ks(x4c, cdf_c), ks(x4r, cdf_r)
corner_c, corner_r = int(np.sum(np.abs(x4c) < 0.05)), int(np.sum(np.abs(x4r) < 0.05))
exp_c, exp_r = N * np.tanh(0.05) ** 3, N * (1 - 1 / np.cosh(0.05))
okc_corner = abs(corner_c - exp_c) <= max(0.2 * exp_c, 4 * np.sqrt(exp_c))
okr_corner = abs(corner_r - exp_r) <= max(0.2 * exp_r, 4 * np.sqrt(exp_r))
peaks = [densest(x4c, 1), densest(x4c, -1), densest(x4r, 1), densest(x4r, -1)]
x0 = np.log(np.sqrt(2) + 1)
okpk = all(abs(abs(p) - x0) <= 0.2 for p in peaks)
check('E4', ks4c < 0.002 and ks4r < 0.002 and okc_corner and okr_corner and okpk,
      f'(10^6 each: complex KS {ks4c:.5f}, real-valued KS {ks4r:.5f}; within |x| < 0.05 of the corner {corner_c} '
      f'(expected {exp_c:.1f}) and {corner_r} (expected {exp_r:.1f}); densest bins at {[round(p, 3) for p in peaks]} '
      f'against +-{x0:.4f}, s = sqrt2 +- 1)')

say('killed:', kills if kills else 'none')
open('runs/enh/enh-out.txt', 'w').write('\n'.join(OUT) + '\n')
