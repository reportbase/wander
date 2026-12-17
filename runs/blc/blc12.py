"""BLC run 12 (plans/blc-plan.md, "Run 12's prediction", committed before this script was run and before its new cones
were fetched): run 11's route with one step changed, the background the band's edge is read against, now the field's
shape read from the sidebands in parallax (the slots 3 to 5 from the kept one) and scaled to the bound's own outer
rings, made from route11's text by asserted replacements; part A on the thirty-one clusters of runs 2 to 11, part B
blind on six no run had seen.
Run from the repository's root:  python3 runs/blc/blc12.py"""
import os, math, time, hashlib, ast
import numpy as np
import pandas
HERE = os.path.dirname(os.path.abspath(__file__)); C = os.environ.get("BLC_CACHE", "/tmp/blc-cache")
CP = os.environ.get("PLM_CACHE", "/tmp/plm-cache")
ns = {}
src = open(os.path.join(HERE, "blc2.py")).read(); mod = ast.parse(src)
keep = [n for n in mod.body if isinstance(n, (ast.Import, ast.ImportFrom, ast.FunctionDef))
        or (isinstance(n, ast.Assign) and any(getattr(t, "id", "") in ("INF", "ROOTS", "NB", "K") for t in n.targets))
        or (isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Tuple))]
