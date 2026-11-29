# ACT run 3 (plans/act-plan.md): the parting constant predicted across six geometries.
# Run from the repository's root: python3 runs/act/act3.py
import numpy as np, mpmath as mp
G = {'G1': (-3, 5, 1, 1.5), 'G2': (-3, 5, 2, 1.5), 'G3': (-3, 5, 1, 4),
     'G4': (-1, 3, 0.5, 1), 'G5': (-10, 2, 1, 1.5), 'G6': (0, 20, 1, 1)}
KSTAR = {'G1': 4.8072, 'G2': 6.6406, 'G3': 2.5319, 'G4': 5.1005, 'G5': 11.1187, 'G6': 38.3257}
out = []
def say(*s): t = ' '.join(str(v) for v in s); print(t); out.append(t)
def gl(L1, L2, panels, n=200):
    x, w = np.polynomial.legendre.leggauss(n); e = np.linspace(L1, L2, panels + 1)
    xs = np.concatenate([e[p] + (e[p+1]-e[p])/2*(x+1) for p in range(panels)])
    ws = np.concatenate([(e[p+1]-e[p])/2*w for p in range(panels)])
    return xs, ws
allok = {'C0': True, 'C1': True, 'C2': True}
kp256 = {}
for g, (L1, L2, c, d) in G.items():
    L = L2 - L1; lam = 1 / L
    def abar(m):
        z = m + 1j * c; return np.conj(-(z - 1j * d) / (z + 1j * d))
    def Ec(m, M, K):
        a = abar(m); eps = (-1) ** (K + 1)
        return M * (1 + a) ** 2 * eps * a ** (K - 1) / (1 - eps * a ** K) / d
    X, W = gl(L1, L2, 40); X2, W2 = gl(L1, L2, 80)
    smear = lambda K: np.sum(W * lam * Ec(X, 1.0, K))
    def row(K, N):
        ms = L1 + (np.arange(N) + 0.5) * L / N; return np.sum(Ec(ms, 1.0 / N, K))
    e = L2 if abs(L2) >= abs(L1) else L1
    z = e + 1j * c; up = np.conj(2j * d / (z * z + d * d))
    F = lambda kap: (lambda x: x / np.sinh(x) - 1)(kap * L * up / 2)
    ks = float(mp.findroot(lambda k: abs((lambda x: x / mp.sinh(x) - 1)(k * L * mp.mpc(up) / 2)) - 1, KSTAR[g]))
    Kmax = int(1.2 * ks * 256) + 2
    q = abs(smear(Kmax) - np.sum(W2 * lam * Ec(X2, 1.0, Kmax))) / abs(smear(Kmax))
    if not q < 1e-9: allok['C0'] = False
    kp = {}
    for N in (64, 128, 256):
        K = 2
        while abs((row(K, N) - smear(K)) / smear(K)) < 1: K += 1
        kp[N] = K
    dist = [abs(kp[N] / N - ks) / ks for N in (64, 128, 256)]
    c1 = dist[2] <= 0.03 and dist[2] < dist[0]
    devs = []
    for kap in (ks / 2, ks):
        K = int(round(kap * 256)); rho = (row(K, 256) - smear(K)) / smear(K)
        devs.append(abs(rho - F(K / 256)) / (1 + abs(F(K / 256))))
    c2 = max(devs) < 0.05
    allok['C1'] &= c1; allok['C2'] &= c2
    kp256[g] = kp[256] / 256
    say(f"{g} [{L1},{L2}] c {c} d {d}: kappa* {ks:.4f} (predicted {KSTAR[g]}); quad {q:.1e}; K_part/N "
        + ', '.join(f"N={N}: {kp[N]} ({kp[N]/N:.4f})" for N in kp)
        + f"; off {', '.join(f'{x*100:.2f}%' for x in dist)}; law dev {devs[0]:.2e}, {devs[1]:.2e}")
say(f"C0 quadrature -> {'not killed' if allok['C0'] else 'KILLED'}")
say(f"C1 constant within 3% at N=256 and shrinking -> {'not killed' if allok['C1'] else 'KILLED'}")
say(f"C2 law within 0.05 at N=256 -> {'not killed' if allok['C2'] else 'KILLED'}")
order = sorted(kp256, key=kp256.get); want = ['G3', 'G1', 'G4', 'G2', 'G5', 'G6']
say(f"C3 order {order} -> {'not killed' if order == want else 'KILLED'}")
open('runs/act/act-run3.txt', 'w').write('\n'.join(out) + '\n')
