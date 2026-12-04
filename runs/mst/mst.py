# MST: keeping the sum against keeping a record. Predictions in plans/mst-plan.md, committed before this ran.
# python3 runs/mst/mst.py   (plain Python, doubles, G = 1)
import math, sys, time

def accel(m, X):
    n = len(m); A = [[0.0, 0.0, 0.0] for _ in range(n)]
    for i in range(n):
        xi = X[i]
        for j in range(i + 1, n):
            xj = X[j]
            dx = xj[0]-xi[0]; dy = xj[1]-xi[1]; dz = xj[2]-xi[2]
            r2 = dx*dx+dy*dy+dz*dz; r3 = r2*math.sqrt(r2)
            fi = m[j]/r3; fj = m[i]/r3
            A[i][0] += fi*dx; A[i][1] += fi*dy; A[i][2] += fi*dz
            A[j][0] -= fj*dx; A[j][1] -= fj*dy; A[j][2] -= fj*dz
    return A

def momentum(m, V):
    return [sum(m[i]*V[i][k] for i in range(len(m))) for k in range(3)]

def cross(a, b):
    return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]

def angmom(m, X, V):
    L = [0.0, 0.0, 0.0]
    for i in range(len(m)):
        c = cross(X[i], V[i]); L = [L[k]+m[i]*c[k] for k in range(3)]
    return L

def energy(m, X, V):
    E = sum(0.5*m[i]*sum(v*v for v in V[i]) for i in range(len(m)))
    for i in range(len(m)):
        for j in range(i+1, len(m)):
            E -= m[i]*m[j]/math.dist(X[i], X[j])
    return E

def kepler_pair(m1, m2, a, e):
    M = m1+m2; r = a*(1-e); v = math.sqrt(M*(1+e)/(a*(1-e)))
    X = [[-m2/M*r, 0, 0], [m1/M*r, 0, 0]]; V = [[0, -m2/M*v, 0], [0, m1/M*v, 0]]
    return X, V, 2*math.pi*math.sqrt(a**3/M)

def systemA():
    m = [1.0, 0.3]; X, V, P = kepler_pair(1.0, 0.3, 1.0, 0.5)
    V = [[v[0]+0.2, v[1]+0.1, v[2]] for v in V]
    return m, [list(map(float, x)) for x in X], [list(map(float, v)) for v in V], P

def systemB():
    m = [1.0, 0.5, 0.2]
    X, V, P = kepler_pair(1.0, 0.5, 1.0, 0.3)
    Min = 1.5; Mt = 1.7; ao, eo = 8.0, 0.1
    r = ao*(1-eo); v = math.sqrt(Mt*(1+eo)/(ao*(1-eo)))
    inc = math.radians(20)
    rel_x = [r, 0, 0]; rel_v = [0, v*math.cos(inc), v*math.sin(inc)]
    # inner COM and third body about the total COM at the origin
    cin_x = [-0.2/Mt*c for c in rel_x]; cin_v = [-0.2/Mt*c for c in rel_v]
    X = [[X[i][k]+cin_x[k] for k in range(3)] for i in range(2)] + [[Min/Mt*c for c in rel_x]]
    V = [[V[i][k]+cin_v[k] for k in range(3)] for i in range(2)] + [[Min/Mt*c for c in rel_v]]
    V = [[w[0]+0.2, w[1]+0.1, w[2]] for w in V]
    return m, [list(map(float, x)) for x in X], [list(map(float, v)) for v in V], P

class Track:
    def __init__(s, m, X, V):
        s.m = m; s.P0 = momentum(m, V); s.L0 = angmom(m, X, V); s.E0 = energy(m, X, V)
        s.Pscale = sum(m[i]*math.sqrt(sum(c*c for c in V[i])) for i in range(len(m)))
        s.rows = []
    def add(s, t, X, V, L=None):
        P = momentum(s.m, V); L = L if L is not None else angmom(s.m, X, V); E = energy(s.m, X, V)
        dP = math.sqrt(sum((P[k]-s.P0[k])**2 for k in range(3)))/s.Pscale
        dL = math.sqrt(sum((L[k]-s.L0[k])**2 for k in range(3)))/math.sqrt(sum(c*c for c in s.L0))
        dE = abs((E-s.E0)/s.E0)
        s.rows.append((t, dP, dL, dE))

def run_kdk(m, X, V, h, n, every):
    X = [x[:] for x in X]; V = [v[:] for v in V]; tr = Track(m, X, V); A = accel(m, X); nb = len(m)
    for s in range(1, n+1):
        for i in range(nb):
            for k in range(3): V[i][k] += 0.5*h*A[i][k]
        for i in range(nb):
            for k in range(3): X[i][k] += h*V[i][k]
        A = accel(m, X)
        for i in range(nb):
            for k in range(3): V[i][k] += 0.5*h*A[i][k]
        if s % every == 0: tr.add(s*h, X, V)
    return tr, X

def run_stormer(m, X, V, h, n, every):
    nb = len(m); A = accel(m, X)
    Xp = [x[:] for x in X]
    Xc = [[X[i][k] + h*V[i][k] + 0.5*h*h*A[i][k] for k in range(3)] for i in range(nb)]  # leapfrog's first step
    tr = Track(m, X, V)
    # the kept angular momentum, sum m x_n x (x_{n+1} - x_n)/h, read against L(0) as leapfrog keeps it
    def Lkept(Xa, Xb):
        L = [0.0]*3
        for i in range(nb):
            c = cross(Xa[i], [(Xb[i][k]-Xa[i][k])/h for k in range(3)]); L = [L[k]+m[i]*c[k] for k in range(3)]
        return L
    # L kept form equals leapfrog's x0 x v_{1/2}; its start value against L(0) differs by rounding only, so we track it
    # against its own start and report that.
    L00 = Lkept(Xp, Xc); tr.L0 = L00
    for s in range(1, n):
        A = accel(m, Xc)
        Xn = [[2*Xc[i][k] - Xp[i][k] + h*h*A[i][k] for k in range(3)] for i in range(nb)]
        if s % every == 0:
            Vc = [[(Xn[i][k]-Xp[i][k])/(2*h) for k in range(3)] for i in range(nb)]
            tr.add(s*h, Xc, Vc, Lkept(Xc, Xn))
        Xp, Xc = Xc, Xn
    return tr, Xc

