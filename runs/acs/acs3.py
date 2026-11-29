# ACS run 3: the row's error against the smear's, end by end. Plan: plans/acs-plan.md (Run 3, planned).
# Run from the repository root: python3 runs/acs/acs3.py
import mpmath as mp
mp.mp.dps = 30
L1, L2, c, d = mp.mpf(-3), mp.mpf(5), mp.mpf(1), mp.mpf(4)
L = L2 - L1; lam = 1 / L
K = 2 * c * d / mp.pi
I = mp.mpc(0, 1)

def r_up(m):  # residue of f = P_d * g at p = m + ic
    p = m + I * c
    return K / ((p - I * d) * (p + I * d) * (2 * I * c))

def Z(m, D):
    p = m + I * c
    return -mp.pi * r_up(m) * (mp.cot(mp.pi * p / D) + I)

def Eread(m, D):
    # the read's own poles at +-id, less their continuum part
    t = mp.mpf(0)
    for sgn in (1, -1):
        p = sgn * I * d
        q = [I * d, -I * d, m + I * c, m - I * c]
        den = mp.mpf(1)
        for z in q:
            if z != p: den *= (p - z)
        r = K / den
        t += -mp.pi * r * (mp.cot(mp.pi * p / D) - (-I if sgn > 0 else I))
    return mp.re(t)

# run 1's closed form, for the check
def Rdelta(m, D):
    ps = [I * d, -I * d, m + I * c, m - I * c]; tot = 0
    for p in ps:
        den = mp.mpf(1)
        for q in ps:
            if q is not p: den *= (p - q)
        tot += -mp.pi * (K / den) * mp.cot(mp.pi * p / D)
    return mp.re(tot)
def Rinf(m): return 2 * (c + d) / (m**2 + (c + d)**2)
def Ep(m, D): return Rdelta(m, D) - Rinf(m)

def S(a, D):  # integral of Z from a up to a + i infinity
    return I * mp.quad(lambda t: Z(a + I * t, D), [0, D, 4 * D, mp.inf])

def Res3i(D):
    return 2 * mp.pi * I * (-mp.pi * K / ((2 * I * d) * (2 * I * c)) * (mp.cot(mp.pi * 4 * I / D) + I))

def ray(e, s, D, side):  # side +1: ray [e, e + Ms]; -1: ray [e - Ms, e]
    M = int(mp.nint(1000 / s)); far = e + side * M * s
    row = s * mp.fsum(Z(e + side * (j + mp.mpf(1) / 2) * s, D) for j in range(M))
    sm = (S(e, D) - S(far, D)) if side > 0 else (S(far, D) - S(e, D))
    sm += Res3i(D)
    return row / sm

def first(e, s, x):
    p = e + I * c
    rr = -2 * p / (p**2 + d**2)
    return (x / mp.sin(x)) * (1 + I * rr * (s / 2) * (mp.cot(x) - 1 / x))

out = []
def say(*a):
    t = ' '.join(str(v) for v in a); print(t, flush=True); out.append(t)

# G0
w = 0
for D in [mp.mpf('0.3'), mp.mpf('0.7'), mp.mpf('1.9')]:
    for m in [mp.mpf(-2), mp.mpf('0.4'), mp.mpf('4.6')]:
        w = max(w, abs(2 * mp.re(Z(m, D)) + Eread(m, D) - Ep(m, D)))
say('G0: 2 Re Z + E_read against E_point, worst', mp.nstr(w, 3), '->', 'not killed' if w < mp.mpf('1e-25') else 'KILLED')

