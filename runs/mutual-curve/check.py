"""The mutual curve of three members, and the fisheye on one read: plans/mutual-curve.md.

Written before the run (28 Dec 2026). Places of a, b and c as (a, b, c) up to a common factor, in the chart x = b/a,
y = c/a, home at (0, 0). The bend k is +1 (the relation's own composition, ac - bd), 0 (adding) or -1 (bent the other
way). The curve's metric in the chart is
    g_k = [(1 + k r^2)(dx^2 + dy^2) - k (x dx + y dy)^2] / (1 + k r^2)^2,   r^2 = x^2 + y^2,
from <u, v> = a a' + k (b b' + c c') on u = (1, x, y). Angles and pi are the writer's, used to check (R1577).
P1 to P4 are exact (sympy); P5 and P6 in floats. Run: python3 -I runs/mutual-curve/check.py
"""
import sys
import sympy as sp
import numpy as np

x, y, p, q, e, t = sp.symbols('x y p q e t', real=True)
KS = (1, 0, -1)


def metric(k):
    w = 1 + k * (x**2 + y**2)
    E = sp.together(((w) - k * x**2) / w**2)
    F = sp.together((-k * x * y) / w**2)
    G = sp.together(((w) - k * y**2) / w**2)
    return E, F, G


def curvature(E, F, G):
    """Gaussian curvature of E dx^2 + 2F dx dy + G dy^2, by the Christoffel symbols and R_xyxy."""
    g = sp.Matrix([[E, F], [F, G]])
    gi = sp.simplify(g.inv())
    X = (x, y)
    Gam = [[[sp.simplify(sum(gi[i, l] * (sp.diff(g[l, j], X[m]) + sp.diff(g[l, m], X[j]) - sp.diff(g[j, m], X[l]))
                             for l in range(2)) / 2) for m in range(2)] for j in range(2)] for i in range(2)]
    # R^i_{jmn} = d_m Gam^i_{jn} - d_n Gam^i_{jm} + Gam^i_{ms} Gam^s_{jn} - Gam^i_{ns} Gam^s_{jm}
    def R(i, j, m, n):
        return (sp.diff(Gam[i][j][n], X[m]) - sp.diff(Gam[i][j][m], X[n])
                + sum(Gam[i][m][s] * Gam[s][j][n] - Gam[i][n][s] * Gam[s][j][m] for s in range(2)))
    Rxyxy = sum(g[0, i] * R(i, 1, 0, 1) for i in range(2))
    return sp.simplify(Rxyxy / g.det()), Gam


