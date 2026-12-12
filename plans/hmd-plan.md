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
