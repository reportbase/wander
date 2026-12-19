"""KSC run 7's bands (R1668), computed and committed before the test seeds are run.

The model: Thomas's step at a speed a_n drawn each act, two plays.
  IID:  a_n uniform on {24/64, ..., 40/64}, each act independent.
  WALK: a_1 = 1/2, then a_n = a_(n-1) +- 1/256, each sign even, reflected at 3/8 and 5/8.
The keepers, as in runs 2 to 6: the fixed thumb H = 1/128 with K = 2, 2^7, 2^20 equal-heat slots of the facing (the slot
by the handover's signs, the middle by inverse handovers); the gears on the slope (halving, re-opening, floored at 2^-24
and 2^-18). The error at N = 1,000 as whole turns p and leftover slope sigma (R1697).

Band seeds: 8,000 per play (seeds 100000 + i), in 200 groups of 40, float64, vectorised over seeds. For each arm the
statistic is the lower median over a group of the 40 errors, ordered as the unwound leftover is (first by whole turns p,
then by sigma, through the key p + g/2 with g = sigma/(1 + |sigma|), monotone and rational), with the share of p = 0;
the band is the least and greatest group statistic over the 200 groups. No arctangent: slots by the handover's signs, middles by roots.
"""
import numpy as np, random, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
t = 1 / 100; H0 = 1 / 128; N = 1000
def slope(a):
    n = 1 + t * t; x = 1 - a * a * (1 - t * t) / n; y = -a * a * 2 * t / n; return y / x
def draws(play, seed):
    r = random.Random(seed); a = []
    if play == 'IID':
        for n in range(N): a.append(r.randint(24, 40) / 64)
    else:
        k = 128                                     # a in 256ths: 1/2 = 128/256; bounds 96 and 160
        for n in range(N):
            a.append(k / 256)
            k += 1 if r.random() < 0.5 else -1
            if k > 160: k = 158
            if k < 96: k = 98
    return a

def facing_slot(u, m):
    j = np.zeros(u.shape, dtype=np.int64); x = u.copy()
    for k in range(m):
        x = (x - 1 / x) / 2; j = 2 * j + (x > 0)
    return j
def facing_middle(j, m):
    """vectorised inverse handovers: address (2j + 1)/2K, bits after the leading run"""
    L = m + 1; num = 2 * j + 1; y = np.zeros(j.shape)
    bits = [((num >> (L - 1 - k)) & 1) for k in range(L)]          # bits[0] most significant
    # the slope whose handover signs are [1] + c[:-1] with c the address bits, trailing zeros removed: here num is odd,
    # so c is all L bits and its last is 1; the signs are [1] + bits[0:L-1]
    seq = [np.ones(j.shape, dtype=np.int64)] + bits[:L - 1]
    for b in reversed(seq):
        r = np.sqrt(y * y + 1)
        # y - r written as -1/(y + r) where y > 0, and y + r as 1/(r - y) where y < 0: the same roots, no cancellation
        up = np.where(y >= 0, y + r, 1 / (r - y)); dn = np.where(y <= 0, y - r, -1 / (y + r))
        y = np.where(b == 1, up, dn)
    return y

class Left:
    def __init__(s, S): s.Q = np.ones(S, dtype=complex); s.p = np.zeros(S, dtype=np.int64)
    def step(s, w, k):
        new = s.Q * (1 + 1j * w) * (1 - 1j * k)
        new /= np.maximum(abs(new.real), abs(new.imag))
        passed = (new.real > 0) != (s.Q.real > 0)
        up = (new.imag > 0) != (new.real > 0)
        s.p += np.where(passed, np.where(up, 1, -1), 0); s.Q = new
    def read(s): return s.p, s.Q.imag / s.Q.real

def run_arms(S):
    """S: array (seeds, N) of step slopes (negative). Returns {arm: (p, sigma)}"""
    nS = S.shape[0]; out = {}
    for m in (1, 7, 20):
        L = Left(nS)
        for n in range(N):
            s = S[:, n]; u = -s / H0
            j = facing_slot(u, m); k = -H0 * facing_middle(j, m)
            L.step(s, k)
        out[f'fixed K=2^{m}'] = L.read()
    for kind in ('halve', 'reopen', 'floor24', 'floor18'):
        L = Left(nS); H = np.full(nS, H0); d = np.full(nS, H0 / 2); run = np.zeros(nS, dtype=np.int64)
        last = np.zeros(nS, dtype=np.int64); lo = np.zeros(nS); hi = np.full(nS, 1 / 64)
        for n in range(N):
            s = S[:, n]
            if kind == 'halve': H = (lo + hi) / 2
            L.step(s, -H)
            b = np.where(-s > H, 1, -1)
            if kind == 'halve':
                lo = np.where(b > 0, H, lo); hi = np.where(b > 0, hi, H)
            else:
                same = b == last
                run = np.where(same, run + 1, 1)
                flip = (last != 0) & (b != last)
                dbl = (~flip) & (run >= 3)
                d = np.where(flip, d / 2, np.where(dbl, d * 2, d))
                run = np.where(dbl, 0, run)
                if kind == 'floor24': d = np.maximum(d, 2.0 ** -24)
                if kind == 'floor18': d = np.maximum(d, 2.0 ** -18)
                H = H + b * d; last = b
        out[kind] = L.read()
    return out

if __name__ == '__main__':
    lines = []
    def say(x=''):
        print(x, flush=True); lines.append(x)
    say('KSC run 7 bands: 8,000 band seeds a play (100000 + i), 200 groups of 40, float64; statistic = lower median (p, sigma) of a group; share of p = 0')
    for play in ('IID', 'WALK'):
        S = np.array([[slope(a) for a in draws(play, 100000 + i)] for i in range(8000)])
        res = run_arms(S)
        say(f'\n{play}')
        for arm, (p, sg) in res.items():
            key = p + sg / (1 + abs(sg)) / 2
            Kg = np.sort(key.reshape(200, 40), axis=1)[:, 19]; P = p.reshape(200, 40); share = (P == 0).mean(axis=1)
            def dec(k):
                q = int(np.round(k)); g = 2 * (k - q); return q, g / (1 - abs(g))
            lo_, hi_, ce = dec(Kg.min()), dec(Kg.max()), dec(np.sort(Kg)[99])
            say(f'  {arm:>14}: median (p, sigma) band [({lo_[0]:+d}, {lo_[1]:.6g}), ({hi_[0]:+d}, {hi_[1]:.6g})] '
                f'(centre ({ce[0]:+d}, {ce[1]:.6g})); share p = 0 band [{share.min():.3f}, {share.max():.3f}]; '
                f'p values seen {sorted(set(p.tolist()))}')
    open(os.path.join(HERE, 'band7.txt'), 'w').write('\n'.join(lines) + '\n')
