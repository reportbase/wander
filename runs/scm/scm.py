"""SCM run 1 (plans/scm-plan.md): four streams of unknown size, the thumb where a and b are level, c and d read in it in K slots, K one more after a
write that holds and one fewer after a miss. Synthetic streams, sizes over 24 powers of ten. Run: python3 -I runs/scm/scm.py > runs/scm/scm.txt"""
import numpy as np
SETS, HALF = 200, np.pi/2
def draw(rng, law, shape):
    return {'normal': rng.standard_normal, 'even': lambda s: rng.uniform(-3**.5, 3**.5, s), 'peaked': lambda s: rng.laplace(0, 2**-.5, s)}[law](shape)
def run(s, N=6000, law='normal', ratio=1., K0=2, r=1, seed=1, big=(1, 1, 1, 1), noisy=1., anew=False, jump=1., s2=None, steps=False, fixed=None):
    size, rng = np.random.default_rng(100+seed), np.random.default_rng(seed)
    la, lb, lc = np.log(10.)*size.uniform(-12, 12, (3, SETS)); ld = lc+lb-la+np.log(ratio)      # d/c is ratio times b/a
    la, lb, lc, ld = (x+np.log(k) for x, k in zip((la, lb, lc, ld), big))
    K = np.full(SETS, K0 if fixed is None else fixed); t = np.zeros(SETS); Ks = np.empty((N, SETS)); miss = np.empty((N, SETS), bool); gap = []
    for n in range(N):
        if n == N//2: lb, ld, s = lb+np.log(jump), ld+np.log(jump), s2 or s
        e = draw(rng, law, (8, SETS))*s; w = rng.uniform(-.2, .2, SETS)                        # w: the share wanders a little from act to act
        level = lambda i: lb+noisy*e[i]-la-noisy*e[i+1]
        if steps: k = np.maximum(K, 3); t = t+np.where(level(0) > t, 1, -1)*np.log(np.tan(np.pi/4+HALF/2/k)); u = t
        else: u = level(0)
        slot = lambda i, u: np.minimum((np.arctan(np.exp(np.clip(ld+w+e[i]-lc-e[i+1]-u, -700, 700)))/HALF*K).astype(int), K-1)
        p, q = slot(2, u), slot(4, level(6) if anew else u); hold = p == q; miss[n] = ~hold
        if fixed is None: K = np.maximum(2, K+np.where(hold, 1, -r))
        else: gap.append(q-p)
        Ks[n] = K
    return (Ks, miss) if fixed is None else np.concatenate(gap)
def rest(o, a=.4, b=1.): n = len(o[0]); h = slice(int(a*n), int(b*n)); return o[0][h].mean(), o[1][h].mean()
def bits(K, s):
    g = run(s, N=3000, fixed=K); p = np.bincount(np.abs(g))/len(g); two = np.where(np.arange(len(p)), p/2, p); ok = p > 0
    return np.log2(HALF/(s*(2*np.pi*np.e)**.5))-(np.log2(K)+np.sum(p[ok]*np.log2(two[ok])))
def line(name, got, want, tol): print(f'  {name:<34} {got:9.3f}  worked out {want:8.3f}  off {got/want-1:+.2%}  {"held" if abs(got/want-1) <= tol else "KILLED"}')
print('S1 K at four jitters')
for s, w, tol in ((.1, 11.14, .05), (.03, 36.265, .02), (.01, 108.059, .02), (.003, 359.426, .02)): k, m = rest(run(s)); line(f'jitter {s}, missed {m:.3f}', k, w, tol)
print('S2 the jitter\'s law')
for law, w in (('normal', 54.212), ('even', 52.719), ('peaked', 57.84)): line(law, rest(run(.02, law=law))[0], w, .02)
print('S3 the thumb\'s own jitter')
line('a and b five times noisier, held', rest(run(.02, noisy=5.))[0], 54.212, .03); line('taken anew for the second reading', rest(run(.02, anew=True))[0], 38.44, .02)
print('S4 a share far from level')
for x, w in ((1, 54.212), (2, 67.493), (5, 139.485), (20, 536.431)): line(f'd/c {x} times b/a', rest(run(.02, ratio=x))[0], w, .03)
print('S5 a miss counted r times a hold')
for r, w in ((1, 54.212), (2, 33.471), (4, 19.848), (9, 11.095)): k, m = rest(run(.02, r=r)); line(f'r = {r}, missed {m:.3f}, 1/(1 + r) {1/(1+r):.3f}', k, w, .05)
print('S6 acts to within a tenth of rest')
K = run(.005, N=3000)[0].mean(1); line('from 2', int((K >= .9*215.2).argmax())+1, 577, .1); K = run(.005, N=6000, K0=2152)[0].mean(1); line('from ten times too fine', int((K <= 1.1*215.2).argmax())+1, 3155, .1)
print('S7 bits short of the most any K holds')
for n, k, w in (('r = 1', 215, .222), ('r = 2', 133, .471), ('r = 4', 79, .867), ('r = 9', 40, 1.512), ('twice the K of r = 1', 430, .064), ('four times', 861, .019)):
    b = bits(k, .005); print(f'  {n:<24} K {k:4}  {b:.3f}  worked out {w:.3f}  {"held" if abs(b-w) <= .03 else "KILLED"}')
print('S8 a change halfway')
o = run(.03, s2=.003); line('jitter 0.03, before', rest(o, .2, .5)[0], 36.265, .03); line('then 0.003', rest(o, .85)[0], 359.426, .03)
o = run(.02, jump=1000.); line('b and d jump a thousandfold', rest(o, .5)[0], rest(o, .1, .5)[0], .02)
print('Controls')
a = run(.02, N=3000)[0]
for n, big in (('a and b', (1e5, 1e5, 1, 1)), ('c and d', (1, 1, 1e5, 1e5))): print(f'  C1 {n} 100,000 times larger: the same K at {(run(.02, N=3000, big=big)[0] == a).mean():.4%} of acts')
print(f'  C2 mean K at 0.02 from 2 and from 540: {rest(run(.02))[0]:.2f}, {rest(run(.02, K0=540))[0]:.2f}')
k = run(.02, steps=True)[0][3600:].mean(0); print(f'  C3 K setting the thumb\'s step: {(k > 3*54.2).sum()} of {SETS} sets past three times where K should rest, the furthest at {k.max():.0f}; the median set {np.median(k):.1f}')
print(f'  C4 no jitter, after 1,000 acts: K {run(0., N=1000)[0][-1].min():.0f} to {run(0., N=1000)[0][-1].max():.0f}')
