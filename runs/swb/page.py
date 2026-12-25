"""The two measured swings of swing-byte.html, and what this folder's own reader makes of them (plans/swing-byte.md, "A measured swing").
    python3 -W ignore -I runs/swb/page.py WIDE.csv STRING.txt OUT.json
WIDE.csv is run 1's recording B as extract.py writes it, STRING.txt run 3's string of 57.3 cm (dados-quarto-esfera-57.3cm.txt), the one of the
thirteen nearest their middle miss by every reader.  Prints, for each, how long each crossing lasted, in hundredths of a millisecond, and how far
out it went, in tenths of a degree: the lines the page carries.  OUT.json has the places named, by the last crossing, by the two sides and by how
the round changed, kept and set beforehand, 24 places a crossing, twice over: with the side of home read off the recording, as the runs do, and
off the crossing times alone, which is all the page has.  page-check.mjs holds the page to the second and shows the first beside it."""
import json, os, sys
import numpy as np
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run3, swb
from both_sides import changing
from own_home import kept, beforehand
arm = swb.Swing(np.loadtxt(sys.argv[1], delimiter=',', skiprows=1)[:, 1]); string = run3.Swing(*run3.load(sys.argv[2])); out = {}
for name, S in (('arm', arm), ('string', string)):
    print(name, len(S.D), 'crossings'); print(' long:', ' '.join(str(round(100 * v)) for v in S.D)); print(' out:', ' '.join(str(round(10 * v)) for v in S.top[:len(S.D)])); rows = []
    for i in range(4, len(S.D) - 13):
        a, b = S.D[i - 2], S.D[i - 1]; r = (a + b) / (S.D[i - 4] + S.D[i - 3])
        for k in range(24):
            u = (k + 0.5) / 24; t = S.c[i] + u * S.D[i]
            six = lambda: [w(S, t, *q) for q in ((b, b), (a, b)) for w in (kept, beforehand)] + [changing(a * r, b * r, r, w, S, t) for w in (kept, beforehand)]
            by = six(); S.past = lambda t, i, m: (S.where(t)[0] - i - m) % 2 == 0; rows.append([i, u] + six() + by); del S.past
    out[name] = [[round(float(v), 7) for v in q] for q in rows]
json.dump(out, open(sys.argv[3], 'w'))
