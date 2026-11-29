# ACS run 2: E2 again (run 1b's refining loop stepped past its own bracket by rounding; found nothing). Same prediction.
import mpmath as mp
exec(open('runs/acs/acs.py').read().split('# E0')[0])
mp.mp.dps = 40
N = 64; s = L / N
pred = mp.findroot(lambda x: x / mp.sin(x) - 2, 1.9) / mp.pi
ks = [mp.mpf(k) / 1000 for k in range(560, 651, 5)]
found = None; lines = []
for k in ks:
    D = s / k; er, es = Erow(N, D), Esmear(D); g = abs(er - es) / abs(es)
    lines.append(f'  s/Delta={mp.nstr(k,4)}  |E_row-E_smear|/|E_smear| = {mp.nstr(g,6)}')
    if g >= 1 and found is None: found = k
ok = found is not None and abs(found / pred - 1) <= 0.03
lines.append(f"E2': first s/Delta parting {mp.nstr(found,4)}  predicted {mp.nstr(pred,5)}  off {mp.nstr(abs(found/pred-1),3)} -> {'not killed' if ok else 'KILLED'}")
t = '\n'.join(lines); print(t); open('runs/acs/acs-run2.txt', 'w').write(t + '\n')
