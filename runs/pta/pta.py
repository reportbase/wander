"""PTA run 1: pooltool 0.6.0 under a Froude scaling (plans/pta-plan.md, A6).

Run with a Python that has pooltool installed (python -I runs/pta/pta.py [variant]).
variant 'asis' (default, the committed test): every length x k, speeds x sqrt(k), spins / sqrt(k), friction and
restitution coefficients as the engine has them. variant 'dimless' (post hoc, to name the source): also the
engine's dimensional constants scaled as Froude asks (Alciatore's c / sqrt(k), u_sp_proportionality / k).
variant 'all' (post hoc): those two and the contact spacer const.MIN_DIST (1e-6 m) times k.
"""
import sys, math, attrs, numpy as np
import pooltool as pt
import pooltool.constants as const
from pooltool.physics.resolve.resolver import default_resolver
from pooltool.physics.resolve.ball_ball.friction import AlciatoreBallBallFriction
from pooltool.physics.engine import PhysicsEngine

K = 4.0
SK = math.sqrt(K)
VARIANT = sys.argv[1] if len(sys.argv) > 1 else 'asis'
N = 20

def make_table(k):
    t = pt.Table.default()
    cs = t.cushion_segments
    lin = {i: attrs.evolve(s, p1=s.p1 * k, p2=s.p2 * k) for i, s in cs.linear.items()}
    cir = {i: attrs.evolve(s, center=s.center * k, radius=s.radius * k) for i, s in cs.circular.items()}
    pk = {i: attrs.evolve(p, center=p.center * k, radius=p.radius * k, depth=p.depth * k) for i, p in t.pockets.items()}
    return attrs.evolve(t, cushion_segments=attrs.evolve(cs, linear=lin, circular=cir), pockets=pk)

def layout(rng, table):
    R = pt.BallParams.default().R
    w, l = table.w, table.l
    pos = []
    while len(pos) < 7:
        p = np.array([rng.uniform(3 * R, w - 3 * R), rng.uniform(3 * R, l - 3 * R)])
        if all(np.hypot(*(p - q)) > 2.2 * R for q in pos):
            pos.append(p)
    return pos

def build(shot, k, dimless):
    if VARIANT == 'all':
        const.MIN_DIST = 1e-6 * k
    table = make_table(k)
    p = pt.BallParams.default()
    p = attrs.evolve(p, R=p.R * k)
    if dimless:
        p = attrs.evolve(p, u_sp_proportionality=p.u_sp_proportionality / k)
    balls = {}
    for i, q in enumerate(shot['pos']):
        bid = 'cue' if i == 0 else str(i)
        b = pt.Ball.create(bid, xy=(q[0] * k, q[1] * k), **{f.name: getattr(p, f.name) for f in attrs.fields(type(p))})
        balls[bid] = b
    cue = pt.Cue(cue_ball_id='cue', V0=shot['V0'] * math.sqrt(k), phi=shot['phi'], theta=shot['theta'],
                 a=shot['a'], b=shot['b'])
    cue.specs = attrs.evolve(cue.specs, length=cue.specs.length * k, tip_radius=cue.specs.tip_radius * k,
                             shaft_radius_at_tip=cue.specs.shaft_radius_at_tip * k,
                             shaft_radius_at_butt=cue.specs.shaft_radius_at_butt * k)
    system = pt.System(cue=cue, table=table, balls=balls)
    res = default_resolver()
    if dimless:
        f = res.ball_ball.friction
        res = attrs.evolve(res, ball_ball=attrs.evolve(res.ball_ball, friction=AlciatoreBallBallFriction(a=f.a, b=f.b, c=f.c / math.sqrt(k))))
    return system, PhysicsEngine(resolver=res)

def run(shot, k, dimless):
    system, engine = build(shot, k, dimless)
    pt.simulate(system, engine=engine, inplace=True)
    seq = [(e.event_type.value, tuple(sorted(e.ids))) for e in system.events]
    times = [e.time for e in system.events]
    hist = {bid: [(s.t, s.rvw[0].copy()) for s in b.history.states] for bid, b in system.balls.items()}
    return seq, times, hist

def main():
    rng = np.random.default_rng(20261204)
    base_table = pt.Table.default()
    L = base_table.l
    shots = []
    for i in range(N):
        pos = layout(rng, base_table)
        tgt = pos[rng.integers(1, 7)] - pos[0]
        phi = (math.degrees(math.atan2(tgt[1], tgt[0])) + rng.uniform(-4, 4)) % 360
        shots.append(dict(pos=pos, V0=rng.uniform(1.0, 4.0), phi=phi, theta=rng.uniform(0, 5),
                          a=rng.uniform(-0.3, 0.3), b=rng.uniform(-0.3, 0.3)))
    dimless = VARIANT in ('dimless', 'all')
    differ = 0
    print(f'PTA run 1, variant {VARIANT}, k = {K}')
    for i, s in enumerate(shots):
        s1, t1, h1 = run(s, 1.0, dimless)
        s2, t2, h2 = run(s, K, dimless)
        same = s1 == s2
        if not same:
            differ += 1
            j = next((j for j, (a, b) in enumerate(zip(s1, s2)) if a != b), min(len(s1), len(s2)))
            info = f'first difference at event {j} of {len(s1)}/{len(s2)}: {s1[j] if j < len(s1) else None} vs {s2[j] if j < len(s2) else None}'
        else:
            info = ''
        # positions at matched states: scaled / K against original, in table lengths
        errs, terr = [], []
        if same:
            for bid in h1:
                for (ta, ra), (tb, rb) in zip(h1[bid], h2[bid]):
                    errs.append(np.max(np.abs(rb / K - ra)) / L)
            for ta, tb in zip(t1, t2):
                if ta > 0:
                    terr.append(abs(tb / SK / ta - 1))
        pe = max(errs) if errs else float('nan')
        te = max(terr) if terr else float('nan')
        print(f'shot {i:2d}: events {len(s1):3d} / {len(s2):3d}  same order {same!s:5}  '
              f'max |r/k - r|/L {pe:.2e}  max |t/sqrt k / t - 1| {te:.2e} {info}')
    print(f'sequences differing: {differ} of {N}')
    print('A6', 'KILLED' if differ > 2 else 'not killed', '(killed if more than 2 of 20 differ)')

main()
