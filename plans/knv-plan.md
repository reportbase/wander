# KNV: the median and the weighted mean against values known later

*Plan, predictions and kills written 16 December 2026, before the run's script and before any estimate was computed from
the data (Claude; Tom: "ok, proceed with plan and run test", after "are we making progress", to a seam of the physics
paper §13 where the vantages give different numbers). The code was checked free first (no `plans/knv-plan.md`, no
`runs/knv/`, no KNV in SPN). Before writing, only the database's layout was read: its tables, its column names and
the counts of its kinds. No value of any quantity was looked at. Nothing above the "Runs" line is edited after a run.*

## The question

The physics paper's seam table (§13.2) has a row "One quantity from many published values", found on H₀ (HMD). There
the two vantages give different numbers:
- the read's median, 68, which declares nothing of the quoted errors;
- the inverse-variance mean, 66.4, which declares every σ.

H₀'s value is not known, so HMD could say how far apart they are, not which is nearer. Particle physics gives the case
where it is known. Many quantities were measured several times before 2000 and are now known far better, so each older
estimate can be scored against today's value. The question is where each estimate is nearer, by how much, and whether
the quoted errors hold.

The SHV side: the median is read from the order of the values alone, with no σ, no total and no mean (R1609, R1580). The
DHV side: the weighted mean takes every quoted σ as a declared amount and sums. Neither is new: this is the classical
question of robust against efficient estimation on real data (Stigler 1977, on 24 historical data sets with known true
values, found the mean close to the best and the median somewhat worse). What the run adds is the comparison at scale
on one field's whole record, with the series' reading. No bridge from unit relations to amounts is crossed: every
number is an amount in the quantity's own unit, scored in the older weighted mean's quoted σ.

## Known beforehand

- HMD runs 1 and 2: on Huchra's H₀ list the median 68 and the weighted mean 66.4. The errors scaled by quoted σ are
  Student's t with ν about 2, far heavier than Gaussian (Chen, Gott and Ratra 2003 reproduced).
- Bailey (2017, R. Soc. Open Sci. 4, 160600): 41,000 measurements of 3,200 quantities, 8,469 of them in particle physics
  (864 quantities). Pairwise error-scaled differences follow Student's t, often almost Cauchy. His metric compares
  measurements with each other, not with later values.
- Henrion and Fischhoff (1986, Am. J. Phys. 54, 791): historical values of physical constants missed later values by
  more than their quoted errors far more often than a Gaussian allows.
- Stigler (1977, Ann. Statist. 5, 1055): on historical data with true values known, the sample mean beat the median,
  and lightly trimmed means were best.
- The PDG itself scales an average's error by S = √(χ²/(N − 1)) when its inputs disagree, so a share of its averages
  have S > 1.

## Data

The Particle Data Group's 2026 Review, through its Python package (`pdg` 2026.0, data release 2026-05-30, CC BY 4.0).
The database file `pdg.sqlite` has sha256 `40dc2587…453fe`. Its fields, as read before writing:
- **Measurements** (`pdgmeasurement`, `pdgmeasurement_values`): a value, its positive and negative errors, and a limit
  type.
- **References** (`pdgreference`): the year of publication.
- **The 2026 values** (`pdgdata`): the PDG's computed average (value type `AC`) or fit (`FC`), with its errors.

## The rule, fixed before the run

1. A measurement counts when:
   - its column is `VALUE`;
   - it has a value and both errors, each above 0;
   - it is not a limit;
   - its reference has a year.
   Its σ is the mean of its two errors. Measurements both used and not used in the PDG's average count alike: each was
   published.
2. **The older set** of a quantity (a `pdgid`) is its measurements published in 2000 or before. A quantity takes part
   if all of the following hold:
   - its older set holds at least 3 measurements;
   - it has a 2026 `AC` or `FC` value with both errors (if several, the first by `sort`);
   - that value is at least three times as precise as the older weighted mean: σ_T ≤ σ_w / 3, with σ_T the mean of its
     two errors.
   This last condition is what lets today's value stand for the truth: the older measurements then carry at most a
   ninth of today's weight. It is named, not hidden.
3. On the older set:
   - the **median** m: the middle value, or the mean of the two middle values;
   - the **weighted mean** w = Σ(xᵢ/σᵢ²)/Σ(1/σᵢ²), with σ_w = (Σ 1/σᵢ²)^(−1/2), unscaled;
   - the **median's interval**: the order-statistic interval [x₍ₖ₎, x₍ₙ₊₁₋ₖ₎] with the largest k whose binomial
     (n, ½) confidence is at least 68.27%. Its own confidence c is recorded; a quantity whose widest interval falls short
     of 68.27% (n = 3) is left out of this one count.
4. Each is scored against today's value T:
   - z_m = |m − T|/σ_w;
   - z_w = |w − T|/σ_w.

## Predictions

