# DRN: a drone's attitude in rational charts, on measured flights (UZH-FPV, Snapdragon, v3 text files).
# Run: python3 -I runs/drn/drn.py <data dir with one folder per sequence> > runs/drn/drn.txt
# Integrators (plans/drn-plan.md, Method): exp (quaternion exponential, the angle chart), cay (Cayley matrix step),
# mrp (modified Rodrigues parameters, RK4, shadow switch), cay-q (Cayley as an unnormalized quaternion pair).
# The integrators call math only through the counted wrappers below; the analysis (angles between rotations) is the
# writer's readout and uses numpy freely.
import sys, os, math
import numpy as np

CALLS = {}
def _count(name, f):
    def g(x):
        CALLS[name] = CALLS.get(name, 0) + 1
        return f(x)
    return g
csqrt, csin, ccos = _count('sqrt', math.sqrt), _count('sin', math.sin), _count('cos', math.cos)

SEQS = ['indoor_forward_3', 'indoor_forward_5', 'indoor_forward_6', 'indoor_forward_7', 'indoor_forward_9',
        'indoor_forward_10', 'indoor_45_2', 'indoor_45_4', 'indoor_45_9', 'indoor_45_12', 'indoor_45_13',
        'indoor_45_14', 'outdoor_forward_1', 'outdoor_forward_3', 'outdoor_forward_5', 'outdoor_45_1']

def qmul(a, b):
    w1, x1, y1, z1 = a; w2, x2, y2, z2 = b
    return (w1*w2 - x1*x2 - y1*y2 - z1*z2, w1*x2 + x1*w2 + y1*z2 - z1*y2,
            w1*y2 - x1*z2 + y1*w2 + z1*x2, w1*z2 + x1*y2 - y1*x2 + z1*w2)

def q2R(q):
    w, x, y, z = np.array(q) / np.linalg.norm(q)
    return np.array([[1-2*(y*y+z*z), 2*(x*y-w*z), 2*(x*z+w*y)],
                     [2*(x*y+w*z), 1-2*(x*x+z*z), 2*(y*z-w*x)],
                     [2*(x*z-w*y), 2*(y*z+w*x), 1-2*(x*x+y*y)]])

def ang(R1, R2):
    """angle of R1^T R2, the writer's readout"""
    M = R1.T @ R2
    v = np.array([M[2,1]-M[1,2], M[0,2]-M[2,0], M[1,0]-M[0,1]]) / 2
    return math.atan2(np.linalg.norm(v), (np.trace(M) - 1) / 2)

def skew(a):
    return [[0.0, -a[2], a[1]], [a[2], 0.0, -a[0]], [-a[1], a[0], 0.0]]

def mm(A, B):
    return [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]

def cay_step(a):
    """(I - A)^-1 (I + A) = I + 2/(1+|a|^2) (A + A^2): rational, exactly orthogonal in exact arithmetic"""
    A = skew(a); A2 = mm(A, A); k = 2.0 / (1.0 + a[0]*a[0] + a[1]*a[1] + a[2]*a[2])
    return [[(1.0 if i == j else 0.0) + k*(A[i][j] + A2[i][j]) for j in range(3)] for i in range(3)]

def mrp_rate(s, w):
    s2 = s[0]*s[0] + s[1]*s[1] + s[2]*s[2]
    sw = s[0]*w[0] + s[1]*w[1] + s[2]*w[2]
    cx = (s[1]*w[2] - s[2]*w[1], s[2]*w[0] - s[0]*w[2], s[0]*w[1] - s[1]*w[0])
    return [0.25*((1 - s2)*w[i] + 2*cx[i] + 2*s[i]*sw) for i in range(3)]

def mrp2R(s):
    """body-to-world rotation from MRPs: I + (8 S^2 + 4(1 - s^2) S)/(1 + s^2)^2, rational"""
    s = np.array(s); s2 = s @ s; S = np.array(skew(s))
    return np.eye(3) + (8*S@S + 4*(1 - s2)*S) / (1 + s2)**2

