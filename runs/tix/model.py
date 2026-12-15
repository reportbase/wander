"""TIX model: the beam's hold band as a meter of the law's tail, on readings that are not Cauchy (plans/tix-plan.md).
Written with the plan, before any data are read for it.

TOB found the band's steady variance delta (1 - F(w)) / (2 f(w)) for the law F of y = ln(s/m), tending to delta/(2 alpha)
as the band widens, alpha the rate at which the law of y falls in its tails. For the Cauchy (the turn, |L/H|) alpha = 1.
FDD's readings, ratios of totals of d squares, are F(d, d): the law of y has density e^(d y/2) / (1 + e^y)^d / B(d/2, d/2),
falling as e^(-(d/2)|y|): alpha = d/2. Its centre f(0) = 2^-d / B(d/2, d/2) differs from the Cauchy's 1/pi even at d = 2,
where the tails are the same.

Arms (each a law of y; all exchange-symmetric, median y = 0):
  T    the turn, |L/H| sample by sample: hyperbolic secant, alpha 1
  d1   H^2/L^2: Jeffreys (the turn doubled in ln), alpha 1/2
  d2   sum of 2 squares over sum of 2: Bayes-Laplace (logistic in ln), alpha 1
  d3   F(3, 3), alpha 3/2
  d4   F(4, 4), alpha 2
Rules (all at delta = ln 2/16; up by delta if x > H b, down if x < H/b, hold otherwise):
  F0  w = 0 (two outcomes, RTD's FIX; a tie reads up)   B2  w = ln 2/2 (b = sqrt 2)
  W2  w = 2 ln 2 (b = 4)                                W4  w = 4 ln 2 (b = 16)
Protocol: the pivot starts at the corner, H = 1 (the exchange's fixed point; the beam is told nothing of the stream);
500,000 cycles; the first 20,000 dropped; steady RMS of e = ln H - ln m and hold share over the other 480,000.
Two parts:
  1. exact steady state (birth-death chain on the lattice, phase averaged, as TOB), the closed form, and the meter
     alpha_hat = delta / (2 Var) at W4 against d/2;
  2. 1,000 simulated streams of each arm: bands 0.5th to 99.5th percentile (RTD run 2's rule).
"""
import numpy as np, time, os
from scipy.special import betainc, beta as Bfn
T0 = time.time(); OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)
L2 = np.log(2.0); D = L2 / 16
RULES = {"F0": 0.0, "B2": L2 / 2, "W2": 2 * L2, "W4": 4 * L2}
ALPHA = {"T": 1.0, "d1": 0.5, "d2": 1.0, "d3": 1.5, "d4": 2.0}
def cdf(arm, y):
    if arm == "T": return 2 / np.pi * np.arctan(np.exp(y))
    k = int(arm[1]) / 2; z = 1 / (1 + np.exp(-y)); return betainc(k, k, z)
def pdf(arm, y):
    if arm == "T": return 1 / (np.pi * np.cosh(y))
    k = int(arm[1]) / 2; return np.exp(k * y - 2 * k * np.logaddexp(0, y)) / Bfn(k, k)

def steady(arm, w, n=12000, phases=32):
    v = h = 0.0
    with np.errstate(divide="ignore"):
        for ph in (np.arange(phases) + 0.5) / phases:
            e = (np.arange(-n, n + 1) + ph - 0.5) * D
            p = 1 - cdf(arm, e + w); q = cdf(arm, e - w)
            p = np.clip(p, 1e-300, 1); q = np.clip(q, 1e-300, 1)
            lp = np.concatenate([[0], np.cumsum(np.log(p[:-1]) - np.log(q[1:]))]); lp -= lp.max()
            pi = np.exp(lp); pi /= pi.sum(); v += np.sum(pi * e * e) / phases; h += np.sum(pi * (1 - p - q)) / phases
    return np.sqrt(v), max(h, 0.0)

say("TIX model: the hold band as a meter of the tail; seed 20261222")
say("\n1. The steady state, exact (stationary chain, lattice phase averaged), and the closed form delta (1 - F(w)) / (2 f(w))")
EX = {}
for arm in ALPHA:
    for r, w in RULES.items():
        s, h = steady(arm, w); EX[arm, r] = (s, h)
        cf = np.sqrt(D * (1 - cdf(arm, w)) / (2 * pdf(arm, w)))
        say(f"   {arm:3s} {r}: steady RMS {s:.4f} (closed form {cf:.4f}), hold share {h:.3f}")
    s4 = EX[arm, "W4"][0]
    say(f"   {arm:3s} meter alpha_hat = delta/(2 Var_W4) = {D / (2 * s4 ** 2):.3f} against alpha = {ALPHA[arm]};"
        f" the limit's RMS sqrt(delta/(2 alpha)) = {np.sqrt(D / (2 * ALPHA[arm])):.4f};"
        f" W4 over F0 {s4 / EX[arm, 'F0'][0]:.3f}")
say("   the centre against the tail, d2 over T (same alpha, different centre): "
    + ", ".join(f"{r} {EX['d2', r][0] / EX['T', r][0]:.3f}" for r in RULES)
    + f"; at w = 0 the closed form gives sqrt(4/pi) = {np.sqrt(4 / np.pi):.3f}, in the limit 1")

say("\n2. 1,000 streams of 500,000 cycles each arm, start at the corner, first 20,000 dropped; bands 0.5th to 99.5th percentile")
rng = np.random.default_rng(20261222)
R = 1000; N = 500_000; BURN = 20_000; CH = 500
arms = list(ALPHA); rl = list(RULES); W = np.array([RULES[r] for r in rl])[None, :, None]
e = np.zeros((len(arms), len(rl), R)); ss = np.zeros_like(e); hold = np.zeros_like(e); n = 0
def draw(arm, size):
    if arm == "T": return np.log(np.abs(np.tan(np.pi * (rng.random(size) - 0.5))))
    k = int(arm[1]); return np.log(rng.f(k, k, size))
for i0 in range(0, N, CH):
    Y = np.stack([draw(a, (R, CH)) for a in arms])          # arms x R x CH
    for t in range(CH):
        y = Y[:, None, :, t]
        up = y > e + W; dn = (y < e - W) & (W > 0) | (~up & (W == 0))
        e += D * (up.astype(float) - dn.astype(float))
        if i0 + t >= BURN:
            ss += e * e; hold += ~(up | dn); n += 1
sr = np.sqrt(ss / n); hs = hold / n
q = lambda v, f=".4f": f"{np.percentile(v, 0.5):{f}}-{np.percentile(v, 99.5):{f}}"
for ia, arm in enumerate(arms):
    for ir, r in enumerate(rl):
        say(f"   {arm:3s} {r}: steady RMS median {np.median(sr[ia, ir]):.4f}, band {q(sr[ia, ir])}"
            + (f"; hold share {np.median(hs[ia, ir]):.3f}, band {q(hs[ia, ir], '.3f')}" if r != "F0" else ""))
    am = D / (2 * sr[ia, rl.index("W4")] ** 2)
    say(f"   {arm:3s} meter alpha_hat: median {np.median(am):.3f}, band {q(am, '.3f')}")
iT, i2 = arms.index("T"), arms.index("d2")
for ir, r in enumerate(rl):
    say(f"   d2 over T at {r} (independent streams): median {np.median(sr[i2, ir] / sr[iT, ir]):.3f}, band {q(sr[i2, ir] / sr[iT, ir], '.3f')}")
say(f"\n[{time.time() - T0:.0f} s]")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "model.txt"), "w").write("\n".join(OUT) + "\n")
