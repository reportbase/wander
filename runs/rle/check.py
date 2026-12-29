"""RLE (plans/rle-plan.md): a state of relations only against the usual state of places. python3 -I runs/rle/check.py"""
import random, statistics as st
from fractions import Fraction as F
from mpmath import mp, mpf
E_ = F(24, 25)
def mul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def div(a, b):
    n = b[0]*b[0]+b[1]*b[1]; return ((a[0]*b[0]+a[1]*b[1])/n, (a[1]*b[0]-a[0]*b[1])/n)
def sub(a, b): return (a[0]-b[0], a[1]-b[1])
def dot(a, b): return a[0]*b[0]+a[1]*b[1]

def scene(seed, n=7):
    """thing 0 the round rail, at rest; things 1..n balls. All fractions."""
    rnd = random.Random(seed); q = lambda x: F(round(x*1000), 1000)
    R = F(12); P = [(F(0), F(0))]; V = [(F(0), F(0))]; r = [R]
    while len(P) <= n:
        k = q(rnd.uniform(.7, 1.4)); p = (q(rnd.uniform(-11, 11)), q(rnd.uniform(-11, 11)))
        if dot(p, p) >= (R-k-F(1, 10))**2: continue
        if any(dot(sub(p, P[j]), sub(p, P[j])) <= (k+r[j]+F(1, 10))**2 for j in range(1, len(P))): continue
        P.append(p); r.append(k); V.append((q(rnd.uniform(-1, 1)), q(rnd.uniform(-1, 1))))
    return P, V, r

def relations(P, V, r):
    """the state: every pair against the link from thing 1 to thing 2"""
    n = len(P); L = sub(P[2], P[1]); z = {}; w = {}
    for i in range(n):
        for j in range(i+1, n): z[i, j] = div(sub(P[j], P[i]), L); w[i, j] = div(sub(V[j], V[i]), L)
    s = next(abs(x) for k in sorted(w) for x in w[k] if x != 0)
    w = {k: (a/s, b/s) for k, (a, b) in w.items()}
    return z, w, [x/r[1] for x in r], r[1]**2/dot(L, L)

def when(z, w, c2, inside):
    """the time to |z|² = c2: met from outside closing, or (the rail) from inside opening"""
    a = dot(w, w); b = dot(z, w)
    if a == 0: return None
    if inside:
        d = b*b-a*(dot(z, z)-c2)
        if d < 0: return None
        t = (-b+d**HALF)/a; return t if t > 0 or b > 0 else None
    if b >= 0: return None
    d = b*b-a*(dot(z, z)-c2)
    return (-b-d**HALF)/a if d > 0 else None
HALF = .5
def push(z, w, ki, kj):
    """what the closing gives each, along z itself: no unit vector. Masses as sizes squared, the rail not moved"""
    j = (1+E)*dot(z, w)/dot(z, z)
    mi, mj = ki*ki, kj*kj
    return j, mi, mj

def run_rel(z, w, k, rho, N):
    """no place anywhere: each pair goes on by itself, and a push is told to every pair the pushed one is in"""
    z = dict(z); w = dict(w); n = len(k); log = []
    c2 = {(i, j): rho*((k[0]-k[j])**2 if i == 0 else (k[i]+k[j])**2) for i, j in z}
    while len(log) < N:
        best = None
        for p in z:
            t = when(z[p], w[p], c2[p], p[0] == 0)
            if t is not None and (best is None or t < best[0]): best = (t, p)
        if best is None: break
        t, (i, j) = best; t = max(t, 0*t)
        for p in z: z[p] = (z[p][0]+t*w[p][0], z[p][1]+t*w[p][1])
        Z = z[i, j]; g, mi, mj = push(Z, w[i, j], k[i], k[j])
        fi, fj = (0, 1) if i == 0 else (mj/(mi+mj), mi/(mi+mj))
        for h, f in ((i, g*fi), (j, -g*fj)):
            if not f: continue
            for m in range(n):
                if m == h: continue
                p = (h, m) if h < m else (m, h); s = -f if h < m else f
                w[p] = (w[p][0]+s*Z[0], w[p][1]+s*Z[1])
        log.append((i, j))
    return log, z

