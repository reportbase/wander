"""Diagnostic after X3's run (not a prediction): where the float pair first errs, did an intermediate product a*v or
a*h, or the pre-rescale integers, pass 2^53? Same seed and draws as integers.py."""
import math, random
random.seed(20261209)
first_err = []; prod_over = 0
for _ in range(10000):
    H, V = 1, 0; h, v = 1.0, 0.0; th = 0.0
    for _k in range(60):
        a = random.choice((-3, -2, -1, 1, 2, 3))
        big = max(abs(a * V), abs(a * H))
        H, V = H - a * V, V + a * H
        if max(abs(H), abs(V)) >= 2**53: break
        while H % 2 == 0 and V % 2 == 0: H //= 2; V //= 2
        h, v = h - a * v, v + a * h
        while (h / 2).is_integer() and (v / 2).is_integer() and max(abs(h), abs(v)) > 1: h /= 2; v /= 2
        th += math.atan(a)
        if th > math.pi / 2: th -= math.pi
        elif th <= -math.pi / 2: th += math.pi
        if (h, v) != (float(H), float(V)):
            first_err.append(big >= 2**53); break
print(f'chains whose pair erred: {len(first_err)}; of them, a product a*v or a*h had passed 2^53 at the first error: {sum(first_err)}')
