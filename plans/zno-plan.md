# ZNO: the cycle's tick on a write that keeps

*Plan, predictions and kills written 18 December 2026, before the run's scripts and before any measured value below was
looked up (Claude; Tom: "explore the read write hypothesis", then "yes, write the ZNO plan and run it"). The code was
checked free first (no `plans/zno-plan.md`, no `runs/zno/`, no ZNO in SPN). Nothing above the "Runs" line is edited
after a run. It is a test under R1696: it puts the cycle through a continuous stream and measures what a kept slot
costs, on paint that is not Cauchy.*

*Declared beforehand, so the predictions are read fairly.* In the session that proposed this plan (not recorded as a
run):
- one model of Z4 below was computed by plain quadrature, p = ½, E₀ = 30, Λ = 300 (in units of the width Γ): the
  energy spread 12.159, and the cycle's rate over Γ at ticks of 10⁻⁴, 10⁻³, 10⁻², 0.1, 1, 3, 10, 20, 30, 40, 60
  lifetimes: 0.01478, 0.14417, 0.63969, 0.86906, 0.98851, 0.99613, 0.99886, 0.99885, 0.97290, 0.79492, 0.54970. Z4's
  forms are fitted to nothing, but its signs and its guess for the plateau's offset come from this one model, which is
  rerun as a check and is not blind. The four other parameter sets were not computed.
- web searches turned up, for D1: a single ¹⁷¹Yb⁺ ion's coherence "estimated" at about 5,500 s, fitted on data to
  960 s, the earlier record 660 s (Wang et al. 2021); for D2: that Fischer, Gutiérrez-Medina and Raizen (2001) saw
  the Zeno effect interrupting once a microsecond and the anti-Zeno effect at 5 µs. No figure, table or text of
  either paper has been read. The source of the 2001 paper (arXiv quant-ph/0104035, sha256 of the e-print
  `ed00268c068c1ce6f1d2e47c5349692a281e676893cc08fddb2503d47744ef22`) was downloaded and only its file names and
  `%%Creator` lines looked at: five EPS figures written by a printer driver, so the plotted points may be recoverable.
- Norman et al. (1988) and Rothe, Hintschich and Monkman (2006) as a search summarized them (below, D3).

## The question