exec(compile(ast.Module(body=keep, type_ignores=[]), "blc2.py", "exec"), ns)
SRC5 = open(os.path.join(HERE, "blc5.py")).read(); mod5 = ast.parse(SRC5)
keep5 = [n for n in mod5.body if isinstance(n, ast.FunctionDef) and n.name == "pcontrast"]
assert len(keep5) == 1
exec(compile(ast.Module(body=keep5, type_ignores=[]), "blc5.py", "exec"), ns)
pcontrast, bearing_slot, address = ns["pcontrast"], ns["bearing_slot"], ns["address"]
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
SHA6 = {"ngc2682-gaia.csv": "76eb39e8f4f75e3fb120e2052fb76e7428d8325250fe478218814e54b6b559bb",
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
SHA7 = {"col69-gaia.csv": "9c0e1930df7a81d39906504e87cdfa1a7595a97743a9f48efea6266baae436d8",
        "col69-hr.tsv": "27734fafc88d6cf4019a5ccd8647307145d0c3d902de7ec65d126a3d0c7281ea",
        "ngc1662-gaia.csv": "aba2f8b79c90d2f563da64503fed3c64a6b0d5236599ec83146273fc992e7f8e",
        "ngc1662-hr.tsv": "a46275b8bcc27143a571ac58ab293e0d4997e7b6e716cf5049841c73c3ced493",
        "ngc1980-gaia.csv": "faccc8abe707e1e7cf8f6862fc049d3315711d3a7bd5fb225217864cb1b5778c",
        "ngc1980-hr.tsv": "4e7428fbb463dbf72d2eb81b8dbc904b8d2a1097634c3c314d71c259953d2938",
        "ngc2451a-gaia.csv": "c295ff9e37df284a3a277695adeae9d9ddbbadaa7c3f687fc0506ecab4f5525e",
        "ngc2451a-hr.tsv": "3ea29f1704838843a50a2384efcda68bcd259ad60abd5700cfcb2657f6bcb42b",
        "hsc2907-gaia.csv": "b5a58313bfa0ba364f8ecfe7c446823b25398b6d2ad864da4891c047cda25f75",
        "hsc2907-hr.tsv": "a886c7ad45c42f3a62ab2243ecdf096269cb6870be21fa5d5fe14c1256b4c955",
        "hsc2636-gaia.csv": "0f1472231de15ff35142e2ea61efd485929ac5739f2a75182f24b03c250618de",
        "hsc2636-hr.tsv": "d11a710980b2700d612123990e3db765f34f5ef5668967e8f8322491f248da44"}   # runs/blc/fetch7.py's printed sums, each strip checked against the server's count
for f, h in list(SHA.items()) + [(f"{C}/{k}", v) for k, v in list(SHA6.items()) + list(SHA7.items())]:
    assert hashlib.sha256(open(f, "rb").read()).hexdigest() == h, f
RING3 = [(a, b, c) for a in range(-2, 3) for b in range(-2, 3) for c in range(-2, 3) if max(abs(a), abs(b), abs(c)) == 2]
assert len(RING3) == 98
def contrast3(wc):
    """Run 4's contrast in three parts: n a cell's count, m the median of the 98 cells on the border of the 5 x 5 x 5 block
    about it (bearings wrap; speed and parallax slots past 0 and 63 left out), the score (n - m)/sqrt(n + m)."""
    n = wc.reshape(128, 64, 64).astype(np.float32); st = np.empty((98,) + n.shape, dtype=np.float32)
    for i, (db, ds, dp) in enumerate(RING3):
        r = np.roll(n, -db, axis=0); sh = np.full_like(r, np.nan)
        s1 = slice(max(0, -ds), 64 - max(0, ds)); s0 = slice(max(0, ds), 64 - max(0, -ds))
        p1 = slice(max(0, -dp), 64 - max(0, dp)); p0 = slice(max(0, dp), 64 - max(0, -dp))
        sh[:, s1, p1] = r[:, s0, p0]; st[i] = sh
    m = np.nanmedian(st, axis=0); del st
    load = n + m
    sc = np.where(load > 0, (n - m) / np.sqrt(np.where(load > 0, load, 1)), -np.inf)
    return n.ravel(), m.ravel(), sc.ravel()
SRC9_ROUTE = "def route9(" + open(__file__).read().split("\ndef route9(", 1)[1].split("\nassert SRC9_ROUTE", 1)[0]
def route9(X, Y, plx, inr):
    B = bearing_slot(X, Y); q = X * X + Y * Y; pos0 = plx > 0                     # the first read: motion and distance at once,
    rd = pos0 & inr                                                               # over the stars within R/2 of the cone's centre
    q0 = np.median(q[rd]); w0 = np.median(plx[rd])
    S6 = address(q / q0, 6); P6 = np.full(len(X), -1, dtype=np.int64); P6[pos0] = address(plx[pos0] / w0, 6)
    word = ((B >> 1) * 64 + S6) * 64 + P6
    wc = np.bincount(word[rd], minlength=128 * 64 * 64); n, m, sc = contrast3(wc); w = int(np.argmax(sc))
    incell = rd & (word == w); p6 = w % 64
    p6 = w % 64; inp = pos0 & (np.abs(P6 - p6) <= 2)                              # run 8's parallax bound
    xc, yc = np.median(X[incell]), np.median(Y[incell])                           # the motion's pivot
    d2 = (X - xc) ** 2 + (Y - yc) ** 2
    d50sq = np.median(d2[rd])                                                     # d50 squared, over run 8's read
    ring = rd & inp & (d2 < d50sq)
    J8 = np.floor(256 * d2[ring] / d50sq).astype(np.int64)
    rn = np.bincount(J8, minlength=256)[:256].astype(float); F = float(np.median(rn[64:256]))
    rs = np.where(rn + F > 0, (rn - F) / np.sqrt(np.where(rn + F > 0, rn + F, 1)), -np.inf)
    J = 0
    while J < 256 and rs[J] >= 2: J += 1
    J = max(J, 1); D2 = d50sq * J / 256
    ind = d2 < D2
    cand = pos0 & inp & ind; sel3 = cand
    pos = sel3 & (plx > 0); pm = np.median(plx[pos])                              # the parallax's read, a contrast
    PA = np.full(len(X), -1, dtype=np.int64); PA[pos] = address((plx / pm)[pos], 7)
    pn, pmm, psc = pcontrast(PA[pos]); ps = int(np.argmax(psc))
    pt = np.median(plx[pos & (np.abs(PA - ps) <= 1)])
    PS = np.full(len(X), -1, dtype=np.int64); PS[pos] = address((plx / pt)[pos], 7)
    sel = pos & (PS >= 59) & (PS <= 68)
    mode = int(np.argmax(np.bincount(B[incell], minlength=256)))
    return dict(B=B, word=word, pos0=pos0, rd=rd, q0=q0, w0=w0, wc=wc, n=n, m=m, sc=sc, w=w, mode=mode, inp=inp, cand=cand,
                xc=xc, yc=yc, d50=math.sqrt(d50sq), F=F, rn=rn, rs=rs, J=J, D=math.sqrt(D2), ind=ind,
                sel3=sel3, pm=pm, pn=pn, pmm=pmm, psc=psc, ps=ps, pt=pt, sel=sel)
assert SRC9_ROUTE in open(os.path.join(HERE, "blc9.py")).read(), "route9 is not blc9.py's, word for word"
# Run 11's one change, made on route9's text so that nothing else can differ.
F_OLD = "rn = np.bincount(J8, minlength=256)[:256].astype(float); F = float(np.median(rn[64:256]))"
F_NEW = "rn = np.bincount(J8, minlength=256)[:256].astype(float); F = float(rn[64:256].mean())       # a mean, not a median"
J_OLD = """    J = 0
    while J < 256 and rs[J] >= 2: J += 1
    J = max(J, 1); D2 = d50sq * J / 256
"""
J_NEW = """    Cj = np.cumsum(rn); Bj = F * np.arange(1, 257)                                # the rings taken together
    Z = np.where(Cj + Bj > 0, (Cj - Bj) / np.sqrt(np.where(Cj + Bj > 0, Cj + Bj, 1)), -np.inf)
    J = 1 + int(np.argmax(Z)); D2 = d50sq * J / 256
"""
SRC11 = SRC9_ROUTE
for a, b in [(F_OLD, F_NEW), (J_OLD, J_NEW), ("def route9(", "def route11("), ("rs=rs, J=J,", "rs=rs, Z=Z, J=J,")]:
    assert SRC11.count(a) == 1, a; SRC11 = SRC11.replace(a, b)
exec(SRC11, globals())
# Run 12's one change, made on route11's text.
B_OLD = "    Cj = np.cumsum(rn); Bj = F * np.arange(1, 257)                                # the rings taken together\n"
B_NEW = """    sbm = rd & pos0 & (np.abs(P6 - p6) >= 3) & (np.abs(P6 - p6) <= 5) & (d2 < d50sq)   # the sidebands in parallax
    sb = np.bincount(np.floor(256 * d2[sbm] / d50sq).astype(np.int64), minlength=256)[:256].astype(float)
    sbo = sb[64:256].sum(); s = float(rn[64:256].sum() / sbo) if sbo > 0 else float("nan")
    Cj = np.cumsum(rn); Bj = s * np.cumsum(sb) if sbo > 0 else F * np.arange(1, 257)   # the field with its own shape
"""
SRC12 = SRC11
for a, b in [(B_OLD, B_NEW), ("def route11(", "def route12("), ("rs=rs, Z=Z, J=J,", "rs=rs, Z=Z, sb=sb, s=s, Bj=Bj, J=J,")]:
    assert SRC12.count(a) == 1, a; SRC12 = SRC12.replace(a, b)
exec(SRC12, globals())
TAIL = """    qm = np.median(q[cand])                                                       # the speed's step, as run 2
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
"""
assert TAIL in SRC5 and """    pos = sel3 & (plx > 0); pm = np.median(plx[pos])                              # the parallax's read, a contrast
    PA = np.full(len(X), -1, dtype=np.int64); PA[pos] = address((plx / pm)[pos], 7)
    pn, pmm, psc = pcontrast(PA[pos]); ps = int(np.argmax(psc))
    pt = np.median(plx[pos & (np.abs(PA - ps) <= 1)])
    PS = np.full(len(X), -1, dtype=np.int64); PS[pos] = address((plx / pt)[pos], 7)
    sel = pos & (PS >= 59) & (PS <= 68)
""" in TAIL and """    pos = sel3 & (plx > 0); pm = np.median(plx[pos])                              # the parallax's read, a contrast
    PA = np.full(len(X), -1, dtype=np.int64); PA[pos] = address((plx / pm)[pos], 7)
    pn, pmm, psc = pcontrast(PA[pos]); ps = int(np.argmax(psc))
    pt = np.median(plx[pos & (np.abs(PA - ps) <= 1)])
    PS = np.full(len(X), -1, dtype=np.int64); PS[pos] = address((plx / pt)[pos], 7)
    sel = pos & (PS >= 59) & (PS <= 68)
""" in open(__file__).read(), "run 5's route from the speed's step on is not word for word"
CL5 = [("Pleiades (Melotte 22)", "p", f"{CP}/gaia.csv", f"{CP}/hr23.tsv", (19.95516294, -45.45667271), 7.37826421),
      ("Praesepe (NGC 2632)", "r", f"{C}/praesepe-gaia.csv", f"{C}/praesepe-hr.tsv", (-35.94345088, -12.90300685), 5.40414334),
      ("alpha Persei (Melotte 20)", "s", f"{C}/aper-gaia.csv", f"{C}/aper-hr.tsv", (22.91817838, -25.46256265), 5.74094086),
      ("IC 2602", "a", f"{C}/ic2602-gaia.csv", f"{C}/ic2602-hr.tsv", (-17.77501877, 10.66920596), 6.60033095),
      ("IC 2391", "b", f"{C}/ic2391-gaia.csv", f"{C}/ic2391-hr.tsv", (-24.79695243, 23.26721701), 6.62159912),
      ("NGC 2516", "c", f"{C}/ngc2516-gaia.csv", f"{C}/ngc2516-hr.tsv", (-4.63356801, 11.22568623), 2.42715498),
      ("Coma Berenices (Melotte 111)", "d", f"{C}/com-gaia.csv", f"{C}/com-hr.tsv", (-12.15455037, -8.85532637), 11.70934406)]
CL6 = [("Blanco 1", "e", f"{C}/blanco1-gaia.csv", f"{C}/blanco1-hr.tsv", (18.72451366, 2.59262019), 4.23183644),
      ("NGC 2547", "f", f"{C}/ngc2547-gaia.csv", f"{C}/ngc2547-hr.tsv", (-8.5678008, 4.33055581), 2.5742846),
      ("NGC 3532", "g", f"{C}/ngc3532-gaia.csv", f"{C}/ngc3532-hr.tsv", (-10.40235076, 5.22862058), 2.08752327),
      ("NGC 2682 (M67)", "h", f"{C}/ngc2682-gaia.csv", f"{C}/ngc2682-hr.tsv", (-10.96518353, -2.90571303), 1.15008072),
      ("Ruprecht 147", "i", f"{C}/rup147-gaia.csv", f"{C}/rup147-hr.tsv", (-0.94930232, -26.67227184), 3.2751896),
      ("NGC 6633", "j", f"{C}/ngc6633-gaia.csv", f"{C}/ngc6633-hr.tsv", (1.20413826, -1.80368368), 2.54040049)]
CL7 = [("Collinder 69", "k", f"{C}/col69-gaia.csv", f"{C}/col69-hr.tsv", (1.21490066, -2.04664903), 2.50390348),
       ("NGC 1662", "l", f"{C}/ngc1662-gaia.csv", f"{C}/ngc1662-hr.tsv", (-1.15382687, -1.96639902), 2.43859678),
       ("NGC 1980", "m", f"{C}/ngc1980-gaia.csv", f"{C}/ngc1980-hr.tsv", (1.26450975, 0.47226794), 2.6002264),
       ("NGC 2451A", "n", f"{C}/ngc2451a-gaia.csv", f"{C}/ngc2451a-hr.tsv", (-20.98716191, 15.3272144), 5.19569848),
       ("HSC 2907", "o", f"{C}/hsc2907-gaia.csv", f"{C}/hsc2907-hr.tsv", (-10.67860848, -21.7019599), 6.36135156),
       ("HSC 2636", "q", f"{C}/hsc2636-gaia.csv", f"{C}/hsc2636-hr.tsv", (-25.97193444, -19.41158296), 7.47197612)]
# Each cone's centre and radius as fetched (runs/plm/fetch.py; runs/blc/fetch.py, fetch3.py, fetch6.py, fetch7.py).
CEN = {"gaia": (56.871, 24.105, 5.0)}
for f in ["fetch.py", "fetch3.py", "fetch6.py", "fetch7.py", "fetch10.py", "fetch11.py", "fetch12.py"]:
    for k, a, d, w in __import__("re").findall(r'"(\w+)": \("[^"]+", ([-\d.]+), ([-\d.]+), 5 \* ([\d.]+) / 7.361\)',
                                                open(os.path.join(HERE, f)).read()):
        CEN[k] = (float(a), float(d), 5 * float(w) / 7.361)
assert len(CEN) == 37, len(CEN)
def unit(ra, de):
    a, d = np.radians(ra), np.radians(de); return np.stack([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)], 1)
