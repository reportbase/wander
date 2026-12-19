"""KSC run 1 (plans/ksc-plan.md, K1 to K5 written before this script): Thomas's step kept through the cycle four ways.

S_K: the frame's turn kept only as one of K equal-heat slots (K equal arcs of the turn), each step's leftover composed onto
the kept slot's middle as a pair and read back into a slot. Layout: home at a slot's middle (slot j spans (j - 1/2)w to
(j + 1/2)w, w = 2 pi / K), so the start lies inside a slot, not on an edge. mpmath at 40 digits; calls counted.
"""
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps = 40
out = []; verdicts = {}
def say(s=''):
    print(s); out.append(s)
def verdict(code, ok, msg):
    verdicts.setdefault(code, []).append(ok)
    say(f"  {code} {'held' if ok else 'KILLED'}: {msg}")

def step_pair(a, t):
    """THP's leftover pair for speed a, turn slope t, in fractions: 1 - a^2 (1 + it)^2 / (1 + t^2)."""
    n = 1 + t * t
    return (1 - a * a * (1 - t * t) / n, -a * a * 2 * t / n)

def om1(al):
    return 2 * mp.atan2(mp.mpf(al[1].numerator) / al[1].denominator, mp.mpf(al[0].numerator) / al[0].denominator)

a, t = F(1, 2), F(1, 100)
al = step_pair(a, t); O1 = om1(al)
alm = mp.mpc(mp.mpf(al[0].numerator) / al[0].denominator, mp.mpf(al[1].numerator) / al[1].denominator)
say(f"KSC run 1: a = 1/2, t = 1/100; step pair {al[0]} + ({al[1]}) i; Omega_1 = {mp.nstr(O1, 20)}; pi/|Omega_1| = {mp.nstr(mp.pi / abs(O1), 10)}")

marks = (10, 100, 1000)
calls = {'cos': 0, 'sin': 0, 'atan2': 0}
def cycle(K, N, alm):
    w = 2 * mp.pi / K; j = 0; rec = {}; near = mp.inf
    for n in range(1, N + 1):
        th = j * w
        m = mp.mpc(mp.cos(th / 2), mp.sin(th / 2)); calls['cos'] += 1; calls['sin'] += 1
        z = m * alm
        ph = 2 * mp.atan2(mp.im(z), mp.re(z)); calls['atan2'] += 1
        ph += 2 * mp.pi * mp.nint((th - ph) / (2 * mp.pi))          # unwrap to the turn kept
        x = ph / w; jn = int(mp.nint(x))
        near = min(near, abs((x - mp.floor(x)) - mp.mpf(1) / 2) * w)   # distance to the nearest slot edge, in rad
        j = jn
        if n in marks:
            rec[n] = j
    return rec, near

say('\nK1 to K3. The K-slot cycle, K = 2^m, m = 1 to 20, N to 1,000')
for m in range(1, 21):
    K = 2 ** m; w = 2 * mp.pi / K
    nK = int(mp.nint(O1 * K / (2 * mp.pi)))
    rec, near = cycle(K, 1000, alm)
    k1 = all(rec[N] == N * nK for N in marks) and near > mp.mpf('1e-20')
    errs = {N: abs(N * O1 - rec[N] * w) for N in marks}
    form = {N: N * abs(O1 - nK * w) for N in marks}
    k3 = all((errs[N] == 0 and form[N] == 0) or abs(errs[N] / form[N] - 1) < mp.mpf('1e-30') for N in marks) \
        and all(errs[N] <= N * mp.pi / K for N in marks) if K >= 256 else True
    say(f"  K = {K:>7}: n_K = {nK:>5}; slot at N = 1000: {rec[1000]:>7}; error {mp.nstr(errs[1000], 6):>12} rad; "
        f"nearest edge {mp.nstr(near, 3)} rad")
    verdict('K1', k1, f"K = {K}: j_N = N n_K at N = 10, 100, 1000, no edge within 1e-20")
    if K <= 128:
        verdict('K2', nK == 0 and all(rec[N] == 0 for N in marks) and abs(errs[1000] - 1000 * abs(O1)) < mp.mpf('1e-30'),
                f"K = {K}: dead band, frame kept at 0, error {mp.nstr(errs[1000], 8)}")
    else:
        verdict('K3', k3, f"K = {K}: E_K = N|Omega_1 - n_K w| at every N, <= N pi/K")
