# KFM: the kept form, the Cauchy outside geometry

*Plan, predictions and kills written 18 December 2026, before any script of the run (Claude; Tom: "what I want to do is
apply cautchy to relations other than geometry", then "yes" to a note in exact mathematics first, a blind data test
after). Exact mathematics, checked in sympy. Nothing above the "Runs" line is edited after a run.*

## The question

R1686 (`plans/cauchy-own-terms.md`) found the Cauchy with no geometry: relations compose by linear recombination of their
two parts, shares change by Möbius maps, and of the three one-parameter compositions only relating reaches every way of
standing, its weight 1/(1 + s²). To apply the Cauchy to relations other than geometry, a rule is needed that says, for
any relation, **before looking at data**, whether its share carries the Cauchy or another law. This note proposes the rule
and checks it exactly:

> **The kept form.** When relation a and relation b are recombined continuously, d/dt (a, b) = M (a, b), the share
> s = b/a changes at the rate Q(1, s), where Q is a quadratic form the recombination keeps. The weight the share keeps is
> 1/Q(1, s). The class is the sign of Q: definite (a² + b², the parts turning into each other) gives the Cauchy; a square
> (a², (a + b)², one thing kept) gives an even law; a product of two lines (ab, a² − b², the parts pulling apart) gives a
> law flat in a logarithm. Only the definite class gives a law over every way of standing, ends included.

So the question for a relation outside geometry is not "is there an angle?" but "what does its recombination keep?".

## Set-up

d/dt (a, b) = M (a, b), M = [[m₁₁, m₁₂], [m₂₁, m₂₂]] real. Write M = (tr M/2)·I + X, X = [[p, q], [r, −p]] traceless.
The kept form is Q(a, b) = det[(a, b), X(a, b)] = r a² − 2p ab − q b². Its discriminant Δ = p² + qr = −det X.
The share s = b/a runs over the whole projective line (signed, ∞ included): every way of standing, both orientations.
The folded share |s| on [0, ∞) is the series' one facing (§1).

## Predictions (each checked symbolically; numbers where given)

- **P1, the rate.** ds/dt = Q(1, s) = r − 2p s − q s², for every M. The trace drops out: a common growth or decay of both
  parts (damping, a total that grows) moves no share.
- **P2, Q is kept.** Q(e^{tX} v) = Q(v) for every v and t (det e^{tX} = 1, and Q(v) = ω(v, Xv) with ω the area form).
  Under the full M, Q is kept up to the common factor e^{t·tr M}, which no share sees.
- **P3, the weight.** A density ρ on shares is carried unchanged by the flow exactly when (ρ Q(1, ·))′ = 0, so ρ = C/Q(1, s)
  on each interval between zeros of Q(1, s), and no other. The finite map, not only the rate, keeps it: ρ(φₜ(s)) φₜ′(s) =
  ρ(s) for the three standard forms and for general X.
- **P4, fixed shares are where Q vanishes.** The flow's fixed shares are the real roots of Q(1, s) (with s = ∞ when q = 0).
  Δ < 0: none, Q definite, elliptic. Δ = 0: one, Q a square, parabolic. Δ > 0: two, Q a product of two lines, hyperbolic.
- **P5, only the definite class is a law over every way of standing.** ∫ over the whole projective line of ds/|Q(1, s)| is
  finite iff Δ < 0; then the law is the Cauchy whose centre and scale are the real and imaginary parts of z, the root of
  Q(1, z) = 0 in the upper half-plane, which is the share of M's complex eigenvector. In the other two classes the weight
  is not integrable at each fixed share.
- **P6, FWD's and HTS's three laws are three kept forms.** Q = a² + b² gives 1/(1 + s²), the turn's (a direction from two
  parts). Q = (a + b)² gives 1/(1 + s)², Bayes–Laplace, the sum share's (a split of a total): the recombination that keeps
  the total and moves amount between the parts, its one fixed share s = −1 off the facing, so on s ≥ 0 it is a proper law
  though not over every way of standing. Q = ab gives 1/s, the ray's (a product with no total). Jeffreys's
  1/(√s (1 + s)) is 1/Q(1, s) for no quadratic Q: no continuous recombination keeps it.
