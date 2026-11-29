# ACT: prior work on the parting point, where a read tells a row of masses from a smear

29 November 2026 (Tom: "Yes", to a search for prior work on ACT's parting law). One search by a fresh agent,
read-only, at search-engine depth, not a citation trace. "Opened" means the source's own text was read; "snippet"
a search summary only. Not found is not absent (R925); by R1206 a result absent from the standard accounts is not
well known. My expectations were committed before the search ran; nothing above the "Search" line is edited afterwards.

The result searched for (ACT runs 2–3): a line segment of matter at depth c, sampled as N equal point masses at the
midpoints, against the smooth segment, read by gravity from height d at K equally spaced places in the read's own
measure. The row parts from the smear when |x/sinh x − 1| = 1, x = (K/N)·L·u′(e)/2, e the segment's end farther from
the reader's foot, u′ the read's rate there; so K_part = κ*·N, κ* set by the geometry (2.5 to 38 over six geometries,
each predicted from the slow end to 0.4%).

## What I expect, before the search

- **Y1. The midpoint rule's error by Poisson summation is textbook.** The aliasing sum
  Σ(−1)ⁿ/(w + 2πin/Δ) = Δ/(2 sinh(wΔ/2)), and the midpoint rule on an analytic integrand converging geometrically
  with a rate set by the nearest singularity (Davis and Rabinowitz; Trefethen and Weideman 2014, "The exponentially
  convergent trapezoidal rule"). Expected found.
- **Y2. Equivalent sources are classical in geophysics.** Representing a body by discrete point masses or prisms
  (Dampney 1969; equivalent-source methods; tesseroids against point masses, Heck and Seitz 2007, Grombein et al.
  2013) and the error of the point-mass approximation as a function of distance. Expected found.
- **Y3. Station spacing and aliasing in gravity surveys.** That a survey's station spacing must be fine against the
  anomaly's wavelength (Nyquist; the anomaly's width set by depth), so discrete sources blur into a continuum when
  observed from far enough off or coarsely enough. Expected found, as a rule of thumb or a spectral argument.
- **Y4. The threshold in this form.** A closed-form criterion for when a row of N discrete sources becomes
  distinguishable from a continuous one, as a count of stations per source (K/N) set by the geometry at the
  segment's far end: expected not found. If found, most likely in tesseroid/point-mass error analysis or in
  discretisation error of gravity forward modelling.
- **Y5. The x/sinh x − 1 law named in a potential-field setting.** Expected not found; I expect it known only as the
  generic aliasing kernel of the midpoint/trapezoidal rule, not tied to sampling a harmonic field from a standpoint.
- **Y6. The read's own measure (equal-heat places) as a sampling scheme.** Placing observation points equally in the
  Poisson kernel's measure (harmonic measure) rather than evenly on the ground: expected found only as Gauss-type or
  conformally mapped quadrature (tan-map quadrature, Boyd's rational Chebyshev), not as a survey design.

## Search

Eighteen queries and fetches by a fresh agent. Opened: Trefethen and Weideman 2014 (full text), Wikipedia's
"Bernoulli polynomials" and "Euler–Maclaurin formula". Everything else at snippet depth. Davis and Rabinowitz not
checked.

| | verdict | sources |
| --- | --- | --- |
| Y1 midpoint rule by Poisson summation | found (opened) | L. N. Trefethen and J. A. C. Weideman, "The exponentially convergent trapezoidal rule", *SIAM Review* 56(3), 385–458 (2014), doi:10.1137/130932132: §5 I_h − I = 2π Σ_{j≠0} ŵ(2πj/h) (Poisson 1820s; Turing 1943; Davis 1959); its sharpness example, a Lorentzian sampled evenly, I_h = (π/L)·coth(πL/h), is CDW's equal row read from a height. The x/sinh x factor: the midpoint rule on e^{λx} is off by (λh/2)/sinh(λh/2), the Bernoulli generating function at ½ (Wikipedia, opened); the step to t/(2 sinh(t/2)) is one line, not seen stated. No gravity |
| Y2 equivalent sources, point-mass error | partly (snippets) | C. N. G. Dampney, "The equivalent source technique", *Geophysics* 34(1), 39–53 (1969), doi:10.1190/1.1439996: sources at depth 2.5 to 6 station spacings, empirical, ill-conditioned outside (Harmonica's default 4.5, github.com/fatiando/harmonica issue 424); Heck and Seitz, *J. Geodesy* 81, 121–136 (2007), doi:10.1007/s00190-006-0094-0 (the point mass the tesseroid's zero order); Grombein, Seitz and Heck, *J. Geodesy* (2013), doi:10.1007/s00190-013-0636-1; Uieda, Barbosa and Braitenberg, *Geophysics* 81(5), F41–F48 (2016), doi:10.1190/geo2015-0204.1 (a distance–size ratio D, empirical, about 1 for attraction, 4 for gradients); Soler and Uieda, *GJI* 227(3), 1768–1783 (2021). All rules of thumb in distance over spacing; none closed, none a count of stations, none tied to a far end |
| Y3 station spacing and aliasing | partly (snippets) | Nyquist, e^{−kz} damping, "a body as big as it is deep" (EPA); Keating 1993, Lynch and King 1983. No rule tying the telling apart of discrete sources to the density of stations |
| Y4 the threshold in this form | not found | |
| Y5 x/sinh x − 1 in a potential-field setting | not found | only as the midpoint rule's kernel (Y1) |
| Y6 places equal in harmonic measure | partly (snippets) | J. P. Boyd, *J. Comput. Phys.* (1987), doi:10.1016/0021-9991(87)90158-6 (y = L·cot t: equal steps of the Poisson kernel's measure from height L); Boyd, *JCP* 70(1), 63–88 (1987); N. Hale and L. N. Trefethen, "New quadrature formulas from conformal maps", *SIAM J. Numer. Anal.* 46(2), 930–948 (2008), doi:10.1137/07068607X; tanh-sinh (Trefethen–Weideman §14). Nothing in survey design |

## What the search shows

My expectations held: Y1 found, Y2, Y3 and Y6 found in part (as rules of thumb and as quadrature, as I expected),
Y4 and Y5 not found. The mechanism is classical numerical analysis, in print whole (Trefethen and Weideman's
Lorentzian row is our equal row). The geophysics has the question in empirical form: Dampney's sources at 2.5 to 6
spacings deep and Uieda's distance–size ratio are the field's answer to "when do point masses stand in for a body",
found by trial. Not found: that answer in closed form, as a count of the read's places per mass (κ*, 2.5 to 38 by
geometry), set by the read's rate at the matter's far end. So the parts are classical and the assembly was not seen;
by R1206 it is not well known. Snippet depth only (R925): a citation trace through Dampney's and Uieda's citing
papers is the next check before anything is claimed outside the working papers.

## Search 2: a citation trace (expectations committed first)

29 Nov 2026 (Tom: "1 2"). Through the papers that cite Dampney 1969, Uieda et al. 2016 and Trefethen and Weideman 2014,
and work on the discretisation error of gravity forward modelling, looking for the threshold in closed form.

- **Z1.** Equivalent-source papers state Dampney's window as a rule of thumb and justify it numerically or by
  conditioning; none gives a closed form in source depth over spacing. Expected.
- **Z2.** The periodic row's ripple (1/sinh(2πu), or e^(−2πu) to leading order) is in print in potential-field work
  (gridding, aliasing of a line of sources, Fourier-domain upward continuation). Better than even odds found.
- **Z3.** The circulant condition number cosh(πu) of the equivalent-source matrix, or its Nyquist form e^(πz/Δ), is in
  print. Even odds.
- **Z4.** A threshold as stations per source of the form |x/sin x − 1| or |x/sinh x − 1|, or the row-against-smear
  parting point, in any field. Expected not found.

### Search 2 results

(below, after the search)

Thirty queries and fetches by a fresh agent: Semantic Scholar's citations of Dampney (first 100 of 290), OpenAlex's
citing works of Uieda et al. 2016 (221) and Trefethen and Weideman 2014 (752), direct searches. Opened: Chapman, Hewett
and Trefethen 2015; Trefethen and Weideman 2014; Phillips 1996; Oliveira Jr et al. 2023 (its first 100,000 characters).
The rest at abstract or snippet depth; Springer, Wiley and Scribd blocked; Google Scholar not tried.

| | verdict | sources |
| --- | --- | --- |
| Z1 Dampney's window justified | as expected: empirical | Dampney 1969 (an OCR snippet: about 2.5Δx < depth < 6Δx, the upper bound "based empirically on the case history"); Oliveira Jr et al., "Computational aspects of the equivalent-layer technique: review", *Front. Earth Sci.* 11:1253148 (2023), doi:10.3389/feart.2023.1253148 (opened in part: every depth rule empirical; it quotes Dampney as two to six spacings, so check the original; BTTB/BCCB structure diagonalised by the DFT, Takahashi et al. 2020, 2022); Reis et al. 2020, Cordell 1992, Soler and Uieda 2021 (empirical). **To read first:** Oliveira, Gerhards, Barbosa, Reis, Luza and Huang, "Planar equivalent layers for potential fields: 1. Theoretical insights", *Pure Appl. Geophys.* (2026), doi:10.1007/s00024-026-04151-4 (abstract only: replaces "the largely empirical equivalent-layer principle" by closed forms; whether it has a depth/spacing criterion unknown) |
| Z2 the row's ripple | in print, not in geophysics as found | Feynman, *Lectures on Physics* II §7-5, "The electrostatic field of a grid" (harmonics e^(−2πnz/a); snippets); Chapman, Hewett and Trefethen, "Mathematics of the Faraday cage", *SIAM Review* 57(3), 398–417 (2015), doi:10.1137/140984452 (opened: point charges sampled from a smooth density reproduce the continuum exponentially, the periodic trapezoidal rule; the nearest published discrete-row-against-continuum analysis); Trefethen and Weideman's coth example. The exact 1/sinh(2πz/Δ) for a row of masses not seen in potential-field work. Reid 1980 and Saltus, Chulliat and Blakely 2026 (aeromagnetic aliasing, rules of thumb) sample a field, not a row |
| Z3 cosh(πz/Δ) the condition number | not found | the circulant structure is in print (Takahashi et al. 2020, doi:10.1190/geo2019-0826.1), the extremes not; singular values decaying with depth stated qualitatively |
| Z4 a stations-per-source threshold | not found | nearest: Chapman et al. 2015 and Trefethen and Weideman 2014 (error laws, no threshold); forward-modelling criteria empirical (Ku 1977, Uieda et al. 2016, Qiu and Chen 2020) |

All four as expected, Z2 and Z3 a little under (the ripple in print through Feynman's grid, not in geophysics; the
condition number not found). The closed-form parting point is still not found; the one paper that could hold a
depth/spacing derivation (Oliveira et al. 2026) was read only as its abstract. Before the threshold is called
unpublished outside the working papers: that paper, Dampney's own text, and Saltus et al. 2026.
