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
| The chord's rational slots (no π) | all but 0.0310378 bits in the limit | BIT run 1 | the same, at a lay not equal in heat |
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
