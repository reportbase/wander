"""After CLS run 1 (worked out after, R1599): where the principal class's largest byte deviation sits."""
import math, numpy as np
from cls import word
X = 10**7
sieve = np.ones(X + 1, bool); sieve[:2] = False
for i in range(2, math.isqrt(X) + 1):
    if sieve[i]: sieve[i*i::i] = False
for name, gen in (('principal', lambda: ((a, b) for b in range(1, math.isqrt(X // 5) + 1) for a in range(1, math.isqrt(X - 5*b*b) + 1) if sieve[a*a + 5*b*b])),
                  ('non-principal', lambda: ((u, v) for v in range(1, math.isqrt(2*X // 5) + 1) for u in range(1, math.isqrt(2*X - 5*v*v) + 1) if (u - v) % 2 == 0 and (u*u + 5*v*v) // 2 >= 2 and sieve[(u*u + 5*v*v) // 2]))):
    W = np.array([word(u, v) >> 3 for u, v in gen()])
    c = np.bincount(W, minlength=256); e = len(W) / 256; z = (c - e) / math.sqrt(e)
    o = np.argsort(-np.abs(z))[:6]
    print(name, len(W), 'largest |z| slots:', [(int(j), round(float(z[j]), 2)) for j in o], ' slots 0..3:', [round(float(x), 2) for x in z[:4]], ' 252..255:', [round(float(x), 2) for x in z[-4:]])
