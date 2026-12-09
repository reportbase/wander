/* ═══ THE SWARM ENGINE ═════════════════════════════════════════════════════════════════════════════════════════════════
   (9 Dec 2026; Tom: "Proceed", to moving the flock held as pairs into one file shared by both repositories, as the pool engine
   is.) Vicsek's flock with each heading held as a unit pair (c, s) and the noise a turn drawn as a pair: no trigonometric call
   (VSK, plans/vsk-plan.md: 0 calls in 3.65 × 10⁹ particle-steps, one step equal to the angle route's to 3.3 × 10⁻¹⁶). The
   games page carries it verbatim inside its SHEEP_APP, between `// >>> copied from wander, unchanged: swarm-engine` and
   `// <<< end of swarm-engine` (games' tests/swarm-sync.mjs fails when the copy drifts). THIS FILE IS THE SOURCE: change it
   here, in wander, then copy it into games.html. A classic script; its one top-level name is SWARM_ENGINE. It reads nothing
   of a page; R is any function giving a uniform number in [0, 1).
   The bound of the noise is a pair (ca, sa) on the unit circle, the turn's largest either way. A writer who gives it as a
   slope k has (1, k)/√(1 + k²), no cosine asked for (`boundOfSlope`); a writer who gives it as an angle (Vicsek's η, the
   whole width, so a = η/2) has it turned to a pair once, with one cosine and one sine: the writer's (`boundOfTurn`, R1604).
   ══ */
const SWARM_ENGINE = (() => {
  // the bound from a slope: (1, k)/√(1 + k²), a ≤ π/2
  function boundOfSlope(k){ const l = Math.sqrt(1 + k * k); return [1 / l, k / l]; }
  // the bound from a writer's angle a (half of Vicsek's η), any a in [0, π]: one cosine, one sine, once a run
  function boundOfTurn(a){ return [Math.cos(a), Math.sin(a)]; }
  // a turn uniform within the bound, as a pair: a point drawn in the sector's box, kept if it lies in the unit disc on the
  // near side of the bound (one cross product), divided by its length; a point uniform in a sector has its turn uniform.
  // The box is x in [0, 1], y in [−sa, sa] when ca ≥ 0 (a ≤ π/2), and x in [ca, 1], y in [−1, 1] past it.
  function noise(R, ca, sa){
    const x0 = ca >= 0 ? 0 : ca, yh = ca >= 0 ? sa : 1;
    for (;;){
      const x = x0 + (1 - x0) * R(), y = (2 * R() - 1) * yh;
      if (x * x + y * y <= 1 && ca * Math.abs(y) - sa * x <= 0 && (x || y)){ const m = Math.sqrt(x * x + y * y); return [x / m, y / m]; }
    }
  }
  // a pair (C, S) divided once by its length; a sum of nothing (0, 0) keeps the heading it had (cf, sf)
  function unit(C, S, cf, sf){ const l = Math.sqrt(C * C + S * S); return l ? [C / l, S / l] : [cf, sf]; }
  // the turn (p, q) composed onto the heading (c, s) by tangent addition, written on the pair
  function turn(c, s, p, q){ return [c * p - s * q, c * q + s * p]; }
  // a heading drawn from the whole disc: a pair uniform in its turn, no angle drawn
  function anyHeading(R){ let a, b; do { a = 2 * R() - 1; b = 2 * R() - 1; } while (a * a + b * b > 1 || (!a && !b)); const m = Math.sqrt(a * a + b * b); return [a / m, b / m]; }
  /* One step of Vicsek et al. (1995) on a periodic square of side L: every particle sums the pairs of those within r = 1
     (itself included), divides by the length, turns by a noise pair within the bound, and moves v by its heading at the
     step's start (their eq. 1). F = { x, y, c, s } (Float64Arrays), P = { L, v, ca, sa }; returns v_a, |Σ heading|/N at the
     step's start. Neighbours by every pair (N² work): the engine's statement of the model, not a fast flock. */
  function vicsekStep(F, P, R){
    const { x, y, c, s } = F, n = c.length, L = P.L, h = L / 2;
    const nc = new Float64Array(n), ns = new Float64Array(n);
    let sc = 0, ss = 0;
    for (let i = 0; i < n; i++){
      sc += c[i]; ss += s[i];
      let C = c[i], S = s[i];
      for (let j = 0; j < n; j++){
        if (j === i) continue;
        let dx = x[j] - x[i], dy = y[j] - y[i];
        if (dx > h) dx -= L; else if (dx < -h) dx += L;
        if (dy > h) dy -= L; else if (dy < -h) dy += L;
        if (dx * dx + dy * dy <= 1){ C += c[j]; S += s[j]; }
      }
      const [c0, s0] = unit(C, S, c[i], s[i]);
      const [p, q] = noise(R, P.ca, P.sa);
      [nc[i], ns[i]] = turn(c0, s0, p, q);
    }
    for (let i = 0; i < n; i++){
      let X = x[i] + P.v * c[i], Y = y[i] + P.v * s[i];
      X -= L * Math.floor(X / L); Y -= L * Math.floor(Y / L);
      x[i] = X; y[i] = Y; c[i] = nc[i]; s[i] = ns[i];
    }
    return Math.sqrt(sc * sc + ss * ss) / n;
  }
  return { boundOfSlope, boundOfTurn, noise, unit, turn, anyHeading, vicsekStep };
})();
