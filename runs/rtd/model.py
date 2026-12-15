"""RTD model (steps ln 2 / 2^j: FIX j = 4; LOCK j = floor(log2(1 + flips)); GEAR j from 4, one more on a flip, one
fewer after three repeats, within 0 to 6): the beam levelled by three step rules, against full memory, on the exact law (half-Cauchy slopes).

Written with the plan, before any data are read. Every number the plan predicts for the data comes from here or from
the closed forms in the plan. The rules work in e = ln H - ln(V* m), the pivot's error in the log of the scale; the
data script holds the same moves as a counter and a table of multipliers (no transcendental call a cycle).
"""
import numpy as np, time, os, bisect
T0 = time.time(); OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)
rng = np.random.default_rng(20261215)
def ys(shape):  # ln of half-Cauchy slopes: the hyperbolic secant law, median 0
    return np.log(np.abs(np.tan(np.pi * (rng.random(shape) - 0.5))))

LN10 = np.log(10.0); SIG = 0.2; L2 = np.log(2.0)  # steps are ln 2 / 2^j: multipliers 2^(2^-j)
def run_rules(Y, e0, record=(), jumps=None):
    """Y: (B, n). e0: (B,). Returns dict rule -> (e at record points, first decide time, e trajectory if jumps)."""
    B, n = Y.shape
    st = {}
    for r in ("FIX", "LOCK", "GEAR"):
        st[r] = dict(e=e0.copy(), d=np.full(B, {"FIX": L2 / 16, "LOCK": L2, "GEAR": L2 / 16}[r]), prev=np.zeros(B, bool),
                     flips=np.zeros(B), rep=np.zeros(B), dec=np.full(B, -1), rec={}, traj=None)
        if jumps is not None: st[r]["traj"] = np.empty((B, n))
    for i in range(n):
        y = Y[:, i]
        for r, s in st.items():
            e = s["e"]
            if jumps is not None: e += jumps[i]  # the scale jumps: the pivot's error jumps with it
            bit = y > e                         # which side of level the paint fell
            if i > 0:
                flip = bit != s["prev"]
                if r == "LOCK":
                    s["flips"] += flip
                    s["d"] = L2 * 2.0 ** -np.floor(np.log2(1 + s["flips"]))
                elif r == "GEAR":
                    s["rep"] = np.where(flip, 0, s["rep"] + 1)
                    s["d"] = np.where(flip, np.maximum(s["d"] / 2, L2 / 64), s["d"])
                    grow = (~flip) & (s["rep"] >= 3)
                    s["d"] = np.where(grow, np.minimum(s["d"] * 2, L2), s["d"]); s["rep"] = np.where(grow, 0, s["rep"])
            s["prev"] = bit
            e += np.where(bit, s["d"], -s["d"])
            s["e"] = e
            new = (s["dec"] < 0) & (np.abs(e) < SIG); s["dec"][new] = i + 1
            if (i + 1) in record: s["rec"][i + 1] = e.copy()
            if jumps is not None: s["traj"][:, i] = e
    return st