- **K1 (the declared σ carries information).** In more than half the quantities the weighted mean is nearer to T than
  the median (|w − T| < |m − T|). The basis: measurements of one quantity differ in precision by large factors, and the
  median throws that away (Stigler 1977).
- **K2 (the declarations fail as Henrion–Fischhoff and Bailey found).** The weighted mean's interval w ± σ_w holds T in
  fewer than 55% of the quantities, against a nominal 68.3%.
- **K3 (where the declaration fails, the read holds).** Among the quantities where the weighted mean misses by more than
  3σ_w (z_w > 3), the median is nearer to T in more than half.
- **K4 (the order alone).** The median's order-statistic interval holds T at a rate within 10 percentage points of its
  mean nominal confidence (the mean of c over those quantities). Named risk: measurements that share a bias (one method,
  the same systematics, a pull toward earlier results) break the independence the binomial assumes.

**Reported, not predicted:**
- the number of quantities and measurements;
- the medians and 90th percentiles of z_w and z_m;
- the shares of K1 and K3 by data type (masses, widths, branching fractions, other);
- the PDG 2026 scale factors of these quantities, where given;
- the result with the cut at 1990 and at 2010 beside 2000, and with σ_T ≤ σ_w/10.

## Kills

- **KK1:** the weighted mean is nearer in half the quantities or fewer.
- **KK2:** the weighted mean's interval holds T in 55% of the quantities or more.
- **KK3:** among quantities with z_w > 3, the median is nearer in half or fewer (or fewer than 10 such quantities: void).
- **KK4:** the median interval's coverage more than 10 points from its mean nominal confidence.

A reproduction whichever way it falls. Stigler, Henrion and Fischhoff, and Bailey each measured part of this. The new
piece, if any, is the split: the declaration wins where it holds and the order wins where it fails, measured on one
field's record against values known later.

## Runs

- **Run 1** (16 Dec 2026; `runs/knv/knv.py`, `runs/knv/run1.txt`). **KK1 and KK2 not killed; KK3 and KK4 killed.**
  - **The set.** 26,473 measurements count under the rule, in 8,931 quantities. With the cut at 2000 and σ_T ≤ σ_w/3,
    172 quantities take part, with 946 older measurements (3 to 33 a quantity, median 4): 22 masses, 11 widths,
    84 branching fractions and 55 others.
  - **K1 held.** The weighted mean is nearer to today's value than the median in 108 of 172 (0.628). It held at every
    cut and precision tried (0.600 to 0.641). The declared σ carry information the order alone throws away.
  - **K2 held.** w ± σ_w holds T in 0.471 of the quantities, against 0.683. It holds within 2σ_w in 0.756 (against
    0.954) and within 3σ_w in 0.860 (against 0.997): 14% of the quantities miss by more than 3σ_w, about 50 times
    a Gaussian's share. The other cuts give 0.444 to 0.489. Henrion–Fischhoff and Bailey reproduced on values known later.
  - **K3 killed.** Of the 24 quantities where the weighted mean misses by more than 3σ_w, the median is nearer in 12
    (0.500, the kill's "half or fewer"). There it misses by as much (median z_m 4.12 against z_w 3.94). At the other
    cuts the share is 0.471, 0.368 and 0.250 (on 17, 19 and 4 quantities).
  - **K4 killed.** The median's order-statistic interval holds T in 0.599 of the 172, against a mean nominal 0.821
    (−0.222; −0.155 to −0.204 at the other cuts). The named risk came true: the older measurements are not independent
    draws about today's value.
  - **Reported.**
    - z_w has median 1.07 and 90th percentile 3.29; z_m has 1.52 and 4.47.
    - The PDG's 2026 scale factor is above 1 for 0.538 of these quantities.
    - By kind, the weighted mean is nearer for 0.55 of the masses and widths, 0.63 of the branching fractions and
      0.67 of the others.
  - **What it shows.** On a field's own record scored against values known later, the declaration wins where it holds.
    The weighted mean beats the median in about five quantities of eight, because the quoted σ do carry who measured
    better. It also fails more often than it says: about half of the 1σ intervals miss, and one in seven misses by
    3σ. When it fails, the median does not rescue it, and the median's own interval, built from the order alone,
    fails too, by about as much.

    So what goes wrong is not scatter with heavy tails, which the median would hold (R1609). It is the older values
    sharing one lean: several measurements displaced together from today's value, by a common method, common
    systematics, or a pull toward earlier results. No estimate made from those values alone, read or declared, can see
    a lean they share. The seam on H₀ (HMD) is therefore not settled in the read's favour by known values: at this
    size the DHV's weighted mean is the better centre, and both vantages' intervals are too narrow.

    The hope that the read holds where the declaration fails was a prediction, and it was killed.
  - A reproduction: Stigler 1977 (the mean ahead of the median on real data with true values), Henrion and Fischhoff
    1986 and Bailey 2017 (quoted errors too small, tails heavy). The run's own piece is the split measured against
    later values: where the weighted mean fails, the median fails with it, because the measurements lean together.
