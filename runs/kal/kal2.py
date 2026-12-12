# KAL run 2: K slots on a plane read through a face (part A), and K slots across cycles (part B).
# Predictions and kill KK2 are in plans/kal-plan.md, "Run 2, planned", committed before this file was written.
# Usage: python3 runs/kal/kal2.py   -> runs/kal/kal2.txt
import os
import numpy as np
from scipy.integrate import quad

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
v = {}
KS = (8, 32, 128, 512)

# ---------- Part A ----------
say("== Part A: K slots on a plane, read through a face")
lam = lambda r: 2 * r / (1 + r * r) ** 2            # Lambert's face, density in the slope radius r
pln = lambda r: r / (1 + r * r) ** 1.5              # the plain count (2D Cauchy radial law)
def mass(f, a, b):
    if np.isinf(b):  # substitute r = 1/x for the tail
        return quad(lambda x: f(1 / x) / x ** 2, 0, 1 / a, epsabs=1e-15, epsrel=1e-13, limit=400)[0] if a > 0 else \
            quad(f, 0, 1, epsabs=1e-15, epsrel=1e-13)[0] + mass(f, 1.0, np.inf)
    return quad(f, a, b, epsabs=1e-15, epsrel=1e-13, limit=400)[0]

# A1
okA1 = True
for K in KS:
    j = np.arange(1, K)
    rl = np.sqrt(j / (K - j)); rp = np.sqrt(j * (2 * K - j)) / (K - j)
    edges = np.concatenate([[0.0], rl, [np.inf]])
    sh = np.array([mass(lam, edges[i], edges[i + 1]) for i in range(K)])
    dev = np.abs(sh - 1 / K).max(); mir = np.abs(rl * rl[::-1] - 1).max()
    half = K // 2 - 1  # 0 < j < K/2
    pm = np.abs(rp[:half] * rp[::-1][:half] - 1).min() if half > 0 else np.nan
    medP = rp[K // 2 - 1]
    okA1 &= dev < 1e-12 and mir < 1e-12 and pm > 1e-3 and abs(medP - np.sqrt(3)) < 1e-12
    say(f"A1 K={K}: Lambert rings' shares off 1/K by {dev:.1e}; r_j r_(K-j) - 1 at most {mir:.1e}; "
        f"plain count's edges: |r_j r_(K-j) - 1| at least {pm:.4f} for 0<j<K/2, median edge {medP:.12f} (sqrt3 {np.sqrt(3):.12f})")
v["A1"] = okA1

# A2
okA2 = True
for K in KS:
    th = np.arange(K + 1) * np.pi / (2 * K)
    ed = np.tan(th); ed[-1] = np.inf
    sh = np.array([mass(lam, ed[i], ed[i + 1]) for i in range(K)])
    cf = np.sin(np.pi / (2 * K)) * np.sin((2 * np.arange(K) + 1) * np.pi / (2 * K))
    deficit = np.log2(K) + np.sum(sh * np.log2(sh)); pred = np.log2(K) + np.sum(cf * np.log2(cf))
    okA2 &= abs(deficit - pred) < 1e-6 and np.abs(sh - cf).max() < 1e-10
    say(f"A2 K={K}: shares by quadrature vs closed form, max diff {np.abs(sh-cf).max():.1e}; deficit {deficit:.6f} bits "
        f"(closed form {pred:.6f})")
say(f"   limit log2(pi/e) = {np.log2(np.pi/np.e):.6f}")
v["A2"] = okA2

# A3: error in levels. Lambert: closed forms in u = ln r. G(u) = (1 + tanh u)/2, J(u) = int u q = (u tanh u - ln cosh u)/2.
def lncosh(u): a = np.abs(u); return a + np.log1p(np.exp(-2 * a)) - np.log(2)
def GL(u): return np.where(np.isinf(u), (np.sign(u) + 1) / 2, (1 + np.tanh(u)) / 2)
def JL(u):
    with np.errstate(invalid="ignore"):
        r = 0.5 * (u * np.tanh(u) - lncosh(u))
    return np.where(np.isinf(u), 0.5 * np.log(2), r)
def cellsL(b):  # b: K+1 boundaries in u, with -inf, +inf at the ends
    Ga, Gb = GL(b[:-1]), GL(b[1:]); m = np.arctanh(np.clip(Ga + Gb - 1, -1 + 1e-16, 1 - 1e-16))
    Gm = GL(m); Ja, Jb, Jm = JL(b[:-1]), JL(b[1:]), JL(m)
    e = (Jb - Jm - m * (Gb - Gm)) - (Jm - Ja - m * (Gm - Ga))
    return m, e.sum()
# Plain count: numeric on a fine grid in u (an independent route from the Lambert closed forms).
ug = np.linspace(-40, 40, 4_000_001); qg = np.exp(2 * ug) / (1 + np.exp(2 * ug)) ** 1.5
Gg = np.concatenate([[0], np.cumsum(0.5 * (qg[1:] + qg[:-1]) * np.diff(ug))]); Gg /= Gg[-1]
uq = ug * qg; Jg = np.concatenate([[0], np.cumsum(0.5 * (uq[1:] + uq[:-1]) * np.diff(ug))])
def cellsP(b):
    bb = np.clip(b, -40, 40); Ga, Gb = np.interp(bb[:-1], ug, Gg), np.interp(bb[1:], ug, Gg)
    m = np.interp((Ga + Gb) / 2, Gg, ug); Gm = np.interp(m, ug, Gg)
    Ja, Jb, Jm = (np.interp(x, ug, Jg) for x in (bb[:-1], bb[1:], m))
    e = (Jb - Jm - m * (Gb - Gm)) - (Jm - Ja - m * (Gm - Ga)); return m, e.sum()
def lloyd(cells, b0, iters=200000, tol=1e-15):
    b = b0.copy(); m, e = cells(b)
    for it in range(iters):
        b[1:-1] = 0.5 * (m[:-1] + m[1:]); m, e2 = cells(b)
        if abs(e - e2) < tol * max(e2, 1e-300): e = e2; break
        e = e2
    return b, e, it + 1
okA3 = True; gaps = []; ratios = []
for K in KS:
    j = np.arange(1, K)
    bC = np.concatenate([[-np.inf], np.log(np.tan(j * np.pi / (2 * K))), [np.inf]])
    bR = np.concatenate([[-np.inf], 0.5 * np.log(j / (K - j)), [np.inf]])
    _, eC = cellsL(bC); _, eR = cellsL(bR); _, eB, nit = lloyd(cellsL, bC)
    gaps.append(eC / eB - 1); ratios.append(eR / eC)
    say(f"A3 Lambert K={K}: K*E Cauchy slots {K*eC:.5f}, Lloyd best {K*eB:.5f} ({nit} iterations), Lambert's rings {K*eR:.5f}; "
        f"pi^2/8 {np.pi**2/8:.5f}; Cauchy/best - 1 = {eC/eB-1:.5f}; rings/Cauchy {eR/eC:.4f}")
    if K == 512:
        okA3 &= abs(K * eC / (np.pi ** 2 / 8) - 1) <= .02 and abs(K * eB / (np.pi ** 2 / 8) - 1) <= .02 and eC / eB - 1 <= .02
    if K in (32, 128, 512): okA3 &= eR > eC
okA3 &= gaps[1] > gaps[2] > gaps[3] and ratios[1] < ratios[2] < ratios[3]
say(f"   gap Cauchy/best - 1 over K=32,128,512: {gaps[1]:.5f} {gaps[2]:.5f} {gaps[3]:.5f}; rings/Cauchy {ratios[1]:.4f} {ratios[2]:.4f} {ratios[3]:.4f}")
# plain count: Lloyd from Bennett's compander, density proportional to sqrt(q)
sq = np.sqrt(qg); Sg = np.concatenate([[0], np.cumsum(0.5 * (sq[1:] + sq[:-1]) * np.diff(ug))]); Sg /= Sg[-1]
K = 512; b0 = np.concatenate([[-np.inf], np.interp(np.arange(1, K) / K, Sg, ug), [np.inf]])
_, eP, nitP = lloyd(cellsP, b0, iters=20000, tol=1e-13)
from scipy.special import beta as Bfn
bP = Bfn(.5, .25) ** 2 / 16
okA3 &= abs(K * eP / bP - 1) <= .02
say(f"A3 plain count K=512: Lloyd best K*E {K*eP:.5f} ({nitP} iterations) against B(1/2,1/4)^2/16 = {bP:.5f}")
v["A3"] = okA3

# ---------- Part B ----------
say("\n== Part B: K slots across cycles")
KB = (2, 4, 8, 16, 32)
I = {K: 2 * K * K / np.pi ** 2 * np.sin(np.pi / (2 * K)) ** 2 for K in KB}
VR = {K: np.pi ** 2 / 12 * (K * K - 1) * np.tan(np.pi / (2 * K)) ** 2 for K in KB}
# B2, B3 closed forms checked by quadrature of the half-Cauchy's slot shares' derivatives
okB23 = True
f = lambda s: (2 / np.pi) / (1 + s * s)
for K in KB:
    ed = np.tan(np.arange(1, K) * np.pi / (2 * K))
    # d p(t > b)/d delta at delta = 0 is f(b) b; d p_j/d delta = f(b_j) b_j - f(b_{j+1}) b_{j+1}
    g = np.concatenate([[0], f(ed) * ed, [0]]); dp = g[:-1] - g[1:]
    p = np.diff(np.concatenate([[0], [quad(f, 0, b)[0] for b in ed], [1]]))
    Iq = np.sum(dp ** 2 / p)
    psi = (2 * np.arange(K) + 1) / K - 1
    Vq = (np.sum(p * psi ** 2) - np.sum(p * psi) ** 2) / np.sum(psi * dp) ** 2
    okB23 &= abs(Iq - I[K]) < 1e-9 and abs(Vq - VR[K]) < 1e-9
    say(f"B2/B3 K={K}: I_K quadrature {Iq:.9f} closed {I[K]:.9f} (share {I[K]/.5:.5%}); rank V quadrature {Vq:.9f} closed {VR[K]:.9f}")
v["B2,B3 closed forms"] = okB23

rng = np.random.default_rng(2); S, T = 2000, 100_000
rules = [("rational", None)] + [("grouped", K) for K in KB] + [("rank", K) for K in KB]
def gain(name, K):
    if name == "rational": return 2.0
    if name == "grouped": return np.pi / (K * np.sin(np.pi / (2 * K)))
    return np.pi * K / (2 / np.tan(np.pi / (2 * K)))  # 1 / ((2/(pi K)) cot(pi/2K))
def predV(name, K): return 2.0 if name == "rational" else (1 / I[K] if name == "grouped" else VR[K])
edges = {K: np.tan(np.arange(1, K) * np.pi / (2 * K)) for K in KB}
gr = {K: -np.cos((2 * np.arange(K) + 1) * np.pi / (2 * K)) for K in KB}
rk = {K: (2 * np.arange(K) + 1) / K - 1 for K in KB}
L = {r: np.full(S, 1.0) for r in rules}  # ln c-hat, started one level off (c = 1)
A = {r: gain(*r) for r in rules}
csum = np.zeros(S); marks = {1000: None, 10000: None, 100000: None}
for t in range(1, T + 1):
    y = np.abs(rng.standard_cauchy(S)); csum += y
    if t in marks: marks[t] = np.median(csum / t)
    st = 1.0 / (t + 10)
    for r in rules:
        name, K = r; tt = y * np.exp(-L[r])
        if name == "rational": psi = (tt * tt - 1) / (tt * tt + 1)
        else:
            idx = np.searchsorted(edges[K], tt)
            psi = gr[K][idx] if name == "grouped" else rk[K][idx]
        L[r] += A[r] * st * psi
okB4 = True
for r in rules:
    name, K = r; vv = T * np.var(L[r]); pv = predV(name, K); ok = abs(vv / pv - 1) <= .10; okB4 &= ok
    say(f"B4 {name:8s} K={K}: T*Var(ln c-hat) {vv:.4f} predicted {pv:.4f} ({vv/pv-1:+.3f}); mean ln c-hat {L[r].mean():+.5f}")
v["B4"] = okB4
d1, d2 = marks[10000] - marks[1000], marks[100000] - marks[10000]
v["B5"] = 1.17 <= d1 <= 1.76 and 1.17 <= d2 <= 1.76
say(f"B5: median running mean at n = 1e3, 1e4, 1e5: {marks[1000]:.4f} {marks[10000]:.4f} {marks[100000]:.4f}; "
    f"rise per decade {d1:.4f} {d2:.4f} (predicted (2/pi) ln 10 = {2/np.pi*np.log(10):.4f})")
say("")
for k, ok in v.items(): say(f"{k}: {'not killed' if ok else 'KILLED'}")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "kal2.txt"), "w").write("\n".join(out) + "\n")
