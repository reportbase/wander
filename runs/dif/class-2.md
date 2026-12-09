# DIF classification, units U26 to U49

Judged from `runs/dif/units.md` alone, against textbook physics and mathematics.

U26 | S | line-mass half-width c; point-mass profile (1 + x²/d²)^(−3/2), half-width 0.766·d; total 2πG·M; peak 2GM′/c and GM/d² | Vertical attraction of a buried horizontal cylinder, g_z = 2Gλc/(x² + c²), and of a sphere, g_z = GMd/(x² + d²)^(3/2); Gauss's excess-mass theorem (Hammer 1945; Blakely eq. 3.25). "One curve's width, total, height" is a renaming of those.

U27 | S | flux ∝ solid angle; triangle half-slope N/D; "all / none / half" as 4πG, 0, 2πG; agreement to 5.6·10⁻¹⁵ | Gauss's law, flux = G·M·Ω with Ω the solid angle (Van Oosterom–Strackee tan(Ω/2) = N/D). The unit says itself that no number differs.

U28 | S | smear vs row parting at K = 9, 27, 66 (N = 4, 8, 16); K = 4.807·N; threshold |x/sinh x − 1| = 1 at 2.53 to 38.3 places a mass, to 0.4% | Newtonian superposition of point masses against a continuous line, with the midpoint-rule error by Poisson summation (Trefethen–Weideman 2014). The threshold is a closed-form consequence of the textbook field, and the "parting" criterion is a chosen tolerance. It cannot disagree with Newton. It may be a new closed form, but it is not a new physical number.

U29 | S | x/sin x with 0.61 stations a mass (0.603 predicted); resonance ×1,234; ripple 1/sinh(2πu); condition cosh(πu); ripple × condition² → ½ | These are sampled Newtonian fields of a row of sources plus Poisson summation and the aliasing ripple (Chapman–Hewett–Trefethen 2015). The product and the threshold are new arrangements of textbook mathematics. The E1/E3/E2 kills were Claude's predictions and code, not a departure from the textbook.

U30 | S | wrapped Cauchy sinh(2πH)/(cosh(2πH) − cos 2πf); ripple ≈ 2e^(−2πH); row ripple 2/sinh(2πu); chain of reads h₁ + (h₂ + h₃)/M; pixel ripple, sinc(πp/M) | Poisson summation of the Poisson kernel (the wrapped Cauchy) and the semigroup of upward continuation, e^(−kh) composing, together with the textbook ill-posedness of downward continuation and the optics of magnification and pixel MTF.

U31 | S | separation difficulty set by cosh d = 1 + |z₁ − z₂|²/(2γ₁γ₂); chart effects 20–29% and 0.6–4%; ethanol totals to 1.2%, splits to 6%; Cu Kα ½ (0.474) above d ≈ 1.4 | The Cramér–Rao bound for the Cauchy location–scale family, whose Fisher–Rao metric is the hyperbolic half-plane (McCullagh 1996), with Prony for the noiseless case. The chart dependences are Fisher information under different noise models. The fits to data are standard line fitting.

U32 | S | depths 18.9 ± 2.3 m and 13.6 ± 1.8 m against 16.25 and 17.25 m | The half-width depth rule for a horizontal cylinder: the depth to its axis equals the half-width at half maximum (Blakely ch. 10).

U33 | S | missing mass 71 and 61 t/m against 75–97 t/m; height within 11%; window keeps about half the area, moving 36% (O2 killed) | Gauss's excess-mass integral, with a peak of 2Gλ/d. Losing area to a finite window and a detrended regional is textbook. O2 was Claude's 15% bound, not a number that departed from the textbook, so the unit is not D-lost.

U34 | S | depth 1.64 ± 0.39 m against 2.0 m (site model 1.82, tunnel alone 2.11) | The zero crossings of the difference of two line-mass profiles at sensor depths D₁ and D₂, x = ±√(D₁D₂), algebra on g_z = 2Gλd/(x² + d²).

U35 | S | A = 2Gλ gives −3,778 ± 1,434 kg/m against −7,454 (killed), against the site model's −4,377 | The line-mass peak and amplitude, 2Gλ/d, with G carried in. The kill came from naming the whole site's mass as the tunnel's, and the textbook formula gives the same number, so the unit is not D-lost.

