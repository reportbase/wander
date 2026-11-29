# ACT run 1 (plans/act-plan.md): a smeared segment and a row of N masses, read at K equal-heat places.
# Run from the repository's root: python3 runs/act/act.py
import mpmath as mp
mp.mp.dps = 80
L1, L2, c, d = mp.mpf(-3), mp.mpf(5), mp.mpf(1), mp.mpf('1.5')
lam = 1 / (L2 - L1)
pi = mp.pi
def places(K): return [d * mp.tan(-pi / 2 + (k + mp.mpf(1) / 2) * pi / K) for k in range(K)]
def Cd(x, m, s): return s / (pi * ((x - m) ** 2 + s * s))
def smear(x): return 2 * lam * (mp.atan((L2 - x) / c) - mp.atan((L1 - x) / c))
Rs = 2 * lam * (mp.atan(L2 / (c + d)) - mp.atan(L1 / (c + d)))
def rowmasses(N):
    D = (L2 - L1) / N; return [L1 + (j + mp.mpf(1) / 2) * D for j in range(N)], 1 / mp.mpf(N)
def a_of(m):
    z0 = m + 1j * c; return -(z0 - 1j * d) / (z0 + 1j * d)
def Eclosed(m, M, K):   # GAR's closed form, the point mass's pull 2*pi*M*C(x; m, c)
    a = mp.conj(a_of(m)); eps = (-1) ** (K + 1)
    return 2 * pi * M * mp.re((1 + a) ** 2 * eps * a ** (K - 1) / (1 - eps * a ** K)) / (2 * pi * d)
Ks = list(range(2, 601))
Esm = {}
for K in Ks:
    xs = places(K); Esm[K] = mp.fsum(smear(x) for x in xs) / K - Rs
res = {}
A1worst = mp.mpf(0)
for N in (4, 8, 16):
    ms, M = rowmasses(N)
    Rr = mp.fsum(2 * pi * M * Cd(m, 0, c + d) for m in ms)
    E = {}
    for K in Ks:
        xs = places(K)
        E[K] = mp.fsum(mp.fsum(2 * pi * M * Cd(x, m, c) for m in ms) for x in xs) / K - Rr
        if K % 50 == 0 or K < 12:
            cl = mp.fsum(Eclosed(m, M, K) for m in ms)
            A1worst = max(A1worst, abs(cl - E[K]))
    res[N] = E
def env(f, K, w=20): return max(abs(f(k)) for k in range(K, K + w) if k in Ks)
def slope(f, k0=300, k1=580):
    return (mp.log(env(f, k1)) - mp.log(env(f, k0))) / (k1 - k0)
ae = abs(a_of(L2)); out = []
def say(*s): t = ' '.join(str(v) for v in s); print(t); out.append(t)
say(f'ACT run 1: segment [{L1}, {L2}], c {c}, d {d}; |a| at far end x=5: {mp.nstr(ae, 8)}, at x=-3: {mp.nstr(abs(a_of(L1)), 8)}')
say(f'A1 worst |closed - direct| {mp.nstr(A1worst, 3)} -> {"not killed" if A1worst < mp.mpf(10)**-60 else "KILLED"}')
s2 = slope(lambda k: k * Esm[k]); r2 = s2 / mp.log(ae)
say(f'A2 smear: slope of ln(K|E|) {mp.nstr(s2, 8)} vs ln|a_e| {mp.nstr(mp.log(ae), 8)}, ratio {mp.nstr(r2, 6)} -> {"not killed" if abs(r2-1) <= 0.02 else "KILLED"}')
s2b = slope(lambda k: Esm[k]); say(f'   (without the K: slope {mp.nstr(s2b, 8)}, ratio {mp.nstr(s2b/mp.log(ae), 6)})')
ms4, _ = rowmasses(4); a4 = abs(a_of(ms4[-1]))
s3 = slope(lambda k: res[4][k]); r3 = s3 / mp.log(a4)
say(f'A3 row N=4: slope {mp.nstr(s3, 8)} vs ln|a_N| {mp.nstr(mp.log(a4), 8)} (x={mp.nstr(ms4[-1],4)}), ratio {mp.nstr(r3, 6)} -> {"not killed" if abs(r3-1) <= 0.02 else "KILLED"}')
kpart = {}
A4 = True
for N in (4, 8, 16):
    E = res[N]
    bad = [K for K in Ks if K <= N and K + 20 <= 601 and env(lambda k: E[k] - Esm[k], K) > mp.mpf('0.1') * env(lambda k: Esm[k], K)]
    if bad: A4 = False
    kp = next((K for K in Ks if K + 20 <= 601 and env(lambda k: E[k] - Esm[k], K) >= env(lambda k: Esm[k], K)), None)
    kpart[N] = kp
    msN, _ = rowmasses(N)
    say(f'  N={N}: |a| of last mass {mp.nstr(abs(a_of(msN[-1])), 8)}; K <= N failing A4: {bad}; K_part {kp}')
    for K in (2, 4, 8, 16, 32, 64, 128, 256, 512):
        say(f'     K={K:3d}  E_smear {mp.nstr(Esm[K], 6):>14}  E_row {mp.nstr(E[K], 6):>14}')
say(f'A4 -> {"not killed" if A4 else "KILLED"}')
q = (kpart[16] / kpart[4]) if kpart[4] and kpart[16] else None
say(f'A5 K_part(16)/K_part(4) = {q} -> {"not killed" if q and 2.5 <= q <= 8 else "KILLED"}')
open('runs/act/act-run1.txt', 'w').write('\n'.join(out) + '\n')
