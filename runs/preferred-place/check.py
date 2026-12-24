"""What is left when some place is preferred? Exact mathematics; nothing here is evidence about the world."""
import sympy as sp, math, itertools
print("1. Put in only that none of the three members is preferred, and that each read between two of them has K places alike.")
print("   One step about c is a turn by 1/(4K) of a round, with c's part left alone; one step about a is the same for b and c.")
x = sp.symbols("x")
for K in range(1, 13):
    half = sp.cos(sp.pi/(4*K))**2                      # cosine of half the turn that the two steps make together
    assert abs(float(half) - (1 + math.cos(math.pi/(2*K)))/2) < 1e-14
    p = sp.Poly(sp.minimal_polynomial(1 + sp.cos(sp.pi/(2*K)), x), x)       # 2 cos(half turn); an ordinary turn of finite order needs leading coefficient 1
    if K < 6 or K == 12: print(f"   K = {K:2}: twice that cosine solves {p.as_expr()} = 0", "-> a third of a round, home after 3" if K == 1 else "-> leading coefficient not 1, so it never comes home")
    assert (p.LC() == 1) == (K == 1)
print("   every K: 2 cos(half) = 1 + cos(pi/2K); were it to come home, cos(pi/2K) would be an algebraic integer whose conjugates are all under 1 in size, so 0, which is K = 1 only")

def mul(A, B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)) for i in range(3))
def rot(ax, t):
    c, s = math.cos(t), math.sin(t); i, j = [(1, 2), (2, 0), (0, 1)][ax]; M = [[float(p == q) for q in range(3)] for p in range(3)]
    M[i][i] = M[j][j] = c; M[i][j] = -s; M[j][i] = s; return tuple(map(tuple, M))
def key(M): return tuple(round(v, 6) + 0. for r in M for v in r)
Q = [rot(i, math.pi/2) for i in range(3)]; seen = {key(rot(0, 0)): rot(0, 0)}; new = list(seen.values())
while new:
    nx = []
    for M in new:
        for q in Q:
            N = mul(q, M)
            if key(N) not in seen: seen[key(N)] = N; nx.append(N)
    new = nx
print("   the renamings alone (K = 1, no read):", len(seen), "turns in all, so there a place can be preferred")

print()
print("2. The places the steps carry a to, at K = 2: how far the farthest place is from one of them (degrees)")
S = [rot(i, math.pi/4) for i in range(3)]; pts = {(1., 0., 0.)}; layer = pts
probe = []; g = math.pi*(3 - 5**.5)
for n in range(1500):
    z = 1 - (2*n + 1)/1500; r = math.sqrt(1 - z*z); probe.append((r*math.cos(g*n), r*math.sin(g*n), z))
for depth in range(1, 9):
    out = set()
    for p in layer:
        for M in S:
            q = tuple(round(sum(M[i][k]*p[k] for k in range(3)), 9) + 0. for i in range(3))
            if q not in pts: out.add(q)
    pts |= out; layer = out
    if depth in (2, 4, 6, 8):
        P = list(pts); far = min(max(a*b for a, b in zip(u, v)) if 0 else max(u[0]*v[0] + u[1]*v[1] + u[2]*v[2] for v in P) for u in probe)
        print(f"   {depth} steps: {len(pts):5} places, none farther than {math.degrees(math.acos(min(1, far))):.1f}")

print()
print("3. K places on one read only, the one about c. Then c can stand apart")
s, z, e = sp.symbols("s z epsilon", positive=True); G = sp.Function("g")
print("   with every K about c, the steps leave a weight g(z) dz d(turn), g free, z being c's part. The law of b/a at every z:", sp.simplify(sp.diff(sp.atan(s), s)), "times g(z): the pair's law does not move")
print("   how c stands to the other two is g, and nothing here fixes it: even at g = 1; g = 2z leaves c's part with median", sp.sqrt(sp.Rational(1, 2)), "in place of 1/2")