AB = {2: [3/2, -1/2], 3: [23/12, -16/12, 5/12], 4: [55/24, -59/24, 37/24, -9/24]}

def f(m, X, V):
    return [v[:] for v in V], accel(m, X)

def rk4(m, X, V, h):
    nb = len(m)
    def add(X, V, dX, dV, c):
        return ([[X[i][k]+c*dX[i][k] for k in range(3)] for i in range(nb)],
                [[V[i][k]+c*dV[i][k] for k in range(3)] for i in range(nb)])
    k1 = f(m, X, V); k2 = f(m, *add(X, V, *k1, h/2)); k3 = f(m, *add(X, V, *k2, h/2)); k4 = f(m, *add(X, V, *k3, h))
    X = [[X[i][k] + h/6*(k1[0][i][k]+2*k2[0][i][k]+2*k3[0][i][k]+k4[0][i][k]) for k in range(3)] for i in range(nb)]
    V = [[V[i][k] + h/6*(k1[1][i][k]+2*k2[1][i][k]+2*k3[1][i][k]+k4[1][i][k]) for k in range(3)] for i in range(nb)]
    return X, V

def run_ab(m, X, V, h, n, every, q):
    nb = len(m); b = AB[q]
    X = [x[:] for x in X]; V = [v[:] for v in V]; tr = Track(m, X, V)
    hist = [f(m, X, V)]
    for s in range(1, q):
        for _ in range(10): X, V = rk4(m, X, V, h/10)
        hist.insert(0, f(m, X, V))
        if s % every == 0: tr.add(s*h, X, V)
    for s in range(q, n+1):
        X = [[X[i][k] + h*sum(b[j]*hist[j][0][i][k] for j in range(q)) for k in range(3)] for i in range(nb)]
        V = [[V[i][k] + h*sum(b[j]*hist[j][1][i][k] for j in range(q)) for k in range(3)] for i in range(nb)]
        hist.insert(0, f(m, X, V)); hist.pop()
        if s % every == 0: tr.add(s*h, X, V)
    return tr, X

def summary(tr):
    R = tr.rows; k = max(1, len(R)//10)
    early, late = R[:k], R[-k:]
    mx = lambda rows, c: max(r[c] for r in rows)
    return dict(P=mx(R, 1), L=mx(R, 2), Le=mx(early, 2), Ll=mx(late, 2), Ee=mx(early, 3), El=mx(late, 3))

if __name__ == '__main__':
    orbits = float(sys.argv[1]) if len(sys.argv) > 1 else 1000
    out = {}
    for name, sysf in (('A', systemA), ('B', systemB)):
        m, X, V, P = sysf()
        for per in (200, 400):
            h = P/per; n = int(orbits*per); every = per//20
            for meth in ('KDK', 'Stormer', 'AB2', 'AB3', 'AB4'):
                t0 = time.time()
                if meth == 'KDK': tr, _ = run_kdk(m, X, V, h, n, every)
                elif meth == 'Stormer': tr, _ = run_stormer(m, X, V, h, n, every)
                else: tr, _ = run_ab(m, X, V, h, n, every, int(meth[2]))
                s = summary(tr); out[(name, per, meth)] = s
                print(f"{name} P/{per} {meth:8s} dP {s['P']:.2e}  dL {s['L']:.2e} (early {s['Le']:.2e}, late {s['Ll']:.2e})"
                      f"  dE early {s['Ee']:.2e} late {s['El']:.2e}  [{time.time()-t0:.0f}s]", flush=True)
    print("\nVerdicts")
    def v(ok): return "not killed" if ok else "KILLED"
    sysp = [(s_, p) for s_ in 'AB' for p in (200, 400)]
    print("M1", v(all(out[(s_, p, 'KDK')]['P'] <= 1e-11 and out[(s_, p, 'KDK')]['L'] <= 1e-11 for s_, p in sysp)))
    print("M2", v(all(out[(s_, p, 'Stormer')]['P'] <= 1e-11 and out[(s_, p, 'Stormer')]['L'] <= 1e-11 for s_, p in sysp)))
    abm = ('AB2', 'AB3', 'AB4')
    print("M3", v(all(out[(s_, p, q)]['P'] <= 1e-11 for s_, p in sysp for q in abm)))
    print("M4", v(all(out[(s_, p, q)]['Ll'] >= 1e-8 and out[(s_, p, q)]['Ll'] >= 10*out[(s_, p, q)]['Le'] for s_, p in sysp for q in abm)))
    print("M5", v(all(out[(s_, p, 'KDK')]['El'] <= 2*out[(s_, p, 'KDK')]['Ee'] for s_, p in sysp)
                  and all(out[(s_, p, q)]['El'] >= 10*out[(s_, p, q)]['Ee'] for s_, p in sysp for q in abm)))
    print("M6", v(all(3 <= out[(s_, 200, 'KDK')]['El']/out[(s_, 400, 'KDK')]['El'] <= 5 for s_ in 'AB')))
