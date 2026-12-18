"""HTT run 2 (plans/htt-plan.md, "Run 2 plan"): the product at N = 3e8 and 1e9, counted by htt.py's product()
unchanged, judged against the run-2 predictions (predict2.txt) and Piltz's count (computed here as predict.py does)."""
import math, time
from mpmath import mp, mpf, euler, stieltjes, log
import htt
mp.dps = 30
g, g1 = euler, stieltjes(1)
P2 = lambda L: L * L / 2 + (3 * g - 1) * L + (1 - 3 * g + 3 * g * g - 3 * g1)
def mu(n):
    r, k = 1, 2
    while k * k <= n:
        if n % k == 0:
            n //= k
            if n % k == 0:
                return 0
            r = -r
        k += 1
    return -r if n > 1 else r
def piltz(N):
    N = mpf(N)
    allc = N * P2(log(N))
    prim = sum(mu(d) * (N / d**3) * P2(log(N / d**3)) for d in range(1, int(N ** (mpf(1) / 3)) + 2) if d**3 <= N)
    return float(allc), float(prim)
PRED = {3 * 10**8: (0.303872, 0.311291, 0.309941), 10**9: (0.303234, 0.310223, 0.309020)}  # all (A), prim (A), prim (B)
BOUND = {3 * 10**8: 2e-6, 10**9: 1e-6}
t = time.time()
res = htt.product(tuple(PRED), verdicts=False)
print("\n== run 2: verdicts")
ok = {k: True for k in ('H8', 'H9', 'H10', 'H11')}
for N in PRED:
    a, pa, pb = PRED[N]; o = res[N]
    m8 = o['all']['q3'] - a; m9 = o['prim']['q3'] - pb; m10 = o['prim']['q3'] - pa
    cp = piltz(N)
    r_all = o['all']['count'] / cp[0] - 1; r_prim = o['prim']['count'] / cp[1] - 1
    print(f"N = {N:.0e}: all {o['all']['q3']:.6f} vs (A) {a:.6f}, misfit {m8:+.2e};  prim {o['prim']['q3']:.6f} vs (B) {pb:.6f}, misfit {m9:+.2e};"
          f"  prim vs (A) {pa:.6f}, misfit {m10:+.2e}")
    print(f"           counts {o['all']['count']:.9e} / Piltz {cp[0]:.9e} ({r_all:+.2e});  {o['prim']['count']:.9e} / {cp[1]:.9e} ({r_prim:+.2e})"
          f";  median ln a/ln N {o['all']['ma']:.5f} all, {o['prim']['ma']:.5f} prim")
    ok['H8'] &= (-4e-4 <= m8 < 0) and (N != 10**9 or abs(m8) <= 3.1e-4)
    ok['H9'] &= (-4e-4 <= m9 < 0)
    ok['H10'] &= m10 < -1e-3
    ok['H11'] &= abs(r_all) <= BOUND[N] and abs(r_prim) <= BOUND[N]
for k, v in ok.items():
    print(f"{k}: {'held' if v else 'KILLED'}")
print(f"\n{time.time() - t:.0f} s")