def main():
    out = []
    ok = {}
    for k in KS:
        E, F, G = metric(k)
        K, Gam = curvature(E, F, G)
        # P1: every straight line in the chart is a shortest way of the curve: along v = (p, q) the geodesic
        # acceleration -Gam(v, v) lies along v, at every place and every direction
        acc = [sum(Gam[i][j][m] * (p, q)[j] * (p, q)[m] for j in range(2) for m in range(2)) for i in range(2)]
        p1 = sp.simplify(acc[0] * q - acc[1] * p) == 0
        # P2: the move composing a with b by e, (a, b, c) -> (a - k e b, b + e a, c), keeps the curve
        a2, b2, c2 = 1 - k * e * x, x + e, y
        X2, Y2 = b2 / a2, c2 / a2
        J = sp.Matrix([[sp.diff(X2, x), sp.diff(X2, y)], [sp.diff(Y2, x), sp.diff(Y2, y)]])
        g = sp.Matrix([[E, F], [F, G]])
        gm = g.subs({x: X2, y: Y2}, simultaneous=True)
        p2 = sp.simplify(J.T * gm * J - g) == sp.zeros(2, 2)
        on_read = sp.simplify(X2.subs(y, 0) - (x + e) / (1 - k * x * e)) == 0
        # P3: the curve is k at every place
        p3 = sp.simplify(K - k) == 0
        # P4: on the read through home along any direction (cos, sin as a pair (m, n), m^2 + n^2 = 1), the
        # length is dt/(1 + k t^2): the fisheye; the area is (1 + k r^2)^(-3/2), the 2D Cauchy at k = 1
        m_, n_ = sp.symbols('m n', real=True)
        sub = {x: m_ * t, y: n_ * t}
        line = sp.simplify((E * m_**2 + 2 * F * m_ * n_ + G * n_**2).subs(sub, simultaneous=True)
                           .subs(n_**2, 1 - m_**2))
        p4a = sp.simplify(line - 1 / (1 + k * t**2)**2) == 0
        p4b = sp.simplify(sp.Matrix([[E, F], [F, G]]).det() - 1 / (1 + k * (x**2 + y**2))**3) == 0
        ok[k] = dict(P1=p1, P2=p2 and on_read, P3=p3, P4=p4a and p4b)
        out.append(f"k = {k:+d}: curve {K}; P1 straight reads shortest {p1}; P2 move keeps the curve {p2}, "
                   f"on the read (s + e)/(1 - k s e) {on_read}; P3 curve is k {p3}; "
                   f"P4 fisheye dt/(1 + k t^2) {p4a}, area (1 + k r^2)^(-3/2) {p4b}")

    # P5: triangles of three reads; angles add to pi + k * area. Floats, 1,000 triangles a bend, seed 41.
    n_tri = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    rng = np.random.default_rng(41)
    gl, gw = np.polynomial.legendre.leggauss(64)
    u = (gl + 1) / 2
    wu = gw / 2

    def gnum(k, P):
        X, Y = P
        w = 1 + k * (X * X + Y * Y)
        return np.array([[w - k * X * X, -k * X * Y], [-k * X * Y, w - k * Y * Y]]) / w**2

    def angle(k, P, Q, R):
        g = gnum(k, P)
        v1, v2 = Q - P, R - P
        cr = np.sqrt(np.linalg.det(g)) * abs(v1[0] * v2[1] - v1[1] * v2[0])
        return np.arctan2(cr, v1 @ g @ v2)

    def area(k, P, Q, R):
        # Duffy: s, t in [0, 1]^2 -> P + s (Q - P) + s t (R - Q), Jacobian s |det|
        S, T = np.meshgrid(u, u, indexing='ij')
        W = np.outer(wu, wu) * S
        pts = P[:, None, None] + S * (Q - P)[:, None, None] + S * T * (R - Q)[:, None, None]
        r2 = pts[0]**2 + pts[1]**2
        det = abs((Q - P)[0] * (R - Q)[1] - (Q - P)[1] * (R - Q)[0])
        return float(np.sum(W * (1 + k * r2)**-1.5) * det)

    worst = {}
    for k in KS:
        wst = 0.0
        for _ in range(n_tri):
            if k == -1:   # inside the edge r < 1, kept off it
                pts = []
                while len(pts) < 3:
                    z = rng.uniform(-0.95, 0.95, 2)
                    if z @ z < 0.9:
                        pts.append(z)
            else:
                pts = [rng.uniform(-2, 2, 2) for _ in range(3)]
            P, Q, R = pts
            A = area(k, P, Q, R)
            if A < 1e-3:
                continue
            s = angle(k, P, Q, R) + angle(k, Q, R, P) + angle(k, R, P, Q)
            wst = max(wst, abs(s - np.pi - k * A) / max(A, 1e-12))
        worst[k] = wst
        out.append(f"k = {k:+d}: P5 angles - pi - k area, worst over {n_tri} triangles, relative to the area: {wst:.2e}")

    # P6: do two reads always cross? k = +1: every two lines of the chart meet, at the horizon if parallel.
    # k = -1: lines through two pairs of random places inside the edge; the share that cross inside it.
    cross = 0
    N6 = 10000
    for _ in range(N6):
        pts = []
        while len(pts) < 4:
            z = rng.uniform(-1, 1, 2)
            if z @ z < 1:
                pts.append(z)
        a1, a2, b1, b2 = pts
        d1, d2 = a2 - a1, b2 - b1
        den = d1[0] * d2[1] - d1[1] * d2[0]
        if den == 0:
            continue
        s = ((b1 - a1)[0] * d2[1] - (b1 - a1)[1] * d2[0]) / den
        X = a1 + s * d1
        cross += X @ X < 1
    share = cross / N6
    out.append(f"k = -1: P6 share of pairs of reads that cross inside the edge: {share:.4f} of {N6}")

    held = {
        'P1': all(ok[k]['P1'] for k in KS), 'P2': all(ok[k]['P2'] for k in KS),
        'P3': all(ok[k]['P3'] for k in KS), 'P4': all(ok[k]['P4'] for k in KS),
        'P5': all(worst[k] < 1e-9 for k in KS), 'P6': 0.05 < share < 0.95,
    }
    out.append('held: ' + ', '.join(f'{k} {v}' for k, v in held.items()))
    print('\n'.join(out))


if __name__ == '__main__':
    main()
