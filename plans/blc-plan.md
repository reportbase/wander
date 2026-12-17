

- **Run 10's prediction, run 9's route frozen and run blind** (written 17 Dec 2026 after run 9 and before any star of
  its cones was fetched; Tom: "Write the blind run plan and run it"). Run 9's route (`route9` in `runs/blc/blc9.py`)
  taken unchanged, by its text, on six clusters no run has seen.
  - **The clusters, by a rule set before looking at any star.** From Hunt & Reffert's cluster table (the rows with ϖ >
    2 mas, sha256 fbed5df8…, as run 7's): open clusters (type o) with N ≥ 150, |b| ≥ 5°, 2 < ϖ < 5 mas (cones under
    3.4°, fetched in hours, not days), not among the nineteen; the six richest. Sixty-seven rows qualify. Cones as
    before, 5° × ϖ_HR/7.361, G < 18, each strip checked against the archive's count and kept as it comes
    (`runs/blc/fetch10.py`, fetch7's).

  | Cluster | Centre (RA, Dec) | b | Radius | HR mean (μα*, μδ) | HR ϖ | 4.74·|μ|/ϖ | HR N |
  | --- | --- | --- | --- | --- | --- | --- | --- |
  | NGC 1039 (M34) | 40.548°, +42.722° | −15.6° | 1.36° | (+0.652, −5.791) | 2.003 | 13.80 km/s | 1,095 |
  | Alessi 34 | 120.062°, −50.655° | −10.7° | 1.39° | (−5.010, +5.743) | 2.045 | 17.62 km/s | 857 |
  | BH 164 | 222.323°, −66.392° | −6.2° | 1.61° | (−7.437, −10.696) | 2.375 | 26.08 km/s | 819 |
  | IC 4756 | 279.627°, +5.437° | +5.3° | 1.43° | (+1.284, −4.968) | 2.108 | 11.53 km/s | 718 |
  | Mamajek 4 | 276.371°, −50.637° | −16.8° | 1.51° | (+3.659, −21.670) | 2.219 | 47.13 km/s | 655 |
  | NGC 2451B | 116.176°, −37.942° | −6.8° | 1.82° | (−9.400, +4.744) | 2.676 | 18.61 km/s | 615 |

  - **I1 to I4**, for each: as H1 to H4 (the kept fine bearing slot within one of HR's; recovery of HR members above
    probability 0.5 at least 90%; purity against HR at least 90%; the median 4.74·|μ|/ϖ of the selected with ϖ/σ_ϖ >
    10 within 1 km/s of the reference).
  - **Kills:** KI1x to KI4x, x = t (NGC 1039), u (Alessi 34), v (BH 164), w (IC 4756), x (Mamajek 4), y (NGC 2451B):
    24 in all.
  - **Prediction: none of the 24 killed.** Each is rich (615 to 1,095 members), off the plane, and moves at 5.1 to 22
    mas/yr; run 9 found every cluster whose first read kept its own cell, at 92.7% recovery or more, but M67. None of
    the six is slow as Collinder 69 or NGC 1980, or shares its cone with a group at its distance as run 9's losses
    did, so far as the table shows: NGC 2451A lies in NGC 2451B's cone but at twice its parallax, outside the parallax
    bound.
  - **Expected strains, written before (not kills).** NGC 1039 is the richest of all twenty-five: as M67, it may be
    most of the inner stars at its distance, set d50 inside itself and cut its band narrow (KI2t). IC 4756 lies at b =
    +5.3° toward l = 36°, a dense field, and moves at 5.1 mas/yr, NGC 6633's neighbour on the sky (purity, KI3w).
    NGC 2451A, near and spread over B's cone, may take B's first read as B took A's (KI1y). Alessi 34 and BH 164 lie
    in the southern Milky Way's crowded fields at b = −10.7° and −6.2°.
  - **Reported:** as run 9's.
