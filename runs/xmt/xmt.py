"""XMT run 1 (plans/xmt-plan.md): Hipparcos-2 matched to Gaia DR3 through the parallax index, about Alcyone, r = 2".
Predictions P1-P3 and kills KXA-KXC committed before the data were fetched. Data from runs/xmt/fetch.py (XMT_CACHE).
Run from the repository's root:  python3 runs/xmt/xmt.py   (needs numpy, astropy)"""
import os, math, time, hashlib, csv
import numpy as np
from astropy.coordinates import SkyCoord, search_around_sky
import astropy.units as u

HERE = os.path.dirname(os.path.abspath(__file__)); C = os.environ.get("XMT_CACHE", "/tmp/xmt-cache")
T0 = time.time(); out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
say("XMT run 1: Hipparcos-2 matched to Gaia DR3 through the parallax index (plans/xmt-plan.md)")
SHA = {"gaia.csv": "eb551ce194a54adce5e23637e9d230f3bdad5e687d3415c7c4518e950ccfcba8",
       "bestnb.csv": "6d16fca5fdf487e27b3af8abacb93c0ed582c11afd5b04c82c3963937d6a39da",
       "hip2.tsv": "b81fee15408ce3a97688cdbb0dc1692d3280488d628f6e81225f179b9163657b"}
for f, h in SHA.items(): assert hashlib.sha256(open(f"{C}/{f}", "rb").read()).hexdigest() == h, f

g = np.genfromtxt(f"{C}/gaia.csv", delimiter=",", skip_header=1, dtype=[("id", "i8"), ("ra", "f8"), ("de", "f8")])
best = {}
for row in csv.DictReader(open(f"{C}/bestnb.csv")): best[int(row["original_ext_source_id"])] = (int(row["source_id"]), float(row["angular_distance"]))
H = []
for ln in open(f"{C}/hip2.tsv"):
    p = ln.strip().split("|")
    if len(p) == 5 and p[0].strip().isdigit(): H.append([float(x) for x in p])
H = np.array(H); hip = H[:, 0].astype(np.int64)
say(f"data: Gaia DR3 G < 13 within 15 deg: {len(g)} stars; Hipparcos-2 from the cone query: {len(H)}; Gaia's best"
    f" neighbours for Hipparcos-2 in the cone: {len(best)}")

# ---- the writers' angles, turned to pairs once (and Hipparcos carried to J2016.0 by its proper motion) ------------------
CALLS = 0
def vec(ra, de):
    global CALLS; CALLS += 4 * len(ra)
    a, d = np.radians(ra), np.radians(de)
    return np.stack([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)], 1)
DT = 2016.0 - 1991.25
deH = H[:, 2] + H[:, 4] * DT / 3.6e6
raH = H[:, 1] + H[:, 3] * DT / 3.6e6 / np.cos(np.radians(H[:, 2])); CALLS += len(H)
VG, VH = vec(g["ra"], g["de"]), vec(raH, deH)
RA0, DE0 = 56.871, 24.105
c0 = vec(np.array([RA0]), np.array([DE0]))[0]
e0 = np.array([-math.sin(math.radians(RA0)), math.cos(math.radians(RA0)), 0.0])
n0 = np.cross(c0, e0)
def slopes(V):
    z = V @ c0; return (V @ e0) / z, (V @ n0) / z, z
xg, yg, zg = slopes(VG); xh, yh, zh = slopes(VH)
inner = zh >= math.cos(math.radians(15 - 10 / 3600))
say(f"Hipparcos-2 stars within 15 deg less 10\" of the centre: {int(inner.sum())} (the rest dropped: a match could lie"
    f" outside Gaia's cone)")
VH, xh, yh, hip, raH, deH = VH[inner], xh[inner], yh[inner], hip[inner], raH[inner], deH[inner]

# ---- the index: each slope a sign and 16 reads by parallax (PBY's recurrence), one root a read, no call -------------------
INF = float("inf"); ROOTS = 0
def address(s, nb=16):
    global ROOTS
    s = np.abs(s); n = len(s); a = np.zeros(n); b = np.full(n, INF); ra = np.ones(n); rb = np.full(n, INF)
    addr = np.zeros(n, dtype=np.int64)
    with np.errstate(invalid="ignore"):
        for k in range(nb):
            m = np.where(np.isinf(b), a + ra, (a * rb + b * ra) / (ra + rb)); rm = np.sqrt(1.0 + m * m); ROOTS += n
            up = s >= m; addr = (addr << 1) | up
            a = np.where(up, m, a); ra = np.where(up, rm, ra); b = np.where(up, b, m); rb = np.where(up, rb, rm)
    return addr
def cell(s):
    ad = address(s); return np.where(s >= 0, ad, -ad - 1)            # one integer per slot, neighbours a step apart
t = time.time()
gi, gj, hi_, hj = cell(xg), cell(yg), cell(xh), cell(yh)
OFFS = 1 << 17
key = lambda i, j: (i + OFFS) * (1 << 19) + (j + OFFS)
gk = key(gi, gj); order = np.argsort(gk, kind="stable"); gks = gk[order]
t_index = time.time() - t
say(f"\nthe index: {len(g)} Gaia and {len(hip)} Hipparcos stars addressed, 2 x 16 reads a star, {ROOTS} roots, 0"
    f" transcendental calls [{t_index:.2f} s]; turning the catalogues' angles to vectors: {CALLS} calls, the same for"
    f" both routes")
