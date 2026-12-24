"""SCR scored: rings.py's numbers beside what was seen (answers.md). Run: python3 -I runs/scr/score.py"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rings import RINGS, keeps, closes
CLOSED = {'A': (.993, 1.158), 'B': (1.03, 1.251), 'C': (1.228, 1.32), 'D': (.999, 1.254), 'G': (1.47, 1.5), 'H': (1.45, 1.47), 'I': (1.12, 1.135)}
SEEN = {'A': {.758: .70, .993: .57}, 'B': {.762: .87, 1.03: .70}, 'C': {.758: 1.14, 1.061: .83, 1.228: .535}, 'D': {.757: 1.65, .999: 1.24, 1.169: .87},
 'F': {.25: 6.55, .5: 5.53, .8: 3.92, 1.0: 2.64, 1.1: 1.92}, 'G': {1.4: 1.68, 1.47: .76, 1.5: .5}, 'H': {1.35: 3.3, 1.45: 1.17, 1.48: .51},
 'I': {.92: 2.14, 1.01: 1.60, 1.12: .68}, 'J': {.4: 3.1}}
def long(k, t, i): d = keeps(k, t); return d[i]*math.sqrt(1+1/6/d[1]**2)
def shut(k, i):                          # the same closing with the end moved out for a short ring
    lo, hi = .1, .99999
    for _ in range(50): m = (lo+hi)/2; lo, hi = (m, hi) if long(k, m, i) >= .5 else (lo, m)
    return lo
def off(u, a, b): return 1.0 if a <= u <= b else (u/b if u > b else a/u)
print('P1, 1 - t where the band closes: seen between; worked, times off; with the short-ring end, times off')
n = g = 0
for k, (a, b) in CLOSED.items():
    T = RINGS[k][4]; lo, hi = 1-b/T, 1-a/T; u, v = 1-closes(k), 1-shut(k, 0); n += off(u, lo, hi) <= 1.5; g += off(v, lo, hi) <= 1.5
    print(f'  {k}: {lo:.3f} to {hi:.3f}; {u:.3f}, {off(u, lo, hi):.2f}; {v:.3f}, {off(v, lo, hi):.2f}')
print(f'  within 1.5: {n} of {len(CLOSED)}; with the short-ring end {g}')
print('P2, how far the count stands from the flux when it first moves: seen; worked d*, ends dc; with the short-ring end d*, dc')
for k, s in SEEN.items():
    for T, x in s.items():
        t = T/RINGS[k][4]; d, c = keeps(k, t)[:2]; print(f'  {k} {T}: {x}; {d:.2f}, {c:.2f}; {long(k, t, 0) if d else 0:.2f}, {long(k, t, 1):.2f}')
low = {k: next(iter(s.items())) for k, s in SEEN.items()}
for i, w in ((0, 'd*'), (1, 'dc')):
    h = [k for k, (T, x) in low.items() if abs(keeps(k, T/RINGS[k][4])[i]/x-1) <= .3]; print(f'  coldest value within 30% by {w}: {len(h)} of {len(low)}', h)
print('P4, ring F swept at 0.6 and at 9.6 Hz, d* at 1.0 and 1.1 K:', [round(keeps('F', T/1.25, w)[0], 3) for T in (1.0, 1.1) for w in (.1, .1/16)])
