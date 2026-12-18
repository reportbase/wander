# The cycle as information: the write as erasure, and what is already measured

17 Dec 2026 (Tom: "let's move away from tests for now.   lets focus on the information theory", then "proceed as
suggested", to: B, the write as erasure, Landauer set against "keep one end, forget the other"; then A, one page
gathering bits per slot, the price of a bit and entropy per pass). A working note, written plainly (R1203): no run, no
code, no prediction. Everything below is either an identity, a result already measured under its own code (cited), or a
reading, marked. Nothing here is new physics; what may be ours is the assembly, as far as searched (R1619, R1650).

## Part B. The write as erasure

### What the series already says (OBP run 1, essay 42)
- The handover without its record is two-to-one: each state T(s) has two preimages, one on each side of the corner.
- What one pass forgets is H(b₁ | T(s)) = 1 − [KL(ν‖μ) − KL(T#ν‖μ)]/ln 2, the chain rule of relative entropy. Under
  the Cauchy, μ, it is exactly one bit (each preimage carries half the heat, h(a)/T′(a) = ½h(y)); under Bayes–Laplace
  0.972, Jeffreys 0.764, a quartile-matched log-normal 0.977. LIGO and KiDS forget a whole bit within 3·10⁻⁵ and
  1·10⁻⁴.
- Landauer's kT ln 2 "falls where a kept bit is let go", the read keeping nothing to erase and the write keeping:
  marked a reading, no heat measured.

### What the classical thermodynamics of information adds
The pieces, all classical:
- **Landauer (1961):** a logically irreversible step, many-to-one on the states, costs at least kT ln 2 for each bit
  of the entropy it removes.
- **Bennett (1973, 1982):** any computation can be made logically reversible by keeping a record of what would be
  lost; measurement itself can be done reversibly; the cost falls only when the record is erased (the resolution of
  Maxwell's demon, with Szilard 1929).
- **Sagawa and Ueda (2009), del Rio, Åberg, Renner, Dahlsten and Vedral (2011):** measurement and erasure together cost
  at least kT ln 2 times the information gained; a record correlated with what is kept can be erased at the cost of its
  *conditional* entropy given that, kT ln 2 · H(record | side information), which can be less than its own entropy.

Set against the cycle, each step lands in one place:

| The cycle's step | Map on the states | Thermodynamic place |
| --- | --- | --- |
| The read (the sweep given whole) | none: nothing kept, nothing lost | Bennett's reversible measurement: no bound |
| The write with its record (s ↦ (b₁, T(s))) | one-to-one | logically reversible: no bound |
| The record let go ((b₁, T(s)) ↦ T(s)) | two-to-one | Landauer's step: at least kT ln 2 · H(b₁ ∣ T(s)) |

So "keep one end, forget the other" splits in two. Keeping one end is the write, and it is reversible as long as the
record is held: the handover with its bit is undone exactly in fractions (CBU run 6, CNS run 2: 1 + y² a rational square
on what a doubling leaves, 4,000 slopes read and written back). Forgetting is a separate act, the record's erasure, and
only there does a Landauer cost sit. The series has said this already in words (essay 42's "not the read … and not the
write"); the table is the same sentence put into Bennett's terms.

### What the Cauchy adds: the record is incompressible
Here the series says something the classical pieces do not say together. The conditional form of Landauer's bound
(del Rio et al.) prices erasure by what the record holds *beyond* what the kept state already carries about it. The
cycle's own identity gives that, for any number of passes, by the same chain rule as OBP's single pass:

  H(b₁ … bₙ | Tⁿ(s)) = n − [KL(ν‖μ) − KL(Tⁿ#ν‖μ)]/ln 2.

(Checked numerically for this note, not as a run: under Bayes–Laplace the conditional entropy by direct sum over the
2ⁿ preimages and by the right-hand side agree to 2·10⁻¹¹ at n = 1 to 4: 0.97169, 1.96805, 2.96774, 3.96772.)

Read in Landauer's units:
- **Under the Cauchy** the right-hand side is n exactly: the kept state says nothing of the record, the record's n bits
  are fair and independent (CBU, the bits fair because the Cauchy is the doubling's invariant law), and erasing n passes'
  record costs at least n kT ln 2, with no saving from the state and none from compressing the record. Every bit written
  is a whole bit to let go.
- **Under any other law** the record is short of n by at most KL(ν‖μ)/ln 2 in total, whatever n: 0.0323 bits for
  Bayes–Laplace (the sum converges, 0.97169 → 3.96772 is 0.0323 short at n = 4), 0.543 for Jeffreys, 0.0409 for the
  log-normal. That is the most any erasure, however clever, can save on an endless record. The lean is a one-time
  allowance, spent in the first passes (OBP: about sixteenfold a pass for Bayes–Laplace), after which every pass costs a
  whole bit again.

So the price of letting go is fixed, not by the cycle's mechanics, which are the same under every law, but by the law on
the stage: the Cauchy is the one law under which the record and the state share nothing from the first pass on. This is
the thermodynamic face of the statement CBU and OBP make in information terms (the Cauchy the law the doubling keeps and
goes to), and it moves the premise, as R1645 and R1649 say, rather than removing it.

### What stays open, plainly
- **No heat is in the series.** kT ln 2 needs a temperature, a bath and a physical carrier of the record. The cycle has
  none of these: they are the play's (the paint), never the stage's (R1560). The table above is a placement, a reading;
  no number in it is a measured energy.
- **Whether anything erases.** The cycle as written never lets a record go: R1620's "time counted in cycles, between
  acts, where the writes are" and R1607's "the world's state is the record of its writes" both keep the record. If
  nothing is erased, Landauer's bound is never paid, and the cycle is reversible end to end (Bennett's picture). Who holds
  the record is open (R1664); whether the universe erases is not a question the geometry answers.
- **The read is free, by construction.** A read keeps nothing (R1644), so it has no Landauer cost. Sagawa and Ueda's
  measurement cost appears only once a read's result is *stored*, which is the write. This matches the series' split
  and is not evidence for it.
- **A test would need a carrier.** A physical memory whose bit is written by a handover on a measured stage (a
  Szilard-type engine, a colloidal bit in a double well) could ask whether its erasure cost tracks H(b | state) as the
  stage's law changes. That is experimental thermodynamics, not something the series can run; noted, not planned.

## Part A. One page: bits per slot, the price of a bit, entropy per pass

Three layers, each a result already recorded, with its classical source. The series' claim is the assembly: one stage,
one cycle, and these numbers as its bookkeeping.

### Layer 1: what a read of K slots holds (capacity)
| Result | Value | Where measured | Classical source |
| --- | --- | --- | --- |
| K equal-heat slots of the Cauchy carry log₂ K bits | within 3·10⁻⁵ to 2.6·10⁻⁴ bits, K = 2 to 64 | BIT run 1 (LIGO, KiDS) | the quantile quantizer: equal-probability cells maximize entropy (Shannon) |
| The chord's rational slots (no π) | all but 0.0310378 bits in the limit, (4G/π − ln π)/ln 2 (EUC E0) | BIT run 1 | the same, at a lay not equal in heat |
| One sweep leaves one bit; a word of log₂ K bits is a synthesis of log₂ K sweeps | 47 of 47 bits exact; one byte bit for bit by parallax and by the handover | WRI run 1, DGT run 1, BYS run 1 | the chain rule of entropy |
| A word's holding as K grows: one read, three, six | 0.69–0.78, 0.98–0.99, 1.000 of the likelihood's information | CRS run 2 (Auger) | grouped Fisher information; Sheppard |
| K's reach and step | span (2K/π)², corner step π/K; about 0.234 K² parts | R1662, KAL | slot edges H·tan(jπ/2K) |
| Packing tighter than equal heat | K = 256 at half the corner step holds 5.15 bits, not 8 | R1663 | entropy of unequal cells |

### Layer 2: the price of a bit (what one comparison costs against the full number)
| Result | Value | Where measured | Classical source |
| --- | --- | --- | --- |
| The median against the mean of ln s, under the turn's weight | 8/π² = 0.811 each, equally efficient | BTL run 1; AUG run 1 (variance ratio 0.80–0.83) | the sign test's efficiency (Pitman) |
| A power law's index from one bit a window | variance ratio 0.69–0.78, as the formula says | CRS run 1 (Auger) | Hill; the likelihood |
| One bit an event on a tail | 49.6 against the likelihood's 47.9, 0.56σ | XTL run 1 (Auger hybrid) | about half the information, a single split |
| The turn's own score held rational | 10% tighter than the bit, 0.909 against √8/π = 0.900 | BTL run 1 | Robbins–Monro; the score |
| K slots in a loop | efficiency sinc²(π/2K); at K = 16 equal to the turn's score | BTL run 2, KAL | quantization loss |
| What memory buys | a gear of a few bits in the write: slew four to five times the filter's | BTL runs 3–5 | the constant-gain Kalman filter |

### Layer 3: entropy per pass (what the cycle produces and forgets)
| Result | Value | Where measured | Classical source |
| --- | --- | --- | --- |
| The stretch per pass | ln 2 exactly, by a rational identity on slopes; LIGO 0.229% under, KiDS 0.016% over | OBP run 1 | the doubling's Lyapunov exponent; Kolmogorov–Sinai; Shaw 1981 |
| The Cauchy kept and gone to | the bits fair and independent; every law carried toward it, relative entropy never rising | CBU, OBP | Boole 1857, Letac 1977, Chin–Jung–Markowsky 2019; data processing |
| The lean of a rival | its KL to the Cauchy: Bayes–Laplace 0.0323 bits, Jeffreys 0.543, log-normal 0.0409 | OBP run 1 | relative entropy |
| The lean of measured readings | F(d, d) for LIGO's ratios of totals; ∣tan δ∣ 0.169–0.187 bits on GBM and BATSE | FDD, FDC, GRC | F laws, exposure |
| What a pass forgets | one bit under the Cauchy; 0.972, 0.764, 0.977 under the rivals | OBP run 1 | the chain rule of relative entropy |
| What n passes' record holds beyond the state | n − [KL(ν‖μ) − KL(Tⁿ#ν‖μ)]/ln 2; n under the Cauchy | this note, Part B | the chain rule again |
| Float chains | lose about half a bit per doubling | CBU run 6 | rounding in an expanding map |
| The read's sums | tend to the Cauchy as ∣c₁∣ⁿ; the writer's to the Gaussian as 1/√n | CNS runs 1–2 | Lévy; Kawada–Itô; the CLT |

### How the three layers join
- **Layer 1** says how much a read can hold: log₂ K bits, all of it, only when the slots are equal in heat, and the
  Cauchy's slots are fixed from K alone.
- **Layer 2** says what holding fewer costs against the whole number: a bit buys 8/π² of the median's information, a
  word of six bits all of it. That is the K-against-N trade (R1662) priced.
- **Layer 3** says what the cycle makes of it over time: one fair bit a pass, a whole bit forgotten without the record,
  and under any other law a lean, spent once.
- **Part B** adds the thermodynamic placement: the read and the recorded write are reversible; only letting the record
  go has a Landauer cost; and under the Cauchy that cost is a whole kT ln 2 a pass, with no saving, a reading.

The common thread is one fact used three ways: the Cauchy is the law under which equal-heat slots, the doubling's bits
and the record's independence all hold exactly. Each use is classical; their being one stage's bookkeeping is the
series' reading (R1650, essay 42).

### What is not claimed
- No number above is new; Part B's n-pass identity is the chain rule applied n times.
- No heat, temperature or energy was measured.
- "Information" here is Shannon's and Kullback's, on the stage's law; physical information (a carrier, a bath) is the
  play's.

## Part C. The Cauchy as the maximum-entropy law: two statements, one per vantage

17 Dec 2026 (Tom: "yes, start with the maximum-entropy note"). Still no run. The numbers below were checked numerically
for this note (quadrature, and 30-digit mpmath where a closed form is named); they are not a test.

### The classical statement and where it lives
Kapur's tables (and Cover and Thomas's exercises) list the Cauchy as the maximum-entropy law on the line given
E[log(1 + s²)]: the maximizer is ∝ (1 + s²)^(−λ), and the Cauchy is λ = 1, where the constraint takes the value 2 ln 2
and the entropy is ln 4π (on one relation space, s ≥ 0, the half-Cauchy: ln 2π, the same constraint). On its face this is a
π-free constraint picking out the stage. It is not, and the reason is one line. Differential entropy depends on the chart:
moving from the angle θ to the slope s = tan θ adds the mean log-Jacobian,

  h_s(ν) = h_θ(ν) + E_ν[log(1 + s²)],

and h_θ(ν) = ln(π/2) − KL(ν‖μ) on the relation space. So maximizing h_s with E[log(1 + s²)] fixed is maximizing h_θ, which is
the even angle. The constraint is the chart's Jacobian back to the angle, and Kapur's statement is the DHV's
statement (uniform in θ, which needs the unit circle, V = H) carried into the slope chart. Checked on three laws:

| Law on s ≥ 0 | h_s (nats) | E[log(1 + s²)] | h_s − E | ln(π/2) − KL(ν‖μ) |
| --- | --- | --- | --- | --- |
| Cauchy | 1.83788 = ln 2π | 1.38629 = 2 ln 2 | 0.45158 = ln(π/2) | 0.45158 |
| Bayes–Laplace, 1/(1 + s)² | 2.00000 | 1.57080 = π/2 | 0.42920 | 0.42920 |
| Jeffreys, 1/(π√s(1 + s)) | 2.53102 | 2.45589 | 0.07513 | 0.07513 |

Two things follow plainly:
- **The slope chart's own entropy does not pick the Cauchy.** Bayes–Laplace has more (2.000 against 1.838 nats), and
  Jeffreys more still. Without the constraint, "most uncertain" in s prefers broad laws. The constraint does all the
  work.
- **The constraint's value is chart-bound.** In the slope chart it is 2 ln 2, with no π; on the chord, h = 1/(1 + s),
  the same statement constrains E[log(h² + v²)], whose value under the Cauchy is ln 2 − 4G/π = −0.473096…
  (G Catalan's constant; 30 digits), with π and G. A constraint that is π-free in one chart and not in another is not
  the read's: it is the angle's measure seen through a chart. So the maximum-entropy statement in this form belongs
  with the DHV, beside "the even turn" (R1577, R1619): the same law, reached by declaring the angle.

### The SHV's statement: the handover's law of maximal entropy
There is a form that needs no chart, because entropy of a map is not a chart's: the Kolmogorov–Sinai entropy of the
handover T under a law it keeps is unchanged by any change of coordinates. T is rational on slopes (2s/(1 − s²) below
the corner, (s² − 1)/(2s) above) and the corner, s = 1, is rational; nothing here needs π or an angle.
- T is two-to-one, so no law it keeps has entropy above ln 2 a pass (its topological entropy; the variational
  principle). The corner splits the relation space into a generating partition: the bits b₁, b₂, … of the passes fix s.
- So a kept law's entropy is the entropy rate of its bits, at most one bit a pass, and exactly one bit only if the bits
  are fair and independent at every depth: each of the 2ⁿ slots cut by the corner's preimages under Tⁿ carries 2⁻ⁿ of
  the heat. Those slots are the Cauchy's equal-heat slots (BIT; OBP's "each preimage carries half"), so the one law
  with a whole bit a pass is the Cauchy.
- **Statement.** Among the laws the handover keeps, the Cauchy is the one of maximal entropy, ln 2 a pass, and the only
  one; every other kept law (a periodic orbit's, the image of a Bernoulli(p) word) yields less, H(p) bits. Classical:
  the doubling's measure of maximal entropy is Lebesgue (Parry 1964 for the full shift; the variational principle,
  Goodwyn, Dinaburg, Goodman 1969–71), carried to slopes by the conjugacy; for rational maps the measure of maximal
  entropy is smooth only for the exceptional maps (Zdunik 1990), and the handover is one of them, which CXB used.
- **For laws not kept**, the same holds pass by pass: the first n bits carry n − Dₙ bits, where Dₙ, the shortfall,
  rises with n to the law's lean, KL(ν‖μ)/ln 2, and is zero at every depth only for the Cauchy. Checked by summing each
  law's heat over the 2ⁿ slots: Bayes–Laplace Dₙ = 0, 0.02134, 0.03152, 0.03228, 0.03229 at n = 1, 2, 4, 8, 12 (lean
  0.0323); Jeffreys 0, 0.156, 0.358, 0.498, 0.532, 0.540 at n = 1, 2, 4, 8, 12, 16 (lean 0.543, reached slowly, as its
  singularity says). The first bit is fair for both, since the exchange alone fixes it (R1646).

### What the pair of statements says
- **One law, two maximum-entropy statements, one per vantage.** The DHV's: the most uncertain law on the even angle,
  or, carried into a chart, the most uncertain given that chart's Jacobian. The SHV's: the law under which the cycle's
  passes yield the most, a whole bit each, stated with a rational map and a rational corner. They agree in number, as
  the vantages are expected to (R1615, R1651).
- **It moves the premise once more and does not remove it** (R1645, R1649). The SHV's form says: if the read–write
  cycle yields as much as a two-to-one step can, the stage is the Cauchy. That joins two statements already made:
  the law the handover keeps, smooth and with the exchange (CBU; Chin, Jung and Markowsky 2019), and the law every
  other law is carried to (OBP). Three classical routes to the same weight, each a premise in another form: keeping,
  going to, yielding the most. Why the cycle should yield the most is not answered here.
- **The DHV's flaw, named at its size** (R1625): stated as maximum entropy on the line, the Cauchy needs a constraint
  that is the angle's Jacobian, so the statement hides its declaration in the constraint. Slope-chart entropy alone
  prefers Bayes–Laplace. This is not a wrong number; it is a declaration not said.

### What is not claimed
- No new mathematics: Kapur's entry, the change of variables for differential entropy, Parry's measure, the
  variational principle and Zdunik's theorem are classical; the shortfall Dₙ rising to the relative entropy is the
  martingale convergence of relative entropy on refining partitions.
- The reading, the two statements as the two vantages' and the third route to the premise, is ours as far as searched;
  it was not searched for beyond this session's grep of the series (no prior use of Kapur, Parry or a measure of maximal
  entropy for the handover; CXB used maximal entropy for chaos, not the stage).

## Part D. The price of a bit as Fisher information

18 Dec 2026 (Tom: "yes, start with the Fisher-information note"). No run; every number below was checked to 30 digits
with mpmath for this note.

### One identity, already in KAL
The parameter is where the corner sits: the thumb, a scale on the share s = b/a, or a location in u = ln s. Under the
Cauchy, u has the hyperbolic secant law, (1/π) sech u (R1643). Its Fisher information about the corner's place is

  I = E[tanh² u] = ½,

the same as the Cauchy's for its centre. A read of K equal-heat slots, edges at s_j = tan(jπ/2K) (written by the DHV;
fixed from K alone), holds the grouped information

  I_K = (2K²/π²) sin²(π/2K) = ½ · sinc²(π/2K),

since the heat at the edges is sin(jπ/K)/π and the sum of squared differences closes. KAL run 1 derived this (plans/kal-plan.md,
"a share sinc²(π/2K) of the unsliced ½"). Checked again here: at K = 2, 3, 4, 8, 16, 64 the grouped sum and the closed form
agree to 15 digits: 0.810569, 0.911891, 0.949641, 0.987215, 0.996791, 0.999799. For large K the share is
1 − π²/(12K²) + …, the same form as Sheppard's correction for grouping.

### What it gathers
The series has met the price of a bit in five places and named it differently each time. They are this identity, or the
same computation on another law:

| Where | What was measured | The identity |
| --- | --- | --- |
| The median of a Cauchy sample (§2; classical) | efficiency 8/π² | the K = 2 case: a bit at the corner holds 4f(0)² = 4/π² of the whole's ½ |
| BTL run 1 | median and mean of ln s equally efficient, 8/π² each | the bit's 8/π²; and the mean of u has variance π²/4, which is exactly the median's asymptotic variance 1/(4f(0)²) under the sech law, so the two tie |
| BTL run 2, KAL | a K-slot loop's efficiency sinc²(π/2K); at K = 16 as tight as the turn's score | I_K/I |
| AUG run 1 (Auger dipole) | sign test against Rayleigh, variance ratio 0.80–0.83 against 8/π² | a dipole's phase read from a uniform angle: (E∣cos∣)²/E[cos²] = (2/π)²/(½) = 8/π². A uniform angle is the Cauchy in slopes and the sign at a meridian is the corner's bit, so it is the same identity, not a coincidence |
| XTL run 1 (a tail's slope) | one bit "about half" the likelihood's information | the same computation on an exponential tail: one bit at the median holds (ln 2)² = 0.4805 of the log-scale's information (checked to 30 digits) |
| CRS runs 1–3 (a power law's index) | one read 0.69–0.78, a word of three 0.98–0.99, six 1.000; 1 − c/K² | the same computation on a truncated power law; the share depends on the window, so no single number, but the same climb toward 1 as K² |

So "the price of a bit" is one quantity, the share of the relation space's information about the corner's place that a
read of K slots holds, and under the Cauchy it has a closed form, sinc²(π/2K). Off the Cauchy it is the same computation on
the paint's law (XTL's exponential, CRS's power law), and its value changes with the law.

### Where π comes in, and why
- **The read needs none.** Which side of the corner, and which of K slots, are fixed from K alone; the corner and the
  slots' equality need no total (§3, R1644). The edges are tan(jπ/2K) only in the DHV's writing; in the share they are the
  corner's preimages under the handover (Part C), rational maps from the corner.
- **The price carries π², because it is measured against the whole.** sinc²(π/2K) compares what K slots hold with what the
  whole relation space holds about the corner, I = ½, and "the whole" is a total: normalizing the heat to a law is the
  completion that brings π in (R1633, R1639). The bit's share 8/π² is a ratio of two such completions. So the price is a
  DHV number in the precise sense of R1607: it needs the whole to be stated. The read does not pay it; a writer comparing
  the read with the whole quotes it.
- **The price is chart-free.** Fisher information about one parameter changes with the parameter's chart, but a ratio of two
  informations about the same parameter does not. So sinc²(π/2K) is the same in the share, in ln s, on the chord and in the
  angle: like the total π/2, one number every chart shares, named with π.

### In a and b (for Part I §3, if wanted)
A read of K equal-heat slots holds the share sinc²(π/2K) of what the whole relation space holds about where the corner
sits: 8/π² for one bit, 0.95 for two, 0.997 for four, rising as 1 − π²/(12K²). The slots need no total; the share does,
since it is stated against the whole. KAL derived it; the median's 8/π² (§2), AUG's dipole and BTL's loops are its cases,
and XTL's and CRS's the same computation on other paints.

### What is not claimed
- No new mathematics: grouped Fisher information, Sheppard's correction, the sign test's efficiency (Pitman) and the median's
  8/π² are classical; the closed form for equal-heat Cauchy cells is KAL's, searched there and not found stated.
- The gathering, five measured prices as one identity under the Cauchy and one computation off it, is the reading.
