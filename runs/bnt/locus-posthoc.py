# BNT run 3, post hoc (after R2–R4 were killed): each sine-scan file's four correlations, |L2| and |L1| of Alice's pair, and sum |E|.
# Usage: python3 -I runs/bnt/locus-posthoc.py <dir with Alice/ and Bob/>
import sys, os, re, numpy as np
sys.path.insert(0, 'runs/bnt'); import weihs
weihs.ROOT = sys.argv[1]
from weihs import pairs_file, corr
import glob
for folder in ['sinered', 'sineblue']:
    names = sorted({os.path.basename(f)[:-6] for f in glob.glob(f'{weihs.ROOT}/Alice/Timetags/{folder}/*_C.dat')}, key=lambda s: int(re.sub(r'\D', '', s)))
    print(folder)
    for n in names:
        p = pairs_file(folder, n)
        E = {(x, y): corr(p, x, y)[0] for x in (0, 1) for y in (0, 1)}
        # radius in the plane of Alice's switch at each Bob setting; and the CHSH-like sum of four |E|
        r0 = np.hypot(E[0, 0], E[1, 0]); r1 = np.hypot(E[0, 1], E[1, 1]); l0 = abs(E[0, 0]) + abs(E[1, 0])
        print(f'  {n:10s} E00 {E[0,0]:+.3f} E10 {E[1,0]:+.3f} E01 {E[0,1]:+.3f} E11 {E[1,1]:+.3f}  |L2| {r0:.3f} {r1:.3f}  |L1| {l0:.3f}  sum|E| {sum(abs(v) for v in E.values()):.3f}')