print()
print("4. No read at all, only the names alike: a weight that is the same under every renaming, 1/(a^4 + b^4 + c^4)^(3/4)")
def quart(h):
    f = lambda t: (math.cos(t)**4 + math.sin(t)**4 + h**4)**-.75; n = 20000; d = math.pi/2/n; c = [0.]
    for i in range(n): c.append(c[-1] + f((i + .5)*d)*d)
    out = []
    for q in (.25, .5):
        i = next(i for i, v in enumerate(c) if v >= q*c[-1] - 1e-15); out.append(math.tan((i - (c[i] - q*c[-1])/(c[i] - c[i-1]))*d))
    return out
for h in (0, 1, 3): 
    a, b = quart(h); print(f"   c at {h} times the other two together: the pair's quarter place {a:.4f}, its median {b:.4f}")
print("   the median stays at the nexus and the other places move with c, so a, b beside c is not the same pair (R1742)")

print()
print("5. All three alike and K places on each read, but by the lemniscate's rule in place of the turn (K = 2)")
def dT(t):                                              # its own time along the read, x^2 + y^2 + x^2 y^2 = 1, x/y = tan t
    c, s = math.cos(t), math.sin(t)
    # x = R s, y = R c, R^2 + R^4 s^2 c^2 = 1
    q = (s*c)**2; R2 = 1. if q < 1e-14 else (math.sqrt(1 + 4*q) - 1)/(2*q); xx = math.sqrt(R2)*s
    dq = 2*s*c*(c*c - s*s); dR2 = -R2*R2*dq/(1 + 2*R2*q)
    return R2*c*(1 + 0*q) and (math.sqrt(R2)*c + s*dR2/(2*math.sqrt(R2)))/math.sqrt(max(1e-300, 1 - xx**4)) if s < .8 else dT(math.pi/2 - t)
n = 4000; d = math.pi/2/n; C = [0.]
for i in range(n): C.append(C[-1] + d/6*(dT(i*d) + 4*dT((i + .5)*d) + dT((i + 1)*d)))
W = C[-1]
def F(t):
    k = math.floor(t/(math.pi/2)); u = t - k*math.pi/2; i = min(n - 1, int(u/d)); a = u - i*d
    return k + (C[i] + a/6*(dT(i*d) + 4*dT(i*d + a/2) + dT(i*d + a)))/W
def Finv(v):
    k = math.floor(v); t = k*math.pi/2 + (v - k)*math.pi/2
    for _ in range(40):
        u = t - math.floor(t/(math.pi/2))*math.pi/2; h = (F(t) - v)*W/dT(u); t -= h
        if abs(h) < 1e-14: break
    return t
print(f"   its quarter place, as a ratio: {math.tan(Finv(.25)):.4f} (the lemniscate's 0.3646)")
def step(ax, p, lem):
    i, j = [(1, 2), (2, 0), (0, 1)][ax]; r = math.hypot(p[i], p[j]); t = math.atan2(p[j], p[i])
    t = Finv(F(t) + .5) if lem else t + math.pi/4; q = list(p); q[i] = r*math.cos(t); q[j] = r*math.sin(t); return q
import random
def grow(lem, seed, n=3000, eps=1e-6):
    """two near places through the same n steps, drawn from the three members' at random; growth per step of their distance"""
    R = random.Random(seed); p = [R.gauss(0, 1) for _ in range(3)]; l = math.sqrt(sum(v*v for v in p)); p = [v/l for v in p]
    q = [p[0] + eps, p[1], p[2]]; l = math.sqrt(sum(v*v for v in q)); q = [v/l for v in q]; tot = 0.; d0 = math.dist(p, q)
    for _ in range(n):
        a = R.randrange(3); p = step(a, p, lem); q = step(a, q, lem); d1 = math.dist(p, q); tot += math.log(d1/d0)
        q = [p[i] + (q[i] - p[i])*eps/d1 for i in range(3)]
        for v in (p, q):
            l = math.sqrt(sum(w*w for w in v)); v[:] = [w/l for w in v]
        d0 = math.dist(p, q)
    return tot/n
for lem in (False, True):
    N = 30000; g = [N*grow(lem, k, N) for k in range(4)]
    print(f"   two near places, 30,000 steps, four runs: {'lemniscate' if lem else 'the turn  '} their distance is multiplied by e to the", ", ".join(f"{v + 0:.2f}" for v in g))
print("   a nearness that is kept bounds that factor once for all. Under the lemniscate's steps (each other member's part held, by a^2 + b^2) it wanders far: computed, not proved")
