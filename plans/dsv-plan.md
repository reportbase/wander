# DSV: a dwarf galaxy's velocity dispersion from few stars, by the quartiles and by the likelihood

*Plan, predictions and kills written 17 December 2026, before any velocity was read (Claude; Tom: "yes", to the
stock-take's second aim, `plans/stock-take-dec-2026.md`: "a velocity dispersion from few stars with contaminants"). The
code was checked free first (no `plans/dsv-plan.md`, no `runs/dsv/`, no DSV in SPN). Before writing, only the design was
read: each star's number of epochs and membership probability, and each epoch's quoted velocity error. The bands below
come from whole galaxies simulated on that design (R1668), run before the velocities were fetched (`runs/dsv/bands.py`,
`runs/dsv/bands.txt`). Nothing above the "Runs" line is edited after a run.*

## The question

A dwarf spheroidal galaxy's mass is read from how fast its stars move about their mean: the line-of-sight velocity
dispersion σ. It is often measured from few stars, one spectrum each, among which are foreground stars of our own
Galaxy at similar velocities and binaries whose orbital motion adds to one epoch's velocity. The stock-take found the
read ahead where the sample is contaminated (CPV, HMD) and EXM found the order holding where single values go astray.

- **The carried route:** the Gaussian likelihood, every star's quoted error declared, σ the value that makes the
  velocities most probable: σ² + eᵢ² per star, every velocity summed in.
- **The read's route:** the quartiles alone, σ = IQR/1.349, with the errors taken off in quadrature by their median
  square: no sum of the velocities, no declared model of the tails (R1609).

Neither is new: the interquartile range as a robust scale is classical (its Gaussian efficiency about 0.37), and the
remedy in the field is a likelihood with a foreground term (a mixture, Walker et al. 2009's own expectation-maximization
membership), which declares a model of the contaminants. That remedy is the DHV's fuller declaration; it is not run
here, and its absence is named: the comparison is the plain likelihood against the plain quartiles. No bridge from
unit relations to amounts: every number is a velocity in km/s, scored as a ratio to the reference σ.

## Known beforehand

- Walker et al. (2009, AJ 137, 3100; ApJ 704, 1274): the four galaxies' published dispersions, Carina 6.6, Fornax 11.7,
  Sculptor 9.2 and Sextans 7.9 km/s, and their systemic velocities (222.9, 55.2, 111.4, 224.3), from these data with a
  membership model.
- The quartiles' efficiency on a clean Gaussian: R = RMSE(read)/RMSE(likelihood) near 1/√0.37 ≈ 1.6. The simulation
  below agrees (1.59 to 1.97).
- Binaries at a ten per cent share inflate a single-epoch dispersion only slightly (Hargreaves et al. 1996; Minor et
  al. 2010); foreground stars inside the velocity window inflate it fast.

## Data

Walker, Mateo, Olszewski et al. 2009, *Clean kinematic samples in Milky Way dwarf spheroidals*, VizieR J/AJ/137/3100,
through the CfA mirror (`vizier.cfa.harvard.edu`; the CDS host refused the connection), fetched 17 December 2026; VizieR's
terms (cite the paper and the catalogue, doi:10.26093/cds/vizier.51373100). Two tables:
- `stars` (one row a star: epochs, membership `Mmb`, the weighted mean velocity `<HV>` and its error).
- `tables` (one row an epoch: `HV`, `e_HV`).
The design, read before writing: `stars` with Target, o_Target, Mmb only (sha256 `02a20792…a178`), and `tables` with
Target, HJD, e_HV, Mmb only (8,855 epochs, sha256 `54dcb798…acb9`). The velocities are fetched after this plan is pushed;
their sha256 goes in the run.

## The rule, fixed before the run

1. **The reference σ, T.** For each galaxy, the likelihood on every star with Mmb ≥ 0.95, each at its weighted mean
   velocity over its epochs (`<HV>`, `e_<HV>`): the field's own clean sample (Carina 746 stars, Fornax 2,279, Sculptor
   1,349, Sextans 397). Named: membership was decided by Walker's model, which used the velocities, so T's sample is
   trimmed at its tails; T is the field's answer, not a truth beyond it. The read's route on the same sample is reported
   beside it (D4).
