# HMD: the Hubble constant by the median, on Huchra's list

*Plan, predictions and kills written 12 December 2026, before any H₀ value in the list was read (Claude; Tom: "yes", to
checking that the compilation is reachable and writing the plan). Looked at before this was committed: Gott et al.'s
and Chen and Ratra's abstracts and Chen and Ratra's §3.1–3.2 (their selection and their result, quoted below as known
beforehand); Huchra's page; and the list file's size (72,534 bytes, old Mac line endings, 812 lines once those are
turned to newlines), the count of its fields per line, and its text lines only (the header naming the columns "Ho
errors Date Type Source", the type codes, and the start of its prose notes). No numeric line was printed. Nothing above
the "Runs" line is edited after the run.*

## The question

PLX and SPX asked what parallaxes support, where the error model is known and the read's median needs no declaration.
Huchra's list is the opposite case: several hundred published values of one quantity, H₀, each with an error its
authors quoted, from different methods, groups and decades, with systematic errors of every kind. The DHV's way to
combine them is the weighted mean, which declares each quoted error true (a σ for every entry, and through them a
total weight). The read's way is the median, which declares nothing about the errors (R1609, R1607): Gott, Vogeley,
Podariu and Ratra (2001) built median statistics on exactly this, assuming only that the values are independent and
free of a shared systematic. This run reproduces their median on Huchra's final list and measures what the weighted
mean's declaration costs there.

## Known beforehand

- Gott et al. (2001, ApJ 549, 1; arXiv:astro-ph/0006103): median statistics; on 331 values of Huchra's list, median
  67 km s⁻¹ Mpc⁻¹, 95% statistical range ±2, systematic about ±5.
- Chen and Ratra (2011, PASP 123, 1127; arXiv:1105.5206): Huchra's final list (updated 7 October 2010), 553 published
  estimates rounded to 1 km s⁻¹ Mpc⁻¹, all but three with error bars; central values only; median **h = 0.68**, 95%
  statistical limits **0.67 < h < 0.69**; dropping one of the largest type subgroups moves the median by 1 or less
  except two cases, 2 to 4.
- Chen, Gott and Ratra (2003, PASP 115, 1269): the distribution of the H₀ values' deviations in units of their quoted
  errors is not Gaussian (heavier tails). Its numbers were not looked up for this plan.
- The binomial basis of median statistics: for N independent values with no shared systematic, the true median lies
  between the i-th and (i + 1)-th sorted values with probability C(N, i)/2^N.

## Data

Huchra's list, `https://www.cfa.harvard.edu/~dfabricant/huchra/hubble.plot.dat` (the list's own page links it as the
published values of H₀; the address Chen and Ratra cite, `cfa-www.harvard.edu/~huchra/`, now redirects here), fetched
12 December 2026 for the size and text checks above. Its sha256 is recorded at the run; not committed (it is the late
J. Huchra's compilation, public on the CfA's site, cited).

**Parsing rule, fixed now.** Line endings turned to newlines. A *data line* is one whose first field is a number from 10
to 1000 (H₀ in km s⁻¹ Mpc⁻¹), followed by one or two numeric error fields and a date field that is a year from 1900 to
2010 (possibly with a decimal or a month); the type is the next field. The run prints the count of data lines, the
first and last three as parsed, and every line that starts with a number but is not taken. The quoted error σ is the one
error, or the mean of two; a data line with no error (or an error of zero) is kept for the median and left out of the
weighted mean.

## Predictions

- **M1 (the median reproduced).** The data lines number 553 (if the rule finds another count within 5 of it, the run
  goes on and says so; beyond 5 the parse is reported and M1 is killed). Their median is 68, and the binomial 95% range
  is within [66, 70] with 68 inside it (Chen and Ratra: 67–69).
- **M2 (the quoted errors do not describe the scatter).** With N_σ = (H₀,i − median)/σ_i over the entries with an error,
  the share with |N_σ| > 2 is at least 10% (a Gaussian gives 4.6%) and the share with |N_σ| > 3 at least 3% (Gaussian
  0.27%); the weighted mean's χ² per degree of freedom, about the weighted mean, is above 2.
