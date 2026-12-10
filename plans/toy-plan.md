# TOY: a world where only the smallest things read, and every pull is their reads summed

*Plan and predictions written 10 December 2026, before the script was written or run (Claude; Tom: "Seems like we could
create a toy experiment that could show the idea could work", then "Yes"). A simulation, not evidence: under the
standing rule only measured data or exact mathematics count. What it can show is that R1621 (the smallest thing faced,
a take its composite's faces summed) is coherent, reproduces Newton's pull and shell theorem from reads alone, and what
it costs. Nothing above the "Runs" line is edited after the run.*

## The toy

Units: G = 1, density 1, the source's radius a = 1.

- **A smallest thing** is a point p with a facing n. It reads through its face only, at K addresses: K directions drawn
  with density proportional to its face's weight w(n, u) (the focus: more addresses where the face looks). Two faces,
  run side by side: the spin's, w = (1 + n · u)/2, reaching the whole sphere (total W = 2π); Lambert's, w = max(0, n · u),
  cut off at its hemisphere (W = π). Its read is the vector (W/K) Σ paint(u_k) u_k.
- **The paint** is the source's play, the mass met along each direction per unit of the stage's spread: for a uniform
  ball, the chord the ray cuts through it (density × chord); for a thin uniform shell, 1/cos ψ, the obliquity where the
  ray meets it (surface density × area per solid angle ÷ distance²). Nothing in the toy computes a pull, an inverse square
  or a distance law; the reads see only whether and how a ray meets the source.
- **A composite** is N smallest things at random points in a ball of radius 0.1, with facings either in balanced pairs
  (n and −n, n random) or independent at random. Its take is the sum of its parts' reads.

What the arithmetic says the expectation is (written before the run): for a face averaged to the constant W̄ over the
facings, the expected take of a uniform ball is W̄ · N · M/D² toward it, Newton's pull with M = 4π/3 (the integral of
chord · u over directions is the Newtonian field); W̄ = ½ for balanced spin pairs.

## Predictions

- **T1, Newton from directions alone.** Balanced spin pairs, N = 20,000, K = 2,000, the ball at D = 10, 20, 40, 70, 100:
  the take points at the ball (angle off under 0.02 rad at every D) and its size matches ½ · N · M/D² within three
  standard errors (from the spread over the parts) at every D; the log-log slope over the five is −2 ± 0.03.
- **T2, the shell theorem from faced reads.** A thin shell of radius 1 round the composite, the composite's centre at 0,
  0.3 and 0.6 of the radius: balanced spin pairs give a take zero within three standard errors at all three places. A
  single smallest thing alone does not: at the centre its expected read is (2π/3) n for both faces (spin: ½∫(n · u)² dΩ;
  Lambert: ∫ over its hemisphere of (n · u)²), along its facing, measured within three standard errors (K = 2,000,000
  for the one part). The smallest thing feels the shell in its face; the composite
  does not.
- **T3, the faces' residue.** Expected take magnitude over 2,000 source directions (far field, exact per part, no
  addresses): the spread (max − min)/mean for independent random facings falls as N^(−½) (fitted exponent −0.5 ± 0.05
  over N = 10, 100, 1,000, 10,000) for both faces; for balanced spin pairs it is 0 to 10⁻¹²; for balanced Lambert pairs
  it is not 0 and also falls as N^(−½) (exponent −0.5 ± 0.05). (A reproduction of RAD S6 and SML P5–P6 inside the toy.)
- **T4, the cost of the cull.** At fixed N and K the relative standard error of the ball's take grows with D, because a
  far ball falls between addresses: log-log slope +1.0 ± 0.1 over D = 10 to 100 (the error ∝ D/(a√(NK))), so holding
  precision needs N·K to grow as D². The reads cull; their sum does not.
- Kill **KT**: any of T1–T4 outside its bounds.

## Runs

(Results below this line.)

### Run 1 (10 December 2026)

`runs/toy/toy.py` → `runs/toy/toy.txt` (numpy, seed 20261210, about 60 s; 4 × 10⁷ addresses per ball distance). T1–T3
hold; **T4 killed (KT)**. A simulation: it shows the idea coherent, not that nature works this way.

- **T1 holds.** The take pointed at the ball to 6 × 10⁻⁶ to 3.5 × 10⁻⁴ rad; its size against ½ · N · M/D²: 1.0079,
  0.9770, 0.9976, 1.0233, 1.0558 at D = 10, 20, 40, 70, 100 (z +1.48, −2.99, −0.17, +0.97, +1.61; D = 20 inside three by
  0.01); log-log slope −1.9785, inside −2 ± 0.03. No inverse square was put in: the reads see only the chord a ray cuts.
- **T2 holds.** Inside the shell, at 0, 0.3 and 0.6 of its radius, the composite's take is zero within 0.1 standard
  errors (each standard error about 1% of what 20,000 unbalanced reads would give). One smallest thing alone at the
  centre reads (2π/3) n along its facing, for the spin face and for Lambert's, within 1.6 standard errors: the part feels
  the shell in its face, the composite does not.
- **T3 holds.** Random facings: spread 0.625 → 0.018 (spin) and 1.566 → 0.047 (Lambert) from N = 10 to 10,000, exponents
  −0.515 and −0.507; balanced spin pairs 7 × 10⁻¹⁶; balanced Lambert pairs 1.001 → 0.034, exponent −0.493.
- **T4 killed.** The take's relative standard error at fixed N·K grew as 0.0053, 0.0079, 0.0140, 0.0236, 0.0329 over
  D = 10 to 100, log-log slope 0.80, outside 1.0 ± 0.1. The cost grows with distance, but more slowly than D over this
  range. The D¹ law was the far limit, where the ball falls on a vanishing share of addresses; at D = 10 to 100 the ball
  still covers enough of each focused face's addresses, and the chord's own spread adds a part that does not grow with D.
  Whether the slope reaches 1 farther out was not tested.
