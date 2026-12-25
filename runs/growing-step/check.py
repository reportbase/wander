"""A step that grows when it goes the same way twice (plans/growing-step.md). Made-up streams, no evidence about the world.
Each read tells home which side the thing is on. One push of a fixed size is then given toward it, by four laws:
glide    a body on ice: the push adds to its speed, and nothing slows it;
drag     the same with a part of the speed lost between reads;
rub      Rayleigh's law for grains or domains held by rubbing: from the last turn the move goes as the square of the push
         added since; a turn starts small again; a loop closed is forgotten and the older branch taken up;
shares   up by 1.33 and down to 0.7 (R1852), which has no size of its own.
The unit is the first step a fresh push gives. sigma is the spread of the thing's moves in that unit."""
import numpy as np
S3 = 3 ** .5
KINDS = {'by a bell': lambda r, P: r.normal(0, 1, P), 'all of one size': lambda r, P: r.choice([-1., 1.], P),
    'evenly up to a most': lambda r, P: r.uniform(-S3, S3, P), 'resting nine reads in ten': lambda r, P: r.normal(0, 10 ** .5, P) * (r.random(P) < .1)}
class Rub:
    """Many like contacts in one, each letting go at a strength r of its own, all strengths alike (Prandtl, Ishlinskii, Iwan).
    Home is the sum of how far each has been dragged: u^2 on the first push u, half of (change of u)^2 after a turn."""
    def __init__(s, P, R, n=2): s.r = (np.arange(R * n) + .5) / n; s.n = n; s.u = np.zeros(P); s.p = np.zeros((P, R * n))
    def push(s, side):
        s.u += side; new = np.clip(s.p, s.u[:, None] - s.r, s.u[:, None] + s.r); d = 2 * (new - s.p).sum(1) / s.n; s.p = new; return d
def run(law, sig, P=200, T=1200, drag=.5, seed=5, R=None, move=None):
    r = np.random.default_rng(seed); e = np.zeros(P); v = np.zeros(P); d = np.ones(P); last = np.ones(P); out = []; most = 0
    if law == 'rub': g = Rub(P, R or int(40 + 4 * np.sqrt(sig) * T ** .25))
    for t in range(T):
        e = e + sig * (move or KINDS['by a bell'])(r, P); side = np.where(e >= 0, 1., -1.); before = np.mean(e * e)
        if law == 'glide': v = v + side; e = e - v
        elif law == 'drag': v = drag * v + side; e = e - v
        elif law == 'one': e = e - side
        elif law == 'shares': d = np.where(side == last, d * 1.33, d * .7); last = side; e = e - side * d
        elif law == 'rub': e = e - g.push(side); most = max(most, np.abs(g.u).max())
        if t >= T // 2: out.append(before)
    if law == 'rub' and not R: assert most < len(g.r) / g.n, 'the strongest contact let go'
    return np.sqrt(np.mean(out)) / sig
if __name__ == '__main__':
    g = Rub(1, 40, 20); one = np.ones(1); f = lambda k, w: ' '.join(f'{g.push(w * one)[0]:.2f}' for _ in range(k))
    print('RUB. Six pushes one way:', f(6, 1), '| five back:', f(5, -1), '| on again:', f(7, 1))
    print('Off before a read, in spreads of the move. The best step, told, gives 1.26, and shares picked freely 1.44')
    S = (.25, 1, 4, 16, 64, 256, 1024); print(' ' * 9 + ''.join(f'{s:>9}' for s in S))
    for law in ('one', 'glide', 'drag', 'rub', 'shares'): print(f'{law:9s}' + ''.join(f'{run(law, s, T=1500):9.2f}' for s in S))
    print('rub over the fourth root of sigma:', ' '.join(f'{run("rub", s, T=1500) / s ** .25:.2f}' for s in S[3:]))
    print('rub, other ways of moving:'); [print(f'  {k:26s}' + ''.join(f'{run("rub", s, move=m):9.2f}' for s in S[1:6])) for k, m in KINDS.items()]
    print('rub, only so many strengths, sigma 64: strongest', ', '.join(f'{R}: {run("rub", 64, R=R):.2f}' for R in (4, 8, 16, 32, 64)))
