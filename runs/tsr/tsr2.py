"""TSR run 2 (plans/tsr-plan.md): the pairing corrected. Run 1 read each pair as raw a.b; the correlation is a.T.b, so a
pair is read in the state's own frames: a against O b, O = U V^T the orthogonal part of T (T = U diag(t) V^T).
Run from the repository root: python3 runs/tsr/tsr2.py"""
import numpy as np
from fractions import Fraction as F
from scipy.optimize import minimize

rng = np.random.default_rng(1556)
X = np.array([[0, 1], [1, 0]], complex); Y = np.array([[0, -1j], [1j, 0]]); Z = np.array([[1, 0], [0, -1]], complex)
SIG = [X, Y, Z]
OUT, kills = [], []

def say(*a):
    line = ' '.join(str(x) for x in a); OUT.append(line); print(line)

def check(name, ok, detail):
    say(f'{name}: {"not killed" if ok else "KILLED"} {detail}')
    if not ok: kills.append(name)

def corr(rho):
    return np.array([[np.real(np.trace(rho @ np.kron(si, sj))) for sj in SIG] for si in SIG])

def unit(t, p):
    return np.array([np.sin(t) * np.cos(p), np.sin(t) * np.sin(p), np.cos(t)])

def S_of(x, T):
    a, a2, b, b2 = (unit(x[2 * k], x[2 * k + 1]) for k in range(4))
    return a @ T @ b + a @ T @ b2 + a2 @ T @ b - a2 @ T @ b2, (a, a2, b, b2)

def optimize(T, starts):
    best, sols = -9, []
    for _ in range(starts):
        r = minimize(lambda x: -S_of(x, T)[0], rng.uniform(0, 2 * np.pi, 8), method='BFGS', options={'gtol': 1e-12})
        S, v = S_of(r.x, T)
        sols.append((S, v)); best = max(best, S)
    return best, sols

def opart(T):
    U, sv, Vt = np.linalg.svd(T)
    return U @ Vt

def slopes(v, T):
    a, a2, b, b2 = v
    O = opart(T)
    b, b2 = O @ b, O @ b2
    out = []
    for p in (a, a2):
        row = []
        for q in (b, b2):
            c = abs(p @ q); s = np.linalg.norm(np.cross(p, q))
            row.append(s / c if c > 0 else np.inf)
        out.append(row)
    return out                                          # [[a.b, a.b'], [a'.b, a'.b']]

def horodecki(T):
    sv = np.linalg.svd(T, compute_uv=False)
    return 2 * np.sqrt(sv[0] ** 2 + sv[1] ** 2), sv[1] / sv[0]

def slope_ok(sl, m, tol):
    """two pairs (one Alice setting) at m, the other two at 1/m, in either labelling of Alice's settings."""
    def close(x, y): return abs(x - y) <= tol * max(1, abs(y)) if np.isfinite(y) else x > 1 / tol
    inv = 1 / m if m > 0 else np.inf
    return any(all(close(x, m) for x in sl[i]) and all(close(x, inv) for x in sl[1 - i]) for i in (0, 1))

# ---- T1: Phi+ ----------------------------------------------------------------------------------------------------------
phi = np.array([1, 0, 0, 1], complex) / np.sqrt(2)
T = corr(np.outer(phi, phi.conj()))
best, sols = optimize(T, 2000)
near = [v for S, v in sols if S > 2 * np.sqrt(2) - 1e-6]
O = opart(T)
corner = all(all(abs(abs(p @ (O @ q)) - 1 / np.sqrt(2)) < 1e-4 for p in v[:2] for q in v[2:]) for v in near)
orth = all(abs(v[0] @ v[1]) < 1e-4 and abs(v[2] @ v[3]) < 1e-4 for v in near)
worst_corner = max(abs(abs(p @ (O @ q)) - 1 / np.sqrt(2)) for v in near for p in v[:2] for q in v[2:])

