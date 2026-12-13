# wander: the files, and the dated rulings

Moved verbatim from `CLAUDE.md` on 7 Dec 2026 (SPN R1530; Tom: "Yes, do the pass and the CLAUDE.md split"). Each file's entry as it stood, with the dated rulings (R-entries) recorded under the entry they were made beside, most under `thumb-sphere.html`, `euler.html`, `papers/` and `plans/`. New entries go here; a new standing rule also goes in `CLAUDE.md` in a line.

## Files
Since 6 Oct 2026 (Tom's choice) the site is three files, no build step. Since 13 Oct things may load from outside (Tom:
"things can be loaded from outside"): Google Fonts, and three.js from the jsDelivr CDN for `sphere-cube.html`:
**Wander is for physics moving forward** (5 Dec 2026, Tom: "Wander is for physics moving forward."): new work here is physics,
tested on measured data or exact mathematics; pages and engine work only where they serve a physics test.
**No games in wander** (5 Dec 2026, Tom: "I never want games in wander"): a new game goes in the games repo
(`reportbase/games`), never here. Domino chains (`play-chain.html`, built here the same day) was taken out; the older
`play-*.html` gameplay sketches predate the rule and stay until Tom says otherwise.
- `world.js`: **Wander's world, shared by both pages**: the constants, the solids,
  the systems and their ticks (`tickSystem`), the signals' speed and arrival
  pieces, the readout's distance step, and the reading functions the live readout
  shares with the labs (`plxTwoPart`, `twoAt`, …). A classic script whose top-level
  names both pages' scripts see (that is how both can assign `starsNow`). Moved
  out of the old single page line for line. **A change here changes the labs'
  world: run every lab after it.** Since 9 Oct it also holds brightness (`lightAt`, L·A/(4πd²), the
  inverse square), read only by LAD's third run (the standard-candle rung past the resolution limit).
- `index.html`: the flying page (the world drawn, the controls, the readout, the
  live-view test hooks). Its "lab" button opens `labs.html` and its "demos" button `demos.html`; `?lab=CODE` and
  `?lab=all` forward there; `?lab=0` hides the button.
  Since 1 Dec 2026 (Tom: "do the same for wanderer", after draw's, 3d's and the games page's foot the same day; THE FOOT
  HAS NO PLATE in the script) the reading strip at the foot has no band behind it: the world is drawn to the window's foot
  (`viewH` is H − SCAN) and the strip over it; `#footBtn`, in the upper left under the ring of directions, puts the strip
  away and brings it back (gold while away, remembered as `wander.footOffV1`; `window.__foot`). `STRIP` in `world.js` is
  unchanged and still where the strip is drawn. The strip is a chart on the canvas, not buttons, so draw's "names in a
  popup" and "the ring to both ends" have nothing to change here.
- `labs.html`: **the lab, and the file to edit for any lab.** The explainer and a
  card per lab on top; then THE LAB BUDGET comment, the lab notes (`#labPane`,
  hidden, the cards are built from it), and the script with THE LAB GUIDE and every
  lab's code. `?lab=all` / `?lab=CODE` run outright and show the full report (the
  smoke test reads it); `?run=…` does the same on the cards.
- `res/`: the suns, planets and moons, as `.tvf3d` fields (the 3d studio's and the games
  page's format: radius and colour as series in cos(nπh) and cos/sin(mθ)), written by
  `node res/make-bodies.mjs` (seeded, so it writes the same files; add a body there and
  list it in `BODY_FILES` in `index.html`). The flying page fetches them in the background
  (`fieldGrid` folds each onto the solids' grid) and dresses each system's star as a sun, its
  planets, moons and belt, chosen by the body's key; they are lit by their own star
  (`lightOf`, the 8th vec4 of a body's record), and suns give light. Each body's radius is held as
  its ball plus relief in three bands (broad, middle, fine, by max(n, m); `fieldGrid`), and
  the shaders add each band only once its features cover a few pixels (`bandW`): far off a
  body is a plain ball, close up its craters and mountains show. Looks only: motion,
  reading and the labs are unchanged, and `world.js` is not touched. Until they load, plain balls.
- `sweep.html`: **the sweep device** (7 Oct 2026), a standalone page outside the world
  and the labs: an array of pairs of amounts, each divided by its own second amount, laid on the unit sweep
  g = (2/π)·atan(v/h) and read by a cursor, serially (4) or all at once (3), with the
  quarter circle (divided by the whole) beside it. `?ex=planets|shape|spread|line`,
  `?mode=parallel`. Not linked from index.html yet.
- `dial.html`: **the H dial** (7 Oct 2026), a standalone page like `sweep.html`: GRN runs 3–5
  (`plans/grn-plan.md`) on one screen. A model-free reader with pixels H wide reads two points one apart;
  turn the dial, look, slide h, approach from afar; charts of P("two") = min(s, 1) and of the cost of a sure
  "two", (1 + s)·max(1, 1/s), least at one pixel across (GRN's "corner", s = 1, is the resolution limit). `?s=` sets the dial; test hook `window.__dial`.
- `sphere.html`: **the sphere** (7 Oct 2026), a standalone page like `dial.html`: `number-line.md` §8 on one screen.
  Three unit relations and a scale k; the address on the octant (k changes nothing there); six chambers and the triple corner;
  the unit cube's faces; near and far for a reader with its thumb (R1633); a body with relief in three bands shown by its size in
  pixels (as `bandW`). `?v=&h=&f=&k=&P=&map=chambers|faces|reader|whole`; test hook `window.__sphere`.
- `facing.html`: **the facing** (9 Oct 2026, after SPN §1, "The line, the arc and the facing"; Tom: "a line does not account
  for a second degree of freedom"), a standalone page like `dial.html`. One sweep from A to B in unit relations: the facing
  2θ turns from toward B through square to the line (the corner, θ = 45°) to toward A; beside it the quarter arc off the
  line h + v = 1, most (1 − 1/√2) at the corner. `?t=` (θ in degrees); test hook `window.__facing`.
- `levels.html`: **the levels** (9 Oct 2026, Tom: "a demo that shows the circle in the middle of the page and the logritmic
  circles that halve outside the circle … until they can't be seen anymore"), a standalone page like `facing.html`. The unit
  circle holds the near field in proportion (radius s); past it each ring is one doubling of s, half as wide as the last
  (radius 2 − 1/s, the in-place lay), toward the horizon at radius 2. A ring narrower than one grain is not drawn (the
  resolution limit), so about log₂(R ÷ grain) show. A perturbed circle (Tom: "a pertibated circle that wrapped the circle that crossed the various
  levels") wraps it, s(θ) = s₀·exp(Σ aₙ cos(nθ + φₙ)), and the reader's level of detail is a circle at s = 2^k (Tom: "another
  circle the represents the LOD of the user"): inside it the shape keeps every bump, past it only its broad form (n ≤ 3).
  "Divide out the size" (10 Oct, Tom: "the corner is v = h … which is also the baseline from which depth is calcualted")
  moves the shape's middle onto the corner's circle and shades the depth, log₂ s(θ) levels, outward and inward.
  A combo box picks the shape (10 Oct, Tom: "add the ablity load a tvf file. add a combo box let the user select the shape"):
  the built-in one, a body in res/, or a file from disk: a .tvf curve (the draw tool's format, draw.html `parseTvfText`; read from
  its centroid, the nearest wall in each direction) or a .tvf3d cut at a height h (the equator by default); the outline
  read as s(θ) = s₀·(r/r̄)^k with a relief slider k. Since 11 Oct (SPN Prop 1.2 (g); Tom: "update levels.html") the default is
  the reader's lay, 1 + ln s past the corner, every level ln 2 wide, six drawn, no horizon on the lay; the in-place lay
  (2 − 1/s, horizon at 2) is kept at `?lay=inplace`: the same addresses by length, reality in 2H (Tom: "reality = 2H";
  "same length, not addresses"). "Depth" relabelled per R188.
  `?lay=inplace&g=&s=&shape=&lod=&depth=1&body=&relief=&cut=`; test hook `window.__levels` (now with `lay`).
- `walk.html`: **the walk** (10 Oct 2026, Tom: "the sweep is a walk from me to you … far away, you are increasinly difficult
  for me to get to you, and then acceleratingly difficult"; "You are vertical and I am horizontal. Show the sweep in terms of
  the horizontal's walk to the vertical"), a standalone page like `facing.html`. Me on the ground (breadth H, one step), you a
  vertical of height V = 10 steps, at distance d; the pair (V, d) is the bridge, s = V/d, v = min(1, s), h = min(1, 1/s). The
  sweep's angle is the angle I look up at your top, θ = atan(V/d): 0° on my horizon, 45° at d = V, 90° at your foot. Steps
  left V·h/v = V·cot θ; far, each level costs twice the next one in, the steps bunching toward the horizon (never reached);
  near, in proportion. Panels: the ground, the sweep in unit relations, steps left against θ. `?d=&walk=1`; hook `window.__walk`.
- `mountain.html`: **the mountain and the thumb** (11 Oct 2026, Tom: "build a demo about the worked example"), a standalone
  page like `walk.html`: OFS §10 on one screen, H the thumb and V the mountain (SPN R205). Thumb H = 1 mi, a range V = 20 mi
  wide at d = 10 mi. From nowhere, the blueprint from above; from the reader, 36 fingers spread evenly over the half turn,
  the corners at ±45° (the range's ends, the pair (V/2, d) at its corner), the ridge's elevation the ring on each finger
  that reaches it; "scale the world" (k multiplies V, d and the ridge) moves the blueprint and nothing in the reader's
  view (OFS Theorem 6, Proposition 8); mountain equals thumb on the reader's lay of distances (x, then 1 + ln x), read at
  0.5 H against the true 10 H, off by V/H = 20, 4.32 doublings; "walk one thumb" recovers d = H·s₂/(s₂ − s₁) and V.
  The two vantages (13 Oct, SPN R223; OFS §10 step 3): on the thumb's circle the outer reads π/2, the inner the fingers'
  mean shadow 2/π, product 1, H in H, the starting value returned (R226; it said "the thumb's true breadth"); to the
  ends 1.1107 × 0.9003 = 1; the mountain never enters.
  "The mountain as H" (30 Oct, SPN R599): as the unit, the range's ends a baseline placing the reader 0.5 range-widths off
  from one look; as the focus, a baseline 2d at parallax's corner, one thumb walked 10.025 times its error.
  `?V=&d=&k=&walk=1&asH=1`; hook `window.__mountain` (`reading`, `equalsThumb`, `walk`, `vantages`, `asH`, `lay`, `set`).
- `approach.html`: **walking to the mountain** (3 Nov 2026, SPN R650), a standalone page like `walk.html`, plain canvas. The
  thumb (2 cm at 60 cm, H/L = 1/30) held out the whole walk toward a house, tower or mountain (12 m, 60 m, 3 km), starting 16
  corners out: the view (the thumb fixed, the thing growing behind it, the words one in n / n thumbs), the reading on the
  quarter turn (ticks 1:8 … 8, the corner, the mirror ray), τ from two looks in ticks against ticks walked (steady −1,
  eased −½), the writer's ground (toggle). Count strides from the corner: at the foot V* = strides × H/L, 3.0 km with the
  0.7 m stride. Scale the world moves no reading. `?thing=&k=<log10 k>&pace=steady|ease&count=1&ground=0&u=&play=1`; hook
  `window.__approach` (`reading`, `cornerD`, `mirror`, `dOf`, `tauRead`, `tauExact`, `tauDotRead`, `stridesFromCorner`,
  `writeV`, `paces`, `set`, `state`). Not in the flying page.
- `shv.html`: **one vantage** (14 Nov 2026, SPN R976; Tom: "can we put these SHV ideas together into a small demonstration
  that shows them in one place?"), a standalone page like `facing.html`, plain canvas: R970–R975 in five panels. (1) What is
  held and what is shown: a plan of 420 seeded things, the keep rule over every direction in front, the flat screen's wedge
  (half-width slope 1.2/Z), the share Ω(a, b)/2π of a 16:9 screen (28.3% at ×1). (2) Made as needed: a blueprint out to
  10^D units π(D/48)² cells against the 28,917 the read scans, writes kept per thing changed. (3) A law in T, or state: car A
  placed from the tick alone (BigInt, any T), car B waiting behind it, stepped. (4) No trigonometry, no π: the half-slope 1/8,
  (63/65, 16/65), n turns and back exact, the float cos/sin way off by about 10⁻¹⁵, the digits the cost. (5) A bounce: balls of
  size 1 and 4 (r 3k, A 9k) seen from 20k away, slopes 3/4 and 3/20 both, ticks 60 and 120 under g = 1/50. `?Z=&D=&n=&T=`;
  hook `window.__shv` (`screenShare`, `sorted1`, `cells2`, `placeA`, `stepB`, `state3`, `retrace`, `bounce`, `bounceCheck`,
  `set`). Not in the flying page.
- `crosshairs.html`: **crosshairs in a field** (4 Nov 2026, SPN R667; Tom: "The way to understand reader geometry is with fpv.
  Create a field full of objects with wire frame and let the user point at the objects with H cross hairs and change the near
  and far field accordingly."), a standalone page, plain canvas, wireframe only. A first-person view of 140 seeded things
  (box, tower, pyramid, diamond, ring; 4 to 2,000 units, even in ln d) on a ground grid; drag or arrows to look, W A S D or
  the walk buttons to move. The crosshairs are the crossed thumbs: the thing they pass through (its box, a slab test) is the
  corner and its distance H (gliding on its logarithm, 0.18 s); each thing coloured by d/H: near field teal in proportion,
  the corner gold, far field violet dimming by log₂(d/H), labelled "0.42 of the thumb" / "one in 3.2" (all with labels on,
  the target always). A map of the field on the reader's lay (bearing from the look, d/H then 1 + ln(d/H), the corner ring,
  the K addresses tan(kπ/2K) as rings, half inside) and the lay as a strip. Hold H (tap, Space), K 16/32/64, scale the world
  ×10 ÷10 (H in units moves, no reading). `?yaw=&pitch=&x=&z=&seed=&K=&k=<log10 k>&hold=1&labels=1`; hook `window.__crosshairs`
  (`objects`, `target`, `H`, `read`, `lay`, `addresses`, `counts`, `pick`, `set`, `state`). Not in the flying page.
  Since 5 Nov (SPN R668; Tom: "Should be full screen. Any text you want to show should be hidden until the user ask for it
  from a menu. Explain all the ways H is used to create the scene."): full screen, the panels overlays; no text until asked
  for from the menu (☰): the readout, the map, the line, words on things (off, at the crosshairs, all), the crosshairs' name
  and counts, and "How H makes the scene" (fifteen numbered ways H enters); rings on the ground (the corner at H, one in 2,
  4, 8) on at first; ▲ ▼ walk buttons only on a touch screen. Params also `words=0|1|2&about=1&read=1&map=1&strip=1&hud=1&rings=0`;
  hook adds `show`, `menu`, and `set` takes `words` and `show`. Keep new text on this page behind the menu.
  Since R669 (5 Nov; Tom: "very buggy, moving around does not change anyhing."): a tap no longer holds H (Space or the menu
  only); the walk a third of the way to the target a second, doubling while held (×8 at most), the wheel a tenth; walking
  through wireframes, the box the eye stands in never picked; below the horizon the ground is met, its distance H.
  Since R670 (5 Nov; Tom: "3d cauchy would be centered at the crosshair … you have the cauchy on the ground."; "three
  thumbs … all intersect at the corner"): three thumbs (horizontal, vertical, depth) square to each other, the look down
  their diagonal (`frameOf`, `PHI`); a thing's three readings its reach along each in thumbs (`readings`); H the pointed
  thing's depth along the look over √3 (`reachOf`); the near field the one-thumb cube eye to crosshair (`?cube=0` hides
  it), the Cauchy's cos³ shading on the crosshair (`?density=0`), a reading below zero another wedge (grey); the map the
  wedge from home (the triangle); the ground rings and polar map gone. Hook adds `readings`, `frame`.
  Since R672 (5 Nov; Tom: "How can we show perfect fidelity at the center and increasing distortion moving away"; "Do both
  options with a menu toggle"): the menu's fidelity: blur by grain (default; `grainOf`, (π/K)·cosh(ln q) at the worst
  reading, things in blur bins on small layers, each blurred once), address cells (`layCells`, the view through a quarter
  turn's K cells on the flat screen, each filled with its brightest pixel), off. `?fid=blur|cells|off`; hook adds `grain`,
  `cells`, and `set` takes `fid`.
  Since R674 (5 Nov; Tom: "Things don't blur, they get compressed"; THM runs 2–3): blur replaced by "compress" (`dirGrain`,
  `shrinkOf`: each thing shrunk about its centre by cosh of its direction's worst pair level), the one-thumb circle (35.26°,
  fixed) and its three homes drawn; `?fid=compress|cells|off`; hook adds `shrink`, `dirGrain`, `homes`.
  Since R676: the three corner lines drawn through the crosshair, each home → corner → horizon (the third thumb, ringed);
  hook adds `corners`.
  Since R677: the squeeze is the direction's times the distance's, cosh(ln r) (`distGrain`; THM run 4).
  Since R679: compress lays the view by turns off the look (r = fa·α, edges drawn in pieces, the horizon bent), sizes the
  angle a thing spans, nothing shrunk (`shrinkOf` kept in the hook only); the circle at fa·35.26°.
  Since R680 (Tom: "Don't hide or blur the objects."): every thing at full strength, its colour its field (another wedge
  grey, not faint; far not dimmed), labels for all; the address cells removed (`layCells` gone, `?fid=cells` reads as
  compress); the menu's "view" toggles by turns / flat screen. `plane-thumbs.html` likewise shows every thing.
  Since R681 (Tom: "Add small objects on the ground and airplanes in the sky. I want to be able to zoom to both."): 160
  stones, cones and posts (0.1–0.5 units, 2 to 400 off; a second seeded stream, so the 140 stand where they did) and 14
  airplanes (20–60 across, 150–2,500 up, flying, wrapping at 4,500); things carry a lift `y` and a heading `hd`. A zoom Z
  (1–256, gliding): the wheel (shift+wheel now walks), a pinch, + and −, the +/− buttons bottom right, F to what is
  pointed at, 1 back; the drag and turn slow by Z. H held on an airplane keeps the look on it. `?zoom=`; hook adds
  `aim(i)`, `zoom(z, fit)`.
  Since R682 (Tom: "When I move the cross hairs to an object, it should have perfect fidelity. Moving away from the object
  should be increasingly distorted, by gentle at first"): the default view "true at the focus" (`fid=focus`): the radius
  off the look R(α) = α inside the pointed thing's angular radius a₀ (gliding), a₀ + gd(√6·(α − a₀))/√6 past it, the
  screen laid by the direction grain cosh(√6·α) (its worst pair level √6·α near the crosshair); squeeze 1% at 3.4°, 8% at
  10°, 28% at 20°, the front half within 35.7° past a₀. The view toggles true at the focus / by turns / flat screen.
  Hook adds `focusLay(a, a0)`, `a0`.
  Since R683 (Tom: "Did you use the tangent sweep for the gradient?", then "Yes, make it exact"): gd is the tangent sweep's
  turn on the level (gd(x) = 2·(atan eˣ − 45°)); "true at the focus, exact" (`fid=focus`, the default, `focusR`) lays each
  direction by its own three readings: R = 2·|turn − 45°|/C(φ), the turn atan2(c_j·e_i, c_i·e_j) of the pair turned
  farthest, counted from the pointed thing's edge e as a new zero, C(φ) = √2·max|cos(φ − φᵢ) − cos(φ − φⱼ)| (√6 on a
  thumb, 3/√2 between). True at the crosshair to first order, but the departure is first order in α (R/α 0.98 and 1.02 at
  3°, 0.83 and 1.20 at 34°), three-fold: squeezed toward the thumbs (the horizons), stretched toward the homes, creased
  where the worst pair changes, another wedge's directions past the ring. R682's round lay kept as `fid=round`. Hook adds
  `focusR(c, a0)`, `rateAt(φ)`.
  Since R684 (Tom, of the round lay: "it interesting, keep it as an option, but its heavily distorted, not what it
  actaully looks like."): by turns is the default again (`fid=compress`); the round lay is "silver ball" (`fid=round`),
  the exact one "grain, exact" (`fid=focus`); the toggle by turns / silver ball / grain, exact / flat screen.
  Since R685 (Tom: "we are looking for the correct math, not hard coded approximation."): the default view is equal area
  (`fid=area`, `VIEWS`): the reader's addresses are the directions uniform by area (OFS 5(e), R418), and the screen giving
  each the same room is Lambert's azimuthal equal-area projection about the crosshair, R(α) = 2·sin(α/2): scale 1 at the
  crosshair, radial cos(α/2), across 1/cos(α/2), 0.9% at 15°, 3.4% at 30°, 7.6% at 45°. The shading is each view's
  directions per screen area, sin α/(R·R′) (`viewDensity`): flat on equal area, cos³ on the flat screen, sin α/α by
  turns. "Grain, exact" (R683) removed (`fid=focus` reads as equal area), `focusR`/`rateAt` gone; the toggle equal area /
  by turns / silver ball (approximate) / flat screen. Hook adds `views`, `viewDensity`.
  Since R686 (Tom: "do the whole sky"): "the whole sky" (menu, a ◯ button above the zoom buttons, O, `?sky=1`) carries the
  equal-area view to every direction: the sphere a disc of radius 2 at zoom 1, the look its centre, square to the look on
  the dashed circle at √2, straight behind the rim; lines crossing the rim's seam are not drawn; zoom in from it. Hook adds
  `sky()` (the disc's centre, rim and forward-half radii, or null), and `set` takes `sky`.
  Since R687 (Tom: "the real cacuhy view is a tunnel not a sphere."; "it is a cauchy tunnel."): the default view is the
  Cauchy tunnel (`fid=tunnel`, *Reads and Writes* §7): the readings off the line of sight (r = tan α thumbs) laid by their
  addresses (R688; Tom: "why does it stretch at the horizon, it should actually bunch up the addresses."), radius
  2·sin(α/2) so equal room holds equal addresses, the rings at the corner (0.765) and one in 2, 4, 8 (1.05, 1.23, 1.32)
  bunching toward the horizon's rim at √2 (labelled with words on), flat shading; the whole sky is relabelled "the writer's
  sphere". The toggle: tunnel / equal area / by turns / silver ball / flat screen. Hook adds `tunnel()`.
  Since R689 (Tom: "N is known, in real cauchy N is not known, only K is culled"; "there severe distortion at the horizon, I
  see none in these demos"; "yes, make it default"): no stored field; things made from their cells at every scale 2^j
  (`WORLD`, `makeWorld`, `cellRng`, `worldNow`; j −3 to 11, one chance in `WORLD.p` a cell), only those spanning
  π/(8K) or more (`cullAngle`), the target kept by its key across remakes; the airplanes kept (`PLANES`). The default view
  `fid=addr`, by distance address: across equal angles (±75°), up the row (2/π)·atan(D/ρ) with heights at the rate
  (2/π)·D/(ρ² + D²), the thumb at the crosshair, rows one in 2, 4, 8 bunching under the horizon (labelled with words on).
  The toggle: by distance address / tunnel / equal area / by turns / silver ball / flat screen. Hook adds `addr()`, `cull()`.
  Since R1172 (Tom: "yes", to R1170 carried in) H is the pointed thing's depth along the look, the pick's distance, the
  hypotenuse (`reachOf`, the ground's g); the pick's three legs are H/√3 and the readings reaches along the thumbs over
  that leg, so the pick still reads 1 in all three and every field, cube and corner stands where it did; H's number is
  √3 times what it was (R1164's wording undone). The readout says "units to the pick".
  Since R698 (Tom: "Yes", to the tunnel as the quarter turn, after R696): the tunnel is drawn in the wedge only (`wedgeEdge`,
  35.26° at a home, 54.74° at a thumb, its rings clipped to it), the full round the menu's "tunnel turned all the way round"
  (`?round=1`); `tunnel()` adds `quarter` and `edge(β)`, `set` takes `round`.
- `heat-cube.html`: **a cube of heat** (6 Nov 2026, SPN R729; Tom: "if we created a cube of dots, could we color those dots
  based on the cauchy based on the touch of one of the dots?", "right, you would need to touch a dot and set a facing.",
  "yes"), full screen, three.js like `wedge.html` for the drawing only (the heat and the hook a plain script). n³ dots
  (8, 12, 16 a side), the writer's box; tap a dot to stand there, then taps look at a dot (or turn the look by sliders); H
  the distance to the dot looked at × 2^h; each dot coloured cos³α × sech(ln(d/H)) (heat, or near teal / far violet),
  behind the eye dark. Scale the world moves no colour; d and H²/d one colour. Beside the cube, the same dots as the read lays
  them ("show the cauchy compression"): across the look a disc of radius √(1 − cos α), along it (2/π)·atan(d/H) against the share. The reader's view (`?view=reader`, V; Tom: "can you show the readers view"): the eye's own
  view, every dot in front by its direction (Lambert's equal-area about the look), one size (no distance read), the heat
  painted about the crosshair; drag turns the look, a tap looks at a dot. Since R731 (Tom: "The border looks artificial";
  "this is geometry … there woulld not be any randommess or scatter. the heat map would be regular") the reader's view
  paints the heat as a regular map (16 bands of equal share × 32 equal turns, cos³α) under the grid's dots, D or `?dots=0`
  taking the dots away; it opens from the middle. No scatter (tried and withdrawn). Since R732 (Tom: "what happend to the cube. we
  could show the cauchy in the non-compressed cube form.") the reader's view opens on a flat screen square to the look (F·tan α):
  the cube's edges drawn straight, the equal-share bands at tan α out to the rim at infinity, cos³α exactly the heat per unit of
  screen; S or `?lay=area` the equal-area (compressed) screen, the edges bent. `?n=&eye=i,j,k&look=i,j,k&h=&k=<log10 k>&color=heat|fields&view=reader&lay=flat|area&dots=0`;
  hook `window.__heatCube` (`heat`, `heats`, `compressed`, `readerView`, `front`, `pairs`, `stand`, `lookAt`, `set`, `state`, `frames`, `webgl`).
  Not in the flying page.
- `thumb-sphere.html`: **the sphere and the Cauchy** (6 Dec 2026, SPN R1508; Tom: "a visualization of the cauchy in 3
  dimensions in terms of the sphere … The sphere wraps around in 3 dimensions and comes back to the same point. The cauchy
  starts from the same point, but instead of wrapping, it goes to the horizon. In both cases, the near and far fields are
  defined by the thumb."), full screen, three.js like `heat-cube.html` for the drawing only. A point P, the thumb H, the
  look along +z; the thumb's ball (radius H about P) the split. A ray at slope s meets the sphere of diameter P to C
  (C = P + H·look) at H·(s, 1)/(1 + s²), H/√(1 + s²) from P (near field, all of it; as s runs on it comes back to P), and
  the plane square to the look at C at H·(s, 1), H·√(1 + s²) (far field, all of it; out to the horizon); the product H² on
  every ray (inversion in the thumb's ball), one reading d/H on one and H/d on the other; they touch only at C. Both
  coloured by the direction's heat (1 + s²)^(−3/2); 1,600 uniform directions landed on both; the heat within s
  1 − 1/√(1 + s²), half at √3. Slider t = s/(1 + s); ▶ sweeps one ray through the look (the sphere's track closes, the
  plane's runs off). `?t=&az=&H=<log2 H>&dots=0&heat=0&play=1&about=1`; hook `window.__thumbSphere` (`sphereAt`, `planeAt`,
  `dist`, `share`, `heatOf`, `sOf`, `tOf`, `counts`, `sweep`, `set`, `state`, `frames`, `webgl`). Not in the flying page.
  Since R1509 (SCI) it draws the thumb's corner s = 1 in gold, the sphere's equator and the plane's one-thumb circle, and
  the ray's partner at 1/s (the sphere's mirror, the plane's r ↦ 1/r); the distance ball is a toggle (`?ball=0`); the hook's
  `sweep(s)` gives σ = 1/conj(1 + is), the mirror and the partner.
  R1510: one pick from the pivot defines the sphere, the plane and the inversion between them.
  R1511 (Tom: "Is shv the cauchy and the dhv the sphere", "Yes"): the Cauchy is the SHV's, the sphere held whole the
  DHV's; the sphere through the pivot is reached by the SHV (the Cauchy's inversion), not closed or even. **Say "the
  sphere held whole" for the DHV's, never "the sphere" bare.**
  R1512: the thumb's sphere x² + y² + z² = H² divided by x² is the read's Cauchy (projection from P, measure for measure;
  SCI run 2); a pick is a point on it; the near sphere is the Cauchy's inversion. `thumb-sphere.html`'s gold dot, hook `thumbAt`.
  R1513 (Tom: "Pi is needed to infer the sphere, and picking a thumb does not provide that."): from a pivot and a pick the
  Cauchy comes directly (heat, corner, shares round the look, no π); the sphere is inferred with π, as is the Cauchy's total.
  The SHV is the pick and its Cauchy, the DHV the sphere inferred with π. **Say the sphere is inferred with π; never that
  the pick lies on a sphere we have** (corrects R1512's "a pick is a point on it").
  R1514 (Tom: "Two for parallex and three for curviture."): one read a direction, two parallax, three curvature (Menger on a
  curve, a three-read loop's rational leftover on a surface; SCI run 3); curvature local and π-free, its total over the whole
  π's (the sphere).
  R1515 (Tom: "The dhv seems to be uniquely human, inference is human, not the universe"; "the universe acts like it knows
  the whole, but it doesn't, it just the mechanism of the universe, and we marvel that any thing at all is completed.";
  "Write an essay about this"): essay 39, `papers/essays/39-nothing-is-finished.md`, *Nothing is finished* (a soap bubble):
  the world takes and writes at each place, nothing holds the whole; an orbit's closing a fact about the sum of its steps;
  least action the global statement of a local law; π the mark of the inference; the DHV's wholes correct as the mechanism
  summed. Who infers left alone (R1346). README row ("thirty-nine essays"), `essays.html` card, smoke count 39 (not run).
  R1516 (Tom: "the reader must do a uniform turn to create the sphere, which implies a mechanical process only."; "The
  sphere would have to create with 8 separate facings. On a very uniform repeated mechanism could possibly do that."):
  **a sphere needs a mechanism, the Cauchy does not**: eight facings joined, round only with one thumb, one step repeated,
  the signs held and (in space) one rigid kind of turn; otherwise irregular. *Reads and Writes* §8, essay 39 §6.
  R1517 (Tom: "Measuring a rotating irregular sphere synchronously is one such mechanical process."): a roundness gauge's
  circle the spindle's turn repeated, the part only its departure, the sampling locked to the turn a known count (R1289).
  *Reads and Writes* §8, essay 39 §6.
  R1518 (Tom: "Update the demos"): R1515–R1517 as notes on `thumb-sphere.html` (its About) and `sweep-zero.html`, and
  their `demos.html` cards; visible wording only.
  R1519 (Tom: "But that creates a circle, not a sphere."): corrects R1517: one spindle a circle; a sphere a second turn
  joining the circles, the two composing as true rotations of space (a lapped bearing ball, every axis in turn).
  R1520 (Tom: "Gravity also seems to force spheroids not spheres"): gravity alone a sphere, with one spin axis a spheroid
  (circles about the axis), tides and lumps the rest. *Reads and Writes* §8, essay 39 §6.
  R1521 (Tom: "But the sweep itself is invarient, always the same. How the sweeps organize is the difference."): **the
  sweep never changes; the shape is how sweeps are organized** (R1516, R1519, R1520 its cases). *Reads and Writes* §8,
  essay 39 §6. **For new writing on shapes: put the shape in the organization of sweeps, never in the sweep.**
  R1522 (Tom: "The sweeps are the same structurally, but they each have their own selected thumb.   Can writes be laid
  down uniformly ?  Can you write a sphere?", then "Yes"): each sweep its own thumb, a read uniform for free; writes
  uniform only with one stride carried, endless on a plane, on a sphere all alike only to 120 (the finite groups' orbits;
  one repeated turn only a ring), past that 12 defects (Euler, Descartes's 4π); a ball written, the exact sphere the
  limit inferred with π. *Reads and Writes* §8, essay 39 §6; the 12 as the write's π Claude's reading.
  R1523 (Tom: "Update the demos"): R1520–R1522 as notes on `thumb-sphere.html` (its About) and `sweep-zero.html`, and
  their `demos.html` cards; visible wording only.
  R1524 (Tom: "Omega is not correct, it is simply the sweep for horizontal to vertical, not PI/2 or 45 degrees.. … No pi
  no limits are ever involved in continuous reads."): **Ω is the sweep itself, from the picked thumb forward, not π/2 or
  45°; a read has the thumb alone (a pivot and a picked point; H its writer's name, R1633), no V, no count of how far toward V; no π and no limit in a read; π/2, the sum of every h-to-v
  relation, the DHV's.** Supersedes R910–R916 and R913's "limits a read encounters"; Ω used as a number in the papers is
  π/2 marked the DHV's. *Reads and Writes*' opening and limit passages, essays 21 (head correction, retitled), 22, 26, 35,
  39, README row 21, `essays.html`. **For new writing: never call Ω π/2, a total or a limit a read tends to; never say a
  read is "even by its own measure".**
  R1525 (Tom: "If V becomes known, than DHV math using pi  and limits is appropriate."): **V unknown, a read, no π or
  limit; V known (by a write, to its precision, R598), π and limits appropriate.** *Reads and Writes*' opening, essay 21's
  head. **For new writing: slopes until a V is carried in; past that classical π, naming how V became known.**
  R1526 (Tom: "Update the essays and demos"): R1524–R1525 in essays 2, 14, 28, 31 and on `faces.html`, `two-points.html`,
  `thumbs-walk.html` and two `demos.html` cards; visible wording only.
  R1527 (Tom: "Update the physics paper"): R1524–R1525 in *Reads and Writes in Physics* head, §1.3 (a bridge is where
  π becomes appropriate, to its precision) and §2; no physics changed.
  R1528 (Tom: "Update the demos with the physics changes"): R1527 in the "In physics" notes of `one-read.html`,
  `ladder.html` and their `demos.html` cards; visible wording only.
  R1529 (Tom: "Update the essays with the physics changes"): R1527 in the "In physics" paragraphs of essays 6, 15, 17.
  R1530 (7 Dec; Tom: "How many times do we say this is classical math … And his many times do we say no new physics.",
  "Is it true that we have no new physics or math?", then "Yes, do the pass and the CLAUDE.md split"): **classical is
  the unmarked default**; *Reads and Writes*, the physics paper and the essays README say once, up front, that the
  mathematics and physics are classical unless marked and that no new physics is claimed (D6 a registered prediction,
  its derivation not accepted), and list the small results not found in print, each unconfirmed (ACT's K ≈ 4.807·N,
  PRX's pairing, GRS's linear term, ORB's stage × r/a); the repeated per-passage verdicts ("**Classical**", "the sorting
  is ours", "no new physics") taken out, sources kept as "Sources:", the marks left "checked", "reading" and "not found
  in print". The same request split this file: the per-file entries and the dated rulings moved verbatim to
  `docs/files.md`, the smoke test's list to `docs/tests.md`. **For new writing: do not stamp a result "classical" or "no
  new physics"; mark only what was checked, what is a reading, and what was searched for and not found.**
  R1573 (7 Dec; Tom: "i think thats what we should try to prove, that cauchy is a stage, and it can host different
  physics.", then "3", of Claude's three ways on: an exact run, a data plan, or writing it up): **why the stage is the
  Cauchy, by two routes that name no paint**, in *Reads and Writes in Physics* §2 ("Why the Cauchy: two routes", "What
  the stage hosts, and what is never the stage", "What data can do"), the abstract, the header, §12.2 ("Stacking on
  measured data") and the references (Knight 1976, McCullagh 1996, Lévy 1925, Feller 1971), and in essay 33 §19 (a
  thirteenth reading; its header and Sources) and its `essays.html` card. Turning: the one law on a line that every turn
  about the standpoint keeps. Stacking: a weight set by a height alone, even about the foot, whose heights stack, is the
  symmetric stable law of index 1, the proof in four lines; with the squares stacking, the Gaussian. A look and a
  measurement come by turning, a pull by both, a fading line by stacking in frequency; a spread whose widths add as
  squares is never the stage. Three cases met their routes on data before (§4.3, §6.4.4, §8.4); stacking on data is
  open. No run: the proof is in the text, not run. No new rule.
  R1574 (7 Dec; Tom: "Switch to use cauchy in the toolbars in all applications, create an array of buttons.      The
  array of buttons is the physics."): **the toolbar rings are on the Cauchy again**, R1266's line chart withdrawn for
  them: `makeRing` in draw, games and 3d lays chip k of n at the turn (k − f)·π/n by its slope (`RING_CAUCHY`, tangent
  addition from one tan(π/n), one arctangent for a drag), full size, a window of the chips with the rest turned to, and
  holds the chips as an array (`buttons`), the play on the Cauchy's stage (R1560). Games merged (reportbase/games#402);
  draw (reportbase/draw#158) and 3d (reportbase/3d#64) open for Tom. Probed at 390 px in headless Chromium in each; no
  smoke test run. `ring.html` here still shows the line chart and was not changed.
  R1575 (8 Dec; Tom: "Cauchy is the ultimate kull.  Without cauchy,  we would have navigate infinity", "The tangent and
  arctan are needed because the array is discrete. Reality does not need to do that.", "I think we under emphasize this
  kull.  It's the k vs n."): **the cull, K not N, is the Cauchy's first work, said first.** *Reads and Writes* gains a
  paragraph in the abstract ("The cull: K, not N") and §5's passage is renamed "K and N: the Cauchy is the cull" and
  leads with it; its toolbar sentences, still the line chart's, now say the Cauchy's (R1574) and add where a bar's
  trigonometry sits: one tan(π/n) a layout and one arctangent a drag, both converting between an index and a slope,
  needed only because the array is numbered. Cross-references to "K and N" follow (the stale "§6" at the frame passage is
  §5). Measured on `ring.html` at 1200 px, H 8: the Cauchy holds 23 at every N from 100 to 10¹⁵ and without end with two
  tangent calls a frame; the line chart tells 27 apart but lays 95 chips and 166 px of strips. Same day, before it
  (Tom: "Replace the remaining toolbars that are not cauchy"): games' row of boards and heading and tilt rings
  (reportbase/games#404, merged), `ring.html` (reportbase/wander#820, merged), 3d's unused `RING_LINE`
  (reportbase/3d#66) and draw's shape bar (reportbase/draw#160) put on the Cauchy.
  R1576 (8 Dec; Tom: "yes, make both edits", of a brief on the cull and gravity): **where distance alone culls a pull.**
  *Reads and Writes in Physics* §6.4.1 gains "Where distance alone culls a pull, and where it does not", after "A write's
  own heat: the pull": over a sheet the total is finite (2πGσ, half within √3·d), round a bounded cluster finite, in evenly
  filled space no value until a way of summing is chosen (Seeliger; the shell theorem gives (4π/3)Gρ·c for a ball centred c
  away), and Barnes–Hut's opening test named as an engineering cull of the same shape. *Reads and Writes* §5's "K and N"
  ends with one sentence pointing there; §1 is unchanged (R1531, R1485), and the toolbar sentence notes games' heading and
  tilt rings were taken out on 8 Dec (reportbase/games#405). Checked by exact arithmetic (quadrature to 10⁻¹⁰, shell
  theorem with a Monte Carlo); no run file, no plan: no prediction was at stake.
  R1577 (8 Dec; Tom: "To create trigonometry, the DHV must assign a number to V, it assigns V to H to create the uniform
  unit  circle."): **trigonometry begins where V is given a number.** *Reads and Writes*' opening gains a paragraph by
  that name after R1525's: the read has no V, so no trigonometry; the DHV gives V the number H, which makes the unit
  circle on which θ, sin, cos, tan, arctan and π are defined; a convention, not a write (R1175). §1's "A read uses no
  trigonometry" and §2's circle's equation point to it. Emphasis only, no new mathematics.
  R1578 (8 Dec; Tom: "But reads do not know V. It only knows it's own thumb, and declares it to be the median, creating
  proportional space in the near field and logarithmic space in the far field."): **the read's thumb, declared the
  median, in V's place.** R1577's paragraph closes on it: the declaration lays the near field in proportion and the far
  field in ratios (logarithmic given a value), with no V; the DHV assigns V, the read only its median.
  R1579 (8 Dec; Tom: "Declaring V to equal H is what creates the unit circle and trigonometry."): **the DHV declares
  V = H.** R1577's paragraph retitled "Trigonometry begins where V is declared equal to H" and closed on the two
  declarations, the DHV's (V = H: the unit circle, trigonometry) and the read's (its thumb the median: the two spaces).
  R1580 (8 Dec; Tom: "So shv and dhv have their declarations. Neither is clean. The only thing that is clean is when V
  and H is know, such as a held completed shape."): **neither declaration is clean.** The same paragraph closes on it:
  each declaration stands in for a breadth not known; only a completed shape held whole, V and H known, declares nothing
  ("Four things"' third case marked so); its amount in a unit still needs a unit carried in.
  R1581 (Tom: "Update the essays with the declarations"): R1577–R1580 in essays 2 §9 ("Two declarations, and the one
  case with none"), 4 §4 ("A declaration, not a measurement") and 14 §6; visible wording only.
  R1582 (Tom: "Update the demos with the declarations"): R1577–R1580 on `two-points.html`, `faces.html`, `mountain.html`,
  `levels.html` and three `demos.html` cards; visible wording only.
  R1583 (Tom: "Update the physics paper with the declarations"): R1577–R1580 in *Reads and Writes in Physics*' head
  note, §1.3 (a bridge replaces a declaration with an amount) and §2 "The read"; no physics changed.
  R1584 (Tom: "The sweep implies a walk ... It is not a walk, it is a density map defined by the cauchy distribution.";
  "Keep word, fix phrasing"): **the sweep is a density map, never a path.** The word kept; walk-like phrasings reworded in
  *Reads and Writes* (the Ω paragraph, §1, "Steps, never positions", the thumb as a mean share), the physics paper §1.3,
  essays 1, 2, 12, 14, 21, 26 and `two-points.html`.
  R1585 (Tom: "... density maps interacting, over the entire sweep, not as equation but the complete sweeps
  interacting."; "Yes, record it."): **whole maps meeting whole maps**, a reading, in *Reads and Writes*' opening after
  "The sweep is not walked": standpoint change, composition and stability carry whole Cauchy maps to whole maps; the
  equation the DHV's statement once V = H; a linewidth test proposed, not run.
  R1586 (Tom: "Update the essays with whole maps"): R1585 in essay 17 §6 ("Whole maps meeting whole maps") and essay
  33 §1; visible wording only.
  R1587 (Tom: "Record the first one in the papers"): **discrete things read; continuous reads write**, a bold paragraph
  in *Reads and Writes*' "The central hypothesis": the thing discrete, its read continuous, the read's write discrete
  again; the two change places at every step of the cycle. A thing with no facing takes (R1173 stands).
  R1588 (Tom: "Update the essays with discrete things read"): R1587 in essays 1 §1, 26 §3 and 37 §5; visible wording
  only.
  R1589 (Tom: "Update the demos with discrete things read"): R1587 on `write.html` (a note), `two-points.html` (a clause)
  and the `write.html` card; visible wording only.
  R1590 (Tom: "Should we call the trace the sweep ... pickimg our sweep, centerrd at the selected point."; "Yes. A sweep
  is a sweep of densities. Observation fills that sweep off densities with light, but it could anything as proved by
  the array examples."): **the trace is the sweep; a pick gives the whole density map centred on it.** "Trace" retired
  as a role in *Reads and Writes*, the essays and the pages (quoted rulings keep it); a bold paragraph, "Picking a point
  picks a sweep", after "Whole maps meeting whole maps".
  R1591 (Tom: "Omega and 1/Omega emerges from the integration and derivative of that sweep. ... But the shv does not know
  the vertical."; "Yes, record it"): **Ω is the sweep's total, 1/Ω the scaled law's height at home, and both need the
  vertical, which the SHV does not know.** A bold paragraph in *Reads and Writes* after R1590's; its "the sweep is Ω"
  lines now say Ω is the sweep's total, had once the vertical is known.
  Carried into the essays (Tom: "Update the essays with Omega as total"): 02, 14, 26, 28, 31, 35, and 21 with a correction
  note and a new title, "Omega: the sweep's total, had with the vertical" (it was "Omega: the sweep, not its total"),
  its README row and `essays.html` card to match.
  R1592 (Tom: "... shv does do consider totals, yet it uses the identities to cancel out the facing from the true discrete
  value of the thumb."; "Yes, record the first one"): **the identities hold whatever the total**, s × 1/s = 1 and
  Ω × 1/Ω = 1, so a read has the thumb's faceless 1 without the total; nothing performs the cancellation (R1322). A bold
  paragraph in *Reads and Writes* after R1591's.
  Carried into the essays (Tom: "Update the essays with the identities"): 21 (two notes), 26 (two places; "the read
  handing back the write it read" reworded so nothing performs it), 31, 35.
  And into the demos (Tom: "Update the demos with the identities"): `two-points.html` (a note and the last step),
  `faces.html` (the lede) and their `demos.html` cards; visible wording only.
  R1593 (Tom: "Isn't that what calculus is, the inverse of integration and derivatives"; "Yes, record it"): **calculus
  inverts operations, the identities invert numbers**, both holding whatever passes through; the product's 1 is the
  thumb's (heat 1 at home), not the fundamental theorem's; the theorem puts the total at the far end, the vertical. A
  bold paragraph in *Reads and Writes* after R1592's.
  Carried into the essays (Tom: "Update the essays with calculus inverts operations"): 31 §8 (a paragraph), 26 §7 and
  21 (a clause each).
  And into the demos (Tom: "Update the demos with calculus inverts operations"): `two-points.html` (the Calculus step
  and the closing note) and its `demos.html` card; visible wording only. No other page names the fundamental theorem.
  And into the physics paper (Tom: "Update the physics paper with calculus inverts operations"): a paragraph in §1.3
  after the declarations (R1591–R1593 together: the rate a read has, the total at the far end, the thumb's 1), and a
  sentence in §8.4 (Born's weight the rate, the arctangent its integral).
  R1595 (Tom: "Seems to me dhv and shv have different definitions of rotation.  In shv, rotation is shifting off the density map."; "Your explanation is correct, record it and add it to the papers"): **two rotations**: the DHV's a shift of angle (needs V = H); the
  SHV's tangent addition, which leaves the even map unmoved (z = i fixed) and moves the paint, a pick's sweep carried as
  its point m + iγ; a shift of the SHV's map is parallax, the pivot moved. A bold paragraph in *Reads and Writes* after
  R1593's, and a paragraph in the physics paper's §2 after "Relays and the exchange". Checked exactly and by a two-million
  draw simulation (numbers in SPN R1595); no script kept.
  Carried into the essays (Tom: "Update the essays with two rotations"): 17 §6 ("Moving the map", a bold paragraph) and
  14 §6 (a paragraph after the read's composing and flipping).
  R1596 (Tom: "... I used to think in terms of points or by extension indexes. That's why my base line is always
  arrays. ..."; "Yes, points seem the geometric version of an index."): **a point is the geometric index**; the array stays as the play and its
  index as an address, the density map the stage and the read. A bold paragraph in *Reads and Writes* after R1595's.
  Carried into the essays (Tom: "Update the essays with points as indexes"): 10 §8 (a bold paragraph) and 16 §7 (a
  paragraph before the code).
  And into the demos (Tom: "Update the demos with points as indexes"): `array-sweeps.html`'s note "An iterator, not an
  index" became "An address, not the read" (its "a read sweeps forward ... has only the next step" was walk language,
  withdrawn by R1584), and its `demos.html` card line likewise; visible wording only.
  And into the physics paper (Tom: "Update the physics paper with points as indexes"): a §2 paragraph after "The read
  is the heat map, and synchronous": a detector's pixels, channels or sky grid are the array, each an address where a
  count meets the map, never the read.
  R1597 (Tom: "The first thing that comes to mind under this new framing is gradients."; "Yes, record it"): **gradients: the read has the rate, not the potential**; a
  potential is a total from the far end, up to a constant; a gradient is the chart's (per s steepest at 1/√3, per ln s
  flat at the corner); following one moves the pivot, a write. A bold paragraph in *Reads and Writes* after R1596's and
  a §1.3 paragraph in the physics paper after the calculus one. Doc-only; the one number checked in floating point.
  Carried into the essays (Tom, to the next steps offered: "Yes"): 31 §8 (a paragraph after the two inverses), 17 §6
  ("Following a gradient", after "Two rotations") and 21 §3 (a dated note). And into `two-points.html`: a step
  "Gradients." after "Calculus.", posed at w = 1/3, where s = 1/√3, the stage's steepest gradient per slope; text and a
  pose only, no new drawing (R958). Probed: the step lands at s = 0.57735, no page errors.
  The physics test offered next was found already run: FCL runs 13 and 14 read a depth from a measured gradient (11 from the pull)
  (`plans/fcl-plan.md`); the physics paper's §1.3 paragraph now points to them rather than starting a second test.
  CLAUDE.md's standing rules grouped (8 Dec 2026, Tom: "1 2 3", the third, to Claude's offer to merge overlaps without
  dropping a point): 85 lines became 60 under eight headings (the sweep, the read and Ω; the two vantages; the stage and
  the paint; gravity; writes, counts and amounts; wording; where things go; the engine and crowds), duplicates of one
  ruling joined (R1173, R1184, R1234, R1346 each had two lines) and near-repeats merged (R1546 with R1584, R1540 with
  R1541, R1578 with R1580, R793 with R1577, R896 with R1175, R1176 and R1421); every R tag of the old list is in the new
  one (checked by script). A new rule goes at the top of its group.
  FWD (8 Dec 2026, Tom: "1 2 3", the first two: SPN §14's weight on the sweep, and the gradient per ln s): `plans/fwd-plan.md`,
  `runs/fwd/fwd.py` and `fwd2.py`, outputs `run1.txt`, `run2.txt`; LIGO strain by LGO's segment rule, cached outside the
  repo. Two segments (1245000000, 1258000000; 1255000000 fell in the O3a–O3b break, said as a fault of the plan, and
  run 2's start was committed before its fetch). Every prediction holds: a direction carries the turn's weight, a ratio
  of two totals the sum share's, told apart by quartiles and by curvature per ln s, both flat at the corner. Accounts in
  the physics paper §9 ("Which fair weight") and SPN §14 item 3. The gradient per ln s was tested in bins chosen here;
  no instrument binned natively in ln s on a fair ratio was found.
  ISO (8 Dec 2026, Tom: "Yes", to the next step after FWD): `plans/iso-plan.md`, `runs/iso/iso.py`, output `run1.txt`; SDSS
  DR17 de Vaucouleurs shapes by SkyServer SQL (query in the plan, CSV cached outside the repo). Asks whether the turn's
  weight follows isotropy or normality. Run 1: G0 (the premise, 2φ uniform) killed at KS 0.025, so the question is not
  tested; G4 killed by the same departure; a post hoc note places it near 90–110° and in round galaxies. Account after
  FWD's in the physics paper §9.
  Run 2 (Tom: "Yes", to shapes corrected for the PSF): KiDS-450 DR3.1 patch G9 by HTTP byte range (`runs/iso/iso2.py`,
  output `run2.txt`; the FITS layout read from its header, 600,000 rows, cached outside the repo). G0, G1, G3, G4 not
  killed; G2 killed in its letter (e₁ nearer normal than predicted). Accounts in the physics paper §9 and SPN §14 item 3.
  Run 3 (Tom: "Yes", to ISO on more of KiDS): the other four patches by `runs/iso/iso3.py PATCH`, outputs
  `run3-PATCH.txt`; every patch as G9 (G2 killed in its letter on each, the rest not killed).
  PQU (12 Dec 2026, Tom: "yes, write the plan"): `plans/pqu-plan.md`, `runs/pqu/presim.py` (output `presim.txt`, which set
  G5's bands before any data was read). The third system after FWD and ISO: a radio source's polarization, s = U/Q =
  tan 2ψ, on NVSS (VizieR VIII/65). Plan only: CDS answered "page unavailable" when it was written, so not even the
  columns are read; no run yet.
  Run 1 (12 Dec 2026, Tom: "yes"): `runs/pqu/pqu.py PATH/nvss.dat.gz`, output `run1.txt`; the catalogue from CDS's Harvard
  mirror (CDS itself still down), sha256 in the plan. G0, G2, G3 not killed; G1 killed (quartiles 1.5–2.5% off, an
  excess on the feeds' axes); G4 not killed on the whole, killed at P/σ ≥ 3; G5 killed (the 0.1° angles cut the tail, so
  a mean exists). Post hoc `posthoc.py`, output `posthoc1.txt`. A NaN fault (U/Q at P = 0) was fixed before the verdicts,
  recorded in the plan. Accounts in the physics paper §9 and SPN §14 item 3.
  VGT (8 Dec 2026, Tom: "Yes", to the Voigt stacking test): `plans/vgt-plan.md`, `runs/vgt/vgt.py`, output `run1.txt`;
  LIPhy CW-CRDS CO₂ spectra (Zenodo 7685149, CC-BY-4.0), found by a search that read no values, fetched file by file
  and not committed. V1, V4, V5 not killed (Lorentzian widths linear in pressure through the origin); V2, V3 killed (the
  Gaussian narrowed by collisions). Accounts in the physics paper §12.2 and SPN beside R1597.
  VGT run 2 (8 Dec 2026, Tom: "Yes", to testing run 1's boundary): `runs/vgt/vgt2.py DATADIR [FOCAL_MM]`, outputs `run2.txt` (aperture focal length 418 mm, assumed: the files do not give it) and `run2-noaperture.txt`; ESA SEOM-IAS CO FTS spectra (Zenodo 1009122, CC-BY-SA-4.0, sha256 in the plan), not committed; the ILS files are modulation and phase against OPD, Fourier-transformed to a kernel. W1, W2, W4 not killed (the Doppler layer alone at 0.2 mbar), W3 killed (at 30 mbar). SPN beside run 1.
  VGT run 3 (8 Dec 2026, Tom: "lets continue to try to reproduce known results, not get distracted by new results."): `runs/vgt/vgt3.py SPECTRA_DIR LINELIST.hit`, output `run3.txt`; ESA SEOM-IAS CH₄ FTS spectra (Zenodo 1009122) and its line list (Zenodo 1009126), CC-BY-SA-4.0, sha256 in the plan, not committed; f = 418 mm, confirmed by the record's readme. The Doppler width as √T between 295.9 and 198.2 K: D3 not killed (all eight lines), D1 and D2 killed by two named lines (a neighbour inside the window, saturation), D4 not tested (every line saturated in the longer paths). SPN beside run 2.
  VGT run 4 (9 Dec 2026, Tom: "yes"): `runs/vgt/vgt4.py SPECTRA_DIR LINELIST.hit`, output `run4.txt`; run 3's data, lines chosen by a rule matched to the window and depths predicted from the list (two sets: A for the two temperatures, B for the path lengths). E1–E4 not killed: Doppler within 0.75% on eight new lines, √T within 0.7%; E4 on one line only. SPN beside run 3.
  DRV (9 Dec 2026, Tom: "the derivation comparison"): `plans/drv-plan.md`, `runs/drv/derivations.md` (both routes for each of three targets, numbered and counted), `runs/drv/check.py` (output `check.txt`; sympy and mpmath, every identity used). R918's simpler-to-derive test: A and C equal, B longer; R1–R3 not killed. Physics paper §12.3, SPN after the assessment.
  DIF (9 Dec 2026, Tom: "the inventory"): `plans/dif-plan.md`, `runs/dif/extract.py` (the physics paper's tagged paragraphs into `units.md`, 49), `class-1.md` and `class-2.md` (two blind agents' classes). S 39, R 7, M 2, D 0, D-lost 1 (U21, the take–write cycle). I1–I3 not killed. Physics paper §12.3, SPN after DRV.
  R1600 and PIT (9 Dec 2026, Tom: "it's the pi free version of geometry", "Shv does require a reimagine of the cauchy"): the thesis stated in CLAUDE.md, SPN and physics paper §12.3; `plans/pit-plan.md` (with the comparison with Wildberger's rational trigonometry), `runs/pit/class-1.md`, `class-2.md` (two blind agents tracing every π in DIF's 39 S units). No π from the geometry or the heat; P1 killed by three totals of laws laid over the stage (the Gaussian's √π, the faced law's π); P2 not killed. SPN after R1600.
  R1601 and RCP (9 Dec 2026, Tom: "pi free math is needed to prove the reimagined cauchy"): `plans/rcp-plan.md`, `runs/rcp/check.py` (output `check.txt`): the Cauchy's shape on the line and the plane proved in sympy with no π, unique up to a free constant fixed only by the total. Q1–Q3 not killed; DRV's Möbius count corrected (note in `plans/drv-plan.md` and `runs/drv/derivations.md`). SPN after PIT; CLAUDE.md's thesis line.
  R1602 and SHX (9 Dec 2026, Tom: "The new idea is not that pi free derivations exist, it's that they prove the single hemispherical vantage exists"; "Doing the same thing with out transcendentals is a win because of floating point rounding"; "Yes, also the clarity around the mean median"): `plans/shx-plan.md`, `runs/shx/` (`check.py` existence and mean, `rounding.py` float chains, `integers.py` and `integers_diag.py` integer turns, `sampler.py` the π-free sampler; outputs beside each). X1, X4, M1–M4 not killed; X2 and X3 killed (the pair better than predicted on float chains; its exactness bounded by its products). SPN after RCP; physics paper §12.3; CLAUDE.md's thesis line.
  R1603 (9 Dec 2026, Tom: "Pi/2 is total of the vertical horizon relation space with one facing"): the π a declared total brings is the stage's, π/2 over one facing; CLAUDE.md's Ω rule reworded to agree with R1591. SPN after SHX.
  SHR (12 Dec 2026, Tom: "it's interesting that you can know the 2\pi rate but not the total."; "but its more interesting because it cancels with inversion"; "yes, do the exact check"): `plans/shr-plan.md`, `runs/shr/check.py` (`check.txt`). Every share k/q at algebraic cut slopes from Re (1 + i·t)^q and tangent addition, exact, no π; inversion pairs k/q and 1 − k/q; rational slopes other than 1 have irrational shares; totals transcendental. S1–S5 hold. SPN after FLY; physics paper §12.3.
  SHS (9 Dec 2026, Tom: "the sphere"): `plans/shs-plan.md`, `runs/shs/` (`check.py` existence and the mean, `rounding.py` float chains of 3D turns, `integers.py` integer turns, `sampler.py` the π-free sampler; outputs beside each). Nothing killed; the sphere's mean angle and median part (known); the median's spread algebraic (fell out). SPN after R1603; physics paper §12.3.
  R1604 and PSV (9 Dec 2026, Tom: "Ok, let's move back to the pool engine.  That is shv in code."; "Yes, proceed"): `plans/psv-plan.md`, `runs/psv/` (`check.mjs ENGINE OUT` counts Math's calls on the reference shots, `compare.mjs`; `before.json`, `after.json`, `compare.txt`). `pool-engine.js` holds a shot's direction as a pair: `dirOf`, `strikeOf(...).u` (with `dir` and `turn` as getters), `simulate`/`simulateEvents`/`firstStop` take a pair or an angle, `first.cut` a getter and `first.slope` new; `play-trick.html` passes `st.u`. No trigonometric call on a shot given as a pair (13 before). games' verbatim copy and its callers (`st.dir` → `st.u`, `firstStop(…, [dx, dz])`) in a games PR. SPN after SHS; *Reads and Writes* §1's tower passage.
  R1605 (9 Dec 2026, Tom: "Yes, record it"): real-time against historical is R1049's present-tense against carried, following
  R1606 (9 Dec 2026, Tom: "Just the tide has turned, we seem to now be looking for difference, not similarities", then "Yes,
  R1607 (9 Dec 2026, Tom: "The universe is its own memory, perhaps discreteness write become the memory and can be totaled if
  R1608 (9 Dec 2026, Tom: "Perhaps this is an organizing feature, as V becomes larger it's countability decreases.", then
  R1616 (9 Dec 2026, Tom: "No, we are definitely on the shv team.", then "Yes, record it"; and "Dhv already has enough people on
  it's team.", the reason, recorded the same day): the series is on the SHV team,
  looking for persuasive arguments; agreement in number expected (R1615), the case made by what each road needs and where
  the SHV wins at the size measured, the method the referee; supersedes R1104's and R918's neutrality. CLAUDE.md (the two
  vantages, the wording group, the thesis line), the physics paper's abstract and §13, essay 40 §4; SPN after R1615.
  R1625 (10 Dec 2026, Tom: "Withdraw r1616.  Dhv has many flaws, let's not pretend that it does not"): R1616 withdrawn,
  its restraint with it; the DHV's flaws named plainly where found, each checked and at its measured size. CLAUDE.md's
  line replaced; the papers' R1616 tags retagged R1625.
  Searched for (10 Dec 2026, Tom: "yes, run the search."): who takes the π-free path and why, local against global,
  real time against historical; each for a local payoff, the assembly not found; the sample median of a stream needs
  history, so R1605's present-tense median is the stage's corner. Physics §13.4 (a "Searched for" paragraph), SPN.
  Searched again (Tom: "it should have found meaningful debate on something."): seven live debates the series takes a side
  in (Gisin's finite information and intuitionism; Reichenbach's coordinative definitions; Barbour's shape; gravitational
  energy's localization; Ellis's evolving block; observer-relative facts; Mandelbrot against Fama). Physics §13.4, SPN.
  Those without the Cauchy then marked not comparable (Tom: "if it does not mention cauchy ... it's not comparable"), and a
  third search under the Cauchy's names: Cauchy against Bienaymé, 1853, the series' question; the lighthouse, the nearest
  picture of the stage; none takes the Cauchy as the stage. Physics §13.4, SPN. The lighthouse then read in full (Tom: "read the
  lighthouse problem in full"; Gull 1988, pp. 59–61): the stage's picture used to teach estimation; π in dθ/π unnamed; the
  scale y given a location's uniform prior, where the series would take dκ/κ. Physics §13.4, SPN.
  LHY plan (10 Dec 2026, Tom: "test the prior on y"): `plans/lhy-plan.md`, Gull's uniform prior on y against dκ/κ and
  the hyperbolic 1/y²: propriety, coverage, the known-y case, the middles; kill KL.
  LHY run 1 (10 Dec 2026): killed on P1, the hyperbolic improper at two flashes as Gull's is; only dκ/κ is proper
  there and its intervals are calibrated at every N (0.946–0.952, N = 2–30); Gull's over-covers, the hyperbolic
  under-covers. `runs/lhy/`; physics §13.4's lighthouse item, SPN.
  KAL plan (11 Dec 2026, Tom: "then there problem of where to allocate K, all in the near field or split between near
  and far field or some other split", then "yes, write the plan"): `plans/kal-plan.md`, K slots split near and far and
  spaced within each, under the even turn and a band of levels, by information and by error in levels; kill KK.
  KAL run 1 (11 Dec 2026, Tom: "yes, run it"): killed on P1 under the band (hard edges, a mirror pair off half wins
  by little); under the even turn half and half, another split a moved corner, the Cauchy's slots the most bits but not
  the least error in levels; a band wants levels. `runs/kal/`; *Reads and Writes* §5, "Where the K go"; SPN.
  KAL run 2 plan (12 Dec 2026, Tom: "yes", after a review proposed it and Claude checked its numbers): appended to
  `plans/kal-plan.md` after run 1. Part A, K slots on a plane read through a face: Lambert's rings √(j/(K − j)), π-free
  and mirrored; the Cauchy slots under Lambert's face short of log₂ K by log₂(π/e) in the limit, and its least-error cells
  in levels (K·E → π²/8). Part B, K slots across cycles: the K-slot read keeps sinc²(π/2K) of the Fisher information,
  the linear rank score (π²/12)(K² − 1)tan²(π/2K), one bit 81%; the carried mean never settles. Kill KK2.
  KAL run 2 (12 Dec 2026, Tom: "yes"): `runs/kal/kal2.py`, output `kal2.txt`; nothing killed. B4's eleven variances all
  4–6% low together (shared readings across rules, one fluctuation). *Reads and Writes* §5, "Where the K go"; SPN.
  R1628 (11 Dec 2026, Tom: "k is the capacity to read", "the light house knows it's own shadow", "I think analysis of k
  relative to cauchy is what makes our thesis operational and different than those without.", then "yes, do both"): K is
  the capacity to read; an object knows only its own extent and K; K against the Cauchy makes the thesis operational,
  "different" claimed only as far as searched. The fourth search (physics §13.4, "K against the Cauchy"): Cauchy-source
  quantizers (comparable, K a rate on a source), posits and Schwartz's log(z + a) (the corner and the logarithm, no
  Cauchy named). *Reads and Writes* §5, SPN, a CLAUDE.md line.
  R1629 (11 Dec 2026, Tom: "what is the size of the kull? H", then "Yes, record it"): the cull's size is H, its reach
  set by K (about H·π/(2K) to H·2K/π, 2 ln cot(π/2K) levels, 8.80 at K = 128; Claude's "9.3" in chat corrected); for an
  object, its own extent. *Reads and Writes* §5, SPN, a CLAUDE.md line.
  R1630 (11 Dec 2026, Tom: "the cauchy let's a discrete read  capacity  read infinity.", then "proceed."; refining
  R1575): K slots hold the whole sweep to infinity, the infinite stretch one slot of 1/K the heat; what is the Cauchy's
  own (even use, both ends finitely, mirror ends) and what it does not do (resolve infinity). *Reads and Writes* §5,
  SPN, a CLAUDE.md line.
  GSC plan and run 1 (11 Dec 2026, Tom: "1", to "the sky as a test of the 2D Cauchy"): `plans/gsc-plan.md`,
  `runs/gsc/`. Gaia DR3 from `res/sky-stars.bin` (G < 8.95 read, 168,766 stars, not the plan's 177,426: G stored ×10
  and the cut taken below 90; said in the plan, not rerun) read as slopes from 4,000 even foci with even frame turns.
  Every prediction holds: pooled, the 2D Cauchy's shares within 0.42% (the even sky's within 0.05%); one focus's
  near-square share spreads 54 times the even sky's; the near disc holds 0.366 at |b| < 10°, 0.180 beyond 60°
  (factor 2.0), the stage's share near 35°. A reproduction; physics §9 and its table, SPN.
  Searched a fifth time (11 Dec 2026, Tom: "has any said this so cleanly.   the pieces, sure, but together as a
  mechanism", then "yes, run the search"): the thumb as the synthesis bridge, one declaration starting a read, joining
  the pivots and named V = H when held; the pieces found (Weyl's carried gauge of length, Helmholtz's free mobility,
  coordinative definitions, monocular SLAM's carried scale, Sedgwick's eye height), the assembly not. Physics §13.4, SPN.
  R1631 (11 Dec 2026, Tom: "just that the distance between them is H.", then "yes record it.   it is the central
  premise of the papers."): the distance between the point taken and the point picked is H, nothing selecting the
  pair; that one distance starts the read, carried joins the reads into a figure, and declared for the whole is V = H;
  exact in thumbs, off from amounts by V*/H, another pair a zoom. *Reads and Writes*, "The central premise: one
  distance", after "The foundation"; physics §13.4's fifth search; SPN; a CLAUDE.md line at the top of "The two vantages".
  What quantum mechanics calls weird (11 Dec 2026, Tom: "quantum calls the read'sv cauchy weird", then "yes, record
  it"): a reading, no rule. Born's rule, superposition, no value before measurement, collapse, contextuality and the
  ray's free factor set against the rulings as the stage met by a vantage expecting a held whole; Bell's correlations
  stand. Physics §13.2's table (a row) and §13.3; SPN. The classifying test of a fixed paradox list is not yet written.
  R1632 (11 Dec 2026, Tom: "why call it take, its just a read of a payload", then "yes.   read is the stage to various
  plays,"): "take" retired; a pull is a read of a payload whose faces cancel, one read–write cycle played two ways.
  Reworded through *Reads and Writes* (D2; "Two cycles, one stage" is now "One cycle, one stage, many plays"), part 2, the
  physics paper (§6.4.1 now "Write geometry and the read–write cycle"; the table "A read, a pull's payload and the DHV"),
  the essays and the pages (`demos.html`, `essays.html`, `gravity-ring.html`, `look-pull.html`); R1106, R1173, R1435 and
  R1484 noted as superseded in SPN. **For new writing: never "take"; name the play (a pull, the arriving state) and say
  its payload, not the read, has no face.** Older entries below keep the word as the record.
  R1633 (12 Dec 2026, Tom: "the read has a pivot and a selected point, that's it.", and "you can integrate  the v an h
  relation space"): the read picks no H (a picked H implies a missing V) and has no V; the thumb, the gap from pivot to
  picked point, sets up the h–v relation space, whose integral on the chord, ∫₀¹ dh/(h² + v²), is 1.5707963…, no π;
  π/2 only its name in the angle's chart. Reworded where the paper bodies had the read hold or choose H (*Reads and
  Writes* six places, part 2 three, physics four). **For new writing: a read has a pivot and a picked point; write H
  only as the thumb's name as a length, a writer's, and the total as the relation space's integral, never π/2 as the
  read's.** `v-and-h.md`, `number-line.md`, `mapping.md`, the other record papers and the older entries here were cleaned of the reader's H too, the same day (Tom: "clean the record files of the reader's H too").
  R1634 (12 Dec 2026, Tom: "the dhv tries to reconcile the fact that things have discretenes and have  scale with two
  hemisphere, and observation which  is continuous, but has no scale, and he's one hemisphere", then "Yes, record it."):
  the DHV reconciles two opposites in one sphere by V = H, things (discrete, scaled, both hemispheres) and observation
  (continuous, scale-free, one hemisphere); the SHV keeps them apart, joined only by a named bridge. *Reads and Writes*
  gains "What V = H reconciles" after the declarations; physics §13's list of the DHV's flaws gains "It reconciles two
  opposites in one sphere". **For new writing: name the DHV's reconciliation as a merge, the numbers agreeing.**
  R1635 (12 Dec 2026, Tom: "shv requires multiple reads to inject scale.   dhv has scale by definition.", then "Yes,
  record it."): the DHV's case for itself, in geometry: one read has no scale, the SHV builds it from several reads; the
  DHV has it by definition, V = H the radius of one figure held whole; defined, not read, off by V*/H. *Reads and
  Writes* gains "Scale: from several reads, or by definition"; physics §13 a paragraph under the reconciliation's bullet.
  R1636 (12 Dec 2026, Tom: "the point of that shage is the same regardless.  each play can then be understood in it's
  own terms.", then "Yes, record it."): the stage has one geometry, the same under every play; each play has its own
  (array, black hole, pool table, spin), understood in its own terms; the DHV's sphere makes each play's geometry the
  geometry. *Reads and Writes* gains "The stage's geometry and the plays'"; physics §13 extends "It merges stage and play".
  R1637 (12 Dec 2026, Tom: "there is no half turn or quarter turn, just the cauchy heat map in any one read.", "what is a quarter turn?", then "yes, record it"): in a read no half or quarter turn, only the Cauchy heat map,
  the relation space from h to v held whole; "quarter turn" is the DHV's name for a facing (rotation needs V = H), kept
  only where a writer or the DHV speaks. Refines R1106. *Reads and Writes* §0 step 12, §1's facings and orientation marked;
  PR 998 had already turned the read's "half-turn" and "quarter turn off" into the heat map. Devices keep their turns.
  The same day (Tom: "sweep the other papers for the quarter turn") the live papers were swept: *Reads and Writes* parts 1
  and 2 (18 rewordings), the physics paper and `v-and-h.md` (7; item 70 kept as the record with a dated note), and the
  essays (about 70 lines in 19 files: "K places on the sweep", essay 26's "one heat map, never two"). Left: devices,
  turns of space, Euler's −1, a spin's half-angle, measured angles, the DHV's joins and anything already marked;
  `papers/archive/` and SPN, the record, not swept.
  Part 2 of *Reads and Writes* was then brought to the rulings since R1591 (12 Dec 2026, Tom: "proceed"): about 75
  rewordings over §6–§12, four reviewers a range. Ω is no longer the read's limit (R1603); Ω × 1/Ω = 1 holds whatever the
  total, performed by no read (R1592); R1524's tags are R1591's; the total is 1.5707963… on the chord, π/2 its name in the
  angle's chart (R1633); the read has a pivot and a picked point, no H; "classical" stamps became named sources (R1530,
  R1619); the withdrawn "Ω walks the arc" and "then called the trace" were taken out (R1235). Paragraphs and Tom's quotes
  unchanged in count. Left for Tom: "Every total takes π" (§8), "the price is an infinity" for the SHV (§9), Tom's own
  "The sweep ends at the next pivot" and R1329's "a sweep that does not complete", and §10's thumbs held up and looked along.
  Then part 2 was made to defer to part 1 (12 Dec 2026, Tom: "part 2 has not been updated recently.    all the core ideas
  should have already been explained in part 1.     if conflicts, defer to part 1."): four reviewers read part 1 and a
  range of part 2 each, about 40 edits. The SHV has the total on the chord as 1.5707963…, π/2 only its name (so "Every
  total takes π" and "the price is an infinity" were brought to part 1's Abstract and foundation); s and 1/s are facing V
  and facing away, halves of one facing (R1435); trig rests on V = H; the DHV's scale by definition (R1635); a pull a read
  of a summed payload (R1632); the SHV's turn by tangent addition, the paint moving (R1595). Part 1's own "one observer's
  two facings" and its glossary's "held by no read or count" were brought to R1435 and R1633 too. "The sweep ends at the
  next pivot" and R1329 stand: part 1's §0 step 16 says the same.
  Recorded as R1638 the same day (Tom: "yes"): part 1 holds the core ideas and stands where part 2 conflicts; a new
  core idea goes in part 1 first, and part 2 points to it.
  v40 review fixes in part 1 (12 Dec 2026; Tom passed on a second review agreeing with Claude's audit of the first, in
  its words "green-light the three-edit PR to Part 1"): §1 names the two axes R1620 implies (the read's map continuous within a frame,
  the act discrete across cycles; "Reading is continuous" now "The read's map is continuous"); §3's spectral-line stub,
  still "not run", now points to VGT (physics §12.2); and the aggregation law (R1624) says the spin face reads its full
  half-angle sweep (R1626), Lambert's face the hemisphere. The review's claim that the face-sum carries PRH without the
  whole-sphere Green's function was not taken: a cancelled face set (W = 1) is that integral identically.
  R1639 (12 Dec 2026, Tom: "yes", after the v37 review, PR 1005 having taken its gravity split and stale pointers): the
  chord's total is a proper integral, both ends reached and no ∞ declared, but its value is the one chart-free number the
  angle's chart names π/2; "1.5707963…, with no π" and "the read has the total" were taken out of both parts, the physics
  paper and CLAUDE.md. The thumb, the reference gap, is no write; a link carried between pivots is (refining R1126).
  The essays were swept the same day (Tom: "sweep the essays"): essay 41's total now a completion, π paid once at it;
  essay 26's thumb no write; essay 21 given a dated correction note. Few needed it: the essays never took R1633's "no π".
  The consolidation of *Reads and Writes*' opening (12 Dec 2026, Tom: "make a consolidation plan", then "yes, proceed",
  "yes", "yes", "yes"; `plans/rw-consolidation-plan.md`, PRs 991–994): the Abstract and "What kind of claim each is" now
  open the paper, then the front matter, the foundation, the central premise, "The two vantages' declarations" (a new
  heading over R1525, R1577/R1579, R1580, R1634, R1635) and Start here; the sweep's ruling blocks went into §3 under
  "The sweep, its map and its total" (R1595 to §2); the central hypothesis follows §5, unnumbered; the three assessments
  (R1622, R1625, R1627) follow it, cut to pointers to physics §13.4. 712 lines before the Abstract became none, 362
  before §0. Merged: R1524 into R1591 ("Ω is the sweep's total; the sweep is its density map"); the stage and the spin
  beside the stage's geometry. Corrected: the foundation's π rows (R1633); the R1041 lines meet the play as the paint
  (R1560, R1632); stale pointers (the foundation "below"; the gravity subparts cited as §7 now physics §6.4.1–§6.4.2;
  part 2's "A circle that cycles" is §5). Pass 1 checked every paragraph kept once; each merge kept tags and quotes.
  The v59 review's A and B (11 Dec 2026, Tom: "yes, do A and B"): *Reads and Writes* gains "Proposition (when faces
  cancel)" after "The aggregation law" (exact, approximate, failure; `runs/qfc/cancel.py` and `cancel.txt`: Legendre
  coefficients of the spin and Lambert faces, spreads on the five solids) and two paragraphs in "The central premise"
  (H the reference the pair sets, not a measured separation; how the carried H becomes V = H). SPN entry, no rule.
  Three plans (11 Dec 2026, Tom: "what other physics engi!nes could we rewrite like pool", "what about explosions", "how
  about destruction", then "yes"): `plans/bor-plan.md` (the Boris pusher as pairs, B1–B6), `plans/tay-plan.md` (Taylor's
  Trinity yield in levels, T1–T4), `plans/cas-plan.md` (Dohnanyi's cascade on the asteroid belt, median against mean,
  K1–K5). Predictions only; no runs yet.
  BOR run 1 (11 Dec 2026, "proceed"): `runs/bor/bor.py`, `run1.txt` (`run1_first.txt` kept: two checks corrected, B4's
  line fit and B5's float differences). B1 killed as written (the turn is by −t, the Lorentz sense), B2–B6 hold. Physics
  §10 bullet; SPN.
  TAY and CAS run 1 (11 Dec 2026): `runs/tay/` (Taylor's Table 1 typed, checked against the scan; T1 killed, T2–T3
  hold, T4 by its kill) and `runs/cas/` (SBDB main belt, not committed; K2 and K4 killed, K3, K5 hold). Physics §10
  bullets; SPN.
  The v59 review's C (11 Dec 2026, Tom: "yes, do C"): "What kind of claim each is", before the Abstract: six kinds
  (construction [exact], reproduction, checked [data or simulation], reading, hypothesis, searched), the text's tags defined by
  them, and a table of the main claims with kind and where shown (the row stands where an untagged passage claims more). A new
  claim in the paper takes a tag of these kinds; a main one gets a row. The central hypothesis's last "take" replaced (R1632).
  R1627 (10 Dec 2026, Tom: "seems that the latest results already show that shv is preferred derivation path for some
  things,", then "Yes, record it"): where the SHV is the preferred path, computing, estimating and weighting directions,
  and naming what is assumed; ties elsewhere, nothing favours the DHV; not yet preferred in quantum mechanics, linear or
  nonlinear gravity (PRH and TWB used the whole-sphere Green's function). Physics §13.4, *Reads and Writes*, SPN, CLAUDE.md.
  R1626 (10 Dec 2026, Tom: "Geometry and physics are different.   Cauchy is the stage, upon which physics plays.", then
  "Yes, record it"): the half-angle sweep about a spin's orientation is the stage, the spin played on it, its orientation where
  the play puts the pivot; general relativity's geometry that is the field named as stage merged into play. Physics §8.1,
  *Reads and Writes*, CLAUDE.md, SPN.
  §13.4 of the physics paper revised (10 Dec 2026, Tom: "Yes, revise 13.4"): "What the seams show, and the DHV's flaws",
  the flaws listed by kind with their runs; kind # still empty. The same six, in brief, in *Reads and Writes* after
  "The thesis, met in gravity" (Tom: "Add the DHV's flaws to Reads and Writes"); and in essay 40 §4, after "Number (#)"
  (Tom: "Add the DHV's flaws to essay 40"); and closing essay 41, as what the DHV's arrangement costs (Tom: "Add the
  DHV's flaws to essay 41").
  PRH plan (10 Dec 2026, Tom: "Yes, write the perihelion plan"): `plans/prh-plan.md`, Mercury's perihelion by the read sum,
  the field's own energy as paint; predictions P1–P6, kill KP. Run 1 the same day (Tom: "Yes, run it"), `runs/prh/`
  (`prh.py` → `prh.txt`, `prh_first.txt` the first output): P1–P5 hold; β = 1 and 42.98″ a century with general
  relativity's source, β = −1/4 with the field's energy as mass. Physics §6.4.2, §13.2, §13.4; *Reads and Writes*;
  essay 38 §7.
  TWB plan (10 Dec 2026, Tom: "proceed"): `plans/twb-plan.md`, two moving bodies by the read sum: the momentum paint,
  the motion and mutual pull, and the read on arrival (retardation) give the Einstein–Infeld–Hoffmann equations and the
  binary periastron advance; dropping the momentum paint or the arrival predicted to fail; the double pulsar's ω̇;
  predictions P1–P6, kill KT. Run 1 the same day, `runs/twb/` (`twb.py` → `twb_symbolic.txt`, `twb_symbolic_first.txt`
  the first output, whose boost check dropped the jerk; `twb_pulsar.py` → `twb_pulsar.txt`): P1–P5 hold; EIH exactly,
  6πM/p, the double pulsar's ω̇ at 0.49σ from masses got without it; without the momentum paint or the arrival, no
  centre of mass and the advance 1 − 8η/3 or 1 + η/6 of it. Physics §6.4.2, §13.2, §13.4; *Reads and Writes*.
  R1615 (9 Dec 2026, Tom: "Shv and dhv are very different, the fact that they largely accomplish the same thing is remarkable.", then "Yes, record it"): the two vantages agree because both describe one turn
  in two charts (angle, slope) with one even weight, so every chart-free number is shared; they part where a quantity depends
  on the chart or a completed whole (§13's kind Q). A paragraph in the physics paper §13.4 and essay 40 §6; SPN after R1614;
  CLAUDE.md, the two vantages.
  R1614 (9 Dec 2026, Tom: "Yes, record it"): R215 against a pasted four-test attack: all four already proved (OFS
  Propositions 3(a), 3(e), 5(d); R190, R1613); "an ellipse in another metric" answered by 3(g), the metric the turn's own,
  so x² + y²/c² is V = H in other units. A paragraph in *Reads and Writes* §1 after Mercator's map. SPN after R1613.
  R1613 (9 Dec 2026, Tom: "Infering a V other than H.  What is the penalty to get that wrong.", then "Yes, record it"):
  V = H declared in every case, V* what is inferred; a wrong V* costs one factor in amounts (symmetric in levels, least at
  the median, one bridge corrects it), a wrong drawing (c ≠ 1) costs the geometry (R215); PLX's prior as the measured
  case. A pasted gravity hypothesis not taken (R1173, R1560, GRH). SPN after R1612; CLAUDE.md, the two vantages.
  R1612 (9 Dec 2026, Tom: "So the paper started out asking the question of where shv and dhv overlap, but now turns to the
  more interesting question about where they don't.", then "Yes, proceed"): the physics paper's finding is where the
  vantages part; the abstract and opening note say so, and §12.4 became §13 "Where the vantages part", seams sorted by
  kind (N needs, Q questions, # number; # empty). Earlier notes' "§12.4" mean §13 now. SPN after R1611; CLAUDE.md's thesis line.
  VSK run 3 and `swarm-engine.js` (9 Dec 2026, Tom: "Proceed"): the swarm engine, one classic script defining SWARM_ENGINE
  (`boundOfSlope`, `boundOfTurn`, `noise`, `unit`, `turn`, `anyHeading`, `vicsekStep`), the source for games' Shepherd,
  which carries it verbatim between `// >>> copied from wander, unchanged: swarm-engine` and `// <<< end of swarm-engine`
  (games' `tests/swarm-sync.mjs`). Change it here first. Checked against `vicsek.py` (V8–V11 not killed):
  `node runs/vsk/engine-check.mjs` after `runs/vsk/engine-ref.py`. No page loads it in wander.
  PLX (9 Dec 2026, Tom: "Yes, proceed"): `plans/plx-plan.md`, `runs/plx/` (`presim.py`/`presim.txt` set two bands from the
  error model before data; `query.adql`, the Gaia TAP query, data not committed, sha256 in the plan; `plx.py` → `plx.txt`).
  The reciprocal's missing mean on Gaia DR3 parallaxes of NGC 6397: P1–P5, P6a not killed, P6b killed (the prior's pull
  starts by f 0.1–0.2). Needs `pip install gaiadr3-zeropoint`. Physics paper §7.2 and a §12.4 row; SPN after VGT run 4.
  PLX run 2 (9 Dec 2026, Tom: "Yes"): 47 Tucanae against Thompson et al.'s eclipsing-binary distance (`query2.adql`, fetched
  in eight parts by `MOD(random_index, 8)` because the archive returns at most 50,000 rows a query; `plx2.py` → `plx2.txt`;
  `faint1.py` → `faint1.txt` binned run 1 by G for P7's number before the run). P1–P6a and P6b′ are not killed; P7 is killed
  by sign: the faint offset is field-dependent, −0.030 here against +0.038.
  SPX plan (12 Dec 2026, Tom: "yes", to the single-star Gaia distances): `plans/spx-plan.md`. PLX's two clusters, queries
  and selection, star by star: the read's interval ϖ ± 1.1σ through the exchange (reaching ∞ where the parallax gives no
  upper bound) against Bailer-Jones et al.'s [r_lo_geo, r_hi_geo], scored by coverage of the cluster's independent
  distance. Predictions S1–S4, kill KS.
  SPX run 1 (12 Dec 2026, Tom: "yes"): `runs/spx/spx.py` → `spx.txt`; PLX's queries fetched again (47 Tuc's sha256
  PLX's exactly; NGC 6397's rows the same, hash not, recorded). Nothing killed: the read's coverage 65.6–69.3% at every
  judged f, Bailer-Jones et al.'s 25–52% at f ≥ 1, missing toward the prior. Physics §7.2, §13.2, §13.3; SPN.
  HMD plan (12 Dec 2026, Tom: "yes"): `plans/hmd-plan.md`. Huchra's final list of published H₀ values (CfA), median
  statistics after Gott et al. 2001 and Chen and Ratra 2011 (h = 0.68, 0.67–0.69), and what the weighted mean's declared
  errors cost there (heavy N_σ tails, χ²/dof, a floor on σ). Predictions M1–M4, kill KH.
  HMD run 1 (12 Dec 2026, Tom: "yes"): `runs/hmd/hmd.py` → `hmd.txt` (the list's sha256 in the plan; not committed),
  `posthoc.py` → `posthoc.txt` (without the one line that is a distance modulus). The first execution broke the parsing
  rule (years like "1958.", lines with no error) and was fixed to it before the verdicts. M1 killed by the count (583
  against 553; median 68 and range 66–69 reproduced), M2 and M4 not killed, M3 not killed only through the stray line
  (post hoc the σ floor moves the mean 0.8). Physics §7.2, §13.2; SPN.
  HMD run 2 (12 Dec 2026, Tom: "do hmd run 2"): plan appended to `plans/hmd-plan.md` (E1–E5, kill KH2), then
  `runs/hmd/hmd2.py` → `hmd2.txt`: four laws fitted to N_σ by maximum likelihood. Student's t ν = 2.1 (1.7–2.6), the
  Gaussian worse by 131 in ln L, the Cauchy by 27; E1–E4 not killed; E5 (Bailey's newest heaviest) killed, the later
  half lighter-tailed and narrower. Physics §7.2; SPN.
  QPM plan (13 Dec 2026, Tom: "yes, write the QPM plan"): `plans/qpm-plan.md`. Gaia-CRF3's quasars (Gaia DR3
  `agn_cross_id`), whose true proper motion is about zero: the slope of the two components whitened by their published σ's
  and ρ, r = (u/v − ρ)/√(1 − ρ²), against the turn's quartiles of |r| (0.41421, 2.41421, median 1). A pair isotropic by
  correction, as ISO asked; it needs only the errors' ratio and correlation, not their size. Predictions Q1–Q5 (the turn,
  not another fair weight, ρ matters, every G bin, every ecliptic band), kill KQ. Not run.
  QCL plan (13 Dec 2026, Tom: "yes, write the classification plan"): `plans/qcl-plan.md`. The open item of physics
  §13.3's "What quantum mechanics calls weird": Wikipedia's "List of paradoxes", quantum mechanics section (revision
  1389515444, sixteen entries, fixed before any was read), each classed (a) a demand the read cannot meet, (b) a feature
  of the stage, (c) a number no framing touches, by a rule fixed first; guesses from the names written first; a blind
  second classifier. Predictions C1–C4, kill KC. A test of a reading by classification, not a measurement.
  QCL run 1 (13 Dec 2026, Tom: "yes, run QCL"): `runs/qcl/` (`articles.txt` the revisions, `claude-classes.md` written
  before the blind report, `blind-classes.md` the fresh agent's). C1–C3 not killed, C4 killed: agreement 12 of 16, but
  the (a)+(b) counts 10 against 7. Seven of sixteen dissolve by both, six are numbers by both, three disputed (Hardy,
  Zeno, Wigner's friend). Physics §13.3's "Not yet checked" replaced by the result; SPN.
  TTC plan (13 Dec 2026, Tom: "yes, write the plan for the tilt table comparison"): `plans/ttc-plan.md`. The games
  page's tilt table (two sizes of ball, only the small ones fit a hole) played by the SHV engine, `pool-engine.js` as it
  is, and by a DHV referee, the same text with `meet`'s two `respond` calls replaced by one impulse in the world frame
  (normal from the centres, J = (1 + e)(Δu·n)m_a m_b/(m_a + m_b)); the table rebuilt in `runs/ttc/table.mjs` from games at
  960cc4f, boards 0–99 at levels 1–5. Predictions T1–T6 (contact by contact to 1e-12, big–small and fixed contacts, game
  by game until chaos parts them, the clear-time distributions, the cost, and a steel small ball where the engine's
  (h/v)³ one-material mass parts from the referee by a known ratio), kill KT. Not run.
  RUT (9 Dec 2026, Tom: "Yes, proceed", to a messy DHV proof made short by the SHV): `plans/rut-plan.md`, `runs/rut/`
  (`exact.py` → `exact.txt`, symbolic and trajectories in pairs; `gm1913.csv`, Geiger and Marsden's Table II transcribed
  from the page image, two series; `rut.py` → `rut.txt`). Rutherford's law in half-slopes: s·b = d/2 by one chord
  cancellation, the supplement the exchange, the corner at b = d/2, the count past s ∝ 1/s². R2 and R3 are not killed;
  R1 is killed by silver at 15° (×1.53, against ×1.5). Physics paper §6.6 and a §13.2 row; SPN after PLX run 2.
  RUT run 2 (9 Dec 2026, Tom: "1 2"): a literature check (the derivation is Núñez-Yépez et al. 1998's hodograph triangle,
  known) and Earth flybys (`flybys.csv` from Turyshev and Toth 2010's copy of Anderson et al. 2008's table; `flyby.py` →
  `flyby.txt`; E4, E5 added to `exact.py`). s·b = GM/v∞²: four of five within 0.13%; F1 is killed by Galileo (0.62%); F2,
  the corner, is not killed.
  FRM (9 Dec 2026, Tom: "Yes.  I think the various was v and h and 1 appears together is interesting and possibly foundational
  for shv."): `plans/frm-plan.md`, `runs/frm/` (`frm.py` → `frm.txt`, sympy, exact). Part C: the turn's weight on the chord
  h + v = 1 is dh/(h² + v²), 2 at the corner, median there, total π/2 only declared (R1617). Part F: seventeen laws sorted
  into chord, arc, square and exchange by how their parts stand, every one as predicted (R1618). Not killed. Physics paper §2
  and a §13.2 row; *Reads and Writes* §0 step 4 now says the chord loses nothing as a frame.
  FRM part D (9 Dec 2026, R1619): `frm_d.py` → `frm_d.txt` (the first output, a sympy simplification fault, kept as
  `frm_d_first.txt`). One weight in every chart by the chain rule, every total π/2, Madhava–Leibniz, the arc's length as
  the weight, Machin in integers (28561/28561). Not killed. *Reads and Writes* opens with "The foundation: h, v and 1" (R1619,
  Tom: "The paper should endeavor to show how v and h are the foundation of both the shv and the dhv.  They just arrange
  the pieces differently."); essay 41 (`papers/essays/41-h-v-and-1.md`, card `e41`, the smoke test's count 41, not run).
  HYP (10 Dec 2026, Tom: "Yes", to the package on the hyperbola): `plans/hyp-plan.md`, `runs/hyp/` (`hyp.py` → `hyp.txt`;
  the first output, a sympy domain fault, kept as `hyp_first.txt`). Boosts carry the package whole, weight dβ/(1 − β²),
  Doppler σ multiplying, chord weight 1/(2hv), rapidity the flat chart; no finite total, so no π. Not killed.
  DRN (10 Dec 2026, Tom: "What about drones?", then "Yes"): `plans/drn-plan.md`, `runs/drn/` (`rz.py` takes `imu.txt` and
  `groundtruth.txt` out of each UZH-FPV archive by range requests, no images; `sha256.txt`; `drn.py` → `drn.txt`, run as
  `python3 -I runs/drn/drn.py <data dir>`, about 12 s). Rational attitude charts on sixteen racing flights: P1–P4 hold, P5 and
  P6 killed (a miscount and a pitch bound). Physics paper §6.7 and a §13.2 row.
  DRN run 2 (10 Dec 2026, Tom: "Proceed"): `gimbal.py` → `gimbal.txt` (34 s; imports `drn.py`), Euler ZYX by RK4 against
  Cayley with the reference frame turned 0, ±60°. Q1, Q3, Q5 hold; Q2 (no blow-up near the corner, a growth of up to 10⁵)
  and Q4 (five near flights, not six) killed.
  RAP (10 Dec 2026, Tom: "Proceed", to the boost weight on collider data): `plans/rap-plan.md`, `runs/rap/` (`rap.py` →
  `rap.txt`, run as `python3 -I runs/rap/rap.py <data dir>`; the five HEPData tables as YAML, not committed, sha256 in
  `sha256.txt`). The rapidity plateau as the boost's weight on the detector's polar chord: E1–E4, M1, M2 hold; M3 (limiting
  fragmentation in the reachable window) killed. Physics paper §6.8 and a §13.2 row.
  R1620 (10 Dec 2026, Tom: "Yes, record it"): a paragraph in *Reads and Writes*' central hypothesis, after R1587, "The
  universe paints; each thumb is a cycle"; R1587's sentence there now says the read's map is continuous and the act
  discrete. No run.
  Essay 38 §7 (10 Dec 2026, Tom: "Write it in one of the essays that covers gravity."): "Reads all the way down", untested
  as a whole; a take as every facing's read at a place summed (Lambert's cosine summed over facings is π in every
  direction), a body's take summed over parts, the descent ending in a count or a declared density. Old §7–§8 now §8–§9.
  RAD (10 Dec 2026, Tom: "Run the exact check of step 2"): `plans/rad-plan.md`, `runs/rad/` (`rad.py` → `rad.txt`, about
  10 s; the first output, a wrap fault in the check, kept as `rad_first.txt`). Essay 38 §7's step 2 exact: S1–S6 hold; a
  counted set of facings keeps a spread (√3, 1.176, 1.095 for 6, 12, 20). Essay 38 §7's last paragraph now reports it.
  R1621 and SML (10 Dec 2026, Tom: "Yes, record it, and run it"): the take's facelessness is composition; the smallest thing
  is faced. `plans/sml-plan.md`, `runs/sml/` (`sml.py` → `sml.txt`, about 4 s; the first output, a sympy simplification,
  kept as `sml_first.txt`). P1–P6 hold on spin-½. *Reads and Writes* "Two cycles, one stage", essay 38 §7, physics §8.1.
  TOY (10 Dec 2026, Tom: "Yes", to a toy of reads all the way down): `plans/toy-plan.md`, `runs/toy/` (`toy.py` →
  `toy.txt`, about 60 s). A simulation: smallest faced things reading a ball and a shell, summed. T1–T3 hold (Newton's pull,
  the shell theorem, the faces' residue); T4 killed (the cost grows as D^0.80, not D). Essay 38 §7.
  GEQ (10 Dec 2026, Tom: "Yes, run it", to gravity's equations from reads summed): `plans/geq-plan.md`, `runs/geq/`
  (`geq.py` → `geq.txt`, about 50 s). Newton's field, Gauss and Poisson from faced reads summed, exact; the toy's flux;
  G1–G4 hold, G5 stated; G5's claim that light's full bend lies beyond a linear sum was wrong and is corrected (the scalar
  paint blocks it, not linearity). Physics paper §6.4.2 and §13.2; essay 38 §7.
  TNS (10 Dec 2026, Tom: "Yes, make the correction, and run the tensor test"): `plans/tns-plan.md`, `runs/tns/` (`tns.py` →
  `tns.txt`, sympy, about 1 s). Reads carrying the whole source T_μν, summed, give linearized general relativity: γ = 1,
  light bent 4M/b; scalar paints γ = 0 and −1; Cassini at 0.9σ for the tensor. X1–X4 hold. Physics §6.4.2, §13.2; essay 38 §7.
  SHF (10 Dec 2026, Tom: "Do they account for the shv?", then "Yes", "Yes"): `plans/shf-plan.md`, `runs/shf/` (`shf.py` →
  `shf.txt`, about 55 s; `shf_first.txt` the first run's quadrature fault). GEQ and TNS done one hemisphere at a time in
  slopes: Newton from one hemisphere, couplings 1 + β², 1, 1 − β², π only at declared totals. Y1–Y5 hold. Physics §6.4.2,
  §13.2; essay 38 §7.
  QFC (10 Dec 2026, Tom: "Proceed"): `plans/qfc-plan.md`, `runs/qfc/` (`qfc.py` → `qfc.txt`, about 10 min; `qfc_first.txt`
  the first run's fault in Q3's check). Spin-j faces cancel exactly on 2j-designs; light reads a moving mass as (u_s·k)²,
  bend (4M/b)γ(1 − v_z); Nordström blind to light. Q1–Q4 hold. Physics §6.4.2, §13.2; essay 38 §7.
  R1622 (10 Dec 2026, Tom: "That's actually a great result,", then "Yes, record it"): the assessment of GEQ, TNS, SHF and
  QFC together, every gravitational number reproduced, none different, the parting in what each road needs. Physics §13.4
  "Gravity, reproduced"; essay 38 §7, "What the four runs add up to"; and (Tom: "Add a summary of this confirmation of the
  thesis in the read write paper") *Reads and Writes*'s opening, "The thesis, met in gravity", after "What is new".
  R1623 (10 Dec 2026, Tom: "Facings are just the direction something is  faced, you can't face all directions at one.",
  "Shv is all about the face, dhv regards it as secondary", then "Yes, record it"): a facing is a direction faced; a pull's
  facings cancel, not absent; the SHV takes the face as primary. *Reads and Writes* "Two cycles, one stage"; essay 38 §7;
  a CLAUDE.md line atop the two vantages.
  R1624 (10 Dec 2026, Tom: "Orientation, go ahead with all of it", after an outside review found "facing" used two
  ways): orientation for the direction faced, a facing still the quarter turn; *Reads and Writes* "The aggregation law"
  added, the spin weight called Born's probability for its measurement, a sum not a write. R1621's and R1623's wording
  corrected in *Reads and Writes*, essay 38 §7, physics §6.4.2 and §8.1, CLAUDE.md.
  FRS (10 Dec 2026, Tom: "Yes, write the residue test plan", then "go ahead with all of it"): `plans/frs-plan.md`,
  `runs/frs/` (`frs.py` → `frs.txt`, published limits, no data files). R1 holds (the spin face carrying a pull excluded by
  19–21 orders), R2 killed (ε < 0.144 from MICROSCOPE, < 0.94 from Eöt-Wash, against < 0.1). Physics §6.4.2, §13.2;
  *Reads and Writes*; essay 38 §7.
  Facing searched (10 Dec 2026, Tom: "Yes, run the literature search"): four web searches, recorded under the aggregation
  law in *Reads and Writes* and in SPN; the pieces found stated, the assembly (facelessness as exact cancellation, the
  face primary) not found.
  R1611 (9 Dec 2026, Tom: "So irregular shapes are an example of the read write hypothesis", then "Yes, add it"):
  a paragraph in *Reads and Writes* §9 naming irregular shapes the read–write split's worked example; no new claim.
  R1610 (9 Dec 2026, Tom: "Are irregular shapes drawn based on medians?", then "Yes, record it"): an irregular shape is
  not drawn by medians; the median is the stage's, at each pivot's corner whatever the figure (HZT, OFS Theorem 6(e),
  R1331); the shape is the chain of moves between pivots, writes (R1427, R1431, R1458, R1520); the DHV holds it whole in
  one frame, where a mean of the shape can be had (R1428, R1605). SPN after R1609; CLAUDE.md, the first group.
  R1609 (9 Dec 2026, Tom: "Yes, record it"): a far-field majority never outruns the read; the median stays at the corner
  whatever V (the exchange), the read holds the far field at once in ratios (R1584, R1580), heavy tails make the carried
  mean fail, not the median (R1461). A row in the physics paper §12.4. SPN after R1608; CLAUDE.md, the first group.
  "Yes, record it"): as V grows less of it is counted, more read in ratios; the read's addresses grow as ln V (count per
  unit falling as 1/s), the holographic bound's count as area, ordinary matter's as volume; which law a counted total
  follows is open. A row in the physics paper §12.4. SPN after R1607; CLAUDE.md, the first group.
  not infinite", then "Yes, record it"): the world's state is the record of its writes; a total is declared (V = H, π) or
  counted (finitely many discrete writes, no declaration); an open sweep has neither (R1461). Sharpens R1605. A Bekenstein
  bound reproduction is named, not planned. SPN after R1606; CLAUDE.md, the first group.
  record it"): with the numbers reproduced, the work maps where the vantages part, by what each needs (a total, π, a V, a
  record), not which is right; a difference in a number is new only under R1598's test and is not hunted (R1599). The
  physics paper's §12.4, "Where the vantages part", holds the seams table. SPN after R1605; CLAUDE.md's thesis line.
  from the declaration (R1580): what is carried needs V. Not a primary axis of its own. Averaging the read's steps does not
  make it Gaussian (Cauchy averaged is Cauchy); a shift of the map is parallax (R1595); no angle for the read (R1577). SPN
  after VSK; CLAUDE.md's R1049 line.
  VSK (9 Dec 2026, Tom: "What about swarms", "Yes, Vicsek first"): `plans/vsk-plan.md`, `runs/vsk/` (`vicsek.py` the two routes, the paper's angles and the pairs; `checks.py` V2, V3; `sweep.py` 478 runs into `sweep.jsonl`, `analyse.py` into `analyse.txt`; `run2.py` V4b). The Vicsek model (PRL 75, 1226, 1995) with each heading a pair and the noise a turn composed by tangent addition, drawn uniform in a sector by rejection against the writer's bound pair: no trigonometric call in 3.65 × 10⁹ particle-steps (the angle route 3 a particle-step), one step equal to 3 × 10⁻¹⁶, v_a the same within the seeds' scatter. The paper's exponents were not recovered on either route by the straightness fit (V5, V6 killed). SPN after PSV; the physics paper §10.
  GRH (8 Dec 2026, Tom: "Yes", to the pull at two heights): `plans/grh-plan.md`, `runs/grh/grh.py DATADIR`, output `run1.txt`; NGS Colorado 1 cm geoid experiment files (surface gravity, GRAV-D block MS05, GPS on benchmarks; public, sha256 in the plan), not committed. U2–U4 not killed (Poisson at Δz beats no carrying, a Gaussian and the wrong heights), U1 killed (8.1 mGal against 6). The code is GRH because GRV is the 23 Nov exact check. SPN beside VGT.
  GRH run 2 (Tom: "Yes", to putting the omissions back): `runs/grh/grh2.py DATADIR`, output `run2.txt`; adds the experiment's REFB coefficients (degrees 2–200) and ETOPO1 from ERDDAP `etopo180` (sha256 in the plan), not committed. U6–U8 not killed, U5 killed (4.58 mGal against 4); the terrain's pull was run 1's miss.
  R1594 (Tom: "Can you shorten the paper by creating a part 2?"): ***Reads and Writes* is in two files.** §6 to §12 moved word for word to
  `papers/reads-and-writes-part-2.md` (1,864 lines); `papers/readers-and-writers.md` keeps the opening rulings, Start
  here, the central hypothesis, the abstract, §0 to §5 and the closing sections (sources, code and data, references),
  2,221 lines, with a pointer where §6 stood. Section numbers unchanged, so every "§6"–"§12" citation means Part 2; no
  link pointed into a section by anchor, so none broke. A new ruling's account goes in the part that holds its section.
  R1570 (7 Dec; Tom: "whats next", then "go"): BWL run 4 (`plans/bwl-plan.md`, "Run 4 plan" and "Run 4";
  `runs/bwl/bwl4.py`, output `runs/bwl/bwl-run4.txt`, points `runs/bwl/bwl4-points.json`). **B6 killed on Du et al. 2007
  and B9 killed; B6 on the other two sources, B7, and B8 on all three not killed.** The plan, committed before any
  figure was opened, took the same pair (Sjöqvist et al. 2000) to nuclear spins: Du et al. 2003 (lunes of 180°, 240° and
  300°; arXiv:quant-ph/0305054), Ghosh and Kumar (lunes, the fringe's shift and visibility; arXiv:quant-ph/0509139) and
  Du et al. 2007 (a purified mixture whose phase factors are set as a cone's, ±3° stated; arXiv:0710.5804), with two
  tests added: B8, the pair on the loop each series' own pure point measures, and B9, the quarter turn at the hemisphere
  that no purity moves; Klepp et al. 2005 and 2008 were set aside. The set-up was committed after the figures were
  opened and before any number was read. All four figures are vector drawings, read through Ghostscript: 106 phases and
  27 visibilities, every theory curve read back to the pair. The two experiments on lunes pass on half a tick, about
  four times their phases' scatter (B6 χ² 3.2 on 36 and 1.2 on 18; B7 8.9 on 27; B8 1.1 on 33 and 0.9 on 15), and twelve
  phases at the hemisphere stand at a quarter turn within 1.9° for r from 0.13 to 1. Du et al. 2007's phase against r
  passes at ±3° (1.9 and 5.4 on 13; B8 5.0 on 24); against the tilt it fails (B6 386.9 on 52), and one point at the
  quarter turn, 5.9 errors off, kills B9. Its two upper panels are titled each with the other's r, as their curves and
  the four settings measured twice show (found in reading; counted as titled, the exchange reported); exchanged, two
  points stay 6 errors off, where the phase moves fastest with the tilt. B8's form put to run 3's figure (reported, its
  data seen) brings its two phase panels with a pure series, (a) and (e), to χ² 36.0 on 35 and 39.5 on 40. The set-up's
  10 vertices for Du et al. 2003's curves (there are 11) and its cos 89° for Fig. 7(b)'s first point (the figure places
  it at cos 90°) are put right in the record. The physics paper's §11 bullet "A loop's leftover" takes run 4; §5, §8.5
  and the header follow, and Du et al. 2003, Ghosh and Kumar 2005 and Du et al. 2007 are cited. No new rule.
  R1569 (7 Dec; Tom: "whats next", then "go"): BWL run 3 (`plans/bwl-plan.md`, "Run 3 plan" and "Run 3";
  `runs/bwl/bwl3.py`, output `runs/bwl/bwl-run3.txt`, points `runs/bwl/ericsson2005-fig3-points.json`). **B6 and B7
  killed; B6's line and B7's hemisphere part pass.** The plan, committed before any figure was opened, took
  Ericsson et al. 2005 (single photons and a laser; arXiv:quant-ph/0412216): two half-wave plates, the first on a stage
  set to 0.01°, carry a circular polarization round a lune of share θ₁/π, and a mixture of purity r, measured from H and
  V counts, gives a fringe the reading restates as the click shares' pair (Sjöqvist et al. 2000); Ortíz et al. 2014,
  Loredo et al. 2009 and Ferrer-Garcia et al. 2023 were set aside. The set-up was committed after the figure was opened
  and before any number was read. Fig. 3 is gnuplot's vector drawing (the arXiv source's PostScript, through
  Ghostscript): 225 points, each with its bar, and 30 theory bands, the axes and the 60 band edges read back to the
  formula (the quartz's r = 0.23 drawn ± 0.01 against its legend's ± 0.02, and (e)'s r = 0.38 drawn at 0.34). The phases
  give χ² 194.4 on 113 (p = 3·10⁻⁶), the visibilities 167.2 on 112 (p = 6·10⁻⁴); one line through every phase has slope
  1.0065 ± 0.0025 and intercept −0.18° ± 0.15°, and at the hemisphere v/v₀ is the measured r for all 16 series within 3
  errors. Per point (reported, not counted) the figure gives 1.07 to 3.10 against the authors' reduced χ² of 0.94 to
  1.36, whose weighting is not stated; the misses sit in the laser's phases near the hemisphere (one point 7 errors from
  the quarter turn no r can move), in (c)'s r = 0.04 past it and in the quartz visibilities. With the legend's ± in
  place of the band (a choice added after the counted results were seen) B7's χ² would pass by a hair. The physics
  paper's §11 bullet "A loop's leftover" takes run 3; §5, §8.5 and the header follow, and Ericsson et al. 2005 and
  Sjöqvist et al. 2000 are cited. No new rule.
  R1568 (7 Dec; Tom, quoting run 1's last line: "A real test of the reading needs an experiment whose loop is known
  independently of the phase it produces."): BWL run 2 (`plans/bwl-plan.md`, "Run 2 plan" and "Run 2";
  `runs/bwl/bwl2.py`, output `runs/bwl/bwl-run2.txt`, points `runs/bwl/zhang2017-fig1-fig2-points.json`). **B5 not
  killed, B4 killed, B1 and B2 not killed.** The plan, committed before any figure was opened, took Zhang, Wang et al.
  2017 (a phase qubit taken round cones by a shortcut to adiabaticity; arXiv:1704.00894), whose Fig. 2 tomographs the
  carried state through one turn at θ₀ = π/6 and π/4, so the loop is measured apart from the phase; Jin et al. 2024 and
  Wood et al. 2020 were set aside and Tomita and Chiao are still not reached. Both figures are vector drawings
  (Illustrator EPS, through Ghostscript): 36 pairs (⟨X⟩, ⟨Y⟩) after the C₊₋ echo and 61 rings a series, the paper's
  lines, its plotted phase and its solid angles 0.788 and 1.72 read back exactly. v²_m, the mean of (1 − h)/2 over the
  turn, is 0.0628 ± 0.0007 and 0.1337 ± 0.0011, 6% and 9% under the designed 0.0670 and 0.1464 (B4). |γ|/8π at the
  designed S is 0.072 ± 0.014 and 0.154 ± 0.013, +0.67 and +1.52 combined errors from v²_m (B5); the line through every
  pair has slope 1.030 ± 0.026 against 2S (B1), χ² 6.9 on 36 (B2). Those errors are half a tick of the axis, two to five
  times the data's scatter; on that scatter (reported, not counted) the phase sits 12–15% above the measured share
  (3.3 errors at π/4's point, 9 and 15 on B1's line) and 4–8% above the designed one, following the design more closely
  than the loop measured, whose offset is there from the turn's first third; the paper gives no error for its
  tomography. The physics paper's §11 bullet becomes "A loop's leftover", with run 2; §5, §8.5 and the header follow,
  and Zhang, Wang et al. 2017 is cited. No new rule.
  R1567 (7 Dec; Tom: "run bwl"): BWL run 1 (`plans/bwl-plan.md`, `runs/bwl/bwl.py`, output `runs/bwl/bwl-run1.txt`,
  points `runs/bwl/zhang2014-fig3a-points.json`). **B1 and B2 killed, B3 and B4 untested.** Zhang et al.'s Fig. 3(a)
  (arXiv:1410.2791v2) is a vector drawing: 100 points (N = 2 and 3, 50 values of Ω at Δ = 10 MHz) read from its
  coordinates with their own error bars, the phase from (⟨S_x⟩, ⟨S_y⟩) as a slope with its quarter turns; the authors'
  dashed prediction, read the same way, fits Δ within 1%. Against a full turn times 2Nv² at the stated tilt the phase
  runs a fifth high: slope 1.2043 ± 0.0030, intercept +0.083 ± 0.009 rad, χ² 16,148 on 100. The authors' account (not
  checked): single-channel nonlinearity in their microwave circuitry bent the field's path, a simulation with the
  measured faults and no free parameter shows the same deviation, and one fitted Ω_eff (1.19 to 1.25 times Ω as read
  here) brings the data onto the prediction, which is the share assumed and the tilt solved for, not a test. Fig. 4(b)
  has one detuning (B3); neither paper reports the carried state's clicks along the cone's axis (B4); Berger et al.'s
  raster does not fix its multiple of A, so its four means (a line 0.225 rad + 2.07·A) are reported, not counted. Leek
  et al. (HOL run 2) stay the one experiment where the share holds as stated, at about 1%. The physics paper records it
  in §11, beside WVD, with pointers from §5, §8.5 and the header; Code and data gains PFL and BWL, and BNT's entry goes
  back beside Born's weight and the Bell test; Zhang et al. 2014 and Berger et al. 2013 are cited. No new rule.
  8 Dec 2026 (Tom: "Yes", to reading the four December reproductions together): essay 33 §20, "Four measurements, one stage" (FWD, ISO, VGT, GRH told for a reader, with sources); the physics paper's §12.3, "Four reproductions, read together", a table of each test's DHV result, SHV route, check and kill (§1.5 points to it); CLAUDE.md's "Still open" line now says the reading makes the weight's choice on data (FWD, ISO). R1598.
  R1566 (7 Dec; Tom: "1 2 3", the third of Claude's offers: "A new title for essay 33."): essay 33 retitled *One stage,
  three plays: a look, a pull and a measurement* (was *One stage, two plays: a look and a pull*), since R1562 put a
  measurement on its stage; the file keeps its name, `33-one-stage-two-plays.md`, so links hold. Its header says so and
  names PFL; §19 gains R1564's scope (the stage one law only on a line, on a plane a pair, the same for each play; an
  even spread of complex qubit states the faced form, the phase doing what a face does; no read meets these spreads,
  R1558). The essays' README row, the card on `essays.html`, the link on `look-pull.html` and its "A third play" note
  (with the scope) and the citations in essays 35, 38 and 39 follow. The dated records naming the old title (this file,
  SPN, the discussion note) are left as written. No new rule.
  R1565 (7 Dec; Tom: "1 2 3", the second: "A test plan for item 2 on the Berry-phase data."): BWL (`plans/bwl-plan.md`),
  a plan only, nothing run and no number read. Item 2 was Claude's reading that a measurement's two outcomes carry the
  other plays' signs at once: P(n) + P(−n) = 1, as a read's two halves add; P(n) − P(−n) = r·n, as a pull's opposite
  facings subtract (FCL run 6, S1); three analysers fix a state as six facings fix a pull (S5); unpolarized light is
  S2's shell. Those are Born's rule written out, identities, not testable. What can meet data is the DHV's side: a loop
  of field directions held whole leaves a spin ½ the phase ±Θ/2 (Berry 1984), round a cone a full turn times v² per
  state, Born's block weight at the tilt and R1564's faced share; the tilt Ω/Δ is unitless, so geometric (R231). Sources
  found and hashed, text read, no number read: Zhang, Nusran, Slezak and Dutt 2014 (an NV centre, arXiv:1410.2791v2) and
  Berger et al. 2013 (a transmon, arXiv:1302.3305v2); Wood et al. 2020 set aside; Leek's points (HOL run 2) reported,
  not counted again. Rules fixed before any number: points counted where the paper calls the run adiabatic, the nominal
  tilt with no fitted parameter, the phase from (⟨S_x⟩, ⟨S_y⟩) as a slope with its quarter turns, HOL's error rule,
  Berger's multiple of A fixed from the figure or Berger not counted. B1 slope 1 and intercept 0 within 3σ per
  experiment; B2 χ² p > 0.001; B3 a change of detuning, an amount, does not move the phase at a fixed solid angle; B4
  the click share v², untested if unreported. Said beforehand: Zhang's own reported deviation may kill B1. To run when
  Tom asks. No new rule.
  R1564 (7 Dec; Tom: "1 2 3", to Claude's three offers after "what did you learn that needs more attention"; the first:
  "An exact run, predictions first as ISD was: the plain and faced laws across dimensions, with the measurement's cases.
  Then one sentence scoping R1560, §8.1 and QRC."): PFL (`plans/pfl-plan.md` + `runs/pfl/pfl.py`, output
  `runs/pfl/pfl-run1.txt`), exact, predictions first, P1–P7 nothing killed. **The stage under the three plays (R1560) is
  one law on a line and a pair on a plane, the same pair for each.** On a line, h² = 1/(1 + s²): a look's heat per
  slope, a line mass's pull, Born's weight, an even rebit (QRC); only there is the weight a density's form. On n
  directions an even spread counted plainly (every direction once) lands as c_n·h^(n+1), the multivariate Cauchy (t with
  one degree of freedom); on the plane the 2D Cauchy, half within √3, no exchange: a look's heat on a screen, one mass's
  pull over a plane, real states with three outcomes. Counted through a face (Lambert's cosine, h) it lands as
  f_n·h^(n+2), t with two degrees at scale 1/√2, its share within s vⁿ, its one coordinate ½h³ at every n; on the plane
  Born's weight squared, half within the corner, s ↔ 1/s exact: light through a face on a disc's axis (ISX), a pull
  through a face (FCL S4), complex qubit states (QRC's law is S4's, constant and all). The phase does what a face does:
  for amplitudes the degrees count the home amplitude's real parts; for a qubit an even Bloch sphere is an even height
  (Archimedes), and an even height is the faced share v² (Nusselt). Of the twelve laws (n = 1 … 6) only the plain line
  and the faced plane keep the exchange and the median at the corner, and those are where a two-outcome measurement's
  even spread falls; three outcomes keep neither (√3 real, 1.5538 complex). Born's weight on the plane is still h², a
  weight at one state with no finite total (π·ln(1 + R²) within R). Checked exactly; the sampled numbers reported, not
  counted; "the same pair for all three" and "the phase does what a face does" a reading; a source naming QRC's law and
  S4's as one not searched for. In *Reads and Writes in Physics*: the abstract, §8.1's QRC paragraph, "The plane's two
  laws" at §8.1's end, a line after R1557's identity, the head line. **For new writing: on a plane name the law, counted
  plainly (the 2D Cauchy) or through a face (Born's weight squared, the form complex amplitudes' even spread has too);
  the stage is one law only on a line.**
  R1563 (7 Dec; Tom: "add it to inverse-square.md"): R1561 added to `papers/inverse-square.md`, "From one vantage",
  after ISX and PRX, as "The same share in a measurement": Born's weight, 1/(1 + s²) with s the ratio of the amplitudes
  in the analyser's basis, is ISX's curve; flat near, 1/s² far (off by exactly 1/(1 + s²), as the disc's), the two
  outcomes complements under s ↔ 1/s, half each at the corner of that pair (the amplitudes equal); the square in a ratio
  of amplitudes, not a distance, so a measurement has the share's far chart and not the law in d; for quanta the law in
  distance comes back only where they cross space from a point (a spherical wave's chance of a click per unit area,
  1/r²; on a flat detector the 2D Cauchy), the law of flux met one click at a time, which as a reading gives out where
  too few arrive (§1's scope). Marked exact by ISX and QSL, Born's rule and the spherical wave physics, the sorting a
  reading. No new run, no new rule.
  R1562 (7 Dec; Tom: "update the essays and demos"): R1560 and R1561 carried into the essays and the demos. Essay 33
  (*One stage, two plays*): a header line; at the end of §1, a measurement a third play on the same stage; in §19 a
  twelfth reading (was eleven): a measurement stands on the stage (Born's weight its heat at one slope, the arriving
  state its paint, met only as ρ), the three plays very different (coloured light over one hemisphere at once, a mass
  summed over every direction at a place, a state had only over many copies), no paint the Cauchy's, the inverse
  square's form coming back as Born's weight's far side in a slope, and Tom's further expectation ("all three to have
  the same shv and dhv framing") left untested. Essay 4's "In physics": a measurement reads near and far on the disc's
  share. Essay 23 §4: a measurement's two outcomes beside the RC divider, with a header line. Essay 2's "In physics":
  Born's weight read near and far; the arriving state the play on the stage a look and a pull share. Essay 17's "In
  physics": the line's shape the stage's, its centre and width the play's amounts; unpolarized light even paint; the map
  one stage under a look, a pull and a measurement. Pages: `look-pull.html` gains a note, "A third play"; the Bell note
  on `one-read.html`, the "In physics" note on `cauchy-map.html` and the "One share and its exchange" note on
  `thin.html` gain their sentences; the one-read, cauchy-map, look-pull and thin cards on `demos.html`, essay 33's card
  on `essays.html` and its row in the essays' README follow. No new rule.
  R1561 (7 Dec; Tom: "does quatum also have the inverse square?", then "yes, add it"): **the inverse square's form in a
  measurement.** Born's weight, 1/(1 + s²) (QSL), is the curve an evenly bright disc gives along its axis (ISX, §6.1),
  so it reads in the same three parts: flat near, 1/s² far (the inverse square's form: a state nearly crossed with the
  analyser passes about once in s² copies), and the exchange s ↔ 1/s making the two sides complements, here the two
  outcomes (the block at s is the pass at 1/s), half each at the corner. The square is in the slope, a ratio of
  amplitudes, not in a distance: §6.1's 1/d² needs a distance and a size held fixed, and a measurement has neither, so
  Born's weight has the stage's far side, not its height in space (R1343). An inverse square in distance comes back only
  where particles cross space, sent evenly from a point (a spherical wave's clicks per unit area fall as 1/r²; on a flat
  detector they land as the 2D Cauchy, its height falling as 1/d²), from space's premise, three dimensions and
  conservation; stated, not checked here. Exact by ISX and QSL; no new run. Said in chat and not added: the
  inverse-square force between charges is given to quantum mechanics, and quantum field theory ties its exact square to
  the photon having no mass. In *Reads and Writes in Physics* §8.1, "The inverse square's form", and the head line.
  R1560 (7 Dec; Tom: "the cauchy is the stage, but the paint can be different things, for example in gravity,
  observation and quantum.   i expect all three to have the same shv and dhv framing.", then "the play that takes place
  on the stage is very different for each, but seems to me that the stage is the same for all.   so we have at least
  that as a baseline.", then "right, its not the cauchy's paint, its the paint or colored light is the play."): **one
  stage, many plays.** The Cauchy is the stage, the same for a look (observation), a pull (gravity) and a measurement
  (quantum): the baseline, checked in each (a look's directions, 1/(1 + s²) per slope; a pull laid on a plane,
  a/(2π(a² + ρ²)^(3/2)), FCL, CLM, ISD; Born's weight, 1/(1 + s²), QSL, and a pure pair's entanglement, 2hv, ENH). The
  paint is the play: coloured light for a look, mass for a pull (the column of mass met, R1192), the arriving state, met
  only as ρ, for a measurement; very different for each. R1446 had already split gravity's pull into the stage, the play
  and the occupant; R1560 makes the stage the one baseline of the three. Claude's reading of "baseline": what the stage
  alone fixes (the corner, the exchange s ↔ 1/s, no scale, π only in a total) can be written as a prediction for each
  play before the play is known; the rest is the play's. Whether the three share the SHV and DHV framing beyond the
  stage (Tom's first expectation) is left open, untested. No paint is the Cauchy's: R1558's "the Cauchy paint" for
  unpolarized light is withdrawn (even paint, the play the same in every slot), and physics §8.1's sentence on a
  decaying state's line (R1559) now gives the line's shape to the stage and its centre and width to the play, as §4.3
  has them. In *Reads and Writes in Physics* the abstract and §8.1. **For new writing: the Cauchy is the stage, the same
  baseline for observation, gravity and quantum; the paint (coloured light, mass, the arriving state) is the play,
  different for each; never call a paint the Cauchy's.**
  R1559 (7 Dec; Tom: "Yes", to updating the essays and demos for R1557 and R1558): R1557 and R1558 in the "In physics"
  paragraphs of essays 2 (Born's weight the heat at one slope and the arctangent its total; the paint met only as ρ;
  QRC's even spreads a source's build, arriving as one paint, unpolarized light; ENH the duality bound one level up), 3
  (the split in quantum mechanics, as the second test sorts it), 14 (its 2k/(1 + k²) the heat per ratio, a pure pair's
  entanglement) and 17 (heat given and paint met in quantum mechanics), in the Bell note on `one-read.html` and the "In
  physics" note on `cauchy-map.html`, and on both pages' `demos.html` cards. The old QRC wording ("the uniform measure
  on quantum states") is out of essay 2, `one-read.html` and its card. Physics §8.1's last sentence (R1558) called a
  decaying state's line "a Cauchy paint" where §4.3 calls the Lorentzian the heat of the phase's turn; it now says both:
  the heat of the source's own phase turn, arriving as paint. No new claim.
  R1558 (7 Dec; Tom: "What is the pant", "What is the cauchy paint", then "Yes, record it and fix both sentences"):
  **heat and paint in quantum mechanics.** The heat is the stage's: Born's weight over the slope between the analyser
  and the arriving state, 1/(1 + s²) per slope and hv per ratio, the same law whatever arrives. The paint is the
  world's: the state that arrives, met only as its density matrix ρ; each click is a write, and counts over many copies
  tend to the heat at the paint's slope (Born's rule, the bridge). The Cauchy paint over directions is unpolarized
  light, ρ = I/2: every analyser setting passes half, the same paint in every slot, so the frame is the heat's layout
  alone; over frequency it is a decaying state's line, met and measured (physics §4.3). An even spread of states is a
  source's build, the writer's account of how the states are drawn: no read on single copies meets it beyond its ρ
  (I/2 for one qubit, I/4 for two; Hughston, Jozsa and Wootters 1993). So R1557's "one qubit's amplitudes spread evenly
  lie as the heat itself" holds of the real-valued spread's form only, and ENH's zero at the corner is that build, not
  the heat. In *Reads and Writes in Physics* the two passages that mixed them rewritten in place: §8.1's QRC (its "So
  the framing's own case is real, one-plane optics …" taken out, as resting on the mix) and §8.4's even spreads; the
  head and the reference. A note under ENH's run. Essay 2, `one-read.html` and its `demos.html` card keep the old QRC
  wording until the essays and demos are updated. **For new writing: in quantum mechanics the heat is Born's weight over
  slopes and the paint the arriving state, met only as ρ; never call a spread of states the heat or say a read meets
  it.**
  R1557 (7 Dec; Tom: "Your missing the larger point.   The cauchy is the shv, and here is in quantum", then "Yes"):
  **the Cauchy is the SHV, and it is in quantum mechanics.** Born's weight is the SHV's heat per slope, h² = 1/(1 + s²);
  what is not Born's weight is that heat totalled, the arctangent (physics §8.4's "The Cauchy is not Born's weight"
  rewritten in place). ENH (`plans/enh-plan.md` + `runs/enh/`), predictions first, nothing killed: a pure two-qubit
  state's concurrence is the heat per ratio at its Schmidt slope, 2hv = sech(ln s), its Bell maximum 2√(1 + (2hv)²), its
  reduced Bloch length |h² − v²| (the duality circle one level up), all exact (2,000 rational slopes, no trig, no root;
  10⁴ states in random frames to 2·10⁻¹⁵); one qubit's amplitudes spread evenly lie as the heat itself (densest at the
  corner), two qubits' Schmidt slopes spread evenly vanish at the corner and peak at s = √2 ± 1 (Lloyd–Pagels; 10⁶
  states, KS ≤ 0.0015). In *Reads and Writes in Physics* §8.4, "Entanglement is the heat per ratio"; head, Code and data
  and six references (Gisin, Horodecki, Jakob and Bergou, Lloyd and Pagels, Wootters, Życzkowski and Sommers).
  **For new writing: Born's weight is the SHV's heat at one slope; never say the Cauchy is not Born's weight; what is not
  Born's weight is the heat totalled, the arctangent.**
  R1556 (7 Dec; Tom: "I didn't understand.  It's a heat map, with most density at the corner", then "Yes"): TSH
  (`plans/tsh-plan.md` + `runs/tsh/`), predictions first: the heat of a state's best CHSH settings (the whole family,
  ψ uniform, and the optimizer's landings). H1, C not killed (equal correlations: all the heat at the corner; random
  settings' median √3); H2, H3 killed: with unequal correlations the heat spreads over about m to 1/m (m = t₂/t₁),
  densest at its ends, the median near the corner only while m is near 1. Post hoc: quartiles ±ln m to four digits for
  m ≥ 0.38, unexplained. Not in any paper.
  R1555 (7 Dec; Tom: "Test the corner and Tsirelson remark"): TSR (`plans/tsr-plan.md` + `runs/tsr/`), predictions
  first. Run 1 killed all four by my pairing (raw a·b where the correlation is a·T·b). Run 2 (a against O·b): T1, T3
  not killed, the corner forced at every optimal setting for Φ⁺ (2,000 starts, worst 6·10⁻⁸) and for Werner states at
  every p; T2, T4 killed: for unequal correlations the optimum is a family (post hoc, a turn ψ in Bob's top plane), no
  slope forced, my t₂/t₁ only Horodecki's member. The remark holds where the two largest correlations are equal, and
  only there. Not in any paper.
  R1554 (7 Dec; Tom: "Update the essays and demos"): QSL (R1552) in essay 2's "In physics", the Bell note on
  `one-read.html` and its `demos.html` card. No new claim; the corner/Tsirelson remark kept out (untested).
  R1553 (7 Dec; Tom: "Update the physics paper"): QSL (R1552) in *Reads and Writes in Physics* §8.1, "Arctan replaced",
  after QRC; the head and Code and data name it; Breit and Wigner 1936 and Rodrigues 1840 in the references. No new claim.
  R1552 (7 Dec; Tom: "Does quantum use arctan", then "Let's re place arctan"): QSL (`plans/qsl-plan.md` + `runs/qsl/`),
  predictions first (two set-up corrections recorded before the run). Each place quantum mechanics uses arctan held in
  slopes and half-slopes with a quarter-turn count: a measurement's probability |1 + η̄ζ|²/((1 + |ζ|²)(1 + |η|²)), gates
  by Rodrigues vectors (30-gate sequences, half turns kept projective), a phase's winding, a mixing's sin²2θ =
  4V²/(Δ² + 4V²) and Rabi evolution, a resonance's phase shift, CHSH by polarizer slopes (82/29 at 0, 1 | ±2/5; 2√2
  exactly in Q(√2)); all to 10⁻⁴⁰ or better against the angle forms, no trigonometric call. Run 1 killed Q3 by my code
  (the weight read from the remainder, negative steps counted only up to whole turns); run 1b nothing killed. The angle
  enters with a time carried in as an amount (one tan), where R1525 puts it. A rewriting checked to the last digit; not
  in any paper yet.
  R1551 (7 Dec; Tom: "Update the physics paper"): WVD (R1549) entered in *Reads and Writes in Physics* §11, "Where the
  sort failed" (the form held, the numbers set by the measurement's strength); the head names QRC and WVD; Code and
  data names both plans; Iinuma et al. 2011 in the references. QRC was already in §8.1. No new claim.
  R1550 (7 Dec; Tom: "Update the essays and demos"): QRC (R1548) in essay 2's "In physics", a note on `one-read.html`
  and its `demos.html` card; WVD (R1549, killed) kept out. No new claim.
  R1549 (7 Dec; Tom: "1 then 2", the second test): WVD (`plans/wvd-plan.md` + `runs/wvd/`), predictions first: Iinuma
  et al. 2011's weak values (NJP, CC BY) read exactly from the arXiv source's vector Fig. 2, 27 points, tested as the
  far reading 1/s = 1/tan φ. W1, W3 not killed (read exactly; odd); W2 killed (A_w·tan φ median 1.155, the data 15–30%
  above 1/tan φ), W4 killed by one point at −3.94°. Post hoc: the figure's own "theoretical prediction" for the
  measured quantity (finite measurement strength) runs above the bare weak value by the same amount, so my predictions
  were set against the wrong curve; the bare reading is the weak limit this experiment does not reach. A search for
  deposited weak-value sweeps found none. Not in any paper.
  R1548 (7 Dec; Tom: "Take a look at quantum physics, what does our framing suggest", then "1 then 2"): QRC
  (`plans/qrc-plan.md` + `runs/qrc/`), exact and sampled, predictions first: the read's heat (the Cauchy in the slope
  ζ = ψ₁/ψ₀) is exactly the uniform measure on pure states for real amplitudes (Born weights arcsine), not for complex
  ones (ζ's law 1/(π(1 + |ζ|²)²), Born weights uniform), the corner kept by both; at every d the real ratio Cauchy,
  the complex P(|ζ|² ≤ x) = x/(1 + x). R1–R3 not killed; R4 killed in its letter by my standard-error estimate (d = 3
  real Born weight, an infinite density at 0); post hoc KS all p ≥ 0.028. Physics paper §8.1.
  R1547 (7 Dec; Tom: "Yes", to carrying R1546 into the essays and demos): the walking wording restated as heat in
  essays 2, 14, 26 and 31, `two-points.html` (its visible text and readout labels; variables kept) and its
  `demos.html` card; CLAUDE.md's R1032 rule no longer lists "walking and pointing". Real walks (the chain's walk back,
  strides) kept. The physics paper had none. No new claim.
  R1546 (7 Dec; Tom: "Sometimes we suggest the sweep is a journey, that we walk the sweep. We do not, it's a heat
  map."): **the sweep is not walked**: nothing travels it, no trace moving from home to the horizon, no step after
  step; it is the heat map, given at every reading at once (R1540, R1541). Supersedes the walking wording of R1110 ("Ω
  walks the arc, 1/Ω points to it") and R1112 ("the walk per pointing"): that walk was the DHV's drawing of the heat,
  the arc the picked point would trace if the turn were made in time; for the read the same mathematics is the heat
  per unit of slope, h²·ds = ds/(1 + s²). Real walks (strides counted, a step between pivots) are writes and stay
  walks. *Reads and Writes* restated throughout and a paragraph "The sweep is not walked" after R1541's. **For new
  writing: never say the sweep, the trace or Ω walks, travels or covers the arc; say the heat per unit of slope.**
  R1545 (7 Dec; Tom: "Update the essays and demos"): essay 16 §1 gains R1541's two cautions (synchronous in arrival,
  not in events; operational, not what the world computes, R1454); the demos already carried R1540–R1541 (R1543),
  nothing new for them. No new claim.
  R1544 (7 Dec; Tom: "Update the physics paper"): R1539–R1542 in *Reads and Writes in Physics* §2, "The read is the
  heat map, and synchronous" (the whole map, not one value; per slope and per ratio; one frame, no order, state or
  clock; synchronous in arrival, not in events, which is why the look points to where a moving mass was, §6.4;
  operational, not what the world computes), and the head's "Since R1530" line. No new claim.
  R1543 (7 Dec; Tom: "Update the essays and demos"): R1540–R1542 (the read is the heat map, synchronous,
  combinational) in essays 12 §3, 14 §6, 16 §1 and 17 §2, notes on `cauchy-map.html` and `array-sweeps.html` and their
  `demos.html` cards; visible wording only, no new claim.
  R1542 (7 Dec; a Gemini note pasted by Tom, no words of his own): two terms added to R1541's paragraph by R863: a
  read is combinational, not sequential (what it holds depends only on what arrives now, no stored state, no clock;
  R649, R652), its fineness K whatever N; state, order and time begin where a write latches the frame (R1316) or a
  count is kept. The rest of the note already in R1541, R659 and §6.
  R1541 (7 Dec; Tom: "Think about in computer science terms the density map is syncronous, the paint arrives to the
  stage according to the heat map all at once.", then "Yes, record it and merge"): **a read is synchronous**: a frame,
  the heat map its fixed layout, the paint landing in every slot at once (one moment, one standpoint), densest where
  the heat is; arctan's model the opposite (one address computed, then gone to). No order within a read; order only
  between reads, joined by writes (why reads never race, R659). "At once" is the read's, the map summed to a total the
  DHV's (so a pasted "held whole at once" was half right). Synchronous in arrival, not in the world's events (R1143).
  *Reads and Writes* after R1540's paragraph. **For new writing: a read is one frame, all slots at once; never a
  sequence or a lookup.**
  R1540 (7 Dec; Tom: "Let's consider changing the rulings about the sweep. Are you saying the sweep is not a destiny
  statement", then "It's the read. The shv is this heat density map. Its not one value on the sweep, as arctan
  conflates"): **the sweep is a density statement and the density is the read's: the SHV is the heat map itself**, the
  heat at every reading at once (1/(1 + s²) per slope, hv per ratio, R1539), from the picked thumb forward; **not one
  value on the sweep**, which is what arctan conflates it into (R1459). Unnormalized as read (no total, no π, no V);
  normalizing takes π/2, the DHV's (R1524). Not an array, not a shape (R728). *Reads and Writes* after R1524's
  paragraph, "The read is the heat map". Sharpens R1524 (what Ω is, not only what it is not). **For new writing: say a
  read is the heat map, never a value or a point on the sweep.**
  R1539 (7 Dec; seven edits to *Reads and Writes* by Gemini, pasted by Tom with no words of his own): by R863 one
  taken, as one paragraph after §5's "The hot spot", "The same heat, counted per ratio": per unit of ln s the read's
  heat is hv (2hv = sech(ln s), highest at the corner), per unit of (ln a, ln b) in space h·v·v₂ (highest at the
  triple corner), the peak at home being the heat per unit of slope; checked exactly. Not taken: its header recasting
  Ω as a density "held whole at once" (the read is the sweep from the thumb forward, R1524; holding whole is the
  DHV's); the "curved density cone" that "carves" a lobe (gives the read a shape, R728, R701); edits 2, 3, 6, 7,
  already made in R1537 in nearly the same words.
  R1538 (7 Dec; Tom: "Update the physics paper"): *Reads and Writes in Physics* brought to R1530–R1537: a head line
  naming what came in since (the folded light, gravity and data sections, the Regge hinges §5.4, the Bell shape §8.4);
  the three-column table's read total now "none: the sweep, no total" (R1524); four leftover "the sorting ours" / "no
  new physics" sign-offs removed, [classical] tags kept; Code and data names RGH, RG3, the literature note, the
  gravity record, ISX–ABR, BNT run 4, PHR, FRD; references Dehlinger and Mitchell 2002, Flamm 1916, Mazonka 2012,
  Regge 1961 added. No new claim.
  R1537 (7 Dec; a review of *Reads and Writes* pasted by Tom, its offer of a cleanup pass taken): eight passages that
  still gave Ω and 1/Ω as limits a read meets, against R1524, reworded (§0 step 8, §1's words, §9's facings and the
  two ends, §9's chain, §11's owners of the constants, the numbers' cost): Ω names the sweep, and written as numbers Ω
  and 1/Ω are the DHV's totals, π/2 and 2/π, held by no read and reached by no count. Twenty-one leftover "classical"
  / "the sorting is ours" sign-offs taken out (R1530), their citations kept as "Sources:". Not taken: the review's
  "typos", which are in Tom's quoted words, kept verbatim.
  R1536 (7 Dec; Tom: "Update the essays and demos"): R1533–R1535 in essays 2 (the Bell shape in its "In physics"), 13
  §4 (Gauss–Bonnet on flat triangles as a count and a sign) and 33 (curvature's twin of GSH, Flamm's paraboloid),
  notes on `plane-sphere.html` and `one-read.html` and their `demos.html` cards; visible wording only, no new claim.
  R1535 (7 Dec; Tom: "Yes, search for the Bell data", then "Yes" to digitising Dehlinger and Mitchell): a search for
  public Bell scans (Tarrago Velez et al. 2020 the only raw-count scan, its angle calibrated by arccos(2T − 1), so the
  cosine built in; the loophole-free and Big Bell Test data CHSH settings only). BNT run 4 (`runs/bnt/shape.py`),
  predictions first: Dehlinger and Mitchell 2002's Fig. 3 and Fig. 6 read exactly from the arXiv source's vector EPS
  (integer counts, √N bars; Fig. 6 = Table I). Q0, Q1, Q3 not killed: a pure second harmonic in β on four 19-point
  mechanical scans; the triangle Δχ² = 95; the third harmonic c/b = +0.003 ± 0.013, 8.3σ below 1/9. Q2 killed in its
  letter by my set-up (Fig. 6's settings 90° apart in 2β, where cosine and triangle agree). Physics paper §8.4.
  R1534 (7 Dec; Tom: "1 2", to 3D hinges and a prior-work search after RGH): RG3 (`plans/rg3-plan.md` +
  `runs/rg3/rg3.py`, exact, 0.1 s): a 3D Regge edge's deficit from one complex factor a tetrahedron, (e·e)(a·b) −
  (e·a)(e·b) + i·|e|·det(e, a, b), and a count of quarter turns; with rational coordinates exact in Q(√(e·e)), the
  edge's own root shared round it; from lengths each tetrahedron √(36V²), a new square class only when it has no
  rational coordinates (the regular tetrahedron's √2). Run 1's Q4 killed by my code (√1 folded), Q2's trig count void
  (the comparison's calls counted); run 1b nothing killed. The search (`plans/rgh-literature.md`, snippet depth):
  Mazonka 2012's solid angle as one product, the atan2 dihedral pair, Wildberger's dihedral spreads in print; the
  combination for Regge deficits and a π-free Gauss–Bonnet not found. Physics paper §5.4.
  R1533 (7 Dec; a plan pasted by Tom, "a π-free Regge hinge (call it RGH)"): RGH (`plans/rgh-plan.md` +
  `runs/rgh/rgh.py`, exact, 1.5 s, nothing killed). Claude's check of the paste first: −B/A holds only for |ε| < π
  (the pair and a quarter-turn count carry the branch); the Schwarzschild slice is not root-free (one square root a
  corner, the mesh's cos and sin); what falls as 1/r³ is the density, the deficit per vertex as 1/r; the scale test an
  identity; "a read of the writes" not taken (R1486). Added: Gauss–Bonnet as a count and a sign. Results: Heronian
  hinges exact (5–5–6 and 5–5–8, two of each W = −625/144), 44 mixes against arccos to 1.8·10⁻¹⁵, zero trig; 13–14–15
  corners W = (65/42)·i, ε = π; two closed surfaces positive rationals after four quarter turns; Flamm's paraboloid
  every deficit negative, the arccos form to 10⁻⁵⁰, density/K − 1 1.4·10⁻³ → 9.4·10⁻⁵ at second order. Physics paper
  §5.4. Prior work not searched; 3D not tried.
  R1532 (7 Dec; Tom: "Fold §13 into the physics paper's sections"): the physics paper's §13 folded in and removed.
  Light: the disc's share and which sources pair into §6.1, the same share elsewhere (RWX, BLS) and Brewster on an
  absorbing surface (ABR) a new §6.5. Gravity: §13.2 and the old §6.4 one account in §6.4, four subsections after the
  four homes, each result said once (about 7,200 words); TCK's later result kept where the two disagreed (only the
  present take passes, R1506), and some RWC, TCK, LDL, SEP and ACS details taken from these notes, to check against
  the plans. Cases: a resonance's width §4.4, an orbit's clock §4.5, Faraday rotation §8.6, the dipole's caveat into
  §5.2; LIGO, the photons, Born and Bell, Berry and the seeds already in §9, §8.2, §8.4, §8.5 (renumbered from a
  second 8.4) and §11. *Reads and Writes* §7, as it was, kept whole in `papers/archive/rw/rw-gravity-record.md`; the
  pointers in *Reads and Writes* name the new sections.
  R1531 (7 Dec; Tom: "We have a physics paper. We also put physics in the read write paper.", then "Yes but keep our
  original physics in the read write paper like pool engine and the tangent bridge."): *Reads and Writes* §7's light
  passages (one share and its exchange, the same share elsewhere, Brewster on an absorbing surface) and its whole
  gravity account (the one account and the four homes), and §11's cases in data (LIGO to the seed dispersal), moved
  word for word to *Reads and Writes in Physics* §13.1–§13.3, a short pointer left in each place saying what the read
  keeps (the stage, the take not a look, the inverse square its height, the amount paint). Kept in *Reads and Writes*:
  the series' own physics (the pool engine and its audits, the Tangent Bridge, the central hypothesis, the bounce and
  the candle). §13 overlaps the physics paper's §5, §6.4, §8, §9 and waits to be folded in. **For new writing: physics
  goes in the physics paper; *Reads and Writes* keeps the series' own physics and points to the rest.**
  SCI (`plans/sci-plan.md` + `runs/sci/sci.py`, SPN R1509; Tom: "Something like sphere = 1/cauchy"), exact, predictions
  first. The sphere is 1/conj of the line in one sweep, 1/q̄ in space (inversion in the thumb's ball). 2σ − 1 is Euler's
  landing point. The corner s = 1: a mirror on the sphere, r ↦ 1/r on the line. In one sweep the read's even turn is the
  circle's own arc measure; in space it is the sphere's even area law times √(1 + s²)/2. The line plus the horizon is the
  sphere. P9 killed: the read is even by area on the thumb's ball and on a spun lemniscate f² = c·sin 2α. Run 1's P1 killed
  by my code. Not in *Reads and Writes* until Tom has the wording.
- `cube-atmosphere.html`: **the payload cube and the hemisphere** (7 Nov 2026, SPN R733; Tom: "lets say the cube is infinite
  in all directions. the dots are uniform within it. put it next to a hemisphere. connect each dot in the cube to a dot on the
  cauchy atmosphere.", then "the payload cube and cauchy hemisphere. every dot from the cube should point to a dot on the
  hemisphere. most of the dots from the cube will pile up on the sides of the atmosphere with the fewest dots in the center"),
  full screen, three.js like `heat-cube.html` for the drawing only. A lattice of dots without end (a window drawn, 6, 12 or 24
  each way) and the hemisphere in front of the look, standing in the look's own frame: 16 rings × 32 dots. Every cube dot in
  front within the window's reach of the eye (a ball, drawn as three dashed circles, so the window's corners do not weigh in)
  points to the hemisphere dot whose cell holds its direction; each hemisphere dot's area in proportion to its count. Rings at
  equal turns (default): a cell takes its solid angle, the rim ring 20.4 times the centre's for the endless cube (19.5 within
  12, 20.9 within 24); rings at equal shares (`grid=area`): every dot the same. The look slanted by default (30° across, 55°
  up) since looking along a lattice row puts the rows into the counts (looking straight up the equal-share rim ring got
  none). `lay=depth` keeps distance, A·(2/π)·atan(d/H) along the direction: the endless cube inside a bounded hemisphere.
  `?reach=6|12|24&H=<log2 H>&yaw=&pitch=&lines=all|slice|none&lay=cells|depth&grid=turns|area&k=<log10 k>`; hook
  `window.__atmos` (`g`, `placeOf`, `dots`, `cells`, `cellDir`, `ringShare`, `counts`, `edgeG`, `set`, `state`, `frames`, `webgl`).
  Not in the flying page.
- `uncompressed.html`: **the Cauchy, uncompressed** (7 Nov 2026, SPN R734, R735; Tom: "maybe we could just uncompress the
  cauchy.", "put all readouts and dials into a menu. the visual should be full screen without readouts.", then "this is
  just doing a russian nesting doll kind of thing", "i was thinking that uncompressed meant 3d cartidian"), full screen,
  three.js for the drawing only, no words on the picture: every readout and dial behind the menu (☰). Uncompressed is the
  writer's 3D Cartesian grid (points at the cells' middles, x and z −R to R, y 0 to R in front of the eye, grid lines every
  1, 2 or 4); compressed is the Cauchy hemisphere, each point on its own direction at A·(2/π)·atan(d/H), the grid lines
  mapped point by point (straight through the eye, bent elsewhere, far ends on the rim). Side by side with a slice joined
  (or all, or none), or in place (the hemisphere at 2H, each point and line sliding along its ray on its log distance as u
  goes 0 → 1; "uncompress and back" plays it). Shells at 1, 2, 4, 8 thumbs in both; colour the heat cos³α·sech(ln(d/H)).
  (R734's first build, rings × steps of g undone along each ray, was concentric shells moved apart, "a russian nesting
  doll", and was replaced.) `?R=6|8|12&H=<log2 H>&grid=0|1|2|4&lines=slice|all|none&shells=0&place=1&u=&labels=1&numbers=1&about=1`;
  hook `window.__uncompressed` (`g`, `dOf`, `heat`, `compress`, `points`, `lines`, `counts`, `set`, `state`, `menu`,
  `frames`, `webgl`). Keep new text on this page behind the menu. Not in the flying page.
- `euler.html`: **Euler's plane** (7 Nov 2026, SPN R736–R738; Tom: "lets move on. maybe eulers gives a better visualizstion
  opportuity.", then "yes"), full screen, plain canvas, every word behind the menu (☰). One Cartesian grid in the quadrant
  (R × R points in the cells' middles, 8, 16 or 32, and the grid lines through them), the eye at the corner, drawn three
  ways: Cartesian (the writer's); Euler's plane ln(z/H) = ln(d/H) + iθ (u from −4 to 4 across, θ up; a turn slides up or
  down, scaling the world or H slides sideways; the shells at 1/8 … 8 thumbs vertical lines ln 2 apart, one thumb gold, the
  45° corner dotted); and the thumb's lay g = (2/π)·atan(d/H) = ½ + gd(ln(d/H))/π (a square, g across and θ up, or the
  quarter disc, `lay=disc`). Side by side (stacked on a phone), or one panel sliding between them (`view=slide`, t 0 → 2,
  ▶ plays it). Colour the heat cos²(θ − 45°)·sech(ln(d/H)). A fourth view, n reads (`view=reads`): (1 + iθ/n)ⁿ by tangent
  addition against e^(iθ), the angle short by about θ³/(3n²), the length grown by about θ²/(2n) (ELM). Dragging the Euler
  panel moves the points with the finger (H sideways) and turns the world up and down. Since R737 (Tom: "lets push, see
  what else there is to learn about this.", then "Yes"): the writer's sphere (`view=sphere`, drag to turn): the plane put
  on the Riemann sphere by the thumb, one thumb the equator, the eye the south pole, the horizon the north; the three
  charts are its Mercator chart, plate carrée and azimuthal equidistant map; "move the thumb in and out" plays H as a
  boost (latitudes sliding toward a pole). The heat at each point (R702's) or per unit of each chart (`heat=chart`: the
  read's measure over the chart's area, flat on the lay). A straight line or a log spiral (`over=line|spiral`, its
  distance, facing and slope in the menu) with its mirror in one thumb dashed: on Euler's plane every line one curve
  moved, a spiral straight. Since R738 ("Proceed"): "in space" (`view=space`): Euler's plane, where a turn and a scaling
  land alike in either order, beside the sphere of directions (x = h, y = v, z = v₂, drag to turn), where a thing at the
  triple corner with a frame on it, turned about h and about v (`al`, `be`), lands 120° apart by order for quarter turns,
  and a loop (`loop=1`: h, v, back, back) comes home turned by about α·β; "play the turns" draws the paths.
  `?view=three|slide|sphere|space|flat|reads&t=&H=<log2 H>&k=<log2 k>&turn=&R=8|16|32&lay=square|disc
  &heat=0|chart&lines=0&dots=0&over=line|spiral&p=<log2>&f=&a=&yaw=&pitch=&boost=1&al=&be=&loop=1&syaw=&spitch=&th=&n=
  &labels=1&numbers=1&about=1`; hook `window.__euler` (`toEuler`, `toLay`, `heat`, `chartHeat`, `sphere`, `overlay`, `mirror`,
  `points`, `lines`, `reads`, `space`, `set`, `state`, `menu`, `frames`). Keep new text on this page behind the menu. Not in the flying page.
  R739 (7 Nov; Tom: "update the essays and papers"): R736–R738 in *Reads and Writes* §6 ("Euler's plane, and the thumb's
  lay as a turn"), §7 ("The heat depends on what it is counted per"; the small loop α·β) and Code and data, and in essays
  2 §9, 4 §9, 7 §7, 13 §4 and 17 §7, with `euler.html` among those essays' demos on `essays.html`. R740 (7 Nov; Tom:
  "Seems like ehulers is perfect for read and write", then "Yes"): *Reads and Writes* §1 "One plane" (reading up and down,
  writing across, the pinch and the twist; the writer's notation, the first test only, the plane's), and essay 18,
  `papers/essays/18-read-and-write-on-one-plane.md`, *Read and write on one plane*; a card on `essays.html`, a README row,
  the explainers' not-yet list; the smoke test counts eighteen essays. R741 (7 Nov; Tom: "proceed"): essay 18's Halley 1696
  (Lemma III: rhumb lines stereographically "Proportional Spirals about the Pole Point") and Tucker 2000 (the spiral
  proposed; the peregrines' curved paths in Tucker et al. 2000, the same issue) checked and cited; on `euler.html` two
  fingers anywhere are k·e^(iα), ln k + iα on the plane: the spread the thumb ÷ k, the twist a turn by α (the sphere's boost
  and spin; nothing in space). R742 (7 Nov; Tom: "trig is a writers tool or reader activity. writer uses N and both
  hemispheres to describe the reader that uses neither."): **trigonometry is the writer's tool, not a reader's activity**
  (the places read counted, both hemispheres of the turn held), after draw's *The Tangent Bridge* (proved in the angle
  chart, run in the slope chart); *Reads and Writes* §1, essays 10 and 14. Generalizes R584, R658, R717. R743 (7 Nov):
  `plans/flags-r742.md` (the papers' remaining reader angles, listed, unchanged) and FLC (`plans/flc-plan.md` +
  `runs/flc/flc.py`, nothing killed): in space the log-polar cylinder ℝ × S² keeps scaling a slide commuting with every
  turn, Lambert × the lay keeps the read's measure flat under every turn, but no flat chart makes turns rigid (stretch
  1/cos(φ/2) at the old look, up to 2 at a quarter turn); the plane's one chart splits. R744 (7 Nov; Tom:
  "proceed"): FLC carried into essay 18 §9 and *Reads and Writes* §1 "One plane" (Gauss 1828 and Euler 1777 cited), and
  the five trig flags applied as proposed (ε a step in direction, an angle in the writer's units; surveys read
  directions written down in degrees; 1/(2·tan(α/2)) the writer's sum; both indices the writer's; the hyperbolic angle
  the writer's smooth formula for the reader's lay of ratios). R745 (7 Nov; Tom: "proceed"): a sixth view, "a flat chart in
  space" (`view=flat&phi=`): Lambert's equal-area map and the stereographic map about the look, a checkerboard laid about
  the old look, the look turned by φ; Lambert's keeps the cells' areas (the heat flat) and bends them, the stereographic
  keeps their angles and changes their size (the heat ¼ at the rim); drag up and down turns the look; hook adds `chartOf`,
  `dirOf`, `turnChart`, `flat(φ)` (FLC F4's stretches over the directions in front of both looks). R746 (7 Nov; Tom:
  "proceed"): essay 18's explainer, draw's `explained.html?x=plane` (two fingers, one plane, two slides, two mirrors, the
  lay, and these two charts turned), on `explainers.html` and essay 18's card.
  R747 (7 Nov; Tom: "proceed"): essay 13's explainer, draw's `explained.html?x=special` (one law from a standpoint, its
  four parts in a circle, three laws on the sphere, two books turned in two orders, the loop's leftover, what survives),
  on `explainers.html` and essay 13's card.
  R748 (7 Nov; Tom: "proceed"): essay 5's explainer, draw's `explained.html?x=parties` (the octant cut by its sum, the
  triple corner, a sixth, a half and a third, by area not by angle, the heat about the look, more parties at any size),
  on `explainers.html` and essay 5's card.
  R749 (7 Nov; Tom: "1,2"): essays 12's and 16's explainers, draw's `explained.html?x=array` (ten slots the writer's, the
  reader's sweep, the horizon, laid on the quarter turn by a writer, the reader in code, a[i] read twice) and
  `explained.html?x=kn` (read and write, K places whatever N, a direction a pair, the corner a register, index and value
  statistics, the cull), on `explainers.html` and both essays' cards.
  R750 (7 Nov; Tom: "1,2,3,4"): essays 15's, 8's, 11's and 9's explainers, draw's `explained.html?x=writer` (Bernoulli's
  bank, π completing the turn, where they meet, met not made, a machine's fractions), `?x=free` (a dial, the depth buffer,
  the flat screen, Math.floor, addresses on a turn, a steady state), `?x=order` (a stream through an unknown gain, one
  slot, seeking, the side bit, where each rule's corner falls, order alone) and `?x=paradox` (each sees the other smaller,
  the exchange, Simpson's, finite by length, no scale preferred, read or written); every essay now has an explainer, the
  not-yet list gone. Essay 9's "More points, less seen" flagged (its formula counts N/2 for small N, CEI's side-on half).
  R751 (8 Nov; Tom: "proceed"): what the calendar repository's dials showed, in *Reads and Writes* §6 ("The read as a
  control": the push ζ, the place the thumb times sinh ζ, one in two each ln 2 of ζ far out, the needle's heat cos²θ;
  the dome's cos³α, each place a sample of the floor, a map read at each footprint's detail; the octave as the far field's
  ratio, Shepard's tones the horizon heard) and essay 8 §1 ("Without a count", "On a dome", "Heard"); the calendar
  pages on essay 8's card.
  R752 (8 Nov; Tom: a stronger connection between the circle, the Cauchy and Euler's identity, then ChatGPT's review):
  *Reads and Writes* §5 "The Cauchy's constant, from the same turn" and essay 2 §9: w = (1 + is)/(1 − is) = e^(2iθ),
  (1/2i)·d(ln w)/ds = 1/(1 + s²), home to horizon the logarithm gathers iπ, so the half-Cauchy's 2/π; the constant from
  the identity, the logarithm and the change of variable together; the rational/π split and the pole at i kept as readings.
  R753 (8 Nov; ChatGPT's next step): one residue at the standpoint z gives the total (t = 0) and the characteristic
  function e^(izt) (t > 0); *Reads and Writes* §5 "One pole, the constant and the phasor", essay 2 §9.
  R754 (8 Nov; ChatGPT's review): the normalized total 1 kept apart from the unnormalized π; t < 0 closes below (z̄), the
  whole e^(imt − γ|t|); in *Reads and Writes* §5, essay 2 §9 and `one-read.html`'s caption.
  `opl-plan.md` (+ `runs/opl/opl.py`, 8 Nov; SPN R755; Tom: "proceed"): is one pole, the constant and the phasor the
  Cauchy's alone? Exact, nothing killed: against the Gaussian, sech, Laplace, Student t₃ and a two-pole mixture, only the
  Cauchy's transform is a pure phasor; one pole of higher order, several poles, endless poles or none each fail.
  R756 (8 Nov; ChatGPT's cross-check): *Reads and Writes* §5 "What the one pole already carried" (the reader at i, the relay,
  parallax, time, the floor's cells, each from its own question; three levels apart; the Cauchy's unity, not a law for
  kernels in general); essay 2 §9.
  R757 (8 Nov; Tom: "update the papers, essays and merge"): R752–R756 carried into *Reads and Writes* §2's routes and §7's
  stepping back, essay 13 §1, essay 15 §5 and essay 17 §4–§5, and the README rows; no new claim.
  R758 (8 Nov; ChatGPT's manuscript comparison): *Reads and Writes* §2's routes gain the circle-to-off-line bridge
  (u = (x − m)/γ, p = (1/π)·dθ/dx) and the pole bullet's (γ/π)·|1/(x − z)|²; §5's Euler paragraph names e^(izt) as §2's
  measure's response.
  `twg-plan.md` (+ `runs/twg/twg.py`, 8 Nov; SPN R759; ChatGPT's non-collinear boost test): the Thomas–Wigner rotation read
  from three stars' directions alone, equal to the half-rapidity formula and the velocity triangle's area to 10⁻⁵⁸; none in
  one boost; collinear rapidities add as slides of one level of direction; a small boost loop leaves ε²·sin φ opposite the
  turn loop's. Run 1's W3 killed by my measure (acos near 1), run 2 not. The Lorentz group is not derived: it enters as
  conformality on the sky. *Reads and Writes* §3 "Two boosts joined"; essays 7, 9, 13. Run 3 (`runs/twg/twg3.py`, SPN
  R760): the next order, predicted first, nothing killed: the turn loop exactly 4·arcsin(sin²(ε/2)·|sin φ|), c_T = −1/12
  at every angle; the boost loop c_B = 1/3 + cos φ/4. R761: run 3 in essays 13 and 9.
  R762 (8 Nov; a Gemini review pasted): *Reads and Writes*' missing references (Kakutani, Bullock, Clark, Liouville) added,
  the Tangent Bridge and the essays named on first mention, §7's (a, b) and §11's α defined; no claim changed.
  `reads-and-writes-physics.md` (8 Nov; SPN R763; Tom: "Let's start our physics paper, that builds on these ideas"):
  *Reads and Writes in Physics*, known physics sorted by the two tests; geometry from *Reads and Writes* (which stands
  where they differ), physics from `physics.md` and the plans (a new result goes there first); no new physics; Wander's
  world not used. Abstract and §1 drafted; the rest outlined in `plans/phy-outline.md`, five decisions put to Tom. R764
  (Tom: "1. Good 2. Leave out, but there might be good ideas to mine. 3. Include for now. 4. Ok 5. Ok"): drafted whole,
  §2–§12, about 9,700 words; D6 in §12.2 as a registered prediction; the built world's test for convention stated for real data.
  R765 (9 Nov; Tom: "proceed with updates"): the paper pointed to from `physics.md` (which stays the working record, a
  new result entered there first), *Reads and Writes*' Code and data and the essays README (now "eighteen essays").
  R766 (9 Nov; Tom: "update the essays with physics"): an "In physics" paragraph before the closing section of essays 1–7,
  9, 11, 13, 14, 15, 17 and 18 (8, 10, 12, 16 are computing and have none), each from the physics paper's sections, no new claim.
  R767 (9 Nov; Tom: "update the demos"): `demos.html` names the physics paper in its lede and the physics correspondence's,
  and fifteen cards carry an "In physics" line (`.phys`) pointing to its section (pinhole, boost-sky, one-read,
  cauchy-map (now `id="cauchy-map"`), plane-sphere, euler, moon, from-home, approach, parallax, pool, pool-infinite, thin,
  ladder, sky); the parallax card's "doubling per level" reworded; `essays.html`'s lede names the paper. Pages unchanged.
  R768 (9 Nov; Tom: "yes, add the notes to the demos"): fourteen of those pages carry the same "In physics" note at the
  foot of their main (`.note`, or `.cap` on `moon.html` and `from-home.html`), `euler.html` in its menu's About;
  `pool-infinite.html` (full screen, no text) left without one. Nothing else on the pages changed.
  RDD (`plans/rdd-plan.md` + `runs/rdd/rdd.py`, 9 Nov; SPN R769; Tom: "proceed per your recommendations"): EBD's sort on
  the radio sky, de Gasperin et al. 2018's TGSS × NVSS spectral-index catalogue (VizieR J/MNRAS/474/5008, reached through
  the CfA mirror vizier.cfa.harvard.edu, since the CDS hosts do not answer here; sha256 in the plan; fluxes on a 10 mJy
  grid). Predictions committed before the download: one β over flux slices (R1) and over α terciles (R2), one β and one
  axis shared with CatWISE (R3, R4). Nothing killed, nothing tested hard (half the sky by the symmetric mask, jackknife
  errors twice the bootstrap's; R2 p = 0.044). A powered run needs the full NVSS (VIII/65) and a colour not resting on TGSS.
  Run 2 (`runs/rdd/rdd2.py`, R770; Tom: "proceed"): the full NVSS, power stated first (β̂'s error under 10⁻³): unpowered
  (1.76·10⁻³; x taken from the cut sample, my code, corrected post hoc in `rdd2-posthoc.py` to 1.38·10⁻³). Post hoc β̂
  4.9 × the CMB's, flux slices one β, axis 26° from CatWISE's, 1.9 σ from its β. Power needs NVSS's declination stripes
  modelled or a southern survey joined. Run 3 (`runs/rdd/rdd3.py`, R771): the configurations' step at dec −10° modelled
  (+0.23%), still unpowered (1.63·10⁻³), β̂ 4.8 × CMB, 1.5 σ from CatWISE; the limit is large-scale scatter. Parked. Run 4 (R772) planned, not run: NVSS + RACS-mid (CASDA's TAP) forecast unpowered (1.45–1.6·10⁻³), and the sort
  predicts nothing Ellis and Baldwin's formula does not; the sources and the forecast (`runs/rdd/rdd4-forecast.py`) are in the plan.
  `lwl-plan.md` (+ `runs/lwl/lwl.py`, 9 Nov; SPN R773; Tom: "yes", to the line-width test): a natural width read in
  frequency against a lifetime read in time, five independent pairs (Na D2, π⁰ Primakoff against Atherton 1985, Cd ¹P₁,
  the Kr 3d hole, Dy 421 nm), 10⁻¹⁷ s to 10⁻⁸ s: every Γτ within 3σ of 1 (π⁰ 2.05σ), χ² 8.43 on 5, nothing killed.
  `hol-plan.md` (+ `runs/hol/hol.py`, `hol2.py`, 9 Nov; SPN R775; Tom: "yes", to loops that come back turned): exact at 50
  digits, nothing killed: transport round loops on S² turns by the enclosed area (10⁻⁴⁹), the plane's by none, boost loops by
  minus the hyperbolic area (Wigner, 10⁻⁴⁷), unmoved by scale; the data untested (Foucault one site, Schumacher and Tarbet
  2009, 0.74σ; Tomita–Chiao not reachable); H7 reported, hydrogen's 2P interval 0.501 of the value without Thomas's half. Carried into *Reads and Writes in Physics*
  §5.4 and `physics.md` §2.2 (R776). Run 2 (`runs/hol/hol3.py`, R777): H7's numbers checked;
  Leek et al. 2007's qubit read from its figure, 192 points, phase = twice the cone's solid angle (slope 1.013 ± 0.003 by
  the paper's scatter), nothing killed by the plan's tick errors, which were too loose to bite.
  `breath-note.md` (9 Nov; SPN R778; Tom: "observation is like breathing, the read/write being the inhale/exhale. Eulers
  best captures that idea.", then "yes"): a working note, no paper. On Euler's plane the read is the up axis (iθ, a turn,
  wrapping only when joined) and the write the across axis (ln(d/H), scale, counted in thumbs); a breath is a loop, closing
  in the plane and leaving about α·β in space (holonomy, HOL); the read's law from z = m + iγ heard as e^(imt − γ|t|), a
  breath fading. Open: the leftover checked exactly first. R779 (Tom: "yes"): its §5, the mountain walk, in *Reads and Writes* §8 "The mountain's own corner"
  (no breathing in the paper).
  `brl-plan.md` (+ `runs/brl/`, 9 Nov; SPN R783; Tom: "yes"): the breath note's loop checked exactly, 60 digits. A breath (a
  turn and a scaling) closes in the plane and in space alike (scaling is central); the note's leftover in space belonged to
  a loop of two reads (two turns about two axes), cos(Ω/2) = 1 − 2·sin²(α/2)·sin²(β/2)·sin²φ, TWG W7 its equal-angle case.
  Run 1's B3 killed by my measure (Ω folded into [0, π]), run 2 in quaternions not. The note's §2 corrected.
  Run 3 (R784, nothing killed): the unsteady breath, a turn and a stretch (V = cH): the loop leaves a squeeze,
  cosh ζ = 1 + 2·sin²α·sinh²(½ ln c), ζ ≈ |α·ln c|, accumulating, closed only at c = 1; a breath is steady exactly at V = H.
  R785 (Tom: "1,2,3,4"): in *Reads and Writes* §1 ("A loop of a read and a write"); `euler.html`'s breaths view
  (`view=breath&c=`, hook `breath`); `approach.html`'s two paces (hook `paces(d)`: per halving sech x, per half-breadth the
  Cauchy, the thing's own corner at d = V*/2, Z = i); the note's item 2 answered by argument (no natural size for a breath).
  R786 (Tom: "1,2,3,4"): the three loops in essay 18 §9 and essay 13 §4; UWR (`plans/uwr-plan.md` + `runs/uwr/uwr.py`,
  exact, nothing killed): the unequal write as a passive polarizer stack (rotator α, partial polarizer x, rotator −α,
  partial polarizer y), its Jones matrix BRL's M times a scalar, the squeeze its diattenuation D = √(F² − 4)/F ≥ tanh 2ζ,
  n stacks 4ζ a stack in ln(1 − D); LWL run 2 (⁵⁷Fe untested: no energy-domain natural width reachable); draw's
  `explained.html?x=breath`.
  `frg-plan.md` (+ `runs/frg/frg.py`, 9 Nov; SPN R787; Tom: "proceed", to ChatGPT's Fisher–Rao suggestion): exact, nothing
  killed: the Cauchy family's Fisher metric half the Poincaré, KL = 2·ln cosh(d/2) and Möbius-invariant, d = |ln r| at
  one foot, stepping back lowering it, the median 8/π² efficient. Largely the corpus's already (ADR, DYH, JAY); a write
  that passes the scale test. Then (Tom: "yes") *Reads and Writes* §2 "How far apart two standpoints are".
  R788 (10 Nov; Tom: "the write is the scale variant companion to the read.", then "option 1"): **a write is only what
  scaling the world moves** (an amount in a unit carried in); on Euler's plane the up part is the read, gaps across (a
  distance in thumbs, V\*/H, τ in own ticks) are **places** (working name: unmoved, but needing two standpoints), the across
  zero tied to a unit is the write. *Reads and Writes* v17 frozen as `papers/archive/rw/reads-and-writes-record.md`
  (never edited); a rewrite outlined in `plans/rw-rewrite-outline.md`, awaiting Tom's approval; until the new draft is
  whole, `papers/readers-and-writers.md` stands as it is. Entries above that call places in thumbs, τ or parallax writes
  describe text before R788.
  SRB (`plans/srb-plan.md` + `runs/srb/`, 10 Nov; SPN R790; Tom: "test the bridge from observer geometry to special
  relativity—not to revise Reads and Writes again"): exact, nothing killed. Conformality on the sky (C) gives the Lorentz
  aberration, composition and D as the sky map's stretch; null directions (N) lift it to the boost matrix; the frequency
  identification is a further premise (P). The rapidity is the Poincaré distance between the skies' standpoints; the
  Cauchy height is e^(−η), not γ. No discriminating prediction found (expected): an interpretation, not new physics.
  Kept out of *Reads and Writes* (Tom). Run 2 (`runs/srb/srb2*.py`, R791): (C) from four premises (directions alone,
  chains included; finitely many numbers; the turns; a motion), given Lie's classification (to check): Galilean fails the
  first, a family of axial flows closes only when angle-keeping (6 against 15, 42, ≥ 80), the projective group has no
  motion. Reconstruction, not explanation: the first premise is the light postulate as a read, the second a place's
  finiteness. Open: whether a bounded reader must have them.
  R793 (10 Nov; Tom: "the reader does not use trig, only writers use trig. Update the old papers as needed."): **the
  reader uses no trigonometry**; sin, cos, tan, arctan and the angle θ are the writer's (the completed turn's chart, where
  turns add); the reader works in the slope s = v/h, rational with √(1 + s²) the one exception, joined to the angle by the
  half-angle s = tan(φ/2). After draw's `tb_classical.md` and `tb_algebra.md`. *Reads and Writes* §1 "The reader uses no
  trigonometry"; the essays and the physics companion brought to it. **A standing rule for new writing: never give the
  reader an angle or a trigonometric function; state its results in s, the trig form marked the writer's.** In short (Tom): "Readers - v/h. Writers - angles."
  R796 (10 Nov; Tom: "What is needed for angles, V and H", "Yes"): an angle is a completed join in two stages, not a
  write: s needs nothing; the shares h² + v² = 1 need V = H (the one-length circle; halving t = v/(1 + h)); θ needs that
  and π. No V*, no unit. *Reads and Writes* §12 O3.
  R797 (10 Nov; Tom: "V is knowable not known"; "Consider four things, universe, Apple, human and paper"): the universe
  read by the inscribed sweep (V unknowable), apple and human each other by the central sweep across one hemisphere (V
  knowable), the apple held and turned (the Cauchy; V known), the circle on paper the dual view made. *Reads and Writes*
  §1 "Four things".
  R798 (10 Nov; Tom: "the paper is both hemispheres at the same time. no facing."; "yes"): the paper (the writer's
  vantage) both hemispheres at once, no facing, its number 1; π/2 (central, reached) and 2/π (inscribed, approached) the
  facings'; the human all of them at once. h² + v² = 1, e^(iπ) = −1, π/2 · 2/π = 1 the paper's. *Reads and Writes* §1, O3.
  R799 (10 Nov; Tom: "the cauchy is readers distribution. gaussian is the writers distribution."): the Cauchy a law of
  directions (heat h² rational, closed by 2/π), the Gaussian a law of amounts (e and π); two equal-spread Gaussians
  divided give the Cauchy (V = H). The Cauchy's total, (2/π)∫ ds/(1 + s²) = 1, the fourth identity in O3.
  R800 (10 Nov; Tom: "what falls out when we refactor them togeether?", "yes and merge"): the four one equation, the
  circle divided by the thumb, its heat h², gathered to −1, closed to 1; the reader the heat, the paper the total; the
  Gaussian (dθ/2π)·(e^(−r²/2) r dr), turn times payload, the division taking e and leaving π. O3; essay 15 §5.
  R801 (10 Nov; Tom: "lets look for connections between the four equations and the reader/writer framing.", "yes"):
  **four identities, one exchange**: each of the four has a reader's form rational in s about s ↔ 1/s and the corner
  (1/(1 + s²) + s²/(1 + s²) = 1; w(s)·w(1/s) = −1; s·(1/s) = 1; the heat below the corner equals the heat above); π the
  price of turning "equal halves" into "how much". *Reads and Writes* §9 "Four identities, one exchange"; O3's R798–R800
  text moved there. The same PR: the ratio of normals' location from correlation, the crossing's distance, V in the hand.
  R802 (10 Nov; Tom: "reading = 2/PI   writing = PI/2", then "yes, go with your recommendations and merge"): **2/π
  measures the read, π/2 the walk**: 2/π the thumb's mean share over the quarter turn, what turning sees, approached; π/2
  the quarter arc in thumbs, what walking counts, reached at −1: a place (D3), a write once the thumb has a unit (D4);
  their product 1 the paper, the two held together. Both stay the writer's arithmetic (R717); what is sorted is the act
  each measures. Refines R798's table (both were the facings', the writer's number 1). *Reads and Writes* §9 "Reading is
  2/π; walking is π/2", §1's "Four things" table (a column for the act) and "Words used throughout".
  R804 (10 Nov; Tom: "the true size is 1.    reading gives you hte short side of 2/pi.   writing corrects by saving to
  the long side of pi/2.    the compete breath/exhale cycle results in the true size of 1."; "i've never heard this
  stated so simply."): the thumb is 1; along the sweep dv/dℓ = h, so the mean read 2/π times the arc walked π/2 is 1, on
  every path (chord 1/√2 × √2, square ½ × 2), only the split the turn's; in space ½ and 2 (so "π is the price" is the
  plane's). The 1 is H in H, not V*. Classical (Cauchy 1841, Crofton 1868, Buffon 1777); the assignment ours.
  *Reads and Writes* §9 "The thumb, short by reading, long by walking, and whole"; essay 2 §7, essays 14 §3 and 15 §5.
  R805 (10 Nov; Tom: "PI/2 relations and 4 facings make a circle."): the quarter turn is every way v and h relate, π/2
  by the turn's heat; four facings (signs, the writer's join, not a second dimension) make the circle, π/2 × 4 = 2π; in
  space π/2 × 8 = 4π. *Reads and Writes* §9. Not taken: π as a flow rate ("don't include").
  R807 (10 Nov; Tom: "PI is a limit, its transcendental. … PI just seems cost free, it is not actually."): corrects
  R806: free and prior to physics are the relation, the exchange and corner, the equal halves, the four facings and the 1;
  the values π/2 and 2/π are the writer's limit, at infinite cost, never the reader's to pay. **Never call π, π/2 or 2/π
  free or costless.** *Reads and Writes* §9 "What is free, and what π costs" (replaces R806's passage).
  R808 (10 Nov; Tom: "neither the reader or the writer knows or uses PI, only the paper knows PI."): three, not two: the
  reader neither knows nor uses π; the writer at work counts, so holds fractions, using π's name and approximants, never
  its value; only the paper holds π itself, and **the paper is the writer at the limit**, never a writer anyone is
  (refines R798). *Reads and Writes* §9, §1 "Four things".
  R809 (10 Nov; Tom: "pI/2 * 2/PI = 1.   reader * writer = 1.    yet neither reader or writer knows or uses pI."): the 1
  never needed π: reciprocals, x × (1/x) = 1; reader s × (1/s), writer at work (p/q) × (q/p) exactly with any fraction,
  paper π/2 × 2/π; π the one part only the paper holds and the one the equation does not depend on. §9, same passage.
  R811 (10 Nov; Tom: "lets apply this idea to euhlers"): the −1 never needed e or π: the corner w(1) = i, two corners
  i × i = −1; the reader w(s)·w(1/s) = −1; the writer at work exact only at two corner steps (Niven), (1 + iθ/n)ⁿ near,
  never on; the paper e^(iπ) = −1. *Reads and Writes* §9 "What is free, and what π costs"; essay 15 §5.
  R1065 (17 Nov; Tom: "all we ever know is our heat, how the painting was painted or how it got to is operationally
  irrelevant."; "Our writes of the painting our ours not the paintings."; "The painting itself reads it's environment and
  from that read, writes it's own writes."; "Yes. read the writes of another read of another write,"): **a write belongs to
  whoever made it; everything reads and writes.** How the paint arrives (a paint gun, a window) is the blueprint's story,
  not in a read; reads are always current because the painting is continuously painted; each thing reads from its own
  standpoint and writes its own state, so a read reads another's writes, made from its read of another's. Shown in POL;
  for natural processes expected, untested. "Reads" is the geometry of a standpoint, never awareness. *Reads and Writes*
  §1 "Whose writes", D4. R1066 (Tom: "Update the essays and merge"): in essay 1 §2 and essay 22 §10. R1067 (Tom: "Update the demos"): notes on `pool.html` and
  `write.html` and their `demos.html` cards.
  MUT (`plans/mut-plan.md` + `runs/mut/`, 17 Nov; SPN R1068; Tom: "every reader / writer is reading and writing each other
  based on their geometric heat"; "geometric laws collapse infinite complexity into a inevitable single conclusion"; "explore
  this somehow with H V and h v"): exact, predictions first. Two things, readings s_A = (H_B/d)/t_A, s_B = (H_A/d)/t_B, each
  stepping a share of the gap in levels toward its own corner: the endless back-and-forth is one closed form, d* = √(d_A·d_B)
  at equal shares (error |1 − 2α|^n exactly), where s_A·s_B = 1, the pair's corner neither reaches alone; unequal shares a
  weighted geometric mean; N on a line one linear solve; overshoot no collapse; alternating a two-cycle. Run 1's M2 killed
  by my code, run 2's M2b not. Post hoc: the gaps settle, the line walks on (shape fixed, place free). Not in any paper.
  R1069 (Tom: "All of this is classical, it just iteration over the same core ideas to organize them."; "lets iterate
  this in an essay first. i doubt it is so easily handled."): essay 30, `papers/essays/30-reading-each-other.md`, *Reading
  each other* (a corridor dance), an iteration, not a result; checks made while writing (`runs/mut/mut3-checks.py`, not
  committed predictions): strides settle only while shorter than the meeting distance, one round late halves the safe
  share, Cauchy heat leaves the pair wandering as wide as one read. README row ("thirty essays"), `essays.html` card,
  smoke count 30 (not run). Nothing in *Reads and Writes*.
  MRL (`plans/mrl-plan.md` + `runs/mrl/`, 17 Nov; SPN R1070; Tom: "systems interact with each other with reads and
  writes"; "the combinitorial complexity is massive, but there are laws that collapse that complexity."): exact, predictions
  first. Mutual readings s_ij = (H_j/d_ij)/t_i: the product shared, the ratio owned (q = H·t, a write; loops close to 1);
  w(s_A)·w(s_B) = −1 exactly at the pair's corner, where every odd increasing exchange rule rests (a fixed stride on an
  interval). L4 killed by my count: N(N − 1) readings carry 4N − 7 numbers (plane), 5N − 11 (space), positions fixed only
  up to Möbius maps (cross ratios); run 2's L4′ not killed, L4″ killed by my factor. Classical; the sorting ours.
  R1071 (17 Nov; Tom: "Classical gives the tools, not the full explanation of what they mean, or how they combine."):
  **the classical tools are not the explanation**; what they mean in a read or a write and how they combine is the
  series' work. Still no novelty claimed for any result (R925). Essay 30 §12; MRL also in essay 30 §10.
  TLP (`plans/tlp-plan.md` + `runs/tlp/`, 17 Nov; SPN R1072; Tom: "Yes, write the plan and run the test"): three systems
  reading each other's directions, each in its own frame. Plane: the edge turn read from the mutual directions alone
  (−z_ij/z_ji = f_j/f_i), the loop closing to 1, the three angle readings multiplying to −1; ranks 5 (plane), 11 (space).
  Sphere: the loop comes back turned by the excess (area/R², an amount), a mutual exchange stopping with each edge off by
  S/3, a cyclic one turning every frame α·S/3 a round for ever. T5 killed by my code, T5′ not. In essay 30 §11 (R1074).
  MNY (`plans/mny-plan.md` + `runs/mny/`, 17 Nov; SPN R1073; Tom: "proceed with additional tests"): many observers. Edge
  turns split into each observer's own facing (removable by exchange) and loop leftovers (E − N + 1 of them, each its
  excess on a sphere, zero in the plane); a mutual rule settles at the leftovers alone, a one-way ring turns for ever. With
  Cauchy reads a chain's gaps stay Cauchy, half-width γ·Σ_k |row of M^k·B|, 2.7 to 12.6 reads' widths, not one read's as
  for a pair. B1 killed by my median tolerance, B1′ not. In essay 30 §11 (R1074; Tom: "update the essays and merge"); no paper.
  R1075 (17 Nov; Tom: "what does our reading of it say?", of Gauss–Bonnet, then "add it to the essays and merge"): the
  edge turn a read, each frame its observer's write, the loop reads held in order, composed by (s + a)/(1 − sa) with no π
  (HLX), the leftover no observer's and set by a size (the radius) no read gives; the theorem's total over a region the
  dual vantage's. Essay 13 §4 and essay 30 §11; no new claim.
  R1076 (Tom: "add it to the read/write paper."): the same in *Reads and Writes* §8 after "Two boosts joined", with
  TLP and MNY's loops among standpoints; Girard and Bonnet in the references.
  R1077 (Tom: "add 1 and 2 to the papers and essays", of the pool simulator's ideas): one pair of mutual readings gives
  three things (product shared, ratio owned, sum the contact h + v = 1); a contact spends about the binary digits the pair
  started from touching (s/(2r·cos φ), 2^L − 1). *Reads and Writes* §1, §9, physics §10, essays 30 §10 and 21 §9.
  R1078 (Tom: "update the demos"): notes on `pool.html` and `plane-sphere.html`, and their and trick shots' `demos.html` cards.
  R1079 (Tom: "i notice you used trig", "yes, fix it and merge"): the pool text in slopes and shares, s/(2r·√(1 − f²)),
  1/(h + v) − 1 for a full hit, the cos φ form marked the blueprint's; no "60°" or "degree".
  ENG (`plans/eng-plan.md` + `runs/eng/eng.mjs`, 17 Nov; SPN R1080; Tom: "i'm wondering if this helps our read/write
  thesis", "yes"): the pool engine audited by read, write and blueprint: no trig in the physics (0 calls over 60 shots), trig
  only turning the aim into a direction (12–13 a shot) and a recorded cut; contact on shares (or multiplied out); writes
  decide sliding and bouncing; the blueprint the world frame, the tick, the integrator, and (not predicted) the stop over
  all balls and the order simultaneous contacts are written. E1–E4 killed (letter, my bound, two blueprint parts). Not in any paper.
  Run with `node runs/eng/eng.mjs` (playwright from /opt/node22/lib/node_modules).
  Run 2 (`runs/eng/eng2.mjs`, R1081): the stop taken off (bitwise the same game, V1) and contacts resolved together
  (order-free to 10⁻⁹ on 60 of 60, all 15 challenges solved, V3, V4); V2 killed by my floating point and the throw's
  frozen pair. The referee's two jobs come off; the world frame, the shared tick and the integrator stay the blueprint's.
  R1082 (Tom: "add it to the papers and essays"): ENG in *Reads and Writes* §1 "The engine, audited", the physics paper
  §10, essays 30 §10 and 22 §13; no new claim.
  R1083 (Tom: "add it to the papers and essays and merge."): a collision sorted (where and which way read, how much
  written, when the blueprint's) in *Reads and Writes* §1 "A collision, sorted", the physics paper §10, essay 30 §10.
  CNB (`plans/cnb-plan.md` + `runs/cnb/`, 17 Nov; SPN R1084; Tom: "what about shooting a canning ball", then "yes"): a
  cannonball under quadratic drag, predictions first. Vacuum all read (range share 2s/(1 + s²), best at the corner, apex
  seen at slope s/2); air enters only through β = v₀²/(g·L), a ratio of two writes: best slope below the corner (s* ≈
  1 − 0.2100·β small, 0.47 at β = 100), the exchange broken toward the flat shot, a bigger ball nearer the corner. C7
  killed by my set-up (flat maximum), C7′ not. R1085 (Tom: "the cannon ball trajectory is affected by many things";
  "add it to the papers and essays and merge"): a flight written by many things at once, one read unable to sort them;
  in *Reads and Writes* §1 "A flight, many writes", the physics paper §10, essay 30 §10.
  R1086 (Tom: "update the demos"): ENG, the collision sorted and the cannonball's many writes as notes on `pool.html`
  and lines on `demos.html`'s pool and trick-shots cards; visible wording only. R1087 (Tom: "The cannon ball itself does
  not read though.  the person shooting the ball does"): the cannonball reads nothing, it is written on; the reads are the
  shooter's. Never call a flight's path the ball's own write. R1088 (Tom: "non life reads, but probably differently.
  maybe something like the inverse square law."; "yes, key point they read, just differently somehow."): corrects R1087:
  a write needs no read; reading is common, not required; non-living things read too, differently (no look, no aim,
  nothing kept), how open; Claude's candidate (untested) the share of the sky times the source's amount, the inverse
  square's form (exact for a sphere's pull and light). Never say a thing "reads nothing".
  R1089 (Tom: "update and merge"): R1088 in *Reads and Writes* §1 "Whose writes", essays 30 and 22.
  R1091 (18 Nov; Tom: "The apple in your hand, has the geometry of the apple … This is different the geometry of read and
  writes."; "observation geometry is distinct from physical geometry."): **observation geometry (reads and writes, the same
  for every thing) is distinct from physical geometry (a thing's own: the apple's shape, the hole's spacetime)**; a thing's
  own geometry decides only which of it lands where. *Reads and Writes* §2 "Observation geometry and a thing's own
  geometry"; discussion note item 21.
  R1092 (18 Nov; a ChatGPT note, Tom: "yes"): observation geometry belongs to the standpoint, the same for every object
  read from it; independent of the object, not of the observer's own state (a boost); of structure, not content.
  One sentence in *Reads and Writes* §2.
  R1094 (18 Nov; Tom: "There is read geometry and write geometry."): **read geometry (the standpoint's: directions, no
  size, unmoved by scaling) and write geometry (a thing's own shape with a size, its maker's, the observer's strides and
  units included)**; supersedes R1091's "the geometry of reads and writes". *Reads and Writes* §2 "Read geometry and write
  geometry"; essays 1, 3, 7, physics §5.5, `boost-sky.html`. **For new writing: say read geometry and write geometry.**
  GRV (`plans/grv-plan.md` + `runs/grv/grv.py`, 23–24 Nov; Tom: "Proceed"): gravity sorted by direction, exact at 50 digits.
  The pull at a place is a fixed weight over directions times the mass met along each (the column); above a sheet 2πG times
  the Cauchy-weighted average of its density, ripples fading as e^(−kh); a point mass's pull through a plane 2πGM times the
  2D Cauchy of scale d. V3 killed in one clause by my guess (a cube shell's opposite columns); the rest not killed. Classical
  (the Poisson kernel of the half-space); Tom's statements of both days recorded below the runs, each with its limits.
  FCL (`plans/fcl-plan.md` + `runs/fcl/fcl.py`, 24 Nov; SPN R1180; Tom: "there now seems to be two ways to read, with the
  SHV and the DHV."; "if you don't have a facing, you get all facings at once, kind of like the god's eye view."; "explore
  further first", "yes, write the plan and test"): exploration, no ruling (R890, R967, R1173 stand). A place with no facing
  takes in every direction summed: three numbers whatever the scene (one with no frame), nothing inside a shell, moments in
  order from afar, direction unmoved and length an amount; framed takes recover n masses from ⌈4n/3⌉ places, as parallax
  with the amount; unframed 4n and a mirror twin. Exact, nothing killed, classical. Not in any paper.
  Run 2 (Tom: "cauchy is the stage, not the play itself"; "each small win"; "proceed"): on the plane the pull has the
  look's corners (½ within one height across a thumb, x ↔ d²/x; ⅓ in the square; ½ within √3 round the foot); along the
  line through a ball, proportion inside and inverse square outside, greatest at the surface, not the look's exchange.
  C2 killed by my bound, C4 by my code, C4′ not.
  Run 3 (Tom: "proceed"; two masses on each other's stage), nothing killed, all derived beforehand (a sorting): the pulls
  cancel at ρ = √μ (ρ the distances' ratio, μ the masses'), the fixed point of the exchange ρ ↔ μ/ρ (reciprocal pull
  ratios); unmoved by scaling lengths or both masses; the centre of mass at 1/μ, ρ_meet²·ρ_centre = 1; equal pulls on
  Apollonius's sphere, every net pull there aimed at the meeting point; each mass its own Cauchy on the meeting plane,
  equal at the foot only, the totals' difference the same through every plane between.
  Run 4 (the pair in orbit): five balance points for one at rest; the two off the line at a = b = D for every mass
  ratio (the corner back at 1); between the masses the exponent ½ becomes ⅓ ((m/3)^(1/3)); unmoved by scaling when
  the rate follows the masses. M1 killed by my search at m = 10⁻⁶; run 4b found all five there and was killed at 10⁻⁹ by my code (a pole counted, no start settling).
  Run 5 (Tom: "proceed with 2"; light past a point mass, thin lens, in Einstein radii), nothing killed: two images with
  u₊u₋ = −1, the Einstein ring the exchange's fixed circle, half of all images inside it for every sky; along a line
  through the mass images Cauchy(z) come from sources Cauchy(z − 1/z) (centred: scale γ + 1/γ, least at the ring), and
  Cauchy sources are seen as two Cauchys at z₁ and −1/z₁, z₁ + z₂ = w; over the whole screen the family breaks (density
  zero on the ring, 0.144 from any centred 2D Cauchy). The ring is the play's corner, an amount. Classical.
  Run 6 (Tom: "proceed"; what a facing adds to a pull), nothing killed: a faced take F(n) keeps what arrives from in
  front, along the facing; opposite facings subtract (F(n) − F(−n) = n·g) where a look's add; the faceless take is
  6·⟨n·F(n)⟩ over all facings, six enough, the facings without their directions only an amount (the sky's total over 4);
  inside a shell every facing equals its opposite, each far from nothing; an even sky's faced take on the flat screen
  has share r²/(1 + r²), half at one thumb, r ↔ 1/r complementing (ISX's disc). A definition made for the run.
  Run 7 (R1181; Tom: "merge, then 2 and 3"; the sheet by facings), nothing killed: a flat sheet leans, √(1 + r²) per unit
  of direction at slope r, and the facing's cosine cancels it exactly, so its straight-down take is even per direction
  and its weight on the sheet the look's law (half at √3), not run 6's; thinned by 1/√(1 + r²) it is an even sky with
  run 6's law; a sideways facing has no limit (2σ·ln 10 a tenfold), opposite takes equal.
  Run 8 (R1182; Tom: "merge, 1, 2, 3"; bodies with size, a lens of two masses), nothing killed, all worked out beforehand:
  outside both balls the meeting point stays at ρ = √μ, and each ball gains a balance point near its centre
  (s ≈ M₁R₂³/(M₂D²), the exchange failing inside by (R/s)³); the meeting point never enters a ball, it meets the inner
  point a third of the way between the centres at M₂/M₁ = (27/4)(R₂/D)³ and both go (three or one, never two); two lens
  masses on a line keep the Cauchy along it (sources Cauchy(z − Σ εᵢ/(z − aᵢ)), three images three Cauchys, points
  adding to w + a + b). `look-pull.html` the thread's demo.
  SEP (`plans/sep-plan.md` + `runs/sep/`, 27 Nov; SPN R1274; Tom: "To tease out the payload, you might need to separate
  multiple overlapping cauchies.", "Yes"): separating overlapping Cauchys, predictions first. Prony exact; in draws the
  difficulty set by the hyperbolic distance alone (Möbius equivariance, McCullagh 1996; bounds equal across width ratios to
  10⁻²⁸); a spectrum with additive noise breaks it by 20–29%; the total amount always kept. Run 1's S3 killed by my
  tolerance, S4 by its letter; run 2 not. Run 3 (R1275, `runs/sep/sep3.py`, BMRB bmse000297 ethanol ¹H, not committed):
  Lorentzian fits give J, the CH₂/CH₃ total (1.2%) and the multiplet shares (within 6%); the matrix pencil as built fails
  (killed by my method). In *Reads and Writes* §7 and essay 33 §16 (R1275).
  SEP run 4 (`runs/sep/sep4.py`, post hoc `sep4-posthoc.py`; SPN R1279; Tom: "1"): which noise keeps the difficulty to the hyperbolic distance alone: counted noise exactly (draws binned); even-frequency channels 20–29% off; channels even in the turn about i keep its turns exactly and nearby pairs to 0.6–4% (T4 killed by my bound), T2 by its letter. Not in any paper.
  BNT run 2 (`runs/bnt/weihs.py <unzipped dir> run`, 28 Nov; SPN R1292; Tom: "1 2 3"): Weihs's raw time tags (Zenodo
  7185335, not committed; sha256s in the plan): binomial scatter, no heavy tail (Q4, Q5 not killed); the bias scan's
  shape test not made (flat-topped, offset, the settings half a period apart: Q1–Q3 killed by my set-up).
  BNT (`plans/bnt-plan.md` + `runs/bnt/bnt.py`, 28 Nov; SPN R1291; Tom: "Merge, then run the test that can fail"): Weihs
  1998's CHSH counts (Gill, arXiv:2209.00702, App. E). The draft's linear (Cauchy) share killed at 30 σ (S = 2.728
  ± 0.024); Born's half-slope share reaches it. P1 (one visibility) and P3 (coincidence marginals, the detection
  loophole) killed by my set-up; P4 untested. Post hoc Munich 2022: S = 2.58, marginals setting-free.
  R1290 (28 Nov; Tom: "Re-read it against the new framing", of the archived Born draft): `plans/born-reread.md`, Claude's
  reading, nothing run: the click a write, the frequency a count, Born's weight the read's share 1/(1 + |ζ|²) (rational,
  no π), the Cauchy the heat over the hemisphere and not Born's; the ray the read, normalisation the one-length circle,
  the Bloch sphere whole the DHV; no derivation claimed, Born's rule the bridge (R286). No paper changed.
  R1289 (28 Nov; Tom: "It's theb same for circles, if you know where the circle cycles, you know it's N items.", then
  "Yes, add it and merge"): **a cycle is a known count**: returning to the start needs the round's count (mod N, or the
  turn's total held whole), a snapshot; a read closes nothing; the button rings wrap only because they know n. *Reads and
  Writes* §6 "A circle that cycles is N known"; essay 8 §1.
  R1288 (28 Nov; Tom: "Knowing N means that it is static not growing or decreasing.", then "Yes, add it and merge"): **a
  known N is a snapshot; indexing by it holds the list static**, stale once it grows or shrinks; the sweep's H·s has no
  length in it, so a growing list moves no place reached. *Reads and Writes* §6 "Knowing N is holding the list still".
  R1287 (28 Nov; Tom: "The best support for the shv is the dial in caladar folder.   When you do not know N you are forced
  to sweep, not browse indexed data.", then "Yes"): **without N there is no index, only a sweep, and the sweep is
  enough**: the calendar dial's thumb mode (no count, no end) pushes from home at a rate, reaches any record in time
  logarithmic in its distance, and holds the same 2K + 1 edges and heat at every place whatever N; its count mode, the
  length handed in, is the writer's indexing. *Reads and Writes* §6 "Without N, a sweep; with N, an index".
  R1286 (28 Nov; Tom: "Cauchy asks us to pick a point and the heat map builds out from there … A discrete object has heat
  map as well, but we can't pick a point on it, so it has no vantage"; "Agreed, dhv is not actually physically possible.
  It's a synthesis.   So the read heat map and the write heat map are the same but decided derived differently"): **the
  read's heat is SHV by definition; a write's heat has no point picked and no vantage, yet is not the DHV (a synthesis,
  not physically possible); the two are the same heat map, derived differently.** Then (Tom: "But the read is not for a
  specific objective, but for their complete visual horizon"): **a read is not of a thing**: one heat over the whole
  hemisphere in front, the same however many things are in view, each landing as paint with its own heat and no vantage;
  the point picked is where the look falls. Generalizes R1240 to any write.
  *Reads and Writes* §7 "A write's heat, from no point picked". **For new writing: never call a thing's own heat the DHV.**
  R1285 (27 Nov; Tom: "Yes, close SEP and do the sweep"): SEP closed (`plans/sep-plan.md`, its counted case exact and
  untested on data; transmission Mössbauer the even-channel case). The R1174–R1179 and R1240 wording carried through the
  essays, the physics paper, the index pages and 22 demos (visible wording only): amounts, not writes; a count gives.
  R1282 (27 Nov; Tom: "1 2 4"): *Reads and Writes* §1 "Where restating from one standpoint simplifies, and where it
  stops", a table of thirteen classical results (each its DHV form, its one-standpoint form, where it stops) and the rows
  where nothing reduces; §7's SEP passages condensed into one; `simplify.html` the table's demo. No new claim.
  R1281 (27 Nov; Tom: "Not new, but clarifying.  Classical is dhv,"; "The how is that the math simplifies, it often does
  when replacing dhv with shv"): the SEP results classical, the DHV's statement; from one standpoint the split's bound
  one distance (cosh d rational), what does not reduce the number line's chart. *Reads and Writes* §7. Clarifying, not new.
  R1280 (27 Nov; Tom: "1 2 3 4"): SEP run 4 in *Reads and Writes* §7 and essay 33 §16; SEP runs 5–6 (`runs/sep/sep5.py`,
  `sep6.py`, PbSO₄'s Cu Kα round-robin pattern, raw counts, not committed): the doublet's share comes back (0.474) with
  the spacing and one width held, failing below d ≈ 1.4; the counting bound killed by the lines' shape (not Lorentzians);
  run 4's claim untested on data. `separate.html` and its `demos.html` card.
  R1277 (27 Nov; Tom: "add it to the papers and merge"): SEP sorted by reads and writes in *Reads and Writes* §7 and essay 33 §16: place and width the standpoint (J a read), the area paint (2 : 3 a count, the payload's), noise an amount breaking the invariance, the total kept, a measured line a chain of reads (natural + the magnet's) so one pole a line fails, the spectrometer's filter a write read as a record. Claude's reading, not ruled.
  FCL run 13 (`runs/fcl/fcl13.py`, 28 Nov; SPN R1296; Tom: "Merge than 1 2 3"): the depth rule on a measured gravity gradient
  (Stray et al. 2022's Birmingham tunnel, Source Data Fig. 3, not committed): a sensor pair's zero crossings at ±√(D₁D₂);
  the independent depth from the authors' site model (`Physics_tunnel_model.nb`, read by byte ranges from their 6 GB zip,
  its offsets shifted 191,173,323 bytes). The line fits (1.8/dof); run 13 reported D₁ 2.64 (J1′ killed), but that was the mirror solution D₁ < 0 taken as |D₁| (my
  code; the model is unchanged under D₁ ↦ −D₁ − b): held positive D₁ = 1.64 ± 0.39 m against 2.0, J1′ not killed (SPN R1297). Run 14
  (`runs/fcl/fcl14.py`): the tunnel alone reads 2.11 m (a box reads nearly as a line), the authors' site model 1.82 m (the walls
  and ground 14% shallower), the data within half an error of the model. Hold a fitted depth's sign, not its absolute value.
  ACS (`plans/acs-plan.md` + `runs/acs/`, 29 Nov; SPN R1308; Tom: "1 2"): ACT on evenly spaced stations: the row over the
  smear x/sin x (x = π·stations per mass), parting at 0.61 (0.603 predicted), resonating at one station per mass; E1, E3
  killed where the smear's two ends cancel, E2 by my code. Dampney's window: ripple 1/sinh(2πu), condition cosh(πu), one
  exponential; his lower bound not discreteness's. ACT's citation trace: nothing closed-form found; Oliveira et al. 2026 unread.
  Run 3 (R1309; Tom: "1 2"): the law end by end, x/sin x·(1 + i(r′/r)(s/2)(cot x − 1/x)), nothing killed; the whole
  segment fails only where its ends cancel. ACS in *Reads and Writes* §7, the physics paper §6.4, essay 33 §16–§17.
  R1310 (Tom: "Add it to the papers and merge"): the fine-read runs' lessons together in the same three places; no new claim.
  DEN (`plans/den-plan.md` + `runs/den/den.py <MOESM4 xlsx>`, 29 Nov; SPN R1311; Tom: "Density is of great interest to me"):
  Stray's measured gradient's height read as the missing mass per metre, λ = A/(2G): data −3,778 ± 1,434 kg/m against the
  plans' −7,454 (M2 killed), the authors' site model read the same way −4,377 (M3 not killed); neighbours move the depth
  read 14%, the mass read 46%. The density only with the plans' area carried in. M5 killed by its letter. R1312 (Tom: "Add it to the papers and merge"): in *Reads and Writes*
  §7, the physics paper §6.4 and essay 33 §16–§17 (thirty-four runs, twenty killed).
  R1313 (Tom: "Read geometry reads write geometry."; "Read geometry is the same as write geometry but it has a face."):
  **write geometry is complete with no one reading it; read geometry is the same geometry with a face, and reads it.**
  Gravity told in three layers: write geometry alone, read geometry reading it, the observer's bookkeeping (the unusual
  layer, DEN's 49%). Narrows R1128 to one direction; refines R1041, R1234. *Reads and Writes* §7 "Three layers, gravity
  first". **For new writing on gravity: start with write geometry alone, add the read, then the bookkeeping.**
  R1314 (Tom: "Dhv is a synthesis of shv reads, nothing to do with write geometry."; "the write geometries play is the
  ubiverse itself. The read geometries play is the write geometry."): two stages, two plays; the DHV after reads, from
  reads, write geometry before them. *Reads and Writes* §7 "Two stages, two plays". **Never call write geometry the DHV.**
  R1315 (Tom: "Here is the most important point.", of DEN, then "Yes"): **a curve's width reads where, unmoved by the
  neighbours; its height reads how much, of everything in view**; a mass read from a curve is the whole site's until the
  other bodies are taken out, naming it one body's bookkeeping. *Reads and Writes* §7, physics §6.4, essay 33 §16.
  R1316 (Tom: "a read has a face. The natural world records it's reads as writes. … writes are faceless, but writes
  organize into shv reads, which creates more writes."): **a read has a face; the world records reads as writes, which
  have lost the face; writes organize into SHV reads, which create more writes.** *Reads and Writes* §7 "A face, and the
  record"; physics §6.4; essay 33 §19.
  R1317 (Tom: "There are no writes if there was first not a read. Reads write."; "You can't write, without first having
  read."): **no write without a read first; every write a read recorded.** Reverses R1088; R1313/R1314 read as "no later
  reader needed"; R1128's two-way cycle back; the first term open. *Reads and Writes* §1, §7; essays 30, 33; physics §6.4.
  **Never say a write needs no read.**
  RWC (`plans/rwc-plan.md` + `runs/rwc/`, 29 Nov; SPN R1318; Tom: "I think gravity is just this read write read write at
  the limit.", "let's see if we can make this read write cycle rigorous not intuition."): gravity as read (a kick, the pull
  from the others' writes) and write (a drift) cycled, Newton the limit. Classical (symplectic splitting). Every finite cycle
  keeps momentum and angular momentum exactly; energy's band and the precession per orbit in h²; an oscillator's cycle a
  rational turn cos φ = 1 − (ωh)²/2; read-then-write and write-then-read conjugate (no first term seen inside); scale test
  passed. Run 1 C1 killed by my reasoning (whole periods), C3–C5 by my code; run 2 C1′ by its bound, C3′ by my sign. A pull
  is a read, not a look (R1183 narrowed). *Reads and Writes* §7, physics §6.4, essay 33 §19.
  R1319 (30 Nov; Tom: "Reading neads to read some thing, it needs to be focused."; "Now that write is written, it can be
  read along with all the other read's writes."): **a read is focused, a write records it and joins the faceless pool,
  the next read focuses within the pool**; a body's read focused on its place, reading the pool there. R1320 (Tom: "it
  might be engine of reality. Just a hypothesis.", "add to the papers as the central hypothesis"): **the read–write
  cycle is *Reads and Writes*' central hypothesis**, stated before its abstract with what stands behind it, its one handle
  (a bound on a tick) and its precedents compared (Whitehead the nearest). **Call it the central hypothesis, never a
  result; claim no new physics.**
  R1321 (Tom: "Update the essays and demos"): R1315–R1320 in essays 1 §2, 4 §13 and 22 §10, notes on `pool.html`,
  `write.html`, `look-pull.html` and their `demos.html` cards; no new claim.
  R1322 (Tom: "Is the write Omega and the read 1/omega", "Yes, add your clarification"): **both ends, Ω and 1/Ω, are the
  read's (a face); the write is the faceless 1 they leave together** (R1033, R1039, R1042). *Reads and Writes* §9 "Which is
  the read and which the write". **Never assign Ω to the write and 1/Ω to the read.**
  R1323 (Tom: "The trace and the pivot are the read to the writes thumb.", "Yes and merge"): **the trace and the pivot are
  the read of the write's thumb**: the thumb the bar, a write, the faceless 1; read, two faced ends, Ω × 1/Ω = 1 the read
  handing back the write. The thumb is never Ω. *Reads and Writes* §9.
  R1324 (Tom: "So the picked and taken point have very different roles"; "The legs … set range of all possible v and h
  relations for a single facing … sphere and circle are created with additional facings.", "Yes, add it and merge"): **the
  taken point the pivot (a new one parallax), the picked the trace (sets the thumb; a new one recentres); the legs set one
  facing's range, more facings close the shape, the number of legs the dimension.** *Reads and Writes* §9.
  R1325 (Tom: "h+v=1 is used for collision detection.   Very similar to the h² + v² = 1", "Yes, add it and merge"): **the
  contact's sum (collinear parts, two readers' readings) and the circle's squares (perpendicular legs, one read's shares)
  are one "fill the 1"**, agreeing at the ends, parting at the corner; the sum a sum in every dimension, no square root.
  *Reads and Writes* §1 "The sum for contact, the squares for the circle".
  R1326 (Tom: "Does 3d collision require a third leg", "Yes, add it and merge"): **whether two balls touch, one sum on one
  line in any dimension, no leg; where the contact points and what crosses it, a leg a dimension.** *Reads and Writes* §1.
  R1327 (Tom: "Update the essays and demos"): R1322–R1326 in essays 26 §7 and 30 §10, notes on `two-points.html` and
  `pool.html` and their `demos.html` cards; no new claim.
  R1328 (Tom: "Same thumb new trace", "Yes, add it and merge"): **a second value is connected by the same thumb and a new
  trace (pivot shared, the new trace from where the last ended); traces counted, never thumbs**; stopped partway s ⊕ a,
  the read's; run to the horizon the facings' join, the DHV's; a pivot moved is a step, a count of thumbs. *Reads and
  Writes* §9.
  R1329 (Tom: "If the trace does not complete, than it it is a pertibation", "Yes, add it and merge"): **a trace short in
  length (its reach not the one thumb) is a perturbation, the shape, write geometry, no direction moved; short in
  direction it is only a partial sweep; facings not closing are holonomy.** *Reads and Writes* §9.
  R1330 (Tom: "Update the essays and demos"): R1328–R1329 in essay 26 §7, notes on `two-points.html` and `levels.html`
  and their `demos.html` cards; no new claim.
  R1331 (Tom: "a pertibation requires a new pivot and  a new thumb", "Yes, add it and merge"): **refines R1329: the pivot
  cannot read a trace's shortfall; a perturbation is read from a new pivot, its reach a new thumb; one pivot describes
  what is star-shaped from it, in directions; folds need more pivots and a write.** *Reads and Writes* §9.
  R1332 (Tom: "A unit circle only needs only one thumb"; "Beyond one facing is a synthesis, a read does not synthesize.";
  "Some thing else is doing the synthesis, memory, or writes or some organizer."; "A geometric law is a synthesis"; "Yes,
  add it and merge"): **the round costs one thumb; past one facing is a synthesis, never a read's; it is held by memory,
  writes (paper, an equation) or an organizer; a geometric law is a synthesis across reads.** *Reads and Writes* §9 "One
  thumb, one facing, and who synthesizes". **For new writing: never say a read synthesizes or holds a law.**
  R1333 (Tom: "Update the essays and demos"): R1331–R1332 in essays 26 §7, 2 §9 and 1, notes on `two-points.html`,
  `levels.html`, `one-read.html` and two `demos.html` cards; no new claim.
  R1334 (Tom: "Depends on who the synthesizer is. If the synthsizer is a peice of paper, it's continuous, if it's some kind
  of read write cycle, it's discrete.", "Yes, add it and merge"): **continuous or discrete depends on who synthesizes the
  whole**: the paper at the limit continuous (a count completed), a read–write cycle discrete in its writes and continuous
  in its reads; no read decides it (CDW). A reading, never a claim about the world. *Reads and Writes* §9.
  R1335 (Tom: "Update the essays and demos"): R1334 in essays 26 §7 and 1, a note on `two-points.html` and its
  `demos.html` card; no new claim.
  R1336 (Tom: "Update the physics paper"): R1325, R1326, R1331, R1332, R1334 in *Reads and Writes in Physics* §1.1
  (a law a synthesis; continuous or discrete by who holds the whole) and §10 (contact's sum, no third leg, the face one
  standpoint cannot read); no new claim.
  R1337 (Tom: "Update the demos with the physics changes"): R1336's §10 in the "In physics" notes of `pool.html`,
  `moon.html`, `from-home.html` and their `demos.html` cards; visible wording only.
  R1338 (Tom: "An organizer is the thing that synthesize reads.", "Yes, add it and merge"): **an organizer is whatever
  synthesizes reads** (memory, a page, an equation; the DHV and a law its products); it keeps what it joins, so it writes;
  a read is never one; not awareness, not a pull. *Reads and Writes* §9. **For new writing: say an organizer synthesizes.**
  R1339 (Tom: "Update the essays and demos"): R1338 in essays 26 §7 and 1, a note on `two-points.html` and its
  `demos.html` card; no new claim.
  R1340 (Tom: "Update the physics paper"): R1338 in *Reads and Writes in Physics* §1.1 and its revision line; no new claim.
  R1341 (Tom: "Update the demos with the physics changes"): R1340's §1.1 in `one-read.html`'s "In physics" note and
  its `demos.html` card; visible wording only.
  R1342 (30 Nov; Tom: "R1331 and essay 36", the essay numbered 35, the next free): PTB (`plans/ptb-plan.md` +
  `runs/ptb/ptb.py`, exact at 50 digits, predictions first) tests R1331: one pivot's pairs the same for every star-shaped
  perturbation (3·10⁻⁵¹), the reaches carrying it; a second pivot's crossing places every point and mode in the baseline,
  the new thumb, H₁ entering nothing; aliasing past K/2; a U octagon seen at most 70% from one pivot, whole from two,
  placed whole only from four, its visual hull the convex hull (16.006 against 13). Run 1's Q1(c) killed by my code
  (atan2's cut), run 2 not. In *Reads and Writes* §9 after R1331. Essay 35,
  `papers/essays/35-the-needle-and-the-pencil.md`, *The needle and the pencil* (a pair of compasses): R1322–R1341 and
  PTB as one essay; README row ("thirty-five essays"), `essays.html` card, smoke count 35 (not run).
  R1343 (30 Nov; Tom: "Is gravity a synthesis", "The basline might me cauchy actually", "The fact that can cauchy is so
  easily derive from basic geometry persuades me of its fundamental importance, even gravity uses it.", "Yes, add it and
  merge"): **the Cauchy is the stage, from one length turned; anything even over directions from a point lays it where
  met, a pull included, so R1240's "different reasons" are one reason (evenness from a point), two plays.** The pull
  itself is not a synthesis (a read at its place, a faceless sum); a law of gravity is, held by an organizer. Not ruled:
  gravity as the ultimate synthesizer or the writes' baseline. *Reads and Writes* §7. **Say "gravity's take, laid on a
  plane, has the stage's form", never that gravity "uses" the Cauchy; ease of derivation persuades, it is not evidence.**
  R1344 (30 Nov; Tom: "Maybe the inverse square law is the base line.", "So cauchy then inverse square law then gravity",
  "Yes, add it and merge"): ISD (`plans/isd-plan.md` + `runs/isd/isd.py`, exact, nothing killed): uniform directions from
  a point land on a flat surface as the D-dimensional Cauchy (D = 2–5), height c_D/(2d^(D−1)), an inverse square only at
  D = 3. The corner per thumb is at 1 in every D, the radial median d only in the plane, and the Lambert share's
  exchange and half only at D = 3. **Cauchy, then the inverse square (the stage's height in space), then gravity (the
  inverse square carrying mass, a premise, CLM), each adding one thing; an order of need, not of time or cause; light
  beside gravity at the third step.** *Reads and Writes* §7. No new physics.
  R1345 (30 Nov; Tom: "A write has no face, so it reads in all directions.", "Yes, add both and merge"): **a write reads
  in all directions at its place, a faceless sum (not a synthesis, not the DHV)**; it keeps the inverse square (plain
  solid angle, (1 − cos α)/2 ~ (a/d)²/4) and loses the corner (the exchange and the half at s = 1 need a face's cosine);
  the falloff every read's, the corner a face's. *Reads and Writes* §7.
  R1346 (30 Nov; Tom: "Let's avoid statements about the organizer.    A sweep is synthesized into  larger shapes and that
  can done in various was.", "Yes, add both and merge"): **a sweep is synthesized into larger shapes in various ways, each
  adding one thing and reaching only some shapes** (facings joined, a new trace, a new pivot, more pivots, silhouettes, a
  count of steps). *Reads and Writes* §9. **For new writing: name the way of synthesis, make no statement about what does
  the synthesizing** (narrows R1338's rule).
  R1347 (30 Nov; Tom: "Update the essays and demos"): R1343–R1346 in essays 35 (§8 "Ways of synthesis"), 26 §7, 1, 33
  §18–§19 and 4 §13, README and `essays.html` cards 33 and 35, notes on `two-points.html`, `one-read.html`,
  `look-pull.html`, `thin.html` and their `demos.html` cards; no "organizer" left in essays or demos; no new claim.
  R1348 (30 Nov; Tom: "Is it among the set of possible ways it could be done?", of the read–write cycle, "Yes, add it and
  merge"): **the read–write cycle is among the ways of synthesis (it adds keeping); the ways adding a step, a place, an
  edge or a count are its forms; it closes a shape only as a limit (RWC), the round with its total exact only on paper
  at the limit.** No statement about what takes it; the world's taking it the central hypothesis. *Reads and Writes* §9.
  R1349 (30 Nov; Tom: "Update the essays and demos"): R1348 in essays 35 §8, 26 §7, 1, 33 §19, README and `essays.html`
  card 35, notes on `two-points.html`, `look-pull.html` and the two-points card; no new claim.
  R1350 (30 Nov; Tom: "Update the physics paper"): R1343–R1348 in *Reads and Writes in Physics* §1.1, §6.1, §6.4 and its
  head; the organizer replaced by the ways of synthesis; no new claim.
  R1351 (30 Nov; Tom: "The cycle is the synthesizer it stiches together the writes", "Yes, add it and merge"): **a
  heartbeat is several discrete writes, each with its own function; the cycle is the synthesizer, stitching them into one
  beat**, each set off by reading the one before; it keeps the order and never closes exactly (the variability between
  beats). *Reads and Writes* §9 after R1348. **Narrows R1346: say "the cycle synthesizes" (the way itself); never name an
  organizer beyond the way.**
  R1352 (1 Dec; Tom: "The read is what drives the heat rate, running vs sleeping,", "Yes, add it and merge"): **what
  drives the rate is the read**: the writes and the cycle the same running or asleep, the read setting the slope of the
  node's continuous climb to a fixed threshold; a faster read shortens diastole far more than systole (order kept, shares
  not); beats a minute bookkeeping. *Reads and Writes* §9, in R1351's passage.
  R1353 (1 Dec; Tom: "The heart beat cycle reads than writes repeatedly.  The synthesis is the complete cycle.", "Yes,
  add it and merge"): **the beat alternates read and write; the synthesis is the complete cycle**, nothing stitching from
  outside; it completes because its last write (the reset) is the return, exact in order, never in amounts; finite,
  unlike Euler's alternation (R901), and holding no count, unlike R1289's circle. Refines R1351. **For new writing: say
  the synthesis is the complete cycle; name no organizer beyond it.**
  R1354 (1 Dec; Tom: "Point is read gathers information, the write does something with that information.  Something
  needs to organize that.", "Add and merge"): **a read gathers, a write acts, and the organizer is itself a lasting
  write** (in the heart the conduction system, tissue read along every beat; R1316); within the cycle, not outside it
  (R1353), never an agent. *Reads and Writes* §9, the heart's passage. **Narrows R1346: name the organizer only as a
  lasting write within the cycle, never as an agent or anything outside the reads and writes.**
  R1355 (1 Dec; Tom: "Remove the heart rate example.", "It's not a clean cauchy based example"): not a clean
  Cauchy-based example, so the heart passages taken out of *Reads and Writes* §9; the
  essays and demos never carried them. R1351–R1354 above are the record only: nothing of them is in any paper, and
  R1346's rule stands as before (name the way of synthesis, nothing about what synthesizes). **Do not use the heart as
  an example; take examples that are cleanly Cauchy-based.**
  RLY (`plans/rly-plan.md` + `runs/rly/`, 1 Dec; SPN R1356; Tom: "Yes", to a clean Cauchy-based example of the
  read–write cycle): SUM's relay read as R1348's cycle (a round reads by a turn from height γ_k, writes a faceless
  landing). Run 1's Q1–Q3 killed by my quadrature and tolerances; run 2 nothing killed: n rounds one read from Σz to
  10⁻⁴¹; the final landing keeps only the sums (order lost), kept writes give each round back; a turn between rounds keeps
  the family, a Gaussian round breaks it; never closes, (2/π)·atan(1/n). Classical. R1357 (Tom: "add it and merge"):
  in *Reads and Writes* §9, the worked example under "The read–write cycle among the ways", where the heart was.
  TPS (`plans/tps-plan.md` + `runs/tps/`, 1 Dec; SPN R1378; Tom: "yes and proceed"): TPG's rules spun into surfaces. Run 1
  stopped by my code (a cosine below zero), run 2 nothing killed: sphere, spheroids, hyperboloid cap and the lemniscate's
  surface elementary, the other Cassini surfaces not; in space the read/write line does not sort areas, the degree under
  the root decides. R1379 (Tom: "add it and merge"): in *Reads and Writes* §9 after TPG.
  TPG (`plans/tpg-plan.md` + `runs/tpg/tpg.py`, 1 Dec; SPN R1376; Tom: "yes and proceed"): two pivots, four rules on r₁, r₂,
  exact, nothing killed: the ratio (unmoved by scaling) Apollonius's circle, length 2π·radius; the sum, the difference and
  the product (moved by it) elliptic lengths, the lemniscate's Γ(¼)²/√π; only the read's rule keeps the length element
  genus 0. The curves' own genus (ellipse, lemniscate rational) and the areas (πab, 2) do not follow the line. R1377 (Tom:
  "add it and merge"): in *Reads and Writes* §9 after "What one read holds".
  RLL (`plans/rll-plan.md`, 2 Dec; SPN R1410; Tom: "Merge, then yes"): rolling contact as a chain of pivots, planned:
  stage 1 exact (the hull's corners the pivots, the turns its pairs, the travel the write), stage 2 measured data, not
  yet found. Stage 1 run (R1411): the roll reads the hull's corners in order (99 of 100, Koch my hull code), turns
  its pairs, travel its links' lengths, no silent case; R1 run 1a killed by my code, R2's star-tip clause by my guess.
  Stage 2 not run. In *Reads and Writes* §9 "A shape rolling" since R1412 (the ground selects the next pivot, for a
  roll only).
  R1413 (2 Dec; Tom: "Yes, the pivot is where your standing, your tracing with the same pivot"): **sweeping a room is
  tracing with the same pivot**, each focus a new trace (R1328) and a new zero (R327), an irregular open path that need
  not close; never call a focus from one standpoint a new pivot (a new pivot is a step). *Reads and Writes* §9 "A room
  swept from one place" (Claude's readings: turns, no lengths; no closure, so no check on a misread; in space a roll).
  R1414 (2 Dec; Tom: "Parallax is the change of the pivot", "Add it"): **a new trace is a sweep, a new pivot is
  parallax**; closing the same passage.
  R1415 (2 Dec; Tom: "Update the essays and demos"): R1409–R1414 in essays 35 §8 and 26 §7, README row 35 and its
  `essays.html` card, notes on `two-points.html` and `parallax.html` and their `demos.html` cards; no new claim.
  R1416 (Tom: "Merge, then update the physics paper, then merge"): R1409–R1414 in *Reads and Writes in Physics* §1.1, §7.1
  and its head; no new claim.
  R1417 (Tom: "Update the demos with the physics changes"): R1416 in the "In physics" notes of `two-points.html`,
  `parallax.html`, `head-turn.html` and their `demos.html` cards; visible wording only.
  R1418 (2 Dec; a Gemini review pasted, Tom: "1 2 3 4"): **a pull is a faceless read, not a look** (D2's read is the
  look; "a pull is not a read" now "not a look"); withdrawn wording out of the body (R1235's DHV take, the organizer);
  five cross-references fixed; **the run-by-run record of *Reads and Writes* is kept apart in
  `papers/reads-and-writes-runs.md`** (§7's gravity record, §9's CHN runs and completion runs, moved word for word).
  **For new writing: a run's record goes into the runs file, its account into the paper; take withdrawn wording out of
  the paper's body rather than patching it in the next paragraph; say "not a look" of a pull.**
  R1419 (Tom: "Update the essays and demos"): R1418 in essays 33 and 35, `gravity-ring.html`, `look-pull.html`,
  `one-read.html` and a `demos.html` card; visible wording only.
  R1446 (4 Dec; Tom: "Two different masses fall at the same rate"; "Classical does not separate the stage from the play.";
  "If gravity also has this characteristic, that is strong support for the claim that cauchy is the stage.", "Yes"): **a
  pull has three roles, the stage (weight per direction, the place's), the play (mass along each direction) and the
  occupant (in neither: equal fall)**; fused, the number is right and its meaning hidden; support in R1229's sense, not
  discriminating, equal fall a premise. *Reads and Writes* §7 "Two apples", essay 38 §4. **For new writing: name which
  role a part of a pull plays; never treat equal fall as derived by the framing.**
  PTA (`plans/pta-plan.md`, 4 Dec; SPN R1447; Tom: "The pool engine may be our best original evidence for the thesis.",
  "Yes"): ENG's sorting put blind to pooltool 0.6.0 (sha256 in the plan, not committed), predictions A1–A6 first. Run 1
  (`runs/pta/pta.py asis|dimless|all`, a venv with pooltool and Panda3D 1.10.16): A1 killed in its letter (an angle
  prefilter, a share test in content), A2–A4 not killed, A6 killed (19 of 20 scaled shots part); with Alciatore's c,
  `u_sp_proportionality` and the 10⁻⁶ m contact spacer scaled, all 20 bitwise the same game. Not in any paper.
  PEX (`plans/pex-plan.md` + `runs/pex/pex.mjs scale|han|squirt|roll|jaws|solve`, 4 Dec; SPN R1449; Tom: "expland the pool
  engine … integrate … the tower"): `play-trick.html` rewritten with one top (R, G; `setTop`, `RATIO`), every amount a
  ratio of its unit, and four new pieces of physics: Han's cushion (`han`, shares, no angle), squirt (a slope), the cloth's
  slope (`?slope=`), pockets with jaws (`RAILS`, `NOSES`, `HOLES`). 35 shots bitwise the same at four times the top (X1);
  Han equal to pooltool's to 10⁻¹⁵ (X2); X1b, X4's letter, X5 (c) killed; four reference shots re-found, the throw's set-up
  at 13°. **The engine must keep one top: a new constant is a ratio of its unit (`RATIO`), never an amount; check with
  `__trick.scaleTest(4, __trick.refShots())`.**
  LCK (`plans/lck-plan.md` + `runs/lck/lck.mjs`, 5 Dec; SPN R1472; Tom: "Yes"): the event engine with no table-wide clock,
  predictions first. A clock a ball, an event committed when nothing in reach (one bound on speed from the strike's energy) is
  earlier, in random order: the same pots as the global least root on 33 of 33 shots, nearer it than a 2⁻⁵⁰ turn of the aim
  (L1), bit for bit at four times the top (L5); without the reach check 20 of 21 breaks end overlapped (L3). L2 killed on one
  shot (break6, a chattering pair; cause not found), L4 killed (0.93 of the balls in reach: the shared bound is the whole
  table). Runs 1 and 1b stopped by my code. Not in any paper. Run with `node runs/lck/lck.mjs` (about 15 minutes).
  Run 2 (R1473; Tom: "Proceed"): break6's cause traced (`lck-b6trace.mjs`): contacts at one instant in a touching cluster
  committed apart. Events at one instant joined through touching balls (`group`), and a local reach (`both`: exact paths to
  each ball's next event, V from the current energy, the disturbance flooded through balls it can meet): 33 of 33 bit for bit
  over five orders, the same pots, ×4 bit for bit, no violation; nothing killed. Post hoc (`lck2-share.mjs`) only 1.7% of
  commits have any ball with an earlier event: run 1's 0.93 counted balls the rule never consults (L4's kill partly my
  measure), and a pool table has almost nothing to run out of order. `node runs/lck/lck.mjs group|both`.
  Run 3 (R1475; Tom: "What's next for events.  Is it helping or thesis?", "Yes"): the table's energy replaced by a constant cap
  (2·v₆₀, carried in like light's speed): 33 of 33 bit for bit (M1), and on six crowd pool breaks the cap's game equals the
  energy's to the last digit; but the crowd parts from the global engine on 2 of 6 (pots) and between orders on 2 of 6 (M2
  killed), under either bound: one contact moved 5·10⁻⁸ in time, likely a near graze amplifying the per-ball clocks' order of
  arithmetic (untested). M3 killed (3.6% out of order), M4 not (0.17), M5 killed in substance. A shared clock buys one order
  of arithmetic, not causality. `node runs/lck/lck.mjs run3 shots|crowd`, `run3post`.
  Run 4 (R1476; Tom: "Merge, what is next", "Yes"): not the order of commits (G1), nor of arithmetic (G2, G3 killed), nor a
  graze (G4 killed). Post hoc: a bug in `simulateEvents`, whose hole test sits inside the CUSH_BOX skip though the corner holes
  reach into the box (0.10 hole radii for a full ball, 0.47 for a half-size one); patched in a copy (`lck4-holes.mjs`) the
  global engine gives the local engine's crowd pots and none of the 35 full-size shots changes. The local engine was right.
  Fixed in `pool-engine.js` (R1477; Tom: "Yes fix it and merge"): the holes asked of every moving ball, challenges and
  scale test unchanged; games carries the copy. `node runs/lck/lck.mjs run4`, `run4post [b|c|d]`, `node runs/lck/lck4-holes.mjs`.
  R1471 (5 Dec; Tom: "Flip it"): events on by default in `pool-engine.js` (`EVENTS = true`) and on `play-trick.html` (the
  button's remembered choice still wins); games carries the engine verbatim, so its games play by events once copied.
  R1470 (4 Dec; Tom: "continue"): EVT run 4, massé's and the break's reference shots found again (23.15° at power 28; 3.25° at
  45): all 15 challenges now solve on both integrators, the scale test bit for bit on both. The switch stays off until Tom says.
  R1469 (4 Dec; Tom: "yes"): EVT runs 2–3, the throw challenge's reference shot found again on both integrators: −60.05° at
  power 16 (a 0.33° window on each, missing with the grip off); the old −68° at 12 solved by the tick's rounding alone. With
  events on, 13 of 15 challenges solve (massé and the break not with their own shots).
  EVT (`plans/evt-plan.md` + `runs/evt/`, 4 Dec; SPN R1468; Tom: "proceed"): an event integrator in `pool-engine.js`, off by
  default. V1 (35 of 35 bit for bit as before, switch off), V2 (35 of 35 scale test, switch on), V5 (10 of 15 converge) not
  killed; V4 killed (12 of 15 challenges solve, the throw not), V6 by its letter (the strike's cos and sin); V3 void.
  MPD (`plans/mpd-plan.md` + `runs/mpd/mpd.mjs`, 4 Dec; SPN R1467): `pool-engine.js` against measured shots (Mathavan et al.
  2014's five snooker shots, 2009's cushion; PDFs not committed, sha256s in the plan), no constant changed: ball speeds and
  the cue ball's angle within 3.8% and 1.8° but for one shot both the engine and the paper's model miss; Han's cushion a flat
  0.811 against a measured ratio rising to 0.95 and falling (C2 killed). A pool cushion's measurements would be the fair test.
  R1466 (4 Dec; Tom: "ok proceed"): RWC run 4 (`runs/rwc/rwc4.mjs`, 1 s): three bodies, a clock per pair, never together, the
  time common; momentum and angular momentum exact (T1); the figure-eight broken at T₈/500 and /1000 by the unequal steps
  (T2, T3 killed; post hoc a shared tick or equal offset clocks keep it), kept with a first-order band from T₈/2000 (T4).
  R1465 (4 Dec; Tom: "B: scope the table"): **the 2×2 table sorts geometric observables; continuous physical fields are
  outside it**, nothing claimed about their being fundamental. *Reads and Writes* §1. **Don't place a field in the number
  line's box or call it a write.**
  R1464 (4 Dec; Tom: "merge #691 … run RWC run 3"): RWC run 3 (`runs/rwc/rwc3.mjs`, 2 s): late takes break angular momentum
  secularly at 4π(μ/M)(v_rel/c) an orbit and momentum for unequal masses (L1, L2); aimed where the partner is carried, third
  order (L3); per-body clocks keep the laws only paired, a shared tick at the pair's level (A2, A3); A1 killed by my code, A4
  killed (a never-repeating clock kept its energy band). Not in any paper.
  R1463 (4 Dec; Tom: "Hemisphere"): **a read holds the whole front hemisphere, plane and space; the facing is the sweep from
  the look to the horizon, held every way round it; quadrants and octants the DHV's sign slices.** r ↔ 1/r and the corner
  belong to each sweep, not to the solid angle (0.293 within one thumb, half within √3). Narrows R1105, R1106.
  R1462 (4 Dec; a third Gemini critique, taken where Claude agrees): π needs facings joined (not "both hemispheres"); RWC's
  bodies take the pull, its shared tick the DHV's, the cycle without it untested; R1106's two facings the halves of one
  quarter turn; the distance overlay's sech a chart chosen, not derived. What a read holds in space settled by R1463.
  EVC (`plans/evc-plan.md` + `runs/evc/probe.mjs`, 5 Dec; SPN R1480; Tom: "2 3"): games' crowds on the event engine, probed.
  At 154 balls 25–28× the tick (11 s), pair search or kept pairs alike; touching chains chatter (near-Zeno contacts). Crowds stay on
  the tick, the engine unchanged; a resting-contact rule (touching balls as one group) would be needed, Tom's call.
  Run 2 (R1481; Tom: "With lots of balls we need to loosen up the rules and allow optimizations that would not be possible on
  the natural world."): crowds play by events (`eventsFit` admits them), pairs kept, a pair just met not asked again for a tick,
  holes asked only near an edge: 2.6 s at 154 balls (5× the tick), below CROWD_N bit for bit. **For crowds, name each shortcut no
  nature allows and keep one top.** R1482 (Tom: "Why events again?", "Yes"): crowds stay on the tick, the engine back as on `main`,
  run 2 kept as `runs/evc/run2-crowd-events.diff`.
  MMT run 1 (`runs/mmt/mmt.py <1|2|3|4>`, 5 Dec; SPN R1478; Tom: "1"): cases 1, 3 not killed (the running mean flat on a
  Cauchy ratio, the median at N^(−½); a mean-absolute AGC unsettled under a Cauchy amplitude, the log detector settling);
  case 1's EMA clause false in substance (scale 1 whatever τ); case 2 killed (P², five numbers, tracks the median at N^(−½):
  "a compressed history can carry only a mean" in *Reads and Writes* is wrong as stated, not yet changed); case 4 killed by
  my set-up (a wrapped phase has no open horizon). Case 2 takes about twelve minutes (numba).
  Run 2 (`runs/mmt/mmt2.py`, R1479; Tom: "Yes"): on a drift, two blocks and a sorted stream P² stops narrowing, a
  reservoir holds its K floor in any order, the mean exact in any order; *Reads and Writes*' "Start here", §1 and essay 37
  now say a fixed memory carries the mean exactly in any order and a median only approximately (M2 killed in its letter by
  my bands, not by its kill).
  R1461 (4 Dec; Gemini's critique, Tom: "yes"): "Start here" on the lighthouse; the stage's median had, the paint's computed; a
  compressed history carries only a mean, narrowing only for a finite first moment; the present facing an open horizon holds
  a median. MMT planned (`plans/mmt-plan.md`). **Say "finite first moment", never "bounded", for when a mean settles.**
  R1458 (4 Dec; Tom: "actors sweep, they don't index"): an actor engages the stage by sweeping; anchored pivot, an irregular
  polygon of traces; unanchored, a new pivot (parallax). *Reads and Writes* §1. **Never say an actor indexes or only lands.**
  R1457 (4 Dec; Gemini's critique, Tom: "the fan"): arctan an integral (the sweep's measure from home against Ω), so an index;
  starting a read's account from θ a category error, θ correct as the DHV's chart. **"Passed first" means order in the fan
  anchored at home, not time: never describe a read as a scan in time.** *Reads and Writes* §1, essay 14 §6.
  R1454 (4 Dec; Tom: "trig ... is an algorithm.  It requires CPU."; "Arctan suggest you can move to an angle directly, like it is
  an index to an array.  You can't, you must sweep to it."): trig a completion against finite arithmetic; arctan reads as an
  index where a read sweeps. *Reads and Writes* §1. Say finite against completed; never claim what the universe computes.
  R1453 (4 Dec; Tom: "trig obfuscates these tower opportunities", "That is a clear difference.  Whether it matters is more of a
  preference."): in angles a tower is a hidden telescoping sum, in slopes and shares it shows; a difference, its weight a
  preference (R918). *Reads and Writes* §1. Say so; never call the angle form wrong.
  R1452 (4 Dec; Tom: "Do the correct thing because we will be using the pool engine as a stand alone in both repositories."):
  the engine out of `play-trick.html` into `pool-engine.js` (see Files), merged with the games page's own additions since 22 Oct;
  games carries it verbatim. PEX's runs give the same output through it. Old `runs/peb/` builders read the engine from
  `play-trick.html`'s text and need the file now.
  R1451 (4 Dec; Tom: "something the universe would do", "Yes"): the collapse's classical form is dimensional analysis;
  it stops at the dimensionless constants (α, m_p/m_e), levels no law gives. *Reads and Writes* §1. Never say the
  universe collapses its towers; say how its laws can be written and where that stops.
  R1450 (4 Dec; Tom: "Collapsing the tower is a kind of geometric law or rule.  Where it is found, it becomes easier to
  reason about and use to  build complex situations with", "Yes"): **collapsing the tower is a geometric law (middles
  cancel, one top left); correct results are the floor, the claim past it is how simply complicated systems are built
  and checked**; found not everywhere (threads), in PEX partly imposed, past correctness partly preference (R918).
  *Reads and Writes* §1 "Collapsing the tower is such a law". **Never claim the framing is more correct; say what it
  makes simpler to build or check.**
  MJA (`plans/mja-plan.md` + `runs/mja/mja.py asis|scaled|order`, 4 Dec; SPN R1448; Tom: "Proceed"): PTA's audit on MuJoCo
  4.1.0 (a venv, not committed; source read at tag 4.1.0), a stepped soft-contact engine. B1, B3, B6 not killed (the only
  angle the quaternion's turn; reversed order order-free under Newton, not PGS; with tick, `solref` and `solimp`'s width
  scaled all 20 shots the same to 10⁻¹³ L); B2 killed in its letter (contact by squared distance, the share test
  multiplied out); B4's letter holds, an auto-reset and an opt-in sleep found. Not in any paper.
  MST (`plans/mst-plan.md` + `runs/mst/`, 4 Dec; SPN R1445; Tom: "Proceed with the test"): essay 38 §6's test. Adams–Bashforth
  keeps momentum and loses angular momentum and the energy band (10⁵–10¹⁰ past leapfrog); leapfrog and Störmer's two places
  keep both to the arithmetic. M1, M2, M4, M5, N4′, N5′ killed by my bounds, measure and clauses, the substance holding.
  What keeps the exact laws is a record equivalent to place and carried sum, not a small record; essay 38 §6 refined.
  R1444 (4 Dec; Tom: "Gravity may be this partnership", "Create a new essay that explores this."): essay 38,
  `papers/essays/38-the-pull-and-the-carried-sum.md` (Newton's cannon): the present pull (a take, no memory) and the
  carried sum (velocity); halves differ by tense, not statistic. Claude's reading. Smoke count 38 (not run).
  R1443 (4 Dec; a review pasted): R1438–R1442 one paragraph in *Reads and Writes*' Abstract (the stage's median fixed by
  the exchange, the paint's an order statistic within one read); *take* swept into §1 and §7's leftover "reads"; R1427
  and R1428 merged; Munro and Paterson checked.
  R1442 (4 Dec; Tom: "This new insight makes shv and dhv partners not competitive"): **SHV and DHV are partners, not
  competitors** (R1104's "competes" withdrawn). **For new writing: never say the SHV competes with or beats the DHV; say
  what part each does.**
  R1440 (4 Dec; Tom: "One that others will use as the on ramp to the larger hypothesis", then "1 2 3"): **the mean and the
  median are the way in**: *Reads and Writes* "Start here" before the central hypothesis; essay 37,
  `papers/essays/37-the-mean-and-the-median.md` (a weather report; needs no earlier essay); lines at the head of the
  physics paper and in `demos.html`'s and `essays.html`'s ledes. Smoke count 37 (not run).
  R1439 (4 Dec; Tom: "'DHV is the mean; SHV is the median' may be the cleanest statement of the principle"): **DHV is
  the mean, SHV the median; the read is independent of the history, never erasing it** (a read writes nothing; a write
  made from the present read can depart from the average; the record changes only by a write). *Reads and Writes* §1.
  **For new writing: never say the SHV discards or erases history; say the next write departs from the average.**
  R1438 (3 Dec; Tom: "I've figured out the why of shv, not just the what"): **the SHV is present, the DHV historical;
  the median is what one moment can compute, the mean what a history can carry** (a running mean's summary a sum and a
  count, an exact median's richer). Under R1239, extending R1049. *Reads and Writes* §1 "Why the read, deeper". A test
  proposed, not run (median-like or mean-like predicted from a process's structure first). **For new writing: say the
  median is the read's because it is present-tense, the mean the DHV's because it is carried; no agency in "read".**
  R1437 (Tom: "What about needle point sewing", "Add it"): needlepoint in essay 35 §8 after the chains (the canvas a
  frame given beforehand, stitches a chain in counts of holes, the chart unmoved by the gauge, the front keeping
  positions and the back the order); Claude's reading, not ruled, no new claim.
  R1436 (Tom: "It's like football chains for first downs", "Ok"): the chain crew in essay 35 §8 as the chain of pivots
  in a straight line (one length carried, the stake a write, "short or past" an order, the chain out only when close,
  the yard lines the blueprint); Claude's reading, not ruled, no new claim.
  R1435 (Tom: "proceed with your recommendations", to review 6, `plans/rw-review-6.md`): **a pull, or any place with no
  facing summing every direction, is a *take*, not a read** (R1318, R1345, R1418's "faceless read" withdrawn as a name);
  R1317 "no write without a read or a take"; a facing a quarter turn, s and 1/s its two halves (R1106's labels narrowed);
  CHN's ratio a read (direction) plus an extent (length ratio); the half-slope's viewpoint needs a length ahead; discrete
  states with no size open. *Reads and Writes* only; essays, physics paper, demos not yet carried. **For new writing: say a
  take, never a faceless read; a facing is a quarter turn.**
  R1484 (5 Dec; review 7, `plans/rw-review-7.md`; Tom: "Merge and a"): **the central hypothesis is two cycles on one stage,
  take–write (dynamics with no face; RWC's evidence) and read–write (faced observation)**; **D4 relaxed: a write is
  registered in the world, discrete and moved by scaling, mass and pull typical, not required** (a stride, a dent, a
  notch). RWC runs 3–4 in the hypothesis (classical; no global N-body clock, but a tick per pair); R1463's "half" marked;
  the chain of pivots split (points 1–9 the walk, point 10 the interior reach). **For new writing: say take–write or
  read–write, never require a write to have mass.**
  R1485 (5 Dec; review 7's item 5): *Reads and Writes* §7's gravity regrouped, refactor only. After the lead and "Three
  layers", four homes ("Gravity, one" … "four"). Passages are moved whole, their quoted rulings left in SPN, every other
  sentence checked word for word. **New gravity passages go in one of the four homes; quote no ruling inline, tag it.**
  GMD (`plans/gmd-plan.md` + `runs/gmd/gmd.py`, 5 Dec; SPN R1486; Tom: "Yes"): the geometric median, 60 digits. Its
  balance cancels every distance from it, but it is a take with no falloff (one family with the centroid and gravity's
  balance point), a place carried by scaling, the order median only on the line. G3 killed at n = 12 by my 95%.
  RGC (`plans/rgc-plan.md` + `runs/rgc/rgc.py`, 5 Dec; SPN R1486): turns of space by half-slopes in exact fractions;
  composition is tangent addition plus g₂ × g₁, that term the whole of the order, the half turn the horizon. Q8 killed
  by my factor (a loop leaves 2ε²(g₂ × g₁)). Both in *Reads and Writes* §1 and §8. **For new writing: "directions
  only" does not make a statistic a read.**
  BLS (`plans/bls-plan.md` + `runs/bls/bls2.py`, 5 Dec; SPN R1487; Tom: "Yes"): the thin lens, Brewster and the Smith
  chart each the exchange s ↔ 1/s in fractions: Newton's s′ = 1/s (corner 2f), r_p = 0 iff t₁t₂ = 1 (tan θ_B = n), the
  chart the Cayley map of w(s) (a line tangent addition, a quarter-wave the exchange); a lens guide at d = 2f squares to −I.
  Run 1's L1, L2, B2 killed by my denominators, run 2 not. R1488 (Tom: "Carry BLS into the paper, lightly"): three rows in
  *Reads and Writes* §1's table, one paragraph in §7 "The same share elsewhere", the record in the runs file §7; Brewster's
  r_s an amplitude (Re w(n)), its slope rational (radicand n⁴). No routine Brewster data test; only an absorbing (n + ik)
  material or a thin film, where the exchange breaks.
  R1489 (Tom: "run the §7 folding pass"): §7 compressed, no new claim, no result dropped; the read / gravity's take / DHV
  split has one home, the table "A read, gravity's take and the DHV" (was "Two densities" and "Not the DHV, and only a
  density"). **For new writing in §7: point to that table, don't re-argue the split; no history of superseded wording.**
  CLK (`plans/clk-plan.md` + `runs/clk/clk.py [H B L J G]`, 5 Dec; SPN R1497; Tom: the clock "the bridge between the
  continuous and the discrete"): five kinds of clock (a drawn dial, a law, an equation, the system's own, the Cauchy heat
  trail), checked where each can be: the trail's equal ticks in heat and its count to the horizon; Bondi's corner as the
  geometric mean; Kepler kept exact by its own clock (log-Hamiltonian) and drifting under a naive one; a subdivided
  Cauchy keeping its jumps; Haar on turns the 3D Cauchy, a loop of least turns its solid angle (6/17). H4, L3 killed by
  my bounds, G3 by my test (the 3D family not closed, `clk1-posthoc-g3.py`). Not in any paper yet.
  OPV (`plans/opv-plan.md` + `runs/opv/opv.py`, 6 Dec; SPN R1507; Tom: "irregular shapes … parallax and standing in place"):
  exact, 1.4 s. One pivot's sweep (any number of focuses) is one read: the visible vertices in order, 2n − v − 1 free; a
  facing notch reads alike at every depth; a step places what both pivots see (nullity n₁ + 2n₀), depth to
  ε(D + δ)²/(b − ε(D + δ)) (O4 killed by my first-order εd²/b); the read changes only across vertex-pair lines (O3). A
  step places, it barely adds sight. Classical; not in any paper.
  TCK (`plans/tck-plan.md` + `runs/tck/`, 5 Dec; SPN R1503; Tom: "Go"): the take–write tick bounded by measured orbits,
  predictions before data. The cycle's periapsis regresses C(e)·(2πh/P)² an orbit; Mercury (INPOP10a, 0.6 mas/cy) gives
  h/P ≤ 3.1·10⁻⁷ (2.4 s), the double pulsar h ≤ 0.051 s; takes from the retarded place excluded (Earth 5.7·10³ over the
  envelope), aimed takes pass on the planets. T1's scaling clause killed at e = 0.9 by my bound. Run 2 (`runs/tck/tck3.py`, R1505):
  C(e) = (π/8)(1/G⁴ − 5/G⁶), G² = 1 − e², from the cycle's error Hamiltonian averaged over the orbit; drift–kick–drift
  alike (0.10%); D2's ratio clause killed by my measure (too few orbits; post hoc as h²). Bounds, classical.
  Run 3 (`node runs/tck/tck4.mjs`, then `python3 runs/tck/tck4-bounds.py`; R1506): on the binary pulsars the aimed
  take fails: π(4μ/M)(v/c)³ an orbit in the period, Ṗ_b +2.8·10⁻⁸ for the double pulsar, 1.2·10⁸ times its allowance
  (Hulse–Taylor 8·10⁵); an aim adding the acceleration is still third order (U5 killed by my reasoning) and fails too.
  Only the present take (Newton's) passes. Classical (Laplace, Carlip 2000).
  ABR (`plans/abr-plan.md` + `runs/abr/abr.py`, 5 Dec; SPN R1490; Tom: "Yes"): Brewster on an absorbing material n + ik,
  stage 1 exact, nothing killed: t₁t₂ = 1 broken at first order in κ = k/n (coefficient (n² + 1)/n²), R_p's floor its
  square, ((n² − 1)/(2n²))²κ², the pseudo-Brewster slope moved (n² − 2)/(2n)·κ². Stage 2 (runs 2–3, `runs/abr/abr2.py`, `abr3.py`; SPN R1501; Tom:
  "Go"): Solcore's VASE data of a Ge wafer (not committed) against Nunley's bulk table: the dip's place within 0.19° from
  n, k alone (B1); its depth 2–3 times the bare surface's (B2, B3 killed); one native GeO₂ film, 4.56 nm at every
  wavelength (4.17–4.70), accounts for it (C1–C3 not killed). Not in any paper.
  COA (`plans/coa-plan.md` + `runs/coa/`, 3 Dec; SPN R1434; Tom: "1 2 then 5"): R1427/R1431 on sixteen Natural Earth
  islands at three scales (data not committed, sha256s in the plan). D1, D2 not killed (one pivot sees less of a finer coast,
  more pivots to see it); D3 killed by my band (place/see 3.24, not 1.3–2.5); D4 not killed in its letter, degenerate at
  1:10m (my samples coarser than the vertices). Not in any paper. Run with
  `python3 -I runs/coa/coa.py <dir>` (shapely 2), then `python3 runs/coa/score.py`.
  R1433 (Tom: "1 2 then 5"): R1431 in the physics paper §1.1 and its head, notes on `two-points.html` and its `demos.html`
  card; Donders' and Listing's laws and scanpaths removed from physics §1.1, *Reads and Writes* §9 and both demos (R1426),
  the rolled frame said as holonomy. No new claim.
  R1432 (Tom: "update the essays and merge"): R1431 in essays 35 §8, 26 §7 and 6 §4, README row 35 and its `essays.html`
  card; no new claim.
  R1431 (Tom: "its no so much that you can't see the back hemispere, rather you can't know the next perturbation or pivot,
  it might be occluded, regardless, you have not read that multiple pivots ahead."): **from a standpoint an irregular shape
  is drawn forward, a pivot at a time, the pivots ahead unread; from no standpoint every pivot is known at once.**
  Foregrounded in *Reads and Writes*' front (after the chain-of-pivots paragraph) and §9. **For new writing: say the
  SHV's limit is the pivots ahead, not the hemisphere behind.**
  R1430 (Tom: "update the physics paper and merge"): R1423–R1428 in *Reads and Writes in Physics* §1.1 and its head; no
  new claim.
  R1429 (Tom: "update the essays and demos and merge"): R1423–R1428 in essays 35 §8, 26 §7 and 6 §4, README row 35 and its
  `essays.html` card, notes on `two-points.html` and `parallax.html` and their `demos.html` cards; no new claim.
  R1428 (Tom: "how does DHV draw an irregular polygon?", "add it"): **the DHV holds any shape whole, as positions in one
  frame, closing it exactly; its regularity is the frame, not the sides**; the positions the SHV's chain completed and
  plotted; the circle the one shape needing no frame. Refines R1427. *Reads and Writes* §9.
  R1427 (Tom: "SHV is irregular, DHV is regular."; "add it"): **the SHV meets the irregular, built pivot by pivot and never
  closed; the regular shape held whole is the DHV's**; irregularity is what a read cannot see and a write reveals, the
  circle the one shape needing no write; the SHV's stage stays regular (R1107), the paint and path irregular. *Reads and
  Writes* §9 before R1423's passage.
  R1426 (Tom: "the write can be anything with scale. the scale is the paralox."; "parallax requires a change in the position
  of the pivot."; "add it."): **a write is anything with a size, its size the scale; parallax is the pivot's change of
  position, so read, write, read is parallax**, the distance counted in moves; a fixed pivot's change of focus a sweep, no
  scale. *Reads and Writes* §9 after "Parallax is the change of the pivot"; its two-eyes sentence removed. **For new writing:
  don't explain geometry with eyes or human vision.**
  R1425 (Tom: "what is your take on this", "yes"): corrects R1424: §7's "A face, and the record" gets the face back (each
  read faced and now, each write faceless and kept) with the three precisions; after the relay in §9, on the stage the
  complete cycle collapses to one read, in the play (RWC) it does not close; `runs/rly/relay-exact.py` marked redundant with
  RLY run 2. **For new writing: a shorter wording must not drop a passage's point.**
  R1424 (Tom: "I wonder if the complete cycle could be simplifed", "Maybe both", "add it"): the read–write cycle in two steps,
  read, write, read; a read focuses on a pick, a write is what it leaves, the next read focuses on the accumulated writes. The
  central hypothesis and *Reads and Writes* §7 (corrected by R1425). "Faced", "faceless", "pool", "keep", "organizer" leave the cycle's
  statements and stay in D2 and R1319. No new claim; R1317 stands.
  R1423 (Tom: "The irregular polygons also use paralax of they reset the pivot", "Add it"): *Reads and Writes* §9 "An
  irregular polygon is built by parallax too": one pivot holds what is star-shaped from it, a regular polygon's centre is
  such a point, an irregular polygon's pivot must be reset and each reset is parallax (CHN, PTB); Claude's reading kept as such.
  R1422 (Tom: "1 2"): R1421 in the physics paper's head (an amount in a unit bookkeeping); §6.4's "a pull not a look,
  a read with no face" as notes on `look-pull.html`, `thin.html` and the look-pull card; visible wording only.
  R1421 (a second review pasted, taken where Claude agrees): *Reads and Writes*' D4 drift closed (seventeen amounts in a
  unit called "a write" now "an amount", the unit's bearer the write); §5 references fixed; §7's stale open line pointed
  to the runs file and §11; Born's Cauchy a normalized density; the hypothesis's failure clause names a look's focus
  (a direction) and a faceless read's (its place); closed O1–O3, O7 one line each, moved word for word to the runs
  file §4. **For new writing: a number in a unit is an amount, never a write, in every section, not only D4.**
  R1420 (Tom: "Merge, then update the physics paper, then merge"): R1418 in *Reads and Writes in Physics* (a pull not a
  look, the abstract and §6.4; the run record in Code and data); no new claim.
  R1409 (2 Dec; a ChatGPT comparison, then "Add it"): *Reads and Writes* §9 "Classical neighbours of the chain": the
  pivot's read a discrete moving frame's transition, the rounds Hopf's Umlaufsatz (unchecked), the traverse; active
  inference not taken. The chain's mathematics classical, the sorting ours.
  R1408 (2 Dec; Tom: "Update the demos with the physics changes"): R1407's traverse in the "In physics" notes of
  `two-points.html` and `parallax.html` and their `demos.html` cards; visible wording only.
  R1407 (2 Dec; Tom: "Update the physics paper"): R1398–R1405 in *Reads and Writes in Physics* §1.1 and its head, the
  traverse's backsight and angular closure the classical instance; no new claim.
  R1406 (2 Dec; Tom: "Update the essays and demos"): R1398–R1405 in essays 35 §8 and 26 §7, README row 35 and its
  `essays.html` card, a note on `two-points.html` and its `demos.html` card; no new claim.
  R1405 (2 Dec; Tom: "So a pivot is the shv"; "Add it"): *Reads and Writes* §9 "A pivot is where an SHV stands": a
  chain of pivots is SHVs joined by writes; the pivot's whole turn the shape's write geometry, reached by an SHV from
  one link behind, never the DHV. **For new writing: say a pivot's read is an SHV; never call a pivot's whole turn the DHV.**
  R1404 (2 Dec; Tom: "Add it"): CHN run 5 in *Reads and Writes* §9 ("A pivot has the whole turn; a read has half"). No
  new claim.
  R1403 (2 Dec; Tom: "Notice that the shapes pivots have 360 degree of freedom, not 180", "Run it"): CHN run 5
  (`runs/chn/chn5.py`): the pivot's whole turn as one line of half-slopes t = y/(|z| + x), its corner |t| = 1 the square
  turn, its horizon the walk back; t the slope read from the point one link behind the pivot (III.20), the previous
  pivot when links are equal; rounds from ∏(1 + i·t) with no angle, equal to run 4's on 172 loops. Run 5a's N6 killed
  by my code, N1's and N4's guessed clauses killed by my guesses. In *Reads and Writes* §9 since R1404.
  R1402 (2 Dec; Tom: "Add it"): CHN runs 3–4 in *Reads and Writes* §9 ("On a shape library nobody chose for the test",
  after R1398's star passage): the chain holds on every loop, the pair's sign marks every corner past square, the inside
  at a pivot ½ − σφ/(2π), closing never gives the rounds, the read silent only at a repeated pivot and a walk back, one
  pivot enough for what is star-shaped from it. No new claim.
  R1401 (2 Dec; Tom: "Run it"): CHN run 4 (`runs/chn/chn4.py`), the library with run 3's set-up fixed: square turns
  held, the mug's walk back an unread half turn (rounds 0 or −1), full rank once repeated pivots dropped, the inside at
  a pivot ½ − σφ/2π from the pair and the loop's sense; run 4a killed by my code, 4b's M4 by my bound; draw's window
  shape has its panes past its frame (data). Not in any paper.
  R1400 (2 Dec; Tom: "We have a shape library. Let's verify hypothesis with it."): CHN run 3 on draw's 100 `PRIMITIVES`
  (`runs/chn/library-dump.mjs ../draw/draw.html` reads draw's own block; `runs/chn/chn3.py`, 12 minutes): the chain holds
  on every loop; L2–L4, L6 killed (data with repeated pivots, my rounds code, float rounding and my guesses), L5 void;
  star tips and the triangle turn back, closing never gives the rounds. Not in any paper.
  R1399 (2 Dec; Tom: "Merge and update"): R1398 in *Reads and Writes* §9 ("A shape is not held to one hemisphere") and
  §0 step 16. **For new writing: the one-hemisphere limit is the read's, never the shape's; "the interior is the near
  field" takes the reach to the outline as the thumb, never one link's circle.** Essays and demos not changed.
  R1398 (2 Dec; Tom: "Notice a shape does not have a restriction to one hemisphere, the next pivot can be like a star
  arm", "Run it"): CHN run 2 (`runs/chn/chn2.py`, a star and a self-crossing pentagram, predictions first, nothing
  killed): the one-hemisphere limit is the read's, not the shape's; the turn back is the sign of the pair's first number
  (a slope cannot say it); closing does not give the rounds (1 and 2, a count kept along the chain); the star is seen
  whole from one pivot; "interior near, exterior far" (R1390) holds only of the outline as a whole, not pivot by pivot
  (square 25% of a pivot's one-thumb disc inside, star tip 8.4%). Claude's readings, not ruled; not in any paper.
  R1397 (2 Dec; Tom: "Update the essays and demos"): §0's step 16 in essays 26 §7, 35 §1 and 2 §7, the caption over
  `two-points.html`'s steps and its `demos.html` card; visible wording only, the page's steps unchanged.
  R1396 (2 Dec; Tom: "Update §0 and the abstract with the chain of pivots"): *Reads and Writes*' abstract ("A shape is
  a chain of pivots, with a unit circle at each") and §0 step 16 "The next pivot: a chain" (the picked point taken in its
  turn), with sentences in steps 8 and 15; R1389's "not done" closed. No new claim.
  R1395 (2 Dec; Tom: "Update the demos with the physics changes"): R1394 in the "In physics" notes of `one-read.html`,
  `parallax.html`, `ladder.html` and their `demos.html` cards; visible wording only.
  R1394 (2 Dec; Tom: "Update the physics paper"): R1387–R1392 in *Reads and Writes in Physics*, its head, §1.1 (a
  shape a chain of pivots), §7.1 (parallax as read, link, read) and §7.3 (a rung a link); no new claim.
  R1393 (2 Dec; Tom: "Update the essays and demos"): R1392 in essay 6 §4 ("Read, write, read"), essay 35 §8, README row
  6, a note on `parallax.html` and its `demos.html` card; no new claim, no script changed.
  R1392 (2 Dec; Tom: "Describe parallax using this better read write insights."): `papers/parallax.md` §5¾, parallax as
  the smallest chain of pivots: read (s₁), write (the link), read (s₂); B/d = 1/s₁ + 1/s₂ a distance in links, metres
  last; the circle on the link its corner, inside near and outside far; the chain a traverse, parallax what two
  neighbours do off it. A pointer in *Reads and Writes* §9. A reading; no number changed, no test.
  R1391 (2 Dec; Tom: "Update the essays and demos"): R1387–R1390 and CHN in essay 35 §8 ("A shape as a chain of
  needles", dividers stepped along a coastline) and §10, essays 26 §7 and 1, README row 35 and its `essays.html` card, a
  note on `two-points.html` and its `demos.html` card; no new claim, no script changed.
  R1390 (2 Dec; Tom: "each pivot is the next corner"; "the interior of the shape is the near field. The exterior of the
  shape is the far field."; "Yes, add both and merge"): **each pivot is the next corner (one thumb out; picked in
  observation, given in a shape, the criterion open); a shape's interior is the near field, its exterior the far field,
  the outline the corner all the way round.** CHN's read restated: aimed at the next pivot, the previous at −1/z, the
  run unchanged. *Reads and Writes* §9, points 9–10. **For new writing: aim each pivot's read at the next pivot.**
  R1389 (2 Dec; Tom: "Yes, add it to the paper and merge"): **a shape is a chain of pivots, with a unit circle at each**:
  the sweep from a pivot the read, the stretch to the next pivot the write (scale-variant; 1 in itself, never multiplied),
  every link told by s and 1/s with Ω the limit, each pivot the next Cauchy heat; the one-pivot round the special case.
  R1322 kept (the write the faceless 1, now each link). *Reads and Writes* §9, with CHN. **For new writing: the unit
  circle is at each pivot, not the whole shape; never write Ω × 1/Ω = 1 as something performed.** Not done: §0, the
  abstract, essays, demos.
  CHN (`plans/chn-plan.md` + `runs/chn/chn.py`, 2 Dec; SPN R1388; Tom: "Yes, write the plan and run the test"): R1387's
  chain tested, the read at a pivot the next link in terms of this one (z = a_(k+1)/a_k, Claude's definition). Nothing
  killed: fractions only, 2n − 4 numbers, unmoved by place, facing and size, the outline rebuilt exactly; the other end
  reads 1/z (as a slope −s, not 1/s); roots forced only by regular polygons but the square; one pivot sees 72% of the U
  and 38% of a spiral, the chain all; a misread link detected, not placed; a curve's numbers approached, never reached.
  Several checks identities.
  R1387 (2 Dec; Tom: "The read is Omega and the write is 1/Omega."; "each of which is a new pivot connected by sweeps that
  always equal 1. This is the read write cycle."; "The unit circles are at each pivot, not the whole shape."): **discussion, recorded** (in the paper since R1389): the sweep from a pivot the read (Ω), the landing on the next pivot the write (1/Ω), each link 1,
  an irregular shape a chain of pivots, one a perturbation; it would revise R1322. `plans/discussion-note.md` item 25.
  Ruled and carried in by R1389.
  R1386 (2 Dec; Tom: "1 2"): *Reads and Writes* §9 "Completions, in one account", nine points at the head of the
  completions stretch (WOS–TPS and PDM), **the place to start on completions**; the run-by-run passages below it are the
  record. `two-pegs.html` (see Files), a `demos.html` card, a link on essay 36's card. No new claim.
  R1375 (1 Dec; Tom: "yes"): essay 36, `papers/essays/36-what-a-count-cannot-finish.md`, *What a count cannot finish*
  (a gardener's oval): WOS–RGZ as one essay, no new claim; README row ("thirty-six essays"), `essays.html` card, smoke
  count 36 (not run). R1380 (Tom: "essay"): TPG and TPS in it, §8 "The gardener's two pegs" (later sections 9–11). R1385 (2 Dec; Tom: "merge, then essay"):
  PDM in it, §4 "On a measured pendulum", with its kills, sources, README row and card.
  DPC (`plans/dpc-plan.md` + `runs/dpc/`, 2 Dec; SPN R1384; Tom: "Chaos"): essay 21 §9's chaos reading on measured
  data (Kaheman et al.'s free swings, Zenodo 6633719), predictions first. Run 1 (double): P1–P3, P5 killed by my rate rule
  (the analogues' first-0.1 s jump) against low, fast-fading releases; run 2 (triple): no near returns in six
  coordinates over 10 s, Q1, Q2 killed, Q3 void. Untested, not refuted; needs repeated releases from one start. In no paper.
  PDM (`plans/pdm-plan.md` + `runs/pdm/`, 1 Dec; SPN R1381; Tom: "pendulum"): PND's R = (2/π)·K against measured
  periods. Dataset A (Oliveira et al. 2024) post hoc; dataset B (Oliveira and Rodrigues 2023, found blind, no timing
  error stated): P1–P3 killed in the letter, by the apparatus (angle read by eye, amplitude lost); both tables fit R with
  the amplitude 3–7° lower. Run 2 (R1382; Tom: "Video"; `runs/pdm/extract_kaheman.py`, `pdm2.py`): Kaheman et al.
  2022's encoder pendulum (Zenodo 6633719), angle and time from one instrument, 190 half-swings 135° to 2°: R fits at
  0.77 of the noise, within 0.1% a band; Q 9× the floor; P5–P8 not killed. R stands on measurement. R1383 (Tom: "Add it and merge"): in *Reads and Writes*
  §9 after PND.
  RGZ (`plans/rgz-plan.md` + `runs/rgz/`, 1 Dec; SPN R1373; Tom: "2 and proceed"): is one read genus 0? The heat's share
  of a disc about the look 1 − 1/√2, of a round cone anywhere 1 − cos α, of the square ⅓, of a triangle Van Oosterom–
  Strackee's arctangent; a circle on the screen off the look related to nothing elementary (400 digits, 10¹²): the elliptic
  enters with a second length drawn on the read's chart. Run 1's G4 a chance relation at 200 digits (14 numbers admit ~10¹⁴),
  run 2 nothing. R1374 (Tom: "add it and merge"): in *Reads and Writes* §9 after RPT, "What one read holds".
  RPT (`plans/rpt-plan.md` + `runs/rpt/rpt.py`, 1 Dec; SPN R1371; Tom: "yes and proceed"): what a slope walk reaches, by
  genus, exact, nothing killed. Genus 0: every rational slope through one point a point (but the poles), counts ∝ N;
  genus 1: y² = 1 − x⁴, x³ − x trivial points only, x³ − 2 only P, 2P to N = 1000, nP's digits ~0.59·n²; genus 2: five
  points. The half-slope fills exactly the genus-0 curves (DEG's elementary ones). R1372 (Tom: "add and merge"): in
  *Reads and Writes* §9 after DEG.
  DEG (`plans/deg-plan.md` + `runs/deg/deg.py`, 1 Dec; SPN R1369; Tom: "Yes and proceed"): what sets the kind of
  completion. Eleven cases sorted by the degree under the root after reduction (the genus): ≤ 2 elementary (steady turn,
  Kepler, parabola's arc, ellipse's area), 3–4 elliptic at the roots' modulus to 10⁻³²⁰ (ellipse's rim, lemniscate,
  large swing, Duffing, cubic oscillator at m = ½, even sextic by u = x²), the quintic neither elementary nor
  lemniscatic. PND's narrowed cut (a second length or ticks) misplaces four, killed; the degree decides. Run 1 killed by my
  check, a reduction factor (259.00 gives 2gK) and an energy above the barrier; run 2 nothing. R1370 (Tom: "add it and
  merge"): in *Reads and Writes* §9 after PND, replacing PND's narrowed sentence.
  PND (`plans/pnd-plan.md` + `runs/pnd/pnd.py`, 1 Dec; SPN R1367; Tom: "yes"): the large swing, a test that could kill
  SEC's letter. The period ratio (2/π)·K(k²), k = sin(θ₀/2), a reading (L, g moving nothing); at k = 3/5, 5/13, 8/17 no
  relation (300 digits, 10¹²), at 90° ½·Γ(¼)²/π^(3/2); 1/AGM(1, k′), never closed; departure ¼k². SEC's letter killed:
  the elliptic appears on one length turned once the turn is held against ticks. Runs 1–3 killed by my basis (a dependent
  logarithm), quadrature (tanh-sinh stalls at half the digits on a 1/√ end: substitute u = w²) and loop; run 4 nothing.
  R1368 (Tom: "add it and merge"): in *Reads and Writes* §9 after SEC, SEC's sentence narrowed to the curve.
  SEC (`plans/sec-plan.md` + `runs/sec/sec.py`, 1 Dec; SPN R1365; Tom: "yes"): where ARC's elliptic completion comes from.
  Nothing killed: c = 1 gives 2π; c = 1/2, 1/3, 2/3, 9/10 related to no π, root or log (300 digits, 10¹²); the departure
  (P − π(1 + c)) ~ (π/8)(1 − c)²; the elliptic π(1 + c) times Gauss–Kummer's series of fractions in h; xy = 1's exchange
  kept, the unit hyperbola's arc to (5/4, 3/4) related to nothing. The elliptic enters with a second length (a stretch or
  the boost's sign), never on one length turned. R1366 (Tom: "add it and merge."): in *Reads and Writes* §9 after ARC.
  ARC (`plans/arc-plan.md` + `runs/arc/arc2.py`, 1 Dec; SPN R1363; Tom: "yes"): does length need a third completion? Run 1's
  A2 killed by my code (mpmath's calls tallied), A3, A4 by my PSLQ bound (spurious relations); run 2 nothing killed: the
  circle's tangent polygon rational, no root; the parabola's chords a root each, its limit √5 + ½·ln(2 + √5); the ellipse's
  and hyperbola's limits related to no π, log or root in the bases (300 digits, 10¹²). Length: roots in finite steps, three
  kinds of completion (turn, scale, elliptic). Bounded, not proved. R1364 (Tom: "add it and merge."): in *Reads and Writes* §9 after CPL.
  CPL (`plans/cpl-plan.md` + `runs/cpl/cpl.py`, 1 Dec; SPN R1361; Tom: "yes"): is WOS's completion π or only a limit? Exact,
  nothing killed, tallies zero: the ellipse's hull ab times the circle's (π again); the parabola a limit by exhaustion and
  tangents, exact by Simpson on three reads (a law in place of the limit); the hyperbola's area a reading, never reached
  (ln 2). The part that is neither is a transcendental completion, π for the turn and the logarithm for the scale. R1362 (Tom: "add it and merge."): in *Reads and Writes* §9 after WOS.
  WOS (`plans/wos-plan.md` + `runs/wos/`, 1 Dec; SPN R1359; Tom: "yes"): each way of synthesis written as reads, kept
  writes and counts in exact fractions, every angle, π, root or limit tallied. Runs 1–2's W4, W6, W7 killed by my code
  (mpmath's `log` in the π checks tallied); run 3 nothing killed, every tally zero: new trace, new pivot, more pivots,
  polygon silhouettes, a count and the four-facing join all finite cycles; only completions are neither (the round's
  total, a curved outline's hull), and post hoc both are π. Corrects R1348's sorting (by target, not way). Not in any paper. R1360 (Tom: "add it and merge."): in *Reads and Writes* §9 after the relay; R1348's sentence sorts targets, not ways.
  R1358 (Tom: "update the essays and demos and merge"): in essays 35 §8, 26 §7 and 1, README and `essays.html` card 35,
  the note on `two-points.html` and its `demos.html` card; no new claim.
  R1307 (29 Nov; Tom: "Add it to the papers and merge"): ACT run 3 and R1306 in *Reads and Writes* §7, the physics paper
  §6.4 and essay 33 §16; three references added. No new claim.
  R1306 (29 Nov; Tom: "Yes", to a prior-work search): `plans/act-literature.md`: ACT's mechanism classical (Trefethen and
  Weideman 2014, the midpoint rule by Poisson summation); geophysics has the question empirically (Dampney 1969's 2.5 to 6
  spacings deep, Uieda et al. 2016's distance–size ratio); the closed-form count κ* by the far end not found. Snippets only.
  R1305 (29 Nov; Tom: "Yes"): ACT run 3 (`runs/act/act3.py`, nothing killed): the parting constant predicted across six
  geometries from the slow end alone (|x/sinh x − 1| = 1, x = κ·L·u′/2), 2.53 to 38.3, each within 0.4% at N = 256, the
  order as predicted: a law of the stage. Not in any paper.
  R1304 (29 Nov; Tom: "1 2"): ACT run 2 (`runs/act/act2.py`, nothing killed): the row is the smear integrated by the
  midpoint rule; the aliasing at the far end sums to x/sinh x − 1, x = 4(K/N)·u′(L₂), so K_part = 4.807·N (611/128,
  the gap halving each doubling, exponent 1.01); run 1's N^1.4 the approach. In *Reads and Writes* §7, the physics
  paper §6.4, essay 33 §16; essay 33 §17's kills brought up to date (30 runs, 15 killed).
  R1303 (29 Nov; Tom: "Add it to the papers and merge"): R1302 in *Reads and Writes* §7 "On real ground, on a fine read,
  and for a body", the physics paper §6.4 and essay 33 §16; no new claim.
  R1302 (29 Nov; Tom: "1 2 3"): GAR's "hyperbolically nearest" corrected to farthest (max tanh(D/2)). OCD
  (`plans/ocd-plan.md` + `runs/ocd/`, Březno): the total, window-corrected at the built depth, gives 71 and 61 t/m against
  75–97 t/m independent (O1 not killed); the window keeps half the total and the depth leaks in 36% (O2 killed by my
  estimate); the height within 11% (O3). ACT (`plans/act-plan.md` + `runs/act/`, exact): a smeared segment decays at its far
  end's tanh(D/2) (with 1/K), a row of N at its last mass's; the row parts from the smear at K = 9, 27, 66 (A5; run 2: the approach to K = 4.807·N, the midpoint rule's aliasing x/sinh x − 1); A4 killed by
  my bound. GSH run 3: 27 masses, every join by where the mass sits. Not in any paper.
  GSH (`plans/gsh-plan.md` + `runs/gsh/`, 29 Nov; SPN R1301; Tom: "it does not use pi to calculate it. That is our dhv
  explanation."; "you don't have a vantage to gravity"; "there must be a simplification like we did with ehulers identity"):
  gravity adds every direction at a place with no π and gives no vantage, only a place; Gauss's law with no π, each
  triangle seen from the mass a whole-number pair (Van Oosterom–Strackee half-slope), joined by multiplying: around the
  mass a positive real after one wrap ("all"), not around it none, a cap on a plane through it a negative real ("half",
  Euler's −1); the one root each corner's distance. Run 1's P3 killed by my code, P4 by my quadrature; run 2 not. Then (Tom: "add it to the papers and merge"): *Reads and
  Writes* §7 "The whole pull with no π", physics paper §6.4, essay 33 §16.
  R1300 (29 Nov; Tom: "the cauchy works for distance and density"; "close mass has more gravity than far away mass";
  "do the search, then add it to the papers"): **gravity's Cauchy is one curve: width the mass's distance, total the mass
  (2πG·M, Gauss), height what is felt at the foot (GM/d²)**; the body's size not given. Searched: textbook geophysics,
  stated apart (Hammer 1945; Blakely 1995 §3.4, ch. 10, §12.1), kernel never called Cauchy, none in Wikipedia's *Gravity
  anomaly*. *Reads and Writes* §7 "One curve", physics paper §6.4. Discreteness and density as actors: a reading, untested.
  GAR (`plans/gar-plan.md` + `runs/gar/`, 29 Nov; SPN R1299; Tom: "gravity is the payload, we can just create a place holder
  array to make the math work, look for beautiful patterns"): exact. Gravity's pull on a line as an array read at the read's K
  equal-heat places: error one closed form in a = the mass's mirror seen from the standpoint, |a| = tanh(D/2); exact from two
  places at the mirror (height = depth); alternating above, overshooting below; decay set by the hyperbolically farthest mass
  ("nearest" in the plan corrected, R1302), never by N. G5, G6 killed by my set-up, G6′ by two near-equal masses. Not in any paper.
  NBS run 9 (`runs/nbs/nbs9.mjs`, as run 7; SPN R1298): the radius set by the place (33rd jump each side); two rails at S = 16
  capped (10⁻⁹ rad windows, the chatter between them endless), at S = 64 a sparse jump's 0.0119 rad window finishing it;
  M1, M3, M6, M7 killed, the cut unchanged. Windows given up must join, not run.
  NBS run 8 (`runs/nbs/nbs8.mjs`, as run 7; SPN R1295): the count taken again every 64 jumps; two rails finish (15,468
  flights, every jump outside found, every wide piece held), I2 killed by the window's width (6.25·10⁻² rad, a 0.25 rad
  span's radius kept). BNT run 3 (`runs/bnt/locus.py <dir>`, post hoc `locus-posthoc.py`; SPN R1294): the map-free locus
  test (ellipse against parallelogram); R2–R4 killed by my set-up (the sine scans' alternating offset puts points inside
  both curves); the shape test still not made, run 1's P2 stands.
  NBS run 7 (`runs/nbs/nbs7.mjs`, as run 4; SPN R1293; Tom: "1 2 3"): the count about a place, w/8 each side, both
  sides over 32; never fired on two rails (spans opened left first, the right side empty), both maps capped, H1, H3, H6,
  H7 killed by my rule; the cut unchanged. A place's count must wait for both sides opened; not run.
  NBS run 6 (`runs/nbs/nbs6.mjs`, as run 4; SPN R1284; Tom: "Run 6"): the 65 jumps nearest the new one given up when narrower than its span's eighth; both maps finish, the cut unchanged, G2 killed by my rule: the jumps are found left to right, so the window (the last 65) slid out of the band over the sparse jumps past it (1.46·10⁻² rad, 1.8% in the band).
  NBS run 5 (`runs/nbs/nbs5.mjs`, as run 4; SPN R1283; Tom: "Merge, then run 5"): only the smallest busy span given up;
  every number run 4's, F2 killed by my rule: B′'s spans end at jumps, so a cluster always sits at a span's edge and no
  small span encloses it. A count must be taken about a place, not over a span.
  NBS run 4 (`runs/nbs/nbs4.mjs map cut|tworail 16|64`, then `report`; SPN R1278; Tom: "Run 4"): the floor replaced by a
  count (more than 64 jumps in a span, no piece wider than its eighth: given up). Every map finishes, the cut unchanged;
  E2 killed by my rule (the largest span holding the chatter fires first, 0.724 rad given up); the smallest span should.
  NBS run 3 (`runs/nbs/nbs3.mjs map cut|tworail 16|64`, then `report`; SPN R1276; Tom: "1"): B′ with a floor of 10⁻⁷ rad
  for places with no pieces; two rails still capped (the chattering band 4·10⁻⁵ rad wide, my floor far below it), the cut's
  slow ends marked; D2, D5 not killed, the rest killed. A width cannot tell no pieces from many; a jump count per span can.
  NBS run 2 (`runs/nbs/nbs2.mjs map cut|tworail 16|64`, then `report`; SPN R1273; Tom: "Continue if your still making
  progress"): B′ on PEB's event engine. Cut: no scan, the same 137 jumps from 16 or 64 spans, all 75 of PEB run 5's and 62
  it missed, every piece held by 8 leaves (R1263 shown); two rails capped in a window where a touching pair chatters (C1,
  C2, C5 killed by the engine, C6 by my bound). A place with no pieces needs a rule.
  NBS run 1 (`runs/nbs/nbs.mjs run`, then `report`; SPN R1272; Tom: "Merge and run"): 60 positions, games unchanged; B (the
  whole circle) beats the ghost-ball planner on pots found and made (A1, A2, A4, A5), at 4,001 times the flights (A3 killed,
  my guess); A7 (K is n) killed by the fixed tick's hidden jumps, B′ capped everywhere; its fair test is the event engine.
  R1271 (27 Nov; Tom: "how deep does it go? human continuous reads a continuous tellisicope read of a discrete write",
  "yes, run it and merge"): CDW run 3 (`runs/cdw/cdw3.py`): a chain of reads is one read at h₁ + (h₂ + h₃)/M, a later
  read counting 1/M, the layers uncountable; a pixel layer a write with its own ripple 2e^(−2πh₃/p) and box sinc(πp/M).
  Nothing killed; in *Reads and Writes* §7. Claude's reading, not ruled.
  R1270 (27 Nov; Tom: "search for it, add it to the papers and merge"): CDW and the search in *Reads and Writes* §7
  ("Writes the read takes for a continuum"): the numbers classical, the kernel as the point's geometry in part (harmonic
  measure as subtended angle), the sorting not found (snippet depth).
  R1269 (27 Nov; Tom: "do they pull out the payload/", "we use this for gravity", "both"): CDW run 2 (`runs/cdw/cdw2.py`),
  a row of masses read from u = (a + d)/s and pulled back out: an equal row's ripple 2/sinh(2πu) exactly; uneven masses
  told apart as e^(−πu), recovery failing near ln(1/σ)/π (Q3 slope 0.925 of π at σ = 10⁻⁶, untested at 10⁻³ by my window;
  Q4 shift 2.25 against 2.20), the total mass always back; `gravity-ring.html`'s row. Claude's reading, not ruled.
  R1268 (27 Nov; Tom: "seems to me you can have a SHV sweep of a DHV sweep.   in other words a continuous read heat
  sweeping a discrete write heat.", "yes and merge"): CDW (`plans/cdw-plan.md` + `runs/cdw/cdw.py`, exact, the identity
  known beforehand): the read's heat over writes at the whole numbers sums to sinh(2πH)/(cosh(2πH) − cos(2πf)), the
  writes' discreteness a ripple of about 2e^(−2πH) (0.0037 at H = 1, 3·10⁻²² at H = 8). Claude's reading, not ruled: one
  write a thumb a corner; past it the read cannot tell its writes from a continuum, why the ring needs no N. Not in any paper.
  R1265 (27 Nov; Tom: "The ring is cauchy without cauchy"): the tool ring writes no Cauchy, yet equal turns laid by tan
  give 1/(1 + s²), the turn's heat given, not computed; essay 17 §2.
  R1264 (27 Nov; Tom, of the games page's tool ring: "This is k not n in action"; "it's just not shv"; "This is why people
  conflate shv and dhv, because you can."): K, not N, written in the DHV's terms (tan, atan, a closing); the two forms agree,
  so only what each needs tells them apart. Essay 27 §5.
  R1263 (26 Nov; Tom: "tb allows us to make real the idea that k is n. N is not n."): the count a procedure runs over is
  K (leaves between the world's events), not N (what a scan could fly); NBS gains B′ (no fixed scan, pieces found by halving
  until the K-leaf bridge holds) and A7 (K is n), before any run.
  NBS (`plans/nbs-plan.md`, 26 Nov; SPN R1262; Tom: "Many games use the pool engine", "2, write the plan"): planned, not run:
  the bridge behind games' 9-ball computer (whole circle of aims, legal-pot windows weighed by the hand's error) against
  `ninePlanGen`'s ghost-ball line, on 60 seeded positions; `games.html` read, not changed (`runs/nbs/nbs.mjs`, `GAMES_HTML`).
  PEB run 5 (26 Nov; SPN R1261; Tom: "Merge and proceed"): the full signature (grips' choices, phase ends, side spin's
  end; `runs/peb/peb5-build.mjs` makes `play-trick-event5.html`, run `node runs/peb/peb5.mjs s1|map cut|map tworail`,
  then `report`): 87% of pieces held, most by 6 leaves; S2 and S3's root clause killed, the misses partly jumps the
  1,024-aim grid hides (my set-up).
  PEB run 4 (26 Nov; SPN R1260): an event-driven integrator (`runs/peb/peb4-engine.js`, built into
  `runs/peb/play-trick-event.html` by `peb4-build.mjs`; run `node runs/peb/peb4.mjs q125|map cut|map tworail|map rack`, then
  `report`): the tick's hidden jumps gone, the shot map's edges the table's (a graze a square root); in *Reads and Writes* §1,
  essays 30 §10 and 34 §9. Over the three maps 38% of pieces held (the break 57 of 202); Q3, Q3a (by its letter), Q3b, Q4 killed; run 5 found why.
  PEB runs 2–3 (26 Nov; SPN R1259; Tom: "Merge, then run 2"): the slip's end and the cloth after a contact placed at
  their moments (`runs/peb/peb2.mjs`, `peb3.mjs`); P1 holds, P3–P5 killed: each event the fixed tick rounds is a jump in
  the shot map (largest 1.2·10⁻² → 3.3·10⁻³), more remain; the bridge holds the pieces between the integrator's events.
  PEB (`plans/peb-plan.md` + `runs/peb/`, 26 Nov; SPN R1258; Tom: "Does it work with tangent bridge.", "Yes"): the pool
  engine (`play-trick.html`; the test's slope copy `runs/peb/play-trick-slope.html`, made by `runs/peb/peb.mjs`) on slopes:
  75 shots match the angle path to 6·10⁻¹³ with no trig call (P1); P2 killed by my guess; P3, P4 killed: the shot map's
  pieces carry the integrator's jumps (a slip ended within a tick), not the table's. Run 2 (the slip's exact end) predicted.
  R1257 (26 Nov; Tom: "Add the insights to the papers and essays"): the day's ten results in *Reads and Writes* §9 ("What
  these tests add up to") and §1's table, essay 34 §10, pointers in essays 10 and 16. No new claim.
  R1256 (26 Nov; Tom: "Yes, 1 then 3"): MSR run 3, the tide at twice its own scatter: records window 48 leaves everywhere,
  ratio window none past a day; MSR in *Reads and Writes* §9 ("Measured content behind the dial") and essay 34 §9.
  MSR (`plans/msr-plan.md` + `runs/msr/`, 26 Nov; SPN R1255): measured content behind the dial. Zipf's tail (ranks ~300 to
  30,000, WikiText-103) is ratio content (6 leaves everywhere, the amount not entering); its head is not (Z1 killed). The tide
  gave no verdict (my tolerance below its scatter). Data not committed; sha256s in the plan; read with `python3 -I`.
  R1254 (26 Nov; Tom: "1 then 2"): RAH in *Reads and Writes* §9 ("What the read alone holds") and essay 34 §8–§9. No new claim.
  RAH (`plans/rah-plan.md` + `runs/rah/`, 26 Nov; SPN R1253): the read alone (TBH's bridge) holds exactly the content
  rational in its slopes (50 of 84 monomials, the even-degree ones, 4·10⁻¹³, zero trig calls); what carries √(1 + s²) is
  never held exactly (h^a: N^(−a), post hoc; no h: rings at the rim); the DHV's form holds all. R2 killed by my bound.
  R1252 (26 Nov; Tom: "Merge, then 1 the 3"): `dial-bridge.html`, a bridge behind the dial (see Files).
  R1251 (26 Nov; Tom: "Proceed. What's next?"): FAB and DBR in *Reads and Writes* §9 and essay 34 §9. No new claim.
  DBR runs 1–2 (`runs/dbr/`, 26 Nov; SPN R1250; Tom: "Merge, then run DBR"): behind the dial, a window in ratios holds
  ratio content the same at 10 to 10¹² thumbs, K terms a read, no N, zero trig calls (the K-circle); content with a size only
  in a records window; one bridge over the whole list (Boyd's map) poor everywhere. D2, D2′, D5, D6 killed by my bounds,
  mechanism and thresholds.
  FAB (`plans/fab-plan.md` + `runs/fab/`, 26 Nov; SPN R1249; Tom: "Proceed with B"): the Tangent Bridge's open floor (A.6)
  is proved (Tao 2026, arXiv:2603.21453, any nodes, sharp, by L¹ duality and residues: the completed turn's tools); the
  toy's sharp 8 = 4 × 2 with no angle, π only in the mean; evenly spaced places the least average on the circle, (4/π²)·ln N;
  the rotation no floor alone. F1, F2, F5 killed by my quadrature, code, bound; run 2 not. DBR (`plans/dbr-plan.md`, not run):
  a bridge behind the calendar's dial (`reportbase/calendar`, read-only), a ratio window against a records window.
  R1248 (26 Nov; Tom: "Proceed"): TBH in essay 34 §8 "On the read's hemisphere", README row, `essays.html` card. No new claim.
  R1247 (26 Nov; Tom: "Proceed"): TBH and the Tangent Bridge's own sorting (Appendix A's halves, the energy face, the
  K-window) in *Reads and Writes* §9 "The bridge sorts its own field, and the read's hemisphere" and §1's table. No new claim.
  TBH (`plans/tbh-plan.md` + `runs/tbh/`, 26 Nov; SPN R1246; Tom: "lean on it more to prove the points on our read write
  paper", "Yes"): the Tangent Bridge on the read's hemisphere, line by line through the look (period π) × the azimuth: the
  read's shares exact, zero trig calls; the horizon's antipodes glued, the signed components held only with the back
  hemisphere (the DHV's); the grid finest at the look, the heat's even measure not its grid (Λ 6.4·10⁷ substituted,
  a cusp conjugated). Run 1's P1 killed by my code (horizon unaddressed), P4, P7 by my bound and "exactly"; run 2 not.
  R1245 (26 Nov; Tom: "yes, read them through and write a smaller essay that summarizes the results"): essay 34,
  `papers/essays/34-the-tangent-bridge-in-brief.md`, *The Tangent Bridge, in brief* (a dot-to-dot puzzle): draw's four
  Tangent Bridge papers summarized, nothing rerun; classical, the papers' own, and where the series reads them differently.
  README row ("thirty-four essays"), `essays.html` card, smoke count 34 (not run).
  R1244 (26 Nov; a note on Lie's one-variable classification pasted by Tom, then "Ok"): *Reads and Writes* §12 O8 says
  the sky of space is a surface (of the eight primitive algebras so(3), so(3, 1), sl(3, ℝ) hold the turns; the motion leaves
  so(3, 1), six numbers) and the plane's circle takes Lie's one-variable list (the turns leave out affine, a non-turn motion
  the one-parameter group, PSL(2, ℝ) left, three numbers); local. The note's 3 parameters for space not taken.
  R1243 (26 Nov; a pressure test of §12's open items pasted by Tom, then "yes, if you agree, then merge"): taken where
  Claude agrees (R863). O4: a cross ratio an invariant of maps, not a fourth joining; the partition not taken (R826). O6:
  a pass needs the turn named from the apparatus first and the Cauchy in the direction, not the channels' amounts. O8:
  §0 does not supply SRB's premises. O9 closed: d₁/B an extent; as ticks to come, the observer's bookkeeping bringing in
  a clock, a write (not "a DHV completion"). *Reads and Writes* §12.
  R1242 (26 Nov; Tom: "update the essays"): R1236–R1241 in essay 33 §16 "A read laid over a pull" (CRC, the relay, the
  DHV not gravity's, the two densities, the rock let go), §19's heat-and-paint paragraph and the why; later sections
  renumbered 17–19; README row, `essays.html` card. No new claim.
  R1241 (26 Nov; Tom: "we observe the affects of gravity. dropping a rock from your hand. where is read geometry in
  that", "yes and merge"): *Reads and Writes* §7 "A rock dropped from the hand": the reading s = y/L = (g/2L)·t², one
  standpoint reading g/L per tick², never g; the corner one arm fallen; seen from above, τ = y/ẏ = t/2 from the size
  alone, free of g, size and height; the landing the write; gravity in the paint. Classical parts; the sorting ours.
  R1240 (26 Nov; Tom: "gravity uses both hemispheres, but its not a dhv, gravity has no vantage."; "the cauchy is just a
  word we use for lack of a better one. its just a density. gravity has a density as well, but for different reasons."):
  **gravity's take holds both hemispheres and has no vantage, but is not the DHV** (the DHV a synthesis, gravity a sum at
  a place in the world); **"the Cauchy" is only a name for a density**: the read's (from an even turn) and gravity's (from
  the inverse square) share the form for different reasons. Supersedes R1235's "DHV Cauchy" and its standing rule;
  R1195's and R1234's shared stage read as the same form. *Reads and Writes* §7 "Two densities", "Not the DHV, and only
  a density". **For new writing: say the read's density and gravity's density; never call gravity's take the DHV.**
  R1239 (26 Nov; Tom: "maybe the why is simplification and correctness", "correct, it exists as a synethis, not as a
  vantage."): **the why is simplification and correctness**: a read states the same results in fractions with no limit
  (R974), and gives a standpoint only what a standpoint has; **the DHV exists as a synthesis, not as a vantage** (refines
  R967). Its results are not wrong; correctness is the account's, never different numbers. *Reads and Writes* §1. **For
  new writing: say the DHV is a synthesis, never that it "does not exist".**
  R1238 (26 Nov; Tom: "we have fingers reading fingers reading payload.", "Ok"): *Reads and Writes* §7 "Fingers
  reading fingers reading the payload": stacked fingers one set, heights added, only a + h + c read, the layers
  uncountable, the amount entering once at the matter; a read through a take a sum; matter on a layer's side its mirror.
  R1237 (26 Nov; Tom: "All the research and nothing about read and write?", "yes, add it to §7 and merge"): CRC in
  *Reads and Writes* §7 "A Cauchy reading a Cauchy", its classical lineage (upward continuation, equivalent sources,
  images, Kakutani–Spitzer, Holtsmark) sorted by reads and writes; citations from memory, unchecked.
  CRC (`plans/crc-plan.md` + `runs/crc/`, 26 Nov; SPN R1236; Tom: "A cauchy reading another cauchy.", "Yes"): the read's
  heat (P_a) laid over a plane painted with gravity's take (P_h): one Cauchy, heights adding, the heat-weighted reading the
  pull at the reader's own place, every component; on the line the Cauchy at (X − m₂) + i(a + h + c). Stops: the median
  59% off (a sum, not a read's order), matter between 82%, above 96%; post hoc that matter read as its mirror. Nothing
  killed; classical (Poisson, upward continuation, images). Not in any paper.
  R1235 (25 Nov; Tom: "The observation read is shv cauchy. We observe the gravity, which is itself a dhv cauchy", "That
  means we need separate two cauchies", "yes, add it to the paper and merge"): **two Cauchies, the SHV's (the read) and the
  DHV's (gravity's take at a place)**, one weight per direction used two ways (one hemisphere/both, nothing/the column, add/
  subtract, median/first moment, s ↔ 1/s / u ↔ −u, unmoved/moved, a standpoint/the matter). Revises R1184 and R967: as a
  view the DHV is only drawn, as a take at a place it is gravity's. Observing gravity is an SHV read of a DHV take. A pull
  still not a read; never a Cauchy of amounts. *Reads and Writes* §7 "Two Cauchies". (Rule superseded by R1240.)
  R1234 (25 Nov; Tom: "Describing gravity in terms of read and write separates two very complicated geometries.",
  "yes, add it to the paper and merge"): in the gravity account the read geometry (the stage, the same for every body)
  and the write geometry (the matter's shape, density, size, curvature) meet only in each direction's column; they part
  as two factors per direction, not two problems (a cube's shape returns through the columns), exact only where the
  premise holds. *Reads and Writes* §7 "Two geometries, kept apart". Not new physics.
  R1232 (25 Nov; Tom: "1,2,3,4"): CLM, LGS, LNS in `papers/physics.md` §2.2 and *Reads and Writes in Physics* §6.4.
  R1231 (25 Nov; Tom: "3 then 4"): *Reads and Writes* §7 "Gravity on the stage, in one account" (the place to start on
  gravity), before the record run by run; essay 33 §15, essays 4 and 7, README, `essays.html`, notes on `look-pull.html`
  and `thin.html` and their `demos.html` cards. No new claim.
  R1230 (25 Nov; Tom: "the connection between observation and gravity is potentially very interesting.", "yes, 1 then
  2"): LGS (`plans/lgs-plan.md` + `runs/lgs/`): light's and gravity's inverse squares one premise on one stage (the
  brightness theorem, the column), F = B·D and g = Gρ(4R/3)·D, a ball's g/F distance-free; LNS (`plans/lns-plan.md` +
  `runs/lns/`): a lens reads the column with the pull's law at D = 2. Nothing killed; classical; *Reads and Writes* §7.
  R1229 (25 Nov; Tom: "read write framing is supported when it derives the same results.    its not going to derive new
  phyics, maybe simplified derivation, but not new or different physics.", "yes and merge"): **the framing is supported
  when it derives the same results; no new or different physics, at most a simpler derivation, claimed only where shown.**
  R1228's §7 wording now says support by the same result.
  R1228 (25 Nov; Tom: "seems like this offers great support for the read / write framing.", "yes, add it to the paper
  and merge."): the inverse square is the one law under which a pull, like a read, holds no distance along a direction
  (the amount the only thing added per direction); consistent, not discriminating; a pull still not a read. §7 item (1).
  R1227 (25 Nov; Tom: "I think this is more than sorting, it shows a different derivation path.", "yes"): CLM
  (`plans/clm-plan.md` + `runs/clm/`, exact): "a direction's pull is its column" is equivalent to the inverse square; from
  it, summing directions gives both shell theorems; the outside one alone admits the r law; C2's quadratures killed by my
  numerics. The route is Newton's (Propositions 70, 71; the converse in Wikipedia), so known; the stage adds where it sits.
  R1226 (25 Nov; Tom: "Merge, and update the physics paper"): the gravity thread in `papers/physics.md` §2.1–§2.2 and
  *Reads and Writes in Physics* §6.4 "A pull on the same stage", the abstract, §1.5, Code and data; no new claim.
  R1225 (25 Nov; Tom: "update the essays and demos"): GDI, MVM, LDL, ACC and COS in essays 4 §13, 6 §12 and 7 §7,
  and as notes on `look-pull.html` and `thin.html` with their `demos.html` cards; no new claim, no script changed.
  ACC run 2 (`runs/acc/acc2.py`, 25 Nov; SPN R1224; Tom: "1 then 3"): a pair in orbit, the whole 1PN field, exact at
  rational points: the 7/2 survives (the partner adds G² and velocity terms, no acceleration), the whole equals EIH's
  test-body limit.
  COS (`plans/cos-plan.md` + `runs/cos/cos.py`, 25 Nov; SPN R1223; Tom: "1 then 3"): §7's item (1), exact, nothing
  killed: the occupancy's first moment (projected solid angle) a read's cosine weight with no amount; a pull the same
  integral weighed by each direction's column; for a ball the pull G·ρ·(4R/3)·D at every distance, a cube's not.
  ACC (`plans/acc-plan.md` + `runs/acc/acc.py`, 25 Nov; SPN R1222; Tom: "Merge. Proceed on gravity thread"): §7's item
  (4), accelerated masses, exact retarded fields, nothing killed: a source at rest but accelerating is looked at, and
  pulled by an opposite charge, toward ½aT² along a; its linearized gravity pulls toward (7/2)aT² (seven times); scaling
  moves no direction. Premise: what accelerates the mass is left out.
  LDL (`plans/ldl-plan.md` + `runs/ldl/ldl.py`, 25 Nov; SPN R1221; Tom: "1 then 5"): light's delay past a lens, exact,
  nothing killed: the delay's shape from the images' directions (point mass ½(q − 1/q) + ln q, geometric never less than
  Shapiro; SIS all potential), its size an amount (a counted delay gives the point mass's M, no distance).
  MVM (`plans/mvm-plan.md` + `runs/mvm/`, 25 Nov; SPN R1220; Tom: "Merge and proceed"): §7's item (4), a mass in uniform
  motion, exact: the look points at the retarded place (M1's angle relation killed by my geometry, corrected post hoc),
  a moving charge's field exactly and linearized gravity's pull to first order in β at the present place (M2, M3), no
  direction moved by scaling (M4); post hoc the pull's reversal on the line of motion past β = 1/√3 (known).
  GDI (`plans/gdi-plan.md` + `runs/gdi/gdi.py`, 25 Nov; SPN R1219; Tom: "Merge and proceed with gravity."): §7's open
  item (2) for a ball, a lens and a pair in orbit, exact: directions give places, ratios the sizes (a ball's radius only
  from strength ratios inside; a lens's ring √(θ₊|θ₋|), brightness ratio q²; the SIS's ring the arithmetic mean; a turning
  pair's μ and places from six directions), no mass, no G. D3's q⁴ clause killed by my arithmetic, D7 by my labels.
  R1218 (25 Nov; Tom: "Merge and proceed"): KPL run 6 (`runs/kpl/kpl6.py`): the Rømer delay added to run 5's fit moves
  S2's orbit as little as the check said (R1–R3 not killed); the gap is not the delay either.
  R1217 (25 Nov; Tom: "Proceed with your recommendations"): KPL run 5 (`runs/kpl/kpl5.py`): S2's radial velocities
  with its places choose the paper's node (Z1), give R₀ 8629 pc and M 4.61·10⁶ suns (Z4), and a doubled sky halves R₀
  alone (Z5); they leave the shape where the looks put it (Z2, Z3 killed): the gap is not the missing amount.
  R1216 (25 Nov; Tom: "Merge, then check the frame"): KPL run 4 (`runs/kpl/kpl4.py`): untimed places do not place an
  unseen focus (freed, e wanders on the paper's own orbit); run 4b's timed fit finds the frame small (Y3) and moving the
  orbit away from the paper's (Y1, Y2 killed): not the frame; the radial velocities suspected, untested.
  R1215 (25 Nov; Tom: "Merge and Proceed"): KPL run 3 (`runs/kpl/kpl3.py`): each look's distance to the projected orbit,
  untimed, checked unbiased on the paper's orbit first; on S2 e 0.869, P 16.13 yr, a 119.3 mas (W1, W3–W5 not killed),
  W2 killed (ω 5.6°); the three off 2.4–2.8σ the same way, the frame suspected, unchecked.
  R1214 (25 Nov; Tom: "Merge 509, then 1 and 2"): KPL run 2 (`runs/kpl/kpl2.py`), S2 about Sgr A* (VizieR J/ApJ/837/30):
  V3 not killed (the clock from place a straight line in the observer's years); V1, V2, V4, V5 killed by my untimed conic
  fit's bias (a code check on the paper's orbit reproduces it); V2 also by its letter (four untimed solutions).
  R1213 (25 Nov; Tom: "Merge 509, then 1 and 2"): PHR and FRD in *Reads and Writes* §11 ("A resonance's width",
  "Faraday rotation"), kills and the cable's lesson included; references and Code and data. No new claim.
  R1212 (25 Nov; Tom: "Merge 508, then the cable delay test"): PHR run 6 (`runs/phr/phr6.py`): the delay read off the
  line and removed; Carter τ 37.4 ns throughout (R11), the turn 89.9° (R10), 175 lines pass (R12); R9 killed at 4.0%
  (RES-3 coarse; RES-1 −25% → −0.2%); R13 killed (Fano's phase already without delay). Run 5b's gap was the cable's.
  R1209 (25 Nov; Tom: "Merge 507, then 5b"): PHR runs 5–5b on finer sweeps (`runs/phr/phr5.py`): Carter's one fitted
  resonator R5–R7 killed (phase width 25% under the amplitude's, turn 81°, steady over 50 dB; a cable delay suspected,
  untested); Fano's R6, R7 not killed (2.6%, 91.0°), R5 killed (a 1–3% systematic beyond errors of 0.4%); R8 empty.
  FRD (`plans/frd-plan.md` + `runs/frd/frd.py`, 25 Nov; SPN R1211; Tom: "Merge 506, then Faraday test"): Anderson et al.
  2016's per-channel Q, U (VizieR J/ApJ/825/59, via the CfA mirror): the angle alone gives the rotation measure on 14 of
  15 one-component sources (F1, F2), unmoved by the amplitude (F5); F4 (my angle errors) and F3 (one π slip at
  RM ≈ −711 across the band gap) killed. Not in any paper.
  KPL (`plans/kpl-plan.md` + `runs/kpl/kpl.py`, 25 Nov; SPN R1210; Tom: "Kepler test"): an orbit's clock from looks
  alone, exact, nothing killed: directions and angular size give e and ω untimed, the mean anomaly is position's, the
  observer's ticks give the period in ticks (directions and ticks alone suffice), and Kepler-III scalings move no look
  (a, GM, seconds carried in). Not in any paper.
  R1208 (25 Nov; Tom: "Merge, then run 3"): PHR runs 3–4: one-pole fit of both quadratures, width from amplitude
  alone and from phase alone. The notch 7.3% apart at 1.2σ (R1 killed by its 5% bound); on the vibrating wire 96% of 217
  channels agree within their errors and the phase turns 91.8° across f₀ ± Γ/2 (R2′, R4′ not killed): single-pole
  lines, R362's reading holding on measurement, coarsely (about 6 points a width). Run 3's set 1 void by my code.
  R1207 (25 Nov; Tom: "1 3"): PHR (`plans/phr-plan.md` + `runs/phr/`), is a resonance's line its phase's rate of turn
  (R362)? Q1 exact, not killed; on two open data sets (a vibrating wire, a notch resonator) Q2–Q4 untested by their own
  2% condition, my design at fault (phase about a zeroed background, a derivative at six points a width); run 3, a
  one-pole fit of both quadratures, proposed. And `conic-exchange.html` (see Files).
  R1206 (25 Nov; Tom: "we should expect this idea to be well known if it was known and the well explained in wiki."):
  **a known result is expected in the standard accounts (Wikipedia); absent there, it is not well known.** The orbit's
  aberration likeness "named once, not in the standard accounts" in *Reads and Writes* §7, essay 33 §13, README, card.
  R1205 (25 Nov; Tom: "1 2 3"): the second orbit search (Gauss Art. 8 opened; the aberration likeness in print,
  academia.edu/3832741, abstract only, R1201's "not found" withdrawn); CMU (`plans/cmu-plan.md`, 30 new cases blind: T 2,
  P 15, S 4, M 1, C 7 a designer's choice, O 1; accounts A 30; C1–C4 not killed); ORB runs 6–8 (the parabola's
  lighthouse, the hyperbola's cut Cauchy, the payload on every conic, e ↔ 1/e). *Reads and Writes* §7, §11; essays 17, 33.
  R1204 (25 Nov; Tom: "Yes"): R1203's finding in essay 17 §11 too; plain assessments extend to the essays, R364 and R925
  binding only text submitted for publication.
  R1203 (25 Nov; Tom: "We have found repeatedly that cauchy is misunderstood."; "This is an internal document so we didn't
  need to be careful, just accurate, our assessments can can be modified later."): **the Cauchy is repeatedly
  misunderstood**, read as a law of amounts where every test found the turn's law of directions (LGO, CCA, FLR, GRV/FCL,
  ORB, our own CAH); numbers right, reading wrong, TCF the bound. *Reads and Writes* §11. **In the internal working
  documents (Reads and Writes, SPN, the plans), state assessments accurately and plainly, unhedged; they change with the
  evidence.** R364 and R925 now bind published text only.
  R1202 (25 Nov; Tom: "Record your findings in the read write papers and essays for later confirmations."): ORB and its
  search in *Reads and Writes* §7 item 8 and essay 33 §13 "An orbit" (later sections 14–16), recorded for later
  confirmation, not claimed; README row, `essays.html` card.
  ORB literature (`plans/orb-literature.md`, 25 Nov; SPN R1201; Tom: "Proceed"): the map and β classical; the stage as a
  wrapped Cauchy (McCullagh's closure), aberration's form, composition by velocity addition and stage × r/a not found in
  one search; X4 (aberration expected in print) wrong. No paper changed.
  ORB runs 4–5 (`runs/orb/orb4.py`, `orb5.py`, 25 Nov; SPN R1200; Tom: "Proceed"): the stage's standpoint −β, β = tan(φ/2)
  with e = sin φ; with e = tanh η the anomaly map is a hyperbolic translation by η, aberration's form with speed e,
  composing by velocity addition; stage far/near r_max/r_min. Q1 killed by my code, Q1′ not. R1199: ORB as §7 item 8.
  ORB runs 2–3 (`runs/orb/orb2.py`, `orb3.py`, 25 Nov; SPN R1198; Tom: "We would have to create a payload that gives the
  same results", "Yes"): a two-body orbit as a stage and a payload, exact: even eccentric anomaly gives the direction from
  the focus the wrapped Cauchy of width β centred on the far point; time per direction is that times r/a (the payload);
  its sum is Kepler's equation; the period needs a and GM. P1 killed by my code (sympy), P1′ not. Not in any paper.
  R1197 (25 Nov; Tom: "If we can prove that gravity is cauchy based, then the separation of the heat and the payload must
  also be true. Unfortunately this says nothing about the payload", then "Yes"): **the Cauchy form fixes the heat, never
  the payload**; a theorem for any inverse-square pull; different payloads can pull alike (a point and a shell; the
  inverse problem's non-uniqueness), so a density, shape or depth is carried in. *Reads and Writes* §7.
  R1196 (25 Nov; Tom: "update the essays"): essay 33 brought up to FCL runs 9–12 and R1189–R1195 (new §9–§12; the
  kills §13, "does not say" §14, "what it changes" §15), its README row and `essays.html` card. No new claim.
  R1195 (25 Nov; Tom: "However classical does not distinguish the payload from the heat.    We show that gravity is
  separate from the heat"): recorded. Claude's precision, not ruled: the classical formula has a kernel and a density
  but holds both as gravity's; the runs show the kernel is the stage's heat (the same for a look) and gravity's part
  the paint's (the amount along each direction). Roles apart, numbers unchanged; no judgement of classical work. In
  *Reads and Writes* §7.
  R1194 (25 Nov; Tom: "yes, run the test"): FCL run 12, nothing killed: observation's depth and gravity's are alike
  along the direction and in parallax (two pull strengths a step apart give d/B = 1/(√ρ − 1), no mass), unlike in the
  lay (gravity's flat, half at the matter's middle, no exchange within 0.17, moved by scaling; the look's the thumb's);
  two pull directions cross off a pair's centre by 3(a/d)². Claude's reading: a ratio against an amount. §7 item 7.
  R1193 (25 Nov; Tom: "Observation has it's own version of depth, seems analagous to gravy's depth."): recorded as
  open in §7: observation's depth (how far along a direction, in thumbs) beside gravity's (the column along it).
  R1192 (25 Nov; Tom: "What if cauchy heat for gravity is just the depth, more heart, more depth"; "yes, add it to the
  paper and merge."): **a look takes the front of each direction, a pull takes its depth** (the column along it, GRV);
  the depth is the paint, not the stage's heat. §7's seventh item; three classical cases by hand, no run.
  R1191 (24 Nov; Tom: "merge, and add them to the paper"): R1189, R1190 in *Reads and Writes* §7 as "What the Cauchy
  gives as ways to think about gravity", six numbered insights each with its run. No new claim.
  R1190 (24 Nov; Tom: "The cauchy provides new ways to think about gravity.   Even small insights are valuable."):
  narrows R1184: a way of thinking about known gravity may be said and small insights count; what stays excluded is
  new physics, a mechanism, or calling a pull a read. **For new writing: "a way to think about gravity", never "new physics".**
  R1189 (24 Nov; Tom: "Same results with cauchy framing to classical is a result in it self"): the Cauchy framing
  agreeing with classical gravity is itself a result (as R403, R950, R1062 for the read); judged by what each form
  needs: the pull's shape through a plane comes with no amount. **Do not call an agreement with classical "nothing".**
  R1188 (24 Nov; Tom: "3"): FCL run 11, measured data: no open table found; the Březno railway tunnel's two profiles
  (Blecha and Mašín, read from a figure; predictions after the values were seen) fitted with the Cauchy's curve give
  18.9 ± 2.3 m and 13.6 ± 1.8 m against mid-heights 16.25 and 17.25 m, mean 15.6 ± 1.4 against 16.75; no density
  needed; line and ball curves not told apart; D3 killed in one clause (ball's depth 19.8 m, not below the floor);
  Medford Cave reads 7 ft against 24 ft. The classical depth rule only, to about 12%. §7's item 3.
  R1187 (24 Nov; Tom: "merge, then the subtraction on the read's side"): FCL run 10, nothing killed. A read's one odd
  moment is the heat met below the corner less the heat above (zero on the bare stage; to first order the median's
  shift); a pull is the same parity with amounts, the paint's first moment over two looks back to back; halves subtract
  for a vector moment, add for a scalar; different moments (0° against 8.25°; m → m³ moves the pull, never the count).
  Claude's reading: the read's an order statistic, the pull a sum, gravity on the paint's side (R1098). §7's item 1.
  R1186 (24 Nov; Tom: "merge, 1, 2"): `plans/fcl-literature.md`, a prior-work search: formulas right, attributions
  corrected; "even from a point lands as the Cauchy" is in print for light (Lu 2020; Dupuy et al. 2019), so not ours;
  not found: the gravity statement beside a standpoint's directions, Cauchy closure in lensing, add against subtract.
  FCL run 9 (doubles, scipy; nothing killed): the meeting place of two masses met by the pull's direction alone;
  directions at four places (or with strength ratios, three) give both places and μ in steps; the masses in no ratio,
  as V in no read; one strength in a unit gives only GM. §7's open item 2 answered for two masses at rest.
  R1185 (24 Nov; Tom: "lets add the gravity observations to the read&write paper. Its our internal working paper. In
  future sessions we will try to tighen the connection between observation and gravity."): *Reads and Writes* §7 "Gravity
  on the stage: what has been observed so far" (FCL's runs as a working record: where a pull keeps the read's law, where
  it differs, corners an amount owns, five open items). **The place to start when tightening observation and gravity.**
  The mathematics is known (Poisson kernel, geophysics' depth = half-width, upward continuation, Boole, Letac; from
  memory); the tie to a standpoint's directions not seen, unsearched.
  R1184 (24 Nov; Tom: "not an insight about gravity, but about how cauchy connects observation and gravity."; "add this
  to the read & write paper because its about the read and dmv", read as DHV): the Cauchy is the law of anything even
  over directions from a point, laid on a plane; a look that with no amount over one hemisphere, a pull that with an
  amount over both, summed at a place: neither a read nor the dual hemispherical vantage; a stage, not a mechanism.
  *Reads and Writes* §7 "Even from a point"; essay 33 §11. **Never present FCL as an insight about gravity.**
  R1183 (24 Nov; Tom: "proceed with your recommendations."): **a place with no facing is not a read, nor a second way to
  read; a look and a pull stand on one stage and are different plays** (a pull has no facing, is a sum, moves with
  scaling, carries an amount; its two halves subtract where a read's add). R1173 stands. *Reads and Writes* §7, essay 33
  §10. **For new writing: never call a pull or a place with no facing a read; say they share the stage.**
  R1181 (24 Nov; Tom: "merge, then 2 and 3"): #488 merged; FCL run 7; essay 33, `papers/essays/33-one-stage-two-plays.md`,
  *One stage, two plays: a look and a pull* (a plumb line): GRV and FCL as one essay, exploration, no ruling changed, the
  pull never called a read. README row ("thirty-three essays"), `essays.html` card, smoke count 33 (not run). No paper changed.
  R1179 (24 Nov; Tom: "update the essays"): R1174–R1178 carried through the essays and README (23 files): a number in a
  unit is "an amount", never "a write" or "a writing"; a count "gives" a size. Left for Tom: "temporary writes" (R1048),
  "what is kept is a write" where the keeping is private, R568's wording, the older "writer". Physics paper, demos not swept.
  R1178 (24 Nov; Tom: "geometry  does accept 3 meters though to give it scale, but we are just playing with ratios when we
  do that."): an amount in a unit is the thing over the unit's bearer, a ratio of two writes, moved by the scale test only
  because the bearer is kept outside the scaling; the geometry and the bookkeeping hold ratios only. *Reads and Writes* §7.
  R1177 (24 Nov; Tom: "Yes, update the paper.   what the reader calls the bar is irrelevent to the universe, only the bar
  is relevent."): R1176 carried through *Reads and Writes* (subtitle "what is written to the world"; abstract; §1's kinds
  tables; §7 "The zero: writes and amounts", "A bounce gives its size", "A candle gives its distance"; §11's rule "a read,
  a write, or bookkeeping about them"). **In the paper: a number in a unit is "an amount", never "a write"; a count
  "gives" a size.** The essays, the physics paper and the demos keep the older sense, not swept.
  R1176 (24 Nov; Tom: "if it does not affect the universe in some way, its not a write.   3 meters is booking of of the
  readers."): **the test for a write is the world's; an amount in a unit ("3 metres") is the observer's bookkeeping about
  a write, not a write**; the thing measured is the write, and a unit's bearer others can meet (a metre bar) is another;
  "moved by scaling" needed, not enough. *Reads and Writes* D4, D5, §7, §8. **For new writing: a number never "is" a
  write; say a count "gives" a size in a unit, not "writes" it.** Not swept: the paper's verb "writes its size", its kinds
  tables, §7's opening, the essays, the physics paper, the demos.
  R1175 (24 Nov; Tom: "the write has to have scale.   the write ,must have mass and gravity.   Abstract thoughts are not
  such a thing."; "its just the readers bookeeping, his own."): **a write is a thing in the world with scale, mass and so a
  pull, that other reads can meet; thoughts, counts held and private marks are the observer's bookkeeping, never writes.**
  *Reads and Writes* D4. **For new writing: do not call a convention, a frame, a count or a number a write.** Flagged, not
  yet changed: D4's "an amount put down in a unit", §7's simultaneity "a write", §8's frame "its write".
  R1174 (24 Nov; Tom: "A count does not write to the universe, it is specific to the reader.  A write is to the universe
  and all readers share each others writes."): **a count is the counter's own; a write is to the world, met and shared by
  every read**; a mark that is the counter's alone is no write, a mark others can meet (a tree notched, a flag planted) is
  one (Tom: "if the mark is reader specific, his alone, it is not a write"). *Reads and Writes* D7, §1's table, §5, §9 ("a read
  and a count, both the standpoint's own"). Who Ω and 1/Ω belong to stays open (Tom: "We are exploring that"); Claude's
  reading, not ruled: both the single standpoint's limits, 1/Ω by pointing, Ω by its own count, π the DHV's.
  R1173 (24 Nov; Tom: "Update the paper.  It is about the read, the write should be simplified as need to make points about
  the read"): ***Reads and Writes* is about the read; a write is taken up only where a point about the read needs one,
  simplified as far as that point allows, the passage naming what it left out.** The paper's head says so; §7 "A write's own
  heat: the pull" is the first such passage (a write a point with one mass at one moment, Newton's pulls adding; every write
  has this heat, alike the read's and not the same: every direction, an amount, a sum with a mean). **For new writing: do not
  build out the write for its own sake; never say gravity is a read, or new physics.**
  R1172 (21 Nov; Tom: "yes"): `crosshairs.html`'s H the distance to the pick (the hypotenuse), legs H/√3, readings over
  the leg; nothing moves on the screen, H's number √3 larger; R1164 undone. Probe: pick reads (1.03, 1.00, 0.97), no errors.
  R1171 (21 Nov; Tom: "this elimantes the two derivation paths, the less clean one is logically the correct one."):
  **one derivation, the thumb the hypotenuse, the legs derived**; *Reads and Writes* abstract and §0, essay 26 §7.
  `crosshairs.html` not yet changed.
  R1170 (21 Nov; Tom: "selecting the second point is setting the hypoetnous or radious, not the legs."): **the pick sets
  the hypotenuse (radius), not the legs**; supersedes R1161, restores R1159. Claude's reading, not ruled: readings
  unchanged (G1), R1163's arithmetic with roles reversed. Not yet carried: *Reads and Writes* §0, essays 26 §7, 31 §8,
  `crosshairs.html` (R1164's wording). Bar-steps step 25.
  R1169 (21 Nov; Tom: "so the read geometry is like an apparatus that follows you gaze."): **an apparatus that follows the
  gaze** (the stage recentred on each pick). Claude's reading, not ruled: the gaze the pick; no shape or size (R701, R728),
  following is recentring (not R1116's bouncing ball). Bar-steps step 24.
  R1168 (21 Nov; Tom: "the readers geometry is the same no matter what he does. Say its a stage, and he just moves the
  stage when he picks a new second point."): **one stage, never changed; a new pick recentres it.** Claude's reading,
  not ruled: the move s ↦ s ⊕ a carries the stage onto itself (G4, G5); two stages from two first points place a thing.
  Bar-steps step 23; restates R1107, R1041.
  R1167 (21 Nov; Tom: "scanning a room without moving gives a continuous cauchy heat with a different selected second
  point."): **a scan is a continuous Cauchy heat recentred on each new pick; parallax a new first point.** Claude's
  reading, not ruled: the law unchanged (G4, G5), its centre and paint moving, the near/far overlay with the pick's
  thumb (R703, `crosshairs.html`). Bar-steps step 22.
  R1166 (21 Nov; Tom: "lets keep it abstract without eyes, just the geoemtry.   sweeping the sky is just picking a new
  second point."): **a sweep is picking a new second point from the same first**; Claude's reading, not ruled: picks
  related by composition alone, directions and no place; placing needs a new first point (parallax). Supersedes R1165's
  reading. Bar-steps step 21. **For new writing: no eyes; say points taken and picked.**
  R1165 (21 Nov; Tom: "sweeping your eye across the sky is an interesting type of paralax, but only your eyes are
  moving."): recorded; Claude's reading, not ruled: the eye two points turned (centre of rotation the pivot, optical
  centre the trace ~7.6 mm out), a sweep's chord a baseline (ocular parallax, HTP), placing only to r·sin Δ/ε ≈ 4.5 m;
  the sky a pure turn, directions only.
  R1164 (21 Nov; Tom: "1,2"): `crosshairs.html`'s H = depth/√3 read as R1161's derived hypotenuse (the thumb on each
  leg), not the cube's diagonal; wording only, R1159's flag closed. `parallax.md` §5½ in two points (pivot, trace, the
  thumb); `v-and-h.md` a head note that its items' "bar" means two points turned, the items kept as the record.
  R1163 (21 Nov; Tom: "Yes, the simplified cauchy derivation gives this modeling a great deal of credibility."): **the
  Cauchy is the conversion between the two placements of the thumb** (h² = one slant × one distance; h^(n+1) with n
  readings); GEN run 3, G14, G15 not killed; *Reads and Writes* §0 step 5.
  R1162 (21 Nov; Tom: "yes, explaining the gemoetry is built from one taken point, and one selected point is very
  compelling."): *Reads and Writes* §0 "The geometry of one point taken and one point picked"; "bar" cleared from the paper
  (§3 "The Cauchy, by the two points", §9 "The two points: Ω and 1/Ω"), essays 2, 14, 26 §7, 31 §8, `two-points.html`.
  R1161 (21 Nov; Tom: "Lets explain both derivations in the read write paper and explain why deriving the hypotneous is
  cleaner. is the hypotenous the radious?"): **for the read the thumb is a leg, the hypotenuse derived (cleaner: the
  readings are the legs, all fractions)**; the thumb as hypotenuse kept as what the turn keeps; supersedes R1159 for the
  read; the hypotenuse is the DHV's radius. *Reads and Writes* §0 "A simpler start, and two ways to place the thumb".
  GEN (`plans/gen-plan.md` + `runs/gen/`, 21 Nov; SPN R1160; Tom: "have established the rules, can we now generate the
  complete reader geomety/"): the read geometry derived from R1157–R1159 and the turn, claims G1–G13 first; run 1 G9
  killed by my tolerance, G11 by my code, run 2 G9′, G11′ not; all thirteen stand. Not in any paper.
  R1159 (21 Nov; Tom: "pick a point, that gives you a hypoteinous, and the v1,v2,v3 are derived from that if you assume
  they all have the same extent."): **the thumb is the hypotenuse; the legs v1, v2, v3 derived from it, equal extent
  assumed** (each 1/√3 at the triple corner). R670's √3 and `crosshairs.html`'s H/√3 the cube's, flagged. Bar-steps step 19.
  R1158 (21 Nov; Tom: "it has a v, h and depth in reader geometry, or x,y,z in writer geometry"): the picked point has
  h, v and depth (read geometry; the three thumbs' readings, no unit) or x, y, z (write geometry, amounts in a unit).
  Bar-steps step 18.
  R1157 (21 Nov; Tom: "this is a simpler starting point.    Take any point, from that point pick another point."): **the
  start: any point, and from it another point picked**; supersedes R1153 and R1156 as the start. Bar-steps step 17.
  **For new writing: begin the geometry with "take any point; from it pick another".**
  R1156 (21 Nov; Tom: "A single point creates the complete reader geometry. From that point, pick another point in 3d
  space, any point, assign the distance of your thumb to this point."): one point, you; any other point picked and given
  the thumb's distance. Claude's reading, not ruled: the assignment is the thumb (H its writer's name; the read chooses no H, R1633), the point picked the corner and focus;
  without it, directions and heat but no near or far. Bar-steps step 16.
  R1155 (21 Nov; Tom: "but what if one of those points is you, the pivot point."): one of the two points is you, the
  pivot; Claude's reading, not ruled: the pivot the standpoint, the trace one thumb off, its circle the near field's edge
  (R1116). Bar-steps step 15.
  R1154 (21 Nov; Tom: "That is your h"): the distance kept between the two points through the turn is the thumb, the
  one given length (read as H; in itself 1, its shares h and v as the trace turns). Bar-steps step 14.
  R1153 (21 Nov; Tom: "I don't think it's a bar, it's two points. The rotation of two points is the Genesis of reader
  geometry."): **not a bar: two points, their rotation the genesis of reader geometry**; bar-steps step 13. The bar's one
  carried premise: the distance kept through the turn. **For new writing: say two points turned, not a bar.** Not swept yet.
  R1152 (21 Nov; Tom: "So facing is not what Ai does?", "OK, let's move on from AI."): softmax has no facing; GPA H1's
  split may be only the logits' spread (Φ(−σ), σ ≈ 1.5), a temperature; "a facing of its own" withdrawn. AI thread closed.
  R1151 (21 Nov; Tom: "Ok"): GPA run 2 (`runs/gpa/gpa2.py`), GPT-2 small and medium on WikiText test and *Pride and
  Prejudice*, predictions first: the facing from the query's own zero repeats (half the keys about 6% of the weight, H1),
  the sink 45–50% (H4), no knee (H5); H2 killed narrowly (centred PR 24.06 > 24, medium on WikiText; 10.4–14.5 elsewhere).
  R1150 (21 Nov; Tom: "proceed with 1 and 2"): #481 merged; essay 32, `papers/essays/32-reading-a-record.md`, *Reading a
  record: what attention reads, and where it learns* (a phone keyboard): RAT, SCT, NAT, LNK, GPA as one essay, no new
  claim. README row ("thirty-two essays"), `essays.html` card, smoke count 32 (not run).
  R1149 (21 Nov; Tom: "1"): GPA (`plans/gpa-plan.md`, `runs/gpa/`), GPT-2 small forward only: no knee in distance
  (d^(−0.85), G3 killed); q·k's sign no facing (G1 killed, my set-up); post hoc centred per query, half the keys get 5%
  of the weight; keys centred, 12 of 64 dimensions; 48% on the first token.
  R1148 (20 Nov; Tom: "Yes"): LNK (`plans/lnk-plan.md`, `runs/lnk/`), mutual information by distance in WikiText-2:
  1.25 bits at d = 1, 0.03 at 16; the Cauchy in distance killed (L2); a knee near ten words, steep then about d^(−0.3).
  R1147 (20 Nov; Tom: "Not all links the same, maybe close links are better"): in a record the joins differ, close ones
  may count for more; read as near and far field on the record's order. Proposed: a count of what a word tells at d places.
  R1146 (20 Nov; Tom: "Ai is doing something new, no natural world comparison."): a language model reads a record of
  human writes, no natural counterpart; nature's lead (NAT) bears on reads of a world, not on reading a record.
  R1145 (20 Nov; Tom: "George Washington apple tree is a story about honest, apples and trees. The natural world would
  not care about there connection, AI would."): a story's connections are human writes; a model learns the record's
  joins, nature's reads carry none (Weems's cherry tree, 1806, noted).
  R1144 (20 Nov; Tom: "A rock is stable, not much or any writes going on. Water is not stable, it flows, lots of writes
  going on."): stability is how little a thing writes; read as few changes of state (Claude's, not ruled).
  R1143 (20 Nov; Tom: "The last read reads the last write, the read is continuous, the write is discreet."): a read reads
  what is there now, the last write; "last" the writes' order, the read holding no time (R649, R652).
  R1142 (20 Nov; Tom: "The read just reads, the intelligence is in the write."): the read given, nothing learned in it;
  what is learned is in the writes (keys, values, weights; R1138). Proposed: NAT run 2, the read fixed, learning only in the writes.
  R1141 (20 Nov; Tom: "The natural world figured this out long ago, let's follow its lead"): NAT (`plans/nat-plan.md`,
  `runs/nat/`): exact, the corner's share of a front hemisphere ½, 0.29, 0.0015, 5·10⁻¹¹ at n = 2, 3, 16, 64, softmax's
  1/√d the horizon's rescaling; the eye's task, the given read 100% with no parameters, 19 learned 97%, a 64-wide
  embedding with softmax 67% and 17% with the world shrunk or 1,024 things. B3 killed (wrong side); read-mlp my code.
  R1140 (20 Nov; Tom: "We should be able to train small models to make a geometric point.", "Yes"): SCT
  (`plans/sct-plan.md`, `runs/sct/`), the scale test on a small learner (direction decides, lengths random): the reads
  unmoved at every range, read, front 92%; softmax 53% → 20% and the amount-Cauchy 49% → 29% as lengths widen ×403;
  read, both 47% (a key and its opposite read alike). Nothing killed; a task built for the point.
  R1139 (20 Nov; Tom: "These ideas can be explored without expensive ai training sessions. Others can test these ideas
  at scale."): **no AI training runs; explore by the geometry, point it at AI; others test at scale.**
  R1138 (20 Nov; Tom: "discreetness organizes the writes. Discreteness writes the full Apple … Discreteness does not have
  a hemisphere."): a write is whole, no hemisphere; a facing is a read's. RAT (`plans/rat-plan.md`, `runs/rat/`):
  attention as a read; the read unmoved by key size, calibration level; front only 6.7% behind softmax, back joined
  1.3%; softmax 24% of its weight behind the query. Closed at run 1.
  R1137 (20 Nov; Tom: "1,2,3"): PR #480 merged; the philosophy note's citations checked by a fresh agent (Leibniz did
  not scale the world; Poincaré's thousandfold universe is "La relativité de l'espace", 1906–07, in *Science and Method*
  1908, credited to Delbœuf; smaller precisions); `two-points.html`, §0 as a demo, with a `demos.html` card.
  R1136 (20 Nov; Tom: "finish the note with these open questions and your answers."): the note's §6, two more ChatGPT
  comments (dependence without precedence; inside and outside, not taken, R304, R570) and four open questions with
  Claude's answers, not ruled: mutual within a turn, alternating across turns; no first term, rigidity the premise, a law.
  R1135 (20 Nov; Tom: "write a note about it and add historical context."): `plans/two-points-philosophy-note.md`, which
  is prior, geometry or physics, against Euclid, Leibniz, Kant, Riemann, Helmholtz (free mobility, the nearest match),
  Poincaré, Einstein, Reichenbach, Dingler, Weyl; citations from memory, to check. No paper changed.
  R1134 (20 Nov; a ChatGPT assessment, Tom: "If you agree."): §0 names its premise, the round measure (h² + v² = 1, H
  and V square) from a turn that is a rigid motion and returns (archived OFS 3(g)); the placing of Ω and 1/Ω the
  reading; §0 a generative reading, not a proof that geometry needs no prior structure.
  R1133 (20 Nov; Tom: "it also creates shv and dhv."): bar-steps step 12; the turn of two points creates the SHV (one
  pivot, one hemisphere, two facings) and the DHV (the facings joined, held by no pivot); *Reads and Writes* §0 step 11.
  R1132 (20 Nov; Tom: "do we have a section in the paper that walks through in a plain statement, the full geometry that
  is created by this rotation of two points?", "yes"): *Reads and Writes* §0, "The geometry of two points turned", thirteen
  steps in order from two points to the first write; numbered 0 so nothing is renumbered. No new claim.
  R1131 (20 Nov; Tom: "Add this to the papers and essays.   That all this geometry is consequence of simply rotating two
  points, one point is omega and one point is 1/omega."): **all of the geometry is two points turned, the trace Ω and the
  pivot 1/Ω**; *Reads and Writes* abstract and §9 ("Two points, turned, and all of it", with R1130's derivation), essays
  26 §7 and 31 §8; the stage, the paint the world's.
  R1130 (20 Nov; Tom: "an extent by itself does not have any geometry, its the sweep and the extent that creates the rich
  geometry."; "An extent is just two points.    rotate two points at a pivot creates the universe."): bar-steps step 11;
  **an extent alone has no geometry, the extent and the sweep together create it; an extent is two points turned at a
  pivot** (Claude's note: the stage, the universe the paint, R1119). The worked case under it: the Cauchy from the bar
  alone, the trace's walk per pointing ds/(1 + s²), corner by the exchange, no mean, Ω only the total. Appreciation a
  blog post's judgement, not a paper's (Tom).
  R1129 (19 Nov; Tom: "rotating a bar is similar to parralax, its the motion that creates the writes."): bar-steps step
  10; **the motion creates the writes**; with step 7 (the sweep the read) put to Tom, open.
  R1128 (19 Nov; Tom: "that is a major reframe.    according to this idea, geometry requires physics, and than physics
  requires geometry, etc."): bar-steps step 9; **geometry and physics require each other in turn**; supersedes R852's
  "complete without physics" and R297's "reading is free" as an order. Whether the cycle has a first term, open.
  R1127 (19 Nov; Tom: "so geometry requires a previous write."): bar-steps step 8; flagged against R297 and R852 (H the
  first write?), not ruled.
  R1126 (19 Nov; Tom: "the bar is a write, the sweep is the read."): bar-steps step 7; **the bar a write, the sweep
  the read** (R1039). Claude's, not ruled: the geometry takes both.
  R1125 (19 Nov; Tom: "just being an extent is not enough for the geometry."): bar-steps step 6; **an extent alone does
  not have the geometry, it takes the sweep**; narrows R1119's "intrinsic to any extent" to an extent swept.
  R1124 (19 Nov; Tom: "you have to sweep the bar to create the geometry.   no geometry without the sweep."): bar-steps
  step 5; how it sits with R1119 (the bar has the geometry, does not create it) put to Tom, open.
  R1123 (19 Nov; Tom: "parallax uses the thumb for the bar, so there is a bar actually.   the extent that is created from
  two reads is another extent.    So we now have two extents."): corrects R1122: parallax has a bar (the thumb); two reads
  create a second extent, so two extents. `plans/bar-steps.md` step 4.
  R1122 (19 Nov; Tom: "we need to build out from the bar one step at a time."; "two reads create an extent."; "in paralax,
  there are no bars, only extents."): **build from the bar one step at a time, Tom's steps only, nothing added**, kept in
  `plans/bar-steps.md` (the bar a place holder for any extent; two reads create an extent; in parallax no bars, only extents).
  EYE (`plans/eye-plan.md` + `runs/eye/`, 19 Nov; SPN R1121; Tom: "maybe if we gave the bar eyes, see what happens."):
  where the eye sits on the bar decides what it gives: the pivot directions only (K receptors, no distance), the trace a
  turn made a step (places in bars, a write against the bar), both ends a baseline (best half a bar out, d ↔ 1/(4d)).
  E2 killed by my code (run 2 not), E4 by my factor; classical (HTP, PXC). Discussion note item 23.
  R1120 (19 Nov; Tom: "Something needs to map that geometry to something else, otherwise its just the bar with all this
  amazing geometry but its not mapped to anything."): **the geometry is free; a mapping onto something held (a receptor, a
  mark, a state) is a write**; an eye one such (curved retina, K densest at the look, cortex proportional then log, classical).
  Never say the eye makes the geometry "real" (R900). A falloff test offered, not run. Discussion note item 23.
  R1119 (19 Nov; Tom: "the geometry does not exist, it just the heat map of how the universe paints the hemishpere.";
  "the bar inherintely has this geometry, but it does not create it.  the geometry is free, intrinsic to any extent, any
  extent has this geometry."): **the geometry is intrinsic to any extent; the bar has it, does not make it.** What there
  is: the bar (given 1) and the paint; the full geometry the account of turning, sweeping and holding the bar, of the heat
  map (the same for any universe), the universe deciding only the paint. The inverses are the heat map's (s and 1/s one
  direction counted from either end of the bar); bare reciprocals (Ω and 1/Ω) how it is written. Discussion note item 23.
  INV (`plans/inv-plan.md` + `runs/inv/inv.py`, 19 Nov; SPN R1118; Tom: "Just noticing all the inverses including Omega";
  "Yes. I'm just hunting for deeper mesnings"): exact, nothing killed. The distance overlay (1/π)·sech(ln(d/H)) written in
  x = d/H is exactly the half-Cauchy, the slope's law: the near/far exchange is the facings' exchange, one fixed point (1).
  On Euler's plane the two are perpendicular mirrors (θ = π/4, u = 0) composing to a half turn about the heat's peak (the
  hot spot, R728); they differ in motion (a turn keeps the slope's law, a new thumb moves the distance's median to k).
  Ω and 1/Ω have no fixed point and are not in it. Discussion note item 23; no paper changed.
  Run 2 (Tom: "euler's plane is dhv, what is the shv equivalent/", then "yes"): the SHV's counterpart is the pair (s, x),
  in shares the unit square (1/(1 + s²), 1/(1 + x²)): both corners one point (½, ½), each exchange p ↦ 1 − p, both a half
  turn, no π or e in any map; the thumb rational (q ↦ q/(q + k²(1 − q))), the turn rational only in h and v; both laws the
  arcsine, π its total, in no motion. Euler's plane trades π and e for motions that add; the square keeps fractions.
  Run 3 (Tom: "proceed with the open thread"): Ω and 1/Ω are not a pair of the exchange: Ω the length of the weight
  chart, where the exchange is w ↦ Ω − w fixed at Ω/2 (the corner), 1/Ω the factor making it [0, 1]; as two values (the
  walk over the chord and 1/r) they meet at home. The pairs sort in two: maps on directions (fixed at the corner or the
  tip) and a change of chart (Ω ↔ 1/Ω, fixed nowhere).
  R1117 (19 Nov; Tom: "The bar is denominator in the near field. The near field is how much of the bar."; "Thats a good way
  to discuss parallax."; "Yes."): **in the near field the bar is the denominator, a thing read as d/H, how much of the bar
  reaches it; past the tip the denominators swap, H/d, how much of the distance the bar is**; the two exchanges meeting at 1
  at the trace. For parallax the bar is the half-baseline (the tip the Thales corner, d = B/2): inside a ruler, outside a
  fraction, the far reading the annual parallax itself (the bar 1 AU); the error even about the tip; a ray once H/d is
  under a grain (d ≈ B/ε). A distance in thumbs, had from two looks a bar apart. `papers/parallax.md` §5½; no other paper.
  R1116 (19 Nov; Tom: "I picture the cauchy sphere as bouncing ball, following your gaze", then "No, it's not a correct
  metaphor"; "the correct metaphor is something built out from the bar"; "Why half way? The near field is the bar itself,
  the far field is what is beyond the bar."; "Yes"): **the near field is the bar itself, pivot to trace, one thumb long; the
  far field is what lies beyond the bar.** The bars pivot at the eye and point; gaze moving swings them, nothing travels (the
  bouncing ball withdrawn: it bounces only in units, and gives the read a shape). The "sphere" is the bars' tips, the trace,
  swung every way about the pivot: NFS's S1, one thumb about the eye, the distance median, ½ of the heat; S2 (√3 out, where
  the bars cross) is not it. Item 22 closed. Claude's "halfway" (the trace's Ω/2) was the corner in direction, not in
  distance; halfway survives only in the heat (the bar holds ½). Recorded in SPN, `plans/nfs-plan.md`, discussion note
  item 22; no paper changed.
  Then (Tom: "So the near field is spherical in dhv defined by the bar. The far field is every thing beyond near field
  sphere.", "Yes"): **in the DHV the near field is the ball of one thumb about the eye, the bar swung over all eight facings
  (8Ω); the far field everything beyond it**, with no outer surface (the horizon, never reached); in the SHV no sphere,
  only the bar on every direction read; the split even in heat (½ each), not in size.
  R1115 (19 Nov; Tom: "The cauchy sweep is the bars as cross hairs."; "The three bars as a 3d cross hair is the cauchy
  near field sphere. Where that sphere goes is not entirely clear."; "Yes"): NFS (`plans/nfs-plan.md` + `runs/nfs/`,
  exact, nothing killed). Two places for the one-thumb sphere. S1 about the eye: the distance median on every
  direction, ½ of the heat. S2 about the crosshair, √3 out: rim at r = 1/√2, the homes, the thumbs' exchange partner;
  0.0471 of the heat. Post hoc: S2 lies inside the half-heat region of cos³α·sech(ln d), tangent along one ring (to
  31 digits, unproved). Open; discussion note item 22; no paper changed.
  R1114 (19 Nov; Tom: "The key point is that the bar is one sweep with two ends, that now have a purpose. Extensions to the
  semicircle, circle and sphere are just the bar with 2,4, 8 different sweeps (facings)", "Yes"): **the bar is one sweep
  with two ends; the semicircle, circle and sphere are its joins of 2, 4 and 8 facings** (2Ω, 4Ω, 8Ω), each sweep still
  one bar; a read one bar, the joins the DHV's (R805, R1105). Claude's precisions kept with it: in space a facing is an
  octant and its Ω an area (Girard); facings in different planes do not commute, a loop's leftover what the sphere's
  join adds. *Reads and Writes* §9 after "The bar's two ends"; essay 26 §7.
  R1113 (19 Nov; Tom: "Does the bar extend to calculus", "Yes"): **the bar's two ends are calculus's two halves**: the
  pivot (1/Ω) the derivative, the walk per pointing 1/(1 + s²) in fractions with no limit; the trace (Ω) the integral,
  the arctangent's total, the completion; the bar the fundamental theorem; a bar turned steadily the Riccati equation
  ds/dw = 1 + s² (RIC), its steps exact, its walk the clock. Only the turn's symmetry (s′ = t + s² has no bar). Essay 31
  §8 "The bar at both ends" (later sections 9–11), *Reads and Writes* §1's calculus paragraph. A reading; classical parts named.
  R1112 (19 Nov; Tom: "I wonder if we can describe cauchy in terms of the bar.", "Yes"): **the Cauchy is the trace
  end's walk counted per unit of the pivot's pointing**: walk per pointing 1/(1 + s²) = h², total Ω (the trace), the
  coefficient 1/Ω (the pivot), totalling 1 because the ends multiply to 1; corner the trace halfway, horizon the pointing
  without end, no mean. *Reads and Writes* §3 "The Cauchy, by the bar"; essay 26 §7.
  R1111 (19 Nov; Tom: "If we remove any dhv terms from the cauchy discussion, I bet it cleans up.", "Yes"): *Reads and
  Writes* §3's and §5's Cauchy discussion restated in slopes, shares and thumbs off the look (r), every DHV angle form kept
  only in a marked bracket; numbers unchanged (37.5° → r ≈ 0.77, 60° → √3, 35.26° → 1/√2, 54.74° → √2). Euler's plane,
  the sphere charts, π and e stay the DHV's by nature. Then essays 17 and 2 §9 likewise (the photographer's cos⁴, quoted, kept).
  R1110 (19 Nov; Tom: "The sweep has one face, not the bars ends.   The bars ends are the inside and outside of the
  sweep."; "What traces the quarter turn.  The midpoint of the bar."; "Ignore the six beats, it is clearly wrong"):
  **the sweep has one face; the bar's ends are its inside and outside** (a midpoint clause, withdrawn the same day).
  The six beats (draw's "The sweep and its two faces", reportbase/draw#135) rejected, in no paper; R1017–R1019's two faces
  on H superseded as far as faces go. Open: how Ω and 1/Ω attach to the inside and outside (as path lengths they do not
  fit, every point going Ω times its distance from the pivot; as the trace against the bar and the bar against the trace
  they do). Then (Tom: "But this means the inside never moves,", "Seems like 1."): the inside is the pivot, never moves,
  the standpoint (R450); the midpoint traces the quarter turn as Ω, the outside 2Ω, the inside 0, so 1/Ω only the bar
  against the trace. Then (Tom: "Still wrong. One side of the bar is the pivot, the other side is the trace. Not the
  middle of the bar. Omega than faces the pivot"): **one end of the bar the pivot, the other end the trace (Ω for a bar of
  1, a quarter turn), and the trace faces the pivot**; the midpoint clause withdrawn. Then (Tom: "1/Omega than is the
  pivot"): **1/Ω is the pivot, Ω the trace**, one at each end, product 1; the pivot travels nothing, so 1/Ω is the bar
  against the trace held at the pivot (Claude's, not ruled). Then (Tom: "It's profound because the ends of the bar now
  have a clear meaning. It's not just a bar of 1."): **the bar's ends mean something: one end Ω, the other 1/Ω**;
  supersedes R1032's and R1043's placing of Ω and 1/Ω on the facings. Then (Tom: "Yes, update paper and essays."):
  *Reads and Writes* §9 "The bar's two ends: Ω and 1/Ω", essay 26 §7 "The bar's two ends", a sentence in essays 2 and 14,
  the README row; `faces.html` and the draw explainer not changed. Then (Tom: "Furthermore, this means Omega walks the
  arc, 1/Omega points to it."): **Ω walks the arc, 1/Ω points to it**; supersedes R1032's "π/2 is not walking" for Ω;
  in the same paper and essay paragraphs, essays 2 and 14 reworded. Then (Tom: "Omega than is the radius. 1/Omega is
  the center."): **Ω the radius, 1/Ω the centre**; read as the radius's walking end (the radius as a length is 1, the arc
  Ω). Then (Tom: "The trap is using dhv terms to describe shv."): **radius and centre are the DHV's names for the
  bar's ends; describing the SHV in DHV terms is the trap**; the SHV's words are the trace and the pivot. One sentence
  each in *Reads and Writes* §9 and essay 26 §7. **For new writing: describe a single vantage in its own terms (trace
  and pivot, walking and pointing, slopes), never in the DHV's (radius, centre, angle, circle).**
  R1109 (19 Nov; Tom: "Cauchy is the great kull, leaves K, compresses N at the horizon"): the cull keeps K at every N
  and compresses N into the horizon, nothing cut; the same fact as R1108 (N readings averaged one reading). *Reads and
  Writes* §6 "K and N", §1. A reading.
  R1108 (19 Nov; Tom: "Two cauchy equals cauchy. What in can calculate can do that?", "Put it in read write"): the
  Cauchy averages to itself because the standpoint m + iγ is averaged; calculus's counterpart the mean value property
  (harmonic, holomorphic; the Cauchy the Poisson kernel, Cauchy's integral formula's kernel); Laplace's equation needs no
  N. *Reads and Writes* §1. Classical; the tie to R1107 a reading.
  R1107 (18 Nov; Tom: "the cauchy relation space is the same for all shapes. The stage is always the same, its the
  ultimate invarient."): **the stage never changes**: one relation space for every shape, size and paint; the shape
  changes only the paint and where it lands. *Reads and Writes* abstract ("The stage is always the same"), essay 31 §8.
  R1106 (18 Nov; Tom: "One hemisphere is two facings"): a hemisphere is two facings (toward V, s; away from V, 1/s); a
  read holds one hemisphere and faces one facing at a time; the DHV both hemispheres, four facings (eight in space).
  R1105 (18 Nov; Tom: "Dhv is just 4 facings. Shv is one facing."; "Dhv and shv is Same relation space, different facings.
  Foreground this."): **SHV and DHV are one relation space with different facings**: a read one facing, the DHV four
  (plane) or eight (space) joined; the Cauchy the relation, never the paint, the same in every facing; the count changes
  only the total (Ω, 2π, 4π) and what it brings (periods, clock times, sizes). In space the join adds non-commuting turns.
  *Reads and Writes* abstract, §1, the calculus paragraph; essay 31 §8.
  R1104 (18 Nov; Tom: "We are just showing that shv is very valuable,  can compete with dhv.", "Yes"): **the calculus runs
  show the SHV competes with the DHV** (the same results exactly, fractions, no limit, no N; the DHV needed for the clock
  and totals); identity checks are the evidence, not a weakness. "Competes", never "better". Curvature in a unit a write,
  against the curve's own length or another curvature a read; Newton's Lemma XXVIII cited for ORB. *Reads and Writes* §1,
  essay 31.
  ORB (`plans/orb-plan.md` + `runs/orb/`, 18 Nov; SPN R1103; Tom: "Merge  1 2"): an oscillator's direction steps exactly by
  rational maps, its size λ (√ undamped, e^(−γτ) damped); Kepler's orbit rational in the half-slope, its clock Kepler's
  equation (no small relation, Newton 4–7 iterations). Nothing killed. CLC, RIC, ORB carried into *Reads and Writes* §1's
  "Which mathematics goes with each" (table rows and a paragraph), essay 31 cited.
  R1102 (18 Nov; Tom: "1 2 3"): essay 31, `papers/essays/31-calculus-from-one-standpoint.md`, *Calculus from one
  standpoint: where it needs N, and where it does not* (a car's speedometer and odometer): CLC, R1100 and RIC as one essay.
  README row ("thirty-one essays"), `essays.html` card, smoke count 31 (not run). No paper changed.
  RIC (`plans/ric-plan.md` + `runs/ric/`, 18 Nov; SPN R1101; Tom: "1 2 3"): the Riccati equation, the slope's own
  flow, with constant rational coefficients stepped exactly by rational Möbius maps composing by PYK's rule (κ = −Δ), no N,
  digits growing linearly, the clock time τ(u) the completion; Euler and RK4 N^(−1), N^(−4); s′ = t + s² no one-parameter
  group, no small rational step. Nothing killed. R1100: where calculus needs N (a note in `plans/clc-plan.md`).
  CLC (`plans/clc-plan.md` + `runs/clc/`, 18 Nov; SPN R1099; Tom: "Let's compare shv to calculus."): exact, predictions
  first. Rational derivatives by dual numbers (κ = 0) with no limit, the chain rule the tower; only the first derivative of
  one length on another unmoved by scaling (dⁿy/dxⁿ as k^(1−n)): a slope a read, higher orders and clock rates writes;
  integration leaves the rationals (a log part, ln or arctan, every generic case); the fundamental theorem exact as
  telescoping, the integrand's sum off by 1/n. Run 1's D1, D2, I2 killed by my code, run 2 not. Not in any paper.
  R1098 (18 Nov; Tom: "cauchy is actually the even turn of the shapes center of gravity"): **the Cauchy is the even turn
  about the look; aimed at the shape it is centred on it; the shape's centre of gravity is the density's (a mean, the
  payload's), not the Cauchy's (its centre a median, the corner).** *Reads and Writes* §1. Never give the Cauchy a mean or
  a centre of gravity.
  R1097 (18 Nov; Tom: "shape recovery from a unit sphere … the cauchy itself through the density gradient"): **the gradient
  of representations from the unit sphere to the thing is a density over the fixed Cauchy** (RHO): flat at the unit
  sphere, the shape from ln ρ, never the size; the Cauchy unchanged, the density the payload's. *Reads and Writes* §1.
  R1096 (18 Nov; Tom: "Blueprint is the informal name. Reduce its use."): **say the dual hemispherical vantage (DHV)
  for the view from no standpoint, a representation for something held that stands for a thing, a record for writes kept
  over time; "blueprint" once per paper as the informal picture.** Swept in *Reads and Writes* and the physics paper;
  essays next. File names (`blueprint.html`) and quoted titles keep theirs. **For new writing: not "blueprint".**
  R1095 (18 Nov; Tom: "The apple is the thing itself, the blueprint is representation of it.  A blueprint the size of
  the apple is the apple."): **the thing is its writes (its history, both hemispheres, held by the thing alone); a
  blueprint represents it; a blueprint the size of the thing is the thing.** Any blueprint made is the drawer's record.
  Never call a thing its own blueprint. *Reads and Writes* §1 "The thing and its blueprint", §2.
  R1093 (18 Nov; a ChatGPT note, Tom: "yes, add it and merge"): observation geometry least visible where aimed (second
  order at the focus, growing off the look; negligible over a small field, not absent); not taken: why others miss it.
  EHO (`plans/eho-plan.md` + `runs/eho/`, 18 Nov; SPN R1090; Tom: "maybe we could do that for them with their own data?",
  "yes"): the three layers (observer's geometry, spacetime, emission) sorted on the EHT's own numbers and public data,
  predictions first (Q1–Q7); discussion note item 21. Run 1 on EHT 2017 and 2018 public data (2019-D01-01, 2024-D01-01,
  ODC-PDDL, not committed): the observer's motion exact and negligible (rotation 0, scale 1/D, ≤ 0.05 μas; Q6 killed by my
  sign); the 2017 ring steady to 2.7%; my fit's 2018 ring 7% larger (Q4 killed, cause open); every quantity sorted (Q1).
  Run 2 (`runs/eho/eho4.py`, closures only, gains cancelled): Q8 killed (2017 splits 42 against 47.5 μas), Q9 not killed by
  its letter; the simple ring's diameter carries the emission whichever way it is fitted.
  Run 3 (`runs/eho/eho5.py`, an m-ring of order 3 and a floor, closures only): Q11 killed (2017 spread 25%), Q13 not
  (better fits): more emission structure loosened the size; the clean split needs the subrings.
  PRX (`plans/prx-plan.md` + `runs/prx/`, 17 Nov; SPN R1063; Tom: "Seems like the read write has something new to say
  here.", then "Yes, write the plan and run the test"): which flat sources pair near with far, exact at 40 digits,
  predictions first. The read sees a source only through its edge radius ρ(φ) along each direction of the uniform turn.
  E(d) + E(c²/d) = πL for every d exactly when the law of ln ρ over the turn is symmetric about ln c, the geometric mean
  (P1 cos nφ, P2 odd modes, P4 a disc off its axis at the power of the point √(a² − b²), all to 10⁻⁴¹). A ring with
  ρ₁ρ₂ = c² mirrors instead, E(d) = E(c²/d), brightest at c: a disc seen from outside its rim at the tangent length (P5),
  an annulus at √(r₁r₂) (P6). Mixed modes, the ellipse and the polygons fail (P3). P7 and P8 killed by my 10⁻³ bound:
  the ellipse 8·10⁻⁴, the square 1.2·10⁻⁴, the octagon 1.5·10⁻⁶. Post hoc, every failure is about 0.16 × the third
  central moment of ln ρ. ISX's "complements nowhere" for the square holds only at its half-side; at its geometric mean
  it misses by 1.2·10⁻⁴. R1064 (Tom: "Update the paper and essays with this result."): carried into `inverse-square.md`
  ("Which sources pair"), *Reads and Writes* §7, the physics paper §7.2, essays 4, 23 (§3 now "Which sources pair") and
  28, the README and `essays.html`; "only a round source pairs" withdrawn everywhere.
  R1062 (16 Nov; Tom: "I disagree. If they ever produced different results, that would be the discovery, they won't.";
  "When we consider non human natural processes, I bet we find the same read/write. Read is the ongoing real time
  continuous system dynamics. Writes are the discrete results."; "What is new is the clear eyed sorting of what math goes
  with each."; "Yes"): **what is new is the sorting of the mathematics: which tools a read needs (slopes, composition,
  the exchange and corner, the heat, order statistics, no angle, no π, no unit), which a write needs (counts, amounts,
  sums and means, a size fixed by an amount carried in), and which only the blueprint needs (completions: π, e, totals),
  each placed by a test.** SHV and DHV forms agree wherever both apply; a disagreement would be the discovery (R950), so
  the distinction is judged by what each form needs, never by different numbers (corrects Claude's "it changed no
  prediction" as a weakness). Tom's expectation, untested: non-human natural processes sort the same way, continuous
  dynamics a read (relations unmoved by scaling), discrete results writes (a size an outside amount fixes). *Reads and
  Writes* §1 "Which mathematics goes with each", with the table.
  R1061 (16 Nov; Tom: "1 2 3"): `three-kinds.html` (see its entry under Files), a card on `demos.html`, a link on essay
  28's card.
  FZD (`plans/fzd-plan.md` + `runs/fzd/`, 16 Nov; SPN R1060; Tom: "1 2 3"): the boost's composition rule against Fizeau's
  moving water, predictions first. F1, F4, F5, F6 not killed: the rule's first order 1 − 1/n² (Galilean 1); Michelson and
  Morley 1886's 0.434 ± 0.02 against 0.4375 (Galilean 28 errors off); Fizeau 1851's 0.46 of 0.92, f = 0.500, 14.3% high
  (at the edge of my 15%; no error stated); Zeeman 1915's four colours fit with n read at the Doppler-shifted wavelength
  (Lorentz's term), χ² 0.27 on 4, against 47.5 without. F2 killed by my bound (the second order 1.4–2.2 × 10⁻⁸ of the
  first), F3 by my sign (the dispersion term raises f by 3.1%; I wrote "lowers"), its exact clause holding. Sources read
  primary (C. R. scan, KNAW PDFs; sha256s in the plan); water's n(λ) Daimon and Masumura 2007. Classical (Laue 1907,
  Lorentz 1895); does not tell relativity from Fresnel's drag with Lorentz's term.
  R1059 (16 Nov; Tom: "1 2 3"): PYK carried into essay 28 §3 ("Three kinds, one rule"), *Reads and Writes* §9 (after
  PYT's paragraph) and the physics paper §4.2 ("Three kinds of composition, one rule", [exact]). No new claim.
  PYK (`plans/pyk-plan.md` + `runs/pyk/`, 16 Nov; SPN R1058; Tom: "What's next", then "Yes and proceed with tests"):
  PYT for the other two kinds of composition (CPX's sign κ), exact, predictions first. One rule s ⊕_κ a = (s + a)/(1 − κsa)
  and one identity 1 + κ(s ⊕_κ a)² = (1 + κs²)(1 + κa²)/(1 − κsa)² for turns (κ = 1), boosts (−1: relativistic velocity
  addition, γ² − (γβ)² = 1) and strides (0: Galilean); the boost's identity the turn's at s ↦ is. Each keeps
  ds/(1 + κs²) (angle, rapidity, ds); only the turn's has a total (π), so the Cauchy and π are the compact kind's alone.
  The boost has no corner of equal shares; its exchange s ↦ −s (Doppler k ↦ 1/k) fixes rest, and composition fixes the
  light cone, never reached. Both curves have one rational lattice from a half-slope (7,121 hyperbola points); no
  rational boost closes; only p = 2 keeps either curve. Run 1's K2, K3, K7 killed by my set-up or code, run 2's K2′, K7′
  not; K3′, K3″ killed by my precision and quadrature (the divergence exact: ½·ln((2 − δ)/δ)). Not yet in any paper.
  PYT (`plans/pyt-plan.md` + `runs/pyt/`, 16 Nov; SPN R1057; Tom: "Wow, Pythagoras is powerful for the SHV", then
  "Yes. This seems foundational and supports the point of view or paper has taken. Let's make sure it explored
  completely."): exact, predictions first. From 1 + s² = (c/a)² alone: the shares and the corner; composition multiplies
  sums of squares (1 + (s ⊕ a)² = (1 + s²)(1 + a²)/(1 − sa)², Brahmagupta–Fibonacci, its direction the composed slope),
  so a composed turn is rigid and ds/(1 + s²) the one weight it leaves alone; |w| = 1; every rational direction from one
  half-slope (2,556 points with denominator ≤ 2,000); for n parties the flat screen's law (1 + |s|²)^(−(n+1)/2) (the Gram
  determinant exact, n = 1–4); rational points of the sphere from two half-slopes (62,054). Only p = 2: ℓ₁, ℓ₃, ℓ₄ left by
  one composed step (0.12–0.37), ℓ₂ kept to 10⁻⁶¹. Where it stops: rational half-slopes close only at 0 and 1 (491 tried to
  n = 200), 1/√2 the one root, the total π/2 a completion; the median at the corner needs no total. Run 1's P7 killed by my
  code (sympy left sqrt(det) unsimplified), run 2's P7′ not. Essay 28 §3 "What comes out of it"; *Reads and Writes* §9
  after "Pythagoras, from no standpoint and from one".
  R1056 (16 Nov; Tom: "How about Pythagoras thereom", then "Yes, add it"): *Reads and Writes* §9 "Pythagoras, from no
  standpoint and from one", before "Four identities, one exchange": a² + b² = c² the blueprint's, 1 + s² = (c/a)² and the
  shares the read's, √(1 + s²) the one root, whole-number triangles the rational slopes with rational roots, in space
  1 + s² + s₂² = (r/x)². No new claim.
  R1055 (16 Nov; Tom: "Include tangent bridge in read and write."): *Reads and Writes* §9 "Proved from no standpoint, run
  from one: the Tangent Bridge", after "Run as code": the rebuilding proved in the angle chart (the blueprint's), run in
  the slope chart (the single vantage's) with no trigonometric call, the half-angle the join; the square root, Gauss's
  N and the 2/π where the blueprint comes in; ALG's split in one sentence. No new claim; draw not rerun.
  R1054 (16 Nov; Tom: "Did you include tangent bridge", then "Yes, add it"): essay 29 §7 "The Tangent Bridge: proved
  from no standpoint, run from one" (draw's reconstruction from an even lattice, proved in the angle chart, run in the
  slope chart with no trigonometric call, joined by s = tan(φ/2); the halving's square root, Gauss's reachable N and the
  Lebesgue constant's 2/π the blueprint's), a row in its table, later sections renumbered 8–13; a paragraph in essay 28
  §11. From essay 10 and draw's papers; draw not rerun.
  R1053 (16 Nov; Tom: "Yes, write essay 29"): essay 29, `papers/essays/29-algorithms-from-one-standpoint.md`,
  *Algorithms from one standpoint* (a straight line drawn on a screen of pixels): ALG as one essay, the algorithms sorted
  as essay 28 sorted theorems; the float DDA's 8 misses checked afterwards, all exact ties. README row ("twenty-nine
  essays"), `essays.html` card, smoke count 29 (not run). No new test beyond ALG; no paper changed.
  ALG (`plans/alg-plan.md` + `runs/alg/`, 16 Nov; SPN R1052; Tom: "Let's find more dhv and shv comparisons with classical
  algorithms", "Yes, write the plan and run the test"): classical algorithms sorted as essay 28 sorted theorems, exact or
  seeded, predictions first. Run 1: 15 of 16 not killed. Single-vantage already: Bresenham (exact at 1,061,045 points, a
  float DDA 8 misses), atan2 (the facing and the horizon kept), the median (exact under x³, eˣ, ln), inverse depth (the
  direction at 10³¹⁰ and ∞ where xyz is NaN), rational turns (exact return, digits n·log₁₀ 65; floats 2.9·10⁻¹³ at 10⁵).
  CORDIC composes slopes exactly (C1); its gain ∏(1 + 4⁻ⁱ)^(−½) = 0.6072529350 a completion on the length alone (C2);
  C3 killed: steering by a single slope left gives the table's choices for 891 of 1,000, failing past the quarter turn;
  run 2's C3′, the slope left kept as a pair, 1,000 of 1,000 (targets given as pairs from cos and sin). Completions: the
  DFT's roots rational only for N = 1, 2, 4; the mean filter leaves Cauchy noise 0.969 as wide, the median 0.209.
  R1051 (16 Nov; Tom: "Let's create a new essay that compares the dhv and shv versions of classical math theoroms"): essay
  28, `papers/essays/28-two-statements-of-one-theorem.md`, *Two statements of one theorem* (the theorem list at the back
  of a geometry book): a dozen classical theorems in both forms, sorted whole (rational in the slope: Pythagoras, angle
  addition, Euler's family, Thales, s × 1/s, parallax, the disc's share), only renamed (the Cauchy's total) or not at all
  (completions: the circle's area, Basel, the Gaussian, e); the line NTN and DVA found. README row ("twenty-eight
  essays"), `essays.html` card, smoke count 28 (not run). No new test; no paper changed.
  R1050 (16 Nov; Tom: "Dhv also has a scale problem, at some point the historical record of writes is as large as the
  universe itself. It becomes the universe it records."; "Yes, add it to the papers and essays"): **a complete record of
  writes holds N and every change since (a read holds K); carried through it must record itself, which no finite record
  in the world can, so the only complete record is the world, each thing carrying its own state (R950): a blueprint pushed
  to completeness becomes the universe it records** (Carroll 1893, Borges 1946). A law shrinks it to a rule and a seed
  (TWK runs 15–16; R864); without one it grows with the history (run 17; chaos, CXB). Lagging (R1049) and growing two
  costs of holding the whole from no standpoint. *Reads and Writes* §6 "A record the size of what it records", §7; essays
  16 §11, 22 §13, 27 §11 (an embedding a compressed record).
  R1049 (16 Nov; Tom: "The problem with dhv and why the natural world does not use it is because it's not real time,
  it's historical, it's a record of writes that have occurred."; "Yes, add it to the papers and essays"): **every
  blueprint held is a record of writes that have occurred, historical, lagging, never now; a read is the present, a write
  the past tense (R644, R651), so nothing in nature acts from the dual vantage.** Reconciled with R890/R922 by R887: the
  blueprint whole (the limit) is made by no writes; every blueprint anyone has is a record. A blueprint keeps up only where
  a law in time stands in for the history (a lookup, TWK runs 15–16); with interaction it is a stepped record again (run
  17). The read's now is the now of what arrives, the only now from a standpoint; simultaneity far off a convention.
  *Reads and Writes* §1 "Reads, writes and the blueprint", §7 "A record, and where it keeps up" and the similarity
  paragraph; essays 22 §13, 27 §11 (an embedding a record frozen at its cutoff).
  R1048 (16 Nov; Tom: "Writing is reaching out into the world to touch it. All sorts of temporary writes are needed
  manage that touch"; "That means touch is a version of paralax."; "Yes, add it to the papers and essays"): **a write
  reaches out to touch the world; temporary writes (a look kept, a reach counted, a start marked) manage the touch and are
  over once it gives its number. Touch guided by looking is parallax along the line of sight carried to the end** (the
  walk's strides left reaching zero, the −1 reached by a count); the meeting is the last read, what makes it a touch the
  write (reconciles R538); touch with eyes shut a count, not parallax (R539). *Reads and Writes* §1 and §6 "Touch, the
  walk to the foot"; essays 1, 19 §8, 27 §11 (weights lasting writes, activations and cache temporary).
  R1047 (16 Nov; Tom: "Write an essay on this and a section to the read wrote paper as a point of comparison between shv and
  DHV."): essay 27, `papers/essays/27-one-standpoint-or-none.md`, *One standpoint or none: how alike, in AI and in a read*
  (a "more like this" button): SHD and R1046 as one essay; *Reads and Writes* §7 "Similarity from one standpoint and from
  none" after "A single vantage and the blueprint, side by side". README row ("twenty-seven essays"), `essays.html` card,
  smoke count 27 (not run). No new test; no explainer yet.
  SHD (`plans/shd-plan.md` + `runs/shd/`, 16 Nov; SPN R1045; Tom: "Cauchy works on 3d. Does it work on 4d or greater? If so, could be
  used in AI."; "But AI dimensions are orthogonal. In observation, they share a denominator."; "Yes, write the plan and run
  the test"): readings over one shared h correlate in log at ½ and hold 1/(n + 1) inside every corner at once, against 0
  and ½ⁿ over their own denominators (E1′, E2). Read about a query the shared denominator ranks the front exactly as
  cosine (worked out before the data; E3′), so it cannot beat cosine there; since R1046 (Tom: "Cosine is dhv, so is
  Ai.") cosine is the dual vantage's form (no standpoint, both hemispheres, an angle's function), s = v/h the single
  vantage's, agreeing in front; on GloVe 50d with SimLex-999 and WordSim-353, cosine and
  |s| unmoved when each word is scaled, Euclidean collapsing (D2′), each axis over its own denominator worst (D3),
  embedding directions far from uniform (D4, D5). D1 killed: on SimLex Euclidean edges cosine (0.276 against 0.265).
  Run 1's E1, E3, D2 killed by my standard error and floating-point ties, run 2 not.
  R1044 (15 Nov; Tom: "remove any mention that extents are a third thing on par with reads and writes."): R1038 finished: the disclaimers "not a third thing/kind" removed from *Reads and Writes* D3 and O1, the physics paper's head, the essays README and essay 6; essay 18's three-way sorting (reading / extent / write) on Euler's plane now two (reading, the gaps across had by reads held together, and the write). **For new writing: describe an extent as what it is (a distance in thumbs, had by reading or a count); never set it beside reads and writes, even to deny it.**
  R1043 (15 Nov; Tom: "So the discrete value is the corner"; "That means the inscribed / central sweeps are not correct"; "Yes, remove any mention of inscribed and central sweeps."): **the facings are the near reading s (facing V, V in terms of H) and the far reading 1/s (facing away, H in terms of V)**, meeting at 1 at the corner, where the one reading is the faceless value; **the inscribed and central sweeps are removed** (stated in θ, their rates sin θ/θ and θ/sin θ the blueprint's, 1.1107 and 0.9003 at the corner); Ω and 1/Ω only limits at the horizon. Supersedes R1032's assignment of 1/Ω and Ω to the facings, R1017–R1022's inner and outer sweeps, and every inscribed/central entry above (R273, R284, R328, R332, R450, R454, R889 …), which describe the text before. Carried through *Reads and Writes*, the essays, the physics papers and the demos' wording; `faces.html` reworked to s and 1/s. **For new writing: never mention the inscribed or central sweep.**
  R1042 (15 Nov; Tom: "Near *far =no facing discrete faceless value"): **near times far, s × (1/s) = 1, is no facing, the discrete faceless value of one thumb**; the −1 is the landing points' (they carry the turn); *Reads and Writes* §9, essay 26 §7.
  R1041 (15 Nov; Tom: "Read is the stage, the write is the play"): **the read is the stage, the write is the play**, a picture of R1039; *Reads and Writes* §1, essays 1 and 26.
  R1040 (15 Nov; Tom: "Update the essays"): R1032–R1039 in essays 1, 2, 7, 11, 14, 17, every Sources line ("read and write"), README row 26 and `essays.html`; no new claim.
  R1039 (15 Nov; Tom: "discreteness has no face, I think that is what a write is … That is exactly what reads and writes are."): **a write is discreteness: no face, with scale and size; a read is continuity: no scale, no size, a face.** *Reads and Writes* §1 "Two verbs, two nouns"; essay 26 §1.
  R1038 (15 Nov; Tom: "Remove extent as a third thing beyond reading and writing. Just describe for what it is"): **an extent is a distance in thumbs or steps, reading (two looks held together) or a count; never a third thing beside reading and writing.** *Reads and Writes* D3 "A distance in thumbs", the kinds tables, §11, O1; essay 1; README.
  R1037 (15 Nov; Tom: "Prefer SHV and DHV over blueprint and read."): **for new writing prefer SHV (single hemispherical vantage) over "a read" and DHV (dual hemispherical vantage) over "the blueprint"**, spelled out at first use; refines R887 and R967. New writing only; existing text not swept (Tom: "No, just moving forward.").
  R1036 (15 Nov; Tom: "Gaussian also says nothing about facing, it is entirely a DHV distribution."): **the Gaussian says nothing about facing; it is entirely a dual hemispherical vantage distribution**; *Reads and Writes* §9, essay 15 §5.
  R1035 (15 Nov; Tom: "We don't need to say anything, it just takes a v and an h, no thing about facing in the formula."): **the Cauchy takes a v and an h, nothing about facing**; say nothing tying it to the facings.
  R1034 (15 Nov; Tom: "Cauchy also works on straight lines, the light house"): **the Cauchy is not exclusively inside the circle**; it works on straight lines (the lighthouse). Loosens R330, R454, R579; *Reads and Writes* §1, essays 2, 10.
  R1033 (15 Nov; Tom: "And if you face V and face away from V at the same time, that will result in the non l-facing discrete value of 1 thumb."): **both facings at once leave no facing, the discrete value 1 thumb**; *Reads and Writes* §9, essay 26 §7.
  R1032 (15 Nov; Tom: "Pi/2 is not walking, 2/pi is not readin, they are entirely just your facing. Do you face V or face away from V."): **Ω and 1/Ω are the facing alone, away from V and toward V, never acts** (not walking, not reading); supersedes R802's and R804's sorting by act. *Reads and Writes* §9 "1/Ω is facing V; Ω is facing away from V" and "The thumb, short facing V, long facing away, and whole"; essays 2 §7, 14, 15 §5.
  R1031 (15 Nov; Tom: "I want to explain ehulers from SHV in terms of thumbs."): essay 26 §7 "Euler's identity, in thumbs": a horizontal thumb raised a quarter turn lands +1 → i (corner) → −1 by (1 + is)/(1 − is); near and far readings multiply to −1; e and π the blueprint's cancelling pair.
  R1030 (15 Nov; Tom: "explain continuous and discrete are in terms of thumbs. … Explain the tower, explain no circles needed, no trig, just your thumb."): essay 26 §7 gains continuous and discrete in thumbs, a tower of thumbs, no circle and no trig, any size and amount, and "So, to recap", all before the resolution.
  R1029 (15 Nov; Tom: "when you assignd V to H, you created the near field or proportional space, where H is the denominator. … In the far field, V is the denominator and H the numerator."): essay 26 §7 "Near and far".
  R1028 (15 Nov; Tom: "H represents horizontal. V represents verticle. … The sweep is rotation of our horizontal thumb to our vertical thumb. This is the quarter turn … and it creates your complete geometry."): essay 26 §7 "How one thumb does it".
  R1027 (15 Nov; Tom: "To have a relation, you need two parties. We've assigned H to 1 thumb. … Anyones thumb will do."): essay 26 §7: whose thumb H is does not matter, a child's or a parent's.
  R1026 (15 Nov; Tom: "In shv, the value 1 is one thumb. Thumb = 1."): **in the single hemispherical vantage, 1 is one thumb**; essay 26 §7's resolution (the facings multiply to one thumb) and `faces.html`.
  R1025 (15 Nov; Tom: "You can improve the narrative, I'm just giving the bones."): **Tom gives the bones; write the narrative up, his framing and claims unchanged, nothing added** (narrows R1022). Essay 26 §7 rewritten as one narrative, the absurdity before the resolution.
  R1024 (15 Nov; Tom: "we are creating a complete geometry from one vantage facing one direction, with only 1 thumb."): essay 26 §7 "It gets more absurd" (V known only in terms of H, H one thumb), before the resolution, in his words.
  R1023 (15 Nov; Tom: "all possible relations of H and V sum two possible values. That is absurd, on the face of it."; "I want to create some drama and absurdity before we explain why"): essay 26 §7 "On the face of it, absurd" before the resolution (the facings multiply to 1); the idiom's origin noted as *prima facie*. In essays, set up the absurdity before the explanation where Tom asks for it.
  R1022 (15 Nov; Tom: "Your reframed. Stick with my framing. Omega sweep is all possible H relative to V. The inner sweep compresses, the outer sweep expands."): **keep Tom's framing as he gives it; do not reframe it.** Essay 26 §7 rewritten in his words (Ω sweep every way H stands relative to V; inner sweep 1/Ω compresses, outer Ω expands; three routes; facings multiply to 1; the sphere still H and V plus a degree of freedom); my precisions of R1020–R1021 taken out of the essay; `faces.html` wording to match.
  R1021 (15 Nov; Tom: "Ehulers takes this into the sphere"; "it still just H and V. With another degree of freedom."): essay 26 §7 "Into the sphere: still H and V": the extra freedom the plane the face turns in (the azimuth), Euler per plane e^(uθ), the hemisphere's ½ and 2 with product 1, faces in different planes not commuting (the curvature).
  R1020 (15 Nov; Tom: "Three routes between H and V. The long route Omega, the short route, 1/Omega, and the line itself."; "The two facings multiply to equal 1, that's what every one for gets."): essay 26 §7 "Three routes" (Ω arc over chord facing away, 1 the line with no face, 1/Ω chord over arc facing toward; the short route a ratio, not a shorter path; Ω · 1/Ω = 1 at every point); `faces.html` bars.
  R1019 (15 Nov; Tom: "Make a demo to show this."; "Both stand on H. On facing V and on facing away from V"): `faces.html` (see its entry under Files); essay 26 §7: both faces on H, the central no longer "brought round to V".
  R1018 (15 Nov; Tom: "They finish facing different directions to. Inscribed finishes facing down. Central finishes facing up."): the two quarter-turn faces finish opposite as they start opposite: the inscribed ends facing down, the central facing up. Essay 26 §7.
  R1017 (15 Nov; Tom: "Omega the face is facing away from V at the start H. 1/Omega. The face is facing towards V at the start."; "Quarter turn not half turn. Never half turn."): **a face turns a quarter turn, never a half turn**; both faces on H; Ω the face starting away from V, turned a quarter to its end (central, reached), 1/Ω starting toward V and turned away to a horizon (inscribed, approached); a doubled angle (III.20, W from +1 to −1) the blueprint's measure. Supersedes R233's and R450's half turn; `facing.html` and older text not yet brought to it. Essay 26 §7.
  R1016 (15 Nov; Tom: "New essay about Omega.. discreteness has no face . To flow continuously over discreteness, you need a face."): essay 26, `papers/essays/26-a-face.md`, *A face: Ω, and flowing over the discrete* (a stick along a picket fence): a count and the blueprint have no face, a read is one (the cut giving the projective line home-to-horizon order), continuous over the discrete; Ω the measure of one face, the constants a count of faces times Ω; a face's end exact (landing points to −1 in fractions); order needs a face, counts and sums do not. A reading; README row ("twenty-six essays"), `essays.html` card, smoke count 26 (not run). No new test, no paper changed.
  R1015 (15 Nov; Tom: "the relation has the curviture built in with algebra."; "But than it cancels out with E."): discussion note item 20, a reading: the curvature in s ⊕ a's 1 − sa (one sweep closes; two thumbs' loop leftover per area rational); any split of the half turn composes to exactly −1, its angle total the blueprint's π; π and e a pair that cancels; classically π or exp first, the read's route −1 first. Then (Tom: "Deriving pi and e starting with 1 is more fundamental."; "they are just scaffolding"; "Classical takes pi and e as inputs"): his reading recorded; what supports it, −1 needs no limit on the read's route; π and e inputs to the classical derivation and scaffolding in the identity (essay 20), content where a total or limit is stated for itself (essay 24). No paper changed.
  R1014 (15 Nov; a pasted note, "under what exact conditions … a common operator J with J² = −I?"): CPX (`plans/cpx-plan.md`, `runs/cpx/`), exact: maps commuting with a non-scalar A are pI + qB, B² = (Δ/4)·I, the sign of Δ deciding complex, split-complex or dual (turn, boost, stride); J1–J4 not killed, J5 and J6 killed by my arithmetic; i derived given linear, commuting, orientation-keeping, returning composition, those premises open. Discussion note item 19; no paper changed.
  R1013 (15 Nov; a pasted referee evaluation, `plans/rw-review-5.md`): the factor 1 + iθ/n is not a pure read (it carries √(1 + θ²/n²)); the read is the pair [1 : θ/n], the normalized product the turn alone; *Reads and Writes* §9 and essay 15. Nothing else changed.
  R1012 (15 Nov; Tom: "merge and update the demos"): BLD as notes on `notation.html`, `euler.html` (menu, n reads) and `demos.html`'s notation and Euler cards; no script changed.
  R1011 (15 Nov; Tom: "merge and update the essays"): BLD and essay 25 in essays 2 §9, 15 §6, 18 §7 and 24 §10; no new claim.
  R1010 (15 Nov; Tom: "But he considered it from dhv", then "Write an essay about this result and summarize the result in the read and write paper."): essay 25, `papers/essays/25-counted-toward.md`, *Counted toward* (a ratchet wrench): BLD and the π–e cancellation as one essay, the cancellation theorems the dual hemispherical vantage's; *Reads and Writes* §1 "Counted toward, and where they cancel"; README row ("twenty-five essays"), `essays.html` card, smoke count 25 (not run). No new test.
  R1009 (15 Nov; Tom: "build e and pi, from multiple reads", then "Yes"): BLD (`plans/bld-plan.md`, `runs/bld/`), exact, nothing killed: reads of slope 1/m composed in Gaussian integers pass the horizon at the angle's count (B0), 2N/m → π from above, exactly on the horizon only at m = 1 (B3, Niven); (1 + 1/m)ᵐ → e from below by e/(2m). B1, B2, B5 follow from B0. No count is π or e (R922). No paper changed.
  R1008 (15 Nov; Tom: "when PI and E are in the same equation … they cancel each other.", then "ok"): `plans/discussion-note.md` item 18, no paper changed: e along the turn by a rational fraction a root of unity, along the scale transcendental (Gelfond–Schneider, Lindemann–Weierstrass); rational slopes there only at home, corner, horizon (Niven), +1, i, −1; Lindemann's proof rests on e^(iπ) = −1; the normal law's total self-cancelling, not π against e.
  R1007 (15 Nov; Tom: "yes, proceed"): DVB–DVJ written up: essay 24 §10 "Eight more lists, and where the line is" and *Reads and Writes* §1 "Where π and e are content" (chart laws 335 of 358 on four lists; content held where the judge was clear; the edge moved each time it was named, read as one letter for a direction and for an amount of turn); README row, `essays.html` card. No new test.
  R1006 (15 Nov; Tom: "test on another list"): DVJ (`plans/dvj-plan.md`, `runs/dvj/`): DVI's rule and briefs unchanged on a fresh list (120 of 161 laws, mostly the law of cosines, spherical trigonometry and Euler's formula), predictions first: J1 not killed (chart 92.0%), J2 killed (other 35%: supplements, complements and half turns added to a direction's angle outside a function, which the judge's wording makes other and the restater composes; one worked example), J3 not killed (82.5% against 77.2%). DVI's other side did not repeat. No paper changed.
  R1005 (15 Nov; Tom: "fx and test"): DVI (`plans/dvi-plan.md`, `runs/dvi/`): ranges, whole turns carried as amounts and approximations settled alike in both briefs, a fresh list (120 of 187 laws from ten new Wikipedia articles), predictions first: I1 not killed (chart 97.8%), I2 not killed (other 6.5%), I3 not killed (74.2% against 69.0%), the first list where all three held. Left: 2π/3 as a value or a total, a rapidity as a chart or an amount. Range sentence hardly met (the lister left bare ranges out). No paper changed.
  R1004 (15 Nov; Tom: "test on a fresh list"): DVH (`plans/dvh-plan.md`, `runs/dvh/`): the chart rule on a fresh list (120 of 146 laws from ten new Wikipedia articles), both briefs carrying the same sentences on angle outputs and stated values, the class split hidden from the restater, predictions first: H1 not killed (chart 98.0%), H2 killed (other 30%: angle ranges and a whole turn added, one approximation), H3 killed (86.7% against 77.2%). The chart side held on a fresh list; the leak moved to ranges and turn totals. No paper changed.
  R1003 (15 Nov; Tom: "fix and re-run"): DVG run 2, the restater's brief settling angles given by an inverse function (restated by their slope or share), same list and predictions: G1′ not killed (chart 98.6%), G2′ killed (other 19.6%: inverse-function angles the judge called other, stated angle values, directions from a sine or cosine), G3′ killed (65.0% against 54.2%). The chart side settled; the judge's and the restater's briefs now disagree on what charts a ratio. Not a fresh test. No paper changed.
  R1002 (15 Nov; Tom: "test the chart rule"): DVG (`plans/dvg-plan.md`, `runs/dvg/`): the chart rule on a new list (120 of 207 laws from ten Wikipedia articles; a blind chart judge, a fresh restater, NTX's checker), predictions first: G1 killed narrowly (chart 84.1%; nine Euler angles from a matrix called content by this restater, "the angle is the output", unlike earlier restaters), G2 not killed (other 3.9%), G3 not killed (50.0% against 54.2%). The content side held for the first time. No paper changed.
  R1001 (15 Nov; Tom: "merge and test the sharper rule"): DVF (`plans/dvf-plan.md`, `runs/dvf/`): DVE's sharper entry rule on a new list (78 laws from ten Wikipedia articles; a blind entry judge, a fresh restater, NTX's checker), predictions first: F1 void (13 dir laws, all notation), F2 killed (other 23.1%: rapidity's hyperbolic functions, e^(iθ), a coefficient vector's phase), F3 killed (35.9% against 17.8%). The direction side held (65 of 65 over DVE and DVF); naming the entry beforehand failed twice. No paper changed.
  R1000 (15 Nov; Tom: "Merge and test"): DVE (`plans/dve-plan.md`, `runs/dve/`): the entry rule tested on a fifth list (a seeded 120 of 220 laws from ten Wikipedia articles; a blind entry judge, a fresh restater, NTX's checker), predictions first: E1 not killed (dir laws 52 of 52 notation), E2 killed (other 19.1%), E3 killed (54.2% against 41.6%). Post hoc: the leaks are halves, doubles and complements of angles, angles beside their rates, a stated value. No paper changed.
  R999 (15 Nov; Tom: "Merge and run 4"): DVC (`plans/dvc-plan.md`, `runs/dvc/`): a fourth list rich in directions (119 π-or-e laws from ten Wikipedia optics, crystallography and sky articles, four fresh agents, NTX's checker), predictions first: Q1 untested (no limits), Q2 killed (direction laws 92.4% notation), Q3 killed (amount laws 75.5%), Q4 killed (84.9% against 37.7% predicted). The three-in-five and the tag as predictor fail; post hoc, untested: the cut is where π or e enters, only through a direction's angle or otherwise. No paper changed.
  R998 (15 Nov; Tom: "Merge and run"): DVB (`plans/dvb-plan.md`, `runs/dvb/`): a third list (83 π-or-e laws from ten Wikipedia physics list pages, four fresh agents, NTX's checker), predictions first: Q1 not killed (no limit notation, 89 of 89 on three lists), Q2 void (only 4 direction laws), Q3 not killed (amounts without a limit 10.9%), Q4 not killed (10.8% against 10.6% predicted from the mix). Post hoc: notation where π enters only through a direction's angle inside an amount law. No paper changed.
  R997 (14 Nov; Tom: "Save these results in an essay.   Create a demo that explains."): essay 24, `papers/essays/24-only-a-name.md`, *Only a name* (PIE, NTN, HLX, NTX, DVA as one essay; the cross-table; what stays content; a third list the next test); `notation.html` (see its entry under Files); cards, README row ("twenty-four essays"), smoke count 24 (not run).
  R996 (14 Nov; Tom: "1 2"): DVA (`plans/dva-plan.md`, `runs/dva/`): blind D/A tags on the 189 laws; D1, D2 killed, D3, D4 not; post hoc every limit content, laws relating directions without a limit notation at about three in five on both lists. Carried into *Reads and Writes* §1 and essays 2, 13, 14, 15, 23, narrowing "30 of 82".
  R995 (14 Nov; Tom: "1"): NTX (`plans/ntx-plan.md`, `runs/ntx/`): NTN's rule on 107 standard formulas listed, classed and restated by three fresh agents: 18 notation (16 by my reading), X1, X3, X5 killed, X2 not (0 of 42 limits). Notation carries over for identities among angles and laws with a direction as input; textbook chart laws carry amounts (times, energies over kT, periods in seconds) and stay content. Post hoc, untested. No paper changed.
  R994 (14 Nov; Tom: "Merge and update"): HLX in the physics paper §5.4; PIE, NTN, HLX in essay 23's README row and card; a sentence on `shv.html` panel 4. No new claim.
  R993 (14 Nov; Tom: "Merge and update the essays"): PIE, NTN and HLX in essays 2 §9, 13 §4 and 14 §6 (15 and 23 had them). No new claim.
  R992 (14 Nov; Tom: "Merge and update the papers"): PIE, NTN and HLX in *Reads and Writes* §1 "Where π and e are content" (after "The shape of a law"), essay 23 §8–§9 and essay 15 §6. No new claim.
  R991 (14 Nov; Tom: "merge, and run the holonomy ltest."): HLX (`plans/hlx-plan.md`, `runs/hlx/`), exact, nothing killed: the two-turn, turn-and-stretch and Thomas–Wigner loops, computed from their maps in fractions, give the leftover's half-slope squared rational and equal to laws 89, 90, 92; their angles are notation. With NTN, π or e is content only in limits, charts or totals stated for themselves, 93 and Kepler. No paper changed.
  R990 (14 Nov; Tom: "merge and run the notation test"): NTN (`plans/ntn-plan.md`, `runs/ntn/`): of the 82 laws carrying π or e, 30 carry it as notation (restated exactly in slopes and shares, no transcendental): 10 of 11 projections and identities, 20 of 34 charts, 0 of 32 limits, 0 of 5 holonomy and Kepler; N1–N4 not killed. Where π or e is content it is a limit, a chart or total stated itself, or a loop's leftover. No paper changed.
  R989 (14 Nov; Tom: "merge, than run the PI E tests"): PIE (`plans/pie-plan.md`, `runs/pie/`): 82 laws carry π or e; blind classes chart 34, limit 32, neither 16; T1 (≥ 90% chart or limit) and T2 killed; the 16 are projections (8), holonomy (4), angle identities (3), Kepler (1). Reading, untested: projections and identities are shares in an angle's dress. No paper changed.
  R988 (14 Nov; Tom: "merge first, than proceed with recommendations."): LWS runs 2–3b: the blind re-sort agrees 87% (κ 0.64) but counts P + S 19 (B3 killed; it calls composition rules N), so 15% blind, 26% mine; of the 20 chart laws 18 are bijections and 11 group charts (C3 killed by my code in run 3, C3′ not in 3b): additive ones transcendental (ln, the angle), multiplicative ones rational. No paper changed.
  R987 (14 Nov; Tom: "write a new essay with these results and a summary in the read/write paper and essayss."): essay 23, `papers/essays/23-one-share-and-the-shape-of-a-law.md`, *One share, and the shape of a law* (ISX, RWX, R985, LWS; a reading lamp over a page); card on `essays.html`, README row ("twenty-three essays"), smoke count 23 (not run); *Reads and Writes* §1 "The shape of a law"; pointers in essays 1, 4, 20. No new claim.
  R986 (14 Nov; Tom: "yes, sort the laws."): LWS (`plans/lws-plan.md`, `runs/lws/`): 125 laws of *Reads and Writes* (a fresh agent's list), Claude's sort: chains 23, shared sums 10, neither 92 (L1 killed: 26% against 75%); compositions chains only read as turns between landing points; complements all shared sums; 86 exact checks pass. A change of chart a third common shape, holonomy a chain that does not close (untested). No paper changed.
  R985 (14 Nov; Tom: "read/write and the tower, how the denominator cancels is a nice clean result", then "yes, add it, merge. Explore the idea relative to what a geometric law is."): `plans/discussion-note.md` item 17, no paper changed: a geometric law the chain with its middle denominators cancelled (Euler's −1 a cross-cancellation, tangent addition, the walk, the discs, 4k/(1 + k)²); complements and h² + v² = 1 a second shape, a shared denominator that stays. Claude's, not ruled.
  R984 (14 Nov; Tom: "update the demos"): ISX and RWX as notes on `thin.html` and `shv.html` and their `demos.html` cards; no script changed.
  R983 (14 Nov; Tom: "update the papers,essays and merge"): RWX in *Reads and Writes* §7 ("The same share elsewhere: a crossover and a best point"), the physics paper §7.2, essays 4 §13 and 1 §5. No new claim.
  R982 (14 Nov; Tom: "read/write might be a nice reframe for other physical situations.", then "yes, write the plan and run the test."): RWX (`plans/rwx-plan.md`, `runs/rwx/`), nothing killed: one share 1/(1 + s²) on two charts, the ratio (RC, the disc: s ↔ 1/s a complement, a crossover) and the sinh of the level (collision, matched load, Fresnel 4k/(1 + k)² = sech²(½ ln k), series RLC: k ↔ 1/k unchanged, a stationary best point); pendulum and Kepler the bounce's move (a counted period writes a size with g or GM carried in). Sorting not blind. Not in any paper.
  R981 (14 Nov; Tom: "update the essays as well"): ISX in essays 2 §9, 4 §13 and 20 §8. No new claim.
  R980 (14 Nov; Tom: "yes.   also add it to the read/write paper."): ISX in `inverse-square.md` "From one vantage", the physics paper §7.2 and *Reads and Writes* §7 ("Near and far, one share and its exchange"). No new claim.
  R979 (14 Nov; Tom: "maybe inverse square law has a read/write pair.", then "yes, run the test"): ISX (`plans/isx-plan.md`, `runs/isx/`), exact, nothing killed: a disc's light on its axis is its share 1/(1 + s²) of the hemisphere (s = d/a), the inverse square its far chart, E(s) + E(1/s) = πL, half at d = a; coaxial discs reciprocal (ratio the sizes, product the distance); a square plate has no such pairing (1.0045 to 1.108 πL), the round cap's sin²α + cos²α = 1.
  R978 (14 Nov; Tom: "update the papers and essays with the inverse square law"): R977 in *Reads and Writes* §7 ("A candle writes its distance the same way"), essays 1 §5, 4 §13 and 9. No new claim.
  R977 (14 Nov; Tom: "lets see if the SHV simplification gives any new insights to the law", then "yes and merge"): `inverse-square.md` "From one vantage": the 4π the dual vantage's, the receiver's form (Δ/d)² with no π; the bounce and the standard candle one move (an amount carried in lets a count write a length); a paragraph in the physics paper §7.2. No new physics.
  R976 (14 Nov; Tom: "can we put these SHV ideas together into a small demonstration that shows them in one place?"): `shv.html`, "One vantage", five panels (see its entry under Files); a card on `demos.html`, a link on essay 22's card.
  R975 (14 Nov; Tom: "update the essays with SHV"): R970–R974 in the essays: essay 1 §5 the bounce (the test where a unit enters motion), essay 5 §7 the held hemisphere against a flat screen's 28% and the equal-area disc read as a ball, essay 14 §6 "Run as code" (no trig, no π, simpler in the kinds of thing it needs, simplicity for its own sake, exactness and costs), essay 16 §10 "A world made as needed" (read, rule, writes; no whole to compare with). Essay 22 already had them (R972). No new claim.
  R974 (14 Nov; Tom: "I do think SHV is simpler for certain key things, and that is notable.  Simplicity is a win for its own sake.", then "merge"): *Reads and Writes* §9 "Run as code" says it: for the key things (turning, projecting, picking, walking, keeping) the read is simpler in the kinds of thing it needs, fractions and one square root, no angle, no transcendental number, and that simplicity counts for its own sake. Not "better" overall (R939, R940 stand); simpler, for those things.
  R973 (14 Nov; Tom: "update the papers with the SHV ideas"): R967–R972 carried into the papers. *Reads and Writes* §7 "A bounce writes its size" and "A single vantage and the blueprint, side by side" (what the blueprint is wanted for; a program needs the world held or made, the single vantage an option for building and the account of observing; a world made as needed without end has no whole, the dual vantage cannot be formed, the rule a lookup not a view; a read, a rule and writes for what changed); §8 the held set the whole front hemisphere, a flat screen about 28% of it, the equal-area disc read as a ball; §9 "Run as code" (no trig, no π in the loop, the one square root, exactness and its costs, classical fixes reaching the same ends). *Reads and Writes in Physics* §4.1 the bounce [exact]. No new claim; nothing called better.
  R972 (14 Nov; Tom: "is this a full SHV?", "so would anyone use this, or are the advantages of the DHV to great to overcome?", "so if the world is small, dhv is sufficient, if the world is gallaxy size, dhv is not even an option.", "but I'm wondering if SHV has other advantages, such as simplicity and not needing PI.", then "add this to the essay"): essay 22 §13 "What a single vantage is for" (the held set the whole front hemisphere, the flat screen about 28% of it at ×1, 3% at ×4; what needs the blueprint: unseen action without a law in T, more than one standpoint, editing; at galaxy size a read, a seeded rule and writes for what changed; no trig and no π in the loop, its costs (square roots, digits, step turns, speed) and what it buys (exactness, reproducibility), classical fixes reaching the same ends; the bounce's ticks writing its size); "What it changes" now §14; its README row and `essays.html` card. Stated as results, nothing called better (R939, R940). Then (Tom: "the way i see it, you need the world anyways, so SHV is not required.   but SHV is how things actually work, so its interesting for that reason.", "yes and merge"): §13 closes on it, worded by R939 and R950: a program needs the world held or made (a computer is a writer), so the single vantage is an option for building, not a requirement; it is the account of observing, every read having a vantage, the things carrying their state. Then (Tom: "if your world is generated as needed using lazy ideas, SHV I think is the superior choice.", "well, in this case DHV is not even an option, so it can't even be compared to SHV.", "yes and merge"): §13 adds that in a world made as needed without end there is no whole to hold, so the dual hemispherical vantage cannot be formed and nothing compares with the read; the rule answers one place at a time, a lookup, not a view.
  R971 (14 Nov; Tom: "Lets add things to the demo that push SHV.  How about a bouncing ball."): `sky-city.html` balls at a third of the street crossings (none in the traffic district), radius k = 3 to 5, bouncing to k² every 20k ticks under one pull g = 1/50 a tick² (8A/P² = g), the centre r + 4A·τ(P − τ)/P² exact from T alone (`?balls=0`, menu, a foot cross on the street). Under the crosshair the menu gives what one standpoint reads (2r/d; the height in its own breadths, now and at the top k/2) and `ballCheck`: the world scaled by 4 leaves the slopes at the top and the foot the same fractions, but under the same pull the bounce takes 2× the ticks; the pull an amount, so a bounce's ticks counted write its size (A = gP²/8). Also fixed: at the opening pose the thumb's reach to the tower beside the eye was ≤ 0, H fell to 10⁻⁶ and the page opened empty (on `main` too); now the reach to the point met is used where the centre's is not ahead. C1 0 missing, 0 extra; no trig calls. Hook adds `ballCheck(t, k)`, `held()`, `set({balls})`.
  R970 (14 Nov; Tom: "This is not realistic, what is it?", "It looks like a ball,", then "1"): R969's hemisphere view removed from `sky-city.html` (and its `demos.html` link): a disc with a rim and radial squash reads as a convex ball from outside, R684's "silver ball" again, and gives the read a shape (R701, R728). The flat screen stays the one view.
  R969 (14 Nov; Tom: "Let's continue to improve the city demo with single hemispherical vantage geometry."): `sky-city.html` view V / `?view=hemi`, the whole hemisphere in front on one equal-area disc (radius √(2(1 − cos α)), no trig), rim the horizon, thumbs marked, cursor mapped back; heat flat there; held unchanged. Hook `set({view})`.
  R968 (14 Nov; Tom: "yes, go with your recommendations and merge"): the sky city in essay 22 §12 "A city of both kinds" (loops from T alone, traffic held, C6 killed 156 < 200, size on screen, zoom not H; "What it changes" §13), its README row and card; *Reads and Writes* §7: off the middle, the hottest direction and the thumbs' crossing two points.
  R967 (14 Nov; Tom: "Dual hemispherical vantage is possible, but only as a blue print."): **the dual hemispherical vantage exists only as the blueprint** (drawn, never stood at; no standpoint holds both hemispheres); a read is the single hemispherical vantage. Refines R890's "no vantage"; its rest stands. Tom: "I like the single / dual framing, it is formal not casual.": **prefer "single hemispherical vantage" and "dual hemispherical vantage" as the formal names in new writing.** Then (Tom: "Yes"): carried into *Reads and Writes*, essays 2, 6, 12, 14, 15, 16, the README and the physics paper ("no vantage" for the blueprint now "the dual hemispherical vantage", from no standpoint).
  R966 (14 Nov; Tom: "make the cars bigger"): `sky-city.html` cars 12 × 6 × 3 (were 6 × 3 × 2), held twice as far; traffic gap 16; C7, C8 and C1 hold.
  R965 (14 Nov; Tom: "dont use zoom to change H.   there are still many parts of the ity without cars."): `sky-city.html` wheel, pinch, + and − zoom (Z, grain 1/32 ÷ Z, `?zoom=`), never H; a loop car on every block; small cars held only near at ×1. Hook `set({zoom})`.
  R964 (14 Nov; Tom: "could you make the crosshairs follow the cursor?"): `sky-city.html` crosshairs at the mouse (middle without one); pick, H and the heat's centre on the ray through it; the thumbs stay the look's frame; hook `set({cur})`.
  R963 (14 Nov; Tom: "can we use two fingers to move?", then "1"): `sky-city.html` two fingers dragged together fly (up forward, across sideways), spread or closed set the thumb; the first 12 px decide.
  R962 (14 Nov; Tom: "add support for QEZCX. moving around fowards and backwars is to slow."): `sky-city.html` W and S four strides a frame, Q and E turn, X up, Z down; places still exact.
  R961 (14 Nov; Tom: "add fills to the buildings and cars. I should not be able to set the crossed thumbs on a building behind another building."): `sky-city.html` filled (front faces, far to near), the crosshairs only on the nearest drawn thing (the followed thing no longer kept behind another); hook `hits()`; what is held unchanged.
  R960 (14 Nov; Tom: "1. yes,  2. skyscripaers and exterior elevators 3. lets try both"): `sky-city.html`, CTY (`plans/cty-plan.md`, `runs/cty/`): an original sky city (towers from cells, exterior elevators, loop cars from T alone, traffic that reacts with its state stepped and ghosts), held by the read's heat; run 1 C1–C3, C5, C7, C8 not killed, C4 (run 1b) not killed, C6 killed (one level look 156 < 200). Hook `window.__skyCity`. A card on `demos.html`. Not in the flying page.
  R959 (14 Nov; Tom: "yes"): `thumbs-walk.html` shows the rule directly: no fade (`?fade=1.3` turns it on) and no glides (`?glide=1`); the menu states the one assumption (g ∝ 1/√heat, the count only roughly constant: level looks 425–446, sky about half), the √3 a conversion, 1/32 and the near cut chosen. Held unchanged (427 at opening, 0 missing, 0 extra). Supersedes R953's and R946's defaults.
  R958 (14 Nov; Tom: "remove the  0.4 delay for the crosshairs.   lets not add hacky code, keep it simple as possible with the papers math."): `thumbs-walk.html` drops the 0.4 s wait (focus and H), the special H glide and `?dwell=`: the focus is the scale under the crosshair, H the reach to it, both staying with nothing there. **Keep demo code to the papers' math, no extra timing or rules.** Supersedes R952.
  R957 (14 Nov; Tom: "yes, use cauchy, this demo should showcase the math of the paper."): TWK run 20: `thumbs-walk.html` keeps each thing by the read's heat where it stands, b ≥ g·d with g = (1/32)·√cosh(ln ρ)/cos^(3/2) α, ρ = d/(√3·H); nothing behind the look; `?heat=0` the per-scale focus. H waits 0.4 s for a new thing and glides over 0.4 s. Runs 20–20c: R1 killed (looking up at sky), R2b killed (ground and eye height), R3 killed then by my measure, R4 0 missing/0 extra at every pose; level looks 425–446 held. Hooks `heat()`, `onScreen(t)`, `behindHeld()`, `marginOf(t)`.
  R956 (14 Nov; Tom: "I focus on an object, and a bunch of other objects become visible, then I lose focus and the all disappear again", then "yes"): `thumbs-walk.html`'s focus is sticky: with nothing under the crosshair it stays (before, it fell back to the eye height's scale); only a thing of another scale held 0.4 s or the thing followed moves it; `?glide=0` the old way. Looking up at the sky after resting on scale −1: 0 of 2,153 lost, against 462 the old way.
  R955 (14 Nov; Tom: "1, then 3"): TWK run 19 (`runs/twk/run19.mjs`, `run19b.mjs`), 16 hard squares on a torus, exact: run 19's D1 killed by my code (fractions compared as "[object Object]"), 19b nothing killed: with equal masses the law in T goes at the first contact mixing other components, all 16 off every free path by T = 40, only the x and y velocity component multisets kept; masses 1 and 2 lose those too; equal masses keep 4 digits, unequal reach 25–32. One dimension was special. Not on the page.
  R954 (14 Nov; Tom: "1, then 3"): TWK run 18: run 17's two rings on `thumbs-walk.html` (`?rings=0` hides them; ring time tick/6): the equal ring drawn from T alone, the masses-1-and-2 ring stepped exactly, red once off every free path, the menu's "things that touch"; read = stepped at 40 times, off 0 → 2 at T = 5.005 → 16, 173 contacts, 21 digits by T = 400; held things unchanged. Hook `rings()`, `ringCheck`.
  R953 (14 Nov; Tom: "1, then 4"): `thumbs-walk.html` draws each held thing by its margin past the keep line, b/(g·d), faint at 1, full at 1.3 (`?fade=`, `?fade=1` cuts), so a focus change dissolves (966 things switched at once without, 4 by half or more in a frame with; 0 missing, 0 extra; what is held unchanged). Essay 22 brought up to runs 15–17 and R946–R953 (§10, §11; "What it changes" §12), its README row and card.
  R952 (14 Nov; Tom: "Objects some times disappear when I pan slightly and then they appear again for no reason"): `thumbs-walk.html`'s focus followed the crosshair, so a slight pan across a thing of another scale moved every grain and swapped 400 to 1,500 things at the keep line (44 of 120 one-step pans); now a new focus is taken only after 0.4 s under the crosshair (`?dwell=`), at once for the thing followed; `?glide=0` keeps the old step. 0 missing, 0 extra against a made blueprint.
  R951 (13 Nov; Tom: "Yes", to testing R950's guess that interacting things need their state held): TWK run 17 (`runs/twk/run17.mjs`, exact, event by event), 16 balls on a ring colliding elastically against the free law x_k + v_k·T: equal masses, the set of places the free set and ball k at rank W(T) + k mod N exactly, nothing kept (Jepsen 1965; the rank derived first); masses 1 and 2, the law broken at the first unequal contact and the balls off it 2, then all 16 by T = 400 (spreading by contact); momentum and energy exact. Nothing killed. So interaction is not the line; a law in T (integrable) is, and without one the state to keep spreads. Not on the page.
  R950 (13 Nov; Tom: "The geometry of classical and reader is mostly the same so not surprising there is overlap.   Classical is idealized, reader is how things work actually.", then "yes, record it"): the read and the classical treatment share the geometry, so they agree wherever both apply (TWK runs 8–16 matched to the digit); expected, not a discovery. Worded by R900 and R939, without "actually" or "better": the blueprint is the idealization that holds the whole at once, from no vantage; a read always has one. From runs 15–16: where a read alone runs out (independent unbounded motion, likely interaction) each thing's state must be held; on the page a stored list, in the world no list but the things themselves, each carrying its own state (a write: a thing with a size and a state, among the things met), which the read meets as paint. So: the read takes the geometry free, the things carry their state, no one holds the whole. Recorded only; no paper changed.
  R949 (13 Nov; Tom: "give each thing its own velocity", then "Own loops", of three ways offered: own loops, straight flights with lifetimes, velocity families): TWK run 16 on `thumbs-walk.html`: each mover flies its own rectangle about its home cell (own sides, axis or diagonal heading, direction round, speed m/4 of a step a tick, phase), its place at tick T exact from ((T + phase)·m mod 8(A + B))/4 alone; the read looks at the cells within scan + 3 of the eye, nothing stepped or stored. Against every mover stored and stepped: 0 missing, 0 extra, places exactly equal, still, walking and from T = 10³⁰; 35,833 cells every tick (1.23 × run 15), 166 to 175 held, 95 to 106 distinct velocities; the stepped list 4,184 movers and 836,800 steps over 200 ticks. Ground unchanged. Straight flights forever not done: the cells to look at would grow with T. Hook adds `moverVelocities()`.
  R948 (13 Nov; Tom: "Proceed", to testing motion): TWK run 15 on `thumbs-walk.html`: boxes in the sky at every scale, each scale at one rational velocity, a mover's place C₀ + V·T exact at tick T (60 a second, T pauses, `?movers=0`, `?time=0`, `?tick=`); the read scans the cells about eye − V·T, nothing stepped or stored. Against every mover stored and stepped one tick at a time: 0 missing, 0 extra, places equal exactly, eye still, walking and from T = 10³⁰; 29,085 cells scanned every tick, about 165 movers held; the stepped blueprint 3,477 movers and 695,400 additions over 200 ticks. Ground unchanged (2,195). Shared velocity per scale only. Hook `moversNear()`, `moversAgainstStepped(o)`, `moverSteps()`.
  R947 (13 Nov; Tom: "Can you add touch suppprt"): `thumbs-walk.html` takes touch (supersedes R930's "desktop only"): one finger drags the look as the mouse does, two pinch the thumb (fingers apart, a larger thumb, held as the wheel holds it), and on a touch screen a pad bottom left: hold ▲ ◀ ▼ ▶ to walk (W A S D), ×8 for eight strides at a time, G, B and H as the keys; the menu gains buttons for U, P, n, k and c, and fits a phone's width. Checked in headless Chromium as a Pixel 7: holding ▲ half a second walked 5 units, a drag turned 40 and tilted 20 half-slope steps, a pinch doubled H, a tap on G halved the distance; no page errors. Mouse and keys as before.
  R946 (13 Nov; Tom: "its not smooth and jumps when i select a new object."): `thumbs-walk.html` made smooth: the focus glides to a new thing's scale (time constant 0.12 s, `?glide=0` keeps the step) and so does the thumb's colouring; what is held is kept while the eye stays in its cells (a turn or a new grain only filters it again, a stride only shifts it), and the screen's axes are built once a pose. In headless software rendering a frame standing still 33 → 19 ms, turning 37 → 22 ms, walking 37 → 24 ms. What is held is unchanged: 2,195, 4,264 and 8,654 at densities 1, 2, 4 as in run 13, 0 missing and 0 extra against a blueprint made and along a 40-pose seeded walk, the two ways within 10⁻¹² px. Runs 1–14 had the step: rerun with `?glide=0`.
  R945 (13 Nov; Tom: "1, 2, 3"): TWK runs 13–14 on `thumbs-walk.html`: n doubles the things a cell (`?dens=`), k holds K near 2,100 by the read's own count (`?kfix=`): held 2,045–2,108 at 1 to 16 things a cell, a stored blueprint 35,013 × D, 0 missing against a made blueprint; c draws one walk the page's way (0 trig calls) and a classical way (2,400 sines and cosines), the pictures within 2.4·10⁻¹² px, both on a signed grid of cells. Hook `density()`, `twoWays(seed, n)`. Essay 22 brought up to runs 7–14 and PWL.
  R944 (13 Nov; Tom: "yes", to the exact return): `thumbs-walk.html`'s heading is one whole number N of half-slope steps (q = 2m half turns, ky = N − 256m in [−128, 127], the seam at the half-slope ±1 exact), nothing rounded: 100 of 100 seeded walks retraced come back exactly, no trigonometric call (TWK run 12; PWL run 3: the integer heading also returns, by a sine table). Old links with odd q and ky ≠ 0 open a slightly different heading.
  R943 (13 Nov; Tom: "we don't need to declare anything, show it.    the blueprint does not scale to the universe."): `thumbs-walk.html` shows it: U takes the eye ten times farther out; the menu (O) gives a blueprint stored from the start to there, its cells counted exactly and never made (10⁵² at 10²⁶ units, 6·10²¹⁰ at 10¹⁰³), beside the 28,700 to 29,100 cells the read scans at every distance; hook `toHere()`, `outTenfold()`. Show results rather than declaring them.
  R942 (13 Nov; Tom: "If a read matches the blueprint, that is a win, overall, because the read does not need N."; "engineered solutions … use trig and need both hemisphers, so those engineerd solutions always hit a wall.", then "yes"): PWL (`plans/pwl-plan.md`, `runs/pwl/pwl.mjs`): plain float pipelines break where their formats say (float32 ~10⁵ units out, float64 ~10¹⁴, turns drifting, the 24-bit depth buffer); with classical fixes (floating origin on a 64-bit sector index, re-squaring or an integer heading, reversed-Z) no wall to 10¹⁰⁰ but choices of width, none due to trigonometry or the hemispheres (W not killed); `thumbs-walk.html` passes by holding digits and has its own wall, the eighth-turn rounding (93 of 100 long walks a step off on the way back). The match without N is a win over the stored blueprint, not over classical streaming.
  R941 (13 Nov; Tom: "1 2 then 3"): TWK runs 9–11 (`runs/twk/run9.mjs`, `run11.mjs`): along 300 poses of three seeded walks the read held exactly what a blueprint made about the eye holds (0 missing, 0 extra) and drew it to 4.5·10⁻¹³ px on the screen; the walks found that **B could take the eye below the ground**, fixed (G and B stop first); a stored blueprint's cells 4 times a doubling of its side, 5.46·10⁹ for scales −8 to 8 over the 6,000 square, the read 29,085 at the start and 10¹⁰⁰. D2, D2b, C2 killed by my bounds, C3 barely a test. Hook adds `walkTest(seed, n, half, drawn)`, `buildCount(R0, lo, hi)`, `cellFormula(R0, lo, hi)`; `againstMade(half, drawn)` also compares segments.
  R940 (13 Nov; Tom: "let others make those statements.   lets actually prove it with undeniable results."): **the demo states results, not judgements**; `thumbs-walk.html` says nothing about better, worse or nature. TWK run 8: the read holds, thing for thing, what a blueprint made from every cell holds for the eye by the same rule (0 missing, 0 extra), out to 10¹⁰⁰ units, storing nothing; P on the page runs it; hook `againstStored()`, `againstMade(half)`. G2, G4 killed (my bound; my set-up). For new writing: say what was shown; leave "better" and "not needed" to readers.
  R939 (13 Nov; Tom: "the blueprint view is not better, if it was, we would find it in nature.   we don't."): **the blueprint is not better than a read**; no observer in nature has the view from no standpoint (R890). Supersedes R938's "the god's-eye view is better" ("not needed" stands); `thumbs-walk.html` no longer says it. For new writing: present neither as better; say what each does and does without.
  R938 (13 Nov; Tom: "the point of the 3d demo is not show that the reader has superior math.  Clearly, the god's eye view is better, who would not want god's eye.    Rather it is to show that it is not needed."): **`thumbs-walk.html` and essay 22 show that the god's-eye view is not needed, not that a read's mathematics is superior; the god's-eye view is better.** Then (Tom: "lets focus on the demo, not the papers for this."): shown on the page, not written into the papers: the menu's "the blueprint beside it, the god's-eye view" (O, `?god=1`) stores every thing at scales 0 to 8 in a square 6,000 units across (N = 35,013 from 83,840 cells), draws it as a map beside the view with what the read holds (K about 2,100) in teal; the read holds nothing the blueprint lacks, most of K at scales the blueprint does not store, and past its edge the blueprint has nothing while the read's view is unchanged. Hook `blueprint()`, `besideBlueprint()`. For new writing: never present a read as better than the blueprint; say what it does without.
  R937 (13 Nov; Tom: "1", to holding things by their size on the screen wherever the eye stands): TWK run 7 on `thumbs-walk.html`: the cull works from the exact eye (BigInt cell indices, the hash unchanged under 2⁵³ and extended past it, each thing's centre an exact fraction, everything drawn, picked or culled worked out from the eye: the classical floating origin, in exact arithmetic). Before, the page hung at 10¹⁵ units out (the cell index past 2⁵³); now the same counts held (about 2,000 to 2,200), the same checks and slopes of 22 to 26 digits 10¹⁰⁰ units out and a millionth of the size there, the eye's place taking 101 digits; at 0, 10⁵ and 10¹² the world exactly as before. D1 killed (1,997 kept at 10¹⁵ against my 2,000; the scan depends on the focus's scale; my set-up at 2⁻²⁰ without `?below=40`).
  R936 (13 Nov; Tom: "lets keep improving this demo and then write an essay about what we learned about the classical / reader distinction."): `thumbs-walk.html` gains G (half way to the thing under the crosshair) and B (back to twice as far), exact along the line to its centre, the thing followed kept while under the crosshair, and a panel "a read and a write, by the digit"; hook `approach(n)`, `backOff(n)`, `digits()`. TWK run 6, a check: four halvings leave every pair slope the same fraction, four presses of B put the eye back exactly, the eye gaining a binary digit a halving. Essay 22, `papers/essays/22-god-mode-and-a-vantage.md`, *God mode and a vantage: what a walk on whole numbers showed* (a map pinched on a phone): TWK runs 1–6 and R930–R935 as one essay, the blueprint god mode tied to its count, the read holding K from somewhere; what is classical (level of detail, streaming, rational turns) and what is ours (the share law, no count entering) stated. A card on `essays.html`, a README row ("twenty-two essays"), the smoke test's count 22 (not run).
  R935 (13 Nov; Tom: "reader math says nothing about N, other than there is an N, we just only ever know K of it.", then "yes, add this to the papers and essays and merge."): **a read says nothing about N except that there is something to read; it holds K of it.** N a count (R896), so whether the world comes counted is the blueprint's question; a program making the paint passes the count to a rule the read never asks for a total; what scales is whatever has a vantage, the read scaling and the write paying by the digit. *Reads and Writes* §6 "Something to read, and K of it" (with TWK runs 4–5's share across scales); essay 16 §10.
  R934 (13 Nov; Tom: "yes, this is the ultimate proof …"): TWK run 5 on `thumbs-walk.html`: each scale's grain √cosh(k·ln 2) at k scales from the focus, so it holds its Cauchy share sech(k·ln 2); scales below 0 (`?below=`, default 8), `?share=flat|cauchy` (default cauchy), cell keys that do not repeat, dyadic coordinates made exact; the focus the target's scale, else the eye height's; the near cut, the stride and the re-anchor grid shrink with the focus. About 4.5 times the focus scale's count in all, whatever the scales held (up to 40 above or below); the view 2⁻²⁰ deep the same view; readings take no more digits at depth, only the eye's coordinates do. C8, C10 killed by my bound and my reasoning. Claude told Tom it is not a proof of advantage over classical (the cull is classical; the share law and no N are ours) and not purely theoretical.
  R933 (13 Nov; Tom: "merge, than 4"): TWK run 4: `thumbs-walk.html`'s world at every scale (`?levels=`, default 8; cells and things ×2^j), a thing kept when its breadth is at least 1/32 of its distance (in squares), the same 44 cells scanned each level; about 480 kept a level at every level and pose, cells scanned 6,077·(L + 1) wherever the eye is, none below the grain kept or missed; the work by levels, not by extent (classical LOD). C5 killed by my set-up (no target at the default look). Hook adds `cull()`; the menu's "what is held".
  R932 (13 Nov; Tom: "yes,remove the trig."): `thumbs-walk.html` has no trigonometry in turning, projecting, picking or walking. The look is held as whole numbers (q quarter turns, half-slopes ky/128 and kp/128); a drag or an arrow steps a half-slope; an eighth of a turn passes to the next quarter by tangent subtraction, rounded; the screen's half-width a slope of 6/5; rings through rational points; the sky a ball normalized. The hook's `trigFree(steps)` counts calls: 0 over 300 steps (TWK run 3). atan stays only in the Ω shares (K3). Params now `?q=&ky=&kp=`. Tom's point that engines need the whole world in memory was answered: they stream and generate (open worlds, seeded worlds); what is the series' own is holding things by size on screen whatever N, which this page does not yet do (it holds a fixed radius of cells).
  R931 (13 Nov; Tom: "what about the tower and scaffolding", then "yes"): TWK run 2 (`plans/twk-plan.md`, predictions committed before the change). On `thumbs-walk.html` the frame is recomputed from one current turn each pose, so its denominators stay bounded (the tower's middle terms cancel); the eye was a running total of strides along every heading, scaffolding never taken down. Now at each change of heading the eye is put down on the nearest point of the 1/16 grid (a write; only the exact path back to the start is lost, which no reading uses); `?anchor=0` keeps every heading in it. A seeded walk of 200 legs: re-anchored, the eye's denominator at most 6 digits and the target's slopes 10; not re-anchored, 102 digits by leg 50, 129 at most, slopes 136; K1–K8 hold in both. A1–A3 not killed. Post hoc: without the re-anchor the digits level off near 128 because whole-degree yaws give about 107 distinct half-slopes.
  R930 (13 Nov; Tom: "I want to see the math in action with the 3 thumbs and omega, 3d cauchy and the simplifed euhler's identity. Lets talk about how we can make that rigorous, and let the user walk around looking at his environment."; then "new page, use omega, flat screen default, walking with w a s d. No support for mobile, desktop only."): `thumbs-walk.html`, plan `plans/twk-plan.md` (TWK), committed before the page. A first-person wireframe on whole numbers: vertices integer points made from ground cells, the three thumbs the columns of a product of rational turns (half-slopes p/q), the look their diagonal (the crosshair the triple corner), W A S D strides of 1/4 along a rational heading, the flat screen square to the look by default with the heat 1/(4Ω(1 + r²)^(3/2)), every word behind the menu, desktop only. For the thing under the crosshair, checked in exact BigInt fractions: the three pair slopes multiply to 1 (K1); w(s)·w(1/s) = −1 and |w|² = 1 per pair (K2); scaling the world moves no slope (K4); a straight walk lowers the reach along the look by the same amount each stride, and two looks a stride apart give the strides left (K5); changing the thumb moves no slope (K8). In floating point: the shares of each pair's sweep out of Ω, s and 1/s adding to Ω (K3), the heat's total 1 (K7); statistically a seeded sky's shares within r, 1 − 1/√(1 + r²) (K6). Run 1: all hold, no page errors. Ω used on this page at Tom's request. Not in the flying page.
  R929 (13 Nov; Tom: "1 and small things", to Claude's option 1, "find the z" in a third domain): WND (`plans/wnd-plan.md`, `runs/wnd/wnd.py`), ASOS one-minute wind at six US stations (DSM, OKC, DEN, MSP, BOS, SFO), October 2026, from the Iowa Environmental Mesonet; plan and predictions committed before the fetch. The fluctuation in each hour's mean-wind frame named as the turn, z from half A's covariance as in SMN. All three killed: W1 (heavy amounts at 3 of 6), W2 (the ratio 0.03 or more from the Cauchy at half A's z at 4 of 6; DEN 0.028, BOS 0.029 under), W3 (loudness moves the direction's law by 0.061 to 0.113 at all six). Post hoc: the quiet hours fluctuate about 1 kt, the data's step, and depart furthest; the ellipse nearly round. The turn cannot be named in these data, so by R719 the sorting says nothing about the wind; not a third domain. Wind or instrument open (fast sonic data would tell). Also: essay 21 §9's "Two limits" cites CXB's numbers (R928); FDZ's plan marked closed.
  R928 (13 Nov; Tom: "4", to Claude's option of checking where essay 21 §9's reading of chaos ends): CXB (`plans/cxb-plan.md`), exact and seeded, predictions committed before any run: the sweep picture (a chart with constant stretch) exceptional only (λ = h_top at r = 4 and for Chebyshev T₃), generic chaos (r = 3.7, 3.8, 3.9) with λ < h_top, so no such chart; digits spent at λ/ln 2 bits a step in both. Run 1, nothing killed: λ = h_top = ln 2 at r = 4 and ln 3 for T₃ (the chart identity to 5·10⁻⁶¹); at r = 3.7, 3.8, 3.9 λ falls short of h_top by 0.027, 0.036, 0.044, so no constant-stretch chart; the parting step within 3% of p·ln 2/λ at all twelve (r, p) points. The sweep picture of chaos is the exceptional maps' only; R927's sorting holds for chaos in general. Classical; no paper changed.
  R927 (13 Nov; Tom: "seems to me that chaos is not a property of the universe, its an artificat our measurement.", then "put it in the essay."): essay 21 §9, Claude's sorting of it: **the stretch is the rule's (its rate unmoved by scaling and by how carefully anyone measures); the unpredictability is the write's, a start put down to finitely many digits running out under the stretch.** Kept, from Claude's reply: in a physical system the start can never be written whole (thermal and quantum motions below any record, lifted by the stretch, Lorenz's butterfly); chaos's other marks (mixing, a broad spectrum, an attractor's fine structure) are the stretch's and measurable; that a run spends its digits at the rule's rate holds for chaos in general (Kolmogorov–Sinai entropy, Pesin's equality), classical. Not said: that chaos is or is not a property of the universe (R900). No other paper changed.
  R926 (13 Nov; Tom: "i think our reframe of euhlers identity is quite interesting.   I wonder if it would be useful for first person games.", then "yes"): FDZ (`plans/fdz-plan.md`), depth laid on Euler's circle with the corner at the crosshair, tested as a renderer stores it; plan and predictions committed before any run. Run 1: F5 not killed (16-bit fixed point: the turn about the focus 4.40 times finer than log depth and 318 times the standard buffer at the focus, finer than log within 2.16 nats); F1 not killed; F2, F3, F4, F6 killed by my set-up (a binade edge at g = ½; a 1% tolerance past |u| ≈ 12.5 where cells are wide; a width test on a distance to a cell edge). In binary32 the turn is coarser than reversed-Z at the focus (and the shader's own atan worse still); the signed Cayley q = (x − 1)/(x + 1) is up to 120 times finer than reversed-Z near the focus and coarser past about 1 nat, but needs signed depth, which WebGL clamps. Post hoc: the GPU (headless WebGL2, SwiftShader) stored what the arithmetic says at 35 of 40 points, the misses the shader's float32 log and atan. So the reframe pays in 16-bit depth, not in 32-bit floats.
  R925 (13 Nov; Tom: "Genuinly new results are hard, require doing actual measurements yourself."; "this is just our working document for iteration and truth seeking.    that kind of calibration can be done when we publish."): after SMN, Claude's reading that the tests mostly reproduce known results by another route (classical arithmetic, the sorting ours). **Reads and Writes is a working document for iteration and truth seeking; how its results stand against known work (interpretation or new result) is calibrated when something is published, not in the working text.** No standing paragraph added; tests on open data go on as checks the sorting could fail.
  R924 (13 Nov; Tom: "Yes", to SMN run 2): SMN run 2 (`plans/smn-plan.md`, `runs/smn/smn2.py`), the 1–4 Hz band alone at six new GSN stations (IU.CCM, RSSD, TUC, COLA, KIEV, ULN), week 2026-10-01 to 10-08, predictions committed before the fetch: N1b not killed (amounts heavy-tailed at 5 of 6; CCM Gaussian), N2b not killed (the ratio within 0.03 of the Cauchy at half A's z at 5 of 6; KIEV 0.038), N3b not killed (loudness moves the ratio by under 0.03 at 5 of 6, both parts met at 4: |x| moved 10 to 70 times as much). With run 1's 1–4 Hz: 8 of 9 stations, two weeks, four continents. Post hoc: KIEV directional, CCM a steady Gaussian pair (not checked against sources). Not carried into the paper's O6.
  R923 (12 Nov; Tom: "Proceed", to Claude's offer of a second test of "find the z"): SMN (`plans/smn-plan.md` + `runs/smn/smn.py`), *Reads and Writes* §12 O6's second domain: ambient seismic noise at IU.ANMO, KONO and HRV (EarthScope FDSN, formerly IRIS; one week, 2026-09-01 to 09-08; sha256s in the plan), predictions committed before the data. The direction of horizontal motion (BH1 : BH2) named as the turn, z = m + iγ from half A's covariance (the elliptical ratio, classical). N2 not killed (the ratio within 0.03 of the Cauchy at z in 4 of 6 station-bands); N1 killed (heavy amounts only in 1–4 Hz, not in the microseism band); N3 killed (the direction moves with loudness in all three microseism bands; in 1–4 Hz it stays, 0.007–0.025, while the amounts carry kurtosis 60–30,000); N4 empty by my set-up (the undone angle and the ratio are one statistic). Post hoc: the 1–4 Hz band is a scale mixture in the amounts with the direction holding its turn's law; the microseism band is directional, so no turn to name. Not carried into the paper's O6.
  R922 (12 Nov; ChatGPT's note on O3 pasted by Tom, Claude's reply, then a second ChatGPT note pasted by Tom ("Put those three edits in as R922")): *Reads and Writes* §12 O3 settled by R890 and R891: **the blueprint is neither a kind beside D1–D7 nor their sum; no reads or writes, finite or carried to a limit, make it**. Not taken from the note: the blueprint as "the limiting description obtained when a count of reads is carried to n → ∞" (against R890), and "Ω and e" outside the boxes (π and e, R915). O3's "the circle first and Ω second" fixed to π (R915). §1 after the table: the blueprint is not one box, its amounts in a unit in the top-right, its completed ratios (π, e, the one-length circle) outside the table. The same pull request, from the note's Item 6, checked: four references cited and missing added (Gosset 1908, Borel 1914, Boole 1857, Ulam and von Neumann 1947; Gosset and Boole checked against Crossref, Borel and Ulam–von Neumann (an abstract) as usually cited, not checked); three stale cross-references fixed (O4's 120° and §9's wedge numbers to §8; §9's arrays per facing, which pointed at the archived OFS, to essay 10 §2); every "§N, heading" reference in the paper checked against its section, none wrong.
  R921 (12 Nov; a ChatGPT note pasted by Tom on maps, orders and τ in §1's two-by-two table, Claude's reply, then Tom: "Yes"): *Reads and Writes* §1's table relabelled: **continuous and unmoved is reading: a read, and what reads held together give, an extent or a map; discrete and unmoved is a count or an order, descriptions kept in writes.** A map stays not a read (R827) and an order not a count (D7, O4); a sentence after the table says so. Not taken from the note: τ's ticks to come as a count; a count describes writes made, and no future tick is one, though it rests on a count's premise (the steps go on alike). §8's τ sentence and O9 sharpened to say so; what kind the ticks to come are stays open. The D5 × D6 table left as it was (it does not sort continuous from discrete). The same table in essay 1 §1 and *Reads and Writes in Physics* §1.1 relabelled to match.
  R920 (12 Nov; a ChatGPT note pasted by Tom on "Four things", Claude's option C, ChatGPT's endorsement with drafts, then Tom: "Yes, if you agree"): *Reads and Writes* §1 "Four things": **from a distance a bounded thing's rim is one direction inside the observer's read, not the horizon; the central sweep is the read from the bounded thing's own centre (Euclid III.20's pivot), its end reached at a point, e^(iπ) = −1, Ω the limit a count of its arc tends to; the observer at a distance meets that −1 only by walking to the rim (§6, "Two ways to arrive").** Corrects the bullet's "read each other by the central sweep … its rim reached at a point" (R797's wording), which gave the distant observer an end its read does not have. R889 kept: both sweeps are reads. Not taken from ChatGPT's drafts (R863): "the blueprint's measure Ω reached there" (R913, R915), e^(2iΩ) (R916), and "the central sweep reaches that rim" said of the distant observer. Also the table's central row, the paragraph after it, and §9 "Reading is 1/Ω; walking is Ω" ("from the bounded thing's centre, facing its rim"). Essay 12 §2's bullet brought to match; no other essay or demo had the wording.
  R919 (12 Nov; Tom: "proceed", to Claude's offer of GRD on more animals): GRD run 2 (`plans/grd-plan.md`, `runs/grd/grd2.py`), Waaga, Agmon, Normand et al. 2022 (Zenodo 6200517, CC BY 4.0, sha256 in the plan; four rats, Neuropixels), the method run 1's, predictions committed before the data: P1b not killed (adjacent modules 1.383 over three rats, in the √2 band; with run 1, 1.402 over five); P3b not killed for the first time (sd log₂ λ₁ 0.231 against sd log₂ ratio 0.064 over five animals); P4b not killed; P2b killed by its count again (a third module over 0.6 of the 1.4 m arena in most rats). Read from the .mat files (the .npy would need unpickling). The dimension untested.
  R918 (12 Nov; Tom: "its fine.  I find it easier for somethings, not for other things, so its just a preference, not a rule."): after OMP run 1: **Ω or π in *Reads and Writes* is a preference of writing, not a rule and not a claim**; Ω where Tom finds it easier, π where not (R916's split stands as that preference). No further run of OMP (the half-against-whole reading not taken up). Nothing in the paper changed.
  R917 (12 Nov; Tom: "ok, lets turn our attention to more tests.", then "1"): OMP (`plans/omp-plan.md` + `runs/omp/`): is R916's "Ω where it helps, π where not" a fact about where π comes from? Predictions committed before the list. 41 standard results with π as one monomial c·π^k, gathered by a fresh agent from its own knowledge (every constant checked to 10⁻¹²); a second fresh agent, blind to Ω and the metric, classed where π enters (Q one quarter turn 5, T whole turn 27, L whole line or half turn 9); Ω "helps" when the size of c² drops (H(c²·4^k) < H(c²)). **Void by its own condition (O3: Q under 8).** Scored anyway, not as a verdict: Q helped 60% (O1 needed ≥ 80%), T ∪ L 39% (O2 allowed ≤ 20%): on this list the factor of 2 Ω removes does not follow the quarter turn as judged blind, and the quarter turn is rare in standard results. Post hoc, untested: the helped constants are means or shares over half of a range (Buffon's 2/π, the semicircle law, |sin| over a half turn, the Gaussian's half-line moments, the odd sums), the hurt ones totals over a whole (2π, 4π, √(2π), the standard Cauchy's 1/π). No paper changed; R916 stands as a choice of writing, not a tested law.
  R916 (12 Nov; Tom: "yes, thats a good compromise.   use omega when its helpful, use pi when its not."): **In *Reads and Writes*, Ω where it helps, π where it does not.** One sweep is written in Ω (the half-Cauchy (1/Ω)/(1 + s²), the thumb's share and its limit 1/Ω, the arc in thumbs Ω, the corner Ω/2 each side, e^(iΩ) = i, tan(kΩ/K), Wallis, the odd sums ½Ω², the wedge's 1/(Ω(1 + a² + b²)^(3/2)), the four and eight facings 4Ω and 8Ω); a whole turn, a whole line and the classical statements keep π (Euler's e^(iπ) = −1 and (1 + iπ/n)ⁿ throughout, the standard Cauchy and Poisson kernels 1/π, the flat screen's 1/(2π(1 + r²)^(3/2)), the Gaussian's 1/2π and √(2π), the ellipse's πHV, π^(n/2), the circle's 2π and π, periods 2π and π, Student's t heights 1/π, 2/(π√3), 8/(3π√5), the parallax γ(d) + γ(a²/d) = π, the spherical Cauchy D²/4π); and π stays where the blueprint's own number is meant (R915). Settles R915's open question and R911's flagged choice (Euler kept in Ω), both reversed. The opening paragraph states the rule. π in the paper 31 → 91, Ω 136. **For new writing in *Reads and Writes*: Ω for one sweep, π for whole turns, whole lines and classical statements quoted.**
  R915 (12 Nov; Tom: "proceed", to Claude's plan: read *Reads and Writes* through to see how the Ω trial works out, bring §9 to R913, update essay 21's card): a read-through by a fresh agent (read-only) of the whole paper after R911's pattern conversion. **No formula was numerically wrong** (every converted constant checked against its classical value). The finding that mattered was semantic: in about twenty sentences Ω had inherited π's role (completeness, both hemispheres, no vantage, "the blueprint's number"), against the opening paragraph and R913. Fixed by one rule, stated in the opening paragraph: **π is written where the blueprint's own number is meant (both hemispheres at once, the turn completed) and where a classical statement is quoted by name; Ω and 1/Ω where a read's or a count's limit is meant.** So π is back in §1's "π and e belong to neither box" and "π is the turn completed", the blueprint's limit (π, e), "π and e are the blueprint's", "π held whole", "π with the direction, e with the distance" (heading restored), Euler's alternation ("π the turn completed"), the identity's member "that carries π and e", O3's completed join; and "the blueprint's number/measure" for Ω, 1/Ω became "the limit it tends to / approaches" (§1 "Reads, writes and the blueprint", "Four things", "Words used throughout", §7's hemisphere's 2 and ½, §9's sorting, "The constants have owners"). The central sweep's "Ω, reached" now says the end is reached at a point and Ω is the limit a count of its arc tends to. §9 "What is free, and what Ω costs" brought to R913 (a read's share tends to 1/Ω, a count to Ω, neither reaches; what neither encounters is π). π's count in the paper 13 → 31. Essay 21's opening and Sources say the paper is now written in Ω; its README row and `essays.html` card describe the version with the kit and the chaos section. **Claude's reading of the trial, for Tom**: Ω reads better wherever the text is about one sweep (the half-Cauchy, the share of the thumb, θ/sin θ → Ω, Wallis, the odd sums ½Ω², tan(kΩ/K)), worse wherever the classical object is a whole turn or a Gaussian (2ΩHV, (2Ω)^(n/2), √(4Ω), 1/2Ω for Student's t, and e^(2iΩ) = −1 for Euler, the worst). Not done, left to Tom: whether Euler's identity and the Gaussian keep e^(iπ) and 2π as quoted classical forms.
  R914 (12 Nov; a fresh referee evaluation of *Reads and Writes* pasted by Tom, no words of his own; `plans/rw-review-4.md`): by R863 Claude took what it agrees with. A real error of mine fixed: §9 said every chart of a turn added to itself "spreads nearby starts by a factor of two a step"; only the tent map does, and what the charts share is the Lyapunov rate ln 2, an average over the unchanged law (the logistic map's one-step stretch is 4·|1 − 2y|). D2 now keeps three words apart, **a reading (one direction's slope), a read (all of them from one standpoint at one moment), reading (the act: continuous, unmoved, nothing kept)**, and D3 says two looks held together are reading, two reads and not one. "A read uses no trigonometry" scoped to named operations with a pointer to §9's three grades. Not taken: the referee's sentence "the read supplies the relation; the blueprint supplies its completed measurement" (R913 stands: Ω and 1/Ω are the limits reads and writes encounter). Not done: condensing repeats.
  R913 (12 Nov; Tom: "yes they are limits, but they are the limits that readers and writers actually encounter."): **Ω and 1/Ω are limits, and they are the limits reads and writes actually encounter**; π is a limit neither encounters (it takes both hemispheres at once, the blueprint's). Settles R912's flagged caveat: Claude's "its exact value is stated only on the blueprint" is replaced in the paper's opening paragraph by: 1/Ω is what the thumb's share tends to as a sweep runs on toward the horizon, Ω what a count of the walk tends to; no finite sweep or count has either value (R807 stands), but each is headed for its own. Refines R808 for Ω: the limit is met as a limit by the act, not held only by the blueprint. **For new writing in *Reads and Writes*: Ω and 1/Ω may be said to be a read's and a write's limits (encountered, tended to); never "free", never held as a value; π stays the blueprint's.** Not done: §9's "What is free, and what Ω costs" and its tier tables still say only the blueprint holds Ω itself; consistent as to the value, but its wording predates this and may want a pass.
  R912 (12 Nov; Tom: "lets see how it works out for just the reads and writes paper.    It is necessary to understand the situation.   Omega and its inverse are the reader and writers PI."): **Ω and its inverse are to reads and writes what π is to the blueprint**; Ω stays in *Reads and Writes* only, as a trial, since it is needed to understand the situation. Narrows R909's rule as Claude had written it ("never attach Ω to a read or a write", "the reader's π is not to be said"): π is the blueprint's own; Ω and 1/Ω are the numbers that go with the two acts, 1/Ω with what turning sees and Ω with what walking counts (R802's assignment). Said in the paper without "reader" and "writer" (R887). Kept by Claude, flagged to Tom, not ruled: Ω is still a limit, so no read has its value and no count reaches it, its exact value stated only on the blueprint (R807, R808). Done: the paper's opening paragraph "One letter, Ω = π/2". Not done: essays, physics paper, demos (by this ruling they keep π).
  R911 (12 Nov; Tom: "where possible, remove PI from the paper and use omega.   This paper is about reads and writes.   PI is needlessly obfiscating."): ***Reads and Writes* is written in Ω; π is out of it wherever possible.** Supersedes R839 for this paper and R910's "not rewritten". Done: the paragraph "One letter, Ω = π/2" moved to before the abstract (the abstract now uses Ω); 295 uses of π reduced to 13, all in that paragraph or in a classical statement quoted by name (the parsec's 648000/π twice, Basel's π²/6, Lindemann's theorem and its title). π/2 is Ω, 2/π is 1/Ω, π is 2Ω, 2π is 4Ω, 4π is 8Ω, π/4 is Ω/2; the Cauchy is 1/(Ω(1 + s²)), the standard Cauchy 1/2Ω, the 2D Cauchy 1/(4Ω(1 + r²)^(3/2)), tan(kΩ/K); Euler's identity is e^(2iΩ) = −1 throughout (said once, in the opening paragraph, to be Euler's e^(iπ) = −1, with e^(iΩ) = i the corner); headings follow ("Reading is 1/Ω; walking is Ω", "What is free, and what Ω costs", "Ω with the direction, e with the distance"); the passages about the constant as a limit, a price and the blueprint's number now say Ω. **For new writing in *Reads and Writes*: write Ω, never π, except in a classical statement quoted by name.** Claude's choices, flagged: Euler's identity written e^(2iΩ) = −1, not kept in π; "π completes the turn" became "Ω completes the sweep". Not done: the essays (essay 21 aside), the physics paper and the demos keep π; earlier entries here that quote the paper's headings with π describe the text before. Then (Tom: "proceed") every converted line read: three slips fixed (tan(kΩ/K) had lost its slash; a count's fractions for Ω are 11/7 and 355/226, not π's 22/7 and 355/113; the parsec "carries a π", its quoted form).
  R910 (12 Nov; Tom: "possibly we should state up front in the paper that omega is PI/2.    A brief explanation as to why we find that simplifying and just move on.    but do it just in the reads and writes paper."): *Reads and Writes* now states Ω = π/2 up front, in one paragraph between the abstract and §1 ("One letter, Ω = π/2"): the total of one sweep, π two sweeps' worth, so 1/Ω, 4Ω, 8Ω, the Cauchy's coefficient 1/Ω, the corner Ω/2 each side; only a name, still a limit, the blueprint's (R909). **Narrows R839 and R903's "Ω does not go into the paper": Ω is defined in *Reads and Writes* and nowhere else but essay 21; the essays, the physics paper and the demos keep π.** The paper's two uses of Ω for a loop's leftover turn (§7's two-axis loop, the Thomas–Wigner angle) renamed Θ to keep the letter free; one clause in "Words used throughout". Not done, by Claude's reading of "just move on": the paper's π/2 and 2/π (about 110 places) are not rewritten as Ω and 1/Ω; the paragraph says to read them so.
  R909 (12 Nov; Tom: "PI is not part of reads and writes, its part of the blue print."): **π is not part of reads and writes; it is part of the blueprint.** No read and no write holds, uses or reaches π (or π/2, 2/π); what a read has is the slope, the exchange, the corner and the equal halves, what a write has is a thing with a size and counts laid over such things. Restates R808, R887 and R890 as one line and bears on R908: Ω is π/2 renamed, so Ω too is the blueprint's, and "the reader's π" is not to be said. **For new writing: never attach π, π/2, 2/π or Ω to a read or a write; say the blueprint's number for it.** Done: essay 21's "In short" says the stripped column sorts in two, the rows without Ω a read's, the rows with Ω the blueprint's statements made shorter. Not done: a sweep of the essays and demos for older sentences that pair π/2 or 2/π with a read or a walk (R802's "2/π measures the read, π/2 the walk", R889's "reached, approached"); *Reads and Writes* not changed.
  R908 (12 Nov; Tom: "I'm just interested in exploring the omega reframe. it just feels easier to conceptualize. I'm interested if it makes it easier conceptualize the equations of the papers"; "this paper is all about stripping away the notational complexity and getting to the simplest possible representation."; "maybe we could say PI/2 is the readers PI.", then "yes" to Claude's wording): essay 21 opens with "In short": **Ω is to one read what π is to the turn: its total; π is two reads' worth, Ω is one** (worded so by R887, R717 and R808: the total is the blueprint's number for a read, not a number a read holds), then the kit of five things that state the series' equations (the slope s; s ⊕ a; the exchange 1/s with the corner its fixed point; the unchanged weight ds/(1 + s²) with total Ω; a count of facings, every constant that count times Ω or its reciprocal) and a table of classical forms against stripped ones (no angle, trigonometric function, π, e or i on the stripped side; Euler's identity as "s ⊕ (1/s) is the horizon"). The aim stated in the essay: strip the notation to the least that states the equations. The chaos thread (R906, R907) stays in §9 and is not extended (Tom's first sentence). Not done: the essay's later sections not reordered round the kit; its README row and card unchanged; *Reads and Writes* still keeps π.
  R907 (12 Nov; a fifth note pasted by Tom, ChatGPT's on the Lyapunov exponent by the tent map, then Tom: "add what you agree with"): essay 21 §9 extended in the same pull request. The note's derivation (|T′| = 2, so ln 2) was already in §9. Added, Claude's two points: the slope and share charts are joined by a fraction (y = s²/(1 + s²)) and the weight chart, where the tent map lives, only through Ω, so the chart in which the rule looks simplest is the one not reachable by fractions (against the note's "no π is needed"); and the note's proposed comparison answered by a table of four rules on slopes, a fixed sweep added (one to one, rate 0), a fixed share k·s (one to one, ln k < 0), s ⊕ s (two to one, ln 2), n-fold (ln n): the rate is set by how many slopes the rule sends to one, the sweep's total and measure the same in every row, the start's digits used only where the rule is many to one. Not taken: Ω as "the bounded domain of possible states" (Ω is the total; the tent map's interval is the weight passed as a share of it).
  R906 (12 Nov; a fourth note pasted by Tom, ChatGPT's on chaos theory and the logistic map, then Tom: "yes"): essay 21 gains §9 "A sweep composed with itself", in the same pull request; later sections renumbered 10–13. The note was tentative where CHS (R833) already has the exact statement, which is what went in: s ⊕ s = 2s/(1 − s²) is the logistic map 4y(1 − y) in the share chart (y = s²/(1 + s²)) and the tent map in the weight chart; the three unchanged laws (Cauchy 1/(Ω(1 + s²)), even 1/Ω, arcsine 1/(2Ω√(y(1 − y)))) one measure in three charts; bounded is the sweep's total, stretched is composing with itself, folded is a join of facings; the Lyapunov rate ln 2 read off the rule in the weight chart with no run and no average; the rule keeps nothing, a run is writes, one binary digit of the start a step, so the horizon of prediction is the length of what was written. Limits stated: one map and its relatives; classical (Ulam and von Neumann 1947, cited, not opened). Not taken: Ω as "the sweep of the bounded relational domain" for chaotic systems in general.
  R905 (12 Nov; a third note pasted by Tom, ChatGPT's "Next: Euler's identity as a law of sweep composition", then Tom: "yes"): essay 21 §8 closes on one operation in three charts, in the same pull request. The note agreed with §8 as it stood (no error found); added by Claude: the weight below s and the weight below 1/s add to Ω (the note's arctan s + arctan(1/s) = π/2 with no angle); μ(s) = (1/2i)·ln w(s), the measure of §2 the logarithm of the landing point; the table slope (s ⊕ a) / weight passed (adding, where Ω lives) / landing point (multiplying, where Euler's notation lives); the finite law gives the result and the limit only names the length, which it has to be handed. Not taken: "position within a sweep" as a read's (R842).
  R904 (12 Nov; a second note pasted by Tom, "Next: the three-thumb equations, organized by sweep", then Tom: "ok, proceed, with your clarifications."): essay 21 extended in the same pull request, by Claude's three clarifications to the note (R863). §7 "As readings": the three sweeps are not independent, the third pair's slope is s₂/s, the round of the three pairs multiplies to 1, so the joint reading is two free slopes and one closure, each pair keeping the plane's law. §7 "What needs Ω and what does not": the sweep round the look has total Ω and cancels the 1/Ω, leaving the share within r of the look, 1 − 1/√(1 + r²) (half within √3), with no Ω in it; the near third and the six orders (⅙ each) likewise; over all four facings the coefficient is 1/(4Ω). §8 "Facings, Euler and composing": w(s)·w(a) = w(s ⊕ a), s ⊕ 1/s is the horizon, its landing point −1, so w(s)·w(1/s) = −1 says a sweep and its exchange make the whole sweep, with no circle assumed; Euler's identity the same with the length named. Not taken from the note: its "V known: 0 to Ω; V unknown: 0 to ∞" (two charts of one sweep, as R903), and its ladder of two sweeps then three thumbs (two slopes already are the three-thumb construction). The README row and the `essays.html` card not changed.
  R903 (12 Nov; a note pasted by Tom, "Let's explore the equations in Reads and Writes one family at a time, keeping the existing paper intact. The key change is conceptual: the sweep is the operation; the circle, angle, and ratio are different ways of representing or reading it.", then Tom: "create an essay that explores this thought expiriment of omega = PI/2."): essay 21, `papers/essays/21-omega.md`, *Omega: the sweep's total, given its own name* (a door opened square; about 2,900 words). **A thought experiment beside the paper: *Reads and Writes* keeps π (R839), and Ω does not go into it.** Claude's check of the note by R863, what was taken and what was not. Taken, with what each needed: Ω × 1/Ω = 1 is empty as written (R809) and its content is R804's, length swept times mean filling rate on any path, so Ω is the path's (π/2 the turn, √2 the chord, 2 the square); the Cauchy's coefficient is 1/Ω, with Ω defined with no angle as the total of the one measure ds/(1 + s²) that composing slopes leaves unchanged; the corner has Ω/2 each side because the exchange keeps that measure. Not taken: the note's table tying the bounded range to V known and the unbounded to V unknown (they are two charts of one sweep; a known size is a write). Added by Claude: three thumbs bound an octant of area 3Ω − 2Ω = Ω (Girard), so the plane's and space's densities share the coefficient 1/Ω (a fourth thumb gives Ω²/2, so it is not a rule); the sweeps do not commute (SWP); 4Ω the turn, 8Ω the sphere, e^(iΩ) = i; a table of formulas that get plainer in Ω (one sweep) and those that do not (wholes); Ω is still a limit and only a name. Palais 2001 and Hartl 2010 cited, not opened. A card on `essays.html`, a README row ("twenty-one essays"), the smoke test's count 21 (not run). No paper, demo or other essay changed.
  R902 (12 Nov; Tom: "proceed"): R900–R901 carried past *Reads and Writes*. Essay 1 §1 (after the table: among acts the two properties are one, the verbs and the nouns, the friction, π and e outside the table; "the circle held whole at a size"), essay 15 §5 (the product as read, keep, read, keep; the identity the alternation at its limit and the one member with no vantage; what π and e are for), essay 18 §7 (a short paragraph pointing to it), the essays README, the physics paper §1.1 (five sentences after "physics uses all four boxes") and a note on `one-read.html` (visible wording only, no script touched). No new claim; nothing called "real" or "not real". Not done: other demos, `demos.html` cards, `euler.html` (its text is behind the menu).
  R901 (12 Nov; Tom: "add them to the papers"): R900's three explored points and the π correction carried into *Reads and Writes*, the only paper changed. The abstract says read and write are "the verbs for the continuous and the discrete". §1 after the table: "Two verbs, two nouns" (among acts the two properties are one, since a boundary gives a size and scaling moves it; the scale test follows and is not a second definition; a count and the number line are nouns, descriptions; the friction shows where one holds the other; π and e pure ratios that scaling does not move, how both hemispheres at once, completeness and no vantage are synthesized), and the table's prose now lists "the circle held whole at a size" in the continuous-and-moved box, not π. §9 after "Euler's formula as a count of reads": "Read, write, read, write" ((1 + iπ/n)ⁿ as read, keep, read, keep; n a count over the kept looks; the identity the alternation at its limit, the blueprint's; no finite cycle is it). §9's family passage: every pair between has a vantage, the identity the one member with none. All marked a reading; no "real" or "not real" anywhere (R900). Not done: the essays, the physics paper (its line 99 already says π is unmoved by scaling and no read), the demos.
  R900 (12 Nov; Tom: "seem like reading and writing as we have defined it is essense of the friction between continuos and discrete concepts. it almost seems like we reading is the verb for continuous. and writing is the verb for discreteness."; "thats why read/write/read/write is so nicely captured in euler's identity. its just the cycle, what is written is then read, and what is read is then written."; "everthing real has a vantage, except when considering the completeness of something."; then "good catch, saying something real or not real is fraught with problems. just say pi and e are how you synthesize the concept of dual hemisphers, completeness and no vantage."): **π and e are how the concepts of both hemispheres at once, completeness and no vantage are synthesized.** Ruled: the wording. **Never say π, e, a read, a write or anything else is "real" or "not real"**; say what has a vantage (reads and writes, everything observed) and what is synthesized without one (the blueprint, and π and e as its way of holding completeness). Supersedes Tom's earlier words the same day ("they are real, not human synthesis") and Claude's "real, the same for everyone". Explored the same exchange, agreed by Claude, not yet asked into the papers: among acts the two axes of R896 coincide (a discrete thing has a boundary, so a size, so scaling moves it; a direction has none), so reading is the verb for the continuous and writing the verb for the discrete, and the two mixed boxes (a count, the number line in a unit) are nouns, descriptions, not acts (sharpens R640); the read/write cycle is (1 + iπ/n)ⁿ, each factor a read, each product an earlier look kept in a write, Euler's identity that alternation carried to its limit (ELM, R644, R647), π the turn completed, e the scale completed, i the corner, −1 the opposite facing; the identity is the one member of w(s)·w(1/s) = −1 with no vantage, home paired with the horizon (R848). Claude's flag, not ruled: R896's table lists π under "continuous and moved by scaling", but π is a pure ratio that scaling does not move; what belongs in that box is the circle at a size. No paper, essay or demo changed.
  R899 (12 Nov; Tom: "update the physics paper"): *Reads and Writes in Physics* brought to R896–R898 past the worker's first pass: §1.1 gains the two-by-two table and a paragraph saying physics uses all four boxes (measured numbers writes; counts of photons, contacts and ticks descriptions; laws on the number line in a unit, the blueprint's box; the read before any of them; a write changes only what arrives). Four places that called a non-gap joining "an extent" corrected by R826–R827: the rapidity from two looks is a map's coordinate (§5.2), radar's ratio and product are a ratio and a write, a loop's leftover turn is a map between looks (§5.4, twice); §6.1's "an ratio" fixed and its baseline "two standpoints a baseline apart". No physics changed, no new claim.
  R898 (12 Nov; Tom: "go with your recommendations and merge"): R897's open items settled as Claude recommended. **A write changes the payload** (it is a thing among the things met), so the no-race sentences in essays 1, 3 and 16 say "a write changes the payload", not "states"; essay 14's "the of is written … the world's writing" is "the of is met: the world's things", and a rate "lays what is met over a read". A size set down in thumbs is not called written: `two-readers.html` ("set down", "in H"), `wedge.html` step 6 ("read or known"; a known breadth "an amount, carried in"), `star-field.html`, and the `demos.html` card. An array's length is "a count of the whole" in essay 10 as in essay 16. Left as they are, by the same recommendation: `approach.html` without "touching it is a write" (contact is a look; R538's touch-as-ruler stays in the tower note), essay 15's title (titles keep theirs, R612), `dynamic-array.html`'s "the past, written" (the computing sense). Scripts on the three pages parse; `npm test` not run.
  R897 (12 Nov; Tom: "Any remaining ambiguities, try to rewrite with out using the word write."): R896's open items settled by wording: **where "write" was used for something R896 does not call a write, or where it was unclear which sense was meant, the sentence is rewritten without the word, saying what the thing is.** The counting tier ("a write counts", "holds fractions", "holds N", the tier tables' middle row, "a count, a write's") is "a count" or "counting"; "a write's line" is the number line; "a write under way" (the apple held and turned) is a thing held in the hand. Uses that are plainly R896's write (a stride, a mark, a metre bar, an amount in a unit) stay. **For new writing: if a sentence needs "write" for anything but a thing with a size or an amount in a unit, reword it without the word.** Done: *Reads and Writes* (§9's tier tables and their prose, "Four things", §5's K places, §6 "the number line", "What a blueprint adds", "What it changes"); the essays, the physics paper and the demos' visible wording by two workers under one brief (`scratchpad/brief897.md`). Carried through: 19 essay files (the tier tables' middle row "a count"; "the number line"; essay 6 §8's body and §12's heading, now "From one look to two, and to an amount"; essay 12 "as declared"; essay 17 §9 "Addresses, a word for counts") and 25 demo pages (visible wording only, every inline script parse-checked). **Left for Tom:** the payload called "a write" in the older sense (essay 1's opening, essay 3's second test, essay 14, essay 16 §1): R896 does not say whether what arrives is a write; a shape "written in H" on `two-readers.html` and `wedge.html` step 6's "known is written" (stated in thumbs, which scaling does not move); essay 16's N as "a count of the whole" beside essay 10's "what writing supplies"; essay 15's title; `approach.html` no longer says touching the foot is a write (R538).
  R896 (12 Nov; Tom: "A write means doing something that is scale variant. A read means doing someting that is scale invarient."; "A read is continuous, a write is discrete."; "reading is continuous, but the reading is of something that is discrete."; "paint and heat are imperfect metaphores, don't lean on them excessivly. its the cauchy density or distribution. the definition should be in terms continus/descrete. scale varient/invarient."; "seems like a count is like the blueprint. the natural world does not count."; "the things don't cleanly catagorize are probably human syntesis."; "the natural world could care less about the tools we use to describe it."; "blueprints dont exist in the physical world, so its not suprising that they are not cleanly catogorizable."; then "update the papers and essays and merge"): **a read is continuous and unmoved by scaling; a write is discrete and moved by scaling.** Two properties, four boxes: continuous and unmoved, a read (the direction, its slopes spread by the Cauchy density); discrete and moved, a write (a bounded thing with a size: a stone, a stride, a mark, a metre bar, an amount put down in a unit); discrete and unmoved, a count ("514 strides": the strides are the writes, the count a description laid over them, kept only in things); continuous and moved, the number line in a unit (an exact real length, the circle held whole, π: the blueprint, not in the physical world). The two mixed boxes are tools of description, probably human synthesis; so are the papers' own terms. **Settles R895's exploration and supersedes it**: there is one write, not two (R850's "write of the relation" and "write of the scale" go; R880's "the write of the relation is a count" is reversed: a count is not a write); R851's "prior to physics" for keeping goes (keeping is done in things, so physics enters with the first write); the kinds are two, not three (R882's "extent" stays as a word for a distance in thumbs or steps, a read when two looks held together give it as a continuous ratio of slopes, a count when counted out); two looks at once need no write (R648's and R882's "only across a counted step" corrected), one standpoint moved needs the earlier look kept in a write. **For new writing: define on the two axes; heat and paint are pictures, not to be leaned on; say "a count" for a number of things and never call it a write; say "described by" where a formula is given for a read.** Claude's, flagged to Tom, not ruled: an amount put down in a unit to finite digits is taken as a write (discrete, moved), the exact real amount as the blueprint's; the laws among slopes left with the read. Done: *Reads and Writes* (abstract, §1 "A read and a write" with the table, D2–D5, D7, "What is kept is a count laid over writes", the memory table, the kinds table, "Reads, writes and the blueprint", "Words used throughout", §2, §6, §9's parallax table and close); the essays and the physics paper by a worker under one brief. Not done: the later sections' many uses of "extent" (kept, per the above), "Four things" third row ("a write under way"), the demos, `plans/rw-r895-check.md` (overtaken, kept as a record). Draft in `plans/rw-write-draft.md`; exchange in `plans/discussion-note.md` item 16. Carried through the essays, their README and the physics paper (eleven files) and the demos (visible wording on `write.html`, `approach.html`, `writer-readers.html`, `room-walk.html`, `crosshairs.html`, `one-read.html`, `demos.html`, `essays.html`; no hook or script changed). **Left for Tom:** the tier idiom "a write counts / holds fractions / holds N" and "a count, a write's" (the read / write / blueprint tables of essays 2, 12, 14, 15 and about 25 places on 17 demo pages): by R896 a count is neither, so those rows may become "a count"; essay 6 §8 "a read never has a shape" against two looks held together; essay 6 §12's heading; "a write's line" for the number line (essays 18, 19, `writer-readers.html`).
  R895 (12 Nov; Tom: "so the question is pi/2 vantage a write. this has been stripped to the bone. it can't use trig for example."; "we might have to rethink the read/write framing. we conflated the write to include tools it would never use."; "actually, the idea was that the write was physics. and that the address and the payload could never create a race condition."; "but address is a computer science concept. we've moved on to the heat and paint metaphore."; "parallax just needs two reads, the human eyes do parallax. so no write needed, the eyes just need to coordinate their reads."; "the idea I think was that the write was the discretization of the continiums."; "if we say write is physics, it still work. to do complicated parallax, you would need to write the previous read somewhere in the physical world."): **superseded by R896 the same day; as explored (Tom: "lets explore the idea of a write further before committing."): the write is physics, a mark made somewhere in the physical world.** Nothing below is to be carried into a paper until Tom settles it. As it stood when recorded: restores R653 ("a read is geometry, a write is physics") and withdraws R851's "the write of the relation is prior to physics": what a count records is unitless, but keeping it is physical. Ruled by Tom in this exchange: **parallax itself needs only two reads coordinated (two eyes: two standpoints at once, nothing kept, no write)**, which corrects R648's and R882's "two reads joined only across a counted step, a write"; a write is needed for complicated parallax, where the previous read has to be written down to be there for the next (one standpoint moving, a walk counted); a write uses none of classical geometry's tools (no trig, no π, no circle); say heat and paint, "address" only where the paper meets computing (R706, R707), which is where the no-race statement lives (paint never moves heat). Tom's candidate the same day, not withdrawn and consistent with it: the write as the discretization of the continuum (R640), a mark being finite. Claude's readings from the exchange, not ruled: the π/2 vantage is not a write (one standpoint, nothing kept, no unit); stripped of trig the inscribed read holds the slope s and the central the shares 1/(1 + s²) and s²/(1 + s²), possibly one read in two charts; π/2 and 2/π are counts carried to a limit, so neither read has its number (against R889's "reached, approached" as attached to the reads); the unit is one kind of mark, the kind scaling moves, so the scale test sorts writes and does not define them; "coordinated" reads need a name (two standpoints, nothing kept: not one read, not a write; an extent in baselines is then geometry); discrete must mean counted or made finite, not rational (the corner and the equal halves stay a read's); no claim that the world is discrete (R645). Not done: no paper, essay or demo changed; D3–D7, the two tests, "What a blueprint adds" and §9's tier tables to be checked against it when Tom asks. In `plans/discussion-note.md` item 16. The check is listed in `plans/rw-r895-check.md` (Tom: "ok"): thirteen passages of *Reads and Writes* that must change if R895 stands, five that take a word, six that wait on a ruling, three questions for Tom; nothing changed.
  R894 (12 Nov; Tom: "go with your recommendations and merge"): R893's four open items settled as Claude recommended. Page and card names: `writer-box.html` is "The blueprint's box", `writer-readers.html` "Reads and the counted walk", `slide-rule.html` "A read is a slide rule", `blueprint.html` "One blueprint, and a read beside it" (titles, headings, `demos.html` cards, `essays.html` links, essay 1 and 6 demo lines); file names, hooks and params unchanged. Essay 1's headings are "Two questions, two acts" and "Things that look like a third act"; essay 9 keeps its title (its file and draw's explainer share it) and its sentence that only a read's side has a standpoint. Essay 2 §9: steps kept and laid end to end are a write, the circle whole the blueprint's; essay 15 §6: the exact V a limit of π's kind, reached by no count of writes; `h-chain.html` step 4: "every facing swept; the whole shape is the blueprint's, shown for comparison". Essay 18 §7 read again and left (it already says the limit held whole is the blueprint's). `online-corner.html` keeps "the blueprint" for the offline optimum. Page entries above that give the older page names describe them before.
  R893 (12 Nov; Tom: "update the essays and demos"): R887–R892 carried through the essays and the demo pages, by eight parallel workers under one brief (`scratchpad/brief2.md`), each sentence edited by judgement. **Demos** (59 pages changed; visible wording only, hooks, params, ids, file names and code comments kept; every inline script parses and every changed page loads in headless Chromium with no page error; `npm test` not run): "reader" and "writer" are gone from the wording; the two sweeps are the two reads (inscribed and central); the box, sphere, cube, Cartesian grid, plan from above and number lines are the blueprint's, marked "classical geometry, shown for comparison" where a page first shows it; counts, strides and metres are a write's; where someone stands, walks or chooses it is the observer, the standpoint or the eye. `demos.html` (about 90 places), `essays.html` (link labels), `explainers.html` unchanged (its step names are the draw explainers' own). Not in the pass: `index.html`, `labs.html`, `read.html`. **Essays**: 1, 2, 5, 6, 9 and 12–20, the README (a paragraph saying what "the blueprint" means) and the physics paper: no sentence gives π/2 or the central sweep to a write, none says reads and writes make the blueprint, the "three tiers" read as two acts with the classical statement beside them; essay 16 §11 brought to §6's "What a blueprint adds"; essays 3, 4, 7, 8, 10, 11 needed nothing. **Left for Tom:** page and card names that still say reader or writer, with the workers' suggestions: "The writer's box" (→ "The blueprint's box"), "The writer and the reader" (→ "Reads and the counted walk"), "The reader is a slide rule" (→ "A read is a slide rule"), "One blueprint, two vantages" (→ "One blueprint, and a read beside it"), and the file names `two-readers.html`, `central-reader.html`, `writer-box.html`, `writer-readers.html`; essay 9's title and catalogue, and essay 1's headings "Two questions, two vantages" and "Things that look like a third vantage", which still call the blueprint a vantage; sentences where kept steps or joined observations still read as making the circle or the whole shape (essay 2 §9 "The circle is the kept steps laid end to end", essay 15 §6, essay 18 §7, `h-chain.html` step 4); on `online-corner.html` the offline optimum is now "the blueprint" (R494 had called the online player a writer); the smoke test's `h-limits.html` check looks for "home's first address", which the page had already stopped saying before this pass.
  R892 (12 Nov; Tom: "proceed"): R891 carried through as framing, not a rewording of every use. Most of the 164 uses of "the blueprint's" in *Reads and Writes* (and those in the essays) already set the classical statement beside a read's form, which is the comparison R891 asks for, and stand. Changed in *Reads and Writes*: "Four things" (two reads, a write under way and, for comparison, the blueprint); §6 "What a blueprint adds" (a blueprint is the classical statement in amounts from no standpoint; an observer comes to its seven capabilities only by writes) and "Write once, then read again" ("the plan drawn", so no write is said to draw the blueprint); §9 "So there are two acts, and the classical statement set beside them" (was "three, not two"), "a read, a write and, for comparison, the blueprint each hold the equation", and "the three tiers" reworded. Essays 1 (first use says what the blueprint is) and 2 §7. Left as they are: the tier tables' third row "the blueprint" (it is the comparison row), essay headings that name the blueprint, essay 16 §11 "What a blueprint adds" (its "written and held together" is the older sense of a plan in amounts; to bring to §6's wording if Tom wants), essays 14, 15, 18, 20, the README and `essays.html`.
  R891 (12 Nov; Tom: "the paper is reads and writes.    the blueprint is classical geometry with the gods eye, we include it here as a point of comparison."): **the paper's subject is reads and writes; the blueprint is classical geometry, the god's-eye view, and is in the paper only as a point of comparison.** No result in the paper is about the blueprint; it is the familiar statement a read's or a write's form is set beside. Reverses R335's wording on one point (R335: "calling the traditional classical math and geometry view the gods eye view is not accurate. It is the writers vantage"): since R886–R890 the view with both hemispheres and no vantage is not a write's, and Tom now names it classical geometry's. R335's and R364's other rule stands: the papers still judge no classical mathematics and claim no excess or error in it; "a point of comparison" is not a criticism. **For new writing: "the blueprint" means classical geometry's view from no standpoint; introduce it as the comparison, never as a third part of the theory, and never as something reads and writes make.** Done in *Reads and Writes*: the abstract and §1 "Reads, writes and the blueprint" (the sentence "a blueprint is made … and once made it is read" removed, settling R890's open item). Not done: the title-level framing elsewhere (§9's three-column tier tables a read / a write / the blueprint still read as three tiers of one theory; "Four things" lists the drawn circle as the fourth), the essays (essay 2 "Two facings and the blueprint", essays 14 §6, 15 §7, 20), and R890's unswept sentences where a write "gives" the circle.
  R890 (12 Nov; Tom: "the blueprint view does not have a vantage so it has nothing to do with reads and writes."): **the blueprint has no vantage, so it has nothing to do with reads and writes.** Reads and writes are what is done from a vantage; the blueprint is not a third act beside them, not a read of a larger kind, and not what reads and writes add up to. Corrects Claude's wording under R889 ("the synthetic read … put together from reads and writes", "the two reads held together") and R886–R887's "what a read and a write give together"; closes R889's open question (a write does not make the blueprint). π/2 × 2/π = 1 stays arithmetic: 1 is also the blueprint's number, but the product is not a way of making the blueprint. **For new writing: never say reads or writes make, give, join into or add up to the blueprint, and do not call it a read; "synthetic read" is not used.** Done in *Reads and Writes* (abstract, §1 "Reads, writes and the blueprint", "Steps, never positions", "Four things" and its table, "Words used throughout", §9, O3) and essays 2 §7 and 14 §3. Not done: a sweep of the paper and essays for other sentences where a write "gives" or "joins into" the circle, the sphere or the blueprint (§6 "Write once, then read again", §9's joins, essay 20's scaffold coming down "from the blueprint"); "a blueprint is made, not seen from anywhere, and once made it is read like anything else" left in §1, to check with Tom (a blueprint on paper can be looked at, which is a read of marks; whether "made" is a write is not ruled).
  R889 (12 Nov; Tom: "PI/2 and 2/PI have a vantage and are single hemispherical reads.    The synthetic read is dual hemispherical without a vantage, otherwise known as a blueprint."): **both sweeps are reads: each has a vantage and one hemisphere, the inscribed (2/π, approached) and the central (π/2, reached). The blueprint is the synthetic read: dual hemispherical, no vantage.** Corrects R886 and R887 where they made the central sweep, π/2, "the write" (and R802's "π/2 measures the walk" in its assignment: the walk counts the central read's arc, an extent; the sweep is a read). A write stays what is counted and kept or tied to a unit (R850), the way reads are joined; it is not a hemisphere. Settles R888's items (b) and (c) with no change: essay 10's "the read's central sweep" stands, and essay 12 §5's table stands. **For new writing: never call the central sweep or π/2 "the write"; say "the two reads" for the two sweeps and "the synthetic read" or "the blueprint" for what has no vantage.** Done in *Reads and Writes*: abstract, §1 "Reads, writes and the blueprint", "Four things" and its table (a column for the vantage), "Words used throughout", §9 "Reading is 2/π; walking is π/2" (heading kept). Not done: §9's "The thumb, short by reading, long by walking, and whole" (arithmetic unchanged, its "walking" now means counting the central read's arc), the essays' sentences that pair π/2 with "a write" (essays 2 §7 and 14 §3 done; 15 §5 and 17 §8 to check), the physics paper. Open, Claude's: "synthetic" taken as "put together from reads joined by writes"; whether a write is still needed to make the blueprint, or the blueprint is given like a law, is not ruled.
  R888 (12 Nov; Tom: "Looks good, proceed"): R887 carried through the twenty essays, their README, `essays.html`, `explainers.html` and *Reads and Writes in Physics* (about 1,600 places, by six parallel workers under one brief, each sentence edited by judgement, then checked: no "reader" or "writer" is left but essay and page titles, file names, quoted on-screen labels, quotations, and the everyday and computing senses). Headings changed with it: essay 14 §6 "The blueprint has angles; a read has sweeps", essay 15 §7 "A machine stops short of the blueprint", essay 17 §9 "Addresses, a word for writes", essay 2 "Two facings and the blueprint", essay 5 "Where the observer stands", essay 6 §12 "From reads to extents to writes" (and its citations); the tier tables read a read / a write / the blueprint. Leftover "place" for D3's kind fixed in essays 2, 6, 14, 15; one "each doubling" on `explainers.html` reworded. Left for Tom, unchanged: (a) essay 11 says "the observer" throughout for its one-slot holder (a read keeps nothing); (b) essay 10 still calls the central sweep "the read's" (both sweeps one read), where R886 puts the central sweep with the write; (c) essay 12 §5's table has "a write | walks it | 1" beside the central sweep's π/2, the older chord-walker picture (R450), against R886's write = π/2; (d) essays 1 and 9 keep "vantage" for the blueprint; (e) the draw explainers' step names on `explainers.html` and the demos' own on-screen wording still say reader and writer. Not done: the demos, `demos.html`, the working papers and plans (history).
  R887 (12 Nov; Tom, to R886's three questions: "1. Ok. 2. Ok 3. There are reads and writes, no such thing as a reader or writer"): **the name is the blueprint, and there is no reader and no writer: only reads and writes.** Narrows R612 (which let "reader" and "writer" be used as each sentence needed). **Standing rules for new writing: say "a read" and "a write" for the acts, "the blueprint" for what holds both hemispheres at once (the circle held whole, the sphere and cube, angles and trigonometry, π and e, signs, joins, the completed turn), and "the observer" or "the standpoint" where someone has to stand, walk, point or count; never "the reader", "the writer", "the reader's", "the writer's", "the writer at work" or "the paper" in R808's sense.** Counts, steps, fractions and scaffolds are a write's; R808's three tiers are now a read / a write / the blueprint, and "the blueprint, whole, is a limit; any blueprint made is finite". Done in *Reads and Writes* (about 300 places): the abstract, §1 "Reads, writes and the blueprint" (replacing "The writer, as a vantage"), "A read uses no trigonometry", "Four things" and its table, "Words used throughout", §9's tier tables and "What is free, and what π costs", O3 closed (the word for a completed join is chosen), O5. Not done: the essays (about 370 uses of "the writer's" and as many of "the reader", essay 20 included), the physics paper, the demos' visible wording, `essays.html` and the README; essay titles, file names, hooks and params keep theirs (R612). Entries above that say reader or writer describe the text before.
  R886 (12 Nov; Tom: "There is a problem with writer.   Writer is pi/2, but onlyone hemisphere.   The dual hemisphere or good eye view, however,  is the drawn shape or blue print."): **"writer" has been doing two jobs. The writer is the walk, π/2, the central sweep, one hemisphere; the dual-hemisphere view is not a writer but the drawn shape, the blueprint.** So three: the read (inscribed, one hemisphere, 2/π, approached), the write (central, one hemisphere, π/2, reached by a count), and the blueprint (both at once, no facing, 1), which is what a read and a write give together, a thing made and then read, not a vantage anyone stands at. Already half-said: *Reads and Writes* §1 "Four things" table (central: one hemisphere, π/2, walking; the paper: both at once, 1), R802, and R808 ("the paper is the writer at the limit, never a writer anyone is"), where "the paper" is this blueprint. Superseded in wording: R328's "the writer's vantage is dual hemispherical"; R335 stands in its point (a writer walks) and its "not a god's eye view" now reads: the writer is not, the blueprint is the both-hemispheres drawing. Claude's reading, not ruled: most uses of "the writer's" for things held whole (the circle, the sphere and cube, π and e, trigonometry, the closed turn, signs and joins) mean the blueprint's; "the writer at work" (counts, fractions, steps) is the writer proper; essay 20's scaffold is the writer's and comes down from the blueprint. Proposed name: "blueprint" over "the paper" (which collides with "this paper"). Not done: no paper, essay or demo changed (*Reads and Writes* has "the writer's" 107 times, the essays 368); a sorting pass is put to Tom. In `plans/discussion-note.md` item 15.
  R885 (12 Nov; Tom: "This ties in nicely with the denominator paradox paper."): the tie made in essay 20 §8 and *Reads and Writes* §1 ("A denominator is scaffolding"): in *Each Sees the Other Smaller* (`papers/denominator-paradox.md`) each read stands on a private denominator (the reader's own hand), the number line keeps no record of whose, and the exchange is scaffolding taken down in order: dividing the two reads takes down the shared distance and leaves the sizes against each other (√(0.089/0.1125) = 0.889 = 1.6/1.8), multiplying takes down the private sizes and leaves the distance (√(0.089 × 0.1125) = 1/10); its exchange-rate triangle is the tower's loop. The paradox paper itself not edited.
  R884 (12 Nov; Tom: "Pull this all together into a new essay.   Summarize it in the papers."): essay 20, `papers/essays/20-scaffolding.md`, *Scaffolding: what a denominator is for* (scaffolding round a wall; about 2,700 words): R883 and the archive's centring as one essay: in terms of; any size, never zero (the horizon the denominator gone); the tower's middle comes down, the last storey stays; a tower ends on the thumb (a read), a kept step (an extent) or an agreed unit (a size); the circle's equation in terms of a unit, of r (h² + v² = 1, a receipt) and of the thumb (1 + s², the Cauchy); every figure its ratios; a denominator forgotten; the Roman arch not brought back (item 45c stands), scaffolding the writer's word, nothing struck from a single read (R654). *Reads and Writes* §1 "A denominator is scaffolding" (after R881's passage) and a paragraph under "The paper in one equation", §6 a paragraph under "A tower of extents"; all marked a reading, the arithmetic exact, no new test. A card on `essays.html`, a README row ("twenty essays"), the smoke test's count 20 (not run). The physics paper not touched. No explainer yet.
  R883 (12 Nov; Tom: "Denominators are very important to a read,  they are the  in terms of.   But they simplify away as shown by the tower idea. So they act like scaffolding."): **a denominator is a read's "in terms of", and it acts as scaffolding**: needed for each reading to be made, and gone from what the readings give together (the tower: a/b · b/c = a/c, the middle term in neither end). Brings the archive's scaffold back (*Degrees of Freedom* §3.1, "the denominator is the centring"; `papers/v-and-h.md` items 66–74) without the Roman arch (item 45c stands). Claude's three precisions, recorded with it, not ruled: within one read the denominator does not go, only its size was never there (R654; set it to zero and there is the horizon, no reading); what simplifies away is the middle of a chain, which is a join of reads, so "cancels" is said as the writer (R654's exception); and the last "in terms of" always stays (a/c is still in terms of c), the old rider "never struck", R881's least that is not zero, the figure "one number short". Same fact as the walk's telescoping (R873) and the step dropping out of d₁/d₂ while staying in d/H. In `plans/discussion-note.md` item 14; no paper changed.
  R882 (11 Nov; Tom: "Should we rename place to extent?", "How about parallax breadth", then "Proceed with your recommendations"): **D3's kind is renamed: a "place" is now a parallax extent, "extent" for short**, with two named cases, a *parallax distance* (d/H, along the line of sight) and a *parallax breadth* (V*/H, across it). Why: "place" says position, and a read has none (R842, "steps, never positions"); what D3 defines is how far or how large, in thumbs or steps. "Parallax" says where it comes from (two reads joined by a counted step) and so keeps orders and maps out by itself. Not taken: "parallax breadth" as the kind's name ("breadth" is already H and V as amounts, and it leaves out distance). **Standing rules for new writing: bare "extent" always means in thumbs or steps; a size in a unit is a write, said as "size", "length", "bound" or "range", never "extent"; the verb stays "to place" (a step places a thing, and what it gives is an extent); "place" in its ordinary sense (a place on the walk, the law's empty place, K places) stays; R822's rule carries over (do not widen "extent" to any relation between two reads).** Supersedes R792's O1 ("place stays") and R788's working name. Done: *Reads and Writes* (abstract, D3 rewritten, the kinds' tables, §6 "Across: extents", "Extents come by degrees", "A tower of extents", O1; its five uses of "extent" for a writer's size reworded); the essays and their README (kind-naming uses only; essay 6's narrative "two eyes give a place" kept); *Reads and Writes in Physics* ("Joining gives extents, orders or maps"); one line of `approach.html`. Not done: other demos' visible wording (they use "place" for where two rays cross, the ordinary sense), the archive and the plans (history), hooks and params. Entries above and below that say "place" for D3's kind describe the text before.
  R881 (11 Nov; a ChatGPT comment pasted by Tom ("geometry does not have actual memory, yet it does seeminly amazing things"; "Memory preserves what happened. Geometry expresses what holds."; its question, whether writing is needed to establish a relation or only where the law is not to hand), then Tom: "if you agree, add it and merge"): by R863 Claude agreed with what was already in §1 and with one new statement, and added that: **a law shortens the chain of writes to its least, and the least is not zero** (the 514 strides need not be walked, two reads and one counted stride give them; one standpoint writes nothing, the fixed share never has the size; the least is one counted step; the relation holds unkept, and the law does not make the write unnecessary). Not taken: "a law can state the limiting relation exactly" as the bypass of an endless sequence (a law covers every finite chain at once and is not a limit; a limiting value is the writer's at the limit, R807, R871), and Euler's identity with π as a memory-free relation (the reader's form w(s)·w(1/s) = −1 is). *Reads and Writes* §1 after "The write of the relation is a count", marked a reading (WLK, ONE); essay 19 §8, three sentences.
  R880 (11 Nov; Tom: "add it to the papers if you agree.", of R870's candidate, the write of the relation as the count n): Claude agrees with a narrower statement and added that: **in every case the paper works, the write of the relation is a count of a repeated step from a kept mark** (a count of strides; a mark the count's zero; a place in thumbs a count of thumbs); it fills the law's empty place n and is what turns a read into a size (ONE). Not agreed, so not added: that the count is all a write of the relation can be. Three limits stated with it: the count is whole only in part, the remainder a read (3600/7 strides: 514 counted, two sevenths seen), so a write of the relation is a whole count and one more read; a count assumes the step repeats, which the geometry does not supply; where the count is held stays open. An order kept (which read came first) is kept with no step repeated, so "every keeping is a count" is not claimed (R826; O4). *Reads and Writes* §1 after "A law in place of memory" ("The write of the relation is a count", marked a reading); essay 19 §8, one paragraph. D3–D7 not rebuilt on it.
  R879 (11 Nov; Tom: "update the papers, essays and merge"): R878 (ONE) and discussion note item 13 carried out. *Reads and Writes* §6 "Read times count" (s·n = d_c/S the same at every place, the mountain in strides with H/L; in corners s × (1/s) = 1 with 1/s something counted; two reads and a count of one give it; the fixed share has s and no n, short by (1 − r)^m; the 1 closed by a count, approached by a ratio) and §9 "The same 1 on the road" after R804's passage (the walk is the table's square row, 1 − 1/x₀ of the near edge from x₀ out and the far edge evenly, ½ × 2; one statement in form, two in content; stride-weighted mean share √2 − 1, not 2/π; π only with the turn's measure; the twin; the caution that the sums telescope); Code and data names the plan. Essay 19 §8 (two paragraphs), essay 2 §7 and essay 6 §2 (a few sentences each). No new claim beyond ONE. Still not carried: "the write of the relation is the count n" as a definition (R870's candidate, not ruled).
  R878 (11 Nov; Tom: "merge.   then 1."): ONE (`plans/one-plan.md` + `runs/one/one.py`, exact, J1–J6 not killed): are the walk's read × count and R804's π/2 × 2/π = 1 one statement? One in form, two in content. The form: a mean step times a count of steps is the whole crossed, 1 because measured in itself (the thumb in thumbs; the corner distance in corners). The pointwise s·(1/s) = 1 is that sum over what is left (1/s = strides left × δ). The walk is R804 on the square path counted in strides: far start to corner the near edge (1 − 1/x₀ of it from x₀ corners out), corner to foot the far edge walked evenly, δ × count = 1 (3600/7, 18000/7, 900000/7 strides); whole, ½ × 2. R804's circle split is the same sum counted in turn, and the walk never has it (stride-weighted mean of h corner to foot √2 − 1, of v asinh 1, neither 2/π): π comes only with the turn's measure. R804 has a twin (h empties by 1 as v fills by 1 on every path). The fixed share's 1 is a limit (short by (1 − r)^m after m steps). The sums telescope, so several checks could not fail as arithmetic; said so in the plan. In `plans/discussion-note.md` item 13 only, no paper changed.
  R877 (11 Nov; Tom: "add the bee reference.   add other cites as needed.   not suprising that people have circled around this idea, but we can make it rigorous by connecting it to euhlers."): the honeybee landing papers cited (Srinivasan, Zhang, Chahl, Barth and Venkatesh 2000, *Biol. Cybern.* 83(3), 171–183; Baird, Boeddeker, Ibbotson and Srinivasan 2013, *PNAS* 110(46), 18686–18691; both checked against Crossref, the 2013 paper opened, the 2000 one by its abstract) in essay 19 §5 and §10 ("The landing") with their source entries, and in *Reads and Writes* §6 "Two ways to arrive" with the forester's stick method; Klein named for the three kinds of map (no source entry: not opened). Essay 19 §10 now says the pieces were in print each in its own field and that what the series adds is the one circle holding them: the stride the map with one fixed point, the fixed share the map with two, the door Euler's −1, each statement an identity among slopes checked exactly (WLK). The bee findings are their authors'; the papers still claim nothing about what creatures do (R261, R455). R875's "the bee-landing references not used" is superseded.
  ARR (`plans/arr-literature.md`, 11 Nov; SPN R876; Tom: "this seems important, genuinly new insight.", then "yes, run the search"): a prior-work search for essay 19 by a fresh agent, expectations committed first. In print: the constant-expansion landing (Baird et al. 2013, opened; Srinivasan et al. 2000, abstract), tau (Lee 1976, not opened), the Cayley map and the three kinds of Möbius map (Klein's names), and, the nearest predecessor of "the corner seen, the size counted", the forester's stick method (the ratio-1 case; now named in essay 19 §10). Not found: the two paces as parabolic and hyperbolic maps, the identity's infinity as the far start, the look/count split as a principle, and (unexpectedly) the even ladder in its two-reading form. One search at snippet depth: not found is not absent. Lee's τ̇ inequality's direction to check in the original.
  R875 (11 Nov; Tom: "yes, write essay 19"): essay 19, `papers/essays/19-arriving.md`, *Arriving: the walk, the landing and Euler's −1* (a butterfly landing on a leaf, a walker reaching a house; about 3,300 words): R866–R874 as one essay, by the outline's recommendations (an essay first; "look, stride, look", no "breath"; the butterfly as the opening image only, Lee the one citation on approach, the bee-landing references not used; no new demo). A card on `essays.html`, a README row ("nineteen essays"), the smoke test's count 19 (not run). Essay 6's "one part in fifteen" corrected (the shortfall 2/x₀ is in the writer's measure: about a fiftieth of the half circle from thirty corners out).
  R874 (11 Nov; Tom: "update the papers, essays and merge"): R870–R873 carried out. *Reads and Writes* §1 "A law in place of memory" gains a paragraph (one finite, rational expression covers every sequence of any length; steps taken singly are exact members, not approximations; the expression's empty place, n or s, filled by a read or a write of the relation) and §6 "Two ways to arrive" one (parallax the link; a chain collapses to its ends exactly at any stride; from the corner to the foot exactly a quarter of the writer's circle; the half circle only for a walk begun without end, short by about 2/x₀; the stride must shrink only where slopes are added as angles; the walk not (1 + iθ/n)ⁿ). Essay 6 §2 and essay 18 §3. Not carried: "the write of the relation is the count n" (R870's candidate, not ruled). PR #347 merged.
  R873 (11 Nov; Tom: "Yes, run the test"): WLK run 3 (`runs/wlk/wlk3.py`, C1–C6 not killed) corrects R872's "as the stride shrinks": nothing on the walk needs the stride to shrink. The stride factors telescope exactly; two looks a stride apart give the strides left exactly at any stride size; the arcs compose by tangent addition to a half-arc of slope x₀ (exactly 1, a quarter of Euler's circle, from the corner to the foot at any stride count). The half circle (+1 to −1) needs the start without end, short by 2/x₀; the stride must shrink only where slopes are added as angles (excess ∝ δ², ×4.0000 per halving): composing the geometry's, adding the writer's. In the discussion note (item 12), no paper changed.
  R872 (11 Nov; Tom: "Seems like parallax is the best candidate for the collapse. Maybe an infinite parallax collapses into ehulers"): in `plans/discussion-note.md` item 12, no paper changed. Claude's reply: parallax (two reads, one counted step) is the link; the finite collapse is exact and free (the ratios Z_(j+1)/Z_j telescope to the two end reads, §6 already), the infinite one the writer's (the stride shrunk, parallax a rate, the turn gathered far off to the foot the half circle, e^(iπ) = −1); the strides are not (1 + iθ/n)ⁿ (equal small turns) but slides on the writer's line. An exact check offered, not run.
  R871 (11 Nov; Tom: "A geometric law collapses the infinite sequence with a single expression."): sharpens R864; in `plans/discussion-note.md` item 11, no paper changed. Claude's precision: the infinity collapsed is every sequence of any length, covered at once by a finite rational expression (n strides one slide of n rungs for every n; w(s)·w(1/s) = −1 for every s), not one endless sequence carried to a limit (the writer's, R807); the expression has an empty slot (n or s) that a read or a write of the relation fills: the law is the expression, the read and the write its arguments.
  R870 (11 Nov; Tom: "The read seems solid, the write seems poetic. Write is not fully understood. Geometry has laws that collapse the sequence into a limit, but the human actually walks to the mountain with discrete steps. The law just says if you collapse those steps to be infinitely small, and repeat the continuously, this is the result."): recorded in `plans/discussion-note.md` item 10, no paper changed. Claude's reply: discrete steps are exact members of the law's family (strides, fixed shares and turns each compose exactly; WLK), the limit needed only for a mixed step ((1 + iθ/n)ⁿ) and for the writer's one number over the whole family; a candidate, not ruled: the write of the relation is the count n in gⁿ, the geometry giving g and the composition. Open: where n is kept, the part-stride at the foot, why a stride repeats, the unit.
  R869 (11 Nov; Tom: "yes, update the papers, essays and demos.    lets also considering building a new paper around this as the organizing idea."): R866–R868 carried out, ending R865's discussion mode for this idea: *Reads and Writes* §6 "Two ways to arrive" (the thumb's corner on Z = (1 + is)/(1 − is), 1 far off, i at the corner, −1 at the foot; a turn, a fixed share of what remains and a steady stride the three kinds of map; −1 reached by a count, approached by a ratio; 1/s the writer's line with no corner on it; two reads a counted stride apart give the strides left and the breadth in strides), essay 6 §2, essay 18 §3, a note on `approach.html` and its `demos.html` card; no script or hook changed, no creature claimed. The new paper is outlined, not drafted, in `plans/arrival-paper-outline.md` (five decisions put to Tom; Claude recommends essay 19 first).
  R868 (11 Nov; Tom: "It would be rigorous and persuasive if this idea could be explained via the euhler's identiy."): WLK run 2 (`runs/wlk/wlk2.py`, exact, E1–E6 not killed): with x = h/v, w = (x + i)/(x − i) puts the approach on the upper half of Euler's circle, far off +1, the corner i, the foot −1 (the identity is the arrival; a place and its mirror multiply to −1); a turn, the lander's fixed share and the walker's stride are the elliptic, hyperbolic (fixed +1 and −1, never arriving) and parabolic (fixed +1 only, passing through −1 in a finite count) maps of that circle. Classical; discussion note item 9, no paper changed.
  R867 (11 Nov; Tom: "seems like walking towards the mountain and the butterfly landing precisely on a leaf is the same idea. no doubt different creatures solve this problem differently, but geometry is the baseline they all build on, the geometry part is free and available to all creatures to build on."): recorded in `plans/discussion-note.md` item 8 (discussion mode, no paper changed). Claude's sharpening from WLK: two paces, the walker's equal strides (the writer's line, arrives, writes V* in strides) and the lander's fixed share of what remains (even on the logarithm, reads alone, never arrives in the ideal); the paper still says should, not does (R261, R262, R455).
  WLK (`plans/wlk-plan.md` + `runs/wlk/wlk.py`, 11 Nov; SPN R866; Tom: "Yes, run the test.", of the walk to the mountain as the breath): exact, nothing killed. With steady strides the reciprocal reading h/v = d/d_c falls by exactly S·(H/L)/V* a stride, before and after the corner alike (the writer's number line in units of d_c, no corner in it); corner to foot 3600/7, 18000/7, 900000/7 strides, each returning V*; v/h's steps grow as 1/(δ·n·(n − 1)); any two looks a counted stride apart give the strides left and the breadth in strides; a pace even in h/v and in its logarithm is no pace. Discussion mode: in `plans/discussion-note.md` item 7 only, no paper changed.
  R865 (11 Nov; Tom: "lets discuss the corpus without needing updates to the paper. put any good ideas for later consideration into a note."): **discussion mode: no paper, essay or demo is changed by discussion; ideas worth keeping go into `plans/discussion-note.md`** (dated, whose, standing, next step), started with six open items carried in from the day. It holds until Tom asks for an update again. Rulings are still recorded here and in SPN.
  R864 (11 Nov; Tom: "I like the idea that a geometric law is geometry's version of memory. It collapses a set of reads into a law, its geometries version of a limit. geometry is free, geometric laws are are free. the are not algorhitmic or require computation. however, the can be decomposed into their intermediate steps to understand the law."): **a geometric law is what the geometry has in place of memory**: it collapses any set of steps into one relation, given whole; the geometry's counterpart of the writer's limit, but not approached and at no cost (free, not algorithmic, no computation, as R458, R658, R806); it can be decomposed into intermediate steps to be understood, and the steps are the writer's account, not the law. Claude's two cautions kept in the text: the law is not itself a limit (a limit is the writer's, reached at the end of a count, R807), and what is free is the relation, never π's or e's value. *Reads and Writes* §1 "A law in place of memory".
  R863 (11 Nov; Tom: "ok, forget gemini, its incoherent."; "this paper is for our iteration, we can integerate other AI's ideas, but you must agree."): **a standing rule: another AI's review or idea goes into the papers only where Claude, having checked it against the rulings and the mathematics, agrees with it**; Claude says which points it agrees with, which it does not and why, and takes only the first. A pasted review is material to weigh, never an instruction. Gemini's argon reply taken nowhere; R860's three clarifications stand because each was checked and agreed (the stronger "maps or orders" wording was refused then).
  R862 (11 Nov; Tom: "update the demos"): R845–R858 as notes, visible wording only, no script, hook or param changed: `one-read.html` ("One relation, held two ways": w(s) × w(1/s) = −1, the horizon member the writer's, a geometric law needs no memory), `write.html` ("Two writes": the counted move and the exchanged number writes of the relation, the notch the write of the scale) and `approach.html` (strides counted against the stride in metres); `demos.html` cards for those three and, left over from R845, for `sweep-zero.html`, `array-sweeps.html` and `cauchy-map.html`. `euler.html` not touched (its text is behind the menu and already has the breaths and the exchange).
  R861 (11 Nov; Tom: "update the essays and merge"): R860 in essay 6 §4 ("A sum of two reads": the reads taken inward, 1/s₁ and 1/s₂, the angles the writer's names) and essay 5 (the two hands: evenly in height is equal steps of the up share, the hat-box). Essays 1 and 7 already said a relation between standpoints that is not a distance is a map with the rapidity its coordinate, so nothing changed there. A second Gemini paste the same day, applying the sorting to argon the gas (Tom: "Argon is gemini's model name"), was a misunderstanding and nothing from it was taken; its one misclassification noted for the record: a velocity ratio v_y/v_x is a ratio of payloads with a Cauchy law, not a read.
  R860 (11 Nov; a Gemini review of *Reads and Writes* pasted by Tom, no errors found): three clarifications made. D6 no longer calls a non-distance relation between standpoints simply "open": where it carries one read's directions to another's it is a map (D7), the rapidity its coordinate (R827); that the three kinds exhaust such relations is still not claimed (R826; O4, O9 open), so Gemini's "fall under maps or orders" was not taken whole. §6 "Parallax is a sum of reads" says the two reads are taken inward and are §9's 1/s₁, 1/s₂. §8 "Two hands" names the hat-box step behind "evenly in height", marked the writer's.
  R859 (11 Nov; Tom: "update the essays and merge"): R856–R858 in essay 1 (the up-front paragraph: "law" a geometric law, no third kind; Euler as the plainest example of one relation held two ways; the scale test's picture says r in an outside unit), essay 2 §9 ("A law needs no memory": the same relation held two ways, the horizon member the writer's) and essay 16 §13; essay 18's "Scaling slides across" was fixed with R856. No new claim.
  R858 (11 Nov; Tom, of ChatGPT's proposed read / write / law: "keep the read/write framing. laws can be many things so its not cleanly in the same read/write breakdown. but geometric laws may be why it does not need memory."): **"law" is not a third category beside read and write**; the sorting stays the read and the two writes. In *Reads and Writes* "law" means a geometric law, a relation among one read's directions; that the geometry's laws are of this kind may be why it needs no memory (Tom's "may be": a likely reason, not shown). *Reads and Writes* §1 "A law needs no memory", three closing sentences.
  R857 (11 Nov; Tom: "yes", to Claude's reply to a ChatGPT comment he pasted: "The reader's equations are not competing with the writer's equations … I would make this one of the paper's central examples."): **Euler foregrounded as the central example of one relation held two ways**: *Reads and Writes* §1 "The same relation, held two ways" (e^(iπ) = −1 beside w(s)·w(1/s) = −1; every member with 0 < s < ∞ a pair of one read, the home–horizon member the writer's and the one carrying π) and one sentence in the abstract, pointing to §9's table. Scoped as R849 and R335/R364 require: simpler only for relations among one read's directions; no claim that the classical form carries excess. No new claim.
  R856 (11 Nov; a ChatGPT referee report of the 10 November rewrite, pasted by Tom; `plans/rw-review-3.md`): its first point is a real error of mine and is fixed: *Reads and Writes*' abstract and §2 said scaling the world, thumb included, slides every point across, but ln(kd/kH) = ln(d/H); now **changing the thumb alone slides the points; scaling the world moves no point and adds ln k only to ln(H/metre), since ln(d/metre) = ln(d/H) + ln(H/metre)**. Also: D6 has one worked case (a wall point at slope ½, share 4/5, a ratio of brightnesses; repaint, then trees); D2's "orthogonal" said to mean independent, no inner product; "A law needs no memory" marks what is classical and what is a reading. Not done: the structural pass and the cut of §9, Tom's call.
  R855 (11 Nov; Tom: "update the essays and merge"): R849–R854 in essay 1 (an up-front paragraph, "the geometry has no memory, and its laws need none"; "Two writes, and where physics enters" before "Steps, never positions"), essay 2 §9 ("A law needs no memory", with the reader's form of Euler's identity from R848) and essay 16 §13 ("A pure function and its state"); no new claim.
  R854 (11 Nov; Tom: "Yes. that is a wonderful point. it should be foregrouned."): R853 foregrounded in *Reads and Writes*: a fourth paragraph of the abstract (the geometry has no memory and its laws need none; what steps do against which steps were taken; three things, the geometry, keeping and the unit) and §1 "A law needs no memory", with its table, before "Steps, never positions". Whether keeping is geometry or a third thing beside it stays open.
  R853 (11 Nov; Tom: "geometry has no memory itself, yet it is possible to creat functions like euler's with only geometry, no physics."): **the geometry has no memory and needs none for its laws.** A law (w(s)·w(1/s) = −1, tangent addition, Euler's formula) is every relation given at once (R458): what any two directions give together; nothing in it happened. Memory, the write of the relation, is needed only for which steps were taken, never for what steps do. So three things, not two: the geometry (no memory, complete), keeping (unitless, prior to physics), the unit (physics). *Reads and Writes* D7. Open, Claude's: whether keeping is itself geometry or a third thing beside it; what is kept is unitless, but a mark needs something to be made in.
  R852 (11 Nov; Tom: "physics is orthogonal to geometry, geometry is complete without physics."): **physics is orthogonal to geometry; the geometry is complete without it.** Every read and every relation kept stands with no unit; physics, entering with the unit (R851), assigns amounts and moves no read and no relation. Restates R227 and R806–R807 on R850–R851's footing. *Reads and Writes* §3 "Two geometries, and where physics enters".
  R851 (11 Nov; Tom: "write is doing some heavy lifing. possibly to much. we are currenlty saying write is physics. but the read does not need physics. the read / write is prior to phsysics."): **the read and the write of the relation are prior to physics; physics enters with the write of the scale (the unit), not with writing as such.** Refines R653 ("a read is geometry, a write is physics") and R806 ("physics enters with the first write") by R850's split. *Reads and Writes* D7 and §9 (the walk counted in steps is before physics; the thumb given a unit is where it enters); §3's "Physics enters there, with the unit" already said so.
  R850 (11 Nov; Tom: "Interesting point. A write seems to be two different things. A write of the scale and the write of the relation."): settles R842's open name: **two writes. A write of the scale is an amount in a unit carried in (D4; moved by scaling the world). A write of the relation is something kept with no unit: a count of steps, a mark left at a start, a place put down in thumbs (unmoved by scaling; not a read, since a read keeps nothing).** The first test tells the two writes apart; keeping tells a write of the relation from a read. *Reads and Writes* D7 and "Steps, never positions"; unqualified "a write" in the paper still means the write of the scale (sixteen such sentences not reworded). Tom's "seems to be": to confirm before the definitions D3–D7 are rebuilt on it (a place kept is then a write of the relation; R788's "a write is only what scaling the world moves" becomes the write of the scale's).
  R849 (11 Nov; Tom: "seems to be the case that the reader uses much simpler math to do the same thing, but lacks the write to know where hes come from."): where the day's work stands, in Tom's words. The reader's forms are rational in the slope (the shares, the exchange, equal halves, a slope added to itself); what it lacks is the kept total, a position, "where he's come from" (R842–R844). Claude's caution, recorded with it: "the same thing" holds for relations among the directions of one read; positions, closures and totals are not done more simply by the reader, they are not done. Tom again calls what is kept "the write"; the record-or-write name (R842) still open.
  R848 (11 Nov; Tom: "the reader's form of the euhlers is interesting, what does that reveal?", then "Yes, add them and merge"): *Reads and Writes* §9: Euler's identity is the endpoint member (home and the horizon, s = 0) of the family w(s)·w(1/s) = −1, one pair a slope, the only one needing the horizon; the corner's member is i·i = −1, so i is the corner; without the complex notation the −1 is the sign of h² − v² under the exchange (+1 at home, −1 at the horizon); a pair of directions of one read, not a position on a dial; s·(1/s) = 1 and w·w′ = −1 one exchange in two charts.
  R847 (11 Nov; Tom: "It opens the possiblity that every classical writer idea using PI would have an equivalent reader way of expressing that idea."): **a conjecture, recorded, untested.** Claude's sorting of what "equivalent" can mean: (a) an exact form rational in the slope with no limit (had for h² + v² = 1, e^(iπ) = −1 as two corner steps, π/2 · 2/π = 1 as s·(1/s), the Cauchy's equal halves, parallax; R801, R809–R818); (b) π replaced by the one sweep's total, always possible and so empty unless the statement then reads as one about sweeps; (c) none, where the statement is about closing or a join (R837). A test proposed to Tom, not run.
  R846 (11 Nov; Tom: "the suspicion I have is that classical ideas for the most part are the writers account of what the reader does. a writer will say, 10%+20%+30% = 60% and that is just an angle on a circle, which loses the all the nuance."): **a suspicion, recorded, not ruled and not in the papers** (R335 and R364 stand: the papers characterize no classical mathematics and judge no other work). What the total drops, as Claude listed it: the order of the steps (harmless in the plane, wrong in space, where turns do not commute), that each step was read from its own home, that keeping them was a second act, and that the return is another facing. Classical mathematics also holds the path side (paths and their integrals, non-commuting turns, holonomy, dead reckoning), so "for the most part" is the claim to test, not "all".
  R845 (11 Nov; Tom: "update the papers, essays and demos."): R832–R844 carried out: essay 1 ("Steps, never positions"), essay 2 §9 (no dial; π/2 and 2/π first; the arctangent; the odd sums), essay 12 §6 and essay 16 §13 ("An iterator, not an index"), essay 14 §6 ("The arctangent eliminates the sweep"), essay 15 §7 (Student's t and the two ways e arrives; a turn added to itself; the blind test that failed for π); the physics paper's one unmarked arctan marked the writer's; notes on `sweep-zero.html`, `array-sweeps.html` and `cauchy-map.html`. No new claim, no script or hook changed. `demos.html`'s cards not touched.
  R844 (11 Nov; Tom: "you can go back, is not that you cant go back, its just that to go back exactly to where you were, would have required a write."): corrects R842's wording: **the reader can go back** (a forward sweep in the opposite facing); what needs something kept is going back **exactly** to where it was. *Reads and Writes* §1 "Steps, never positions" reworded ("a read by itself can only sweep forward" removed).
  R843 (11 Nov; Tom: "I think the key idea I was trying to express is no circles here."): **no circles for the reader, at all**: R842's point named. A circle is a fixed dial on which every sweep has a place and going back is the other way round; the reader has a sweep forward, a reset and another sweep forward; the circle is the kept steps laid end to end, the writer's (R623, R643, R837). *Reads and Writes* §1 "Steps, never positions", its closing sentences. The record-or-write name for what is kept left open (Tom: "i'm not exactly sure how it works, I'm just using pure logic.").
  R842 (11 Nov; Tom: "the reader sweeps v to h in sequence, and every sweep resets … then they go back 60% to return back to the start of that sequence … going back requires a opposite facing."; then "the 60% return must be written, its the write, that is needed, to know what the 60% return from 10,20,30 % sweeps even means. so reads, need writes. but a read all by itself can just sweep forward. going back to where you were would need a write, by defiition."): **steps, never positions.** A sweep goes forward only and every sweep resets (R327); a position is a total of steps from a kept mark, which a read does not keep; returning needs the steps kept and totalled, and is a forward sweep in the opposite facing; reads need what is kept. Angle, π and arctan are positions (R584, R840, R841). *Reads and Writes* §1 "Steps, never positions". **Open, put to Tom:** he calls the kept total "the write … by definition" (as R652–R653: a write records, plants a flag); the paper since R788/R821 says "only a unit carried in makes a write" and calls a kept count a record (D7). The paragraph says "something recorded (D7)" until he rules.
  R841 (11 Nov; Tom: "arctan eliminates the sweep. if your interested in say 30deg, you first need to sweep 1-29. You can't just magically got to 30 degrees."): the reason for R840, as R327 had it: **arctan eliminates the sweep**; it names one place on the turn as though it could be gone to directly, and a direction is had only within its sweep, everything between it and home before it. *Reads and Writes* §9, "Tangent addition is the reader's".
  R840 (11 Nov; Tom: "arctan is a very bad function, should be avoided."): **avoid arctan.** It turns a slope into an angle, implies a place on the turn can be gone to (R327), and brings π with it. In new writing say "the share of the sweep passed" or "the share of the heat 1/(1 + s²) below s" (a half at the corner, by the exchange), and give arctan only as the writer's formula, marked, where classical mathematics needs it (R839's care). *Reads and Writes*: its four unmarked uses (§2 the thumb's lay, §5 the overlay's heat twice, the rows under the horizon) restated so; the other twelve were already marked the writer's or are about arctan itself.
  R839 (11 Nov; Tom: "The problem is that classical math uses PI, so we can't just drop PI, because that would obfiscate classical ideas. So we just need to be careful about PI."): **π stays; be careful with it.** No renaming of the sweep's total and no sweep of the paper (R838's proposal withdrawn). The care: where π appears, it is the writer's or classical mathematics' way of stating something, marked so; never something the reader holds, uses or computes; the reader's own form (slope, shares, exchange, equal halves) is given beside it where there is one; π/2 and 2/π before π (R835).
  R838 (11 Nov; Tom: "just like trig is an uncessary and obfiscating abstraction when considering the reader, I think PI has a similar obsfiscating quality. Readers could care less about PI, and yet we use PI in discribing what they do."): **π obscures the reader as trigonometry does; do not describe what a reader does in π.** Extends R793 (no trig) and R808 (the reader neither knows nor uses π) from the reader's knowledge to the paper's descriptions of it. For new writing: state the reader's side in the slope, the shares, the exchange and equal halves; where a constant is unavoidable name the one sweep's total and say once that the writer calls it π/2. The paper's 259 uses of π (50 as π/2, 58 as 2/π) not yet swept; a proposal put to Tom.
  R837 (11 Nov; Tom: "the reader cares little about closing a circle. they just read, and each read is orthogonal, and a read is just the sweep from h to v, based on H, not V."): **a read closes nothing; each read is orthogonal to every other; a read is the sweep from h to v on H, with no V.** Closing a circle (π, 2π, e^(iπ) = −1, the sums over all horizons) is a join, the writer's. *Reads and Writes* D2. "Orthogonal" taken (Claude's reading, to confirm) as standing by itself, sharing nothing with another read (R652), not a claim about angles between reads. With R835: the reader's side of any equation is the quarter turn's, never the closed turn's.
  R836 (11 Nov; Tom: "yes"): *Reads and Writes* §9, the slope summed over its horizons: Σ 1/n² over the odd numbers is ½·(π/2)² (then (π/2)⁴/6, (π/2)⁶/15), since the slope, carried past one read by the writer's join of facings, has a horizon at every odd multiple of the quarter turn (Euler 1748); all whole numbers ⅔·(π/2)²; the squarefree share (3/2)·(2/π)². Found looking back, not predicted; the paper says TWC's rule failed on these cases.
  R835 (11 Nov; Tom: "one thing to keep in mind is that PI/2 and 2/PI are the primitives, not PI. A read is about the quarter turn."): **π/2 and 2/π are the primitives, not π; a read is about the quarter turn.** State a constant in the quarter turn (π/2) or its reciprocal where it can be, before π. Still the writer's numbers (R717), never free (R807). Noted under TWC's runs, not a rescue of its killed rule: the four misses' π lies in the odd sums, Σ 1/(2k+1)² = ½·(π/2)², then (π/2)⁴/6 and (π/2)⁶/15, since the slope's poles are the horizons at odd multiples of the quarter turn (Euler); the paper not changed.
  TWC (`plans/twc-plan.md` + `runs/twc/`, 11 Nov; SPN R834; Tom: "the hope is that the read / write framing might untangle these equations in an interesting way.", then "yes"): a blind test of "π exactly when a turn is taken whole, e exactly when a length is completed by repeated proportional steps", the rule and pass marks committed first, fifteen results chosen by a fresh agent with constants withheld. W1 killed (π right on 11 of 15; the misses all ζ(2) or ζ(4): ∫ ln x·ln(1 − x), Lévy's constant, the squarefree density, the Stefan–Boltzmann integral), W5 killed (those misses have no parties at all); W2 not killed (e right on 13: misses the Stefan–Boltzmann integral, where integrating the exponential removes it, and the uniform draws' e from Σ 1/n!); W3 at its edge (both right on 10); W4 not killed (baseline 8). Not blind for me: all fifteen recognised, the rule's letter followed against memory. One direction of each rule holds, "exactly when" does not; a hidden turn found afterwards would be TPI's again. The two-completions table is not put into *Reads and Writes*.
  CHS (`plans/chs-plan.md` + `runs/chs/`, 11 Nov; SPN R833; Tom: "there is also a connection to chaos theory we should explore", then "yes"): a turn added to itself is one map in three charts, s ↦ 2s/(1 − s²) (tangent addition, rational; reciprocally Boole's map, Newton's step for c² + 1), the logistic map 4y(1 − y) on the share, the tent map on the turn's share; each keeps its chart's law of the uniform turn (Cauchy, arcsine, uniform), ln 2 a step in all; a fixed K uses one binary digit of the start a step; no rational slope but 0 and 1 cycles, a fraction's orbit doubling in cost a step; p digits hold it about p steps. Run 1's C6 killed by my band (p − 12 to p + 2; the orbits part at p − 1 to p + 6), run 2's C6′ not. Classical but the sorting by tiers. *Reads and Writes* §9. Draw's labs not checked (not attached).
  STT (`plans/stt-plan.md` + `runs/stt/stt.py`, 11 Nov; SPN R832; Tom: "lets focus on the equations of observation and how they overlap. interesting that e shows up in gaussian."; "yes"): exact, S1–S5 not killed. Student's t is the Cauchy at ν = 1 and the Gaussian as ν → ∞; unmoved by scaling at every ν (the slope of one direction among ν + 1 equal parties), no e at any finite ν (it arrives as Bernoulli's limit, the gap 1/ν), π only for odd ν. S6, my reading offered beforehand (ν as how well the divisor is known, V by degrees), killed: ν counts parties. *Reads and Writes* §9, with e in the law (the Gaussian's length, the exponential its other half) kept apart from e in the chart (sech, the logistic).
  R831 (11 Nov; Tom: "update the essays and demos"): R826 and R830 in essay 1 (joined reads also give orders and maps), essay 11 §8 (a stream's turn a mark in its order, not "a place"), essays 9, 13 and 18 (the rapidity and the Thomas–Wigner angle sorted, not doubted as measurable) and the notes on `boost-sky.html` and its `demos.html` card; no new claim, no script changed.
  R830 (11 Nov; Tom: "add them and merge"): §4 and essay 7 say R827 is classification, not measurability (the rapidity
  is measurable; the boost a physical change of standpoint). Do not use address/payload for evidence against the
  inferred map.
  R829 (10 Nov; Tom: "update the essays and demos"): R820–R828 in essay 1 (three cautions on the scale test), essay 3
  (the second test's scope), essay 6 §2 (the time to contact d₁/B, not a place), essay 9 (the Thomas–Wigner rotation a
  map) and `approach.html`'s wording (τ, τ̇ no longer "a place"); no new claim, no hook changed.
  R828 (10 Nov; Tom: "proceed with your recommendations."): *Reads and Writes* §2's distance between standpoints is a
  place only where they differ in position; between standpoints that differ by a boost it is the rapidity, a map's
  coordinate. The physics paper's "Joining gives places, orders or maps" stands.
  R827 (10 Nov; Tom: "Rapidity is a coordinate representing a map between reads, not itself a read."): **what can be
  inferred from a read is not thereby a read**; §4's one-look rapidity is the coordinate of a map, inferred under a
  premise about the sky; O9's flag closed. Never call the rapidity a read, a place or a payload.
  Carried across the project the same day (essays 7, 9, 13, 18, the physics paper §5.2–§5.3, `physics.md`, three
  pages' notes; *Reads and Writes* §7's Thomas–Wigner turn a map, not "a place"): **directions are evidence, the map is
  what they fix, a rapidity or a turn's angle its coordinate; say "inferred from" or "fixed by", never "read from".**
  R826 (10 Nov; a ruling pasted by Tom: "Joining reads can give places, orders, or maps."; "I would not mark O4
  closed"): **joining reads can give places (a gap in space), orders (a relation with no cycle) or maps (one read's
  directions carried to another's)**; a map's coordinate (angle, rapidity) is a representation; *Reads and Writes* D7,
  §12 O4 "Joinings with no gap" (open), O9. The Möbius form of a map stays conditional on O8's premises; cross-ratio
  cases illustrate only. §4's rapidity "a place" is now a map. **Do not claim the three exhaust relations between
  reads, or that there is a fourth kind.**
  ORD (`plans/ord-plan.md` + `runs/ord/ord.py`, 10 Nov; SPN R825; a ruling pasted by Tom: "test orders against three
  cases"): exact, N1–N6 not killed. A turn and a boost are maps, not orders (an order has no cycle; a map has an
  inverse); order and map are two variables (two quarter turns of space in two orders, 120° apart); a general function
  on directions is a change of chart, a change of what arrives, or a map between reads (a change of standpoint that
  is not a step; Möbius by SRB, its trace the cross ratio). No fourth kind; orders and maps both "a joining with no
  gap" (O4). Proposed, not made: D7 "places, orders and maps". Each read's own heat is unchanged by any map. D1–D7
  unchanged.
  MBR (`plans/mbr-plan.md` + `runs/mbr/mbr.py`, 10 Nov; SPN R824; a ruling pasted by Tom: "proceed with the
  counterexample pass on maps between reads"): exact, nothing killed. A turn and a boost are maps on directions, the
  same in every world; a step is not (it places). The stretch belongs to the map and composes through it; the Doppler
  factor is the stretch and a payload ratio, two variables equal by premise (P); η is a boost's angle. Whether "a map
  between reads" is a fourth kind is open; D1–D7 unchanged.
  R823 (10 Nov; a ruling pasted by Tom): **what is classified is a variable; a relation between variables is another
  variable; a representation has its variable's kind.** The heat is part of the read, not a kind; a separation of two
  directions of one read is of the read. The time to contact is out of D3's list (its number is d₁/B, a ratio of two
  distances; its reading as a time adds a premise); the rapidity and the Doppler factor stay unclassed (§12 O9).
  R822 (10 Nov; ChatGPT's ruling, pasted by Tom): the standpoint includes its state of motion (a boost a change of
  standpoint, not of what arrives); the Doppler factor an unresolved case, *Reads and Writes* §12 O9 (read, relation
  between standpoints, relation between payloads kept apart; not a place); D3 unchanged. **Do not widen "place" to any
  relation between two reads.**
  R821 (10 Nov; Tom: "yes, second brach"): **read, place and write are the named outcomes of two crossed tests**,
  geometry or payload (D6) by unmoved or an amount in a unit (D5, D4); the fourth box is "a ratio of payloads"; a write
  is any amount in a unit carried in (a payload has writes too); D5 a named scaling, one dimension at a time; a kind
  attaches to the variable, not its law; a read is a direction, not a pairing with a source. *Reads and Writes* §1.
  R820 (10 Nov; ChatGPT's classification stress test; Tom: "Yes"): D6 tests a candidate once its standpoint and turn
  are named, never a bare number; its direction is the direction of arrival (refraction changes which source paints
  it); it sorts quantities, not causes. BCL (`plans/bcl-plan.md` + `runs/bcl/`): a blind classification by D1–D7.
  R819 (10 Nov; Tom: "update the essays and demos"): R818 in essay 6 §4 and essay 15 §5, and as a note on
  `parallax.html` and its `demos.html` card; no new claim, no script changed.
  R818 (10 Nov; Tom: "lets apply the idea to parallax"): the place never needed π: two slopes a counted step apart give
  1/(d/B) = 1/s₁ + 1/s₂, rational, the writer at work's and exact; the corner circle s₁·s₂ = 1; π only where a slope is
  made an angle (γ, the parsec's 648000/π). Not a reader's identity (two reads joined). *Reads and Writes* §9 "What is
  free, and what π costs".
  R817 (10 Nov; Tom: "update the essays and demos"): R816 in essay 2 §6 and essay 17 §8, and as a note on
  `cauchy-map.html` and `theorem6.html`; no new claim, no script changed.
  R816 (10 Nov; Tom: "lets apply this idea to the gaussian"): the Gaussian's π is the turn's (2π, the four facings), its
  e the length's (total 1); the reader holds only a pair's direction (the Cauchy); the writer at work the binomial, mean
  and variance exact, π by Wallis's product; the paper the bell. The Cauchy kept by order, the Gaussian by sums. *Reads
  and Writes* §9 "What is free, and what π costs"; essay 15 §5.
  R815 (10 Nov; Tom: "update the essays and demos"): R804–R814 in essays 17 §8 and 10 §4, and as a note on `paths.html`,
  `one-read.html`, `mountain.html`, `writer-readers.html` and two `demos.html` cards; no new claim, no script changed.
  R814 (10 Nov; Tom: "lets apply this idea to the circle"): h² + v² = 1 needs no π, one read has it; the writer at work
  exact at the Pythagorean triples; the corner flips (1/√2, no fraction; the reader's in squares, the writer's as the
  diagonal); the paper the circle whole, 2π and π. Three grades of cost: free (rational in s), a square root (the
  writer's construction), a limit (π, e). *Reads and Writes* §9 "What is free, and what π costs"; essay 2 §9.
  R813 (10 Nov; Tom: "lets apply this idea to cauchy"): the Cauchy hardly needed π: heat 1/(1 + s²), heat ratios, the
  corner as median, no mean are free; π only in 2/π. Writer at work: shares k/K, ½ exact at the corner (Niven), quartiles
  at √2 ∓ 1, Gregory–Leibniz partial sums; the paper the total. Free facts across the three: s·(1/s) = 1, i·i = −1,
  equal halves. *Reads and Writes* §9 "What is free, and what π costs"; essays 2 §9, 15 §5.
  R812 (10 Nov; Tom: "update the essays and merge"): R811 in essay 2 §9, essay 18 §7 and essay 14 §3; no new claim.
  R810 (10 Nov; Tom: "update the essays and merge"): R805–R809 in essay 2 §7, essay 14 §3 and essay 15 §5; no new claim.
  R806 (10 Nov; Tom: "that is prior to any physics entering.   its free, no cost, not algoritmic, no time cost to know
  this."): R801–R805's relations, facings and numbers hold before any amount, unit, clock or world; given, not computed,
  no time; the integrals the writer's statement, not a procedure; physics enters with the first write. *Reads and
  Writes* §9 "All of this is prior to any physics".
  R803 (10 Nov; Tom: "update the essays."): R801 and R802 in essay 2 §7 ("Which act each number measures") and §9 ("Four
  identities, one exchange", with the table), essay 14 §3 and essay 15 §5; no new claim.
- `two-points.html`: **two points, turned** (20 Nov 2026, SPN R1137; Tom: "1,2,3"; *Reads and Writes* §0), a standalone
  page like `facing.html`, plain canvas. The pivot (points, 1/Ω) and the trace (walks, Ω); the slider the share of the
  trace's walk passed, so moving it evenly is the sweep; the reading s = v/h. The bar keeps its length round (default),
  by the sum or by the largest part: the trace's track drawn only as walked, its walk per pointing as the heat on the
  slopes (the Cauchy for round, the round curve dashed beside the others), the corner splitting the walk in half in all
  three, the mean of s never settling, the exchange's halves, and s ⊕ a's weight check (1 only for round). Facings 1, 2,
  4 drawn (the DHV's joins). §0's fourteen steps as a list that sets the picture. `?w=&m=round|sum|max&f=1|2|4&play=1`;
  hook `window.__twoPoints` (`M`, `heat`, `compose`, `composeRatio`, `meanTo`, `steps`, `set`, `state`). Not in the flying page.
- `dial-bridge.html`: **a bridge behind the dial** (26 Nov 2026, SPN R1252; DBR; Tom: "Merge, then 1 the 3"), a standalone
  page, plain canvas. The calendar's dial (reportbase/calendar `dial.js`, the thumb's mode) written again in a few lines:
  gold needle a rate, blue a place, the record H·sinh ζ. Behind it a Tangent Bridge over a window round the record, in
  ratios (x in [c/4, 4c], y = (x − c)/(x + c)) or in records (c ± 4H), K = 12, 24, 48 Chebyshev leaves from the lattice
  (Gauss's seed for 48), barycentric; every Math trig, hyperbolic, log and exp call counted while the bridge is built and
  read (zero), the paint made outside the count. Content the same in ratio, or with a size. Readout: record, how far short
  of the horizon, K, terms a read, sup error, Lebesgue constant, trig calls; reproduces DBR's numbers.
  `?z=<ζ>&K=12|24|48&win=ratio|records&paint=ratio|size`; hook `window.__dialBridge` (`set`, `state`, `rebuild`, `lattice`,
  `cheb`). Not in the flying page.
  R1572 (7 Dec; Tom: "the dial is another example of the cauchy stage"): the needle turns 1/(1 + s²) per unit of place
  at s = c/H, Born's weight, the stage's own heat (R751), not the line's as on the bars (R1571); the play is what stands
  at each place, home and H the vantage. The needle's place is that heat totalled, the arctangent, drawn here with
  trigonometry; the bridge behind it reads with none.
- `flashlight.html`: **the flashlight** (11 Dec 2026; Tom: "the dial and the application tool bars use 1d cauchy.   2d
  cauchy is more like a flash light.    with a vertical and horizontal array", then "do it in wander as a flashlight.   just
  show black screen and a flash light beam that you can move on two dimensions with your finger"). A black screen and one
  beam: a radial ramp whose stops are (1 + s²)^(−3/2), s the distance from the foot over H (0.12 of the screen's shorter
  side), the 2D Cauchy of a light shining evenly over its hemisphere; a finger (or the mouse) moves the foot, the pivot
  moved (R1595). No controls, no words. Checked once in headless Chromium: no errors; the pixel at the foot 254 of 255,
  at s = 1 89 (predicted 255·2^(−3/2) = 90), far off 0. Alongside, in chat the same day and not yet ruled: each of a
  vertical and a horizontal array laid at the dial's edges is used evenly (the 2D Cauchy's marginals are the 1D), their
  K×K grid is not (it holds 2 log₂ K less about 0.32 bits), and the near square holds 1/3 against crossed dials' 1/4. A
  card in `demos.html`.
- `flashlight-browse.html`: **browsing by flashlight** (11 Dec 2026; Tom: "what can we browse in 2d.  it should wrap
  around vertically and horizontal. games does someone like this", then "wrap is not required, just the illusion browsing
  k of n"). An array of N × N tiles (N unbounded both ways unless `?N=`), each coloured by its index alone and labelled
  where large enough; the light at height H tiles (`?H=`, default 3) over the focus; the screen laid equal-area in the 2D
  Cauchy, ρ² = 2R²(1 − c), c = 1/√(1 + s²), the horizon s = ∞ at ρ = R√2, the screen's corner; one square root a pixel
  each way, no angle. Every pixel is a slot (K), computed back to its tile (the read holds K whatever N; no wrap); a drag
  keeps the grabbed tile under the finger (the pivot moved), the wheel or a pinch sets H; brightness c, dimming to the
  rim. Checked once in headless Chromium at 400 × 700: no errors, 18 ms a frame, a tile grabbed at one place was under
  the finger at another after the drag. Games' field of boards (10,000², wrapped, `docs/field.md` in games) is the
  writer's counted round; this is the reader's.
- `pool-cycle.html`: **the read–write cycle, on the pool table** (11 Dec 2026; Tom: "take a  at the pool engine, is the
  a way to show the read write cycle", then "yes, build it"; R1620). Loads `pool-engine.js` unchanged and only listens: it
  wraps the global `meet` (the engine calls it by name) to count the pairs asked and to note each write (the change in
  each ball's motion), then replays one of the challenges' reference shots (the break first; `?shot=` an id, `?mode=tick`).
  A cycle is a ball–ball contact (`image` the read, h + v = 1; `respond` the write) or a cushion met (the ball and its own
  mirror image); under the table a strip is the clock, a mark a cycle, the gaps the balls on their curves; the latest cycle
  is said (the pair, h + v, each ball's change of speed as a share of the strike). The page names the event finder (the
  quartic over every pair) as the writer's. Measured once in headless Chromium at 420 × 800: no errors; the break, by
  events, 84 cycles (78 between balls, 6 at cushions) in 4.5 s of clock, 78 pairs read, one a contact, every write matched
  to its contact; by the fixed tick 130,560 pairs asked and 37 cycles (32 and 5): the tick lumps the rack's close contacts.
- `sky-browse.html`: **the sky around a star** (11 Dec 2026; Tom: "this is very good.    what are other 2d data sets",
  then "do the sky around a star"). Gaia DR3 stars about Alcyone (η Tau, RA 56.871°, Dec 24.105°) browsed as
  `flashlight-browse.html` browses tiles. Each star is turned once, when the file is read, from the catalogue's angles
  (the writer's) to a direction; from the focus f its place is its pair of slopes, the standard coordinates
  ξ = (v·e)/(v·f), η = (v·n)/(v·f), s = |(ξ, η)|, laid equal-area in the 2D Cauchy, ρ² = 2R²(1 − c), c = 1/√(1 + (s/H)²),
  the horizon (a quarter turn from the focus) at the screen's corners; the half behind is not drawn. H is a slope (default
  0.05, the wheel or a pinch). A drag turns the focus by the rotation carrying one direction onto the other, built from the
  pair (Rodrigues with k = a × b, c = a·b, no angle), three passes a move. East is left, north up. Dots sized and lit by G,
  coloured by BP − RP. The data: `res/sky-stars.bin`, written by `runs/sky/fetch.py` from the ESA Gaia archive's TAP
  service (`gea.esac.esa.int`, Gaia DR3 `gaiadr3.gaia_source`; ESA/Gaia/DPAC, CC BY-SA 3.0 IGO), four layers about
  Alcyone: the whole sky G < 9 (177,426, fetched in strips of 10° of dec, since the sync service stops at 50,000 rows),
  9 ≤ G < 11 within 12° (7,503), 11 ≤ G < 14 within 3° (6,195), 14 ≤ G < 17 within 0.75° (2,186); 193,310 stars, 10 bytes
  each (int32 ra and dec ×1e5, uint8 G ×10, int8 BP − RP ×20, −128 for none; faintest first), 1,933,100 bytes, sha256
  d7f6e8f88b02ad4486b77d17abe70f5467d2abf23a66d8a57418f1527b47bd5a. It was the whole sky to G < 7 (38,567 stars in a
  1.1 MB `.tsv`) until Tom, the same day, "it runs out of stars when I pan", then "yes, do magnitude 9": every part of
  the sky now holds about four stars a square degree or more. The archive sends no CORS header, so a page cannot ask
  it live. The layers show on the screen as rings of density about Alcyone: the cull is the
  data's, deep only near the one star. Checked once in headless Chromium at 400 × 700: no errors, about 15 ms a frame (29 ms with
  the G < 9 sky), a star grabbed at (−60, 40) px stood at (90.0, −80.0) after a drag to (90, −80).
  The data first sat in `runs/sky/`, which `_config.yml` keeps off the site: the published page was black (Tom, the same
  day: "it's just black screen"). Moved to `res/`, which is served; the checks had served the folder whole.
- `ring.html`: **a ring of slopes** (27 Nov 2026, SPN R1266; Tom: "Do this in a demo.   Let's see if we can create a true
  shv version of the ring.  It should work with any array,  the array is the payload."), a standalone page, plain canvas. The
  games page's tool ring turned round: any array (numbers, words, emoji, colours, pasted; N from 8 to 10¹⁵ or without end) read
  from a focus f with a thumb H, item i at the slope s = (i − f)/H, laid at x = s/(1 + |s|) (the share of the sweep along
  h + v = 1): rational both ways, one thumb at half the bar, x(s) + x(1/s) = 1, the ends the horizon. Chips while neighbours
  are 1.5 px apart, then a strip of their paint to each horizon; none culled; told apart 27 at H = 8 for every N ≥ 10⁴. The
  page counts Math's square roots and trigonometry each frame: 0 on this chart (the half-slope's √, the turn's atan and tan
  for comparison, the turn drawn beside it). Drag keeps the item under the finger (f = i₀ − H·s(x)), wheel or pinch H by
  10/9, tap the pick; wrap a count mod N. `?chart=line|half|turn&payload=numbers|words|emoji|colours|paste&N=|inf&H=&f=&wrap=1&compare=0`;
  hook `window.__ring` (`xOf`, `sOf`, `layout`, `counts`, `payloadAt`, `set`, `state`, `mathCalls`). Not in the flying page.
  Since 27 Nov (Tom: "How can we strengthen the demo.  No,  it's not a proof but it illustrates the idea very well.", "1-4
  merge"): "addresses only" (the empty slots, each with its slope as a fraction); gold outlines of the slots over the paint
  (a repaint, another kind of array or numbers ×10⁶ moves none, to 10⁻⁹); "double N" and "keep adding" with the focus held,
  a plot of the count told apart against N (27 flat from 10² to 10¹⁵); the writer's layout, 2W/N px an item (all 100 told
  apart at N = 100, none past about 1,000, no width without end). Params add `slots=1&outlines=0&writer=0&mult=&append=1`;
  hook adds `writerCounts`, `history`.
  R1571 (7 Dec; Tom: "we have another example of the cauchy stage.    the toolbars and footerbars of draw.html and
  games.html.", then "the play is the array?", then "yes, we took liberty with the UI, that has nothing to do with
  cauchy."): the slots are the stage, each at its slope from the focus with its room; the array is the play; the focus
  and H the vantage, H the zoom. What draw's and games' bars take from the array besides (H from the widest button and,
  in games, the count; draw's row when the buttons fit; the culling) is the UI's liberty, nothing to do with the Cauchy.
  The slots are laid by the line's heat, 1/(1 + s)² per unit of slope, not the stage's, Born's weight 1/(1 + s²)
  (R1266's "not equal heat"); the bars were built from this page, so they show the split and are no new evidence for it.
  *8 Dec 2026* (Tom: "Replace the remaining toolbars that are not cauchy"; R1574): the page opens on the Cauchy (`chart=cauchy`), the
  toolbars' law since 7 Dec. Item d = i − f stands at the turn d·π/(4H) and is laid by its slope at slope/2 of the half bar, so the thumb
  (slope 1, the corner) is at half the bar as on the line chart; the slopes come by tangent addition from one tan(π/4H) a layout (the page
  counts 2 tangent calls a frame, the focus's own and the step), an item past the bar's end is off, none shrinks and there are no strips;
  every chip is one size, the room at the focus. The line chart is drawn beside it ("what the toolbars used from 27 Nov to 7 Dec") and stays
  in the menu with the half-slope and the turn. Measured at 1200 px, N 10,000, H 8: 23 chips, 29 px apart at the focus widening to 108 at
  the ends, the corners at half the bar (291 of 582); a 160 px drag left the item under the finger at −39 px, as expected; no page errors.
- `separate.html`: **two lines apart** (27 Nov 2026, SPN R1280; SEP runs 2 and 4; Tom: "1 2 3 4"), a standalone page, plain
  canvas. Two Cauchy lines set by their hyperbolic distance d and width ratio r (SEP run 2's pairs, r within e^(±d)),
  turnable about i; the bound on the split from ∫ ∂f ∂f · w dx with counted noise (w = 1/f, the draws binned), even in
  frequency (w = 1) or even in the turn about i (w = π(1 + x²)); a seeded sample spectrum; the bound against r at this d
  for all three (counted flat, 0.000%; even 33.6% at d = 1.5; turn-laid 1.1%). Matches run 4 to 12 digits.
  `?d=&r=<log2 r>&noise=count|freq|turn&turn=`; hook `window.__sep` (`bound`, `pair`, `curve`, `set`, `state`). Not in the flying page.
- `simplify.html`: **one standpoint, simpler** (27 Nov 2026, SPN R1282; Tom: "1 2 4"; *Reads and Writes* §1's table), a
  standalone page, plain script. A card a row: the result from no standpoint and from one, both computed at the sliders'
  values, their difference, what each needs, the transcendental calls each makes (the one-standpoint side none), and where
  the restatement stops; a last card for what never reduces. `?case=circle|add|euler|cauchy|parallax|riccati|deriv|mutual|sum|disc|sep|turns|none`;
  hook `window.__simplify` (`cases`, `run(id, values)`, `set`, `state`). Not in the flying page.
- `gravity-ring.html`: **fingers browsing gravity** (27 Nov 2026, SPN R1267; Tom: "Let's stay gravity is an array, the value
  is the strength of the field."; "Gravity has its own cautchy. So fingers browsing fingers browsing gravity array"; "Own page
  merge"), a standalone page, plain canvas. In the plane (masses as rods end on, the ground a line): each mass M at depth d
  pulls on the ground with M·C(x; m, d), gravity's fingers (GRV); added, the array. A reader at height a over f turns evenly,
  its fingers landing at f + a·tan θ, each painted by the array there; their mean equals Σ M·C(f; m, d + a), the heights
  added (SUM's relay, upward continuation; CRC's result, R1237, essay 33 §16, this page its demo): 3.5·10⁻¹⁵ of the peak at a = 1.5 and 5 with 4,096 fingers, 4·10⁻⁶ at a = 0.3; the
  array sampled every 0.1 or 0.5, 2.6·10⁻⁴ and 6.5·10⁻³; mass ×10 multiplies the mean by 10 and moves no finger; raising the
  reader by h sinks every mass by h. Uses tan and atan (the turn's chart). Never calls the pull a read (R1183) or the mass
  told from its depth (R1197). Since R1269 a row (`?scene=row|uneven`, `s=`, `d=`): masses s apart at depth d without end,
  eight to a period, each mass's row a periodic Cauchy in closed form; the readout gives u = (a + d)/s and the ripple
  against 2/sinh(2πu) (equal row) or e^(−πu) (uneven); there the fingers' mean meets the masses read from a + d only as the
  fingers grow (10⁻⁵ at 65,536), the far fingers landing on the endless ripple. `?a=&f=&seed=&mult=&step=0|0.1|0.5&n=&scene=&s=&d=`;
  hook `window.__gravRing` (`field`, `arrayAt`, `composite`, `direct`, `check`, `fingers`, `masses`, `ripple`, `row`, `set`,
  `state`). Not in the flying page.
- `look-pull.html`: **a look and a pull** (24 Nov 2026, SPN R1182; essay 33; FCL; Tom: "merge, 1, 2, 3"), a standalone page
  like `faces.html`, plain canvas. Masses about a place (a seeded scatter in the drawing's plane, an even shell with the
  place off its centre, one mass), a facing turned by a slider: the faced take F(n) (a definition from FCL run 6) in front
  and behind, their difference the pull along the facing, six facings the whole pull, against a look's front and behind
  counts adding to all; below, the share within r heights of the foot for a look, a flat sheet's pull straight down (the
  same law) and an even sky's faced take. Never calls the pull a read. `?scene=scatter|shell|one&phi=&off=&r=&seed=`; hook
  `window.__lookPull` (`masses`, `facing`, `take`, `pull`, `six`, `counts`, `shares`, `set`, `state`). Not in the flying page.
- `conic-exchange.html`: **the conics' exchange** (25 Nov 2026, SPN R1207; ORB runs 6–8; Tom: "1 3"), a standalone page
  like `faces.html`, plain canvas. An ellipse of e = tanh η and a hyperbola of e′ = coth η about one focus (nearest point
  1), the anomaly taken evenly on each (E, F) with rays to the focus; the landing as one line t = k·w, k = e^η, w =
  tan(E/2) or tanh(F/2), the hyperbola's directions stopping at |t| = k (its asymptotes); the parabola the fixed point.
  `?eta=&n=`; hook `window.__conicExchange` (`k`, `kEll`, `kHyp`, `mapE`, `mapF`, `ellipse`, `hyperbola`, `set`,
  `state`). Not in the flying page.
- `notation.html`: **only a name** (14 Nov 2026, SPN R997; essay 24), a standalone page like `shv.html`, plain script: one turn by its
  angle (cos, sin, so π) and by its half-slope in exact BigInt fractions, n turns and back; Leibniz and Wallis as limits (a fraction at every
  step, π at none); the 189 laws of NTN and NTX as tiles, teal where the checker found π or e notation, grouped by list, DVA's tag, the blind
  class, or all three; the cross-table. Data embedded from `runs/dva/laws.json` (`python3 runs/dva/export.py > runs/dva/laws.json`; rebuild the
  page's JSON block if a run changes). `?s=p/q&n=&k=&group=list|tag|cls|cross&law=NTN-21`; hook `window.__notation` (`laws`, `counts`,
  `cross`, `groupsOf`, `turns`, `back`, `leibniz`, `wallis`, `set`, `state`). Not in the flying page.
- `two-pegs.html`: **two pegs** (2 Dec 2026, SPN R1386; TPG, TPS; essay 36 §8; Tom: "1 2"), a standalone page like
  `three-kinds.html`, plain canvas. Pegs at (±1, 0); the ratio r₁/r₂ = q (Apollonius's circle), the sum 2a (ellipse), the
  difference 2a (hyperbola: the arc from the vertex to x = 5a/4, the cap to 1.09a) and the product β² (Cassini's ovals); a
  point riding the curve with its two strings and the four numbers; the rim's length, the area and the surface spun about
  the pegs' line by chords beside the closed form, marked elementary or elliptic; the curve spun, drawn as rings.
  `?rule=ratio|sum|diff|product&p=&u=`; hook `window.__twoPegs` (`curve`, `measure`, `closed`, `at`, `set`, `state`). Not
  in the flying page.
- `three-kinds.html`: **three kinds** (16 Nov 2026, SPN R1061; PYK; Tom: "1 2 3"), a standalone page like `notation.html`,
  plain canvas, exact BigInt fractions. One rule (s + a)/(1 − κsa) walked n steps from home for κ = 1 (circle), −1
  (hyperbola, boosts) and 0 (the line, strides), each point kept as its half-slope pair [p : q]; the rational points from
  half-slopes q ≤ 12; whether each walk comes home within 200 steps and the digits used; the weight each keeps
  (ds/(1 + κs²)) shaded to the walk's reading, the turn's total π, the others' none. `?t=p/q&n=`; hook
  `window.__threeKinds` (`compose`, `walk`, `point`, `closes`, `heat`, `set`, `state`). Not in the flying page.
- `faces.html`: **two faces on H** (15 Nov 2026, SPN R1019; essay 26 §7; Tom: "Make a demo to show this."), a standalone
  page like `shv.html`, plain canvas. H and V on a line; both faces stand on H and turn one quarter turn the same way
  round (never a half turn): the inner sweep from facing V to facing down (1/Ω, compresses), the outer from facing away
  from V to facing up (Ω, expands; R1022). Readouts: the slope from each start, the inscribed face's mean share of the thumb
  (sin θ)/θ, the central face's arc over chord θ/sin θ, their product 1 at every t; the three routes (1/Ω, the line 1, Ω) as bars (R1020). `?t=<0..1>&play=1`; hook
  `window.__faces` (`dir`, `readings`, `set`, `state`). Not in the flying page.
- `read.html`: **the read, geometry only** (5 Nov 2026, SPN R690; Tom: "the buildings are actually irrelevent, they are
  the physics. cauchy is the geometry."), a standalone page, plain canvas, full screen, text behind the menu (☰). Left: the
  screen square to the look down the three thumbs' diagonal, the crosshair the triple corner, the thumbs at r = √2, the
  homes at 1/√2, the wedge's triangle and corner lines; the addresses in thumbs (the 3D Cauchy's density
  1/(2π(1 + r²)^{3/2}), R rings of equal share, one thumb off at r = 1, one in 2, 4, 8) or by count (radius √share, a disc,
  its rim the horizon of the look). Right: the density as a hill (drag to turn), contours at the same shares. Opens with
  the read drawn out (2.4 s). Turn and scale the world change nothing. `?view=thumbs|count&R=8|16|32&words=1&about=1&play=0&az=&el=`;
  hook `window.__read` (`share`, `ringR`, `density`, `byCount`, `screenOf`, `thumbs()`, `homes()`, `wedgeShare()`, `cells`,
  `set`, `state`). Not in the flying page. Where the reader stands (5 Nov; Tom: "where is the reader standing?", then
  "yes"): an inset bottom left, the side view through the look and one thumb, the reader a point behind the screen, the
  look to the crosshair, the thumb landing at √2, the home at 1/√2, one thumb off at 1, the horizon parallel to the screen,
  the read's sweep turning off the look; menu "where the reader stands", `?side=0`, hook `side()`.
  Drag the thumb (5 Nov; Tom: "so the cauchy is the same regardless, but you can drag the near field in or out.", then "Yes";
  SPN R693): a strip bottom right, 40 seeded things (10⁻² … 10³ u) on the writer's line in units with H (gold, drag or
  wheel) and the K = 2R distance addresses H·tan(kπ/2K), and on the reader's lay ((2/π)·atan(d/H), every address the
  same room, the corner at ½); dragging H slides the things along the fixed addresses, K/2 inside H at every H, the
  screen and the hill unmoved. Menu "drag the thumb (H)", `?strip=0&H=<log10 H>`; hook `strip()`, `set({H, strip})`.
  The shape swept whole (5 Nov; Tom: "the thumbs are swept as part of the cauchy shape", then "proceed"; SPN R695, SWP):
  menu "swept" cycles the shape whole (the round hill), each thumb on its own pan then tilt (the law painted over the
  wedge, (2/π)/cos a times the even one, piling toward the up thumb; the hill a capped mesh, 0.78 of the round peak at the
  crosshair) and tilt then pan (the pile on the depth thumb). `?sweep=pantilt|tiltpan`; hook `sweep()`, `set({sweep})`.
  The quarter turn (5 Nov; Tom: "the sweep is the quarter turn, not the semi-circle, sphere or circle."; "the demo shows
  what the cauchy would look like if reader rotated his head 360 degrees."; SPN R696): by default the screen and the hill
  draw the wedge alone (the triangle, every pair from home to its horizon), the rings of equal share of the wedge (`WT`,
  `shareW`, `ringW`; within home 0.734, THM U4), cut at its edges; the round of the look is the menu's "turned all the way
  round" (`?round=1`). Hook `quarter()`, `set({round})`.
  The read in depth (5 Nov; Tom: "there are two shapes, the near field shape and the long tail."; R699): the right panel
  now shows by default the eye, the three thumbs and the wedge's cone drawn by distance address ((4/π)·atan(d/H)), the
  body a closed teal shape (the faces to one thumb and the dome there), the tail violet past it, shells at 2, 4, 8 thumbs
  bunching to the horizon's rim at 2, open; dragged to turn like the hill. The hill is the menu's "right panel"
  (`?depth=0`). Hook `depth()`, `set({depth})`.
  The hemisphere (5 Nov; R700): by default the screen and the hill show the hemisphere about the look (the round), the
  wedge alone at `?round=0` (the menu's "the hemisphere" off); the side view and depth panel draw the hemisphere as the one
  shape and one thumb as a split on every direction (R701), the halving shells past it as marks. `side().cap.kind` and `depth().shape` 'hemisphere'.
- `cauchy-map.html`: **the Cauchy map** (5 Nov 2026, SPN R712; Tom: "1,2"; essay 17), a standalone page, plain canvas.
  A standpoint d from a wall, in the plane or (a flat wall) in space: 24 equal turns of the look crossing it crowded at
  the foot, the writer's tiles evenly spaced, seeded walkers (walk-on-spheres) landing on it; along the wall the turn's
  heat (1/π)·d/(d² + y²) or (1/2π)·d/(d² + r²)^(3/2) with the walkers' histogram on it (median d, or √3·d in space), the
  Poisson and hemisphere constants for n = 2–5. Stepping back: e^(−d|k|) against a Gaussian of the same half-width and
  the box blur; the Cauchy from d convolved with itself against the Cauchy from 2d. The second map in distance,
  (1/π)·sech(ln(d/H)), under a thumb slider. `?dim=2|3&d=&walkers=&H=<log2 H>`; hook `window.__cauchyMap` (`heat`,
  `heat3`, `walk`, `landings`, `poissonConst`, `hemiConst`, `damp`, `gauss`, `box`, `sechMap`, `median`, `set`, `state`).
  Not in the flying page.
- `plane-thumbs.html`: **two thumbs in the plane** (5 Nov 2026, Tom: "1 2 3"; SPN R678; THM runs 2–4), a standalone page,
  plain canvas, like `focus.html`. The writer's plane round the corner, true to scale (the eye, the square one thumb on a
  side, the corner, the one-thumb disc touching the thumbs at home and the horizon) and the reader's view from home to the
  horizon, as a flat screen draws it and laid by turns (since R679; until then each thing shrunk by
  cosh(ln v/h)·cosh(ln r)); tap a thing to point at it, ← → turn. `?target=&look=&seed=`; hook `window.__planeThumbs` (`things`, `target`,
  `read`, `disc`, `halfAt`, `set`, `state`). Not in the flying page.
- `zoom.html`: **H is a zoom** (12 Oct 2026, Tom: "create a demo that shows what the implications of setting H for near
  and far field zoom and LOD"), a standalone page like `mountain.html`: OFS §8 ("The count is the level of detail", "H is
  a zoom, not an escape") on one screen. Amounts x read against H as s = x/H (V = H); the lay s to the corner, then the
  reader's 1 + ln s (L levels) or the in-place 2 − 1/s (`lay=inplace`, the horizon's last address taking all s ≥ n);
  the level of detail n addresses across the near field, ε = 1/n, equal room everywhere. Panels: sizes from nowhere with
  the held window [H/n, H·2^L] (or [H/n, H·n]), its width in levels the same at every H; the lay address by address
  (things sharing an address not told apart; home; past the edge or at the horizon); addresses per level (n·2^k inward,
  n·ln 2 a level past the corner, or n·2^-(k+1) mirrored); detail across sizes (εH absolute inside the corner, εx or
  εx²/H past it). Worlds: nested clusters at every decade, the numbers 1–100, 200 scattered sizes; click a size to put it
  at the corner. `?H=&n=&L=&lay=inplace&world=even|scatter`; hook `window.__zoom` (`lay`, `addr`, `held`, `perLevel`,
  `detail`, `read`, `set`). Not in the flying page.
- `parallax.html`: **parallax from the corner** (12 Oct 2026, Tom: "show how parallax and situated observation are both needed. explore parallax from the perspecive of the corner."), a standalone page like
  `zoom.html`, PXC on one screen. Two standpoints A and B a baseline apart, each reading directions only; the plane laid
  as the reader lays it (by direction from the middle, distance in half-baselines, in proportion inside the corner circle
  and 1 + ln past it, H at the half-baseline), so parallax's corner, the Thales circle, is the reader's corner circle.
  Each target triangulated thirty times with directions off by the step ε: held (teal), stretched (gold), lost to a ray
  past the band's far edge (red). Modes: A alone or B alone (rays from the standpoint, no distance), both with the
  baseline. The bell: ε·cosh of the levels and the error's stretch d/(B/2), round at the corner. Presets for scale (two
  eyes; Earth's orbit with Hipparcos's 1 mas or Gaia's 20 µas, precisions of p = γ/2, so the step in γ is twice that:
  the band ends near 1 kpc and 50 kpc; corrected 12 Oct). `?mode=A|B|both&preset=eyes|hipparcos|gaia&eps=`; hook
  `window.__parallax` (`relErr`, `aspect`, `band`, `farEdge`, `triangulate`, `counts`, `set`). Not in the flying page.
- `sphere-cube.html`: **the sphere in the cube** (13 Oct 2026, Tom: "if we put a rotatable sphere inside the unit cube, we
  could show that every point on the sphere maps to every point on the inner cube. the inner cube could be any size,
  however its extent must be known"; "create a high quality 3d three.js full screen demo to explain the situation"; SPN
  R220, R221; WDG), full screen. three.js 0.160.0 (MIT) loads from jsDelivr, pinned, through an import map (Tom, 13 Oct:
  "remove three.js from the repositiory, use the cdn"; it was vendored for a day); the smoke test serves the same version
  from `node_modules` (the devDependency `three`, exact), since this environment's proxy blocks the CDNs, and the page says
  so if the CDN cannot be reached. The unit cube (h → x, v → y, v₂ → z, every party drawn at
  H), a sphere free to turn (drag it; tap it to choose the point followed; drag elsewhere to look; arrow keys), 1,500
  even points on it (a Fibonacci lattice) coloured by the face they land on, their rays to an inner cube of half-extent e
  (`e·d/‖d‖∞`, the face of the largest component), and the point inside at t, a unit relation. Six steps: the unit cube;
  the sphere; every point points; any size (e animates, the address unchanged, the amount e times it); the extent
  unknown (drawn at H, off by e/H); the wedge (h, v, v₂ ≥ 0, its three faces a third each). An inset draws the face hit
  as a reading plane with the Cauchy shading and its middle quarter's share (38%). Step 7 (14 Oct, SPN R237, AZM; Tom: "ok,
  proceed"): the two sweeps, the hand raised in altitude (H to V, teal) and turned in azimuth (V₂, violet) with their
  sectors, each sweep's corner (the cone a = 45°, the half-plane v₂ = h), the flat triangle h + v + v₂ = 1 (no sweep),
  1,600 points of the wedge swept evenly in both angles or over the wedge (height even), coloured by the largest of h, v,
  v₂, and an inset of Lambert's equal-area map (z, v); on the triangle (R238) the reader's drawing V = V₂ = H at its
  centre (⅓, ⅓, ⅓) and a true point (1, V*/H, V₂*/H)/sum beside it (`?vs=&v2s=`, 3 and ½ by default).
  `?step=1..7&e=&known=0&t=&wedge=1&rays=0&turn=1&alt=&az=&even=angles|area&vs=&v2s=`;
  hook `window.__sphereCube` (`address`, `point`, `faceOf`, `stats`, `turnBy`, `hud`, `set`, `state`, `frames`, `webgl`,
  `sweeps`: `direction`, `readings`, `exact`, `counted`, `topShare`, `lambert`, `truth`, `centre`).
  Not in the flying page.
- `wedge.html`: **the wedge** (14 Oct 2026, Tom: "this suggests a new UI paradigm, not a sphere, but a 3d wedge.", then
  "yes, proceed on wedge.html"; SPN R240), full screen, three.js like `sphere-cube.html` (the same pinned CDN version and
  test route). The reader's own space: every [h, v, v₂] a point of the unit cube, its directions one octant; a relation is
  never negative, so a sphere's other seven octants are only this wedge faced another way. Two looks: from outside
  (orbit), the three faces with the levels on them, the corner (s = 1, radius H) and the held edge; from home (the apex,
  looking down (1, 1, 1) through a flat screen), the wedge is the triangle h + v + v₂ = 1, each direction at its shares
  (a central projection; classical, Claude's note in R240), each pair's corner a median, the six chambers its small
  triangles. The hand by altitude and azimuth (drag from home, tap a thing, or tap the inset, Lambert's equal-area map
  with the corner curves and chambers). A world (280 things even over the wedge, d over five decades, or a cluster per
  decade) laid along the rays, s to the corner then 1 + ln s (or 2 − 1/s, `lay=inplace`), n = 32 addresses across the near
  field: nearer than H/32 merged into home, past H·2⁶ (or s ≥ 32) past the held edge; H slides things along their rays,
  never across; from home each thing as wide as it looks (Δ/d). The situations per party (known 1–2, or swept from
  home, 4, held at once or in order; since SPN R309 holding is a second axis, not the situation): a camera's frame, a slit
  panoramic camera, a line camera tipped up, a single-pixel scanner, the seen fading behind the beam (a lidar would be 3,
  not drawn); `?V=&V2=` take known|once|order (3 and 4 still accepted); a known breadth moves the drawing (1, V/H, V₂/H)/sum from the centre toward the truth. Seven steps: the wedge,
  from home, two sweeps, a world, H is a zoom, the situations, and (14 Oct, Tom: "show how the wedge could be positioned
  anywhere on the sphere, so there is two steps, position the wedge,then sweep it."; SPN R242) position, then sweep: the
  sphere with its three great circles; the wedge (everything of it, in one group) placed by a rotation R, set by where its
  triple corner points (longitude, latitude) and a turn about that, or on an octant (a turn of the first, two parties
  swapped where the signs would make a reflection), or anywhere (an even turn); then the hand sweeps in the wedge's own
  frame, on the sphere R·d; "position, then sweep" plays a turn and then the sweep; from home the camera turns with R, so
  the wedge looks the same and only the sphere's lines move. Leaving step 7 puts the wedge back in its first place.
  `?step=1..7&view=home|outside&H=<log10 H>&lay=inplace&world=scatter|decades|none&V=known|once|order&V2=known|once|order&alt=&az=&vs=&v2s=&rays=0&seed=&lon=&lat=&roll=`;
  hook `window.__wedge` (`homeProject`, `homeShares`, `shares`, `chamberShares`, `cornerHalf`, `placeAt`, `counts`,
  `coverage`, `drawingOf`, `situationName`, `set` (with `pos`: lon/lat/roll, `octant` or `q`), `state`, `hud`, and
  `position`: `quat`, `of`, `octant`, `octahedral`, `random`, `imageOctant`, `inWedge`, `world`, `handTip`, `homeNdc`).
  Not in the flying page.
- `wedge-browse.html`: **browsing the wedge** (14 Oct 2026, Tom: "the cool thing is we can attach array of data to this";
  "if the data is massive, than a fisheye dual control UI was explored, we should pull that forward. the situated view is
  typically over huge data"; "yes" to one thumb for both sweeps; SPN R241), a standalone page, plain canvas, no libraries.
  The calendar project's navigation dial (reportbase/calendar `city-dial.html`: a gold thumb that is a rate, a blue needle
  that is a place, the radius a window, a tap changing nothing) carried to the wedge. Data: 2⁵³ − 1 items made from their
  addresses, never stored: a binomial cascade on λ ∈ [−32, 32)² (λ the two log-ratios X₂/X₁ = 2^λ₁, X₃/X₁ = 2^λ₂), 60
  halvings, λ₁ and λ₂ in turn, one half getting m or 1 − m of the count (m from a hash in [0.5, 0.68]), counts exact;
  an item found by its index (descend by counts), placed by a hash in its finest cell, its total from a smooth field
  plus a jitter. View from home (the triangle, h ↙ v ↑ v₂ ↘): displayed reading = (true reading over the drawing)^(1/w),
  the drawing V = 2^μ₁·H, V₂ = 2^μ₂·H; at w = 1 the wedge itself; three pencils of rungs through the vertices, the
  medians the corners. LOD: cells opened largest-on-screen first (their image's area), to 7,000; cells of ≤ 16 items
  opened into their items; the rest drawn as totals coloured by density; the drawn always add to 2⁵³ − 1 exactly; cells
  at the finest address still holding many share it. Needles: press and pan, the gold (from the centre to the finger,
  tan in the screen's own units) adds rapidity at 0.4·tan a second; the blue sits at sinh of it inside the triangle;
  letting go re-centres (μ ← λ of the blue). Wheel: w, keeping the blue's place (or moving the window to it when it
  must); shift+wheel: H (colours only; from home nothing moves). Inset: the totals' sweep at the hand (a sample at
  atan(T/H)). A go-to box puts an item by index at the triple corner, its total at the corner.
  `?w=<log2 w>&H=<log2 H>&mu=μ₁,μ₂&seed=&i=`; hook `window.__browse` (`children`, `itemAt`, `cellAt`, `dispShares`,
  `trueShares`, `hold`, `release`, `placeBlue`, `set`, `goTo`, `under`, `screen`, `drawn`, `view`, `hud`). Not in the flying page.
- `paths.html`: **one sweep, three paths** (13 Oct 2026, Tom: "yes, proceed", to the visual from the ChatGPT exchange in
  `plans/ofs-review-6.md`; SPN R224), a standalone page like `facing.html`. Geometry only, in unit relations. The circle,
  the line h + v = 1 and the square's edges, each swept evenly along its own length; the reading v/h is the direction
  alone, the same on all three; b, the share of the sweep done at θ (2θ/π, tan θ/(1 + tan θ), tan θ/2 then
  1 − cot θ/2), agrees at home, the corner and the horizon and parts in between. Panels: the three paths with the chosen
  one cut into 24 equal lengths and their directions; b against θ, with the circle weighted by sin² 2θ dashed; the turn
  and its shadow on the circle (outer θ/sin θ, inner sin θ/θ, π/2 and 2/π at the horizon); the mean taking readings up to
  S, climbing ρ(0)·ln 10 a tenfold on each path, settling at 4/π for sin² 2θ. `?path=circle|line|square&t=`; hook
  `window.__paths` (`b`, `measure` (b along the path as chords, not the closed form), `bWeighted`, `tmean`,
  `tmeanWeighted`, `perDecade`, `vantages`, `hud`, `set`). Not in the flying page.
- `h-limits.html`: **what is H?** (13 Oct 2026, Tom: "explore what H acutally is. what is H of 0. what is H of infinity.
  Picking an H creates the unit relational space"; HKO; SPN R228), a standalone page like `zoom.html`. A world of 31
  amounts (10⁻³ … 10³) placed by H on the quarter turn (arctan(x/H)); three rulers (the number line, the reader's lay at
  H, the logarithm, or the reciprocal for the in-place lay), the middle one becoming the top at H past the world and the
  bottom below it, a corner only with H inside; the addresses a finite count holds for every H, the world lost whole
  into home, past the held edge or into the horizon; the angle between two tapped amounts against H, widest at their
  geometric mean. A fifth panel (13 Oct, SPN R229; Tom: "larger H moves the corner further away from the observer, which
  gives more proportional space. reader has fixed number of addresses, so more proportional space means each object is
  given less level of detail"): one object (the amount tapped last, a hundredth, a tenth or all of its distance across)
  and its detail in levels against H on both lays, nΔ/H inside the corner, flat past it on the reader's lay, most at
  √(x(x + Δ)) on the in-place lay. "Unlimited addresses and levels" (`?n=inf`; R230): every amount held apart at
  every H, the value of H idle, so a unit is needed because addresses are finite.
  `?h=<log10 H, 0, inf>&lay=inplace&n=8|32|128|inf&pair=i,j`; hook `window.__hlimits`
  (`normLay`, `deviation`, `held`, `thresholds`, `pairAngle`, `bestPair`, `objectSpan`, `objectPeak`, `hud`, `set`).
  Not in the flying page.
- `h-chain.html`: **the chain from H** (13 Oct 2026, Tom: "lets build stand alone demos of H kicks of the entire chain of
  logic … we sweep the cauchy fisheye of it. the shape is constructed virtually, over many observations, which implies
  that it might have something to do with parallax"; SPN R228; after draw's labs rcc and udv), six steps with one H:
  pick an H (the unit relational space, the same at every H; a world placed by it); the number of V's sets the shape
  (circle, sphere, a table to five); one observation sweeps the Cauchy fisheye of one facing (a reader at a figure's
  centre, v/h = tan a, the census given back as the unit circle for every figure and size); facings joined over
  observations; standpoints a baseline 2H apart (or three, the pair crossing squarest, as udv) build the figure, the
  Thales circle the corner circle, H of 0 rays, H of ∞ the baseline, best H √(d_near·d_far); physics assigns the value
  and nothing moves. `?step=1..6&h=&n=&fig=circle|egg|star|astroid&eps=0.1|0.5|2&sp=1|2|3&unit=mi|km|au`; hook
  `window.__hchain` (`fisheye`, `triangulate`, `bestH`, `figurePoints`, `hud`, `set`). Not in the flying page.
- `two-readers.html`, `pinhole.html`, `write.html`: **reading and writing** (16 Oct 2026, Tom: "what demos should we create
  to help visualize this", then "build all three demos"; SPN R297, R298, R304, R306, R307), standalone pages like `facing.html`.
  `two-readers.html`: one shape ln r = a₀ + ρ·f(θ) read from its centre (the central reader: fixed directions, the radius
  along each, an amount, shown over the geometric mean since the common factor is not read) and from home on the outline
  (the inscribed reader: directions only, laid by (2/π)·arctan(v/h)); a₀ ("scale the world") moves neither; the writer
  draws the true size only with the addresses, the amounts and one amount carried in; a seeded uniform sweep, the
  inscribed median at 1 and its mean climbing, the central mean settling. `?shape=circle|egg|star|lumpy&rho=&a0=&writer=`;
  hook `window.__twoReaders`. `pinhole.html`: a thing of breadth V* at distance d through a pinhole; the reading [h : v],
  bounded, unchanged by k; V* = ∞ the horizon (0, 1), off the flat screen; "the writer's account" overlays V*/d; a ruler
  reader whose amounts move with k; "a uniform sky" (R312): directions uniform over the octant on the flat screen, the
  Cauchy wedge, 1 − 1/√(1 + q²) within q. `?V=<log10>|inf&d=&k=&account=1&sky=1`; hook `window.__pinhole` (with `sky`). `write.html`: RWT step by
  step, four targets, the nullity computed on the page (4, 1, 0, 0, 1, 0, 1, 0), the breadths written in A's H, B's H and
  metres. `?step=0..7&seed=`; hook `window.__write`. Not in the flying page.
- `room.html`: **the room** (17 Oct 2026, Tom: "could we create a wire frame room with some basic objects and illustrate the
  basic sweeps as we point and sweep the room?"; SPN R322, R323; OFS §9 "Inside a room" and "To move the furniture is to
  write"), a standalone page, plain canvas. Home is the room's floor corner, so the room is one wedge (h along the first
  wall, v up, v₂ along the second). Five things (table, chair, ball, cabinet, picture) with true sizes in metres, hidden
  until written. Six steps: the room; point (the hand by altitude and azimuth, the thing it meets, its address); the
  inscribed sweep (the hand from all h to all v₂, things laid on g = (2/π)ψ, the corner at ½: the layout); the central
  sweep (16 fixed radii from a thing's centre, the shape over the geometric mean, the size unread); holding (a thing and
  the room's width at one distance, its size in room units); writing (a known 1 m step and two readings write the room in
  metres; "put it 1 m from the wall"). Scale the world moves no reading; move changes the address, reshape the shape.
  `?step=1..6&thing=&alt=&az=&k=<log10 k>`; hook `window.__room` (`address`, `radii`, `shape`, `sizeInRoom`,
  `writeFromStep`, `writeRoom`, `sweepOrder`, `hit`, `handDir`, `move`, `placeFromWall`, `reshape`, `set`, `state`).
- `room-walk.html`: **walking the room** (17 Oct 2026, Tom: "I want focus on the two sweeps central and inscribed. How a
  reader walks around a room doing both. Show a readout of the situation."; SPN R324), a standalone page, plain canvas, the
  floor plan only. Four things (table, chair, ball, cabinet) with true sizes hidden unless "the referee" is on. Tap the
  floor to walk; at every standpoint both sweeps: the inscribed (the hand once round, each thing's centre and two edges as
  directions in the room's frame, no amount) and the central (from each thing's centre the direction toward the reader is
  given, the radius along it arrives, an amount in an unread unit; walking round a thing collects its shape over the
  geometric mean). Legs walked in known directions, lengths unread; the first leg is H; from two standpoints every thing
  placed in H by bearings alone (one linear least squares, later legs found from the things); holding a thing's two edges
  gives its breadth across in H; "count my steps" (strides of 0.7 m, carried in) writes metres. The readout: standpoints,
  directions, central coverage, placed, held, written, still unknown. Scale the world moves nothing in H, the radii and
  metres by k. No fixed frame (R327): the reader first faces any way (`?face=`), each later zero is the way it walked in,
  readings from the zero, its frame the turns composed; its map the room's turned. A tree through a window in the far wall (R325; Tom: "Parallex seems to be needed when central sweep is not
  available, say the object is far away."), 2.5 m to 10 km out, the reader's resolution ε = 1 mrad: seen from a thing's
  centre the walk turns through its parallax angle γ (about B/d); γ ≥ 1/16 of the turn both sweeps, ε < γ below that
  parallax only (the place to about ε/γ), γ ≤ ε a ray; the breadth held while the edges are more than ε apart.
  `?walk=path|none&n=&thing=&k=<log10 k>&far=<log10 m>&eps=&face=&count=1&truth=1`; hook `window.__roomWalk` (`bearings`, `zeroAt`, `relDirs`, `headings`,
  `centralSample`, `centralOf`, `reconstruct`, `readout`, `roundPoints`, `gammaOf`, `regimeOf`, `set`, `stepTo`, `state`).
  Not in the flying page.
- `room-ratios.html`: **the room in ratios** (19 Oct 2026, Tom: "so the inscribed sweep is two sweeps up down and left
  right.", "and the inscribed sweep returns addresses", "so we can map out a room with ratios with the two inscribed
  sweeps.", then "lets create demo that explains this. how the inscribed sweeps gives the ratios to the objects in a room.
  Objects can be simple."; SPN R386), a standalone page, plain canvas, after `room.html` and `room-walk.html`, in three
  dimensions and the inscribed sweeps only. A room 5 × 4 × 2.5 m, four simple things (table, cube, ball on the table,
  cabinet), the eye at A. The two inscribed sweeps, left–right (v₂/h = tan ψ) and up–down (v/√(h² + v₂²) = tan a): each
  corner an address, two ratios. Panels: the room (drag to orbit; rays from A, and B after the step; teal where the map
  puts each corner), the sweep chart (even in azimuth and in height, the corners at 45° dashed, the room's edges, the
  hand's raster sweep stopping at the first thing met), the reader's own map from above. Steps: one place (addresses,
  angles, distance unread; ghosts at ½ and 2 on the same rays), one step to the right (each corner's two rays cross:
  places, distances, sizes in steps; ratios between things), count the step (one stride, 0.7 m at k = 1, writes metres).
  Scale the world (k, the walk included) moves no address and no place in steps. `?step=1|2|3&thing=&k=<log10 k>&truth=1`;
  hook `window.__roomRatios` (`address`, `rayOf`, `hitOf`, `readThing`, `crossRays`, `mapThing`, `mapAll`, `ratios`,
  `truthIn`, `stepLen`, `corners`, `centreOf`, `eyeA`, `eyeB`, `kOf`, `set`, `state`). Not in the flying page.
- `one-read.html`, `sweep-zero.html`, `writer-readers.html`, `theorem6.html`: **visuals of the math** (17 Oct 2026, Tom: "lets
  continue to create visuals to help visualize the math, what do you suggest", then "all four"; SPN R337), standalone pages
  like `facing.html`. `one-read.html` (R332): one head turn θ from home on the chord's Thales circle meets one point; the
  address (A's ray at θ) and the payload (the radius at 2θ) end there (III.20); arc over chord θ/sin θ and chord over arc,
  product 1, π/2 and 2/π at the end; at V = cH the ellipse parts them. Since 28 Oct (Tom: "update the
  demos", after OFS review 32; SPN R545): the landing point as ½e^(2iθ), +1, i and e^(iπ) = −1 (home) at zero, the corner
  and the horizon, and a Cayley-disc panel, −e^(2iθ): zero at −1, the corner at −i, the horizon at +1; `central-reader.html`'s
  one-read step names the half turn e^(iπ) = −1. Since 8 Nov (R752; Tom: "proceed with the one-read.html panel") a fourth
  panel: w = (1 + is)/(1 − is) = e^(2iθ) going round from +1 with the arc ln w has gathered, beside 1/(1 + s²) with its area
  to s shaded, filling to π/2 as w reaches −1. A fifth (R753; Tom: "proceed with the t-slider"): a standpoint z = m + iγ
  (sliders) with its equal turns and kernel, and e^(izt) spiralling in from 1 as t grows, beside the phasor averaged over
  20,000 equal turns from z. `?t=&c=&play=1&pt=&pm=&pg=`; hook `window.__oneRead` (`at`, `read`, `landing`, `cayley`,
  `constant`, `phasor`, `gap`, `set`, `state`). `sweep-zero.html` (R327, R331, R334): the sweep only forward from zero; N = 201 counts at the law's
  quantiles; counted against the turn itself (the Cauchy, median 1), a clock alike on both sides (median 1), a lopsided clock
  (median moved), a flat screen of equal pixels to v/h = 4 (median 2), what arrives (its median direction); "stop" a new zero,
  the legs composed by tangent addition, once round to no turn; a turn carries the Cauchy onto itself.
  `?count=turn|even|lopsided|screen|payload&t=&legs=&play=1`; hook `window.__sweepZero` (`law`, `quantile`, `median`,
  `tally`, `compose`, `fixed`, `set`, `stop`, `state`). `writer-readers.html` (R328–R335): a box 3 m by 1 m, 5 m off; one
  standpoint the frame (π/2·2/π = 1) and no size (ghost boxes along the same rays), a second a step H (two strides of 0.7 m)
  away V*/H, the step counted metres, the writer walking it all; drawn in H, so k moves only the metre bar. Since R338
  (Tom: "the writer is the number line. because the writer writes, it needs the proportional number without the corner";
  OFS "Three vantages", §3.4, §9) a strip lays the same strides on the writer's number line (alike everywhere, no
  corner) and on a reader's lay (the corner at H, then 1 + ln s). `?step=1|2|3|writer&k=<log10 k>`; hook
  `window.__writerReaders` (`truth`, `rung1`, `rung2`, `rung3`, `writer`, `ghosts`, `rulers`, `set`, `state`).
  `theorem6.html` (R330): (a) scale, reshape, reshuffle or thin what arrives, no address moves; (b), (c) a table of
  median and mean against f (affine, x³, √x, eˣ) on the addresses and the amounts; (d), (e) median and mean against N to
  10⁶ on the circle, the line, the square's edges and a lopsided weight. `?n=&op=&f=&path=&seed=`; hook
  `window.__theorem6` (`addresses`, `payload`, `apply`, `readingsWith`, `stats`, `commute`, `meanAt`, `medianAt`,
  `quartiles`, `readingAt`, `set`, `state`). Not in the flying page.
- `array-sweeps.html`: **arrays on the sweeps** (24 Oct 2026, Tom: "create a demo of the arrays on the sweeps"; SPN R483–R486;
  OFS §7.3 "The situations as arrays" and "Laid on the sweeps"), a standalone page like `one-read.html`, plain canvas. K places
  on the quarter turn (4, 8, 9, 16, 32); a direction's place ⌊K·(2/π)·arctan(v/h)⌋ (atan2, the horizon in the last place),
  no length; on the Thales circle the places from home (gold) and from the centre at twice the angle (teal), the lit place
  the same by both (III.20). The array strip, four kinds: the index alone (boundaries tan(kπ/2K), middles the half-Cauchy's
  quantiles, the corner a boundary for even K, a place for odd), the values on it (a shape from its centre, kept as ln r less
  the mean, the mean moving by ln k), a constant array, known length (the writer's ⌊N·x/X⌋ against the turn index at H).
  Scale the world k; H for known length. `?K=&t=&kind=index|values|constant|length&H=<log10 H>&k=<log10 k>`; hook
  `window.__arraySweeps` (`turnIndex`, `centralIndex`, `bounds`, `middles`, `countIndex`, `shapeValues`, `read`, `set`,
  `state`). Not in the flying page.
- `grassmannian.html`: **planes of directions** (26 Oct 2026, Tom: "do a demo about what the grassmannin is and what does it
  say about ofs."; SPN R515–R519; GRS runs 1–4; OFS Appendix A "Planes of directions"), a standalone page like `one-read.html`,
  plain canvas. A reading [h : v] is a point of Gr(1, 2); a uniform k-plane in n = 2k or 2k + 1 dimensions (Gaussian span,
  the chart X = B·A⁻¹) meets the home plane at k principal angles, drawn as fingers on the quarter turn (teal inside the
  corner, violet past it). Panels: one plane and its angles; the count inside against the exact law (de Bruijn's Pfaffian,
  k ≤ 6, a seeded sample of 20,000 at a button); one entry of X against the standard Cauchy and det X (the diamond at
  k = 2), and the tangents' product with its median at 1 only with the exchange (Gr(2, 5) ¼); ln P(all inside) against k,
  exact to k = 8 and at 20 … 60, with 1.3066·2^(−k²/2)·(1 + 1/√2)^(−k); then what it says about OFS (the addresses the first
  Grassmannian, the Cauchy the directions', the corner the exchange's, directions held together repel). `?k=1..6&n=odd&seed=`;
  hook `window.__grassmann` (`sample`, `tangents`, `det`, `exactLaw`, `pin`, `pinAsym`, `lnPinAsym`, `lnPin`, `stats`, `set`,
  `state`). Not in the flying page.
- `online-corner.html`, `dynamic-array.html`: **online decisions** (25 Oct 2026, Tom: "could you create two demos, one for
  each, to show them in action with our framing."; SPN R488–R491; ONL), standalone pages, plain canvas, made for OFS
  Appendix A's "Online decisions" and the CS companion §6, both removed since (SPN R494; `plans/onl-skt-note.md`). `online-corner.html`: ski rental (buy once the rent paid is
  s × the price; the future's stop T; the worst over every T, scanned, 1 + max(s, 1/s) on the levels of s, least at the
  corner) and two-ray search (legs d₀·bⁱ alternating sides, drawn on the reader's lay with H = d₀; the ratio for every
  target, 2d₀ of extra walking behind the start, under 5 + 2(r + 1/r) past d₀; the worst against the levels of r); the
  writer's cost on demand. `?p=ski|cow&s=<log2>&T=<log2>&b=&d0=<log2>&x=<log2 x/d₀>&side=0|1&writer=1`; hook
  `window.__onlineCorner` (`skiCost`, `skiWorst`, `skiWorstScan`, `walk`, `cowWorst`, `cowForm`, `lay`, `set`, `state`).
  `dynamic-array.html`: the past written (size, copies), the future situated (push, pop, a random future, the worst one);
  g 1.5–4; shrink at 1/g² (the band), 1/g (the thrash) or never; C₀ the supplied scale; panels: the array, the load on the
  levels with the band and its landing at 1/g, copies per operation, capacity against size (C₀ the near field, one
  reallocation a level past it), copying alone against time × space. `?g=&rule=band|thrash|never&C0=&p=&n=&play=1`; hook
  `window.__dynamicArray` (`make`, `push`, `pop`, `step`, `state`, `thrash`, `staircase`, `product`, `copiesAlone`, `set`).
  No paper links them now. Not in the flying page.
- `focus.html`: **the focus is the corner** (25 Oct 2026, Tom: "could you create a demo of the idea the point of focus
  defines the corner."; SPN R501; OFS §8 "The corner follows the focus" and Corollary 6.1), a standalone page, plain canvas.
  Nine things from 0.6 to 9,000 units off over the half turn; the reader's frame a quarter turn (its K equal-angle addresses,
  the corner its bisector) and its K distance addresses at H·tan(kπ/2K) on the reader's lay. Tap a thing: "look at it"
  turns the frame onto it and draws it at H, so it reads v/h = 1 and d/H = 1 and its cells are the finest, π/K relative
  to their place; "look past it" leaves the corner where it was (the grain (π/2K)(s + 1/s), outside the quarter turn
  another facing). The grain curve serves both corners. Below, the travel E|g(X) − g(c)| to the next look, X uniform by
  turn weighted 1 + a·cos 2θ, on the angle, the levels and the in-place lay, all least at the law's median (1 at a = 0,
  0.821 at 0.2, 0.627 at 0.5), as `runs/ofs/focus.py`. A "should", no claim about readers. `?focus=&K=8|16|32&a=&mode=past`;
  hook `window.__focus` (`relCell`, `median`, `travel`, `bestFocus`, `things`, `readingsOf`, `set`, `state`). Not in the
  flying page.
- `fpv.html`: **the crosshair is the corner** (25 Oct 2026, Tom: "the insight might be useful for FPV games."; "yes, lets
  push this idea. i'm intrested in the geometry, not realism."; "yes, build the demo"; SPN R502, R503; FPV), a standalone
  page, plain canvas, geometry only. A first-person view laid by its addresses: across, the direction from the crosshair
  (equal angles, ±60°); up, each thing's depth address in K cells (16, 32, 64), every cell the same room on the screen, by
  the turn about the focus ((2/π)·atan(d/f), the focus at ½), log depth or the standard buffer; 140 things over 10³ or
  10⁷ and eight pairs of twins 1.25 apart (in one cell drawn as one); each thing coloured by its cell over π/K. Tap a thing
  to look at it (the view turns onto it, H its distance, a slide in levels); turn ±20°, focus ÷2 ×2; "fly at it" (R504, FPV
  run 2) moves the eye straight at the focus at d₀/8 a second with H locked on it, the target held at ½ while the world
  beyond streams through the corner at K/(πτ) cells a second, and "back home" returns. The strip: the
  three schemes' edges along ln d (the turn's mirrored about f) and their relative cells, the band where the turn is
  finer than log depth (±acosh(ln(X/n)/π) nats) shaded; the readout gives the focus's cell under each scheme, the band,
  the mirror pair and twins told apart. `?focus=&scheme=turn|log|z&K=16|32|64&X=3|7&yaw=&f=`; hook `window.__fpv`
  (`addr`, `cellOf`, `edge`, `rel`, `things`, `twins`, `twinsApart`, `flowAt`, `set` (with `home`, `fly` seconds), `state`).
  Where this might be used in games and simulations: `plans/fpv-games-note.md` (R504; a playground, not OFS). Not in the flying page.
- `fpv-game.html`: **friend or foe** (25 Oct 2026, Tom: "3", to "a small game with 8–16 depth bands", the games note's last
  step; SPN R507), a standalone page, plain canvas, geometry not realism. A first-person view at equal angles (±50°), turned by
  a drag or the arrow keys; 16 pairs about the eye, each a red foe and a blue friend on nearly one line of sight, drawn by
  angle (the same size whatever the distance), their log-ratio swinging ±ln 1.35/2 so which is nearer swaps; depth seen in K
  bands (8, 12, 16), a pair in one band z-fighting in stripes; a shot (tap, space) hits what is drawn at the crosshair (foe
  +1, friend −1). Schemes: the turn about the focus (H held on the pair under the crosshair, moved past 0.4 nats, FPV run 5),
  log depth and the standard buffer over [1, 2000], true depth. A steady bot (180° a second, 0.15 s to react, shoots only a
  foe clearly in front) on a seeded 60 s round: at K = 16 the turn 98 foes, log depth 17, the standard buffer 0, true depth
  94 (looks told apart 91%, 13%, 0%, 100%). A bot, not a player. `?scheme=turn|log|z|true&K=8|12|16&seed=&bot=1`; hook
  `window.__fpvGame` (`cellOf`, `addr`, `makeWorld`, `pairsAt`, `frontAt`, `resolvedAt`, `focus`, `bot`, `step`, `shoot`,
  `set`, `state`). Not in the flying page.
- `slide-rule.html`: **the reader is a slide rule** (27 Oct 2026, Tom: "the interesting thing about a tower of relations is
  that there are cascades of cancelelations."; "I doubt readers spend much time do ratio math."; "lets see this in action in
  a demo"; SPN R536; `plans/tower-note.md` §2⅞⅞⅞), a standalone page like `focus.html`, plain canvas. N things (6, 12, 24)
  uniform by turn over the quarter turn, each with a writer's distance (scale the world k moves every distance, no
  reading). The straight rule: the stock lays each reading v/h at its level, log₂; the slide's 1 (the corner), dragged or
  snapped to a thing, reads every ratio to it at once, checked against division; N places for N(N − 1)/2 ratios. A tower:
  a chain of links laid end to end from its last thing lands on its first, the middle places struck out; closed into a
  loop, no gap; a misread second link or a small seeded error on every link leaves a remainder the loop shows but cannot
  place. The circular rule: a new zero on a thing reads every direction as a turn from it, against tangent subtraction.
  `?N=6|12|24&seed=&k=<log10 k>&zero=&chain=i,j,…&loop=1&misread=<percent>&noise=<levels>&turn=`; hook
  `window.__slideRule` (`things`, `reading`, `level`, `ratio`, `divide`, `slideRead`, `chain`, `turn`, `counts`, `set`,
  `state`). Not in the flying page.
- `plane-sphere.html`: **why the plane is special** (29 Oct 2026, Tom: "What's next", then "Yes"; SPN R583; essay 13; EUL),
  a standalone page like `slide-rule.html`, plain canvas. The plane: a reader at z in the unit circle (drag it), its uniform
  turn's landings L, harmonic measure from z, the uniform law pushed through the disc's Möbius map (numerically, from the
  map) and 2L − U drawn as one curve; harmonic measure's mean point z, the landings' centroid z/2. The sphere (the reader on
  the axis at r): harmonic measure (mean r), the spherical Cauchy at ρ = r pushed through a boost (mean coth η − η/sinh² η),
  the nearest harmonic measure and the best a·L + b on EUL's 401-point grid (run 1's gaps and residuals). Walkers
  (walk-on-spheres, seeded) histogrammed in both. Turns: two in the plane in either order one place; a book turned about x
  then y against y then x (120° apart at 90°). `?r=&beta=<degrees>&a=<degrees>&walk=1`; hook `window.__plane` (`plane`,
  `planeMeans`, `sphere`, `sphereMean`, `bestR`, `fitL`, `boostCheck`, `turnGap`, `walk`, `set`, `state`). Not in the flying page.
- `epicycles.html`: **circles and standpoints** (3 Nov 2026, Tom: "I wonder if cauchy here could do the same thing", of
  epicycles, then "Yes, add it to the papers and build the demo"; SPN R633, R634; EPI), a standalone page, plain canvas,
  EPI's arithmetic at 2,048 samples. A closed outline (one dent, two dents, a broad shape, one pole) drawn three ways: the
  best n epicycles chained (play the pen); from a height γ, every circle shrunk by e^(−γ|k|), none moved; aimed
  Takenaka–Malmquist terms (Qian's greedy, a = 0 first on each part), their standpoints drawn in the outline's own plane;
  beside it the error against terms for both. The dent 13 aimed terms against 85 circles to 10⁻³, the broad shape 19
  against 10. `?shape=dent|two|broad|pole&show=circles|blur|aimed&n=&g=`; hook `window.__epi` (`shape`, `coeffs`,
  `fourierErrs`, `afd`, `blurScaled`, `blurDirect`, `firstBelow`, `set`, `state`, `M`). Not in the flying page.
- `head-turn.html`: **turning the head** (17 Oct 2026, Tom: "can you get parallax from just rotating your head", "yes", then
  "1,2,3"; SPN R339, R340; HTP), a standalone page, plain canvas. The head's axis, the eye r in front of it, a turn Δ
  carrying it along the chord 2r·sin(Δ/2); seven posts (0.5 m to 500 m) read before and after and crossed with the turn
  known: r = 0 places nothing and shifts nothing; r > 0 places each post exactly, in r, while its parallax is above ε,
  out to r·sin Δ/ε (the eye's sideways step); "r known" writes metres; fixating the 2 m post, nearer posts shift one way
  and farther the other. Presets: the head (0.1 m, a quarter turn: 100 m at 1 mrad), the eye alone (7.6 mm, 10°, 1
  arcmin: 4.5 m), a pure turn. `?r=&t=&eps=mrad|arcmin&fix=1&known=1`; hook `window.__headTurn` (`bearing`,
  `triangulate`, `parallax`, `reach`, `shift`, `posts`, `set`, `state`). Not in the flying page.
- `recover.html`: **recovering a body** (17 Oct 2026, Tom: "lets do a stand alone demo for this. show the unit sphere, the
  wedge on the sphere. and the 3d shape that it recovers"; SPN R348, R349; RSH, `plans/rsh-plan.md`), full screen, three.js
  like `wedge.html` (the same pinned CDN version and test route). A Levels body (games.html `bodyOf`, copied; every band
  in full) in the middle; to its left the census, one reader at the centre sweeping 4,096 directions (a Fibonacci lattice),
  each reading the direction to the point it meets, drawn at H: the unit sphere, the same for every body; on it the wedge,
  one octant placed by the longitude and latitude of its triple corner and a turn (as `wedge.html` step 7), its readings
  [h : v : v₂], an eighth of the directions, v ≤ h for half, the near field in both a third, its part of the body lit; to
  the right the three readers' body in |AB| (a triangle 0.12 of the least half-extent about the centre, the squarest pair's
  rays crossed), drawn at one length, and in step 5 the teal points with |AB| carried in landing on the body. Five steps
  (the body, one reader, the wedge, three readers, one length); body ◀ ▶ and another; scale the world (readings and points
  in |AB| unmoved). Step 6, many bodies (SPN R350; Tom: "what if the reader was looking at many 3d objects at once?";
  RSH runs 2–3): 24 bodies in one wedge, d 4 to ~16,500, six planted behind others; the census from the middle painted by
  the first body each direction meets (30,000 directions of the field's cap; the census turned to face the eye, the field
  to point right); three readers |AB| = 1 apart on flat screens of pixels ε wide (slider, or exact); the field on the
  reader's lay (corner at H = 8, then 1 + ln s), each body by its band against the world: shape (teal, drawn larger),
  place (gold), a direction (red ray), hidden; faint dots where they truly are; the wedge dims the bodies outside it.
  Step 7, the inscribed reader (SPN R351; RSH run 4): one reader sweeps the whole wedge evenly, 256 × 256 addresses even
  in azimuth and height (left: Lambert's cylindrical equal-area map with the three corners), each painted by the first
  body met; v ≤ h ½ and the near field ⅓ whatever is met; the met addresses' median where the bodies lie, at the corner
  for "mirror the field" (12 bodies and their mirrors across v = h, distances skewed near); the three readers' pixels ε
  in altitude and azimuth (`angleRead`), not a flat screen.
  `?step=1..7&body=&lon=&lat=&roll=&k=<log10 k>&eps=<log10 ε>|0&mirror=1`; hook `window.__recover` (`recover`, `bodyFrame`,
  `bodyOf`, `wedgeQuat`, `inWedgeOf`, `wedgeReadings`, `sharesOf`, `many(kind)`, `manyRead(eps, k, kind, pix)`,
  `placedBody`, `enterBody`, `screenRead`, `angleRead`, `mapPaint`, `mapAddr`, `MB`, `set`, `state`, `frames`, `webgl`,
  `hud`). Not in the flying page.
- `moon.html`: **one moon** (17 Oct 2026, Tom: "lets say we have a single moon moving across the sky … central sweep for
  that … inscribed sweep for that"; "the inscribed sweep would encompass the entire wedge"; "the inscribed sweep detects
  ratios of moving bodies, and the central sweep paints them"; SPN R352; MON), a standalone page, plain canvas. Levels
  body 3's waves at stretch 1 (or smooth), its centre on MON run 2's path (40 out, 20° off straight toward home, 32 ticks,
  d 40 to 15). Panels: the inscribed sweep, the whole wedge as Lambert's equal-area map (1024 × 1024 addresses; only the
  moon's bounding cone tested), the patch detected and its track; the close-up, one pixel a cell; the central sweep's
  painting R/GM from the moon's centre over 2,048 directions, held now and painted so far, seen from the start. Readout
  from the detections alone: ω, τ (a five-tick slope of ln s), the path angle; the referee; scale the world (no detection
  moves); "radius known" (1,737 km) writes distance and speed. `?t=0..31&smooth=1&k=<log10 k>&truth=1&known=1`; hook
  `window.__moon` (`detect`, `readout`, `paint`, `centre`, `moonOf`, `set`, `state`, `hud`). Not in the flying page.
- `from-home.html`: **the face from home** (18 Oct 2026, Tom: "do we have both an inscribed and central sweep views of the
  moon and. it is possible to have both?", "help me understand what this means?", then "create a demo to explain"; SPN R355;
  CFH), a standalone page, plain canvas. A slice through MON's moon (body 3 on its great circle z = 0) on MON run 2's path in
  the plane, 4096 rays over the quarter turn. Ranges (each ray's distance to its first surface point; the signal's speed the
  bridge): every hit on the outline, the face exactly with the centre given, to a few percent with it fitted (a circle each
  tick, a line through the centres), and the fitted track writes distance and speed. Silhouettes alone: the visual hull
  in the moon's frame (kept between the run's two edge rays at every tick), containing the moon, tight where an edge grazed
  it and loose elsewhere; its track given, or read from the detections (in the plane a width of two edges, coarse: the
  hull lands off the moon). Panels: from home, at the moon, the moon's frame (drawn by the referee where everything truly
  lies, + the readers' fitted centres), the painting round the moon. `?t=&ranges=0|1&hull=0|1&fit=1&smooth=1&k=<log10 k>`;
  hook `window.__fromHome` (`detect`, `ticks`, `rangedTrack`, `silTrack`, `rangedPoints`, `hullOf`, `seenOf`, `touchedOf`,
  `compare`, `centre`, `rOf`, `compute`, `set`, `state`, `last`, `hud`). Not in the flying page.
- `depth.html`: **the floor's depth** (18 Oct 2026, Tom: "the arrays work good with math.floor, but we are throwing away alot
  of data … its another dimension actually, maybe we could use multi-dimensional arrays", then "both"; SPN R374; DYH), a
  standalone page like `one-read.html`. The cell (level j, index k) is the point m + iγ of the upper half-plane (m its
  middle, γ its half-width); the floor keeps level 0, each binary digit a step down. Rows by level ("in levels", each ln 2
  tall) or by γ ("as the plane"); two places' descents; L levels kept, the rest totals (a binomial cascade made from the
  addresses, never stored, the kept cells adding to 1); the Cauchy read from the kept cell's point, half in its cell; the
  readout gives d in the plane, the tiling's steps with sideways neighbours and the tree's alone. "Two fades": the cell
  average |sinc(πn)| against e^(−2πnγ), never closer than 0.22. Since 19 Oct (Tom: "update depth.html"; DYH runs 2–3,
  OFS §8 "What the height fixes"): how much of each level a reader at its own cell's point keeps (a step in closed form,
  or a smooth bump, the Gaussian's derivative at w'/4) against the floor's step; telling two sources apart through four
  kernels (Cauchy, Gaussian, sech², Laplace's cusp) with a fainter second; the window open (2γ) and closed
  ((2/π)·arctan(tanh πγ)). `?x=&x2=&L=&g=<γ/w>&view=levels|plane&kind=step|smooth&kern=cauchy|gauss|sech|laplace&sep=&amp=`;
  hook `window.__depth` (`cell`, `share`, `dist`, `area`, `graph`, `tree`, `digits`, `descent`, `fade`, `avg`, `maxDiff`,
  `bestGamma`, `mass`, `drawn`, `RH`, `RG`, `keep`, `halfLevel`, `maxima`, `thresh`, `windowOf`, `set`, `state`). Not in the
  flying page.
- `boost-sky.html`: **sampling a boosted sky** (20 Oct 2026, Tom: "seems like cauchy could provide more run-time options,
  not have to precalculate so much", "yes", then "can you demo this?"; SPN R402; IMS), a standalone page, plain canvas. A sky
  importance-sampled under a boost along the axis (rapidity η, 0–4), the light per solid angle f = D^k·L (k = 2 arrivals,
  4 beaming), the payload L uniform or a sun (vMF κ = 500 at 60°). Four samplers: uniform; the Cauchy (uniform directions in
  the sky's frame pushed through the boost, no table); the table rebuilt per view (64 × 128, 8,192 evaluations a change);
  mixed (L tabled once in the sky's frame, pushed through the boost). Panels: the sky as seen and in its own frame, both on
  the level ln tan(θ/2), on which the boost is a slide of η, with 2,000 sampled directions; each sampler's V by quadrature
  (4 × 4 Gauss–Legendre in 128 × 256 cells) at this η and against η. A lens (Tom, 20 Oct: "add a lense to see where it
  breaks"): θ′ = θ + (λ/2)·sin 2θ on the seen angle, not a Möbius map for λ ≠ 0; the pushed directions' miss from the
  nearest spherical Cauchy, the bias of the shortcut keeping one z, the lens's derivative per sample removing it (a
  normalizing flow, not closure); the sky's levels as ticks, even under the boost, bunched by the lens. The Cauchy refit to the lens (Tom: "can we make cauchy  handle the lense"): one or three slid
  spherical Cauchys (½·sech²(t − s) on the level) fitted by EM to the lensed addresses and sampled directly, unbiased, V
  0.060 and 0.0022 at λ = −0.5, η = 2 (uniform sky); a squeezing lens (λ > 0) no better with three, since a mixture of the
  family can only be wider than one member. Off the axis (Tom: "try off axis cauchy"): a spherical Cauchy tipped off the
  axis, its azimuth drawn at random, is a ring (closed density, `ringP`); one or three rings fitted by EM (`fitRings`,
  two starts, the on-axis fit among them) take the squeezing lens λ = 0.5 at η = 0.5 from V 0.187 to 0.0011. The lens
  table waits until the controls rest (about a second of fits).
  `?eta=&k=2|4&sky=uniform|sun&show=uniform|cauchy|table|mixed&lens=&play=1`;
  hook `window.__boostSky` (`variance`, `lensStats`, `lensRefitV`, `fitLens`, `lensRingV`, `fitRings`, `ringP`, `lensOf`, `lensInv`, `lensJ`, `samples`, `seenTable`, `restTable`, `Lof`, `toSeen`, `toRest`, `set`, `state`,
  `curveFor`). Not in the flying page.
- `payload-free.html`: **the payload doesn't matter** (20 Oct 2026, Tom: "how can we visualize this?", "but the amazing thing is
  that the payloads are irrelevent.", then "yes"; SPN R405), a standalone page, plain canvas. One fan of n rays at equal angles
  (15, 63 or 255, the middle one at 45°), fixed; the world behind it changes (a row of trees, a straight wall, a curved wall
  round home, stars at every distance, one sun, noise, nothing at all), scaled by S from 1 to 10¹² or of unknown size, drawn
  on the reader's lay (d to H, then 1 + ln d). Each ray is painted by what it meets; the reading taken back from the hit
  (y/x, or the ray's own direction at the horizon) is checked against the turn's own tan θ, with the median and the split
  at the corner; a strip shows the fixed addresses over the changing payload (colour and distance). Beside it an
  equal-metres reader (the same count spaced up a line one H away to the world's extent), moving with S and with nothing
  to space against when the size is unknown or the world empty. The sweep (20 Oct, Tom: "we should be able to sweep the
  payloads", "the sweep would just show as we sweep, new payloads become visible over the sweep."): the hand (gold) passes
  the addresses in order from zero; every address is drawn from the start, faint, and what arrived shows only once passed
  (a button and a slider; `?sweep=0` sweeps on opening, another value stops there).
  `?world=trees|wall|curve|stars|sun|noise|empty&s=<0..12>|unknown&n=&play=1&sweep=<0..1>`;
  hook `window.__payloadFree` (`fan`, `worldOf`, `hit`, `readings`, `median`, `metresFan`, `lay`, `WORLDS`, `set`, `state`).
  Not in the flying page.
- `payload-free-3d.html`: **the payload doesn't matter, in 3D** (20 Oct 2026, Tom: "how would we do the same visual but in
  3d.", then "yes"; after `payload-free.html`, OFS Theorem 6(a) and Proposition 5(e)), a standalone page, three.js like
  `wedge.html` (the same pinned CDN version and test route) for the scene only: the geometry and the flat panels are a plain
  script, so the hook works without WebGL. The addresses: n × n cell centres of Lambert's map (16, 32 or 64), uniform over
  the octant in azimuth and height, fixed. The worlds (a forest of trunks, a room with home in its floor corner, a dome round
  home, stars at every distance, one sun, noise, nothing), scaled by S from 1 to 10¹² or of unknown size; each ray painted by
  the first thing met, its [h : v : v₂] taken back from the hit and checked against the grid's own, so every count is the
  grid's (v ≤ h, v₂ ≤ h, v₂ ≤ v a half each, the near field a third) in every world. Panels: the scene on the reader's lay
  (orbit; arcs at H and each tenfold, the corners dashed), the wedge from home (the triangle h + v + v₂ = 1, medians the
  pairs' corners), Lambert's map painted, and an equal-metres flat screen one H away along h out to the world's extent
  (needs it; none when unknown). The sweep, as on the 2D page: the hand passes the addresses round in azimuth along a row,
  then up a row; the Lambert map and the triangle fill behind it.
  `?world=forest|room|dome|stars|sun|noise|empty&s=<0..12>|unknown&n=16|32|64&play=1&sweep=<0..1>`;
  hook `window.__payloadFree3d` (`grid`, `worldOf`, `hit`, `readings`, `counts`, `metresScreen`, `lay`, `WORLDS`, `set`,
  `state`, `frames`, `webgl`). Not in the flying page.
- `star-field.html`: **an infinite star field** (21 Oct 2026, Tom: "Stars are a great way to show what the cauchy is doing.
  … letting the user browse an infinite star field would really get the point home. also, mouse moving or clicking the star
  should show its index."; then, of the first build: "the key point to drive home is that N is invisible to the reader. Its
  always the same, N*2 is perceived the same as N. this demo does not show that. the far field gets dense, from the writer's
  view, but from the readers view, his view never changes, its always the proportional near field."; SPN R406), a standalone
  page, plain canvas. Stars evenly over the quarter plane, made from their cells, never stored: level 0 d ≤ 1 u (G × G cells,
  G = 2), level j ≥ 1 2^(j−1) < d ≤ 2^j (3G·2^(j−1) across by G·2^(j−1) out, even in area), one star a cell by a hash; the
  index G²·4^(j−1) + row·across + place (BigInt, `fromIndex` back). A world of N stars is the first N by index rounded up to
  whole rows (a row holds one star in every column, so where the count stops favours no direction), N = 2^m (2–60, ×2, ÷2)
  or ∞. Two views. The writer's: the map on the reader's lay, pan and zoom to any level, stars one by one where they fit,
  else shaded; point for the index, click to pin, type an index to fly there. The reader's: each star a direction only,
  counted exactly at the reader's K addresses (128, 512, 2048; whole columns where they fit an address, star by star in the
  near levels), each address a ray as long as its share × n on its unit circle, v/h then h/v in proportion, at N and at 2N:
  the same circle (apart by 10⁻², 10⁻⁵, 10⁻⁸ at 2^20, 2^30, 2^40), half past the corner. With fewer stars than addresses
  the reader sees single stars. H (R407, R408), 2^−4 to 2^12 u: the writer's map laid at d/H then 1 + ln(d/H), every star
  sliding along its ray, the reader's view unmoved; a ruler of the reader's n addresses along distance, H·tan(kπ/2n),
  half inside H at every H, the near ones' widths in proportion to H. Both readers, one K (R410; Tom: "the reader interacts
  with K,  the writer interacts with N."): the K × K polar grid on the in-place lay (d/H inside H, 2 − H/d past it, 2H
  across, the far rings mirroring the near), 2,500 of the world's stars drawn at random, a star's direction address
  (the address reader's, unmoved by H) and distance address (the payload reader's, moved by H). (The first build, 21 Oct, showed instead a sky lit by stars of size ρ, the lit share
  1 − e^(−2^L/λ), Olbers; it put N into the reader's view and was replaced.) `?N=<log2 N>|inf&H=<log2 H>&K=128|512|2048&star=<index>`;
  hook `window.__starField` (`star`, `indexOf`, `fromIndex`, `countBelow`, `worldOf`, `counts`, `readerView`, `nearCount`,
  `lay`, `distanceAddresses`, `gridCell`, `inPlace`, `starNear`,
  `toScr`, `toPic`, `view`, `set`, `goTo`, `fit`, `state`). Not in the flying page.
- `star-field-3d.html`: **an infinite star field, in 3D** (21 Oct 2026, Tom: "in 3d .     let use change the size of H.";
  then the same correction as the 2D page; SPN R406), three.js like `payload-free-3d.html` (the same pinned CDN version and
  test route) for the writer's scene only; the field, the index, the reader's view and the hook are a plain script. Stars
  evenly through the octant: level 0 d ≤ 1 u (G³ cells), level j ≥ 1 (7G·2^(j−1) round in azimuth × G·2^(j−1) up in height,
  Lambert's cells, × G·2^(j−1) out, even in volume), eight times as many each level; index G³·8^(j−1) + ((out)·(up cells) +
  up)·(round cells) + round (BigInt); a world of N stars rounded up to whole rows, N = 2^m (3–60) or ∞. The writer's scene:
  each star along its own ray at d/H, then 1 + ln(d/H) past the corner (the gold sphere); H a slider (2^−4 to 2^12 u) slides
  every star along its ray; orbit, zoom toward the cursor, levels too full thinned to a seeded random choice of real stars,
  drawn about the point looked at; point at a star for its index, click to pin, type an index to fly to it. The reader's
  view: each star a direction only, counted exactly at K = n × n cells of Lambert's map (n 16, 32, 64), shaded by share (one flat
  colour when even), at N and at 2N: the same map; every pair at its corner (½), the near field a third; H changes none of
  it. The reader's addresses in distance (SPN R407; Tom: "Reader has fixed number addresses.  Setting H, splits them between
  the near and far fields.   Small H still has 50% of the addresses but proportionally they are much smaller."): a ruler on
  a log scale of distance, the n addresses at d = H·tan(kπ/2n), half inside H (teal) and half past it (violet) at every H,
  the near ones' widths in proportion to H (the first 0.049 H at n = 32).
  `?N=<log2 N>|inf&H=<log2 H>&n=16|32|64&star=<index>`; hook `window.__starField3d` (`star`, `indexOf`, `fromIndex`,
  `countBelow`, `worldOf`, `counts`, `readerView`, `nearCount`, `placeOf`, `lay`, `inWorld`, `distanceAddresses`, `set`, `goTo`, `state`,
  `frames`, `webgl`, `drawn`, `thinned`). Not in the flying page.
- `star-dial.html`: **browsing the stars** (21 Oct 2026, Tom: "I would like to combine the dial with the wedge to browse an
  infinite starfield.     we also need a way to set H."; SPN R423), a standalone page, plain canvas, after `wedge-browse.html`
  (its view from home and the dial's two needles) and `star-field-3d.html`. Two zooms, one a reader: the dial moves the
  directions (the gold a rate, the blue a place, letting go re-centres, the wheel the radius w, a tap reads), H the distances
  (a ruler in the panel to drag or tap, ÷2 ×2, [ ], shift+wheel; H = 2^k u, k −4 to 24). The field, without end and never
  stored: level 0 d ≤ 1 u, level j 2^(j−1) < d ≤ 2^j, 8^(j+1) stars (even in volume, level 0 7/8 as dense), on Lambert's
  square of the octant cut in quarters, level j's leaves at depth ⌊(3j + 3)/2⌋ with 1 or 2 stars; index 8(8^j − 1)/7 +
  (row·2^D + column)·(a leaf) + which (BigInt, `fromIndex`). H holds n = 32 addresses to H and 6 doublings past it
  (H/32 to 64H, whole levels): nearer merged into home, farther past the held edge, without end and not drawn. Any cell's
  count of held stars is exact, so the drawn totals and stars add to the held exactly at every H (2,396,744 at H = 1,
  ~10¹⁹ at 2^14). LOD as `wedge-browse.html` (cells largest on screen first to 6,000; ≤ 12 stars opened into stars); the
  totals drawn thinned, every held star with one chance (real stars, each level by its share), a cell's own stars in full
  only where sparse on the screen. No star moves on the screen with H. The inset: the hand's ray, its stars at atan(d/H).
  Go to a star: the drawing on it, H at its level, w so the cell round it opens. `?w=<log2 w>&H=&mu=μ₁,μ₂&star=<index>`;
  hook `window.__starDial` (`star`, `indexOf`, `fromIndex`, `countBelow`, `Dof`, `Mof`, `kidsOf`, `count`, `heldTotal`,
  `heldOf`, `starsIn`, `sampleOf`, `dispOfDir`, `dispShares`, `lambdaOfDir`, `dirOf`, `screen`, `drawn`, `view`, `hold`,
  `release`, `set`, `goTo`, `under`, `hud`). Not in the flying page.
- `blueprint.html`: **one blueprint, three vantages** (22 Oct 2026, Tom: "maybe the better way to show the reader and writer is
  with a large real estate blueprint.   show the three observer vies, as a writer, a payload reader and the address reader.";
  SPN R424; OFS "Three vantages"), a standalone page, plain canvas, after `room.html` and `writer-readers.html`. A lot 48 × 32 m:
  a house of six rooms, a garage, a shed, four trees, a fence, doors left open as gaps (walls are segments, trees circles).
  The writer: the blueprint, every length in one unit chosen by k (rooms' dimensions, the lot's, a round scale bar), the
  number line's grid. The payload reader: tap to stand it anywhere; 128 given directions all round, the range along each
  to the first thing met, drawn over the ranges' geometric mean (the shape; a₀ never read), ranges past 2.2 of the mean at
  the rim. The address reader at a home corner (the lot's, the far corner, the living room's, the garage's), h along one
  wall and v along the other: 256 uniform directions of the quarter turn, each [h : v] painted by the first thing met, as
  a fan at one radius and laid straight on g = (2/π)·arctan(v/h), with each thing's share of the addresses; no distance.
  Scale the world (k 1/100 to 100) moves the writer's lengths and the payload reader's ranges by k, its shape and no
  address. Hover a thing in any view to light it in all three. Write (SPN R425; Tom: "yes", to "write the room" on both
  pages): the address reader takes one stride (0.7 m at k = 1, 30° off its first wall) and reads again; each corner seen
  from both is two rays crossing, its place in strides, unmoved by k; the stride counted writes it in metres.
  `?k=<log10 k>&at=x,y&home=lot|far|living|garage&write=1`; hook `window.__blueprint` (`world`, `cast`, `payload`,
  `addresses`, `writer`, `writeFrom`, `CORNERS`, `HOMES`, `THINGS`, `set`, `state`). Not in the flying page.
- `blueprint-3d.html`: **one blueprint in 3D** (22 Oct 2026, Tom: "good. how can we improve this, how about a 3d view", then
  "yes"; SPN R425), full width, three.js like `wedge.html` (the same pinned CDN version and test route) for the two 3D views
  only: the property, the casting, the readings and the hook are a plain script, so the hook works without WebGL. The
  blueprint's lot with heights: rooms 2.7 m, lintels over the doors from 2.1 m, ceilings (roofs from above), the shed 2.2 m,
  the fence 1.2 m, furniture as boxes (sofa, tables, counter, beds, a car), trees as trunk and crown. The writer: the model
  to orbit, each room's three lengths and the lot's in the unit k calls for, a round scale bar; tap a floor to stand the
  payload reader. The payload reader at eye height (1.6 m) in a room or the garden: 2,048 given directions (a Fibonacci
  lattice), a range along each, drawn as a shell over the geometric mean (clipped at 2.2, open sky faint at the rim), its
  own orbit. The address reader in a floor corner (living room, kitchen, a bedroom, the garage, the lot's corner), h along
  one wall, v up, v₂ along the other: 64 × 64 cells of Lambert's map, each [h : v : v₂] painted by the first thing met,
  shown from home as the triangle h + v + v₂ = 1 (medians the pairs' corners, the near field outlined) and as the map
  (the corner curves dashed); v ≤ h, v₂ ≤ v within 0.01 of ½, v₂ ≤ h exactly ½, the near field 0.3328, from every home.
  Write the room: one stride (0.7 m, 30° off h along the floor), every wall end, lintel and furniture top corner seen from
  both crossed in strides, the stride counted writes metres (the living room 12 × 8 × 2.7 m from 27 corners, to 10⁻¹⁰).
  Hover links the model, the shell, the triangle and the map. Scale the world moves the writer's numbers and the ranges
  by k, the shell, the addresses and the places in strides not at all.
  `?k=<log10 k>&at=living|kitchen|bedroom|bath|garage|shed|garden|back&home=living|kitchen|bedroom|garage|lot&write=1`;
  hook `window.__blueprint3d` (`world`, `cast`, `payload`, `addresses`, `counts`, `writer`, `writerBox`, `wedgeHorizon`, `writeFrom`, `strideOf`,
  `standAt`, `HOMES`, `SPOTS`, `GRID`, `SPHERE`, `CORNERS`, `set`, `state`, `last`, `frames`, `webgl`). Not in the flying page.
  Since R426 (22 Oct; Tom: "the problem is that cauchy is passive, and furniture does not send signals."; "so the reader in
  these demos is a sphere"; "yes, they should.     the writer then is the sphere around the entire system."): on both
  pages the reader is a sphere (a circle in 2D) round one point, looking out, its radius H, every direction painted by the
  light arriving from the first surface on its line (nothing in the property sends), no distance; ranges only with "send
  a pulse" (`?pulse=1`), labelled as writing (the pulse carries the signal's speed and a clock, R388). The writer's sphere
  (circle) is round the whole system, looking in, its radius the lot's half-diagonal, an amount (28.8 m at k = 1;
  `writerSphere(k)` on the 3D page; the 2D plan is fitted to it). The corner reader's wedge is one octant of the reader's
  sphere.
- `writer-box.html`: **the writer's box** (22 Oct 2026, Tom: "lets create a new demo, full screen, with a 3d box "writer" and
  a 3d wedge inside it. let the user move the wedge around in 3d space, show the 3d wedge as part of a larger sphere. the
  wedge is the addresses to points on the box."; SPN R445, R446; OFS §3.7), full screen, three.js like `wedge.html` (the
  same pinned CDN version and test route) for the drawing only: the geometry and the hook are a plain script. The writer a
  box (14 × 7 × 10 by default, `?box=`), its three number lines through the middle with ticks on both signs, nothing round.
  A reader inside it: a sphere of radius H round its standpoint, the other seven octants faint, one octant the wedge
  (translucent, coloured by address), its edges h, v (its own up), v₂ run out to the box's faces and the arcs its faces
  trace there (its horizon). The addresses: n × n cells of Lambert's map of the octant (8, 16, 32), uniform over it, each a
  direction [h : v : v₂] (two numbers), its ray landing on a point of a face (three numbers, the writer's); the one between,
  the distance, shown and never read. Colour h²·teal + v²·gold + v₂²·violet, the same on the sphere and on the box. Drag the
  gold ball (or arrows, page up/down, sliders) to move the wedge; turn it by its triple corner's longitude and latitude and
  a turn about it, an octant of the box, anywhere, spin; wander walks it through the box. Resize the box, H (the sphere's
  radius) and scale the world (k, numbers only): the landings change, the addresses and their shares never (v ≤ h, v₂ ≤ h,
  v₂ ≤ v ½ and the near field 0.334 at 32 × 32). The inset: Lambert's map painted by the face each address meets (the
  addresses fixed, the paint the world's), the corners dashed; point at a dot or a cell for its address, where it lands and
  the distance. Three vantages (SPN R447; Tom: "we have three situations. The perfect demo would be able toggle between all
  three, the writers vantage, the inside hemisphrical vangate, and the outside hemisphrical vantage."), toggled in the
  panel, keys 1–3 or `?view=`: the writer (an orthographic camera, parallel rays from no standpoint, the box whole, every
  landing three amounts); the address reader (inscribed, the inner hemisphere: the camera at the standpoint looking down
  the triple corner, so the wedge is the triangle h + v + v₂ = 1 with the pairs' corners its medians, each address painted
  by the face its ray meets, no box, no distance); the payload reader (central, the outer hemisphere: an amount along each
  given direction, drawn over their geometric mean, clipped at 2.2: the box's corner as a shape, unmoved by k, the mean by
  k). `?x=&y=&z=&lon=&lat=&roll=&oct=+-+&H=&k=<log10 k>&box=X,Y,Z&n=8|16|32&rays=0&spin=1&view=writer|address|payload`; hook
  `window.__writerBox` (`rotOf`, `anglesOfRot`, `octantRot`, `addresses`, `hitBox`, `read`, `readAt`, `counts`, `horizon`,
  `shellAt`, `camera`, `set` (with `view`), `state`, `hud`, `apexScreen`, `frames`, `webgl`). Not in the flying page.
- `glass-box.html`: **the stained-glass box** (23 Oct 2026, Tom: "it might be possible to create a 3d cube with a sphere
  inside, the cube could contain an image of some kind and the images rays pass through the wedge to the reader.", then
  "make a new demo for this."; SPN R461; OFS §1's window, R460), full screen, three.js like `writer-box.html` (the same
  pinned CDN version and test route) for the drawing only: the geometry, the pictures and the paint are a plain script.
  The writer's box (10 × 10 × 10 by default) with a picture on every face, each as seen from inside facing it (stained glass
  seeded per face, a labelled 4 × 4 grid, or one's own, cropped to fill); the reader inside, a sphere of radius H and its
  wedge; n × n cells of Lambert's map (16–128), each address painted by the pixel its ray meets, the wedge's patch textured
  with that paint, a few hundred rays with light travelling in. Two views: the writer (orthographic, the faces turned toward
  the eye cut away) and the reader from home (the triangle painted). The ghost: the box g times as large about the reader
  (0.2 to 5), its pictures with it, paints every address alike; the share of addresses whose light started within H shown.
  Scaling the world changes no colour; moving or turning changes the colours, never the addresses. Inset: Lambert's map
  painted. `?pic=glass|grid&x=&y=&z=&lon=&lat=&roll=&H=&k=<log10 k>&box=X,Y,Z&n=16|32|64|128&ghost=<g>&view=writer|reader&rays=0&light=0&spin=1`;
  hook `window.__glassBox` (`read`, `readAt`, `ghost`, `ghostAt`, `changed`, `uvOf`, `pixelAt`, `setPictures`, `painted`,
  `counts`, `set`, `state`, `camera`, `hud`, `apexScreen`, `frames`, `webgl`). Not in the flying page.
- `central-reader.html`: **the central reader** (23 Oct 2026, Tom: "create a demo of the central reader so I can understand it
  better."; SPN R451, R452: classical results only), a standalone page, plain canvas, after `two-readers.html`. Since R453
  it opens with the hand (step 1; Tom: "the fingers are pure cauchy geometry, the readers does nothing, it is free. where
  ever he looks, this geometry is created."): the reader at home, 24 fingers uniform by turn over the quarter turn, read
  v/h (the Cauchy, median 1), the same at every look; ten things about it, each finger painted by the light of the first
  on its line, the paint all that changes with the look (`?look=`). Then the classical pieces as steps 2–6:
  the baseline (a circle read from its centre, the same amount along every given direction); a shape, ln r = a₀ + ρ·f(θ)
  (32 given directions, an amount along each, a point of two numbers; scale the world k moves every amount by k and the
  shape, each over the geometric mean, not at all); the modes (Fourier modes of ln r, n ≥ 1, from ratios of radii, a₀
  never; kept n ≤ L the outline comes back broad form first); off the centre (a reader at z, dragged, inside a circle: its
  even turn lands unevenly, the circle's law from z the Poisson kernel, harmonic measure, arcs (2α − arc)/2π, mean z, equal
  to twice the landing density less the uniform); one read (on a chord of 1, the ray from home at θ and the radius from
  the middle at 2θ meet, III.20; the address v/h unbounded, the point (h², hv) on its circle; arc over chord θ/sin θ to
  π/2). Steps 2–6 draw the classical polar reading from a shape's centre; since R453 the payload reader is the hand at home.
  `?step=1..6&look=<degrees>&shape=circle|egg|star|lumpy&rho=&k=<log10 k>&L=&z=x,y&t=<degrees>`; hook `window.__centralReader` (`hand`, `lightOn`, `THINGS`, `radius`,
  `point`, `central`, `modes`, `rebuilt`, `land`, `landingDensity`, `poisson`, `arcMeasure`, `poissonMean`, `oneRead`, `set`,
  `state`, `params`, `hud`). Not in the flying page.
- `ground.html`: **one's own height** (22 Oct 2026, Tom: "1,2", the second a demo of OFS §9's "The ground: one's own height as
  the base"; SPN R433, R434; after Sedgwick's horizon ratio), a standalone page, plain canvas. A reader on level ground, its
  eye at H (1.6 m); ten things (dog, child, door, ball, a twin one eye height tall, lamp post, car, tree, house, tower). The
  eye's picture (a level pinhole): the horizon at eye level cuts every thing one eye height up (teal below, gold above);
  the chosen thing from the side (F and E); the readings on the reader's lay, V*/H = (tan E + tan F)/tan F with the
  corner at 1, d/H = 1/tan F. "My eye height known" writes metres; scale the world (k on every length, the eye included)
  moves no reading, the metres by k; crouching moves every reading, not the metres; the premises break by a ½° tilt (the
  far things misread) and a ball thrown 1.2 m up (reads 4 times too tall and 4 times too far). `?H=&k=<log10 k>&known=1&tilt=1&lift=1&truth=1&sel=`;
  hook `window.__ground` (`OBJECTS`, `read`, `table`, `set`, `state`). Not in the flying page.
- `pool.html`: **pool from inside** (10 Oct 2026, Tom, sharing "Pool from Somewhere", an app from an earlier session: "each pool
  ball can explore its situation"; "Ours is most situated math, and could be all situated math"), a standalone page. Two tables,
  one rack, one strike: the referee (unsituated, world positions, d < r_a + r_b) and the table played from inside: each ball
  reads each other's direction and v = r_b/d, is told the other's reading h = r_a/d, touches at h + v = 1 (the line of
  `facing.html`; equal balls at the corner, 60° across), and works in its own size (size ratio v/h, masses (v/h)³, one
  material). Run 2: cushions read as the ball's own mirror image (v = r/(2·gap) = h, contact at the corner), pockets
  entered when they fill the view (v > 1); only one integrator and the clock unsituated, named; `?cushions=referee`. Run 3:
  a "signals" select reads the others late (c = 50), the late image taken as now or carried forward (`runLate`). Runs 5–6:
  a "table" select (the rack, or a field of four size levels, `rackField`) and an "ignore" select (`runField`). Panels: the table, the chosen ball's pairs as (h, v), its
  view round the turn. `?break=0..9&heavy=0`; hook `window.__pool` (`run(i, opts)`, the POL measures).
- `pool-infinite.html`: **the infinite table** (11 Oct 2026, Tom: "we could scale it up to infinite number of balls, but then
  zoom in to just see a small percentage of them, and only have to draw or calcualate the visible balls"; "yes"), a
  standalone page and POL runs 11–15's engine. A gas of hard discs (no cloth, e = 1, φ = 0.15, σ = 5) in a world 2^30 cells
  of 7.5 a side (10^19 balls): a window of balls round the reader (exact contact from inside, run 9), totals (N, P, E) in
  world-fixed dyadic cells beyond, each held at the level where it reads at the corner from the reader (a dozen a level);
  moving or zooming folds and unfolds cells exactly (seeded by place). The window's edge (what runs 11–15 found it needs): a
  mirror, and a band 2 deep held at the ring of cells' chemical potential (grand-canonical keeping at the activity from
  Henderson's equation of state, Γ = 1/s), its books charged to the ring, the mirror's pushes to the far field. The window
  follows the view while a ball is 6 px or more, then stays; zoomed out the cells show by level. Modes by `opts.mode`:
  edge (run 11), band (12), mirror (13), gc (14), ring (15, the page's); `opts.far` diffusion (the page's) | fluid | fluidwall
  (runs 16–18). `?zoom=&cells=0`; hook `window.__infinite`.
- `thin.html`, `ladder.html`, `sky.html`: **the physics correspondence** (9 Oct 2026, Tom: "create multiple demos that
  explain the physics correspndance"), standalone pages like `dial.html`. `thin.html`: the same signal, a smaller share
  (the inverse square; near, distance costs grains, far, light; the switch at one grain is the resolution limit;
  `?v=`, hook `window.__thin`). `ladder.html`: parallax, width and light, each giving out at its own limit (LAD;
  `?D=&photons=1`, hook `window.__ladder`). `sky.html`: Olbers' dark sky, the lit share 1 − e^(−L/λ) and every shell
  giving the same light (OLB; `?L=&always=1`, hook `window.__sky`).
- `play-points.html`, `play-resolve.html`, `play-ladder.html`, `play-sky.html`: **gameplay sketches** (9 Oct 2026, Tom:
  "explore game play possibilites in demos, each demo should focus on a narrow features. so they can be explored and
  iterated seperately"). Standalone, one mechanic each, nothing shared, so each can change alone: far bodies under a pixel
  (dim by 1/d², vanish, or a full-bright pixel; hook `__points`); events on approach (point, resolved, shape, terrain,
  surface; `__resolve`); distances earned rung by rung (parallax, then width and light per kind; `__navigator`); the sky
  filling as light arrives, the count a clock (`__skyfill`). `play-corner.html` (10 Oct, Tom: "situated is much better at
  certain things"): aiming a cut from the cue ball's view in the red's own size; f half-spans off its middle gives
  sin φ = f/2 at any distance (half-ball 30°, graze 90°: the ghost ball, h + v = 1; `__corner`). `play-trick.html` (10 Oct,
  Tom: "a fullscreen html canvas game … shows how that angle will propogate out, hitting all the other balls"): trick shots,
  full screen; the whole shot simulated ahead (pool.html's from-inside table, cloth MU 1.2) and drawn as paths, contacts
  and pots, then played from the same frames; drag any ball, undo; `?layout=rack|scatter|line&a=&p=&paths=&see=`; `__trick`.
  Contact is exact (POL run 9: each ball finds the moment h + v = 1 in its own units); "see" is the preview's horizon,
  each ball's motion shown while at most k contacts from the cue (3 by default, POL runs 8–9), a "?" past it.
  Two angles, as in pool (11 Oct, Tom: "you hit the white ball first … where you want to hit the white ball, and where you
  want the white ball to hit the first ball"): the cue's tip is a small ball (R_TIP 0.1) meeting the white on h + v = 1;
  where it meets the white is chosen on its face (the round inset, the white seen from behind the cue, in its own size).
  Spin (11 Oct, Tom: "lets see how far we can push it"): each ball carries its spin; it slips over the cloth (grip MU_S)
  until it rolls, then only the drag MU acts; a chalked tip grips inside tan φ ≤ 0.6 (the white on the cue's line, the
  off-centre push becoming spin: corners are draw/follow with side), past it a miscue; a bare tip turns the white
  sin φ = fx, no spin; side spin grips the rails. `spinChecks` reproduces the textbook results (rolls at once 2/5 up, a
  rolling white follows at 2/7 after a full hit, a stun stops, draw comes back, right English comes off the rail right).
  Throw, spin passed on, massé and jump (11 Oct, Tom: "push further on the three suggestions"): balls grip each other
  weakly (since CUE run 2, the published fit to measured throw, `gripOf`: 0.095 slow to 0.03 fast; it was MU_B 0.06): a
  cut throws the struck ball 1–5° toward the white's travel (more slow), side spin ~3° the other way, and passes
  opposite side spin; the cue can be raised (`cue ↑`, `?el=`): a tilted spin axis bends the path (massé), the press into
  the slate throws the white up (jump); off the cloth a ball falls (G) and bounces (E_TABLE), and contacts read h + v
  with the height included, so it can pass over a ball. Layouts `jump` (over the 1 to pot the 2) and `masse`.
  The grip acts on the whole slide, upright too (a rolling white passes backspin and follows by less than 2/7; the
  textbook checks run with it off); a ball in the air above the cushion's nose (1.27 R) flies off the table and is
  respotted. Tried and taken out: the cloth's grip during the slate press (at 0.195 it kinked massés instead of curving).
  Power 2–60; `?tip=fx,fy&chalk=0&el=`; hook `strikeOf`, `tip`, `chalk`, `elev`, `spinChecks`.
  Since 5 Dec (Tom: "Add a menu option"): a "physics: ticks / events" button turns the event integrator on and off (EVT;
  kept as `wander.trick.events`, `?events=1|0` overrides; the hook's `events(on)` sets the button too).
  Since PEX (4 Dec, SPN R1449): one top (R, G), every amount a ratio (`__trick.scaleTest`); Han's cushion, squirt, the
  cloth's slope (`?slope=`) and pockets with jaws; hook adds `top`, `scaleTest`, `refShots`, `han`, `slope`, `cushions`.
  Challenges (11 Oct, Tom: "yes", to a challenges mode): fifteen puzzles in the layout menu, one mechanic each (½-ball,
  bank, kick, jump, massé, a blind thin cut, stun, draw, follow, two rails, cannon, combination, the throw, the row of
  four, the break; two rails and the throw added with play and feel, Tom: "1,3": the throw is a frozen pair 13° off the
  pocket (8° until PEX's jaws) that only a slow hit grips in, power 11–13 on this engine, almost none with the grip off). Each
  fixes "see" (0 shows only the white to the ghost ball; the later ones put the pot past sight); balls can't be moved; a
  missed try puts them back and says why; par from the window of aim around a reference shot (`sol`, found by search on
  this engine). Best per challenge in localStorage only. `?challenge=<id>`; hook `challenges`, `setChallenge`, `trial`,
  `solve`, `check`, `challenge`. A challenge's layout or the engine changing can break its reference shot: the smoke test
  plays every one. Play and feel (11 Oct, Tom: "1,3"): sound made in the page (the cue's tap, ball on ball, the cushion,
  the pocket, each as loud as its impact, played as the shot's own frames reach it; `sound: on/off`, kept in
  localStorage); a strip at the side to pull down and let go (power by the pull; let go near the top and nothing is
  shot); controls a finger can hit on touch screens. Hooks `heard`, `sound`, `playing`, `grip` (a number, or null for the
  fit).
  Not in the flying page.
- `play-marbles.html`: **a bowl of marbles** (12 Oct 2026, Tom: "a huge collection of marbles, say 500? would this be
  helpful?", then "both", a physics test and a game). A gameplay sketch, standalone, and MRB part 2's engine (`MARBLES`,
  driven by `plans/mrb/run3.mjs` through the hook): soft spheres that stay touching, each pair in contact while its
  readings are past h + v = 1, pushed by the depth past the line, with a tangential spring of its own history capped by
  friction (Cundall and Strack); containers a floor, square walls, periodic sides or a bowl (a sphere's cap on a table).
  The game: 500 glass marbles poured into a shallow bowl (Rb 16, 2.5 deep, heaped above the rim); tap where to throw a
  steelie (mass 6), how hard (slider, or the pull strip); the dashed arc is the throw seen ahead to its first contact;
  ten throws, marbles landing on the felt count; "chains" draws each contact as bright as its push; sound made in the page
  (glass, bowl, felt, the loudest few a frame). Softer contacts than the lab's (k 3000 against 10⁵), stepped only while
  something moves, as many steps a frame as fit (slow motion on a slow device, the same throw). Best per marble count in
  localStorage. `?n=&seed=&p=&chains=1` (and `?Rb=&depth=&steel=&vmax=`); hook `window.__marbles` (`world`, `game`,
  `throwAt`, `arcOf`, `settleNow`, `chains`, `sound`, `heard`). Not in the flying page.
- `flight.html`: **the corner in flight** (10 Oct 2026, Tom: "you know how the transition from earth to the sky in flight
  sim games is awkward? ... i wonder if its because of the corner"; "only the geometry", wireframe). Level flight at height v;
  a ground line h ahead lands v/h below eye level, so the corner (h = v) keeps one screen row at every height. The main view is the grid alone (Tom: "remove the non-gridlines";
  the corner and level edges are on the strip) plus a few posts recovered from the sweep (Tom: "remove the pertibuated circle, focus on recovering the universe with a
  sweep"; "a circle is not needed. only the sweep is needed"; after draw's UDV lab, one reader moving instead of three
  standing): each post's foot and top read as (across, down) against the distance ahead, to a pixel; the readings from one
  v of travel back cross with today's at the place, the travel the one length, so places in v; same pixel twice leaves a
  bearing. The lay at bottom left (Tom: "the corner is the unit circle itself, by setting V = H"; "that unit circle contains
  the address space to the entire universe"; "think of the corner circle expanding logrithmically, but reality itself does
  not"; "it will look like the mercator map"): the ground laid on the addresses around home, radius ρ/v inside the corner
  circle (radius H), 1 + ln(ρ/v) past it, each doubling ln 2 wide; posts true (white), recovered (teal), bearings (rays). Placing gives out near
  h = √f·v (the step: physics, not the corner). Strip:
  the reading folded at the corner, h/v to home (even), v/h past it (2v, 4v … each half the room). LOD (`?lod=`; the chips removed, Tom: "remove the buttons in the upper left"): none / by metres
  (doubling at 500 m, 1 km …) / by v/h (levels split at v, 2v, 4v …, grain v/8 in the first two then doubling, 8 lines a level, so the count past the
  corner is log₂(h/v) and climbing changes nothing on the screen). One corner only (Tom, 10 Oct, superseding "each Level has
  its own corner": "there is only one corner that splits far field from the near field, which is just the split between the
  first and second octive"). Plain doublings, no depth or recursion (Tom: "its plain doublings, ordinary math. but now we know
  why, its a consequence of setting V = H, which creates the unit circle"; SPN R188 records it, restoring 8 Oct's reading over
  9 Oct's corrections); by metres the edges slide. `?v=&lod=none|metres|vh&still=1`; hook `recoverAt(h, x, y, grain)`; strip folded / h/v / v/h (Tom: "what happens if we don't flip at the corner?": unfolded, one side runs off); `?strip=`; hook also `stripAt(h/v, mode)`; hook `window.__flight`. Not in the flying page.
- `pool-engine.js`: **the pool engine, shared with the games page** (4 Dec 2026, SPN R1452; Tom: "Do the correct thing because
  we will be using the pool engine as a stand alone in both repositories."). The table played from inside as one classic
  script with no page in it: the tower (one top R, G; `RATIO`, `setTop`), the table (`setTable`, `withTable`: six pockets with
  jaws, `pockets: 'none'`, plain holes at given points, rails moved `out`; `POCKETS` the pockets as a game numbers and aims at
  them, `POCK` their reach, `HOLES` with each hole's `name` that number, `RAIL_SEGS`, `NOSES`, `CUSHIONS` the rails as lines),
  the physics (contact on h + v = 1, Han's cushion, cloth, spin, throw, squirt, jumps, slope), games' additions (fixed balls,
  balls on a rail, the `TRAP` hook, the cell grid past `CROWD_N` balls), `simulate`, `sightOf`, the layouts and fifteen
  challenges, `strikeOf(a, fx, fy, pw, mu, el)`, `firstStop(balls, c, a)`, `respot(balls)`, `spinChecks`, `scaleTest`,
  `refShots`. `play-trick.html` loads it; games.html carries it **verbatim** inside `TRICK_APP` between
  `// >>> copied from wander, unchanged: pool-engine` and `// <<< end of pool-engine` (games' `tests/pool-sync.mjs` and its
  "Pool sync" workflow fail when they differ). **This file is the source: change the engine here, then copy it into games.html
  (a PR in games), or tell Tom both need doing.** It reads nothing of a page; keep it so, and keep one top (a new constant a
  ratio in `RATIO`; `scaleTest(4, refShots())` bit for bit). Since EVT (4 Dec, SPN R1468, `plans/evt-plan.md`): `useEvents(true)`
  hands `simulate` to `simulateEvents`, the same physics placed at its moments (closed forms between events, quartic roots);
  on by default since 5 Dec (R1471, "Flip it"; `useEvents(false)` for the tick); a jump's flight, a slope, rails, fixed balls, TRAP and crowds stay on the tick.
  The challenges' reference shots were found on the tick (the throw's does not solve by events). Run `node runs/evt/evt.mjs <old engine>`.
  DEM (11 Dec 2026, `plans/dem-plan.md`, `runs/dem/`; Tom: "yes, build demolition", for the games page's Demolition): breaking
  and blasting. A ball marked `brk` keeps the largest speed change a contact gave it (`jolt`, set in `meet`); `breakUp(B, rnd,
  onBreak)`, called between ticks, splits each jolted past `RATIO.breakV`·√(GR) into two to five pieces, volumes adding to its own,
  shares drawn heavy-tailed at the belt's b = 0.53 (CAS), a piece under `minFrag`·R dust, each leaving along an even pair
  (`evenPair`, no angle) at `splitV` of the jolt less the mass-weighted mean, so momentum is kept; pieces are pushed onto `B`, the
  ball `sunk` and `broke`, each piece's `from` its first ancestor. `charge(x, z, e)` and `blastStep(B, c, h)`: a Sedov–Taylor ring,
  reach `blastA`·R·e^(1/5)·(t/√(R/G))^(2/5) (TAY), a ball reached first pushed out along its pair at `blastFlow` of the ring's speed
  times R/r, capped at `blastMax`·√(GR), done past `blastEnd`·R. Run 1: the reference record, scale test and spin checks unchanged
  (M1); momentum to 1.1e−15, volume to 6.6e−16 (M2, M3); the ring ×4 at 32t and ×2 at charge 32 exactly (M4); a 24-ball blast scene
  at R ×4 the same to the bit over 200 frames (M5); no trigonometric call (M6); ranked radii's slope −1.42 (M7, a reading, set by
  the draw). Big crowds go through the tick (`own`, `pairs`): the events integrator knows neither.
  RUB (11 Dec 2026, `plans/rub-plan.md`, `runs/rub/`; Tom: "yes, do the rubble run"): does the cascade make the belt's tail?
  Run 1: pure splitting with the engine's draw reproduces Kolmogorov 1941's log-normal (skew of ln r −0.60 at g = 2 to −0.39 at
  g = 8, ratio 0.648; the local slope curving from −0.15 to −1.40); the table scenes ran until nothing breakable stood, so K3
  held by construction and K4, K5 had nothing to measure (a fault of the plan, recorded). Run 2: the draw changes the floor band's
  slope by 0.40 (K6 holds) but the tail above breaking after one charge only by 0.15 (K7 killed; 0.12 without the unbroken
  blocks), at about −2.9 to −3.6 against the belt's −1.59. The rubble's tail is the threshold's and the floor's, the draw a
  choice mostly washed out; the game's rubble says nothing about the belt.
  HAF (11 Dec 2026, `plans/haf-plan.md`, `runs/haf/`; Tom: "yes, do the Haff run"): the engine against Haff's law, 443 smooth
  discs, cloth, grip and the cushion's rise set to nothing in a copy (`RATIO.cushH = 1`, `E_RAIL = 1`, `MU_RAIL = 0`, `muB = 0`).
  Elastic: 3.6e−15 lost over 18,000 contacts. Inelastic: the clock within 5% at 4τ, the exponent −1.94 and −1.95; per contact
  −0.73% (e = 0.95, holds) and −1.09% (e = 0.9, killed) from (1 − e²)/2 with a₂'s correction, a₂ itself reproduced; every
  contact met at its exact moment in the tick. A 2D reproduction of Haff 1983 on the tick every table game uses.
  Runs 3–4: the 1.0–1.7% shortfall per contact at e = 0.9 is not the tick's (`RATIO.sub = 8` moves it 0.3 points) nor the
  box's long flows (60, 120, 240 R); it is the gas's own. Each seed takes seconds; `runs/haf/haf3.mjs` and `haf4.mjs` show
  how to set the box, the tick and the closing speeds read at each contact (the `log` hook's `ra.n`).
  The shortfall is the known failure of molecular chaos in the cooling state (Nakanishi 2003, Kawahara and Nakanishi 2004), searched the same day.
  EOS (11 Dec 2026, `plans/eos-plan.md`, `runs/eos/`; Tom: "yes, do the search then the equation of state"): the hard-disc
  equation of state, area fraction 0.1 to 0.64, against Kolafa and Rottner 2006: within 0.6% to 0.3, low by up to 2.5% denser
  at the page's tick, within 0.9% at half the tick (`RATIO.sub = 8`). The tick meets a struck disc's second contact late
  (0.3% to 9% of contacts, halving with the tick), pushing the overlap apart in place. Read a carried contact as a hit whose
  `hvC` is not 1 (`respond` reports h + v there). An edge found and not changed: at τ = tick the two discs of a pair may take
  different paths by rounding (one contact in 2.7 million at 0.66, 2.8e−5 of the pair's energy). Measure a wall's push away
  from the corners.
  Closed the same day (Tom: "yes, do the engine fix"): `respond(…, want)` takes the pair's first ball's path where the second's
  own rounding would differ (`meet` passes `ra`; `respond` returns `exact`); every other contact as before, the reference shots'
  records identical, `scaleTest` bit for bit, the densest filling's energy held to 8.8e−14.
  EVD (11 Dec 2026, `plans/evd-plan.md`, `runs/evd/`; Tom: "yes"): the dense fluid with every contact met at its moment. The
  engine's `simulateEvents` cannot run it (over `CROWD_N` balls to the tick, every pair each event, and with no cloth it stops
  at once since no ball will rest), so `runs/evd/evd.mjs` holds an event scheduler (own times, a heap checked by counts, cells)
  that calls the engine's `meet(A, B, log, true)` and `han`. Energy 5e−14, nothing late in 21 million contacts, Z within about
  0.8% ± 0.3% of the thermodynamic limit, as at half the tick. Run 2 (12 Dec): on new seeds with cubic interpolation the 100 R
  box is within 0.1–0.3% (run 1's remainder the interpolation and the seeds); a 200 R box settled 5 s is 2% low. Run 3 (12 Dec,
  `evd3.mjs`, on `flyEvents`): settled 40 s it is +0.49% and flat, settled 5 s its lattice start's excess density (⌈√N⌉² places
  for N discs) has not spread. A crowd started on a lattice needs settling in proportion to its width squared. Use that scheduler for a crowd
  on exact events.
  FLY (12 Dec 2026, `runs/fly/`; Tom: "let's continue to improve the shv game engine"): that scheduler is now the engine's,
  `flyEvents(B, tEnd, opts)` (A CROWD ON EVENTS, with its `EventHeap`): a crowd on a table with no cloth, no slope and no pockets
  (it throws otherwise), each ball flying straight between events, every contact the engine's `meet(A, B, log, true)` and every
  rail its `han`, so restitution, the balls' grip and spin passed on are the shots'; balls of mixed sizes (cells the widest pair
  across, each centre's own reach to the rails). `opts`: `log` (meet's, the time added last), `wall(b, axis, t)`, `from`, `every`,
  `sample(t, at)`, `cap`. `runs/fly/check.mjs` plays EVD's set-up both ways (η 0.60 and 0.30, two seeds each) and finds places,
  speeds, wall push, virial and counts identical bit for bit, and plays 72 balls of mixed sizes at e 0.9 with the grip on at the
  top and at the top ×4, the same crowd bit for bit. Nothing else in the engine changes: the reference shots' records (PSV's
  check) identical, `scaleTest` bit for bit. Use `flyEvents` for a frictionless crowd on exact events.
- `demos.html`: **the list of pages** (7 Oct 2026): the world, the lab and the demos (sweep, dial, sphere, facing, one sweep and three paths, two readers, the pinhole and writing step by step, the room and walking it, the room in ratios, sampling a boosted sky, the payload doesn't matter (in 2D and 3D), an infinite star field, in 2D and 3D, browsing the stars with the dial, one blueprint and three vantages (in 2D and 3D), the writer's box, the stained-glass box, the central reader, one's own height, recovering a body, one moon, the face from home, the floor's depth, one turn and one read, planes of directions, why the plane is special, arrays on the sweeps, online decisions at the corner and a dynamic array, the focus is the corner, the crosshair is the corner, friend or foe, sweeping from zero, the writer and two readers, Theorem 6 at a glance, what is H and the chain from H, levels, walk, the mountain and the thumb, H is a zoom, parallax from the corner, the sphere in the cube, the wedge, browsing the wedge, pool, the infinite table) and the three on the physics correspondence, the gameplay sketches (marbles among them), each
  with a description and a few direct links. No script. Add a card when a page is added. The flying page's "demos" button opens it.
- `essays.html`: **the essays' own page** (29 Oct 2026, Tom: "lets create an index page just for the essays in
  wanderer"), styled as `demos.html`, no script: the series' lede and its two ideas and two tests, then a card an essay
  (number, what it opens on, what it does, after `papers/essays/README.md`), its title opening the essay on GitHub (the
  essays are kept off the site), and under it the pages the essay names as demos (the draw explainers for essays 3 and
  10). Linked from `demos.html`'s lede. Add a card when an essay is added. Both pages' "try" links are inline blocks, so
  a row of them wraps on a phone (it ran 1,400 px wide).
  Essay 40 (9 Dec 2026, Tom: "Write a essay paper that consolidates the best ideas from the physics paper that help our
  thesis"): `papers/essays/40-the-same-numbers-by-another-road.md`, opening on a road sign that says 12%, not 6.8°. It
  gathers what the physics paper shows for R1598: the π-free road (RCP, SHX, SHS, PIT), the reproductions on measured data
  (FWD, ISO, VGT, GRH, PLX, RUT; PSV and VSK with no trigonometric call), one stage and three plays (R1560, R1573), the
  seams by kind (R1606, R1612; kind # empty), and what has not been shown (DIF, DRV, the precision mostly killed, RUT's
  road already in print). Its README row, its `essays.html` card, and the smoke count raised to 40 (not run).
- `explainers.html`: **the explainers' page**, beside `essays.html` (29 Oct 2026, Tom: "Create an accompying index page
  for explainers"), the same style: a card an explainer (draw's scrolling explainers, `gallery/explained.html?x=…` in
  reportbase/draw: reading and writing for essay 1, one length turned for essay 2, addresses for essay 3, near and far
  for essay 4, many standpoints for essay 6, where it shows up for essay 7 (since 1 Nov, SPN R610: the lighthouse,
  Mercator's chart and the moving sky), rates, not angles for essay 14 (since 2 Nov, SPN R611), the Cauchy map for essay 17 (since 5 Nov, SPN R712), one plane for essay 18 (since 7 Nov, SPN R746), why the plane is special for essay 13 (since 7 Nov, SPN R747), three parties for essay 5 (since 7 Nov, SPN R748), what an array is for essay 12 and K, not N for essay 16 (since 7 Nov, SPN R749), what only a writer holds for essay 15, what the geometry gives free for essay 8, holding in order for essay 11 and paradoxes as vantages for essay 9 (since 7 Nov, SPN R750, so every essay has one), the Tangent Bridge and how leaves become a curve for essay 10), the essay it
  explains, its steps (the scene's beats), and links to the explainer, the essay's card, the essay and the scene's tile. Linked from `essays.html` and `demos.html`. Add a card when an explainer is made.
- `papers/`: **the master copies of the owner's papers**, edited here from now on
  (branch, PR, merge, like the page). `serial-parallel-nowhere.md` (SPN) is the
  paper behind the labs (§9.9 the labs, §11.4 the conjecture, §12–§14 their
  standing); `v-and-h.md` gathers every idea about v and h, by item.
  `number-line.md` (7 Oct 2026) is a working paper Tom iterates on: how people meet the
  number line (its two infinities one under the flip; situation 3 within a window, 4 before
  and past it, a bounded line held whole). A reading; parts go to SPN only once tested or ruled.
  `serial-parallel-nowhere-record.md` is SPN as written 29 Sep – 1 Oct, before the
  rewrite: **a frozen record, never edited.** Section and proposition numbers cited
  in the corpus before the rewrite are the record's; SPN's opening note maps them to
  the current ones. SPN opens with the terms in order (relation, reading, corner, sweep,
  octave, recursion, spiral; since 8 Oct recursion is considered and rejected for
  level of detail: the levels exist whole, a thing's level is set by its size (smaller things have
  less detail; not a request), and nothing recurses), a map of how the parts depend, and the standing of each;
  then the central result and the open question (what fixes the ratio between rungs; demoted 8 Oct: the reader
  sweeps its level of detail, proportional then logarithmic, and the derivation of 2 is in Appendix D, with
  Proposition D.1 since 9 Oct: on a level with only its ends, order and flip, the halving is the only subdivision supplied;
  other branching factors need an added measure).
  `physics.md` (10 Oct 2026, Tom: "lets create a new physics paper and iterate there") is the working paper for the physics
  correspondences: the rules (real data or exact arithmetic, prediction first, keep the case, name the bridge), a
  dictionary from SPN's geometry to physics, the results by standing (real data, exact arithmetic, Wander's world as
  illustration only, simulations of our own checked against a full referee), the kills, and a queue of tests. New physics tests are planned in `plans/`, reported there, and
  promoted to SPN only once ruled.
  `inverse-square.md` (10 Oct 2026, Tom: "lets give the inverse square law its own paper to iterate on") gathers the law:
  as physics holds it (derived from conservation and three dimensions; tested as a bound on the exponent), in levels
  (2 of light, 3 of number per level of distance), the reader's two regimes, the near field (NRF: the pair's corner exact
  where the light is a share), the lay's form (ISQ), each claim marked physics / exact / data / reading / illustration.
  Since 22 Oct (SPN R436; Tom: "we've put physics aside writing the ofs paper. we have learned alot, lets revisit our
  physics results such as the inverse square law"): "The law as addresses and payload", checked in ISR
  (`plans/isr-plan.md` + `runs/isr/isr.py`, exact): the paint per address constant, the law in the count of addresses; a
  point source on a flat receiver is half the (D − 1)-dimensional Cauchy of scale d, the inverse square its height; the
  corner lives in the address count (NRF P3's −1.637 = −1 − 2/π, payload plus addresses); Lambert's cosine, not the turn,
  singles out D = 3; 1/d² a writing, counts by flux (3/2) a reading. P3 killed by my arithmetic (Lambertian per-axis
  median 1/√3, not √(2/3)).
  Then (22 Oct, SPN R437; Tom: "1,2,3") three more revisits, each a plan written first and an exact run: SRR
  (`plans/srr-plan.md` + `runs/srr/`: MOT run 3's three corners three kinds, the sky's a median only in the uniform frame
  and the boost read from directions alone, the Doppler factor a payload weighting and its frequency a writing, mass E's
  least value over boosts), WVR (`plans/wvr-plan.md` + `runs/wvr/`: the weak value the address, the Cauchy at
  ⟨σz⟩ + iV; the Bloch point, V and the foot central readings; the twirl averages, a payload operation), TPR
  (`plans/tpr-plan.md` + `runs/tpr/`: 2/π three things, a mean over the uniform turn (34), a share (10), the turn's length
  (8, kept by every fair weight); not a fingerprint of the uniform turn). Corrections in `physics.md` §1½ and appended
  below each old plan's runs.
  Carried into OFS (22 Oct, SPN R438; Tom: "yes, proceed"): §3.4 "Where the numbers come from" says 2/π (and π/2) is a
  ratio of two sums over the turn, taken by whoever adds the projections; the address reader holds directions, shares and
  the median, no mean; 2/π is the uniform turn's, the corner any fair weight's. §7.8's SR entry: the boost read from
  directions alone (the uniform sky's median on the pseudorapidity moved to η), the Doppler frequency a writing.
  Then (22 Oct, SPN R439; Tom: "pool, REF, GRD, LTH") four lighter revisits, each a plan written first and a run: POR
  (`plans/por-plan.md` + `runs/por/`, `pool.html`'s own script run in node with every length scaled: the inside table a
  reading; contact h + v = 1 the sum cut of two standpoints' readings; POL's three corners three kinds, the time corner of
  two amounts that moves with k; "all balls alike, V = H" is V* = H; a payload folded into address cells falls as 1/D^dim
  and time to arrival rescues nothing, the remedy its own grain or a kind; P1 killed by my tolerance, P3 by the tick, P4 (a)
  by my arithmetic), RFR (`plans/rfr-plan.md` + `runs/rfr/`, exact: REF's corner sphere exp(a₀) a mean of log-radii, not a
  median; one octave per level exact only per level of altitude under the reader; ρ_k = 2·RMS_k/λ_k, the world's; P2, P4,
  P5 killed by my set-up, code and threshold), GDR (`plans/gdr-plan.md` + `runs/gdr/`, GRD's data: the ratio a reading but
  the method's bin, smoothing and floor hold only within a band, P1 (b) killed; √2 an area count on a proportional plane,
  OFS's lay 2 in every dimension, so 2^(1/D) is not measure-free; the turn's K = 9 addresses step 1.42 at the corner and
  grow as cosh), LTR (`plans/ltr-plan.md` + `runs/ltr/`, Cosmicflows-4: a rung a pan only if flat against an independent
  distance; Hubble 1929's are not, P2 killed; the SN Ia–FP drift the 58 shared galaxies', P4 killed, not the rungs'; a
  network of loops locates a misread link). Corrections in `physics.md` §1½, its dictionary, `parallax.md` §7, and notes
  appended below the old plans' runs; the entries below for POL, REF, GRD, `grd-landscape.md` and LTH describe them before.
  Then (22 Oct, SPN R440; Tom: "proceed with recommended changes"): OFS checked against R439 (nothing to change); EBD
  (`plans/ebd-plan.md` + `runs/ebd/`, Secrest et al. 2021's CatWISE quasars, Zenodo 8303800): Ellis and Baldwin's "2" is
  the addresses' (a census with no flux cut, D²/4π, angles only), x(1 + α) the payload's weighting read from the
  catalogue's own ratios (two thirds of the 0.0074 expected), no rest frequency entering; four flux slices one β, 2.7
  times the CMB's, the colour slices not (P7 killed), the direction 21–28° off (P3 killed), P4 killed by my set-up; so
  "the boost read from directions alone" (R437, R438) holds only for a census taken whatever the brightness, and OFS
  §7.8 says so. REF's full sha256s appended to `plans/ref-plan.md`.
  Since R441 (22 Oct; Tom: "the situated reading and writing is about the observer not about the world. it is not new
  physics. the interesting part is that known physics can be recovered from it."; "physics already is mix of reading and
  writing observers, just that its boundries are not well understood."): `physics.md` opens with "What the meeting is":
  known physics recovered from the observer's geometry (the form from what a reader can read, the values across a named
  bridge), physics already a mix of reading and writing observers with the boundary unmarked, the scale-the-world test
  placing it per quantity, the dictionary that boundary drawn. Claim no new physics; that a misplaced boundary causes a
  known difficulty is shown only for Lutz–Kelker, otherwise open.
  **Two drafts received** (24 Oct, SPN R474; Tom: "Add these to physics papers."): D6's status note (Ω_m = 1/π, 23 Sep),
  its upcoming surveys and a draft on the Born rule, kept as received in `papers/archive/` (`d6-dark-energy.md`,
  `d6-upcoming.md`, `born-rule-draft.md`), placed in `physics.md` §5: D6 a registered prediction (2.4σ from DESI DR2 BAO,
  0.4σ from Planck), its derivation not accepted, tested against the 2027–2028 surveys (queued, kill past 3σ); the Born
  draft not usable as written (the step an identity, address density and payload foot run together).
  **Recovered, not written** (22 Oct, SPN R442; ChatGPT review 25, `plans/ofs-review-25.md`; Tom: "add it to OFS just to
  complete the idea that recovering a truth, is not necessarily the complete truth, a reader can't become a writer, but
  they are not powerless. a cleaver reader might recover the truth, but because he's not the writer, he did it through
  cleaverness."): OFS §9 after "Closing a loop": a reader can recover a thing exactly and still partially; completeness
  is never a reading (only a disagreeing route shows a gap); recovery does not make the reader the writer; a reader that
  reaches the writer's statement did it by cleverness (standpoints, routes, the amount carried in). OFS judges no
  physical theory's completeness (R364).
  **The reader within the writer's sphere** (22 Oct, SPN R443; Tom: "so have a readers sphere and a writers sphere. the
  reader exists within the writers sphere.", then "yes"): OFS §3.7 closes its sphere paragraph with it: every reader
  stands inside the writer's sphere, its standpoint a place there and its thumb given a size there (R1633) (both writings); from
  inside the writer's sphere is never seen (its radius arrives along no direction); two readers meet only as two points
  within it. What is inside is the standpoint, not the radius (H a chosen value, not a size).
  **The wedges reach the writer's sphere** (22 Oct, SPN R444; Tom: "the writer is a sphere by definition. the readers are
  small wedges within that sphere. the sphere is unknowably large. the wedges extend to the sphere boundry by definition in
  the far field.", then "yes, proceed"): OFS §3.7 next: the reader's wedge reaches the writer's sphere in the far field,
  its horizon that sphere seen from inside, reached along every direction and never measured, so the sphere's size (an
  amount to the writer) is unknowable to the reader; what reaches it is the directions, the nearer thing on a line painting
  first. "Unknowably large" is the reader's side; to the writer the radius is an amount. On `blueprint-3d.html` the corner
  reader's wedge is drawn out to the writer's sphere (gold), hook `wedgeHorizon(home, k)`.
  **The writer is a box: the number line on each axis** (22 Oct, SPN R445; Tom: "the writer's vantage is 3 dimensional
  and can see the front and back of everything. that sounds like the writer is a cube actually."; "so the writer is the
  number line. each dimension is just once instance of the number line."; "yes"): supersedes "the writer's sphere" of
  R426, R443 and R444 (the entries above describe the text before). Holding both hemispheres is holding both signs of
  every axis; each axis one copy of the writer's number line, so the frame is their product, a box (Descartes'), each
  extent an amount, the unit cube in unit relations; nothing round (roundness the equal turn from a centre, a reader's);
  its faces orthographic views from no standpoint (the glass box of technical drawing, a blueprint one face). The writer
  holds D numbers a point, the reader D − 1 (a direction); the one between is the size, §3.8's one number. The readers
  stand inside the box and their wedges reach its faces in the far field. OFS §3.7 rewritten; `blueprint-3d.html` draws
  the box (`writerBox(k)`, 48 × 32 × 5.26 m × k) and the wedge out to its faces; `blueprint.html`'s circle left as it was.
  **Writers within writers, readers all the way down** (22 Oct, SPN R448; Tom: "there are systems within systems. Each
  system has its own writer, and then two types of readers."; "writers within writers, and readers all the way down, seems
  a very conservative and accurate stateemnt."; "yes"): OFS §9 after "A worked example of the tower": systems nest, each
  with its own writer (a box, its own extents) and its two readers; the readers alike at every level (no reading carries a
  scale), the writers not; each level written from the one outside it by a ratio read one level up, one amount at the top;
  nesting, not recursion (each reader's lay one corner and plain doublings, R188). Not "fractal".
  **Within one box, exterior to the rest** (22 Oct, SPN R449; Tom: "there is no way to test those claims."; "Every reader
  is both inside and outsider. they share the indside vantage with all the other objects of their parent writer, but are
  outside of each other."; "Yes"): OFS §9 next: every reader within its parent's box with all it holds (one writer, number
  lines, faces the common horizon), exterior to each sibling (its outline and directions read, never its interior or its
  writer's amounts), siblings compared by ratios in their common box, the one view a reader cannot take of itself from
  outside, which a sibling can; closed by the scope: how an account of nested systems is held, not a claim that the world
  is so arranged. Containment words, not R304's withdrawn inside/outside of the hemispheres.
  **The writer walks, the reader faces** (22 Oct, SPN R450; Tom: "A always faces in. B always faces out."; "lets use HF and
  VF for facing."; "VF covers twice the angular .distance."; "the writer walks the chord and faces the arc, from two
  directions."; "the reader only faces the arc, does not walk the chord. thats where the numbers PI/2 and 2/PI come
  from."; "the writer than does not face the arc, it only walks the chord."; "VF faces the outer arc and HF faces the inner
  arc."): OFS §4 "Why the corner sits at 45°" closes with it: the chord and the arc different vantages; the writer walks
  the chord and faces nothing (both directions held at once, the chord's length 1); the situated reader faces the arc and
  turns, never walks; a facing's two senses (above, below) opposite, each the other turned through the middle, meeting at
  the corner square to the chord, both at once the writer's join; the two readers, central (from the centre, a half turn)
  and inscribed (from a point of the circle, a quarter turn), the only standpoints where equal turns carve equal arcs;
  facing without walking is where π/2 and 2/π come from, their product the writer's 1. SPN's names: the ends H and V, VF
  the radius's facing (central, 2θ, π/2, the outer arc), HF the ray from H (inscribed, θ, 2/π, the inner arc); OFS says
  central and inscribed, not outer and inner. "Facing" keeps R313's sense in OFS. Then (Tom: "HV and VF are just rotations, no
  walking."; "its at H."; "VF and HF have different unit circles."; "different horizons"): OFS §3.4 and §4's "its
  position crosses the line" now say the reader stays where it stands and the point it reads crosses. Tom: "the chord is
  1, not 2H.": VF stands at the chord's middle (½), its circle the circle on the chord (radius ½); HF's unit circle centred
  at home, radius 1; different centres and radii (SPN's "VF at H" and vesica, from a 2H reading, withdrawn). Both end at
  home, HF tangent (a horizon, ∞, no mean), VF at a point (a bounded chart, means).
  **The central reader: classical results only** (23 Oct, SPN R451; Tom: "VF is two dimensional."; "just use classical
  results for the central reader. we don't need to add anything at this time."): nothing added to OFS. The payload reader
  holds a point (a given direction and the amount along it, D numbers up to a₀); where it stands (at home, or at the centre
  of what it reads) is open; a section drafted and not taken. Its pieces are classical (III.20, polar coordinates, shape up
  to similarity, harmonic measure: the disc's Poisson kernel the wrapped Cauchy, the half-plane's the Cauchy). Not "a uniform
  turn from an interior point lays the wrapped Cauchy": that is the rates' combination (2·dθ/dφ − 1)/2π, (2α − arc)/2π.
  **The central reader, a demo** (23 Oct, SPN R452; Tom: "create a demo of the central reader so I can understand it
  better."): `central-reader.html`, classical results only, nothing added to OFS.
  **The fingers are free; the light draws on them** (23 Oct, SPN R453; Tom: "the reader is not a radar."; "the fingers are
  laid by cauchy, the fingers are the inscribed sweep. the light rays of the world are the payloads, they draw on the
  readers fingers"; "the fingers are pure cauchy geometry, the readers does nothing, it is free. where ever he looks, this
  geometry is created."; "yes"): one hand. OFS §3.7's hand bullet now says the fingers are the uniform turn's geometry, the
  Cauchy, there wherever the reader looks, laid by looking (it computes, sends and turns through nothing); the rings are
  the world's light along each finger; to read the payload is to read what the light drew, from the same standpoint. The
  payload reader is not a second standpoint or a radius per direction (that is ranging, a writing); R451's "at the centre
  of what it reads" withdrawn. "The situations in the hand" now has 3 as "the rings, what the light drew on the fingers" (Tom: "yes"). `central-reader.html` opens with the hand.
  **Two geometric sweeps, one reader; OFS archived, a new paper begun** (23 Oct, SPN R454; Tom: "the laying of the address is
  inside, the drawing on thise addresses outside. there is no sweeping going on, the sweep is just a term that describes
  what the geometry does for free."; "this paper has been treating the address reader and the paylad reader as two
  different types of readers … the sweeps are geometric, and describe the inside sweep of addresses, and the outside sweep
  of painting of those addreses."; "archive this paper, and start a new paper with our new framing. I don't want to lose
  any of the major insights of the last two iterations, but our understanding about what it all means is still
  evolving."): a sweep is the geometry's, never an act; one situated reader, not an address reader and a payload reader;
  the inside sweep lays the addresses (inscribed, the Cauchy, 2/π), the outside sweep is the world's light painting them
  (central, III.20, π/2). OFS as it stood is frozen as `papers/observation-from-somewhere-record.md` (**a frozen record,
  never edited**, like SPN's; section numbers cited before 23 Oct are the record's). The new paper is written into
  `papers/observation-from-somewhere.md` from `plans/ofs-new-outline.md` (the record's sections mapped, five open points,
  a checklist of insights to keep), once Tom approves it; it becomes the single source of truth (R421) when its first draft
  is whole, and until then the record stands. Everything above about OFS describes the record. The demos that name two
  readers wait for a later pass.
  **The geometry, not reader adaptations; recursion noted, not claimed** (23 Oct, SPN R455; Tom: "This paper is about the
  geometry, not reader adaptations. The recursive, fractal nature of observation is noted, but not well understood, inside
  and outside implies a recursive situation, but that can only be speculated about."): the new OFS keeps to the geometry;
  holding, instruments, the head and the reader's acts leave its body (outline point F); writers within writers (R448,
  R449) go to the discussion as speculation (point G); R188's no recursion in the levels stands.
  **The new OFS begun** (23 Oct, SPN R456; Tom: "proceed"): `papers/observation-from-somewhere.md` now holds the new
  abstract, §1, §2 and §3 (one reader, the inscribed and central sweeps as geometry, the situations 3 and 4 the paint and
  the addresses, §3.5 "What the geometry leaves to the reader", no "inside"/"outside"), and §4–§11 carried over from the
  record unchanged, a draft line at the head saying so. Next: §4–§11 brought into the frame, section by section, each
  checked against the record; then the draft line goes and the paper is the source of truth again.
  **The new OFS whole** (23 Oct, SPN R457; Tom: "proceed"): §4–§11 brought into the frame and the draft line removed; the
  outline's checklist all found, so the new OFS is the single source of truth again (R421) and the record is frozen. One
  reader with two sweeps throughout: "Two charts" (§7), "One K, in direction and in distance" (§8), "The central sweep
  places the paint; the amount is written" (§9: a shape about a centre is an amount per direction, by ranging, a writing,
  or from further standpoints), "Inside a room", "Far off, parallax in place of the shape", "One standpoint gives no
  parallax" (the head and the camera out), §10 step 3 as geometry; "Order needs the readings together" (the one-slot
  reference out); writers within writers and "within one box" now §11.2 question 8, "Systems within systems: a
  speculation" (the old question 8, holding, moot). The demos that name two readers wait for a later pass.
  **The separation of address and payload, given not performed** (23 Oct, SPN R458; Tom: "the paper should focus on the
  seperation of the payload and the address … geometry is actually pre-computed, not algorothimic … geometry provides it
  for free."; "yes, proceed"): OFS's subtitle "Addresses given, payloads met"; the abstract, §1 ("The addresses are given,
  not performed", "The separation, in brief") and the Results lead with it; §2 "Given, not performed" (the uniform turn a
  measure, given whole; "steps", "swept", "counted" said of the measure, never an act; no algorithm); §7.1 "The circle,
  uniform by turn"; Theorem 6 "the separation of address and payload". Say "given", not "precomputed"; OFS still does not
  characterize classical mathematics (the pictures read as a process, the measure does not).
  **The demos in the new frame** (23 Oct, SPN R459; Tom: "Update the demos"): visible wording only, hooks, params, ids
  and file names kept: `central-reader.html` "The central sweep", `two-readers.html` "The angle and the radius",
  `writer-readers.html` "The writer and the reader", `sweep-zero.html` "Counting from zero", `blueprint.html` "One
  blueprint, two vantages"; `writer-box.html`'s views the writer, the reader from home, ranges (a writing); the payload-free
  pages' button "reveal in order". The page entries above describe the older wording.
  **The stained-glass window** (23 Oct, SPN R460; Tom: "yes, proceed with the stained glass window metaphore"): OFS's
  picture is a hand held up to a stained-glass window, each finger lit by the pane it lines up with: the fingers the
  addresses, the coloured light the payload, no distance in a colour, walking the way to distance; the rings are gone
  (§1, §2, §3.7, §7.3, §9, §10, notation). "Sweep" stays the geometry's word; the hand is "held" or "moved". The fingers
  are coloured, never colour (painting on is writing). `central-reader.html` step 1 speaks of the window.
  **The stained-glass box** (23 Oct, SPN R461; Tom: "make a new demo for this."): `glass-box.html`. The reader's sphere is
  radius H, the unit sphere in H; light from nearer than H paints like light from far past it (H the drawing's unit, not a
  surface crossed); the picture held is one wedge at a time, given, painted, no depth. Nothing added to OFS.
  **What is proved and what is read** (23 Oct, SPN R462; ChatGPT review 26, `plans/ofs-review-26.md`, of version 42; Tom:
  "Proceed with your proposed edits."): the abstract now keeps its interpretations marked: the measure standard, its
  reading as the addresses ours; V = H "within this construction"; III.20 gives the meeting, the payload there our
  reading; the 1 returned is H in H. §2 "An address, its reading and its law" (a direction; a coordinate on it; a measure
  on the readings). The abstract closes on the one-sentence thesis (address scheme and magnitude distinct roles).
  **A computer-science companion** (23 Oct, SPN R463; Tom: "lets write the same paper but for computer science. That is my
  background and where the motivating ideas of this paper were discovered."): `papers/observation-from-somewhere-cs.md`,
  "Addresses Given, Payloads Met … for computer science", drawn from OFS under R421 (nothing OFS does not say; where they
  differ, OFS stands and the companion is fixed): index and value, a measure not a loop, Theorem 6 as order against sum
  statistics, the array and the floor, floats as Proposition 4, LOD and H as a zoom, K apart from N, OFS §11.4. A change
  to OFS that touches these is carried out to it.
  **A physics companion** (27 Oct, SPN R542; Tom: "write the OFS physics paper to put all this in one place. tie it to OFS
  if possible."): `papers/observation-from-somewhere-physics.md`, *What a Reader Recovers: known physics read from a
  standpoint*. A normal paper like OFS; lab codes and standings only in its Appendix A. Its geometry is OFS's (nothing OFS
  does not say; where they differ, OFS stands); its physics comes from `physics.md` (still the working record),
  `inverse-square.md`, `parallax.md` and the labs, each result marked [exact], [data], [world] (Wander, illustration) or
  [simulation] (our own, against a full referee). The labs' test for convention is OFS's scale test generalised; the seven
  conventions are what a writer carries in. A new physics result goes into `physics.md` first and is carried out to it.
  **What the floor discards** (23 Oct, SPN R464; Tom: "that is mathmatically profound. this paper should give
  significant space to that why that act is so profound, what it means."): OFS §8 opens a section before "What the height
  fixes" (from DYH runs 1–2): the floor's remainder is address, not payload; its digits the finer levels, a second
  coordinate; the cells tile the hyperbolic plane, the Cauchy's parameter space; a tree loses the plane, sideways links keep
  it; the floor's wall against the reader's soft cut; who sets the depth; what it means. The companion's §7 "What
  Math.floor throws away" gives it the space (its later sections renumbered 8–12).
  **A dial over a list without end** (23 Oct, SPN R466; Tom: "the dials let you create UI that scrolls infinity. that is
  of interest to computer science."): OFS §11.4 gains the dial (§6's rulers as a control: push ζ at a rate, place sinh ζ,
  screen gd ζ; any place up to N in about ln(2N)/rate; the end the horizon; letting go a new zero; content from the place;
  in 2D true boosts turn the frame, Thomas 1926), with Igarashi–Hinckley, Furnas–Bederson and van Wijk–Nuij cited; the
  companion's new §10 "A dial: scrolling without end" (later sections 11–13).
  **Two old pieces from an archived paper** (24 Oct, SPN R470; Tom: "here is an old paper. Any gems?", then "yes"):
  *Observation Is a Sphere* (the ψ₁ψ₂ = 1/π source) filed in `papers/archive/`, its gems in `plans/archive-gems.md`.
  OFS §4 now names the Cayley transform (tan θ ↦ −e^(2iθ), i ↦ the centre: the two sweeps one classical map, the Cauchy
  the harmonic measure from i; Cayley 1846); OFS §8 and the companion's §7.2 the doubling map (x ↦ 2x mod 1, Lyapunov
  ln 2, one digit of the floor's remainder a step).
  Then (R471; Tom: "proceed") OFS §5's "The Euclidean choice" closes on π_p (Adler and Tanton 2000; Keller and Vakil
  2009): least, π, at p = 2, 4 for the sum and largest-component norms, a dual pair; the Euclidean norm its own dual.
  **A second archived paper** (24 Oct, SPN R472; Tom: "here is an old paper. any gems?", then "yes"): *The Algebra of
  Discrete Observation* filed in `papers/archive/`, its gems and errors in `plans/archive-gems.md`. OFS now has §4 "The
  corner, fixed by home and the horizon" (harmonic conjugates, the bracket, Lagrange), Niven's closure and no group law
  on the projective plane in §2, Wantzel in §5's "Why halving", the three rulers as the complex, split-complex and dual
  numbers (Yaglom) in §6, and in §11.4 the equi-angular cubemap, exact composition in Gaussian integers and Fibonacci
  hashing; the CS companion §2.4 and §12 carry Niven, the bracket and those three.
  Then *The Balance* (R473; "any gems", "yes"): filed; OFS §7.1 "Why a turn and not a boost" (only the elliptic flow keeps
  a spread probability, the Cauchy), §4 Bohlin's square (a centred ellipse to a focal conic), §7.6 a median in two
  registers (Robbins–Monro with averaging), the last carried to the CS companion.
  Then the old SR and Cauchy papers (R475; "if you agree, yes"): filed; OFS §7.1 Beltrami (the gnomonic chart the only one
  keeping lines straight), §7.8 the cross ratio of four stars unmoved by boosts (Penrose–Rindler), §11.4 the capped charts'
  worst reading and the Kalman steady state (a reciprocal pair about √(qr); also in the companion); `physics.md` §1 the
  thermal sky's k² and radar's ratio and product.
  Then *The Cauchy, Inside and Out* (R476; sent, then "yes"): filed; OFS §8 Boyd's rational Chebyshev points as the K
  addresses (L = H) and one turn read by cosine (Chebyshev's nodes) and by tangent (the Cauchy), §3.4 Cauchy's mean width
  (2/π the turn's on every convex figure), §6 the angle doubling keeping the Cauchy without being Möbius, §9 the rim a
  fold (Whitney, Koenderink), §11.4 consistent hashing and order-maintenance labels (also in the companion).
  Then four more (R477; sent, then "yes"): *The Unit Rule*, *The Cauchy*, *What a Relation Is Made Of*, *The Relation
  Space* of 1 Sep; OFS §2 the winding number in no reading and the corner a crossing, §4 the missing mean the tail's (the
  level chart has every moment; a correction), the bracket transitive (Plücker) and the levels as Hilbert's metric, §5
  levels one ratio repeated, §7.4 an outline fixed by its length per turn, §8 odd and even K; the companion §2.4, §12.
  **No criticism of the number line** (R478; Tom: "don't subtly criticize the number line in ofs, no need to go there."):
  OFS says what the number line is and does (the writer's ruler, the readers' shared unit), never what it lacks or
  costs against the reader's addresses; four passages and the companion's two neutralized.
  Review 27 (24 Oct, SPN R479; ChatGPT, 8.5/10, `plans/ofs-review-27.md`; Tom: "yes"): the standard Cauchy (median at the
  corner) is what V = H gives, V = cH a Cauchy of scale 1/c; the separation familiar, its construction ours; R358's rule
  marked as this paper's, a test; §7.8's D² × D² a reading. Next: the tightening pass, a cut list to Tom first.
  **The tightening pass** (24 Oct, SPN R480; Tom: "yes"; `plans/ofs-tighten.md`): OFS reordered, nothing deleted. The
  abstract three paragraphs; §11 "Applications" (after the mountain: the survey, the ground, the towers, closing a loop,
  the room, parallax far off, the outline from one place, special relativity's sky); the Discussion §12 (references
  before 24 Oct to OFS §11.x mean §12.x now); Appendix A "Where the geometry already appears" (the classical
  confirmations, one entry each), Appendix B the engineering list, Appendix C notation. New classical connections go to
  Appendix A, not the body.
  `unit-rule.md` (26 Oct 2026, SPN R508; Tom: "lets clean it up with our new framing from ofs.") restates the archived
  *The Unit Rule* (21 Aug) in OFS's frame, the archive file untouched: one slot holding in order, the hold and the arrival
  the direction [hold : arrival], the levels one step repeated, odd K to name stillness, the corner a crossing (no
  "fulcrum"), one corner then plain levels, the record a projection, two checksums; the races and the landmark machine
  quoted as measured there, not rerun; its §0 lists what was restated and dropped. Where it and OFS differ, OFS stands.
  Since 26 Oct (Tom: "Yes update unit rule") §7 has "Tested since: UNR, runs 1–7" (the only results there run here: order
  alone keeps every increasing map, exact and on recorded tides; how often to look, from the 10–60 minute band against the
  tide's sharpness, tested on July at ten stations), and §10's second open test is marked partly answered.
  `parallax.md` (12 Oct 2026, Tom: "put it in a parallax paper and lets iterate there"; SPN R219) is the working paper on
  parallax, a calibration case like `inverse-square.md`: what is known already (triangulation, the inscribed angle,
  strength of figure, stereo's d² error, stellar parallax), the pair (half-baseline, distance) with γ/2 its sweep angle and
  γ its facing, why parallax and situated observation are both needed, the depth's bell (cosh(ln k), the facing's rate
  per level, the even turn's ½ sech), the error's shape (the depth is parallax's and has the corner, on the bisector only;
  the across error is the direction's; the total least at √2·(B/2); on the circle round only at its top; off the bisector
  the radial error least inside the circle), the band and the baseline as a second zoom, the ladder, open questions. Each
  claim marked classical / exact / data / simulation / reading / illustration. It was OFS Proposition 11(d) for an
  evening (R218) and was taken out; OFS keeps Proposition 11(a)–(c). Since 13 Oct its §6 works back from what parallax
  already knows (Tom: "work backwards from known results of paralax and show the forced logical chain"; SPN R223): d =
  a/tan p, the au measured outside and now agreed (IAU 2012), σ_d/d = σ_p/p (exactly γ/sin γ, the outer reading, π/2 on
  the Thales circle), not inverting noisy parallaxes (Bailer-Jones 2015; Lutz and Kelker 1973), best when square; each
  forces the next, down to one reading, two standpoints alike (the pair's V = H) and one outside amount. Its step 3 says
  where the π/2 falls (Tom: "can parallax be used to illustrate PI/2 * 2/PI = 1"; SPN R224): the turn in γ/sin γ is the
  pair's facing, twice its sweep angle, so π/2 comes at the pair's corner, where on OFS §10's thumb it comes at the
  sweep's horizon; one identity on two angles, not to be conflated.
  `mapping.md` (19 Oct 2026, Tom: "start a new paper that can fully explore this."; SPN R387: "the prospect of an
  alternative method is interesting, even if exiisting methods are better. understanding the geometry is useful for its
  own sake.") is the working paper on mapping from addresses, marked like `parallax.md` (classical / exact / simulation /
  reading / open / illustration): what is known already (triangulation, structure from motion, bundle adjustment and
  robust costs, monocular SLAM's scale and inverse depth, the base-to-height ratio, Baarda, single-view metrology, the
  visual hull); the reader's two inscribed sweeps and addresses; one place (a picture, no distance); one step (the map in
  H, STC, PXC, TRI's error law); the second reader (TRI runs 2–3's payload coordinate, CIW); the one amount (seven ways in,
  one suffices); the lay; an address-first pipeline against the usual one, stage by stage with what each needs; the
  Cauchy's place; and a test queue, AFM first (the address-first mapper against bundle adjustment, a measurement, not a
  contest).
  Since R388 (Tom: "lidar sends out a pulse correct or lasers. cauchy is more passive, it rececives the signal..", "Yes,
  that clarification is needed."): §5 "Passive and active readers": the Cauchy belongs to the uniform turn, whether it aims
  a receiver or an emitter (the lighthouse is active); a ranging reader carries in the signal's speed and a clock and is a
  writer (CFH); passive gives directions only from one place, active a range per direction.
  Since R429 (22 Oct; Tom: "the advantage of ofs is that is free, provided by geometry"; "fighting geometry never wins,
  but if you don' even know the geomeotry, you can't assess your engineerred solutions."): §9½ "Free and engineered: the
  geometry as the baseline": what one choice of H gives free, a table of engineered versions (depth buffers, log depth and
  floats, reversed-Z, a camera's flat screen, LOD tiers, per-view tables, least squares on bearings, grid-cell codes) with
  what each adds or departs from and its evidence; an origin claimed, not a better result.
  Since R396 (Tom: "do a thought expirment, what would be needed to turn the two readers into something that could map a
  room."; "both"): §7½ "What it takes to map": the two readers, four acts (turn, hold, step, match) and one amount; the
  address says where, the payload says which (identity, not geometry), each checking the other (rays of a wrong match do
  not meet; a loop places the error); a ranging payload in an unread unit gives the shape from one place; structure from
  motion's keypoint and descriptor are the split unnamed. Tested by MAP (`plans/map-plan.md` + `runs/map/`, exact, a
  synthetic room of 80 features and 6 far): run 1 M1, M2, M3, M5 not killed (exact addresses pair alone, the nearest wrong
  pair 2.8·10⁻⁴ |AB|; 15% of rays ambiguous at 1 mrad, 62% at 10 mrad; payload matches all 86; the unit cancels), M4
  killed by my set-up (an absolute tolerance at far features), M6 killed narrowly (rotation from far features to 10⁻⁶,
  places to 1.02·10⁻⁴ against my 10⁻⁴, a feature seen across 0.011 rad of parallax: δ·d/γ); run 2's M4′ not killed
  (wrong matches' rays 0.011 apart, a third standpoint separates them). Item 0 of §11's queue, before AFM.
  AFM (`plans/afm-plan.md` + `runs/afm/afm.py`, 19 Oct; SPN R397; Tom: "ok"), §11 item 1, structure only with poses fixed:
  under Cauchy bearings least squares stalls (×1.39 from K = 4 to 16), the Cauchy-cost adjustment most accurate, the
  address-first median of pairwise crossings improving fastest (×3.95), 6% from least squares under normal errors (F2
  killed: I predicted more), cheapest (F5 killed: I predicted dearer), surviving 45% wrong matches (CB 35–40%); F3 killed
  narrowly (least squares 9.97× at 10% outliers). A robust estimator among known ones, not a winner.
  Run 2 (`runs/afm/afm2.py`, SPN R398; Tom: "test it"), the poses not given, every stage a median of pairs: clean 8.7·10⁻³
  (G1 killed: the turn from six far features in one window is badly conditioned, 2.4° worst), refined by a Cauchy-cost
  bundle adjustment to 1.8·10⁻³; breaks between 10% and 20% wrong matches as (1 − f)⁴ predicted (G2 not killed); the robust
  adjustment inherits a broken start (G4 killed).
  Run 3 (`runs/afm/afm3.py`, SPN R399; Tom: "proceed with the next test"), a robust turn: twelve far features over the
  sphere fix the conditioning (clean 2.39·10⁻³; the medians still break past 0.159, H2 not killed); a consensus vote at
  each pose stage (RANSAC's) fixes the breakdown (2.68× clean at 30% wrong matches, H3; the Cauchy-cost adjustment from it
  2.23×, H4); H1 killed narrowly by its turn clause (0.251° against 0.2°).
  BER (`plans/ber-plan.md` + `runs/ber/ber.py`, 20 Oct; SPN R400; Tom: "what would a cauchy based system need to make it
  competitive", "but  cauchy is passive so", "ok"): are real bearing errors heavy-tailed? The Oxford affine benchmark
  (Mikolajczyk et al. 2005; 8 sequences, sha256 in the plan, not committed), 24 pairs, 38,160 SIFT matches. B1 killed:
  the survival slope over 2–32 px is −0.31, a plateau of wrong matches (5.1% past 32 px), not a power tail; B2 not killed
  at its edge (Cauchy over normal in 6 of 8, but post hoc it cannot tell a Cauchy from a normal plus a floor); B3 not
  killed (γ 0.1–0.8 px, growing with difficulty). A narrow core plus wrong matches; the far, low-parallax case untested.
  DPR (`plans/dpr-plan.md` + `runs/dpr/dpr.py`, 20 Oct; SPN R401; Tom: "what about synthetic situations, where the
  blueprint is known, but you want to provide a first person view.", "yes"): drawing a known blueprint is rendering, a
  writing turned into a reading; exact depth precision, near 1 m, far 10⁷ m. The standard 24-bit depth buffer is the
  in-place lay with its corner at the near plane, log depth the reader's lay there (D5), a binary32 float a reader's lay in
  base 2 (subnormals the proportional part, 2²³ addresses a level; D6), reversed-Z the in-place lay's reciprocal in a float
  (constant relative precision, D2); the reader's lay at √(nf) absolute inside the corner (1.7 mm) and 1.78× better than
  log depth past it (D4). D1 killed by my set-up (a first-order step formula far out). The geometry names these schemes
  and adds none.
  IMS (`plans/ims-plan.md` + `runs/ims/ims.py`, 20 Oct; SPN R402; Tom: "seems like cauchy could provide more run-time
  options, not have to precalculate so much", "yes"): importance sampling a sky under a boost (Möbius view changes,
  η 0.5–4), the Cauchy (uniform pushed through the boost, no table) against a 64 × 128 table rebuilt per view and a mixed
  sampler (the payload tabled once in its own frame, the addresses by the Cauchy). I1 exact (spherical Cauchy closed
  under composed boosts, 10⁻⁶⁰); the address part cancels exactly (V 0 for a uniform sky; with a sun the Cauchy's V
  124.75 and the mixed sampler's 0.068 at every η); I3(b) killed (the rebuilt table loses to the Cauchy alone at η = 4,
  4,098 against 124.75). The Cauchy removes the precomputation tied to the view, not the payload's. Then (SPN R403; Tom:
  "the advantage that cauchy has is it does not need to know N."; "so tie with classical is good news actually."): the Cauchy
  addresses without knowing N; what needs N is the payload's or the writer's; a tie with a classical method shows correctness,
  and comes free where that method needs N (IMS's table, DPR's far plane). The lens restates draw's Tangent Bridge §10.2–10.3
  (known beforehand, not checked first). Two things from that paper await a ruling: its pan × tilt measure in 3D against
  OFS 5(e)'s uniform octant, and its §1.1 "unique Möbius-invariant distribution" (rotation-invariant is meant).
  `readers-and-writers.md` (30 Oct 2026, SPN R600; Tom: "Write a paper that brings in all together for readers and writers.
  Call it readers and writers."): *Readers and Writers*, a normal paper (about 5,000 words) gathering the two vantages, the two
  tests, V as the line, the reader's free geometry, rates not angles, whose numbers (rational, algebraic, transcendental),
  near and far, the wedge, the sphere and cube, becoming a writer by degrees, what a blueprint adds and the mountain; written
  to R599. **Since R601 (30 Oct; Tom: "Archive the ofs papers. Use them for reference.") it is the single source of truth**
  (R421 moved to it); OFS, its CS and physics companions, its two records and the submission are in `papers/archive/ofs/`,
  frozen, never edited, cited for their proofs; where their wording differs from later rulings, the rulings stand (the audit's
  28 passages are a record, not edits). Everything below about OFS describes the archived paper; its old paths in plans, demo
  comments and working papers are history.
  R602 (1 Nov; Tom: "the writers circle requires V, and that it is the scale"): the Cauchy derived three ways in *Readers and
  Writers* §2: one length turned, the standard half-Cauchy (scale 1, H divided out, no V; the reader's); two axes drawn,
  scale V/H (unmoved by scaling, yet two lengths held: the writer's ratio); a line in the world, C(m, d) (amounts, the
  writer's, the shore walked). V enters only as the scale; m + iγ is the standpoint's place; the reader stands at i.
  R603 (1 Nov): the Cauchy is the circle's equation divided by its own length: x² + y² = r² over x² gives 1 + s² = sec²θ, the
  density (x/r)² = h², dθ = ds/(1 + s²); the two-axis curve leaves c = V/H as the scale. *Readers and Writers* §2, with a table.
  R604 (1 Nov): the missing mean, because the Cauchy is an address: directions have no sum, the mean is the chart's that takes
  a direction for an amount; the median commutes with every increasing map; a capped world's mean is set by its extent (V
  written in); unit vectors average to the corner at 2√2/π; the payload averages. *Readers and Writers* §2.
  R605 (1 Nov): the payload is not lost: recovered by its ratios (a direction in payload space, read as an address; every
  mode but a₀, which is V), by dividing the known address law out, by undoing the Cauchy's blur (e^(−γ|k|) never zero), and
  by averaging it. *Readers and Writers* §2, "The payload is not lost".
  R606 (1 Nov; Tom: "update the essays"): essay 2 §9 "The circle's equation, divided by its own length"; essay 3 §5 "Why there
  is no mean" and "The payload is not lost"; every essay's Sources names OFS archived, *Readers and Writers* the current account.
  R607 (1 Nov; Tom: "did you add the fingers/hand metaphore, merkator map and light house metaphores?", then "yes"): *Readers and
  Writers* §3 "Three pictures" (four since R609) (the hand, the lighthouse, Mercator's map), from the archived OFS; later sections renumbered 4–11.
  R608 (1 Nov; Tom: "update the essays"): essay 3 §1 the thumb as H; essay 7 §1 "The lamp, the shore and V" (R602's three forms,
  R604's missing mean); both Sources point to *Readers and Writers* §3.
  R609 (1 Nov; Tom: "what about the SR framnig"): *Readers and Writers* §3 "Four pictures", the fourth "A moving sky" (aberration
  the addresses, Doppler the payload, the rapidity read from directions alone, metres a second and a line's shift writings).
  R610 (1 Nov; Tom: "lets do a top quality explainer with the best features, to test high end explainiers."): draw's
  `explained.html?x=pictures`, essay 7 and §3's pictures in six beats; a card on `explainers.html`, a link on essay 7's card.
  R611 (2 Nov; Tom: "yes, build 14"): draw's `explained.html?x=rates`, essay 14 in six beats (a roof's pitch with a dial, the two
  running rates plotted, the corner, the Cauchy as a speed on a post, ½ ⊕ ⅓ = 1); a card on `explainers.html`, a link on essay 14's card.
  R612 (2 Nov; Tom: "Maybe we should call readers a read, and writers a write.", then "yes, proceed. The word reading, read or reader
  can be used as appropriate to the situation. Same for writer, write, writing."): the acts named, not kinds of observer (R594
  in the words). The current account is retitled *Reads and Writes* (file `papers/readers-and-writers.md` kept): "Two acts" in
  §1 with a note on the words, §8 "From reading to writing"; the essays cite the new title. Use read/reading/reader and
  write/writing/writer as each sentence needs; identifiers, file names, essay titles and demo ids keep theirs.
  R613 (2 Nov; Tom: "Computer science uses the terms read and write.  Contrast them in the paper."): *Reads and Writes* §1,
  "Read and write in computing": a computer's read an address looked up (address and payload in hardware), its write a value
  from outside; parting on who lays out the addresses (memory a writer's layout, N and an end; the turn's, no N, a horizon),
  what a read returns (an amount in a unit, or a direction with the amounts gone), what a write changes, what stays the same
  (across reads, or across scaled worlds), and caching as a write in both. Memory is a written world.
  R614 (2 Nov; Tom: "Knowing H means you know N. Not Knowing H means you know K. Cauchy is the great kull"): *Reads and Writes*
  §6 "K and N": knowing N is knowing V, a writing; the reader knows K; the Cauchy a cull, the reader's work K whatever N, O(1)
  in N; knowing N, all items alike, no vantage; holding K, finest at the corner. Written with V where Tom said H (R533).
  R615 (2 Nov; Tom: "bring the computer science paper forward and rewrite it as an essay with our newer vocabulary"): essay
  16, `papers/essays/16-k-not-n.md`, *K, not N: reading and writing for computer science*, opening on `x = mem[a]; mem[a] = y;`:
  the archived CS companion in the read/write and K/N vocabulary (R612–R614), its numbers carried over (the machine's
  Cauchy from `runs/arr/infinity.mjs`), pointing to essays 8 and 12 where they go further. A card on `essays.html`, a row in
  the essays README, in `explainers.html`'s not-yet list; the smoke test counts sixteen essays.
  R616 (2 Nov; Tom: "2d is one thumb, 3d is both thumbs held perpendicularly"): *Reads and Writes* §7 "One thumb, two
  thumbs": the plane one thumb (H square to the look, v/h), space two crossed thumbs (v/h and v₂/h, the wedge's pair, the 2D
  Cauchy); both the one H, so no second length (V = V₂ = H the writer's name for equal thumbs); the right angle no amount;
  the dimension the count of thumbs square to the look.
  R617 (2 Nov; Tom: "Let's work a 3d parallax example, with 2 thumbs"): *Reads and Writes* §10 "In three dimensions: a tower
  and two thumbs": top (¼, ⅓), foot (0, ⅓); a step across, only the across thumb moves 1/12, 12 thumbs off, 3 tall, 4 aside;
  the second thumb a check, not a length (the epipolar condition; a misread step caught); a step forward scales both
  alike. `runs/two/two_thumbs.py` (exact).
  R618 (2 Nov; Tom: "Let's lean on the thumb metaphor. When H is discussed add the thumb reference."): H is the thumb held
  out at arm's length. *Reads and Writes* names the thumb wherever it discusses H; formulas keep the letter. **A standing
  rule for new writing: when H comes up, name the thumb.**
  R619 (2 Nov; Tom: "the corner is the cross hairs of the thumbs, which in turn sets the near and far fields. The near
  field is a uniform distributed single thumb. The far field is then 2 thumbs than 4 thumbs than 8 thumbs etc."): *Reads
  and Writes* §6 "The crosshairs": the crossed thumbs' crossing is the corner; near field one thumb laid evenly, far field
  two, four, eight thumbs, each the same count; move the crosshairs and the split moves.
  The essays name the thumb wherever H comes up; essay 4 §4 has the crosshairs.
  R620 (2 Nov; Tom: "The stain glass window metaphor can then be extended into 3d with both hands and two sets of fingers
  and crossing thumbs"): *Reads and Writes* §3 "Two hands": one hand's fingers in altitude, the other's in azimuth, the
  thumbs crossed at the triple corner; each pane lines up with a crossing (one finger of each), a direction of the wedge;
  the round hand even by turn, the upright hand even in height (equal shares); the colour the payload, no second length.
  R621 (2 Nov; Tom: "not ergonomically accurate but it does express the idea that 3d space for the reader is not Cartesian
  and the thumb is what drives it all"): "Two hands" closes on it: the reader's 3D is one thumb crossed with itself and two
  sweeps, not three axes of amounts; the Cartesian frame is the writer's cube. In essay 5 §4, pointers in essays 3 §1 and 1.
  R622 (2 Nov; Tom: "Don't use the terms doubling and levels, use thumbs. Also lean on that V is the mountains in the
  distance. The writers circle is the thumb equals the mountain."): **a standing rule for new writing in *Reads and
  Writes* and the essays: say the far field in thumbs (two, four, eight), never "doubling" or "level"; V is the mountain
  in the distance; the writer's circle, V = H, is the thumb equal to the mountain.** Formulas keep ln 2 and 1 + ln(d/H).
  R623 (2 Nov; Tom: "The reader does not have a circle, instead he points his crossed thumbs at the mountain and generates
  his personal geometry."): *Reads and Writes* §2 "The thumbs pointed"; the circle (V = H) is the writer's; the reader
  points its thumbs and has the turn. Never give the reader a circle.
  R624 (2 Nov; Tom: "The wedge is the writers description of the readers geometry. What the reader experiences is more of
  a cauchy density tunnel all generated from the thumb, which changes continuously as he sweeps with perfect fidelity
  where he ever he looks."): *Reads and Writes* §7; the wedge (octant, sphere) is the writer's; the reader has a Cauchy
  tunnel about its line of sight, generated from the thumb, turning with the look, perfect fidelity wherever it looks.
  R625 (2 Nov; Tom: "Yes, proceed", to review 1 of *Reads and Writes*, `plans/rw-review-1.md`): the capped mean set by
  the extent, not V's; the world decides what meets an address, moving none; two lengths give square roots, not all
  algebraic numbers (∛2), a transcendental a limit though it may have a short name; work O(K); D⁴'s split scoped.
  R626 (2 Nov; Tom: "Proceed"): π with the address (the turn closes, its total forced), e with the payload (an open line,
  no natural size, its base a convention; why no reading gives a₀). *Reads and Writes* §5; essay 15 §4.
  R627 (2 Nov; Tom: "the facing and rotation … teaches you about your addresses and walking teaches about the world", then
  "keep it generic and geometric"): a turn about the standpoint gives the addresses, the same in every world; a step along a
  straight line gives the world (parallax); any motion is both, only the step places. *Reads and Writes* §8; essay 6 §2.
  Say it geometrically: no eyes, heads or two eyes.
  R628 (2 Nov; Tom: "I wonder if parallax has a tighter cauchy connection?", then "Yes"): `plans/pxs-plan.md` (PXS), parallax
  as a sum of reads: under TRI's errors the depth predicted exactly Cauchy, its point the triangulation of the reads' complex
  points, on the circle of radius d at the corner. Run 1 (`runs/pxs/pxs.py`): X1, X3, X5–X8 not killed, X2 and X4 killed by my
  bounds; run 2 (`pxs2.py`): X2′, X4′ not killed. The place, and two quarter turns, leave the family. In
  *Reads and Writes* §8 ("Parallax is a sum of reads"), essay 6 §4, a pointer in essay 3 §6.
  R629 (3 Nov; Tom: "Proceed", to a referee's report, `plans/rw-review-2.md`): §8 states the reads independent and proves
  the two ways out (the place's density infinite over each standpoint; two quarter turns' depth tail 1/d³, with a mean);
  §2's recovery scoped (up to the total; unique, not stable; the payload's mean where finite). Essay 6 §4; the PXS plan.
  R630 (3 Nov; Tom: "What ideas should we add to the paper", then "Proceed"): *Reads and Writes* §8 "Motion, read" (time to
  contact x/ẋ from readings alone, Lee's τ̇ ≥ −½, ticks the reader's and seconds a writer's, approach against growth) and
  §11 "Three cases in data" (LIGO's [H1 : L1], the quasar dipole, one photon at a time), with their references.
  R631 (3 Nov; Tom: "Should the algebra paper be written as an essay", then "if you agree"): no new essay; essay 10 already
  carries draw's TB papers. Added to it: the lattice built with zero trigonometric calls, its square root the writer's,
  the rationalised half-angle, Gauss's reachable N, the corner the seed and no leaf, Erdős's bound, and where 2/π's π sits.
  R632 (3 Nov; Tom: "Update the essays with motion and the data cases"): essay 6 §2 has §8's "Motion, read" (Lee's
  τ̇ ≥ −½, ticks not seconds, the turning rate cancelling, m/s a writing twice over); essay 14 and essay 1 §9 point to it
  and to essay 3 §10's data cases, which already matched §11.
  R633 (3 Nov; Tom: "I wonder if cauchy here could do the same thing", of epicycles): EPI (`plans/epi-plan.md`, `runs/epi/`),
  epicycles against aimed Cauchy terms (Takenaka–Malmquist, Qian's AFD). The Poisson blur shrinks circle k by e^{−γ|k|}
  exactly. Aimed terms draw a dent in 11 terms against Fourier's 85 (10⁻³), sit at the dent and step toward the outline;
  the broad shape takes twice Fourier's terms. Run 1 was killed by my set-up (no a₁ = 0); in run 2 E2′ was killed by my
  reasoning (the greedy finds a place, not the pole).
  R634 (3 Nov; Tom: "Yes, add it to the papers and build the demo"): EPI in *Reads and Writes* §6, essay 10 §3 ("A third
  kernel: the Cauchy's own") and essay 4 §13; `epicycles.html` the demo.
  R635 (3 Nov; Tom: "yes, lets test on tvf draw labs."): EPI in draw's labs, `?lab=aim` (draw `labs/aimed-terms.js`,
  its `papers/labs.md` §58), aimed terms against the even leaves on 40 library figures in reals; P1, P2 killed (P2 by my
  set-up), P3 held. Recorded below EPI's runs.
  R636 (3 Nov; Tom: "i'm wondering if this could make tvf competitive.", "yes, do the audio test"): AMX
  (`plans/amx-plan.md` + `runs/amx/amx.py`), even leaves against leaves plus aimed terms on 2 s of librosa's snare and
  trumpet (CC BY), against FLAC. Runs 1–2 killed by my set-up (the top frequency invisible at the half-shifted leaves);
  in run 3 the greedy took almost no aimed terms (gain under 5%), and the leaves were 2.0× and 2.8× FLAC at the 16-bit
  floor. Aimed terms do not make TVF competitive on audio: the gap is the cost of each number written as text.
  R637 (3 Nov; Tom: "text only can be an option, not a requirement."): AMX run 4 (`runs/amx/amx_bin.py`), the same
  leaves packed as binary (fixed prediction, Rice): 0.73× FLAC (snare) and 1.22× (trumpet) at the 16-bit floor, against
  2.0× and 2.8× as text. Near-transparent, not lossless; the sources were Vorbis.
  R638 (3 Nov; Tom: "proceed"): AMX runs 5–6 (`runs/amx/amx_lossless.py`) on the lossless *Sintel* score. FLAC sizes
  in runs 1–5 had included ffmpeg's 8.3 KB of padding; corrected, run 4 was 1.26× and 1.44× FLAC (R637 superseded).
  Lossless TVF 1.10–1.11× FLAC, the leaves adding nothing; near-transparent leaves 1.4–2.0×; by SNR the leaves beat Opus
  by far at 40 dB, untested perceptually.
  R639 (3 Nov; Tom: "do the perecptual comparison"): AMX run 7 (`runs/amx/amx_percept.py`; Zimtohrli and a Python
  ViSQOL, both via pip, at 48 kHz): Opus far ahead on the tonal window, the leaves 2.53× its bytes for its 128 kb/s
  score; the leaves ahead on the percussive opening from 5.4 to 11.4 KB. One window each, no listening.
  R640 (3 Nov; Tom: "A write is a count, it is discrete. A read is continuous.", "K is read continuously.", "reading and
  writing is just a refrain of the continuous discrete distinction"): TXT (`plans/txt-plan.md` + `runs/txt/`), TVF text
  against SVG and other formats as text for models: run 2 TVF 3.4× SVG's tokens (shorter only on smooth outlines); run 3
  three readers' formats (rotating) shorter on every smooth outline, four writers' (walking) on every cornered one; run 4
  a reader's length follows the turning (ρ 0.85), a writer's the corners (0.59, the turning 0.00). In *Reads and Writes*:
  abstract, §1 "Continuous and discrete", §6's K read continuously, §8 "Turns, counts and corners" (Gibbs ringing, π and e
  where a count holds a read); TVF kept out of the paper. §5's "reader's arithmetic" and "a machine is a reader" wait.
  R641 (3 Nov; Tom: "A machine is engineered to blur the distinction of reading and writing. It does both.", "counting is
  done in parallax and writing, not pure reading."): the paper's computing passages moved to `plans/rw-computing-note.md`
  (a machine does both acts); §5 "One length, counted, makes the rationals", counting the writer's and parallax's, a pure
  read holding directions and their order. Supersedes R591–R592's rationals as the reader's and R613's section in the paper.
  R642 (3 Nov; Tom: "Can the far field be ratio based for readers and counted by writers.", then "Yes and update the
  essays"): **R622's standing rule split: a reader's far field in ratios (a thing one thumb wide reads one in two, one in
  four, one in eight; each stretch over which the reading halves holds as many addresses), a writer's counted in thumbs
  (two thumbs, four, eight). Still never "doubling" or "level".** The logarithm 1 + ln(d/H) is the writer's number for the
  reader's ratio. *Reads and Writes* §2, §5's e, §6; essays 1, 2, 4, 8, 14, 15, 16 and the README.
  R643 (3 Nov; Tom: "Circles and spheres are writes tools. Readers have a vantage, not a shape. They can walk the shape
  however to become a writer."): **never give a reader a circle, a sphere or any shape: a reader has a vantage.** A full
  write is a line (two points, walked and counted); circles and spheres are its turn held whole, the writer's. *Reads and
  Writes* §2 "A vantage, not a shape"; §7 "the reader's vantage and the writer's cube".
  R644 (3 Nov; Tom: "Once a write occurs, its over. It must be then read."): a write, a count, stops once made; it is
  used only by being read (marks seen from a standpoint, in directions and ratios). Read, write, read again: the write the
  past tense, the read the present. *Reads and Writes* §8, "And back: a write is over, and must be read".
  R645 (3 Nov; Tom: "K is a discrete thing (count) that is read continusly. It may be the bridge between discrete and
  continuity, it has one foot in both worlds."): K a count (the writer's) read continuously (the reader's), where discrete
  and continuous meet; the world's discreteness, like K's, a writer's statement, no physics claimed. *Reads and Writes* §6.
  The same day (Tom: "yes", to an outside review): §3 "Five pictures", §7's (v/h, v₂/h) the tangent readings on a screen
  square to the look, §8's complex Cauchy points after McCullagh (1992), file paths moved to "Code and data", the
  references checked against Crossref and catalogues (Wantzel and Mercator added).
  R646 (3 Nov; Tom: "yes", to a Gemini review): two continuities, the writer's a count completed (ℝ, the circle held
  whole, π, e), the reader's never counted; ln z = ln r + iθ the writer's notation for both tests, pointed to from §1,
  kept in §5. *Reads and Writes* §1, §2, §5, §8.
  `elm-plan.md` (+ `runs/elm/elm.py`, 3 Nov; SPN R647; Tom: "a tighter connection to euler's"): (1 + iθ/n)ⁿ as n reads
  composed by tangent addition, exact in ℚ[i]; the angle short by θ³/(3n²), the length grown by θ²/(2n) and unread; the
  limit e^(iθ) the writer's; Bernoulli's and Euler's one limit on two axes; from z = m + iγ the Cauchy's e^(izt); in space
  the Lie–Trotter leftover, in the plane none. Run 1's L6 killed by my set-up, run 2's L6′ not. In *Reads and Writes* §5, "Euler's formula as a count of reads", and §8.
  R648 (3 Nov; Tom: "A read is a sweep of the thumb, centered by the intersection of two thumbs, that seperates the near
  field, 1 thumb, with the far field, of many thumbs."; "K is the avaialble address, and they are arranged according to
  cauchy. with half before the corner and half after."): **a read is a sweep of the thumb**, centred on the crosshairs (the
  corner); near field one thumb, far field read as ratios and counted in thumbs; K available addresses laid by the Cauchy,
  half each side of the corner at every H. A reading is one direction in it; four
  joined the circle (a write); parallax joins reads by a counted step. *Reads and Writes* §1 "What a read is".
  Refined (Tom: "a read is the set of all H sweeps in one moment."): **a read is every sweep of the thumb at once, one
  moment, one standpoint**; a sweep one thumb turned; the circle the writer's join of the sweeps (not "four reads"); two
  reads, at two moments or standpoints, joined only across a counted step (parallax, a write).
  Then (Tom: "facing is writers term, that describes multiple reads."): **a facing is the writer's term for several reads
  together**, never a read's or a sweep's span.
  R649 (3 Nov; Tom: "so writing includes time, reading over time"): **a read holds no time; time is the step between
  reads**, joined by a write (in space parallax, in time a duration); the order of reads is the reader's (reading over
  time), a count of ticks between them a write in the reader's own tick, seconds carried in. Lee's τ a write in ticks,
  τ̇ a read. *Reads and Writes* §1 and §8 "Motion, read" (R630's "ticks the reader's" corrected).
  R650 (3 Nov; Tom: "You keep a constant H the entire distance between H and V. What happens as we approach V and then
  finally arrive at V.", then "this would be a great demo …"): the thumb held out on the walk, v/h = (V*/d)/(H/L); far off
  ratios, the corner met by looking at d_c = V*·L/H, d and d_c²/d reciprocals, the foot the horizon reached only by the
  counted walk; steady τ̇ = −1, eased −½; strides from the corner to the foot write V* = strides × H/L. `approach.html`. *Reads and
  Writes* §8 "Walking to the mountain".
  R651 (3 Nov; Tom: "getting closer and closer to V is a writer concept. All you know is where you are now, getting closer
  is not something you can know as a reader."): **a read is one place, now; "nearer", "getting closer", a limit and
  arrival are the writer's account of reads joined.** No read meets the horizon as a limit; at the foot the reader has one
  more read, its feet. A rate of change joins reads, so ẋ, τ and τ̇ are writes (τ̇ scale-free, not a read; corrects R630,
  R649). *Reads and Writes* §8 "Motion, from reads" (was "Motion, read") and "Walking to the mountain"; essays 6, 14;
  `approach.html`. Whether the order of reads stays the reader's (R649) is open.
  R652 (3 Nov; Tom: "Reads don't plant flags. reads are continuous, but each read has no connection to the previous read.
  A write could plant a flag, and a read could then read that flag, but the read itself has no concept of how close it is
  to the flag."): **a write plants a flag (a starting point, a zero counted from); reads plant none.** Reads are continuous
  but unconnected, so their order is a write (R649's "order the reader's" withdrawn); a read reads a flag as paint, with no
  notion of how close it is. H is no origin; counting from the corner plants a flag there. *Reads and Writes* §1, §8.
  R653 (3 Nov; Tom: "a write then is simply the recording of a read."; "A read must then be the address, and the write is
  the payload."; "say reality is piece of paper, a write adds to the paper. that is physics."; "A read is geometry, a write
  is physics."): **a read is geometry, a write is physics; the read is the address, the write the payload** (one split,
  not two). A write records a read: a mark, discrete, lasting, countable; order, nearness and amounts are said of marks.
  Reality a sheet of paper every physical thing writes on; a read adds nothing, its addresses there over blank or full
  paper; the thumb a mark, H the read's own length. A picture, not a claim about the world. *Reads and Writes* §1. Still to
  restate: the paint as part of the read (§2, §3, essays 2, 3), R584's "payload per address", R605. Then (Tom: "Yes"):
  restated in *Reads and Writes* §1–§4 and essays 2, 3, 14.
  R654 (3 Nov; Gemini via Tom: "There is no V in a reading, its not missing, it was never there."; "yes"): **V never
  enters a read**: a reading is a ratio of the thumb's own shares; never say V "cancels" from a reading or is "missing",
  and say "no mean", not "the missing mean". "Cancels" and "divided out" only where the text speaks as the writer, marked
  so. Supersedes R565's wording. *Reads and Writes* §1, §2, §8; essays 1, 16, README.
  R655 (3 Nov; Tom: "there is a physical geometry that has a V and a reader geomerty that doesn't."; "yes"): **two
  geometries: physical geometry has V (sized, moved by scaling, where physics is written); reader geometry has none**
  (directions, shares of the thumb, corner, horizon, Cauchy, order). Klein's line (projective from a standpoint against
  metric, V the thing fixed). A read is reader geometry, a write physical geometry. *Reads and Writes* §1. Then: two
  classical routes named, the plane's quotient (the writer's) and von Staudt's synthetic geometry (1847, the reader's kind).
  R656 (4 Nov; a ChatGPT referee report of *Reads and Writes*, 8.1/10; Tom: "ok"): local corrections, no ruling changed:
  Machin by tangent subtraction; θ³/(3n²) and θ²/(2n) to leading order (exact θ − n·arctan(θ/n)); **π a line's half-turn
  period, 2π an oriented turn's** (not "the total of a completed turn"); the Cauchy closed under real Möbius maps, not every
  operation on directions; O(K) of an implementation; Gibbs the representation's; the two acts idealized (a sampling
  sensor has written); Code and data names §11's plans. Essays 14, 15, 16 likewise.
  R657 (4 Nov; a second ChatGPT referee report, 8.2/10; Tom: "Yes. Proceed with R657: the six one-sentence edits only"):
  the scale test necessary, not sufficient, the second test the discriminating one; the Cauchy read is this construction's,
  other Cauchys a question each; a direction has no length to add, its number a chart; the payload's recoveries exact only
  in the ideal model; a transcendental's value (not its definition) needs a limit, π/e's owners the paper's reading; "never
  sees a shape" is what one read determines, no shape in amounts, not a claim about visual systems. Nothing else changed.
  R658 (4 Nov; Tom: "geometry is free, it is not computed or algoritmic"; "that is why geometry has no race conditions";
  "yes"): geometry given, not computed, tan and arctan the writer's way of stating it (*Reads and Writes* §1, one sentence;
  §2's arctan marked the writer's); the race-condition speculation, by Bernstein's conditions and CREW (reads commute,
  races need a write; immutability, not scale invariance), in `plans/rw-computing-note.md`, not the paper.
  R659 (4 Nov; Tom: "how can we add that idea without bringing a huge computer section"; "yes"): *Reads and Writes* §1
  "Reads do not conflict", three sentences after the flags, Bernstein (1966) cited; reads agree in any order, a conflict
  needs a write, by construction here; the computing detail stays in the note.
  R660 (4 Nov; Tom: "if geometry did not seperate address from the payloads, you would have race conditions."; "yes"):
  the second test is the race-freedom condition (a payload write moves no address, so meets no read); systems whose
  addresses move with their contents rebuild the separation by hand. §1, two sentences; a design argument, not a proof.
  R661 (4 Nov; Tom: "it does not need to be proved, just argued that the ideas also apply to geometry"; "that is not a small
  idea, it should be foregrouned."): **no race foregrounded**: the abstract and §1's opening say the two acts never race
  because address and payload are separate; the computing principle cited as known, never proved here.
  R662 (4 Nov; Tom: "update the essays with the no race conditions"): essay 1's opening and §9, essay 3's "The second
  test", essay 16 §1 "Why reads never race" (Bernstein, CREW, addresses that move with their contents); README, `essays.html`.
  R663 (4 Nov; a third referee's list; Tom: "proceed"): *Reads and Writes* §11's dipole with EBD's numbers (the payload
  60–70% of the expected dipole; one β, 2.7× the CMB's), the double slit's 2hv from counts, §8's error ε·cosh(ln k), §7's
  three laws on the sphere and the 120°, §1's pure read a limit. No new test; the cut of restatements left to Tom.
  R664 (4 Nov; Tom: "update the essays"): R663 in essays 3 §10 (dipole and double-slit numbers), 6 §12 (ε·cosh(ln k)),
  13 (120°; the split needs only the exchange) and 1 §5 (the pure read a limit).
  R665 (4 Nov; Tom: "proceed with your recomendation"): Berry's phase in *Reads and Writes* §11 and essay 3 §10 (geometric
  half the solid angle, an address; dynamical energy × time); Faraday rotation in §2's "by its ratios" and essay 3 §5.
  Caustics and the critical angle not taken (mislabelled as offered).
  R666 (4 Nov; Tom: "Update essays"): Berry's phase in essay 2 (the doubling, the spin's sphere of states) and essay 13 §4
  (a loop on the sphere comes back turned by its solid angle, none in the plane; Berry's phase that leftover).
  R667 (4 Nov; Tom: "The way to understand reader geometry is with fpv …"): `crosshairs.html`, the crossed thumbs as an FPV
  crosshair setting H on what they point at, the near and far fields following.
  R668 (5 Nov; Tom: "Should be full screen. Any text you want to show should be hidden until the user ask for it from a
  menu."): `crosshairs.html` full screen, every word behind its menu, "How H makes the scene" the fifteen ways H enters.
  R669 (5 Nov; Tom: "very buggy, moving around does not change anyhing."): `crosshairs.html`'s walking, holding and the
  ground's pick fixed, so moving and looking always move H.
  R670 (5 Nov; Tom: "there are three thumbs, and they all intersect at the corner"): `crosshairs.html` on three
  thumbs, the crosshair the triple corner, the near field the one-thumb cube, the 3D Cauchy centred on the crosshair.
  R671 (5 Nov; Tom: "let the math tell us."): THM (`plans/thm-plan.md`, `runs/thm/`): the Cauchy centred on the
  crosshair holds at every look; the crosshair as the corner of all three thumbs only down their diagonal, so R670 is
  forced; the corner √3 thumbs along the look. T5 killed by my tolerance, T6 by my guess (the wedge 0.51 of the view).
  R672 (5 Nov; Tom: "Do both options with a menu toggle"): `crosshairs.html`'s fidelity, blur by grain or address cells.
  R673 (5 Nov; Tom: "Things don't blur, they get compressed. Would there not be a 1 thumb circle around the cross hairs";
  "let the math tell us"): THM runs 2–3: one thumb about the crosshair's point touches the wedge's faces; its outline the
  fixed 35.26° circle, corner at its centre, home at its three touch points, distortion growing as 1/(2·reading) toward home.
  R674 (5 Nov; "yes"): `crosshairs.html`'s blur replaced by compress (each thing shrunk by its direction's grain) with the
  one-thumb circle and its three homes drawn.
  R675 (5 Nov; Tom: "update the essays"): essay 5 §10 "Three thumbs at the crosshair" (THM runs 1–3), a pointer in essay 4.
  R676 (5 Nov; Tom: "Where are the corners"): each pair's corner a line through the crosshair, a quarter turn from home
  (35.26°) to the horizon at the third thumb (54.74°); drawn on `crosshairs.html`, in essay 5.
  R677 (5 Nov; Tom: "1 2 3"): THM run 4, distance along the thumbs' diagonal and direction square to it, the squeezes
  multiplying; `crosshairs.html` compresses by both; *Reads and Writes* §6, §7, §10 brought to three thumbs.
  R678: `plane-thumbs.html`, the same in the plane.
  R679 (5 Nov; Tom: "The distortion its excessive"): the grain a precision, not a size; both pages lay the view by turns
  off the look (azimuthal equidistant), no thing shrunk; essay 5 and *Reads and Writes* §6 say so.
  R680 (5 Nov; Tom: "Don't hide or blur the objects."): nothing hidden, dimmed or pixelated on either page; cells removed.
  R681 (5 Nov; Tom: "Add small objects on the ground and airplanes in the sky. I want to be able to zoom to both."):
  `crosshairs.html` gains small things on the ground, airplanes in the sky and a zoom; zoom is not H.
  R682 (5 Nov; Tom: "When I move the cross hairs to an object, it should have perfect fidelity. Moving away from the
  object should be increasingly distorted, by gentle at first"): `crosshairs.html`'s view true at the focus, laid by grain.
  R683 (5 Nov; Tom: "Yes, make it exact"): the lay by each direction's own pair turn; not gentle and not round, R682's kept.
  R684 (5 Nov; Tom: "it interesting, keep it as an option, but its heavily distorted, not what it actaully looks like."):
  by turns the default again; the grain lays options ("silver ball", "grain, exact").
  R685 (5 Nov; Tom: "we are looking for the correct math, not hard coded approximation."): `crosshairs.html`'s default is
  Lambert's equal-area projection about the crosshair, the addresses' own screen; the shading exact per view.
  R686 (5 Nov; Tom: "do the whole sky"): `crosshairs.html`'s whole sky, equal area to every direction, the sphere a disc.
  R687 (5 Nov; Tom: "it is a cauchy tunnel."): the whole sky is the writer's sphere, an option; the default is *Reads and
  Writes* §7's Cauchy tunnel, the readings off the look in thumbs.
  R688 (5 Nov; Tom: "it should actually bunch up the addresses."): the tunnel laid by its addresses, 2·sin(α/2), the
  rings bunching toward the horizon's rim.
  R689 (5 Nov; Tom: "yes, make it default"): `crosshairs.html` without N (made from cells, culled by K) and laid by
  distance address, the far world bunching under the horizon.
  R690 (5 Nov; Tom: "lets show one of just the geometry and not get distracted by the physics."): `read.html`, the read
  with no world: the addresses in thumbs and by count, the 3D Cauchy as a hill, the read drawn out on opening.
  R691 (5 Nov; Tom: "update the essays"): R685–R690 in essay 5 §10 ("Laid by the addresses", "Where the reader stands"),
  essay 4, essay 16 §10 ("A world made where the view reaches"), essay 3's demos and the essays page.
  R692 (5 Nov; Tom: "update the reads and writes paper"): R685–R691 in *Reads and Writes* §6 ("Laid by the addresses"),
  §7 ("Where the reader stands") and Code and data.
  R693 (5 Nov; Tom: "so the cauchy is the same regardless, but you can drag the near field in or out.", then "Yes"):
  `read.html`'s strip, H dragged, the things sliding along addresses that never move.
  R694 (5 Nov; Tom: "update the essays"): R693 in essay 4 §11 ("Dragging the thumb") and essay 5 §10; the essays page.
  R695 (5 Nov; Tom: "the thumbs are swept as part of the cauchy shape", then "proceed"): SWP (`plans/swp-plan.md`,
  `runs/swp/`), nothing killed: each thumb swept through its own even angle reaches every pose a turn of the frame does but
  weighs them otherwise (one pair 0.3426, the near field 0.2326, a pile toward one thumb, which pair and which thumb set by
  the order); the three thumbs turned as one frame, every turn alike, give the round hill, every pair ½, the near field ⅓,
  no order (Euler, Haar); written per thumb that is even in azimuth and in height; any linear map of the thumbs' space
  keeps the elliptical Cauchy family (the shape can be swept, its standpoint five numbers); same-shape hills stack.
  *Reads and Writes* §7 "The shape is swept, not each thumb"; essay 5 §6; `read.html`'s "swept".
  R696 (5 Nov; Tom: "the sweep is the quarter turn, not the semi-circle, sphere or circle."; "the demo shows what the cauchy
  would look like if reader rotated his head 360 degrees."): **the read is the quarter turn**, every pair from home to its
  horizon; in 3D the wedge, never the round, the hemisphere or the sphere (those are facings joined, the writer's). Haar and
  Euler over all turns of space are the writer's account; within the quarter turn nothing composes past a horizon.
  *Reads and Writes* §7 (the shape paragraph, "Where the reader stands"), essay 5 §6 and §10, a note under SWP's runs;
  `read.html` draws the wedge by default, the round "turned all the way round".
  R697 (5 Nov; Tom: "the sphere is the shape of every possible way three intersecting thumbs can be related to each other,
  when H and V are known. the cauchy is the same, except V is not known."; "What is the shape of a single read, when V is
  not known"; "yes"): the sphere without V folds (antipodes one), its closing the horizon, its even measure the 2D Cauchy;
  one read with V is the ball's octant, without V the cone (three faces at the eye, no cap), unmoved by scaling about its
  apex, cut by the thumb's screen as the quadrant or the triangle. *Reads and Writes* §7 "The sphere without V, and the
  cone of one read", with the table sphere / Cauchy plane / cone.
  R698 (5 Nov; Tom: "Yes"): `crosshairs.html`'s tunnel the quarter turn, the round an option; *Reads and Writes* §7's tunnel
  paragraph says one read's tunnel is a quarter turn.
  R699 (5 Nov; Tom: "so the shape must be some kind of a 1/2 wedge.", "wouldn't the shape be more of a hemisphere.", "the
  long tail is the far field", "yes"): the read is a half wedge: H cuts every direction's addresses in half; the near half
  the Cauchy's body, closed by a dome one thumb about the eye over the wedge (not the cube, as first written; not a
  hemisphere); the far half its long tail, open, no shape. Refines R643. *Reads and Writes* §7 "Half the read closed: the
  body and the tail"; `read.html`'s side view draws the dome and the tail.
  R730 (6 Nov; Tom: "add this to the papers and essays. you can mention this demo in the papers."): what `heat-cube.html`
  shows (the heat the look's; the fields equal in room, not count; the core small; the box closes, the heat runs on; from
  the eye one size) in *Reads and Writes* §7 naming the demo, essays 4 §11 and 5 §10, `essays.html`.
  R729 (6 Nov; Tom: "touch a dot and set a facing", "yes"): `heat-cube.html`, R728's heat on a cube of dots.
  R728 (6 Nov; Tom: "the cauchy is the horizon's heat map. giving the cauchy a shape is a bit confusing."): **the Cauchy
  is the horizon's heat map, not a shape**; heat the density of addresses per unit of reading; a tunnel only its hottest
  core (half heat at 37.5°, a fifth of the directions). *Reads and Writes* §7, essays 2, 5, 10, 13, 14, 17, README.
  Then: the sphere has a shape (a size, a closing surface); divided by the thumb it opens at the rim into the horizon, so the
  Cauchy's tail never completes (*Reads and Writes* §1, §7; essays 2 §9, 5 §4). Then (Tom: "combining spheres is
  complicated, combining cauchy's is trivial."): no boundary, so heat adds; readings added give one Cauchy (z added),
  heat maps overlaid a heat map but not one Cauchy (R359). In *Reads and Writes* §7, essays 3 and 17. Then: the heat is
  the look's; down the thumbs' diagonal hottest at their crossing (all shares equal), on a screen square to h at home.
  Then: the hot spot (one thumb out, the corner in direction and distance) splits near (proportion) from far (ratios),
  half the heat each (*Reads and Writes* §7, essays 4 §13, 5 §10).
  R727 (6 Nov; Tom: "just record it so we dont forget it."): breathing as a metaphor, in SPN only: in reading, out
  writing; motion (a counted step) hides the asymmetry, rest (one standpoint, no parallax) reveals it. Then (Tom: "everyting has cylcles"): observation as a whole
  cycles (joins, the writer's); a single read does not (home to a horizon never reached).
  R726 (6 Nov; Tom: "update the essays"): R723–R725 in essay 2 §9 (the sphere kept and divided; Euler's 1 + is =
  sec θ·e^(iθ)), essay 4 §4 ("The near-field sphere, the writer's account") and essay 5 §11.
  R725 (6 Nov; Tom: "that is the whole paper in one equation."): **x² + y² + z² = r² kept is the writer's sphere; divided
  by the thumb, 1 + s² + s₂² = (r/x)², the reader's Cauchy**; the paint the one thing it leaves out. *Reads and Writes* §1
  "The paper in one equation", the abstract.
  R724 (6 Nov; Tom: "H V and V2 combine into a sphere. H H and H combine into the cauchy"): **H, V, V₂ as amounts the
  writer's sphere (an ellipsoid unless written equal); H, H, H, one thumb crossed with itself, the reader's Cauchy.**
  *Reads and Writes* §7. (R723 since: the near-field sphere's filling the reader's heat, half-Cauchy in distance × cos³.)
  R723 (5 Nov; Tom: "setting H means setting the near field sphere."): **setting H sets the near-field sphere** (radius H,
  every facing joined at V = V₂ = H), the writer's account; the reader has it as a split on every direction it reads, no
  surface, no V. *Reads and Writes* §7.
  R722 (5 Nov; Tom: "all three"): the routes in *Reads and Writes* §2 ("The Cauchy's routes"), essay 17 §4 and essay 13 §5;
  the turn the reader's route to harmonic measure, "find the z".
  R721 (5 Nov; Tom: "lets work on the math …"): `plans/cauchy-routes.md` + `runs/crt/crt.py`: the routes into the Cauchy
  (turn, ratio, stereographic, diffusion, hitting-time mixture, pole, stable sum, Möbius), each checked against the Poisson
  kernel from z; one measure in the plane and on flat boundaries in any dimension, parting on curved ones; "find the z".
  R720 (5 Nov; Tom: "update the essays and demos"): `cauchy-map.html`'s last panel "Where no turn can be found: seeds"
  (TCF run 1's 35 fitted p embedded, hook `seeds()`); essays README rows 3 and 17, `essays.html` cards 3 and 17,
  `demos.html`'s Cauchy-map card.
  R719 (5 Nov; Tom: "narrow it"): **a Cauchy-type law is a turn's heat only where the turn can be named apart from its
  shape; a fat tail alone is no evidence** (TCF's seed kernels a mixture of amounts). *Reads and Writes* §11 (a bullet and
  "And one where it failed"); essays 3 §7, 16, 17 §11. Never say every Cauchy met in the world is a turn.
  R718 (5 Nov; Tom: "1", "yes"): TCF (`plans/tcf-plan.md` + `runs/tcf/`), the test that can fail, on Bullock et al.
  2017's seed-dispersal kernels (Dryad doi:10.5061/dryad.mq2ff, CC0, supplied by Tom; not committed). The prediction p = ½
  (a straight flight from the release point, uniform over the hemisphere) is killed: T1 (median p 0.104) and T5 (median
  tail slope −2.02). T2–T4 untested. The paper's rule waits on Tom's ruling.
  R717 (5 Nov; Tom: "PI/2 and 2/PI are writers."; "one length circle is writers."): flags 1–3 settled: **π/2 and 2/π
  are the writer's measure of the reader's sweep, and the one-length circle (and sphere) the writer's picture**; never
  give either to the reader. *Reads and Writes* one sentence; essays 2, 6, 12, 14, README.
  R716 (5 Nov; Tom: "Yes", to `plans/rw-tighten.md`): *Reads and Writes* tightened, repeats folded into one home each
  (abstract three paragraphs; §1 "What a read is", "Reads are unconnected", "Reads do not conflict"; §6 one crosshairs
  passage, "K and N" the home of addresses; §7 "A heat map" folded into "Where the heat comes from"), 20,371 → 19,161 words.
  R715 (5 Nov; Tom: "update the demos"): `pinhole.html`'s dark corners add the stereographic chart's cos⁴(α/2) (hook
  `falloff(deg).stereo`); `boost-sky.html`'s note: no law on the sky is boost-invariant.
  R714 (5 Nov; Tom: "update the essays"): R713 in essays 1, 7, 13 and 17.
  R713 (5 Nov; Tom: "only if you agree", of a Grok paste): *Reads and Writes* §3 notes the uniform sky on the stereographic
  chart is (1/π)·dA/(1 + |z|²)², not the 2D Cauchy (that is the flat screen's cos³); no law on the sky is boost-invariant,
  boosts carry the uniform one within its family. Never call it "the unique Lorentz-invariant measure".
  R712 (5 Nov; Tom: "1,2"): `cauchy-map.html` (the look and the walker on one wall; stepping back; the second map); the
  explainer for essay 17 is draw's `explained.html?x=cauchymap`.
  R711 (5 Nov; Tom: "update the essays"): R710 in essays 3, 5 and 8; essay 13's "the heat equation" corrected to Laplace's.
  R710 (5 Nov; Tom: "update the reads and writes paper"): *Reads and Writes* §7 gains the lens's cos⁴ (three cosines the
  heat), the rate a turn consumes the world, and the Gaussian keeping every frequency (k² against |k|).
  R709 (5 Nov; Tom: "update the demos"): `pinhole.html`'s sky adds the dark corners (cos³α the map, cos⁴α a lens; hook
  `sky().falloff(deg)`); `demos.html`'s pinhole, plane-sphere and epicycles cards point to essay 17.
  R708 (5 Nov; Tom: "lets create a new essay to explore the cauchy map."): essay 17, `papers/essays/17-the-cauchy-map.md`,
  *The Cauchy map: heat given, paint met* (a photograph's dark corners; R700–R707 as one essay); card, README row,
  explainers' not-yet list; the smoke test counts seventeen essays.
  R707 (5 Nov; Tom: "address are a useful metaphore, so they can be used as needed to connect cauchy to computer
  science as needed."): **"address" may be used as a metaphor where it connects the Cauchy to computer science**; the heat
  stays the primary reading (R706), and no sweep removing the word is needed.
  R706 (5 Nov; Tom: "I doubt there is actually addresses, like computer science. its much more basic and fundemental.";
  then "Yes"): **the Cauchy is a heat map; addresses are discrete, counted, the writer's.** The reader has directions and
  their heat (cos²θ in the plane, cos³α in space, cos^(n+1) with n thumbs; the overlay's sech(ln(d/H)) in distance); K
  is a fineness, counted as K addresses only by a writer. "The heat is given; the paint is met." Say heat and paint for
  the reader, address only where a writer or a computer counts. *Reads and Writes*, the essays, their README and `essays.html` rewritten (essay 3 keeps its title). The demos' visible wording too (37 pages; not `read.html`, `index.html`, `labs.html`); hooks, params and ids keep "address".
  R705 (5 Nov; Gemini's comparison, Tom: "Yes"): "the projection is the dereference", corrected, in essay 16 §1 and
  `plans/rw-computing-note.md`, not the paper.
  R704 (5 Nov; Tom: "update the essays"): R700–R703 in essay 5 §6 and §10 and essay 4 §4, §11 and §13.
  R703 (5 Nov; Tom: "the cauchy does not have concept of the near and far fields. that seems to be a seperate overlay."):
  **the Cauchy has no near or far; near and far are an overlay H lays on the read** (the split and its sech heat), the
  Cauchy's own heat cos³ about the look. *Reads and Writes* §1, §6, §7. `read.html` not changed (Tom: "the demo has served
  its purpose … no more changes are needed"); it still draws both layers together.
  R702 (5 Nov; Tom: "seems like the cauchy creates a kind of heat map, hottest at the corner.", then "yes, and add it to the
  paper"): the read as a heat map, cos³α off the look (per unit of reading) times sech(ln(d/H)) (per ratio), hottest at
  the thing looked at; heat, not a shape. *Reads and Writes* §7; `read.html` painted by it (hook `heat`).
  R701 (5 Nov; Tom: "trying to give the cauchy a shape is problematic. its shape is simply the hemisphere itself, everything
  the reader sees."; then "reader seperates the near filed from the far field by looking around at objects … setting the
  object at the corner is best for parallax."): **the Cauchy's shape is the hemisphere, nothing smaller**; one thumb is a
  split on every direction, not a body (never call the near field a shape, body or dome); the split moves with what is
  looked at, a "should" justified by optimality (finest grain, parallax's corner). *Reads and Writes* §6, §7; `read.html`.
  R700 (5 Nov; Tom: "readers can see a hemisphere, with most fidelity where they are looking. this shape is inconsistent
  with that.", then "yes"): **the read is the hemisphere in front**, its addresses the 2D Cauchy centred on the look (half
  within 60°); the body a hemisphere one thumb about the eye, the tail the half-space past it; each pair's quarter turn
  (the wedge) a part of it. Corrects R696's wedge-only read and R699's dome over the wedge. *Reads and Writes* §6, §7;
  `read.html`.
  `observation-from-somewhere.md` (11 Oct 2026, Tom: "bring the key ideas from these papers together into a single paper
  for external review") is the one self-contained paper for outside reviewers. **A normal paper a human would read**
  (Tom, 11 Oct, SPN R202: "create a normal paper that a human would read"): abstract, introduction, setting, propositions
  with proofs, discussion, references. No standing marks, ruling numbers, file paths, quotations of rulings or revision
  history in it. **Tests only where they specifically help a core theme** (SPN R208: "we can add tests if they are
  specifically helpful to the core themes of the paper"; "dont just add tests just to add tests"): no failed tests (SPN
  R206, R207: "they are in other papers"), no checks of results that already have proofs; the record (rulings, standings, kills, sources) stays in the
  working papers and plans. **A geometry paper** (SPN
  R201; relaxed 28 Oct by R558, Tom: "Lets relax the know physics rule, they seem to want the physics.": its results stay
  geometry, it may draw on physics and data to show what the reading does, and claims no new physics): no physics (bridges, the inverse square, the near field, worlds, the matter fraction are in `physics.md`,
  `inverse-square.md` and SPN Part II). **Its main result** (SPN R200: "it is the primary result"): the Cauchy is the
  reader's addresses, not its payload (R47; SPN §4.3; its Theorem 6: the reach of whatever arrives cancels from every
  reading, order survives every change of payload, sums do not), introduced by the hand (fingers addresses, rings
  payload; SPN R205: the thumb is H and the mountain V, known V the unsituated view, unknown V mountain equals thumb).
  **The reader is explained in full** (SPN R203), its §3: the five situations, which division a reader can
  make, the number line laid twice, the three vantages and their seven-step chain, static and dynamic, what a reader holds
  and the reader as the pivot, the hand in full, and the one number a reader lacks; never fold these into a short table.
  §10 is a worked example (a mountain range). Before rewriting it, check the new text against the old for anything lost.
  It states no new results; where it differs from a working paper's latest dated entry, it is the one to fix.
  **OFS is the working document and the single source of truth for publication** (21 Oct, SPN R421; Tom: "ofs is our
  working document.    published documents will us this as single source of truth."): anything published (a shorter
  paper, a companion, a submission) is drawn from OFS and says nothing OFS does not; a change is made in OFS first and
  carried out to the published text, never the other way; where a published text differs from OFS, the published text
  is the one to fix.
  **It builds on Jaynes** (14 Oct, SPN R243; Tom: "It would be nice to find and lean on one paper that well cited that has
  overlap with our ideas, and we just build on that."; "ok, if we find another great paper to lean on, we can just add
  it to Jaynes."): his principle of transformation groups (1968, 1973) is the method, stated in §2 ("What we build on:
  the reader's ignorance as a group"), the introduction and the abstract; §11.1 is "The principle, after Jaynes".
  Further anchors are added beside Jaynes, not in place of him. Since R244 (Tom: "what has happend since then?"; "ok,
  proceed") §2 also says the reader's group commutes, so it has one invariant measure where the location-and-scale
  family's affine group has two (Jaynes's own eq. 49 group commutes; its measure coincides with the right-invariant one,
  which later work favours where the location or the scale is of interest; Ghosh 2011), cites Norton (2008: complete
  ignorance is not a probability) beside the pre-prior, and Liu and Adams (2019) beside the situated Bertrand.
  **The reader's sphere, after Gibson** (22 Oct, SPN R426–R428; Tom: "the reader is a sphere and the world paints it is a
  powerful metaphor cause that how it actually works."): OFS §3.7 after the hand's list: the reader's sphere round its
  standpoint, painted by what arrives, no distance on it, sending nothing; Gibson's ambient optic array the picture
  (Gibson 1972, an unpublished manuscript, quoted; 1979, the book, cited, its chapter 5 to check in a library copy); the
  geometry adds the measure before any paint; the writer's sphere round the whole, its radius an amount.
  **What the geometry gives free** (22 Oct, SPN R429, R430; Tom: "add the free vs engineered to ofs"): OFS §11.4, the
  structures one choice of H gives and the geometry as the baseline a design is read against (the depth buffer as the
  in-place lay with H at the near plane, log depth, the flat screen's cos³, tables that need a count, least squares as a
  mean of a law with none); an origin, not performance. The evidence and its table are in `mapping.md` §9½.
  Reviewed adversarially the same day (SPN R432; Tom: "1 and 2"): the list split into free outright (zoom, corner,
  scale-free readings, the Cauchy given a uniform sweep), free given a premise ((S), a fixed K) and the payload's
  (occlusion); the flat screen over-weights off-axis by sec³α (it was inverted); least squares only where the readings
  follow the turn's law; §3.7's sphere the address reader's, never held whole; §6 3.5° (not 3.6°); §7.8 uses χ.
  **One's own height as the base** (22 Oct, SPN R431, R433; Tom: "proceed"): OFS §9 after "A survey": Sedgwick's horizon
  ratio (2021, restating 1973 and 1986, which were not found open), the eye height the survey's base carried in the body,
  given a level plane and each object's contact; one eye height tall is the corner, V* = H. Notes in `plans/ofs-literature.md`.
  Review 24 (22 Oct, SPN R435; Tom: "1,2"), a whole-paper read after the day's additions (`plans/ofs-review-24.md`): the
  introduction's scope sentence now admits examples from physics and perception and §7.8's one restated case; §3.7's
  payload reader receives its amounts (ranging is writing, so §3.1's lidar is a delay until the speed is carried in);
  Theorem 6(e) the reciprocal-symmetric sweep's; Kato and McCullagh's published title is "Some properties of a Cauchy
  family on the sphere derived from the Möbius transformations", *Bernoulli* 26(4), 3224–3248.
  **One figure, three rulers** (21 Oct, SPN R422; Tom: "we have show that the same math applies to the reader and
  writer", after calendar's `geometry.html` dial): OFS §6 after Mercator's map. The circle, the unit hyperbola and the
  tangent at the apex lay one reading x three ways, the writer's line x, the turn θ = arctan x, the hyperbolic angle
  ζ = asinh x (Mercator's height, the reader's lay made smooth, within 1 − ln 2), x = tan θ = sinh ζ, θ = gd ζ; all carry
  the corner, only the turn makes it the median (uniform ζ on [0, Z]: sinh(Z/2)). Its table gives each ruler's room for the near
  and far fields (Tom: "it kind of captures the near field far, field split at the corner"): the turn 45° and 45°, ζ
  0.881 and unbounded at about ln 2 a doubling, x 1 and unbounded. §7.8's SR entry has one sentence
  (celerity x, rapidity ζ, speed sin θ). Checked in `runs/ofs/rulers.py`.
  **Since R247 (review 9, `plans/ofs-review-9.md`)** OFS keeps two groups apart: the reader's ignorance (turns of θ,
  rescalings of κ = V*/H, and the exchange of the unit relations, which acts on readings and drawings, not on κ) and the
  Möbius action on readings (turns and changes of the drawing, PSL(2,ℝ)), a fact about the family of drawings used only
  to measure distances. The drawing is c (V = cH, required c = 1), the estimate ĉ (ĉH, Proposition 13), the true size κ;
  never run them together. V = H comes from the exchange on the law of readings (Proposition 5(d)); κ touches no
  reading, so dκ/κ gives the estimate and only through amounts motivates (S), still a premise. Front claims are
  conditional (a chosen group; the sweep a rigid bar's turn). Since R245 §11.2 question 2 also works von Mises's water and wine, the case Jaynes left open: every
  fair answer puts P(x ≤ 1) = ½, and one law unchanged by one liquid's unit plus the exchange gives the levels, ln 6/ln 9.
  Since R246 §11.2 question 7 answers the marginalization paradox (Dawid, Stone and Zidek): under a scale nuisance's own
  dη/η, integrating it out agrees with reasoning from ratios, same prior, for every law; the reader's dκ/κ is that
  measure. §2's preference for the right-invariant measure is qualified to the location or the scale of interest (for
  μ/σ the paradox-free one is Jeffreys's dμ·dσ/σ²).
  Since 13 Oct (SPN R220, R221) it has the three-party wedge: Propositions 3(f) (the sphere only if V = V₂ = H) and 5(e)
  (the even wedge's readings the two-dimensional Cauchy, every pair at its corner, the near field a third, with its
  converse), "More parties" after it (SPN R225: n other parties, every pair at its corner, the near field in all
  readings 1/(n + 1)), and "A sphere in a cube" after Proposition 8 (any size; the extent must be known for amounts). §10's step 3
  (SPN R223) shows π/2 · 2/π = 1 on the thumb: the two vantages joined return only what the reader put in, H in H.
  Since R226, H names the thumb that starts the system (since R1633 the reader chooses no H: the point picked sets the thumb), not a measured size ((P1), §2, §8); V is the drawn
  whole and V* the true breadth throughout; "What the geometry needs: a shape and one H" follows Proposition 3. §8 has
  "What a larger H gives and takes" (R229: nΔ/H inside the corner, the lays parting past it, the best H the corner of
  what is read), then "A fixed count, aimed by H" (R408; Tom: "the readers K, their total address space to observe, is
  fixed but they can us cauchy to focus on any N, but only K at a time.  Always k, it's invarient, but he can zoom his
  near or far field by adjusting his H, not K."; R409: "K is users fixed capabiity to observe, and he splits it in two,
  but setting H.    So K is prior to H."): K the reader's whole count of addresses, prior to H, laid along distance at
  H·tan(kπ/2K), half inside H at every H, any N held at the same K (Proposition 12's kernel renamed τ so K is not used
  twice; a notation row for K), then "Two readers, one K" (R410; Tom: "the reader interacts with K,  the writer interacts
  with N."): the address reader's split the corner, H in none of its readings; the payload reader's the zoom; the in-place
  lay 2H long, far boundaries the near reflected about H; joined, a K × K polar grid whatever N; then (R411–R413) the Cauchy
  keeps K apart from N, all but about 2KH/π to the horizon, and "Other ways to squeeze the line": the three paths of §11.2
  q. 2 as K-squeezes (reach 0.64, 1, 0.5 of K·H), all fair, only the circle's unchanged by a new zero or a sum (the line
  and the square 0.044 and 0.047 off at 30°; summed many times both tend to a Cauchy), checked in `runs/ofs/squeeze.py`.
  Review 23 (ChatGPT's stress test of version 38, `plans/ofs-review-23.md`; SPN R414): scoping edits (the page reading
  in 5(d)'s proof; the uniform turn selected for the stated ignorance; median, missing mean and exact Cauchy kept apart,
  the mean's absence the tail's, the address reading its interpretation; 6(a) formal with V*/H beside it; parallax
  scoped), and from `runs/ofs/wedge_audit.py` (115 checks pass) m for unit relations in 3(d), "More parties" citing 3(d)–(f),
  1/(n + 1) from the exchange keeping the area; then (R415–R418) "Why uniformly by area" after 5(e)'s proof (the uniform
  area from treating every turn alike, a premise, Haar's uniqueness doing the rest) and §11.2's opening table "What
  depends on what" (each result with its condition: any weighting, reciprocal symmetry, a weight above zero at the
  horizon, every permutation, the uniform turn), checked in `runs/ofs/depends.py` and `runs/ofs/mobius.py`; and §9, after Proposition 14, H of 0 and H of ∞ as its corner-free rulers (R228). §9's "What a unit
  is, and why a reader needs one" (R230; Tom: "A unit is needed, it injects physics into the relation"; "A unit is
  pre-measured relation. It says something like 5 ounces/ 1 foot"): a unit is a relation measured beforehand; within
  one reader its value is a zoom, needed because addresses are finite, where the world's scale first reaches the
  reader (in the laying, not the readings); between readers an agreement. The introduction says the same. Then §9's
  "Two ways to represent a thing" (R231; Tom: "if its unitless, than its geometric"; "something can be represented in
  terms of something else, that is unitless. or you can represent something in terms of an agreed upon unit"): in
  terms of something else in view, unitless and geometric; in terms of a unit agreed beforehand, where physics enters;
  unitless values fixed by the geometry, or read from the world (geometric in kind, found, not derived). §9
  opens with "Geometry first, then values" (R227): physics assigns the placeholders' values as multipliers on the
  amounts, never redrawing a whole, and the geometry is agnostic to that step.
  Its first external evaluation is in `plans/ofs-review-1.md` (V = H as representation; the Euclidean norm, the premise
  (S) and even turns named as the assumptions the circle, the logarithm and the Cauchy rest on). The fourth, an
  adversarial read, is in `plans/ofs-review-4.md`, with six edits taken (SPN R213): the paper's front now claims what its
  back proves (the address reading conditional on the even sweep being the reader's own; "a reason for" the missing mean,
  not "explains"; (S) scale invariance of the lay's increments, assumed; the vantages' assignment a reading; Propositions
  9–12 classical). Keep its verbs to what is proved. The fifth (Gemini, on the foundational axioms) is in
  `plans/ofs-review-5.md` with a response: the main result's core holds for every exchange-symmetric path and weight
  (the median at the corner; no mean too where the weight does not vanish at the horizon) (circle, square and line alike; only the Cauchy's exact shape needs the circle and
  the even turn); the claim to make is necessity relative to a stated ignorance (§11.1). Edits A–F made (SPN R217):
  Theorem 6(e) (the median needs only fairness, the missing mean also a weight that reaches the horizon), the norm entering only through the measure on
  directions, conditional necessity in §11.1, a disturbing reading out of scope, preferred scales setting where the lay
  stops; the SI's constants in `physics.md`. Its second part ("more reader situations with yet more geometries") is
  answered there too: each proposed situation lands in the payload, the amounts or a power of the reading; edit G made
  (four more entries in §3.1's "Cases that look like a sixth"). A comment from Grok (an empirical defense from ordinary
  perception and instruments) is recorded there and not taken: real instruments use several weights. The sixth (ChatGPT,
  13 Oct, "one sweep, two readers") is in `plans/ofs-review-6.md` with responses (SPN R224): its bounded reader a change
  of units unless the shadow is named, its corner the horizon, its question open question 2, answered by three paths;
  it caught the dropped horizon condition. Made: the three-path table in OFS §11.2, question 2 (circle, line, square
  agreeing at home, the corner and the horizon, parting between; none with a mean; sin² 2θ, fair but vanishing at the
  horizon, with the mean 4/π), checked exactly in `runs/ofs/paths.py` (Q1–Q5; run 1's Q3 killed by my set-up, run 2 not),
  and `paths.html`. Its message 5 (five parties drawn at H, read as assuming their payloads equal) is answered by Tom's
  "from the geometry's perspective, its job is done, what ever the true breadth makes no difference" (SPN R225): the
  drawing is required and finishes the geometry; the true breadths enter only the amounts; the payload is what arrives.
  Made: WDG run 2 and OFS's "More parties" after Proposition 5(e). Message 6 (placeholders, not physical breadths;
  Tom: "so why even include breadth"), then Tom's "Even H is not a real breadth" (SPN R226): the geometry a shape and
  one H; the corner is v = h in any drawing, equal lengths make it 45° and the even sweep's median; no reading gives V*/H.
  The seventh (Grok, 13 Oct, an overall assessment: "ready for external scrutiny after the local clarifications") is in
  `plans/ofs-review-7.md` with a response (SPN R232): two of its five points already in the paper, the lighthouse
  contrast named in the abstract (edit A), serial marked as the look's in §7.1 (edit B), condensing declined (R203).
  **The arc is the head's turn, not the walk** (13 Oct, SPN R233; Tom: "this is a source of much confusion. the arc is
  drawn by the rotation of the head, not the walk. the outside reader turns his head the farthest … the inside reader
  turns his head the least. the unsituated reader does not turn his head at all"): the position crosses the line once;
  the outer's facing turns a half turn (facing = 2θ, on the line as diameter), the inner's bar a quarter turn (on it as
  radius), the unsituated none; the same arc π/2, read π/2 and 2/π; their product returns the line, not their difference
  (π/2 − 2/π = 0.934). In OFS §3.4 (a column for the turn), §4 and §10 step 3, SPN's head and §1. A note from another
  session that subtracted them is in `plans/facings-note.md` with corrections. **The unsituated view is the chord, the
  situated view is the arc; the chord is prior to the circle** (14 Oct, SPN R234): the chord needs only the two parties
  and their sum (h + v = 1, the sum norm), no turn; the arc adds a facing turned through and the Euclidean length; the
  circle is that arc over every facing, held whole by the completed view but drawn on the chord, after it. In OFS's
  abstract, introduction, §3.2 (a row dividing by the sum), §3.4, §5 and §7.5; SPN's head, §1, Proposition 1.2 (7).
  **The arc is where the two facings' rays cross** (14 Oct, SPN R235; Tom: "the arc is the intersection of the rays that
  are swept over the two facings from horizontal to vertical"; "lean on whatever classical theory best describes this
  situation"): on the chord, a ray from one end reading v/h and from the other h/v cross on the semicircle (Thales), at
  distances h and v; facing twice the ray's angle (inscribed angle); the flip a projective pairing of the two pencils,
  so a conic (Steiner 1832), round only at V = H. OFS §4 "The arc from the chord", with Euclid and Steiner cited.
  **One unsituated view; V₂ is the azimuth** (14 Oct, SPN R236, R237; Tom: "the unsituated view is h+v+?=1. the
  situated views are everything else that builds from horizontal, vertical and ?. Not just inside and outside"; "there
  is another sweep V2"; "Use the correct terms for V2 … lean on classical theory to explain V2"): the sum cut is the one
  drawing needing no standpoint; every other is situated, the two hemispheres two of many ("three vantages" kept as the
  named cases). The hand's two sweeps are horizon coordinates: altitude (H to V, v/√(h² + v₂²) = tan a) and azimuth
  (V₂, round the horizontal from h, v₂/h = tan ψ; z until 16 Oct), each with its corner at 45°; the even octant is even in azimuth and
  in height (Archimedes' hat-box, Lambert's equal-area map). OFS §2 (two paragraphs), introduction, §3.4, §3.7, after
  Proposition 5(e), notation, references (Archimedes, Lambert, Smart). **The truth is the sum; the reader's drawing is
  its centre** (14 Oct, SPN R238; Tom: "so the truth is h+v+v2=1; user sets h zoom and assigns v and v2 to be equal to it,
  and the entire geometry is revealed"; "yes, that is what the math says"): the true breadths as shares are a point of
  h + v + v₂ = 1, scale-free; H sets the zoom; V = V₂ = H is the triangle's centre (⅓, ⅓, ⅓), the triple corner, from
  which the geometry follows; the truth lies off it by V*/H and V₂*/H. OFS §2 and the introduction. **The situations with
  V₂** (14 Oct, SPN R239; SIT): OFS §3.1 renamed "The situations", the relations first, the five for one party, then
  "Two other parties" (one entry per party; both known, half-situated, (3, 3), (4, 4), (3, 4), (4, 3), each in prose);
  the three-party reader where the parties' rays meet square (only home and its mirror); §3.4 "With three unit
  relations" (a hemisphere reads 2 at once, ½ one direction at a time).
  **The lighthouse and Mercator's map require V = H** (15 Oct, SPN R258; Tom: "all we need for this paper is to complete
  the well known metaphors of the mercator and lighthouses. If we can show that V must equal H in those to situations,
  that's enough for this paper."): Proposition 5(f), (g) after "Working back from the Cauchy" in §7.1, with proofs.
  The lighthouse: (x − α)/β = tan θ, the path cancelling from the two legs, the shore drawn at c times the sea putting
  the half-way flash at arctan c, the corner and the flip only at c = 1, any H a similar figure. Mercator's map: a
  cylindrical chart's c = f′(φ)·cos φ, bearings drawn at tan ψ′ = tan ψ/c, true everywhere only at c = 1 (Mercator),
  Tissot's indicatrix the bar in two units, areas sec²φ a zoom, equal area forcing c = cos²φ (Euler, Gauss); a table of
  four charts in v and h. Numbers checked in `runs/ofs/charts.py`. The abstract, introduction, §6 and §7.8 point to them.
  That is the scope Tom set for OFS on this line: the 2/π catalogue and the sweep over a horizon stay in the plans.
  The tenth evaluation (ChatGPT, 15 Oct, of the 14 Oct draft: "8/10 as a working paper") is in `plans/ofs-review-10.md`
  with a response; edits A–H made (SPN R259): V = H "required for the sweep to be a turn" (abstract, introduction);
  Theorem 6 opens with its premises; "universal" addresses scoped to shapes laid evenly by direction; the sum is where
  the truth *would* lie, found only with the breadths (amounts), never by normalizing; (S) named as assumed in the
  abstract; **Theorem 6(c) fixed** (it was false for unrestricted f: Hamel-basis additive maps commute with every
  finite mean; now stated for strictly increasing f); the view from nowhere a representation, not a view anyone takes.
  Condensing again declined (R203).
  **Two choices, and a number that is not one** (15 Oct, SPN R260; Tom: "two degrees of freedom here, choose and H and
  than choosing to assign V to it."): OFS §5 after "What V = H means": H free (a zoom); c (V = cH) not free, c = 1 the
  only value giving the rigid turn (3(e)), the Cauchy at the corner (5(d)), the lighthouse's corner (5(f)), true
  bearings (5(g)); V*/H not a choice (Propositions 8, 13). A zoom changes both directions alike, a stretch one.
  **V = H shown for the construction, not claimed for readers** (15 Oct, SPN R261; Tom: "parallex assumes v=h and it
  works great. that is solid proof that at least the math works, not that readers actually do that. … a bridge to far
  for a single paper."): OFS §11.2 question 6 "Answered for the construction, open for readers" (triangulation and
  Mercator's chart show the mathematics holds; whether an eye, a brain or an instrument draws V = H is empirical, not
  taken up). Keep OFS from claiming that readers do it.
  **Should, not does** (15 Oct, SPN R262; Tom: "but they should  If the don't.  it offers many mathmatically
  interesting capabilities."): OFS claims that a reader should draw V = H (normative, as Jaynes's principle is), since
  only that drawing gives the turn (3(e)), the readings laid before anything arrives with the corner at their median
  and the near field a half (5(d)), every pair's corner (5(e)), the angles kept (5(f), (g)); the introduction and
  §11.2 question 6 say so. Whether readers do stays open.
  **Proposition 3(g): a uniform sweep that returns draws V = H in its own measure** (15 Oct, SPN R263; Tom: "yes", to
  Claude's answer to a ChatGPT follow-up, "Smoothness alone does not automatically establish uniqueness"): smoothness
  does not (an ellipse is smooth); a sweep uniform (one linear map per step) that returns after a full turn, all of v
  a quarter on, preserves an inner product unique up to a factor, in which V = H and (h, v) = (cos ωt, sin ωt). The
  rigid bar is derived; the factor is H; what stays assumed is uniform and linear. `runs/ofs/periodic.py` checks it.
  Pointers in "Two choices", "The Euclidean choice", §11.2 question 2. The follow-up is in `plans/ofs-review-10.md`.
  **Neither choice can be declined** (15 Oct, SPN R264; Tom: "Not choosing a value is not an option either."): OFS §5's
  "Two choices" closes with it: no breadth for the other, no relation (3(a)); an H favouring no value is H at 0 or ∞, a
  corner-free ruler (Proposition 14) that loses what is read (§9); with nothing known the estimate is H (13(c)).
  **Situations 3 and 4 are vantages, their mechanism open** (15 Oct, SPN R266; Tom: "the exact mechanism has not been
  pinned down for either."): 3 the outer hemisphere, 4 the inner; OFS follows parallel and serial as a proposal, says
  so in §3.1 ("Vantage, not mechanism"), the rule's third question, §3.5 and §11.2 question 8, and never as the
  definition. **The payload is a wave of some kind** (15 Oct, SPN R267; Tom: "the payload is a wave of some kind, not
  the actual object(s) creating that payload wave."): OFS §2 says so; the reader reads the wave, not its sources.
  **No "parallel" or "serial" in OFS** (15 Oct, SPN R268; Tom: "yes, remove serial parallel."): OFS names situations 3
  and 4 the outer reader and the inner reader; where a result rests on holding, it states the condition. SPN keeps its
  words (and its name).
  **Exterior and interior** (15 Oct, SPN R269; Tom: "adopt math formal names for inner and outer, no need to invent new
  names."): OFS's situation 3 is the exterior reader (an exterior point, the arc's convex side, the exterior reading
  π/2), 4 the interior reader (an interior point, the concave side, the interior reading 2/π).
  **Exterior wave-like, interior particle-like** (15 Oct, SPN R270; Tom: "exterior - wave like, interior - particle
  liike"): a reading, in SPN only (physics, not OFS). Tested for consistency by WVP (`plans/wvp-plan.md` + `runs/wvp/`):
  the interior's counted arrivals build the exterior's pattern at √N, find the corner with spread (π/2)/√N, never
  settle a mean (it climbs (2/π)·ln 10 a decade; P3 killed by my tolerance, P3′ not). Real data (15 Oct, SPN R278;
  Tom: "yes"), runs 3–4 (`runs/wvp/wvp3.py`, `runs/wvp/wvp4.py`) on Aspden, Padgett and Spalding's single-photon double-slit
  frames (Enlighten doi:10.5525/gla.researchdata.281, CC BY 4.0, sha256 in the plan, not committed; the frames are
  cumulative, a photon a cluster of pixels, the fringes along rows): run 3 killed by my set-up; run 4 not killed: period
  fλ/d, independent arrivals at √N, the phase's spread as the pattern sets, the slits at their corner (2hv 0.997, 1.000)
  and the contrast (0.69, 0.56) under it. Classical; consistent with the reading, no further test of it. The bound is
  the duality relation V² + P² ≤ 1 (Greenberger–Yasin, Englert): V = 2hv = sin 2θ, P = |cos 2θ| (SPN R279; in
  `physics.md`'s dictionary and `runs/thl/waves.py`); no open counts with unequal shares found (the neutron foils of
  Summhammer, Rauch and Tuppinger 1987 are the best case, paywalled). DUO (`plans/duo-plan.md` + `runs/duo/`; SPN R280,
  R281): the sech form is in print (Bramon et al. 2004; Krause et al. 2014); run 1 read the 1987 figure from Rauch's
  2013 slides by hand (readings first): foils on √a for a ≥ 0.05, the chopper on a, 0.447 against 0.243 at a ≈ 0.24
  (D2, D3 not killed); D1 killed by the thinnest Gd foils (uneven thickness, by the paper's account). OFS §11.3
  cites the duality relation as related work (SPN R282; Tom: "yes, cite it"): visibility at most 2hv, predictability
  |h² − v²|, sech and tanh of the amplitudes' log-ratio (Greenberger and Yasin 1988; Englert 1996; Bramon et al. 2004).
  **Exterior: the payload's mean (Gaussian); interior: the addresses' median (Cauchy)** (15 Oct, SPN R271; Tom: "outside
  is gaussian, it is the mean, it measures the actual physical payoad … inside is cauchy, it is median, is the address and
  sweep of the gaussian center of gravity."): a reading; OFS §7.1 ("the exterior reader's bell") and §7.6 read
  otherwise. **Two sweeps, two results** (15 Oct, SPN R272; Tom: "remove the outside the apple, inside the apple metaphore
  … its two sweeps … the outside sweep gets the payloads, the inside sweep gets the addresses to the payloads."): OFS §3.1
  "Two sweeps, two results", the rule, the five, the introduction, the hand, §3.4, §7.1 "The addresses' bell", §7.6; no
  apple in OFS.
  **The address points at the payload; central and inscribed** (15 Oct, SPN R273; Tom: "can we confirm that the address
  we calculate on the inside points directly to the payload on the outside?"; "this is a major insight, lets explain it
  fully"): OFS §4 "The address points at the payload": A's ray at θ (the inscribed sweep, the address) and the radius
  at 2θ (the central sweep, the payload) end at one point (Euclid III.20), B's projection on the address (III.31),
  only at V = H. R269's exterior/interior replaced by the formal central/inscribed throughout OFS.
  **The density in full** (15 Oct, SPN R274; Tom: "the cauchy equation is missing the density parameter"; "the
  parameter is 0 to 1, 1 is the default"): ρ, the share of addresses met by a payload, ρ·2/(π(1 + (v/h)²)); ρ = 1
  simplified away; a constant ρ normalises out. OFS after Proposition 5(d). It is R80's g (archived *Reader Geometry*:
  "at density = 0 unit circle … at density = 1 full shape"); OFS keeps ρ since its g is the sweep's progress (R275).
  **When the density varies** (R275): arrivals ρ(θ)·2/(π(1 + s²)), the inscribed sweep's Cauchy times what the central
  sweep finds; their median the payload's median direction, at the corner only if ρ weighs alike on both sides.
  **ρ removed from OFS** (17 Oct, SPN R347; Tom: "remove ρ, its not our concern in this paper."): the density, its
  variation with direction, RHO's join and the perturbation's strength are the payload's, the world's; OFS now writes a
  shape as r = exp(f(θ)) (ln r = a₀ + f(θ)), with no ρ and no notation entry. The two entries above and RHO describe
  text before R347; the record stays in SPN and the plans.
  **Why the payload is Gaussian** (16 Oct, SPN R276; ChatGPT review 11, `plans/ofs-review-11.md`; Tom: "yes"): turns
  plus independent components give the isotropic normal (Herschel–Maxwell), its ratio the Cauchy, its size independent
  of direction; unequal spreads are c; OFS §7.1. Checked in HMX (`plans/hmx-plan.md` + `runs/hmx/`; P1 killed by my set-up).
  Narrowed by review 12 (SPN R277, `plans/ofs-review-12.md`): the normal is a model under two premises (a turn-invariant
  law, which the reader's ignorance selects as a representation, and independent components), not a consequence of the
  sweep; the Cauchy addresses are the sweep's own, whatever the payload; the central limit theorem kept to sums.
  PAM (`plans/pam-plan.md` + `runs/pam/`, 15 Oct, SPN R283; Tom: "4"): exact and seeded; the addresses' median at the corner
  for every exchange-symmetric weight (to 10⁻³²), moved toward a lopsided weight's heavier side; their mean only for a
  weight vanishing at the horizon, else a climb of (2/π)(ρ(π/2)/ρ̄)·ln 10 a decade; a payload of independent uniform
  parts normal at Edgeworth's 1/K (A4 killed by my guessed bound, A4′ from the series not).
  **Why exactly two sweeps** (16 Oct, SPN R284; Tom: "the inside and outside are just two different type of sweeps, but
  why,structurally."; "yes, a detailed explanation without physics is needed. people have been very confused about
  this."): OFS §4 "Why there are two sweeps, and only two" and "What each sweep reads": equal turns give equal arcs only
  from the centre (rate 1) or a point of the circle (rate 2); elsewhere 2t/(t + t′); the party's sweep is the
  stereographic chart (ratios, unbounded, median), the pair's middle reads its square ½(h + iv)² (bounded, means); only
  on the circle. TWS (`plans/tws-plan.md` + `runs/tws/`): exact; T3 killed by my set-up (atan2's cut), T3′ not.
  Why classical work did not draw the split (16 Oct, SPN R285; Tom: "that discussion is painful, its probably best done
  in a follow up document."): kept out of OFS; seeded in `plans/classical-split-note.md` (five reasons, a reading), the
  claim kept narrow (the pieces in print, the split at the standpoint not found).
  The qubit is the two sweeps (16 Oct, SPN R286; Tom: "does this help quantum … is this why?", "yes"): QBT
  (`plans/qbt-plan.md` + `runs/qbt/`, exact, nothing killed): the state a direction at θ, its Bloch point at 2θ (the square),
  Born's rule the foot, orthogonal states antipodal, the double cover, ζ = ψ₁/ψ₀ the stereographic chart, a pure state on
  the sphere and a mixture inside; textbook, the reading ours; not entanglement, Bell or measurement. In `physics.md`.
  What the situated framing offers quantum (16 Oct, SPN R290; Tom: "i wonder if the situated observer framing offers any
  new ideas for quantum?", "yes, proceed"): QSO (`plans/qso-plan.md` + `runs/qso/`, exact; F4 killed by my set-up, F4′ by my
  arithmetic, F4″ not): a missing frame (the twirl, Jaynes's group) loses amounts (the Bloch vector, the visibility) and
  keeps readings (the overlap, the predictability); a weak value on the equator is the stereographic address, even in
  height, superweak 1 − 1/√2 past the corner, the foot giving back ⟨σz⟩; two Gaussians' overlap sech(ln k), the
  reference width a zoom. Known physics, the reading ours; nothing on entanglement, Bell or measurement. In `physics.md`.
  A shape is a perturbation of the circle (16 Oct, SPN R291; Tom: "density is the pertibation of a unit circle"; "How
  could you do that with any other shape?"): SHG (`plans/shg-plan.md` + `runs/shg/`, exact, nothing killed): r = exp(ρ·f(θ)),
  radial maps a group fixing every direction, the readings by direction the Cauchy at every ρ, along the outline moving
  with ρ; only circles read evenly along their outline (r² + r′² = c²: centred on the reader or through it, the central
  and inscribed sweeps). In OFS §7.4 after "Why the circle and the Cauchy go together".
  Run 2 (SPN R292; Tom: "user starts with a unit circle and the sweeps by changing the density parameters despite not
  knowing V"): in ln r = a₀ + ρ·f(θ) the unknown size is a₀ = ln(V*/H) alone (no ratio reads it; dκ/κ = da₀); the
  modes n ≥ 1, the shape, read exactly from ratios of radii (which the payload or other standpoints must supply);
  modes in order of n are level of detail.
  Reading and writing (16 Oct, SPN R293, R294; Tom: "reader just needs ratios, breadth are just needed by writers";
  "Writing is situation 1 and 2, reading is situation 3 and 4"): every reading a ratio (Proposition 8(a), Theorem 6(a),
  R292); to write is to state in amounts, the whole with V known (situations 1, 2); to read is to sweep with V unknown
  (3, 4); a reader that also writes needs actual breadths (without V* only ĉH; the shared unit for another reader); the
  drawing taken for a measurement is reading mistaken for writing. R293's "laying with H is writing" withdrawn (H is
  always held). OFS §9 "Reading and writing", after "Two ways to represent a thing".
  An observer is both (SPN R295; Tom: "Readers need ratios v,h.  writers need V,H"): the case convention is the split;
  the bridge v·V* is the act of writing (v·V, the drawing's amount, writes nothing new; R302); H's value matters only where readings meet amounts (the zoom).
  Writers are unsituated, readers situated (SPN R296; Tom: "writers are the gods eye view … Writers are unsituated.
  Readers are situated."): a breadth needs the whole, both hemispheres, which no standpoint gives; an observer writes by
  carrying in what it did not read; the view from nowhere is where writing is done, not where anyone stands.
  Reading is free, writing needs movement and interaction (SPN R297): every ratio the geometry's (8(a)); every breadth
  an amount from outside (8(b)): movement (H walked as a baseline gives V*/H, OFS §10 step 6) or interaction (a shared
  unit, a known kind, a constant measured beforehand).
  RWT (SPN R298; `plans/rwt-plan.md` + `runs/rwt/`, exact, nothing killed) counts the steps by the Jacobian's nullity: one
  standpoint writes nothing; one known move writes in the reader's own thumb (R1633); one exchanged number for another reader; one
  agreed notch for a public unit.
  Situation 1 is common to readers and writers (SPN R299): the circle V = H is the reader's drawing and the writer's
  equation, one circle held two ways; situation 2 writing alone, 3 and 4 reading alone; taking the reader's circle for
  the writer's is OFS §7.1's confusion.
  Vocabulary pass (16 Oct, Tom: "Do a cleanup read of ofs, to make shur the vocabuary is now consistent"): situations 3
  and 4 named by their sweeps everywhere (the mechanism, at once or one at a time, marked "on the proposal"); V* for the
  true breadth in §10; the reader's unit circle (centred at home) told apart from the circle on the chord (through home);
  ρ kept for the density and the perturbation only (a polar radius and the inversion radius renamed q); "The amounts'
  error" for "The calibration error"; ρ and reading/writing added to the notation. Left as they are: the letters a, b, c
  and s each with more than one use, and the long table lines.
  Notation pass (16 Oct, Tom: "keep the standard math notation, change any notation that we have created that
  conflicts"): standard kept (Cauchy m + iγ; Mercator's latitude φ, longitude λ, bearing ψ; Smart's altitude a; Jaynes's
  μ, σ, a, b; Luce's ruler L(x); Legendre P_l and γ_i); ours renamed: azimuth z → ψ (the bearing's letter; z is the
  zenith distance), 5(e)'s readings (a, b) → (s, s₂) and "More parties" a → s, c_n → Z_n, §3.8's b → κ, the lay r(x) →
  L(x), level index k → j, the facing φ → 2α or 2θ, the drawing's direction φ → θ′, the perturbation's radial map
  e^{g(θ)} → λ(θ) and its circles c → q, §11.2's share b → g, the bell's axis x → ξ, §8's amounts x → d, Prop 12's
  centroid c → x̄ (share β → w, separation s → Δ), 3(g)'s g(t), P, B → Φ(t), U, G, Tissot's ε → δ, q₀ → f₀, limits M → s,
  the walk's s₁, s₂ → s, s′, the error e(κ, ĉ) → "the loss", the polar angle in 5(e) → χ, readings A, B → 1, 2.
  Review 14 (ChatGPT, 16 Oct, of the 16 Oct draft, `plans/ofs-review-14.md`; SPN R300): three corrections made (reading
  and writing modes, not kinds of observer; "only a circle can be the base", scoped to one pivot, centred for the central
  sweep, through it for the inscribed; writing an operation whose product is the completed representation); the
  Cauchy's conditions already stated.
  Review 15 (ChatGPT, 16 Oct, `plans/ofs-review-15.md`; SPN R302): reading the situated operation, writing producing the
  completed, unsituated representation; v·V (the drawing's amount, = v·H) kept apart from v·V* (the act of writing).
  Standard vocabulary (16 Oct, SPN R304, R305; Tom: "look for opportunites to reduce our vocabulary with standard
  vocabularly. inside and outside are not good metaphores"; "apply the clean swaps"): two kinds of situated reader,
  readers of the payload (central) and of the ratios (inscribed), a writer needing both and losing its situation (§9);
  OFS now says the reciprocal (not the flip), reciprocal-symmetric (not fair), the hyperbolic secant density (not the
  bell), uniform (not even), the projection (not the shadow), the Thales circle, the ℓ₂/ℓ∞/ℓ₁ cuts and the simplex, the
  corner / end of the range / horizon, "Designating and sizing"; no inside/outside, hemisphere turned away/toward.
  The inscribed reading is the ratio itself (16 Oct, SPN R306; Tom: "the inscribed reader only ever knows the ratio,
  inscribed reading is the ratio itself, the reader does not have divide them"): a direction, [h : v] in homogeneous
  coordinates; the projection divides, not the reader; breadths only in a writer's account; an unbounded breadth reads
  as the horizon. OFS §9 after "Reading and writing", citing Möbius 1827.
  The central reading is an amount (16 Oct, SPN R307; Tom: "the central reader just receives breadths, no ratios."):
  from the centre the directions are given (rate 1); what arrives is the radius, an amount (polar coordinates: inscribed
  the angle, central the radius); amounts add (the mean); all in one unit no reading fixes (a₀), so the shape in amounts,
  not its size; a writer needs addresses, amounts and the unit. OFS §9 after R306's paragraph.
  Review 16 (Grok, 16 Oct, `plans/ofs-review-16.md`; SPN R308): the sech density is the inscribed reader's (its
  addresses on the level axis, ½·sech ξ = hv); the abstract, the situations table, §3.1 and question 8 re-paired
  (they had it with situation 3); in the central sweep the same function is a coordinate, the payload point's height
  2hv = sech ξ (foot ½(1 − tanh ξ)), the density half of it, in OFS §4. Its identity claim mistaken (in §4 since R289).
  Holding is a second axis (16 Oct, SPN R309; Tom: "ok", "yes"): OFS no longer follows the mechanism proposal (3 at
  once, 4 one at a time). Situations 3 and 4 are set by what is received, amounts along given directions or directions
  alone; either may be held at once or in order (§3.5 static/dynamic). A camera is inscribed (held at once), a lidar or
  sonar central, a total station mixed. §3.6: the projection divides, not the reader.
  V = H is V = H = 1 (16 Oct, SPN R310; Tom: "right V = H = 1"): H a zoom, so the drawing's unit; the unit circle; the
  amounts then equal the unit relations in number only (the corner v = h = 1 on the capped square); the zoom moves from
  the drawing to the laying, which world amount is the 1 (s = d/H). OFS §5.
  The third relation in today's paragraphs (16 Oct, SPN R311): c and c₂ both 1; V = V₂ = H = 1 the unit sphere, the
  triple corner h = v = v₂ = 1; the inscribed direction [h : v : v₂]; the central reader's two fixed angles; writing one
  amount, not one per party.
  The Cauchy wedge (16 Oct, SPN R312; Tom: "the wedge is just the 3d version of the sweep."): Proposition 5(e)'s law
  named, the sweep in three dimensions (uniform over the octant's area); the gnomonic projection a pinhole's flat screen,
  density (2/π)·cos³α (the geometric part of the cos⁴ falloff), the sweep's (2/π)·cos²θ, one more cosine per party.
  Our words and the standard ones (16 Oct, SPN R313; Tom: "ok"): OFS §2 names each coinage once (home the standpoint;
  zero the reading v/h = 0; the wedge the positive orthant; the triple corner [1 : 1 : 1]; the bar the unit vector of
  V = H; the corner the reciprocal's fixed point; a level a dyadic interval; a lay a scale, Luce's ruler; g the uniform
  turn's distribution function; the capped reading the ℓ∞ cut). Splits: facing only the direction faced (it turns),
  a sign-region a quadrant/orthant/octant, the divisor a denominator; home only the standpoint, v/h = 0 zero; "the
  share of a reading" the capped reading; ε the resolution, not a step. Keep these senses apart in OFS.
  Writers made intuitive (16 Oct, SPN R314; Tom: "yes"): OFS §9 "A survey: many readings, one amount" (Snellius 1617;
  Roy's Hounslow Heath base, 1784, Roy 1785: thousands of angles read, one base walked writes every side; a second
  base checks, adds no scale) and "The test: scale the world" (a reading unchanged by k, a writing changed by k; the
  payload reader's radii move but in no received unit). The perception cases (tilt-shift, forced perspective, the
  Ames room, "banana for scale") are in SPN R314 only.
  The towers as reading and writing (16 Oct, SPN R315; Tom: "both are interesting related ideas we have explored"):
  OFS §9 "Growth, the test's other form" (the calendar tower: a place divided by the list's length moves as the list
  grows, a fixed-slot address, the radix agreed beforehand, does not; the timestamp) and "Units within units" (the
  tower of grouped holds; the ISO thread, its profile against the pitch, ISO 68-1, the pitch against the diameter, ISO
  261). Since R316 (Tom: "the tower of holds shows that sophisticated use of ratios is possible."): the factor between
  levels is a ratio read one level up, not an amount; n lengths give n − 1 ratios however grouped; a whole hierarchy
  of units is held in ratios alone, and writing still costs one amount at the top. Then "A worked example of the tower" (R320; Tom: "we could
  show the tower with a simple synthetic worked example"): a building, two rooms, two things each; six readings for seven
  lengths; a₁/b₁ = 27/16 by two quotients; one amount writes all; a misread link moves its room by one factor (9/10).
  Exact in `runs/ofs/tower.py`. Then "Closing a loop, and what is left to the reader" (17 Oct, R321; Tom: "my intuition is
  that reader doesn't have to do much, the heavy lifing is done simply by geometry and being situated."): a tree of
  readings cannot find its own error, a second route can (closure error 10/9); the reader computes nothing (the
  projection divides, composition and closure are the geometry's); it contributes three acts of position: picking the point that sets the thumb
  (H its writer's name, R1633; and V = H), holding, and taking standpoints. Then (R322; Tom: "the objects in the rooms relative positions are given by
  the inscribed sweep and the pertubations these objects by the central scan"; "if the reader wants to move the
  furniture or hang a picture on the wall he switches to be a writer and must move and engage with the rooms geometry
  physically") "Inside a room: the two sweeps" (layout from the inscribed, shapes from the central, sizes from holding
  at one distance, one corner per hold) and "To move the furniture is to write". Then "Far off, parallax in place of
  the central sweep" (R325): seen from a thing's centre a walk turns through its parallax angle, about B/d; the shape needs
  a good share of the turn, the place only an angle above ε (Proposition 11(b)), past d ≈ B/ε a line (11(a)); near shape
  and place, farther place without shape, farthest direction alone (the angle named in words: γ is the Cauchy scale).
  It closes on robotics (R326; Tom: "How does robotic work", "Yes"): a moving camera's scene up to one scale, a feature
  without parallax "a perfect bearing reference for estimating rotation" and none for translation, kept as a direction
  with inverse depth possibly zero (Civera, Davison and Montiel 2008, read in full); bundle adjustment (Triggs et al.
  2000). The camera inscribed, lidar central through c, odometry the counted step, loop closure "Closing a loop": SPN R326.
  Then "Sweeping from zero" in §2 (R327; Tom: "so cauchy could be created just by turning your head …", "i don't see
  how you could sweep non-unformly", "arctan just implies you can go to a specific spot on the curve, you can not, you
  can only sweep from home.", "once you stop your sweep, that is you new home."): a turn measured by itself is uniform
  (uneven only against a clock, a flat ruler or the payload); g is the share of the sweep from zero already passed, the
  arctangent the writer's formula for it; the corner met, not computed; the stop the next zero, readings composing by
  tangent addition. Proposition 3(g)'s remaining premise is linearity (one motion repeated), not uniformity.
  Writers and readers by vantage (R328; Tom: "there are writers and readers.   writers and readers are distinguished by
  their vantage.   the writers vantage is dual hemsipherical the readers vantage is  hemispherical.   readers are broken
  up into two types, the address reader and the payload reader."; "everyone uses situation 1, it is the baseline for all
  vantages."): the three vantages are the writer (dual-hemispherical, situation 2), the payload reader (central, 3) and
  the address reader (inscribed, 4), all on the baseline of situation 1, the circle V = H; vantages, not observers (R300
  kept). In OFS's abstract, introduction ("Three vantages: a writer and two readers"), Results, §3.4's table, §9.
  Why the names (R329; Tom: "it maps clean to the  the sweep.    writer knows 1, readers read 1 as 2/PI or PI/2."): the
  writer knows the line as 1, the payload reader reads π/2, the address reader 2/π; the two hemispheres together give back
  the 1 as their product (the baseline, H in H, not V*).
  For Theorem 6 (R330; Tom: "cauchy is a property if the inscribed read, not the payload read.   it is a property of the
  reader not the payload."): the introduction's main result and Theorem 6's opening say the Cauchy belongs to the address
  reader, a property of the reader, not the payload; the payload reader's amounts are (c)'s. Then (R331; Tom: "the sweep
  is uniform by definition, you can't sweep un-uniformly."): the uniformity never in question, only what is counted; the
  lighthouse the lamp's sweep (its addresses on the shore), not an exception; sources spread evenly and counted as
  arrivals are the payload's density. Intro, §7.1 ("Third"), §7.8's lighthouse entry.
  One read, two breakdowns (R332; Tom: "just by rotating your head, nothing else, you create a sweep, a read, and the read
  can be broken down in two ways, not one, the payload read and the address read."): the two sweeps are one turn counted
  from its two pivots, not two motions; the address read the direction, the payload read the amount along it, meeting at
  one point (III.20); a reader type is the breakdown it keeps. §3.1's "Two sweeps, two results" is now "One read, two
  results"; intro, §4's "Why there are two sweeps, and only two", §9.
  What the two reads return (R333; Tom: "the two reads can recover the true writer's breadth, but that requires
  parallex"; "Your clarification is correct"): from one standpoint the limits' product, the writer's 1, the frame at no
  size; parallax places it at V*/H; one amount carried in, the unit. In "Three vantages".
  Review 17 (ChatGPT, 17 Oct, of version 31, 9.2/10, `plans/ofs-review-17.md`; SPN R334): "uniform by definition" means
  measured by its own turning, not that other weights are impossible; edit A in the introduction (other weights are
  coherent, each a count against a clock, a screen or what arrives; reciprocal-symmetric ones keep the corner, 6(e)).
  **The writer, not a view from nowhere** (R335; Tom: "calling the traditional classical math and geometry view the gods
  eye view is not accurate.    It is the writers vantage, writers need to know the true breadth, readers do not.
  writers need to walk the complete object, readers do not."; "we are not debating classical math"): OFS characterizes
  no classical mathematics; it opens with its own problem (what geometry a reader needs without the complete object);
  "the view from nowhere" and "the completed view" are "the writer's vantage" throughout; the writer holds the true
  breadth by walking the whole or carrying in a measured amount; Nagel and Haraway kept in §11.3 as a contrast.
  Supersedes R296's "gods eye view". Older entries above that say "view from nowhere" describe the text before R335.
  Review 18 (ChatGPT, 17 Oct, of version 32, 9.3/10, `plans/ofs-review-18.md`; SPN R336): Nagel and Haraway removed from
  §11.3 (and the references); §1 no longer characterizes coordinate systems in general; V = H's "required" tied to the
  turn and the Cauchy in three more places; R335's rewrap had merged §1's object/address/payload list into prose, restored.
  **The writer is the number line** (17 Oct, SPN R338; Tom: "the writer is the number line.    because the writer writes,
  it needs the proportional number without the corner.."): writing states amounts, counted out and added, so its ruler
  is proportional on both sides of 1 with no corner; the corner is a reader's, where its unit falls. In "Three
  vantages", §3.4's table and §9 ("the writer's ruler").
  **With no motion at all** (17 Oct, SPN R339, R340; Tom: "1,2,3"): OFS §3.5 closes with it: holding at once keeps the
  frame (the sweep laid across the receptors; equal angles the Cauchy, a flat screen's median at half its edge), one
  direction at a time keeps one address; no parallax, no change.
  **The same law without a sweep** (17 Oct, SPN R341; after HZT; Tom: "yes"): OFS §7.8 says not every Cauchy is a
  sweep's: a pole a half-width off the line (Weisskopf and Wigner 1930; Breit and Wigner 1936) and stable sums of
  index 1 (Lévy 1925) give it as a fact about the system; the claim is only that a reader's uniform sweep lays its own
  addresses. Keep OFS from implying every Cauchy is a sweep.
  **The geometry is enough for this paper** (17 Oct, SPN R343; Tom: "real world tests can be done later.   the geometry
  seems solid, that is enough for this paper."): OFS needs no real-world test to stand; whether readers draw V = H stays
  open (question 6). Deferred, in order: a perception test of V = H (NLE run 2), GRD with more animals, ocular parallax
  against measured thresholds, refinement by the signal.
  **Turning in place gives no parallax** (17 Oct, SPN R339; Tom: "can you get parallax from just rotating your head",
  then "yes"): OFS §9 after "Far off": a turn about the point seen from moves every direction alike, so only directions,
  the frame and the corner; a head's eye sits r off the axis, a turn Δ carrying it a chord 2r·sin(Δ/2), a baseline; the
  parallax is that translation, metres need r carried in; two eyes a baseline without motion.
  **From one place: the outline is free, the face is carried in** (18 Oct, SPN R356; Tom: "ok, proceed with paper
  updates", after CFH): OFS §9 after "Turning in place": a thing crossing the view gives its visual hull from the looks
  alone (Laurentini 1994), up to scale; the face needs a range along each direction, an amount whose unit is the signal's
  speed (the a₀ neither reader receives), so a ranging reader is a writer; or a second vantage. `physics.md` §2.4 has it.
  **Cauchy is address, not payload, as a rule** (18 Oct, SPN R358; Tom: "that is not a small distinction. that is
  everything."; "It would be well known, if it was know. we have done that search before."): OFS §7.2 "The rule, and a
  test": a Cauchy variable is a direction, never an amount; find the turn, find the amount; spectroscopy's strength ×
  profile (the Lorentzian the phase's uniform turn); a sum of Cauchys a relay of standpoints (SUM); §7.8's resonance and
  Lévy's limit each given their turn (the phase's; Spitzer's Brownian landing). No new prior-art search (Tom).
  **Once a Cauchy, always a Cauchy; what breaks it** (18 Oct, SPN R359): OFS §7.2: every operation on directions keeps
  the family, moving only its point m + iγ (the standpoint); the normal law the counterpart among amounts; only an amount
  entering breaks it (squaring, an edge, a scale mixture, an added amount as in a Voigt line, pooled standpoints, a
  weight not the turn's); the tails, and so the horizon, go last.
  **The Cauchy's superpower** (20 Oct, SPN R404; Tom: "seems to me this is cauchy's superpower.    you can sweep with
  cauchy, and the tail stays long.   the payloads can be changed, cauchy addresses stay fixed."): OFS §7.2 "Three properties
  of one law" names them together (sweeping keeps the family, payloads change and addresses stay, the tails last; only an
  edge or a power takes them). The exact instance in SPN: the lens of `boost-sky.html` slides both far tails by ±ln(1 + λ)
  (`runs/ims/tails.py`, to 9·10⁻²⁶), breaking only the middle.
  Then R405 (Tom: "the world is unknowably large, what we look at has perfect fidelity … because we don't actually know
  N."; "yours is better.  use that."): the sweep is uniform, the world is not (equal angles free, equal metres cost N); each
  address exact and the reader's own circle complete (draw TB §16), its own count of addresses finite; the unknown rest
  carried by the tail at the horizon. In SPN only.
  **The reader's line, closed; a metaphor audit** (18 Oct, SPN R366; review 19, `plans/ofs-review-19.md`; Tom: "yes, do
  both"): OFS §4 after Proposition 2: readings the closed half-arc of the projective line, home [1 : 0], horizon [0 : 1],
  charts v/h and h/v, the reciprocal the exchange; the missing mean is the chart's (a bounded chart has one: the angle π/4,
  x/(1 + x) ½), not the arc's. The audit changed four sentences (§3.7's rings and open arc, §10's elevation as a ring and
  "one finger at a time").
  **Arrays, and no floor** (18 Oct, SPN R367; Tom: "this is how I developed intuition for the cauchy. with arrays";
  "the universe does not uses math.floor. it used LOD."; "arrays are easy to understand, it offers another metaphore"):
  OFS §7.3 "In the picture of an array" (the index the address, for even N the leaf slopes tan(θ_k/2) exactly the N
  evenly spaced Cauchy quantiles; the stored values the payload; places composed by tangent subtraction; the array rounds,
  the reader does not) and §8 "A resolution, not cells" (a thing between addresses held at the coarser level; the level
  continuous; the Cauchy's height a built-in LOD, e^{−kγ}).
  **One array per facing; the writer joins them** (18 Oct, SPN R368; Tom: "a cirlce has four facings. you can define a
  circle by defining four array"; "the writer joins them, the reader reads them."): OFS §7.3: four arrays (eight for the
  sphere) on one lattice, the half-Cauchy's quantiles; the reader reads within one facing (no reading carries a sign), the
  writer, holding the signs, joins them; §3.7's closed circle and sphere are the writer's joins.
  R369 (Tom: "the situated view does not know the size of the arrays. the unsituated view knows the size of the arrays,
  so he can connect them."): the join needs each array's size (its extent in amounts), which the reader lacks
  (Proposition 8); the writer knows it.
  R370 (Tom: "the fact that reader does not know the size of the array creates the corner and the horizon."): OFS §7.3,
  the writer's end an amount V* (no corner, no horizon), the reader's v = h its split and median, its far end the
  direction [0 : 1]; the point v = h exists anyway (Proposition 1), the missing size gives it its role.
  Review 20 (ChatGPT, of version 34, 9.4/10, `plans/ofs-review-20.md`; SPN R371): §7.3's array picture tightened (the
  finite array holds the law at N quantiles, half within the corner for even N only; band-limited reconstruction one
  method, an analogy; an array a representation, its indexing chosen, the address law Proposition 5's).
  **Two readers, two charts** (18 Oct, SPN R372; Tom: "merkator map is drawn for address readers. payload readers
  object because greenland is bigger than africa."): OFS Proposition 5(g) after the table: Mercator the address reader's
  (bearings true), Lambert's equal-area the payload reader's (areas true); Greenland 10–12 times, Africa 1.15, drawn 1.5
  against a true 14; only the writer's globe keeps both.
  Review 21 (`plans/ofs-review-21.md`) rewrote it: Mercator by what it keeps, no reader obliged to either chart, the globe
  itself the common reference. **The array's depth** (SPN R373; Tom: "the depth is the float that we strip away with
  Math.floor"; review 22, `plans/ofs-review-22.md`): §7.3, the floor discards the within-cell position, whose binary
  digits are the finer dyadic levels; the reader keeps as many as its resolution supports; §8, the address continuous.
  **The floor's depth as the half-plane** (SPN R374; Tom: "its another dimension actually, maybe we could use
  multi-dimensional arrays"; DYH, `depth.html`): not in OFS. The dyadic cells are points m + iγ, Böröczky's binary
  tiling; the fraction the floor drops is the height; the floor's fade is not the Cauchy's (DYH D5).
  **What the height fixes, and what it does not** (SPN R380; Tom: "yes"): OFS §8 after "A resolution, not cells", from
  DYH runs 1–3: the cell's point m + iγ (γ half its width), the binary tiling (Böröczky 1974, cited), every tile area 1;
  the Cauchy from the point half in the cell, so the height fixes a 2γ window no payload enters (closed line
  (2/π)·arctan(tanh πγ)); variation kept the payload's, telling apart the kernel's and the payloads'; Theorem 6's
  division at the level of detail; keeping digits not reading from a height (never within 0.22).
  **The two sweeps joined by their rates, in the worked example** (19 Oct, SPN R385; Tom: "what about the worked example
  in the paper.   the central sweep and inscribed sweeps working together.", then "yes"; after CIW): OFS §10 step 3: the
  range's ends at the pair's corner put the reader on the central reader's circle about the range's middle; the reader's
  rate is half the central's (the inscribed angle theorem, §4's 2 and 1); 2·dθ/dφ − 1 is any circle's own Cauchy (the
  wrapped Cauchy, the Poisson kernel), here 0 but at home: joined by their rates the sweeps return the reader's place, by
  their product H in H; neither the 20. Checked in `runs/ofs/rim.py`.
  **The Cauchy is the turn's** (19 Oct, SPN R389; Tom: "its not the reader, its not the writer, its the turn itself.";
  "yes"): OFS's introduction, Results bullet, Theorem 6's opening and "What the result establishes" say the Cauchy is the
  law of the uniform turn itself, whoever turns and whether it receives or sends (a lighthouse the same turn aimed
  outward); the address reader uses it as its addresses. Refines R330's "a property of the reader".
  `cmp-plan.md` (+ `runs/cmp/cmp.py`, 19 Oct; SPN R390; Tom: "we also have demos that shows the address points to shape
  … I'm wondering if there is more here, ideas that we missed.", then "yes"): CIW beyond the circle, by the conformal map
  F: D → Ω. Nothing killed but C2, which I found wrong before the run (on a Möbius image the identity is in the image
  circle's own angle ψ: 2·dθ/dφ − dψ/dφ = 2πP_z); C2′ not killed. Walk-on-spheres lands as P_z carried by F (nine
  cases, KS under 1%). The straight-ray combination holds only on a circle (10⁻⁴⁹) and fails at first order elsewhere
  (4.60·a at z = 0.3). Theodorsen recovers the conformal angle from radii in any unit plus directions, to 10⁻¹⁵. Classical.
  **An address is not a payload** (19 Oct, SPN R393; Tom: "An address is NOT the payload. That needs to be stated
  explicity."): OFS §7.2 says so under its boxed statement (an address a point, a payload a function on the points, the
  Cauchy the turn's measure on them, fixed by standpoint and turn); §7.8 names the fields that carry the split unnamed
  (harmonic measure against boundary data, Kakutani 1944, Doyle and Snell 1984; profile against strength; the
  lighthouse) and says we did not find the statement in print. The searches are in `plans/ofs-literature.md` (R391, R392).
  **Nothing but a head** (19 Oct, SPN R394; Tom: "you can literally create a cauchy distribution by sweeping a straight
  line, just moving your head"; "the wall does not need to be straight."): OFS's introduction says a steady head turn,
  each direction read as v/h, gives the Cauchy whatever is looked at, since "replace the wall with a row of trees" a row of
  trees, curved or straight, or nothing (trunk, gap, trunk swapped in and out, the direction unmoved); the row's shape only
  sets where the directions meet it; a straight row is the case where position equals the reading (the lighthouse).
  **Special relativity's sky, the one physics exception** (19 Oct, SPN R395; Tom: "SR itself uses these ideas, and no
  where does it mention the distinction between the payload and the addres."; "lets make this one exception because it
  goes to our main thesis."): OFS §7.8 "Special relativity's sky": aberration a Möbius map of the addresses (z ↦ z/k), a
  uniform sky boosted the spherical Cauchy (Kato and McCullagh 2020) with ρ = tanh(η/2), its density D²/4π; Doppler the
  payload's weighting; beaming's D⁴ = D² × D². Checked in SRA (`plans/sra-plan.md` + `runs/sra/`; runs 1–2 killed in A1
  by my set-up, run 3 at 100 digits not). Otherwise OFS keeps no physics (R201).
  `parallax.md` §7 also has "The ladder as a tower of holds" (16 Oct, SPN R317): rungs as levels of unit, ratios between
  them, the metre the one written amount; errors adding by rung, a revised hold moving all on and above it (Baade 1956,
  Sandage 1958); Proposition 4's band the tower's pitch. Tested by LTH (`plans/lth-plan.md`, predictions only, not run):
  Hubble 1929 by rung against modern distances (P1–P3), SH0ES 2022's single-anchor H₀ (P4). Run 1 (16 Oct, SPN R318;
  `runs/lth/lth.py`, NED-D 17.1.0, sha256s in the plan, data not committed): nothing killed; rung means 1.6, 2.8, 3.0 levels,
  sd(b) 0.76; post hoc M 101 is a brightest-star distance, and without it rung (a) is off 1.2 levels (Baade's ~2);
  P4 χ²/dof 0.31 (weak, shared hosts). Run 2 (SPN R319; `runs/lth/lth2.py`, Cosmicflows-4 table2): P5, P6 killed;
  post hoc part of P5 my set-up (regressing on the pair's mean), but FP and SBF drift against SN Ia by ~0.1 mag/mag at
  ~3σ, so one constant factor per rung holds for some rungs, not all.
  Review 13 (Grok, 16 Oct, `plans/ofs-review-13.md`; SPN R287): the head rotation and wave/particle offered as a
  mechanism, closing on "π/2 − 2/π = 1" (false: 0.934; the product is 1); nothing taken into OFS.
  Grok's note "The Born Rule as the Address Density" (16 Oct, `plans/grok-born-note.md`; SPN R288): not usable (the
  Born step an identity, Fubini–Study circular, the wrong group, entanglement as shared content against Bell).
  Why so close (SPN R289): at every address the density 2/(π(1 + s²)) = (2/π)·h², the inscribed reading times the
  foot the address points to; one shape, two things (a density sums to the arctangent; the foot is a share); in OFS §4.
  `plans/ofs-literature.md` (12 Oct): a prior-work search by a fresh agent (sources seen as search results only, details
  to check). The address/payload reading of the Cauchy was not found; its parts are in print (Jones 1999, Cacoullos 2014
  for 6(a); Stevens 1946 for 6(b)–(c); Cacoullos and Papadatos 2013, Jones 2008 for 6(e); Frank and Smith 2010 the
  nearest prior reading; Leonard 2011 for §11.1; Drory 2015 against Jaynes, bearing on question 2). Since 13 Oct (Tom:
  "ok, cite the prior work in OFS"; SPN R222) they are cited, each rechecked first (the plan's "Cited" table, with the
  corrections found): OFS §7.8 for Theorem 6 and Proposition 5, §9 for Propositions 8, 9, 11 and 14, §11.1, §11.3, and
  Drory answered in §11.2 question 2 (the selection is a choice; the median at the corner survives it, and the missing
  mean too where the weight does not vanish at the horizon).
  `vantages.md` (11 Oct 2026, Tom: "the core insight in our papers is that classical math and physics assume a completed
  perspective … three perspectives, completed "classical', outer-hemispherical and inner-hemispherical"; "lets start collecting
  those paradoxes, its not a short list"; SPN R191) is the catalogue of paradoxes read as vantage conflations: each entry
  with its vantages, the reading, what was already known, and its standing (worked / reading / candidate). It grows.
  `denominator-paradox.md` ("Each Sees the Other Smaller", an older paper Tom wrote with Claude in an earlier session, added 11 Oct) is a first course in
  denominator paradoxes: private rulers compared on one number line; dissolve, then purchase a shared denominator (the
  exchange: ratio and product of the two reads). `vantages.md` §F maps it onto the three vantages.
  `papers/archive/` (11 Oct 2026, from Tom: "older papers … archived but off many gems we should pull forward"): earlier
  papers kept as received, never edited: *Reader Geometry as Addressing* (rulings R1–R151 only; R152–R187 are
  quoted in SPN Appendix A), *The Relation Space*, *Browsing the Fisheye*, *The Radix*, *The Order of Limits*, *One
  Reader*, *Degrees of Freedom*; and since 11 Oct an eighth, *Special Relativity, Through the Fisheye* (4 Sep; Tom: "here is
  a earlier paper on SR"); and since 24 Oct a ninth, *Observation Is a Sphere* (`observation-is-a-sphere.md`, R470), and a tenth, *The Algebra of Discrete Observation* (`algebra-of-discrete-observation.md`, R472), and an eleventh, *The Balance* (`the-balance.md`, R473); and the August originals *The Bounded Observer in Motion* and *The Cauchy Distribution as the Measure* (R475), and *The Cauchy, Inside and Out* (`the-cauchy-inside-and-out.md`, R476), and *The Unit Rule*, *The Cauchy*, *What a Relation Is Made Of* and *The Relation Space* as of 1 September (`the-unit-rule.md`, `the-cauchy.md`, `what-a-relation-is-made-of.md`, `the-relation-space-1-sep.md`, R477), its numbers rechecked in `runs/srf/check.py` (all agree but C1, a Cauchy sky only in 2+1
  dimensions), its gems and one link to MOT run 2 (γ even, γβ odd in ln k; 1/γ = 2k/(1 + k²)) in `plans/archive-gems.md`.
  They predate 9 Oct: check every term (density, view from everywhere, inside/outside,
  fulcrum, arctan, h and v as breadths, recursive corners, depth, old situation numbers) before pulling anything forward.
  `plans/archive-gems.md` lists the gems, where each went and what is queued. **Where an archived paper conflicts with
  one that is not archived, the paper that is not archived stands** (Tom, 11 Oct; SPN R192).
  Other papers the corpus cites that are not in this repo (`plans/…` notes from other sessions): leave those references as they are. `_config.yml`
  keeps `papers/` and `plans/` off the Pages site.
- `runs/`: **every test's scripts and outputs, one folder a code** (`runs/dyh/`, `runs/tim/`, …; 19 Oct 2026, Tom: "you
  are creating to many 3 letter folders in the wander project. why?", then "proceed per your recommendation"; SPN R381).
  Until then each lived at the top level beside the pages. A new test's plan goes in `plans/<code>-plan.md` and its
  scripts and outputs in `runs/<code>/`, never a new top-level folder. Run scripts from the repository's root
  (`python3 runs/dyh/dyh.py`). `runs/ofs/` holds OFS's own checks. Kept off the Pages site, like `papers/` and `plans/`.
- `plans/`: working notes, reviews and lab plans, as the corpus cites them
  (`plans/…`). `what-deserves-attention.md` is a review of what to take up next
  (6 Oct 2026): a reading, not a ruling. `hrt-plan.md` (the run for the 2: three
  runs, stopped) and `nle-plan.md` (number lines in people: run 1 on
  Chan and Mazzocco's kindergartners killed the corner's prediction) follow the lab rules: prediction first, runs recorded as they
  came out, nothing above a plan's "Runs" line edited afterwards.
  `nls-plan.md` (+ `nle/nls.py`, 7 Oct): the number-line split on synthetic readers (Tom: synthetic
  tests are fine for persuading each other); the switch is detectable at noise sd 8, the corner against a
  plain log is the fragile part.
  `grn-plan.md` (+ `grn/grn.py`, 7 Oct): serial or parallel set by the reader's grain (Tom: "serial and
  parallel is just our perspective"), on a synthetic binary. The reading depends only on size/grain (by
  construction); serial gives way to parallel near s ≈ 0.7; the knee at the corner was killed twice (runs 1, 2),
  a reader given the shape reading below its grain. Run 3, the pixel the reader's and no model: "two" is certain
  exactly from s = 1, and below it has probability s (not killed). Run 4: below the corner 1/s looks, past it s
  pixels a look; a reader sliding its h by halvings needs about log₂(1/s) looks (not killed). Run 5, h as a
  dial: paying per grain read, a sure reading costs (1+s)·max(1,1/s), least at one pixel across, same at s and 1/s.
  Run 6, steering by its own pixel count from any start (it cannot know its corner): about one look per
  doubling (P1 not killed); within [0.5, 3] killed at one start (luck at the last level below the corner); the
  gain is one-sided, large from below, none from above for a single answer.
  Run 7, the edge moved by light (reader given the shape): resolution limit ∝ light^(−0.499), knee steady
  (not killed).
  Run 8 (8 Oct), a pair receding under the inverse-square law: the reader given the shape loses it at
  v* ∝ a^0.51 F₀^0.25 (predicted ½, ¼); the model-free reader at one grain across, at any light (not killed).
  `anl-plan.md` (+ `anl/anl.py`, 7 Oct): a number line that recurses as needed against the ordinary line's
  depth everywhere. One close pair anywhere sets every number's depth on the ordinary line; with 5 twins the
  recursing line costs 0.375 of it, rising to 1 as detail spreads. Run 1's clustered prediction killed.
  `arb-plan.md` (+ `arb/arb.py`, 7 Oct): arithmetic baseline, an exact referee against float, fixed depth and
  a recursing line of cells: half the storage on mixed depths, 1.25 on the control; the fixed line overclaims
  by ~10⁶; √2·√2 = 2 undecided at every depth (nothing killed).
  `cal-plan.md` (+ `cal/cal.py`, 7 Oct): observation costs calories; a reader enters a level only if worth its
  price. Detail fading fast: depth is the log of worth (within 4%). Fading slowly (r = 0.7): killed, the reader
  prices from two noisy looks and quits early. Run 2 (running estimate): the log-of-worth slope holds within 3% at
  every r; the net still falls short at r = 0.7 (killed).
  `why2-plan.md` (+ `why2/why2.py`, 7 Oct): why the levels might be doublings (SPN's open question). A reader
  stepping its grain by ρ, paying per grain: content with a first sighting, no preferred step (run 1 killed);
  needing a sure reading (3 looks), cheapest ρ ≈ 2 on average and at worst (run 2). Broad valley. Run 3 (8 Oct): the 2
  holds for 2 to 5 confirming looks in one dimension (P1 not killed); when a look costs a whole image or volume, luck
  pulls the best step to ~1.25–1.35 or ~1.1 (P2 not killed, on its edge).
  `frc-plan.md` (+ `frc/frc.py`, 8 Oct): which ratios between levels are precomputable (Tom: "to prove 2 is forced, we
  must show that every other number is not pre-computable"). From the flip, its fixed point and nesting only powers of 2
  (P1 not killed); a chosen number, a root, arithmetic or 2/π each opens others. Bookkeeping for SPN's "A route to forcing
  2", not a proof; run 1's arithmetic row was capped (my set-up). Run 2 (exact fractions, no cap): base only powers of 2
  again; arithmetic opens a factor of 3 (P2a not killed). Run 3 (Tom: "does 2 allow us to do recursion without runtime
  logic"): on a level (identity and flip) only a split in 2 has every part of one kind, on the full turn every split does;
  a theorem (⌈b/2⌉ kinds), resting on the premise that a level's only symmetries are the identity and the flip.
  `isq-plan.md` (+ `isq/isq.py`, 10 Oct): is the in-place lay the inverse square? Past the corner it is 2 − 1/s,
  proportion in h/v, so its room per unit s is 1/s², the flip's Jacobian (all five predictions not killed); draw's piecewise
  lay is 1/s² at each level's geometric middle. Read s as d/Δ: the lay is an angular size, its 1/s² that size's rate,
  light's inverse square its square. A shared form with one origin, not a claim that the lay is light.
  `hzn-plan.md` (+ `hzn/`, 10 Oct): standing on the outline is standing on a world. From a place on a circle the readings
  are chords 2·sin φ; the corner is the radius, 30° below the horizon (on a ball 2/e of it); rising by e radii, the horizon
  is √(2e), half a level per doubling (P1–P4 not killed). Draw's levels page agrees to its grain: P5 and run 2 killed at a
  fixed grain; run 3, both grains doubled together, not killed.
  `ref-plan.md` (+ `ref/ref.mjs`, 10 Oct): the corner as the reference sphere. Published radii: rocky worlds within a
  hundredth of a level of their corner, giants a tenth (P4, P5 not killed). Wander's bodies (P1–P3 killed): one asteroid's
  corner 1.3% off its ball; the Moon 0.25 levels (the real one 0.0165), Mars 0.135; the middle band, not the broad, holds
  most relief in twelve bodies. Scaling `res/` relief to real levels is Tom's call.
  Run 2 (`ref/ref2.py`, 14 Oct; Tom: "whats new is the tvf3d signal. it shows how the signal itself is packed."; SPN
  R249): a reader drops one octave of degree per level of distance (exact); on seven published shape models (Mercury,
  Venus, Earth2014, LOLA, MOLA, Vesta, Ceres; Zenodo/Curtin, sha256 in the plan, not committed) the relief per octave,
  degrees 8–1023. All three killed: one power law (P6, by the airless bodies, which bend at a tenth to a fortieth of
  their radius), half per octave (P7: slopes −0.21 to −0.98), one slope for all (P8). Earth, Mars, Venus about −0.4 per
  octave. Then Tom (16:26, SPN R250): "no, real signals are not packed tvf3d. tvf3d is like a pre-read signal": a real
  signal arrives unpacked; a .tvf3d is the reader's levels with the payload already placed, coarse first, so a later
  reader takes a prefix and reads nothing again. The run's framing (does the world come packed?) was a misreading; its
  kills stand; it measures how real relief fills a pre-read signal's levels. A band's relief when first held is
  0.0002–0.07 of an address. The games page's Levels application was judged an illustration (its rule wander's; the
  shape any size-on-screen LOD's; geometry clipmaps, Losasso and Hoppe 2004, already do it).
  `mag-plan.md` (+ `mag/mag.py`, 10 Oct): on the Hipparcos stars (HYG v3.8 from GitHub, sha256 in the plan; parallax
  distance, V and spectral type only), light falls two levels per level of distance: G dwarfs 2.02, K0 giants 1.93 where
  complete (P1–P3 not killed), 1.61 past the limit; K0 III scatters 1.4 levels (P4 killed).
  `cnt-plan.md` (+ `cnt/cnt.py`, 10 Oct): star counts in levels on Hipparcos to V 7.3: about 1.2 levels of number per
  level of light at every brightness, not the even spread's 1.5 (P1, P2 not killed at their bands' edges); plane and poles
  alike, 1.229 and 1.227 (P3, P4 killed).
  `gcn-plan.md` (+ `gcn/gcn.py`, 10 Oct): star counts within 100 pc on the Gaia Catalogue of Nearby Stars (VizieR
  J/A+A/649/A6 table1c, from Tom; sha256 in the plan), kinds by colour on the main sequence. All four killed: the RUWE cut
  removes more near stars (steeper counts, poles past the plane), and a fifth of G/K colours within 50 pc are white dwarfs.
  Read after the run without the cut: 2.93–3.00 levels of number per level of distance for every kind, plane = poles.
  `grd-plan.md` (+ `runs/grd/grd.py`; predictions 10 Oct, run 1 14 Oct, SPN R248): the ratio between levels in a measured
  reader, the grid cells' modules. Run 1 on Gardner et al. 2022 (figshare, CC0; data not committed, sha256 in the plan):
  pooled adjacent ratio 1.432 in the √2 band (P1 not killed); P2, P3 killed by too few animals; post hoc the largest
  module is not measured reliably in a 1.5 m box. Two rats; more animals needed. P1 was a halving, √2 (area) or 2
  (length), within 0.07; the plan states the published means known beforehand (~1.42, ~1.7).
  `grd-landscape.md` (10 Oct, a reading; Tom: "lets just establish the boundries, see how we might slot in"): the
  measured ratios, the coding theories (economy √e, nested codes) and the mechanism (Kang 2019), and SPN's slot as the
  measure-free baseline 2^(1/D), which the coding theories depart from by their added measure; told apart in 1D and 3D.
  `pol-plan.md` (+ `pol/pol.mjs`, 10 Oct): pool from inside (`pool.html`). Contact is h + v = 1 on the pair's two readings
  (P1, P2 identities, not killed); one ball's own reading decides contact only when all balls are alike, the calibration
  V = H (P3 not killed); played from inside in each ball's own size, the game equals the referee's to rounding, never 1e-3
  apart in 8 s (P4); each ball's world about 4.5 levels deep (P5). Run 2: a cushion is the reader's own flip, contact at
  the corner h = v = ½; a pocket is entered when it fills the view, v = 1 (P6–P8 not killed); the whole game from inside
  equals the referee's to ~1e-15. Run 3, each ball reading the others late at speed c: the naive reader's error saturates
  at ~a ball's radius until c ≈ 400, then falls as 1/c (P9 killed); carrying the image forward is 11–4,300× better (P10);
  its error collapses as the lateness at contact drops to about one tick (post hoc). Run 4 tested it over c × tick (P12 not
  killed): the error follows the lateness in ticks, small below ~1, a plateau (~2% of a radius) above 2, whatever c; a finer
  tick at fixed c can be worse. Three corners of named pairs: contact, the cushion (reader and its flip), time (one tick).
  Runs 5–6, level of detail as size (Tom: "smaller and smaller pool balls"): a field of 116 balls in four size levels
  (radius 0.45/2^k); a ball ignores balls K+ levels smaller. Run 5 had a bug (a gap ≤ 0 gave NaN; the cushion's reading is
  now signed, negative when the edge is behind), so run 6 repeated it: from inside still the referee's game to ~1e-9
  (P13′ killed narrowly by the smallest level); ignoring costs ~4× less per level, not the mass ratio's 8 (P14′ killed);
  skipping saves a third of contact responses at K = 1.
  Run 7, the cost per contact in the true game: one skipped contact is exactly (1+e)/(1+8^j) of the closing speed
  (P15); smaller balls close only 1.2–1.6× faster per level (P16 killed), so one contact costs 5–6× less per level (P17
  killed at its first step); with their numbers, the first-order drift falls 3.70 then 6.74 (P18 killed narrowly), the
  chaos lifting the last to the game's 4.2. The 4 is the field's mix, not a law; what one may ignore is set by momentum.
  Run 8, the prediction horizon on `play-trick.html`'s engine: a contact turns an aim error by s/(2r cos φ) (for a full hit
  2^L − 1, L the levels the pair started apart); P19, P20 killed: the fixed-tick contact (balls overlapping up to 0.077)
  made thin cuts cos²φ less sensitive. Run 9, contact made exact (each ball finds h + v = 1 in its own units): every
  contact and chain to rounding (P22–P24 not killed). On an open table a contact costs 1.5–2 levels, a 0.1° aim error
  passes half a pocket by the third contact (the preview's "see 3 deep"); inside a rack errors shrink (A ≪ 1).
  Run 10 (11 Oct), level of detail by time to contact: a ball reads the kick a smaller one would bring from v, h and two
  looks, (1 + e)·ρ³/(1 + ρ³)/(h·τ), ρ = v/h, τ = v/v̇ (Lee's). Matched in work, ignoring by the kick picks the same
  contacts as ignoring by size and plays the same game (P26 killed, factor 1.00): the share's 8 per level outweighs the
  closing speeds, so here a ball's level alone reads its momentum. τ alone is 3.4× worse at K = 2 (P27 killed at K = 3,
  a draw in the chaos). Two looks a tick apart read the kick 8% low (P25 killed; post hoc: the estimator divided by the
  newer reading, and the tick is a tenth of a fast pair's τ).
  Runs 11–15 (11 Oct, Tom: "scale it up to infinite number of balls … only calcualate the visible balls"; `pool-infinite.html`):
  a window of balls in a world of totals by dyadic level against a referee computing all 13,581 (a hard-disc gas). The
  referee is kinetic theory's gas (Enskog's 4.864 contacts per ball per second to 0.1%, once the 2D cross-section is two
  diameters: P29 killed by my derivation; Rayleigh to 4e-4; S(0) 0.526 against Henderson's 0.530). The work is the
  window's (+3.7%, −2.8%, +3.8%, +23.7% in the runaway, −1.6% for 256× the balls). The boundary took five runs: the open
  edge drained (run 11: flux without contacts, the virial push missing), an open band drained outward (12), a band held at
  a count was underfilled against its mirror (13: −6%), pushes stored beside the window ran away (14), and run 15 (mirror,
  band at the ring's chemical potential, pushes booked in the far field) passes all five: the view's density, warmth and
  contacts within 0.3%, its count's fluctuation within 12% of the referee's (a closed window's 33% less), books to rounding.
  Runs 16–18, a pressure pulse from 60 units away (a hot disc): the referee carries it as sound at the hard-disc gas's
  c = 9.76 (Henderson; half-maximum at 3.9 s, P34 not killed); diffusion cannot (nothing above the noise); a fluid far
  field (Euler, hard-disc pressure, Rusanov) first never ran (run 16: the setting named `far` was overwritten by run 15's
  list of coarsest cells, now `farCells`), then filled the window because its wall pushed nothing (run 17), then, with
  the wall's push p·n̂ (run 18), kept the window steady but lost the pulse (22% of the referee's peak, in the noise): the
  disc was averaged into a 60-unit level-3 cell before it moved. Level of detail by distance is right for what stays put,
  wrong for what travels toward the reader: a signal must be held at its own size until it arrives (refinement by the
  signal; untested). Modes: `opts.far` diffusion (default) | fluid | fluidwall.
  Written up (11 Oct) as a reading, unruled: SPN §3.3, "Level of detail tried in a simulation" (size reads momentum where
  the levels span more than the speeds; a reader that holds a world folds by distance only what arrives as totals, and
  holds what is coming at its own size), SPN §14, "From the pool runs"; `physics.md` §2.2, §2.4, §3; `v-and-h.md` 426–429 (§8p).
  `cue-plan.md` (+ `cue/`, 11 Oct, Tom: "1,3"): the trick-shot engine against the published laws of the game. The
  measurements are blocked here, so the reference is pooltool 0.6.0 (PyPI, Apache-2.0, sha256 in the plan), whose models
  name their sources, re-implemented from its source text. Run 1: the constant ball–ball grip killed (P1–P3: Alciatore's
  fit falls 0.095 to 0.03 from slow to fast, so throw is 4.8° slow and 1.7° fast at half-ball against the engine's 3.4°);
  the cushion agrees at medium speed (P5) and parts at slow (P6 killed: eN 0.62 against Han's 0.80 with e = 0.85); cloth
  and ball constants agree (P7, P8). Run 2: the grip made the fit (`gripOf`); the engine matches it to 0.13° at 30
  points (P9), textbook results and all 13 challenges unchanged (P11, P12); P10 killed by my set-up (the smoke test's
  white rolls part way, so its throws are 3.5°, not a stun's 4.8°). The slow cushion waits for measured data.
  `mrb-plan.md` (+ `mrb/`, 12 Oct, Tom: "a huge collection of marbles, say 500? would this be helpful?"; "both"). Part 1
  (`hcs.mjs`, event-driven, contact at h + v = 1): 500 smooth inelastic spheres cooling (Haff). Per contact −d ln T is
  (1 − e²)/3 to 0.8% at three densities and four e (P1, P3 not killed): density cancels from the count. The clock was
  killed at e = 0.7 (P2: −5.2%); run 2: the bias follows the box against the shear instability L_c ≈ 10.8ℓ₀/√(1 − e²)
  (P6–P8 not killed), the clock about twice the count's. At φ 0.3, e 0.5 the box's flow grows (R past 20; P4); no
  collapse (P5). Part 2 (`play-marbles.html`'s engine, `run3.mjs`, `run4.mjs`): a heap at rest, soft spheres with
  friction. Frictionless Z 6.18 (Maxwell's 2d; P10, P15), frictional 4.74 (P16), packings 0.642 and 0.589 (P12, against
  measured 0.637 and 0.60); killed: P9 and P11 (my protocol: an instant reading of a breathing pile; a rattler rule that
  strips a frictional pile empty), P13 (no Janssen in silos poured and left still: −3% to +26% on the walls). Open: level
  of detail carrying weight (the floor's reader, the pile above as a total).
  `nrf-plan.md` (+ `nrf/nrf.py`, 10 Oct, exact arithmetic): where an extended source turns from near to far, in levels.
  Lambertian disc σ = −2s²/(1+s²): halfway at s = d/a = 1 and flip-symmetric (P1), sphere from its surface likewise (P2);
  the line counted from every direction and the isotropic emitter's solid angle are not (P3, P4 killed); the width is
  log₂(81)/k for a share in s^k (P5 killed). The corner holds where the light counted is a share (projected solid angle).
  `cei-plan.md` (+ `runs/cei/cei.py`, 11 Oct, exact): more points, less seen, from the archive: a parallel reader of step ε
  resolves (N/π)·arccos(εN/2π) of N points round a circle (within 2 points; P1, P3, P4 not killed), peak 1.1222/ε to
  0.11%, its place 2.6% off at ε = 10⁻³ (P2 killed narrowly). `tgt-plan.md` (+ `runs/tgt/tgt.py`, 11 Oct, exact): closure
  between two readers' counted edges recovers the ratio of their holds, |S_A|/|S_B|, to 5×10⁻¹⁵, and nothing more
  (P1–P5 not killed): the denominator exchange made exact.
  `mot-plan.md` (+ `runs/mot/mot.py`, 11 Oct, exact; Tom: "maybe h helps in object tracking and motion"): motion read from
  inside, the clock the only amount. x/ẋ (x = S/d) is time to contact at every distance; from the turn arctan x it is off
  by arctan(x)(1+x²)/x, π/2 at the corner; of two looks a tick apart the older gives τ now, the newer τ one tick ago (POL
  run 10's 8%); each level of an approach takes half the τ read at its start; m/d = ωτ/√(1+(ωτ)²), no bridge (P1–P5 not
  killed). A breadth B as a baseline reads distance best at the pair's corner, d = B/2, alike at d and (B/2)²/d (P7 not
  killed); the first-order stereo error killed past εd/B ≈ 0.18 (P6: x/(1−x) on the far side, the horizon at d = 2B/ε).
  Run 2 (`runs/mot/mot2.py`; Tom: "a fuller geometric explanation of motion using our corner insights"): corners in motion
  come in two kinds, stationary where a quantity is unchanged by swapping its pair (a launch's range at 45°, the energy
  passed at equal masses, a baseline's conditioning; f(k) = f(1/k) gives f′(1) = 0) and a change of regime where swapping
  flips its sign (braking: τ̇ + 1 = d/(2s), Lee's −½ is stopping distance = distance) (P11, P12 not killed). Ranging: the
  capped unit relation and the angle are best at the corner, the plain ratio nowhere (P8); at one budget the in-place
  lay beats the even turn between 0.52 b and 1.91 b (P9). Ratio forms trig-free and exact; P10 killed in its angle
  clause (an angle holds a big ratio to ulp·(1 + x²)/x; the capped unit relation to 1.5e-16 at every size).
  Run 3 (`runs/mot/mot3.py`; special relativity, after the archived SR paper; Tom: "yes"): v = β, h = 1/γ (c the bridge);
  three pairs, three corners (rest for the Doppler pair, β = 1/√2 for (β, 1/γ), the transverse plane for the sky; a
  boost moves only the sky's, to tan(θ/2) = k); γ the even and γβ the odd part of k in levels, 1/γ = 2k/(1 + k²);
  rapidity the reader's lay of celerity smoothed (within 1 − ln 2 nats); pseudorapidity a direction's level; the regime
  switch at pc = mc², symmetric for E (β², a share) and lopsided for T; uniform acceleration one level per ln 2/a of
  proper time (P13–P18 not killed).
  `emc-plan.md` (+ `runs/emc/emc.py`, 11 Oct, exact; Tom: "how the corner helps understand the known equation"): E² = (pc)² +
  (mc²)² is the unit circle of (pc, mc²) in the one unit E, v = β (from dE/dp), h = 1/γ (the clock's rate); E = mc² home,
  E = pc the horizon; Newton's and the ultra-relativistic forms flips of each other, e_N(x) = e_U(1/x), both 6.07% high at
  pc = mc²; mass the light-cone pair's corner, fixed as a boost pans its levels (P1–P4 not killed; P2's quoted decimals
  my slip, recorded). Bertozzi's electrons queued (paper blocked).
  `pay-plan.md` (+ `runs/pay/pay.py`, 11 Oct, exact; Tom: "all we see is the motion of the center of gravity as situated observers
  of serial streams"; SPN R210, two centres: the median of the addresses, the centroid of the unresolved payload): one
  stream cannot tell approach from growth; a same-depth neighbour read at once separates them (payloads relative, never
  scale); below the step the payload arrives as its moments, the photocentre first (a binary's a·|B − β|); a body far off
  is its total mass at its centre of mass, order l down by (R/r)^l, the two expansions meeting at the corner r = R and
  swapped by Kelvin's inversion (P1–P4 not killed; P3 (d)'s index my slip, recorded). Prior work in draw's labs
  (Tom: "we have explore this in the draw.html repository in the labs"; rerun at draw `ea07709`): `rcc` (one reader's
  readings carry the turn, not the size), `udv` (three standpoints give the figure up to size, one agreed length the
  size), `ref` (the median needs every arrival held at once, a parallel reference; a serial reader holds one arrival,
  one extra slot), `rec` (a serial record: scale-free, grain-free marks). So the median is the parallel reader's centre;
  holding (serial/parallel) and resolving (above/below the step) are two axes. **Before new work on readers, shapes or
  recovery, check draw's labs** (`labs.html` in the draw repo lists them; run one with `draw.html?lab=CODE`). The
  geometry is in the main papers (SPN R211: "this is pure geometry not physics actually"): SPN §4.7 (with §2.1's "What 3
  and 4 hold"), OFS §7.6 "Order needs holding", Propositions 9–12 in §9 and §8's "From far off"; `physics.md` keeps the
  physical instances (looming, unresolved binaries, gravity from far off).
  `stc-plan.md` (+ `runs/stc/`, 12 Oct; Tom: "Physics already constructs the completed view from situated observations, and the
  framework supplies a geometric reason the construction can succeed"; SPN R216): a simulation of our own against a
  referee, a figure of 20 landmarks read by 16 to 4,096 standpoints plus one outside length (1% error) and a candle rung.
  More readings improve the figure (shape error N^(−0.49) with maximum likelihood), never the scale (the common shift at
  the outside length's 1% throughout, the landmarks' errors 99% correlated by 4,096); the rung carries 0.0150 whatever
  the number of far members (P2–P7 not killed). P1 killed by my estimator: least squares on noisy bearing lines leaves a
  floor more readings do not remove. Statistical against systematic error is address against payload.
  `pxc-plan.md` (+ `runs/pxc/`, 12 Oct; Tom: "show how parallax and situated observation are both needed. explore parallax
  from the perspecive of the corner"): the pair (half-baseline, distance), its corner the Thales circle. Exact (mpmath,
  50 digits): the relative error per unit angle cosh(ln k), sin γ = sech(ln k), the parallel reader's bell (P1, P2); the
  band acosh(1/ε)/ln 2 levels each side, far edge d ≈ B/ε (P3). P4 killed by my measure (distance from the middle takes in
  the error along the baseline); run 2: depth follows the bell, the error round at the corner and stretched by d/(B/2)
  elsewhere (P5–P7 not killed). Past the band a point is a ray: parallax needs situated observation and returns to it.
  Run 3 (exact, after Tom's "does it belong in ofs?"): the corner is the depth's, on the bisector only; across the line
  of sight the error is the direction's, falling with distance; the total least at d = √2·(B/2); on the circle the error
  round only at its top (aspect cot(φ/2)); off the bisector the radial error least inside the circle (P8–P10 not killed).
  Corrections recorded under run 2: "doubling per level" only far off; the stars' presets off by 2 (p = γ/2). Briefly
  OFS Proposition 11(d) (SPN R218), then moved to `papers/parallax.md` (R219). Run 4 (exact; SPN R223), working back
  from known results: γ(d) + γ(a²/d) = π (P11); (σ_d/d)/(σ_p/p) = γ/sin γ, π/2 at the corner, 1 far off (P12); the round
  error at the corner needs σ₁ = σ₂, the depth's corner does not (P13); a noisy parallax's inverse has no mean and keeps
  its median, 16% of readings at or below zero at the band's edge (P14); the two parsecs differ by a·ε/3 = 242 km (P15).
  `htp-plan.md` (+ `runs/htp/htp.py`, 17 Oct; Tom: "can you get parallax from just rotating your head", then "1,2,3"; SPN
  R339, R340): exact (mpmath). A turn about the point seen from changes no pair's angle and places nothing (P1; run 1
  killed by my set-up, a pair angle compared without reducing it to one turn; P1′ not); off the axis the eye's two places
  are 2r·sin(Δ/2) apart and every point from 0.5 r to 10⁶ r is recovered exactly (P2), in r, unchanged by scaling the
  world with r (P3); the reach is r·sin Δ/ε, the eye's sideways step (P4: 50, 100, 50 m at 30°, 90°, 150°, ε = 1 mrad);
  the head 100 m at 1 mrad, 344 m at 1 arcmin, the eye alone (7.6 mm, Konrad et al. 2020 citing Atchison; Santini and
  Rucci's robot) 4.5 m (P5); fixating, the shift changes sign at the fixated distance (P6). `head-turn.html` shows it.
  `wdg-plan.md` (+ `runs/wdg/wdg.py`, 13 Oct; Tom: "the unit sphere could point every address in the universe", then "but that
  is the unsituated readers sphere, he would have to know the size if the universe. the situated reader has to sweep and
  set V = V2 = H. and create the sweep wedge using the cauchy"; SPN R220, R221): exact (mpmath). The even wedge's readings
  (v/h, v₂/h) are the two-dimensional Cauchy, 2/(π(1 + a² + b²)^(3/2)) (P1); every pair half-Cauchy, median at its corner
  (P2); six chambers 1/6 each, the near field in both readings a third (P3); drawn at V = c₁H, V₂ = c₂H the medians move to
  1/c₁, 1/c₂, c₂/c₁, so each pair's corner needs that pair drawn at one length and the wedge needs V = V₂ = H (P4); a
  rotatable sphere's rays point every point of a cube at any extent, the address (u, t) the same at every extent (P5); a
  face's middle quarter takes 38% of its directions (P6). Nothing killed. `sphere-cube.html` shows it. Run 2
  (`runs/wdg/wdg2.py`, 13 Oct; Tom: "from the geometry's perspective, its job is done, what ever the true breadth makes no
  difference"; SPN R225): n other parties drawn at H, n = 1 … 5; the readings the n-dimensional Cauchy (P7); every
  reading the circle's law, every pair the wedge's (P8); the near field in all readings 1/(n + 1), the count past the
  corner even over 0 … n (P9); drawn unequally, the shares move (P10). Nothing killed.
  `hko-plan.md` (+ `runs/hko/hko.py`, 13 Oct; Tom: "explore what H acutally is. what is H of 0. what is H of infinity"; SPN
  R228): exact (mpmath). Past the world's ends the lays are the corner-free rulers of OFS Proposition 14, the number line
  at H of ∞, the logarithm (reader's) or the reciprocal (in-place) at H of 0, a corner only with H inside (P1); a world
  lost whole three ways at H = n·b, a·e^(1 − L_max), a/n (P2); the best H for two amounts √(x₁x₂), widest angle
  arcsin((r − 1)/(r + 1)) (P3); parallax's error per step cosh(ln(d/H)), the best half-baseline over [a, b] √(ab) (P4).
  Nothing killed. `h-limits.html` and `h-chain.html` show it. Runs 2–3 (`hko2.py`, `hko3.py`; SPN R229), detail per
  object [d, d + Δ]: nΔ/H inside the corner; past it n·ln(1 + Δ/d) on the reader's lay whatever H is, nΔH/(d(d + Δ)) on
  the in-place lay. Run 2's P5 killed by my set-up (a grid too coarse to land inside [d, d + Δ]; the endpoint equalled my
  bound); run 3: the in-place peak at H = √(d(d + Δ)), the corner of the object's own ends (P5′ not killed).
  `thl-plan.md` (+ `runs/thl/thl.py`, 14 Oct; Tom: "the arc is the intersection of the rays that are swept over the two
  facings from horizontal to vertical"; SPN R235): exact (fractions and mpmath). On the chord A = (0, 0), B = (1, 0), A's
  ray reading s = v/h and B's reading h/v cross at (1, s)/(1 + s²), on the semicircle (P1, Thales), at distances h and v,
  foot h² | v², height hv (P2, Euclid VI.8); facing 2·atan s, the half-angle form, Euclid's triples (P3); the corner at
  the top, the flip the mirror (P4); a conic at every V = cH, x² − x + y²/c² = 0, the pairing projective and not
  perspective (P5, Steiner); equal angles give the bisector (P6); the even sweep of one ray even along the arc, the
  half-Cauchy (P7); over x₁ + x₂ the height √(x₁x₂) (P8, Euclid VI.13). Nothing killed.
  `runs/thl/waves.py` (15 Oct; SPN R265, Tom: "the outside has wave like chartacteristics"): the outer vantage reads the line
  as a power detector reads a wave, in squares at twice the angle: its foot h² (Malus), the Stokes point at 2θ
  (Poincaré), a resonance's admittance (1, s)/(1 + s²) with half power at the corner, the unitarity circle and
  Breit–Wigner, a sine's form factor 1.1107 the outer reading at 45°. Classical identities, a reading; not in OFS.
  `azm-plan.md` (+ `runs/azm/azm.py`, 14 Oct; Tom: "there is another sweep V2 … lean on classical theory to explain V2"; SPN
  R237): exact (mpmath, a grid count, a seeded sample). V₂ is the azimuth: v₂/h = tan z and v/√(h² + v₂²) = tan a, each
  sweep's corner at 45° (P1); an even azimuth keeps its own corner under any altitude weighting (P2); even in both angles
  the pair neither sweep reads leaves its corner, P(v ≤ h) = 0.3426, near field 0.2326 (P3, numbers known beforehand,
  stated); the even octant is even in azimuth and height (P4, Archimedes' hat-box, Lambert), and then every pair at its
  corner, near field ⅓, the 2D half-Cauchy (P5); the even-in-height raise belongs to three unit relations only (P6).
  Nothing killed.
  `sit-plan.md` (+ `runs/sit/sit.py`, `runs/sit/sit2.py`, 14 Oct; Tom: "we should expand the readers situations. to accomodate V2";
  SPN R239): exact (mpmath; Gauss-Newton from 2,000 random starts). Rays from parties at the unit points meeting with
  every pair square meet only at t·(1, …, 1), t = 0 (the reader's home) or 2/(n + 1); with two parties on a whole circle
  through home (P1); a hemisphere reads √π·Γ((n + 1)/2)/Γ(n/2) at once and its reciprocal one direction at a time, π/2,
  2, 3π/4 (P2); P3 killed by my set-up (a 0.1 threshold wider than the 0.095 gap); run 2, P3′: 2 and ½ are (π/2)² and
  (2/π)² times 8/π² and π²/8 (not killed).
  `jay-plan.md` (+ `runs/jay/jay.py`, 14 Oct; Tom: "lean on one paper … and we just build on that", Jaynes accepted; SPN
  R243): exact (fractions; mpmath). What Jaynes 1968 and 1973 prove, first from abstracts and secondary sources (marked
  "(check)"), then read in full once the network access was widened ("Jaynes's text, read": every item stands). The reader's unknowns, attitude θ and size
  κ = V*/H, under turns, rescalings and the exchange: dθ·dκ/κ, Jaynes's location and scale on a circle. Rescaling: only
  1/x, every level ln 2, on a share Haldane's prior (P1); turns: Cauchy(z) carried to Cauchy(g(z)), i fixed by every turn
  and the exchange, the arc's foot Jeffreys's arcsine, the Fisher–Rao length the facing 2θ, the octant's squares
  Dirichlet(½, ½, ½) (P2); the exchange fixes the corner and the median, not the law (Bayes–Laplace, Jeffreys, Haldane
  all fair; ¼, ⅓, 0.42 below t = ¼) (P3); the median of dκ/κ on bounds √(V₋V₊) (P4, OFS Proposition 13); Jaynes's
  Bertrand ½ rederived (Crofton), and from home arcsin(R/2D)/arcsin(R/D), ⅓ on the circle to ½ far off (P5); being
  situated, the measure dx·dy/(x² + y²), log-polar (P6); the drawings V = cH a hyperbolic line, levels its distance (P7).
  Run 1 killed P2 and P5 by my set-up (60-digit quadratures of densities singular at an end); run 2 at 200 digits, nothing
  killed. Run 3 (`runs/jay/jay2.py`, R244): P8, location and scale have two Haar measures (1/a², 1/a), the reader's
  commuting group one (1/λ), the exchange keeping it; not killed. "Since 1973" in the plan: what later work did.
  `wwp-plan.md` (+ `runs/wwp/wwp.py`, `runs/wwp/wwp2.py`, 14 Oct; SPN R245): von Mises's water and wine, 1/3 ≤ x ≤ 3, P(x ≤ 2),
  exact. The literature read first (Mikkelson 5/6, Burock 0.764 via Gerville-Réache, Parker and Jeynes 0.816). Every
  fair law puts P(x ≤ 1) = ½, the corner (P2); one party's unit leaves the powers, the exchange picks dx/x (P1). Run 1
  killed P3: the mean of 5/8 and 15/16 also keeps its value under the unit. Run 2 with Jaynes's restriction rule (one
  law, its restriction the law on the smaller range): only the levels, ln 6/ln 9 ≈ 0.8155 (P3′ not killed). Jaynes's
  unbounded form: 1 − log₂ 3/L on [1, 2^L], the range held the missing number (P4).
  `mgp-plan.md` (+ `runs/mgp/mgp.py`, `runs/mgp/mgp2.py`, 14 Oct; SPN R246): the marginalization paradox, exact (both reasoners'
  likelihoods by quadrature). Stone and Dawid's exponentials, DSZ's change point and normal (μ/σ): agreement only at the
  nuisance's dη/η (P1–P3); the gamma killed P4 (other powers move the prior instead of producing the paradox); Weibull
  P4′ not killed. General: under dη/η integrating the scale out is ℓ₁^(−n) times the ratios' law. Runs take 57 and 35
  minutes.
  `tpi-plan.md` (+ `tpi/tpi.py`, `tpi/catalogue.md`, 14–15 Oct; Tom: "Possibly anytime 2/PI shows up, its the situated
  situation."; "its probably the best clue there is. there are many more examples of 2/PI showing up."; SPN R251): where
  2/π shows up. Twenty occurrences known beforehand and forty-five found by a fresh agent (not shown the predictions),
  each constant computed from its derivation step (63 checks of 62, all match; Wheeler's microstrip not traced).
  Fifty-five come from an even turn read as a shadow or a share (43 explicit, 12 via an equal-spread normal pair or a
  Haar measure). P1 killed by eight: the circle as a shape (semicircle area or arcsine integral: Hertz line contact,
  Wigner, disc capacitance, Sneddon cone, Oliver–Pharr, stress drop, rotational broadening) and one pole (alternating
  permutations); P2 killed (KT's 2 a dimension, the Gaussian beam's a convention); P3 killed (in space: axis shadow ½,
  relative angle π/4, half-angle chord 2/3); P4 not killed. Run 1 had three quadrature set-up errors of mine (P3 killed
  by one). A strong clue for the even turn, not by itself for the situated reader. Run 3 (`tpi/run3.py`,
  `tpi/classification.md`; Tom: "the other definining characteristic of the situated view is V is not known."; SPN
  R252): a second blind agent classed all 65 on where π enters and how each is used. P5 killed (51 of 63 agree with run
  2's routes; six disagreements are the hidden turns, put by my question at their Gaussian or Gamma constant), P6 not
  killed (all seven shape entries fix their extent in advance: V known), P7 killed the other way (13 of 51 turn formulas
  infer an unknown, 4 of 7 shape ones). The marks sort derivations, not uses; the best cases are turn formulas reading a
  missing whole through a shadow or a sign. Run 4 (`tpi/run4.py`, `tpi/classification-q3.md`; Tom: "there also needs to
  be a sweep, not ust an equation."; SPN R253): the same classifier asked whether the angle is traversed in order, held
  at once, or not traversed. P8 not killed (no shape entry or identity has a sweep); P9 killed: only the averaging AC
  meter and the relay's describing function carry all three marks, the inner reading as an instrument; ten if a
  population held at once (the parallel reader) counts, which is Tom's to rule. Then Tom: "2/PI  is needed to turn the
  arc into the chord, you want remove the curve and ge the straight line for some reason." (SPN R254): OFS §3.4 read
  the other way (the line of 1 over the arc of π/2); a reading, untested, covering the four forms and the shape group
  (a semicircle's area is ½·r·arc), KT, the Gaussian beam and the pole left over; Claude's candidate purpose a mean
  (the readings v/h have none, their shadows 2/π). Run 5 offered, not run. `tpi-report.md` (15 Oct; Tom: "wrie. a report. Maybe a sweep is
  the better clue, there needs to b a horizon and a sweep over it.."; SPN R255): the four runs and R251–R254 in one
  place, the 65 with their marks; the suggestion read as OFS Theorem 6(e) (a fair sweep reaching the horizon: median at
  the corner, no mean, on every path; 2/π only the circle's), its unbounded face classical (lighthouse, resonance,
  the ground from a height, inverted parallax); a horizon test proposed, not run; open: which horizon, populations,
  whose sweep. Run 4's counts corrected (the 13 equations are among the 30 not traversed). Its §7 (SPN R256; Tom: "where is the
  cauchy in the light house, where is the removal of the scale?"): (x − α)/β = tan θ; the scale removed within each flash
  (the path cancels from its two legs, OFS Theorem 6(a)) and found again at the corner by the shore (half the
  interquartile range), never by the mean; the straight shore makes the Cauchy; the lamp situated, the shore not. "V = H
  on the beach" (SPN R257; Tom: "can we show that V = H in the ligiht house metaphore?"): isotropy draws it for the lamp
  (Proposition 3(e)); the shore tests it with one outside amount (Proposition 5(d): read on a ruler c times the sea's,
  P(R ≤ r) = (2/π)·arctan(cr), the corner only at c = 1); a plate carrée chart is c = sec(latitude), Mercator's c = 1;
  c (a stretch, required 1) kept apart from κ = β/H (a zoom, free). Then Tom: "all we need for this paper is to complete the well
  known metaphors of the mercator and lighthouses. If we can show that V must equal H in those to situations, that's
  enough for this paper." (SPN R258): moved into OFS Proposition 5(f), (g) and SPN §2.1 (see the OFS entry).
  `hzt-plan.md` (+ `plans/hzt/`, `runs/hzt/hzt.py`, 17 Oct; Tom: "1,2,3"; SPN R340): the horizon test proposed in
  `tpi-report.md` §6.5, the unbounded face. 58 occurrences of the Cauchy and its kin gathered by a fresh agent
  (`runs/hzt/neutral-list.md`, its own knowledge, DOIs unchecked) and classified blind (`runs/hzt/classification.md`). H1 killed:
  a sweep reaching a horizon in 12 (4 explicit: the lighthouse, the stereographic circle, cot 2Θ, the combination test;
  8 hidden), none in 46 (33 even on the classifier's alternatives); the commonest origin a pole a half-width off the
  line (29), then stable sums (7). H2, H3 not killed (held 8, traversed 1; the observer's own sweep in none). H4 not
  killed (half within a half-width, 45° there). H5 killed in its letter by the two laws on a circle (wrapped Cauchy,
  Fabry–Pérot), where the horizon closes and a mean returns. Every computable law matched (run 1's oscillatory
  quadratures failed by my set-up, run 2 by quadosc not).
  `rho-plan.md` (+ `runs/rho/rho.py`, 17 Oct; Tom: "the cauchy density setting is interesting", then "yes"; SPN R344): OFS's
  two ρ joined, exact, nothing killed. A shape ln r = a₀ + τ·f(θ) laid along its outline is the density
  ρ(θ) = √(r² + r′²)/max on the unmoved addresses (draw's SMP lab knew the identity); the strength τ is the density's
  departure from constant, the circle the one shape with it constant; a₀ cancels; the median moves by
  (τ/2)·[∫_{π/4}^{π/2} f − ∫₀^{π/4} f] to first order, only by the exchange-reversed part; r or r² as payload once or
  twice over; ln ρ returns the modes to O(τ²). OFS "A shape's outline is such a density", after Proposition 5(d).
  The strength is not a level of detail (R345; Tom: "this is different than level of detail"): τ scales every mode
  together, a level of detail keeps the broad modes whole and drops the fine, set by the addresses spanned (OFS §7.4).
  And (R346; Tom: "the reader can't have any impact on the world, only writers"): the strength is the world's, changed
  only by writing; the level of detail is the reader's, so it cannot stand in for the strength.
  Since R347 none of this is in OFS (ρ removed); it stays in the plan and SPN.
  `rsh-plan.md` (+ `runs/rsh/rsh-run.mjs`, 17 Oct; Tom: "Let's create a new lab that recovers 3d shapes", "in levels application of
  games.html"; SPN R348): draw's RCC and UDV in three dimensions, the lab in reportbase/games' Levels (`LEVELS_APP`, menu
  "Recover a body", hook `_debug.recover(idx, k)`), driven from here in headless Chromium. One reader at a body's centre
  reads the sweep's own [h : v : v₂], the same for every body, the census one sphere; three readers inside, directions only,
  give the body to 10⁻¹³ in |AB|, stretch included; |AB| gives the size; k moves nothing. Nothing killed but P3's census
  clause in its letter (the Fibonacci lattice's own 4.5·10⁻⁵, my set-up). `recover.html` shows it (R349).
  Runs 2–3 (`runs/rsh/rsh2.mjs`, 17 Oct; SPN R350, "many 3d objects at once"): 40 bodies in one wedge (d 4 to ~26,000, 12
  planted behind others), three readers B = 1 apart, pixels ε on a flat screen. Run 2 killed by my code (a body moved to
  4d, not 2d; 64 steps along a long segment stepping over far bodies; normal equations squaring the conditioning; an
  index). Run 3: the census paints breadth over distance (unchanged by k or by moving a body out at its size times as
  far; solid angle 1/d² to 0.02%), occlusion orders and never sizes, ε = 0 places every point in |AB| to 3·10⁻¹² at
  every d (no bands), on pixels shape ∝ εd²/B (e_s ∝ d^1.9), place well past it, rays past ~B/ε; occlusion orders far
  pairs the centroids lose; 11 of 40 bodies hidden by others. P7′(d) killed by the relief (the cap law (1 − r/d)/2 only
  for the broad form, `runs/rsh/rsh3-p7d.mjs`); P8′–P10′ not killed. `recover.html` step 6 shows it.
  Run 4 (`runs/rsh/rsh4.mjs`, 17 Oct; SPN R351, "is it using cauchy inscribed reader?"), nothing killed: one reader sweeping the
  whole wedge evenly (2¹¹ × 2¹¹ addresses even in azimuth and height) keeps v ≤ h ½ and the near field ⅓ with any bodies;
  each body's share × π/2 its solid angle (0.16%); the met addresses' median 0.587 for run 3's field, 0.5000 mirrored;
  equal-angle pixels' shape errors 0.78–1.09 of the flat screen's. `recover.html` step 7 shows it.
  `mon-plan.md` (+ `runs/mon/mon.mjs`, 17 Oct; SPN R352): one moon, detected by the inscribed sweep, painted by the central.
  Run 1 did not run (my path never came within 12). Run 2: M1 not killed (no detection moves under k), M2 killed (ω to
  0.25%, but τ off 9%, β 2.4°), M3 not killed (the painting R/GM exactly, 0.58 painted over the pass, 0.48 at once), M4
  killed (distance 5.5% with R̄ carried in); post hoc (`runs/mon/mon2-smooth.mjs`) a smooth moon passes all (τ 1.2%, distance
  0.05%): the relief's turning profile enters the share, so detections alone cannot tell approach from turning, and the
  amount carried in must be the silhouette's breadth. `moon.html` shows it.
  `sky-plan.md` (+ `runs/sky/sky.mjs`, 17 Oct; SPN R353, "the next test is a sky of 40 moving bodies"): 40 moving Levels
  bodies (4 crossing pairs), one sweep of the whole wedge (2048², a sub-cell body lighting its centre cell), patches as
  8-connected groups, a gated nearest-neighbour tracker on detections alone. Run 1: S1 (scaling), S4 (no wrong or missing
  clean–clean link of 898; identity lost only at touches) and S5 (10 sub-cell bodies one cell, one track) not killed; S2
  (ω 2.9%) and S3 (τ 6.8%) killed: post hoc (`runs/sky/sky1-posthoc.mjs`) the cells' scatter, which τ carries in proportion to
  |τ|, and the relief's turning profile for large patches' ω.
  `lom-plan.md` (+ `runs/lom/lom.mjs`, 17 Oct; SPN R354, "focus on cauchy to see if our cauchy insights have anything new to say
  about classical results"): looming as a ratio, τ̂ = 1/r̂ on a smooth sphere's share, 4,000–40,000 repeats per τ = 10 …
  10,000. Run 1: L1–L4 killed (the median identity fails across r̂ = 0; my straight approach's t³ term); post hoc
  1/median(r̂) reads τ within 2.5% at CV 2.5, median(τ̂) 73% short. L5, the verdict, not killed: classical (Geary, the delta
  method, Lutz–Kelker, Bailer-Jones); the framing restates it (one direction [r̂ : 1] on the projective line, the median
  taken on the chart whose cut lies outside the readings).
  `cfh-plan.md` (+ `runs/cfh/cfh.mjs`, `runs/cfh/cfh1-posthoc.mjs`, 18 Oct; SPN R355, "it is possible to have both?"): the central sweep
  earned from home, on MON run 2's moon. Run 1: ranging (an amount per address, the signal's speed the bridge) gives the
  face exactly with the centre given (C1 killed by my 2°, the address spacing) and to 4% rms with the centre fitted (C3), and
  writes distance and speed to 0.25% (C2); silhouettes alone, the visual hull, contain the body and are tight on the rim to
  about a cell (C4 killed by my 3%, a cell at the far ticks), with none of the face elsewhere; from detections alone 0.57 on
  the rim (C5); unmoved by scaling (C6). The inscribed sweep alone earns the rim's outline, not the central painting.
  `wrd-plan.md` (18 Oct; SPN R357, "it may be important if this is what readers actually do, not engineerd to do."): what
  real readers do. Ranging by an emitted signal is writing, every range off by held speed / medium's speed. On Amichai et
  al. 2021 (bats in heliox, 10–27% faster sound): run 1 (the text) every level read closer, no recalibration, the speed
  held innate; W1, W2 untested in letter (no perceived distance with an interval), W3 killed at 27% (lift); the paper's
  "equivalent ∼95 cm" is 1.3·(1 − 0.27), the echo gives 1.024 m. Run 2 (the factor from Dataset S1, predictions committed)
  not run: PMC's file link is behind a proof-of-work page, pnas.org unreachable; Tom could supply the file.
  `sum-plan.md` (+ `runs/sum/sum.py`, 18 Oct; SPN R358, "cauchy is address, not payload … that is everything"): a sum of
  Cauchys read as addresses. The guess (tangent addition) withdrawn before running (scale 1 against the sum's 2). A sum is
  a relay of standpoints: a uniform turn from γ₁ + γ₂ landed at height γ₂ and turned again lands as one turn from
  γ₁ + γ₂; the heights and feet (m + iγ) add, the sum stays a direction. Run 1 killed by my tolerances (under the
  sampling error); run 2 (in standard errors) nothing killed; the stable limit's turn is Spitzer's Brownian landing.
  `adr-plan.md` (+ `runs/adr/adr.py`, 18 Oct; SPN R360, "cauchy addresses are robust, can be combined, they are a kind of
  primititive"): the address as a primitive, z = m + iγ (foot and height). Run 1: combination linear in z, Möbius maps
  move z, the distance hyperbolic (its unit along the height the level, ln 2 a doubling), the height a built-in level of
  detail (mode k kept while kγ < 1), relays grow linearly and averaging gains nothing; A2(c) killed by my reasoning (the
  quartile read survives a Möbius pole, consistent for g(z); unlike LOM's normal amounts, which lost 73%).
  `tim-plan.md` (+ `runs/tim/tim.py`, 18 Oct; SPN R361, "How does cauchy handle time."): exact and seeded, nothing killed. Time
  turns z (e^{izt}, the Lorentzian a damped phasor), raises the standpoint (C(0, t)), and the clock is hidden (Spitzer's
  landing the same at every Brownian rate, the passage times as 1/D, no mean); order and ratios free, durations amounts,
  a speed the bridge. Real data, one pair: Na D2's width by spectroscopy (Oates et al. 1996) against its decay in time
  (Volz et al. 1996), Γ·τ = 1.0010 ± 0.0025. draw's REC known beforehand.
  `rea-plan.md` (18 Oct; SPN R362, Tom: "Every previous cauchy based conclusion is now suspect, at a miniumum. Those results
  will have to be re-analyzed"): the re-analysis's first pass on HZT's 58 entries (claim, layer, turn, amount, impact U/R/D/F,
  test), a blind classifier and Claude's check; predictions E1–E6 first. Theorems and measurements stand; conclusions about
  the payload drawn from the Cauchy are suspect (Claude's "the system's own" for resonances withdrawn: the phase's turn).
  R362 also: the clock is the head's rate ω, which cancels from every reading; the height γ is not a rate; a speed on the
  line is γω.
  Run 1 (`plans/rea/classification.md`, blind, then checked): U 25, R 31, D 2 (H53 Lévy foraging, μ = 2 the law of
  uniform headings ended by edges; H54 seed dispersal, the scale the release height), F 0; E1 killed in its letter (H52 has
  no Cauchy), E3 killed, E2, E4, E5 not killed, E6 undecided. Next: the D entries' sources and tests, and a second list
  aimed at conclusions about the payload.
  R363 (Tom: "Regardless, any cauchy based result will have to be reframed"): every Cauchy result restated whatever its
  class, as address, turn, standpoint z, payload and the result; `plans/rea/reframed.md` for the 58 (widths are heights, a
  rate; strengths the payload; a reader's scale is H; breakers amounts entering).
  R364 (Tom: "the impact might minor … that kind of conclusion can only be from the community itself. Lets just keep this
  in our pocket."): OFS makes no claim about other work's results or their impact; REA stays in the plans and SPN.
  R365 (Tom: "Lets not worry about phsyics in this paper. but add any useful comments from chatgpt to our pocket."):
  `plans/rea/linewidth-note.md`, the attribution as the error (numbers kept, attribution corrected), ChatGPT's comments
  (generate or reveal; reconstruct the inference), the pole revealed and the Lorentzian its trace on the reader's line;
  the run not taken.
  `onl-plan.md` (25 Oct; SPN R488; Tom: "its interesing to frame a dynamic array as a situated observer.", then "yes"):
  online decisions read as the reader's geometry, the offline optimum the writer, a dynamic array a writer of its past and
  situated about its future. Claims: a sunk-against-committed worst case reciprocal-symmetric in one ratio, so the corner
  (ski rental, the cow path's 2); an unknown scale gives the levels; the thumb (H its writer's name, R1633), absolute inside the corner and relative
  past it (the additive α and ratio c). Predictions O1–O7 (exact, `runs/onl/`) and a search S1–S4 written first. Run 1
  (SPN R489): O1–O5, O7 not killed, O6 killed by its array clause (copying alone has no corner; both sides must be
  priced); the search found Gal's theorem (claim 2 classical), online bidding's 2 + r + 1/r unnamed, the unit's necessity
  explicit; the reciprocal form across problems and the near/far reading not found. Two readings of known results.
  Carried in (SPN R490; Tom: "yes, add it."): OFS Appendix A "Online decisions" and the CS companion §6 "A writer of its
  past, situated about its future", not OFS's body. Removed (SPN R494; Tom: "also it seems like a writer thing not a
  reader thing", "remove them from the papers and into a note."): the online player counts amounts, a writer with one
  unknown amount; the text kept verbatim in `plans/onl-skt-note.md`.
  `skt-plan.md` (25 Oct; SPN R492; Tom: "what data structure is best fit for situated reader and unsituated writer", then
  "yes,write the plan"): the writer's dense array over a known extent against the reader's claimed one design
  ⌊K·F(x/H)⌋ (the turn, the lay = HdrHistogram's and the float's layout, DDSketch's logarithm), fixed K, order per cell.
  Predictions K1–K7 (seeded streams of unknown scale, K = 256) and a search T1–T4 written first. Run 1 (`runs/skt/skt.py`,
  SPN R493; Tom: "yes"): K1, K2, K3, K5 not killed (HdrHistogram's index the float lay's floor form exactly, its gap
  0.0860713 of a doubling; scaling separates the columns as their F says; the writer right only with X moved); K4 killed in
  its quartile clause, K6 (the minimax best H ×1.7 to ×1175 off the geometric middle) and K7 (the turn's midpoint mean
  settles, its horizon cell capping the tail) killed: the turn's horizon representative is a second choice beside F.
  The search: circllhist (2020) the nearest prior work (one binning theory for HdrHistogram and DDSketch, floats as
  log-linear bins); t-digest's family on the rank; known against unknown universe already a survey axis (T4 half killed).
  Then (SPN R494; Tom: "it seems like a writer thing not a reader thing"): a sketch bins amounts against a chosen unit, a
  writer's act; a reader's structure is indexed by direction. Never in the papers; `plans/onl-skt-note.md`.
  `unr-plan.md` (+ `runs/unr/`, 26 Oct; SPN R509; Tom: "thats an interesting result considering our ofs paper.", then
  "yes"): *The Unit Rule*'s landmark race tested against OFS. Five carries (unit rule, median of three, additive and ratio
  trends, a blend) on noise-free streams under gaps; run 1 killed by floating-point ties, my bounds and my scoring window
  (Q6 at keep 0.2 in its letter); run 2 at 60 digits nothing killed: each carry's turns unchanged by exactly the maps of
  the payload its reference commutes with (U and M every increasing map, Tr powers, Ta and E neither; all kx), every U
  flip within its turn's two received intervals. Theorem 6(c) in a stream. Run 3 (R510), noise and a threshold: an order-only
  debounce keeps every increasing map with noise and makes false turns as noise grows; a threshold in levels keeps kx
  only, one in amounts neither; R4 killed by my false-turn count (cumulatively none at T ≥ 5σ). Run 4 (R511), a recorded tide (NOAA verified six-minute
  water level, September 2026, San Francisco and Boston, two datums; sha256s in the plan): the split held exactly (order
  unchanged by datum, feet and a cube; amounts keep the datum, levels keep the unit); order alone exact and earliest where
  the tide outruns its wiggles (Boston at 6 min, both at 18); V3 killed by Boston, V6 by my set-up, V7 by my reasoning.
  Run 5 (R512), five stations' one-minute water level read every 1–30 min, the window of exact rates predicted from the
  record first: right where the noise holds its direction (Honolulu, Los Angeles never exact, San Francisco from 20 min),
  4–5 times too slow where it is new every minute (Seattle, Boston exact from 6 and 5); W2 killed by my set-up (a turn
  before any look); °C to °F, only order keeps the turns.
  Run 6 (R513), a persistence rule fitted on September, tested on August: not separable even in fitting, X1, X2
  killed; each station's behaviour stable across months; post hoc the 10–60 min band over the tide's sharpness orders them.
  Run 7 (R514), that band rule fitted on September and August and tested on July at ten stations (five new): class right
  9 of 10, the starting rate within 2× at all 5, Spearman 0.93; Y3 killed by one late report at one Juneau offset.
  `grs-plan.md` (+ `runs/grs/`, 26 Oct; SPN R515; Tom: "are you familiar with the grassmannian.", then "yes, check
  k = 2"): readings are Gr(1, n), its uniform measure the Cauchy family det(I + XᵀX)^(−n/2); run 1 at k = 2, nothing
  killed: invariance exact to (2, 5); Gr(2, 3) the wedge by duality; Gr(2, 4)'s exchange X ↦ X⁻¹ puts the tangents'
  product's median at 1; every entry of X Cauchy; det X (Plücker p₃₄/p₁₂) corner at 1 but the diamond's ½(1 + |r|)⁻²;
  near field (1 − π/4)/2 each side, straddling π/4; Gr(2, 5) the corner the product's lower quartile. Not in OFS.
  Run 2 (R516; Tom: "1"): Gr(k, 2k) to k = 4, nothing killed: angles' density ∏|cos²θ_i − cos²θ_j| at every k; π/4
  proved (∫∫|cos x − cos y| = 4 − π); entries Cauchy at every (k, n); all angles inside ½, ½ − π/8, (π − 3)/(4π),
  19/256 − 3π/128; the corner the product's median wherever n = 2k, 0.228 in Gr(3, 7).
  Run 3 (R517; Tom: "find the. general formula"): the count's law a ratio of Pfaffians (de Bruijn), Σ P_j z^j =
  Pf A_k(z)/Pf A_k(1); P_in(k) exact to k = 8 (ℚ + ℚπ even, ℚ + ℚ/π odd), 2^(−k²/2) to leading order (log-gas; fitted
  0.346595 against ln2/2), nothing killed.
  Run 4 (R519; Tom: "2,1,3", the linear term): −ln P_in = (ln2/2)k² + ln(1 + 1/√2)·k − 0.2674 + 0.089/k, no ln k; b derived
  (entropy (ln 2)/2, the weight ln(1 + √2) − ln 2) after run 3's fit was seen, found to 4·10⁻⁷; a slip in one integral caught
  by the check (void by the letter, reported as run); 300 digits ample (the 1,400-digit route stopped).
  OFS Appendix A "Planes of directions" (R518) states it: the corner from the exchange, the Cauchy from directions.
  `cca-plan.md` (+ `runs/cca/`, 26 Oct; SPN R520; Tom: "do a deeper dive into a classical result that sees it as payloads, and
  follow their logic all the way to their conclusion … when it is actually addresses."): canonical correlation analysis
  (Hotelling; Wilks' Λ; Bartlett's χ²) step by step. The r_i are cosines of principal angles between the two data planes:
  every amount cancels (C1′, 60 digits; C1 killed by my float tolerance), the null the uniform Grassmannian (C2), noise
  "sharing over half its variance" 89–99.95% at N = 2k + 1 (C3), Λ against ∏ r² at the corner only when N − 1 = p + q
  (C4), r = 1 forced past p + q > N − 1 (C5), association an angle (C6), Bartlett's χ² the horizon's chart (C7).
  "Shared variance" reads the foot cos² θ, a direction, as an amount. A reading; not in OFS (R364).
  `flr-plan.md` (+ `runs/flr/`, 26 Oct; SPN R521; Tom: "why do they think cauchy creates a mean?", then "yes"): Fieller's
  theorem for a ratio of means, nothing killed: the set is the cone from home tangent to the confidence ellipse, one arc on
  the circle of directions; the "exclusive" set the arc through the slope chart's ±∞ (a third of random cases); the whole
  line exactly when home is in the ellipse, set by the distance from home alone; the delta interval 0.99 → 0 toward the
  vertical, alike at every direction in the angle chart. A reading; not in OFS (R364).
  `wht-plan.md` (+ `runs/wht/`, 26 Oct; SPN R522; Tom: "so whitening is setting V = H", then "do the whitening test"):
  on UCI Wine and Wisconsin Diagnostic (sha256 in the plan, not committed), c = σ_j/σ_i places every pair's raw median
  ratio (corr 0.999) and standardizing puts it within √2 of the corner (W1; exact at every correlation for a normal
  pair, W0); the long axes take raw PCA over, none standardized (W2); W3 killed: nearest neighbours not placed by c alone.
  Carried into OFS (SPN R523; Tom: "add it to ofs, with classical examples."): §5 "Already drawn, under other names" and
  Appendix A "V = H under other names" (standardizing, whitening, PCA and CCA, Mercator and the lighthouse, banking to
  45°, square pixels and stereo pairs; skipped on purpose where amounts are read).
  Then (SPN R524; Tom: "if a reader does not use V = H, why? could he deciede not to do that"): OFS §5 "Can a reader decline
  V = H?": not really (3(g); the exchange); a departure is writing, uncalibrated, the estimate taken for the drawing, or no
  turn, each with its signature.
  Review 29 (SPN R525; ChatGPT's referee report of the 23 Oct draft, 7.8/10, `plans/ofs-review-29.md`; Tom: "Yes"): V = H
  stated as conditional uniqueness beside "Working back from the Cauchy"; the domain/value novelty in "The separation,
  in brief"; the logarithm's conditions named up front; a finite K not lossless (sharing an address, one payload);
  universal wording scoped; §5's "decline" paragraph scoped to a reader whose sweep is a turn.
  Review 30 (SPN R526; a fresh referee review of version 42, `plans/ofs-review-30.md`; Tom: "yes"): Proposition 12's
  "exactly" corrected (total and centroid exact, the arrangement in the spread and higher moments, one payload at the
  centroid an approximation); §6's (S) on x = d/H; address, landing point, payload in §4; a fixed K a capacity model.
  Then (SPN R527; Tom: "they have absolutetly no connection whatsoever"; "Unless it is not clearly distinguished, there
  can be no other conclusion."): §7.2's "in this construction" withdrawn; address and payload share only the landing
  point, nothing passing between; "Why the distinction has to be stated" (an unmarked number holds both as one; a
  statement about the representation, not about anyone's intentions or results).
  `bpi-plan.md` (+ `runs/bpi/`, 27 Oct; SPN R528; Tom: "are you familiar with Buckingham pi theory", then "yes"): exact.
  With one base unit the π groups are exactly the wedge's directions (B1); the dimension matrix's rank r the amounts to
  carry in, r − 1 independent leaving one family (B2′; B2 killed by my set-up); no law on the groups (B3); one wedge per
  unit only when each quantity has one base unit (B4). OFS Appendix A "Buckingham's π theorem" (§9).
  `tower-note.md` (27 Oct; Tom: "When I think situated geometry, I think a tower of ratios, and as i move around, new
  ratios are added and old ones are removed."; "create a note that we can iterate over … would it be possible for a reader
  to build with ratios only, and not care about writing."): a working note, a reading. Two towers (scale: links; time:
  legs), addresses churning and links standing, steps adding links, loops checking them; a lone reader builds with ratios
  only, writing needed only for an outside amount or a reader with nothing in view in common; classical anchors (Euclid V
  and Eudoxus, Descartes' unit segment, Thales, Klein and Kendall, bearing rigidity, SfM scale drift, cycle consistency,
  Kuipers, bees and ants), citations from memory until checked. Tested by `twr-plan.md` (+ `runs/twr/twr.py`, SPN R532;
  Tom: "run the test"): runs 1–4, T1, T2′, T3 (b), T4, T6 not killed (the map exact in the first leg, links standing
  while every direction churns, pieces rejoined by one shared thing, writing needed only for seconds); T3 (a)'s second
  clause killed by the walk; T5 killed by my least squares (scale flips) and then my random-walk model (median: drift
  i^0.26; closure as a bridge in its bands). Run as `python3 runs/twr/twr.py 60 8 median`.
  §2½ (Tom: "each system is self defined by its own ratios … they are their units, based on its constraints."): a system's
  module, its constraint's ratios, one written amount. `mod-plan.md` (+ `runs/mod/`, SPN R529; "yes, work out the exact
  cases"), exact on Wikipedia's tables (sha256 in the plan): paper (√2, all 66 A/B/C sizes from three amounts and the
  halving rule; halving r ↦ 2/r with √2 its corner), Renard (no amount; 8 of 10 R10 values 2^i·10^j), music (modes,
  equal steps from twelve keys, concert pitch the amount), threads the counter-case (P ∝ D^0.79, a table of amounts
  between levels). Runs 1–2 killed by my code, run 3 not.
  §2¾ (a pasted passage on building without a blueprint), then **the spine** (SPN R530; Tom: "my goal is to use this as
  the papers spine. to make the point that ratios work just fine, but for sophisticated intricate systems, a blue print
  provides new capabilities, but not strictly necessary."; "yes, proceed" to `plans/ofs-spine.md`): OFS §9 "What a
  blueprint adds" opens with "Ratios suffice" and the six capabilities (the size, meeting out of view, sums of amounts,
  the join, before the thing, completeness stated), each with the result showing no reading supplies it; §3.8 "The one
  number a blueprint adds"; "lacks" measured from the reader's side; abstract, §1, Results; Appendix A Euclid V,
  Descartes's unit segment, ISO 216; the CS companion's §10 likewise. Keep OFS saying the blueprint is a capability, not a
  condition, and nothing against the writer or the number line (R478); claims about real builders stay in the note.
  A seventh capability (R531; Tom: "the number line keeps the far field proportional. which is useful when there is no
  agreement about what the near fields extent actually is."): a far field kept in proportion, common to readers whose
  corners (H) differ, since the number line has no corner (Proposition 14).
  **The reader has only its one length (the thumb, R1633); OFS archived again, a new OFS** (27 Oct, SPN R533; Tom: "The reader has no concept of V,
  let alone c. It only holds H. V is only known if you hold both hemispheres. So the reader creates circles without V,
  only H."; "now is the time to rewrite the OFS paper with this new insight througout. Archive the current paper"):
  the reader's one length (the thumb; H its writer's name, R1633), turned uniformly, traces the circle because the length is fixed, and the turn's readings
  are the Cauchy, the measure of the addresses the one-length turn makes. V and c (V = cH) are a writer's; V = H is the
  writer's name for the reader's circle, never something the reader draws, sets or chooses ("V = H is still a choice"
  is a writer's objection). Proposition 3(e), (f), 5(d), (f), (g) concern drawings with two axes (a page, a shore, a
  chart, an instrument), where c is real and c = 1 has the reader's circle; 3(g) is the reader's own derivation. OFS as
  of 27 Oct morning is frozen as `papers/observation-from-somewhere-record-2.md` (**a frozen record, never edited**,
  like the first record); the new OFS rewrites (P0), Proposition 3 and §5 ("The order of the chain", "What V = H
  names", "One choice, and two numbers that are not the reader's", "Where c ≠ 1 comes from"), and every "the reader
  draws V = H" elsewhere; §12.2 question 6 is dissolved for readers (open: whether a reader's sweep is a turn, whether
  its instrument imposes a c). No mathematics changed. The CS companion matches. Outline `plans/ofs-only-h.md`. Entries
  above that say the reader "draws", "sets" or "assigns" V = H describe the text before. The demos' visible wording
  followed (27 Oct, Tom: "update the demos"): `sphere-cube.html`, `wedge.html`, `room.html`, `room-walk.html`,
  `mountain.html`, `h-chain.html`, `zoom.html`, `one-read.html` (the slider "a page with v drawn at c times h", the button
  "c = 1, one length"), `array-sweeps.html` and `demos.html` now say the reader holds one length and every party is a
  share of it, V = H the writer's name; hooks, params, ids and file names kept. The page entries above describe the
  older wording.
  Review 31 (27 Oct, SPN R534; ChatGPT, core 9/10, `plans/ofs-review-31.md`): the quarter turn's law is the half-Cauchy
  (median at the corner), the standard Cauchy only signed over two quadrants; the chain's ingredients named (H the
  length, the turn the circle, s = v/h the reading, the uniform measure the law); V = cH other external drawings, never
  the reader's choice. OFS and the CS companion.
  Review 32 (27 Oct, SPN R543; Gemini, a chat session pasted in eleven parts, `plans/ofs-review-32.md`, checked in
  `runs/ofs/euler.py`): 3(g)'s group law as Cauchy's exponential functional equation, e^(iθ), the central point
  (h + iv)² = e^(2iθ) landing +1, i, −1 (Euler's identity at the horizon), and grafts for the abstract, Results, §2, §4,
  §5, Appendix A and the notation. The mathematics checks; most of it is already in OFS (§4's landmarks in words). Not
  taken: "one length forces c = i" (the return gives the imaginary rate, not the absence of V; review 31's concern 2),
  its H(x + y) and c = i (clash with OFS's H and c), "Cauchy's name twice for one reason" (false), a symbol-by-symbol
  reading of e^(iπ) + 1 = 0, front-matter grafts (R480). Proposed E1–E4 (an Appendix A entry on Cauchy's equation
  twice, one clause in §4, a slip in OFS's Cayley entry: "the image of home" for "of zero", Cauchy 1821). Made (SPN R544; Tom pasted Gemini's reply approving E1–E4): OFS Appendix A "Cauchy's functional
  equation, twice", §4's clause, the Cayley entry fixed, Cauchy 1821; E1 and E4 in the CS companion.
  Review 33 (27 Oct, SPN R546; ChatGPT, a fresh referee review, 8.6/10, `plans/ofs-review-33.md`; Tom: "if you agree,
  make the small proposed changes."): no errors; three scoping edits: Theorem 6(a)'s cancellation an identity about the
  stated representation (the address reading ours, an instrument's arrivals its own question); "for free" in §1 and §2
  given the one length and the uniform measure (§12.4); Theorem 6(e)'s condition a density ≥ f₀ > 0 on (0, δ). The CS
  companion carries the first and last.
  Review 34 (27 Oct, SPN R547; ChatGPT on Euler, `plans/ofs-review-34.md`; Tom: "yes"): Proposition 3(g) names
  continuity; Appendix A's Cauchy entry keeps apart the assumed (continuity, composition, return), the derived (the
  imaginary rate, the inner product, not assumed, Euler's form) and the reading (i the generator of the reader's
  returning turn); Euler used, not derived. Both in the CS companion.
  Review 35 (27 Oct, SPN R548; Gemini as a skeptical referee, `plans/ofs-review-35.md`; Tom: "yes"): Appendix A's 1853
  Bienaymé sentence cites Stigler 1974; §6 opens on x = d/H; after 3(g), the sphere's case needs the sweeps together
  bounded (a compact group), since sweeps each returning in their own inner product can compose without bound
  (`runs/ofs/compact.py`). The last also in the CS companion.
  Review 36 (27 Oct, SPN R549; Gemini's audit of the CS companion, `plans/ofs-review-36.md`; Tom: "yes"): the
  companion's §2.1 no longer gives the reader a V; one sign for the bracket D (§2.4, §3); §6 defines the central sweep
  (φ = 2θ, Euclid III.20); §1.5 in section order.
  **A submission version** (27 Oct, SPN R550; Tom: "go with suggestions"): `papers/ofs-submission.md`, *Addresses Given,
  Payloads Met*, about 9,300 words, drawn from OFS under R421 (OFS stands where they differ; a change goes into OFS first
  and is carried out to it). Outline, decisions and the proposition mapping in `plans/ofs-submission-outline.md`. For a
  mathematics or probability journal; author Tom Brinkman, AI assistance disclosed; OFS cited as the long version.
  Review 37 (28 Oct, SPN R551; a consistency audit pasted by Tom, `plans/ofs-review-37.md`): the CS and OFS items were
  already made (R548, R549); the physics companion's h and v the reader's shares of H, its central point as OFS §4, "the
  parallel reader's bell" retired, the weak value in ⟨σz⟩, and its data sources cited (ESA 1997, Smart et al. 2021,
  Tully et al. 2023, Hubble 1929, Henderson 1975).
  Review 38 (28 Oct, SPN R552; a fresh referee read of the submission alone, 4/10, `plans/ofs-review-38.md`; Tom: "yes,
  go with your recommendations"): OFS first, then the submission and CS companion: the corner fixed by the exchange
  (§4's heading), address statistics those commuting with increasing maps, the signed reading's closures scoped, 13(c),
  11(b), 6(e) and the half turn's landing point fixed; the submission's capped chart named, its terms defined, its venue
  a foundations of probability journal.
  Review 39 (28 Oct, SPN R553; a second fresh referee read for a foundations of probability journal, 4/10,
  `plans/ofs-review-39.md`; Tom: "yes, go with your recommendations"): "Uniform in what" after "Working back from the
  Cauchy" (the reader's parameter the flow's t, the c = 2 laws a writer's page's); the address law Jaynes's (1968)
  invariant measure m(x), a reference measure (OFS §2, submission, CS companion); related work on Bertrand and
  indifference; the rule a reading, not a test.
  **A reading paper needs its background** (28 Oct, SPN R554; Tom: "this is a reading paper, not an original math
  paper, it needs more background, context and discussion of the potential impact of the new framing."): OFS §1 and the
  submission's §1 open with how the Cauchy is usually read (five readings, each correct on its own terms), the
  indifference and Bertrand debate, and what the readings share (a law of what is measured) against this paper's (Jaynes's
  m(x), the reference measure of the reader's directions). Next: worked cases of what the reading changes, then a
  discussion of consequences. The lighthouse and Mercator stay out of the submission.
  Then (R555; Tom: "proceed"): OFS §7.2 closes with "What the reading changes" (water and wine, the marginalization
  paradox, Bertrand from a standpoint, directions read by their order) and §12.1 with "What would follow" (consequences as
  questions, and the test that can fail: a Cauchy-type law with no turn to be found); both in the submission.
  Review 40 (28 Oct, SPN R556; a third fresh referee read as a reading paper, 4/10, `plans/ofs-review-40.md`; Tom:
  "yes"): "directions have no sum, so no mean" corrected (the chart's); "What is observed, and what the reading
  predicts" after the worked cases (the observed law the turn's weighted by the spread of what arrives, in words, no ρ;
  the test that can fail); O(2) for unimodularity; "invariant measure", not "reference measure".
  A case in data (R557; Tom: "yes"): LIGO open data (LGO) after "What is observed": the amount's tail a t and a
  transient, the Cauchy in the direction [H1 : L1]. Then R558 (Tom: "Lets relax the know physics rule"): OFS may draw
  on physics and data; no new physics claimed; the data tests may be redone blind later.
  Then (R559; Tom: "yes add them") two more cases in data after LIGO: the quasar dipole (EBD) and one photon at a
  time (WVP), each sorting address from payload.
  LGO run 3 (R560; Tom: "fix the errors and design and run the test"): predictions committed before the data; on
  two new segments every prediction held, the angle's departure from uniform reproduced from each channel alone (an 8 s
  shift) to 0.0001. The fourth referee read's errors fixed (the angle near uniform, not uniform).
  **The paper is the why** (R561; Tom: "we are explaing why what they are doing is correct, take the median. Our paper
  is the why."): "What the paper is for" in §1 (practice already takes the median; the paper says why, and when it
  stops being right) and "Two tests" (scale the world: reading or writing; change what arrives: address or payload),
  OFS §9 and the submission's §8. Don't look for practitioners who average a Cauchy: the paper explains practice.
  **Long essays first, journals second** (28 Oct, SPN R562; Tom: "go bigger, longer essays, that actually explain the
  situation"; short targeted papers "not the priority, and only if well argued in the mani paper/book"): the priority is a
  series of long essays read in order (a book written in public), each opening on something everyone knows, showing the
  geometry in full with its demos, saying which old paper saw which piece, and ending with what it changes. A short
  journal paper is pulled out only once an essay argues its one thing well; the submission waits. OFS stays the source of
  truth. Citations go in as history, never as defence; no new ones unless Tom asks or a referee names one. Plan and
  first sequence in `plans/essays-plan.md`; essay 1, Reading and writing, outlined to Tom first.
  **A shape as a function on the circle** (28 Oct, SPN R563; Tom: "is recovering a shape from the unit circle address,
  is that classical?", then "add that to OFS"): OFS Appendix A names the classical side of §7.4 (the radial function,
  Fourier descriptors, Zahn and Roskies 1972, Kendall's shape 1984, the Minkowski problem 1903 and Horn's extended
  Gaussian image 1984) and what §7.4 adds: where each part comes from, the radius payload, a₀ the term reading leaves.
  **The Cauchy from one length** (28 Oct, SPN R564; Tom: "what about the idea that cauchy is the cirlce with only H, no V
  needed.", then "merge and add to OFS"): OFS Appendix A names the classical pieces (one length turned, the lighthouse,
  stereographic projection, Möbius closure) and the reading that is ours (R533: no V for the reader; the Cauchy's features
  the circle's, surviving without V; the missing mean the absent V's trace).
  **Readers never know V** (28 Oct, SPN R565; Tom: "The fact that readers don't need V is a critical insight. But it's
  more than that, they don't ever know V, for knowing V, is only known by writers.", then "Yes"): not a lack but a
  boundary. Every reading a ratio, cancelling V, so no reading carries it; V known only by writing (a baseline walked, a
  step counted, ranging, an agreed unit), each moved by scaling the world; a reader that comes to know V has written, not
  read better; the reader's geometry needs V unknown (horizon, corner as median, missing mean), a writer knowing V has a
  closed circle and no horizon. OFS §3.8 closing paragraph and Appendix A's Cauchy entry; essay 1 §4.
  **Circular mathematics without V** (28 Oct, SPN R566; Tom: "V is required in circles equations. How than is it possible
  to do circular math with out a circle.", then "Yes add to both"): (x/H)² + (y/V)² = 1 is a two-axis drawing's, a
  writer's; the circle needs one length (|r| = H), turned; h = cos θ, v = sin θ the shares of one H, v its own up share;
  trigonometry, radians, π, e^(iθ), the corner, π/2 and 2/π, the Cauchy all ratios, all reading; what needs an amount is
  a point in a unit, the circumference or area as amounts, another party's circle beside one's own. OFS §5 after "What
  V = H names"; essay 2 §9.
  **Geometry creates the reader; the reader has no scale** (28 Oct, SPN R567; Tom: "The reader is scale free, and by
  definition, payloads magnitudes sizes have now meaning."; "The geometry remove the scale for readers. The don't manage
  magnitude."; "Yes. That is very important distinction. Geometry creates the reader. The reader has no scale
  whatsoever."): the geometry removes the scale before anything is read (the projection divides, R306); a direction
  arrives with every amount along it gone, paint as paint; the reader manages no magnitudes, of the other party or of
  what arrives, and holds no unit (H in H is 1, H in anything else a writing); every magnitude with its unit a writer's.
  Not "the reader compares magnitudes" (Claude's first wording, withdrawn). OFS §3.8 after "never knows V"; essay 3 §5.
  **Reading and writing are scale-invariant and scale-variant; the names are better** (28 Oct, SPN R568; Tom: "So really
  the reader writer metaphor is just the scale invarient / scale variant distinction.", then "Yes add it. But the reader
  writer metaphor is much better."): as a sorting of quantities, exactly (Bridgman 1922, Buckingham); the names add the
  act (a function of invariants is invariant, so a writing needs an amount carried in), the vantage (the reader handed
  its invariants, R567; the writer holds variant quantities and forms invariants) and that the test sorts quantities, the
  names vantages. Keep "reading" and "writing" as the names. OFS §9 after "The test: scale the world"; essays README.
  **The reader never sees a shape** (28 Oct, SPN R569; Tom: "the reader does not see the actual shape, only writers do.
  Readers only see the cauchy Sweep. That's not a small idea."; "Yes. that is what we should say clearly, without
  equivocation."): a thing is to the reader the addresses it paints and the paint; its shape is amounts, removed before
  reading (R567); every way to it a writing (ranging, a counted step, a blueprint). Said without hedging. Helmholtz 1867,
  Poggio, Torre and Koch 1985 and Gibson 1979 named as history (an image underdetermines its shape, a shortfall made up by
  inference); ours: the reader's side whole, the shape never the reader's to lack. OFS §1 after "The separation, in
  brief"; essay 6 §8.
  **What an array is; the horizon; π/2 attained, 2/π approached** (28 Oct, SPN R570; Tom: "sizeof(array) = 10. that is
  the true breadth. the writer's breadth. computer science takes the writers vantage."; "as a reader, we add a degree of
  freedom. that means we now have a density and a breadth."; "the reader reads a sweep of the array, not the complete
  array. when you don't know the complete size, it creates a horizon."; "use the correct math, the towards and away is
  sneaking in the idea of inside and outside."; "holding a apple, is a writers activity. The writer, can know N, just by
  rotating it."; "a horizon occurs when the size of the apple is completely unknown to you, and could never be known. in
  that situation, there is no inside or outside, because that would imply you knew N."; "PI/2 is the limit, if you were
  able to walk the sweep from central position. and 2/PI is the limit, from the home position."; "yes, update ofs and
  create an essay"): essay 12, `papers/essays/12-what-an-array-is.md`. The array as known is the writer's (`sizeof` held,
  index an amount, scale-variant); holding and turning an apple is writing (the hand holds the back, the turn known), its
  rim an edge, halves and inside/outside writer's words; the reader adds its standpoint z = m + iγ, getting a density (the
  Cauchy over the slots) and a breadth (its own thumb, H its writer's name, R1633), reading a sweep, N only as N/γ where an N exists; a horizon where no N
  could be, no inside, outside or halves, only the projective line's two ends 0 and ∞ (the dilations' fixed points), the
  reciprocal swapping them, the corner its fixed point; unknown length and unknown fineness read alike. OFS §4 "Why the
  corner sits at 45°": π/2 (θ/sin θ, the central sweep) attained at a point, 2/π (sin θ/θ, the inscribed) a limit at the
  horizon, product 1 at every θ. Not "toward/away" or "the apple's horizon" (Claude's first wordings, withdrawn).
  **Any array laid on the quarter turn** (28 Oct, SPN R571; Tom: "the key point is that you can take any array and lay it
  down on the sweep 90deg. … your saying the array, of any length, starts at 0 degrees and ends at 90 degrees. That
  essentially the same as saying you have stepped off the array and now have two degrees of freedom. At this point you
  can access the array in two additional ways, using tangent or arctangent.", then "yes"): essay 12 §6. Slot k of N at
  θ_k = (k + ½)(π/2)/N, a direction [cos θ_k : sin θ_k]; tan from slot to reading (the boundaries tan(kπ/2N), the
  half-Cauchy's quantiles, the corner the middle); arctan from any reading x ∈ [0, ∞] to slot ⌊N·(2/π)·arctan x⌋, order
  kept, never off the end (the last slot the horizon's: from 6.31 up at N = 10); the share g needs no N, only the floor
  does (the writer's). As OFS §7.3 "Laid on the sweeps" and `array-sweeps.html`.
  **Laying an array on the quarter turn is the writer's** (28 Oct, SPN R572; Tom: "but all this is from the writers vantage,
  where N is known and it is known to range between 0 to 90dgrees."): corrects R571. The lay needs N (the step 90°/N), the
  array's end, the angle as a computed number (tan, arctan) and the floor; all held by the writer. The reader lays
  nothing: its turn runs from home toward a horizon never reached, the share passed met by turning (the arctangent the
  writer's formula for it, R327), no last slot. Essay 12 §6 rewritten ("Laying an array on the quarter turn, and who can").
  **The reader's situation recreated in code** (28 Oct, SPN R573; Tom: "so how do you recreate the readers situation with
  arrays?", then "agree, you would have simulate the cauchy somehow."): essay 12 §6, `runs/arr/reader.mjs`. A computer is a
  writer, so a program recreates the reader's situation by a boundary: the world a generator (no length across), the
  reader K slots of its own (first paint met kept, handed slot and paint only), the geometry between them simulating the
  Cauchy (⌊K·(2/π)·arctan(pos/H)⌋), the writer's part. K = 32, H = 10: a world of 10⁶, 2·10⁶ or without end gives
  identical slots (205 elements read); scaled by 7 with H, unchanged; H alone moves which elements land; repainting moves
  no slot; 6 near slots empty (whole-step world); a world of 100 stops paint at slot 29, N/H read in [6.7, 10.2].
  **A program cannot simulate the Cauchy** (28 Oct, SPN R574; Tom: "but you can't actually simulate the cauchy, cauchy
  handles true infinity. computer can't handle true infinity."): corrects R573's "the geometry simulating the Cauchy".
  The program recreates the reader's K addresses, a finite picture cut into K quantiles; the tail past the last boundary
  is one slot, stopped by fiat. Doubles end near 1.8·10³⁰⁸ (then the symbol +∞; atan(∞) = π/2, tan(π/2 as a double)
  ≈ 1.6·10¹⁶); tan(π(U − ½)) never exceeds ≈ 2·10¹⁵, so a computer's Cauchy is truncated and has a mean (sizes ≈ 22.7,
  (1/π)·ln(1 + M²)); the true Cauchy has none. The geometry gives what no computation can. Essay 12 §6.
  **What computer science can make real** (28 Oct, SPN R575; Tom: "this is where computer science can step up and put the
  abstract ideas of geometry and make them real and operational.", then "yes"): essay 12 §9. Not simulating the infinity
  but representing it: keep the pair [h : v] (the horizon [0 : 1] finite; homogeneous coordinates, atan2, IEEE ±∞);
  compute with order (medians and quartiles exact, means the operations that need the true tail); reading and writing as
  a type boundary (a direction type with no length, unit or addition; an amount carrying its unit); the world held lazily
  (generators); the dial. No new claims beyond the CS companion's §3, §5, §7, §11.
  **What "computers can't hold infinity" means operationally** (28 Oct, SPN R576; Tom: "everyone knows computation and
  computers not capapble of representing the infinities of reality, but i don't think has explained preciscly what that
  means operationally."; "the cauchy gives a new lense into this question."; "yes"): every machine operation on numbers is
  monotone (rounding, overflow, truncation), so by Theorem 6(c) order statistics come out as the true ones rounded and sums
  do not; the Cauchy's infinity is in the chart v/h, not the turn (the angle bounded, its mean π/4 computed right); a
  double's draw tan((π/2)U) tops at ≈ 3.5·10¹⁵, so a machine's Cauchy has a mean (≈ 22.8). Faithful where the infinity is a
  horizon kept as a pair or angle and the operations keep to order; unfaithful where it sits in a sum of amounts.
  `runs/arr/infinity.mjs` (10⁷ draws: angle mean 0.78565, median v/h 1.0003, mean v/h 1.78, 3.68, 14.3, 13.0; caps at 10,
  10³, 65,504 move the mean to 2.10, 5.07, 7.74 and not the median; float32's median the rounded median). OFS Appendix B
  "Machine arithmetic and the infinite"; essay 12 §9. Well-studied neighbours (computable analysis, monotone rounding,
  quantile equivariance) noted, no claim about other work's gaps.
  **Passive, not a radar** (28 Oct, SPN R577; Tom: "its not pinging, its just addresses that are swept to catch
  payloads."; "yes, Its passive, the reader must do something useful with those painted fingers, but were not concerned
  about that."): OFS §3.7's hand bullet says the reader is passive, nothing sent out; what it does with the painted
  fingers is not the paper's concern (R455). Restates R453, R454, R458.
  **The situations dropped: readers and writers** (28 Oct, SPN R578; Tom: "its just one reader, with two ways of
  converting the payload into useful information, the central and inscribed way."; "lets drop it completely.     there
  are readers and writers."): OFS §3.1 is "Readers and writers", two questions and two vantages (the writer holds V, the
  circle or a shape; the reader has the thumb (R1633), a standpoint, the addresses and their paint, one read with two sweeps, two
  charts of one place). No numbered situations remain in OFS or the essays; entries above that cite situations 0–4
  describe the text before. SPN keeps its numbers as the record; the demos' wording waits.
  **The Cauchy is the inscribed chart's; the central chart is not the Gaussian** (28 Oct, SPN R579; Tom: "cauchy is of
  the inscribed type."; "is the central chart the gausssian"; "update papers"): one measure, the turn's, in two charts:
  inscribed the Cauchy, central uniform on the half turn (the foot arcsine); the Gaussian only a payload model. OFS §4
  "One measure, two charts, and no Gaussian in either"; essay 2 §6.
  **Euler's formula, the reader's notation** (29 Oct, SPN R580; Tom: "does euler's identity offer any insights about the
  reader situation.", then "its the correct math for readers, why not itegrate it into the essays?"): e^(iπ) = −1 is the
  square map's image of the horizon, (1 + is)/(1 − is) → −1, notation for a projective fact; z = r·e^(iθ) is address
  (e^(iθ)) times payload (r), ln z = ln r + iθ puts the scale test on the real part and turns on the imaginary, dθ·dr/r is
  area on the log plane, and composition is addition (no pole at the horizon). Classical; the reading ours. OFS Appendix A
  "Polar form and the complex logarithm"; essay 2 §9 "Euler's formula, the reader's notation"; pointers in essays 1 §5, 3 §4.
  Its limit (Tom: "yes, add the limitation"): in 3D the split and the scale test survive (r·u, ln r), composition as
  addition does not (turns of space do not commute); within one sweep it holds. Both texts; essay 2 §9 "Where it stops".
  And the two corners as mirror lines on the log plane (Tom: "add them as well"): θ = π/4 fixed by the reading's
  reciprocal, ln d = ln H by the distance's; turning and choosing H slide them along different axes. Essay 2 §9.
  `eul-plan.md` (+ `runs/eul/eul.py`, 29 Oct; SPN R581; Tom: "anny connection between cauchy and eulers/", then "Take a
  look around, see what you find."): exact, nothing killed. The Cauchy's Fourier transform e^(izt), z the standpoint; on
  the circle its moments wⁿ (the mean the standpoint's Cayley image); the quarter turn's E[e^(2iθ)] = 2i/π. In the plane
  one law is Möbius image, harmonic measure, powers and the sweeps' rates; on S² harmonic measure (powers, mean = r) and
  the spherical Cauchy (Möbius, mean cosine coth η − η/sinh² η) part. Classical; no gap found. OFS Appendix A, essay 2 §9.
  Then ("1,2"): `wedge.html` step 6 is "reading and holding" (readout read/written; ids, params, hooks kept) and
  `demos.html`'s wedge card; the corpus's 3D claims audited, none wrong, the boosted sky named the Möbius law alone (OFS
  §11, essay 7, physics companion).
  **Why the plane is special** (29 Oct, SPN R582; Tom: "Merge 1,3,2"): essay 13, `papers/essays/13-why-the-plane-is-special.md`
  (Hamilton's canal; the plane's one law in four parts; Liouville; EUL's three laws in space; turns that do not commute;
  what survives; which law a 3D statement means), a README row, pointers from essays 2 and 5; a pass over essays 1–12
  (vocabulary and cross-references, none wrong); the CS companion §2.4 "Polar form, and where it stops"; one sentence in
  the submission after the Cayley transform.
  **Rates, not angles** (30 Oct, SPN R584; Tom: "The sweep is how things work in the natural world. Not angles or trig.
  What that actually means is pi/2 and 2/pi and one are rates. Scale invarient rates of the sweep."; "tan and arctan are
  writer tools, not reader tools"; then "A rate is a rate of something, that is the payload." and "When you sweep your hand
  for horizontal to vertical you do it at an angular rate at either pi/2 or 2/pi. Never 1, 1 is the writers rate. Writers
  have angles, readers have sweeps."): a rate is of something per something, the per the sweep's (the addresses, given),
  the of the payload (met): a reader reads payload per address. 1 is the writer's rate, the angle (arc per radius against
  the completed turn, the chord held as 1); a sweep from horizontal to vertical comes at π/2 (central) or 2/π (inscribed),
  never 1, their product the writer's 1 had only by joining both. The corner is where v fills as fast as h empties; the
  Cauchy a speed, turn per reading, the per against itself with no payload. An angle needs π, so evaluating tan or arctan
  is the writer's; the reader runs tangent addition and the halving (the archive's *Algebra of Discrete Observation*,
  draw's TB algebraic form). A rate per second, or of an amount (road per turn), is a writing. Never say 1 is the reader's
  rate. The corner is where the three meet (R585): v fills as fast as h empties, v/h is the writer's 1, and 1 is the
  geometric mean of π/2 and 2/π (the reciprocal's fixed point between the two sweeps); the running rates there are 1.1107
  and 0.9003, not 1. Essay 14 §9–§10 (R586): the classical thinkers (the *Mechanica*, Newton's fluxions, Archimedes,
  Ptolemy, Nunes and Wright) and our reading; on a sphere the reader's 2 and ½; the metaphor marked unfinished (which
  three ways), nothing in OFS yet. Then R587, the writer's cube and the reader's sphere: the corner the
  cube's vertex seen from the sphere's centre; the cube outside the sphere the inscribed sweep's picture (touching at the
  ends), inside it the central sweep's (Thales' circle through home, the ends and the far corner); essay 14 §10, one
  sentence in OFS §4. R588, two 1's: a 1 needs a measure; the cube's (larger), the diamond's (sum, h + v = 1)
  and the circle's (Pythagoras) agree on the axes and part at the corner (1, 2, √2); the writer cannot choose, the turn
  picks the round one; Hölder ‖x‖₂² ≤ ‖x‖₁‖x‖∞, equality on axes and corner diagonals, √2 the geometric mean of the
  writer's 1 and 2. 2/π is against an edge, π/2 against the chord as diameter. Essay 14 §10. R589, two sweeps, three axes: the hand's altitude (h→v) and
  azimuth (h→v₂) the reader's sphere, the cube Descartes' X, Y, Z = h, v, v₂, reached only with H and the angles
  (X = H·cos a·cos ψ …); the triple corner at azimuth 45°, altitude 35.26°, apart from each sweep's 45° corner.
  R590: the closest classical framing is Poincaré's (the universe a thousand times larger overnight, representative
  and geometric space, geometry from the observer's group of displacements), Leibniz the root (an order of
  coexistences, analysis situs), Klein the group; essay 14 §9–§10, OFS Appendix A; quoted from memory, to check.
  R591: the sphere is the writer's read of the reader; the reader reads with the Cauchy. The writer is transcendental,
  the reader is not: π is not a reader's number, so π/2, 2/π (and the sphere's 2, ½) are the writer's measure of the
  reader's sweep; the reader's numbers are constructible (ratios, tangent addition, the halving). Never call π/2 or 2/π
  the reader's own. Older text that does (OFS §3.4, §4, §10 step 3, R329, demos) still waits for a pass.
  R592: one variable (H) makes only rationals, the reader's; irrationals need two variables combined (√2 the diagonal),
  π the whole turn, both the writer's; the reader meets irrational directions but does not make them. Bisecting a
  direction ((√(1 + s²) − 1)/s) and Viète's product are the writer's. OFS §5 "Why halving" not yet reconciled.
  The inconsistencies these rulings leave in the older corpus (π/2 and 2/π as the reader's, the reader's circle and
  sphere, halving by square roots, the lay's ln, H·tan(kπ/2K), Euler's formula, the Cauchy's constant, the 1's, demos)
  are listed, not changed, in `plans/flags-r584-r592.md` (30 Oct, Tom: "Flag any inconsistencies for future
  consideration."); entries 1–3 wait on one decision, whether the circle is the writer's too.
  R594: the reader reconstructs the writer's cube by parallax (a second standpoint, a second variable, places from the
  crossings) and in doing it is writing; the labels name the act, not the observer (narrows R442). OFS §3.1 "Roles, not
  kinds", §9 "Recovered, by writing", essay 6 §12 "Becoming the writer"; a proposed way through flags 1–3.
  R595 applied it: "the reader's circle" is now "the one-length circle" everywhere in the papers (OFS §5's title,
  Proposition 3), held whole only by an observer writing; say "the one-length circle", not "the reader's circle".
  R596 carried flags 4–13 through: being unmoved by scaling is needed for a reading, not enough (√2 and π are made
  while writing); halving a length is the reader's, halving a turn the writer's; the lay's ln, H·tan(kπ/2K), Euler's
  formula and the Cauchy's constant are the writer's formulas for the reader's things; essay 14 names its five 1's. The Cauchy is the sweep over the something, the law of the per. OFS §4 "Rates, not angles" and a note under §7.3's worked example; essay 2 §7; essay 14,
  `papers/essays/14-rates-not-angles.md` (a roof's pitch), on `essays.html` and in `explainers.html`'s not-yet list.
  R597 (Tom: "That topic deserves its own essay"): transcendentals are a completed infinity, the writer's: π completes the
  turn, e the scale (the period and the base of the exponential maps of the reader's two groups), meeting at e^(iπ) = −1;
  the reader meets them and makes none, a machine's floats are fractions. Essay 15, `papers/essays/15-what-only-a-writer-holds.md`
  (Bernoulli's bank), on `essays.html` and the explainers' not-yet list.
  R598 (Tom: "it's not binary, you can learn V through paralax"): knowing V by degrees, in what (the step, H, an agreed
  unit), how well (the band, best at the pair's corner, a ray past B/ε) and of which things (near, not far); the exact
  writer the limit, as π of its approximants. OFS §9 "Knowing V, by degrees"; essay 6 §12; essay 15 §6.
  R599 (Tom: "if you set H to equal the mountain"): the thing itself as H, as the unit (its V 1 by choice, its ends a baseline
  placing the reader, 1/(2·tan(α/2)) breadths off) or as the focus (a baseline with B/2 = d, parallax's corner, found in
  passes). OFS §9 "The thing itself as H"; essay 6 §12; `mountain.html`'s "the mountain as H".
  The horizon without V (27 Oct, SPN R535; Tom: "without V, there is no divide by zero problem."; "no need to state the
  obvious"): nothing added to OFS. The CS companion's §3 has "Division by zero" (Tom: "yes, add it to the companion. OFS
  is already way to long."): a direction kept as one number has chosen the chart that sends an end to infinity; the
  remedies keep the pair (homogeneous coordinates, `atan2`, IEEE 754's ±∞ and NaN, the 8087's projective mode, posits);
  a zero among amounts is the blueprint's (§10, capability 3), the readings have only the chart's.
  Cascades of cancellation; the reader is a slide rule (27 Oct, SPN R536; Tom: "I doubt readers spend much time do ratio
  math."; "lets see this in action in a demo"): a reading in `plans/tower-note.md` §2⅞⅞⅞, not OFS; ratios as gaps between
  places on the levels, directions as turns; `slide-rule.html`.
  A pure ratio system against one in units (27 Oct, SPN R537; Tom: "does a pure ratio system have any advantanges over a
  similar system designed with units."; "yes, add these to the note."): tower note §2⅞⅞⅞½, six advantages from scale
  invariance, the limit where physics fixes an amount (Galileo's square–cube law), one amount where the outside meets it.
  Touch (27 Oct, SPN R538; Tom: "if you reach out and touch the world, is that writing?"; "yes"): tower note §2⅞⅞⅞¾,
  contact a reading, touch as ruler writing in one's own H (reach the body's corner), a push writing.
  Guided and blind (27 Oct, SPN R539; Tom: "you need the ratios of what your looking at."; "feeling the room with a blind
  fold"): guided reaching a reading by ratios, blind reaching writing in one's own H; blindfolded, one object felt round a
  reading, the room a tower of moves checked by loops. Tower note §2⅞⅞⅞¾.
  `ckd-plan.md` (+ `runs/ckd/ckd.py`, 27 Oct; SPN R540; Tom: "yes", then "yes, rule it"): the corner's kinds for COR's six
  cases and BAL's contact, exact. s = 1 is a corner only with a far side at 1/s (two loops, escape, the disc); an end at
  BAL's contact and sampling's Nyquist, a resolution limit for parallax (moves with ε), none for the sky. BAL's corner the
  limb at 45°, s = 1/√2. Run 1's P5 killed by my tolerance, P5′ not. Notes below BAL's and COR's runs in `labs.html`.
  `rnr-plan.md` (+ `runs/rnr/rnr.py`, 27 Oct; SPN R541; Tom: "move to RNG", "yes"): lay the range first, revisited, exact.
  RNG's gap is the payload's median direction against the turn's corner: b only with the arrivals even in the ellipse's
  parameter (a kind carried in); even along the outline g(b), g(1/b) = 1/g(b); even by turn 1. L's addresses the same in
  every world; B reads 1 by construction. Run 1's Q6 killed by my code, Q6′ not. A note below RNG's runs in `labs.html`.
  `fov-plan.md` (+ `runs/fov/fov.py`, 25 Oct; SPN R495; Tom: "what we are focused on, we want maximum possible fidelity. only
  enough fidelity in the near and far fields to discriminate about where to focus next.", then "yes, 1,2,3"): exact,
  nothing killed. With every focus cell ≤ δ and every field cell within a factor ρ, the fewest cells are
  ⌈F/δ⌉ + ⌈log_ρ(X/F)⌉ (greedy = formula = grid DP in eight cases): proportional on the focus, levels past its edge, the
  corner at the edge; the field 6 addresses at X/F = 64, ρ = 2, whatever K (δ = F/58 at K = 64); the reader's lay the
  matched-grain case (n·ln(X/F) + 1.8 to 3.0); the turn 2.78 times coarser at the focus's edge, factor 2 broken near 2K/π.
  `fpv-plan.md` (+ `runs/fpv/fpv.py`, 25 Oct; SPN R502; Tom: "the insight might be useful for FPV games.", then "yes, lets
  push this idea. i'm intrested in the geometry, not realism."): exact. Depth laid by the turn with H at the focus distance
  against log depth and the standard buffer (n = 1, X = 10⁷): the focus's cell π/K whatever the range (G1); the edges
  mirror images about f, d ↦ f²/d (G2); better than log by ln(X/n)/π at the focus, within ±acosh(ln(X/n)/π) nats (G3) and
  in expectation for next looks within ±3.61 nats (G4); refocusing a slide in levels (G5); waste under 2% for f in
  [64n, X/64] (G6); at 32 bits 97 times reversed-Z at the focus for 7.3 doublings (G7); the flat screen's crosshair
  coarsest (G8). G2 killed in two clauses by my set-up (the continuum past |x| = 3.75; Z's ties within a cell). Run 2
  (`runs/fpv/fpv2.py`, R504), flying at the focus with H locked on it: the target held at ½, the level flow
  u/d − u·cos β/D (1/τ far beyond), the address flow (1/π)·sech x·dx/dt, so the world beyond streams through the corner
  at K/(πτ) cells a unit time, things between toward home; nothing killed. Runs 3–4 (`runs/fpv/fpv3.py`, `fpv4.py`,
  R505; Tom: "Yes, continue"), two targets D nats apart: one corner at √(f₁f₂) gives each (π/K)·cosh(D/2), two corners
  (K split at the geometric mean) 4·atan(e^{D/2})/K, equal at D* = 2.021 nats (a ratio 7.55); splitting costs to first
  order, one corner to second; two corners coarsest between the targets, where one corner is finest. Run 3 killed by my
  set-up (B5, a derivative across the join) and my tolerance (B6 at K = 32); run 4 not. Run 5 (`runs/fpv/fpv5.py`, R506;
  Tom: "Yes"), when to move the focus on a seeded gaze trace (targets on 8 nats, jitter 0.1, a jump in 20 looks): hold
  the corner until the look is more than L away; L = 0.4 re-lays on 5% of looks (follow: all) for G = 1.0098, the knee
  at 3–4 jitters, the jumps the floor; easing re-lays every look and trails jumps (G 1.13 at α = ½), the median of
  recent looks lags (G 4.9); the one-or-two switch with a ±0.25 band 8.7 times fewer switches for 0.17% of grain.
  Killed by my set-up (R 0.999995, the first look no move) and in F5 (a second-order term left out; 8.7 against my 10).
  Kept out of OFS (Tom: "this is just a
  playground to see how it might be used"); `plans/fpv-games-note.md` the insights for games and simulations.
  `gaze-note.md` (25 Oct; SPN R495; Tom: "visually, our far field looks proportional, it does not look like the merkator
  map."; "its highly likely that the corner is constanly adjusted to follow our point of gaze."; "the far and near
  fields, are useful as a signal about what to focus on next."): the picture's far field the turn's (proportional in
  v/h), Mercator's logarithm the lay of distance by address count; the corner on the gaze (the finest relative grain);
  the fields a signal for the next look; FOV's allocation; laid on angle from the gaze, X free, Schwartz's log-polar map
  a neighbour (Tom, 8 Oct: the eye "engineering more than fundemental geometry"). A draft OFS paragraph, not yet placed.
  Since R497 (Tom: "the mercator map gives equal attention to far and near fields, it has not focal point."; "update that
  mercator map section"): OFS §6 "What Mercator's map is, and what it is not" (a chart of the whole field, every far level
  alike, no focus; the reader's picture the turn, proportional far, its room per level ½·sech(ln x) most at the corner
  it carries to what is looked at; "The map represents the field; the reader observes from somewhere within it."), a
  room-per-level column in "One figure, three rulers", §7.1's "Mercator's choice" qualified; the CS companion likewise;
  `runs/ofs/rulers.py` section 8.
  Placed (R498; Tom: "place the gaze paragraph in ofs"): OFS §8 "The corner follows the focus" after "One K, in direction
  and in distance" (the turn's relative cell least at the corner; near and far held alike; two corners, both free; how
  far is the sizing, carried in; FOV's least count; levels on the gaze's angle need no amount); the companion's §9 too.
  Then (R499; Tom: "if the corner is our gaze point, every thing does seem to fall into place nicely.", "yes, do both."):
  the corner's roles are a focus's (the median, the finest relative grain, the reciprocal's fixed point), in 3D the triple
  corner; a "should", not a claim about eyes. One sentence in OFS §8's paragraph, one clause in the companion.
  Then (R500; Tom: "how do we prove the focus point is the corner", "Yes"): OFS §8 Corollary 6.1 "the corner is the best
  focus" (grain, the reciprocal's fixed point, least expected travel to the next look on every ruler, a lopsided law moving
  it to its median), checked in `runs/ofs/focus.py`; the focus at the corner itself a construction, not a theorem.
  Then (SPN R496; Tom: "so it is logical that a reader would give benefit from equal attention to the near and far
  fields."): turning moves the direction corner, designating the distance corner, both free; how far the focus is is
  the sizing, only as levels, carried in; the fields need only direction grain, held alike near and far.
  `lgo-plan.md` (+ `runs/lgo/lgo.py`, `lgo2.py`, 23 Oct; SPN R468; Tom, of another session's `cauchy_test.py`: "lets complete
  those tests, through the lense of our mathmatical framework."): LIGO H1 and L1 whitened noise, GWOSC open data (gwosc.org's
  chain needs certifi's bundle joined to the proxy's; sha256s in the plan). The old Cauchy-over-Gaussian at N = 1 is the
  payload (a t of ν 15.9 and one transient); its move toward the Gaussian the amounts' central limit (n^(−½) through the
  whitened band); the Cauchy is the direction [H1 : L1] (corner at the drawing's c = 0.932, 0.999 drawn by IQR, angle
  uniform, averages flat). G1, G3, G6, G7, G9 killed, G1, G6, G9 by my set-up.
  `cah-plan.md` (+ `runs/cah/cah.py`, `probe.py`, 23 Oct; SPN R469; Tom: "Wrong script. this is the one."): the Cauchy
  attention horizon sweep (`cauchy_horizon_sweep_2.py`, February 2026, Tom's, not committed) and its paper (*2/π: The
  Universal Semantic Horizon*, December 2025). The kernel the Cauchy's shape on an amount, ‖q − k‖; K = (2/π)N a fraction
  of a count with no turn; 2/π a mean read as a threshold, and the circle's (in d dimensions √(2/(πd))). The sweep not
  run (Tom: "is this test still worth running"); the Circle probe's purity on two 400-step models: 0.12–0.37 before the
  retrofit, Cauchy, softmax and random alike, a count over 2^D cells; 0.58 after five epochs and climbing; its "Circle
  beats Cauchy" on held-out triples 97% in its own table. Tom: "so we fell into the same trap that we have now
  identified": the turn's number read as the payload's. The February results (`attention_results.md`): a Cauchy kernel's
  effective keys grow without bound for keys on a set of dimension above 2 (as N past 4; CH1 killed by my arithmetic,
  CH1′ not, `runs/cah/effkeys2.py`), a Gaussian's stay bounded; the viewport's plateau is its own K·D bound.
  `dyh-plan.md` (+ `runs/dyh/dyh.py`, 18 Oct; SPN R374; Tom: "we are throwing away alot of data … its another dimension
  actually, maybe we could use multi-dimensional arrays", then "both"): exact, nothing killed. The cell (j, k) is
  z = (k + ½)2^−j + i·2^−(j+1): from it C(m, γ) puts ½ in the cell, ¼ in each half (D1); parent to child arcosh 3/2,
  siblings arcosh 3, n apart arcosh(1 + 2n²), every level the next by z ↦ 2z (D2); every tile of hyperbolic area 1 (D3,
  Böröczky's binary tiling); the tree alone puts neighbours across the middle 2j apart, with sideways neighbours
  |d − g·ln 2| ≤ 2.19 over all 523,776 pairs at level 10, the shortest way always up, across and down, d/g → ln 2 (D4);
  the floor's fade |sinc(πnw)| and the Cauchy's e^(−2πnγ) never within 0.2227 (at γ = 0.24 w), zeros and side lobes
  against smooth and never zero (D5). The fraction is the half-plane's height; keeping digits is not reading a Cauchy.
  Known beforehand: draw's TFE ("the pyramid in rungs"), `wedge-browse.html`, `pool-infinite.html`, `.tvf3d` (R250).
  ChatGPT's comments (R375; "exact check first, then the demo"; "does the Cauchy attenuation derive the hierarchy's loss
  of detail, or does it merely resemble it?") recorded under the plan's runs. Run 2 (`runs/dyh/dyh2.py`, R376; Tom: "yes"):
  the share of a level's detail (a wavelet) kept by a reader at height γ depends only on u = γ·2^{j′} (to 10⁻¹⁴⁸): one
  soft cut over the levels, the same at every depth, 5.5 levels from 90% to 10%, Haar's step half kept 3.09 levels
  coarser than the reader's own cell; its shape the detail's (a step loses (12/π)·u·ln(1/u), a smooth one (4/√π)·u; far
  off u⁻³ or u⁻⁵ by vanishing moments). Nothing killed.
  ChatGPT's next comments (R377, R378): three losses with height (address precision, variation, telling apart), one
  variable and three laws; sort each result by geometry, payload or kernel. Run 3 (`runs/dyh/dyh3.py`, R379; Tom: "yes"),
  nothing killed: the address window is the line's (2γ open, (2/π)·arctan(tanh πγ) closed), never a payload's; variation
  the payload's (a softened step a step above u ≈ s, smooth below; levels interact from a height); telling apart the
  kernel's and the payloads' (equal thresholds Cauchy 2/√3, Gaussian 2, sech² 2·artanh(1/√3), a cusp none; unequal
  amplitudes raise all, the Cauchy slower than the Gaussian with a faint source beside a bright).
  `tri-plan.md` (+ `runs/tri/tri.py`, 19 Oct; SPN R382; ChatGPT via Tom on triangulation, then "yes"): bearings read from
  a height γ (tan δ ~ Cauchy(0, γ)), two standpoints a baseline apart, the classical crossing. Nothing killed: the
  depth error Cauchy(0, 2γ·cosh(ln k)) (PXC's bell, least at the corner); two standpoints' scales add, √2 over normal
  errors at equal median, never averaging down; rays not meeting ahead a visible share (0.0258 at k = 8, γ = 10⁻²,
  normal 10⁻³²); depth resolution Δ*/d = (4/√3)·γ·cosh(ln k). A different representation of the classical solution,
  with its own error law; no new reconstruction rule.
  Runs 2–3 (`runs/tri/tri2.py`, `tri3.py`, SPN R383; Tom: "we can use the payload and address reader to retrieve more
  informattion abou the ojet.", "yes"): the pair's bipolar coordinates, σ (parallax angle, the address reader's, corner the
  Thales circle) and τ = ln(r_A/r_B) (a ratio of amounts, the payload reader's, corner the bisector). Run 2: U2, U4a, U4b
  killed by my set-up (a threshold resolving the second order it named; a 5% KS test on a rare draw; a formula missing
  backward rays), U5 faulted (double precision; NaN). Run 3: the ratio adds nothing to bisector depth but a second-order
  pull, fixes the lateral place near the baseline (k < 2γ/(0.6745 s)), stands in for a missing bearing (same law, rescues
  97–99% of misses), detects a misread but cannot locate it (equal w-tests); U5b′ killed (the check's threshold is the
  Cauchy tail, so only gross misreads, far off blind to α against π − α); angular size gives the breadth in b.
  `ciw-plan.md` (+ `runs/ciw/ciw.py`, `ciw2.py`, 19 Oct; SPN R384; Tom: "doesn't rotating the head sweeping sweeping the
  object create the cauchy of it.", "yes, but combine that with the central sweep."): exact and seeded. The head's turn
  alone lays the uniform turn's law on an object (on a flat one the lighthouse's Cauchy, m + i·d the standpoint). On a
  circle the object's own Cauchy, the wrapped Cauchy (Poisson kernel, harmonic measure), is ±(2·dθ/dφ − 1)/2π: twice the
  inscribed rate less the central, at the point both address (to 10⁻⁴⁸); its parameters the standpoint in the object's
  radius, unitless; its mean z inside, 1/z̄ outside; the head turn's landings' centroid z/2 from inside; from outside half
  of it behind the object, the central sweep's. Run 1's arc clause killed by my quadrature (the peak missed), run 2 not.
  Only the circle (an ellipse's combination is no wrapped Cauchy).
  `opn-plan.md` (+ `runs/ofs/opening.py`, 11 Oct): how shapes open into the fisheye, for OFS §7.4 (SPN §2.4's 73-shape run repeated on
  exact shapes): laid by direction every shape gives the circle's (0.5, 1, 2/π, 2/π); laid along its outline, swap-symmetric
  shapes keep corner and middle and differ at the ends (square 0.500, astroid 3.15), the ellipse b = 2 moves its corner (not killed).
  `omm-plan.md` (10 Oct, plan only, nothing worked): taking D6 forward (Tom's 23 Sep status note, Ω_m = ψ₁ψ₂ = 1/π, not
  in this repo; Tom: "it was set aside because we had gone as far we could at the time"). Stage 1 rederives the share in
  current terms (ψ₁ = 2/π as the sweep's average fill of h, ψ₂ = ½ as one facing; rulings needed); stage 2 rules what
  matter and dark energy are on the lay (candidate: payload and addresses); stage 3 compares with Planck and DESI DR2
  only after both stand. The archived ψ₁ paper is not used.
  `part-one-audit.md` checks SPN Part I's proofs and numbers (6 Oct 2026): sound,
  with six fixes, applied to SPN on 6 Oct (marked *Corrected* there).
  `near-far-classification.md` answers one of its open questions: which near/far
  laws are fair to the facings (shares of a two-part split are; components are not).
  `horizon-recursion.md` (+ `spiral/`): the horizon with no preferred rung forces
  recursion; each octave a quarter turn for any ratio; the reading a logarithmic
  spiral (situations 1–2 the circle, k = 0). In SPN §3.3 as Propositions 3.11–3.13.
  `wavelets.md` (+ `wavelets/`): the system on one page, and what filters, wavelets
  and hearing scales already have of it (much), and what the situated view adds.
  `resolution-recursion.md` (+ `spiral/resolution.py`): a reader of finite resolution
  facing a horizon must zoom without end, and far out every zoom is alike ((R) from the
  fisheye's tail); the quarter turn per level is still a premise. Unruled.
  `normalizations.md` (+ `normalizations/`): one relation divided by h (odds), by v + h
  (probability) and by the whole (the circle); two bells with dyadic tails; dividing by a noisy h
  gives a Cauchy tail. A reading.
  `neighbours.md`: who else works near this (a first search, 7 Oct): Gilinsky's perceived
  distance is the normalization by the sum, Schwartz's V1 map proportion-then-log; Barth and
  Paladino's proportion judgment bears on NLE.
  `standpoint-axis.md` (+ `standpoint/`): a second axis, the standpoint (nowhere,
  outside, inside) beside the breadths known; the hemisphere observer as outside with
  the breadths known. Superseded by Tom's situations list 0–4 (SPN §2.1).

SPN's situations, since 6 Oct 2026 (Tom): 0 nothing known; 1 the circle; 2 shapes;
3 parallel, one hemisphere counted (outside); 4 serial, one point at a time
(inside); 3 and 4 possibly approximate. Since 15 Oct (SPN R266; Tom: "situation 3 describes the vantage, reading the outer
hemisphere. situation 4 describes reading the inner hemisphere. the exact mechanism has not been pinned down for
either."): 3 and 4 are the outer and inner hemispheres; parallel and serial are the proposed mechanism, not the
definition (OFS §3.1, "Vantage, not mechanism"; §11.2 question 8). Since 14 Oct (SPN R239; Tom: "we should expand the readers situations. to
accomodate V2"; "i'm open to how to organize the situations, or relations"): the relations come first (h, v, v₂ each in
[0, 1] with its breadth, known unsituated, unknown situated; the situated reader draws V = V₂ = H, giving the set of every
[h, v, v₂]), and a situation is one entry per other party, 1 to 4 each; the five are the one-party case, 0 stays one
case; with V₂: both known, half-situated, (3, 3) a camera, (4, 4), and the mixed scanners (3, 4) and (4, 3) (OFS §3.1,
"Two other parties"). Since R309 OFS drops the proposal: 3 and 4 are set by what is received (amounts along given
directions, or directions), and holding, at once or in order, is a separate axis. SPN uses these numbers throughout
(converted 6 Oct), except in quotations, Appendix A's rulings and the earlier table in
§2.1, which keep the old ones (old 3 = 3 and 4, old 4 = 0, old 5 = 3 or 4 approximately).
SPN §2.1 opens with "The five, in brief". Keep to the core: the sweep
(any two points; g from 0 to 1, the corner at ½; an angle, 0 to 90°, only in 1 and 2,
where nothing is situated), the level (home, corner, far wall; 2h in place; the next
level nests in the back half), dyadic levels (one doubling apart: the layout's rule,
not derived), and the logarithmic spiral as a drawing of the levels. Since 6 Oct
(Tom) SPN says "level" and "dyadic", not "octave", except in quotations, the musical
octave and R172's "octave with two facings".

The repo is public, so the papers can be read on GitHub; the owner is fine with
that for now (6 Oct 2026) and will decide later where they live. They are still
kept off the Pages site. Don't move or remove them without asking.
