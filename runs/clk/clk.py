# CLK run 1: the clock as the bridge between the continuous and the discrete.
# Predictions in plans/clk-plan.md, committed before this file. Run: python3 runs/clk/clk.py [H B L J G]
import sys, math, random
from fractions import Fraction as Fr
from mpmath import mp, mpf, atan, atan2, pi as mpi

WANT = set(sys.argv[1:]) or set('HBLJG')
def head(s): print('\n==', s)

# ---------------------------------------------------------------- H: the heat trail
if 'H' in WANT:
    head('H: the heat trail, a sweep stepped by one rational slope')
    mp.dps = 60
    for (n_, d_) in [(1, 2), (1, 3), (2, 7), (3, 4), (1, 1)]:
        a = Fr(n_, d_)
        q, p = 1, 0
        step_heat = 2 / mpi * atan(mpf(n_) / d_)
        worst = mpf(0); first_cross = None; corner = []; horizon = []
        prev = mpf(0)
        for n in range(1, 10001):
            q, p = q * d_ - p * n_, q * n_ + p * d_
            if n <= 1000:
                ang = atan2(mpf(p), mpf(q))          # the DHV's check, not part of the trail
                dang = (ang - prev) % (2 * mpi)
                worst = max(worst, abs(2 / mpi * dang - step_heat))
                prev = ang
            if p == q: corner.append(n)
            if q == 0: horizon.append(n)
            if first_cross is None and q <= 0: first_cross = n
        pred = math.ceil((math.pi / 2) / math.atan(float(a)))
        print(f'a={a}: H1 worst heat departure {mp.nstr(worst, 3)}; H2 corner at {corner[:3]}, horizon at {horizon[:3]};'
              f' H3 first crossing n={first_cross}, ceil((pi/2)/atan a)={pred}')
    # H4: bunching at a = 1/100, s <= 10
    a = Fr(1, 100); q, p = 1, 0; worst = 0; s_prev = Fr(0)
    while True:
        q, p = q * 100 - p, q + p * 100
        s = Fr(p, q)
        if s > 10 or q <= 0: break
        r = float((s - s_prev) / ((1 + s_prev ** 2) * a))
        worst = max(worst, abs(r - 1)); s_prev = s
    print(f'H4: max |gap/((1+s^2)a) - 1| for s <= 10 at a = 1/100: {worst:.4f}  (exact gap a(1+s^2)/(1-as))')

# ---------------------------------------------------------------- B: Bondi's k-calculus
if 'B' in WANT:
    head('B: two clocks and a signal, exact fractions')
    ok = True
    for k in [Fr(1), Fr(2), Fr(3, 2), Fr(5, 3), Fr(1, 2), Fr(7, 4)]:
        t1 = Fr(3); tB = k * t1; t2 = k * tB
        g = (k + 1 / k) / 2
        b1 = (tB * tB == t1 * t2) and ((t1 + t2) / 2 == g * tB)
        beta = (k * k - 1) / (k * k + 1); ig2 = 4 * k * k / (1 + k * k) ** 2
        b2 = (ig2 == 1 - beta * beta) and (1 / (g * g) == ig2)
        kk = 1 / k; beta_k = (kk * kk - 1) / (kk * kk + 1); g_k = (kk + 1 / kk) / 2
        b3 = (beta_k == -beta) and (g_k == g) and (((t1 + t2) / 2 == tB) == (k == 1))
        T = Fr(5); home = T * (k + 1 / k)
        b4 = home >= 2 * T and ((home == 2 * T) == (k == 1))
        print(f'k={k}: tau_B={tB}=sqrt({t1}*{t2})  radar time={(t1+t2)/2}  gamma={g}  beta={beta}  B1 {b1} B2 {b2} B3 {b3} B4 {b4}')
        ok &= b1 and b2 and b3 and b4
    k12, k23 = Fr(3, 2), Fr(5, 4)
    b12 = (k12**2 - 1) / (k12**2 + 1); b23 = (k23**2 - 1) / (k23**2 + 1); k13 = k12 * k23
    b13 = (k13**2 - 1) / (k13**2 + 1)
    comp = b13 == (b12 + b23) / (1 + b12 * b23)
    print(f'B4 composition: k13 = k12*k23 = {k13}; beta13 = velocity addition of beta12, beta23: {comp}')
    print('B all:', ok and comp)

