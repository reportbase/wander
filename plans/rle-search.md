# Has an engine of relations only been written before? A search

*29 December 2026 (Claude), on Tom's "yes, search for earlier relations-only engines". It answers the last item of
`papers/pool-engine.md` §12 for the engine of its §9 (`runs/rle/relations.mjs`, RLE). An internal working document.*

## The answer

**The idea is old, and it has been run on a computer, for a few points pulling on each other.** Leaving out where the whole
is and which way it is turned goes back to Lagrange (1772). Leaving out its size as well is Barbour's (2003), and Anderson
solved such equations numerically for three points (2008). Keeping a vector for every pair, each as if it were free, is
Heggie's (1974).

**Not found:** an engine of this kind for things that touch. Nothing turned up with contacts, spin, a cloth, friction or
cushions kept as relations only, nor one for a game. That is what is left to claim for §9, as an assembly, on this search.

## The nearest

| Who | What is kept | What is left out | For what |
| --- | --- | --- | --- |
| Lagrange 1772; Albouy and Chenciner 1998 | the distances between the bodies, and what goes with them | place, turn | the bodies of the sky, as mathematics |
| Heggie 1974 | a vector for every pair, taken as independent; Broucke and Lass (1973) have a like set for three | place | made for computing the motion of a few stars |
| Barbour 2003; Barbour, Koslowski and Mercati 2013, 2014 | the shape | place, turn, size | N points under gravity, with how fast the whole turns set at nought |
| Anderson 2008 | a triangle's shape, two numbers | place, turn, size | three points; solved by hand and by Maple's solver |
| Rose and Dullin 2013 | the triangle's three sides, in other letters, and their rates | place, turn; the size is kept | a working integrator, three points, the whole not turning |
| Drory 2024 | a vector for every pair, with a rule that they close | place | three points, as mathematics |
| Sanchez-Gonzalez and others 2020 | places are kept, and what is learnt is given only how near things stand to each other | nothing in the state | a learnt simulator of water, sand and goo |

## Where `relations.mjs` parts from them

- Its things have sizes and touch, at a + b = 1. The others' are points.
- It keeps how fast the whole turns by keeping how each pair is changing against one link. Barbour's and Rose and
  Dullin's set the turning at nought.
- It has a table. Told against one, the pairs come down to a list of places with the units divided out (§9 says so), and
  that makes it the less different.
- The scale of its going is one number, N. Dividing the units out so is Buckingham's, and older.

## How it was looked for

Seventeen web searches, among them relational and shape dynamics with code, distances as the only variables, Lagrange's reduction,
regularization by pairs, hard spheres and billiards told relationally, engines storing pairs only, pool simulators without
units, and learnt simulators. Eight papers were opened in part, by searching their text: arXiv 0706.3934, 0809.1168, 1302.0912,
1310.5167, 1409.0917, 2002.09405, 2410.14737, and Mikkola's history of regularisation (doi:10.1017/S1743921308015639). Lagrange, Albouy and
Chenciner, Barbour 2003, Heggie 1974 and Broucke and Lass were not opened: what is said of them is from the papers that
cite them. **Thin to middling**, and web searches are poor at finding code with no paper, so *not found* is
all that can be said.

## References

- Albouy, A. and Chenciner, A. (1998). Le problème des n corps et les distances mutuelles. *Inventiones Mathematicae* 131, 151–184.
- Anderson, E. (2008). Triangleland. I. arXiv:0809.1168. And Foundations of relational particle dynamics, arXiv:0706.3934.
- Barbour, J. (2003). Scale-invariant gravity: particle dynamics. *Classical and Quantum Gravity* 20, 1543.
- Barbour, J., Koslowski, T. and Mercati, F. (2013). A gravitational origin of the arrows of time. arXiv:1310.5167. And (2014) arXiv:1409.0917.
- Broucke, R. and Lass, H. (1973). A note on relative motion in the general three-body problem. *Celestial Mechanics* 8, 5–10.
- Drory, A. (2024). Pair space in classical mechanics I. The three-body problem. arXiv:2410.14737.
- Heggie, D. C. (1974). A global regularisation of the gravitational N-body problem. *Celestial Mechanics* 10, 217–241.
- Lagrange, J.-L. (1772). *Essai sur le problème des trois corps.*
- Rose, D. and Dullin, H. R. (2013). A symplectic integrator for the symmetry reduced and regularised planar 3-body problem with vanishing angular momentum. arXiv:1302.0912.
- Sanchez-Gonzalez, A. and others (2020). Learning to simulate complex physics with graph networks. arXiv:2002.09405.
