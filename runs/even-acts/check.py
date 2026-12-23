"""What makes acts even. Exact mathematics and scenes made by hand; no data. Seed 29.
A record of two things' acts is a word: whose act came next. 'Even against each other' means some spacing keeps the order and makes
each thing's acts evenly spaced, each at a pace of its own, the acts before the record and after it kept outside it: both were going on
all along. (Left out, a thing may begin or stop inside the record, and the first run, which left it out, let 2 to 1,710 more orders through.)"""
import sys, itertools
from fractions import Fraction as F
from math import log, pi, sqrt
import numpy as np
from scipy.optimize import linprog
from scipy.integrate import quad
rng = np.random.default_rng(29)

def balanced(w):
    """no two stretches of one length differ by more than one in how many are b's"""
    S = np.r_[0, np.cumsum(w)]
    return all(np.ptp(S[L:]-S[:-L]) <= 1 for L in range(1, len(w)))
def cut(P, a, b, c):
    """the part of polygon P with a x + b y + c >= 0, in fractions"""
    Q = []
    for (x, y), (u, v) in zip(P, P[1:]+P[:1]):
        s, t = a*x+b*y+c, a*u+b*v+c
        if s >= 0: Q.append((x, y))
        if s*t < 0: k = s/(s-t); Q.append((x+k*(u-x), y+k*(v-y)))
    return Q
def even2(w):
    """a's acts at 0, 1, 2, ...; b's at c, c + r, ...: is there a (c, r), r > 0, with this order, strictly? The (c, r) that keep it are a polygon."""
    M = F(4*len(w)); P = [(-M*M, F(0)), (M*M, F(0)), (M*M, M*M), (-M*M, M*M)]
    na = nb = 0; seq = []
    for l in w:
        seq.append((l, nb if l else na)); nb += l; na += 1-l
    if na < 2 or nb < 2: return True                       # one act alone has no pace: any place will do
    f, l = seq[0][0], seq[-1][0]                            # the other's act before the first comes earlier still, its act after the last later
    more = [((1-f, -1), (f, 0)), ((l, (nb if l else na)-1), (1-l, na if l else nb))]
    for (l, i), (m, j) in list(zip(seq, seq[1:]))+more:
        if l == m: continue                                # its own acts are in order by r > 0
        P = cut(P, F(1), F(j), F(-i)) if m else cut(P, F(-1), F(-i), F(j))
        if len(P) < 3: return False
    return abs(sum(x*v-u*y for (x, y), (u, v) in zip(P, P[1:]+P[:1]))) > 0
print('1. TWO THINGS, THE ORDER ALONE: is the word balanced, and can both be even (exact, every word)')
phi = lambda m: sum(1 for k in range(1, m+1) if np.gcd(k, m) == 1)
for n in range(2, 14):
    W = list(itertools.product((0, 1), repeat=n)); b = [balanced(np.array(w)) for w in W]; e = [even2(w) for w in W]
    print(f'   {n:>2} acts: {len(W):>5} orders, {sum(b):>4} balanced (formula {1+sum((n+1-k)*phi(k) for k in range(1, n+1)):>4}), {sum(e):>4} can both be even, disagree {sum(x != y for x, y in zip(b, e))}')

print('2. THREE THINGS: every pair even against each other, and all three at once')
def evenk(w, who):
    """can the things in `who` all be even, the record's first and last acts, whoever's they are, marking its two ends"""
    k = 3; n = [w.count(i) for i in range(k)]; c = [0]*k; pos = []
    for l in w: pos.append((l, c[l])); c[l] += 1
    seq = [p for p in pos if p[0] in who]; A = []
    def later(p, q):                                       # q after p, by at least the slack
        r = np.zeros(2*k+3); r[2*p[0]] += 1; r[2*p[0]+1] += p[1]; r[2*q[0]] -= 1; r[2*q[0]+1] -= q[1]; r[-1] = 1; A.append(r)
    for p, q in zip(seq, seq[1:]): later(p, q)
    for i in who:                                          # each one's act before the record comes before its start s, its next after its end e
        r = np.zeros(2*k+3); r[2*i] += 1; r[2*i+1] -= 1; r[2*k] -= 1; r[-1] = 1; A.append(r)
        r = np.zeros(2*k+3); r[2*i] -= 1; r[2*i+1] -= n[i]; r[2*k+1] += 1; r[-1] = 1; A.append(r)
    l, i = seq[0]; r = np.zeros(2*k+3); r[2*k] += 1; r[2*l] -= 1; r[2*l+1] -= i; r[-1] = 0 if pos[0] == seq[0] else 1; A.append(r)
    l, i = seq[-1]; r = np.zeros(2*k+3); r[2*k+1] -= 1; r[2*l] += 1; r[2*l+1] += i; r[-1] = 0 if pos[-1] == seq[-1] else 1; A.append(r)
    s = linprog(np.r_[np.zeros(2*k+2), -1], A_ub=np.array(A), b_ub=np.zeros(len(A)), bounds=[(None, None), (0, None)]*k+[(None, None)]*2+[(None, 1)], method='highs')
    return s.status == 0 and -s.fun > 1e-6
