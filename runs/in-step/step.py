"""Things tied to their next ones by like springs and shaken: how far out of step are two that stand d apart? For the page in-step.html.
Section 15a's "What a record is told from" (C5.79), beside runs/what-stays/check.py, whose claim this is.
The sum along the row is done exactly and the ways across by an even grid; then a shaken row, sheet and block are run as the page runs them.
Run: python3 -I runs/in-step/step.py
"""
import numpy as np
def apart(D, ways, g):
    """Mean square out of step, no ends: ties along the row 1, ties to the sides g, shaking 1."""
    if ways == 1 or g == 0: return D * 1.0
    n = 40000 if ways == 2 else 900; k = np.pi * (np.arange(n) + .5) / n; E = g * (2 - 2 * np.cos(k)); w = np.full(E.shape, 1 / n)
    if ways == 3: E = (E[:, None] + E[None, :]).ravel(); w = np.full(E.shape, 1 / n ** 2)
    c = np.arccosh(1 + E / 2); return float((w * -np.expm1(-c * D) / np.sinh(c)).sum())
def shaken(shape, g, D, turns, R, ends):
    """Every other thing at a time set level with its next ones, and knocked."""
    x = np.zeros(shape); P = np.indices(shape).sum(0) % 2; W = np.array([1.] + [g] * (len(shape) - 1)); S = 2 * W.sum(); got = np.zeros(len(D)); m = 0
    for t in range(turns):
        for p in (0, 1):
            h = sum(w * (np.roll(x, 1, a) + np.roll(x, -1, a)) for a, w in enumerate(W)) / S; x = np.where(P == p, h + R.standard_normal(shape) / np.sqrt(S), x)
        if t > turns // 4 and t % 5 == 0: got += [np.mean((x - np.roll(x, d, 0)) ** 2) for d in D]; m += 1
    return got / m
D = (1, 2, 4, 8, 16, 31, 128, 1024); print("mean square out of step, for two d apart, no ends\n" + " " * 24 + "".join(f"{d:9d}" for d in D))
for g, how in ((1, "as strong"), (.1, "a tenth"), (0, "cut")):
    for w, nm in ((1, "row"), (2, "sheet"), (3, "block")): print(f"sides {how:10s} {nm:6s} " + "".join(f"{apart(d, w, g):9.3f}" for d in D))
print("far apart in a block: sides as strong %.3f, a tenth %.3f" % (apart(1e9, 3, 1), apart(1e9, 3, .1)))
R = np.random.default_rng(5); D = (1, 2, 4, 8, 16); print("shaken and measured, in the page's boxes" + "".join(f"{d:9d}" for d in D))
for shape, nm in (((64, 64), "sheet 64 by 64"), ((64, 20, 20), "block 64 by 20 by 20")):
    for g in (1, .1): print(f"{nm:22s} sides {g:<4}       " + "".join(f"{v:9.3f}" for v in shaken(shape, g, D, 3000 if len(shape) == 2 else 1500, R, 0)))
