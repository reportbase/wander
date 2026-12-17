"""Worked out after TRC run 1 (R1599): Var/mean at K = 16 across X, to see where 10^7's kill sits.
Run: python3 -I runs/trc/after1.py OUTDIR"""
import sys, os, numpy as np
D = np.load(os.path.join(sys.argv[1], 'ideals.npy')); p = np.abs(D[:, 3]); w = D[:, 4]
for X in (10**5, 10**6, 3 * 10**6, 10**7, 3 * 10**7, 10**8):
    m = p <= X; n = m.sum(); h = np.bincount(w[m] >> 12, minlength=16)
    print(f'X = {X:.0e}: {n} ideals, Var/mean at K = 16 {h.var() / (n / 16):.3f}')
