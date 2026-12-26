"""The figures behind the repairs of 26 December 2026 to section 5 (plans/section-5-cold.md, "Read cold a third time").
Made-up streams and arithmetic; no evidence about the world.  Run: python3 -I runs/section-5-cold/third.py   (about a minute)"""
import math
import numpy as np
rng = np.random.default_rng(2612)

print('1. A thing that moves evenly by up to m either way, K = 2: home off it just after a read, root mean square, in m')
def record(best, P=1500, T=260, h=1/40, half=6.):
    """The exact filter on a grid about home. Home goes to the mean of what the record says, or to the middle of all it allows."""
    n = int(half / h); g = (np.arange(-n, n) + .5) * h; k = round(1 / h); f = np.where(abs(g) < 1, 1., 0) * np.ones((P, 1)); f /= f.sum(1, keepdims=True)
    x = rng.uniform(-1, 1, P); out = []
    for t in range(T):
        f = np.where((x[:, None] > 0) == (g > 0), f, 0); f /= f.sum(1, keepdims=True)
        on = f > 1e-300; lo = on.argmax(1); hi = 2 * n - 1 - on[:, ::-1].argmax(1)
        c = f @ g if best else (g[lo] + g[hi]) / 2
        j = np.rint(c / h).astype(int); x = x - j * h
        if t > 60: out.append(np.mean(x * x))
        i = np.arange(2 * n) + j[:, None]; f = np.take_along_axis(f, np.clip(i, 0, 2 * n - 1), 1) * ((i >= 0) & (i < 2 * n))
        s = np.pad(np.cumsum(f, 1), ((0, 0), (1, 0))); a = np.arange(2 * n)
        f = s[:, np.minimum(a + k + 1, 2 * n)] - s[:, np.maximum(a - k, 0)]; f /= f.sum(1, keepdims=True)
        x = x + rng.uniform(-1, 1, P)
    return math.sqrt(np.mean(out))
print(f'   the whole record, home at the middle of all it allows: {record(False):.3f}; at its best guess, the mean: {record(True):.3f}')

print('2. A step that grows by 1.33 and shrinks to 0.7, a thing that holds still: bits a read on the mean, over reads')
d = rng.uniform(-.5, .5, 40000); s = np.full(40000, .25); last = np.zeros(40000); L = []
for t in range(241):
    L.append(np.mean(np.log2(abs(d) + 1e-300))); side = np.where(d > 0, 1., -1.)
    if t: s = np.where(side == last, s * 1.33, s * .7)
    d = d - side * s; last = side
print('   ' + '; '.join(f'{a} to {b}: {(L[a] - L[b]) / (b - a):.3f}' for a, b in ((10, 40), (40, 80), (80, 160), (160, 240))))

print('3. Places that do not change, as wide as the root of home\'s mean square step (ratio 1): the loss, in M, and how even the thing lies')
def fixed(draw, N=40000, T=160):
    w = 1.1
    for _ in range(14):
        d = np.zeros(N); S = n = 0; keep = []
        for t in range(T):
            d = d + draw(N); s = (np.floor(d / w) + .5) * w; d = d - s
            if t >= 40: S += np.mean(s * s); n += 1; keep.append((d / w, abs(s) < w * .6, s > 0))
        w0, w = w, math.sqrt(S / n)
        if abs(w - w0) < 1e-4: break
    u = np.concatenate([k[0] for k in keep]); near = np.concatenate([k[1] for k in keep]); up = np.concatenate([k[2] for k in keep])
    e = np.abs(np.histogram(u, 10, (-.5, .5))[0] / len(u) * 10 - 1).max()
    v = u[near] * np.where(up[near], 1, -1)              # in the two places next to home, + away from home
    return w * w / 12, e, v.mean()
def rests(N): return np.where(rng.random(N) < .1, rng.normal(size=N), 0) * math.sqrt(10)
for name, f in (('a bell', lambda N: rng.normal(size=N)), ('evenly up to a most', lambda N: rng.uniform(-3 ** .5, 3 ** .5, N)), ('rests nine in ten', rests)):
    l, e, v = fixed(f); print(f'   {name:20s} loss {l:.4f} (1/12 = 0.0833, 1/10, 1/9 = 0.1111); all places together, any tenth off even by {e:.3f}; next to home, its mean place {v:+.3f} of a place, - toward home')

print('4. A thing that goes to and fro by the same, turn about: the loss, and home off after a read by the mean of the squares, in M')
def fro(f, T, N=4000, R=3000):
    d = rng.uniform(-.5, .5, N); q = np.ones(N); L = E = n = 0; X = 1.
    for t in range(R):
        w = f * np.sqrt(q); d = d + X; X = -X; s = (np.floor(d / w) + .5) * w; d = d - s; q = q + (s * s - q) / T
        if t >= R // 2: L += np.mean(w * w) / 12; E += np.mean(d * d); n += 1
    return L / n, E / n
for name, f, T in (('as wide as the last step', 1, 1), ('half as wide', .5, 1), ('the mean of 10 steps', 1, 10), ('the mean of 30 steps', 1, 30), ('half the mean of 10', .5, 10), ('three tenths of the mean of 10', .3, 10)):
    l, e = fro(f, T); print(f'   {name:31s} loss {l:.4f}   off {e:.4f}')

print('5. D over mu^2 for a lognormal paint with its median at e^mu, K = 8, mu = 0.1, by its spread')
Phi = lambda x: .5 * (1 + math.erf(x / math.sqrt(2)))
def D(mu, sg, K=8):
    e = [0.] + [Phi((math.log(math.tan(j * math.pi / 2 / K)) - mu) / sg) for j in range(1, K)] + [1.]
    p = [b - a for a, b in zip(e, e[1:])]; return sum(a * math.log(a / b) for a, b in zip(p, p[::-1]))
print('   ' + '; '.join(f'spread {s}: {D(.1, s) / .01:.2f}' for s in (.5, 1, 2)))

print('6. At K = 2 home\'s shortest step is half a place, pi/4, so by f of it K is asked to be 4/f at most: under 2.5, and so 2, from f = 1.6;',
      ', '.join(f'f = {f}: {4 / f:.2f}' for f in (1.5, 1.6, 1.7, 2)))
print('7. From ten reads to a hundred the record comes', round(.63 / .14, 1), 'times closer, from a hundred to a thousand', round(.14 / .04, 1), '; one over the root is', round(10 ** .5, 2))
print('8. The two places next to home of K = 8 laid on both sides of home reach', round(math.tan(math.pi / 8), 4), '= root 2 - 1; laid on one side,', round(math.tan(math.pi / 16), 4))
print('9. The loss as steps: with right round 2 pi, K = 2: cos^2(pi/8) =', round(math.cos(math.pi / 8) ** 2, 5), '; 1/(1 + t^2) at t = root 2 - 1:', round(1 / (1 + (2 ** .5 - 1) ** 2), 5))