U36 | S | 8.6 kpc and 4.6·10⁶ M☉, within 4% of Gillessen et al.; a 1–3% gap | A Keplerian orbit fit combining astrometry and radial velocities (Kepler's third law, with the distance from the RV-to-angular scale). The unexplained gap is not an SHV number.

U37 | S | Rp floor ((n² − 1)/(2n²))²κ²; t₁t₂ breaking (n² + 1)/n²·κ; dip shift (n² − 2)/(2n)·κ²; Ge dip place to 0.2°; oxide 4.56 nm | Fresnel's equations with complex index n + ik, expanded in κ, plus the textbook thin-film (three-layer) ellipsometry model.

U38 | S | Menger curvature² = 16·Area²/(a²b²c²); spherical excess = area/R²; total 4π | Menger curvature, Girard's theorem, Legendre's theorem (1787), Gauss–Bonnet. The unit marks them classical.

U39 | S | on-axis disc E/(πL) = 1/(1 + s²); E(s) + E(1/s) = πL; reciprocity A₁F₁₂ = A₂F₂₁; E(d) = E(c²/d); skew miss ≈ 0.16 × third central moment | On-axis irradiance from a Lambertian disc, E = πL·a²/(a² + d²), and view-factor reciprocity. The pairing condition and the skew miss are mathematics on these formulas. The sorting is a reading.

U40 | R | RC shares 1/(1 + s²) and s²/(1 + s²); 4k/(1 + k)² = sech²(½ ln k); RLC 1/(1 + s²) with s = 2Q·sinh(ln(ω/ω₀)); Kepler T·√(GM/a³) = 2π | Every number is a textbook formula: the RC divider, the elastic-collision energy transfer, matched-load power, normal-incidence Fresnel, the series RLC response, the pendulum and Kepler. The unit adds a sorting by the exchange s ↔ 1/s and its corner.

U41 | S | Born weight 1/(1 + |ζ|²); real-amplitude ζ standard Cauchy, Born weights arcsine; complex ζ law 1/(π(1 + |ζ|²)²), Born weights uniform; ρ = I/2 | The Born rule |⟨φ|ψ⟩|² in the stereographic coordinate ζ = ψ₁/ψ₀, the Fubini–Study measure pushed forward stereographically, and Hughston–Jozsa–Wootters 1993. R4 was killed by Claude's error measure, not by a departure from the textbook.

U42 | S | measurement weight |1 + η̄ζ|²/((1 + |ζ|²)(1 + |η|²)); sin²2θ = 4V²/(Δ² + 4V²); CHSH = 82/29 and 2√2; agreement to 10⁻⁴⁰ | cos²(Θ/2) for spin projections, Cayley/Rodrigues gate composition, Rabi's formula, the Breit–Wigner phase shift and Tsirelson's 2√2. The unit calls itself "a rewriting checked to the last digit".

U43 | R | 1/(1 + s²) + s²/(1 + s²) = 1; far side ∝ 1/s²; 2D Cauchy with a 1/d² peak for a spherical wave on a flat screen | The numbers are the Born rule, cos²(θ/2) = 1/(1 + tan²(θ/2)), and the inverse square of an outgoing spherical wave. What the unit adds is calling the Born weight's far side "the inverse square's form", an interpretation.

U44 | R | plain 2D law h³ (half within √3); faced law h⁴ (half at the corner); Born's weight h², π·ln(1 + R²); three-outcome medians √3 and 1.5538 | Each law is a textbook distribution: the projected-isotropic Cauchy (Student t with one degree of freedom), the Lambert-weighted law (t with two degrees of freedom), and the Fubini–Study and real-projective measures on state spaces. The unit itself calls the sort "a reading".

U45 | S | concurrence 2hv = 2s/(1 + s²); CHSH max 2√(1 + (2hv)²); (2hv)² + (h² − v²)² = 1; Schmidt-slope laws peaking at s = √2 ± 1 | Wootters' concurrence for a pure state, 2|ab| in Schmidt form; the Gisin and Horodecki maximum CHSH; Jakob–Bergou complementarity; the Lloyd–Pagels and Życzkowski–Sommers induced measures. The unit credits the identities to these authors and claims only the reading.

U46 | S | leftover 2π·s²/(1 + s²); Leek within 1%; Zhang NV ~20% off; Zhang–Wang share and phase apart 12–15%; Sjöqvist slope r times the pure loop's, visibility r; NMR passes and fails as listed | Berry's phase for spin ½, γ = Ω/2 = π(1 − cos θ) = 2π·sin²(θ/2), with s = tan(θ/2). That this equals the opposite outcome's Born weight is the same identity. The mixed-state phase and visibility are Sjöqvist et al. 2000, which the unit says it "restates and changes nothing". The kills test textbook formulas against data, so they are not SHV numbers lost.

U47 | S | shape depends only on β = v₀²/(gL) (to 10⁻¹¹); best launch slope ≈ 1 − 0.2100·β | Newton's equations with quadratic drag and dimensional analysis. The optimal angle below 45° under drag is textbook. The "possibly each source's share" remark gives no number.

U48 | S | angular momentum gain 4π(μ/M)(v_rel/c) an orbit; first-order momentum breaking; third- and second-order losses when aimed at the extrapolated position | Laplace's 1805 retarded-gravity result and the velocity-extrapolated (Liénard–Wiechert-like) field (Carlip 2000). The unit says "every number is classical".

U49 | M | proof-step counts, 7 steps against 4; identities checked to 10⁻¹² | Compares derivation lengths: the characteristic-function route, Green's equivalent layer, the polar proof. No measurable physical quantity is in it.

## Count

- S: 20 (U26–U39, U41, U42, U45–U48)
- R: 3 (U40, U43, U44)
- D: 0
- D-lost: 0
- M: 1 (U49)
- Total: 24
