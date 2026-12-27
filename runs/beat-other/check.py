"""The beat as another thing's leaving (plans/beat-other.md).  One cycle reads two things, A and B, on a line.  A is read by
R1866's rule (runs/one-write/check.py's Home): a read at a beat, or as soon as A has gone one place from home.  A has no beat
of its own: its beats are B's leavings.  B is read with K held (one place a leaving, its places never narrowing), or by
R1866's rule with A's leavings as its beats.  Exact parts in fractions; made-up moves, never evidence about the world.
Run: python3 -I runs/beat-other/check.py
"""
import importlib.util, math, random, os
from fractions import Fraction as F

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('onewrite', os.path.join(here, '..', 'one-write', 'check.py'))
ow = importlib.util.module_from_spec(spec); spec.loader.exec_module(ow)

class Home(ow.Home):
    def to(s, x):
        n = s.leaves; super().to(x); return s.leaves - n

class Held:
    """K held: home goes one place at each leaving, the places never change"""
    def __init__(s, w=1, h=0): s.w = w; s.h = h; s.leaves = 0
    def to(s, x):
        n = s.leaves
        while abs(x - s.h) >= s.w: s.h += s.w if x > s.h else -s.w; s.leaves += 1
        return s.leaves - n

def step(A, B, xa, xb, symmetric):
    """A moves to xa, then B to xb; each leaving of B is a beat for A, and with symmetric each leaving of A one for B"""
    la = A.to(xa)
    if symmetric:
        for _ in range(la): B.beat(xb)
    lb = B.to(xb)
    for _ in range(lb): A.beat(xa)
    return la, lb

def exact():
    out = ['1. Exact, in fractions']
    # P1: A holds still at 3/11; B goes on evenly with K held, one place a leaving
    A, B = Home(F(1)), Held(F(1)); xa = F(3, 11)
    for k in range(1, 241): step(A, B, xa, F(k, 4), False)
    out.append(f'   P1. A still, B on evenly to 60 places with K held: B left {B.leaves} times, A\'s place 1/2^{math.log2(1 / A.w):.0f} of the first, '
               f'A\'s home within one place: {abs(xa - A.h) <= A.w}')
    # P2: both rest: the record is the same with rests put in on both
    r = random.Random(7); path = [(F(r.randint(-40, 40), 8), F(r.randint(-40, 40), 8)) for _ in range(200)]
    def record(p, sym):
        A, B = Home(F(1)), Home(F(1)); rec = []
        for xa, xb in p:
            step(A, B, xa, xb, sym); rec.append((A.h, A.w, B.h, B.w))
        rec2 = [rec[0]] + [x for i, x in enumerate(rec[1:], 1) if x != rec[i - 1]]
        return rec2, A.acts + B.acts
    def ramp(p):                                                    # each move made in small steps, so the paths pass through the same ways
        q = [(F(0), F(0))]
        for xa, xb in p:
            a0, b0 = q[-1]; q += [(a0 + (xa - a0) * j / 8, b0 + (xb - b0) * j / 8) for j in range(1, 9)]
        return q[1:]
    p = ramp(path); rested = []
    for i, x in enumerate(p): rested += [x] * (1 + (i % 7 == 0) * 50)
    for sym in (False, True):
        a, b = record(p, sym), record(rested, sym)
        out.append(f'   P2. {"each the other\'s beat" if sym else "B\'s leavings A\'s beats"}: both resting 50 steps in every 7 leaves the same record: {a == b}')
    # P3: B by R1866's rule with no beat of its own (A still, so A never leaves); B on evenly from 0 to D
    for k in (4, 10, 14):
        A, B = Home(F(1)), Home(F(1)); xa = F(3, 11); D = 2 ** k
        for j in range(1, 4 * D + 1): step(A, B, xa, F(j, 4), True)
        out.append(f'   P3. A still, B on evenly to 2^{k:<2d} with no beat of its own: B left {B.leaves} times, A told {math.log2(1 / A.w):.0f} bits (foretold {k + 1})')
    return out

