# ACT run 2 (plans/act-plan.md): where the parting K_part ~ N^1.4 comes from.
# Run from the repository's root: python3 runs/act/act2.py
import numpy as np, mpmath as mp
L1, L2, c, d = -3.0, 5.0, 1.0, 1.5
lam = 1 / (L2 - L1)
def abar(m):
    z = m + 1j * c; return np.conj(-(z - 1j * d) / (z + 1j * d))
def Ec(m, M, K):
    a = abar(m); eps = (-1) ** (K + 1)
    return M * (1 + a) ** 2 * eps * a ** (K - 1) / (1 - eps * a ** K) / d
# Gauss-Legendre, 20 panels x 200 nodes = 4,000 nodes on [L1, L2]
def gl(panels, n):
    x, w = np.polynomial.legendre.leggauss(n); xs, ws = [], []
    e = np.linspace(L1, L2, panels + 1)
    for p in range(panels):
        h = (e[p + 1] - e[p]) / 2; xs.append(e[p] + h * (x + 1)); ws.append(h * w)
    return np.concatenate(xs), np.concatenate(ws)
X, W = gl(20, 200); X2, W2 = gl(40, 200)
def smear(K, X=X, W=W): return np.sum(W * lam * Ec(X, 1.0, K))
def row(K, N):
    D = (L2 - L1) / N; ms = L1 + (np.arange(N) + 0.5) * D
    return np.sum(Ec(ms, 1.0 / N, K))
z = L2 + 1j * c; up = np.conj(2j * d / (z * z + d * d))
F = lambda kap: (lambda x: x / np.sinh(x) - 1)(4 * kap * up)
kstar = float(mp.findroot(lambda k: abs((lambda x: x / mp.sinh(x) - 1)(4 * k * mp.mpc(up))) - 1, 4.8))
out = []
def say(*s): t = ' '.join(str(v) for v in s); print(t); out.append(t)
say(f"ACT run 2: u'(L2) = {up:.6f}, kappa* = {kstar:.6f}")
# quadrature check
qd = max(abs(smear(K) - smear(K, X2, W2)) / abs(smear(K)) for K in (8, 64, 256, 512, 900))
say(f"  quadrature: 20 against 40 panels, worst relative {qd:.1e}")
# B0 against run 1 (mpmath, direct)
mp.mp.dps = 40
def direct(K, N):
    pi = mp.pi; L1m, L2m, cm, dm = mp.mpf(L1), mp.mpf(L2), mp.mpf(c), mp.mpf('1.5')
    xs = [dm * mp.tan(-pi / 2 + (k + mp.mpf(1) / 2) * pi / K) for k in range(K)]
    Cd = lambda x, m, s: s / (pi * ((x - m) ** 2 + s * s))
    sm = lambda x: 2 * lam * (mp.atan((L2m - x) / cm) - mp.atan((L1m - x) / cm))
    Rs = 2 * lam * (mp.atan(L2m / (cm + dm)) - mp.atan(L1m / (cm + dm)))
    Es = mp.fsum(sm(x) for x in xs) / K - Rs
    D = (L2m - L1m) / N; ms = [L1m + (j + mp.mpf(1) / 2) * D for j in range(N)]
    Rr = mp.fsum(2 * pi / N * Cd(m, 0, cm + dm) for m in ms)
    Er = mp.fsum(mp.fsum(2 * pi / N * Cd(x, m, cm) for m in ms) for x in xs) / K - Rr
    return float(Es), float(Er)
b0 = 0.0
for K in (8, 64, 256):
    Es, Er = direct(K, 16)
    b0 = max(b0, abs(smear(K).real - Es) / abs(Es), abs(row(K, 16).real - Er) / abs(Er))
say(f"B0 real parts against the direct errors (N = 16): worst relative {b0:.1e} -> {'not killed' if b0 < 1e-9 else 'KILLED'}")
# B1
Ns = (16, 32, 64, 128); dev = {}
for N in Ns:
    for kap in (1, 2, 4, 8):
        K = kap * N; rho = (row(K, N) - smear(K)) / smear(K)
        dev[(N, kap)] = abs(rho - F(kap)) / (1 + abs(F(kap)))
for kap in (1, 2, 4, 8):
    say(f"  K/N = {kap}: |F| {abs(F(kap)):.4f};  " + '  '.join(f"N={N}: {dev[(N, kap)]:.2e}" for N in Ns))
b1 = all(dev[(128, k)] < dev[(32, k)] and dev[(128, k)] < 0.05 for k in (1, 2, 4, 8))
say(f"B1 -> {'not killed' if b1 else 'KILLED'}")
# B2
kp = {}
for N in Ns:
    K = 2
    while abs((row(K, N) - smear(K)) / smear(K)) < 1: K += 1
    kp[N] = K
say("B2 K_part (|rho| >= 1): " + '  '.join(f"N={N}: {kp[N]} ({kp[N]/N:.4f})" for N in Ns))
dist = [abs(kp[N] / N - kstar) for N in Ns]
b2 = abs(kp[128] / 128 - kstar) / kstar < 0.05 and all(dist[i + 1] < dist[i] for i in range(3))
say(f"   distance from kappa*: {', '.join(f'{x:.4f}' for x in dist)} -> {'not killed' if b2 else 'KILLED'}")
# B3, run 1's measure on real parts
Ks = list(range(2, 1001))
Esm = {K: smear(K).real for K in Ks}
def env(f, K, w=20): return max(abs(f(k)) for k in range(K, K + w) if k in Esm)
kp1 = {}
for N in (16, 32, 64):
    Er = {K: row(K, N).real for K in Ks}
    kp1[N] = next(K for K in Ks if K + 20 <= 1001 and env(lambda k: Er[k] - Esm[k], K) >= env(lambda k: Esm[k], K))
say("B3 run 1's measure: " + '  '.join(f"N={N}: {kp1[N]} ({kp1[N]/N:.3f})" for N in kp1)
    + f" -> {'not killed' if abs(kp1[64]/64 - kstar)/kstar <= 0.15 else 'KILLED'}")
# B4
ex = np.log(kp[128] / kp[64]) / np.log(2)
say(f"B4 local exponent 64 -> 128: {ex:.4f} -> {'not killed' if abs(ex - 1) <= 0.1 else 'KILLED'}")
open('runs/act/act-run2.txt', 'w').write('\n'.join(out) + '\n')
