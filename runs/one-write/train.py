"""A train and its stops: what a list of places come to holds of a stop, with no clock, with one on the wall, with one on the train's own wheels.
The write is check.py's (R1866), in exact fractions; with no clock the places stay a station wide (R1862, "When the thing has gone a place").
For the page train-stops.html.  A few seconds.   Run: python3 -I runs/one-write/train.py
"""
import importlib.util, os, random
from fractions import Fraction as F
spec = importlib.util.spec_from_file_location('one', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check.py')); one = importlib.util.module_from_spec(spec); spec.loader.exec_module(one)

class Kept(one.Home):
    """the write, with its list: what came, and home after it"""
    def __init__(s, clock): super().__init__(F(1)); s.clock = clock; s.list = []
    def _gone(s):
        if s.clock != 'none': super()._gone()
    def to(s, x):
        while abs(x - s.h) >= s.w:
            up = x > s.h; s.h += s.w if up else -s.w; s.acts += 1; s._gone(); s.list.append(('+' if up else '-', s.h))
        s.off = max(s.off, abs(x - s.h) / s.w)
    def beat(s, x): up = x >= s.h; super().beat(x); s.list.append(('U' if up else 'D', s.h))

def run(way, clock, strikes=()):
    """way: [(when, where)], straight between.  strikes: whens on the wall, or how far the wheels have gone"""
    H = Kept(clock); todo = list(strikes); s = F(0)
    for (t0, x0), (t1, x1) in zip(way, way[1:]):
        d = abs(x1 - x0)
        while todo and (todo[0] <= t1 if clock == 'wall' else d and todo[0] <= s + d):
            z = todo.pop(0); x = x0 + (x1 - x0) * ((z - t0) / (t1 - t0) if clock == 'wall' else (z - s) / d); H.to(x); H.beat(x)
        H.to(x1); s += d
    return H

def evenly(way):
    o = [(F(0), way[0][1])]; s = F(0)
    for (_, a), (_, b) in zip(way, way[1:]):
        if a != b: s += abs(b - a); o.append((s, b))
    return o

def made(r):
    """a way with stops in it, at any pace; and its longest stop"""
    t, x = F(0), F(0); o = [(t, x)]
    for _ in range(r.randint(3, 9)):
        if r.random() < .5: t += F(r.randint(2, 60), 7)
        else: x = F(r.randint(0, 80), 11); t += F(r.randint(1, 40), 9)
        o.append((t, x))
    t += F(r.randint(8, 60), 7); o.append((t, x)); return o

if __name__ == '__main__':
    r = random.Random(8); n = 2000; same = dict(none=0, wheels=0, wall=0, uneven=0); most = {k: 0 for k in same}
    for _ in range(n):
        w = made(r); e = evenly(w); wall = [F(k) for k in range(1, 200)]; z = F(0); un = []
        while z < 200: z += F(r.randint(1, 16), 9); un.append(z)
        for k in same:
            c = 'wall' if k == 'uneven' else k; st = dict(none=(), wheels=[F(2 * i + 1, 2) for i in range(200)], wall=wall, uneven=un)[k]
            a, b = run(w, c, st), run(e, c, st); same[k] += a.list == b.list; most[k] = max(most[k], a.off, b.off)
    print(f'1. {n:,} ways with stops in them, each beside the same way gone evenly with none: how many leave the same list')
    for k, what in (('none', 'no clock'), ('wheels', "a clock on the train's wheels"), ('wall', 'a clock on the wall'), ('uneven', 'an uneven one')): print(f'   {what:30s} {same[k]:5d}   home never more than a place off: {most[k] <= 1}')
    S = F(33, 10); print("2. THE PAGE'S TRAIN, stopped at 3.3 stations for n strikes of the wall clock: how far apart a flag and home are, in stations; and the entries when it goes on, till the next strike")
    for k in (0, 1, 2, 5, 9, 20):
        H = run([(F(0), F(0)), (S, S), (S + k, S)], 'wall', [F(i) for i in range(1, 60)]); w = H.w; m = H.acts; x = S + F(16, 10) * F(7, 10); H.to(x); print(f'   {k:2d} strikes: {float(w):.3g}; then {H.acts - m} entries')
    H = run([(F(0), F(0)), (S, S), (S + 20, S)], 'none'); print(f'   no clock, 20 beats: {float(H.w):.3g}')
    H = run([(F(0), F(0)), (S, S), (S + 20, S)], 'wheels', [F(2 * i + 1, 2) for i in range(99)]); print(f'   on the wheels, 20 beats: {float(H.w):.3g}')
    way = [(F(0), F(0)), (S, S), (S + 9, S), (S + 9 + F(37, 16), F(7)), (S + 9 + F(37, 16) + F(25, 7), F(9, 2)), (S + 9 + F(37, 16) + F(25, 7) + F(3, 2), F(6))]
    print("3. THE PAGE'S WAY, with its stop of nine beats and without: entries kept"); W = [F(i) for i in range(1, 60)]
    for k, st in (('none', ()), ('wheels', [F(2 * i + 1, 2) for i in range(99)]), ('wall', W)): a, b = run(way, k, st), run(evenly(way), k, st); print(f'   {k:7s} {len(a.list)} and {len(b.list)}, the same list: {a.list == b.list}')
