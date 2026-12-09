# PIT, class 2: the π in DIF units U28–U48 (18 units)

Read from `runs/dif/units.md` alone. Classes as defined: T a total of the even weight (or an area or count from totalling it),
V a declared V (unit circle, angle, period in radians, trig of an angle), C a convention, O otherwise, N no π.
A π is listed when the unit states it or uses a named constant or standard formula that carries it; a π that would
appear only if a quantity the unit leaves packed (e.g. a drag length) were expanded is not counted, and is noted.

U28 | none stated (tanh(D/2), x/sinh x, 4.807, the midpoint rule; Poisson summation's 2π is not in x = 4(K/N)·u′ as stated) | N | the threshold is stated in ln-chart slopes with no π
U29 | π in x = π·(stations per mass), with x/sin x and cot x; 2π in 1/sinh(2πu); π in cosh(πu) | V, V, V | the stations' period taken in radians (a Fourier mode e^(−2πu) of period one spacing) and sin, cot of that angle
U30 | 2π in sinh(2πH)/(cosh(2πH) − cos(2πf)); 2e^(−2πH); 2/sinh(2πu), e^(−πu); ln(1/σ)/π; 2e^(−2πh₃/p); sinc(πp/M); e^(−2πh/s); "the angle it subtends over π"; "its solid angle over 4π" | V ×7, T, T | the lattice's period in radians (wrapped Cauchy by Poisson summation, cos of the phase 2πf, the box's sinc); harmonic measure normalized by the half turn's total π; double layer by the sphere's total 4π
U31 | none stated (cosh d half-plane distance, Prony, Cramér–Rao) | N | separation stated by the standpoints' distance, no π
U32 | none | N | a depth rule from a dip's width, a ratio
U33 | none | N | the curve's total mass per metre (its 2πG not stated here)
U34 | none | N | crossings at ±√(D₁D₂)
U35 | none (A = 2Gλ, the line mass's peak, no π) | N | the 2πG of the total is cancelled in the height 2Gλ
U36 | 4π² in Kepler's third law (GM = 4π²a³/P², used to get the mass); the orbit's size "only as an angle"; the parsec's 648000/π (8.6 kpc) | V, V, C | the period in radians and the sky angle are declared angles; the parsec's π is the arcsecond-against-radian unit choice
U37 | the film's phase 2π·n·d/λ (a native oxide's d/λ in the dip's depth); the dip's place in degrees (ellipsometry's angles, Brewster's angle) | V, V | a wave's period in radians and angles of incidence; the absorption κ and the first-order coefficients carry no π
U38 | "angles sum past π" (Legendre, the flat triangle's angle sum); "added up over the whole it is 4π, the sphere" | V, T | angles declared at each vertex; the sphere's whole solid angle, a total
U39 | π in E/(πL) = 1/(1 + s²) and E(s) + E(1/s) = πL; cos nφ shapes about the axis | T*, V | πL is the hemisphere's projected solid angle, the total of the faced (cosine-weighted) law; cos nφ a trig function of the turn's angle
U41 | the standard Cauchy's 1/π (rebit ζ); the arcsine law's 1/π; 1/π in ζ's complex law 1/(π(1 + |ζ|²)²) (Fubini–Study) | T, T, T* | normalizations: the half turn's total π (twice, the arcsine law inheriting it); the plane total of the faced law h⁴
U42 | Bloch angle 2·arctan|ζ|; cos²(Θ/2); sin²2θ; sin²δ and the step at δ = π/2; CHSH settings at √2 − 1 = tan(π/8) and 2√2; a phase's winding; tan(Ωt/2); ħ in the Rabi and Breit–Wigner energies-to-time | V ×7, C | each the writer's angle or a period in radians (the paper rewrites them in slopes with a count of quarter turns); ħ = h/2π the convention joining energy and angular frequency
U45 | (1/π)·sech per unit of ln s for real amplitudes | T | the Cauchy's normalization (total π of sech over ln s, the half turn) ; concurrence, CHSH 2√(1 + (2hv)²), ½·sech² carry none
U46 | "a full turn times v²" (2π); Archimedes' cap share of the sphere (4π); "angle over a half turn" (Ericsson lune); "a quarter turn" at the hemisphere; ±3° | V, T, V, V, V | the Berry phase as a turn's angle in radians; the cap's share is area over the sphere's total; plate angles and phases declared
U47 | none stated (launch slope, β = v₀²/(g·L), "share of its sky" as a ratio) | N | stated in slopes and ratios; the drag length L would hide a cross-section πr² and the sky share a 4π only if expanded
U48 | 4π(μ/M)(v_rel/c) an orbit; (π/3)(v_rel/c)³ an orbit | V, V | rates per orbit, the orbit's period taken in radians (Laplace's secular term integrated over the orbital phase)

## Count (18 units)

- N: 7 (U28, U31, U32, U33, U34, U35, U47)
- all π T: 2 (U41, U45)
- any V: 9 (U29, U30, U36, U37, U38, U39, U42, U46, U48)
- any C: 2 (U36 the parsec, U42 ħ)
- any O: 0

O list: none.

\* Flag: two T's are totals of the faced (Lambert, cosine-weighted) law h⁴ = 1/(1 + s²)², not of the plain even weight or
its plain 2D form h³: U39's πL (projected solid angle of the hemisphere) and U41's 1/π in the Fubini–Study law. Read
strictly to the letter of T ("the even weight ... and its 2D form"), these two are O, making any O = 2 (U39, U41) and
all-T = 1 (U45).
