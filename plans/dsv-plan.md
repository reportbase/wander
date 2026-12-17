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
