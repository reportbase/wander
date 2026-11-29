# ACS run 1: ACT on evenly spaced stations, and Dampney's window. Plan: plans/acs-plan.md.
# Run from the repository root: python3 runs/acs/acs.py
import mpmath as mp
mp.mp.dps = 60
L1, L2, c, d = mp.mpf(-3), mp.mpf(5), mp.mpf(1), mp.mpf(4)
L = L2 - L1
lam = 1 / L

def poles(m):
    ps = [mp.mpc(0, d), mp.mpc(0, -d), mp.mpc(m, c), mp.mpc(m, -c)]
    K = 2 * c * d / mp.pi
    out = []
    for p in ps:
        den = mp.mpf(1)
        for q in ps:
            if q is not p:
                den *= (p - q)
        out.append((p, K / den))
    return out

def f(x, m):  # P_d(x) * g(x), unit point mass at (m, -c)
    return d / (mp.pi * (x**2 + d**2)) * 2 * c / ((x - m)**2 + c**2)

def Rdelta(m, D):  # Delta * sum_j f(j Delta), exact
    return mp.re(sum(-mp.pi * r * mp.cot(mp.pi * p / D) for p, r in poles(m)))

def Rinf(m):
    return 2 * (c + d) / (m**2 + (c + d)**2)

def Ep(m, D):
    return Rdelta(m, D) - Rinf(m)

def Erow(N, D):
    s = L / N
    return sum(Ep(L1 + (j + mp.mpf(1) / 2) * s, D) for j in range(N)) / N

def Esmear(D):
    nsub = int(mp.ceil(L / D * 6)) + 1
    pts = [L1 + L * k / nsub for k in range(nsub + 1)]
    return lam * mp.quad(lambda m: Ep(m, D), pts)

out = []
def say(*a):
    t = ' '.join(str(x) for x in a); print(t, flush=True); out.append(t)

# E0
say('E0: cot closed form against the direct station sum')
worst = 0
for D in [mp.mpf('0.3'), mp.mpf('0.7'), mp.mpf('1.9')]:
    for m in [mp.mpf(-2), mp.mpf('0.4'), mp.mpf('4.6')]:
        direct = D * mp.nsum(lambda j: f(j * D, m), [-mp.inf, mp.inf])
        e = abs(direct - Rdelta(m, D)); worst = max(worst, e)
say('  worst |difference| =', mp.nstr(worst, 3), '->', 'not killed' if worst < mp.mpf('1e-25') else 'KILLED')

def F(x): return x / mp.sin(x)

xs = [mp.mpf(v) for v in ['0.2','0.4','0.6','0.8','1.0','1.2','1.4','1.6','1.8','2.0','2.2','2.5']]
res = {}
for N in [64, 32]:
    s = L / N
    say(f'E1/E3: N = {N}, s = {mp.nstr(s,4)}')
    worstN = 0; rows = []
    for x in xs:
        D = mp.pi * s / x
        er, es = Erow(N, D), Esmear(D)
        ratio = er / es
        dev = abs(ratio / F(x) - 1); worstN = max(worstN, dev)
        rows.append(ratio)
        say(f'  x={mp.nstr(x,3):>4}  Delta={mp.nstr(D,5):>8}  E_smear={mp.nstr(es,5):>12}  ratio={mp.nstr(ratio,7):>10}  x/sin x={mp.nstr(F(x),7):>10}  dev={mp.nstr(dev,3)}')
    res[N] = rows
    say(f'  worst deviation from x/sin x: {mp.nstr(worstN,3)} ->', 'not killed' if worstN <= 0.05 else 'KILLED')
dev3 = max(abs(a / b - 1) for a, b in zip(res[32], res[64]))
say('E3: N = 32 against N = 64, worst', mp.nstr(dev3, 3), '->', 'not killed' if dev3 <= 0.05 else 'KILLED')

