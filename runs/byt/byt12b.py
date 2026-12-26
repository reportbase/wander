"""BYT run 12b: n* with and without the storm days (plans/byt-plan.md, run 12b)

The field alone, no cycle run. Run 10's data and treatment at Boulder and Fredericksburg, and the same with run 12's
storm days taken out and the field joined (Boulder 10 and 11 May 2024, Fredericksburg 10 October 2024). n*(1/k), as
run 10 and run 11 work it, over the second half by date: the depth at which the field's mean time between leaves of a
slot re-centred at each leave meets the cycle's time to win back the level below, W(n - 1) k seconds, at one act in 1,
2, 3, 5, 10, 20 and 30 seconds; and its slope a tenth of the rate. <dir> holds obs-<STATION>/2024-mm-[abc].txt, checked
against runs/byt/obs5.sha256.

Usage: python3 -I runs/byt/byt12b.py <dir>
"""
import os, sys, math, numpy as np
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
src = open(os.path.join(here, 'byt12.py')).read().split("def job(a):")[0]
g = {'__file__': os.path.join(here, 'byt12.py')}; exec(compile(src, 'byt12', 'exec'), g)
S, KS, lg, DAY, Jf = g['S'], g['KS'], g['lg'], g['DAY'], g['Jf']
W = lambda n: (1 - Jf(2.0 ** n)) / Jf(2.0 ** n)

def leaves(x, w):  # as runs/byt/byt11.py
    n = 0; p = x[0]; i = 0
    while True:
        L = 4096
        while True:
            seg = x[i + 1:i + 1 + L]; hit = np.nonzero(np.abs(seg - p) > w / 2)[0]
            if hit.size: i = i + 1 + int(hit[0]); p = x[i]; n += 1; break
            if i + 1 + L >= x.size: return n
            L *= 4

def nstar(x):  # as runs/byt/byt11.py
    M = {n: x.size / max(leaves(x, 2.0 ** -n), 1) / DAY for n in range(6, 14)}; ns = np.arange(6, 14)
    lM = np.log([M[n] for n in ns]); out = []
    for k in KS:
        gg = lM - np.log([W(n - 1) * k / DAY for n in ns]); j = max(i for i in range(len(ns)) if gg[i] > 0)
        out.append(float(ns[j] + gg[j] / (gg[j] - gg[j + 1])))
    return out, [x.size / M[n] / DAY for n in ns]

R = {}
for s in ('BOU', 'FRD'):
    N, h, c0, c1 = S[s]
    for name in ('with', 'without'):
        v, nl = nstar(S[(s, name)][h:]); sl = float(np.polyfit(lg, v, 1)[0]); R[(s, name)] = (v, sl)
        print(f"{s} {name:7s} n* " + ', '.join(f"1/{k} {x:.3f}" for k, x in zip(KS, v)) + f"; slope {sl:.3f}; leaves at 6 to 13 "
              + ' '.join(str(int(round(c))) for c in nl))
CYC = {'BOU': 0.763, 'FRD': 0.970}  # run 12, centre cycle without the storm, slope over the half
print('with as run 10:', all(abs(a - b) <= 0.0005 for s, ref in (('BOU', (9.592, 9.310, 9.145, 8.952, 8.733, 8.515, 8.388)), ('FRD', (10.298, 10.090, 9.962, 9.783, 9.540, 9.297, 9.155))) for a, b in zip(R[(s, 'with')][0], ref)))
for s in ('BOU', 'FRD'): print(f"{s}: centre cycle without the storm {CYC[s]:.3f} against n* without it {R[(s, 'without')][1]:.3f}; difference {CYC[s] - R[(s, 'without')][1]:+.3f}")
N1 = R[('BOU', 'without')][1] < 0.806; N2 = abs(CYC['BOU'] - R[('BOU', 'without')][1]) <= 0.15
print(f"N1 {'held' if N1 else 'killed'} N2 {'held' if N2 else 'killed'}")