xs = [mp.mpf(v) for v in ['0.2','0.4','0.6','0.8','1.0','1.2','1.4','1.6','1.8','2.0','2.2','2.3','2.4','2.45','2.5','2.55','2.6','2.7']]
dev = {}; f1 = {0.125: 0, 0.25: 0}; f2 = {0.125: 0, 0.25: 0}
for s in [mp.mpf('0.125'), mp.mpf('0.25')]:
    sk = float(s)
    say(f'ends, s = {sk}')
    grid = xs + ([mp.mpf('2.9')] if sk == 0.125 else [])
    for x in grid:
        D = mp.pi * s / x
        for name, e, side in (('left', L1, 1), ('right', L2, -1)):
            rho = ray(e, s, D, side)
            dv = abs(rho / (x / mp.sin(x)) - 1)
            d2 = abs(rho / first(e, s, x) - 1)
            if x <= 2.7: f1[sk] = max(f1[sk], dv); dev[(sk, name, float(x))] = dv
            f2[sk] = max(f2[sk], d2)
            say(f'  x={mp.nstr(x,3):>4} {name:>5}  rho={mp.nstr(rho,6):>28}  dev from x/sin x {mp.nstr(dv,3):>9}  from first order {mp.nstr(d2,3):>9}')
say('F1: worst deviation from x/sin x, s=0.125:', mp.nstr(f1[0.125], 3), ' s=0.25:', mp.nstr(f1[0.25], 3), '->',
    'not killed' if f1[0.125] <= 0.05 and f1[0.25] <= 0.10 else 'KILLED')
say('F2: worst from first order, s=0.125 (to 2.9):', mp.nstr(f2[0.125], 3), ' s=0.25:', mp.nstr(f2[0.25], 3), '->',
    'not killed' if f2[0.125] <= 0.01 and f2[0.25] <= 0.03 else 'KILLED')
worst3 = 0; n3 = 0
for (sk, name, x), dv in dev.items():
    if sk == 0.125 and dv > 0.005:
        q = dev[(0.25, name, x)] / dv; n3 += 1; worst3 = max(worst3, abs(q / 2 - 1))
        say(f'  F3 {name} x={x}: ratio of deviations {mp.nstr(q,4)}')
say('F3:', n3, 'points; worst |q/2 - 1|', mp.nstr(worst3, 3), '->', 'not killed' if worst3 <= 0.2 else 'KILLED')

# F4: the whole segment from its two ends
worst4 = 0
for N, x in [(64, mp.mpf('2.5')), (64, mp.mpf('2.7')), (32, mp.mpf('2.5'))]:
    s = L / N; D = mp.pi * s / x
    mids = [L1 + (j + mp.mpf(1) / 2) * s for j in range(N)]
    Erow = mp.fsum(Ep(m, D) for m in mids) / N
    nsub = int(mp.ceil(L / D * 6)) + 1
    Esm = lam * mp.quad(lambda m: Ep(m, D), [L1 + L * k / nsub for k in range(nsub + 1)])
    Aa, Ab, Rm = S(L1, D), -S(L2, D), Res3i(D)
    readsm = lam * mp.quad(lambda m: Eread(m, D), [L1, L2])
    readrow = mp.fsum(Eread(m, D) for m in mids) / N
    smear_dec = lam * 2 * mp.re(Aa + Ab + Rm) + readsm
    row_pred = lam * 2 * mp.re(first(L1, s, x) * Aa + first(L2, s, x) * Ab + Rm) + readrow
    act, pred, law = Erow / Esm, row_pred / Esm, x / mp.sin(x)
    miss_law, miss_pred = abs(law / act - 1), abs(pred / act - 1)
    worst4 = max(worst4, miss_pred / miss_law)
    say(f'F4 N={N} x={mp.nstr(x,3)}: actual {mp.nstr(act,6)}  from ends {mp.nstr(pred,6)}  x/sin x {mp.nstr(law,6)}'
        f'  (decomposed smear off {mp.nstr(abs(smear_dec/Esm-1),3)})  miss {mp.nstr(miss_pred,3)} against {mp.nstr(miss_law,3)}')
say('F4: worst miss over x/sin x miss', mp.nstr(worst4, 3), '->', 'not killed' if worst4 <= 0.2 else 'KILLED')
open('runs/acs/acs-run3.txt', 'w').write('\n'.join(out) + '\n')
