"""BLC run 6, the blind run (plans/blc-plan.md, "Run 6's prediction", committed before the stars were fetched): run 5's route
frozen (route5 and its reads taken from blc5.py unchanged, which takes run 2's from blc2.py), on six clusters no run had
seen, checked against Hunt & Reffert 2023. Run from the repository's root:  python3 runs/blc/blc6.py"""
import os, math, time, hashlib, ast
import numpy as np
import pandas
HERE = os.path.dirname(os.path.abspath(__file__)); C = os.environ.get("BLC_CACHE", "/tmp/blc-cache")
ns = {}
src = open(os.path.join(HERE, "blc2.py")).read(); mod = ast.parse(src)
keep = [n for n in mod.body if isinstance(n, (ast.Import, ast.ImportFrom, ast.FunctionDef))
        or (isinstance(n, ast.Assign) and any(getattr(t, "id", "") in ("INF", "ROOTS", "NB", "K") for t in n.targets))
        or (isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Tuple))]
exec(compile(ast.Module(body=keep, type_ignores=[]), "blc2.py", "exec"), ns)
mod5 = ast.parse(open(os.path.join(HERE, "blc5.py")).read())          # run 5's reads, every definition as it stands
keep5 = [n for n in mod5.body if (isinstance(n, ast.FunctionDef) and n.name in ("contrast", "pcontrast", "route5"))
         or (isinstance(n, ast.Assign) and any(getattr(t, "id", "") == "RING" for t in n.targets))]
assert len(keep5) == 4
exec(compile(ast.Module(body=keep5, type_ignores=[]), "blc5.py", "exec"), ns)
route5, bearing_slot, address = ns["route5"], ns["bearing_slot"], ns["address"]
T0 = time.time(); out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
SHA = {"ngc2682-gaia.csv": "76eb39e8f4f75e3fb120e2052fb76e7428d8325250fe478218814e54b6b559bb",
       "ngc2682-hr.tsv": "e6a307ff5255d696e8c8536afbdddd29940948f479a98daf0fea1411d1cfb342",
       "blanco1-gaia.csv": "6ece6f7f7bba7066d4364aac284a5f3c805430d75979e06d7ba7a70596d41e97",
       "blanco1-hr.tsv": "496cfc2628835b737f7c4bf7440cacb7899cb08708ceb4211cdc3dcea8934d44",
       "ngc2547-gaia.csv": "6c9d0247a47bbe7a1873fe1533f89446dd46b5a05b68f8e1407f850d927742ce",
       "ngc2547-hr.tsv": "de36065bebe1bb1d7eddbb9b011bff04cee651ebd4fe42932a4280c2dfcdbf2f",
       "ngc6633-gaia.csv": "587f2467981a3e338ffe3915ff18dc067f850b5dff0d55b87b788429d3fcb527",
       "ngc6633-hr.tsv": "220866b7e1c2f5f78fa263edea44836fa85694c6328a9cb2289b97cd3d6c3b53",
       "ngc3532-gaia.csv": "5ed55c037563cb297829526301d5a2f7b4d734984a6f92312d7439d4ba569b15",
       "ngc3532-hr.tsv": "168cd13156cee5636c362ef6c4558ea81407e9dae82bc44f90b6f7e8ade10f09",
       "rup147-gaia.csv": "aeb8e7840d35e48363b2d5ae4ff7f29ca7d72aa2e4eab1f27ec84c3b80dc8c35",
       "rup147-hr.tsv": "7fcaa964ad11726d8edd5a111cf245dfbe02df9a0363d9deba8d54a16fde09f5"}
for f, h in SHA.items():
    assert hashlib.sha256(open(f"{C}/{f}", "rb").read()).hexdigest() == h, f
CL = [("Blanco 1", "e", f"{C}/blanco1-gaia.csv", f"{C}/blanco1-hr.tsv", (18.72451366, 2.59262019), 4.23183644),
      ("NGC 2547", "f", f"{C}/ngc2547-gaia.csv", f"{C}/ngc2547-hr.tsv", (-8.5678008, 4.33055581), 2.5742846),
      ("NGC 3532", "g", f"{C}/ngc3532-gaia.csv", f"{C}/ngc3532-hr.tsv", (-10.40235076, 5.22862058), 2.08752327),
      ("NGC 2682 (M67)", "h", f"{C}/ngc2682-gaia.csv", f"{C}/ngc2682-hr.tsv", (-10.96518353, -2.90571303), 1.15008072),
      ("Ruprecht 147", "i", f"{C}/rup147-gaia.csv", f"{C}/rup147-hr.tsv", (-0.94930232, -26.67227184), 3.2751896),
      ("NGC 6633", "j", f"{C}/ngc6633-gaia.csv", f"{C}/ngc6633-hr.tsv", (1.20413826, -1.80368368), 2.54040049)]
