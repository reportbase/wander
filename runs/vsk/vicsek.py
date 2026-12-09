"""VSK: the Vicsek model (PRL 75, 1226, 1995) two ways, plans/vsk-plan.md.

The angle route is the paper's: theta held, the neighbours' average by atan2 of the sums of sin and cos, a uniform
angle added. The pair route holds each heading as a unit pair (c, s): the neighbours' pairs summed and divided once by
the length, the noise a turn (p, q) composed by tangent addition in pair form, (cp - sq, cq + sp). Every
trigonometric function below goes through `counted`, which adds the number of elements evaluated to CALLS.
"""
import numpy as np
from scipy.spatial import cKDTree

CALLS = {}


def counted(name, f):
    def g(*a, **k):
        r = f(*a, **k)
        CALLS[name] = CALLS.get(name, 0) + int(np.size(r))
        return r
    return g


sin, cos, atan2 = counted('sin', np.sin), counted('cos', np.cos), counted('atan2', np.arctan2)


def reset_calls():
    CALLS.clear()


# ---- the noise turn as a pair: a point uniform in the sector |angle| <= a of the unit disc has its angle uniform ----
def bound_pair(eta):
    """The writer's bound: eta is given as an angle, turned to a pair once (one cos, one sin a run)."""
    a = eta / 2
    return a, float(cos(a)), float(sin(a))


def turn_pairs(rng, n, bound):
    a, ca, sa = bound
    out_x, out_y, got, tried = [], [], 0, 0
    if ca >= 0:            # a <= pi/2: the sector lies in x in [0, 1], y in [-sin a, sin a]
        x0, yh = 0.0, sa
    else:                  # a > pi/2: x in [cos a, 1], y in [-1, 1]
        x0, yh = ca, 1.0
    while got < n:
        m = int((n - got) * 2.2) + 16
        x = rng.uniform(x0, 1.0, m)
        y = rng.uniform(-yh, yh, m)
        ok = (x * x + y * y <= 1.0) & (ca * np.abs(y) - sa * x <= 0.0)
        ok &= (x != 0) | (y != 0)
        tried += m
        out_x.append(x[ok]); out_y.append(y[ok]); got += int(ok.sum())
    x = np.concatenate(out_x)[:n]; y = np.concatenate(out_y)[:n]
    l = np.sqrt(x * x + y * y)
    return x / l, y / l, tried


def acceptance(eta):
    """Predicted acceptance of the sector sampler (V2), the sector's area a over its box's."""
    a = eta / 2
    return a / (2 * np.sin(a)) if a <= np.pi / 2 else a / (2 * (1 - np.cos(a)))


# ---- neighbours: pairs within r = 1 on the periodic square, each particle including itself ----
def neighbour_pairs(pos, L):
    p = np.mod(pos, L)
    p[p >= L] -= L
    return cKDTree(p, boxsize=L).query_pairs(1.0, output_type='ndarray')


def neighbour_sums(pr, a, b, N):
    i, j = pr[:, 0], pr[:, 1]
    A = a + np.bincount(i, a[j], N) + np.bincount(j, a[i], N)
    B = b + np.bincount(i, b[j], N) + np.bincount(j, b[i], N)
    return A, B


# ---- one synchronous step each way; eq. (1) moves by the heading at t ----
def step_angle(pos, th, L, v, eta, rng):
    N = len(th)
    sn, cs = sin(th), cos(th)
    S, C = neighbour_sums(neighbour_pairs(pos, L), sn, cs, N)
    zero = int(np.count_nonzero((S == 0) & (C == 0)))
    va = np.hypot(cs.sum(), sn.sum()) / N
    pos = pos + v * np.stack([cs, sn], 1)
    th = atan2(S, C) + rng.uniform(-eta / 2, eta / 2, N)
    return pos, th, va, zero


def step_pair(pos, c, s, L, v, bound, rng):
    N = len(c)
    C, S = neighbour_sums(neighbour_pairs(pos, L), c, s, N)
    n = np.sqrt(C * C + S * S)
    zero = n == 0
    nz = np.where(zero, 1.0, n)
    c0 = np.where(zero, c, C / nz); s0 = np.where(zero, s, S / nz)
    va = np.sqrt(c.sum() ** 2 + s.sum() ** 2) / N
    pos = pos + v * np.stack([c, s], 1)
    p, q, _ = turn_pairs(rng, N, bound)
    return pos, c0 * p - s0 * q, c0 * q + s0 * p, va, int(zero.sum())


def run(route, N, L, eta, seed, T0, T1, v=0.03):
    """v_a averaged over T1 steps after T0; returns the mean, the trace's thinned copy, the 0/0 count and the calls."""
    reset_calls()
    rng = np.random.default_rng(seed)
    pos = rng.uniform(0, L, (N, 2))
    zeros, trace = 0, []
    if route == 'angle':
        th = rng.uniform(-np.pi, np.pi, N)
        for t in range(T0 + T1):
            pos, th, va, z = step_angle(pos, th, L, v, eta, rng)
            zeros += z
            if t >= T0:
                trace.append(va)
    else:
        bound = bound_pair(eta)
        c, s, _ = turn_pairs(rng, N, (np.pi, -1.0, 0.0))   # uniform directions: the whole disc, no angle drawn
        steps_calls = dict(CALLS)
        for t in range(T0 + T1):
            pos, c, s, va, z = step_pair(pos, c, s, L, v, bound, rng)
            zeros += z
            if t >= T0:
                trace.append(va)
        if CALLS != steps_calls:
            raise RuntimeError('a trigonometric call inside the pair route\'s steps: %r' % CALLS)
    trace = np.array(trace)
    return dict(route=route, N=N, L=L, eta=eta, seed=seed, T0=T0, T1=T1, va=float(trace.mean()),
                va_sd=float(trace.std()), zeros=zeros, calls=dict(CALLS), trace=trace[::50].round(5).tolist())


def acceptance_measured(rng, m, bound):
    """The share of m points drawn in the sector's box that turn_pairs keeps (the same box and the same test)."""
    a, ca, sa = bound
    x0, yh = (0.0, sa) if ca >= 0 else (ca, 1.0)
    x = rng.uniform(x0, 1.0, m); y = rng.uniform(-yh, yh, m)
    return float(((x * x + y * y <= 1.0) & (ca * np.abs(y) - sa * x <= 0.0)).mean())
