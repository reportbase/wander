"""The Cauchy note (papers/cauchy-note.tex, plans/cauchy-note.md): its statements tried on cases, and what fails when a
hypothesis is dropped. Checks on cases and no proof; nothing here is evidence about the world."""
import cmath, random
from math import gcd, tan, atan, pi, cos, sin, isclose, sqrt
import sympy as sp
random.seed(1)

print("1. The Proposition (K = 1 run too)")
# conjugates of every rotation with orbits of exactly 2K points: which have 0 and infinity half way round from each other?
def mob(M, z): return (M[0][0]*z + M[0][1], M[1][0]*z + M[1][1])
def rot(t): return [[cos(t), sin(t)], [-sin(t), cos(t)]]                     # s -> (s + tan t)/(1 - s tan t)
mul = lambda A, B: [[sum(A[i][k]*B[k][j] for k in (0, 1)) for j in (0, 1)] for i in (0, 1)]
n = bad = hit = 0
for K in range(1, 13):
    for j in range(1, 2*K):
        if gcd(j, 2*K) > 1: continue
        for _ in range(20):
            c = random.choice([.2, .5, 1, 3]); m = random.choice([0, 0, 1, -2])   # carries the rotation to centre m, scale c
            A, B = [[c, m], [0, 1]], [[1, -m], [0, c]]
            G = mul(A, mul(rot(pi*j/(2*K)), B)); H = [[1, 0], [0, 1]]
            for _ in range(K): H = mul(H, G)
            size = max(abs(x) for r in H for x in r)
            half = abs(H[1][1])/size < 1e-9                                  # g^K(0) = infinity
            swap = half and abs(H[0][0])/size < 1e-9 and isclose(H[0][1]/H[1][0], -c*c, rel_tol=1e-9)
            n += 1; hit += half; bad += (half != (m == 0)) or (half and not swap)
print(f"   {n} steps of order 2K, K = 1 to 12: g^K(0) = infinity in {hit}, just those with centre 0, and there g^K(s) = -c^2/s; exceptions {bad}")
print("   product of the places tan(pi i/2K), 0 < i < K, K = 2 to 12, less 1, at most:",
      f"{max(abs(float(sp.prod([sp.tan(sp.pi*i/(2*K)).evalf(30) for i in range(1, K)])) - 1) for K in range(2, 13)):.0e}")

