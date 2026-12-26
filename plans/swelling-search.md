# The swelling added round: a search

*26 December 2026 (Claude). Tom, offered a search of C6.8, marked "not searched": "yes". An internal working document
(R1203). It records the search and what it found; it changes no claim. The paper's wording stands until Tom rules on the
line offered at the end.*

## What was looked for

*Reads and Writes* §6 "The swelling added round" (C6.8) puts these together:

1. Each place on the line is wider than the one straight ahead by exactly 1 + s s′, s and s′ its edges.
2. With the swelling taken out, the K places from home to what lies across add to K tan(π/2K), which falls to π/2 from
   above by π²/(12K²) for a fine read: the same first term as the quantization loss.
3. The straight lines across the places of the circle add to K sin(π/2K), and their total over π/2, squared, is exactly
   what a read of K keeps, 1 − the loss, at every K.
4. Together they are Archimedes' polygons outside and inside the circle, the loss bracketed from both sides; the adding is
   a record's.

The search asked whether anyone has said 3 (the efficiency as the inside polygon's ratio, squared), 2 tied to a
quantization, or 4 (both polygons on either side of the loss).

## The searches

Fourteen web searches, summaries only, no paper opened and no book: a thin search in the paper's words. The queries were
on phase quantization against inscribed polygons; quantization efficiency and Archimedes' polygons; the Cauchy's equal
bins and their tangent quantiles; phase-shifter quantization loss (Miller 1964); Fisher information of the Cauchy
quantized into equal intervals; n tan(π/n) and n sin(π/n) against coherence loss; the chord over the arc and the centroid
of an arc; Archimedes' polygons and quantization noise; the spacing of Cauchy quantiles; Viète's product and phase
quantization; the gnomonic view of a regular polygon; M-PSK and the inscribed polygon; "chord to arc" and the phasor
average; tan x/x and sin x/x as bounds on either side.

## What was found

- **The loss itself is classical in phased arrays and reflecting surfaces.** A phase told in 2^b even places loses
  sinc²(π/2^b) of the coherent gain, 3.92 dB at one bit, 0.91 at two, 0.22 at three: the average of the phasor over a
  uniform error in one place (TU Berlin's MIMO and RIS course notes, "Phase Shifter Quantization" and "Phase Quantization:
  1-bit, 2-bit, Continuous"; *Radar Handbook*, 2nd ed., §7.6; a directional-modulation paper, arXiv 1904.02023). This is
  R1851's source for the name, and with 2K places it is the read's loss exactly. Not one of these draws the polygon.
- **The inside polygon's ratio is elementary.** K sin(π/2K) over π/2 is sin x/x with x = π/2K, the chord of a place over
  its arc, which is also how far the arc's centroid stands from the centre. The identity is one line, and that the
  phasor's average is the arc's centroid is the usual picture of it. No source found says that the coherent gain is the
  inscribed polygon's perimeter over the circle's, squared.
- **The nearest found.** For the uniform distribution on the boundary of a regular m-gon inscribed in the unit circle,
  the high-rate quantization coefficient is (1/3)m² sin²(π/m), rising to the circle's π²/3 (arXiv 2008.02681). It is the
  perimeter squared over twelve, so its ratio to the circle's is sinc²(π/m), the same ratio, for another quantity
  (quantization of points on a curve, not a phase told in places). It is the one place found where an inscribed polygon's
  perimeter, squared, stands as a quantization number.
- **The outside polygon.** K tan(π/2K) appears as Archimedes' circumscribed semi-perimeter and as the area of the n-gon
  of unit inradius (MathWorld, "Regular Polygon"), and the bounds between the two polygons are classical (Archimedes;
  Huygens, arXiv 2412.10880). Nothing found ties the outside polygon, or tan x/x, to a quantization loss, to the
  Cauchy's equal places, or to the swelling taken out.
- **Pieces met on the way.** The spacing of Cauchy quantiles as tan Δθ times 1 + x_j x_{j+1} is tangent subtraction;
  no source found states it of the quantiles. Viète's product for sinc is classical (already cited, R1853); no source
  found writes the phase-quantization loss as Viète's product. Farias and Brossier 2013 (arXiv 1310.6945) treat the
  Cauchy's Fisher information under quantization, with no sinc in the summaries.

## What it shows

The pieces are classical and the inside half is one line: the loss of a phase told in even places is a known quantity,
and that it equals the inscribed polygon's ratio squared follows from sin x/x being chord over arc. That half of the
reading was not found stated, but it is too short to call new (R1619: the pieces trivial, claim the assembly only).
Not found on this search: the outside polygon, K tan(π/2K), tied to the loss or to the Cauchy's places with the swelling
taken out, and the two polygons bracketing the loss from either side. The search was thin; "not found" says only that.

## The line offered for the paper

In §6 "The swelling added round", for "the reading was not searched for": "the inside one's ratio, squared, is the loss
of a phase told in even places, known in antenna arrays (R1851), though no source found draws the polygon; the outside
one tied to the loss, and the two on either side of it, were not found on a thin search (`plans/swelling-search.md`)."
C6.8's "Searched" would read "thin", and `plans/assembly-claims.md` would gain a row.

**Added** the same day (Tom: "Add and record"), as offered: the line in §6, C6.8's "Searched" now "thin", and a row on
`plans/assembly-claims.md`.
