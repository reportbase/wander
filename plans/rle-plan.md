# RLE: an engine whose state is relations only

*29 December 2026 (Tom: "why don't you focus on the pool engine. a physics engine that lives in relation space is
possible."). Begun as a sketch apart from `pool-engine.js`, which is not changed.*

**Where the pool engine stands.** It holds a direction as a pair (R1604), has one size at its top (R1449), and meets a
contact where the two shares add to 1. But what it keeps between contacts is each ball's x and z on the table, and its
speed in them: places, with sizes. The shares are worked out from those when wanted. So its contacts are read as
relations and its state is physical space's.

**What is tried.** Keep no place. For every two things keep how they stand and how that is changing, each told against
the first link, the one from the first thing to the second as it stood at the start:

- z = p_ij / p_12, a pair, for how they stand, and w = u_ij / p_12, up to one scale for them all, for how that changes;
- k_i = r_i / r_1 for the sizes, and ρ = r_1² / |p_12|², one number, for the first size against the first link.

Between contacts z goes on by τ·w. Two things touch where |z|² = ρ(k_i + k_j)², which is a + b = 1, a and b being the
two sizes as shares of the distance. A round rail is one more thing, met from inside, where the distance and the ball's
size are shares of the rail's: a + b = 1 again. The push lies along z and needs no unit vector, so it takes no root.
The one root is for when.

**What is put in.** Straight motion between contacts, the masses as the squares of the sizes, a bounce that gives back
24/25 of the closing rate, no spin and no cloth, and that the first link's way of facing at the start is held to.
Working any of it out is physical space's (R1957); what is meant by "relations only" is the state.

**Predictions**, written before the script.

1. *Seven numbers leave no trace.* Moving the whole scene (2), setting all of it going alike (2), turning it, making it
   larger, and making everything faster give the same starting state, exactly, in fractions. Kill: any one differs.
2. *The same play.* On 20 made scenes of 7 balls inside a round rail, 80 contacts each, the state kept as relations and
   the usual one kept as places give the same order of contacts and the same z at the end, to 10⁻³⁰, both worked to
   enough digits. Kill: one scene parts. An identity is expected: this checks the sketch.
3. *In ordinary floating point.* Against the many-digit run, the order of contacts stays right about as long by
   relations as by places told from the rail's centre, the middle count within 5 contacts. By places told from a point
   a million rails off it goes wrong sooner, by 5 contacts or more, and the relations cannot tell the two scenes apart
   beyond what rounding the start costs. Kill: either clause fails.
4. *What cannot be dropped.* Two scenes with every distance alike and every distance changing alike, one turning as a
   whole and one not, part. So how fast the first link turns, against the other rates, has to be in the state. Kill:
   they do not part.

What kind each is: 1, 2 and 4 are identities or classical (Galileo's relativity, similarity, Newton's bucket;
Poincaré 1905; Barbour and Bertotti 1982); 3 is a measure of what each state loses. None is evidence about the world.
