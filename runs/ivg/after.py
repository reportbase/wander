#!/usr/bin/env python3
"""IVG, after the run: why two things read together were told better than G4 said (plans/ivg-plan.md, "Run 1").

G4's number took the two things' misses to have nothing to do with each other. Here: how far they agree, and the same with
each thing on a road of its own.   python3 -I runs/ivg/after.py > runs/ivg/after.txt
"""
import math, random, os, sys
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ivg import follow, PI
wrap = lambda z: (z + PI / 2) % PI - PI / 2

def one(job):
    sp, seed, own = job; r = random.Random(77 + 1000 * seed + int(sp * 100)); n = 20000
    def gap():
        while True:
            g = .1 * math.exp(sp * r.gauss(0, 1) - sp * sp / 2)
            if g <= 1.5: return g
    g0 = np.array([gap() for _ in range(n)]); g1 = np.array([gap() for _ in range(n)]) if own else g0
    miss, W = [], []
    for g in (g0, g1):
        th = r.uniform(0, PI) + np.cumsum(g); D, w = follow(th); home = np.cumsum(D); miss.append(wrap(th - home)[50:]); W.append(w[50:])
    e = [np.diff(m) for m in miss]
    agree = np.mean(np.abs(miss[0] - miss[1]) < .01 * np.minimum(*W))
    return sp, own, np.corrcoef(*miss)[0, 1], agree, math.sqrt(np.mean((e[0] - e[1])**2))

if __name__ == '__main__':
    jobs = [(sp, s, own) for own in (False, True) for sp in (0, .25, .5, .75) for s in range(4)]
    with Pool(4) as p: R = p.map(one, jobs, chunksize=1)
    print('No lumps. Two things after which the first page\'s write goes, 4 seeds of 20,000 acts.')
    print('road between reads     spread   the two misses go together   agree to 1% of a place   miss of how they stand   said before')
    for own in (False, True):
        for sp, want in ((0, .0295), (.25, .0304), (.5, .0334), (.75, .0391)):
            m = np.mean([x[2:] for x in R if x[0] == sp and x[1] == own], axis=0)
            print(f'{"each its own" if own else "the same for both":20s}   {sp:<6}   {m[0]:+.2f}                        {m[1]:4.0%}                     {m[2]:.4f}                   {want:.4f}')