def run(path):
    imu = np.loadtxt(os.path.join(path, 'imu.txt'), comments='#')
    gt = np.loadtxt(os.path.join(path, 'groundtruth.txt'), comments='#')
    t0, t1 = gt[0, 0], gt[-1, 0]
    keep = (imu[:, 1] >= t0) & (imu[:, 1] <= t1)
    ti, W = imu[keep, 1], imu[keep, 2:5]
    Rg0 = q2R((gt[0, 7], gt[0, 4], gt[0, 5], gt[0, 6]))
    # states
    q_exp = (1.0, 0.0, 0.0, 0.0)
    R_cay = [[1.0, 0, 0], [0, 1.0, 0], [0, 0, 1.0]]
    s_mrp = [0.0, 0.0, 0.0]
    q_cq = (1.0, 0.0, 0.0, 0.0)
    calls = {k: {} for k in ('exp', 'cay', 'mrp', 'cayq')}
    max_ce = max_me = 0.0; switches = 0; switch_jump = 0.0; max_orth = 0.0
    n = len(ti) - 1
    sample_every = 50
    for k in range(n):
        w = W[k]; dt = ti[k+1] - ti[k]
        # exp
        CALLS.clear()
        th = csqrt(w[0]*w[0] + w[1]*w[1] + w[2]*w[2]) * dt
        if th > 0:
            c, sn = ccos(th/2), csin(th/2)
            u = [wi*dt/th for wi in w]
            q_exp = qmul(q_exp, (c, sn*u[0], sn*u[1], sn*u[2]))
            nq = csqrt(sum(x*x for x in q_exp)); q_exp = tuple(x/nq for x in q_exp)
        calls['exp'] = dict(CALLS) if k == 0 else calls['exp']
        # cay
        CALLS.clear()
        a = [w[0]*dt/2, w[1]*dt/2, w[2]*dt/2]
        R_cay = mm(R_cay, cay_step(a))
        if k == 0: calls['cay'] = dict(CALLS)
        # mrp, RK4 with the rate held
        CALLS.clear()
        k1 = mrp_rate(s_mrp, w)
        k2 = mrp_rate([s_mrp[i] + dt/2*k1[i] for i in range(3)], w)
        k3 = mrp_rate([s_mrp[i] + dt/2*k2[i] for i in range(3)], w)
        k4 = mrp_rate([s_mrp[i] + dt*k3[i] for i in range(3)], w)
        s_mrp = [s_mrp[i] + dt/6*(k1[i] + 2*k2[i] + 2*k3[i] + k4[i]) for i in range(3)]
        s2 = s_mrp[0]**2 + s_mrp[1]**2 + s_mrp[2]**2
        if s2 > 1.0:
            before = mrp2R(s_mrp)
            s_mrp = [-x/s2 for x in s_mrp]
            switch_jump = max(switch_jump, ang(before, mrp2R(s_mrp)))
            switches += 1
        if k == 0: calls['mrp'] = dict(CALLS)
        # cay-q, unnormalized pair
        CALLS.clear()
        q_cq = qmul(q_cq, (1.0, a[0], a[1], a[2]))
        if k == 0: calls['cayq'] = dict(CALLS)
        if k % sample_every == 0 or k == n - 1:
            Re = q2R(q_exp); Rc = np.array(R_cay)
            max_ce = max(max_ce, ang(Re, Rc)); max_me = max(max_me, ang(Re, mrp2R(s_mrp)))
            max_orth = max(max_orth, float(np.abs(Rc.T @ Rc - np.eye(3)).max()))
    Re, Rc, Rq = q2R(q_exp), np.array(R_cay), q2R(q_cq)
    max_orth = max(max_orth, float(np.abs(Rc.T @ Rc - np.eye(3)).max()))
    cq_c = ang(Rq, Rc)
    RgT = q2R((gt[-1, 7], gt[-1, 4], gt[-1, 5], gt[-1, 6]))
    th_gt = ang(Rg0, RgT); th_int = ang(np.eye(3), Re)
    err = abs(th_int - th_gt)
    # P6: ground truth's Euler ZYX pitch relative to start, in its own frame
    pitch = 0.0
    for row in gt[::10]:
        dR = Rg0.T @ q2R((row[7], row[4], row[5], row[6]))
        pitch = max(pitch, abs(math.degrees(math.asin(max(-1, min(1, -dR[2, 0]))))))
    # largest relative rotation from start in ground truth (does it pass a half turn?)
    big = max(ang(Rg0, q2R((r[7], r[4], r[5], r[6]))) for r in gt[::10])
    return dict(n=n, T=ti[-1]-ti[0], ce=max_ce, me=max_me, orth=max_orth, cq_c=cq_c, sw=switches, jump=switch_jump,
                th_gt=th_gt, th_int=th_int, err=err, pitch=pitch, big=big, calls=calls)

