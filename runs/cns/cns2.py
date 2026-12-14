"""CNS run 2 (plans/cns-plan.md, Runs): A3 on the seconds thumb taken to n = 32.
Prediction and kill KCNA2 committed before this script, in the plan's Runs (n* = 24 from |c_1| alone).

Run from the repository's root:  python3 runs/cns/cns2.py
Part S: fractions.Fraction, exact. Part R: SymPy for the identities; Fraction and integer square roots on LIGO and KiDS
(BIT run 1's loaders, from runs/bit/bit.py by name, as CBU runs 1 to 6 did). Part A: the Fermi GBM catalogue's T90 from
HEASARC's TAP service, frozen to names up to GRB261213999 and not committed; float64 tangent sums; the share
phi = (2/pi) arctan s, the writer's referee, named, only for the Kolmogorov-Smirnov distances.
"""
import ast, os, re, io, math, hashlib, urllib.request, urllib.parse, random
from fractions import Fraction as Fr
import numpy as np
import sympy as sp
from scipy import stats

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
HERE = os.path.dirname(os.path.abspath(__file__))
V = {}
say("CNS run 2"); say("")

say("Part A: the read's sum tends to the Cauchy, as the writer's tends to the Gaussian")
from astropy.io.votable import parse_single_table
url = "https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync?" + urllib.parse.urlencode({
    "REQUEST": "doQuery", "LANG": "ADQL", "RESPONSEFORMAT": "votable", "QUERY": "SELECT name, t90 FROM fermigbrst"})
t = parse_single_table(io.BytesIO(urllib.request.urlopen(url, timeout=120).read())).to_table()
rows = sorted((str(nm), float(v)) for nm, v in zip(t["name"], np.ma.filled(t["t90"].astype(float), np.nan))
              if str(nm) <= "GRB261213999" and np.isfinite(float(v)) and float(v) > 0)
text = "".join(f"{nm},{v!r}\n" for nm, v in rows)
say(f"  fetched {len(t)} rows; finite, positive T90 to GRB261213999: {len(rows)}; sha256 of the sorted (name, t90) list "
    f"{hashlib.sha256(text.encode()).hexdigest()}")
T90 = np.array([v for _, v in rows])
g1 = float(stats.skew(T90))
say(f"  T90 median {np.median(T90):.5g} s, range {T90.min():.4g} to {T90.max():.5g} s, {len(np.unique(T90))} distinct, "
    f"skewness {g1:.4f}")
M, NMAX, KMAX = 200000, 32, 64
def addf(x, y):
    with np.errstate(divide="ignore", invalid="ignore"):
        p = x * y; q = (x + y) / (1 - p)
        return np.where(p == 1, 0.0, np.where(p > 1, -1 / q, q))
def w2(s): return ((1 + 1j * s) / (1 - 1j * s))**2
A_ok = True
for thumb, s_all in [("seconds", T90.copy())]:
    say(f"  thumb: {thumb}")
    W2 = w2(s_all); c = np.array([np.mean(W2**k) for k in range(1, KMAX + 1)]); ac = np.abs(c)
    say(f"    |c_k|, k = 1 to 8: {' '.join(f'{x:.4f}' for x in ac[:8])}; max over k <= 64: {ac.max():.4f} "
        f"(at k = {int(ac.argmax()) + 1})")
    g = np.random.default_rng(20261214 + (thumb == "median"))
    idx = g.integers(0, len(s_all), size=(NMAX, M))
    S = np.zeros(M); Tsum = np.zeros(M)
    nstar = next((n for n in range(1, NMAX + 1) if ac.max()**n < 1e-3), None)
    say(f"    n* (first n <= 32 with max |c_k|^n < 1e-3): {nstar}")
    a1 = a2 = True; a3 = None
    for n in range(1, NMAX + 1):
        S = addf(S, s_all[idx[n - 1]]); Tsum = Tsum + T90[idx[n - 1]]
        WS = w2(S); chat = np.array([abs(np.mean(WS**k)) for k in range(1, 5)])
        dev = np.abs(chat - ac[:4]**n); tol = 4 / math.sqrt(M) + 1e-12
        a1 = a1 and bool((dev <= tol).all())
        phi = 2 / np.pi * np.arctan(S)                    # the writer's referee
        ks = float(stats.kstest(phi, "uniform").statistic)
        et = min(6 / (K + 1) + 4 / np.pi * sum((1 / k - 1 / (K + 1)) * ac[k - 1]**n for k in range(1, K + 1))
                 for K in range(1, KMAX + 1))
        a2 = a2 and ks <= et + 2 / math.sqrt(M)
        Z = (Tsum - Tsum.mean()) / Tsum.std(); kt = float(stats.kstest(Z, "norm").statistic)
        sk = float(stats.skew(Tsum))
        say(f"    n = {n}: |c_k-hat| {' '.join(f'{x:.4f}' for x in chat)} vs |c_k|^n "
            f"{' '.join(f'{x:.4f}' for x in ac[:4]**n)} (max dev {dev.max():.4f}, tol {tol:.4f}); KS(share, uniform) "
            f"{ks:.4f}, Erdős–Turán {et:.4f}; writer's sum KS(normal) {kt:.4f}, skew {sk:.4f} vs g1/sqrt(n) "
            f"{g1 / math.sqrt(n):.4f}")
        if n == nstar:
            a3 = ks < 0.005 and kt > 0.03 and abs(sk - g1 / math.sqrt(n)) <= 0.1 * abs(g1 / math.sqrt(n))
            say(f"    A3 at n* = {n}: KS(share) {ks:.4f} < 0.005, KS(normal) {kt:.4f} > 0.03, skew within 10%: {a3}")
    if a3 is None: a3 = False; say("    A3: no n <= 32 qualifies: killed for this thumb")
    say(f"    A1 {a1}; A2 {a2}; A3 {a3}")
    V[f"A {thumb}"] = (a1, a2, a3); A_ok = A_ok and a1 and a2 and a3 and nstar == 24
    say(f"    n* = {nstar}, predicted 24")
KCNA2 = A_ok
say(f"KCNA2: {'not killed' if KCNA2 else 'KILLED'}")
open(os.path.join(HERE, "run2.txt"), "w").write("\n".join(out) + "\n")
