# ACS run 1, second half (run 1 timed out after E1/E3): E2, E4, D1-D3, then one marked post-hoc check.
import sys; sys.argv = ['x']
import mpmath as mp
exec(open('runs/acs/acs.py').read().split('# E0')[0])
mp.mp.dps = 40
out = []
def say(*a):
    t = ' '.join(str(x) for x in a); print(t, flush=True); out.append(t)
N = 64; s = L / N
def gap(k):
    D = s / k; er, es = Erow(N, D), Esmear(D); return abs(er - es) / abs(es)
prev = None; k = mp.mpf('0.40'); found = None
while k <= mp.mpf('0.80'):
    if gap(k) >= 1:
        lo = k - mp.mpf('0.01'); kk = lo
        while kk <= k:
            if gap(kk) >= 1: found = kk; break
            kk += mp.mpf('0.0025')
        break
    k += mp.mpf('0.01')
pred = mp.findroot(lambda x: x / mp.sin(x) - 2, 1.9) / mp.pi
ok = found is not None and abs(found / pred - 1) <= 0.03
say('E2: first s/Delta parting', mp.nstr(found, 5) if found else None, ' predicted', mp.nstr(pred, 5),
    (' off ' + mp.nstr(abs(found / pred - 1), 3)) if found else '', '->', 'not killed' if ok else 'KILLED')
r4 = Erow(N, s) / Esmear(s)
say('E4: at s/Delta = 1, |E_row/E_smear| =', mp.nstr(abs(r4), 5), '->', 'not killed' if abs(r4) > 20 else 'KILLED')
say('D1: half-ripple / mean against 1/sinh(2 pi u)')
w1 = 0
for u in [mp.mpf('0.5'), mp.mpf(1), mp.mpf('2.5'), mp.mpf(6)]:
    g = lambda x: mp.nsum(lambda n: 2 * u / ((x - n)**2 + u**2), [-mp.inf, mp.inf])
    hr = (g(mp.mpf(0)) - g(mp.mpf('0.5'))) / 2 / (2 * mp.pi)
    w1 = max(w1, abs(hr - 1 / mp.sinh(2 * mp.pi * u)))
    say(f'  u={mp.nstr(u,3)}  half-ripple {mp.nstr(hr,8)}  1/sinh {mp.nstr(1/mp.sinh(2*mp.pi*u),8)}')
say('  worst', mp.nstr(w1, 3), '->', 'not killed' if w1 < mp.mpf('1e-25') else 'KILLED')
say('D2: condition number, 64 sources under 64 stations (periodic), against cosh(pi u)')
w2 = 0
for u in [mp.mpf('0.5'), mp.mpf(1), mp.mpf('2.5'), mp.mpf(6)]:
    P = 64; a = 2 * mp.pi * u / P
    row = [(1 / mp.mpf(P)) * mp.sinh(a) / (mp.cosh(a) - mp.cos(2 * mp.pi * l / P)) for l in range(64)]
    lams = [abs(sum(row[l] * mp.expjpi(-2 * q * l / mp.mpf(64)) for l in range(64))) for q in range(64)]
    cond = max(lams) / min(lams); w2 = max(w2, abs(cond / mp.cosh(mp.pi * u) - 1))
    say(f'  u={mp.nstr(u,3)}  cond {mp.nstr(cond,10)}  cosh(pi u) {mp.nstr(mp.cosh(mp.pi*u),10)}  ripple*cond^2 {mp.nstr(cond**2/mp.sinh(2*mp.pi*u),8)}')
say('  worst relative', mp.nstr(w2, 3), '->', 'not killed' if w2 < mp.mpf('1e-20') else 'KILLED')
rip25 = 1 / mp.sinh(5 * mp.pi)
u3 = mp.findroot(lambda u: 1 / mp.sinh(2 * mp.pi * u) - mp.mpf('1e-3'), 1.2)
c6 = mp.cosh(6 * mp.pi)
say('D3: ripple at u=2.5', mp.nstr(rip25, 4), '; 1e-3 at u =', mp.nstr(u3, 4), '; cond at u=6', mp.nstr(c6, 4),
    '->', 'not killed' if (rip25 < 1e-6 and u3 < 1.3 and 1e7 < c6 < 1e9) else 'KILLED')
say('POST HOC (not a prediction): N=64 near x=2.5, and E_smear against its trend')
for xv in ['2.3', '2.4', '2.45', '2.5', '2.55', '2.6', '2.7']:
    x = mp.mpf(xv); D = mp.pi * s / x; er, es = Erow(N, D), Esmear(D)
    say(f'  x={xv}  E_smear={mp.nstr(es,5)}  E_smear*e^(2pi c/D)={mp.nstr(es*mp.e**(2*mp.pi*c/D),5)}  dev={mp.nstr(abs(er/es/(x/mp.sin(x))-1),3)}')
open('runs/acs/acs-run1b.txt', 'w').write('\n'.join(out) + '\n')
