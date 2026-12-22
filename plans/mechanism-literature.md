# The mechanism: has it been put together before?

22 Dec 2026. Tom: "yes, search for it". The assembly of R1756 and R1757: two things of unknown size act on a
divider; which way they tip drives it to where they are level; the place is the read's unit, the thumb; and the read
is a ring of K equal shares of the Cauchy counted in it.

**How far this went.** Twenty web searches in one sitting, no book. Opened and read: the front page and first two
columns of Ward's patent and a museum note on steelyards. Read for us by an agent: one Microchip page on resolver converters. The rest
is known from search summaries only, and is marked so. It is a thin search. "Not found" means not found by it.

## Found

| Part | Where | How known |
| --- | --- | --- |
| A ratio from a level beam, neither weight known | Proportionate balances: "to proportion weights of materials without the need to determine absolute weight values" (Ward, US 4,792,002, 1988, naming patents back to No. 157,233) | read |
| A beam on a curved rocker, with no knife edge | the same patent | read |
| The fulcrum slid until the beam is level | the bismar (Jensen, *The Steelyard*, 2016); its second weight is known | read |
| A wall between two gases | the piston problem, a large literature on how it comes to rest; the pushes level is the easy half | summaries |
| A contact driven to a null by the imbalance itself | self-balancing bridges (Belcher, US 2,675,510, 1954) | summary |
| **A null loop that uses only the ratio of two signals and gives one of K equal places in a ring** | **tracking resolver converters (Analog Devices AD2S80A; 10 to 16 bits a turn)** | summary; Microchip's page read, which has the ratio and the tangent and not the null |
| The scale of a Cauchy found from slots that move with it | adjustable quantizers for location and scale (Farias and Brossier, arXiv 1310.6945) | skimmed |
| The scale a half-way point, answers as a share of it | I/(I + σ), σ the half-way level and moved by adaptation (Naka and Rushton's form) | summaries |
| The Cauchy from a turn; its family under scale and turn | the lighthouse; McCullagh 1992, 1996 | known before |

## The nearest: the resolver converter

Two signals come in, a and b, as a cosine and a sine. The converter holds a direction, compares it with the two, and
is driven by which way they are out until nothing is left over. Only the ratio of a and b counts, so both twice as
strong changes nothing. What it gives is one of K = 2ⁿ equal steps of the turn, the last next to the first. Equal
steps of the turn are equal shares of the Cauchy in b/a: that is one identity, s = tan θ. So the thing has been
built and sold for decades with a driver, a level, no sizes and a ring of K, and no page seen calls its steps the
Cauchy's.

It differs in four ways; the first is worked out in `plans/resolver-and-thumb.md`.

- **What is found.** Its ring is fixed and the null finds a *place* on it. In ours the null sets the *unit* and the
  ring is counted in that. At eight parts to two its answer is a slot near home; ours has the thumb half way round,
  always.
- **Its ring.** It is the whole turn, four facings, and past all b it goes on to a below 0. A read's ring closes at the
  join, and its slots are one quarter of the converter's.
- **What ties a and b.** They are the two parts of one turned thing, a² + b² its strength. The plank and the tube
  tie two things that need have nothing to do with each other, by a + b = 1.
- **What is said of it.** It is a way to measure an angle, and says nothing of what any read must be.

## Not found

- The two joined: a balance setting the unit of the Cauchy, and a ring of K equal shares counted in it.
- The balanced divider described as the Cauchy's scale, or its half-way point.
- The statement that a ratio is the one thing free once both ends are kept, so that the driver has just one job. The
  mathematics is elementary (a linear map keeping 0 and ∞ is a change of unit); the use was not found.

## What it says

No part is new, and the joining is a small step from the resolver converter: hold the ring still in b/a and move the
unit. Say the assembly was "not found on a thin search, the nearest a tracking resolver converter", never that it is
new, and name the converter wherever the mechanism is offered as ours. No new number (R1698).

Not opened, and worth opening first: the AD2S80A data sheet and Analog Devices' tutorial MT-030 (its site
refused us);
the work on ratio detectors in radar (monopulse); adaptation to a changing background, where the half-way level
moves.
