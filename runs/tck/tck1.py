"""TCK T1: the take-write cycle's (leapfrog, KDK) periapsis precession per orbit, C(e) = dvarpi / (2 pi h/P)^2.
GM = 1, a = 1, P = 2 pi. Start at periapsis. The Laplace-Runge-Lenz angle is sampled at every step and its slope over
many orbits fitted (its within-orbit wobble is of the same order as one orbit's precession, so it is averaged out)."""
import numpy as np

def precession(e, n_per_orbit, orbits):
    P = 2 * np.pi; h = P / n_per_orbit
    rp = 1 - e; vp = np.sqrt((1 + e) / (1 - e))
    x = np.array([rp, 0.0]); v = np.array([0.0, vp])
    acc = lambda x: -x / np.linalg.norm(x) ** 3
    a = acc(x)
    N = n_per_orbit * orbits
    stride = max(1, n_per_orbit // 64)
    ts, ang = [], []
    for i in range(N):
        v = v + 0.5 * h * a
        x = x + h * v
        a = acc(x)
        v = v + 0.5 * h * a
        if i % stride == 0:
            r = np.linalg.norm(x); Lz = x[0] * v[1] - x[1] * v[0]
            A = np.array([v[1] * Lz, -v[0] * Lz]) - x / r
            ts.append((i + 1) * h); ang.append(np.arctan2(A[1], A[0]))
    ang = np.unwrap(ang)
    slope = np.polyfit(np.array(ts), ang, 1)[0]
    return slope * P  # radians per orbit

if __name__ == '__main__':
    print("e      C(e) at P/400   P/800    ratio(400/800)  C at P/800")
    out = {}
    for e in (0.05, 0.088, 0.1, 0.2056, 0.3, 0.5, 0.617, 0.7, 0.9):
        n1, n2 = (400, 800) if e < 0.8 else (1600, 3200)
        orbits = 300 if e < 0.8 else 60
        p1 = precession(e, n1, orbits); p2 = precession(e, n2, orbits)
        C1 = p1 / (2 * np.pi / n1) ** 2; C2 = p2 / (2 * np.pi / n2) ** 2
        out[e] = C2
        print(f"{e:<6} {C1:+.5f}   {C2:+.5f}   {p1/p2:.4f}   ")
    neg = all(c < 0 for c in out.values())
    print(f"\nT1 sign: C(e) < 0 at every e: {neg}")
    print(f"T1 C(0.5) = {out[0.5]:+.4f} against -3.92 ({100*(out[0.5]/-3.92-1):+.2f}%)")
