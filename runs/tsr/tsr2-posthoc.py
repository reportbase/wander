"""TSR run 2, post hoc (after the kills; not a prediction): is the optimum a family? Horodecki's bound needs only that
u = (b + b')/|b + b'| and u' = (b - b')/|b - b'| span Bob's top singular plane, at any turn psi within it; the slopes
then vary with psi. Checks the found optima of T4's kind for that, and reads psi. Run: python3 runs/tsr/tsr2-posthoc.py"""
import numpy as np
exec(open('runs/tsr/tsr2.py').read().split('# ---- T1')[0])
rng = np.random.default_rng(7)
rows, inplane, sumsq, psis = [], 0, 0, []
for k in range(40):
    rank = 1 + k % 4
    G = rng.normal(size=(4, rank)) + 1j * rng.normal(size=(4, rank))
    rho = G @ G.conj().T; rho /= np.trace(rho)
    T = corr(rho)
    U, sv, Vt = np.linalg.svd(T)
    best, sols = optimize(T, 20)
    S, (a, a2, b, b2) = max(sols, key=lambda z: z[0])
    u = (b + b2) / np.linalg.norm(b + b2); w = (b - b2) / np.linalg.norm(b - b2)
    v3 = Vt[2]
    inplane += abs(u @ v3) < 1e-5 and abs(w @ v3) < 1e-5
    sumsq += abs(np.linalg.norm(T @ u) ** 2 + np.linalg.norm(T @ w) ** 2 - sv[0] ** 2 - sv[1] ** 2) < 1e-6
    psis.append(np.degrees(np.arctan2(abs(u @ Vt[1]), abs(u @ Vt[0]))))
print(f'40 states: u, u\' in Bob\'s top singular plane: {inplane}/40; |Tu|^2 + |Tu\'|^2 = t1^2 + t2^2: {sumsq}/40')
print('psi of u from v1 (degrees, the writer\'s chart):', [round(p, 1) for p in psis])
