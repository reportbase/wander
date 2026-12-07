# wander: what the smoke test checks

Moved verbatim from `CLAUDE.md` on 7 Dec 2026 (SPN R1530). `npm test` runs `tests/smoke.mjs` in headless Chromium; these are its parts.

  1. **Fly:** presses Fly, looks around, flies and taps a body. Then the bodies load and wear
     their files, and moving about works: holding W gathers speed (5 to 30 a second) and
     letting go glides; a tap beside a small planet takes it, going round brings it to about
     40° across, and, once that approach has settled, zooming brings it nearer by its distance (`where().dist`; never closer than 1.35 of its radius).
  2. **Labs:** runs `labs.html?lab=all` (a few minutes; TMP and TRK are the slow ones).
  3. **labs.html:** a card per lab, BAL run from its button, and `index.html?lab=`
     forwarding to `labs.html`.
  4. **sweep.html:** every example lays on the sweep, and the cursor sweeps.
  5. **dial.html:** a sure "two" costs about 3, 2 and 3 at s = 0.5, 1 and 2 (least at one pixel across).
  6. **sphere.html:** the address is the same at any scale, the octant's area is π/2, and the body's bands are off far
     away and on close up.
  7. **demos.html:** every page it links to is there, and the flying page's "demos" button opens it; **essays.html:**
     thirty-nine essays, every page of the site it links to there. **explainers.html:** its links into the site answer.
  8. **thin.html:** grains lit × brightest grain is the light caught, 1/v² everywhere; near full brightness, far one grain dimming 4× per doubling.
  9. **ladder.html:** parallax gives out by 30,000, width by 400,000, light reads past both (and gives out with photons counted).
  10. **sky.html:** the lit share within 0.01 of 1 − e^(−L/λ); always been, the whole sky lit.
  11. **Gameplay sketches:** each page's one mechanic through its hook (dimming, stages, the ladder's locks and light, the
      sky's count read back as time, a half-ball cut 30° near and far; trick shots: the preview is the shot, contacts exactly on
      h + v = 1 (but for a few in clusters, within 1%), the row of four's pot out of sight at 3 deep and in sight at 4, a bare tip
      turning the white 30° at f = ½, spin's textbook results, throw both ways, spin passed on, a massé bending, a jump clearing a ball,
      backspin passed and follow lessened by the grip, a ball jumped off the table; every challenge missed as set up and
      solved by its reference shot, a missed try put back and a solved one counted; the throw challenge missed with the
      grip off; a shot played through heard, the cue's tap, a contact and a pocket; the pull strip shooting at middling power).
  12. **facing.html:** the facing is 90° at the corner, 0° at A, 180° at B; the arc stands off the line 1 − 1/√2 there, its most.
  13. **levels.html:** by default the reader's lay, every level past the corner ln 2 wide, s = 8 at 1 + ln 8, six drawn; at
      `?lay=inplace` the near field in proportion, each level past the corner half the width of the last (s = 8 at 1.875),
      and one level fewer seen per doubling of the grain; the shape crosses ring edges, its broad form fewer; with the size divided out
      the depth averages 0 on the corner; a body from res/ chosen in the combo box crosses ring edges, a non-.tvf file refused; a draw .tvf curve read
      from its centroid (a 5-pointed star's tip over its dip as drawn).
  14. **walk.html:** 45° at d = V; far, v fills against a full h, near, h empties; steps per level V, 2V, 4V, …; steps left V·cot θ.
  15. **pool.html:** a break played from inside: every contact on h + v = 1, one reading alone decides only with all balls alike, the game the referee's;
      with cushions read as the ball's mirror image and pockets as filling the view, still the referee's game; read late (c = 50),
      carrying the image forward beats taking it as now.
  16. **flight.html:** the corner keeps its row from 50 m to 1.6 km; by v/h the level edges keep theirs, the first edge the corner,
      8 lines a level; by metres the edges slide; a post is recovered exactly with no step, within 10% at 2v at a pixel step, worse at 8v, a bearing only at 400v; the lay true to the corner, each doubling past it ln 2 wide; the strip folded holds 0.1v–100v, h/v throughout runs off the top, v/h off the bottom.
  17. **pool-infinite.html:** the books balance through 2 s and a pan, the window holds the world's density, the work for a world
      16 times wider within 10%, and zoomed out the window stops growing.
  18. **mountain.html:** the range's ends at 45°, 18 of 36 fingers on it, the same at a thousand times the scale; mountain
      equals thumb reads 1 mi at 0.5 mi, off by 20, log₂ 20 doublings; one thumb walked recovers d = 10 and V = 20; the
      two vantages on the thumb π/2 × 2/π = 1 (the 36 fingers' mean shadow within 0.001 of 2/π), to the ends at 45°
      1.1107 × 0.9003 = 1, the same at a thousand times the scale; the mountain as H puts the reader 0.5 range-widths off.

  19. **play-marbles.html:** the pour of 500 at rest in the bowl, the bowl and table carrying the weight within 1%; the arc seen
      ahead ends at its first contact; a throw near the rim knocks marbles out and is heard (glass, bowl, felt); the pull
      strip throws.
  20. **zoom.html:** the held window the same width in levels at every H (17 on the reader's lay, 10 on the in-place at
      n = 32, L = 12); doubling H shifts the levels exactly; addresses per level 4, 8, 16 inward, n·ln 2 past the corner,
      the in-place lay mirrored (4, 8, 16, 16, 8, 4); a cluster told apart at the corner and lost into home under a large
      H; detail absolute inside the corner, relative past it.
  21. **parallax.html:** the error per step 1 at the corner and 2.125 two levels either side, the same at k and 1/k; the
      band 10.966 levels each side at ε = 10⁻³; the error round at the corner, stretched by d/(B/2) elsewhere; one reader
      alone holding only rays.
  22. **sphere-cube.html:** every point of a turning sphere lands on one point of a cube and comes back to rounding at
      e = 10⁻³, ½ and 1, the address the same at every extent, the face its largest component's; the even sphere gives each
      face a sixth, a face's middle quarter 38%, the wedge's faces a third each; with the extent unknown the readout says
      off by e/H; WebGL drew frames (three.js served from `node_modules` in place of the CDN); step 7, the two sweeps:
      v₂/h = tan z and v/√(h² + v₂²) = tan a, even in both angles v ≤ h 0.3426 and h largest 0.2326, even over the wedge
      ½ and ⅓ (the 1,600 drawn within 0.02), the top quarter of height 25% of the even wedge, Lambert's map equal-area;
      the truth for V*/H = 3, V₂*/H = ½ at (2/9, 2/3, 1/9) and the drawing at the centre (⅓, ⅓, ⅓).
  23. **paths.html:** the share of the sweep measured along each path (as chords) is its closed form; all three fair and ½
      at the corner, 0.250, 0.293, 0.207 at 22.5°; the mean climbing ρ(0)·ln 10 a tenfold on each; sin² 2θ with its
      median at the corner and the mean 4/π; π/2 and 2/π at the horizon, product 1; v/h = ∞ at 90°.
  24. **h-limits.html:** past the world's ends the number line, the logarithm and the reciprocal exactly, a corner only
      with H inside; the world lost whole into home, past the edge, into the horizon at the thresholds; 24 and 17
      addresses at H = 1; a pair best told apart at √(x₁x₂), arcsin(1/3) for r = 2; one object's detail flat past the
      corner on the reader's lay, nΔ/H inside, most on the in-place lay at √(x(x + Δ)); with unlimited addresses all
      31 held apart at every H.
  25. **h-chain.html:** one reader's even sweep gives back the unit circle for every figure and size; two standpoints 2H
      apart hold all 72 points at the best H and none at 10⁻³ or 10³; H of 0 or one standpoint, only rays; five parties,
      the near field 1/6; physics relabels and nothing moves.
  26. **wedge.html:** from home the three parties at an equilateral triangle's corners and every direction at its shares
      (to rounding), the pairs' corners its medians; Lambert's map: six chambers a sixth each, v = h halving it, the
      corners meeting at v = 1/√3; H moves every thing along its own ray, never across, merging more into home as it
      grows and leaving more past the edge as it shrinks; every situation reaches every direction in one scan, holding
      1, 1/24, 1/24, 1/576 of the wedge at once; the drawing at the centre, (0.2, 0.6, 0.2) with V known, the truth with
      both known; step 7: positions round-trip through (longitude, latitude, turn), the hand on the sphere is R·d, the
      eight octants tile the sphere (3,000 directions, each in exactly one), the octahedron's 24 turns put the wedge on each
      octant three times, an even turn's wedge holds an eighth of 40,000 even directions within 0.01, and from home the
      wedge's points land in the same place at two positions.
  27. **wedge-browse.html:** 2⁵³ − 1 items, every halving's two counts adding exactly (200 descents to the finest
      address); the drawn cells and items adding to all of them in five states; at w = 1 and the drawing at 0 the view
      the wedge itself; the gold at tan 1 for a second moves the blue 0.4 in rapidity, letting go re-centres on it; the
      radius keeps the blue's place, or moves the window to it; items found by index in their finest cells; item
      4,503,599,627,370,495 at the triple corner with its total at the corner; from home nothing moves with H.

  28. **two-readers.html:** scaling the world moves no direction from home and not the central shape, its amounts all by
      e^Δa₀ (four shapes, three ρ, three a₀); on the circle the ray at half the central angle; the writer only with all
      three, at the true size; a uniform sweep's inscribed median within 0.05 of 1, its mean climbing, the central mean
      within 0.01 of its exact value.
  29. **pinhole.html:** the reading unchanged by k = 10⁻³, 7, 10⁶; V* = ∞ at (0, 1), 90°, off the flat screen; equal
      breadth and distance at 45° and half the turn; the ruler reader's amounts move by k, their quotient does not; a uniform
      sky's share within q = ½, 1, 2 within 0.01 of 1 − 1/√(1 + q²), its density (2/π)·cos³α.
  30. **write.html:** the nullities 4, 1, 0, 0, 1, 0, 1, 0 in three scenes; the breadths written in A's H from one known move
      and the same from two; B's off by H_B/H_A until one number is sent; metres after one notch (all to 10⁻⁹).
  31. **room.html:** scaling the world by 10⁻², 7, 10² moves no address, shape or room-unit size; a thing's size in room
      units the same at every distance; moving the chair changes its address and not its shape, reshaping the table its
      shape and not its address; the hand pointed at the ball meets it; one known step writes the room and every place; the
      chair put 1 m from the wall.
  32. **room-walk.html:** one standpoint gives directions and one radius a thing, nothing placed; the path places all five
      from directions alone in the first leg, exactly; scaling the world by 10⁻², 7, 10² moves no direction, place,
      breadth in H or shape, the radii and the metres by k; walking round the table fills at least 8 of its 16 directions;
      the tree at 2.5 m read by both sweeps, at 30 m by parallax only and placed exactly, at 8 km a ray and unresolved; first
      facing three ways, the map the room's turned, exactly.

  33. **one-read.html:** at V = H the ray at θ and the radius at 2θ meet at every θ, at V = 2H and H/2 they part; arc over
      chord times chord over arc 1 throughout, π/2 and 2/π at the end; at 45° v/h = 1 and g = ½; at 30° foot ¾, height √3/4; the landing
      point e^(2iθ) at +1, i and −1, and the Cayley disc's −e^(2iθ), zero at −1 and the horizon at +1.
  34. **sweep-zero.html:** counted by its own turn the share counted is the share turned and the median 1; a clock alike on
      both sides keeps it, a lopsided one moves it, a flat screen to 2, half its edge; a stop is a new zero; 30° then 40°
      compose to tan 70°, once round to no turn; a turn carries the Cauchy onto itself.
  35. **writer-readers.html:** one standpoint the frame (product 1), no size, every ghost box on the same rays; two a step
      apart V*/H exactly, the depth unread; the step counted 3 m; the writer 3 m by 1 m; scaling the world by 10⁻², 7, 10²
      moves no reading and nothing in H, the metres by k; on the writer's number line every stride the same length, on a
      reader's lay shorter past the corner.
  36. **theorem6.html:** scaling, reshaping, reshuffling or thinning what arrives moves no address, the median at the corner;
      the median commutes with every increasing f tried, the mean only with the affine one (Jensen's way for the convex);
      quartiles √2 ∓ 1, the mean climbing (2/π)·ln 10 a decade; the line and the square's edges with median 1 and a
      climbing mean, a lopsided weight's median off the corner.
  37. **head-turn.html:** a pure turn places nothing and shifts nothing; the head (10 cm off its axis, a quarter turn) reaches
      100 m at 1 mrad and places every post inside it exactly; 30° and 150° reach alike, 50 m; the eye alone 1–10 m at
      1 arcmin; fixating 2 m, nearer posts shift one way and farther the other.

  38. **recover.html:** one reader's readings are the sweep's own directions to 10⁻¹², the same for two bodies; the wedge
      at three positions holds an eighth of the directions, v ≤ h for half, the near field in both a third; three readers
      place every point in |AB| to 10⁻⁹, ×10³ moving none; WebGL drew frames; step 5 says "the body itself". Step 6,
      many bodies: the census painted alike at ×10³; at ε = 0 every seen point in |AB| to 10⁻⁹, ×10³ moving none, no
      body a direction only; at ε = 10⁻³ the nearest bodies keep their shape, the farthest are directions, some are
      hidden, and a finer ε holds more. Step 7, the inscribed reader: all addresses v ≤ h ½ and the near field ⅓ with
      any bodies; the mirrored field's met addresses at the corner; the painting the same at ×10³; equal-angle pixels
      exact at ε = 0, banded at 10⁻³.
  39. **moon.html:** the detections unmoved by ×10⁻³ and ×10³; ω read from them to 1%; the smooth moon's τ to 8% and, its
      radius known, its distance to 2%; the painting R/GM the same under ×7 while its radii move by 7; more of the face
      painted over the pass than at once.

  40. **from-home.html:** ranged points on the outline to 10⁻⁹ and the face from them at correlation 0.999 or more with the
      centre given; the hull containing the moon (within 0.03 of its radius) and more than 5 times as far off away from where
      an edge grazed it; ×10³ moving no detection or hull, the ranges by k; with the centre fitted, distance and speed to 1%.
  41. **depth.html:** from a cell's point the Cauchy puts half in the cell, every tile's area 1, parent to child arcosh 3/2
      and siblings arcosh 3 at every level; across the middle of level 10 the tree takes 20 steps, the tiling 1; 0.8125 is
      0.1101, cell 13 of 16; the kept cells add to the whole; the two fades never closer than 0.2227; a step half kept 3.09
      levels coarser than the reader's own cell (own level 0.0269), a smooth bump 2.61; equal sources part at 2/√3, 2 and
      2·artanh(1/√3) (Cauchy, Gaussian, sech²), a cusp at once, a tenfold fainter one at 3.406 and 3.354; the closed window
      at γ = ¼ 0.36952.

  42. **room-ratios.html:** scaling the world by 10⁻¹, 7, 10 moves no address and no place in steps; a thing's ghost at ½
      and 2 about the eye gives the same addresses; 45° across and up reads 1 and 1; one step's two rays cross at every
      corner, in steps, exactly; the counted stride writes metres; the cabinet's distance over the ball's the referee's;
      from one place, distance unread.

  43. **boost-sky.html:** a uniform sky's V 0 for the Cauchy and the payload tabled once at η 0.5, 2, 4; with a sun the
      Cauchy's V 124.75 and the mixed sampler's 0.0684 the same at every η; the table rebuilt per view more than 10 times the
      Cauchy at η = 4 (4,098); with beaming the mixed below the Cauchy; the boost a slide of η on the level, exactly; with no
      lens the pushed directions one spherical Cauchy, through a lens of 0.5 off by more than 10% and the one-z shortcut biased;
      refit, V 0 with no lens, three z's below half of one's at λ = −0.5; a ring's density integrating to 1, three
      rings under a tenth of the on-axis fit's V for the squeezing lens at η = 0.5.

  44. **payload-free.html:** every world (trees, wall, curve, stars, sun, noise, empty) at sizes 1, 10³, 10⁶, 10¹² and unknown,
      with 15, 63 and 255 rays, gives back the turn's own readings tan θ to 10⁻¹⁴, the median at the corner, half the rays
      either side; the seven worlds paint differently; the equal-metres reader moves with the size and has none when it is
      unknown; swept half way, 32 of 63 addresses passed and only their payloads seen, at zero none.
  45. **payload-free-3d.html:** every world at sizes 1, 10⁶, 10¹² and unknown, on 16 × 16 and 32 × 32 grids, gives back the
      sweep's own [h : v : v₂] to 10⁻¹⁴, one set of counts per grid (at 32 × 32 v ≤ h, v₂ ≤ v within 0.01 of ½, v₂ ≤ h
      exactly ½, the near field within 0.01 of ⅓); the seven worlds paint differently; the equal-metres screen moves with
      the size and has none when it is unknown; in the room every ray meets a wall; WebGL drew frames; swept a quarter of the
      way, 256 addresses passed (eight rows), each meeting the room.
  46. **star-field.html:** every star comes back from its index at levels 0 to 40, inside its level's distances; the reader's
      view at N and 2N apart by under 0.02, 10⁻⁴, 10⁻⁷ at N = 2^20, 2^30, 2^40 (shrinking), exactly half past the corner at
      every N and at ∞; the totals the world's N; the writer's count doubling; the star pointed at is the star there; H from
      1 to 64 u leaving the reader's view as it was and sliding a star exactly 6 ln 2, 4 then 16,384 stars inside it; 256 of
      512 distance addresses inside H at H = 2^−4, 1 and 2^12, the first tan(π/1024)·H wide; in the K × K a star's direction
      address the same at H = 1 and 64 u and its distance address moved, the far rings the near reflected about H; star
      #123,456,789,012 found.
  47. **star-field-3d.html:** every star comes back from its index at levels 0 to 30; the reader's view at N and 2N apart by
      under 0.1, 10⁻⁴, 10⁻⁷ at N = 2^18, 2^30, 2^40, every pair at its corner (½) and the near field ⅓ within 0.01; H from 1
      to 64 u leaves the reader's view as it was and slides a star exactly 6 ln 2 along its own ray; 8 and 2,097,152 stars
      inside the corner; at H = 2^−4, 1 and 2^12 u, 16 of the 32 distance addresses inside H, the first one's width 0.049 H at
      each; star #98,765,432,101,234 found; WebGL drew frames.
  48. **star-dial.html:** every star back from its index at levels 0 to 30, level j holding 8^(j+1); every cell's four
      quarters adding to it exactly at H = 2^−4, 1 and 2^12; the drawn totals and stars adding to the held exactly in
      every state; the gold at tan 1 for a second moves the hand 0.4 and letting go re-centres on it; doubling H holds
      eight times the stars; star #123,456,789,012,345 found by its index at the triple corner and under the hand, in the
      same pixel at H = 2^14 and 2^13.
  49. **blueprint.html:** the world scaled by 1/100, 7 and 100 moves the writer's lengths and the payload reader's ranges by
      k, its shape and no address; 128 of 256 addresses below v = h from every home; the kitchen wall 6 m east of the
      living room's middle; every ray meets something; one counted stride writes the corners seen from each home in metres
      to 10⁻⁹, their places in strides unmoved by k.
  50. **blueprint-3d.html:** the world scaled by 1/100, 7 and 100 moves the payload reader's 2,048 ranges by k and not its
      shell; every address the same at every k from five homes, v ≤ h and v₂ ≤ v within 0.01 of ½, v₂ ≤ h exactly ½, the
      near field within 0.01 of ⅓; one counted stride writes the living room 12 × 8 × 2.7 m, the kitchen 12 × 6 × 2.7 m and
      the garage 7 × 7 × 2.7 m to 10⁻⁹, in strides unmoved by k; the writer's box 48 × 32 × 5.26 m × k (R445; the
      writer's sphere, 28.8 m × k, until then), every corner reader's wedge reaching its faces; WebGL drew frames.

  51. **ground.html:** on level ground every thing's (tan E + tan F)/tan F its V*/H and 1/tan F its d/H to rounding; one eye
      height tall at the corner, its top on the horizon; scaling the world by 1/100, 7 and 100 moves no reading, the metres by
      k; crouched to half height the twin reads 2 and the metres stay; a ½° tilt and a thrown ball misread.

  52. **writer-box.html:** moved, turned, resized and the world scaled by 10⁻³ and 10³, the 1,024 addresses unchanged and
      every landing on a face of the box (to 10⁻¹²), the landings moved by k exactly; v ≤ h, v₂ ≤ h, v₂ ≤ v ½ and the near
      field within 0.01 of ⅓; a real drag of the gold ball moves the wedge; the three vantages: the writer's camera
      orthographic, the address reader's at its standpoint, the payload reader's shell unmoved by k = 10³ and its mean
      moved by k; WebGL drew frames.

  53. **central-reader.html:** the hand: the fingers' readings the same at three looks, median 1, 12 of 24 at v/h ≤ 1, the
      light on them different at each; the shape unmoved by k = 10⁻², 10^0.5, 10², every amount by k; a circle flat from its
      centre; the modes of ln r 0.15, 0.08, 0.05 at n = 2, 3, 6, unmoved by k; harmonic measure: arcs (2α − arc)/2π to
      10⁻⁷, the Poisson kernel's mean z, the kernel twice the even turn's landings less the uniform one; ray and radius meet
      on the circle on the chord; arc over chord π/2 at 90°, v/h 1 at 45°; a real drag moves the reader.

  54. **glass-box.html:** v ≤ h, v₂ ≤ h, v₂ ≤ v ½ and the near field within 0.01 of ⅓; a ghost box ¼, ½, 2 and 4 times as
      large about the reader, its pictures with it, painting all 4,096 addresses alike; the world scaled by 10⁻³, 7 and 10³
      changing no colour; the reader moved or the wedge turned changing over half the colours and no address; the paint
      drawn the paint computed; the reader's camera at its standpoint, the writer's orthographic; WebGL drew frames.

  55. **array-sweeps.html:** at K = 8 the readings 0.1 … 1000 at places 0, 2, 4, 5, 6, 7, 7 and the horizon in the last; the
      central sweep's index the same place at every θ; scaling the world moves no index; the values' log-shape unmoved by
      k = 10³, its mean by ln k; the writer's count index 0, 4, 7 against the turn index 4, 6, 7 at H = 10 and 1, 4, 5 at 50.

  56. **online-corner.html:** ski rental's worst, scanned over every stop, 1 + max(s, 1/s), the same at s and 1/s, 2 at the
      corner; the two-ray search walked to 10, 9, 10, 35/3 at b = 3/2, 2, 3, 4, each 5 + 2(r + 1/r); behind the start the
      extra walking exactly 2d₀, ahead none; the far constant the same at d₀ = 1 and 4.
  57. **dynamic-array.html:** in the band every resize lands at ½ (g = 2); shrinking at 1/g a push and a pop at the edge copy
      2N; pushes from C₀ make ⌈log₂(N/C₀)⌉ reallocations, doubling C₀ one fewer, none inside C₀; copying alone 3, 2, 1.5,
      times the waste 4.5, 4, 4.5, 5.33, least at g = 2; a random future under 2 copies an operation.
  58. **focus.html:** the finest relative cell π/K at the corner (K = 8, 16, 32); every thing looked at reads v/h = 1 and
      d/H = 1 at the finest cells, looked past coarser; the least travel to the next look at its median on the angle, the
      levels and the in-place lay: 1, 0.821 and 0.627 at a = 0, 0.2, 0.5.
  59. **fpv.html:** the turn's cell at the focus π/K within 1% at K = 16, 32, 64 over 10³ and 10⁷; its edges mirror
      images about the focus; log depth's over the turn's ln(X/n)/π; every twin told apart when looked at, at every K,
      fewer by log depth; the thing looked at at address ½; flown at for 4 s, half its distance and still at ½.
  60. **fpv-game.html:** a pair 1.25 apart about the focus told apart by the turn at K = 8, 12, 16, by log depth at K = 16 in
      ln 1.25 of its band (47% of places); the steady bot's foes in 60 s, the turn at least 0.8 of true depth's and over 4
      times log depth's and the standard buffer's, no friend shot; a real click on a foe in front scores.
  61. **grassmannian.html:** the exact laws of the count inside the corner sum to 1 (k ≤ 6); 20,000 planes of Gr(3, 6) on
      the exact law within 4 standard errors; the tangents' product ≤ 1 half the time in Gr(1, 2), Gr(2, 4), Gr(3, 6), a
      quarter in Gr(2, 5); one entry inside |x| ≤ 1 half the time at every (k, n) tried; ln P(all inside) within 0.02 of
      its curve at k = 8, 20, 60.

  62. **slide-rule.html:** every ratio between 24 things read as a gap equals division to 10⁻¹², and the slide's 1 on a
      thing reads each the same; a chain's links laid end to end equal its ends, a loop closes to 0, a 20% misread link
      leaves log₂ 1.2; tangent subtraction equals the turn from a new zero; scaling the world by 10⁻² and 10² moves no
      reading; 24 places for 276 ratios.

  63. **plane-sphere.html:** harmonic measure, the Möbius image of the uniform turn and 2L − U one curve in the plane (to 10⁻⁶
      at r = 0.9), its mean point z and the landings' centroid z/2; on the sphere harmonic measure's mean r, the boosted
      sky's 0.63203 at ρ = ½ (coth η − η/sinh² η), the nearest harmonic measure 3.84% off, a·L + b 2.6% and 5.83% off at
      r = 0.3 and 0.7, rapidities adding; two quarter turns of space 120° apart, of the plane none.

  64. **epicycles.html:** the Cauchy's blur each circle scaled by e^(−γ|k|), matching its direct sum to 10⁻¹²; to 10⁻³ the
      dent in a quarter of the circles' terms or fewer (85 circles), eight or more of the first ten standpoints at the dent;
      two dents in half the circles' terms, split at least 30% each way; the broad shape needing more aimed terms than circles.
