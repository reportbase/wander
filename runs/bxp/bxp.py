"""BXP run 1 (plans/bxp-plan.md, predictions and kills KBXE, KBXM committed before this script, PR 1151).

Run from the repository's root:  python3 runs/bxp/bxp.py   (needs astropy, scipy)
BATSE's 4B bursts against BATSE's published sky exposure T(dec); and EXP's geometric model at BATSE's orbit.
"""
import os, math, hashlib, urllib.request, urllib.parse, io
import numpy as np
from scipy.stats import chi2 as CHI2
from astropy.io.votable import parse_single_table

out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
HERE = os.path.dirname(os.path.abspath(__file__))
say("BXP run 1"); say("")

# ---------------------------------------------------------------- the exposure
EXPURL = "https://gammaray.nsstc.nasa.gov/batse/grb/catalog/4b/tables/4br_grossc.exposure"
raw = urllib.request.urlopen(EXPURL, timeout=60).read()
sha = hashlib.sha256(raw).hexdigest()
say(f"exposure table: {len(raw)} bytes, sha256 {sha} ({'as in the plan' if sha.startswith('c87c344f') else 'CHANGED'})")
dec_t, t4b = [], []
for line in raw.decode().splitlines():
    p = line.split()
    if not p or p[0].startswith("#"): continue
    try: d = float(p[0])
    except ValueError: continue
    if len(p) >= 7: dec_t.append(d); t4b.append(float(p[6]))
dec_t = np.array(dec_t); t4b = np.array(t4b)
say(f"  {len(dec_t)} rows, dec {dec_t.min():.0f} to {dec_t.max():.0f}; 4B exposure {t4b.min():.5f} to {t4b.max():.5f}")
NB = 4000
edges = np.linspace(-1, 1, NB + 1); mids = (edges[:-1] + edges[1:]) / 2     # equal-area bands of sin(dec)
T = np.interp(np.degrees(np.arcsin(mids)), dec_t, t4b)
def bands8(Tx):
    w = Tx / Tx.sum()
    ring = np.minimum((4 * (1 - np.abs(mids))).astype(int), 3); face = (mids < 0).astype(int)
    return np.array([w[(face == f) & (ring == r)].sum() for f in (0, 1) for r in range(4)])
def moments(Tx):
    w = Tx / Tx.sum()
    m1 = float((w * mids).sum()); m2 = float((w * (mids**2 - 1 / 3)).sum())
    return m1, m2, float((w * mids**2).sum()) - m1**2, float((w * (mids**2 - 1 / 3)**2).sum()) - m2**2
pe = ((np.interp(90, dec_t, t4b) + np.interp(-90, dec_t, t4b)) / 2) / np.interp(0, dec_t, t4b)
say(f"  measured pole-to-equator {pe:.4f}, south-to-north {np.interp(-90, dec_t, t4b) / np.interp(90, dec_t, t4b):.4f}")
say("")

# ---------------------------------------------------------------- the bursts
url = "https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync?" + urllib.parse.urlencode({
    "REQUEST": "doQuery", "LANG": "ADQL", "RESPONSEFORMAT": "votable",
    "QUERY": "SELECT trigger_num, ra, dec FROM batse4b"})
t = parse_single_table(io.BytesIO(urllib.request.urlopen(url, timeout=120).read())).to_table()
rows = sorted((int(tr), float(r_), float(d_)) for tr, r_, d_ in zip(t["trigger_num"], t["ra"], t["dec"]))
text = "".join(f"{tr},{r_!r},{d_!r}\n" for tr, r_, d_ in rows)
say(f"batse4b: {len(rows)} bursts; sha256 of the sorted (trigger, ra, dec) list {hashlib.sha256(text.encode()).hexdigest()}")
sd = np.sin(np.radians([r_[2] for r_ in rows])); N = len(sd)
ring = np.minimum((4 * (1 - np.abs(sd))).astype(int), 3); face = (sd < 0).astype(int)
cnt = np.array([int(((face == f) & (ring == r)).sum()) for f in (0, 1) for r in range(4)])
say(f"the 8 counts (north pole to equator, south pole to equator): {cnt.tolist()}")
res = {}
for name, Tx in (("published 4B exposure", T), ("even sky", np.ones(NB))):
    e = N * bands8(Tx); c2 = float(((cnt - e)**2 / e).sum()); p = float(CHI2.sf(c2, 7))
    m1, m2, v1, v2 = moments(Tx)
    o1 = float(sd.mean()); o2 = float((sd**2 - 1 / 3).mean())
    z1 = (o1 - m1) / math.sqrt(v1 / N); z2 = (o2 - m2) / math.sqrt(v2 / N)
    res[name] = (c2, p, z1, z2)
    say(f"  {name}: expected {np.round(e, 1).tolist()}; chi^2 = {c2:.2f} on 7 df, p = {p:.4f}; <sin d> {o1:+.4f} "
        f"against {m1:+.4f} ({z1:+.2f} sigma); <sin^2 d - 1/3> {o2:+.4f} against {m2:+.4f} ({z2:+.2f} sigma)")
c2e, pe_, z1e, z2e = res["published 4B exposure"]
B1 = pe_ > 0.05 and c2e < res["even sky"][0]
B2 = abs(z1e) <= 2 and abs(z2e) <= 2
say(f"B1: chi^2 {c2e:.2f}, p = {pe_:.4f} (> 0.05), below the even sky's {res['even sky'][0]:.2f}: {B1}")
say(f"B2: both moments within 2 sigma of the exposure's ({z1e:+.2f}, {z2e:+.2f}): {B2}")
say("")

# ---------------------------------------------------------------- EXP's geometric model at BATSE's orbit
INC = math.radians(28.5); RHO = math.degrees(math.asin(6471.0 / 6821.0))
rng = np.random.default_rng(20261214)
n = 400000
u = rng.uniform(0, 2 * math.pi, n); node = rng.uniform(0, 2 * math.pi, n)
P = np.stack([np.cos(node) * np.cos(u) - np.sin(node) * np.sin(u) * math.cos(INC),
              np.sin(node) * np.cos(u) + np.cos(node) * np.sin(u) * math.cos(INC),
              np.sin(u) * math.sin(INC)], axis=1)
cr = math.cos(math.radians(RHO)); NR = 64; ra = (np.arange(NR) + 0.5) * 2 * math.pi / NR
def Tgeo(s):
    cd = math.sqrt(1 - s * s)
    D = np.stack([cd * np.cos(ra), cd * np.sin(ra), np.full(NR, s)], axis=1)
    return 1 - ((D @ (-P.T)) > cr).mean()
g_pe = ((Tgeo(0.99999) + Tgeo(-0.99999)) / 2) / Tgeo(0.0)
B3 = 1.28 <= g_pe <= 1.45
say(f"B3: the geometric model (inclination 28.5, limb {RHO:.2f}, no SAA): pole-to-equator {g_pe:.4f} against the measured "
    f"{pe:.4f}; in 1.28 to 1.45: {B3}")
say("")
for nm, v in (("B1", B1), ("B2", B2), ("B3", B3)): say(f"{nm}: {'held' if v else 'KILLED'}")
say(f"KBXE: {'not killed' if B1 and B2 else 'KILLED'}")
say(f"KBXM: {'not killed' if B3 else 'KILLED'}")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
