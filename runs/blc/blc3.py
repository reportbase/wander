"""BLC run 3 (plans/blc-plan.md, "Run 3's prediction", committed before the data were fetched): run 2's route, frozen
(route2 in blc2.py, imported unchanged), run blind on IC 2602, IC 2391, NGC 2516 and Coma Berenices, checked against
Hunt & Reffert 2023. Run from the repository's root:  python3 runs/blc/blc3.py"""
import os, math, time, hashlib, ast
import numpy as np
import pandas
HERE = os.path.dirname(os.path.abspath(__file__)); C = os.environ.get("BLC_CACHE", "/tmp/blc-cache")
# take run 2's route from blc2.py itself: its definitions up to the cluster list, nothing re-typed
src = open(os.path.join(HERE, "blc2.py")).read(); mod = ast.parse(src)
keep = [n for n in mod.body if isinstance(n, (ast.Import, ast.ImportFrom, ast.FunctionDef))
        or (isinstance(n, ast.Assign) and any(getattr(t, "id", "") in ("INF", "ROOTS", "NB", "K") for t in n.targets))
        or (isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Tuple))]
ns = {}; exec(compile(ast.Module(body=keep, type_ignores=[]), "blc2.py", "exec"), ns)
route2, bearing_slot, address = ns["route2"], ns["bearing_slot"], ns["address"]
T0 = time.time(); out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
SHA = {"ic2602-gaia.csv": "6f5790179f9df735d94abe7ecf6c9f9e425ed68596371d543418644a3b1f6782",
       "ic2602-hr.tsv": "c556dd449a38bb026690ae8e02fecd7c68100764217aea2d52b8f4ce510baf79",
       "ic2391-gaia.csv": "817cacd05d6833f1bc60dfb84ad0bdd141085bb6dea020a388c39c0071be0695",
       "ic2391-hr.tsv": "f90b3fd06cfc7ee7ce2c4b5fedb24629c98e7821bcd18bb69ceb2e9a5f743ed8",
       "ngc2516-gaia.csv": "54f51fdb734cf8a2b1bbe12f6612f0666d90f92a85a3cd4c828ef2046464bac5",
       "ngc2516-hr.tsv": "a4e996b90652b7b0322821b354cb8a48c83f4f7c4b9bdadd516bd42eab2e9068",
       "com-gaia.csv": "d77a24c12c310dac5062eea7e52e1e108a1194aa133b86f5d755288c59ef5b5b",
       "com-hr.tsv": "0f0cef5997d64e9c05509fb68ae111f99511d5def8a4a50846355b389cb4a621"}
ONLY = os.environ.get("BLC3_ONLY")          # a preview of some clusters while the rest are fetched; run3.txt only from the whole run
for f, h in SHA.items():
    if ONLY and f.split("-")[0] not in ONLY.split(","): continue
    assert hashlib.sha256(open(f"{C}/{f}", "rb").read()).hexdigest() == h, f
CL = [("IC 2602", "a", "ic2602", (-17.77501877, 10.66920596), 6.60033095),
      ("IC 2391", "b", "ic2391", (-24.79695243, 23.26721701), 6.62159912),
      ("NGC 2516", "c", "ngc2516", (-4.63356801, 11.22568623), 2.42715498),
      ("Coma Berenices (Melotte 111)", "d", "com", (-12.15455037, -8.85532637), 11.70934406)]