cells = np.unique(gks, return_counts=True)[1]
say(f"   Gaia cells used {len(cells)}; stars a used cell: mean {cells.mean():.3f}, largest {cells.max()}")

R = 2.0 / 3600 * math.pi / 180; C2 = (2 * math.sin(R / 2)) ** 2      # the chord's square for 2", fixed once
t = time.time(); pairs = set(); cand = 0; inblock = {}
for q in range(len(hip)):
    for di in (-1, 0, 1):
        for dj in (-1, 0, 1):
            k = key(hi_[q] + di, hj[q] + dj); lo, hi2 = np.searchsorted(gks, [k, k + 1])
            for p in order[lo:hi2]:
                cand += 1
                d = VG[p] - VH[q]
                if d @ d <= C2: pairs.add((q, int(p)))
t_look = time.time() - t
say(f"   look-ups: {cand} candidates examined, {cand / len(hip):.2f} a Hipparcos star (the brute force: {len(g)});"
    f" pairs within 2\": {len(pairs)} [{t_look:.2f} s]")

# ---- P1 against astropy's search_around_sky; P3 against the brute force -------------------------------------------------
t = time.time()
sh = SkyCoord(raH * u.deg, deH * u.deg); sg = SkyCoord(g["ra"] * u.deg, g["de"] * u.deg)
i1, i2, sep, _ = search_around_sky(sh, sg, 2 * u.arcsec)
ap = set(zip(i1.tolist(), i2.tolist())); t_ap = time.time() - t
say(f"\nP1 astropy's search_around_sky: {len(ap)} pairs [{t_ap:.2f} s]; index's pairs not in astropy's:"
    f" {len(pairs - ap)}; astropy's not in the index's: {len(ap - pairs)}")
t = time.time(); brute = set()
for q in range(len(hip)):
    d = VG - VH[q]; dd = np.einsum("ij,ij->i", d, d)
    for p in np.flatnonzero(dd <= C2): brute.add((q, int(p)))
say(f"P3 brute force on the chord: {len(brute)} pairs [{time.time() - t:.1f} s]; outside the 3 x 3 block (in the brute"
    f" force, not found through the index): {len(brute - pairs)}")

# ---- P2 against Gaia's published best neighbour -------------------------------------------------------------------------
gid = {int(s): k for k, s in enumerate(g["id"])}
nearest = {}
for q, p in pairs:
    d = VG[p] - VH[q]; dd = float(d @ d)
    if q not in nearest or dd < nearest[q][1]: nearest[q] = (p, dd)
agree = dis = nomatch = 0; notes = []
for q in range(len(hip)):
    h = int(hip[q])
    if h not in best or best[h][0] not in gid: continue
    pub = gid[best[h][0]]
    if q not in nearest:
        nomatch += 1; d = VG[pub] - VH[q]
        notes.append(f"HIP {h}: no Gaia star within 2\"; the published neighbour {math.degrees(2 * math.asin(math.sqrt(d @ d) / 2)) * 3600:.2f}\" away")
    elif nearest[q][0] == pub: agree += 1
    else:
        dis += 1; d = VG[pub] - VH[q]
        notes.append(f"HIP {h}: index's nearest {math.degrees(2 * math.asin(math.sqrt(nearest[q][1]) / 2)) * 3600:.3f}\","
                     f" the published {math.degrees(2 * math.asin(math.sqrt(d @ d) / 2)) * 3600:.3f}\"")
tot = agree + dis + nomatch
say(f"\nP2 Hipparcos stars with a published best neighbour among the Gaia stars fetched: {tot}; the index's nearest"
    f" within 2\" is the published one for {agree} ({100 * agree / tot:.2f}%); a different Gaia star {dis}; none within"
    f" 2\" {nomatch}")
for s in notes[:40]: say("   " + s)
inb = [h for h in best if best[h][0] not in gid]
say(f"   reported: published best neighbours not among the Gaia stars fetched (fainter than G 13, or a Hipparcos star"
    f" outside the inner cone): {sum(1 for h in best if best[h][0] not in gid)}")
seps = np.array([math.degrees(2 * math.asin(math.sqrt(v[1]) / 2)) * 3600 for v in nearest.values()])
say(f"   reported: separation of each Hipparcos star from its nearest Gaia star within 2\": median {np.median(seps) * 1000:.1f}"
    f" mas, 90th percentile {np.percentile(seps, 90) * 1000:.1f} mas, largest {seps.max():.3f}\"; Hipparcos stars with no"
    f" Gaia star within 2\": {len(hip) - len(nearest)}; with two or more: {sum(1 for q in set(q for q, _ in pairs) if sum(1 for qq, _ in pairs if qq == q) > 1)}")

KXA = pairs != ap; KXB = tot == 0 or agree / tot < 0.98; KXC = bool(brute - pairs)
say(f"\nKXA: {'KILLED' if KXA else 'not killed'}"); say(f"KXB: {'KILLED' if KXB else 'not killed'}")
say(f"KXC: {'KILLED' if KXC else 'not killed'}"); say(f"[{time.time() - T0:.0f} s]")
open(os.path.join(HERE, "run1.txt"), "w").write("\n".join(out) + "\n")
