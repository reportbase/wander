"""BLC run 5 (plans/blc-plan.md, "Run 5's prediction", committed before this script): run 4's first read (a contrast,
taken from blc4.py by text), the candidates a band in speed (the pivot moved to the kept cell's median q, slots 57 to
70), run 2's speed step, and the parallax's read a contrast (the slot kept by (n - m)/sqrt(n + m) against the slots two
and three away). On the seven clusters of run 4, not blind. Run from the repository's root:  python3 runs/blc/blc5.py"""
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
CP = os.environ.get("PLM_CACHE", "/tmp/plm-cache")
T0 = time.time(); out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
SHA = {f"{CP}/gaia.csv": "e4435a1cc0b2a7e1a5f39122a4bad02d658c4517c5305e73960ea07ec5a76558",
       f"{CP}/hr23.tsv": "6a0700bcc151d04fd939659a20a2e7bab84259289c2e808285e830a0db18a93f",
       f"{C}/praesepe-gaia.csv": "02e648aecd9f72f8d75775913a4a95e8174922eef57db01f459386996b821bae",
       f"{C}/praesepe-hr.tsv": "2d03b1e7f2737cfc96ff98a0fe96366db7af73ddeb0a2c451426b5b23519b6db",
       f"{C}/aper-gaia.csv": "bdf81f10f22ff1c6071dbec52393cadc4414c63fb40ec7eacd5043e9df849aef",
       f"{C}/aper-hr.tsv": "074d5d60ce5b32e243f9c71cf4db1e4334890cc7d697f54305ab0bed805f21b5",
       f"{C}/ic2602-gaia.csv": "6f5790179f9df735d94abe7ecf6c9f9e425ed68596371d543418644a3b1f6782",
       f"{C}/ic2602-hr.tsv": "c556dd449a38bb026690ae8e02fecd7c68100764217aea2d52b8f4ce510baf79",
       f"{C}/ic2391-gaia.csv": "817cacd05d6833f1bc60dfb84ad0bdd141085bb6dea020a388c39c0071be0695",
       f"{C}/ic2391-hr.tsv": "f90b3fd06cfc7ee7ce2c4b5fedb24629c98e7821bcd18bb69ceb2e9a5f743ed8",
       f"{C}/ngc2516-gaia.csv": "54f51fdb734cf8a2b1bbe12f6612f0666d90f92a85a3cd4c828ef2046464bac5",
       f"{C}/ngc2516-hr.tsv": "a4e996b90652b7b0322821b354cb8a48c83f4f7c4b9bdadd516bd42eab2e9068",
       f"{C}/com-gaia.csv": "d77a24c12c310dac5062eea7e52e1e108a1194aa133b86f5d755288c59ef5b5b",
       f"{C}/com-hr.tsv": "0f0cef5997d64e9c05509fb68ae111f99511d5def8a4a50846355b389cb4a621"}
for f, h in SHA.items():
    assert hashlib.sha256(open(f, "rb").read()).hexdigest() == h, f
RING = [(db, ds) for db in range(-2, 3) for ds in range(-2, 3) if max(abs(db), abs(ds)) == 2]   # the 5 x 5 block's border, 16 cells
def contrast(wc):
    """For every cell of the word, n its count, m the median of its ring two cells out (bearings wrap, speed slots past
    0 and 127 left out), and the score (n - m)/sqrt(n + m): the beam's tilt (n - m)/(n + m) times the root of the load."""
    n = wc.reshape(256, 128).astype(float); st = []
    for db, ds in RING:
        r = np.roll(n, -db, axis=0); sh = np.full_like(r, np.nan)
        if ds > 0: sh[:, :-ds] = r[:, ds:]
        else: sh[:, -ds:] = r[:, :128 + ds]
        st.append(sh)
    m = np.nanmedian(np.stack(st), axis=0); load = n + m
    sc = np.where(load > 0, (n - m) / np.sqrt(np.where(load > 0, load, 1)), -np.inf)
    return n.ravel(), m.ravel(), sc.ravel()
def pcontrast(PS):
    """The parallax's slots: n each slot's count, m the median of the slots two and three away on either side (slots past 0
    and 127 left out), the score (n - m)/sqrt(n + m), as the first read's."""
    n = np.bincount(PS, minlength=128).astype(float); st = []
    for d in (-3, -2, 2, 3):
        sh = np.full(128, np.nan)
        if d > 0: sh[:-d] = n[d:]
        else: sh[-d:] = n[:128 + d]
        st.append(sh)
    m = np.nanmedian(np.stack(st), axis=0); load = n + m
    return n, m, np.where(load > 0, (n - m) / np.sqrt(np.where(load > 0, load, 1)), -np.inf)
