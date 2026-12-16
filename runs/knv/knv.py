"""KNV run 1 (plans/knv-plan.md): the median (the read's, from the order alone) and the inverse-variance mean (declaring
every quoted sigma) of each particle-physics quantity's measurements published by a cut year, scored against the PDG's
2026 value where that is at least three times as precise. Predictions K1-K4 and kills KK1-KK4 committed before this script.

Run from the repository's root:  python3 runs/knv/knv.py      (needs `pip install pdg`, version 2026.0)
"""
import os, math, hashlib, time
from collections import defaultdict
import numpy as np
import pdg, sqlalchemy as sa
from scipy.stats import binom

HERE = os.path.dirname(os.path.abspath(__file__)); T0 = time.time(); out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
api = pdg.connect(); path = api.database_url.replace("sqlite:///", "")
sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
say("KNV run 1: the median and the weighted mean against values known later (plans/knv-plan.md)")
say(f"PDG {pdg.__version__ if hasattr(pdg, '__version__') else ''} database sha256 {sha}; {api.data_release}")
assert sha.startswith("40dc2587") and sha.endswith("453fe")

with api.engine.connect() as c:
    meas = c.execute(sa.text("""
        select m.pdgid, v.value, v.error_positive, v.error_negative, r.publication_year
        from pdgmeasurement m join pdgmeasurement_values v on v.pdgmeasurement_id = m.id
        join pdgreference r on r.id = m.pdgreference_id
        where v.column_name = 'VALUE' and v.value is not null and v.error_positive > 0 and v.error_negative > 0
          and v.limit_type is null and r.publication_year is not null""")).fetchall()
    truth = {}
    for pid, vt, val, ep, en, sf, srt in c.execute(sa.text("""
        select pdgid, value_type, value, error_positive, error_negative, scale_factor, sort from pdgdata
        where value_type in ('AC', 'FC') and value is not null and error_positive > 0 and error_negative > 0
        order by pdgid, sort""")).fetchall():
        truth.setdefault(pid, (val, (ep + en) / 2, sf))
    dtype = dict(c.execute(sa.text("select pdgid, data_type from pdgid")).fetchall())
by = defaultdict(list)
for pid, x, ep, en, yr in meas: by[pid].append((x, (ep + en) / 2, yr))
say(f"Measurements counting: {len(meas)} in {len(by)} quantities; quantities with a 2026 AC or FC value: {len(truth)}")

def kind(pid):
    t = (dtype.get(pid) or "")
    return "mass" if t == "M" else "width" if t in ("G", "T") else "branching" if t.startswith("BF") or t.startswith("BR") or t == "BR" else "other"

def run(cut, prec, full):
    rows = []
    for pid, ms in by.items():
        old = [(x, s) for x, s, y in ms if y <= cut]
        if len(old) < 3 or pid not in truth: continue
        T, sT, sf = truth[pid]; x = np.array([a for a, _ in old]); s = np.array([b for _, b in old])
        wts = 1 / s ** 2; w = float((wts * x).sum() / wts.sum()); sw = float(wts.sum() ** -0.5)
        if not sT <= sw / prec: continue
        m = float(np.median(x)); n = len(x); xs = np.sort(x)
        k = max((k for k in range(1, n // 2 + 1) if binom.cdf(n - k, n, 0.5) - binom.cdf(k - 1, n, 0.5) >= 0.6827), default=None)
        iv = None if k is None else (xs[k - 1], xs[n - k], binom.cdf(n - k, n, 0.5) - binom.cdf(k - 1, n, 0.5))
        rows.append(dict(pid=pid, n=n, zw=abs(w - T) / sw, zm=abs(m - T) / sw, wnear=abs(w - T) < abs(m - T),
                         tie=abs(w - T) == abs(m - T), iv=iv, T=T, sf=sf, kind=kind(pid)))
    N = len(rows); zw = np.array([r["zw"] for r in rows]); zm = np.array([r["zm"] for r in rows])
    k1 = np.mean([r["wnear"] for r in rows]); k2 = np.mean(zw <= 1)
    far = [r for r in rows if r["zw"] > 3]; k3 = np.mean([not r["wnear"] and not r["tie"] for r in far]) if far else float("nan")
    ivr = [r for r in rows if r["iv"]]; cov = np.mean([r["iv"][0] <= r["T"] <= r["iv"][1] for r in ivr]); nom = np.mean([r["iv"][2] for r in ivr])
    say(f"\n== cut {cut}, sigma_T <= sigma_w/{prec}: {N} quantities, {sum(r['n'] for r in rows)} older measurements ==")
    say(f"K1: weighted mean nearer in {k1:.3f} ({sum(r['wnear'] for r in rows)} of {N}; ties {sum(r['tie'] for r in rows)})")
    say(f"K2: w +- sigma_w holds T in {k2:.3f} (nominal 0.683); within 2 sigma {np.mean(zw <= 2):.3f} (0.954), 3 sigma {np.mean(zw <= 3):.3f} (0.997)")
    say(f"K3: of {len(far)} quantities with z_w > 3, the median nearer in {k3:.3f}")
    say(f"K4: the median's order interval holds T in {cov:.3f} of {len(ivr)}, mean nominal {nom:.3f} (difference {cov - nom:+.3f})")
    say(f"z_w median {np.median(zw):.2f}, 90th {np.percentile(zw, 90):.2f}; z_m median {np.median(zm):.2f}, 90th {np.percentile(zm, 90):.2f}")
    if full:
        for kd in ("mass", "width", "branching", "other"):
            rr = [r for r in rows if r["kind"] == kd]; ff = [r for r in rr if r["zw"] > 3]
            if rr: say(f"  {kd:9s}: {len(rr):4d} quantities, weighted mean nearer {np.mean([r['wnear'] for r in rr]):.3f};"
                       f" z_w > 3: {len(ff)}, median nearer there {np.mean([not r['wnear'] and not r['tie'] for r in ff]) if ff else float('nan'):.3f}")
        sfs = np.array([r["sf"] for r in rows if r["sf"] is not None])
        say(f"  PDG 2026 scale factors given for {len(sfs)}: median {np.median(sfs):.2f}, share above 1 {np.mean(sfs > 1):.3f}" if len(sfs) else "  no scale factors given")
        # z_w > 3 against the median's own miss in the same sigma
        say(f"  where z_w > 3: median z_w {np.median([r['zw'] for r in far]):.2f}, median z_m {np.median([r['zm'] for r in far]):.2f}")
        nb = [r["n"] for r in rows]; say(f"  older measurements per quantity: median {np.median(nb):.0f}, range {min(nb)} to {max(nb)}")
    return dict(N=N, k1=k1, k2=k2, k3=k3, nfar=len(far), cov=cov, nom=nom)

main = run(2000, 3, True)
for cut, prec in ((1990, 3), (2010, 3), (2000, 10)): run(cut, prec, False)
kills = {"KK1": main["k1"] <= 0.5, "KK2": main["k2"] >= 0.55,
         "KK3": "VOID" if main["nfar"] < 10 else main["k3"] <= 0.5, "KK4": abs(main["cov"] - main["nom"]) > 0.10}
say("\nKills: " + ", ".join(f"{k} {'void' if v == 'VOID' else 'KILLED' if v else 'not killed'}" for k, v in kills.items()))
say(f"[{time.time() - T0:.0f} s]")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
