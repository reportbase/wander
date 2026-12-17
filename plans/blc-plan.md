

- **Run 9's prediction, the motion band sized by the cluster's own spread** (written 17 Dec 2026 after run 8 and before
  any script for it was run; Tom: "Write the run 9 plan and run it"). Run 8's first read keeps the asked cluster's cell
  or the one beside it in 16 of 19 cones; what it loses after is lost at the bands, fixed in slots (bearing ±2 fine
  slots, speed slots 57 to 70 twice): too narrow for near clusters wide on the sky and for slow ones, whose members
  spread in motion by their own dispersion and by projection, not by a fixed share of |μ|. Run 9 keeps run 8's first
  read and its parallax bound and replaces the two motion bands, and run 5's speed's step, by one band in the motion's
  plane, its radius read from the data.
  - **The motion's pivot.** μ_c = the medians of μα* and μδ over the kept cell's stars.
  - **The ring read.** Over the stars within R/2 of the cone's centre with ϖ > 0 (run 8's read), d50 is the median of
    d = |μ − μ_c|. The stars of those inside the parallax bound (the kept cell's 6-read slot ±2) with d < d50 are laid
    in 256 rings of equal area about μ_c, ring j = ⌊256·d²/d50²⌋ (no root: d² is compared). The field level F is the
    median count of rings 64 to 255; each ring's score is (n_j − F)/√(n_j + F), run 4's contrast against the field's
    level; J is the first ring, from ring 0, scoring under 2 (J at least 1). The band's radius D = d50·√(J/256).
  - **The candidates and after.** Over the whole cone: ϖ > 0, inside the parallax bound, d² < D². Then the parallax's
    read as run 5's (`pcontrast`, its pivot, slots 59 to 68), word for word; no speed's step.
  - **H1 to H4 and the kills** as runs 7 and 8: KH1x to KH4x on the same nineteen cones, 76 in all. A check, not
    blind: all nineteen seen. H1 is run 8's first read unchanged, so its outcomes are run 8's.
  - **Prediction.** (1) H1 as run 8: killed only on NGC 1662, NGC 2451A, HSC 2907. (2) The ten at 90% recovery in
    run 8 (Pleiades, Praesepe, α Persei, IC 2391, NGC 2516, Blanco 1, NGC 2547, NGC 3532, M67, Ruprecht 147) none
    killed. (3) IC 2602, Coma Berenices and HSC 2636 rise to 90% recovery (KH2 not killed): their losses were outside
    the bearing slots, which the ring does not have; HSC 2636's purity stays under 90% (KH3q killed), its Sco-Cen
    neighbours moving alike. (4) The slow three found at the first read: NGC 1662 reaches 90% (KH2l not killed);
    NGC 6633 (inside the field's slow stars) and NGC 1980 (in Orion's groups) do not (KH2j, KH2m killed), NGC 1980's
    purity still under 90% (KH3m killed), NGC 6633's not (KH3j not killed). (5) The three lost at the first read stay
    lost: Collinder 69 KH2 to KH4, NGC 2451A all four, HSC 2907 KH1 to KH3. In all 15 kills: KH1l; KH2j; KH2m, KH3m;
    KH2k, KH3k, KH4k; KH1n to KH4n; KH1o, KH2o, KH3o; KH3q.
  - **Expected strains, written before (not kills).** A rich cluster whose parallax bound holds few field stars has F
    near 0, and its ring scores fall under 2 only where its own tail thins to under four stars a ring: the band may run
    wide and take field stars at the cluster's distance (purity). Where projection over a wide cone moves μ by more
    than the inner stars' spread (IC 2602, Coma: |μ| × R up to 1.6 mas/yr), members in the cone's outer half may fall
    outside D. A dense field near μ_c (slow clusters, NGC 3532 at b = +1.4°) sets F high and D small.
  - **Reported:** for each cone μ_c, d50, F, the first rings' counts and scores, J and D, the candidates, and where
    missed members are dropped (outside the parallax bound, outside D, at the parallax).