- **M3 (the median does not need the errors; the weighted mean does).** The weighted mean (inverse variance) differs from
  the median by more than its own formal standard error (1/√Σσ⁻²) times 3. The median of the values with their errors
  dropped is the median of M1; the weighted mean moves by more than 2 km s⁻¹ Mpc⁻¹ when every σ_i below the list's median
  σ is raised to that median σ (a floor on the declared errors, which leaves the median untouched).
- **M4 (subgroups).** Grouped by the primary type code, dropping any one subgroup of at least 30 entries moves the median
  by at most 4, and by at most 1 for all but two of them (Chen and Ratra).

**Kill KH:** M1's count more than 5 from 553, or its median not 68, or its 95% range outside [66, 70]; M2 below either
share or χ²/dof ≤ 2; M3's weighted mean within 3 formal standard errors of the median, or moving by 2 or less under the
floor; M4 beyond 4 for any subgroup, or more than two subgroups beyond 1.

## What it would and would not show

Not killed: on the most heterogeneous set of measurements of one quantity in astronomy, the median, which declares
nothing about the errors, reproduces Gott et al.'s and Chen and Ratra's H₀, while the quoted errors fail to describe the
scatter and the weighted mean, which declares them, moves with how they are declared. A reproduction (R1598), kind Q in
§13's table (what each needs: the median independence alone, the weighted mean every σ). It says nothing about the
present tension between local and early-universe H₀, which postdates the list, and does not claim the median is the true
H₀: both estimators assume no shared systematic, which Chen and Ratra's subgroups (M4) test only in part.

## Runs

(Results below this line.)

### Run 1 (12 December 2026; Tom: "yes", to running HMD on Huchra's list)

`runs/hmd/hmd.py` → `runs/hmd/hmd.txt`. The list fetched 12 December 2026: sha256
`072d2180bf11ef182023898ee1a503ca145908fc9c38d58790c741b4d73a3643`, 72,534 bytes (not committed).

**A fault in the first execution, fixed before the verdicts.** The script as first run did not follow the parsing rule
above in two ways: its date pattern refused a year written with a bare trailing point ("1958."), and it required at
least one error field, though the rule keeps a line with no error for the median. It took 549 lines (median 68, range
67–69; M3 killed by the floor, which moved the weighted mean +0.67). Both were brought to the rule as written, and the
verdicts below are the rule's. The first execution's numbers are kept here as the record, not as verdicts.

**As the rule reads the list:** 583 data lines (26 with no error); 71 numeric-first lines not taken, every one printed
(dated entries with no H₀, prose, "47 or 70", "60 to 70").

- **M1: KILLED** (by the count). 583 data lines, 30 more than Chen and Ratra's 553, beyond the 5 allowed. The median is
  68 and the binomial 95% range 66 to 69 (probability 0.9533), inside [66, 70] with 68 in it: the median and its range
  are reproduced; the count is not. Chen and Ratra report all but three of their 553 with error bars; this list has 26
  without, so the difference is at least partly lines without errors that their selection did not take (their rule
  beyond "central values" was not stated in what was read). Mean of all 74.99.
- **M2: not killed.** 557 with an error; |N_σ| > 2 for 25.0% (Gaussian 4.6%), > 3 for 13.8% (0.27%); median quoted σ 8.
  χ²/dof about the weighted mean 106.08, which is the next item's doing.
- **M3: not killed, by one line that is not an H₀.** The weighted mean is 19.74 ± 0.03, 1482 formal errors from the
  median, and the floor at σ = 8 moves it +47.31 to 67.05. The rule takes the line "18.493 +0.033 −0.033 2002. Alves,
  D. et al. … Hipparcos Red Clump", a distance modulus to the LMC that falls inside the rule's 10–1000; with σ = 0.033
  it carries nearly all the weight. The verdict stands as the rule gives it. That one stray line, with an error quoted
  as tight as any, is enough to take the weighted mean from 66 to 20, and leaves the median at 68: the plan's point, made
  by accident rather than by the list's real spread.