SHA10 = {"ngc1039-gaia.csv": "90fcf8ac2f1b3004bc7263760f8da13cad41be608482b7f633ec1afc844beff3",
         "ngc1039-hr.tsv": "99f0ad8496197cc0a7db59260a2e73e7b3b35de30b2f4ff442136eba8e4916f7",
         "alessi34-gaia.csv": "1879dcac57bdeb77a33d4341ca0fd1fab423bb8aa1a0076112e5eff765fe6537",
         "alessi34-hr.tsv": "ae56b913833fdcbf6bde93e199a8b78453c09fdea81f6c6b5d6dd29d0191d004",
         "bh164-gaia.csv": "c7975c89cb843c4db64d0e6e86930b9e1abe874210f42b0ec57b376abcbc1900",
         "bh164-hr.tsv": "55ae5da43f4f52164c9ef2859af0d2490d2c07ea30a2046417e80683481d748b",
         "ic4756-gaia.csv": "799241e43d85bbf71b8863659b4898b69d9aa76d5cf8c00018ebb7f433200260",
         "ic4756-hr.tsv": "1dbd301e8d8db01a421626507f72f1996b5eb408d2acb671d5d700fe3f8781ed",
         "mamajek4-gaia.csv": "9934caece42f22c0be3962da762aa8da178783b40be144c01e459bf67ecf22f6",
         "mamajek4-hr.tsv": "e51bb28437cb3aa6d47b046a76af5d1728ce68e873638b3f47ac2e96865c54af",
         "ngc2451b-gaia.csv": "66f4b2762b52a05c5805fb7b63977599cacd46178aeb717d1b09a9ad9c815d0f",
         "ngc2451b-hr.tsv": "91e1d2cf9020a285b056a97abe4df8f7cd57ccd80e1b96eaa27c33ecc73aefd2"}   # runs/blc/fetch10.py's printed sums, each strip checked against the server's count and each member list
