"""MJA run 1: MuJoCo 4.1.0, a pool-like table, 20 seeded shots (plans/mja-plan.md).
   mja.py asis|scaled|order   (run with the venv's python, -I)"""
import sys, math, random
import numpy as np, mujoco

R, M, L, W = 0.028575, 0.17, 2.54, 1.27
RHO = M / (4/3*math.pi*R**3)
N, SEED, T = 7, 20261204, 2.0
H0, TC0, WID0 = 0.002, 0.02, 0.001

def shots():
    rng = random.Random(SEED); out = []
    for s in range(20):
        pos = []
        while len(pos) < N:
            p = (rng.uniform(-L/2+3*R, L/2-3*R), rng.uniform(-W/2+3*R, W/2-3*R))
            if all(math.hypot(p[0]-q[0], p[1]-q[1]) > 2.5*R for q in pos): pos.append(p)
        tgt = rng.randrange(1, N)
        ang = math.atan2(pos[tgt][1]-pos[0][1], pos[tgt][0]-pos[0][0]) + math.radians(rng.uniform(-4, 4))
        V0 = rng.uniform(1, 4); a = rng.uniform(-.3, .3); b = rng.uniform(-.3, .3)
        out.append(dict(pos=pos, ang=ang, V0=V0, a=a, b=b))
    return out

def xml(k, full, order, solver='Newton'):
    h = H0*math.sqrt(k) if full else H0
    tc = TC0*math.sqrt(k) if full else TC0
    wid = WID0*k if full else WID0
    o = f'<option timestep="{h!r}" gravity="0 0 -9.81" solver="{solver}"/>'
    d = (f'<default><geom solref="{tc!r} 1" solimp="0.9 0.95 {wid!r} 0.5 2" margin="0"/></default>')
    cush = ''
    hx, hy, t = L/2*k, W/2*k, 0.05*k
    for nm, px, py, sx, sy in [('n', 0, hy+t, hx+2*t, t), ('s', 0, -hy-t, hx+2*t, t),
                               ('e', hx+t, 0, t, hy), ('w', -hx-t, 0, t, hy)]:
        cush += f'<geom name="c{nm}" type="box" pos="{px!r} {py!r} {R*k!r}" size="{sx!r} {sy!r} {2*R*k!r}" friction="0.2 0 0"/>'
    balls = ''
    idx = list(range(N)) if order == 'fwd' else list(reversed(range(N)))
    for i in idx:
        balls += (f'<body name="b{i}" pos="0 0 {R*k!r}"><freejoint name="j{i}"/>'
                  f'<geom type="sphere" size="{R*k!r}" density="{RHO!r}" friction="0.05 0 0"/></body>')
    return (f'<mujoco>{o}{d}<worldbody><geom type="plane" size="0 0 1" friction="0.2 0 0"/>{cush}'
            f'{balls}</worldbody></mujoco>')

def run(shot, k=1.0, full=False, order='fwd', solver='Newton', secs=T):
    m = mujoco.MjModel.from_xml_string(xml(k, full, order, solver))
    d = mujoco.MjData(m); sk = math.sqrt(k)
    for i in range(N):
        j = m.joint(f'j{i}'); qa, va = j.qposadr[0], j.dofadr[0]
        x, y = shot['pos'][i]
        d.qpos[qa:qa+3] = [x*k, y*k, R*k]; d.qpos[qa+3:qa+7] = [1, 0, 0, 0]
    j = m.joint('j0'); va = j.dofadr[0]
    V = shot['V0']*sk; c, s = math.cos(shot['ang']), math.sin(shot['ang'])
    d.qvel[va:va+3] = [V*c, V*s, 0]
    wr = shot['V0']/R/sk          # rolling rate, scaled: speed x sqrt(k) over radius x k
    d.qvel[va+3:va+6] = [-s*wr*shot['a'], c*wr*shot['a'], wr*shot['b']]
    steps = int(round(secs/H0))
    for _ in range(steps): mujoco.mj_step(m, d)
    P = np.array([d.qpos[m.joint(f'j{i}').qposadr[0]:m.joint(f'j{i}').qposadr[0]+3] for i in range(N)])
    return P/k

def main(mode):
    S = shots(); k = 4.0
    if mode in ('asis', 'scaled'):
        full = mode == 'scaled'; worst = 0; bitwise = 0; apart = 0
        for n, sh in enumerate(S):
            a = run(sh); b = run(sh, k, full)
            e = np.max(np.abs(a-b))/L; worst = max(worst, e)
            bitwise += int(e == 0.0); apart += int(e > (1e-6 if mode == 'asis' else 1e-9))
            print(f'shot {n:2d}  max |r/k - r| / L = {e:.3e}')
        print(f'{mode}: worst {worst:.3e}; bitwise same {bitwise}/20; '
              f'apart past {"1e-6" if mode=="asis" else "1e-9"} {apart}/20')
    elif mode == 'order':
        for solver in ('Newton', 'PGS'):
            apart = 0; worst = 0
            for n, sh in enumerate(S):
                a = run(sh, solver=solver, secs=1.0); b = run(sh, order='rev', solver=solver, secs=1.0)
                e = np.max(np.abs(a-b))/L; worst = max(worst, e); apart += int(e > 1e-6)
                print(f'{solver} shot {n:2d}  reversed order |dr|/L = {e:.3e}')
            print(f'{solver}: worst {worst:.3e}; apart past 1e-6 L {apart}/20')

if __name__ == '__main__':
    main(sys.argv[1])