- **M4: not killed.** Primary types A 117, S 96, O 85, L 75, Z 51; dropping each moves the median −1, +1, 0, +1, +1.
  None beyond 1 (Chen and Ratra had two cases of 2 to 4; this list's grouping by the first character of the type
  differs from theirs).

**Post hoc (not a verdict):** `runs/hmd/posthoc.py` → `posthoc.txt`, the same script with the distance-modulus line left
out. 582 lines; median 68, range 66–69; |N_σ| > 2 24.8%, > 3 13.7%, χ²/dof 7.32; the weighted mean 66.37 ± 0.20, 8.1
formal errors below the median, and the floor moves it +0.80, under the 2 the plan asked. On the list's real spread M3's
second clause would fail: the weighted mean sits about 1.6 km s⁻¹ Mpc⁻¹ below the median, many formal errors off, but a
floor on the small σ's moves it less than 1. The plan's floor size was a guess; it is not changed here.

**What it shows.** A partial reproduction (R1598). The median of Huchra's final list is 68 with a 95% range of 66–69,
Chen and Ratra's h = 0.68 (0.67–0.69) within one unit at the lower end, declaring nothing about the quoted errors; the
quoted errors do not describe the scatter (a quarter of entries beyond 2σ, an eighth beyond 3σ); the median holds to
within 1 when any large type group is dropped. The count differs from theirs by 30, and M1 is killed by its letter. The
weighted mean, which declares every σ, lies 8 formal errors below the median on the list's real entries, and one stray
entry with a tight quoted error moves it to 20 while the median does not move. Kind Q.

## Run 2, planned (12 December 2026): the shape of the quoted errors' failure

*Written 12 December 2026, before any fit (Tom: "do hmd run 2"). Run 1 already showed two numbers of this shape, so
they are not predictions: on the values with an error, |N_σ| about the median exceeds 2 for 25.0% and 3 for 13.8%. Before
writing, Claude worked out by hand what those two shares imply for a Cauchy: a Cauchy of width 0.83 gives 25% beyond 2
but 17.1% beyond 3, more than the 13.8% seen, so the tail at 3 is already lighter than the turn's. E3 below rests on
that, and is marked so. Nothing above this heading is changed.*

**The question.** Run 1 showed the quoted errors do not describe the scatter. What shape do the error-scaled deviations
take? The read's weight on a direction from two parts is the turn's, the Cauchy (FWD, ISO), but only for an isotropic
pair; a deviation over its quoted σ is not one (σ is positive and is not a zero-centred part), so the framing does not
claim the Cauchy here. It claims the median: where the tails are heavy the median holds and the mean fails (R1609).
This run measures how heavy.

**Known beforehand.**
- Chen, Gott and Ratra (2003, PASP 115, 1269; arXiv:astro-ph/0308099), abstract: Huchra's list to 2003.239, 461
  values, centre 71: the error distribution is non-Gaussian, a Gaussian fits very poorly even with its width free; it
  is well described by a widened Student's t with n = 2 or a widened double exponential; 95.4% of |N_σ| lie within 7.0;
  unchanged with centre 67.
- Bailey (2017, R. Soc. Open Sci. 4, 160600; arXiv:1612.00778), abstract: about 41,000 measurements of 3,200 quantities;
  error-scaled differences follow Student's t, often almost Cauchy; the newest data have the heaviest tails.
- Run 1's shares above, and Claude's Cauchy arithmetic from them.