# exact, in Q(sqrt 2): polarizer slopes m; Bloch direction of a polarizer is the doubled turn of (1, m):
# ((1 - m^2), 2m)/(1 + m^2); the relative Bloch slope of two such is |cross|/|dot|.
class R2:
    def __init__(s, a, b=0): s.a, s.b = F(a), F(b)
    def __add__(s, o): o = o if isinstance(o, R2) else R2(o); return R2(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __sub__(s, o): o = o if isinstance(o, R2) else R2(o); return R2(s.a - o.a, s.b - o.b)
    def __rsub__(s, o): return R2(o) - s
    def __neg__(s): return R2(-s.a, -s.b)
    def __mul__(s, o): o = o if isinstance(o, R2) else R2(o); return R2(s.a * o.a + 2 * s.b * o.b, s.a * o.b + s.b * o.a)
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = o if isinstance(o, R2) else R2(o); d = o.a * o.a - 2 * o.b * o.b; return s * R2(o.a / d, -o.b / d)
    def __eq__(s, o): o = o if isinstance(o, R2) else R2(o); return s.a == o.a and s.b == o.b

def bloch(m): return ((1 - m * m) / (1 + m * m), 2 * m / (1 + m * m))
r = R2(-1, 1)
rel = []
for ma in (R2(0), R2(1)):
    for mb in (r, -r):
        p, q = bloch(ma), bloch(mb)
        dot, cr = p[0] * q[0] + p[1] * q[1], p[0] * q[1] - p[1] * q[0]
        rel.append(cr / dot)
exact_corner = all(x == 1 or x == -1 for x in rel)
check('T1', abs(best - 2 * np.sqrt(2)) < 1e-9 and len(near) > 0 and corner and orth and exact_corner,
      f'(2000 starts: best S - 2sqrt2 = {best - 2 * np.sqrt(2):.2e}; {len(near)} starts within 1e-6; all four pairs at '
      f'|a.b| = 1/sqrt2: {corner} (worst {worst_corner:.1e}); a perp a\', b perp b\': {orth}; exact relative Bloch slopes '
      f'at 0, 1 | sqrt2-1, 1-sqrt2: all +-1: {exact_corner})')

# ---- T2: partly entangled -------------------------------------------------------------------------------------------
ok2, rows = True, []
for ta in (F(1, 2), F(1, 3), F(1, 5), F(2, 3)):
    s2 = 2 * ta / (1 + ta * ta)                              # sin 2 alpha, rational
    al = np.arctan(float(ta))
    psi = np.array([np.cos(al), 0, 0, np.sin(al)], complex)
    T = corr(np.outer(psi, psi.conj()))
    best, sols = optimize(T, 200)
    target = 2 * np.sqrt(1 + float(s2) ** 2)
    S, v = max(sols, key=lambda z: z[0])
    sl = slopes(v, T)
    t1, t2 = F(1), s2
    m = t2 / t1
    exact = 4 * (t1 + m * t2) ** 2 / (1 + m * m) == 4 * (t1 * t1 + t2 * t2)
    good = abs(best - target) < 1e-9 and slope_ok(sl, float(s2), 1e-4) and exact
    ok2 &= good
    rows.append(f'sin2a={s2}: S-target {best - target:.1e}, slopes {[[round(x, 6) for x in row] for row in sl]}, exact {exact}')
check('T2', ok2, '(' + '; '.join(rows) + ')')

# ---- T3: Werner --------------------------------------------------------------------------------------------------------
ok3, rows = True, []
for p in (1, 0.75, 0.5, 1 / np.sqrt(2) + 0.01, 1 / 3):
    rho = p * np.outer(phi, phi.conj()) + (1 - p) * np.eye(4) / 4
    T = corr(rho)
    best, sols = optimize(T, 200)
    S, v = max(sols, key=lambda z: z[0])
    sl = slopes(v, T)
    good = abs(best - 2 * np.sqrt(2) * p) < 1e-9 and slope_ok(sl, 1.0, 1e-4)
    ok3 &= good
    rows.append(f'p={p:.4f}: S-2sqrt2p {best - 2 * np.sqrt(2) * p:.1e}, slopes {[[round(x, 6) for x in row] for row in sl]}')
check('T3', ok3, '(' + '; '.join(rows) + ')')

# ---- T4: random states ---------------------------------------------------------------------------------------------
worstS, bad_slope, corner_states, corner_bad, rs = 0, 0, 0, 0, []
for k in range(200):
    rank = 1 + k % 4
    G = rng.normal(size=(4, rank)) + 1j * rng.normal(size=(4, rank))
    rho = G @ G.conj().T; rho /= np.trace(rho)
    T = corr(rho)
    target, m = horodecki(T)
    best, sols = optimize(T, 50)
    S, v = max(sols, key=lambda z: z[0])
    sl = slopes(v, T)
    worstS = max(worstS, abs(best - target))
    if not slope_ok(sl, m, 1e-3): bad_slope += 1; rs.append((k, round(m, 5), [[round(x, 5) for x in row] for row in sl]))
    at_corner = all(abs(x - 1) < 1e-3 for row in sl for x in row)
    corner_states += at_corner
    if at_corner and abs(m - 1) > 1e-3: corner_bad += 1
check('T4', worstS < 1e-8 and bad_slope == 0 and corner_bad == 0,
      f'(200 states: worst |S - Horodecki| {worstS:.1e}; slopes off t2/t1 and t1/t2: {bad_slope} {rs[:3]}; '
      f'states at the corner: {corner_states}, of them with t2/t1 not 1: {corner_bad})')

say('killed:', kills if kills else 'none')
open('runs/tsr/tsr2-out.txt', 'w').write('\n'.join(OUT) + '\n')
