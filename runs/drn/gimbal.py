# DRN run 2: gimbal lock placed where the flights go (plans/drn-plan.md, run 2).
# Run: python3 -I runs/drn/gimbal.py <data dir> > runs/drn/gimbal.txt
import sys, os, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drn

CALLS = {}
def _c(name, f):
    def g(x):
        CALLS[name] = CALLS.get(name, 0) + 1
        return f(x)
    return g
esin, ecos, etan = _c('sin', math.sin), _c('cos', math.cos), _c('tan', math.tan)

def Ry(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])

def euler_of(R):
    """ZYX angles (yaw, pitch, roll) of R = Rz Ry Rx: readout"""
    th = math.asin(max(-1.0, min(1.0, -R[2, 0])))
    ph = math.atan2(R[2, 1], R[2, 2]); ps = math.atan2(R[1, 0], R[0, 0])
    return [ph, th, ps]

def R_of(e):
    ph, th, ps = e
    cph, sph, cth, sth, cps, sps = math.cos(ph), math.sin(ph), math.cos(th), math.sin(th), math.cos(ps), math.sin(ps)
    return np.array([[cth*cps, sph*sth*cps - cph*sps, cph*sth*cps + sph*sps],
                     [cth*sps, sph*sth*sps + cph*cps, cph*sth*sps - sph*cps],
                     [-sth, sph*cth, cph*cth]])

def erate(e, w):
    ph, th, _ = e
    sp, cp, t, c = esin(ph), ecos(ph), etan(th), ecos(th)
    p, q, r = w
    a = q*sp + r*cp
    return [p + a*t, q*cp - r*sp, a/c]

def run(path, offsets):
    imu = np.loadtxt(os.path.join(path, 'imu.txt'), comments='#')
    gt = np.loadtxt(os.path.join(path, 'groundtruth.txt'), comments='#')
    t0, t1 = gt[0, 0], gt[-1, 0]
    keep = (imu[:, 1] >= t0) & (imu[:, 1] <= t1)
    ti, W = imu[keep, 1], imu[keep, 2:5]
    Rg0 = drn.q2R((gt[0, 7], gt[0, 4], gt[0, 5], gt[0, 6]))
    gts = [Rg0.T @ drn.q2R((r[7], r[4], r[5], r[6])) for r in gt[::5]]
    out = {}
    for off in offsets:
        Ro = Ry(math.radians(off))
        approach = max(abs(math.degrees(math.asin(max(-1, min(1, -(Ro @ G)[2, 0]))))) for G in gts)
        e = euler_of(Ro)
        q = (1.0, 0.0, 0.0, 0.0); Rc = [[1.0, 0, 0], [0, 1.0, 0], [0, 0, 1.0]]
        err_e = err_c = 0.0; bad = False; calls = None
        n = len(ti) - 1
        for k in range(n):
            w = W[k]; dt = ti[k+1] - ti[k]
            th = math.sqrt(w @ w)*dt
            if th > 0:
                u = w*dt/th
                q = drn.qmul(q, (math.cos(th/2), *(math.sin(th/2)*u)))
                nq = math.sqrt(sum(x*x for x in q)); q = tuple(x/nq for x in q)
            Rc = drn.mm(Rc, drn.cay_step([w[0]*dt/2, w[1]*dt/2, w[2]*dt/2]))
            if not bad:
                CALLS.clear()
                try:
                    k1 = erate(e, w); k2 = erate([e[i] + dt/2*k1[i] for i in range(3)], w)
                    k3 = erate([e[i] + dt/2*k2[i] for i in range(3)], w); k4 = erate([e[i] + dt*k3[i] for i in range(3)], w)
                    e = [e[i] + dt/6*(k1[i] + 2*k2[i] + 2*k3[i] + k4[i]) for i in range(3)]
                    if not all(math.isfinite(x) for x in e): bad = True
                except (ZeroDivisionError, OverflowError, ValueError):
                    bad = True
                if calls is None: calls = sum(CALLS.values())
            if k % 25 == 0 or k == n - 1:
                Re = Ro @ drn.q2R(q)
                if not bad: err_e = max(err_e, drn.ang(Re, R_of(e)))
                err_c = max(err_c, drn.ang(Re, Ro @ np.array(Rc)))
        out[off] = dict(approach=approach, err_e=(math.pi if bad else err_e), bad=bad, err_c=err_c, calls=calls)
    return out

def main(root):
    offs = [0, 60, -60]
    res = {}
    print(f"{'sequence':20s} " + ' '.join(f"{'off'+str(o):>8s}:{'appr':>6s} {'euler':>9s} {'cayley':>9s}" for o in offs))
    for s in drn.SEQS:
        r = run(os.path.join(root, s), offs); res[s] = r
        print(f"{s:20s} " + ' '.join(f"{'':>8s} {r[o]['approach']:6.2f} {r[o]['err_e']:9.2e} {r[o]['err_c']:9.2e}" + ('!' if r[o]['bad'] else ' ') for o in offs))
    Q1 = all(res[s][0]['err_e'] < 1e-6 for s in res)
    near = [(s, o) for s in res for o in (60, -60) if res[s][o]['approach'] > 89]
    far = [(s, o) for s in res for o in (60, -60) if res[s][o]['approach'] < 85]
    Q2a = all(res[s][o]['err_e'] > 1e-3 for s, o in near)
    Q2b = all(res[s][o]['err_e'] < 1e-5 for s, o in far)
    Q3 = all(abs(res[s][o]['err_c'] - res[s][0]['err_c']) < 1e-12 for s in res for o in (60, -60))
    nnear = len({s for s, _ in near})
    Q4 = nnear >= 6
    ce = res[drn.SEQS[0]][0]['calls']
    Q5 = ce is not None and ce >= 12
    print(f"Q1 no offset, Euler-RK4 within 1e-6 of exp on every flight: {Q1} (largest {max(res[s][0]['err_e'] for s in res):.2e})")
    print(f"Q2 within 1 deg of the singularity ({len(near)} flight-offsets): all errors > 1e-3: {Q2a} "
          f"(smallest {min((res[s][o]['err_e'] for s, o in near), default=float('nan')):.2e}); "
          f"more than 5 deg away ({len(far)}): all < 1e-5: {Q2b} (largest {max((res[s][o]['err_e'] for s, o in far), default=float('nan')):.2e})")
    print(f"Q3 Cayley unchanged by the offset to 1e-12: {Q3} (largest change "
          f"{max(abs(res[s][o]['err_c'] - res[s][0]['err_c']) for s in res for o in (60, -60)):.1e})")
    print(f"Q4 flights within 1 deg under an offset: {nnear} (predicted >= 6): {Q4}")
    print(f"Q5 Euler-RK4 transcendental calls a step: {ce} (predicted >= 12); Cayley 0: {Q5}")
    print('kills:', {k: not v for k, v in dict(L1=Q1, L2=Q2a and Q2b, L3=Q3, L4=Q4, L5=Q5).items()})

if __name__ == '__main__':
    main(sys.argv[1])
