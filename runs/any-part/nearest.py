# The half with K made the nearest whole number (R1857, R1862; Reads and Writes section 5, "K from home's last step").
# The nearest whole number can give places up to 1 1/4 times as wide as was asked, so F is 5/8 and the bound 1/(1 - F) is 2 2/3.
# Is twice then passed? Exact, in fractions, lengths in units of half the way right round (pi is 1). Nothing here is evidence about the world.
from fractions import Fraction as Q
from math import floor, ceil

def run(moves, s, d, n, whole):
    """s home's last step, d how far the thing is from home after a read; the thing's place is kept and home goes to its middle."""
    S = M = Q(0); Ks = []; state = (s, d); back = None
    for i in range(n):
        m = moves[i % len(moves)]; e = d + m
        assert -1 < e < 1
        x = 2 / s; K = max(2, floor(x + Q(1, 2)) if whole == "nearest" else ceil(x)); w = Q(1) / K
        j = floor(e / w); assert e / w != j                   # never on an edge
        mid = (j + Q(1, 2)) * w; s, d = abs(mid), e - mid
        S += s * s; M += m * m; Ks.append(K)
        if back is None and i % len(moves) == len(moves) - 1 and (s, d) == state: back = i + 1
    return S / M, Ks, back

print("A. The widest places over what was asked, K the nearest whole number to x and 2 at least, x from 2 up:")
print("  ", max((Q(x, 1000) / max(2, floor(Q(x, 1000) + Q(1, 2))), Q(x, 1000)) for x in range(2000, 60000)), "just under x = 5/2, so 5/4 is the line")
print("   F = 5/8, and 1/(1 - F) =", 1 / (1 - Q(5, 8)))
e = Q(1, 1000)
moves = [Q(5, 12) + e, -Q(1, 3) - e]
print("B. Moves turn about, 5/12 and -1/3 of half the way round, each a thousandth more:")
for whole in ("nearest", "least that is large enough"):
    r, Ks, back = run(moves, Q(3, 4), Q(1, 4) - e / 2, 2000, whole)
    print(f"   K the {whole}: home's steps {float(r) ** .5:.4f} times the moves, by the mean of the squares; the last K's {Ks[-4:]};",
          f"back where it began after {back} reads" if back else "does not come back to where it began")
