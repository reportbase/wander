"""Even slots laid on the chord, and a chord whose ends are not as far off (30 Dec 2026; C2.36, `fence-corner.html`).

A chord from (p, 0) to (0, r); place t along it is ((1 - t)p, t r), so b/a = s stands at t = ps/(r + ps). K even slots have
edges at s = tan(j pi/2K). By hand: the turn per unit of t is pr/|place|^2, so the longest slot over the shortest tends,
as K grows, to the farther end's distance squared over the chord's nearest, 1 + (longer/shorter)^2, which is least, 2,
at even ends, and is never reached.
"""
from math import tan, pi

def widths(K, p=1.0, r=1.0, doubling=False):
    s = [2.0 ** (j - K / 2) if doubling else tan(j * pi / 2 / K) for j in range(1, K)]
    e = [0.0] + [p * x / (r + p * x) for x in s] + [1.0]
    return [b - a for a, b in zip(e, e[1:])]

def ratio(*a, **k):
    w = widths(*a, **k)
    return max(w) / min(w)

even = [ratio(K) for K in range(2, 2001)]
assert max(even) < 2
print('even ends, K = 4, 8, 12, 16, 24:', [round(ratio(K), 3) for K in (4, 8, 12, 16, 24)], ' largest of K = 2 to 2,000:', round(max(even), 5))
for q in (1.0, 1.25, 1.5, 2.0, 3.0):
    lim = 1 + q * q
    assert max(ratio(K, q, 1.0) for K in range(2, 600)) < lim and ratio(4000, q, 1.0) > lim * .995
    print(f'one end {q} times as far: K = 12 {ratio(12, q, 1.0):.3f}, K = 4,000 {ratio(4000, q, 1.0):.3f}, limit {lim:.3f}')
print('at the doublings of b/a, K = 4, 8, 12, 16, 24:', [round(ratio(K, doubling=True), 2) for K in (4, 8, 12, 16, 24)])
t = [2.0 ** n / (1 + 2.0 ** n) for n in range(0, 12)]
d = [b - a for a, b in zip(t, t[1:])]
print('room of each doubling over the one before:', [round(b / a, 3) for a, b in zip(d, d[1:])])
