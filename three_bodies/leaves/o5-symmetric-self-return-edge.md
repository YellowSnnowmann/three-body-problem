# o5-symmetric-self-return-edge: a self-matching edge with an isometry

Serves O3 (round 1, set aside). Kind new-math.
Status: **reduced**. The statement is not proved and not refuted. Two of
its candidate sources are refuted. The rest is cut to one precise open
statement (E*) with a proved reduction to it.

## Joins by reading, and sources

* **Read:** `LEAF_B.md`, `three_bodies/leaves/README.md`,
  `notes/143-b-infinite-matches.md` (all of it), `notes/41-b-matched-limits.md`
  (all of it), `notes/92-b-return-graph.md` (first 80 lines only: the
  definition of an infinite excursion edge).
* **Not opened:** note 142. Nothing here rests on it, except that the
  sections 1 and 7 of note 143 are read as stated there.
* **No outside source** is used. Nothing is only quoted.
* HAND JOIN 1: S below maps orbits to orbits. This is the standard fact
  that Newton's field `a(x)` depends on positions only and commutes with
  orthogonal maps. The program checks it only on rational states.
  (It is re-derived in `r2-g2-m1-reversibility-sign-cancellation`.)
* HAND JOIN 2: the limit Z of a parabolic leg exists and is the one of note
  41 section 2. Taken from note 41.
* HAND JOIN 3: that "infinite edge" in note 143 means exactly the join of
  note 92 (two parabolic legs, same Z, safe). Read, not checked.
* HAND JOIN 4: the identification of "the sign test of note 143 section 7"
  with the function F of section 6 below.
* The chem file checks the exact algebra of section 3 and 4 only: 8
  theorems, 3 named `sorry`s (listed in section 7).
* **No float run was kept.** A scan with a float integrator was started and
  stopped before it gave anything. No number below is from a run.

## 1. What is asked, and what "match" means

For fixed masses, E, L, d: an infinite edge (p, q): two safe parabolic
legs, outgoing p and incoming q, with the same limit
Z = (e, h, s, A) (note 41 section 2). A finite safe passage P from q to
g(p), g an isometry preserving E and L. Then apply g^n to the edge and P.
By note 143 section 6 this gives the one-sided infinite path of matches
with one check. Sections 1 and 7 of note 143 must hold for the pair
(edge, P).

## 2. Reduction to a symmetric orbit (proved, hand)

Let S be a map of states with these three properties: it is an
orthogonal map of the plane followed by time reversal (and, if two masses
are equal, optionally a swap of those two bodies), it preserves E and L,
and it maps orbits to orbits with time reversed. Examples are in section 3.

**Lemma 1.** Let x(t), t in R, be a safe orbit with x(-t) = S x(t) and
parabolic as t -> +inf (outer binding zero, floor kept). Let p = x(t0)
be a point of the outgoing leg after the crossing of R = S0, and
q = x(-t0) = S p. Then:

1. q lies on a safe parabolic incoming leg (S maps legs to legs, time
   reversed), so (p, q) is an edge exactly when Z(Sp) = Z(p), i.e. when
   Z(p) is a fixed point of the induced map S_* on Z.
2. P = the arc x([-t0, t0]) is a finite passage from q to p. Here g = id.
3. P^-1 = S P S. Hence the incoming-binding function in section 7 of
   note 143 equals the outgoing-binding function of P composed with the
   phase flip induced by S (section 6).

*Proof.* 1 and 2 are the definitions. For 3, S x(t) = x(-t) gives
phi_{-t} S = S phi_t, so the passage from Sx to S y inverts. Safety of q
follows from safety of p because S preserves all gaps. The orbit is
defined for all t by the symmetry. QED. (Hand join 1.)

So a self-matching edge with g = id exists if the following holds.

**(E\*)** For some masses, E, L, d there is an S-symmetric orbit that is
safe and parabolic at +inf, with Z(+inf) fixed by S_*.

(E*) is also **necessary** for g = id and P symmetric. For g a nontrivial
rotation no reduction is shown (section 5).

## 3. The two symmetry classes (exact algebra, checked)

Write the pair data q, u, s = q x u, kappa = G (pair mass),
A = u x (s n) - kappa q / r. Reflect about the x axis, `refl(a) = (a1, -a2)`.

**Class 1, any masses.** S = reflection then time reversal:
(q, u) -> (refl q, -refl u). Then s is unchanged and A -> refl A.
The fixed state set is: all three bodies on the axis, all velocities
perpendicular to it (four parameters, a Lagrangian slice). e = Y/R lies
on the axis automatically if the far body is on it. Fixed Z needs
**A on the axis**. This is one condition.

**Class 2, an equal pair (masses 1, 2) with swap.** S = swap, reflection,
time reversal. Then q -> -refl q, u -> refl u, s is unchanged and
A -> -refl A. The fixed set: bodies 1, 2 mirror images, body 3 on the
axis, velocities v1 = -refl v2, v3 perpendicular to the axis (four
parameters). Then e is on the axis automatically. Fixed Z needs **A
perpendicular to the axis**, one condition. The far body must be body 3
(the swap fixes the pair {1, 2}), so this class is "an equal pair plus a
third body, far".

Both facts are checked on rational points in the chem file
(`plain_reflection_...`, `swap_reflection_...`). The general case is the
same computation with a symbolic reflection (hand join 1).

**Count.** Each class has a 4-parameter slice. Fixing E and L leaves two.
The condition "outer binding is zero at +inf" is one equation. The
condition on A is the second. So (E*) asks for **isolated points** of a
two-equation, two-unknown system, in a family with the masses, E, L as
extra parameters. Nothing makes it hold in an open set, and nothing
forbids it. This is why the question is new mathematics and not a
corollary. (Hand count, assumes the two equations are independent. It is
a dimension count and not a proof of anything.)