pairs = ((0, 1), (0, 2), (1, 2))
ok = lambda w: all(balanced(np.array([x == j for x in w if x in (i, j)], int)) for i, j in pairs)
W = [(0,)]
for n in range(2, 13):                                     # grown an act at a time; one of each renaming
    W = [w for w in (v+(x,) for v in W for x in range(3) if x <= max(v)+1) if ok(w)]
    full = [w for w in W if min(w.count(i) for i in range(3)) >= 2]
    if not full: continue
    pr = [w for w in full if all(evenk(w, q) for q in pairs)]; bad = [w for w in pr if not evenk(w, (0, 1, 2))]
    print(f'   {n:>2} acts: every pair balanced {len(full):>4}, every pair even within the record {len(pr):>4}, of these not all three at once {len(bad):>3}',
          ' '.join(''.join('abc'[x] for x in w) for w in bad[:2]))

print('3. HOW FAR OFF, BY ORDER ALONE: the most two stretches of L acts differ in how many are b\'s (100,000 acts)')
N = 200000; r = (5**.5-1)/2
word = lambda A, B: (np.argsort(np.r_[A, B], kind='stable') >= len(A)).astype(int)[:100000]
off = lambda w, L: int(np.ptp(np.cumsum(np.r_[0, w])[L:]-np.cumsum(np.r_[0, w])[:-L]))
ret = np.arange(1, N+1)*1.
wob = lambda s: ret/s+.3*rng.uniform(-1, 1, N)/s           # comes back to its place, each act off by a little, not carried on
met = lambda s: np.cumsum(rng.exponential(1/s, N))         # each gap begins from the last act
add = lambda s: np.cumsum(1+.3*rng.uniform(-1, 1, N))/s    # rounds each off by a little, begun from the last act
Ls = (10, 100, 1000, 10000)
for nm, A, B in (('two that come back', ret, ret/r), ('two, each act off, not carried', wob(1), wob(r)), ('two, rounds off and carried', add(1), add(r)),
                 ('one comes back, one by meetings', ret, met(r)), ('two by meetings', met(1), met(r))):
    w = word(A, B); print(f'   {nm:<34}', '  '.join(f'L={L}: {off(w, L):>4}' for L in Ls))

print('4. MANY MEETINGS COUNTED: how widely the time of the n-th act is spread, half its middle spread over its middle (400 runs)')
def spread(g):
    out = []
    for n in (100, 1000, 10000, 100000):
        T = np.array([g(n).sum() for _ in range(400)]); q = np.percentile(T, (25, 50, 75)); out.append((n, (q[2]-q[0])/2/q[1], q[1]))
    return out
for nm, g, f in (('gaps memoryless', lambda n: rng.exponential(1, n), .6745), ('gaps even in 0 to 2', lambda n: rng.uniform(0, 2, n), .6745/3**.5),
                 ("gaps by the stage's own law", lambda n: abs(rng.standard_cauchy(n)), None)):
    print(f'   {nm:<28}', '  '.join(f'n={n}: {s:.4f}'+(f' ({f/n**.5:.4f})' if f else f' (x ln n = {s*log(n):.2f}; time/(n ln n) {m/n/log(n):.3f})') for n, s, m in spread(g)))
print(f'   2/pi = {2/pi:.3f}')

print('5. COMING BACK SMALLER: the pull grows as the n-th power of the distance; the round against the size, and when the nexus is met')
def quarter(n, A, u0=0.):
    """time from x = u0 A out to x = A under x\'\' = -x^n; x = A(1 - y^2) takes the end\'s root out"""
    f = lambda y: 2*A*y/sqrt(2*A**(n+1)/(n+1)*(1-(1-y*y)**(n+1))) if y else 2*A/sqrt(2*A**(n+1)*1.)
    return quad(f, 0, sqrt(1-u0), epsabs=1e-13, epsrel=1e-13)[0]
for n in (0, .5, 1, 2, 3):
    lo, hi = 0., 1.
    for _ in range(80):
        m = (lo+hi)/2; lo, hi = (m, hi) if 1-m**(n+1) > m*m else (lo, m)
    print(f'   n = {n:<3}: round at size 1/2 over round at size 1 = {quarter(n, .5)/quarter(n, 1.):.6f} (2^((n-1)/2) = {2**((n-1)/2):.6f}); the nexus falls at {quarter(n, 1., lo)/quarter(n, 1.):.6f} of the quarter from the far end')
print('   a swing with drag, x\'\' = -x - 2g x\': home is crossed at even times, to the last digit held, while the size falls')
for g in (.01, .1, .5):
    w = sqrt(1-g*g); d = lambda t: np.exp(-g*t)*np.sin(w*t)
    t = []; 
    for k in range(1, 9):
        a, b = (k-.4)*pi/w, (k+.4)*pi/w
        for _ in range(100): m = (a+b)/2; a, b = (m, b) if d(a)*d(m) > 0 else (a, m)
        t.append(a)
    print(f'   g = {g:<4}: gaps between crossings {min(np.diff(t)):.12f} to {max(np.diff(t)):.12f}; size after 8 crossings {np.exp(-g*t[-1]):.6f}')
print('   by order alone, two of them, each losing 1 part in 200 of its size a round (rounds at rates 1 and 0.618): the most two stretches of L acts differ')
for n in (0, 1, 3, -2):
    q = .995; gap = q**(np.arange(2000)*(1-n)/2)
    A, B = np.cumsum(gap), np.cumsum(gap)/r; T = min(A[-1], B[-1]); w = word(A[A <= T], B[B <= T])
    C = np.arange(1, 2001)*1.; w2 = word(A[A <= min(T, 2000)], C[C <= min(T, 2000)])
    print(f'   n = {n:>2}: against each other', [off(w, L) for L in (10, 100) if L < len(w)], ' against one that comes back whole', [off(w2, L) for L in (10, 100) if L < len(w2)])
