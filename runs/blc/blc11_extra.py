"""BLC run 11, a look after it (no prediction; plans/blc-plan.md, "Run 11, after: who the extra stars are"): the stars
run 11's route kept that Hunt & Reffert do not count as the target's, in the eight cones where its purity fell under
90%, matched against HR's members of every cluster in the cone. Run 11's route and cones as `blc11.py` (its text run up
to its loop). HR's members by position from VizieR's CfA mirror (J/A+A/673/A114/members), each list asked twice and kept
only when the two agree, cached in BLC_CACHE/allm.
Run from the repository's root:  python3 runs/blc/blc11_extra.py"""
import os, time, urllib.request, collections
os.environ["BLC11_ONLY"] = "sbijyAEF"
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = open(os.path.join(HERE, "blc11.py")).read()
CUT = "say(\"BLC run 11: run 9's route"
assert SRC.count(CUT) == 1
G = {"__file__": os.path.join(HERE, "blc11.py")}
exec(compile(SRC.split(CUT)[0], "blc11.py", "exec"), G)
np, pandas, math, route11, CEN, unit, CL, C = (G[k] for k in ("np", "pandas", "math", "route11", "CEN", "unit", "CL", "C"))
out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
os.makedirs(f"{C}/allm", exist_ok=True)
def members(key, ra, de, r):
    """Every HR member within the cone, any cluster: Name, Gaia DR3 id, probability."""
    f = f"{C}/allm/{key}.tsv"
    if os.path.exists(f): return open(f).read()
    url = ("https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/A%2BA/673/A114/members&-out.max=unlimited"
           f"&-c={ra}+{de:+}&-c.rd={r:.5f}&-out=Name&-out=GaiaDR3&-out=Prob&-out=pmRA&-out=pmDE&-out=Plx")
    got = []
    for attempt in range(10):
        try:
            t = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "curl/8"}), timeout=600).read().decode()
        except Exception as e:
            print("retry", e); time.sleep(15); continue
        rows = sorted(ln for ln in t.split("\n") if ln.count("\t") >= 5 and ln.split("\t")[1].strip().isdigit())
        if rows: got.append(rows)
        if len(got) >= 2 and got[-1] == got[-2]:
            open(f, "w").write("\n".join(got[-1]) + "\n"); return open(f).read()
        time.sleep(5)
    raise SystemExit(f"{key}: member list never came twice alike")
say("BLC run 11, after: who the extra stars are (no prediction; a look at run 11's selections)")
for name, x, gf, hf, (pa, pd), phr, part in CL:
    key = os.path.basename(gf).split("-")[0].split(".")[0]
    g = pandas.read_csv(gf, usecols=["source_id", "ra", "dec", "parallax", "parallax_error", "pmra", "pmdec"])
    hr = {}
    for ln in open(hf):
        p = ln.split("\t")
        if len(p) >= 3 and p[0].strip().isdigit(): hr[int(p[0])] = float(p[1])
    g = g[g["pmra"].notna() & g["parallax"].notna()]
    sid = g["source_id"].to_numpy(np.int64); X, Y = g["pmra"].to_numpy(float), g["pmdec"].to_numpy(float)
    plx = g["parallax"].to_numpy(float)
    ishr = np.isin(sid, np.array(sorted(hr), dtype=np.int64))
    a0, d0, RC = CEN[key]
    cosd = unit(g["ra"].to_numpy(float), g["dec"].to_numpy(float)) @ unit(np.array([a0]), np.array([d0]))[0]
    inr = cosd >= math.cos(math.radians(RC / 2))
    R = route11(X, Y, plx, inr); sel = R["sel"]; ext = sel & ~ishr
    allm = {}
    for ln in members(key, a0, d0, RC + 0.01).split("\n"):
        p = ln.split("\t")
        if len(p) >= 3 and p[1].strip().isdigit(): allm[int(p[1])] = (p[0].strip(), float(p[2]))
    names = collections.Counter(allm[s][0] if s in allm else "(no HR cluster)" for s in sid[ext])
    say(f"\n==== {name}  ({key}, run 11 {'part ' + part})")
    say(f"   selected {int(sel.sum())}, HR's members of the target {int((sel & ishr).sum())}, the rest {int(ext.sum())};"
        f" HR members of any cluster in the cone {len(allm)}")
    for nm, k in names.most_common(8):
        if nm == "(no HR cluster)":
            say(f"   {nm}: {k}")
        else:
            m = np.array([s for s in sid[ext] if s in allm and allm[s][0] == nm], dtype=np.int64)
            pr = [allm[s][1] for s in m]
            ms = [s for s, v in allm.items() if v[0] == nm]
            say(f"   {nm}: {k} (their HR probability median {np.median(pr):.2f}); HR lists {len(ms)} of that cluster in the cone,"
                f" the route kept {int(np.isin(sid[sel], np.array(ms, dtype=np.int64)).sum())}")
    fx = ext & ~np.isin(sid, np.array(sorted(allm), dtype=np.int64))
    if fx.any():
        d = np.hypot(X - R["xc"], Y - R["yc"])
        say(f"   the stars in no HR cluster: their distance from the motion's pivot, median {np.median(d[fx]):.3f} mas/yr against"
            f" D {R['D']:.3f} (the target's members {np.median(d[sel & ishr]):.3f}); share past D/2 {np.mean(d[fx] > R['D'] / 2):.2f}"
            f" (members {np.mean(d[sel & ishr] > R['D'] / 2):.2f})")
open(os.path.join(HERE, "run11-extra.txt"), "w").write("\n".join(out) + "\n")