say(f"  calls in S_K (all K, 20,000 steps): {calls}")

say('\nK4. The count: N and the step pair, the whole declared as alpha^N')
num = (al[0] * 40004, al[1] * 40004)        # 30005 - 200i
from math import gcd
g = gcd(int(num[0]), int(num[1])); A = (int(num[0]) // g, int(num[1]) // g)
say(f"  step pair as integers: {A[0]} + ({A[1]}) i; bits {A[0].bit_length()} + {abs(A[1]).bit_length()}")
def cpow(x, n):
    r = (1, 0); b = x
    while n:
        if n & 1: r = (r[0] * b[0] - r[1] * b[1], r[0] * b[1] + r[1] * b[0])
        b = (b[0] * b[0] - b[1] * b[1], 2 * b[0] * b[1]); n >>= 1
    return r
# the exact record, as THP run 1 kept it: the step multiplied in, one step at a time
E = (F(1), F(0)); recE = {}
for n in range(1, 1001):
    E = (E[0] * al[0] - E[1] * al[1], E[0] * al[1] + E[1] * al[0])
    if n in marks: recE[n] = E
ok = True
for N in marks:
    C = cpow(A, N)
    ok &= F(C[1], C[0]) == recE[N][1] / recE[N][0] and (C[0] > 0) == (recE[N][0] > 0)
def bits(x):
    den = x[0].denominator * x[1].denominator // gcd(x[0].denominator, x[1].denominator)
    p, q = int(x[0] * den), int(x[1] * den); gg = gcd(gcd(p, q), den)
    return max((p // gg).bit_length(), (q // gg).bit_length(), (den // gg).bit_length())
keptC = (1000).bit_length() + A[0].bit_length() + abs(A[1]).bit_length()
verdict('K4', ok, f"alpha^N from the count equals the exact record's pair at N = 10, 100, 1000; kept: {keptC} bits "
        f"(N {(1000).bit_length()} + pair) against the record's {bits(recE[1000])}")
# float evaluation by repeated squaring, rescaled
x = (A[0] / 6001.0, A[1] / 6001.0); r = (1.0, 0.0); b = x; n = 1000
while n:
    if n & 1:
        r = (r[0] * b[0] - r[1] * b[1], r[0] * b[1] + r[1] * b[0]); s = max(abs(r[0]), abs(r[1])); r = (r[0] / s, r[1] / s)
    b = (b[0] * b[0] - b[1] * b[1], 2 * b[0] * b[1]); s = max(abs(b[0]), abs(b[1])); b = (b[0] / s, b[1] / s); n >>= 1
ang = 2 * mp.atan2(r[1], r[0]); ref = 1000 * O1; ang += 4 * mp.pi * mp.nint((ref - ang) / (4 * mp.pi))
fe = abs(ang - ref)
verdict('K4', fe < mp.mpf('1e-12'), f"float64 evaluation by repeated squaring: error {mp.nstr(fe, 3)} rad at N = 1000")

say('\nK5. The K the play demands: the first power of 2 at which the slot moves')
pred = {F(1, 10): 8192, F(1, 4): 2048, F(1, 2): 256}
for a2, Kp in pred.items():
    al2 = step_pair(a2, t); O = om1(al2)
    alm2 = mp.mpc(mp.mpf(al2[0].numerator) / al2[0].denominator, mp.mpf(al2[1].numerator) / al2[1].denominator)
    Kfirst = None
    for m in range(1, 25):
        rec, _ = cycle(2 ** m, 10, alm2)
        if rec[10] != 0:
            Kfirst = 2 ** m; break
    verdict('K5', Kfirst == Kp, f"a = {a2}: pi/|Omega_1| = {mp.nstr(mp.pi / abs(O), 8)}, first moving K = {Kfirst} (predicted {Kp})")

say('\nVerdicts: ' + '; '.join(f"{k} {'held' if all(v) else 'KILLED'} ({sum(v)}/{len(v)})" for k, v in verdicts.items()))
open(__file__.replace('ksc.py', 'run1.txt'), 'w').write('\n'.join(out) + '\n')
