# OCD: one curve on data, the total gives the mass

29 Nov 2026. SPN R1302. Tom: "1 2 3", to three next steps; this is the first: check R1300's "one curve" (the width
the mass's distance, the total the mass, the height what is felt at the foot) on a measured profile.

## The question

R1300 says gravity's Cauchy on a plane has a total, 2πG·M (for a line mass, 2πG·λ per metre of length), that needs
neither the depth nor the shape (Gauss's law; Hammer 1945; Blakely 1995 §3.4). On a measured profile the total is never
over the whole line: the profile is finite, and the processing removes a regional trend fitted to its ends, which takes
part of the tails. How much of "the total gives the mass" survives that, and does the mass so read agree with the
tunnel's missing mass worked out from its built size and the clay's measured density, with no gravity used?

## Data

Březno railway tunnel, the two profiles of FCL run 11 (Blecha and Mašín, preprint sha256 `ad85f96e…e3680f0c`, the 42
values read from its Figure 2 and already in `runs/fcl/fcl11.py`; mean square error 0.004 mGal; 5 m spacing, 0–100 m;
the authors removed a straight line fitted on 0–20 m and 80–100 m). From the paper's text, independent of the gravity:
inner cross-section 43.7 m², concrete lining 0.6 m on the walls and vault and 1.2 m on the invert, lining density
2300 kg/m³; clay natural density 2170 kg/m³ by triple weighing (which the paper says overestimates), the other two
methods lower by up to about 150 kg/m³ (its Fig. 3, not tabulated). Roof and floor below the ground: P1 12.5 and 20 m,
P2 13.5 and 21 m.

## The independent mass (worked out before the run)

Equivalent inner radius √(43.7/π) = 3.73 m, perimeter about 23.4 m, of which about 4.4 m is invert. Lining area
0.6·19.0 + 1.2·4.4 = 16.7 m², up to about 18.5 m² with the corners: so the excavated area is 60.4–62.2 m². The missing
mass per metre is λ = ρ_clay·A_exc − 2300·A_lin. With ρ_clay from 1950 to 2170 kg/m³: λ from 75 to 97 t/m (low:
1950·60.4 − 2300·18.5 = 75.2; high: 2170·62.2 − 2300·16.7 = 96.6). The 2.5-D model's ends (130 m and 1630 m to the
portals) change nothing, by the paper's own statement.

## The method (no fit for the depth)

λ_direct = −∫y dx / (2πG·F), the integral by the trapezoid over the 21 stations, and F the share of a unit line mass's
total that survives the same 0–100 m window and the same end-line removal, computed for the line at the built
mid-height (16.25 m, 17.25 m) under x₀. x₀ is FCL run 11's fitted place (51.64 m, 47.67 m): a place, not a depth.
No depth or amplitude from a gravity fit enters.

## Predictions (committed before the run)

- **O1.** λ_direct for each profile within [60, 110] t/m (the independent range widened by 20% for the lining's shape
  and the reading from the figure). My expectation, for the record: P1 inside, P2 likely below (FCL run 11's amplitude
  fit gave P2 only 49 t/m).
- **O2.** The depth leaks in only through the window: λ_direct with F computed at the roof depth and at the floor depth
  differs by no more than 15%.
- **O3.** The height then follows: the peak predicted as 2Gλ_direct/d (d the built mid-height) within 25% of the
  observed minimum (−0.0455 mGal P1, −0.0431 P2), after the same end-line removal applied to the prediction.
- **O4 (reported, no kill).** The window's share F, and λ_direct against FCL run 11's fitted A/(2G) (78.1, 48.9 t/m).

Kill: any profile outside its O1–O3 bound.

## Runs

(below this line, written after the run)

### Run 1 (`runs/ocd/ocd.py`, output `runs/ocd/ocd-run1.txt`; under a second)

| | total (mGal m) | window share F (mid / roof / floor) | λ_direct (t/m) | roof–floor swing | predicted peak vs observed |
|---|---|---|---|---|---|
| P1 | −1.502 | 0.502 / 0.598 / 0.420 | 71.4 ± 4.2 | 35.6% | −0.0491 vs −0.0455 (+8%) |
| P2 | −1.220 | 0.477 / 0.570 / 0.399 | 60.9 ± 4.4 | 35.8% | −0.0384 vs −0.0431 (−11%) |

- **O1 not killed.** 71.4 and 60.9 t/m, inside [60, 110]; both below the independent 75–97 t/m (P1 by 5%, P2 by 19%).
  P2's total gives 61 t/m where FCL run 11's amplitude fit gave 49: the total does better than the fit there.
- **O2 KILLED.** The swing is 36% on both profiles, against my 15%. The 100 m window and the end-line removal keep only
  about half the line's total (F ≈ 0.5 at the mid-height), and that half depends on the depth: roof 0.60, floor 0.42.
  My bound took the window's cut of the tails ((2/π)·atan(50/d), 0.80 at 16 m) and missed how much the regional line
  fitted to the ends removes on top of it (another ~0.3 of the total). Killed by my set-up's estimate.
- **O3 not killed.** The height from the total and the built depth, 2Gλ/d, lands within 8% and 11% of the observed
  peaks.

### What run 1 shows

On a real profile "the total gives the mass with no depth" survives only in principle. Gauss's law needs the whole
line; a 100 m profile with its ends used for the regional keeps half the total, and which half depends on the depth.
With the built depth supplied, the total gives the missing mass to 5% (P1) and 19% (P2) of the independent figure, and
then the height follows to about 10%. So in data the three numbers of R1300's curve are not independent: the width is
needed to correct the total. Hammer's method is used on surveys much wider than the anomaly for that reason.

*27 December 2026, from the physics paper's cold reading (`plans/physics-cold-7.md`, `runs/physics-cold/seventh.py`,
part 2): the clay was measured three ways, and the "up to about 150 kg/m³" is the gap between the two lower ones, not
from the highest. At the tunnel's level, read by eye off the source's Figure 3, they are about 1,720 kg/m³ (logged in
the borehole, which the authors take for the nearest), 1,860 (by water content) and 2,170 (by weighing, which they take
for too high), and make 61 to 68, 70 to 77 and 89 to 97 t/m. So the 71 and 61 come to what the log makes. O1's verdict
stands: it was not killed by the range it was set, and would not be by the log's.*
