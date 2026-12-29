"""A ball set down off a round hilltop, or knocked there: how often it ends in the thing's own hollow (plans/claim-demos.md,
section 63; the paper's section 15a, "A ridge"). On the round top what counts is the push plus where it was set down, as
two arrows added. d is how far off against how far the push would move it. The turn is a writer's."""
import math
def one(d, M, n=20000):
    s = 0
    for i in range(n):
        u = math.pi*(i + .5)/n; s += max(0, 1 - abs(math.atan2(d*math.sin(u), 1 + d*math.cos(u)))*M/(2*math.pi))
    return s/n
def knocked(d, M, n=200): return sum(one(d*math.sqrt(-2*math.log(1 - (i + .5)/n)), M, 1000) for i in range(n))/n
for name, f, ds in (("set off, any way round", one, (.1, 1, 10)), ("knocked, by a bell of that spread each way", knocked, (.1, 1, 10))):
    for d in ds: print(f"{name}, by {d:g}: right with 2, 4, 8 hollows", ", ".join(f"{f(d, M):.3f}" for M in (2, 4, 8)), "; chance 0.500, 0.250, 0.125")