- **P7, time is the weight.** For a definite Q, the share at a time drawn evenly over whole half-periods has law exactly
  ∝ 1/Q(1, s) (time spent per unit share is 1/|ds/dt|). The damped oscillator x″ + 2γx′ + ω₀²x = 0 (γ < ω₀), its relation
  (x, x′), share s = x′/x: Q(1, s) ∝ s² + 2γs + ω₀², so x′/x sampled evenly in time is the Cauchy at z = −γ + iω_d,
  ω_d = √(ω₀² − γ²): **the centre is the damping and the scale the frequency; z is the oscillator's eigenvalue, its pole.**
  The decay of the amplitude changes nothing (P1). Checked symbolically, and numerically by quartiles of x′/x on an
  evenly sampled trajectory against −γ ± ω_d (within 10⁻³ of ω_d at 10⁶ samples).
- **P8, relations outside geometry, sorted by what they keep.** Each kept form checked from its equations of motion:
  - definite (Cauchy): a harmonic oscillator's (x, p/mω), keeping energy; a lossless LC circuit's (√C v, √L i); a spin's
    two amplitudes under a field across them (Rabi), keeping |α|² + |β|²; two field components under a polarization
    rotator, keeping intensity; two identical coupled oscillators' mode amplitudes trading energy; a lossless transmission
    line, where a reactive load x seen through electrical length βl is (x + tan βl)/(1 − x tan βl), relating itself.
  - a square (even law): a Galilean boost (t, x) ↦ (t, x + ut), keeping t, velocities adding; a free particle (p, x),
    keeping p; a transfer between two pools keeping their total, keeping (a + b)².
  - two lines (flat in a logarithm): a Lorentz boost (ct, x), keeping c²t² − x², fixed shares ±1 (light), weight
    1/(1 − β²), flat in rapidity; Bayesian updating of odds by a likelihood ratio, keeping ab, weight 1/s (Haldane's);
    two populations growing at different rates, keeping ab; squeezing of two quadratures; mixing toward a fixed
    composition, fixed at the target share and at s = −1.
- **P9, velocities are odds.** The Doppler factor k = √((1 + β)/(1 − β)) multiplies when boosts compose, and k² is the odds
  of (1 + β)/2. Relativistic velocity addition and a Bayesian update of odds are one recombination (hyperbolic), conjugate
  to scaling; rapidity is log-odds, halved. The three classes are the Cayley–Klein triad: Euclid's turns, Galilei's
  boosts, Minkowski's boosts (classical; Yaglom 1979).

## Kills

Each P is killed if its identity fails symbolically, or (P7) if a quartile of x′/x misses −γ ± ω_d by more than 10⁻³·ω_d
at 10⁶ samples. P5 is killed if a definite Q gives an infinite total or a square or a product a finite one over the whole
line. P6 is killed if any quadratic Q gives Jeffreys. P8 is killed for an example whose equations keep a form of
another class than the one listed.

## What is classical, what is the series'

Classical (R1650, R1619): the Möbius action of linear maps on ratios; the three classes of one-parameter subgroups of
SL(2, ℝ) and their invariant forms (Klein, Lie); invariant densities of a one-dimensional flow, ρ ∝ 1/v (Liouville); the
Cauchy family indexed by a point of the upper half-plane, equivariant under Möbius maps (Knight 1976; McCullagh 1996);
Haldane's prior (1932); the Cayley–Klein triad and its kinematics (Yaglom 1979); the damped oscillator's logarithmic
derivative. The series' part is the reading: the law of any relation is fixed by what its recombination keeps, so the
Cauchy can be predicted for a relation outside geometry from its equations alone, and its z is the recombination's
eigenvalue. Whether the assembly is stated is not searched here (R1619).

## Next

Step 2 (Tom's "yes", 18 Dec): a blind data test, one relation from each class, kept forms named and laws predicted before
any data are read, bands under R1668. Candidates: an oscillation's two quadratures (a tide band, or a ringing-down
resonator, where P7 predicts the Cauchy at its pole); a hyperbolic case (odds or growth, flat in ln s); a parabolic one.
Its own code and plan.

## Runs

**Run 1** (18 Dec 2026; `runs/kfm/kfm.py`, output `runs/kfm/run1.txt`, sympy 1.14, about 20 s). 39 of 41 checks pass; none
of the predictions' identities failed, but two checks failed on the script's form and are recorded as they came out:
- P1 to P6 pass as predicted. The rate is Q(1, s) for every M, the trace dropping out; Q is kept by e^{tX} (det 1); the
  finite map keeps 1/Q(1, s) for general X and for the three standard forms (rotation 1/(1 + s²), shear 1, scaling 1/s);
  the stationary density is C/Q(1, s) and no other; the discriminant of Q(1, s) is 4Δ. A definite Q has total π/ν
  (Δ = −ν²) over the whole line, its law the Cauchy at z = (−p + iν)/q, the share of X's eigenvector; a square or a
  product diverges at each fixed share. The transfer keeping the total keeps (a + b)², Δ = 0, Bayes–Laplace with total 1
  on s ≥ 0; Jeffreys is 1/Q for no quadratic Q.
- P7: the kept form of the damped oscillator is −(s² + 2γs + ω₀²) (P7a). On an RK4 trajectory (γ = 0.3, ω₀ = 2, 10⁶ even
  samples over 20 half-periods, the amplitude falling by e^{−9.5}) the quartiles of x′/x are −2.277343, −0.300016,
  1.677277 against −γ ∓ ω_d = −2.277372, −0.3, 1.677372: within 4.8·10⁻⁵ ω_d, the band 10⁻³ (P7c). **P7b failed on the
  script**: the symbols did not say ω₀ > γ, so sympy wrote the root as −γ ± √(γ² − ω₀²), which is −γ ± iω_d but was not
  matched as such.
- P8 passes for all thirteen examples, each in the class listed: the oscillator, the LC circuit, Rabi's real amplitudes,
  the polarization rotator and the coupled oscillators keep a multiple of a² + b²; the Galilean boost, the free particle
  and the transfer keep a square; the Lorentz boost (a² − b²), odds (ab), two growths, squeezing and mixing (fixed at
  the target share 3/2 and at −1) keep two lines. The transmission line's reactance is tangent addition in x and tan βl;
  the Lorentz weight 1/(1 − β²) is flat in rapidity.
- P9: Doppler factors multiply as boosts compose and k² is the odds of (1 + β)/2 (P9a, P9b). **P9c failed on the
  script**: sympy did not reduce atanh β − ½ ln((1 + β)/(1 − β)) to 0.

**Run 2** (18 Dec 2026; `runs/kfm/kfm2.py`, `runs/kfm/run2.txt`). P7b and P9c again, with what run 1's script left out:
ω₀ = √(γ² + ν²), so ω₀ > γ and ω_d = ν; and for P9c the two sides' derivatives (both 1/(1 − β²)) and their values at
β = 0. Both pass: −γ ± iν are the roots of Q(1, z) and the eigenvalues of M; rapidity is half the log-odds.

**Where it stands.** Every prediction holds; nothing is killed. The rule is checked: **a relation's share keeps the weight
1/Q(1, s), Q the form its recombination keeps; definite Q, the Cauchy, at z the recombination's eigenvalue; a square, an
even law; two lines, a law flat in a logarithm; only the Cauchy is a law over every way of standing.** FWD's three laws
are three kept forms (a² + b², (a + b)², ab). Relations outside geometry that turn their parts into each other (energy
between two quadratures, two amplitudes, two field components, two modes, a line's reactance) are predicted Cauchy from
their equations alone; relations that keep one part (Galilean velocities, a free particle, a total) an even law; relations
whose parts pull apart (relativistic velocities, odds, growth, squeezing, mixing) flat in a logarithm. A reproduction
throughout: every piece is classical (above); the series' part is the reading and the sorting. P7 is the bridge to data:
a damped oscillation's x′/x, sampled evenly in time, is the Cauchy at its pole, centre the damping and scale the
frequency, whatever the decay; step 2 can test that on measured ringing.