# ---------------------------------------------------------------- L: the orbit's own clock
if 'L' in WANT:
    head('L: Kepler e = 0.88, 1000 orbits, 400 steps an orbit on average')
    e = 0.88; P = 2 * math.pi
    def start():
        return [1 - e, 0.0], [0.0, math.sqrt((1 + e) / (1 - e))]
    def energy(q, p): return 0.5 * (p[0]**2 + p[1]**2) - 1 / math.hypot(*q)
    def peri_angle(q, p):
        r = math.hypot(*q); h = q[0] * p[1] - q[1] * p[0]
        ex = p[1] * h - q[0] / r; ey = -p[0] * h - q[1] / r
        return math.atan2(ey, ex)
    def acc(q):
        r3 = math.hypot(*q) ** 3; return -q[0] / r3, -q[1] / r3
    E0 = -0.5
    def report(name, rec):
        dE100 = max(abs(x) for (o, x, w) in rec if o <= 100); dE1000 = max(abs(x) for (o, x, w) in rec)
        w = rec[-1][2]
        print(f'{name}: max|dE/E| to 100 orbits {dE100/0.5:.3e}, to 1000 {dE1000/0.5:.3e}, ratio {dE1000/max(dE100,1e-300):.2f};'
              f' pericentre turned {w:.3e} rad over 1000 orbits ({w/1000:.3e} an orbit)')
    # L1: fixed tick
    q, p = start(); dt = P / 400; t = 0.0; rec = []; nxt = 1
    a = acc(q)
    for i in range(400 * 1000):
        p = [p[0] + dt / 2 * a[0], p[1] + dt / 2 * a[1]]
        q = [q[0] + dt * p[0], q[1] + dt * p[1]]
        a = acc(q)
        p = [p[0] + dt / 2 * a[0], p[1] + dt / 2 * a[1]]
        t += dt
        if t >= nxt * P - 1e-9:
            rec.append((nxt, energy(q, p) - E0, peri_angle(q, p))); nxt += 1
    report('L1 fixed tick', rec)
    # L2: naive adaptive, dt = eta r^1.5, eta set so that one orbit takes 400 steps
    def run_adapt(eta, orbits, keep=False):
        q, p = start(); t = 0.0; rec = []; nxt = 1; steps = 0
        while t < orbits * P:
            dt = eta * math.hypot(*q) ** 1.5
            a = acc(q)
            p = [p[0] + dt / 2 * a[0], p[1] + dt / 2 * a[1]]
            q = [q[0] + dt * p[0], q[1] + dt * p[1]]
            a = acc(q)
            p = [p[0] + dt / 2 * a[0], p[1] + dt / 2 * a[1]]
            t += dt; steps += 1
            if keep and t >= nxt * P:
                rec.append((nxt, energy(q, p) - E0, peri_angle(q, p))); nxt += 1
        return steps, rec
    lo, hi = 1e-4, 1.0
    for _ in range(40):
        mid = math.sqrt(lo * hi); s, _r = run_adapt(mid, 1)
        lo, hi = (lo, mid) if s < 400 else (mid, hi)
    eta = math.sqrt(lo * hi)
    steps, rec = run_adapt(eta, 1000, True)
    print(f'L2 eta={eta:.5g}, {steps/1000:.1f} steps an orbit')
    report('L2 naive adaptive', rec)
    # L3: logarithmic Hamiltonian leapfrog (Mikkola-Tanikawa, Preto-Tremaine), B = -E0
    B = 0.5; h = 2 * math.pi / 400
    q, p = start(); t = 0.0; rec = []; nxt = 1
    for i in range(400 * 1000):
        T = 0.5 * (p[0]**2 + p[1]**2); dt = (h / 2) / (T + B)
        q = [q[0] + dt * p[0], q[1] + dt * p[1]]; t += dt
        r = math.hypot(*q); dtk = h * r                 # h / U, U = 1/r
        p = [p[0] - dtk * q[0] / r**3, p[1] - dtk * q[1] / r**3]
        T = 0.5 * (p[0]**2 + p[1]**2); dt = (h / 2) / (T + B)
        q = [q[0] + dt * p[0], q[1] + dt * p[1]]; t += dt
        if (i + 1) % 400 == 0:
            rec.append(((i + 1) // 400, energy(q, p) - E0, peri_angle(q, p)))
    report('L3 log-Hamiltonian', rec)
    print(f'L3 time kept after 1000 fictive orbits: {t:.6f} against {1000*P:.6f} (drift {t-1000*P:.3e})')

# ---------------------------------------------------------------- J: subdividing a Cauchy
if 'J' in WANT:
    import numpy as np
    from scipy import stats
    head('J: a Cauchy transition subdivided into n chained steps')
    rng = np.random.default_rng(1497); gamma = 1.0; M = 100000
    pred = {10: 0.947137900, 100: 0.921598797, 1000: 0.918766172, 10000: 0.918480016}
    for n in [10, 100, 1000, 10000]:
        ends = np.empty(M); mx = np.empty(M); chunk = max(1, 10**7 // n)
        for i in range(0, M, chunk):
            k = min(chunk, M - i)
            x = rng.standard_cauchy((k, n)) * (gamma / n)
            ends[i:i+k] = x.sum(1); mx[i:i+k] = np.abs(x).max(1)
        ks = stats.kstest(ends, 'cauchy', args=(0, gamma))
        med = np.median(mx)
        g_max = math.sqrt(2 * math.log(n) / n)
        print(f'n={n}: J1 KS p={ks.pvalue:.3f}; J2 median max step {med:.5f} vs {pred[n]:.5f} '
              f'({100*(med/pred[n]-1):+.2f}%); Gaussian scale sqrt(2 ln n/n) = {g_max:.4f}')

# ---------------------------------------------------------------- G: turns of space
if 'G' in WANT:
    import numpy as np
    from scipy import stats
    head('G: turns of space by half-slopes')
    def dot(u, v): return u[0]*v[0] + u[1]*v[1] + u[2]*v[2]
    def cross(u, v): return (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
    def comp(g, a):  # g first, then a: (g + a + a x g)/(1 - a.g)
        c = cross(a, g); den = 1 - dot(a, g)
        return tuple((g[i] + a[i] + c[i]) / den for i in range(3))
    # G1 symbolic, then 1000 rational points
    import sympy as sp
    g1, g2, g3, a1, a2, a3 = sp.symbols('g1 g2 g3 a1 a2 a3')
    G = (g1, g2, g3); A = (a1, a2, a3)
    out = comp(G, A)
    J = sp.Matrix([[sp.diff(out[i], G[j]) for j in range(3)] for i in range(3)])
    detJ = sp.factor(sp.simplify(J.det()))
    target = (1 + a1**2 + a2**2 + a3**2)**2 / (1 - (a1*g1 + a2*g2 + a3*g3))**4
    print('G1 det J symbolic equals (1+|a|^2)^2/(1-a.g)^4:', sp.simplify(detJ - target) == 0)
    norm_id = sp.simplify((1 + sum(o**2 for o in out)) - (1 + g1**2+g2**2+g3**2)*(1 + a1**2+a2**2+a3**2)/(1 - (a1*g1+a2*g2+a3*g3))**2)
    print('G1 norm identity symbolic:', norm_id == 0)
    random.seed(1497); bad = 0
    f_det = sp.lambdify((g1, g2, g3, a1, a2, a3), J.det(), 'sympy')
    for _ in range(1000):
        gg = tuple(Fr(random.randint(-9, 9), random.randint(1, 9)) for _ in range(3))
        aa = tuple(Fr(random.randint(-9, 9), random.randint(1, 9)) for _ in range(3))
        if dot(aa, gg) == 1: continue
        o = comp(gg, aa)
        d = sp.Rational(f_det(*[sp.Rational(x.numerator, x.denominator) for x in gg + aa]))
        lhs = d / (1 + sum(x*x for x in o))**2
        rhs = 1 / (1 + sum(x*x for x in gg))**2
        if sp.Rational(lhs) != sp.Rational(rhs.numerator, rhs.denominator): bad += 1
    print(f'G1 density carried onto itself at 1000 rational points: {1000-bad} of 1000')
    # G2
    rng = np.random.default_rng(1497); N = 10**6
    z = rng.standard_normal((N, 4)); g = z[:, 1:] / z[:, :1]
    r = np.linalg.norm(g, axis=1)
    p1 = stats.kstest(g[:, 0], 'cauchy').pvalue
    r2 = np.hypot(g[:, 0], g[:, 1]); p2 = stats.kstest(r2, lambda x: 1 - 1/np.sqrt(1 + x*x)).pvalue
    share = (r <= 1).mean(); se = math.sqrt(0.18169 * (1 - 0.18169) / N)
    med = np.median(r)
    m5 = r[:10**5].mean(); m6 = r.mean()
    print(f'G2 component KS p={p1:.3f}; pair radius KS p={p2:.3f}; P(|g|<=1)={share:.5f} '
          f'(pred 0.18169, {(share-0.18169)/se:+.2f} se); median |g|={med:.5f} (pred 2.26444, {100*(med/2.26444-1):+.2f}%); '
          f'running mean 1e5 {m5:.3f}, 1e6 {m6:.3f} ({100*(m6/m5-1):+.1f}%)')
    def Fhaar(x): th = 2 * np.arctan(x); return (th - np.sin(th)) / np.pi
    # G3
    M = 5 * 10**5
    for gam in [0.05, 0.5, 1.0]:
        s1 = gam * rng.standard_cauchy(M); s2 = gam * rng.standard_cauchy(M)
        sc = (s1 + s2) / (1 - s1 * s2); g12 = 2 * gam / (1 + gam * gam)
        pp = stats.kstest(sc, 'cauchy', args=(0, g12)).pvalue
        def draw():
            z = rng.standard_normal((M, 4)); return gam * z[:, 1:] / z[:, :1]
        ga, gb = draw(), draw()
        c = np.cross(gb, ga); den = 1 - np.einsum('ij,ij->i', gb, ga)
        gc = (ga + gb + c) / den[:, None]; rc = np.linalg.norm(gc, axis=1)
        cfit = np.median(rc) / 2.264437416
        ks = stats.kstest(rc, lambda x: Fhaar(x / cfit))
        print(f'G3 gamma={gam}: plane KS p={pp:.3f} against C(0,{g12:.4f}); space: best scale {cfit:.4f}, '
              f'KS D={ks.statistic:.4f}, p={ks.pvalue:.3g}')
    # G4
    u = [(Fr(0), Fr(0), Fr(1)), (Fr(4, 5), Fr(0), Fr(3, 5)), (Fr(2, 3), Fr(2, 3), Fr(1, 3)), (Fr(0), Fr(3, 5), Fr(4, 5))]
    assert all(dot(x, x) == 1 for x in u)
    loop = u + [u[0]]
    gs = []
    for k in range(4):
        c = cross(loop[k], loop[k+1]); dd = 1 + dot(loop[k], loop[k+1])
        gs.append(tuple(x / dd for x in c))
    noroll = all(dot(gs[k], loop[k]) == 0 and dot(gs[k], loop[k+1]) == 0 for k in range(4))
    tot = gs[0]
    for k in range(1, 4): tot = comp(tot, gs[k])
    def rot(g, v):  # R(g) v, Cayley: v + 2 (g x v + g x (g x v)) / (1 + g.g)
        a = cross(g, v); b = cross(g, a); d = 1 + dot(g, g)
        return tuple(v[i] + 2 * (a[i] + b[i]) / d for i in range(3))
    fixed = rot(tot, u[0]) == u[0]
    # solid angle by Van Oosterom-Strackee, triangles (u0,u1,u2), (u0,u2,u3), joined by tangent addition (exact)
    def vos(a, b, c): return dot(a, cross(b, c)) / (1 + dot(a, b) + dot(b, c) + dot(c, a))
    t1, t2 = vos(u[0], u[1], u[2]), vos(u[0], u[2], u[3])
    tO = (t1 + t2) / (1 - t1 * t2)
    print(f'G4 each step no roll: {noroll}; loop = {tot}; R(loop) u0 = u0: {fixed}; tan(Omega/2) by VOS = {tO} '
          f'(triangles {t1}, {t2}); brief said 6/17')
