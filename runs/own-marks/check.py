"""A thing that rests in marks its own move has made (plans/own-marks.md). Made-up streams, no evidence about the world.
Row:    a move of d makes a whole row of hollows about where it stopped, each f d wide, and it lies in the middle one.
Trough: a move of d makes one trough, d long, and it lies at the trough's end. Told which side the thing is on, it goes to
        the middle of the ground between home and the nearest end on that side; where no end is left, on by g times the
        last step. An end lasts L reads."""
import numpy as np
S3 = 3 ** .5
def kinds(r, P): return {'by a bell': lambda: r.normal(0, 1, P), 'all of one size': lambda: r.choice([-1., 1.], P),
    'evenly up to a most': lambda: r.uniform(-S3, S3, P), 'resting nine reads in ten': lambda: r.normal(0, 10 ** .5, P) * (r.random(P) < .1)}
def row(f, move, P, T=3000, w0=1.):
    x, w, s, n = np.zeros(P), np.full(P, w0), 0, 0
    for t in range(T):
        x = x + move(); j = np.round(x / w); x = x - j * w
        w = np.where(j != 0, f * np.abs(j) * w, w)          # no move, no new marks: the old ones stay
        if t >= T // 2: s += np.mean(x * x); n += 1
    return s / n
def rowstill(f, P=200000, T=200):
    r = np.random.default_rng(1); x, w = r.uniform(-.5, .5, P), np.full(P, f)   # just come by a step of 1, places 1 wide
    for t in range(T):
        j = np.round(x / w); x = x - j * w; w = np.where(j != 0, f * np.abs(j) * w, w)
    return np.mean(np.log2(1 / w))
def trough(L, g, move, P=600, T=2500, still=False, seed=3):
    r = np.random.default_rng(seed); x = r.uniform(-.5, .5, P) if still else np.zeros(P)
    h, d = np.zeros(P), np.full(P, .5); E = np.full((P, L), np.nan); s = n = 0
    for t in range(T):
        if not still: x = x + move()
        side = np.where(x >= h, 1., -1.); gap = (E - h[:, None]) * side[:, None]
        near = np.nanmin(np.where(gap > 1e-300, gap, np.inf), axis=1)
        step = np.where(np.isfinite(near), near / 2, g * d)
        E[:, t % L] = h; h = h + side * step; d = step
        if not still: E -= h[:, None]; x = x - h; h = np.zeros(P)
        if still or t >= T // 2: s += np.mean((x - h) ** 2); n += 1
    return (np.sqrt(np.mean((x - h) ** 2)), np.median(d)) if still else s / n
if __name__ == '__main__':
    r = np.random.default_rng(65)
    print('ROW. Mean square off after a read, over that of the move, once settled')
    for f in (.3, .5, .625, .8, .95):
        print(f'  f {f:<5}', '  '.join(f'{k}: {row(f, m, 1500):.3f}' for k, m in kinds(r, 1500).items()))
    print('  f 1, begun at 1, 10 and 100 times the move:', *(f'{row(1., kinds(r, 1500)["by a bell"], 1500, w0=w):.2f}' for w in (1., 10., 100.)))
    print('  begun at 10 times the move, f .625:', f'{row(.625, kinds(r, 1500)["by a bell"], 1500, 6000, 10.):.3f}')
    print('  a thing that holds still: bits told in all after the first move;', ', '.join(f'f {f}: {rowstill(f):.2f}' for f in (.3, .5, .625, .8)))
    print('    by the sum log2(1/f)/f:', ', '.join(f'{np.log2(1 / f) / f:.2f}' for f in (.3, .5, .625, .8)))
    print('TROUGH. A thing that holds still, ends that last: off after 20 reads', f'{trough(40, 2., None, T=20, still=True)[0]:.1e}', '; 2^-20 is', f'{2 ** -20:.1e}')
    for L, g in ((1, 1.5), (2, 1.5), (3, 1.5)): print(f'   ends lasting {L} reads: off after 20 and 40 reads', *(f'{trough(L, g, None, T=T, still=True)[0]:.1e}' for T in (20, 40)))
    B = lambda L: kinds(np.random.default_rng(L), 600)["by a bell"]
    print('  A thing that moves, by a bell. Mean square off after a read, over that of the move')
    for g in (1., 1.2, 1.35, 1.5, 1.75):
        print(f'   on by {g:<4}', '  '.join(f'ends last {L}: {trough(L, g, B(L)):.3g}' for L in (1, 2, 3, 5, 10, 40)))
    for g in (2.2, 3.): print(f'   on by {g}, ends last 1, after 100, 200 and 400 reads:', *(f'{trough(1, g, B(1), T=T):.2g}' for T in (100, 200, 400)))
    x = np.zeros(4000); s = []
    for t in range(3000): x += r.normal(0, 1, 4000); x -= np.sign(x); s.append(np.mean(x * x))
    print(f'   a step always as long as the spread of the moves, told to it: {np.mean(s[1500:]):.3f}')
    print('  The four ways of moving, on by 1.35, ends last 1:', '  '.join(f'{k}: {trough(1, 1.35, m):.3f}' for k, m in kinds(r, 600).items()))
