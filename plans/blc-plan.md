

- **Run 10, the blind run of run 9's route** (17 Dec 2026; `runs/blc/fetch10.py`, `runs/blc/blc10.py`,
  `runs/blc/run10.txt`). **5 of 24 killed against none predicted: KI2u, KI1x, KI2x, KI4x, KI3y.** Run 9's route
  frozen (`route9`, asserted equal to `blc9.py`'s text); the six cones fetched after the prediction was committed, every
  strip equal to the archive's count.
  - **The members, fetched twice.** The first member lists, from VizieR's IDIA mirror, came back empty for NGC 1039
    and NGC 2451B and cut short for Alessi 34 (703 of 857 rows), with no error; a first pass of the script scored
    against them and was not taken as the run (the route reads no member, so its selections were the same; only the
    tallies against HR were wrong). `fetch10.py` now keeps a member list only when its rows equal the cluster table's
    N, asked of the CfA mirror by Name and then by position (10° about the centre, kept by the Name column: a query by
    Name finds no row of NGC_1039 on any mirror, and Alessi 34 has 20 members past 5°). All six then came whole.
  - | Cluster | Kept cell (n, score) | J, D (mas/yr) | Recovery | Purity | 4.74·|μ|/ϖ (HR) | Killed |
    | --- | --- | --- | --- | --- | --- | --- |
    | NGC 1039 (M34) | (98, 48, 53): 33, 5.74 | 7, 0.87 | 489 of 489 (100%) | 98.64% | 13.78 (13.79) | none |
    | Alessi 34 | (47, 42, 56): 19, 4.36 | 3, 0.44 | 104 of 177 (58.76%) | 99.09% | 17.48 (17.66) | KI2 |
    | BH 164 | (83, 52, 58): 74, 8.60 | 4, 0.96 | 200 of 205 (97.56%) | 96.48% | 25.91 (26.00) | none |
    | IC 4756 | (100, 31, 57): 23, 4.80 | 10, 0.81 | 349 of 353 (98.87%) | 95.28% | 11.52 (11.54) | none |
    | Mamajek 4 | (100, 60, 56): 40, 6.32 | 1, 1.08 | 111 of 132 (84.09%) | 98.31% | 45.75 (46.95) | KI1, KI2, KI4 |
    | NGC 2451B | (54, 57, 58): 113, 10.63 | 4, 1.03 | 266 of 277 (96.03%) | 86.35% | 18.58 (18.65) | KI3 |
  - **Every first read keeps the cluster's own cell or the one beside it**, all of its stars HR members but one in
    Alessi 34's, two in BH 164's and one in IC 4756's. NGC 1039, the richest of the twenty-five, did not set its own
    band narrow as M67 did (d50 5.26 mas/yr, D 0.87). NGC 2451B's first read is its own, not NGC 2451A's.
  - **The band ran narrow on the two poorest in their cones.** Alessi 34 has 95 members above probability 0.5 within
    R/2, Mamajek 4 71; at a field level of 0 or 2 a ring needs four stars or more to score 2, and their tails thin
    below that within a ring or three: D 0.44 and 1.08 mas/yr, 73 and 21 members outside it. Mamajek 4's motion pivot,
    the median of its kept cell (4.57, −20.87), lies 1.2 mas/yr from HR's (3.66, −21.67), half a 2.8° cell's width at
    22 mas/yr; its fine slot is two from HR's (KI1x) and its tangential speed 1.2 km/s off (KI4x). The strain written
    for a rich cluster was the other way.
  - **NGC 2451B's purity is 86.35%**: 43 non-members at its distance and motion; which they are was not checked.
  - **What it shows.** Frozen and blind, run 9's route finds all six clusters at the first read, three of them whole
    on every test (NGC 1039 100% and 98.64%, BH 164, IC 4756) and NGC 2451B but for purity; the band's stopping rule,
    a ring under two roots above the field, stops early where a poor cluster's tail thins to a few stars a ring and
    the field is empty. With runs 2 to 9: of twenty-five clusters, the route's first read keeps the asked cluster's own
    cell or the one beside it in twenty-two. A reproduction where it holds; no fix is proposed here.
