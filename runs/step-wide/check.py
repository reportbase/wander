"""If sand's way of setting its hollows were a cycle's way of setting its places (plans/step-wide.md). Made-up streams.
Sand keeps the width w of its hollows while w is 0.565 to 0.725 of the water's stroke, and past either end takes a new
one, 0.625 of the stroke (Andersen and others 2002, one sand, one frequency). Here the stroke is home's last step."""
import numpy as np
rng = np.random.default_rng(65)
P, T = 4000, 1500
LO, NEW, HI = 1.13 / 2, 1.25 / 2, 1.45 / 2
def run(move, band, still=False):
    x, w = rng.uniform(-.5, .5, P), np.ones(P); s = n = 0
    for t in range(T if not still else 20):
        if not still: x = x + move()
        d = np.sign(x) * (np.floor(np.abs(x) / w) + .5) * w      # the middle of the place kept, home being an edge
        x = x - d; a = np.maximum(np.abs(d), 1e-9)              # a floor, so that long rests stay inside the machine's figures
        w = np.where((w >= LO * a) & (w <= HI * a), w, NEW * a) if band else a * NEW
        if t > 300: s += np.mean(w * w) / 12; n += 1
    return s / n if not still else np.log2(1 / np.median(w)) / 20
kinds = {'by a bell': lambda: rng.normal(0, 1, P), 'all of one size': lambda: rng.choice([-1., 1.], P),
         'evenly up to a most': lambda: rng.uniform(-3 ** .5, 3 ** .5, P),
         'resting nine reads in ten': lambda: rng.normal(0, 10 ** .5, P) * (rng.random(P) < .1)}
print('The band as a part of the stroke:', LO, 'to', HI, '; a new one', NEW)
print('Loss over the mean square of the move, by places f times as wide as the step, f =', NEW,
      f': between {NEW ** 2 / 12:.3f} and {NEW ** 2 / 12 / (1 - NEW ** 2 / 4):.3f} (R1854)')
for k, m in kinds.items(): print(f'   {k:26s} always a new width {run(m, False):.3f}   with the band {run(m, True):.3f}')
print(f'A thing that holds still: bits a read {run(None, False, True):.2f} and {run(None, True, True):.2f} with the band')