def run_place(P, V, r, N):
    P = list(P); V = list(V); n = len(P); log = []
    prs = [(i, j) for i in range(n) for j in range(i+1, n)]
    while len(log) < N:
        best = None
        for i, j in prs:
            c = r[0]-r[j] if i == 0 else r[i]+r[j]
            t = when(sub(P[j], P[i]), sub(V[j], V[i]), c*c, i == 0)
            if t is not None and (best is None or t < best[0]): best = (t, i, j)
        if best is None: break
        t, i, j = best; t = max(t, 0*t)
        P = [(p[0]+t*v[0], p[1]+t*v[1]) for p, v in zip(P, V)]
        Z = sub(P[j], P[i]); g, mi, mj = push(Z, sub(V[j], V[i]), r[i], r[j])
        fi, fj = (0, 1) if i == 0 else (mj/(mi+mj), mi/(mi+mj))
        if fi: V[i] = (V[i][0]+g*fi*Z[0], V[i][1]+g*fi*Z[1])
        V[j] = (V[j][0]-g*fj*Z[0], V[j][1]-g*fj*Z[1]); log.append((i, j))
    return log, P

def cast(x, f):
    if isinstance(x, dict): return {k: cast(v, f) for k, v in x.items()}
    if isinstance(x, (list, tuple)): return type(x)(cast(v, f) for v in x)
    return f(x)
big = lambda q: mpf(q.numerator)/q.denominator
same = lambda a, b: next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))

print("1. seven numbers leave no trace (fractions)")
bad = 0; T = [F(3, 5), F(4, 5)]
for s in range(20):
    P, V, r = scene(s); a = relations(P, V, r)
    mv = lambda X, d: [(x+d[0], y+d[1]) for x, y in X]
    tn = lambda X: [mul(x, T) for x in X]
    sc = lambda X, k: [(x*k, y*k) for x, y in X]
    for name, b in (("moved", (mv(P, (F(17), F(-5, 3))), V, r)), ("set going", (P, mv(V, (F(2, 7), F(9))), r)),
                    ("turned", (tn(P), tn(V), r)), ("larger", (sc(P, F(11, 3)), V, [x*F(11, 3) for x in r])), ("faster", (P, sc(V, F(13, 2)), r))):
        if relations(*b) != a: bad += 1; print("  differs:", s, name)
P, V, r = scene(0)
print("  20 scenes, five changes of seven numbers:", bad, "differ")

print("2. the same play, 200 digits")
mp.dps = 200; E = big(E_); HALF = mpf(1)/2; N = 80; ok = 0; worst = mpf(0); logs = []
for s in range(20):
    P, V, r = scene(s); L = cast(sub(P[2], P[1]), big)
    A, z = run_rel(*cast(relations(P, V, r), big), N); B, Q = run_place(*cast((P, V, r), big), N)
    d = max(abs(x-y) for p in z for x, y in zip(z[p], div(sub(Q[p[1]], Q[p[0]]), L)))
    worst = max(worst, d); ok += A == B and len(A) == N and d < mpf(10)**-30; logs.append(A)
print("  scenes alike:", ok, "of 20; largest difference in z", mp.nstr(worst, 2))
print("  contacts between balls, of 80:", st.median(sum(i > 0 for i, _ in l) for l in logs), "in the middle scene")

print("3. ordinary floating point: contacts in the right order")
E = float(E_); HALF = .5; res = {"relations": [], "places, rail's centre": [], "places, a million rails off": [], "relations, from those": []}
for s in range(20):
    P, V, r = scene(s); far = [(x+12*10**6, y+12*10**6) for x, y in P]
    pf, vf, rf, ff = (cast(x, float) for x in (P, V, r, far))
    res["relations"].append(same(run_rel(*relations(pf, vf, rf), N)[0], logs[s]))
    res["places, rail's centre"].append(same(run_place(pf, vf, rf, N)[0], logs[s]))
    res["places, a million rails off"].append(same(run_place(ff, vf, rf, N)[0], logs[s]))
    res["relations, from those"].append(same(run_rel(*relations(ff, vf, rf), N)[0], logs[s]))
for k, v in res.items(): print(f"  {k:30s} middle {st.median(v):5}  least {min(v)}  most {max(v)}")

print("4. what cannot be dropped: the turning")
mp.dps = 50; E = big(E_); HALF = mpf(1)/2; part = 0; alike = 0; first = []
for s in range(20):
    P, V, r = scene(s); V2 = [(v[0]-p[1]/5, v[1]+p[0]/5) for p, v in zip(P, V)]
    n = len(P); prs = [(i, j) for i in range(n) for j in range(i+1, n)]
    alike += all(dot(sub(P[j], P[i]), sub(V[j], V[i])) == dot(sub(P[j], P[i]), sub(V2[j], V2[i])) for i, j in prs)
    A = run_place(*cast((P, V, r), big), N)[0]; B = run_place(*cast((P, V2, r), big), N)[0]
    k = same(A, B); part += k < N; first.append(k)
print("  every distance and its rate alike (exact):", alike, "of 20; scenes that part:", part, "of 20, first at contact", st.median(first)+1, "in the middle scene")