# against the cluster table's N
for f, h in SHA10.items():
    assert hashlib.sha256(open(f"{C}/{f}", "rb").read()).hexdigest() == h, f
CL10 = [("NGC 1039 (M34)", "t", f"{C}/ngc1039-gaia.csv", f"{C}/ngc1039-hr.tsv", (0.65212726, -5.79089943), 2.00346796),
        ("Alessi 34", "u", f"{C}/alessi34-gaia.csv", f"{C}/alessi34-hr.tsv", (-5.00965612, 5.74321484), 2.04510092),
        ("BH 164", "v", f"{C}/bh164-gaia.csv", f"{C}/bh164-hr.tsv", (-7.43669046, -10.69606153), 2.37487907),
        ("IC 4756", "w", f"{C}/ic4756-gaia.csv", f"{C}/ic4756-hr.tsv", (1.28434803, -4.96816324), 2.1075134),
        ("Mamajek 4", "x", f"{C}/mamajek4-gaia.csv", f"{C}/mamajek4-hr.tsv", (3.65935229, -21.66951799), 2.21879027),
        ("NGC 2451B", "y", f"{C}/ngc2451b-gaia.csv", f"{C}/ngc2451b-hr.tsv", (-9.40029622, 4.74440955), 2.67578508)]
SHA11 = {"upk545-gaia.csv": "aaf376e47fa1b87e9b2624b831ff764dbbfa70bd0688b3270adb41c080888b54",
         "upk545-hr.tsv": "65081bbd744ee9f8dabd1ba177aa73a57052aca5a65f83fb12f94d6356e23e38",
         "gulliver9-gaia.csv": "7a2ff4348379f3c1e6439953bc468da511b7cdced92fe59a31d32f0fa9ce89ae",
         "gulliver9-hr.tsv": "fbd0d123ba17dc9ad36eea92b874c7a3a6532d53ce456e7ff0223d21378e924f",
         "ngc752-gaia.csv": "03586b72342b6f6fc1d7cbcaf82650341f1763cae8ebb721670e5ce0e2dd9cb6",
         "ngc752-hr.tsv": "0ab3c1fd934c8dacb9427c3e58d2ecfb027ab4bcf988ddc84743d81c1f4e5721",
         "lisc3534-gaia.csv": "3245ca9fae1d4fa636ba888a5fdd8675b1298ee5dee8e4c018fdad51e8936b95",
         "lisc3534-hr.tsv": "b03cfb24a06b524ee83be26278a6f891bea4da3620aedb7606842e31cea68f05",
         "fof2383-gaia.csv": "814a9ac8a1c034e993f2ef315d5cd1df5042f6d5b4891fa32bb5b5e1b4556b99",
         "fof2383-hr.tsv": "ebdaf25eb24e6e8d398f4b466297e5bf800c89105c7ee36ca772e3247470971c",
         "oc0470-gaia.csv": "d48e141416ee9e87b84a30e3aa762581fae8eebd34a47c64889187f1e76f8549",
         "oc0470-hr.tsv": "fadbf701a4d7c802a98cdd57658910386965e52cb14ddbf9bf187552b7881732"}   # runs/blc/fetch11.py's printed sums, each strip checked against the server's count and each