## 4. Two candidate sources are refuted

**Proposition 2 (mirror-isosceles and Euler-axis orbits have no safe
parabolic leg).** Suppose the orbit is invariant under the swap of the two
bodies of a pair composed with a reflection (without time reversal), or
all three bodies stay on a line. Then the spin s of that pair is zero at
every time.

*Proof.* Mirror images give q perpendicular to the axis and, since the
velocities are mirror images, u = v1 - v2 is also perpendicular to the
axis. So q x u = 0. On a line both are on the line, again s = 0. QED
(exact check in the chem file).

With s = 0 the limit binary has |A| = kappa, eccentricity 1, so the
Kepler pericentre is 0. Note 41 section 3 shows the limiting binary of a
safe leg respects d and cannot be radial. So **no leg of such an orbit
is safe**, for any masses, any E, L. In particular the task's
"isosceles/Euler-axis configurations" as sources are **refuted**. This
only concerns orbits invariant pointwise in time. Class 2 above is
different: its symmetry includes time reversal, so the orbit is not
invariant and s need not vanish. Class 2 is the correct form of "equal
pair with symmetry". Also L = 0 is not itself excluded; only s = 0 is.

The case "an equal pair plus a light third body" is not excluded. It is
class 2 with a small third mass, and the limit mass -> 0 gives the
restricted problem, where the binary is a fixed Kepler ellipse. In that
limit the third body's parabola returns to the same direction e (the two
asymptotic directions of a Kepler parabola agree), so e matches
automatically, and matching of A has nothing to do (A is fixed). This
suggests (E*) is plausible there, but the passage and the sign test are
then governed by the tide, which is not computed. (Reading of the limit,
not a proof.)

## 5. Rotation g without symmetry

Take g = R_alpha with no time reversal. The conditions are: a passage P
from an incoming point (Z, psi) with outer binding zero to an outgoing
point with zero binding and Z' equal to Z up to the rotation. Unknowns:
Z modulo rotation (two numbers: h and the angle between e and A),
psi. Equations: binding zero, and Z' = Z mod rotation (two). Three
equations in three unknowns. Again isolated points, no symmetric
shortcut, and the finite passage P must be searched. **No reduction is
claimed** for this case. The rotation costs nothing in the count, because
rotations commute with the flow on the (E, L) level.

## 6. What note 143 sections 1 and 7 need, for the cycle of Lemma 1

Section 1 asks: strict clearance on the legs and on P, and the
derivative of the outgoing binding along the incoming phase is nonzero.
Section 7 replaces the derivative by: the function
g(theta) = incoming binding of P^-1(0, z0, theta) takes positive values
arbitrarily close to theta0.

By Lemma 1 part 3, P^-1 = S P S. S maps the outgoing phase circle to the
incoming phase circle by an involution phi_S, and preserves binding.
Hence

    g(theta) = F(phi_S(theta)),   F(psi) = outgoing binding of P(0, z0, psi).

F(psi0) = 0 for the reference orbit. So **section 7 holds iff F takes
positive values arbitrarily near psi0**, and section 1's derivative test
is F'(psi0) != 0. Symmetry gives no relation between the sign of F
on the two sides of psi0 (hand join 4; I looked for one using the
kernel claim of note 143 section 2 and found only
dbeta = c * Omega(d/dtheta, .), no sign). So there is **one further
open condition**, (F*), on top of (E*). It is not automatic.

Strict clearance holds for the cycle if the orbit and its limit binary
have all gaps above d; the grazing case needs the derivative test (3) of
note 143.

## 7. What is shown and what is not

Proved (hand, joins above):

* Lemma 1: (E*) gives a self-matching edge with g = id, and a closed
  cycle of matches with no product of derivatives.
* The action of the two symmetries on Z, and the two single conditions
  ("A on the axis" or "A perpendicular to it").
* Proposition 2: mirror-isosceles and collinear orbits are excluded.
* The dimension count of sections 3 and 5.

Not shown, as named `sorry`s in the chem file:

* `existence_of_a_matched_symmetric_orbit`: (E*) itself for any masses.
* `sign_test_of_note_143_section_7_for_the_cycle`: (F*).
* `interval_certificate_of_the_orbit`: the "arbitrary rational precision by
  interval arithmetic" part. It cannot be done by bracketing alone, since
  the binding zero is a stable-manifold equation (leaf
  `p2-equality-is-stable-manifold`, read in the README summary only). A
  certificate would use a Miranda box in the 2-parameter slice: on one side
  a certified return (peak found), on the other a certified escape with
  the tail bound of note 41 (2), then an enclosure of the sign of the A
  component at the end points. That scheme is a proposal, not shown.

## 8. Corrected statement

> **(E\*)** For some masses with an equal pair (or any masses, class 1),
> some E < 0, L, d > 0, there is a safe orbit x(t) with
> x(-t) = S x(t), parabolic at +inf, whose limit Z satisfies "A on the axis"
> (class 1) or "A perpendicular to the axis" (class 2); and (F\*): F takes
> positive values near psi0.

Replace "isosceles/Euler-axis" by class 2 (symmetry with time reversal),
and drop the collinear class. The original asks for rational masses, E, L
and exact data; that is stronger and is not reduced further here (the
orbit itself is irrational in general, so "exhibit data" means an
enclosure with a proof that a true orbit lies in it).

Verdict: **reduced**, not proved.
