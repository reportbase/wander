"""Z[theta], theta^3 = -theta^2 + 2 theta + 1 (theta = 2cos(2pi/7)); elements (a, b, c) = a + b theta + c theta^2."""
import gmpy2
from gmpy2 import mpz
def mul(x, y):
    a0, a1, a2 = x; b0, b1, b2 = y
    c0 = a0*b0; c1 = a0*b1 + a1*b0; c2 = a0*b2 + a1*b1 + a2*b0; c3 = a1*b2 + a2*b1; c4 = a2*b2
    # theta^3 = 1 + 2t - t^2 ; theta^4 = t*theta^3 = t + 2t^2 - t^3 = -1 - t + 3t^2
    return (c0 + c3 - c4, c1 + 2*c3 - c4, c2 - c3 + 3*c4)
def gal(x):
    # theta -> theta^2 - 2 ; theta^2 -> (theta^2-2)^2 = theta^4 - 4theta^2 + 4 = 3 - t - t^2
    a, b, c = x
    return (a - 2*b + 3*c, -c, b - c)
def adj(x): return mul(gal(x), gal(gal(x)))
def norm(x): return mul(x, adj(x))[0]
# theta1 = 2cos(2pi/7) to many bits, certified by f's sign at two dyadic rationals
def _theta_bits(k):
    gmpy2.get_context().precision = k + 64
    t = 2 * gmpy2.cos(2 * gmpy2.const_pi() / 7)
    lo = mpz(gmpy2.floor(t * mpz(2)**k)); hi = lo + 1
    f = lambda n: n**3 + n*n*(mpz(2)**k) - 2*n*(mpz(2)**(2*k)) - mpz(2)**(3*k)   # 8^k f(n/2^k)
    assert f(lo) < 0 < f(hi), 'theta1 not bracketed'   # f rises through theta1 (largest root)
    return lo
_cache = {}
def theta_lo(k):
    if k not in _cache: _cache[k] = _theta_bits(k)
    return _cache[k]
def s1_interval(x, k):
    """sigma1(x) in [lo, hi] / 2^(2k), exact integers; theta1 in [t, t+1]/2^k"""
    a, b, c = x; t = theta_lo(k); T = mpz(2)**k
    vals = [a*T*T + b*T*tt + c*tt*tt for tt in (t, t + 1)]
    # a quadratic in theta: on [t, t+1] its extreme is at an end unless the vertex is inside; widen by |c| to be safe
    return min(vals) - abs(c), max(vals) + abs(c)
def x1_ge0(x):
    """|sigma1(x)|^2 >= |sigma2 sigma3| = |sigma1(adj x)|, decided by intervals refined until they part; returns (bool,
    whether the bounds on theta had to be narrowed past the first)"""
    y = adj(x)
    k = k0 = max(64, int(max(abs(v) for v in x + y).bit_length()) + 64)
    while True:
        s = s1_interval(x, k); t = s1_interval(y, k)
        if s[0] > 0 or s[1] < 0:
            if t[0] > 0 or t[1] < 0:
                sl, sh = (s if s[0] > 0 else (-s[1], -s[0])); tl, th = (t if t[0] > 0 else (-t[1], -t[0]))
                # compare sl^2 .. sh^2 (scale 2^4k) against tl .. th (scale 2^2k): multiply t by 2^(2k)
                F = mpz(2)**(2*k)
                if sl*sl > th*F: return True, k > k0
                if sh*sh < tl*F: return False, k > k0
        k *= 2
def s1_pos(x):
    k = max(64, int(max(abs(v) for v in x).bit_length()) + 64)
    while True:
        s = s1_interval(x, k)
        if s[0] > 0: return True
        if s[1] < 0: return False
        k *= 2