# member list against the cluster table's N
for f, h in SHA11.items():
    assert hashlib.sha256(open(f"{C}/{f}", "rb").read()).hexdigest() == h, f
CL11 = [("UPK 545", "A", f"{C}/upk545-gaia.csv", f"{C}/upk545-hr.tsv", (-8.41735262, 2.53057003), 2.95321026),
        ("Gulliver 9", "B", f"{C}/gulliver9-gaia.csv", f"{C}/gulliver9-hr.tsv", (-5.93143837, 6.93488354), 2.00009972),
        ("NGC 752", "C", f"{C}/ngc752-gaia.csv", f"{C}/ngc752-hr.tsv", (9.77175064, -11.82399053), 2.26929797),
        ("LISC 3534", "D", f"{C}/lisc3534-gaia.csv", f"{C}/lisc3534-hr.tsv", (7.36805554, -3.08160515), 2.18873386),
        ("FoF 2383", "E", f"{C}/fof2383-gaia.csv", f"{C}/fof2383-hr.tsv", (-5.36977486, 5.04856008), 2.69210135),
        ("OC 0470", "F", f"{C}/oc0470-gaia.csv", f"{C}/oc0470-hr.tsv", (-4.68403055, 8.97455095), 2.54001531)]
SHA12 = {"oc0450-gaia.csv": "822f333eeab34539786783af84c79720c425de1c448bdcf1699c56e6630687ff",
         "oc0450-hr.tsv": "dfd1f21edbad67f910e69dc63ca910d8a3fd85d33e3e1cfedc772ddf211eeaf1",
         "cwnu1044-gaia.csv": "143f502efd5351bdfd08e48131906d1f6b70e06b12ef63377989bcc7eca4c539",
         "cwnu1044-hr.tsv": "60295cb73afd58374bd9f54b08ce6ca4800edee05804dc4381e2485aaeabde4e",
         "alessi24-gaia.csv": "58682e4038feff21fff72cff05c33db49a907fb0b2b0977c3c6fc2789a1f8787",
         "alessi24-hr.tsv": "b5aadcc760037fd4afb6cbc0bea013a55021a8f32d147157f6661d9146ffc537",
         "pozzo1-gaia.csv": "93779f0d0473b845461a6fb2033181176bacfb6e2b9b061402ea50bea0b3066e",
         "pozzo1-hr.tsv": "af114c9a4f28d23d6f14ca7e1ddf1009a4cebfd039db7b2aa3d3bc779b8d9403",
         "teutsch35-gaia.csv": "018aa183a46be85aa4d08124ff372a50bfbffb980ce82434867a2d3447df31ab",
         "teutsch35-hr.tsv": "a205d623884ae2d02ebd0c906a456f5499a1943bdd6f8bbdf2dfaf3bec89db63",
         "cwnu1024-gaia.csv": "649192030b2d659f2fadc37ab117b9f5b229fb04764a828951d75e4a9c233972",
         "cwnu1024-hr.tsv": "dbb4a01fd44e7c18d3ae126b30f27daed7ce5011b180562cf481a01221824b57"}   # runs/blc/fetch12.py's printed sums, each strip checked against the server's count and each
