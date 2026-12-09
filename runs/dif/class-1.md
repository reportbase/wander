# DIF classification, units U1 to U25 (classifier 1)

Read from `runs/dif/units.md` alone. Format: `U<n> | class | numbers claimed | reason`.

- U1 | R | 2n − 4 fractions for an n-gon; ripple ≈ 2e^(−2πH) [CDW]; rolling distance = sum of hull link lengths | A reading of synthesis, chains of pivots and continuous vs discrete; its numbers are triangulation's count, surveying's traverse closure, rolling contact and a Fourier ripple bound, all textbook or pure arithmetic; the paper itself says "a reading ... no claim about the world".
- U2 | R | none | Method statement (what [exact], [data], [simulation], [classical] mean); no quantity at all.
- U3 | M | Cauchy density (γ/π)|1/(x − z)|²; characteristic function e^(imt − γ|t|); other kernels fail to 10⁻³¹ | Exact theorem about the Cauchy law (residue calculation of its characteristic function); no measurable quantity.
- U4 | R | a rational slope step reaches corner/horizon exactly only when slope = 1 | Interpretation of a clock as a synthesis; the one numerical claim is arithmetic about rational slopes, nothing measurable and nothing the textbook disagrees with.
- U5 | S | s ⊕ a = (s + a)/(1 − κsa); 1 + κ(s ⊕ a)² product rule; γ² − (γβ)² = 1 | Relativistic velocity addition (u + v)/(1 + uv/c²) and tan addition, the identity 1/γ² multiplicative; textbook formulas renamed (κ = −1 boost, +1 rotation, 0 Galilean).
- U6 | S | FT of Cauchy = damped phasor; Γτ = 1 | Lorentzian line shape as the Fourier transform of an exponentially decaying dipole; Weisskopf–Wigner Γ = 1/τ.
- U7 | S | Γτ = 1.0010 ± 0.0025 (Na D2) | The predicted 1 is the textbook Γ = 1/τ; the data test the textbook relation, not a number of the SHV's own.
- U8 | S | Γτ = 1 on four more transitions, 10⁻¹⁷ to 10⁻⁸ s | Same textbook relation Γ = ħ/τ (Γτ = 1 in angular units), tested on data.
- U9 | S | Brownian hitting point from height h is Cauchy(h) for any D; hitting times have no mean | Harmonic measure of the half-plane is the Poisson (Cauchy) kernel; first-passage time of 1D Brownian motion is Lévy-distributed with infinite mean; textbook.
- U10 | S | T_max/T_min = (1 + β)/(1 − β) = k²; dipole fit reads 0.6 as 0.67; t₂/t₁ = k², t₁t₂ = τ²; twins T(k + 1/k) ≥ 2T | Relativistic Doppler factor, Peebles–Wilkinson CMB dipole, Bondi k-calculus radar; geometric vs arithmetic mean is the textbook τ vs γτ.
- U11 | S | tan(θ/2) = Area/(s(s − c)); W = ∏(1 + i tᵢ); 13–14–15 W = (65/42)i; Flamm K = −r_s/(2r³) | Regge deficit 2π − Σθ with the tangent half-angle formula; discrete Gauss–Bonnet; Gaussian curvature of Flamm's paraboloid; algebraically equivalent rewriting.
- U12 | S | dihedral as arg((e·e)(a·b) − (e·a)(e·b) + i|e|det(e,a,b)); regular tetrahedra deficit 2π − 5 arccos(1/3) | The standard atan2 dihedral-angle formula and Regge edge deficit; field-of-definition bookkeeping (Q(√(e·e))) is exact arithmetic, no measurable quantity differs.
- U13 | S | ½c_D d/(d² + r²)^(D/2); height c_D/(2d^(D−1)); inverse square only at D = 3 | Irradiance of a plane from a point isotropic source (cos³/d² law, I·d/(d² + r²)^(3/2) in 3D) and its D-dimensional generalisation; flux ∝ 1/r^(D−1).
- U14 | S | inversion d·d′ = H²; measure factor √(1 + s²)/2 | Kelvin inversion in a sphere (method of images); the measure statement is exact geometry, nothing measurable changes.
- U15 | S | sphere area element H² da db/(1 + a² + b²)^(3/2); total 2πH² | Central projection; the cos³ law of illumination; solid angle element dΩ = da db/(1 + a² + b²)^(3/2).
- U16 | S | GM d/(d² + r²)^(3/2); half crosses a plane, half of that within √3 d; sheet 2πGσ, e^(−kh) ripple; ball pull ∝ r inside, 1/r² outside | Newtonian gravity: flux of a point mass through a plane, Gauss's law, infinite-sheet field 2πGσ, upward continuation e^(−kz), uniform-sphere field.
- U17 | S | 2πGσ(1 − d/√(d² + R²)); shells give 4πGρ dr each; offset ball pulls (4π/3)Gρc; Barnes–Hut θ | Finite-disc field on axis; Newton's shell theorem; Seeliger's paradox; Barnes–Hut opening criterion; all textbook.
- U18 | R | GRV exact to 50 digits; one guessed clause about cube-shell columns killed | Interpretation (a shared stage, not a mechanism); M/d² from one pull is textbook; the killed clause was a guess about a geometric count, not a number differing from textbook physics.
- U19 | S | D = π(R/d)²; ball light B·D, pull Gρ(4R/3)·D; shell theorems; cube moves 76% | Newton's shell theorems (Principia I.70, 71); Gρ(4R/3)·π(R/d)² = G(4πR³ρ/3)/d² = GM/d²; a uniform sphere's surface brightness times projected solid angle; cube numbers are textbook Newtonian integrals.
- U20 | S | leapfrog conserves momentum and angular momentum exactly; energy error O(h²) bounded; precession O(h²); cos φ = 1 − (ωh)²/2 | Störmer–Verlet / symplectic splitting properties (textbook numerical analysis); the oscillator's leapfrog rotation angle; "not shown: that the world steps".
- U21 | D-lost (with an unfixed D left over) | late takes: angular momentum broken at 4π(μ/M)(v_rel/c) an orbit; aimed takes: π(4μ/M)(v/c)³ an orbit (1.2·10⁸ × double pulsar allowance); tick: periapsis regression C(e)(2πh/P)², Mercury h < 3.1·10⁻⁷ P (2.4 s), double pulsar h < 0.051 s | SHV: retarded or aimed takes give secular angular-momentum/period changes of those sizes; textbook (Newton plus GR, with radiation reaction only at 2.5PN, (v/c)⁵) gives none at those orders; binary-pulsar period derivatives and Mercury's orbit chose the textbook, killing both. What survives is the present take with a tick h: SHV regression C(e)(2πh/P)², textbook silent (continuous time, zero); h is not fixed by the theory, so measured periapsis residuals (Mercury, double pulsar) only bound it.
- U22 | S | lens bending by enclosed column, 1/r; image positions multiply to −1 in Einstein units; half of images inside the ring | Point-lens equation β = θ − θ_E²/θ (θ₊θ₋ = −θ_E²); thin-lens deflection by projected enclosed mass (2D Gauss law).
- U23 | S | null point at distance ratio √μ; θ_E = √(θ₊|θ₋|); brightness ratio = (θ₊/θ₋)²; isothermal ring = arithmetic mean; d/B = 1/(√ρ − 1) | Inverse-square algebra (balance point), point-lens θ_E² = θ₊|θ₋| and |μ₊/μ₋| = (θ₊/θ₋)², SIS image separation 2θ_E; gravity-ratio distance from two inverse-square strengths; all textbook.
- U24 | S | look aims at retarded place, weak-field pull at present place to O(v²); repulsion past c/√3; ½aT² (light, charge) vs (7/2)aT² (gravity), agreeing with EIH; time delay ½(q − 1/q) + ln q in 4GM(1 + z)/c³ | Liénard–Wiechert and linearised-GR results; Einstein–Infeld–Hoffmann; the standard point-lens time delay; the "order statistic vs first moment" sorting is a reading on top.
- U25 | S | P_a ∗ P_h = P_(a+h); heat-weighted paint = pull at reader's place; median misses by 59%; mass between 82%, above 96% | Poisson-kernel semigroup and upward continuation (Peters 1949 etc.); the misses are what a different statistic or a violated harmonic-region assumption gives, textbook too, and the paper does not offer the median as a rival prediction of the pull.

## Count

| Class | Count | Units |
| --- | --- | --- |
| S | 19 | U5–U17, U19, U20, U22–U25 |
| R | 4 | U1, U2, U4, U18 |
| M | 1 | U3 |
| D | 0 | |
| D-lost | 1 | U21 (the tick h survives only as a free parameter bounded by data) |