def med_track(Y, record):
    """full memory: the running median of every reading so far, and its first decide time"""
    B, n = Y.shape; rec = {k: np.median(Y[:, :k], axis=1) for k in record}
    dec = np.full(B, -1)
    for b in range(B):
        srt = []
        for i in range(min(n, 400)):
            bisect.insort(srt, Y[b, i]); k = len(srt)
            m = srt[k // 2] if k % 2 else 0.5 * (srt[k // 2 - 1] + srt[k // 2])
            if abs(m) < SIG: dec[b] = i + 1; break
    return rec, dec

# ---------- P1: stationary, a cold start five decades off
say("RTD model: the half-Cauchy law (ln s the hyperbolic secant law), seed 20261215")
B, n = 2000, 10000
Y = ys((B, n)); e0 = np.where(np.arange(B) % 2, 1, -1) * 5 * LN10
st = run_rules(Y, e0, record=(100, 1000, 10000))
mrec, mdec = med_track(Y, (100, 1000, 10000))
lm = {k: Y[:, :k].mean(axis=1) for k in (100, 1000, 10000)}
say(f"\nP1: {B} blocks of {n}, start 5 decades off (alternating sign); RMS of e at n; first n with |e| < {SIG}")
say("  closed forms: median (pi/2)/sqrt(n) = " + ", ".join(f"{np.pi / 2 / np.sqrt(k):.4f}" for k in (100, 1000, 10000))
    + f"; FIX steady sqrt(pi*delta/4), delta = ln2/16: {np.sqrt(np.pi * L2 / 16 / 4):.4f}")
rms = lambda a: float(np.sqrt(np.mean(a ** 2)))
for name, rec in [("MEDIAN", mrec), ("LOGMEAN", lm)] + [(r, st[r]["rec"]) for r in ("FIX", "LOCK", "GEAR")]:
    dec = mdec if name == "MEDIAN" else (np.ones(B, int) if name == "LOGMEAN" else st[name]["dec"])
    dstr = "" if name == "LOGMEAN" else (f"; decide median {np.median(dec[dec > 0]):.0f}, 90% {np.percentile(dec[dec > 0], 90):.0f}"
                                         f", never {np.sum(dec < 0)}")
    say(f"  {name:8s} RMS at 100, 1000, 10000: " + ", ".join(f"{rms(rec[k]):.4f}" for k in (100, 1000, 10000)) + dstr)
for k in (1000, 10000):
    say(f"  ratio to MEDIAN at n = {k}: " + ", ".join(f"{r} {rms(st[r]['rec'][k]) / rms(mrec[k]):.3f}" for r in ("FIX", "LOCK", "GEAR"))
        + f", LOGMEAN {rms(lm[k]) / rms(mrec[k]):.3f}")
say("  (an RMS over B blocks carries a relative sampling sd of about 1/sqrt(2B): 0.049 at B = 208, 0.092 at B = 59)")

# ---------- P2: jumps, as BTL's track 2
say("\nP2: jumps of [+1, -1, +5, -5, +10, -10] decades x 6, 3000 cycles apart after 3000 to settle; 111000 cycles; 40 streams")
sizes = [1, -1, 5, -5, 10, -10] * 6; N2 = 3000 * (len(sizes) + 1); R = 40
J = np.zeros(N2); 
for j, d in enumerate(sizes): J[3000 * (j + 1)] = d * LN10
Y2 = ys((R, N2)); st2 = run_rules(Y2, np.zeros(R), jumps=J)
def recov(tr):
    out = {1: [], 5: [], 10: []}; steady = []
    for j, d in enumerate(sizes):
        a = 3000 * (j + 1); seg = np.abs(tr[:, a:a + 3000])
        for row in seg:
            hit = np.nonzero(row < SIG)[0]; out[abs(d)].append(hit[0] + 1 if len(hit) else 99999)
        steady.append(tr[:, a + 1000:a + 3000])
    return out, rms(np.concatenate(steady, axis=1))
for r in ("FIX", "LOCK", "GEAR"):
    out, sr = recov(st2[r]["traj"])
    q = {k: np.array(v) for k, v in out.items()}
    say(f"  {r:5s} steady RMS {sr:.4f}; recovery median (5-95%) at 1, 5, 10 decades: " +
        "; ".join(f"{np.median(q[k]):.0f} ({np.percentile(q[k], 5):.0f}-{np.percentile(q[k], 95):.0f})"
                  + (f" [{np.mean(q[k] == 99999):.0%} none]" if np.any(q[k] == 99999) else "") for k in (1, 5, 10)))
# full memory after a jump: the median of everything so far needs half its readings after the jump
say("  MEDIAN (all history): after a jump at cycle a it needs about a more cycles; none within 3000 after the first jump")
# ---------- bands at the data's own sizes: 40 replicate sets of B blocks (P1) and the 40 streams' medians over 12 jumps (P2)
say("\nBands for the data (1st to 99th percentile over 40 replicates)")
for name, Bd in (("LIGO", 208), ("KiDS", 59)):
    rat = {r: [] for r in ("LOCK", "GEAR", "FIX")}; fixs = []; dec = {r: [] for r in ("LOCK", "GEAR", "FIX")}; mr = []
    for rep in range(40):
        Yb = ys((Bd, 10000)); e0b = np.where(np.arange(Bd) % 2, 1, -1) * 5 * LN10
        sb = run_rules(Yb, e0b, record=(1000, 10000)); m10 = np.median(Yb, axis=1); m1 = np.median(Yb[:, :1000], axis=1)
        mr.append(rms(m10) / (np.pi / 2 / 100))
        for r in rat:
            rat[r].append(rms(sb[r]["rec"][10000]) / rms(m10)); dec[r].append(np.median(sb[r]["dec"]))
        fixs.append(rms(sb["FIX"]["rec"][10000]))
    q = lambda v: f"{np.percentile(v, 1):.3f}-{np.percentile(v, 99):.3f}"
    say(f"  {name} (B = {Bd}): MEDIAN RMS at 10000 over (pi/2)/100: {q(mr)}; ratio to MEDIAN at 10000: "
        + ", ".join(f"{r} {q(v)}" for r, v in rat.items()) + "; median decide time: "
        + ", ".join(f"{r} {np.percentile(v, 1):.0f}-{np.percentile(v, 99):.0f}" for r, v in dec.items()))
for r in ("FIX", "GEAR"):
    tr = st2[r]["traj"]; meds = {1: [], 5: [], 10: []}
    for s_ in range(R):
        out, _ = recov(tr[s_:s_ + 1]); [meds[k].append(np.median(out[k])) for k in meds]
    say(f"  P2 {r}: median over 12 jumps, 1st-99th over 40 streams, at 1, 5, 10 decades: "
        + "; ".join(f"{np.percentile(meds[k], 1):.0f}-{np.percentile(meds[k], 99):.0f}" for k in (1, 5, 10)))
say(f"\n[{time.time() - T0:.0f} s]")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "model.txt"), "w").write("\n".join(OUT) + "\n")
