"""SWB run 6, after the fact: V2 was killed, so where does home's being off still cost, once the waits go by the long and the short?  (plans/swb-plan.md, "Run 6, run")
    python3 -W ignore -I runs/swb/run6_after.py A.zip B.zip
Both decks have been opened by now, so nothing here is a prediction met.  Run 6's own bytes in the calm, scored apart by speed and way of letting go; the ratio V2 asked of,
with the twenty swings drawn again at random; and the same reads on a swing that dies down as evenly as these do with nothing else wrong with it."""
import os, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run6
from run6 import load, one, sums, PUT, CALM, HALF
def pool(G, o, k): return sums([(u, v[k]) for g in G for u, v in g.get(o, [])])[0]
def even(loss, half, turn):
    """x dying down by `loss` of its width a crossing and by nothing else; home is put off by run 6's own hand."""
    t = np.arange(26000) / half + turn; return np.exp(-loss * t) * np.sin(np.pi * t)
if __name__ == '__main__':
    with ProcessPoolExecutor(os.cpu_count()) as P:
        for deck, path in zip('AB', sys.argv[1:3]):
            R = [r for r in load(path, deck) if r[2] in CALM]; got = list(P.map(one, R)); rng = np.random.default_rng(6)
            print(f'deck {deck}, the calm, by the long and the short: the miss with home put off by', ', '.join(f'{o:.2f}' for o in PUT), '  and waits set beforehand, the same')
            for kind in HALF:
                for v in CALM: G = [g for r, g in zip(R, got) if r[1] == kind and r[2] == v]; print(f'  {kind:8s}{v}  ', ' '.join(f'{pool(G, o, 1):5.1f}' for o in PUT), '     ', ' '.join(f'{pool(G, o, 3):5.1f}' for o in PUT))
            r = [pool(G, 1 / 5, 1) / pool(G, 0, 1) for G in ([got[i] for i in rng.integers(0, len(got), len(got))] for _ in range(400))]; print(f'  off by 1/5 over not off: {pool(got, 1 / 5, 1) / pool(got, 0, 1):.2f}; the swings drawn again 400 times, {np.quantile(r, .05):.2f} to {np.quantile(r, .95):.2f}, over 1.7 in {np.mean(np.array(r) > 1.7):.2f}')
        print('a swing that only dies down, by so much a crossing: the same four, and beforehand')
        for loss in (0, 0.01, 0.02, 0.035, 0.06, 0.10): G = list(P.map(one, [(even(loss, 595.2, 0.1 * j), 'bending', 'f025', j) for j in range(8)])); print(f'  {loss:5.3f}  ', ' '.join(f'{pool(G, o, 1):5.1f}' for o in PUT), '     ', ' '.join(f'{pool(G, o, 3):5.1f}' for o in PUT))
