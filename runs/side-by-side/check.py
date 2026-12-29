"""Two of section 15a's things put together (essay 74): one that keeps a place sharply and gives way to the next (the
marble in its grooves, R1862), and one whose places are as wide as a part of a step (sand, R1855). Made-up streams: they
show what follows from the rule, and are no evidence about the world.

Home is an edge. At each read the thing moves by chance, home goes to the middle of the place it is in, and the next
places are f times as wide as that step. J is how many places there are to each side of home; a thing beyond the last is
taken as in it. Counted in the spread of the thing's moves."""
import numpy as np
P, T, CUT = 4000, 3000, 1000
def follow(J, f):
    rng = np.random.default_rng(74); d = np.zeros(P); w = np.ones(P); got = []; ws = []
    for t in range(T):
        d = d + rng.normal(0, 1, P); go = np.sign(d) * (np.minimum(np.floor(np.abs(d) / w), J - 1) + .5) * w
        d = d - go; w = np.maximum(f * np.abs(go), 1e-12)      # a floor, so that a home that is lost stays inside the machine's figures
        if t >= CUT: got.append(np.mean(d * d)); ws.append(np.median(w))
    h = len(got) // 2; return np.mean(got[:h]) ** .5, np.mean(got[h:]) ** .5, np.median(ws)
print("How far off home is after a read (root mean square), first half and second half of the count, and the middling width")
for name, f in (("as wide as the step", 1.0), ("sand's part, 0.625", .625)):
    print(name)
    for J in (1, 2, 3, 4, 8, 64): print("   places to each side %3d: most a step can grow %.2f times;  off %7.2f then %7.2f;  width %.2g" % (J, (J - .5) * f, *follow(J, f)))
print("\nA thing that holds still, one place to each side: how far off after 5, 10 and 20 reads, from a third of a place, places as wide as the step")
d, w = 1 / 3, 1.0
for t in range(1, 21):
    s = w / 2 * np.sign(d); d -= s; w = abs(s)
    if t in (5, 10, 20): print("  ", t, "%.2g" % abs(d))
print("\nHow far home can go in all where the longest step makes narrower places, in first places: (J - 1/2)/(1 - (J - 1/2) f)")
for J, f in ((1, 1.0), (1, .625), (2, .5), (2, .625)):
    w, far = 1.0, 0.0
    for t in range(4000): far += (J - .5) * w; w *= (J - .5) * f
    print("   J %d, f %.3f: added up %.6f, by the formula %.6f" % (J, f, far, (J - .5) / (1 - (J - .5) * f)))
