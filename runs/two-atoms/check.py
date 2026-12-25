"""Two copper atoms on the face of a copper crystal: how much do their hops lean toward each other?
(plans/two-atoms.md). The pull between them is the fit Knorr and others (2002) give to what they measured on Cu(111):
E(r) = -A E0 (2 sin d/pi)^2 sin(2qr + 2d) / ((qr)^2 + (qc)^2), A = 0.13, d = pi/2, q = 0.20 per angstrom, c = 10 angstrom.
Put in here: E0 = 0.40 eV, how far the surface electrons' band lies under the Fermi level, and a = 2.55 angstrom, both
textbook figures for copper, not from the paper; and that a change of energy tells half on the hop out and half on the
hop back. That the hop out over the hop back is exp(-change/kT) is not put in: it holds at any one heat."""
import math
import numpy as np
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import spsolve
k, a, E0 = 0.08617, 2.55, 400.0                              # meV per kelvin, angstrom, meV
def E(r): return -0.13 * E0 * (2 / math.pi) ** 2 * np.sin(2 * .2 * r + math.pi) / ((.2 * r) ** 2 + 4)
r = np.arange(5, 70, .01); e = E(r)
lo = [i for i in range(1, len(r) - 1) if e[i] < e[i - 1] and e[i] < e[i + 1]]
hi = [i for i in range(1, len(r) - 1) if e[i] > e[i - 1] and e[i] > e[i + 1]]
print('1. The pull: wells at', ', '.join(f'{r[i]:.0f} A ({e[i]:.2f} meV)' for i in lo[:4]))
print('             crests at', ', '.join(f'{r[i]:.0f} A ({e[i]:.2f} meV)' for i in hi[:4]))
print('2. Two atoms in line: the share of hops, in or out, that go in toward the other')
print('   apart, in hops:  ' + ' '.join(f'{n:5d}' for n in range(3, 16)))
for T in (10, 13.5, 16):
    s = [1 / (1 + math.exp((E(a * (n - 1)) - E(a * (n + 1))) / (2 * k * T))) for n in range(3, 16)]
    print(f'   at {T:4} kelvin:   ' + ' '.join(f'{x:5.2f}' for x in s))
print('3. On the whole face, from the first well: hops of the pair before they are 25 A apart, against two with no pull')
def leave(T, far, near=0.0):
    L = int(far / a / .866) + 2; at = {}
    pos = lambda i, j: a * math.hypot(i + j / 2, j * math.sqrt(3) / 2)
    for i in range(-2 * L, 2 * L + 1):
        for j in range(-L, L + 1):
            if a * 1.01 < pos(i, j) < far: at[i, j] = len(at)          # they do not join: no hop to touching
    n = len(at); M = lil_matrix((n, n)); b = np.ones(n)
    for (i, j), p in at.items():
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, -1), (-1, 1)):
            q = pos(i + di, j + dj)
            if q <= a * 1.01: continue
            rate = math.exp(-(E(q) - E(pos(i, j))) / (2 * k * T)) / 6 if T else 1 / 6
            M[p, p] += rate
            if (i + di, j + dj) in at: M[p, at[i + di, j + dj]] -= rate
    t = spsolve(M.tocsr(), b)
    return t[at[5, 0]]
free = leave(0, 25)
print(f'   no pull: {free:.0f} hops;', '; '.join(f'{T} kelvin: {leave(T, 25):.0f} ({leave(T, 25) / free:.1f} times)' for T in (16, 13.5, 10, 7, 5)))
