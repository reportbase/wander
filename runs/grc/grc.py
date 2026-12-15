"""GRC run 1: the read-write cycle on gamma-ray burst directions (plans/grc-plan.md).

Run from runs/grc:  python3 grc.py
The model's code is runs/grc/model.py, imported (it recomputes the skies and rewrites model.txt, seeded, unchanged);
the bands are the drawn means and sds it gives, recomputed here by its own spread() with the same seeds.
"""
import os, math, hashlib, urllib.request, urllib.parse, io, time
import numpy as np
from astropy.io.votable import parse_single_table
import model as M

OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)
T0 = time.time()

def tap(q):
    url = "https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync?" + urllib.parse.urlencode(
        {"REQUEST": "doQuery", "LANG": "ADQL", "RESPONSEFORMAT": "votable", "QUERY": q})
    return parse_single_table(io.BytesIO(urllib.request.urlopen(url, timeout=120).read())).to_table()
t = tap("SELECT name, ra, dec FROM fermigbrst")
g = sorted((str(nm), float(r_), float(d_)) for nm, r_, d_ in zip(t["name"], t["ra"], t["dec"]) if str(nm) <= "GRB261213999")
sg = hashlib.sha256("".join(f"{nm},{r_!r},{d_!r}\n" for nm, r_, d_ in g).encode()).hexdigest()
t = tap("SELECT trigger_num, ra, dec FROM batse4b")
b = sorted((int(tr), float(r_), float(d_)) for tr, r_, d_ in zip(t["trigger_num"], t["ra"], t["dec"]))
sb = hashlib.sha256("".join(f"{tr},{r_!r},{d_!r}\n" for tr, r_, d_ in b).encode()).hexdigest()

say("GRC run 1: the cycle on gamma-ray burst directions")
say(f"GBM: {len(g)} bursts, sha256 {sg} ({'as the plan' if sg.startswith('e1212f14') else 'CHANGED'})")
say(f"BATSE: {len(b)} bursts, sha256 {sb} ({'as the plan' if sb.startswith('82d5e117') else 'CHANGED'})")
assert sg.startswith("e1212f14") and sb.startswith("82d5e117")
say("each line: D_m, m = 1..8 | D_6(n), n = 0..4 | H_1; checked: D_1..D_6, D_6(0..4), H_1 within 3.5 drawn sd")

def read_dirs(rows):
    ra = np.radians([r[1] for r in rows]); de = np.radians([r[2] for r in rows])
    return np.sin(de), ra, np.array([r[1] for r in rows]), np.array([r[2] for r in rows])
CHK = list(range(0, 6)) + list(range(8, 14))
VER = {}
def check(k, ok): VER[k] = VER.get(k, True) and bool(ok)
def vec(r):
    Dm, pu, H1 = r; return np.array([Dm[m] for m in range(1, 9)] + [pu[n] for n in range(5)] + [H1])
NAMES = [f"D_{m}" for m in range(1, 9)] + [f"D_6({n})" for n in range(5)] + ["H_1"]

for cat, rows, ref, rep in (("GBM", g, "GBM (EXP's shape at the measured quadrupole)", ["even", "GBM (EXP's model)"]),
                            ("BATSE", b, "BATSE (4B exposure)", ["even"])):
    sd, ra, rad, ded = read_dirs(rows); N = len(sd)
    R = M.readings(sd, ra)
    say(f"\n== {cat}: N = {N} ==")
    say(f"  exact values that need the tie named: RA at 45/135/225/315 deg {int(np.isin(np.round(rad % 90, 10), [45.0]).sum())}, "
        f"RA at 0/90/180/270 {int(np.isin(np.round(rad % 90, 10), [0.0]).sum())}, dec = 0 {int((ded == 0).sum())}, |dec| = 45 {int((np.abs(ded) == 45).sum())}")
    S = M.spread(M.SKIES[ref], N)
    SR = {k: M.spread(M.SKIES[k], N) for k in rep}
    for r in "ABC":
        x = R[r]; n_used = int((np.isfinite(x) & (x > 0)).sum())
        v = vec(M.estimates(x)); mu, s_, _ = S[r]
        z = (v - mu) / s_
        bad = [NAMES[i] for i in CHK if abs(z[i]) > 3.5]
        say(f"  {r} (N used {n_used}; quartiles " + ", ".join(f"{q:.4f}" for q in np.percentile(x[np.isfinite(x)], [25, 50, 75])) + ")")
        say("    data:      " + M.line(v))
        say("    reference: " + M.line(mu) + f"   ({ref})")
        say("    z:         " + ", ".join(f"{z[i]:+.2f}" for i in range(14)))
        for k in rep:
            mk = SR[k][r][0]; zk = (v - mk) / SR[k][r][1]
            say(f"    against {k} (reported): z at D_6 {zk[5]:+.2f}, at H_1 {zk[13]:+.2f}")
        lab = {"A": "G0", "B": "G3", "C": "G1" if cat == "BATSE" else "G2"}[r]
        check(lab, not bad)
        say(f"    {lab}: " + ("held" if not bad else "FAILED at " + ", ".join(bad)))
        if r == "C" and cat == "BATSE":
            d6 = v[5]; say(f"    reported: D_6 {d6:.4f} nearer the exposure's 0.1695 than the even sky's 0.2086: {abs(d6 - 0.1695) < abs(d6 - 0.2086)}")
    say(f"[{time.time() - T0:.0f} s]")
say("")
for k in ("G0", "G1", "G2", "G3"): say(f"{k}: {'held' if VER.get(k) else 'FAILED'}")
say(f"KGA: {'not killed' if VER['G0'] else 'KILLED'}")
say(f"KGC: {'not killed' if VER['G1'] and VER['G2'] else 'KILLED'}")
say(f"KGB: {'not killed' if VER['G3'] else 'KILLED'}")
open(os.path.join(M.HERE, "run1.txt"), "w").write("\n".join(OUT) + "\n")