**Data and rule.** Run 1's file (sha256 `072d2180…3643`) and run 1's parsing rule unchanged, with one line left out by
name: "18.493 +0.033 −0.033 2002. Alves …", a distance modulus to the LMC, not an H₀ (found in run 1). N_σ =
(H₀,i − 68)/σ_i over the remaining values with an error (556 by run 1's post hoc). Four laws fitted by maximum likelihood
to N_σ, each centred at 0 with a free width w: Gaussian; Laplace (double exponential); Cauchy; Student's t with ν also
free (ν from 0.5 to 50). The 95% interval on ν from the profile likelihood (Δ ln L = 1.92).

**Predictions.**
- **E1 (the Gaussian fails).** The Gaussian's ln L is below Student's t's by more than 50.
- **E2 (Chen, Gott and Ratra reproduced on the final list).** ν̂ lies in [1.3, 3.0], and the Laplace beats the Gaussian
  by more than 50 in ln L.
- **E3 (lighter than the turn; from run 1's shares, see above).** The Cauchy's ln L is below Student's t's by more than
  2, and ν = 1 lies outside the 95% interval.
- **E4 (their tail limit).** The 95.4th percentile of |N_σ| lies between 5 and 9 (theirs 7.0 about 71 on 461 values).
- **E5 (newest heaviest, Bailey).** Split at the median date into earlier and later halves: the later half's ν̂ is at
  most the earlier half's.

**Kill KH2:** E1 with the Gaussian within 50; E2 with ν̂ outside [1.3, 3.0] or the Laplace within 50; E3 with the
Cauchy within 2 of t or ν = 1 inside the interval; E4 outside [5, 9]; E5 with the later half's ν̂ above the earlier's.

**What it would show.** Not killed: on the final list, the error-scaled scatter of H₀ is Student's t with about two
degrees of freedom, as Chen, Gott and Ratra found on its 2003 state: heavy enough that the mean's declaration of every σ
fails and the median holds (R1609), lighter than the turn's own Cauchy. A reproduction (R1598), kind Q. It says nothing
of why the errors are underquoted, and nothing of the turn's weight, which needs an isotropic pair.

### Run 2

(Results below this line.)

### Run 2 (12 December 2026; Tom: "do hmd run 2"): E5 killed, E1–E4 not

`runs/hmd/hmd2.py` → `runs/hmd/hmd2.txt`, the same file (sha256 checked), 582 data lines, 556 values of N_σ.

| Law (width free) | ln L | width |
| --- | --- | --- |
| Gaussian | −1346.23 | 2.725 |
| Laplace | −1230.15 | 1.681 |
| Cauchy | −1241.94 | 0.991 |
| Student's t, ν free | −1214.68 | 1.287, ν = 2.104 (95%: 1.70–2.64) |

- **E1 not killed.** t over the Gaussian by 131.5.
- **E2 not killed.** ν̂ = 2.10, Chen, Gott and Ratra's n = 2 on the final list; the Laplace over the Gaussian by 116.1.
- **E3 not killed.** t over the Cauchy by 27.3; ν = 1 outside the interval. The tail is heavy, but lighter than the
  turn's.
- **E4 not killed.** 95.4% of |N_σ| within 6.31 (theirs 7.0, about 71 on 461 values).
- **E5 KILLED.** Split at 1997.99: the earlier 278 have ν̂ 2.13 and width 1.71, the later 278 ν̂ 2.83 and width 1.04.
  On this list the later half is both narrower and lighter-tailed, against Bailey's "newest heaviest" across his fields.

**What it shows.** A reproduction (R1598): the final list's error-scaled scatter of H₀ is Student's t with about two
degrees of freedom (1.7–2.6), as Chen, Gott and Ratra found on its 2003 state, and the Gaussian fails by 131 in ln L.
That is heavy enough for the mean that declares every σ to fail and the median to hold (R1609, run 1), and lighter than
the turn's Cauchy, which the framing did not claim here (no isotropic pair). Bailey's trend across fields does not hold
within this one list: its later values scatter less, relative to their quoted errors, and with lighter tails. Kind Q.

*28 December 2026 (`plans/physics-cold-9.md`): run 2's list of what was known gives "the newest data have the heaviest
tails" as from Bailey's abstract. The abstract does not say it. By one reader's account of the paper itself it says so
of some of the data in one figure. And the two halves' ν, 2.13 and 2.83, differ as much or more in about a quarter of
pairs drawn from one law, so E5's kill is of the prediction and shows no trend the other way.*
