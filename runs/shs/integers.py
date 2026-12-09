"""SHS Y3: chains of integer turns, g_i with components from -2..2 (not all zero), from the look e_z.
exact: Python integers, the quaternion (1, g) products, common powers of two divided out; slopes of M(q) e_z as Fractions
held : the same in float64 (exact halving), slopes divided once
angle: Rodrigues matrices from 2 atan|g|, cos, sin, multiplied, applied to e_z
Measured while every integer the held route forms (each product and each partial sum, in the quaternion product and in
M(q) e_z) stays below 2^53."""
import math, random
from fractions import Fraction as F
random.seed(20261209)
LIM = 2**53
def qmul_track(w1, v1, g):  # (w1, v1) * (1, g), returning the result and the largest intermediate
    big = 0
    def t(x):
        nonlocal big; big = max(big, abs(x)); return x
    gx, gy, gz = g; x, y, z = v1
    w = t(w1 - t(t(t(x * gx) + t(y * gy)) + t(z * gz)))
    vx = t(t(t(gx * w1) + x) + t(t(y * gz) - t(z * gy)))
    vy = t(t(t(gy * w1) + y) + t(t(z * gx) - t(x * gz)))
    vz = t(t(t(gz * w1) + z) + t(t(x * gy) - t(y * gx)))
    return w, (vx, vy, vz), big
def col3_track(w, v):
    big = 0
    def t(x):
        nonlocal big; big = max(big, abs(x)); return x
    gx, gy, gz = v
    a = t(2 * t(t(gx * gz) + t(w * gy))); b = t(2 * t(t(gy * gz) - t(w * gx)))
    c = t(t(t(t(w * w) - t(gx * gx)) - t(gy * gy)) + t(gz * gz))
    return (a, b, c), big
def fl_qmul(w1, v1, g):
    gx, gy, gz = g; x, y, z = v1
    return (w1 - (x * gx + y * gy + z * gz), ((gx * w1 + x) + (y * gz - z * gy), (gy * w1 + y) + (z * gx - x * gz), (gz * w1 + z) + (x * gy - y * gx)))
def fl_col3(w, v):
    gx, gy, gz = v
    return (2 * (gx * gz + w * gy), 2 * (gy * gz - w * gx), ((w * w - gx * gx) - gy * gy) + gz * gz)
def rod(g):
    n = math.sqrt(sum(x * x for x in g)); th = 2 * math.atan(n); k = [x / n for x in g]; c, s = math.cos(th), math.sin(th)
    K = [[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]]
    KK = [[sum(K[i][m] * K[m][j] for m in range(3)) for j in range(3)] for i in range(3)]
    return [[(1.0 if i == j else 0.0) + s * K[i][j] + (1 - c) * KK[i][j] for j in range(3)] for i in range(3)]
def mm(A, B): return [[sum(A[i][m] * B[m][j] for m in range(3)) for j in range(3)] for i in range(3)]
def halve_int(w, v):
    while w % 2 == 0 and all(x % 2 == 0 for x in v) and (w, v) != (0, (0, 0, 0)): w //= 2; v = tuple(x // 2 for x in v)
    return w, v
def halve_fl(w, v):
    while (w / 2).is_integer() and all((x / 2).is_integer() for x in v) and max(abs(w), *map(abs, v)) > 1:
        w /= 2; v = tuple(x / 2 for x in v)
    return w, v
CH = 10000; held_bad = 0; turns = 0; chains = 0; ang_exact = 0; held_exact_turns = 0; hits = {}
for _ in range(CH):
    W, V = 1, (0, 0, 0); w, v = 1.0, (0.0, 0.0, 0.0); A = [[1.0 if i == j else 0.0 for j in range(3)] for i in range(3)]
    last = None
    for _k in range(80):
        g = (0, 0, 0)
        while g == (0, 0, 0): g = tuple(random.randint(-2, 2) for _ in range(3))
        W2, V2, big1 = qmul_track(W, V, g)
        W2h, V2h = halve_int(W2, V2)
        col, big2 = col3_track(W2h, V2h)
        if max(big1, big2) >= LIM: break
        W, V = W2h, V2h
        w, v = halve_fl(*fl_qmul(w, v, tuple(float(x) for x in g)))
        A = mm(A, rod([float(x) for x in g]))
        if col[2] == 0: continue
        ex = (F(col[0], col[2]), F(col[1], col[2]))
        c = fl_col3(w, v); held = (F(c[0]) / F(c[2]), F(c[1]) / F(c[2])) if c[2] != 0 else None
        turns += 1
        if held != ex or (w, v) != (float(W), tuple(float(x) for x in V)): held_bad += 1
        ang = (F(A[0][2]) / F(A[2][2]), F(A[1][2]) / F(A[2][2])) if A[2][2] != 0 else None
        last = (ang == ex, ex)
    if last is not None:
        chains += 1; ang_exact += last[0]
        if last[0]: hits[last[1]] = hits.get(last[1], 0) + 1
print(f'chains {CH}; turns measured {turns} (every integer formed below 2^53)')
print(f'held: turns with any error: {held_bad}')
print(f'angle: chains exact at their last measured turn: {ang_exact} of {chains} ({100*ang_exact/chains:.2f}%)')
print('  their slopes (most common):', [(f'{a}, {b}', n) for (a, b), n in sorted(hits.items(), key=lambda x: -x[1])[:6]])
y3 = held_bad == 0 and ang_exact / chains <= 0.05
print('Y3:', 'not killed' if y3 else 'KILLED')