2. **Subsamples.** 25 stars at a time, 2,000 draws a galaxy (seed 20261217); each star drawn takes one of its epochs at
   random, with that epoch's velocity and error: a single-epoch spectrum as a first survey would have it.
   - **clean:** drawn from the stars with Mmb ≥ 0.95;
   - **window:** drawn from every star whose drawn epoch lies within 50 km/s of the systemic velocity, member or not.
3. **Score.** L = ln(σ̂/T) (σ̂ floored at 0.1 km/s); RMSE of L over the draws for each route; R = RMSE(read)/RMSE(likelihood);
   the median bias, median(σ̂/T) − 1.

## The bands (R1668)

100 whole galaxies a case, of the data's member counts, members Gaussian at the published σ, each epoch's error drawn
from that galaxy's own quoted errors; binaries a share b of members with a Cauchy offset of scale 3 km/s; foreground a
share f of the window's sample, even across the window; then 400 subsamples of 25 each, as on the data (`bands.txt`).
R's 2.5%, 50% and 97.5% points across galaxies:

| Case | Carina | Fornax | Sculptor | Sextans |
| --- | --- | --- | --- | --- |
| honest (f 0, b 0) | 1.46, 1.97, 2.59 | 1.44, 1.60, 1.79 | 1.43, 1.59, 1.78 | 1.27, 1.65, 2.10 |
| binaries (f 0, b 0.1) | 1.27, 1.75, 2.28 | 1.41, 1.60, 1.77 | 1.32, 1.52, 1.71 | 1.17, 1.53, 2.04 |
| f 0.05, b 0.1 | 0.71, 0.94, 1.43 | 1.16, 1.29, 1.46 | 0.91, 1.03, 1.20 | 0.74, 0.90, 1.23 |
| f 0.10, b 0.1 | 0.55, 0.67, 0.93 | 0.95, 1.04, 1.14 | 0.70, 0.80, 0.94 | 0.57, 0.68, 0.96 |
| f 0.20, b 0.1 | 0.48, 0.54, 0.64 | 0.75, 0.81, 0.88 | 0.58, 0.64, 0.72 | 0.50, 0.57, 0.65 |

So the likelihood should win on clean stars by 1.3 to 2.6, and the read should win in the window once about a tenth of
it is foreground, Fornax (the most precise errors, the largest σ) last. The window's foreground share is not known
before the velocities are read; it is reported.

## Predictions

- **D1 (the declaration wins where it holds).** On the clean subsamples R > 1 in all four galaxies, inside the union of
  the honest and binary bands.
- **D2 (the read wins where the sample is contaminated).** On the window subsamples R < 1 in at least three of the four.
- **D3 (the likelihood is pulled, the order much less).** On the window subsamples the likelihood's median bias is
  above +15% in at least three of the four, and the read's |median bias| is below the likelihood's in all four.
- **D4 (the reference is one answer).** On each full clean sample the read's σ is within 10% of T.

