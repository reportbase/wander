# SHR: the shares are π-free, the totals are not

12 December 2026. Tom: "it's interesting that you can know the 2\pi rate but not the total."; "but its more interesting
because it cancels with inversion"; "yes, do the exact check". The heat 1/(1 + s²) is rational at every slope; the total
of a turn from home to slope b, arctan b, is not; the total to the vertical, π/2, needs the vertical declared (R1603).
But a share (a part of the turn over the whole) is a ratio, so whatever the total, it cancels (R1592), and the exchange
s ↦ 1/s and tangent addition place the shares at slopes with no π. This run checks how far that goes: which shares, at
which slopes, and what a rational slope's share is. Exact mathematics, no data.

Known beforehand, cited and not claimed: SHX's E2 (the corner splits the heat in halves by the exchange), E3 (the
quarter point √2 − 1 and the eighths, algebraic), E4 (the rational test for equal heat); the Cauchy law's invariance under
s ↦ 1/s; the tangent multiple-angle formulas (de Moivre: tan(qθ) from (1 + i·t)^q); Niven's theorem (Niven 1956,
*Irrational Numbers*, Cor. 3.12: the only rational values of tan at rational multiples of π are 0 and ±1); Hermite and
Lindemann (1882: e^α is transcendental for algebraic α ≠ 0, so arctan b is transcendental for every algebraic b ≠ 0).

## What is checked

The normalization is left a free symbol, Ω (the law Ω⁻¹·ds/(1 + s²)); no π is written in any step but the checks marked.

- **D (the dyadic tower).** For n = 1 to 6, the slopes that cut the quarter turn into 2ⁿ equal pieces, found with no π:
  t₀ = 0 and t₁ the root in (0, 1) of the turn that carries 0 to t₁ and repeated 2ⁿ times reaches the vertical
  (the real part of (1 + i·t)^(2ⁿ) zero: a polynomial with integer coefficients); t_k = the k-fold turn by t₁ of 0.
- **Q (other denominators).** The same for q = 3, 5, 6, 7, 12: the q equal pieces from the root in (0, 1) of
  Re (1 + i·t)^q = 0 nearest 0.
- **I (inversion).** For each cut set, t_(q−k) = 1/t_k.

**S1 (equal heat, exactly).** In every cut set, consecutive pieces carry equal heat by SHX's rational test: the turn
carrying t_k to t_(k+1) carries t_(k+1) to t_(k+2), checked as an identity in the algebraic numbers (sympy, minimal
polynomials). The shares are k/q, rational, and no expression used holds π or a transcendental function. Killed if any
test fails or any expression holds π.

**S2 (the check against the angle).** Each t_k equals tan(kπ/(2q)) to 50 digits (mpmath; π used only here). Killed if any
differs past 10⁻⁴⁵.

**S3 (Ω cancels).** Every share computed with the free Ω, as (piece count)·(one piece's heat)/(q·one piece's heat), is
free of Ω; and the one piece's heat itself (Ω⁻¹ times a total) is the only place a total stands. Killed if Ω survives a
share.

**S4 (inversion).** t_(q−k) = 1/t_k exactly in every cut set, so share(0, 1/b) = 1 − share(0, b) for each cut slope b.
Killed if any fails.

**S5 (the rational slopes).** For every rational b = m/n with 0 < m, n ≤ 60, the share of [0, b], arctan(b)/(π/2), is
irrational except at b = 1: w = (1 + i·b)/(1 − i·b) lies in ℚ(i), whose only roots of unity are ±1, ±i, so w is a root of
unity, and the share rational, only for b ∈ {0, 1} on the quarter turn (Niven's theorem in this form). Checked: w is not
a root of unity of order ≤ 24 for any such b but 1 (exact Gaussian rationals). Killed if any b ≠ 1 has w a root of unity.

**S6 (the totals).** The total of [0, b], arctan b, is transcendental for every nonzero algebraic b (Hermite–Lindemann),
so every cut slope's total is transcendental while its share is rational, and every rational slope's total is
transcendental while its share is irrational. Recorded from the theorems; checked only in that each t_k is algebraic
(its minimal polynomial found) and nonzero.

## Runs
