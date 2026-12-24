# NTS: the nexus between two streams

*Plan, predictions and kills written 24 December 2026, before the run's script (Claude; Tom: "what's next", then "plan
the nexus between two streams"). The code was checked free first (no `plans/nts-plan.md`, no `runs/nts/`, no NTS in SPN
or `docs/files.md`). Nothing above the "Runs" line is edited after a run.*

## The question

Tom, earlier (OWJ): "a dynamically discovered j seems an interesting way to synchronize the discreet and continuous.
with no free parameters, and relation space than naturally could find the Nexus between two continuous streams." Every
cycle so far has read one stream. Here a cycle reads the relation between two amounts, a and b, their share b/a on the
stage, by the moved pivot (RTM's V), its depth set by its own count at its own J. A share is told only against another
(R1758): one stream alone has a place only against something held fixed, so the baseline is the same cycle reading a
against a fixed unit. When the two streams share a moving part, does it cancel in the relation, so that the cycle holds
deeper on the relation than on either stream?

## The streams

Two amounts with a shared part and their own parts: ln a = c − L/2 and ln b = c + L/2, c a walk with step σ_c a act (the
shared part), L = ln(b/a) a walk with step √2·σ_i (the two own parts, σ_i each, differenced). L starts at ln 3, c at 0.
The relation's place on the stage is u = (2/π) atan(b/a) = (2/π) atan(e^L), the equal-heat share, home at 0 and the
horizon at 1, the nexus a = b at ½; the baseline's is u_a = (2/π) atan(a). Neither is a direction round a ring: a and b
stay positive, so the stream never reaches the join. The shared part leaves L alone: the relation cancels it exactly, by
construction.

## Worked first

A share u = (2/π) atan(e^X) moves by du = (1/π) sech(X) dX. So the relation's step in u, at the act, is σ_r(t) = √2·σ_i
· sech(L)/π, and the baseline's is σ_a(t) = √(σ_c² + σ_i²/2) · sech(ln a)/π. The settled first-passage law (MBY) gives
the depth n*(σ) = −¼ log₂ 6 − ½ log₂ σ for a step σ held still; here the step changes slowly as the stream wanders, so
the law's depth is n*(σ(t)) taken act by act and averaged over the settled acts. That average is computed from the
streams alone, before any cycle reads them, and printed beside the depths.

At the start (L = ln 3, a = 1/√3) sech(L) = 0.6 and sech(ln a) = 0.866, so with the shared part ten times the own parts,
σ_c = 10σ_i, the relation should hold deeper than the baseline by ½ log₂(0.866·√100.5 / (0.6·√2)) = 1.68 bits; with no
shared part, σ_c = 0, shallower by 0.24 bits, since the relation carries both own parts and the baseline only half of
them. The streams wander, so the gap is taken from the act-by-act law, not from the start.

## Measured

`runs/nts/nts.py`: own parts σ_i = 10⁻⁴, 10⁻⁵, 10⁻⁶; shared part σ_c = 10σ_i and σ_c = 0; five seeds; the relation cycle
and the baseline cycle on the same streams; 4,000,000 acts, the last 2,000,000 settled. RTM's moved-pivot cycle,
unchanged. Kept: the depth each act, the law's depth each act, and the distance from the record to the stream.

## Predictions

- **N1 (the relation holds its own law).** The relation cycle's mean depth lies in [n̄* − 0.5, n̄* + 0.25], n̄* the
  act-by-act law averaged, at each σ_i, with and without the shared part.
- **N2 (so does the baseline).** The baseline cycle's mean depth lies in its own [n̄* − 0.5, n̄* + 0.25] at each σ_i,
  with and without the shared part.
- **N3 (the shared part cancels).** With σ_c = 10σ_i the relation holds deeper than the baseline at each σ_i, by the
  laws' gap to within 0.75 bits (the two bands' widths together).
- **N4 (the record holds the stream as before).** On the relation, the root mean square of e/w over the held settled
  acts lies in [0.2176, 0.2887] at each σ_i, with and without the shared part (RTM W2's band, worked there).

Reported, not predicted: the gap without the shared part against the law's; the share of acts the relation spends on
each side of the nexus; the record's error in u.

## Kills

N1 or N2: a cycle on a share of two amounts is not held to the first-passage law at the step its share moves, the law
met on one direction not carried to a relation. N3: what two streams share does not leave the cycle's depth, and reading
a relation gains nothing over reading against a fixed unit. N4: the record does not hold the stream in the first-passage
shape on a relation.

## What it cannot show

The series' own model, Gaussian steps in the logarithm of each amount, the shared part put in by construction; the
closure on J a premise. That a relation cancels a common factor is classical (a ratio of two amounts scaled alike is
unchanged; common-mode rejection); what is tested is whether the cycle's depth follows it with nothing told. Nothing of
which streams in the world share a part.

## Runs
