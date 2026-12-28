"""The baker's fold (bakers-fold.html; Reads and Writes section 5, C5.73). Dough one long and one thick is stretched to twice its length, and its far half laid on the near one,
turned over (folded) or not (cut). A raisin is at x along and y up. In fractions, but for the last check.   Run: python3 -I runs/bakers-fold/fold.py"""
from fractions import Fraction as F
import random, math
random.seed(52); H = F(1, 2)
def go(x, y, way):
    if x < H: return 2 * x, y / 2, 0
    return (2 - 2 * x, 1 - y / 2, 1) if way == 'folded' else (2 * x - 1, (y + 1) / 2, 1)
def back(x, y, way):
    if y < H: return x / 2, 2 * y
    return (1 - x / 2, 2 - 2 * y) if way == 'folded' else ((x + 1) / 2, 2 * y - 1)
R = [(F(2 * random.randrange(10 ** 6) + 1, 2 * 10 ** 6 + 3), F(2 * random.randrange(10 ** 6) + 1, 2 * 10 ** 6 + 9)) for _ in range(2000)]
for way in ('folded', 'cut'):
    ok = 0
    for p in R:
        x, y = p
        for _ in range(40): x, y, _b = go(x, y, way)
        for _ in range(40): x, y = back(x, y, way)
        ok += (x, y) == p
    print(f'{way}: {ok} of {len(R)} raisins come back to their own places from 40 folds, by where they are and their layer alone')
    wrong = 0; told = {}
    for n in range(7):
        for k in range(6):
            K = 2 ** k; most = set()
            for p in R[:200]:
                x, y = p
                for _ in range(n): x, y, _b = go(x, y, way)
                r = int(y * K); got = set()
                # every layer the height kept leaves open, taken back
                for i in range(2 ** n):
                    if F(i, 2 ** n) < F(r + 1, K) and F(i + 1, 2 ** n) > F(r, K):
                        u, v = x, (max(F(i, 2 ** n), F(r, K)) + min(F(i + 1, 2 ** n), F(r + 1, K))) / 2
                        for _ in range(n): u, v = back(u, v, way)
                        got.add(u)
                wrong += p[0] not in got; most.add(len(got))
            told[n, K] = most
    print('   first places left open, after 0 to 6 folds, by how many heights are told apart (the true one always among them: %s)' % (wrong == 0))
    for k in range(6): print(f'      {2 ** k:3d}:', *['/'.join(map(str, sorted(told[n, 2 ** k]))).rjust(3) for n in range(7)])
    assert all(told[n, 2 ** k] == {max(1, 2 ** (n - k))} for n in range(7) for k in range(6))
    # the halves written down, and nothing else: how closely they tell the first place
    bad = 0
    for p in R:
        x, y = p; b = []
        for _ in range(10): x, y, h = go(x, y, way); b.append(h)
        lo, hi = F(0), F(1)
        for h in reversed(b): lo, hi = (lo / 2, hi / 2) if not h else ((1 - hi / 2, 1 - lo / 2) if way == 'folded' else ((lo + 1) / 2, (hi + 1) / 2))
        bad += not (lo <= p[0] <= hi and hi - lo == F(1, 1024))
    print(f'   the ten halves alone tell the first place to 1/1024 of the length: {len(R) - bad} of {len(R)}')
sw = 0
for x, y in R:
    u, v, _b = go(x, y, 'cut'); u, v, _b = go(v, u, 'cut'); sw += (v, u) == (x, y)
print(f'cut and laid on: along and up exchanged, the same step undoes it: {sw} of {len(R)}')
# along the dough by the share of the read's weight, x = 2 arctan(s)/pi (the writer's), the cut is the handover; the fold is the handover with the far half's answer exchanged
sh = lambda s: 2 * math.atan(s) / math.pi; w = 0
for _ in range(2000):
    s = math.tan(math.pi / 2 * random.random()); x = sh(s); hand = 2 * s / (1 - s * s) if s < 1 else (s - 1 / s) / 2; far = s >= 1
    w = max(w, abs(sh(hand) - float(go(x, 0, 'cut')[0])), abs(sh(1 / hand if far else hand) - float(go(x, 0, 'folded')[0])))
print(f'cut = the handover, folded = the handover with the far half exchanged, s to 1/s: off by at most {w:.0e}')
