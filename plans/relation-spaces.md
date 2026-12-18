# A catalog of relation spaces

18 Dec 2026 (Tom, after KDT run 1: "is the data a relation space, more of one relation means less of the other", then
"we should catalog known relation spaces. just being related is not enough."). A working note, no run; SPN R1688.

## Why a catalog

KDT tested KFM's kept form on three pairs and only one of them was a relation space. The tide's height and rate share one
energy: more of one is less of the other. Cs-134 and Cs-137 are two amounts decaying side by side, and a GPS station's
place and velocity are two amounts; their ratio is something we form, and nothing passes from one to the other (R1681:
buckets, not relation a and relation b). Any two quantities are related, and any two can be divided into a share. That is
not enough. This note fixes the test, lists the relation spaces physics knows by it, and names the pairs that fail it, so
that a test of the Cauchy picks its data from the list.

## The test

A pair (a, b) is a relation space when all three hold:

1. **One whole, kept by the physics.** a and b are two parts of one thing whose size a conservation law or the thing's own
   make keeps (energy, probability, a number of atoms, a lossless beam's power), not a total we make by adding two
   independent amounts. Dividing by a + b after the fact does not make a whole.
2. **What one gains the other loses.** In the kept measure, more of a is less of b with nothing added: a + b = 1 in
   amounts (the chord) or a² + b² = 1 in amplitudes (the arc; the same chord in energies or probabilities, R1618).
3. **The trade is named.** How the parts pass into each other: a transfer of amount, or a turn of amplitudes. KFM's kept
   form then names the density map the trade keeps (R1687: the map, the data its paint): a turn keeps the Cauchy
   (a² + b² kept); a transfer at a constant rate keeps the even map in the share of the whole ((a + b)², Bayes–Laplace);
   a transfer in proportion (first-order exchange, decay into a stable daughter) keeps a map flat in a logarithm of the
   share, fixed at the end it runs to.

Tiers: **strict**, the whole kept by a conservation law; **by the model**, kept only because a model holds it fixed (a
population of fixed size); **not**, buckets.

## Relation spaces in amplitudes: the parts turn (the arc; the Cauchy on the slope)

| Relation space | a, b | The whole kept | The trade | Tier | Measured data | In the series |
| --- | --- | --- | --- | --- | --- | --- |
| an oscillator's energy | height (or place) and rate, x and p/mω | energy | a turn at ω | strict (damping a common decay, moving no share) | tide gauges (NOAA), seismic normal modes (IRIS), pendulums | KDT A: the share the Cauchy at i, nothing fitted |
| an LC circuit | √C·v and √L·i | stored energy | a turn at 1/√(LC) | strict | ringing circuits in a lab; none public found yet | none |
| a two-level system | amplitudes α, β | probability, ∣α∣² + ∣β∣² = 1 | Rabi precession | strict | Rabi oscillations (ions, NMR, superconducting qubits) | the spin set (SML, QRC, WVP, BNT, BWL): Born's weight the heat at one slope |
| a precessing spin's transverse part | Mx and My | the transverse magnitude (T₂ a common decay) | Larmor precession | strict | free-induction decays | none |
| polarization through a rotator | Ex and Ey | intensity | a turn by optical activity or Faraday rotation | strict (lossless) | Faraday rotation measures | FRD |
| a lossless beam splitter or interferometer | the two output ports | power | a turn by the phase (cos², sin² of half of it) | strict | single-photon and neutron interferometry | WVP, DUO |
| reflection and transmission at a lossless interface | r and t amplitudes | power, R + T = 1 | Fresnel, the refractive index | strict | Brewster, Fresnel measurements | BLS |
| two coupled modes | the two modes' amplitudes | energy | beating, a turn at the coupling | strict (weak coupling) | coupled pendulums, directional couplers | none |
| two-flavour neutrino oscillation | flavour amplitudes | probability | a turn at Δm²L/4E | strict in the two-flavour limit | reactor and accelerator experiments (KamLAND, T2K) | none |
| an elastic collision of equal masses | the two outgoing velocities | kinetic energy, the outgoing velocities at a right angle | the cut angle | strict (no loss) | pool, the series' engine | the pool engine (R1604) |

## Relation spaces in amounts: the parts pass amount (the chord)

| Relation space | a, b | The whole kept | The trade | Map kept | Tier | Measured data | In the series |
| --- | --- | --- | --- | --- | --- | --- | --- |
| decay into a stable daughter | parent and daughter atoms | the number of atoms | in proportion to the parent | flat in time; flat in ln(1 + D/P) | strict | in-growth measured on one sample; Rb–Sr and K–Ar isochrons (a sample's age, not its time series) | none |
| a reversible first-order exchange, A ⇌ B | the two forms | the number of molecules | in proportion to each | flat in a logarithm about the equilibrium share | strict (closed) | relaxation kinetics | none |
| a constant transfer between two pools | the two pools | their total | at a constant rate | even in the share of the whole (Bayes–Laplace in a/b) | strict (closed) | a battery's charge delivered and remaining at constant current; an hourglass | none |
| a split of a kept total, read at random | the two parts | the total | none (each sample a split) | the sum share's, Bayes–Laplace | strict where the total is a conserved one | FWD's split of two totals (P = (H₁² + H₂²)/(L₁² + L₂²)) | FWD: the sum share's, as read |
| water between ice and ocean | ice mass and ocean mass | the water | melt and freezing | not predicted: the rate is set by climate, no kept form | strict | GRACE, sea level | none |
| two alleles at a locus | their counts | the population | selection multiplies odds; drift | flat in log-odds under selection | by the model (a population of fixed size) | allele-frequency series | none |

## Not relation spaces: related, but buckets

| Pair | Why not |
| --- | --- |
| Cs-134 and Cs-137 in a sample (KDT B) | two amounts, each decaying on its own; nothing passes between them; their sum is not kept |
| a place and a velocity (KDT C) | two amounts; the place grows and takes nothing from the velocity |
| two detectors' strains, two populations growing apart, two prices | independent amounts; a ratio formed, no whole kept |
| a vector's two components when its length is not kept | a direction can be read from them (FWD), but the length varies from sample to sample, so more of one is not less of the other; the share is a relation space only where the length is kept or set aside by the read's own drawing (V = H, R215): flagged, not settled |
| the odds of two independent counts | two counts, no whole; the share is ours |

## What the catalog says about the series' runs

Most of the series' Cauchy runs on data read a **direction** (LIGO, KiDS, seismic noise, the sky): a relation space only
in the flagged sense, the length set aside by the read. The strict relation spaces it has tested are the spin set,
interferometers, Fresnel, Faraday rotation and the tide (KDT A); every one of them is in amplitudes, the parts turning.
Only the tide was read for the Cauchy's own numbers on the slope (KDT A, with nothing fitted). No strict relation space in amounts has been
tested: the chord with its parts passing amount is untried, which is where a KDT run 2 should go.

## For KDT run 2

Each class on a strict relation space: the tide again (amplitudes, a turn); a decay into a stable daughter or a
first-order exchange measured as a time series on one sample (amounts, in proportion); a constant transfer between two
pools, such as a battery's charge at constant current (amounts, at a constant rate). The datasets are to be found and
named, predictions written, before any is read.
