"""Which slips show: a record that holds more than it needs (papers/essays/73-the-total-at-the-foot.md). Exact, in
fractions, but for the balls. All of it classical: a check sum, a closed traverse, an outlier."""
import random
from fractions import Fraction as F
R = random.Random(7)
class Z:                                                   # a pair of fractions, multiplied as a turn and a stretch
    def __init__(s, x, y=0): s.x, s.y = F(x), F(y)
    def __add__(s, o): return Z(s.x + o.x, s.y + o.y)
    def __sub__(s, o): return Z(s.x - o.x, s.y - o.y)
    def __mul__(s, o): return Z(s.x*o.x - s.y*o.y, s.x*o.y + s.y*o.x)
    def __truediv__(s, o): n = o.x**2 + o.y**2; return Z((s.x*o.x + s.y*o.y)/n, (s.y*o.x - s.x*o.y)/n)
    def __eq__(s, o): return s.x == o.x and s.y == o.y
def shape(n):
    while True:
        p = [Z(R.randint(-50, 50), R.randint(-50, 50)) for _ in range(n)]
        if all(not (p[i] == p[j]) for i in range(n) for j in range(i)): return p
def pairs(p):                                              # at corner k, the next side against the last
    n = len(p); return [(p[(k + 1) % n] - p[k])/(p[k] - p[k - 1]) for k in range(n)]
def walk(first, side, z):                                  # corners 1 .. n - 1 used on the way, corner 0 on coming home
    p, s = [first], side
    for k in range(1, len(z)): p.append(p[-1] + s); s = s*z[k]
    return p, p[-1] + s, s*z[0]                            # the corners, where it ends, and the first side as it comes again

print("1. A receipt: the prices, their total, and the total of each price times its line")
bad = 0
for _ in range(2000):
    v = [R.randint(1, 5000) for _ in range(R.randint(3, 30))]; A, B = sum(v), sum((i + 1)*x for i, x in enumerate(v)); k = R.randrange(len(v)); e = R.choice([-1, 1])*R.randint(1, 900)
    w = v[:]; w[k] += e; da = sum(w) - A; db = sum((i + 1)*x for i, x in enumerate(w)) - B; bad += not (da == e and F(db, da) == k + 1)
print(f"   2000 receipts, one price wrong: the first total says by how much, the two together say which line; wrong in {bad}")

print("2. A shape walked round, all its corners' pairs kept, one of them misread")
seen = found = by_gap = same = tot = 0
for _ in range(1000):
    n = R.randint(4, 14); p = shape(n); z = pairs(p); side = p[1] - p[0]; q, end, again = walk(p[0], side, z); assert end == p[0] and again == side
    k = R.randrange(n); e = Z(F(R.randint(2, 9), 7), F(R.randint(1, 9), 11)); w = z[:]; w[k] = w[k]*e
    q, end, again = walk(p[0], side, w); tot += 1; turned = not (again == side); seen += turned; gap = not (end == p[0]); by_gap += gap
    # the first side comes back times e; the gap is then (e - 1)(start - corner k): so the corner is told, and put right
    s = again/side; at = q[0] - (end - p[0])/(s - Z(1)); hit = [j for j in range(n) if q[j] == at]; v = w[:]; v[hit[0]] = v[hit[0]]/s if hit else v[0]; found += hit == [k] and s == e and all(a == b for a, b in zip(v, z))
print(f"   {tot} shapes of 4 to 14 corners: the first side does not come back as it was in {seen}; the walk ends off its start in {by_gap}, the rest being slips at the start itself")
print(f"   and by the two together, taking it that one corner slipped, which corner and by how much are told, and it is put right, in {found}")
hid = 0
for _ in range(1000):                                      # two corners' pairs left out, one of the others misread
    n = R.randint(4, 14); p = shape(n); z = pairs(p); side = p[1] - p[0]; w = z[:]; k = R.randint(1, n - 2); w[k] = w[k]*Z(F(9, 7), F(1, 5))
    q, _, _ = walk(p[0], side, w)
    try: y = pairs(q)
    except ZeroDivisionError: continue
    a, b, c = walk(p[0], side, y); hid += b == p[0] and c == side
print(f"   with the last two corners' pairs left out, one of the rest misread: what is had closes all the same, in {hid} of 1000")

print("3. A photo of a table, a known thing held a share u of the way up")
two = three = alike = 0
for _ in range(1000):
    size = [F(R.randint(5, 90)) for _ in range(3)]; scale = F(R.randint(2, 40), 7); u = F(R.randint(1, 60), 100); k = R.randrange(3)
    photo = [x*scale/(1 - u if i == k else 1) for i, x in enumerate(size)]; f = [x/y for x, y in zip(size, photo)]     # the size of life each one gives
    j = (k + 1) % 3; two += f[k] != f[j]; odd = [i for i in range(3) if all(f[i] != f[m] for m in range(3) if m != i)]; three += odd == [k]
    g = [x/(x*scale/(1 - u)) for x in size]; alike += len(set(g)) == 1
print(f"   one of two known things held up: they do not agree in {two} of 1000, and nothing says which; one of three: the odd one is it in {three}")
print(f"   all three held up alike: they agree, on the wrong size, in {alike}")

print("4. A ball set down off a round hilltop by as much as the push would move it, eight hollows, and a second the same (the turn even out to a quarter either way)")
n = 400000; ag = right = rr = 0
for _ in range(n):
    t = R.random(); d = lambda: int((t + 4*(R.random() - .5)) // 1); a, b = d(), d(); right += a == 0; ag += a == b; rr += a == b == 0
print(f"   right {right/n:.3f} (1/4); two end alike {ag/n:.3f} (11/48 = {11/48:.3f}); alike, and right {rr/ag:.3f} (3/11 = {3/11:.3f})")

print("5. Two corners misread, and three")
def ends(z, w, p, side): _, end, again = walk(p[0], side, w); return end == p[0], again == side
both = like = none = 0
for _ in range(1000):
    n = R.randint(5, 14); p = shape(n); z = pairs(p); side = p[1] - p[0]; i, j, k = R.sample(range(n), 3); e = lambda: Z(F(R.randint(2, 9), 7), F(R.randint(1, 9), 11))
    w = z[:]; w[i] = w[i]*e(); w[j] = w[j]*e(); both += ends(z, w, p, side) != (True, True)
    i, j, k = sorted((i, j, k)); a = R.choice([F(1, 2), F(3, 2), F(5, 7)]) # three slips matched: every later corner moved, and the last back in place
    # corners up to i stay, those from i+1 to j and j+1 to k are carried by the slips; the third is set so that side and end come back
    m = p[j] - p[i]; q = p[k] - p[j]; e1 = Z(a, F(1, 3)); t = (p[k] - p[i] - m*e1)/q
    if t == Z(0): none += 1; continue
    w = z[:]; w[i] = w[i]*e1; w[j] = w[j]*(t/e1); w[k] = w[k]*(Z(1)/t); none += ends(z, w, p, side) == (True, True)
print(f"   1000 shapes with two corners misread: one number or the other shows it in {both}; with three matched ones nothing shows in {none}")
