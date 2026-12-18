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
  TTC run 1 (13 Dec 2026, Tom: "yes", to starting it): `runs/ttc/` (`table.js` the table from games at 960cc4f, `ttc.mjs`
  the run, `run1.txt`; `diag.mjs` and `diag2.mjs`, written after, the misses sorted). Kill KT killed, by T1 and T2: of
  1,289,890 contacts 1,068 outside 1e-12, of two kinds, neither the push: 97 on the tick's edge, classed exact by one engine
  and overlap by the other (EOS's seam, now between the engines; the SHV's pair never split), and 993 grazing, at most 2.1e-13
  in speed. T3–T6 not killed: the same games until rounding grows (identical outcomes 99, 96, 86, 63, 48 of 100), the same
  play after (means within 2.8%, KS p ≥ 0.89), the same cost a tick (0.96–1.07; square roots 2.64 times, not twice), and the
  steel ball's ratios 2/1.343 and 0.686/1.343 to 4e-16, the mass carried in where it does not follow the size. A
  reproduction. Physics §13.2's row "A contact between two balls"; SPN.
  TTC run 2 plan (13 Dec 2026, Tom: "write the plan for TTC run 2 with a looser bound"): in `plans/ttc-plan.md` below run 1.
  A bound written from the arithmetic, (1e-12 + 64ε/g²) relative with g the closing share along the line of centres, and the
  classing allowed apart only within 1e-9 of the tick's edge; fresh boards 100–199. Predictions R1–R6, kill KR. Not run.
  TTC run 2 (13 Dec 2026, Tom: "yes"): `runs/ttc/ttc2.mjs`, `run2.txt`. Kill KR not killed: on boards 100–199, 2,035,142
  collisions, none classed alike outside (1e-12 + 64ε/g²) (the largest a third of it, at g 0.89), 95 classed apart and every
  one within 1e-9 of the tick's edge (46.7 per million), no SHV pair split, T3/T4's thresholds again (identical outcomes 99,
  97, 88, 76, 54). Run 1's diagnosis held as a prediction; SPN.
  Essay 40 carries TTC (13 Dec 2026, Tom: "add TTC to the physics paper's essay"): §2's "A collision from inside", and in
  §4 the one need on the read's side, the mass carried in; its card in `essays.html` too.
  `ttc.html` (13 Dec 2026, Tom: "make it a page", then "add the TTC page to the demos list"): TTC's runs 1 and 2 as a page, the
  record's numbers typed in from `runs/ttc/`; linked from essay 40's card and `demos.html`. A record, not a test: it plays nothing.
  The cushion's overlap (13 Dec 2026, Tom, of games' tilt table: "when I stop tilting the board, and balls are resting in the
  corner, I still see minor motion"): in `pool-engine.js`'s `own`, a ball found in a cushion deeper than this tick could take
  it (gap > vn·h) is put out to touching before Han's impulse. The exact branch had stepped it back only v·h, so under a held
  slope the heap's pushes drove a corner ball into the cushion tick by tick until it stopped closing and was taken out in one
  tick, up to half a ball, into its neighbour: bursts of 0.1 to 1.4 a frame in a heap of 43 held 30 s. With the change, the
  largest move a frame from 10 to 30 s is 2e-4 to 2e-2 on five boards held tilted, and the heap is still within two seconds of
  levelling. No reference shot reaches the new line (the fifteen played the same, bit for bit) and `scaleTest(4,
  refShots())` stays bit for bit. Measured on `runs/ttc/table.js`; earlier runs' records (TTC, POL, EOS) are as they were run.
  Copied to games verbatim.
  The cloth on a slope (13 Dec 2026, Tom: "fix the cloth so a ball rolls on a slope"): `cloth` reads the slip again after the
  slope's pull. Read before it, the grip left the pull's share as slip every tick, so a ball once sliding never rolled and the
  drag never acted (games' pool golf, Dec 12, had found it: 6,600 sliding ticks to 1 rolling on a putt). A stunned ball on a
  slope of 0.002 ran 405 downhill and 267 up before, 2.43 and 1.68 after (1.98 level; MU against 5/7·G·σ gives 2.43 and 1.67).
  With no slope nothing is read again: the fifteen reference shots the same, `scaleTest(4, refShots())` bit for bit. On the
  tilt table the steady hand's mean clear on 20 boards a level is 6.3, 7.7, 8.5, 8.5, 9.4 s (6.9, 8.8, 10.0, 9.4, 11.1 before),
  and the held heap and its levelling are as quiet as after the cushion's fix. Copied to games verbatim.
  BXD plan (13 Dec 2026, Tom: "so physics engineens use shv just not completely?", then "write the plan for counting Box2D's
  angles"): `plans/bxd-plan.md`. A census of Box2D v3.1.0's `src/` and `include/box2d/`: transcendental calls (inner or edge,
  by a rule fixed first, with a blind second reading), angles and pairs held, length and time tolerances as ratios of a
  declared unit or amounts, and where mass comes from. Predictions B1–B7, kill KB. Not run.
  BXD run 1 (13 Dec 2026, Tom: "yes, run BXD"): `runs/bxd/` (`count.py`, `run1-raw.txt` its listing, `run1.txt` the
  tallies). Box2D v3.1.0 at d5935a7a, by a shallow clone of the tag (the archive was refused), not committed. KB killed, by B3
  (the trig-type sites 7 of 16 at the edge; all 9 inner ones in joints) and B4 (pairs 46 to angles 34). B1, B2, B5–B7 not
  killed: the body's rotation is a pair stepped with no trig, the contacts hold no angle, no sin or cos is called anywhere
  (Box2D's own rational and polynomial approximations), lengths are ratios of one declared unit and time is not, and mass
  is density × area. A blind reading of the 16 sites agreed on all 16. The reading "engines use the SHV's directions" holds
  for contacts and bodies, not joints, which hold the writer's angles and compare them every step.
  SWD plan (13 Dec 2026, Tom: "it might be better to integrate the sweep directly, without the round trip into a full
  hemisphere", then "write the plan for integrating the sweep directly"): `plans/swd-plan.md`. The sweep's total by
  Gauss–Legendre on the chord, ∫₀¹ dh/(h² + v²) (the Cauchy on slopes −1 to 1), against the round trip, the hemisphere's arc
  ∫₋₁¹ dx/√(1 − x²) halved, by the same rule; the library's routes; exact rationals by Simpson. Predictions W1–W5 (the chord
  geometric at (1 + √2)^(−2n), the hemisphere algebraic, agreement to rounding, Simpson's m⁻⁴, the corner split exact), kill
  KW. Not run.
  SWD run 1 (13 Dec 2026, Tom: "yes, run SWD"): `runs/swd/swd.py`, `run1.txt`. KW killed by W4 and W5, both on the chord's
  side: exact Simpson ran at m⁻⁶, not m⁻⁴ (f‴ = 0 at both ends of the chord), and the corner split converged so much faster
  (ρ = 4.61, rounding by n = 12) that D, still 2 ulps off at n = 22, was 3 ulps from it. W1 (the chord at 0.1719 a node
  against (1 + √2)^(−2) = 0.1716, under 1e-15 at n = 20, no root or transcendental call), W2 (the hemisphere 1.4e-2 off at
  n = 40, about 1/n) and W3 (every route the float64 nearest π/2) not killed.
  R1640–R1642 applied to *Reads and Writes* (13 Dec 2026, Tom: "apply the rulings to reads and writes"): part 1 gains
  "Three levels, and what the DHV gives mass", after "Scale: from several reads, or by definition" (the read the baseline,
  reads synthesized, writes measured directly with mass and two hemispheres; the DHV gives mass a geometry; the SHV the
  read's vantage, the DHV mass's); §1's "the DHV has nothing to do with reads and writes" now reads "is neither", with a
  pointer; part 2 §7, "What the dual hemispherical vantage adds", points to it.
  R1640–R1642 applied to the physics paper (13 Dec 2026, Tom: "apply the rulings to the physics paper"): the Abstract's
  vantages paragraph, §6.4.2 after the table of the three densities (the DHV gives the payload's sum a geometry, a
  vantage on it, never it), §7.1 (parallax the second level) and §13.4 (a bullet, "It gives mass a geometry", after
  R1635's).
  R1640–R1642 applied to SPN (13 Dec 2026, Tom: "apply the rulings to SPN"): a dated note in "The core insight", under item
  7 (the construction of 6 is reads synthesized; the holding of 5 is writes measured directly, with mass and two
  hemispheres, the DHV giving that mass a geometry), and one under R890 (the DHV no read and no write, but not unrelated to
  writes). The R-entries themselves were written with the rulings.
  R1640–R1642 applied to the essays (13 Dec 2026, Tom: "apply the rulings to the essays"): essay 40 §4 gains "What the
  DHV gives" after its flaws (tied to the needs seam, the DHV has the mass the pool engine's read must carry in); essay 41
  "What its arrangement gives"; essay 38 §4 a sentence on the payload's geometry; essay 06 parallax as the middle level.
  SWD in *Reads and Writes* (13 Dec 2026, Tom: "did you add the error comparison of pi/2 to read write"): part 1 §3, "The
  sweep, its map and its total", gains "The total by the chord, against the round trip" (the account), and the run record
  its §9 (the predictions, the numbers, the two kills and their causes).
  SWD in the physics paper (13 Dec 2026, Tom: "add the SWD comparison to the physics paper"): §13.2 gains a row, "The
  total itself, evaluated" (kind N), after "Where π is paid", and §13.3 "The total by two routes".
  SWD in the essays (13 Dec 2026, Tom: "add the SWD comparison to the essays"): essay 41 §3 gains "The route, not the
  number"; essay 21 §2 a dated note beside Gregory–Leibniz and Wallis (a third route, on the chord); essay 40 §4 a
  sentence in the needs seam.
  SWD in SPN's body (13 Dec 2026, Tom: "add the SWD comparison to SPN"): a dated note in "The core insight", under "Where
  the two numbers come from", whose π/2 is the round trip (the half-turn's arc on its chord); the run's entry, "SWD run 1",
  was already in the R-list.
  SWD in CLAUDE.md (13 Dec 2026, Tom: "add the SWD comparison to CLAUDE.md"): a line at the top of "The sweep, the read
  and Ω": two routes, one number.
  SWD, the comparison in one place (13 Dec 2026, Tom: "add the SWD comparison to docs/files.md"; Tom, of the idea:
  "it works, but it might be better to integrate the sweep directly, without the round trip into a full hemisphere", and
  "right, the result does not change just the route to it"). One total, one rule (Gauss–Legendre at n points; Simpson in
  exact fractions at m panels), two routes:
  - the chord, ∫₀¹ dh/(h² + (1 − h)²): each point a rational evaluation, no root and no transcendental call; the error
    falls by (1 + √2)⁻² ≈ 0.172 a point (0.1719 measured; the poles at h = (1 ± i)/2), float64 rounding at n = 20;
  - the chord split at the corner, 2∫_½¹: the poles at ρ = 4.61, about 1/21 a point, rounding at n = 12;
  - the round trip, ∫₋₁¹ dx/√(1 − x²) halved: the integrand singular at both ends of the hemisphere, 1.37·10⁻² off at
    n = 40 (about 0.9%), falling as about 1/n (log-log R² 0.9998, slope −0.96);
  - exact Simpson on the chord: rational approximants with no π, root or float, error as m⁻⁶ (7.0·10⁻¹⁹ at m = 1024, a
    1,644-digit denominator), faster than m⁻⁴ because f‴ = 0 at both ends of the chord;
  - the library (π/2 as a constant, 2·atan(1), atan2(1, 0)): the same float64, 1.5707963267948966, as the chord's.
  Every route ends on π/2's nearest float64, a completion on every route (R1639); only the cost differs. Where it is told:
  `plans/swd-plan.md` (Runs), `runs/swd/`, SPN ("SWD run 1"; the note under "Where the two numbers come from"),
  *Reads and Writes* part 1 §3 and the run record §9, the physics paper §13.2–13.3 (kind N), essays 21, 40 and 41, and
  CLAUDE.md ("The sweep, the read and Ω").
  SWT plan (13 Dec 2026, Tom: "whats next", then "yes" to SWD in two dimensions): `plans/swt-plan.md`. The sweep's total on
  the triangle h + v + v₂ = 1 (the octant, π/2 again; the weight dh dv/(h² + v² + v₂²)^{3/2}, one root a point) by tensor
  Gauss–Legendre after the Duffy map, against the round trip, the hemisphere over its quarter disc (which maps to SWD's 1D
  round trip exactly), and the tetrahedron, where the weight (·)⁻² is rational again (total π²/8). Predictions T1–T5
  (the triangle geometric at about 0.19 a point by a hand estimate of its singularities, the round trip algebraic, the same
  numbers, the root count, the tetrahedron rational and geometric), kill KT. Not run.
  SWT runs 1 and 1b (13 Dec 2026, Tom: "yes, run it"): `runs/swt/swt.py`, `run1.txt`, `run1b.txt`. Run 1: KT killed by T4
  and T5, by the instrument (the counter was on while mpmath made the nodes, and mpmath calls `math` itself; D3, with no call
  in its integrand, counted up to 50). Run 1b, the nodes made before counting, the same predictions: KT not killed. The
  triangle converged at 0.176 a point (hand estimate 0.19), under 10⁻¹⁴ at 20 points a side, one square root a point and no
  transcendental call; the round trip through the hemisphere was 9.7·10⁻³ off at 40 a side, slope −0.94; the tetrahedron,
  its weight rational again, reached π²/8 to 0 ulps at 24 a side with no root and no call, 0.178 a point.
  R1644 and the BIT plan (13 Dec 2026, Tom: "tying the sweep to the bit seems to be an important insight.", then "yes"):
  R1644 in SPN and CLAUDE.md ("The sweep, the read and Ω"): one read–write cycle stated operationally, the sweep in, a
  write left whose record is 1 bit (two named ends) to log₂ K bits (which of K slots), the corner the first bit, the
  count needing no total; the assembly only (a deeper web search found the quantile quantizer's maximum entropy, one-bit
  median estimation and uniform angle quantization, not the even turn's fixed slots as a reader's capacity).
  `plans/bit-plan.md`: the entropy of measured directions (LIGO strain ratios, FWD run 2's segment; KiDS-450 G9 shapes,
  ISO run 2's rows) in K = 2 … 64 slots laid three ways, the Cauchy's (tan(jπ/2K)), the chord's (j/(K − j)) and the
  doublings (2^(j − K/2)), against log₂ K. Predictions B1–B5 (the corner one bit; the Cauchy's slots within 0.005 bits of
  log₂ K; the chord's cost the exact 0.024–0.031 bits, tending to 0.0310378; the doublings' 0.02–2.81; the Cauchy's
  edges laid from the corner by half-angle steps with no π), kill KB. Not run.
  BIT run 1 (13 Dec 2026, Tom: "yes"): `runs/bit/bit.py`, `run1.txt`. KB killed by B5 on KiDS only; B1–B4 hold. The
  Cauchy's slots reached log₂ K within 3·10⁻⁵ bits (LIGO) and 2.6·10⁻⁴ (KiDS) at K = 2 … 64; the chord's cost its exact
  0.024–0.031 bits within 0.001; the doublings' their exact 0.02–2.81 within 0.004; the corner one bit at K = 2. B5's lay
  held (a square root a half-angle step, no transcendental call, within 12 ulps of numpy) but 553 KiDS slopes are exactly
  1 (float32 shapes with |e₁| = |e₂|), and the laid corner, exactly 1.0, and numpy's tan(π/4), one ulp low, put them on
  opposite sides: entropies off by up to 2.8·10⁻⁵ bits against 10⁻¹² predicted. The π-free edge was the exact one.
  R1643 and where R1643, R1644 and BIT went (13 Dec 2026, Tom: "the sweep is the bit, the smallest thing.", "what I'm
  driving at is the idea that sweep is one synchronous and complete, its its not iterated or indexed, like the arctangent
  implies.    That the sweep is the bit of observation and can't be sub-divided.", then "yes", and "apply to …" for each
  file): R1643 in SPN and CLAUDE.md, the sweep the unit of observation, given whole, not iterated or indexed, and
  indivisible (no part of it is a sweep: a piece loses home or the horizon and the exchange that fixes the corner); its
  ends a bit's 0 and 1, the bit a write's unit; in log-odds its weight the hyperbolic secant, Jeffreys's arcsine at twice
  the scale (the half angle of the Bloch sphere); the assembly only. Applied to *Reads and Writes* (§3 "The sweep is the
  unit of observation"; the central hypothesis, "The sweep and the bit: the cycle at its smallest" and "One cycle,
  operationally: the sweep in, bits left"; the claims table; `reads-and-writes-runs.md` §10, BIT), the physics paper (§2
  "The sweep, one unit"; §8.1 "The qubit is a sweep with named ends; a measurement meets it as a bit", with the factor of
  two as the half angle; §9's closing paragraph and §13.2–13.3 "A read's capacity, in bits", kind N; references Jeffreys
  1946, Wootters 1981), the essays (01 "The sweep and the bit" and "One cycle in bits"; 16 §10 "What K holds, in bits";
  21 §2 a note; 33 §19; 41 §2 "One sweep, not divided" and a paragraph in bits), SPN's body (notes under "Where the two
  numbers come from" and the core insight's item 7) and CLAUDE.md (the R1643 line; the R1644 line with BIT's numbers and
  the lesson of B5's kill, exact ties at edges a symmetry fixes).
  R1645 (13 Dec 2026, Tom: "the full cycle is explained by the bit, which can be 0 or 1, which can be swept again
  continuosly.   seems like  0 and 1 are how the reads and writes cycle.", then "picking a bit implies a relation space
  over that bit", then "yes"): the cycle alternates between a bit and the sweep over it, each implying the other. A write
  leaves a bit and, by moving the pivot, sets the next sweep's 0 and 1 (never collapsing the old sweep); a bit picked
  names two parties and so implies its relation space, the sweep centred on the pick, which is the next read; the read
  leaves a bit in turn; nothing carries the discrete over to the continuous (R1587 at its smallest). Classical pieces
  named (the superposition principle, the interval of chances, the convex hull of {0, 1}, measurement and evolution, a
  clocked latch); the reading only. In SPN (the R-list; a note under the core insight's item 7) and CLAUDE.md ("The sweep,
  the read and Ω"); applied to *Reads and Writes* (the central hypothesis, "A bit and the sweep over it: each implies the
  other", and a pointer from "Discrete things read; continuous reads write"), the physics paper (§8.1 "A bit implies its
  relation space; the superposition principle read as the cycle"; a clause in §13.3's "weird" paragraph) and the essays
  (01 "A bit and the sweep over it"; 33 §19; 41 §2).
  The v40 review (13 Dec 2026; a review of *Reads and Writes* v40 pasted by Tom, then "Yes"; no new ruling; SPN's R-list
  "The v40 review, A to D"): (A) h and v name the parts in the chart chosen, the chord's h = 1/(1 + s), the arc's 1/√(1
  + s²), the relation space, its weight and its total the same in all; (B) "the DHV is the mean; the SHV is the median"
  a correspondence between the vantages and the two statistics, not a law of statistics; (C) "every point
  transcendental" was false at home, s = 0: every nonzero rational slope's angle is transcendental
  (Lindemann–Weierstrass); (D) reference, unit, size: the pivot–picked-point gap a reference, H a writer's name for it,
  a unit when carried (R230) or declared as V = H, a size through a bridge, never V\*. In *Reads and Writes* ("Four ways
  to fill the 1", "Start here", the opening and the foundation's tables, the DHV's flaws, part 2 §9, "The central
  premise"), then on Tom's "apply to …" the physics paper (A at the end of §2's four ways, B in its Start here, D
  heading §1.3, C in §2, §13.2 and §13.4), the essays (41 §2 A, 37 B, 02 D; 40 and 41 C), SPN's body (notes under "Where
  the two numbers come from" and "H and h kept apart") and CLAUDE.md (R1619's line and a line heading "The two
  vantages").
  The v41 review (13 Dec 2026; a review of the v40 → v41 changes pasted by Tom, finding them accurate and naming what
  was still open, then "yes" to the fences first and the cleanup second; no new ruling; SPN's R-list "The v41 review:
  the fences" and "… the cleanup"). The fences: the angle chart pays a transcendental in the coordinate at every point,
  not π, θ a rational multiple of π only at s = 0 and 1 (Niven), π itself only at a named total; R1645's bit implies the
  space, not its weight, the Cauchy's weight the even turn's, a premise (Bayes–Laplace, Jeffreys and the sweep three
  weights on one interval); "Where the DHV is the route used", a figure held whole (nonlinear gravity's whole-sphere
  Green's function, PRH and TWB; a share of a declared whole; a carried average; mass), beside "Where the SHV is
  preferred"; and the V of V = H a drawing (R215), V\* never read (R1613). The cleanup, under R1235 and R1489: the notes
  of retired and withdrawn wording left the body of *Reads and Writes* part 1 (fourteen: the trace, a take, "competes",
  Ω's earlier wording, R1161's leg, the walking trace, the "withdrawn" tags, the bars' dates), the physics paper (three)
  and essays 01, 10, 26, 33 and 38, each listed word for word in SPN; one line stays that "trace" in a quoted ruling
  means the sweep, and essay 21's dated Ω correction and essay 20's argument stay. The inline review tags left the
  papers and essays. Then on Tom's "apply to …": the physics paper (§1.3, §2, §8.1, §13.4), the essays (40's "Where the
  DHV is the road taken", 33 §19's fence), SPN's body (notes beside the v40 ones and under the core insight's item 7)
  and CLAUDE.md (a line keeping the thumb's standings and V's apart; in "Where things go", beside R1235's line, that
  withdrawn wording and review tags go to SPN in the papers and essays alike). The v40 and v41 accounts were first
  written here as top-level entries and folded into these two continuation paragraphs the same day.

  The v42 review (13 Dec 2026; a review of the v41 → v42 changes pasted by Tom, then "yes"; no new ruling; SPN's R-list
  "The v42 review"): the last four retired-word echoes left *Reads and Writes* (two "R1435's take", *One cycle, one
  stage, many plays*'s "What R1484 set apart as a take", reworded with its point kept, and "The trace is the sweep.");
  the claims table's row points to both "Where the SHV is preferred" and "Where the DHV is the route used"; and an open
  question beside FRS, in *Reads and Writes*' "Where a pull's lack of face comes from" and the physics paper's §6.4.2
  ([open]): the face-sum is, as tested, a decomposition, FRS excludes spin-½'s face, no other carrier is named or
  tested, and whether anything physical supplies the faces is for a plan of its own.
  The v42 review in the physics paper (13 Dec 2026; Tom: "apply to physics paper"): §1.4 defines [open] beside the other
  standings; §8.1's smallest faced thing (SML) points to §6.4.2's "What the faces are"; and two notes of superseded
  wording left the body (GEQ's "first wording" of light's factor of 2, and §8's "earlier draft" that took the total for
  the weight, reworded with its point kept), both listed in SPN's "The v42 review".
  The v42 review in the essays (13 Dec 2026; Tom: "apply to the essays"): essay 38 gains "What the faces are is open"
  after its FRS paragraph; the take's last echoes left essays 22, 30, 33, 35, 38 (two) and 39 and the essays' README,
  listed in SPN's "The v42 review"; essay 34's "earlier draft" (the Tangent Bridge's own erratum) stays.
  The v42 review in SPN's body (13 Dec 2026; Tom: "apply to spn"): a dated note under the core insight's item 7, beside
  the v41 note, that what the faces are is open (the face-sum, as tested, a decomposition; FRS excluding spin-½'s face;
  no other carrier named or tested; a plan of its own). SPN's records of the retired "take" stay, as its record.
  13 Dec 2026, the BTL plan (Tom: "Yes—merge the one-sentence bit/write fix … and write the `BTL` plan before running
  anything."): `plans/btl-plan.md`, written before any run, asks whether a closed 1-bit loop (each cycle's bit, above
  or below the median, stepping ln H) tracks a stream's scale as well as the log-domain filter on LIGO and KiDS slopes
  (BIT run 1's data): a stationary track (n = 1000 cycles, V* log-uniform over ten decades) and a jumping track (±1,
  ±5, ±10 decades), predictions L1–L8 from the half-Cauchy's log density 1/(π cosh y), kill KBT if the tie at equal τ
  (L6) or the recovery table (L7) fails. Nothing run yet; the script goes in `runs/btl/`. The same day *Reads and
  Writes*' R1645 paragraph gained the order read, write, bit (SPN, "The BTL plan").
  13 Dec 2026, BTL run 1 (Tom: "run the btl plan"): `runs/btl/btl.py` (BIT run 1's loaders taken from
  `runs/bit/bit.py` by name, through `ast`), `run1.txt`, and `approach.py` / `approach.txt` (the recovery times from
  the mean drift, after the verdicts). KBT killed by L7 on both streams; L6 holds on both (1-bit over the log filter
  1.013, 0.993; the rational score 0.909, 0.901 of it). L1, L2, L5 and L8's counts hold; L3 killed on KiDS (0.898), L4
  on both (the rational update's first step at η = 2 is H₁ = x₁²/H₀), L8's k band at 463.9 (reached 464, 466). The
  record is in the plan, the runs file §11 and SPN "BTL run 1"; the account in *Reads and Writes* after the R1645
  paragraph.
  13 Dec 2026, the OCT plan (Tom: "yes"): `plans/oct-plan.md`, whether the chord survives into three dimensions,
  written before any script of the test; `runs/oct/predict.py` and `predict.txt` hold the predictions' own arithmetic
  (the Bernstein places of each chart's singularities, the simplex's exact slot deficits under the even weight, its
  limit 0.0798 bits), theory with no data. Part A exact (the simplex weight's parity in d, the octant's total and
  three payloads by four routes, the calls, the separation to the line's total); Part B the Fermi GBM bursts'
  directions in slots (HEASARC `fermigbrst`). Kills KOA, KOB. SPN "The OCT plan". Nothing run.
  13 Dec 2026, OCT run 1 (Tom: "run oct"): `runs/oct/oct.py` (BIT's `lay` taken from `runs/bit/bit.py` by name; the
  GBM table cached in OCT_CACHE, its sorted text's sha256 in the run), `run1.txt`. KOA and KOB not killed; O4 killed
  (odd payloads rational on the simplex). Spherical 7 nodes a dimension, half-slope 13, Archimedes 12, simplex 23; GBM
  slots within 0.01 bits of exact. The record is in the plan, the runs file §12 and SPN "OCT run 1"; the account in
  *Reads and Writes* §1's paragraph on the hemisphere's unweighted directions.
  13 Dec 2026, OCT run 1 read again (Tom: "yes"): the simplex weight recorded as classical (the hyperplane solid-angle
  element p·dA/r^d) in the plan's dated note, the runs file §12 and the physics paper §12.3 and §13.3, with O4's cause
  read as physics (u·dΩ and the face flux root-free on the simplex). SPN "OCT run 1, read again".
  13 Dec 2026, the BTL run 2 plan (Tom: "yes"): `plans/btl2-plan.md`, K = 4, 8, 16 slot readers with a score table and
  a log table, run 1's two fixes, a fresh seed; `runs/btl2/predict.py` and `predict.txt` hold the predictions (steady
  RMS, outer steps, mean-drift recoveries; 2I_K = sinc²(π/2K) exactly). Kill KB2. SPN "The BTL run 2 plan". Nothing
  run.
  BTL run 2 (13 Dec 2026, Tom: "run btl2"): `runs/btl2/btl2.py` (BIT's loaders and lay taken by name; the tables by
  mpmath at layout; the K-slot reader one division, a bisection and one multiplication a cycle, K/2 signed counts),
  output `runs/btl2/run1.txt`, recorded under the plan's Runs, the runs file §13 and SPN "BTL run 2". Kill KB2 not
  killed, M1–M6 hold on both streams: rest within 3.5%, recovery within 20% (one decade early, 0.81–0.97), score K =
  16 at the rational score's RMS, the log table's ten decades 259 cycles at K = 16 against the log filter's 127 and
  151; no call and no root a cycle.
  BTL run 2, applied (14 Dec 2026, Tom: "proceed with paper updates"): the physics paper takes the run in §9 (a
  paragraph after BTL run 1's), §11 (the one-decade recoveries early, under "One bit after a jump"), §13.2's row (K
  buys efficiency or slew; the DHV faster after a jump at every K measured), §13.3, the SHV-preferred and DHV-route
  paragraphs, and Code and data. *Reads and Writes* takes it after BTL run 1's paragraph, and its R1627 paragraphs now
  name the one number favouring the DHV in place of "nothing checked favours the DHV"; CLAUDE.md's R1627 line the
  same. SPN "BTL run 2, applied".
  R1627, two numbers (14 Dec 2026, Tom, on BTL run 2): *Reads and Writes* (R1627 paragraph, DHV-route paragraph, claim
  table row), the physics paper (SHV-preferred paragraph, "Computing with directions", DHV-route paragraph) and
  CLAUDE.md's R1627 line name two numbers favouring the DHV, BTL's recovery after a jump and OCT's node count; "No
  number differs" now "no physical number differs"; "What a read picks" (against R1633) now "What a pick gives". SPN
  "R1627, two numbers".
  The BTL run 3 plan (14 Dec 2026, Tom: "Go with BTL run 3 (the 1-bit gearshift / CVSD)"): `plans/btl3-plan.md`, the
  gearshift (a 1-bit read, a gear of a few bits in the write: the non-overlapping m-match trigger, P = 2, m = 3 and 4,
  cap G = 8), calibrated before any data in `runs/btl3/predict.py` (synthetic half-Cauchy, 40 replicates; output
  `predict.txt`: δ₀ for the filter's steady RMS, the gears at rest, steady RMS, 99th percentile, first hit, settle and
  peak overshoot at 1, 5, 10 decades). Seed 20261215. Predictions N1–N7, kill KB3. SPN "The BTL run 3 plan". Nothing
  run on data.
  BTL run 3 (14 Dec 2026, Tom: "rum btl3"): `runs/btl3/btl3.py` (BIT's loaders, and predict.py's readers and scores,
  taken by name), output `runs/btl3/run1.txt`, recorded under the plan's Runs, the runs file §14 and SPN "BTL run 3".
  Kill KB3 not killed: the gearshift at the filter's steady error, five and ten decades in 0.20–0.26 of its time,
  overshoot 1.3–6.2 in ln. N5 killed on KiDS (one decade faster); N7 killed by its check (the layout's one exp counted
  in the run). The papers' R1627 passages not yet updated.
  BTL run 3, applied (14 Dec 2026, Tom: "yes"): the physics paper (§9, §13.2's row, §13.3, the SHV-preferred and DHV-
  route paragraphs, Code and data), *Reads and Writes* (after the BTL paragraph; its R1627 and DHV-route paragraphs;
  the claim table's row) and CLAUDE.md's R1627 line: one number favours the DHV (OCT's nodes); recovery after a jump
  turned (the filter beats every memoryless read, loses to one bit with a gear in the write). SPN "BTL run 3,
  applied".
  The Unit Rule and BTL (14 Dec 2026, Tom: "should we update the unit rule papaer"): `papers/unit-rule.md` §6 gains
  "Tested since: the tailored step after a jump, BTL runs 1–3" (the gearshift is the archived paper's auto-exposure;
  its trade of speed for worst look reproduced in slew; the record still sums, the hold no longer a projection; the
  4–5× not at a matched bill) and §10 an open item 5 (levels against a gear in slew, predicted, unmeasured). The
  archive copy untouched. SPN "The Unit Rule and BTL".
  The BTL run 4 plan (14 Dec 2026, Tom: "run btl 4"): `plans/btl4-plan.md`, the fairer race of *The Unit Rule* §10,
  item 5: run 3's gearshift against run 2's log tables at K = 64 and 128 and the log filter with a gear of its own
  (the same m-match trigger on the sign of ln x − L, gain γ₀·2^g capped at 1), and the four under gaps (half dropped,
  bursts of 200), calibrated before any data in `runs/btl4/predict.py` (readers of runs 2 and 3 taken by name;
  `slots_run`, `gear_gap`, `gfilt_run`, `logf_gap`, `masks`; output `predict.txt`). Seed 20261216. Predictions P1–P7,
  kill KB4. SPN "The BTL run 4 plan". Nothing run on data.
  BTL run 4 (14 Dec 2026, Tom: "run btl 4"): `runs/btl4/btl4.py` (BIT's loaders taken by name; predict.py imported,
  its readers, masks and scores), output `runs/btl4/run1.txt`, recorded under the plan's Runs, the runs file §15 and
  SPN "BTL run 4". Kill KB4 killed by P3 on LIGO (the geared filter's five-decade first hit 1.80 times the
  gearshift's); P2 holds (levels do not buy slew); P6 killed on both streams; the geared filter settles faster than
  the gearshift and overshoots a fifth to a tenth as far. The papers' R1627 passages not yet updated.
  BTL run 4, applied (14 Dec 2026, Tom: "yes, proceeed."): *Reads and Writes* (the claim table, after the BTL
  paragraph, its R1627 and DHV-route paragraphs), the physics paper (§9, §13.2's row, §13.3, the SHV-preferred and
  DHV-route paragraphs, Code and data), CLAUDE.md's R1627 line and *The Unit Rule* (§6's note, §10's item 5,
  answered): two numbers favour the DHV, each paid in calls, OCT's nodes and recovery after a jump at equal memory in
  the write. SPN "BTL run 4, applied".
  The essays and BTL (14 Dec 2026, Tom: "update the essays"): essay 11 gains "Memory in the write" (BTL runs 2 to 4),
  essay 1's "The cycle as a loop" two sentences, essay 40's "Where the DHV is the road taken" two numbers (OCT;
  recovery after a jump, memory in the step on either road), the README's row for essay 11. SPN "The essays and BTL".
  The BTL run 5 plan, and R1627 read by the cycle (14 Dec 2026, Tom: "the unit rule was written long before read-write
  cycle hypotheissi.", then "yes"): `plans/btl5-plan.md`, the geared slot reader (K Cauchy slots read, Q_j times a
  geared gain, steps laid once; `qtable`, `gslot_make`, `gslot_run` in `runs/btl5/predict.py`, run 4's readers
  imported; output `predict.txt`, seed 20261218), K = 2 to 128 against the geared filter, predictions Q1–Q6, kill KB5;
  nothing run on data. R1627's passages in CLAUDE.md, *Reads and Writes*, the physics paper and essay 40 now name run
  4's match as the write's only, the filter reading a float to the bit. SPN "The BTL run 5 plan, and R1627 read by the
  cycle".
  BTL run 5 (14 Dec 2026, Tom: "run btl 5"): `runs/btl5/btl5.py` (BIT's loaders by name; predict.py imported; steps
  laid before the counts), output `runs/btl5/run1.txt`, recorded under the plan's Runs, the runs file §16 and SPN "BTL
  run 5". Kill KB5 killed by Q2 on KiDS (a first hit faster than its band; overshoot 0.601 above, band 0.6); Q2 holds
  on LIGO; Q4 killed on KiDS. The slot reader recovers at the geared filter's pace with no transcendental call;
  overshoot equal on LIGO, unresolved on KiDS. The papers' R1627 passages not yet updated.
  BTL run 5, applied (14 Dec 2026, Tom: "yes"): CLAUDE.md's R1627 line, *Reads and Writes*, the physics paper (§9,
  §13.2's row, §13.3, the SHV-preferred and DHV-route paragraphs, Code and data), essays 1, 11 and 40 and *The Unit
  Rule* (§6, §10 item 5): one number favours the DHV (OCT's nodes); recovery after a jump goes to memory in the write
  and capacity in the read on either route. SPN "BTL run 5, applied".
  The CBU plan (14 Dec 2026, from Tom's specification): `plans/cbu-plan.md`, Cauchy–bit uniqueness and the root-free
  iterative BIT reader. Part A exact (the family T_k = ks/(1 − s²), invariant C(0, √(k − 1)), A2 forcing k = 2; Boole
  at k = 1; the rivals; reciprocal closure), Part B synthetic (the transition across k = 1, seed 20261219), Part C BIT
  run 1's LIGO and KiDS slots read bit by bit with no table, root or call, and the precision ceiling (seed 20261220).
  Two predictions changed from the specification before the run (k = 1 by the falling scale; C6's band from CHS C6′).
  Kills KCA, KCB, KCC. SPN "The CBU plan". Nothing run.
  CBU run 1 (14 Dec 2026, Tom: "run cbu"): `runs/cbu/cbu.py` (Part A SymPy and mpmath, Part B numpy, Part C BIT's
  loaders, `lay`, `counts_entropy` and `instrument` taken by ast; the 50-digit reference takes a few minutes), output
  `runs/cbu/run1.txt`, recorded under the plan and in the runs file §17. KCA, KCB not killed; KCC killed by the KiDS
  ties at s = 1 alone (the reader sends a tie up, BIT's count down); C4's k = 2 against k = 5 and C6's saturation
  clause killed. SPN "CBU run 1".
  A bit's geometry (14 Dec 2026, Tom: "Yes—green-light Claude to write this into Part 1 of Reads and Writes and log it
  in `SPN`."; R1646): *Reads and Writes* part 1, after R1645's paragraph: a bit as two poles, the chord the read's
  frame, the Thales arc the DHV's drawing, and CBU run 1 as the weight's premise restated without an angle, still a
  premise. Code and data names CBU; CLAUDE.md gains the R1646 line. SPN R1646 and "CBU run 1, applied: a bit's
  geometry".
  CBU in the physics paper (14 Dec 2026, Tom: "apply cbu to the physics paper."): §9 a paragraph after BIT's, §13.2 a
  row ("A read's slots, bit by bit"), §13.3 a paragraph, Code and data. SPN "CBU run 1, applied to the physics paper".
  CBU in the essays (14 Dec 2026, Tom: "apply cbu to the essays"): essay 1 "A bit's geometry", essay 16 "Reading the
  slots without a table", essay 41 the chord and the Thales arc. SPN "CBU run 1, applied to the essays".
  The essays' README and CBU (14 Dec 2026, Tom: "update the essays readme"): the rows of essays 1, 16 and 41 name
  their CBU passages.
  The CBU run 2 plan (14 Dec 2026, Tom: "plan cbu 2"): `plans/cbu2-plan.md`: uniqueness checked through the Cayley
  variable (the doubling squares it; moments m_n = m_{2n}; Riemann–Lebesgue), the corner's tie named (half-open
  slots), the ceiling read to m = 62, the prior art opened. Kills KC2A, KC2C. SPN "The CBU run 2 plan".
  CBU run 2 (14 Dec 2026, Tom: "run cbu2"): `runs/cbu2/cbu2.py` (mpmath for E1 and the mixtures, numpy Gauss–Legendre
  in the share chart for the rivals' moments to n = 2²², BIT's loaders by ast; a few minutes), output
  `runs/cbu2/run1.txt`, recorded under the plan and runs §18, Part D from a delegated search. KC2C not killed (the tie
  named, BIT matched exactly); KC2A killed by quadrature tolerances; C6′ share at 62 killed. SPN "CBU run 2".
  CBU run 2 in the papers (14 Dec 2026, Tom: "apply cbu2 to the papers"): part 1's "A bit's geometry", the physics
  paper §9 and §13.3, CLAUDE.md's R1646 line: uniqueness classical (Chin, Jung and Markowsky 2019), the tie named and
  BIT matched, depth 38–40 bits, the prior art searched; five references added to both papers. SPN "CBU run 2, applied
  to the papers".
  CBU run 2 in the essays (14 Dec 2026, Tom: "apply cbu2 to the essays"): essays 1, 16 and 41 (uniqueness classical,
  the tie named, depth, Lindstrom, the posit's Pareto as Bayes–Laplace turned). SPN "CBU run 2, applied to the
  essays".
  The essays' README and CBU run 2 (14 Dec 2026, Tom: "update the essays readme"): rows 1, 16 and 41 updated. SPN "The
  essays' README and CBU run 2".
  `plans/cbu3-plan.md` (14 Dec 2026, Tom: "plan cbu 3"): CBU run 3's plan, written before any script: E′ the
  quadrature fixed (KC3A), F the corner's turn carrying Bayes–Laplace to Pareto (KC3F), G the float ceiling as the
  first steps' rounding carried (KC3G), H against the float64 arctangent reader, D′ Letac verbatim. Seeds: G 20261222.
  SPN "The CBU run 3 plan".
  `runs/cbu3/` (14 Dec 2026, Tom: "run cbu3"): `cbu3.py` (Parts E′, F, G, H; G's referee holds the share chart as
  integers scaled by 2^200 so the decomposition is exact, about 80 s; E′ several minutes) and `run1.txt`; `diag1.py`,
  `diag2.py` the diagnostics after the verdict. KC3G not killed, KC3A and KC3F killed (see the plan's Runs). Runs §19,
  SPN "CBU run 3".
  CBU run 3 applied (14 Dec 2026, Tom: "apply cbu3 to the papers etc."): Part 1 ("A bit's geometry", Code and data),
  the physics paper (§9, §13.2, §13.3, Code and data), CLAUDE.md's R1646 line, essays 1, 16, 41 and the README. SPN
  "CBU run 3, applied".
  R1647, one pair, two uses (14 Dec 2026, Tom: "or more provacatively, bits are read continlusly but written
  discretely.", then "yes"): the pair {0, 1} the same in read and write, only its use changing; the parties any two
  empty and full relative to each other; the corner becomes the next read's edge; gloss "bits are read as a continuum
  and written as a choice". In *Reads and Writes* part 1 after "A bit's geometry", CLAUDE.md (a line at the top of
  "The sweep, the read and Ω", R1643's line pointed to it), essay 1, SPN R1647.
  `plans/cbu4-plan.md` (14 Dec 2026, Tom's "yes"): CBU run 4's plan, before any script: J the cycle's bits on BIT's
  data against the rivals' exact leans (KC4J), R the leans deeper (KC4R), P a split of two Poisson totals (scored), K
  the three-slot rational reader (KC4K). SPN "The CBU run 4 plan".
  R1648, the pair's two ends and infinity (14 Dec 2026, Tom: "the pair interfaces with infinity, K bits at a time.",
  then "yes"): home and the horizon unlike in the slope chart, swapped by the exchange; a read of capacity K meets
  infinity at its last slot's far edge, every cycle; fences on "rotation", K against log₂ K, reached not resolved. In
  *Reads and Writes* part 1 after "One pair, two uses", CLAUDE.md (top of "The sweep, the read and Ω"), SPN R1648.
  `runs/cbu4/` (14 Dec 2026, Tom: "run cbu4"): `cbu4.py` (Parts J, R, P, K; BIT's loaders by name; the 50-digit
  reference for K a few minutes) and `run1.txt`; `diag1.py`, J3's KiDS prefix with and without the ties. KC4J, KC4R,
  KC4K not killed; J3 and R2 killed (the plan's Runs). Runs §20, SPN "CBU run 4".
  R1649, the bit, the number system and the Cauchy (14 Dec 2026, Tom: "the fact that you can do math with cauchy is
  new to me.     and if true, does seem to prove our cauchy to bit connection.", then "yes"): a byte as eight cycles,
  tangent addition as the carry, w ↦ ±wᵏ as multiplication; the arithmetic exact under every law, the Cauchy the one
  law it leaves unchanged and so the one with fair, independent bits. In CLAUDE.md (top of "The sweep, the read and
  Ω") and SPN R1649; not in the papers' body until CBU run 5.
  `plans/cbu5-plan.md` (14 Dec 2026, Tom's "yes"): CBU run 5's plan, before any script: A the arithmetic under no law
  (KC5A), I the law it leaves unchanged (KC5I), C the rivals' byte capacity, D a byte on BIT's data (KC5D), M mixed
  radices. SPN "The CBU run 5 plan".
  `runs/cbu5/` (14 Dec 2026, Tom: "run cbu5"): `cbu5.py` (Parts A, I, C, D, M; BIT's loaders by name; the 50-digit
  reference floor(2304·φ) once for every K dividing 2304, a few minutes) and `run1.txt`; `diag1.py` and `diag1.txt`,
  I1's wrap branch after the verdict. KC5A and KC5D not killed, KC5I killed in the script's letter (the plan's Runs).
  Runs §21, SPN "CBU run 5".
  CBU run 5 applied (14 Dec 2026, Tom: "apply cbu5 to the papers etc."): Part 1 ("Bytes on the Cauchy" after "The
  pair's two ends, and infinity"; Code and data), the physics paper (§9, a §13.2 row, §13.3, Code and data), essays 1
  and 16 and the README, CLAUDE.md's R1649 line. SPN "CBU run 5, applied".
  `plans/cbu6-plan.md` (14 Dec 2026, Tom: "plan cbu6"): CBU run 6's plan, before any script: S the number system's
  structure (KC6S), Q what needs a root (KC6Q), I′ the invariance again with KC5I's fix (KC6I), F a float chain's
  depth. SPN "The CBU run 6 plan".
  `runs/cbu6/` (14 Dec 2026, Tom: "run cbu6"): `cbu6.py` (Parts S, Q, I′, F; Part F needs python-flint, the share at
  170 bits in arb, about 8 minutes) and `run1.txt`. KC6S, KC6Q, KC6I not killed; F3 killed (the plan's Runs). Runs
  §22, SPN "CBU run 6".
  CBU run 6 applied (14 Dec 2026, Tom: "apply cbu6 to the papers etc."): Part 1 ("What the number system is, and what
  needs a root"; Code and data), the physics paper (§9, the §13.2 arithmetic row, §13.3, Code and data), essays 1 and
  16 and the README, CLAUDE.md's R1649 line. SPN "CBU run 6, applied".
  `plans/cbu7-plan.md` (14 Dec 2026, Tom: "plan cbu7"): CBU run 7's plan, before any script or count: E the plane's
  root-free equal-area word (KC7E), N the naive two-byte word's lean (KC7N), D the Fermi GBM bursts' words (KC7D) and
  their evenness (scored). SPN "The CBU run 7 plan".
  `runs/cbu7/` (14 Dec 2026, Tom: "run cbu7"): `cbu7.py` (Parts E, N, D; needs python-flint, astropy and scipy;
  fetches the Fermi GBM catalogue from HEASARC's TAP service, frozen to names up to GRB261213999, the data not
  committed, its sha256 in the plan's Runs; a few minutes) and `run1.txt`. KC7E, KC7N, KC7D not killed. Runs §23, SPN
  "CBU run 7".
  CBU run 7 applied (14 Dec 2026, Tom: "apply cbu7 to the papers etc."): Part 1 ("A word on the plane"; Code and
  data), the physics paper (§9, the §13.2 arithmetic row, §13.3, Code and data), essays 1 and 16 and the README,
  CLAUDE.md's R1649 line. SPN "CBU run 7, applied".
  R1650, the Cauchy's literature and our framing (14 Dec 2026, Tom: "Eplaining it as part of the read-write cycle
  seems to be our framing."): the Cauchy's facts are classical and current, the Gaussian's counterpart; ours is the
  reading as part of the read–write cycle (the stage, K against N, the median the read's). A standing rule in
  CLAUDE.md's Wording. SPN R1650.
  `plans/cns-plan.md` (14 Dec 2026, Tom: "do what you need to do to establish the cauchy as a number system that could
  be used in the read-write cycle."): CNS's plan, before any script: S the type, R the cycle run backwards in
  fractions, A the Cauchy as the read's sum's attractor against the Gaussian on GBM T90; the useful classical parts
  tabled. SPN "The CNS plan".
  `runs/cns/` (14 Dec 2026, Tom: "do what you need to do to establish the cauchy as a number system that could be used
  in the read-write cycle."): `cns.py` (run 1: Parts S, R, A; needs SymPy, scipy, astropy and BIT run 1's caches for
  LIGO and KiDS; fetches GBM T90 from HEASARC's TAP service, not committed, sha256 in the plan; about 20 minutes, Part
  S's exact digits the slow step), `cns2.py` (run 2: A3 on the seconds thumb to n = 32, a minute), `run1.txt`,
  `run2.txt`. KCNS, KCNR not killed; KCNA killed, KCNA2 not killed. Applied the same day: part 1, the physics paper,
  essays 1 and 16 and the README, CLAUDE.md's R1649 line. Runs §24, SPN "CNS runs 1 and 2".
  The number system consolidated (14 Dec 2026, Tom: "1 than 2"): part 1's four passages on the read's arithmetic made
  one, "The Cauchy as a number system"; the physics paper's §9 paragraphs, essays 1 and 16 and the README the same.
  SPN "The number system consolidated".
  `plans/hpx-plan.md` (14 Dec 2026, Tom: "1 than 2", the second): HPX's plan, before any script: CBU run 7's plane
  word against HEALPix on the GBM bursts and on points placed at cells' edges, at 48 and 3072 cells, each grid judged
  against its own 170-bit referee; calls a point from a vector and from the catalog's angles, float64 depth at the
  edges, the cells' shape. Kills KHPH, KHPD, KHPC, KHPF, KHPS. SPN "The HPX plan".
  `runs/hpx/` (14 Dec 2026, Tom: "1 than 2"): `hpx.py` (run 1, KHPH killed by a fault in the bearing's bit count,
  stopped there), `hpx2.py` (run 2, the fix; needs healpy, python-flint, sympy, astropy, scipy; fetches the GBM bursts
  from HEASARC, not committed; about a minute), `run1.txt`, `run2.txt`. KHPH, KHPC not killed; KHPD (two catalogued
  positions on an edge, the plan's carve-out left out of the script), KHPF (the word 4 bits deeper than predicted) and
  KHPS (HEALPix 1.03 over 1.0) killed. Applied the same day: part 1, the physics paper's §13.2 row, CLAUDE.md's R1627
  line. Runs §25, SPN "HPX runs 1 and 2".
  `runs/hpx/hpx3.py`, `hpx4.py`, `run3.txt`, `run4.txt` (14 Dec 2026, Tom: "1 2", the first): the igloo whose rings
  carry 4·2^m bearings, predictions in the plan before each. Run 3, a greedy layout, KHG6 killed by its last two thin
  rings; run 4, the layout chosen whole by dynamic programming, largest reach 1.022 √Ω against HEALPix's 1.031, KHG6'
  killed by its own bound of 1.0. Each about 20 s; run 2's data and seeds through `hpx2.py`. Runs §25, SPN "HPX runs 3
  and 4".
  `plans/exp-plan.md` (14 Dec 2026, Tom: "1 2", the second): EXP's plan, before any script: GBM's sky exposure built
  from the orbit (565 km, 25.6°, Earth's limb, GBM's own SAA polygon from astro-gdt-fermi), since no GBM exposure map
  is published, against the bursts' declination bands of CBU run 7. Kills KEXM, KEXD. SPN "The EXP plan".
  `runs/exp/` (14 Dec 2026, Tom: "1 2"): `exp.py` (run 1; needs astro-gdt-fermi for the SAA polygon, astropy, scipy;
  fetches the bursts from HEASARC, not committed; about a minute), `run1.txt`. KEXM not killed (poles 1.33 the
  equator, south 0.93 the north, SAA 13 % of time); KEXD killed by D2 (the bursts' quadrupole +3.1σ from even, −3.0σ
  from the model: half the excess Earth blocking predicts). Runs §26, SPN "EXP run 1".
  `plans/bxp-plan.md` (14 Dec 2026, Tom: "run the BATSE exposure test"): BXP's plan, before any script: the 1,637 4B
  bursts against BATSE's published T(δ) (the 4B table, `4br_grossc.exposure`), and EXP's geometric model at BATSE's
  orbit against the measured curve. Kills KBXE, KBXM. SPN "The BXP plan".
  `runs/bxp/` (14 Dec 2026, Tom: "run the BATSE exposure test"): `bxp.py` (run 1; needs astropy, scipy; fetches the
  exposure table from the BATSE team's site and the 4B bursts from HEASARC, neither committed; under a minute),
  `run1.txt`. KBXE not killed (the 1,637 bursts fit the published exposure, χ² 0.71 on 7 df; moments within 0.4σ; the
  even sky's quadrupole 3.5σ off); KBXM killed (the geometric model gives 1.198 against the measured 1.227, not an
  overshoot). Runs §27, SPN "BXP run 1".
  `plans/psl-plan.md` (14 Dec 2026, Tom: "yes, write the plan for nonlinear gravity"): PSL's plan, before any script:
  PRH's first nonlinear order and Mercury's perihelion by the SHV's own method, two pivots' hemispheres in gnomonic
  slopes in place of the whole-sphere Green's function; predicts the ray's read carries an angle at second order, the
  paint fills both hemispheres (one sufficed at first order), the sum reproduces PRH's operator and β = 1, π
  cancelling between the source's 1/(8π) and the azimuth's 2π, and the advance 3M/p of a turn with no π. Kill KPS. SPN
  "The PSL plan".
  `runs/psl/` (14 Dec 2026, Tom: "yes"): `psl.py` (run 1; sympy and mpmath at 80 digits, about two minutes),
  `run1.txt`; `run1_first.txt` and `run1_second.txt` are two faults in the check, kept (sympy's indefinite integral
  with c symbolic drops the arctangent; the written-out read cancels on the pivot's own line past 80 digits). KPS not
  killed: two pivots' reads in slopes give PRH's operator to 10⁻³⁰, β = 1 with g_00 free of π, Mercury's 42.98″ a
  century as 3M/p of a turn; each ray's read needs an arctangent, the far pivot reads (π/4 − 1/2)M²/D², each share
  naming π/4 and cancelling. Runs §28, SPN "PSL run 1".
  14 Dec 2026, R1651 (Tom: "showing that read and write geometry can generate the same results is the result."): PSL's
  account reworded in the physics paper, runs §28 and CLAUDE.md: the angle a ray and both pivots are the ball's write
  geometry met on the one stage, not costs of the read; two routes, one answer.
  `plans/gwr-plan.md` (14 Dec 2026, Tom: "yes, write the plan for the radiation run"): GWR's plan, before any script:
  the quadrupole formula's power and the binary pulsars' decay by the read route (two pivots' hemispheres in slopes,
  the orbit in the half-slope of the true anomaly) against the write route (the sphere held whole, the angle);
  predicts each pivot reads exactly half at any tilt, the 32/5 and Peters–Mathews's f(e) exactly, ⟨P⟩ free of π and
  Ṗ_b in P_b keeping π^{8/3} from the orbit's turn, and both pulsars' GR values and measured ratios. Kill KGW. SPN
  "The GWR plan".
  `runs/gwr/` (14 Dec 2026, Tom: "yes"): `gwr.py` (run 1; sympy and mpmath, under two minutes; the pulsars' values
  from Weisberg and Huang 2016 and Kramer et al. 2021, read in the run, papers not committed), `run1.txt`;
  `run1_first.txt` a fault in the check (sympy did not close W3's difference). KGW not killed: each pivot reads
  exactly half the quadrupole flux at any tilt, (1/5)⟨Q⃛²⟩ and the circular 32/5 with no π; the orbit in the
  half-slope gives Peters–Mathews's f(e); B1913+16 at 0.9983 (−1.0σ) and the double pulsar at 0.99998 (−0.4σ) of the
  read route's Ṗ_b. Runs §29, SPN "GWR run 1".
  `plans/twp-plan.md` (14 Dec 2026, Tom: "yes, then proceed"): TWP's plan, before any script: TWB's two-body paints
  (momentum, kinetic, the delay of arrival) read by two pivots in gnomonic slopes, each body a uniform ball; predicts
  a ray's reads polynomials, the facing pivot's exact m/D, m, m(D + b²/(5D)), a tilted pivot's shares summing with the
  mass share's rate cancelling only over both, Kidder's EIH and the double pulsar. Kill KTP. SPN "The TWP plan".
  `runs/twp/` (14 Dec 2026, Tom: "yes, then proceed"): `twp.py` (run 1; sympy and mpmath, under three minutes; TWB's
  double-pulsar values), `run1.txt`; `run1_first.txt` and `run1_second.txt` faults in the check (sympy's polar_lift in
  S₂, then D > b unknown). KTP not killed: the facing pivot reads m/D, m, m(D + b²/(5D)) exactly; tilted, the shares
  sum to 10⁻⁴⁰ and the mass share's rate, ±0.44998 in each hemisphere, cancels only in the two; TWB's Lagrangian with
  the read potentials gives Kidder's EIH exactly and the double pulsar at +0.49σ. Runs §30, SPN "TWP run 1".
  `papers/essays/42-one-pair-read-and-written.md` (14 Dec 2026, Tom: "let's turn out attention to the read write
  hypothesis and how the read and write differ in how they manage the bit, and the cycle that that creates."; "much of
  this is also been explored classically.   however, we have some new ideas that may finally explain how that are
  connected into a cycle."; "do the search first"; "this deserves a new essay."): essay 42, *One pair, read and
  written: the cycle the bit makes* (a baker kneading dough): the read holds the bit as a frame, the write as a
  choice; the handover, the read's corner become the next end, is the doubling map on slopes, 2s/(1 − s²) and ½(s −
  1/s), its record the read's binary word, run back only with the bits kept (CNS); only the Cauchy makes the cycle
  repeat (CBU); the classical pieces kept apart, each with what it lacks; the search (ten searches) found every piece
  and not the hinge; fences: a Haar-random qubit's tan(θ/2) has density 2t/(1 + t²)², not the Cauchy; the weight a
  premise; one bit a pass, the rivals' lean and Landauer's place predictions for OBP, not written. README row
  ("forty-two essays"), `essays.html` card, smoke count 42 (not run). SPN "Essay 42 and the cycle search".
  `plans/obp-plan.md` (14 Dec 2026, Tom: "write the RWC plan"): OBP's plan, before any script: the read–write cycle's
  bookkeeping on slopes. L, one bit a pass: the rational coboundary T′(s) = 2(1 + T(s)²)/(1 + s²) on both branches
  telescopes the stretch, ln 2 under the Cauchy; checked exactly, along fair orbits, on LIGO and KiDS (within 0.01
  nats) and for the rivals after six passes. V, the rivals lean (Bayes–Laplace, Jeffreys, the log-normal matched in
  quartiles): the depth-m lean D_m rises to KL(ν‖μ)/ln 2, and the passes drive it down. E, what a pass forgets: H(b₁ |
  T(s)) = 1 − [KL(ν‖μ) − KL(T#ν‖μ)]/ln 2, one bit only under the Cauchy; Landauer's kT ln 2 a reading, no
  thermodynamics tested. Kills KRL, KRV, KRE. No probe made. SPN "The OBP plan".
  `runs/obp/` (14 Dec 2026, Tom: "run rwc"): `obp.py` (run 1; SymPy, mpmath and numpy, forty seconds; LIGO and KiDS
  through `runs/bit/bit.py`'s loaders), `run1.txt`. KRL, KRV and KRE not killed: the coboundary closes, the stretch is
  ln 2 a pass (10⁷ orbit points within 3·10⁻⁶, LIGO −0.229%, KiDS +0.016%); the rivals lean by their relative entropy
  to the Cauchy (Bayes–Laplace 0.0323, Jeffreys 0.543, log-normal 0.0409 bits) and each pass spends it; a pass forgets
  0.972, 0.764, 0.977 bits under them, one under the Cauchy, within the estimator's bias of one on the data. The
  log-normal's D₂ is zero by its quartile matching, its lean starting at m = 3. Runs §31, SPN "OBP run 1"; essay 42's
  §4, Landauer item and §7 fence, and its README row, carry it.
  OBP in *Reads and Writes* (14 Dec 2026, Tom: "proceed", after "what was learned"): `papers/readers-and-writers.md`,
  the central hypothesis gains "One bit a pass, and what a pass forgets" before "The cycle closed into a loop,
  measured" (the stretch, the lean, the forgetting, each with its numbers; the relative entropy never rising, the
  Cauchy the law the cycle goes to; Landauer a reading); "What already stands behind it" an OBP line; the historical
  context a bullet, "The doubling as information" (the Bernoulli shift, Shaw, Boole and Letac, Landauer, Barandes);
  "What kind of claim each is" a row. SPN "OBP in Reads and Writes".
  `plans/fdd-plan.md` (14 Dec 2026, Tom: "yes, write the plan for non-Cauchy data"): FDD's plan, before any script:
  OBP's lean, drive and forgetting on measured readings that are not Cauchy. LIGO's whitened strain (FWD's two
  segments) read five ways, s = |L/H| (the control) and ratios of totals of d squares, d = 1 to 4, whose law for
  equal-scale normals is F(d, d) (Jeffreys, Bayes–Laplace, F(3, 3), F(4, 4)); the model's leans, pushed leans and
  forgetting tabled from the formula first (d = 3 leans least, 0.0167 bits; d = 2 and 4 share D₂ exactly); KiDS
  reported, its d = 2 not predicted (ISO: isotropy fixes only d = 0 and 1). Kills KFC, KFL, KFD, KFE. Handle checked
  free. SPN "The FDD plan".

  14 Dec 2026 (Tom: "run fdd"): FDD run 1, `runs/fdd/fdd.py` and `runs/fdd/run1.txt`, about 50 s with the LIGO segment
  1245000000 fetched to `/tmp/bit-cache`. KFL and KFE killed on 1258000000 alone; everything held on 1245000000;
  record in the plan's Runs, runs §32, SPN "FDD run 1". `fdd.py` reads KiDS from BIT's cache itself: `runs/bit/bit.py`
  has no `__main__` guard, so importing it runs BIT run 1 and rewrites `runs/bit/run1.txt`.

  14 Dec 2026 (Tom: "yes", to writing the plan for option 1): `plans/fdc-plan.md`, FDC, why FDD's segment 1258000000
  departs from F(d, d). `runs/fdc/model.py` (output `model.txt`, about 15 s, reading `/tmp/bit-cache`) measures the
  two segments' second moments only and gives the models Z, C (Imhof's formula) and B (scale mixture over 1 s blocks);
  no lean of the data. The test is a 16 ms local shuffle against B. The same change puts `runs/bit/bit.py`'s run under
  `if __name__ == "__main__":`, so `from bit import ligo, kids` (OBP) no longer reruns BIT. SPN "The FDC plan".

  14 Dec 2026 (Tom: "run fdc"): FDC run 1, `runs/fdc/fdc.py` and `runs/fdc/run1.txt`, about 20 s from
  `/tmp/bit-cache`. KLS and KLC killed, L2 held: the departure of FDD's segment 1258000000 is in the whitened strain's
  marginal, not its dependence. Record in the plan's Runs, runs §33, SPN "FDC run 1".

  14 Dec 2026 (Tom: "yes, update the papers"): *Reads and Writes* gained "The lean read from how a reading is taken"
  (FDD and FDC), a claims row and a Checked bullet; essay 42 a line in §4 and a §7 item (PR 1172).

  14 Dec 2026 (Tom: "yes, write the plan for gamma-ray bursts"): `plans/grc-plan.md`, GRC, the read–write cycle on
  burst directions. `runs/grc/model.py` (about 1 min; fetches BATSE's 4B exposure, recomputes EXP's GBM model, reads
  no burst) gives the readings' exact leans under each sky and the estimator's spread from 400 drawn skies at each
  catalogue's size, the bands the predictions use. SPN "The GRC plan".

  15 Dec 2026 (Tom: "proceed"): GRC run 1, `runs/grc/grc.py` (run from `runs/grc`; imports `model.py`, which rewrites
  `model.txt` with only its timing lines changed: restore them) and `runs/grc/run1.txt`, about 1 min with the HEASARC
  queries. Every prediction held. Record in the plan's Runs, runs §34, SPN "GRC run 1".

  15 Dec 2026 (Tom: "yes, update the papers then write the plan"): GRC run 1 into *Reads and Writes* ("The lean read
  from how a reading is taken", its claims row and Checked bullet) and essay 42 (§7, sources). SPN "GRC in Reads and
  Writes".

  15 Dec 2026 (Tom: "yes, update the papers then write the plan"): `plans/vcy-plan.md`, VCY, where the vantages part
  on the read–write cycle: the five quantities (bits, stretch, lean from data, lean from a law, forgetting) by the
  slopes' route and the angle doubling's, with the same numbers predicted on LIGO 1245000000 and GRC's bursts and the
  costs counted. SPN "The VCY plan".

  15 Dec 2026 (Tom: "run vcy"): VCY run 1, `runs/vcy/vcy.py` (needs `/tmp/bit-cache` for LIGO and HEASARC for the
  bursts; about 15 min, most of it V4's exact fractions, capped at 900 s) and `runs/vcy/run1.txt`; `run1_first.txt` is
  the first output, whose V5 root count was of the wrong build (fixed in the script). KVA and KVC not killed. Recorded
  in the plan's Runs, runs §35, the physics paper's §13.2 (a row) and SPN "VCY run 1".

  15 Dec 2026 (Tom: "This is the entire thesis."): R1653, the thesis in one sentence (a fixed stage, endless paint K
  at a time, a bit a cycle), as a paragraph of *Reads and Writes*' Abstract after "The cull: K, not N", a line at the
  top of CLAUDE.md's "The sweep, the read and Ω", and SPN R1653.

  15 Dec 2026 (Tom: "The balance beam metaphore is good candidate for the mechanism of how the next act of the play is
  determined"): R1654, *Reads and Writes*' "The balance beam: a candidate mechanism for the next act" (before "The
  Cauchy as a number system", with a pointer from the Abstract's thesis paragraph), a CLAUDE.md line and SPN R1654.
  Its source is `papers/archive/the-balance.md` (§2, §21, §32, §37), still not for extraction.

  15 Dec 2026 (Tom: "The cool thing is that it does not need to be gravity that does the tipping, it is abstracted."):
  R1655, a closing passage of *Reads and Writes*' "The balance beam: a candidate mechanism for the next act", the
  CLAUDE.md line widened, SPN R1655.

  15 Dec 2026 (Tom: "Write the real time decision plan."): `plans/rtd-plan.md`, RTD, the beam levelled (R1654) as
  real-time decisions: LOCK, FIX and GEAR against the full-memory median and the log mean on BIT run 1's LIGO and KiDS
  slopes, from a cold start and through jumps. `runs/rtd/model.py` (about 40 s, no data) wrote the bands in
  `model.txt` before any data were read. SPN "The RTD plan".

  15 Dec 2026 (Tom: "Run rtd"): RTD run 1, `runs/rtd/rtd.py` (about 30 s on the BIT cache) and `runs/rtd/run1.txt`:
  KRA and KRB killed by narrow misses (KiDS's log mean 6.8% from the median against 5%; three jump recoveries a few
  cycles outside their bands), KRC not killed (no call a cycle). The lock matched the full record within 3 to 6% and
  never followed a jump. Plan Runs, runs §36, SPN "RTD run 1".

  15 Dec 2026 (Tom: "Rtd 2"): RTD run 2, `runs/rtd/model2.py` (about 6 min, the bands: 0.5th to 99.5th percentile over
  1,000 replicates), `runs/rtd/rtd2.py` (run 1's script, LIGO segment 1245000000 and a new KiDS shuffle) and
  `run2.txt`. KRB killed by FIX's steady RMS on LIGO alone (0.7% below its band), KRA and KRC not killed; run 1's
  misses were bands too narrow. Plan Runs (prediction then result), runs §36, SPN "RTD run 2".

  15 Dec 2026 (Tom: "2", after *The Unit Rule* was read again): `plans/tob-plan.md`, TOB, the beam with a third
  outcome (a hold band about the pivot, *The Unit Rule*'s odd register), against RTD's bare beam and a finer step on
  LIGO 1258000000, 1245000000 and KiDS. `runs/tob/model.py` (about 10 s, no data) wrote the closed form's check and
  the bands in `model.txt`. Not yet run. SPN "The TOB plan".

  15 Dec 2026 (Tom: "Run tob"): TOB run 1, `runs/tob/tob.py` (about 5 s on the BIT cache) and `runs/tob/run1.txt`:
  KTA, KTB, KTC not killed, 0 of 69 banded numbers out. The hold band lowers the steady error toward √(δ/2) and beats
  a finer step at the settle-follow trade (0.69 to 0.77); the finer step changes nothing. Plan Runs, runs §37, SPN
  "TOB run 1".

  15 Dec 2026 (Tom: "Band with gear plans"): `plans/bgr-plan.md`, BGR, TOB's hold band with RTD's gear on LIGO
  1258000000, 1245000000 and KiDS. `runs/bgr/model.py` (about 30 s, no data) wrote the bands in `model.txt`. Not yet
  run. SPN "The BGR plan".

  15 Dec 2026 (Tom: "Run bgr"): BGR run 1, `runs/bgr/bgr.py` (about 5 s on the BIT cache) and `runs/bgr/run1.txt`:
  KGA, KGB, KGC not killed, 1 of 84 numbers out. The band with the gear settles below both parents and follows like
  the gear. Plan Runs, runs §38, SPN "BGR run 1".

  15 Dec 2026 (Tom: "Update the papers"): RTD, TOB and BGR carried into the papers: the beam paragraph of
  `papers/readers-and-writers.md` (the central hypothesis), a "Tested since" subsection of `papers/unit-rule.md` (before the BTL one) and a
  §13.2 row of `papers/reads-and-writes-physics.md`; SPN "RTD, TOB and BGR in the papers". No new rule.

  15 Dec 2026 (Tom: "yes, write the plan for non-Cauchy streams"): `plans/tix-plan.md`, the beam's hold band as a
  meter of the tail index on FDD's F(d, d) readings of LIGO strain beside the turn; `runs/tix/model.py` (seed
  20261222, about 3 minutes) writes `runs/tix/model.txt`, the exact steady states and the 1,000-stream bands. SPN "The
  TIX plan".

  15 Dec 2026 (Tom: "run tix"): `runs/tix/tix.py` (about 10 s with the strain cached) writes `runs/tix/run1.txt`; plan
  Runs, runs §39, SPN "TIX run 1". KXA, KXB, KXC not killed: the wide band read the tail index of five laws within
  0.89 to 1.01 of α on both LIGO segments.

  15 Dec 2026 (Tom: "Update the papers"): TIX carried into the papers: the beam paragraph of
  `papers/readers-and-writers.md`, "The slot's width (TIX)" in `papers/unit-rule.md`'s "Tested since" subsection, a
  §13.2 row of `papers/reads-and-writes-physics.md`; SPN "TIX in the papers". No new rule.

  15 Dec 2026 (Tom: "yes, write the plan for the Hill race"): `plans/hlr-plan.md`, the beam's tail meter against
  Hill's estimator on TIX's streams; `runs/hlr/model.py` (seed 20261224, about 4 minutes) writes `runs/hlr/model.txt`.
  SPN "The HLR plan".

  15 Dec 2026 (Tom: "run hlr"): `runs/hlr/hlr.py` (seconds with the strain cached) writes `runs/hlr/run1.txt`; plan
  Runs, runs §40, SPN "HLR run 1". KHA killed by Hill at k = 4096 alone; the beam matched Hill with about 256 stored
  values and lost to 1,024 by 1.7.

  15 Dec 2026 (Tom: "yes, write the plan for the write's information"): `plans/wri-plan.md`, the write framed in
  information theory (bits per write as log₂ K less the two heats' contrast; a sum of faces keeping the binomial's
  bits); `runs/wri/model.py` (seed 20261225, about 3 minutes) writes `runs/wri/model.txt`. SPN "The WRI plan".

  15 Dec 2026 (Tom: "run wri"): `runs/wri/wri.py` (seconds with the data cached) writes `runs/wri/run1.txt`; plan
  Runs, runs §41, SPN "WRI run 1". KWC killed (faces summed in time order); the write's bits held at every K.

  15 Dec 2026 (Tom: "yes, record the ruling"): R1656, a write is a word of log₂ K bits over the whole sweep (a byte at
  K = 256), the bit its first digit; in SPN, in `papers/readers-and-writers.md` ("A write is a word", after "One
  cycle, operationally") and as a standing rule in CLAUDE.md.

  15 Dec 2026 (Tom: "yes, record the ruling"): R1657, K is what the read compresses to and the one thing a reader has,
  its own capacity; the origin stays two points. In SPN after R1656, in `papers/readers-and-writers.md` ("K is the
  reader's own", after "A write is a word") and as a standing rule in CLAUDE.md.

  15 Dec 2026 (Tom: "yes.   it fits and is clean."): R1658, the SHV is K geometry and the DHV N geometry; in SPN after
  R1657, in `papers/readers-and-writers.md` ("K geometry and N geometry", after "K is the reader's own") and as a
  standing rule in CLAUDE.md under the two vantages.

  15 Dec 2026 (Tom: "update the papers and essays"): R1656–R1658 and HLR carried into part 1 (thesis paragraph, three
  key rows), the physics paper §13.1 (K against N) and §13.2 (HLR in the tail-index row; a WRI row), the unit-rule
  paper (HLR), essay 42 §7 and essay 37 §6, the essays' README and `essays.html`; SPN "R1656–R1658 and HLR in the
  papers and essays".

  15 Dec 2026 (Tom: "yes, do the wording fixes then write the digit plan"): the TIX and HLR tail reading reworded as a
  writer's carried moment (the pivots' variance in six running sums) in the runs file, the unit-rule paper, the
  physics paper §13.2, part 1 and essay 42; KAL's instrument "keeps", not "learns"; SPN "The meters reworded".

  15 Dec 2026 (Tom: "yes, do the wording fixes then write the digit plan"): `plans/dgt-plan.md`, `runs/dgt/model.py`
  and `model.txt`: DGT, where a word's bits go, digit by digit and slot by slot; predictions G1 to G3, kills KGA to
  KGC; SPN "The DGT plan".

  15 Dec 2026 (Tom: "yes, record the hypothesis and write the plan"): SPN "The K-is-mass hypothesis" (open, three
  readings) and "The KMS plan"; `plans/kms-plan.md`, `runs/kms/model.py` and `model.txt`: reading (c) on Fermi GBM
  photons, predictions M1 to M3, kills KMA to KMC.

  15 Dec 2026 (Tom: "proceed"): DGT run 1 (`runs/dgt/dgt.py`, `run1.txt`; no kill: a word's missed bits lie at the
  stage's two ends, mirrored, the corner full) and KMS run 1 (`runs/kms/kms.py`, `run1.txt`; KMA killed at T = 10 s by
  one bin of steeply falling rate, M2 and M3 held: K_eff = √(πen/2) on measured photons); the runs recorded in both
  plans, the runs file §42 and §43, and SPN "DGT run 1" and "KMS run 1".

  15 Dec 2026 (Tom: "knowing k is connection to physics so it's important"; "yes, record the ruling and do the
  search"): R1659, knowing K is the connection to physics, measured only when routes sharing no premise agree on one
  thing; in SPN after "KMS run 1", in `papers/readers-and-writers.md` ("K is the connection to physics", after "K
  geometry and N geometry") and as a standing rule in CLAUDE.md under the sweep.

  15 Dec 2026 (Tom: "yes, record the ruling and do the search"): SPN "The K search": where K could be had by two
  routes (receptors, E. coli's clusters, silicon photomultipliers, two-channel ratio sensors), and the step–reach tie
  worked out: its exponent the tail index, its constant the law (the turn 4/w², receptor occupancy 16/w²).

  16 Dec 2026 (Tom: "yes, record it and park the plan"): SPN "The SiPM's two Ks, parked": an SiPM is an occupancy
  sensor (step–reach constant 16) with two Ks by construction, N cells and about π√N levels its count tells apart; no
  open spectra found, so no plan yet.

  16 Dec 2026 (Tom: "yes, knowing what it should be from logic is a good starting point"): SPN "What K must be, from
  logic": K ≥ 2, the exact bit alone, K = 2^m (or 2^a times Fermat primes), K finite, K buys resolution not reach;
  reasoning, not a run; the word-act tension left for the owner.

  16 Dec 2026 (Tom: "Restore the sweep results in a bit .   I don't think bytes works for one sweep, maybe bytes are a
  synthesis similar to dhv."): R1660, one sweep results in a bit; a word of log₂ K bits is a synthesis of sweeps,
  perhaps as the DHV holds a whole (open); superseding R1656's one-word act. In SPN, part 1 ("A sweep leaves a bit; a
  word is a synthesis" in place of "A write is a word", the thesis paragraph, two status rows, R1644's, R1657's,
  R1658's and R1659's paragraphs), the physics paper (§13.1, §13.2's row, the BIT account), essays 1, 16, 41 and 42
  (§7 rewritten), the README, `essays.html`, and CLAUDE.md (R1656's line replaced).

  16 Dec 2026 (Tom: "don't't think k is special, it is as large as it needs to be, and probably a second choice after
  selecting the thumb"; "Small k is a focus, large k is diffused"; "Yes"): R1661, K is not special, set after the
  thumb as large as it needs to be, small K a focus and large K diffused; R1657's "one thing a reader has" withdrawn.
  In SPN, part 1 ("K is set after the thumb" in place of "K is the reader's own", the thesis paragraph, a status row,
  R1658's and R1659's paragraphs), the physics paper §13.1, essays 37 §6 and 42 §7, the README, `essays.html` and
  CLAUDE.md (R1657's and R1659's lines revised, R1661's added).

  16 Dec 2026 (Tom: "K is the apreture"; "For now it's just a metaphore.   Large k more towards N son there is a trade
  off, small k sees less per sweep,"; "Yes, first reading"): R1662, K a trade-off between the geometries, small K
  exact and holding little per sweep, large K holding more per sweep toward N at roots and parts; a sweep writes one
  bit whatever K; "aperture" a metaphor only. In SPN, part 1 ("The trade-off in K", after "K is set after the thumb",
  and a status row) and CLAUDE.md.

  16 Dec 2026 (Tom: "K can also be tightly packed around the corner which is the apreture"; "Point is k has options
  and they mirror the normal settings that people are familiar with,"; "Yes, k is the readers to adjust"): R1663, K's
  options the reader's to adjust, mirroring instruments' settings (thumb the zoom, K the resolution, the packing about
  the corner the aperture, equal heat the default curve, a synthesis exposures stacked), with the packing's bits at K
  = 256; R1661's "naming no setter" withdrawn for K, kept for the thumb. In SPN, part 1 ("The reader's settings", a
  status row, "K is set after the thumb" reworded) and CLAUDE.md (a new rule, R1661's line revised).

  16 Dec 2026 (Tom: "Update the papers and essays"): R1661–R1663 carried out: the physics paper §13.1 (K adjusted by
  the reader after the thumb, with its packing; the trade-off along the K–N axis), essay 37 §6 (K the reader's to
  adjust), essay 42 §7 (a paragraph on the trade-off and the reader's settings, the header to R1663), the essays'
  README and `essays.html`.

  16 Dec 2026 (Tom: "Can we show how to create a bytes as a synthesis of reads, similar to parallax"; then "Yes ,
  both"): BYS, a byte as a synthesis of reads. `plans/bys-plan.md` (predictions first), `runs/bys/bys.py` and
  `run1.txt` (none killed: parallax, the pivot moved by a table of 255 corners from roots, and the handover, the paint
  moved by the doubling map exact in integers, give the same byte and bits on every LIGO and KiDS slope), runs §44,
  part 1's "A sweep leaves a bit" paragraph and row, SPN "BYS run 1". The page `byte-synthesis.html` shows both routes
  on the chord (v = s/(1 + s), no angle), eight reads stepped or played, the bits side by side; `?s=` sets the slope,
  `?play=1` plays; the corners built in the page by the same root recurrence, the slope drawn as |x/y| from a point
  even in the disc. Listed in `demos.html` and CLAUDE.md. Probe: 2,000 random slopes, both routes equal to the direct
  slot, no page errors.

  16 Dec 2026 (Tom: "Wow, this seems a clean insight, reads synthesis into bytes or writes as we call them"; then
  "Yes. This fits our entire thesis"): R1664, reads are synthesized into writes: a write the slot kept of K, a
  synthesis of log₂ K reads, a bit each (a byte eight reads), one write by parallax or the handover (BYS run 1). In
  SPN, part 1 ("Reads are synthesized into writes" after "A sweep leaves a bit", D4 widened, a status row, the thesis
  paragraph) and CLAUDE.md (a new rule; R896's and R1644's lines revised).

  16 Dec 2026 (Tom: "Update the papers and essays"): R1664 and BYS carried out: the physics paper (§13.1's close, the
  §13.2 row now "What a write carries", the BIT account), essays 1 and 16 (a read one bit, a write a synthesis of log₂
  K reads), essay 42 (§2 on the write, §7 a paragraph on BYS's two ways and R1664, the header), the essays' README and
  `essays.html`.

  16 Dec 2026 (Tom: "So writes are paralax"; then "Yes and update the papers and essays"): R1665, writes are parallax:
  a write reads put together from moved pivots, by a shift (tangent addition, R1595's parallax) or a stretch (the
  handover, a zoom), a place among K slots, not a scale; the shift checked equal to BYS's moved corner on a million
  slopes. In SPN, part 1 ("Writes are parallax", "Three levels" amended, a status row), CLAUDE.md (a new rule, R1640's
  line revised), the physics paper's BIT account, essay 42 §7 and its header, the essays' README and `essays.html`.

  16 Dec 2026 (Tom: "Separating k geometry from n  geometry is what is new"; then "You have searched for this numerous
  times"): R1666, the separation of K geometry from N geometry is what is new, a framing resting on the searches
  already made, not a new number. In SPN, part 1 ("K geometry and N geometry" and its status row), the physics paper
  §13.1, CLAUDE.md's R1658 line (with "don't propose searching it again").

  16 Dec 2026 (Tom: "Update the papers and essays"): R1666 carried out: the physics paper §13.4 (what is new is the
  axis, not a number), essay 37 §6 (a paragraph), essay 42 §7 (the vantages paragraph), essay 16 (a "Since (16
  December 2026)" note in §14), the essays' README (rows 16, 37, 42) and `essays.html` (entries 16, 37, 42).

  16 Dec 2026 (Tom: "Dhv is a synthesis of reads as well,. Writes are just another kind of synthesis"; then "Yes"):
  R1667, writes and the DHV two kinds of synthesis of reads (a write stops at K slots, K geometry; parallax a scale;
  the DHV the whole, N geometry; one read neither). In SPN, part 1 ("Two kinds of synthesis", R1660's paragraph and
  "Three levels" amended, a status row), CLAUDE.md (a new rule, R1660's and R1640's lines), the physics paper §13.1,
  essay 42 §7 and header, essay 37 §6, the essays' README and `essays.html`.

  16 Dec 2026 (Tom: "Let's the put the parallax to work organizing bytes."): PBY, parallax organizes bytes.
  `plans/pby-plan.md` (predictions first), `runs/pby/pby.py` and `run1.txt`: BYS's moved pivots carried on to 24 bits
  a slope, one root a read, no table; on LIGO and KiDS the addresses exact at 8, 16 and 24 bits, ordered, LIGO's slots
  filling to Miller's chance shortfall with the edges fixed from K alone; none killed. Runs §45, SPN "PBY run 1", part
  1's "Writes are parallax" paragraph and a status row. No page.

  16 Dec 2026 (Tom: "Proceed", after PBY): PIW, the parallax index at work. `plans/piw-plan.md` (predictions first),
  `runs/piw/piw.py` and `run1.txt`: two LIGO streams addressed apart merge by address into their joint sort and are
  looked up in each other exactly through the 16-bit index, the step-out share Poisson's to the third digit, the union
  at Miller's chance shortfall; quantile edges sent across double it; none killed. Runs §46, SPN "PIW run 1", part 1's
  "Writes are parallax" paragraph and a status row. No page.

  16 Dec 2026 (Tom: "Yes and proceed", to the catalogue-matching plan): XMT, Hipparcos-2 matched to Gaia DR3 through
  the parallax index about Alcyone. `plans/xmt-plan.md` (predictions first), `runs/xmt/fetch.py` (the data to
  XMT_CACHE, not committed; Hipparcos-2 from VizieR's CfA mirror, CDS's TAP resetting on the day), `runs/xmt/xmt.py`
  and `run1.txt`: the same pairs as astropy and the brute force, Gaia's published best neighbour for 99.73%; none
  killed. Runs §47, SPN "XMT run 1", part 1's "Writes are parallax" paragraph and a status row. No page.

  16 Dec 2026 (Tom: "Update the papers and essays"): PBY, PIW and XMT carried out: the physics paper §13.1 (the axis
  put to work), the parallax paper (a 16 December iteration), essay 16 (a later "Since (16 December 2026)" note),
  essay 42 §7 (a paragraph, the header), the essays' README (rows 16, 42) and `essays.html` (entries 16, 42).

  16 Dec 2026 (Tom: "Yea and run it", to the Pleiades plan): PLM, the Pleiades from Gaia DR3 proper motions read as a
  pair. `plans/plm-plan.md`, `runs/plm/fetch.py` (the data to PLM_CACHE, not committed), `plm.py` and `run1.txt`
  (killed: the field shares the bearing, the median was the field's), `plm2.py` and `run2.txt` (its own prediction;
  killed on purity only: recovery 99.29%, tangential speed 31.90 against 32.02 km/s, the moving-cluster slope 0.864),
  `plm2_posthoc.py` and `run2-posthoc.txt` (the strays, reported). Runs §48, SPN "PLM runs 1 and 2", a status row in
  part 1. No page.

  16 Dec 2026 (Tom: "if we are making progress, please proceed"): PLM run 3, its own prediction: the pivot moved to
  the cluster's speed, the Pleiades held at the corner; none killed (recovery 96.10%, purity 82.70%, field strays 63,
  31.90 km/s). `runs/plm/plm3.py`, `run3.txt`; runs §48, SPN "PLM run 3", part 1's "Writes are parallax" paragraph and
  its status row.

  16 Dec 2026 (Tom: "Update the papers and essays"): PLM carried out: the physics paper §13.1 (a paragraph after the
  index put to work), the parallax paper (a later 16 December iteration: the moving-cluster method), essay 42 §7 (a
  paragraph, the header), the essays' README (row 42) and `essays.html` (entry 42).

  16 Dec 2026 (Tom: "Yes, write the Hyades plan and run it"): HYC, the Hyades' convergent point from bearings alone.
  `plans/hyc-plan.md` (predictions first), `runs/hyc/fetch.py` (the data to HYC_CACHE, not committed; the member list
  from VizieR's IDIA mirror, the CfA mirror and CDS not answering), `runs/hyc/hyc.py` and `run1.txt`: the point 0.145°
  from the DHV's mean velocity, distances by v_r and tan λ agreeing with Gaia's parallaxes to 1.0068 ± 2.0%, the space
  speed 46.32 against 46.43 km/s; none killed. Runs §49, SPN "HYC run 1", part 1's "Writes are parallax" paragraph and
  a status row. No page.

  16 Dec 2026 (Tom: "Update the papers and essays"): HYC carried out: the physics paper §13.1 (a paragraph after
  PLM's), the parallax paper (a last 16 December iteration), essay 42 §7 (a paragraph, the header), the essays' README
  (row 42) and `essays.html` (entry 42).
  16 Dec 2026 (Tom: "Yes, write the PLM run 4 plan and run it"): PLM run 4, the parallax as a second moved pivot. Its
  prediction was committed before the script (KSA to KSD); a second member list, Hunt & Reffert 2023 (VizieR
  J/A+A/673/A114/members, Melotte 22, from the IDIA mirror), is fetched by `runs/plm/fetch4.py` into the cache. None
  killed: recovery 96.10%, no field star left (run 3: 63), 129 of the 140 selected stars outside Babusiaux's list in
  Hunt & Reffert's, purity 99.12% against both. `runs/plm/plm4.py`, `run4.txt`; post hoc `plm4_posthoc.py`,
  `run4-posthoc.txt` (where the unlisted lie: as central as the members). Runs §48 (retitled "runs 1 to 4"), SPN "PLM
  run 4", part 1's PLM sentence and status row.
  16 Dec 2026 (Tom: "update papers and essays"): PLM run 4 carried out: the physics paper §13.1 (sentences after PLM's,
  before HYC's), the parallax paper (a "16 December, after" iteration), essay 42 §7 (a
  paragraph after PLM's), the essays' README row 42 and `essays.html` entry 42.
  16 Dec 2026 (Tom: "Run blind clusters"): BLC, PLM's route frozen and run blind on Praesepe and α Persei. The plan
  and predictions (KBP1 to KBP4, KBA1 to KBA4) were committed before the stars were fetched; `runs/blc/fetch.py` takes
  two Gaia DR3 cones (radius 5° scaled by distance) and Hunt & Reffert 2023's members of each into /tmp/blc-cache.
  Praesepe none killed (99.55% recovery, 99.02% purity); α Persei all four killed, the bearing's mode the crowded
  field's. `runs/blc/blc.py`, `run1.txt`; post hoc `blc_posthoc.py`, `run1-posthoc.txt`. Runs §50, SPN "BLC run 1",
  part 1's PLM sentence and a status row.
  16 Dec 2026 (Tom: "Run BLC run 2"): BLC run 2, its prediction committed before the script (KCL, KCP, KCA 1 to 4).
  The first read made the mode of a word (bearing slot, speed slot about the cone's median q), the rest frozen; run on
  the Pleiades (PLM's cache, `hr23.tsv`), Praesepe and α Persei. None killed: recovery 100%, 99.55%, 93.96%; purity
  98.01%, 99.02%, 96.51%. `runs/blc/blc2.py`, `run2.txt`. Runs §50 (retitled "runs 1 and 2"), SPN "BLC run 2", part
  1's sentence and status row.
  16 Dec 2026 (Tom: "Update papers and essays"): BLC carried out: the physics paper §13.1 (sentences after PLM run
  4's, before HYC's), the parallax paper (a "16 December, latest" iteration), essay 42 §7 (a paragraph after PLM's and
  the header), the essays' README row 42 and `essays.html` entry 42.

  16 Dec 2026 (Tom: "yes, write it and then run it.", to the index on a stream with no end): ENS, the parallax index on an
  endless stream. `plans/ens-plan.md` (predictions first), `runs/ens/ens.py`, `run2.txt` and `run3.txt`. Run 1 stopped by
  my code (a segment with a gap); run 2 void by my set-up (one usable segment in the stretch chosen); run 3 on the longest
  O3a stretch with both detectors observing, 32 segments and 66.6 million slopes. Run 3: the parallax index at K = 2¹⁶
  within 1% of Miller's chance at every N from 2²⁰ to the whole, nothing rebuilt; edges from the first 2²⁰ slopes level
  at their sample's chance, 61 times as short by the end; every segment within twice Miller's; none killed. Not yet in
  the runs file, SPN or the papers. No page.

  16 Dec 2026 (Tom: "merge it and update the papers and essays"): ENS carried out: runs §51, SPN "ENS runs 1 to 3", part
  1 (a sentence in "Writes are parallax" after PIW's and a status row), the physics paper §13.1, the parallax paper (a
  "16 December, at the end" iteration), essay 16 (a "Since (16 December 2026), last" note), essay 42 §7 (a paragraph and
  the header), the essays' README (rows 16, 42) and `essays.html` (entries 16, 42).

  16 Dec 2026 (Tom: "yes, write it and run it"): ENS run 4, a stream that leans. `runs/ens/ens4.py`, `run4.txt`: run
  3's segments read as FDD's ratios of totals (d = 2, 6). A first attempt stopped by my code; then none killed. The
  parallax index floors at the paint's lean (the model's to 2.5%); the stage's edges beat a sample's below the sample's
  chance (d = 2, 1.28 times) and lose above it (d = 6, 5.3 times). SPN "ENS run 4". No page.

  16 Dec 2026 (Tom: "Update the papers"): ENS run 4 carried out: runs §51 (heading now runs 1 to 4), part 1 (the
  status row and a sentence in "Writes are parallax" after run 3's), the physics paper §13.1, the parallax paper (a "16
  December, last" iteration), essay 16 (a paragraph after its ENS note), essay 42 §7 (a paragraph) and the essays' README
  (rows 16, 42) and `essays.html` (entries 16, 42).

- `plans/knv-plan.md`, `runs/knv/` (16 Dec 2026; Tom: "ok, proceed with plan and run test"): KNV, the median against
  the weighted mean on values known later. Data: the PDG 2026 Review through its Python package (`pip install pdg`,
  2026.0; database sha256 40dc2587…453fe; CC BY 4.0), read from the package's own `pdg.sqlite`, nothing committed.
  Run 1: 172 quantities. The weighted mean is nearer in 0.628 and its 1σ interval holds in 0.471. The median is no
  better where the weighted mean fails, and its order interval undercovers by 22 points; the older values lean
  together. KK1, KK2 not killed; KK3, KK4 killed. SPN "KNV run 1". Not yet in the papers. No page.

- `plans/obc-plan.md`, `runs/obc/` (16 Dec 2026; Tom: "plan and run the one-bit correlator"): OBC, the one-bit
  correlator against the same correlation by sweeps. Run 1 on LIGO H1 (GPS 1243394048, from the cache), whitened and
  band-passed, lags 1 to 32: Van Vleck within 0.0038 of the full-resolution ρ, the sweeps' pivots within 0.0037, the two
  within 0.0006 of each other; none killed. SPN "OBC run 1". Not yet in the papers. No page.

- `plans/stock-take-dec-2026.md` (17 Dec 2026; Tom: "write the stock-take page and the band rule"): every run sorted
  into where the read did better at a measured size, matched, or lost; the pattern (it wins where the carried route
  must declare what it does not know, where the sample is contaminated, and where the arithmetic is the question); the
  next runs aimed there; and the band rule, R1668. SPN "The stock-take of 17 December", "R1668".
- `plans/crv-plan.md`, `runs/crv/` (18 Dec 2026, R1690; Tom: "the relation itself creates the curve"). CRV is a note with six exact checks.
  - **The claim.** An anchored pair's shares compose as (s + t)/(1 − κst), with κ the trade's sign: the sphere's gnomonic chart, the hyperbolic plane's and relativistic velocities all follow this one rule.
  - **The checks.** The kept weight 1/(1 + κs²); the shortfall from a sum, κst(s + t); the corners for each sign; a loop's leftover turn equal to κ × area (ten triangles, to 10⁻³⁹); geodesics straight in the slope chart.
  - **Runs.** Run 1 killed the sphere's chart on the script's form; run 2 passed it.
  - **Status.** A reproduction; the reading is ours. SPN "R1690".
- `plans/relation-spaces.md` revised (18 Dec 2026, R1689; Tom: "I think relation spaces are like h and v, different, but
  anchored to each other, cant have one without the other"): the test is anchoring (neither part had without the other)
  and difference, not a kept whole; re-sorted into anchored pairs (directions, oscillations, amplitudes, polarization,
  an event's time and place, a particle's energy and momentum, a free particle's place and momentum) and buckets
  (isotopes, parent and daughter, pools, alleles, two detectors); KDT run 2 aimed at a turn, a boost and a shear, each on
  an anchored pair. SPN "R1689".
- `plans/relation-spaces.md` (18 Dec 2026, R1688; Tom: "we should catalog known relation spaces. just being related is
  not enough."): the test (a whole the physics keeps, what one gains the other loses, the trade named), the strict
  relation spaces in amplitudes and in amounts with their data and the series' runs, the pairs that fail (KDT's caesium
  and GPS), and the direction flagged. SPN "R1688".
- KDT run 1 (18 Dec 2026; Tom: "run KDT"; `runs/kdt/kdt.py`, `run1.txt`, `readings.py`, `run1-readings.txt`,
  `data-sha256.txt`): killed in each part on one statistic (Newport's crossing count by a rounded band; the caesium
  slope −0.3014 against −0.3126 and R₀ 0.82; ALGO east's residual r.m.s.); the classes' laws hold (the tide share the
  Cauchy at i with nothing fitted, the caesium ratio a line in ln s, straight GPS lines). SPN "KDT run 1".
- `plans/kdt-plan.md` and `runs/kdt/` (KDT, 18 Dec 2026; Tom: "yes, plan the data test"): the plan for KFM on
  measured data, one relation per class (tides, Cs-134/Cs-137 decay, GPS places), predictions, kills and bands
  (`runs/kdt/bands.py`, `bands.txt`, no data read). Not yet run. SPN "KDT plan".
- `plans/kfm-plan.md` and `runs/kfm/` (KFM, 18 Dec 2026; Tom: "what I want to do is apply cautchy to relations other
  than geometry", then "yes"): exact mathematics, sympy, two runs. A relation's share keeps the weight 1/Q(1, s), Q the
  quadratic form its recombination keeps: definite the Cauchy at the eigenvalue, a square an even law, two lines flat in a
  logarithm; non-geometric relations sorted by their equations; a damped oscillation's x′/x the Cauchy at its pole. Step 2,
  a blind data test, is to have its own code. SPN "KFM run 1 and 2".
- `plans/cauchy-own-terms.md` (18 Dec 2026; Tom: "seems like cautchy is what emerges from relation space not geometry",
  "if we can show cauchy is a concept that emerges independent from geometry, ..."): a working note, no run, checked in
  sympy. Relations compose by linear recombination (Möbius); of the three one-parameter compositions only relating reaches
  every way of standing, ends included, and its weight is 1/(1 + s²); the handover is s ⊕ s; geometry a drawing of it.
  Part I §2's sentence corrected. SPN "R1686".
- R1685 (18 Dec 2026; Tom: "so it's not k and n geometry it's k and n relational spaces."): K geometry and N geometry
  renamed the K and N relation spaces in *Reads and Writes*, the physics paper, `unit-rule.md`, essays 16, 37 and 42, the
  README, `essays.html` and CLAUDE.md. SPN "R1685".
- R1684 (18 Dec 2026; Tom: "don't say everything that exists has a relation space.    say the relation space is what is
  read.  it is the set of all possible ways two realtions stand relative to each other."): "whatever exists has a relation
  space" reworded to "the relation space is what is read" in *Reads and Writes* (the opening and §1, retitled "The relation
  space is what is read"), the physics paper, essays 42 and 43, the README, `essays.html` and CLAUDE.md. SPN "R1684".
- `plans/information-theory.md` (17 Dec 2026; Tom: "lets focus on the information theory", "proceed as suggested"): a
  working note, no code. Part B, the write as erasure: the cycle's steps in Landauer's and Bennett's terms, the n-pass
  identity for what the record holds beyond the state, the Cauchy's record incompressible, what stays open. Part A, one
  page in three layers (capacity, the price of a bit, entropy per pass) of results already measured, each with its
  classical source. SPN "The cycle as information". Part C (17 Dec 2026, "yes, start with the maximum-entropy note"): the Cauchy as the maximum-entropy law, Kapur's statement the DHV's (the constraint the angle's Jacobian) and the handover's law of maximal entropy the SHV's; SPN "The Cauchy as the maximum-entropy law". Part D (18 Dec 2026, "yes, start with the Fisher-information note"): the price of a bit as Fisher information, sinc²(π/2K) gathering the median, BTL, KAL, AUG, XTL and CRS; SPN "The price of a bit as Fisher information". Carried out 17 Dec 2026 (Tom: "yes", to carrying Part C into part 1 and essay 42): part 1's paragraph "The most a pass can yield: the maximum-entropy law, stated once per vantage" and its status row, an essay 42 §7 paragraph, the README and `essays.html`. Carried out 17 Dec 2026 (Tom: "yes", to carrying Part B into part 1 and essay 42): part 1's paragraph "Where letting go costs, and why the Cauchy's record cannot be shortened" and its status row, essay 42's Landauer item and a §7 paragraph, the README and `essays.html`.
- `plans/trc-plan.md`, `runs/trc/` (17 Dec 2026; Tom: "plan and run the totally real cubic dial", "both"): TRC, the
  dial on Z[2cos(2π/7)], two scales in one word. `ring.py` (the ring, the size test by certified bounds on θ),
  `dial.py` (the two-rectangle domain and the digits, in integers), `geom.py` (the same in float), `bands.py` (R1668,
  `bands.txt`), `trc.py` (the run, about an hour on four processes; `run1.txt`), `stats.py` (`stats1.txt`), `after1.py`.
  Run 1: the obstacle refuted, every word exact, T6 killed at K = 16 and 10⁷ alone. SPN "TRC run 1". No page. Carried out 17 Dec 2026 (Tom: "yes", to updating the papers and essays): runs §70, part 1, the physics paper §13.1 and §13.2, essay 42 §7, the README and `essays.html`.
- `plans/ocb-plan.md`, `runs/ocb/` (17 Dec 2026; Tom: "plan and run the open cluster blind test"): OCB, GCP's question
  blind on open clusters in the disc. `fetch.py` takes Hunt and Reffert's clusters by the plan's rule and their Gaia DR3
  stars with Bailer-Jones et al.'s distances (`fetch.txt`); `common.py` is the selection, the truth each cluster's median
  parallax of its members at G < 17, the test set those at G ≥ 17; `bands.py` the bands with a shared scale (R1668,
  `bands.txt`); `ocb.py` the run (`run1.txt`). Run 1: the read held (O1 to O3); the carried interval covered 74% to 79%
  in the disc, killing O4, and Pismis 2 killed O5. SPN "OCB run 1". No page. Carried out 17 Dec 2026 (Tom: "yes", to updating the papers and essays): runs §67, part 1, the physics paper §13.1 and §13.2, essay 42 §7, the README and `essays.html`.
- `plans/gcp-plan.md`, `runs/gcp/` (17 Dec 2026; Tom: "plan and run the parallax test", "use the globular clusters"):
  GCP, one star's parallax in every globular cluster. `fetch.py` takes Harris's and Vasiliev and Baumgardt's tables
  from the CfA mirror and each cluster's Gaia DR3 stars, joined to Bailer-Jones et al.'s distances, in parts of 20,000
  each checked against its own COUNT (`fetch.txt`; data in a folder outside the repository); `common.py` is the
  selection and the zero point; `bands.py` sizes the bands from σ_ϖ and ϖ_ref alone (R1668, `bands.txt`); `gcp.py` is
  the run (`run1.txt`). Run 1: G1 killed at f ≥ 5 by the band's narrowness (the read covered more), G2 to G5 held; the
  carried interval covers 6.7% at f ≥ 5, missing short. SPN "GCP run 1". No page.
  Carried out 17 Dec 2026 (Tom: "yes", to updating the papers and essays): runs §66, part 1, the physics paper §13.1 and §13.2, essay 42 §7, the README and `essays.html`.
- `plans/cub-plan.md`, `runs/cub/` (17 Dec 2026; Tom: "proceed per your suggestions"): CUB, the dial on Z[∛2], a
  word of two parts, a scale U and an angle Φ, each 10 bits in integers. `bands.py` sizes the bands from the count by
  residue, with the triples' constraint (R1668, `bands.txt`); `cub.py` (about 20 minutes, four processes) finds every
  degree-1 prime ideal to 10⁸, checks the counts and the triples, writes and checks every word; `after1.py` finds the
  binary cubic forms' crowd at r = 2. Run 1: none killed; the scale law and the turn's Cauchy in one word. SPN "CUB run 1".
  No page. Carried out 17 Dec 2026 (Tom: "yes", to updating the papers and essays): runs §65, part 1, the physics paper §13.1 and §13.2, essay 42 §7, the README and `essays.html`.
- `plans/rqf-plan.md`, `runs/rqf/` (17 Dec 2026; Tom: "plan and run the real quadratic test"): RQF, the dial on Z[√2],
  reading x = |α/α′| modulo the unit ε² by integer signs. `bands.py` sizes the bands from the count by residue (R1668,
  `bands.txt`); `rqf.py` (about 10 minutes, four processes) writes every split prime ideal to 10⁸ and checks it;
  `run1-slip.txt` the first execution, stopped on a ramified prime let in. Run 1: none killed; the primes spread as
  dx/x. SPN "RQF run 1". No page. Carried out 17 Dec 2026 (Tom: "Update the papers and essays and merge"): runs §64, part 1, the physics paper §13.1 and §13.2, essay 42 §7, the README and `essays.html`.
- `plans/cls-plan.md`, `runs/cls/` (17 Dec 2026; Tom: "plan and run the class-number-2 test"): CLS, the dial on Z[√−5]
  (class number 2), the non-principal class met through 𝔞 = (2, 1 + √−5). `bands.py` sizes the bands from the counts by
  residue (R1668, `bands.txt`); `cls.py` (about 3 minutes, four processes) writes both classes' words to 10⁸ and checks
  them; `after1.py` finds the principal class's hole by the axis. Run 1: none killed. SPN "CLS run 1". No page. Carried out 17 Dec 2026 (Tom: "Update the papers and essays and merge"): runs §63, part 1, the physics paper §13.1 and §13.2, essay 42 §7, the README and `essays.html`.
- `plans/eis-plan.md`, `runs/eis/` (17 Dec 2026; Tom: "plan and run the Eisenstein dial"): EIS, GPD's dial on the
  Eisenstein integers (the hexagonal lattice): the read b against a − b, the handover squaring with the unit −ω turning
  the upper half back. `eis.py` (about 2.5 minutes, four processes, gmpy2 and mpmath) writes every split prime ideal to
  norm 10⁸ as a 12-bit word and checks it, the bytes, the lattice ratio's quartiles and the variance against a control.
  Run 1: none killed; the stage there is 1/(1 + s + s²). SPN "EIS run 1". No page. Carried out 17 Dec 2026 (Tom: "Update the papers and essays and merge"): runs §62, part 1, the physics paper §13.1 and §13.2, essay 42 §7, the README and `essays.html`.
- `plans/dsv-plan.md`, `runs/dsv/` (17 Dec 2026; Tom: "yes", to the dwarf-galaxy dispersion test): DSV, a dwarf
  spheroidal's velocity dispersion from few single-epoch stars by the quartiles and by the plain likelihood (Walker et
  al. 2009, VizieR J/AJ/137/3100, through the CfA mirror). `common.py` holds the two routes, `bands.py` the simulated
  bands (R1668, `bands.txt`), `dsv.py` the run (it takes the stars' and epochs' files); `run1-slip.txt` the first
  execution, which dropped single-epoch members. Run 1: D4 held, DK1, DK2, DK3 killed; the read wins where about a
  tenth of the window is foreground. SPN "DSV run 1". No page. Data stays outside the repo. Carried out 17 Dec 2026 (Tom: "Update the papers and essays and merge"): runs §61, part 1, the physics paper §13.1 and §13.2, essay 42 §7, the README and `essays.html`.
- `plans/exm-plan.md`, `runs/exm/` (17 Dec 2026; Tom: "plan and run the exoplanet mass test"): EXM, KNV's design on
  exoplanet masses (NASA Exoplanet Archive, table `ps`, true masses, planets with four or more solutions; the latest
  scored against the older median and weighted mean). `design.py` builds the sample from the errors and dates alone and
  simulates the bands (R1668), `bands.txt` its output; `exm.py` takes the masses' file. Run 1: EK1, EK2 killed (the
  declared σ hold at their core), E3, E4 held (in the tail the median is nearer, 14 of 20, and the order's interval
  keeps its band). SPN "EXM run 1". No page. Data stays outside the repo. Carried out 17 Dec 2026 (Tom: "Update the papers and essays and merge"): runs §60, part 1, the physics paper §13.1 and §13.2, essay 42 §7, the README and `essays.html`.
- `plans/xtl-plan.md`, `runs/xtl/` (17 Dec 2026; Tom: "plan and run the shower-depth tail test"): XTL, the tail of
  the shower-depth distribution (Λ_η, which carries the proton–air cross-section) in the Auger open data's hybrid events
  (the AUG file), by the likelihood and by one bit an event at a pivot moved to the tail's median. `xtl.py` takes the
  file's path; `after1.py` tests why X2 missed. Run 1: the routes agree, the tail exponential, Λ 47.9 against Auger's
  55.8; X2 killed by a band from the resampling's noise alone. SPN "XTL run 1". No page. Carried out 17 Dec 2026 (Tom: "Update the papers and essays and merge"): runs §59, part 1, the physics paper §13.1 and §13.2, essay 42 §7, the README and `essays.html`.
- `plans/crs-plan.md`, `runs/crs/` (17 Dec 2026; Tom: "plan and run the spectrum test"): CRS, the cosmic-ray energy
  spectrum's index from the Auger open data (the AUG file), by the truncated likelihood and by one bit an event, above
  the window's geometric middle or not. `crs.py` takes the file's path (`python -I runs/crs/crs.py FILE`). Run 1: none
  killed; the routes agree within 1σ in Auger's three windows, the bit's price as the formula says (0.69 to 0.78), both
  breaks seen by bits (5.4σ, 3.7σ). SPN "CRS run 1". Run 2 (17 Dec 2026, Tom: "plan and run the
  K-slot test"): `crs2.py` reads the events in K slots equal in the ratio (K = 2 to 64) and fits the counts; the
  variance ratio follows the grouped Fisher information worked out first (0.7 at one bit, 0.98 at three, 1 at six), K6
  killed in one cell by a band too narrow (`after2.py`: ten fresh bootstraps, 0.745 ± 0.016). SPN "CRS run 2". Run 3 (17 Dec 2026, Tom: "plan and run
  the blind run on SD750"): `crs3.py` takes the frozen routes to `dataSummarySD750.csv` (release 3, sha256 in the plan,
  outside the repo), ten independent bootstraps for the noise; the index above the turn-over and the curve held, the
  second knee as a step between two wide windows killed. SPN "CRS run 3". Carried out 17 Dec 2026 (Tom: "Update the papers and essays and merge"): runs §58, part 1, the physics paper §13.1, essay 42 §7, the README and `essays.html`. Carried out 17 Dec 2026 (Tom: "Update the papers and essays and merge"): runs §58, part 1, the physics paper §13.1 and §13.2, essay 42 §7, the README and `essays.html`. No page. Carried out 17 Dec 2026 (Tom: "Update the papers and essays and merge"):
  runs §58, part 1, the physics paper §13.1 and §13.2, essay 42 §7, the README and `essays.html`.
- `plans/aug-plan.md`, `runs/aug/` (17 Dec 2026; Tom: "plan and run the Auger dipole test"): AUG, the cosmic-ray
  dipole in right ascension from the Auger open data (release 3, `dataSummarySD1500.csv`, kept outside the repo; source,
  licence and sha256 in the plan), read by Rayleigh's sums and by two bits an event. `aug.py` takes the file's path
  (`python -I runs/aug/aug.py FILE`), prints both routes, 2,000 bootstrap resamples, the K-slot harmonics and the
  verdicts. Run 1: none killed; the routes agree, the variance ratio 0.80–0.83 (8/π²); the dipole at 2.0 σ in the open
  tenth, its bands too wide to test it. SPN "AUG run 1". No page. Carried out 17 Dec 2026 (Tom: "Update the papers and essays and merge"): runs §57, part 1,
  the physics paper §13.1 and §13.2, essay 42 §7, the README and `essays.html`.
- `plans/gpd-plan.md`, `runs/gpd/` (17 Dec 2026; Tom: "plan and run the primes on the dial"): GPD, the Gaussian primes
  on the dial, each a + bi read and squared eight times in integers (`gpd.py`, no data; sieve to 10⁷, mpmath for the
  60-digit check). `after1.py` works out, on run 1's counts, the mirror, the octant's χ² and the axis. Run 1: every byte
  exact; Hecke's evenness held as X grows; G2 killed by a threshold set too tight; the primes more even than chance
  (0.42 of Poisson's variance). SPN "GPD run 1". No page.
  Run 2 (17 Dec 2026, Tom: "plan and run the Rudnick Waxman test"): `gpd2.py` (gmpy2 2.3.2, four processes; about
  100 s) gives every prime ideal of norm up to 10⁸ a 12-bit word and sets moving-window Var/mean against Rudnick and
  Waxman's Conjecture 1.2. The saturation has their shape (slope 0.092 in ln K against 0.109), with a lower-order offset
  that shrinks as X grows. H5, the one-draw control, was killed by its band. SPN "GPD run 2".
  Run 3 (17 Dec 2026, Tom: "plan and run GPD run 3"): `gpd3.py` caches the words (GPD_CACHE, default /tmp/gpd-cache)
  and counts five ways (plain, no inert, weighted, weighted with powers, a shell) with a 200-draw control. The offset
  is the conjecture's own (the weighted count shares it), and the inert primes fill the axis's hole (J4 killed, the sign
  reversed). SPN "GPD run 3". Carried out 17 Dec 2026 (Tom: "Update the papers and essays and merge"): runs §56,
  part 1's row, the physics paper §13.1's paragraph, essay 42 §7's paragraph and the essays' README (row 42).
  Run 4 (17 Dec 2026, Tom: "plan and run the three-set comparison"): `gpd4.py` (imports `gpd3.py`, reads run 2's
  cached words) sets the primes against the primitive lattice, the lattice thinned at random to the primes' density,
  and uniform angles. The lattice is rigid (∝ K); thinned, it is chance; the primes are far below it. SPN "GPD run 4".
  Run 5 (17 Dec 2026, Tom: "plan and run the crossover"): `gpd5.py` gives every prime ideal to 10⁸ a 14-bit word (about
  10 minutes; cached as `words14.npy`, which cut to 12 bits equals run 2's) and looks for the K where Var/mean reaches
  0.9. It is not reached past 10⁵; neither the edge picture ((π/2)√X) nor the offset model places it; the control's
  excess over 1 is the inert primes' lump at angle 0 (`after5.py`). SPN "GPD run 5". Carried out 17 Dec 2026 (Tom:
  "Update the papers and essays and merge") in the same passages as runs 1 to 4.
  Run 6 (17 Dec 2026, Tom: "plan and run the deeper bits test"): `gpd6.py` gives 20-bit words (the integer dial to
  10⁶, about 14 minutes; the 60-digit angle to 10⁷, checked against the dial at 16 bits; cached as `words20.npz`) and
  finds a shelf: the primes stay a fixed amount below chance (0.84 at 10⁷) while windows hold a prime or more, and
  reach 1 only at the one-prime limit. `after6.py` redoes T1's comparison ideal by ideal. SPN "GPD run 6". Carried out
  17 Dec 2026 (Tom: "Update the papers and essays and merge") in the same passages as runs 1 to 5.
  Run 7 (17 Dec 2026, Tom: "plan and run the thinned lattice test"): `gpd7.py` (imports `gpd6.py`, reads its cached
  words; about 2 minutes; the lattice's words cached as `lattice20.npy`) thins every primitive lattice point to 10⁷ at
  random to the primes' count and profile: near chance at depth (0.95 to 0.97), far above the primes, and the primes
  fall below 1 − Σq²/Σq, the least any independent thinning can reach. SPN "GPD run 7". The literature on the floor
  (17 Dec 2026, Tom: "yes proceed"): the plan's "After run 7" and SPN "GPD: the literature on the floor" (Chen et al.'s
  lower-order term in form; the same plateau and bound in joe-meyer/primes-research; the sieve the mechanism).
  Carried into runs §56, part 1 and the physics paper §13.1 the same day (Tom: "yes"), correcting run 7's wording.
  Run 8 (17 Dec 2026, Tom: "plan and run the sieve test"): `gpd8.py` (imports `gpd6.py`, reads run 7's `lattice20.npy`;
  about 3 minutes) sieves the lattice of norms with a factor ≤ z and thins it to the primes: the sieve to 100 makes
  90 to 97 per cent of the floor, and z = √X gives the primes exactly. SPN "GPD run 8". Carried out 17 Dec 2026 (Tom:
  "Update the papers and essays and merge") in the same passages as runs 1 to 7. Carried out 17 Dec 2026 (Tom:
  "Update the papers and essays and merge") in the same passages as runs 1 to 6.
  Carried out 17 Dec 2026 in the same passages as runs 1 to 3, and `essays.html` (entry 42).
  17 Dec 2026 (Tom: "Update the papers and essays and merge"): runs 1 and 2 carried out: runs §56; part 1 (a status row
  after ZBW's); the physics paper §13.1 (a paragraph after ZBW's) and §13.2 (a seam row after ZBW's); essay 42 §7 (a
  paragraph after ZBW's, the header's run list); the essays' README (row 42) and `essays.html` (entry 42).
- `plans/zbw-plan.md`, `runs/zbw/` (17 Dec 2026; Tom: "yes, plan and run the Z boson test"): ZBW, the Z boson's peak
  read by votes and fitted with a Voigt profile, on scikit-hep-testdata's CMS 2010 dimuons (`uproot-Zmumu.root`, sha256 in
  the plan; ZMUMU sets its path). `zbw.py` needs uproot and scipy. Run 1: none killed. The median is 90.758 GeV and the
  fit 90.765 GeV, both 0.43 GeV below the PDG. The half-width is 1.698 GeV, the Breit–Wigner blurred by the fit's
  σ. SPN "ZBW run 1". No page.

  17 Dec 2026 (Tom: "yes"): carried out: runs §55; part 1 (a status row after CPV's); the physics paper §13.1 (a
  paragraph before §13.2) and §13.2 (a seam row after CPV's); essay 42 §7 (a paragraph after KNV's, the header's run
  list); the essays' README (row 42) and `essays.html` (entry 42).
- `plans/cpv-plan.md`, `runs/cpv/` (17 Dec 2026; Tom: "proceed with the convergent point"): CPV, the Hyades'
  convergent point by votes. `fetch.py` fetches the field (Gaia DR3, 3,700 stars, into HYC_CACHE); the members are HYC's
  (`runs/hyc/fetch.py`; the refetched files' sha256s differ from HYC's by VizieR's dated header, and HYC run 1's
  output is reproduced line for line). Run 1: members only, 0.034° from the least-squares point and 0.179° from the DHV's;
  with field stars, the votes hold at 10% (0.74° against 17.65°) and give way at 25%. KV5 killed. SPN "CPV run 1".
  Not yet in the papers. No page.

  17 Dec 2026 (Tom: "Update the papers and essays and merge"): KNV, OBC and CPV carried out: runs §52 to §54; part 1 (three
  status rows, and a sentence in "Writes are parallax" after HYC's); the physics paper §13.1 (two paragraphs after HYC's)
  and §13.2 (three seam rows after H₀'s); the parallax paper (a "17 December" entry); essay 42 §7 (three paragraphs after
  HYC's); the essays' README (row 42) and `essays.html` (entry 42).
  17 Dec 2026 (Tom: "Run BLC run 3"): BLC run 3, its prediction (KD1x to KD4x, x = a to d) and expected strains
  committed before the data were fetched; run 2's route frozen, blind on IC 2602, IC 2391, NGC 2516 and Coma Berenices
  (`runs/blc/fetch3.py`, `blc3.py`, `run3.txt`). NGC 2516 none killed (90.98% recovery, 98.74% purity, 23.78 against
  23.72 km/s); the other three all four killed, the word's fullest cell the field's. Transfers through the session's
  proxy were cut short at multiples of 8,192 lines with no error: `fetch3.py` keeps a strip only when its rows equal
  the archive's COUNT(*) and halves it on a timeout; `runs/blc/verify.py` checked every earlier cone whole;
  `blc3_missing.py` (`run3-missing.txt`) finds every absent member outside the radius or past G = 18. A Gaia cone
  fetched through this session must be count-checked. Plan, runs §50 (retitled "runs 1 to 3"), SPN "BLC run 3", part
  1's sentence and status row.
  17 Dec 2026 (Tom: "yes", then "Run BLC run 4"): BLC run 4, its prediction (KE1x to KE4x, x = p, r, s, a to d)
  committed before the script; the first read a contrast ((n − m)/√(n + m) against the ring two cells out), the
  candidates the 5 × 5 block about it, on all seven fetched cones, not blind. The Pleiades, Praesepe and α Persei none
  killed; IC 2391 found at the first read and lost at the parallax's median; NGC 2516 74.09% (the speed band too
  narrow); IC 2602 and Coma all four killed. `runs/blc/blc4.py`, `run4.txt`. Plan, runs §50 ("runs 1 to 4"), SPN "BLC
  run 4", part 1's sentence and status row.
  17 Dec 2026 (Tom: "Write the run 5 plan and run it"): BLC run 5, its prediction (KF1x to KF4x) committed before the
  script; run 4's first read, the candidates a band in speed about the kept cell (slots 57 to 70), the parallax's read
  a contrast. As predicted: none killed on the Pleiades, Praesepe, α Persei, IC 2391 (99.15%, 95.77%) and NGC 2516
  (90.72%, 99.02%); IC 2602 and Coma all four killed. `runs/blc/blc5.py`, `run5.txt`. Plan, runs §50 ("runs 1 to 5"),
  SPN "BLC run 5", part 1's sentence and status row.
  17 Dec 2026 (Tom: "Write the blind run plan and run it"): BLC run 6, the blind run. The prediction (KG1x to KG4x, x
  = e to j) committed before the stars were fetched; six clusters chosen from Hunt & Reffert's cluster table alone
  (whole-cone counts time out at the archive, so the cones were sized from run 3's densities); `runs/blc/fetch6.py`
  count-checks every strip. Run 5's route taken unchanged (`blc6.py` execs `blc5.py`'s definitions). As predicted on
  all 24: Blanco 1, NGC 2547, NGC 3532, NGC 2682, Ruprecht 147 none killed (recovery 94.47% to 100%, purity 93.94% to
  99.61%); NGC 6633 all four killed. `run6.txt`. Plan, runs §50 ("runs 1 to 6"), SPN "BLC run 6", part 1's sentence
  and status row.
  17 Dec 2026 (Tom: "Update the papers and essays"): BLC runs 3 to 6 carried out: the physics paper §13.1 (sentences
  after BLC runs 1 and 2's, before HYC's), the parallax paper (a "17 December" iteration after "16 December, latest"),
  essay 42 §7 (a paragraph after BLC's), the essays' README row 42 and `essays.html` entry 42.
  17 Dec 2026 (Tom: "Write the run 7 plan and run it"): BLC run 7, motion and distance read together. The prediction
  (KH1x to KH4x on the thirteen and six new clusters, 76) committed before the new cones were fetched; the six chosen
  from Hunt & Reffert's cluster table by a rule set before looking. `runs/blc/fetch7.py` count-checks every strip and
  keeps each as it comes in a `.part` file, resuming from its last edge (HSC 2636's cone ran past two two-hour limits),
  and widens strips again under 8,000 rows. `runs/blc/blc7.py` execs blc2's and blc5's definitions, asserts run 5's
  route text after the speed's step, and checks every cone's sha256 (`SHA7`); `BLC7_ONLY=<letters>` runs some clusters
  and writes no `run7.txt`. 27 of 76 killed, 23 against the prediction: the three-part read finds clusters, not the one
  asked (NGC 2451B, M4's numbers). `run7.txt`. Plan, runs §50 ("runs 1 to 7"), SPN "BLC run 7", part 1's sentence and
  status row.
  17 Dec 2026 (Tom: "yes priceed"): BLC run 8, the first read held to the cone's centre. The prediction (KH1x to KH4x on
  the nineteen, 76; a check, the cones all seen, with run 7's kept cells' positions read beforehand) committed before
  the script ran. `runs/blc/blc8.py` is `blc7.py` with `route8(X, Y, plx, inr)`, its word and contrast over the stars
  within R/2 of the cone's centre (`CEN`, parsed from the fetch scripts, 19 cones), the candidates over the whole cone,
  run 5's route after (`TAIL` asserted in both files); `BLC8_ONLY=<letters>` runs some and writes no `run8.txt`. 19 of
  76 killed against 14 predicted. `run8.txt`. Plan, runs §50 ("runs 1 to 8"), SPN "BLC run 8", part 1's sentence and
  status row.
  17 Dec 2026 (Tom: "Write the run 9 plan and run it"): BLC run 9, the motion band sized by the cluster's own spread.
  The prediction (KH1x to KH4x on the nineteen, 76; a check) committed before the script ran. `runs/blc/blc9.py` is
  `blc8.py` with `route9`: run 8's first read and parallax bound, then one band about the kept cell's median motion, its
  radius from 256 equal-area rings of d² against the field's level (rings 64 to 255), then run 5's parallax read (its
  lines asserted in `TAIL`); `BLC9_ONLY=<letters>` runs some and writes no `run9.txt`. 14 of 76 killed against 15
  predicted; twelve of nineteen none killed. `run9.txt`. Plan, runs §50 ("runs 1 to 9"), SPN "BLC run 9", part 1's
  sentence and status row.
  17 Dec 2026 (Tom: "Write the blind run plan and run it"): BLC run 10, run 9's route frozen and run blind on six
  clusters (NGC 1039, Alessi 34, BH 164, IC 4756, Mamajek 4, NGC 2451B), chosen from Hunt & Reffert's cluster table
  (cached at `/tmp/blc-cache/tab7/c7.tsv`, sha256 fbed5df8…) by a rule in the plan. `runs/blc/fetch10.py` is fetch7's
  with the six cones, and keeps a member list only when its rows equal the table's N (`NHR`): VizieR's IDIA mirror sent
  two lists empty and one cut short with no error, a query by Name finds no row of NGC_1039 on any mirror, and Alessi 34
  has members past 5°, so it asks the CfA mirror by Name, then by position within 10°, kept by the Name column.
  `runs/blc/blc10.py` asserts its `route9` equal to `blc9.py`'s text and checks every file's sha256 (`SHA10`);
  `BLC10_ONLY=<letters>`. 5 of 24 killed against none predicted. Plan, runs §50 ("runs 1 to 10"), SPN "BLC run 10", part
  1's sentence and status row.
  17 Dec 2026 (Tom: "Write the run 11 plan and run it"): BLC run 11. The plan was found overwritten: the commits of
  runs 8 to 10 each wrote their entry over `plans/blc-plan.md` instead of after it, so `main` held run 10's result
  alone; it was put back word for word from the branches `claude/blc-run8` to `claude/blc-run10` (a new entry is
  appended, never written over the file). `runs/blc/fetch11.py` is fetch10's with six new cones (UPK 545, Gulliver 9,
  NGC 752, LISC 3534, FoF 2383, OC 0470), the next six richest by run 10's rule; the CfA mirror sent UPK 545's member
  list empty five times and whole on a second start (the fetch resumes). `runs/blc/blc11.py` is blc10's with
  `route11`, made from `route9`'s text by asserted replacements of its stopping rule (the field's level a mean, the
  edge where the cumulative score is greatest), part A on the twenty-five seen (kills KL), part B on the six (KM),
  sha256 in `SHA11`; `BLC11_ONLY=<letters>`. Part A 19 of 100 killed against 15 predicted, part B 3 of 24 against 2.
  `run11.txt`. Plan, runs §50 ("runs 1 to 11"), SPN "BLC run 11", part 1's status row.
  17 Dec 2026 (Tom: "Run the check on who the extra stars are"): after BLC run 11, no prediction.
  `runs/blc/blc11_extra.py` runs `blc11.py`'s text up to its loop (`BLC11_ONLY=sbijyAEF`, the eight cones under 90%
  pure), asks VizieR's CfA mirror for HR's members of every cluster within each cone (twice, kept when alike; cached
  in `BLC_CACHE/allm`), and names the cluster of each star kept beyond the target's members. 653 of 655 in no HR
  cluster. `run11-extra.txt`. Plan, runs §50, SPN "BLC run 11, after".
  17 Dec 2026 (Tom: "yes", to running BLC run 12 with a tighter band edge): BLC run 12. `runs/blc/fetch12.py` is
  fetch11's with six new cones (OC 0450, CWNU 1044, Alessi 24, Pozzo 1, Teutsch 35, CWNU 1024), the next six by run
  10's rule. `runs/blc/blc12.py` is blc11's with `route12`, made from `route11`'s text by asserted replacements: the
  band's background from the parallax sidebands (slots 3 to 5 from the kept one), scaled to the bound's outer rings
  (s, `sb`, `Bj`); part A on the thirty-one seen (kills KN), part B on the six (KO), sha256 in `SHA12`;
  `BLC12_ONLY=<letters>`. Part A 24 of 124 killed against 17 predicted, part B 8 of 24 against 1. `run12.txt`. Plan,
  runs §50 ("runs 1 to 12"), SPN "BLC run 12", part 1's status row.
  17 Dec 2026 (Tom: "yes", to writing the BLC closing entry): BLC closed after run 12. The plan's last entry, "BLC
  closed", says what was reproduced (clusters found, 33 of 37; members recovered, 28 of 31) and what was not (Hunt &
  Reffert's edges); runs §50's last bullet, SPN "BLC closed", part 1's status row. No further run under the code.
  17 Dec 2026 (Tom: "Write the contested constants plan and run it"): CCV run 1. `runs/ccv/ccv.py` reads G's 16 input
  values from CODATA 2022's LaTeX source (arXiv 2409.03787, unpacked to `/tmp/ccv-cache/arx/x/`, not committed; sha256
  in the plan) and the proton radius and neutron mean life from the `pdg` package's sqlite; `sim` prints the R1668
  null bands from the layout and σ's alone, `run` the scores: each measurement predicted from those of strictly
  earlier years by the order interval of their ranks, the weighted mean's prediction interval and the Birge-scaled
  one. CV1 to CV4 held. `run1.txt`. Plan, runs §68, SPN "CCV run 1", part 1's status row.
  17 Dec 2026 (Tom: "Write the Fabry–Pérot plan and run it"): FPK run 1. `runs/fpk/model.py` (`model.txt`) blurs an
  ideal Airy function by the OSA's 0.02 nm and reads K by width and by contrast (`routes`); `runs/fpk/fpk.py exact`
  checks the Airy function as the heat ratio and the contrast as 1 + (2𝓕/π)² in sympy (`exact.txt`); `fpk.py run`
  reads Zenodo 17139355's eight conventional spectra (cached in `/tmp/fpk-cache/z`, md5 in the script, NUL-padded
  headers read), takes the two routes order by order and inverts each to R through the blurred model. D1, D2 killed,
  D3, D4 held. `run1.txt`. Plan, runs §69, SPN "FPK run 1", part 1's status row.
  17 Dec 2026 (Tom: "Yes, do the setup check and update the papers"): FPK closed. The data's paper read for its setup
  (a wedge of flat mirrors, R > 94%, FSR as stated, a multimode fibre); the plan's "After run 1" gives the bound a
  blurred R = 0.94 cavity sets, computed after the run with `model.py`'s functions at the stated FSRs. Runs §69, SPN
  "FPK, the setup checked; FPK closed", the physics paper (a paragraph after CCV's and a seams row), essay 42 and the
  essays' summaries.
  17 Dec 2026 (Tom: "Yes, write the second stock-take"): `plans/stock-take-2-dec-2026.md`, the ledger since the first
  stock-take (runs §60 to §69, BLC runs 7 to 12, TRC) by won, matched and lost; the pattern checked; each open
  question of the core scored on whether a test could decide it; where the work goes next. SPN "Stock-take 2"; a line
  under the first stock-take's "After".
  17 Dec 2026 (Tom: "Consolidate part 1 and §13"): the physics paper's §13.5, "Where the read wins, measured, and what
  stays a reading", gathers the two stock-takes; part 1 carries it in brief ("Where the read wins, measured, and only
  there"; "What stays a reading") and in the abstract's last sentence. SPN "Part 1 and §13 consolidated".

  R1669 in the papers (17 Dec 2026; Tom: "update the papers and essays"): the setter wording ("the reader's to
  adjust", "which the reader adjusts") is gone from the physics paper §13.1, part 1, essay 37 and both essay
  summaries; the physics paper and essay 42 §7 each gain a paragraph on geometry naming no setter and the tip injected
  by the play. Tom's own quoted words are kept. SPN "R1669 carried into the papers and essays".

  The strong form searched (17 Dec 2026; Tom: "yes, record the search and update the papers"): the Cauchy is the only
  law on slopes unchanged by tangent addition of one fixed rational slope other than 0 and ±1 (Niven, Weyl–Kronecker,
  the Cayley map); halving's evenness forces nothing; no prime needed. In the physics paper beside CBU's uniqueness,
  part 1's R1646 paragraph and a status row, essay 42 and both summaries; SPN "The strong form searched".

  R1670, one face, one point (17 Dec 2026; Tom: "yes, record the ruling and update the papers and essays"): SPN
  R-list; CLAUDE.md's first line under "The sweep, the read and Ω", with R1665's and R1643's lines pointed to it; part
  1 a paragraph after "Geometry is free for everything" and a status row; the physics paper a paragraph after R1669's;
  essay 42 §7 a paragraph after the R1669 one; both essay summaries.

  R1671, each smallest thing a pair of points (17 Dec 2026; Tom: "yes, record it and update the papers and essays"):
  aggregates cancel or share one face, how not known. CLAUDE.md a first line and R1670's line corrected; part 1's and
  the physics paper's R1670 paragraphs, essay 42 §7's, both summaries; SPN R-list.

  R1672, to exist is to face somewhere (18 Dec 2026; Tom: "yes, record the ruling and update the papers and essays"):
  CLAUDE.md a first line; part 1 a paragraph before "Geometry is free for everything" and a status row; the physics
  paper a paragraph before R1669's; essay 42 §7 a paragraph after the one-face paragraph; both summaries; SPN R-list.

  R1673, relation space, not lengths or volume (18 Dec 2026; Tom: "yes, record the ruling and update the papers and
  essays"): the two buckets summing to 1 as the picture. CLAUDE.md a first line; part 1 a paragraph after R1672's and
  a status row; the physics paper a paragraph after R1672's; essay 42 §7 a paragraph after R1672's; both summaries;
  SPN R-list.

  The H and V wording pass (18 Dec 2026; Tom: "do the wording pass on H and V as lengths"): essay 26 §7 (two points
  named as parties, near and far in the buckets, the recap), essay 13's altitude and azimuth, CLAUDE.md's settled-view
  line; the core papers already used H and V only as amounts or declarations. SPN "The H and V wording pass".

  R1674, the two vantages in buckets (18 Dec 2026; Tom: "yes, record the ruling and update the papers and essays"):
  CLAUDE.md a first line under "The two vantages"; part 1 a paragraph after R1673's and a status row; the physics
  paper a paragraph after R1673's; essay 42 §7 a paragraph after R1673's; both summaries; SPN R-list.

  18 Dec 2026, the V = H in the read wording pass (Tom: "do the wording pass on V = H in the read"): under R1674 the
  read needs no V = H; part 1's "How the carried thumb becomes V = H" and essay 04's near-field sphere reworded so a
  writer or the DHV declares it, CLAUDE.md's settled-view bullets pointed to R1674; account in SPN, "The V = H in the
  read wording pass".

  18 Dec 2026, R1675 (Tom: "yes.   point is N is never read, only  k."): the Cauchy heat map throttles the read to K,
  not truncating it; N is never read, only K, coming in only counted or declared. Part 1's "Throttled to K: N is never
  read" with a status row, a paragraph in the physics paper beside R1674's, essay 42 §7, the essays' summaries, a line
  at the head of CLAUDE.md's first group; ruling in SPN.

  18 Dec 2026, R1676 (Tom: "the corner is easy to visualize as buckets, it's and they have the same amount of
  water."): the corner in buckets is equal water, not equal buckets, needing neither size and no V = H. Part 1's "The
  corner in buckets: equal water" with a status row, a paragraph in the physics paper beside R1675's, essay 42 §7, the
  essays' summaries, a line at the head of CLAUDE.md's first group; ruling in SPN.

  18 Dec 2026, R1677 (Tom: "but in shv there is no second bucket, only the thumb, which is the median."): corrects
  R1676. The corner is the thumb; the SHV has one bucket, and two buckets of equal water is the corner once a second
  is drawn, a step toward the DHV. Part 1's "The corner is the thumb" (was "The corner in buckets: equal water") and
  its row, R1674's paragraph and row, the physics paper, essay 42 §7, the essays' summaries and CLAUDE.md reworded;
  ruling in SPN.

  18 Dec 2026, R1678 (Tom: "think of n as continuously flowing water, k as the resivour"): N the river, K the
  reservoir, the throttle the exchange, never a spillway. Part 1's "The river and the reservoir" with a status row, a
  paragraph in the physics paper beside R1675's, essay 42 §7, the essays' summaries, a line at the head of CLAUDE.md's
  first group; ruling in SPN.

  18 Dec 2026, R1679 (Tom: "a things a  is discrete write  and we were using that  in continuous reads, that is why
  we're confused"): a thing is a write; whatever exists has a relation space; "facing" retired for relation space in
  new writing; one bucket in the SHV, two in the DHV. Part 1's new paragraph and row, R1672's paragraph retitled
  "Relation space comes first", R1670's "Two points, one bit", R1673's and R1669's reworded; the physics paper's
  paragraphs, essay 42 §7, the essays' summaries and CLAUDE.md's lines brought to it; ruling in SPN, which lists what
  is left for a later pass.

  18 Dec 2026, R1680 (Tom: "in shv, the relation space  is a single bucket, how full or empty it is.   in dvv, the
  relation space consists of tow buckets"): in the SHV the relation space is one bucket and how full it is, the empty
  part its room, half full the corner; in the DHV two buckets. Part 1's new paragraph and row "One bucket, how full",
  R1674's and R1677's paragraphs and rows reworded from the share laid against the thumb to the bucket's fill; the
  physics paper, essay 42 §7, the essays' summaries and CLAUDE.md brought to it; ruling in SPN.

  18 Dec 2026, R1681 (Tom: "replace buckets with just relation a and relation b.   explain what a relation space is
  and it's not buckets."): relation space is relation a and relation b, never buckets; R1680 withdrawn and the bucket
  pictures of R1673, R1674, R1677, R1678 and R1679 reworded in part 1 ("Relation a and relation b, not buckets", "The
  two vantages on a and b"), the physics paper, essays 42 and 26, the essays' summaries and CLAUDE.md; ruling in SPN.
  The acronyms' demotion is still open.

  18 Dec 2026, essay 43 (`papers/essays/43-relation-spaces.md`, Tom: "write an essay that defines relation spaces with
  examples"): the definition of a relation space after R1672–R1681, with a table of examples and near misses; listed
  in the essays' README and `essays.html`; SPN records it, and reads Tom's "internal documents" as closing the acronym
  pass.

  18 Dec 2026, R1682 (Tom: "really what this means is that relation space is prior to geometry"): relation space is
  prior to geometry; h and v its canonical example. *Reads and Writes* to be rewritten from relation space: both parts
  frozen in `papers/archive/rw/` as `readers-and-writers-record-2.md` and `reads-and-writes-part-2-record-2.md` (never
  edited), the live parts standing until the new draft is whole; the outline, the map from every record section, the
  survival checklist and points O1–O5 in `plans/rw-relation-space-outline.md`; the new paper to be `papers/reads-and-
  writes.md`. Ruling in SPN; CLAUDE.md's line at the top of the first group.

  18 Dec 2026, `papers/reads-and-writes.md` (Tom: "yes, proceed with part 1"): the rewritten *Reads and Writes*, begun
  from relation space (R1682). The opening and Part I (§1–§6, relation space with no geometry, in a and b) are
  written; Parts II (geometry, h and v) and III (other relation spaces) are placeholders, and `papers/readers-and-
  writers.md` and `papers/reads-and-writes-part-2.md` stand for them until the draft is whole. Plan and checklist:
  `plans/rw-relation-space-outline.md`.

  18 Dec 2026, `papers/reads-and-writes.md` (Tom: "yes, proceed with part 2"): Part II written, geometry as the
  canonical relation space in h and v (§7 two points, §8 near and far and the paint, §9 extents and amounts with the
  mountain, §10 in space, §11 which numbers belong to whom), about 8,400 words. Part III (other relation spaces) and
  the closing remain placeholders; the old live parts still stand for them.

  18 Dec 2026, `papers/reads-and-writes.md` (Tom: "yes, proceed with part 3"): Part III written (§12 directions in
  data, §13 spin, light and a pull, §14 the engines, §15 the cycle, measured, §16 the thesis met) and the closing
  (classical and ours, open questions, code and data, references). The draft is whole, about 26,000 words. The old
  live parts still stand until Tom retires them to pointers.

  18 Dec 2026, `papers/readers-and-writers.md` and `papers/reads-and-writes-part-2.md` (Tom: "yes, retire the old
  files"; SPN R1683): retired to pointers at `papers/reads-and-writes.md`, now the one file of *Reads and Writes*;
  their text is in `papers/archive/rw/` as the `-record-2` files, and section numbers cited before this day are the
  records'. The notes above that name these files describe them as they stood. Links moved in `essays.html`, `boost-
  sky.html` and `demos.html`.

  18 Dec 2026, `plans/hts-plan.md` and `runs/hts/` (Tom: "yes, write the plan"): HTS, the height sets the law on
  slopes; plan, predictions H1–H6, kills and bands (`bands.py`, `bands.txt`) written, not yet run. The run is to be
  `runs/hts/hts.py`.

  18 Dec 2026, `runs/hts/hts.py`, `run1.txt` (Tom: "yes, run hts"): HTS run 1, 24 s; H1, H2, H3, H6 held, H4 killed on
  the product's quartiles, H5 at one point. Account in *Reads and Writes* §15, "The size sets the law"; runs file §71.

  18 Dec 2026, `plans/hts-plan.md` (Tom: "yes"): HTS run 2 planned below the Runs line, the product's quartiles from
  Dirichlet's hyperbola method with Möbius, blind at N = 3·10⁷ and 10⁸; to run as `runs/hts/hts2.py`.

  18 Dec 2026, `runs/hts/hts2.py`, `run2.txt` (Tom: "run hts run 2"): HTS run 2, 187 s, H7 to H10 held; the product's
  quartiles from the hyperbola method, blind at N = 3·10⁷ and 10⁸. Account updated in *Reads and Writes* §15.

18 Dec 2026, essay 44 (`papers/essays/44-the-size-sets-the-law.md`, Tom: "write an essay on what hts taught"): HTS's
  two runs told as an essay, opening on a box of fractions b/a: the median 1 at every size, the exchange's; the law
  set by the size declared (sum, length, larger); the product with no total, the area's guess killed, the whole rows
  deciding by Dirichlet's hyperbola, confirmed blind; even slots; the peek, the after-the-fact formula and the kill at
  N = 10³ owned in the body. Listed in the essays' README and `essays.html`; SPN records it as "Essay 44".

18 Dec 2026, HTT plan (`plans/htt-plan.md`, `runs/htt/predict.py` and `predict.txt`; Tom: "write a plan to test it in
  3D"): HTS in three dimensions, triples (a, b, c) under the sum, the length, the larger and the product. Predictions
  computed from the continuum laws alone before any triple is counted: each pair keeps its 2D law under the three
  norms; three joint statistics part the norms (table in the plan); under the product the pair's scaled log-quartile
  tends to 1 − 1/√2, not ½, and a heuristic first-order term and the Piltz count are predicted beside it. Kills
  HK1–HK7. Not run; the run script will be `runs/htt/htt.py`.

18 Dec 2026, HTT run 1 (`runs/htt/htt.py`, `run1.txt`; Tom: "run htt"): H1, H3, H4, H5, H7 held; H2 killed for the sum
  and the larger by the letter of its band and falling clause, held for the length; H6 killed on its size. Results in
  the plan's Runs section, the runs file §72 and a closing sentence of *Reads and Writes* §15's "The size sets the
  law". The product's code (pairs weighted by ⌊N/(ab)⌋, Möbius over e³ with ln a shifted by ln e) checked against
  brute force at N = 2,000. Not done: a run 2 to test the post-hoc c = 3γ − 1 blind.

18 Dec 2026, HTT run 2 planned (`plans/htt-plan.md` "Run 2 plan", `runs/htt/predict2.py`, `predict2.txt`; Tom: "yes,
  plan htt run 2"): the effective-budget principle (Λ = L + 3γ − 1) and the Möbius mixture for primitive triples,
  predicted blind at N = 3·10⁸ and 10⁹, H8–H11. The run will use `htt.py`'s counting unchanged through a wrapper,
  `runs/htt/htt2.py`.

18 Dec 2026, HTT run 2 (`runs/htt/htt2.py`, `run2.txt`; Tom: "run htt run 2"): H8–H11 held blind at 3·10⁸ and 10⁹; the
  plan's Runs section, the runs file §72, SPN and a clause of *Reads and Writes* §15 carry it. `htt.py`'s product()
  gained a `verdicts` switch only.

18 Dec 2026, R1687 (Tom: "keep in mind that cauchy is a density map, the purpose of which to cull n into k"; "cauchy
  is how discreetness interfaces with the continuous"): essay 44 reworded and retitled "The Cauchy culls, the size
  paints" (file name kept), with an HTT section; *Reads and Writes* §15's HTS–HTT passage retitled "The cutoff paints,
  the Cauchy culls"; the essays' README row and `essays.html` card rewritten; a dated "reading restated" note at the
  foot of the HTS and HTT plans and in the runs file; the rule line in CLAUDE.md. No number changed.

18 Dec 2026, essay 45 (`papers/essays/45-a-third-party.md`, Tom: "write an essay on what htt taught"): HTT told in
  R1687's terms, opening on a recipe in whole cups; the second half of essay 44. Listed in the essays' README and
  `essays.html`; SPN records it as "Essay 45".

*HTT run 3 planned; the product's total restated (18 Dec 2026, Tom: "but do you notice that more h means less v.   it
  must be a relation space.", then "yes, plan htt run 3 and fix the wording").* `plans/htt-plan.md` gains "Run 3
  plan": the pair read on its own chord, r = ln b/(ln a + ln b), under abc ≤ N and ab ≤ N, predicted by
  `runs/htt/predict3.py` (output `predict3.txt`) from a mass model (harmonic lumps γ at the end rows, the floors
  spread evenly), H12 to H15, band 2/L², sizes 10⁶ to 10⁹; the script `runs/htt/htt3.py` is to be written at run time.
  Essays 44 and 45, *Reads and Writes* §15, the runs file §72 and the e44 and e45 cards now say the product's counts
  have no total while the logarithms share ln N, a relation space, and that what the third party moved was the pair's
  share of that whole.