print()
print("2. Theorem (b): X, R(X) and T(X) alike, one K, R the turn by pi/K (the step twice)")
def nullity(N, K):
    """How many signed measures on the N points x = i/N of the circle (s = tan pi x) both maps leave as they are."""
    rows = []
    for i in range(N):
        r = [0]*N; r[i] += 1; r[(i - N//K) % N] -= 1; rows.append(r)          # the turn by pi/K
        r = [0]*N; r[i] += 1
        for k in range(N):
            if K*k % N == i: r[k] -= 1                                       # the K-fold map, pushed forward
        rows.append(r)
    return N - sp.Matrix(rows).rank()
print("   measures on finitely many points kept by both:", {(K, N): nullity(N, K) for K in (2, 3, 4, 5) for N in (2*K, 4*K, 6*K)})
print("   so no law on such points is; kept by one map alone:")
print("      the step only: density 1 + cos(4K theta)/2 in theta; T only: all the mass at s = 0")
for K in (2, 3, 5):
    f = lambda x: 1 + .5*cos(4*K*x)
    M = 20000; step = max(abs(f(x + pi/2/K) - f(x)) for x in (pi*i/M for i in range(M)))
    push = lambda y: sum(f((y + pi*i)/K) for i in range(K))/K
    print(f"      K = {K}: the first moves by {step:.0e} under the step and by {max(abs(push(y) - f(y)) for y in (pi*i/500 for i in range(500))):.3f} under T")

from fractions import Fraction as F
from itertools import product
p = F(1, 5)
def word(w):
    """The leaning digits: d1, d2 fair, d_(n+2) = d_n with chance p."""
    m = F(1, 4) if len(w) > 1 else F(1, 2)
    for a, b in zip(w, w[2:]): m *= p if a == b else 1 - p
    return m
same = all(word((0,) + w) + word((1,) + w) == word(w) for n in range(1, 11) for w in product((0, 1), repeat=n))
print("   digits that lean on the last but one, chance 1/5: unchanged by T on words up to 10:", same,
      "; the four arcs", {str(word(w)) for w in product((0, 1), repeat=2)}, "; 000 has", word((0, 0, 0)), "and not 1/8")

print()
print("3. Theorem (c): one K and a third coordinate")
import numpy as np
def group(K, cap=3000):
    c, d = cos(pi/2/K), sin(pi/2/K)
    A = np.array([[c, -d, 0], [d, c, 0], [0, 0, 1]]); B = np.array([[1, 0, 0], [0, c, -d], [0, d, c]])
    key = lambda M: tuple(np.round(M, 6).ravel() + 0.0)
    seen = {key(np.eye(3)): np.eye(3)}; todo = [np.eye(3)]
    while todo and len(seen) < cap:
        M = todo.pop(0)
        for G in (A, B):
            P = G @ M; k = key(P)
            if k not in seen: seen[k] = P; todo.append(P)
    return len(seen), not todo
for K in (1, 2, 3, 4, 7): 
    k, done = group(K); print(f"   K = {K}: the two turns generate {k if done else 'more than '+str(k-1)} turns" + (" (the cube's 24)" if done else ""))
print("   K = 1 keeps the four directions (1 : +-1 : +-1), each a quarter: the ratios are then +-1 and not Cauchy")

print()
print("4. What the hypotheses do")
al, s = sp.symbols("alpha s", real=True)
m, c = -al/2, sp.sqrt(1 - al**2/4)
print("   1/(1 + alpha s + s^2) is the Cauchy's shape at centre -alpha/2, scale sqrt(1 - alpha^2/4):",
      sp.simplify((s - m)**2 + c**2 - (1 + al*s + s**2)) == 0)
r = 3
rng = np.random.default_rng(1); u, v = rng.standard_normal((2, 10**6)); rho = .6; q = (rho*u + sqrt(1 - rho*rho)*v)/u
f = lambda x: (atan((x - rho)/sqrt(1 - rho*rho)) + pi/2)/pi
print("   ratio of normals with correlation 0.6 (synthetic) against alpha = -1.2, largest gap in the distribution function at 5 points:",
      f"{max(abs((q <= x).mean() - f(x)) for x in (-1, 0, .6, 1, 3)):.4f}")
print(f"   s^{r} in place of s: places keep their weights and the exchange, the step is no longer fractional linear;")
print("      its K = 4 places:", ", ".join(f"{tan(pi*i/8)**r:.4f}" for i in (1, 2, 3)), "against", ", ".join(f"{tan(pi*i/8):.4f}" for i in (1, 2, 3)))

print()
print("5. The same in the paper's form of the handover, h(s) = (s - 1/s)/2, on both sides of home (its section 5)")
h = lambda x: sp.simplify((x - 1/x)/2)
q3 = 1/sp.sqrt(3)
print("   h(-1/s) - h(s) =", sp.simplify(h(-1/s) - h(s)), "; h(1/sqrt 3) =", h(q3), "; h(-1/sqrt 3) =", h(-q3), "; h at the horizon:", sp.limit((s - 1/s)/2, s, sp.oo))
def kept(N, names):
    """Measures kept on the N ratios tan(pi i/N): h is i -> 2i + N/2, the change of names i -> i + N/2."""
    rows = []
    for to in [lambda i: 2*i + N//2] + ([lambda i: i + N//2] if names else []):
        M = sp.zeros(N, N)
        for i in range(N): M[i, i] -= 1; M[to(i) % N, i] += 1
        rows.append(M)
    return N - sp.Matrix.vstack(*rows).rank()
print("   measures on N ratios kept by h alone:", {N: kept(N, False) for N in (6, 8, 12, 14, 24, 30)})
print("   and by the change of names as well:  ", {N: kept(N, True) for N in (6, 8, 12, 14, 24, 30)})