def moves(r, kind):
    if kind == 'bell': return r.gauss(0, 1)
    if kind == 'rests nine in ten': return r.gauss(0, 1) * math.sqrt(10) if r.random() < .1 else 0.
    return 1.

def go(r, kind, d, looks):
    """one look's move: evenly d a unit; by chance a bell of spread 1 a unit, or of spread √10 in the units it moves at all"""
    if kind == 'evenly': return d / looks
    return (0. if d == 0 else 1. if kind == 'bell' else math.sqrt(10)) * r.gauss(0, 1) / math.sqrt(looks)

def paths(kind_a, kind_b, sym, held, n=500, looks=32, runs=100, seed=11):
    r = random.Random(seed); worst_off = 0.; ratio = []; beats = 0; loss = 0.; M = 0.
    for run in range(runs):
        A = Home(1., 0, 1e-12); B = Held(1.) if held else Home(1., 0, 1e-12); xa = xb = 0.
        lo = hi = 0.; span = 0.; last = 0
        for t in range(n):
            da, db = moves(r, kind_a), moves(r, kind_b); a0 = xa
            for k in range(looks):
                xa += go(r, kind_a, da, looks); xb += go(r, kind_b, db, looks)
                lo, hi = min(lo, xa), max(hi, xa)
                was = A.acts - A.leaves; step(A, B, xa, xb, sym and not held); nb = A.acts - A.leaves - was
                if nb > 0:                                          # a beat came: the span A covered since the last one
                    span = max(span, hi - lo); lo = hi = xa
                    if t > n // 2: beats += nb
                if t > n // 2:
                    loss += A.w ** 2 / 12; worst_off = max(worst_off, abs(xa - A.h) / A.w)
                    if span > 0: ratio.append(A.w / span)
            if t > n // 2: M += (xa - a0) ** 2
    m = M / runs / (n - n // 2 - 1)
    return worst_off, max(ratio) if ratio else float('nan'), beats / runs / (n - n // 2 - 1), loss / runs / (n - n // 2 - 1) / looks / max(m, 1e-12)

def even_beat(kind_a, per, n=500, looks=32, runs=100, seed=11):
    """the same A beaten by an outside beat, even, `per` beats a unit, for comparison only"""
    r = random.Random(seed); loss = 0.; M = 0.
    every = max(1, round(looks / per)) if per > 0 else 10 ** 9
    for run in range(runs):
        A = Home(1., 0, 1e-12); xa = 0.
        for t in range(n):
            da = moves(r, kind_a); a0 = xa
            for k in range(looks):
                xa += go(r, kind_a, da, looks)
                A.to(xa)
                if (t * looks + k) % every == 0: A.beat(xa)
                if t > n // 2: loss += A.w ** 2 / 12
            if t > n // 2: M += (xa - a0) ** 2
    m = M / runs / (n - n // 2 - 1); return loss / runs / (n - n // 2 - 1) / looks / max(m, 1e-12)

if __name__ == '__main__':
    print('\n'.join(exact()))
    print('\n2. Moves by chance, 100 paths of 500 units, the last half kept; A\'s worst place off, its widest place over the most it covered between two beats, beats a unit, its loss over its mean square move a unit')
    cases = [('bell', 'bell', False, True, 'P4a. B by chance, K held'), ('bell', 'bell', True, False, 'P4b. each the other\'s beat'),
             ('bell', 'rests nine in ten', True, False, 'P5.  B rests nine units in ten'), ('rests nine in ten', 'bell', True, False, 'P6.  A rests nine units in ten')]
    for ka, kb, sym, held, name in cases:
        off, rat, bt, ls = paths(ka, kb, sym, held)
        print(f'   {name:34s} off {off:.3f}  widest/most-between-beats {rat:.2f}  beats a unit {bt:.2f}  loss {ls:.4f}  even outside beat at that rate {even_beat(ka, bt):.4f}')
