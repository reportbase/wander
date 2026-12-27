"""Section 15a of Reads and Writes read cold: the sums behind plans/section-15a-cold.md, by its numbers in brackets.
Run: python3 -I runs/section-15a-cold/check.py   (numpy, mpmath; about half a minute)"""
import math
from fractions import Fraction as F
from multiprocessing import Pool
import numpy as np
from mpmath import besseli, exp, inf, mp, quad

R3, R2 = math.sqrt(3), math.sqrt(2)


def contacts(job):
    """R1859's contacts, one like push a read toward the thing: off before a read, in spreads of the move (bell's moves)."""
    sig, seed = job
    P, T, R = 200, 4000, 400
    r = (np.arange(2 * R) + .5) / 2
    p, u, x, th = np.zeros((P, 2 * R)), np.zeros(P), np.zeros(P), np.zeros(P)
    g = np.random.default_rng(seed); s = 0.; n = 0
    for t in range(T):
        th += sig * g.standard_normal(P); d = th - x
        if t > 400: s += (d * d).mean(); n += 1
        u += np.sign(d); p = np.clip(p, u[:, None] - r, u[:, None] + r); x = p.sum(1)
    return s / n / sig ** 2


def main():
    print('[1] A step told by shares, (1 + d/w)/2: only home leans, mean of d^2 over w sigma = (x + 1/x)/2 at a step of x sigma;'
          '\n    both lean, (1 + x^2)/(2(1 + x)): 1 at x = 1 gives', (1 + 1) / 4, '; least at x =', round(R2 - 1, 4),
          'where it is', round((1 + (R2 - 1) ** 2) / (2 * R2), 4), ', less by', round(1 - (1 + (R2 - 1) ** 2) / (2 * R2) / .5, 3))
    w = 621.4; print('    a level of 1,000 electrons, w =', w, 'steps: stands', round(math.sqrt(w / 2), 2), 'steps off')
    print('[2] The read\'s edges at K = 4 as shares:', [round(math.tan(j * math.pi / 8) / (1 + math.tan(j * math.pi / 8)), 4) for j in (1, 2, 3)],
          '; a break anywhere alike leaves', round(1 / (2 * math.log(2)), 4), 'of a bit')
    mp.dps = 15
    G = lambda a: quad(lambda t: exp(-6 * t) * besseli(a, 2 * t) * besseli(0, 2 * t) ** 2, [0, 1, 10, 100, 1000, inf])
    g0 = G(0); print('[3] A block of things tied by like springs: next ones', round(float(2 * (g0 - G(1))), 4), ', far apart, in the end',
                     round(float(2 * g0), 4), ' (the script behind the passage goes to 64 apart: 0.503)')
    print('[4] A block on a spring lets go at S/k and goes 2(S - M)/k: of the way to the thing, by M/S:',
          {m: round(2 * (1 - m), 2) for m in (.5, .6, .7, .8, .9)}, '; it comes up with the thing only at a half')
    print('[5] The rings, G = root(R^2/(3 xi^2) + 1/6); one place at R/xi =', round(math.sqrt(2.5), 4),
          '; by the fits as worked in runs/gives-way, G = 1 at 0.35, 0.49 and 0.67 of the warmth for 406, 538 and 780 nm, never for 288')
    Phi = lambda z: .5 * (1 + math.erf(z / R2))
    print('[6] A ridge and knocks. dx = (x + lean) dt + knocks: the share that falls the right way after any wait is Phi(lean/spread):',
          [round(Phi(z), 3) for z in (2, 1, .5, .25)], 'as the lean halves,\n    and no wait mends it. On flat ground first, Phi(lean root(T/2D)):',
          [round(Phi(l * math.sqrt(T / 2) ), 3) for l, T in ((1, 8), (.5, 32), (.25, 128), (.125, 512))], 'with the wait four times as long each time')
    print('[7] A stream forking evenly, four places, edges as b/a: 1/3, 1, 3; the read\'s', [round(math.tan(j * math.pi / 8), 3) for j in (1, 2, 3)],
          ': they part on both sides of the nexus')
    with Pool(4) as pool: e = np.array(pool.map(contacts, [(s, k) for s in (1, 4, 16) for k in range(4)], 1)).reshape(3, 4)
    print('[8] Contacts, home off before a read, in spreads, at a spread of 1, 4, 16 (800 runs of 3,600 reads each):',
          [f'{math.sqrt(a.mean()):.3f} +- {a.std(ddof=1) / 2 / 2 / math.sqrt(a.mean()):.3f}' for a in e])
    print('[9] Width f of home\'s step: f^2/12 at 0.565 and 0.725:', round(.565 ** 2 / 12, 4), round(.725 ** 2 / 12, 4),
          '; the two after-read figures and the move added in: root(1 + 0.32^2), root(1 + 0.77^2), root(1 + 1.7):',
          [round(math.sqrt(1 + v), 3) for v in (.32 ** 2, .77 ** 2, 1.7)])
    print('[10] Shrinking space, one turn to the next on its ring (Kasner\'s p\'s): how much a small piece is stretched, and how often round')
    tot = 0.; st = []; N = 200000
    def turn(th):
        p = [(1 + 2 * math.cos(th + 2 * math.pi * k / 3)) / 3 for k in range(3)]; i = min(range(3), key=lambda k: p[k]); a = p[i]
        q = [(p[k] + 2 * a) / (1 + 2 * a) for k in range(3)]; q[i] = -a / (1 + 2 * a)
        c = (3 * q[0] - 1) / 2; s = (3 * q[2] - 3 * q[1]) / (2 * R3)
        return math.atan2(s, c)
    last = turn(1e-9 + .001)
    for j in range(1, N + 1):
        t = turn(1e-9 + .001 + 2 * math.pi * j / N); d = (t - last + math.pi) % (2 * math.pi) - math.pi; tot += d; st.append(abs(d) * N / 2 / math.pi); last = t
    print('    round', round(tot / 2 / math.pi, 4), 'times; stretch from', round(min(st), 3), 'to', round(max(st), 3))

    print('[11] A ball set off a round top by just as much as the push would move it, any way round: right by two, four and eight hollows,', end=' ')
    g = np.random.default_rng(7); n = 2_000_000; out = []
    for M in (2, 4, 8):
        w = 2 * math.pi / M; a = g.uniform(-w / 2, w / 2, n); o = g.uniform(-math.pi, math.pi, n)
        out.append(round(float(np.mean(np.abs(np.arctan2(np.sin(a) + np.sin(o), np.cos(a) + np.cos(o))) < w / 2)), 3))
    print(out, '(3/4, 1/2 and 1/4 by hand: the two directions meet half way);\n    by two hollows on the script\'s land, steeper one way than the other by 1.2 to 0.8:', end=' ')
    a, o = g.uniform(0, 2 * math.pi, n), g.uniform(0, 2 * math.pi, n)
    print(round(float(np.mean(np.sign(np.sin(a) / 1.2 + np.sin(o)) == np.sign(np.sin(a)))), 3))
    print('[12] The layer that breaks at its middle against the write\'s rule with places just as wide as home\'s last step, fractions, 1,000 grains, 12 acts:', end=' ')
    ok = True; g = np.random.default_rng(8)
    for k in range(1000):
        x = F(int(g.integers(1, 2 ** 40)) * 2 + 1, 2 ** 42 + 6)
        lo, hi, h = F(0), F(1), F(1, 2); step = None                    # the layer: a piece, broken at its middle
        H, W = F(1, 2), F(1, 2)                                          # the rule: home, and the width of a place
        for _ in range(12):
            if x < h: hi = h
            else: lo = h
            h2 = (lo + hi) / 2; ok &= step is None or hi - lo == step    # the piece kept is as wide as home's last step
            step = abs(h2 - h); h = h2
            H2 = H + (math.floor((x - H) / W) + F(1, 2)) * W; W = abs(H2 - H); H = H2; ok &= H == h and W == step
    print('the same homes and the same widths at every act:', ok)
    print('[13] A piece parted at its middle whose ends the thing pushes, the move\'s spread 1:', end=' ')
    n = 200000; th = np.zeros(n); lo, hi = np.full(n, -.3), np.full(n, .3); g = np.random.default_rng(9); acc = np.zeros(4); m = 0
    for t in range(90):
        old = (lo + hi) / 2; a0 = (th - old); w0 = hi - lo
        th = th + g.standard_normal(n); b0 = th - old; lo, hi = np.minimum(lo, th), np.maximum(hi, th); mid = (lo + hi) / 2; c0 = th - mid
        left = th < mid; lo, hi = np.where(left, lo, mid), np.where(left, mid, hi)
        if t > 30: acc += [np.mean(w0), np.mean(a0 ** 2), np.mean(b0 ** 2), np.mean(c0 ** 2)]; m += 1
    acc /= m; print('width after a read', round(acc[0], 2), '; off its middle then', round(math.sqrt(acc[1]), 2), '; after the move, off the old middle',
                    round(math.sqrt(acc[2]), 2), 'and off the pushed piece\'s own', round(math.sqrt(acc[3]), 2))
    print('[14] A home drawn, from a start anywhere, stopped by a hold: across from the thing one time in 2K. So of 2K places it tells log2 2K less H(1/2K):',
          {k: (round(math.log2(2 * k), 2), round(math.log2(2 * k) - (lambda q: -q * math.log2(q) - (1 - q) * math.log2(1 - q))(1 / 2 / k), 2)) for k in (2, 3, 8, 78)})
    print('[15] Acts for each place a steady thing goes, by the reach G:', end=' ')
    for G0 in (F(1, 2), F(1), F(3, 2)):
        x, h, acts = F(0), 0, 0
        for _ in range(100000):
            x += F(1, 100)
            if x - h >= G0: h += 1; acts += 1
        print(f'G = {float(G0)}: {acts / 1000:.3f}', end='; ')
    print()


if __name__ == '__main__': main()
