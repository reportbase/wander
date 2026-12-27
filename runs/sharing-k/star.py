"""A star found by either-or questions (find-star.html; section 10, "One K, and a ring of reads", C10.5). The star stands
in a quarter of the sky: a is north and b overhead and c east, so a, b, c >= 0. A question is one read at K = 2 from
home, a: nearer a or nearer c (along), or nearer a or nearer b (up), the third share left free. The kept half is laid over
the whole again and the next question asked. What is left after n questions is the patch of sky that gives those answers.
Exact in part 1 up to the drawing of the patch's edge; parts 2 and 3 are drawn, seed 7. --json gives the page's table."""
import sys
import numpy as np
rng = np.random.default_rng(7)
H = np.pi/2
def ask(v, i):                                   # v[..., 3] in the order a, b, c; i the place across. The half kept, and the next place
    r = np.hypot(v[..., 0], v[..., i]); p = 2*np.arctan2(v[..., i], v[..., 0]); s = p >= H; p = p - H*s; u = v.copy()
    u[..., 0] = r*np.cos(p); u[..., i] = r*np.sin(p); return s, u
def back(u, i, s):                               # the same undone, for the half s
    r = np.hypot(u[..., 0], u[..., i]); p = (np.arctan2(u[..., i], u[..., 0]) + H*s)/2; v = u.copy()
    v[..., 0] = r*np.cos(p); v[..., i] = r*np.sin(p); return v
def edge(m):                                     # round the quarter sky: north, overhead, east, north
    t = np.arange(m)/m*H; c, s, z = np.cos(t), np.sin(t), 0*t
    return np.concatenate([np.stack(x, -1) for x in ((c, s, z), (z, c, s), (s, z, c))])
def flat(v):                                     # laid flat with its areas kept, about the middle of the quarter sky
    n = np.ones(3)/3**.5; x = np.array([-1, 0, 1])/2**.5; y = np.array([-1, 2, -1])/6**.5; k = np.sqrt(2/(1 + v@n)); return np.stack([k*(v@x), k*(v@y)], -1)
def area(p): x, y = p[..., 0], p[..., 1]; return abs((x*np.roll(y, -1, -1) - y*np.roll(x, -1, -1)).sum(-1))/2
def wide(v): d = np.clip(np.einsum('...ik,...jk->...ij', v, v), -1, 1).min((-1, -2)); return np.degrees(np.arccos(d))
def order(way, n, N=1):
    if way == 'coin': return 1 + rng.integers(0, 2, (n, N))
    return np.array([[1 if way and (j+1) % way == 0 else 2]*N for j in range(n)])
def patches(x, o, m, show):                      # the patch left after each number of questions in `show`, for every star
    n, N = o.shape; v = x.copy(); S = np.zeros((n, N), bool); out = {}
    for j in range(n):
        w = v.copy()
        for i in (1, 2):
            q = o[j] == i
            if q.any(): S[j, q], w[q] = ask(v[q], i)
        v = w
    E = edge(m)
    for n0 in show:
        u = np.repeat(E[None], N, 0)
        for j in range(n0-1, -1, -1):
            for i in (1, 2):
                q = o[j] == i
                if q.any(): u[q] = back(u[q], i, S[j, q][:, None])
        out[n0] = u
    return S, out
def stars(N): x = np.abs(rng.normal(size=(N, 3))); return x/np.linalg.norm(x, axis=1)[:, None]
WAYS = [('along only', 0), ('up once in sixteen', 16), ('once in eight', 8), ('once in four', 4), ('the two in turn', 2), ('by a coin', 'coin')]
Q, N = 40, 1500
T = {}
for name, w in WAYS:
    x = stars(N); o = order(w, Q, N) if w == 'coin' else np.repeat(order(w, Q), N, 1); _, P = patches(x, o, 12, range(1, Q+1)); T[name] = np.array([np.append(np.quantile(wide(P[n]), [.5, .9, 1]), 10**np.log10(wide(P[n])).mean()) for n in range(1, Q+1)])
if '--json' in sys.argv:
    import json; print(json.dumps([[round(float(np.log10(v)), 3) for v in np.concatenate([[90], T[n][:, 3]])] for n, _ in WAYS])); sys.exit()
print('1. EVERY ANSWER HALVES WHAT IS LEFT: the patch after n questions, times 2^n, against the quarter sky (pi/2)')
for name, w in WAYS[:1] + WAYS[4:]:
    x = stars(40); o = order(w, 12, 40) if w == 'coin' else np.repeat(order(w, 12), 40, 1); _, P = patches(x, o, 3000, (1, 4, 8, 12))
    print(f'   {name}: ' + ', '.join(f'{n}: {np.abs(area(flat(P[n]))*2**n/H - 1).max():.1e} off at most' for n in P))
print(f'2. HOW WIDE THE PATCH IS, in degrees, the middle star of {N} (nine in ten under; the worst; the mean by the logarithm, which is the page\'s line)')
for name, _ in WAYS: print(f'   {name:20s} ' + '; '.join(f'{n}: {T[name][n-1][0]:.3g} ({T[name][n-1][1]:.3g}; {T[name][n-1][2]:.3g}; {T[name][n-1][3]:.3g})' for n in (4, 8, 16, 32, 40)))
print('3. THE ORDER LOST: one record of twenty answers, read back by every order drawn; how far those places are from the star')
x = stars(200); o = np.repeat(order(2, 20), 200, 1); S, P = patches(x, o, 4, (20,)); d = []
for k in range(200):
    oo = order('coin', 20, 300); u = np.repeat(np.ones((1, 3))/3**.5, 300, 0)
    for j in range(19, -1, -1):
        for i in (1, 2):
            q = oo[j] == i; u[q] = back(u[q], i, S[j, k])
    d.append(np.degrees(np.arccos(np.clip(u@x[k], -1, 1))))
d = np.concatenate(d); y = stars(200000); z = np.degrees(np.arccos(np.clip((y*stars(200000)).sum(1), -1, 1)))
print(f'   the middle one {np.median(d):.1f} degrees off, nine in ten under {np.quantile(d, .9):.1f}; within 2 degrees {np.mean(d < 2):.4f}. Two places drawn with no record: {np.median(z):.1f}, {np.quantile(z, .9):.1f}, {np.mean(z < 2):.4f}')
