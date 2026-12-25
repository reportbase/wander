"""The loss with places that do not change, against f^2 M/(12 - 2 f^2) (plans/section-5-cold.md, the second reading).
Moves of mean square M = 1, none told by the ones before; places f times home's own step, by its mean square. Made-up streams."""
import numpy as np
rng = np.random.default_rng(1); N, T = 20000, 400
draw = {'by a bell': lambda: rng.normal(size=N), 'evenly up to a most': lambda: rng.uniform(-3 ** .5, 3 ** .5, N)}
print('ratio, way of moving: the loss, f^2/(12 - 2f^2), f^2/12; home\'s mean square step; the most any tenth of a place is off even')
for f in (1, .5, .25):
    w = (f * f / (1 - f * f / 6)) ** .5
    for name, move in draw.items():
        d = np.zeros(N); L = S = 0; h = np.zeros(10); n = 0
        for t in range(T):
            d = d + move(); s = (np.floor(d / w) + .5) * w; d = d - s
            if t >= 50: L += np.mean(d * d); S += np.mean(s * s); h += np.histogram(d / w, 10, (-.5, .5))[0]; n += 1
        print(f'  {f:5} {name:20s} {L / n:.4f} {f * f / (12 - 2 * f * f):.4f} {f * f / 12:.4f}   {S / n:.4f}   {np.abs(h / h.mean() - 1).max():.4f}')
