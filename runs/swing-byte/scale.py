#!/usr/bin/env python3
"""Does a byte from a swing scale?  How well the pace has to be known for n bits in one go, and for bytes taken in turn.
The rule is swing-byte.html's: K = 2, home fixed, each wait a crossing and as much more or less as brings the middle of what is
left to home.  The swing goes at 1 + e and the waits are reckoned at 1.  Whole numbers throughout, in units of 2^-100 of a round.
By hand: the j-th read from the last comes n - 1 - j crossings or so after the first, so the swing is off by that times e; what is
left to it then is 2^j / 2^n wide and lies even about home; so it is on the wrong side with the chance e 2^n (n - 1 - j) / 2^j, and
all of them together come to e 2^n S, S = (n - 1) + (n - 2)/2 + (n - 3)/4 + ... , which is 2n - 4 but for a crumb.
About a second.  Plan and account: plans/swing-byte.md, "Does it scale?".  Tom, 25 Dec 2026."""
import random
ONE = 1 << 100
def right(n, E, u):                                     # E: the pace's error in units of 2^-100; u: the place at the first read
    q = ONE // 4; lo = u // q * q; hi = lo + q; t = 0
    for _ in range(n - 1):
        w = -((lo + hi) // 2 + t) % ONE
        if w >= ONE // 2: w -= ONE
        t += ONE + w
        if (u + t + t * E // ONE) % ONE < ONE // 2: lo = (lo + hi) // 2
        else: hi = (lo + hi) // 2
    return lo <= u < hi
def S(n): return sum((n - 1 - j) / 2 ** j for j in range(n - 1))
def share(n, e, T, m=1):                                # m numbers in a row, all of them right
    E = int(e * ONE); return sum(all(right(n, random.choice((E, -E)), random.getrandbits(100)) for _ in range(m)) for _ in range(T)) / T
if __name__ == '__main__':
    random.seed(25)
    print('with the pace exact, wrong in 2,000 of 32 bits each:', sum(not right(32, 0, random.getrandbits(100)) for _ in range(2000)))
    print('bits in one go | S | pace known to 1 part in, for nine in ten right, by hand | right at that pace, of 10,000 drawn')
    for n in (4, 8, 12, 16, 24, 32):
        e = 0.1 / (2 ** n * S(n)); print('%14d | %5.2f | %.3g | %.3f' % (n, S(n), 1 / e, share(n, e, 10000)))
    print('one more bit asks for a pace steadier by: 8 to 9 bits %.2f, 16 to 17 %.2f, 31 to 32 %.2f' % tuple(2 * S(k + 1) / S(k) for k in (8, 16, 31)))
    e = 0.1 / (256 * S(8))
    print('four bytes in turn at the pace for one: each right %.3f, all four %.3f; at a pace four times as steady, all four %.3f' % (share(8, e, 10000), share(8, e, 4000, 4), share(8, e / 4, 4000, 4)))