**Reported, not predicted:** T against Walker's published values; each galaxy's foreground share in the window
(stars with Mmb < 0.5 among the window's epochs); the median biases on the clean subsamples; the same with 15 and 50
stars a subsample.

## Kills

- **DK1:** R ≤ 1 on the clean subsamples of any galaxy, or outside both its honest and binary bands.
- **DK2:** R ≥ 1 on the window subsamples of two galaxies or more.
- **DK3:** the likelihood's median bias at +15% or below in two galaxies or more, or the read's |bias| at or above the
  likelihood's in any.
- **DK4:** the read's σ on a full clean sample more than 10% from T in any galaxy.

A reproduction whichever way it falls: robust scale against the likelihood under contamination is classical (Tukey
1960; Huber 1964; in this field the membership models of Walker et al. 2009 exist because the plain likelihood is
pulled). The run's piece is the measured line, on one field's real contaminants, between where the declaration wins
and where the order does.

## Runs

- **Run 1** (17 Dec 2026; `runs/dsv/dsv.py`, `runs/dsv/run1.txt`). **DK1, DK2 and DK3 killed; D4 held.**
  - **The data.** `stars` with Target, o_Target, Mmb, `<HV>`, `e_<HV>` (sha256 `cd1a71c3145b4dc05309ee9068f498d6667f369fa624f929965a27b69780f6e9`)
    and `tables` with Target, HJD, HV, e_HV, Mmb (sha256 `524ea430fd7b1fab7c6ba96a5e8156139902cce2ad26546d8cdc0f2425f22e72`).
  - **A slip, recorded.** The script's first execution kept only member stars with an `e_<HV>`, and the catalogue gives
    none for a star seen once, so it took 219, 411, 233 and 182 stars, not the rule's 746, 2,279, 1,349 and 397. Its
    output is kept as `runs/dsv/run1-slip.txt`. The code was brought to rule 1 (a star seen once takes its one epoch's
    error) and run again; that is run 1. Nothing in the plan was changed. On the slip's output DK1 and DK2 fall as here, DK3
    would have passed and D4 would have been killed (Sextans −13%).
  - **The reference.** T is 6.46 (Carina), 10.01 (Fornax), 8.78 (Sculptor) and 6.83 (Sextans), against Walker's
    published 6.6, 11.7, 9.2 and 7.9. The published values come from fuller models than one Gaussian on the members;
    Fornax and Sextans sit 14% below them.
  - **D4 held.** The read's σ on each full clean sample is within +2.1%, +3.1%, −0.8% and +0.8% of T.
  - **DK1 killed.** On the clean subsamples the likelihood wins everywhere (R 3.14, 1.63, 1.72, 2.72), but Carina and
    Sextans lie above both their bands (honest to 2.59 and 2.10). There the read is biased low (−10% and −17%): taking
    the errors off by their median square fails where the errors are large against σ and vary from star to star.
  - **DK2 killed.** In the window R is 0.88 (Carina), 1.14 (Fornax), 1.25 (Sculptor) and 0.73 (Sextans): the read wins
    in two. The window's foreground share is 0.083, 0.017, 0.027 and 0.094, so the read wins where about a tenth of the
    window is foreground and loses where a fiftieth is, as the bands said it would.
  - **DK3 killed, by 0.001.** The likelihood's median bias in the window is +73%, +19%, +8% and +66% (above +15% in
    three, as predicted); the read's is +10%, +10%, −8.2% and +7%. Sculptor's read is off by 0.082 against the
    likelihood's 0.081.
  - **Reported.** With 50 stars a subsample the read wins in three windows of four (R 0.43, 0.92, 1.01, 0.44); with 15
    it wins in none (1.31, 1.27, 1.60, 1.34). The likelihood's bias in the windows hardly moves with the sample's size
    (+66% to +78% in Carina and Sextans); the read's stays within ±15%.
  - **What it shows.** With a tenth of the window foreground, the plain likelihood puts a dwarf galaxy's dispersion
    about 70% high, the quartiles within about 10%, and from 25 or 50 stars the quartiles are nearer. With a fiftieth,
    the likelihood is pulled by a fifth and is still nearer. On clean members the likelihood wins by more than the
    bands allowed, through the quartiles' crude error correction. So the line between the routes is the contamination's
    share, near the 5% to 10% the simulation put it at; the predictions overreached in calling it for three galaxies of
    four, and in the read's bias in Sculptor.
  - A reproduction: the quartiles' robustness and the likelihood's breakdown under contamination are classical (Tukey
    1960; Huber 1964), and the field's mixture models exist because of it. The run measures the line on one survey's
    real foreground.