say("BLC run 3: run 2's route frozen, blind on four clusters (plans/blc-plan.md)")
kills = []
for name, x, key, (pa, pd), phr in CL:
    if ONLY and key not in ONLY.split(","): continue
    g = pandas.read_csv(f"{C}/{key}-gaia.csv")                    # pandas for speed: the cones near the plane hold millions
    hr = {}
    for ln in open(f"{C}/{key}-hr.tsv"):
        p = ln.split("\t")
        if len(p) >= 3 and p[0].strip().isdigit(): hr[int(p[0])] = float(p[1])
    sid = g["source_id"].to_numpy(np.int64); X, Y = g["pmra"].to_numpy(float), g["pmdec"].to_numpy(float)
    plx, eplx = g["parallax"].to_numpy(float), g["parallax_error"].to_numpy(float)
    hk = np.array(sorted(hr), dtype=np.int64); ishr = np.isin(sid, hk); prob = np.zeros(len(sid)); prob[ishr] = [hr[s] for s in sid[ishr]]; hr5 = ishr & (prob > 0.5)
    say(f"\n==== {name}\ndata: {len(g)} stars; HR members {len(hr)}, fetched {int(ishr.sum())} ({int(hr5.sum())} with probability > 0.5)")
    R = route2(X, Y, plx); sel = R["sel"]; wc = R["wc"]; w = R["w"]
    hb = int(bearing_slot(np.array([pa]), np.array([pd]))[0]); q = X * X + Y * Y
    top = np.argsort(wc)[::-1][:5]; word = R["B"] * 128 + address(q / R["q0"], 7)
    hrw = np.bincount(word[ishr], minlength=256 * 128); hw = int(np.argmax(hrw))
    say(f"D1 the word's mode: cell (bearing slot {R['mode']}, speed slot {w % 128}) with {wc[w]} stars ({int(hrw[w])} HR members);"
        f" HR's mean bearing {math.degrees(math.atan2(pd, pa)) % 360:.2f} deg in slot {hb}, HR's speed in speed slot"
        f" {int(address(np.array([(pa * pa + pd * pd) / R['q0']]), 7)[0])}")
    say(f"   reported: five fullest cells {[(int(c // 128), int(c % 128), int(wc[c])) for c in top]}; HR members' own fullest cell"
        f" ({hw // 128}, {hw % 128}) holds {int(hrw[hw])} members among {int(wc[hw])} stars; the cone's median q {R['q0']:.1f}")
    say(f"   reported: candidates {int(R['cand'].sum())} (HR {int((R['cand'] & ishr).sum())}); speed mode r slot {R['rmode']}"
        f" ({R['rc'][R['rmode']]}); the pivot at the speed {math.sqrt(R['q2']):.2f} mas/yr (HR {math.hypot(pa, pd):.2f}), kept"
        f" {int(R['sel3'].sum())} (HR {int((R['sel3'] & ishr).sum())}); at the parallax {R['pt']:.3f} mas (HR {phr:.3f}), kept {int(sel.sum())}")
    rec = int((sel & hr5).sum()) / max(int(hr5.sum()), 1); pur = int((sel & ishr).sum()) / max(int(sel.sum()), 1)
    say(f"D2 recovery of HR members with probability > 0.5: {int((sel & hr5).sum())} of {int(hr5.sum())} ({100 * rec:.2f}%)")
    say(f"D3 purity against HR, any probability: {int((sel & ishr).sum())} of {int(sel.sum())} ({100 * pur:.2f}%)")
    good = sel & (plx / eplx > 10) & (plx > 0); mu = np.hypot(X, Y)
    vt = np.median(4.74 * mu[good] / plx[good]) if good.any() else float("nan"); vref = 4.74 * math.hypot(pa, pd) / phr
    say(f"D4 median 4.74|mu|/plx of {int(good.sum())} selected with parallax/error > 10: {vt:.2f} km/s (reference {vref:.2f})")
    miss = hr5 & ~sel; st = sel & ~ishr
    say(f"   reported: HR p > 0.5 missed {int(miss.sum())}: outside the bearing slots {int((miss & ~R['cand']).sum())}, at the"
        f" speed {int((miss & R['cand'] & ~R['sel3']).sum())}, at the parallax {int((miss & R['sel3']).sum())}; all HR members"
        f" fetched found {int((sel & ishr).sum())} of {int(ishr.sum())}; selected non-members {int(st.sum())}"
        + (f", parallax median {np.median(plx[st]):.2f}, within 1 mas of {phr:.2f}: {int((np.abs(plx[st] - phr) < 1).sum())}" if st.any() else ""))
    ks = [abs(((R['mode'] - hb + 128) % 256) - 128) > 1, rec < 0.90, pur < 0.90, not (abs(vt - vref) <= 1)]
    for i, k in enumerate(ks): kills.append((f"KD{i + 1}{x}", k))
say("")
for k, v in kills: say(f"{k}: {'KILLED' if v else 'not killed'}")
say(f"[{time.time() - T0:.0f} s]")
if not ONLY: open(os.path.join(HERE, "run3.txt"), "w").write("\n".join(out) + "\n")