say("BLC run 6: run 5's route frozen, blind on six clusters (plans/blc-plan.md)")
kills = []
for name, x, gf, hf, (pa, pd), phr in CL:
    g = pandas.read_csv(gf, usecols=["source_id", "parallax", "parallax_error", "pmra", "pmdec"])
    hr = {}
    for ln in open(hf):
        p = ln.split("\t")
        if len(p) >= 3 and p[0].strip().isdigit(): hr[int(p[0])] = float(p[1])
    g = g[g["pmra"].notna() & g["parallax"].notna()]
    sid = g["source_id"].to_numpy(np.int64); X, Y = g["pmra"].to_numpy(float), g["pmdec"].to_numpy(float)
    plx, eplx = g["parallax"].to_numpy(float), g["parallax_error"].to_numpy(float)
    hk = np.array(sorted(hr), dtype=np.int64); ishr = np.isin(sid, hk); prob = np.zeros(len(sid)); prob[ishr] = [hr[s] for s in sid[ishr]]; hr5 = ishr & (prob > 0.5)
    say(f"\n==== {name}\ndata: {len(g)} stars; HR members {len(hr)}, fetched {int(ishr.sum())} ({int(hr5.sum())} with probability > 0.5)")
    R = route5(X, Y, plx); sel = R["sel"]; wc = R["wc"]; w = R["w"]; n, m, sc = R["n"], R["m"], R["sc"]
    hb = int(bearing_slot(np.array([pa]), np.array([pd]))[0]); q = X * X + Y * Y
    word = R["B"] * 128 + R["S0"]; hrw = np.bincount(word[ishr], minlength=256 * 128); hw = int(np.argmax(hrw)); cm = int(np.argmax(wc))
    top = np.argsort(sc)[::-1][:5]
    say(f"G1 the kept cell: (bearing slot {R['mode']}, speed slot {w % 128}), n {int(n[w])} ({int(hrw[w])} HR members), m {m[w]:g},"
        f" score {sc[w]:.2f}; HR's mean bearing {math.degrees(math.atan2(pd, pa)) % 360:.2f} deg in slot {hb}, HR's speed in speed slot"
        f" {int(address(np.array([(pa * pa + pd * pd) / R['q0']]), 7)[0])}")
    say(f"   reported: five highest scores {[(int(c // 128), int(c % 128), int(n[c]), float(m[c]), round(float(sc[c]), 2)) for c in top]}")
    say(f"   reported: the count's mode ({cm // 128}, {cm % 128}) with {int(wc[cm])} stars, m {m[cm]:g}, score {sc[cm]:.2f}; HR members' own fullest"
        f" cell ({hw // 128}, {hw % 128}) holds {int(hrw[hw])} members among {int(wc[hw])} stars, m {m[hw]:g}, score {sc[hw]:.2f}")
    say(f"   reported: candidates {int(R['cand'].sum())} (HR {int((R['cand'] & ishr).sum())}; in the bearing slots {int(R['inb'].sum())}, HR"
        f" {int((R['inb'] & ishr).sum())}), the cell's speed {math.sqrt(R['qc']):.2f} mas/yr; speed mode r slot {R['rmode']} ({R['rc'][R['rmode']]});"
        f" the pivot at the speed {math.sqrt(R['q2']):.2f} mas/yr (HR {math.hypot(pa, pd):.2f}), kept {int(R['sel3'].sum())} (HR {int((R['sel3'] & ishr).sum())})")
    pt5 = np.argsort(R['psc'])[::-1][:5]; mslot = int(address(np.array([1.0]), 7)[0])
    say(f"   reported: the parallax's median {R['pm']:.3f} mas (slot {mslot}); the slot kept {R['ps']}, n {int(R['pn'][R['ps']])}, m {R['pmm'][R['ps']]:g},"
        f" score {R['psc'][R['ps']]:.2f}; five highest {[(int(k), int(R['pn'][k]), float(R['pmm'][k]), round(float(R['psc'][k]), 2)) for k in pt5]};"
        f" the pivot at the parallax {R['pt']:.3f} mas (HR {phr:.3f}), kept {int(sel.sum())}")
    rec = int((sel & hr5).sum()) / max(int(hr5.sum()), 1); pur = int((sel & ishr).sum()) / max(int(sel.sum()), 1)
    say(f"G2 recovery of HR members with probability > 0.5: {int((sel & hr5).sum())} of {int(hr5.sum())} ({100 * rec:.2f}%)")
    say(f"G3 purity against HR, any probability: {int((sel & ishr).sum())} of {int(sel.sum())} ({100 * pur:.2f}%)")
    good = sel & (plx / eplx > 10) & (plx > 0); mu = np.hypot(X, Y)
    vt = np.median(4.74 * mu[good] / plx[good]) if good.any() else float("nan"); vref = 4.74 * math.hypot(pa, pd) / phr
    say(f"G4 median 4.74|mu|/plx of {int(good.sum())} selected with parallax/error > 10: {vt:.2f} km/s (reference {vref:.2f})")
    miss = hr5 & ~sel; st = sel & ~ishr
    say(f"   reported: HR p > 0.5 missed {int(miss.sum())}: outside the bearing slots {int((miss & ~R['inb']).sum())}, inside them but outside"
        f" the speed band {int((miss & R['inb'] & ~R['cand']).sum())}, at the speed {int((miss & R['cand'] & ~R['sel3']).sum())}, at the"
        f" parallax {int((miss & R['sel3']).sum())}; all HR members fetched found {int((sel & ishr).sum())} of {int(ishr.sum())}; selected non-members {int(st.sum())}"
        + (f", parallax median {np.median(plx[st]):.2f}, within 1 mas of {phr:.2f}: {int((np.abs(plx[st] - phr) < 1).sum())}" if st.any() else ""))
    ks = [abs(((R['mode'] - hb + 128) % 256) - 128) > 1, rec < 0.90, pur < 0.90, not (abs(vt - vref) <= 1)]
    for i, k in enumerate(ks): kills.append((f"KG{i + 1}{x}", k))
say("")
for k, v in kills: say(f"{k}: {'KILLED' if v else 'not killed'}")
say(f"[{time.time() - T0:.0f} s]")
open(os.path.join(HERE, "run6.txt"), "w").write("\n".join(out) + "\n")