The central hypothesis (*Reads and Writes* §15, R1320) says what happens in the world is reads and writes in turn, and
that "continuous laws are the cycle at its limit". Its one handle on data is TCK's: a pull played as a cycle whose
write is an amount added (a kick) leaves the periapsis turned back by C(e)·(2πh/P)² an orbit, so measured orbits put
the tick h under 2.4 s (Mercury) and 0.05 s (the double pulsar), and as h goes to nothing the cycle is Newton's law.
(Here h is the tick, TCK's letter, a time; it is never the unit relation h, which this plan does not use.)
Its open case is a decay (R1435), and its open questions are a first read, what sets a tick, and whether the limit is
reached.

Since then the paper's write has become the slot kept (R1664, R1679): a read leaves a bit, a write keeps one slot of
K, and the kept slot is laid at home for the next read (§5). TCK's write keeps nothing; it adds. So the limit clause
has only been tested for one of the two things the paper calls a write. ZNO asks it of the other:

**When each cycle's write keeps a slot, what does the cycle do to a continuous stream as its tick shrinks, and what
does the tick cost?**

The stream is a decay, the hypothesis's own open case. The pair read is *not yet gone* against *gone*. The paint is
the play's continuous evolution: after a time t untouched, the pair stands at a slope s(t), with s² = (1 − P(t))/P(t)
and P(t) the play's survival. A K = 2 write at the tick h keeps *not yet gone* with Born's weight, the heat at that
one slope, 1/(1 + s(h)²) = P(h) (R1557), and the kept end is home again. After n ticks, P(h)ⁿ. So the cycle reads off
the play a rate that depends on its own tick,

  rate(h) = ln(1 + s(h)²)/h = −ln P(h)/h,

and the question is what that function is.

Whatever shape a decay's energies fall in is paint, the play's (R1695): the Lorentzian of the physics paper's §4.3 is
a phase turning evenly, a property of that play, and nothing here is evidence for the stage. What is measured is what
the cycle keeps and what it pays.

## Worked out before the run (on paper)

**(a) A turning pair, no write.** A pair that turns evenly (a two-level system; R1626) stands after a tick at a slope
s_h, and ticks compose by tangent addition, s ⊕ t = (s + t)/(1 − st) (R1686). With no write the cycle is the
continuous turn exactly at every tick, not only in a limit: n ticks are s_h composed n times.

**(b) A turning pair, a slot kept each tick.** Each tick keeps home with weight 1/(1 + s_h²). Over a fixed stretch
made of n ticks the kept weight is (1 + s_h²)⁻ⁿ; since s_h goes as 1/n, the loss goes as 1/n and the limit is no
change at all. This is the quantum Zeno effect (Misra and Sudarshan 1977; measured on ions by Itano et al. 1990).
So the keeping cycle's limit is not the continuous law. It is nothing happening.

**(c) An amount added each tick.** For an oscillation's height and rate (a pair anchored and turned, R1693) the cycle that
reads the height and adds to the rate is the leapfrog, x and v stepped by the matrix with trace 2 − h²: a turn per
tick whose writer's angle θ_h has cos θ_h = 1 − h²/2, so θ_h/h = 1 + h²/24 + …. It keeps x²(1 − h²/4) + v² exactly,
and its limit is the continuous turn, the error falling by 4 each halving. This is TCK's side, on the smallest case.

**(d) A decay written every tick.** Let ρ(E) be the paint's map in energy and a(t) = ∫ρ(E)e^(−iEt)dE its survival
amplitude (Fock and Krylov 1947), P = |a|². The cycle's rate is the same at every tick exactly when
P(s + t) = P(s)P(t), Cauchy's functional equation, so exactly when P is exponential. The Cauchy map in energy gives
that, a(t) = e^(−iE₀t − Γ|t|/2); so do the skewed stable maps of the same index, whose |a(t)| is the same. All of
these reach down in energy without end. A map with a least energy cannot give it (Paley and Wiener 1934; Khalfin
1957), and a map with a finite spread ΔE starts as P = 1 − ΔE²t². So every decay with a threshold is tick-dependent.

**(e) The model.** ρ(E) = E^p·e^(−E/Λ)/(N·((E − E₀)² + γ²)) on E > 0, with γ = Γ/2 = ½, the unit of time the
lifetime 1/Γ: a Cauchy map given a threshold (E^p at E = 0) and a cutoff (Λ). Closing the contour in the lower right
quarter-plane, for t > 0,

  a(t) = Z·e^(−iE₀t − γt) + b(t),  Z = (π/γ)·f(E₀ − iγ),  f(E) = E^p·e^(−E/Λ)/N,
  b(t) = −i·∫₀^∞ ρ(−iy)·e^(−yt) dy,

and b(t) → c₀·Γ(p + 1)·(it)^(−(p+1)) with c₀ = 1/(N·(E₀² + γ²)). Three regimes follow:
- **short ticks:** rate(h) → h·ΔE², the keeping cycle freezing the decay, for h well under 1/Λ;
- **a plateau:** rate(h) = Γ − ln|Z|²/h, the rate the carried route states (Γ, the golden rule's) less an offset
  that is the same per tick;
- **long ticks:** past the crossover t_L, where |Z|·e^(−γt) = c₀Γ(p + 1)·t^(−(p+1)), P falls as t^(−2(p+1)) and the
  rate as (ln h)/h.
From the forms alone, t_L ≈ 38, 55.5, 25 and 50 lifetimes for the four new sets below.

**(f) The least tick.** For a pair with gap ΔE in equal parts the slope from home is the writer's tan(ΔE·t/2ħ): the
corner (a fair bit) at t = (π/4)·ħ/E and the horizon (a certain bit) at t = (π/2)·ħ/E, E = ΔE/2 the mean energy
above the lowest. That is the stage's total, Ω = π/2, in units of ħ/E, and Margolus and Levitin (1998) prove no
state reaches its horizon sooner, nor sooner than (π/2)·ħ/ΔE_spread (Mandelstam and Tamm 1945). π enters where a
total is completed (R1639).

## Predictions and kills

Exact part (`runs/zno/zno.py`; fractions, integers and mpmath at 40 digits or more; the writer's trigonometric forms
appear only as the comparison).

**Z1. The turning pair.** Fine tick slope 1/1024 (the Gaussian integer 1024 + i), a stretch of 1,024 fine ticks,
ticks of 2^k fine ticks for k = 0 … 10.
- No write: the slope after the stretch, composed in integers, gives a kept weight equal to the writer's
  cos²(1024·arctan(1/1024)) to 10⁻⁴⁰, and its loss is 0.70807 ± 10⁻⁴.
- A slot kept each tick: the loss L_k = 1 − (kept weight) is an exact fraction, strictly smaller at every finer
  tick, L₀ = 9.761·10⁻⁴ to four figures, and L_k/L_(k−1) within [1.95, 2.05] for k = 1 … 4.
- **Kill KZ1:** any of these fails.

**Z2. The amount added.** The leapfrog on x″ = −x from (1, 0), in fractions, ticks h = 2^k/1024, k = 0 … 6, to
T = 1.
- x²(1 − h²/4) + v² is the same exact fraction before and after, at every tick.
- The distance from (cos 1, −sin 1) falls by a factor within [3.95, 4.05] at each halving for k ≤ 4.
- θ_h/h − 1 is within 1% of h²/24 for h ≤ 1/64.
- **Kill KZ2:** any of these fails.

**Z3. The map that makes the tick not matter.** For the Cauchy map in energy, by direct quadrature of its transform
(no closed form used), rate(h)/Γ − 1 is below 10⁻¹⁰ in size at h = 10⁻³, 10⁻², 0.1, 1, 10 and 30 lifetimes.
- **Kill KZ3:** a tick where it is not.

**Z4. A threshold and a cutoff.** Parameter sets (p, E₀, Λ): A (½, 100, 1000), B (3⁄2, 100, 1000), C (½, 10, 100),
D (½, 1000, 10⁴); and S (½, 30, 300), the set already seen, as a check on the code.
- *The decomposition.* a(t) from the pole and b(t) agrees with plain quadrature of the real-axis integral to 10⁻⁶
  at t = 0.3 and 1 on every set, and S reproduces the declared rates to four figures at ticks up to 20 lifetimes.
- *Short ticks.* rate(h)/(h·ΔE²) is within 0.1% of 1 at h = 0.01/Λ, on A to D.
- *The plateau.* (Γ − rate(h))·h is within 2% of ln|Z|², Z computed from the formula alone, at h = 1, 3 and 10
  lifetimes on A, B and D (C reported, its background too large for the band); and ln|Z|² is positive on every set.
- *Long ticks.* The crossover t_L, found from the computed a(t) as the last time the pole's size exceeds the
  background's, is within 2 lifetimes of 38 (A), 55.5 (B), 25 (C), 50 (D). At t = t_L + 20, P·t^(2(p+1)) is within 5%
  of (c₀·Γ(p + 1))², and the local slope of ln P against ln t is within 0.05 of −3 (A, C, D) or −5 (B).
- *The window.* Call the window the ticks at which rate(h) is within 1% of Γ. Its lower edge is 100·ln|Z|² (from the
  plateau's form) and its upper edge within 3 lifetimes of t_L. Along C, A, D (E₀ = 10, 100, 1000 at Λ = 10·E₀) the
  lower edge falls and the upper rises, so the window widens as the map nears the Cauchy. A guess from the one model
  seen, ln|Z|² ≈ 0.345/E₀: the lower edges within a factor 1.5 of 3.5, 0.35 and 0.035 lifetimes.
- *Reported, not a kill:* whether rate(h) exceeds Γ at any tick (the anti-Zeno effect; Kofman and Kurizki 2000).
- **Kill KZ4:** any stated band fails. The guess for the lower edges is killed alone (KZ4g) and does not kill the
  rest.

**Z5. The least tick.** On 1,000 seeded spectra (2 to 12 levels, energies and weights drawn at random, the lowest
energy 0), with E the mean energy and σ its spread: Re a(t) ≥ 1 − (2/π)·(E·t + |Im a(t)|) at 2,000 times each, and
|a(t)| > 0 at every time below (π/2)/max(E, σ) on a grid of 2,000 times. The pair in equal parts reaches |a| = 0 at
exactly (π/2)/E, to 10⁻³⁰.
- **Kill KZ5:** a violation. (These are theorems; a kill would be a misstatement or a fault in the script.)

Data part (`runs/zno/zno_data.py`; each source, and the sha256 of each file downloaded, goes in the run's record).

**D1. A pair kept by nothing for a long time.** Wang et al. (2021), a single ¹⁷¹Yb⁺ ion's two hyperfine states held
in a superposition. If keeping writes land on that pair, each leaves it at one end, and a run so written shows no
fringe. With the fraction of runs unwritten at time t at most the measured contrast C(t): for writes at a steady
chance, the mean interval h ≥ t/ln(1/C); for writes at a fixed interval, h ≥ t/(1 − C). Taken from the longest
*directly measured* point the paper gives, not its extrapolation:
- the smaller of the two bounds is at least 500 s, so at least 10⁴ times the 0.05 s ceiling the double pulsar puts
  on the adding tick (TCK run 1).
- **Kill KD1:** the directly measured point gives less. (Not blind: 960 s and 5,500 s were seen in a search
  summary, the contrast was not.)

**D2. The tick turned by hand.** Fischer, Gutiérrez-Medina and Raizen (2001): atoms tunnelling out of an accelerated
standing wave, the decay interrupted at a set interval, which is a keeping cycle with its tick under the
experimenter's hand. From the paper's own uninterrupted survival curve P_free, the cycle's formula predicts the
interrupted decay with no fitted number: against total tunnelling time, P_int(n·h) = P_free(h)ⁿ.
- For each interrupted series the paper gives, every measured point lies within the larger of twice its plotted
  error bar and 15% of the predicted value.
- The series at the short interval lies above the uninterrupted curve at equal tunnelling time (the cycle slows the
  decay) and the series at the long interval below it (the cycle hastens it), with the sign given by whether
  −ln P_free(h)/h is below or above the uninterrupted curve's late rate.
- **Kill KD2:** a point outside the band, or a sign the formula gets wrong. If the plotted points cannot be
  recovered from the paper's source or text, D2 is recorded as not attempted, not as held.
- The paper's own analysis may make this comparison; its text is read only after this plan is merged, and what it
  says is recorded beside the result.

**D3. Reported, no prediction.** The tick's bounds set side by side: TCK's ceilings on the adding tick; D1's floor
on the keeping tick for one pair; what the published tests of the exponential law allow for the window of Z4
(Norman et al. 1988: ⁶⁰Co exponential from 10⁻⁴ of a half-life, ⁵⁶Mn to 45 half-lives; Rothe, Hintschich and Monkman
2006: a power law seen late in the luminescence of dissolved organic molecules); and Z5's floor, (π/2)·ħ/E, worked
for an optical transition and for the double pulsar's orbit.

## Known beforehand

Every piece is classical. Misra and Sudarshan (1977) and Itano et al. (1990) for the Zeno effect; Fock and Krylov
(1947), Khalfin (1957) and Paley and Wiener (1934) for the survival amplitude and why no bounded map decays
exponentially; Weisskopf and Wigner (1930) for the exponential and the Lorentzian; Kofman and Kurizki (2000) for the
rate under frequent measurement and the anti-Zeno effect; Wilkinson et al. (1997) and Fischer et al. (2001) for the
tunnelling experiment; Mandelstam and Tamm (1945) and Margolus and Levitin (1998) for the least time; the leapfrog's
modified invariant and its h²/24 are textbook. Spontaneous-collapse models (Ghirardi, Rimini and Weber 1986; Diósi;
Penrose) propose a write with no read behind it at a set rate, and carry measured bounds (Donadi et al. 2021 exclude
the parameter-free Diósi–Penrose model): the failure clause of the hypothesis has that literature, which the paper's
list of neighbours does not name. Of these, Fischer, Wang, Norman, Rothe and Donadi were found by a search on 18
December 2026; the rest are cited from memory and are not checked against the originals. In the series: TCK (the
adding tick), the physics paper §4.3 with TIM and LWL (Γτ = 1 on measured lines), §8 (the qubit in slopes, QSL), and
QCL, where the Zeno effect was classed and not computed.

A reproduction (R1598) if it holds. Whether the reading (two kinds of write with two limits; the exponential as the
decay whose rate no tick changes; the window as how near a paint is to that) is stated anywhere was not searched.

## What is not claimed

- That the world steps, or has a tick. ZNO bounds and sorts; it finds no tick (TCK's caution stands).
- That a decay is a write with or without a read behind it. The open case stays open; ZNO says only what a keeping
  cycle would do to one, and what measurements allow.
- Anything about the stage's weight. A Lorentzian met in data is paint (R1695).
- That the ion's coherence bounds collapse models: those localize position, and D1 is about one pair of internal
  states.
- That D2's interruption is an ideal keeping write. It is the experiment's, and the comparison is with the formula
  as it stands.

## Runs