def main(root):
    rows = []
    print(f"{'sequence':20s} {'steps':>6s} {'T s':>6s} {'cay-exp':>9s} {'mrp-exp':>9s} {'cayq-cay':>9s} {'orth':>8s} "
          f"{'sw':>3s} {'jump':>8s} {'|th_gt|':>7s} {'|th_int|':>8s} {'err':>8s} {'err/ce':>8s} {'pitch':>6s} {'max rot':>7s}")
    for s in SEQS:
        r = run(os.path.join(root, s)); rows.append((s, r))
        print(f"{s:20s} {r['n']:6d} {r['T']:6.1f} {r['ce']:9.2e} {r['me']:9.2e} {r['cq_c']:9.2e} {r['orth']:8.1e} "
              f"{r['sw']:3d} {r['jump']:8.1e} {r['th_gt']:7.3f} {r['th_int']:8.3f} {r['err']:8.2e} "
              f"{r['err']/max(r['ce'],1e-300):8.1f} {r['pitch']:6.1f} {math.degrees(r['big']):7.1f}")
    calls = rows[0][1]['calls']
    print('calls on the first step, per integrator:', calls)
    P1 = all(r['ce'] < 1e-3 and r['me'] < 1e-3 for _, r in rows)
    P2 = all(r['err'] >= 10*r['ce'] for _, r in rows)
    P3 = all(r['orth'] < 1e-12 for _, r in rows)
    nsw = sum(1 for _, r in rows if r['sw'] > 0)
    P4 = nsw >= 12 and all(r['jump'] < 1e-9 for _, r in rows)
    P5 = (sum(calls['exp'].values()) == 3 and not calls['cay'] and not calls['mrp'] and not calls['cayq'])
    P6 = all(r['pitch'] < 60 for _, r in rows)
    print(f'P1 cay and mrp within 1e-3 rad of exp on every sequence: {P1}')
    print(f'P2 gyro-only error >= 10x the cay-exp difference on every sequence: {P2}')
    print(f'P3 Cayley never renormalized, orthogonality < 1e-12: {P3}')
    print(f'P4 shadow switch fired in {nsw} of 16 (predicted >= 12); largest jump at a switch '
          f'{max(r["jump"] for _, r in rows):.1e} (predicted < 1e-9): {P4}')
    print(f'P5 calls a step: exp {sum(calls["exp"].values())} {calls["exp"]}, cay {sum(calls["cay"].values())}, '
          f'mrp {sum(calls["mrp"].values())}, cay-q {sum(calls["cayq"].values())} (predicted 3, 0, 0, 0): {P5}')
    print(f'P6 ground-truth pitch below 60 deg on every sequence: {P6} (largest {max(r["pitch"] for _, r in rows):.1f})')
    print('kills:', {k: not v for k, v in dict(K1=P1, K2=P2, K3=P3, K4=P4, K5=P5, K6=P6).items()})

if __name__ == '__main__':
    main(sys.argv[1])
