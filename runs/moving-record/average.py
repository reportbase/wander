"""From half a slot between reads on, what a cycle still gains (plans/moving-record.md, "Where a cycle gains nothing").

Slots are 1 long. The thing moves by up to half a slot either way between reads, evenly. The widest it can be out is a
half either way, with a cycle or with none. This measures the mean (root mean square) distance just after a read.
A made-up stream, and no evidence about the world."""
import math, random
random.seed(51)
N, D = 400000, 64                         # reads; places to a slot for the whole record

def alone():
    t = 0.0
    for _ in range(N): t += (random.random() - .5) ** 2
    return math.sqrt(t / N)
def step(s):
    """Home goes one step s toward the kept side; the thing is put where home then stands. Widest seen, too."""
    d, t, w = 0.0, 0.0, 0.0
    for i in range(N):
        d += random.random() - .5
        d += -s if d > 0 else s
        t += d * d; w = max(w, abs(d))
    return math.sqrt(t / N), w
def record(n):
    """The whole record used as well as it can be: the chance of each place, spread by the move, cut at home."""
    p = [1 / D] * D; lo = 0; x = random.random() * D; t = 0.0
    for i in range(n):
        x += (random.random() - .5) * D
        c = [0.0]
        for v in p: c.append(c[-1] + v)
        h = D // 2; q = []
        for j in range(len(p) + 2 * h):                        # spread evenly over 2h + 1 places
            q.append(c[min(j + 1, len(p))] - c[max(j - 2 * h, 0)])
        lo -= h
        a = 0.0; half = sum(q) / 2; k = 0
        while a < half: a += q[k]; k += 1
        if x >= lo + k: q = q[k:k + D]; lo += k
        else: b = max(k - D, 0); q = q[b:k]; lo += b
        z = sum(q); p = [v / z for v in q]
        m = lo + .5 + sum(j * v for j, v in enumerate(p))
        t += (x - m) ** 2
    return math.sqrt(t / n) / D
print(f'a read alone, home left where it is:   {alone():.3f} (1/root 12 = {1/math.sqrt(12):.3f}), widest 0.500')
for s in (.5, 1 / math.sqrt(12), .2):
    a, w = step(s); print(f'one step of {s:.3f}, put at home:         {a:.3f}, widest {w:.3f}')
print(f'the whole record, put at its mean:     {record(150000):.3f}')