def route5(X, Y, plx):
    B = bearing_slot(X, Y); q = X * X + Y * Y; q0 = np.median(q)
    S0 = address(q / q0, 7); word = B * 128 + S0
    wc = np.bincount(word, minlength=256 * 128); n, m, sc = contrast(wc); w = int(np.argmax(sc))   # run 4's first read
    mode, sw = w // 128, w % 128
    inb = np.isin(B, [(mode + d) % 256 for d in range(-2, 3)]); qc = np.median(q[word == w])
    SC = np.full(len(X), -1, dtype=np.int64); SC[inb] = address((q / qc)[inb], 7)
    cand = inb & (SC >= 57) & (SC <= 70)                                          # a band in speed: the pivot moved to the cell
    qm = np.median(q[cand])                                                       # the speed's step, as run 2
    RS = np.full(len(X), -1, dtype=np.int64); RS[cand] = address((q / qm)[cand], 7)
    rc = np.bincount(RS[cand], minlength=128); rmode = int(np.argmax(rc))
    q2 = np.median(q[cand & (RS == rmode)])
    RS2 = np.full(len(X), -1, dtype=np.int64); RS2[cand] = address((q / q2)[cand], 7)
    sel3 = cand & (RS2 >= 57) & (RS2 <= 70)
    pos = sel3 & (plx > 0); pm = np.median(plx[pos])                              # the parallax's read, a contrast
    PA = np.full(len(X), -1, dtype=np.int64); PA[pos] = address((plx / pm)[pos], 7)
    pn, pmm, psc = pcontrast(PA[pos]); ps = int(np.argmax(psc))
    pt = np.median(plx[pos & (np.abs(PA - ps) <= 1)])
    PS = np.full(len(X), -1, dtype=np.int64); PS[pos] = address((plx / pt)[pos], 7)
    sel = pos & (PS >= 59) & (PS <= 68)
    return dict(B=B, S0=S0, q0=q0, wc=wc, n=n, m=m, sc=sc, w=w, mode=mode, inb=inb, qc=qc, cand=cand, rmode=rmode, rc=rc, q2=q2,
                sel3=sel3, pm=pm, pn=pn, pmm=pmm, psc=psc, ps=ps, pt=pt, sel=sel)
CL = [("Pleiades (Melotte 22)", "p", f"{CP}/gaia.csv", f"{CP}/hr23.tsv", (19.95516294, -45.45667271), 7.37826421),
      ("Praesepe (NGC 2632)", "r", f"{C}/praesepe-gaia.csv", f"{C}/praesepe-hr.tsv", (-35.94345088, -12.90300685), 5.40414334),
      ("alpha Persei (Melotte 20)", "s", f"{C}/aper-gaia.csv", f"{C}/aper-hr.tsv", (22.91817838, -25.46256265), 5.74094086),
      ("IC 2602", "a", f"{C}/ic2602-gaia.csv", f"{C}/ic2602-hr.tsv", (-17.77501877, 10.66920596), 6.60033095),
      ("IC 2391", "b", f"{C}/ic2391-gaia.csv", f"{C}/ic2391-hr.tsv", (-24.79695243, 23.26721701), 6.62159912),
      ("NGC 2516", "c", f"{C}/ngc2516-gaia.csv", f"{C}/ngc2516-hr.tsv", (-4.63356801, 11.22568623), 2.42715498),
      ("Coma Berenices (Melotte 111)", "d", f"{C}/com-gaia.csv", f"{C}/com-hr.tsv", (-12.15455037, -8.85532637), 11.70934406)]
say("BLC run 5: run 4's first read; the candidates a band in speed; the parallax's read a contrast (plans/blc-plan.md)")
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
    say(f"F1 the kept cell: (bearing slot {R['mode']}, speed slot {w % 128}), n {int(n[w])} ({int(hrw[w])} HR members), m {m[w]:g},"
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
    say(f"F2 recovery of HR members with probability > 0.5: {int((sel & hr5).sum())} of {int(hr5.sum())} ({100 * rec:.2f}%)")
    say(f"F3 purity against HR, any probability: {int((sel & ishr).sum())} of {int(sel.sum())} ({100 * pur:.2f}%)")
    good = sel & (plx / eplx > 10) & (plx > 0); mu = np.hypot(X, Y)
    vt = np.median(4.74 * mu[good] / plx[good]) if good.any() else float("nan"); vref = 4.74 * math.hypot(pa, pd) / phr
    say(f"F4 median 4.74|mu|/plx of {int(good.sum())} selected with parallax/error > 10: {vt:.2f} km/s (reference {vref:.2f})")
    miss = hr5 & ~sel; st = sel & ~ishr
    say(f"   reported: HR p > 0.5 missed {int(miss.sum())}: outside the bearing slots {int((miss & ~R['inb']).sum())}, inside them but outside"
        f" the speed band {int((miss & R['inb'] & ~R['cand']).sum())}, at the speed {int((miss & R['cand'] & ~R['sel3']).sum())}, at the"
        f" parallax {int((miss & R['sel3']).sum())}; all HR members fetched found {int((sel & ishr).sum())} of {int(ishr.sum())}; selected non-members {int(st.sum())}"
        + (f", parallax median {np.median(plx[st]):.2f}, within 1 mas of {phr:.2f}: {int((np.abs(plx[st] - phr) < 1).sum())}" if st.any() else ""))
    ks = [abs(((R['mode'] - hb + 128) % 256) - 128) > 1, rec < 0.90, pur < 0.90, not (abs(vt - vref) <= 1)]
    for i, k in enumerate(ks): kills.append((f"KF{i + 1}{x}", k))
say("")
for k, v in kills: say(f"{k}: {'KILLED' if v else 'not killed'}")
say(f"[{time.time() - T0:.0f} s]")
open(os.path.join(HERE, "run5.txt"), "w").write("\n".join(out) + "\n")
