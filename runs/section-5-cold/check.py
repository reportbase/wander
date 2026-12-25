"""The points of a cold reading of section 5 that could be checked by numbers (plans/section-5-cold.md). Made-up streams."""
import math
import numpy as np
rng = np.random.default_rng(55)
P, T = 3000, 3000
print('1. A thing that moves evenly by up to 1 either way (root mean square 0.577), just after a read')
def step(s):
    d = np.zeros(P); a = 0; w = 0
    for t in range(T):
        d = d + rng.uniform(-1, 1, P); d = d - np.where(d > 0, s, -s)
        if t > 200: a += np.mean(d * d); w = max(w, np.abs(d).max())
    return math.sqrt(a / (T - 201)), w
for n, s in (('the most it can move', 1.0), ('its root mean square', 1 / math.sqrt(3))):
    r, w = step(s); print(f'   a step as large as {n}: {r:.3f} off (root mean square), {w:.2f} at the widest seen')
print('2. Two things that lean to each other by shares: mean of d^2 over wm, home hopping r of the thing\'s hop')
print('   ' + ', '.join(f'r = {r}: {(r * r + 1) / (2 * (r + 1)):.3f}' for r in (1, .414)), '; if only home leans:',
      ', '.join(f'r = {r}: {(r + 1 / r) / 2:.3f}' for r in (1, .414)))
print('3. The step told, 1.26 before a read, is', round(math.sqrt(1.26 ** 2 - 1), 2), 'after; the pushed piece, 0.32 after, is',
      round(math.sqrt(.325 ** 2 + 1), 2), 'before')
print('4. A bell of spread 17.6 steps lies beyond 18 for', round(math.erfc(18 / 17.63 / math.sqrt(2)), 2), 'of the time')
print('5. Two buckets, share s/(1 + s), under a handover of their own: the share is doubled, less one past the nexus')
for s in (.2, .7, 1.5, 6.):
    t = 2 * s / (1 - s) if s < 1 else (s - 1) / 2
    print(f'   {s}: {(2 * s / (1 + s)) % 1:.4f} {t / (1 + t):.4f}', end=';')
print()
