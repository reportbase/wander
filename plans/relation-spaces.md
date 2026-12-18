# A catalog of relation spaces

18 Dec 2026 (Tom, after KDT run 1: "is the data a relation space, more of one relation means less of the other", then
"we should catalog known relation spaces. just being related is not enough."; revised the same day after Tom: "I think
relation spaces are like h and v, different, but anchored to each other, cant have one without the other"). A working
note, no run; SPN R1688, R1689.

## Why a catalog

KDT tested KFM's kept form on three pairs and only one of them was a relation space. The tide's height and rate share one
energy: more of one is less of the other. Cs-134 and Cs-137 are two amounts decaying side by side, and a GPS station's
place and velocity are two amounts; their ratio is something we form, and nothing passes from one to the other (R1681:
buckets, not relation a and relation b). Any two quantities are related, and any two can be divided into a share. That is
not enough. This note fixes the test, lists the relation spaces physics knows by it, and names the pairs that fail it, so
that a test of the Cauchy picks its data from the list.

## The test (R1689, replacing R1688's first two points)

A pair (a, b) is a relation space when it is like h and v:

1. **Anchored: neither can be had without the other.** Each part is had only against its partner: an axis comes with the
   axis across it, a rate with the thing whose rate it is, an amplitude only relative to the other amplitude. Take one
   away and the other is no longer defined.
2. **Different.** The two are not two lots of the same stuff. Two pools of atoms, two populations, two instruments'
   outputs are two things, each had alone (buckets, R1681), even when a conservation law keeps their total: a kept total
   does not anchor them.
3. **The trade is named.** How the pair is recombined, and so, through KFM's kept form, the density map it keeps (R1687:
   the map, the data its paint): a turn keeps the Cauchy (a² + b² kept), a shear the even map (a square kept), a boost or
   a scaling a map flat in a logarithm (two lines kept).

R1688 asked for a whole kept by the physics and for one part's gain to be the other's loss. That was the wrong test:
two pools with a conserved total pass it and are buckets, and a place and its rate fail it and are anchored. Anchoring
decides whether a pair is a relation space; the trade decides the map; the two are independent. A turn can run between
two bodies (coupled pendulums beat energy between two things), and an anchored pair can be boosted, not turned
(an event's time and place, a particle's energy and momentum).

## Relation spaces: anchored pairs

| Relation space | a, b | Why anchored | The trade | Map kept | Measured data | In the series |
| --- | --- | --- | --- | --- | --- | --- |
| a direction | a vector's two components | each component is the vector against one axis, which comes with the axis across it | a turn | the Cauchy | KiDS shapes (e₁, e₂), seismic ground motion (north, east), the sky's directions | ISO, SMN, GSC, the direction runs |
| an oscillation | height (or place) and rate, x and p/mω | a rate is the rate of that height | a turn at ω (damping a common decay, moving no share) | the Cauchy | tide gauges, seismic normal modes, pendulums | KDT A: the Cauchy at i, nothing fitted |
| an LC circuit | √C·v and √L·i | the current is the voltage's rate, through C | a turn at 1/√(LC) | the Cauchy | ringing circuits; none public found yet | none |
| a two-level system | amplitudes α, β | only their ratio and relative phase are had | Rabi precession | the Cauchy (Born's weight the heat at one slope) | Rabi oscillations (ions, NMR, superconducting qubits) | SML, QRC, WVP, BNT, BWL |
| a precessing spin's transverse part | Mx and My | components of one magnetization | Larmor precession (T₂ a common decay) | the Cauchy | free-induction decays | none |
| polarization | Ex and Ey | components of one field | a rotator (optical activity, Faraday rotation) | the Cauchy | Faraday rotation measures | FRD |
| a beam splitter's two outputs, an interferometer | the two output amplitudes | two components of one state | a turn by the phase | the Cauchy | single-photon and neutron interferometry | WVP, DUO |
| reflection and transmission | r and t | both are the one interface's answer to one wave | the refractive index | the Cauchy on [1 : n] | Brewster and Fresnel measurements | BLS |
| two-flavour neutrinos | flavour amplitudes | components of one state | a turn at Δm²L/4E | the Cauchy | reactor and accelerator experiments | none |
| an event | time and place, ct and x | an event has both | a Lorentz boost (c²t² − x² kept) | flat in rapidity | (through the next row) | none |
| a particle along the beam | energy and momentum, E and p_z | both are the one particle's, E² − p_z² = m_T² | a boost | flat in rapidity, y | rapidity spectra in collisions (HEPData) | none |
| a free particle | place and momentum, x and p | a momentum is the rate of that place | a shear (p kept) | even in time | coasting bodies; a GPS station's place and velocity | KDT C: straight lines (killed on a noise band) |

## Buckets: related, and not relation spaces

| Pair | Why not |
| --- | --- |
| Cs-134 and Cs-137 in a sample (KDT B) | two isotopes, each had alone |
| a parent and its daughter, A and B in A ⇌ B, two pools at a constant transfer | two lots of atoms or charge, each had alone; their total is conserved, which does not anchor them |
| a split of a kept total read at random (FWD's P = (H₁² + H₂²)/(L₁² + L₂²)) | two totals; the share is formed |
| ice and ocean, two alleles, two prices, two populations | two lots, each had alone |
| two detectors' strains (LIGO H1 and L1) | two instruments, each had alone; the turn's weight appears in their ratio as the ratio of two normals does (classical), not because they are a relation space |
| two coupled pendulums, two balls after a collision | two bodies, each had alone; they trade by a turn all the same (the kept form is definite), so the Cauchy's numbers can appear between buckets |

## What the catalog says about the series' runs

The series' direction runs read relation spaces where the two parts are components of one thing (KiDS's e₁ and e₂,
seismic north and east, the sky), and buckets where they are two instruments (LIGO's H1 and L1), whose Cauchy numbers
come from the ratio of normals. The spin set, the interferometers, Fresnel and Faraday rotation are relation spaces, all
turned. KDT run 1 read two relation spaces (the tide, turned; the GPS station's place and rate, sheared) and one pair of
buckets (the caesium). No anchored pair that is boosted rather than turned has been read: a particle's energy and
momentum along the beam, flat in rapidity, is the one to read.

## For KDT run 2

Each class on an anchored pair: the tide again (a turn: the Cauchy at i); a particle's energy and momentum along the beam
(a boost: flat in rapidity, published spectra); a coasting place and its rate (a shear: even in time, its noise band sized
from the station's own published noise). The caesium leaves the test: it is two lots, each had alone. The datasets are to
be found and named, predictions written, before any is read.
