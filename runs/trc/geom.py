"""TRC's geometry in float, for the bands and the writer's route: the units' log coordinates, the two-rectangle domain
F, the doubling's candidates (as dial.py), the Galois map R on the plane, the torus coordinates U."""
import numpy as np
L1 = np.log(np.abs([2*np.cos(2*np.pi*j/7) for j in (1, 2, 3)]))
XU = np.array([L1[2], L1[0]]); XV = np.array([L1[1], L1[2]])     # u = g^2(theta), v = g(theta)
A, B = XU; C, D = -XV[0], XV[1]
CAND = [(0, 0), (0, 1), (1, 0), (1, 1), (-1, 0), (-1, 1), (1, -1), (-2, 1), (-2, 0)]
MINV = np.linalg.inv(np.array([XU, XV]).T)
def inF(x):
    x1, x2 = x[..., 0], x[..., 1]
    return ((-C <= x1) & (x1 < A - C) & (0 <= x2) & (x2 < D)) | ((A - C <= x1) & (x1 < A) & (0 <= x2) & (x2 < B))
def reduce(x, R=4):
    out = np.full(x.shape, np.nan)
    for m in range(-R, R + 1):
        for n in range(-R, R + 1):
            z = x - m * XU - n * XV; k = inF(z) & np.isnan(out[:, 0]); out[k] = z[k]
    assert not np.isnan(out).any()
    return out
def digits(x, m):
    """the doubling's digits (2 bits each), as an integer word, first digit most significant"""
    w = np.zeros(len(x), np.int64); x = x.copy()
    for _ in range(m):
        y = 2 * x; d = np.full(len(x), -1)
        for mn in CAND:
            z = y - mn[0] * XU - mn[1] * XV; k = (d < 0) & inF(z)
            d[k] = (mn[0] & 1) * 2 + (mn[1] & 1); x[k] = z[k]
        assert (d >= 0).all(); w = w * 4 + d
    return w
def galois(x): return np.stack([x[:, 1], -x[:, 0] - x[:, 1]], 1)
def U(x): return (x @ MINV.T) % 1.0
def uniformF(n, rng):
    out = np.empty((0, 2))
    while len(out) < n:
        q = rng.uniform([-C, 0], [A, D], (2 * n, 2)); out = np.vstack([out, q[inF(q)]])
    return out[:n]