# member list against the cluster table's N
for f, h in SHA12.items():
    assert hashlib.sha256(open(f"{C}/{f}", "rb").read()).hexdigest() == h, f
CL12 = [("OC 0450", "G", f"{C}/oc0450-gaia.csv", f"{C}/oc0450-hr.tsv", (-11.39780711, 4.65864242), 3.05137269),
        ("CWNU 1044", "H", f"{C}/cwnu1044-gaia.csv", f"{C}/cwnu1044-hr.tsv", (-11.64025674, 9.76139112), 2.70620318),
        ("Alessi 24", "I", f"{C}/alessi24-gaia.csv", f"{C}/alessi24-hr.tsv", (-0.42996834, -8.9625486), 2.04210128),
        ("Pozzo 1", "J", f"{C}/pozzo1-gaia.csv", f"{C}/pozzo1-hr.tsv", (-6.36393772, 9.43673891), 2.84671819),
        ("Teutsch 35", "K", f"{C}/teutsch35-gaia.csv", f"{C}/teutsch35-hr.tsv", (-0.62957767, -2.47729536), 2.00010824),
        ("CWNU 1024", "L", f"{C}/cwnu1024-gaia.csv", f"{C}/cwnu1024-hr.tsv", (-5.54541769, 6.01758178), 2.49549933)]
