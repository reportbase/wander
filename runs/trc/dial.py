"""The dial on Z[theta], theta = 2cos(2pi/7): the two-rectangle domain F and its digits, in integers."""
from ring import mul, gal, adj, norm, x1_ge0, s1_pos, mpz
TH = (mpz(0), mpz(1), mpz(0))
V = gal(TH); U = gal(V)                          # v = g(theta), u = g^2(theta), units
def inv(e): n = norm(e); a = adj(e); return a if n == 1 else tuple(-t for t in a)
Ui, Vi = inv(U), inv(V)
def power(e, k):
    r = (mpz(1), mpz(0), mpz(0)); b = e if k >= 0 else inv(e)
    for _ in range(abs(k)): r = mul(r, b)
    return r
UVi = mul(Ui, Vi)
CAND = [(0, 0), (0, 1), (1, 0), (1, 1), (-1, 0), (-1, 1), (1, -1), (-2, 1), (-2, 0)]   # by frequency, from the geometry
SHIFT = {mn: mul(power(U, -mn[0]), power(V, -mn[1])) for mn in CAND}
class Counter_:
    n = 0          # tests of size
    narrowed = 0   # tests whose bounds on theta were narrowed past the first
def t1(x):
    Counter_.n += 1
    r, nar = x1_ge0(x); Counter_.narrowed += nar
    return r
def inF(d):
    """x in F = [-c, a-c) x [0, d) u [a-c, a) x [0, b), every edge a unit's coordinate"""
    if not t1(gal(d)): return False                     # x2 >= 0
    if not t1(mul(d, Vi)): return False                 # x1 >= -c = x1(v): x1(d v^-1) >= 0
    if not t1(mul(d, UVi)):                             # x1 < a - c: lower rectangle, height d
        return not t1(gal(mul(d, Vi)))                  # x2 < d
    if t1(mul(d, Ui)): return False                     # x1 >= a: outside
    return not t1(gal(mul(d, Ui)))                      # x2 < b
def digits(g, m):
    out = []
    for _ in range(m):
        g = mul(g, g)
        for mn in CAND:
            d = mul(g, SHIFT[mn])
            if inF(d): out.append((mn[0] & 1, mn[1] & 1)); g = d; break
        else: raise RuntimeError('no translate in F')
    return out
