# CCV: contested constants, each next measurement predicted from those before it

Written 17 Dec 2026, before any central value below was scored. Tom: "Write the contested constants plan and run it".
The stock-take (`plans/stock-take-dec-2026.md`) left one aim open: published values scored against later ones in a
second field. KNV scored PDG's 172 quantities against their 2026 values; this run takes three constants whose
measurements disagree beyond their stated errors, where there is no precise later value to score against, and asks
instead whether an interval built from what was published before holds the next measurement.

## Question

For each measurement of a contested constant, does an interval made from the measurements of strictly earlier years
hold it, as often as the interval says? Two routes:

- **The read's:** the order interval [x₍k₎, x₍n+1−k₎] of the n earlier values, k the largest with nominal
  (n + 1 − 2k)/(n + 1) ≥ 0.6827. Its nominal is exact for exchangeable draws (Wilks 1941), whatever the law; it uses no
  stated error, no mean and no scale: K geometry, ranks only.
- **The DHV's:** the weighted mean's prediction interval w ± √(σ_w² + σ_i²), nominal 0.6827, and the same with σ_w
  scaled by PDG's factor S = max(1, √(χ²/(n − 1))) (Birge 1932), the customary remedy for disagreement.

## Known beforehand

- KNV run 1: the weighted mean nearer the 2026 value in 0.628 of 172; w ± σ_w held it in 0.471 against 0.683; the
  median's order interval held it in 0.599 against a mean nominal 0.821 (KK4 killed): older values share a lean.
- Henrion and Fischhoff 1986, Bailey 2017: published uncertainties of physical constants are too small, heavy tails in
  the normalized deviations.
- From my own knowledge, stated before the run: G's measurements since 1982 spread far beyond their errors (CODATA
  2022 expands its uncertainty to cover them); the proton radius moved from about 0.88 fm to about 0.84 fm after the
  2010 muonic-hydrogen value; the neutron lifetime's beam and bottle methods differ by about 9 s. Five of G's rows
  were seen while finding the table (NIST-82, HUST-05, HUST-09, HUST_T-18, HUST_A-18), before this plan.
- The stated errors (σ's) and the years were read to size the bands; no central value was scored.

## Data

- G: CODATA 2022 (Mohr, Tiesinga, Newell and Taylor), arXiv 2409.03787, its LaTeX source, the table of G's input
  values: 16 measurements, NIST-82 to JILA-18; year from the label. sha256 of `submission.tex`
  5d61e7241dbc7dfd49f8f8b9ffcde070cd52bb693681466d17e849847c10df34. arXiv's licence; not committed.
- The proton charge radius, PDG S016CR (22 measurements, 2003 to 2025), and the neutron mean life, PDG S017T (30,
  1972 to 2025), from the `pdg` package's sqlite (sha256 40dc2587d9ae912d26fafb6b41f300f341d2a1f4bd620ff5b5f03827c39453fe,
  the one KNV used): every measurement with a value and two-sided errors, used in PDG's average or not; σ the mean
  of the two sides; year the reference's publication year.
- Measurements of one year are predicted from the same earlier set, so no order within a year is chosen. A trial
  needs at least six earlier measurements (so k ≥ 1 and every nominal ≥ 0.6827): G 10 trials, the radius 13, the
  lifetime 23, 46 pooled. Correlations between measurements of one group (HUST's) are ignored.

## Bands (R1668)

`runs/ccv/ccv.py sim`, 20,000 whole sets of the same layout and σ's, seed 1668, run before any value was scored:

| Interval | Null | 2.5% | median | 97.5% |
| --- | --- | --- | --- | --- |
| order | exchangeable draws (mean nominal 0.7514) | 0.6087 | 0.7609 | 0.8696 |
| weighted mean | honest Gaussian errors, one true value | 0.5435 | 0.6739 | 0.8043 |
| Birge-scaled | the same | 0.5652 | 0.6957 | 0.8043 |

## Predictions (pooled, 46 trials)

- **CV1.** The weighted mean's interval holds fewer than 0.5435 (below its honest-errors band). Killed if 0.5435 or more.
- **CV2.** The order interval's coverage lies in its exchangeable band, 0.6087 to 0.8696. Killed if outside.
- **CV3.** The Birge-scaled interval's coverage lies between the weighted mean's and the order interval's, inclusive.
  Killed if outside.
- **CV4.** The order interval falls short of its nominal by less than the weighted mean falls short of 0.6827:
  0.7514 − order < 0.6827 − wmean. Killed if not.

Per constant (10, 13 and 23 trials) the scores and the median width ratios are reported, with no prediction.

What it would mean: CV1 and CV4 surviving says that where measurements disagree the ranks of what came before predict
the next value at their stated rate and the stated errors do not; the read's interval is wider for it, and the width
is the price, reported. A kill of CV2 would be KNV's shared lean again, in sequence.

## Runs

### Run 1 (17 Dec 2026): CV1, CV2, CV3 and CV4 held

`runs/ccv/ccv.py run`, `run1.txt`, committed after this plan (86689357).

| | trials | order (nominal) | weighted mean | Birge-scaled | median width, order / wmean | order / Birge |
| --- | --- | --- | --- | --- | --- | --- |
| G | 10 | 0.800 (0.764) | 0.100 | 0.400 | 9.30 | 6.66 |
| proton radius | 13 | 0.615 (0.751) | 0.308 | 0.385 | 3.55 | 3.53 |
| neutron lifetime | 23 | 1.000 (0.746) | 0.522 | 0.565 | 6.15 | 5.94 |
| pooled | 46 | 0.848 (0.751) | 0.370 | 0.478 | | |

- CV1 held: the weighted mean's interval holds 0.370, below its honest-errors band (0.5435). G's holds one of ten.
- CV2 held: the order interval holds 0.848, inside 0.6087 to 0.8696, near its top: the neutron lifetime's 23 all held,
  its early values spreading the earlier range wide; the proton radius's 0.615 is under its nominal, the muonic values
  and those after them falling outside what came before.
- CV3 held: Birge's scale lifts the weighted mean to 0.478, still under its band (0.5652) and under the order's.
- CV4 held: the order interval is over its nominal by 0.096; the weighted mean under 0.6827 by 0.313.
- The price: the order interval is 3.5 to 9.3 times as wide (median), 3.5 to 6.7 times the Birge-scaled. Whether a
  carried interval widened to the order's width would hold as well was not planned and is not claimed.
- Reading: where measurements disagree, the ranks of what came before hold the next value at their stated rate and the
  stated errors, even scaled by Birge's factor, do not. A reproduction (Henrion and Fischhoff 1986; Bailey 2017;
  Wilks 1941 for the interval); the read's part is K geometry, ranks with no σ, no mean and no total.