ONLY = os.environ.get("BLC12_ONLY")
CL = [c + ("A",) for c in CL5 + CL6 + CL7 + CL10 + CL11] + [c + ("B",) for c in CL12]
CL = [c for c in CL if not ONLY or c[1] in ONLY]
say("BLC run 12: run 11's route with the field's level read beside the cluster in parallax; part A the thirty-one seen, part B six blind (plans/blc-plan.md)")
kills = []
part = None
for name, x, gf, hf, (pa, pd), phr, pt_ in CL:
    if pt_ == "B" and not SHA12: raise SystemExit("run 12's cones are not checked in SHA12 yet")
    if pt_ != part: part = pt_; say(f"\n######## part {part}")
    g = pandas.read_csv(gf, usecols=["source_id", "ra", "dec", "parallax", "parallax_error", "pmra", "pmdec"])
    hr = {}
    for ln in open(hf):
        p = ln.split("\t")
        if len(p) >= 3 and p[0].strip().isdigit(): hr[int(p[0])] = float(p[1])
    g = g[g["pmra"].notna() & g["parallax"].notna()]
    sid = g["source_id"].to_numpy(np.int64); X, Y = g["pmra"].to_numpy(float), g["pmdec"].to_numpy(float)
    plx, eplx = g["parallax"].to_numpy(float), g["parallax_error"].to_numpy(float)
    hk = np.array(sorted(hr), dtype=np.int64); ishr = np.isin(sid, hk); prob = np.zeros(len(sid)); prob[ishr] = [hr[s] for s in sid[ishr]]; hr5 = ishr & (prob > 0.5)
    say(f"\n==== {name}\ndata: {len(g)} stars; HR members {len(hr)}, fetched {int(ishr.sum())} ({int(hr5.sum())} with probability > 0.5)")
    a0, d0, RC = CEN[os.path.basename(gf).split("-")[0].split(".")[0]]
    cosd = unit(g["ra"].to_numpy(float), g["dec"].to_numpy(float)) @ unit(np.array([a0]), np.array([d0]))[0]
    inr = cosd >= math.cos(math.radians(RC / 2))
    say(f"   reported: cone centre ({a0}, {d0}), radius {RC:.4f} deg; within R/2 {int(inr.sum())} stars, HR p > 0.5 {int((inr & hr5).sum())}")
    R = route12(X, Y, plx, inr); sel = R["sel"]; wc = R["wc"]; w = R["w"]; n, m, sc = R["n"], R["m"], R["sc"]; word = R["word"]
    hb = int(bearing_slot(np.array([pa]), np.array([pd]))[0]); q = X * X + Y * Y
    hrw = np.bincount(word[ishr & R["rd"]], minlength=128 * 64 * 64); hw = int(np.argmax(hrw))
    cs = lambda c: (int(c // 4096), int((c // 64) % 64), int(c % 64))
    top = np.argsort(sc)[::-1][:5]
    say(f"{'N' if pt_ == 'A' else 'O'}1 the kept cell {cs(w)} (bearing/2, speed, parallax), n {int(n[w])} ({int(hrw[w])} HR members), m {m[w]:g}, score {sc[w]:.2f};"
        f" its fine bearing slot {R['mode']}; HR's mean bearing {math.degrees(math.atan2(pd, pa)) % 360:.2f} deg in slot {hb};"
        f" HR's cell {cs(int(((hb >> 1) * 64 + address(np.array([(pa * pa + pd * pd) / R['q0']]), 6)[0]) * 64 + address(np.array([phr / R['w0']]), 6)[0]))}")
    wall = R["pos0"] & (word == w)
    say(f"   reported: the kept cell's word over the whole cone {int(wall.sum())} stars, within R/2 {int((wall & inr).sum())} ({(wall & inr).sum() / max(wall.sum(), 1):.2f})")
    say(f"   reported: five highest scores {[(cs(c), int(n[c]), float(m[c]), round(float(sc[c]), 2)) for c in top]}")
    say(f"   reported: HR members' own fullest cell {cs(hw)} holds {int(hrw[hw])} members among {int(wc[hw])} stars, m {m[hw]:g}, score {sc[hw]:.2f}")
    say(f"   reported: the motion's pivot ({R['xc']:.3f}, {R['yc']:.3f}) mas/yr (HR ({pa:.3f}, {pd:.3f})); d50 {R['d50']:.3f} mas/yr;"
        f" the field's level F {R['F']:g}; rings 0 to 7 {[int(v) for v in R['rn'][:8]]}, scores {[round(float(v), 2) for v in R['rs'][:8]]};"
        f" s {R['s']:.4g}, sidebands' rings 0 to 7 {[int(v) for v in R['sb'][:8]]}, B_J {float(R['Bj'][R['J'] - 1]):.1f}, C_J {int(np.cumsum(R['rn'])[R['J'] - 1])}, Z_J {float(R['Z'][R['J'] - 1]):.2f}, J {R['J']}, the band's radius D {R['D']:.3f} mas/yr")
    say(f"   reported: candidates {int(R['cand'].sum())} (HR {int((R['cand'] & ishr).sum())}; inside D {int(R['ind'].sum())}, HR"
        f" {int((R['ind'] & ishr).sum())}; in the parallax bound {int(R['inp'].sum())}, HR {int((R['inp'] & ishr).sum())})")
    pt5 = np.argsort(R['psc'])[::-1][:5]
    say(f"   reported: the parallax's median {R['pm']:.3f} mas; the slot kept {R['ps']}, n {int(R['pn'][R['ps']])}, m {R['pmm'][R['ps']]:g},"
        f" score {R['psc'][R['ps']]:.2f}; five highest {[(int(k), int(R['pn'][k]), float(R['pmm'][k]), round(float(R['psc'][k]), 2)) for k in pt5]};"
        f" the pivot at the parallax {R['pt']:.3f} mas (HR {phr:.3f}), kept {int(sel.sum())}")
    rec = int((sel & hr5).sum()) / max(int(hr5.sum()), 1); pur = int((sel & ishr).sum()) / max(int(sel.sum()), 1)
    say(f"{'N' if pt_ == 'A' else 'O'}2 recovery of HR members with probability > 0.5: {int((sel & hr5).sum())} of {int(hr5.sum())} ({100 * rec:.2f}%)")
    say(f"{'N' if pt_ == 'A' else 'O'}3 purity against HR, any probability: {int((sel & ishr).sum())} of {int(sel.sum())} ({100 * pur:.2f}%)")
    good = sel & (plx / eplx > 10) & (plx > 0); mu = np.hypot(X, Y)
    vt = np.median(4.74 * mu[good] / plx[good]) if good.any() else float("nan"); vref = 4.74 * math.hypot(pa, pd) / phr
    say(f"{'N' if pt_ == 'A' else 'O'}4 median 4.74|mu|/plx of {int(good.sum())} selected with parallax/error > 10: {vt:.2f} km/s (reference {vref:.2f})")
    miss = hr5 & ~sel; st = sel & ~ishr
    say(f"   reported: HR p > 0.5 missed {int(miss.sum())}: outside the parallax bound {int((miss & ~R['inp']).sum())}, inside it but outside D"
        f" {int((miss & R['inp'] & ~R['ind']).sum())}, at the parallax {int((miss & R['cand']).sum())}; selected non-members {int(st.sum())}")
    ks = [abs(((R['mode'] - hb + 128) % 256) - 128) > 1, rec < 0.90, pur < 0.90, not (abs(vt - vref) <= 1)]
    for i, k in enumerate(ks): kills.append((f"K{'N' if pt_ == 'A' else 'O'}{i + 1}{x}", k))
say("")
for k, v in kills: say(f"{k}: {'KILLED' if v else 'not killed'}")
say(f"[{time.time() - T0:.0f} s]")
if not ONLY: open(os.path.join(HERE, "run12.txt"), "w").write("\n".join(out) + "\n")
