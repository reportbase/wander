# Two trains side by side: two-trains.html (plans/claim-demos.md, section 34), for section 5's "Two writes, two questions" (C5.62, C5.65; R1868, R1869). 27 December 2026.
# Part 1 is exact, in whole numbers. Part 2 is worked out on made streams: your train is put against the platform to the middle of what its record says, one jolt off, and keeps which side of it the other train stands (K = 2).
# Lengths are in jolts. The other train stands still, somewhere about the platform's middle by a bell 2 jolts wide, which is put in, as are the jolts' bell and size. No evidence about the world.
import numpy as np
from math import sqrt, pi
from random import Random
from multiprocessing import Pool
from scipy.special import ndtr
N = (1, 3, 10, 30, 100, 300, 1000); ROLL = (0., .01, .03, .1, .3, 1.)
def law(r, T=1000, v=4.):                                      # how far off the record is, by a bell put in for what it says after each look
    out = []
    for _ in range(T): v += r*r; v -= 2/pi*v*v/(1+v); out.append(sqrt(v))
    return np.array(out)
def weighed(r, T=1000, n=240, seed=1, g=.02, half=6.):         # the whole record weighed on a grid that goes along with what it says
    R = np.random.default_rng(seed); wide = half if r < 1 else 9.; G = np.arange(-wide, wide+g/2, g); L = len(G); X = R.normal(0, 2, n); at = np.zeros(n); p = np.repeat(np.exp(-G*G/8)[None], n, 0); off = np.zeros((T, n)); H = np.exp(-2*(np.pi*np.fft.rfftfreq(2*L, g)*r)**2)
    X = np.clip(X, -wide+1, wide-1)
    for t in range(T):
        if r: X += r*R.standard_normal(n); p = np.clip(np.fft.irfft(np.fft.rfft(p, 2*L, axis=1)*H, 2*L, axis=1)[:, :L], 0, None)
        p /= p.sum(1, keepdims=True); m = p@G; q = ndtr(G[None]-m[:, None]); up = X > at+m+R.standard_normal(n); p *= np.where(up[:, None], q, 1-q); p /= p.sum(1, keepdims=True); m = p@G; off[t] = X-at-m
        for i in np.nonzero(abs(m) > 1)[0]: k = int(round(m[i]/g)); p[i] = np.roll(p[i], -k); (p[i][L-k:] if k > 0 else p[i][:-k])[:] = 0; at[i] += k*g
    return np.sqrt(np.mean(off**2, 1))
def steps(T=1000, n=4000, seed=2):                             # no platform: home and its last step, the next places as wide as that step, home going on from where it is
    R = np.random.default_rng(seed); x = R.normal(0, 2, n); home = np.zeros(n); told = np.zeros(n); st = np.full(n, 4.); here = np.zeros((T, n)); from0 = np.zeros((T, n))
    for t in range(T):
        home += R.standard_normal(n); d = x-home; here[t] = d; w = np.maximum(st, 1e-12); s = w*(np.floor(d/w)+.5); home += s; told += s; st = abs(s); from0[t] = x-told
    return np.sqrt(np.mean(here**2, 1)), np.sqrt(np.mean(from0**2, 1))
if __name__ == '__main__':
    R = Random(5); same = {'hidden': 0, 'seen': 0, 'on wheels': 0}; looks = 0
    for ride in range(400):
        u = v = p = 0
        for _ in range(100):                                   # your train by u, the other by v, the platform by p; in the second ride each train goes as the other went, the other way
            u += R.randint(-9, 9); v += R.randint(-9, 9); p += R.randint(-9, 9); looks += 1
            same['hidden'] += v-u == -u-(-v); same['seen'] += (v-u, 0-u) == (-u+v, 0+v); same['on wheels'] += (v-u, p-u) == (-u+v, p-u-v+v)
    print('1. Two rides, the trains\' moves changed over: looks at which the two windows are the same, of', looks); print('   the platform hidden %d, seen %d, on wheels and rolled by the two moves together %d' % tuple(same.values()))
    row = lambda a, f='%7.3f': '  '.join(f % a[n-1] for n in N)
    print('2. How far off, by mean square, in jolts, after looks'.ljust(66), '  '.join('%7d' % n for n in N))
    here, from0 = steps(); print('   no platform: from here, before a look'.ljust(66), row(here)); print('   no platform: from where it began, by the steps added up'.ljust(66), row(from0)); print('      the root of the looks'.ljust(66), row([sqrt(n) for n in range(1, 1001)]))
    with Pool(4) as pool: W = pool.map(weighed, ROLL, chunksize=1)
    for r, a in zip(ROLL, W): b = law(r); print(('   the platform rolls %.2f of a jolt a look: the record weighed' % r).ljust(66), row(a)); print('      by a bell at each look'.ljust(66), row(b)+('   1.12 root r %.3f' % ((pi/2)**.25*sqrt(r)) if r else ''))
