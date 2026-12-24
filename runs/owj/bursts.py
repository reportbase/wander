"""OWJ run 1, seen after (not predicted): why the J closure gave K as sigma^(-1/2), not sigma^(-1/3).
At a fixed K the miss rate is the argued 0.798 sigma K, but half the misses come within ten acts of the last: a relation
that has just crossed a slot's edge sits at it and crosses again. A cycle that moves its K after a miss re-lays its slots,
the relation no longer at an edge, so those re-crossings are lost and misses go as first passages.
Run: python3 -I runs/owj/bursts.py | diff - runs/owj/bursts.txt  (about a minute)."""
import numpy as np
print("fixed K, 200 relations side by side, 50,000 acts: the miss rate against 0.798 sigma K, and the share of misses")
print("within ten acts of the relation's last miss (independent misses would give about 10 x the rate)")
for s, K, seed in ((1e-3, 13, 1), (1e-4, 39, 2), (1e-5, 127, 3)):
    rng = np.random.default_rng(seed); n = 200; A = 50000
    th = rng.uniform(0, 1, n); p = np.zeros(n); last = np.full(n, -10 ** 9); gaps = []; miss = 0
    for i in range(A):
        j = np.floor(((th - p) % 1) * K); p = (p + (j + .5) / K) % 1
        th = (th + rng.standard_normal(n) * s) % 1
        d = (th - p + .5) % 1 - .5; m = np.abs(d) >= .5 / K
        miss += m.sum(); first = last[m] < 0; gaps += list((i - last[m])[~first]); last[m] = i
    r = miss / (A * n); g = np.array(gaps)
    print(f"  sigma {s:.0e}  K {K:<4} missed {r:.5f}  0.798 sigma K {0.798 * s * K:.5f}  within ten acts {np.mean(g <= 10):.3f}")