# E2: first s/Delta where |E_row - E_smear| >= |E_smear|
N = 64; s = L / N; found = None
k = mp.mpf('0.40')
while k <= mp.mpf('0.80'):
    D = s / k
    er, es = Erow(N, D), Esmear(D)
    if abs(er - es) >= abs(es):
        found = k; break
    k += mp.mpf('0.0025')
pred = mp.findroot(lambda x: x / mp.sin(x) - 2, 1.9) / mp.pi
say('E2: first s/Delta parting', mp.nstr(found, 5), ' predicted', mp.nstr(pred, 5), ' off', mp.nstr(abs(found / pred - 1), 3),
    '->', 'not killed' if found is not None and abs(found / pred - 1) <= 0.03 else 'KILLED')

# E4
D = s
r4 = Erow(N, D) / Esmear(D)
say('E4: at s/Delta = 1, |E_row/E_smear| =', mp.nstr(abs(r4), 5), '->', 'not killed' if abs(r4) > 20 else 'KILLED')

# D1: periodic row, spacing 1, depth u
say('D1: half-ripple / mean against 1/sinh(2 pi u)')
w1 = 0
for u in [mp.mpf('0.5'), mp.mpf(1), mp.mpf('2.5'), mp.mpf(6)]:
    g = lambda x: mp.nsum(lambda n: 2 * u / ((x - n)**2 + u**2), [-mp.inf, mp.inf])
    top, mid = g(mp.mpf(0)), g(mp.mpf('0.5'))
    mean = 2 * mp.pi
    hr = (top - mid) / 2 / mean
    e = abs(hr - 1 / mp.sinh(2 * mp.pi * u)); w1 = max(w1, e)
    say(f'  u={mp.nstr(u,3)}  half-ripple {mp.nstr(hr,8)}  1/sinh {mp.nstr(1/mp.sinh(2*mp.pi*u),8)}')
say('  worst', mp.nstr(w1, 3), '->', 'not killed' if w1 < mp.mpf('1e-25') else 'KILLED')

# D2: circulant condition number
say('D2: condition number of 64 sources under 64 stations (periodic) against cosh(pi u)')
Nn = 64; w2 = 0
for u in [mp.mpf('0.5'), mp.mpf(1), mp.mpf('2.5'), mp.mpf(6)]:
    P = Nn  # period in station spacings
    a = 2 * mp.pi * u / P
    Kp = lambda x: (1 / mp.mpf(P)) * mp.sinh(a) / (mp.cosh(a) - mp.cos(2 * mp.pi * x / P))
    row = [Kp(l) for l in range(Nn)]
    lams = [abs(sum(row[l] * mp.expjpi(-2 * q * l / mp.mpf(Nn)) for l in range(Nn))) for q in range(Nn)]
    cond = max(lams) / min(lams)
    e = abs(cond / mp.cosh(mp.pi * u) - 1); w2 = max(w2, e)
    say(f'  u={mp.nstr(u,3)}  cond {mp.nstr(cond,10)}  cosh(pi u) {mp.nstr(mp.cosh(mp.pi*u),10)}  ripple*cond^2 {mp.nstr(cond**2/mp.sinh(2*mp.pi*u),8)}')
say('  worst relative', mp.nstr(w2, 3), '->', 'not killed' if w2 < mp.mpf('1e-20') else 'KILLED')

# D3
rip25 = 1 / mp.sinh(2 * mp.pi * mp.mpf('2.5'))
u3 = mp.findroot(lambda u: 1 / mp.sinh(2 * mp.pi * u) - mp.mpf('1e-3'), 1.2)
c6 = mp.cosh(6 * mp.pi)
ok = rip25 < 1e-6 and u3 < 1.3 and 1e7 < c6 < 1e9
say('D3: ripple at u=2.5', mp.nstr(rip25, 4), '; 1e-3 ripple at u =', mp.nstr(u3, 4), '; cond at u=6', mp.nstr(c6, 4),
    '->', 'not killed' if ok else 'KILLED')

open('runs/acs/acs-run1.txt', 'w').write('\n'.join(out) + '\n')
