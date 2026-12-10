# GEQ: the known equations of gravity from reads summed

*Plan and predictions written 10 December 2026, before the script was written or run (Claude; Tom: "Can we generate the
known equations of gravity with this", then "Yes, run it"). Every equation here is classical (Newton 1687; Gauss 1813 for
the flux law; Poisson 1813); what is checked is that each comes out of the sum of faced reads of R1621 and TOY, and where
π enters. Nothing above the "Runs" line is edited after the run.*

## The step from reads to Newton

A smallest thing at p reads along each direction u the paint P(u) = ∫₀^∞ ρ(p + r u) dr, the mass met along the ray; its
faces summed over facings weigh every direction alike (RAD, SML, TOY), so the composite's take is, up to that constant,
T(p) = ∫ P(u) u dΩ. Because a volume element seen from p is r² dr dΩ, T(p) = ∫ ρ(x) (x − p)/|x − p|³ dV, Newton's field
(G = 1, pointing toward the mass): the r² of the volume cancels the 1/r² of the pull, and no inverse square is put in.

## Predictions

- **G1, Newton's field from the reads.** (a) Exactly (sympy): for a uniform ball of radius a at distance D, ∫ chord(u) u dΩ
  = (4π/3)a³/D² toward it, M/D². (b) To 25 digits (mpmath): for ρ = exp(−|x|²) (M = π^(3/2)), the read-sum T at p =
  (0, 0, z) for z = 0.5 and 1.5 equals Newton's field M(z)/z², M(z) = π^(3/2)[erf z − 2z e^(−z²)/√π], inside the mass as
  well as outside.
- **G2, Gauss's law, the 4π the facings' total.** The flux of a point mass's take through a closed surface is 4π if the
  mass is inside and 0 if outside: exactly (sympy) through a sphere about it and through a cube centred on it (each face
  2π/3); to 25 digits (mpmath) through the unit cube with the mass off centre at (0.3, −0.2, 0.1) (4π) and outside at
  (1.7, 0, 0) (0). The 4π is the total over every direction, the whole sphere of facings declared; no read holds it.
- **G3, Poisson's equation.** For the Gaussian, the divergence of T is −4πρ exactly (sympy, radial form), so with T = −∇Φ,
  ∇²Φ = 4πρ.
- **G4, Gauss's law in the toy.** A ball of radius 1 (M = 4π/3) at the origin; 100 composites (each 1,000 smallest things in
  balanced spin pairs, K = 1,000 addresses, as in TOY) at the points of a Fibonacci sphere of radius 3; the flux of their
  takes, divided by the faces' constant ½·N, is −4πM = −16.755 within three standard errors and within 3%. With the ball
  moved to (5, 0, 0), outside the sphere, the flux is 0 within three standard errors.
- **G5, the limits, stated not tested.** The sum of reads is linear, so it gives only linear gravity: Newton, superposition,
  Gauss, Poisson. It does not give the equivalence of inertial and gravitational mass (a premise, R1229), Einstein's
  nonlinear field equations (gravity's own energy gravitating), light bending at twice the Newtonian value, or Mercury's
  perihelion advance; and reads of arriving paint point at retarded places, where a moving mass's pull points at its present
  place (MVM), which the paint would have to carry.
- Kill **KG**: G1–G3 fail in exact arithmetic (or to 25 digits where stated), or G4 outside its bounds.

## Runs

(Results below this line.)
