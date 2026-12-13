# r2: exactness on loops of the graph, so J3 is not a separate join

Round 2 leaf. It serves J3 of
[h42-area-density-and-crossing](h42-area-density-and-crossing.md). Kind:
reduction. Program:
[r2-g3-exact-return-on-graph-loops.chem.py](r2-g3-exact-return-on-graph-loops.chem.py).

**Verdict: proved-conditional, and the statement is corrected in three
places (section 1).** J3 of the area-density leaf is a consequence of the
Theorem of
[h42-exact-reduced-return](h42-exact-reduced-return.md), once the joins of
that theorem hold on a set U that contains the graph. J3 is not a separate
join. It is replaced by those joins, and one of them (the slice bound
|c| <= 1/2) now comes from a sibling leaf. Every step from the Theorem to
the conclusion is shown by hand. Three steps are `sorry` in the program
(calculus on forms); the rest is checked.

## Joins by reading, and sources

- **Theorem of h42-exact-reduced-return** (Phi*theta - theta = dF on U,
  F = W - |l| psi^). **Read** in this worktree, sections 1 to 5, with its proof.
  Not re-proved here. It carries its own joins, which this leaf inherits:
  J1 (units, note 95), J2 (the averaging map is symplectic and commutes with
  rotation, note 183), J4 (L = l fixed and nonzero), J5 (return time smooth
  and transverse on U, note 184 s3), J7 (segments stay in the domain of the
  averaging map).
- **J6 of that leaf, as |c| <= 1/2.** The leaf
  [r2-g3-slice-not-parallel-to-L-along-segments](r2-g3-slice-not-parallel-to-L-along-segments.md)
  **is in this worktree; it was read in round 2 review** (statement, section 1,
  and section 6). Its Theorem gives |c(r)| <= 1/2, |s| >= 0.93, H > 0 for all
  r in [0, tau(x)], x in U, **for p <= p1** (smallness conditions P1 to P5, with
  sigma p1 <= 1/4 and D(p1) <= 1/4), conditional on its own joins G1 to G5 and
  J-chart (read or quoted there, not derived). Call this (C). Nothing here
  rests on how it is proved, but (C) is a hypothesis of p small, not of every p.
- **(B) the band is inside U.** The closed strip of M with |r| <= 3/2 lies in
  U. This is not stated in either leaf. It is what "M subset U" means in the
  task, and it is a join by reading.
- **J5 and J6 of h42-area-density-and-crossing** (the graph M and the shear
  form of its map): **read in part** (the join list, section 1, section 4).
  Used only for: M is a surface in S, Phi(M) is in M on the working band,
  the map f of M is an embedding homotopic to the identity, and
  f(|r| <= 3/2) lies in |r| < 2.
- **Herman's theorem**, as quoted in Lazzarini, Marco, Sauzin, arXiv
  1507.02050: **statement only quoted, not read.** Nothing here rests on it.
  Section 5 says what is, and is not, checked about its hypothesis.
- Chain rule, fundamental theorem of calculus on a piecewise C^1 loop,
  naturality of d, Stokes on a surface with piecewise C^1 boundary,
  Jordan-Schoenflies: textbook, **used from memory, not re-read.**
- No float run is used.

## 1. The statement, corrected

The task wording:

> for every piecewise C^1 closed loop gamma in M with Phi(gamma) in M,
> the integral of theta over Phi(gamma) equals that over gamma.

Three corrections.

1. **The conclusion is for loops in U, and M subset U is the hypothesis that
   matters.** The condition "Phi(gamma) in M" is not used for the
   equality of integrals. It is used only to say that both curves lie on M,
   where area makes sense (section 4). Also "J5 (M subset U ...)" in the task
   is not in the area-density leaf: its J5 is the C^5 invariant graph, and
   that leaf says nothing about U. So the lemma must name U. It is hypothesis
   (B) above.
2. **J3 is replaced by more than one join.** The old J3 was one integer
   (winding of psi on the longitude loop). The lemma replaces it with the
   joins of the Theorem: J1, J2, J4, J5 (return), J7 of that leaf, plus (C)
   and (B). Of these, J1, J2, J4, J7 and the return part of J5 were already
   assumed in h42-area-density (its J1, J2, J4, J5, J6 describe the same
   chart and graph) but were never written there as hypotheses of exactness.
   So the area-density leaf lost nothing by dropping J3 and gained
   a precise list of what exactness needs. See section 6.
3. **The area statement needs the disc in |r| <= 3/2, not |r| <= 2.**
   The equality of areas is for a region D of M whose image Phi(D) is also
   in M. By section 4 of the area-density leaf, f maps |r| <= 3/2 into
   |r| <= 7/4 < 2. A region reaching |r| = 2 can have an image outside the
   chart, where the extension f is not Phi and Phi(D) need not lie in M. So
   "inside |r| <= 2" is replaced by "D and Phi(D) inside |r| < 2, which
   holds when D is inside |r| <= 3/2".

**Lemma (exactness on loops of the graph).** Assume the Theorem of
h42-exact-reduced-return on U, with its joins, (C), and (B). Let
M be a surface in U (the graph of J5 of the area-density leaf), theta the
restriction of alpha to S. Then:

- **(1) Loops.** For every piecewise C^1 closed loop gamma in U (in
  particular in M, and in the working band of M),
  the integral of theta over Phi o gamma equals the integral over gamma.
- **(2) Winding.** The circle-valued re-rotation angle psi = theta_g o Phi~
  has winding zero on every loop of U, so J3 as it was worded holds.
- **(3) Area form.** d theta = omega restricted to S. On M, d(theta|M) =
  omega|M.
- **(4) Areas.** Let gamma be a piecewise C^1 Jordan curve in M, in
  |r| <= 3/2, that bounds a disc D of M. Then Phi(gamma) bounds the disc
  Phi(D), and the signed areas, the integrals of omega over D and over
  Phi(D), agree. If gamma is essential and Phi(gamma) is disjoint from gamma,
  with both in |r| <= 3/2, the region A between them has integral of
  omega equal to zero.

## 2. (1) and (2): loops and winding

*Proof of (1).* By the Theorem, Phi*theta - theta = dF on U, with F smooth on
U. Phi is smooth on U, and gamma : [0, 1] -> U is piecewise C^1, with
pieces gamma_i on [t_i, t_{i+1}], t_0 = 0, t_k = 1, gamma(1) = gamma(0).
The curve Phi o gamma is piecewise C^1 with the same break points. By the
chain rule,

    integral over Phi o gamma_i of theta = integral over gamma_i of Phi*theta.

Hence the integral over Phi o gamma of theta, minus that over gamma,
is the sum over i of the integral over gamma_i of (Phi*theta - theta),
which is the sum of integral over gamma_i of dF. On each piece this is
F(gamma(t_{i+1})) - F(gamma(t_i)) (fundamental theorem of calculus, F is C^1
on U and gamma_i is C^1). The sum telescopes to F(gamma(1)) - F(gamma(0)) = 0.
(chemlean checks the telescoping for three pieces:
`a_closed_loop_of_three_pieces_has_zero_period_of_an_exact_form`.) QED

The only thing used about the loop is that it lies in the **domain U of F**. F
is a function of the point, not of the loop. That is the content of the
correction in h42-exact-reduced-return: psi^ is defined pointwise on U by
integrating along the orbit segment from that point, so it is single valued.

*Proof of (2).* psi = theta_g o Phi~ is circle valued. By Claim C of the
Theorem's leaf, psi = psi^ mod 2 pi with psi^ a real smooth function on U.
Along a loop gamma in U the continuous real lift of psi o gamma is
psi^ o gamma. Its total change is psi^(gamma(1)) - psi^(gamma(0)) = 0, since
gamma(1) = gamma(0). The winding number is this change over 2 pi
(`the_lifted_angle_has_the_same_value_at_both_ends_of_a_loop`). So it is
0 on every loop of U, in particular the longitude loop. QED

**What (C) buys.** (C) is what makes psi^ defined on all of U (Claim C needs
the segment to stay in D, the set where the perpendicular part of the slice
vector g is not zero). For g = s, |s x L|^2 = rho^2 (|s|^2 |h|^2 - (s.h)^2)
(checked in h42-exact-reduced-return). With c = s.h/(|s||h|) and
|c| <= 1/2 this is at least (3/4) rho^2 |s|^2 |h|^2 > 0
(`slice_has_a_perpendicular_part_when_c_is_at_most_one_half`). So (C) is
enough for J6 of the exact leaf, with room to spare. (The exact leaf only
needs |c| < 1.)

## 3. (3): the restricted primitive and the area form

theta is the pull back iota*alpha by the inclusion iota : S -> P. The
exterior derivative commutes with pull back, so
d theta = d(iota* alpha) = iota*(d alpha) = iota* omega. That is
omega restricted to S. Restrict further to M inside S: d(theta|M) = omega|M.
(`the_differential_of_the_restricted_primitive_is_the_restricted_form`, a
named `sorry`: naturality of d is a textbook fact chemlean cannot state.)
This is the "Step 3" identity of the area-density leaf, section 5.

In the averaged chart the same holds for alpha', and omega is the same form
in both charts (the averaging map is symplectic, J2). The exact leaf
section 5 shows exactness in the primed chart, so everything above can be
read in that chart. Which chart is used must be the one in which the graph M
and the form omega|M of area-density J1 are written. That is the primed one.

## 4. (4): areas of discs and the annulus

*Discs.* M is, by area-density J6, a cylinder T x [-2, 2] (in the chart
(lambda, r)), so a Jordan curve on M that is null-homologous bounds a
unique compact disc D of M (Jordan-Schoenflies; the other complementary
piece contains both ends). Orient D and gamma = boundary of D.

Stokes on D (piecewise C^1 boundary): the integral of omega|M over D equals the
integral of theta over gamma, by (3).

Now Phi restricted to M, in |r| <= 3/2, is f of J6: an embedding (section 4
of the area-density leaf) into |r| < 2. So Phi(D) is a compact disc in
M with boundary Phi(gamma) (the image of a manifold with boundary under an
embedding), and Phi(gamma) is a Jordan curve, piecewise C^1 (f is a local
diffeomorphism, so corners stay corners). Phi(gamma) is null-homologous, and
it bounds a disc, so Phi(D) is that disc. Stokes on Phi(D) gives
the integral of omega over Phi(D) equals the integral of theta over
Phi(gamma), where Phi(D) carries the orientation of M and Phi(gamma) the
boundary orientation. For this to be the orientation Phi carries over from
gamma, f must preserve the orientation of M. It does: f is a local
diffeomorphism homotopic to the identity (J6), so its Jacobian determinant
never vanishes and is positive at the identity-homotopy start; hand join
(orientation), not checked by a program. Without it the two signed
areas would differ by a sign, not agree. By (1) the two periods agree. So the
signed areas of D and Phi(D) agree.

This is also f* omega = omega on D, but weaker: it is only the integral,
which is all the area-density leaf uses. (The pointwise f* omega = omega on M
follows from (1) by taking small loops: the integral of omega over a small disc
equals its image's. The leaf does not need it and I do not state it as shown.)

*Annulus.* Let gamma be essential, in |r| <= 3/2, with Phi(gamma) disjoint
from gamma and in |r| <= 3/2 as well, and let A be the annulus between them
(section 5 step 1 of the area-density leaf). Its boundary chain is
eps (gamma - Phi(gamma)) with eps = +-1 (section 5 step 2 there, from
f_* = id on H_1). Stokes gives
the integral of omega over A equals eps (period over gamma minus period over
Phi(gamma)), which is zero by (1). That is exactly the step that section 5
step 3 of the area-density leaf takes from J3, and the contradiction with the
positive density (A) follows as there.

`equal_periods_give_equal_signed_areas_of_the_bounded_discs` is a named
`sorry` (Stokes and Schoenflies).

## 5. Where exactness holds, and what is not claimed

- **Strip with images in the bigger strip.** (1) holds for loops in U. By
  (B) U contains the strip |r| <= 3/2 of M, and the images of loops there
  land in |r| < 2. This is the form of exactness the area-density leaf uses
  (its correction 2). It is not required that the whole image strip lie in U.
- **Outside the band.** F is defined on U only. The extension f of the
  map of M beyond the working band is not the return map, and the Theorem
  says nothing about it. This leaf does **not** prove exactness fails there,
  and does not use it. The statement "exactness fails on the extended
  cylinder" in the task is a remark on what is not claimed, not a theorem.
  If someone wants to use exactness of the extension, it needs its own
  argument.
- **Herman.** The hypothesis of Herman's theorem as quoted is for curves in
  a strip with images in a larger strip. (1) and (4) deliver exactly this on
  |r| <= 3/2. Whether the cited theorem reads that way is not checked: I did
  not read it (J8 of the area-density leaf). Whether the strip used in
  H43 is |r| <= 1 or 3/2 is H43's choice; both lie inside what (1) covers.
- **Not claimed.** That U contains the strip (B), that (C) holds, that J2
  holds, that the return is smooth and transverse. These are the joins.

## 6. What the area-density leaf should say (not edited here)

The task says to edit the join list of h42-area-density. The workflow
for this leaf allows me to write only the two new files, so the edit is
given here as text. It is for whoever merges round 2.

Replace J3 of `h42-area-density-and-crossing.md` (the lines starting
"**J3 (exactness).**") with:

> **J3 (exactness: now a lemma, see
> [r2-g3-exact-return-on-graph-loops](r2-g3-exact-return-on-graph-loops.md)).**
> The return is exact on loops of the working band U. This is no longer a
> hypothesis. It follows from the Theorem of h42-exact-reduced-return, whose
> joins are, in that leaf's numbering: J1, J2, J4, J5 (return time smooth and
> transverse on U), J6 (the slice bound, |c| <= 1/2 along segments), J7. It
> also needs that the strip |r| <= 3/2 of M lies in U. These are read, and
> not checked by any program.

Other places in that file to change:

- line 8: "shows the return is exact on loops when one integer (J3) is zero"
  becomes "shows the return is exact on loops";
- the paragraph in section 5 step 3 beginning "By J3": cite the Lemma, part
  (1), instead;
- section 7, the bullet "**J3** carries over ... hypothesis that the winding
  ... is 0": replace by "exactness is part (1) of the Lemma and rests on the
  joins of the Theorem";
- section 7, the "Not claimed" line: "exactness holds (J3, the other H42
  leaf)" becomes "the joins of the exactness Theorem";
- the verdict line "joins J1 to J7" is still right (J3 is now a pointer, not
  a join) but the count is J1, J2, J4 to J7 plus the exactness joins.

The same stale text is in h42-exact-reduced-return.md only in its
"What changes" section, which already says the integer is dropped, so that leaf
needs no change.

## 7. What this leaf shows

Shown by hand, from the Theorem, (B) and (C):

1. (1) every piecewise C^1 loop in U has the same integral of theta as its
   image;
2. (2) the winding of psi is zero on every loop of U, which is the old J3;
3. (3) d theta = omega on S and on M;
4. (4) discs of M in |r| <= 3/2 have the same signed area as their images,
   and the annulus between a loop and its disjoint image has integral zero.

Not shown: the Theorem itself (read, not redone), (B), (C), and J1, J2, J4,
J5, J7 of the exact leaf.

## 8. Checks run

    uv run chemlean three_bodies/leaves/r2-g3-exact-return-on-graph-loops.chem.py
    uv run chemlean --sorries three_bodies/leaves/r2-g3-exact-return-on-graph-loops.chem.py

Result: no false claim; "not finished (6 theorems; resting 3 on sorry, 2 on
assumptions)". The three `sorry` are: the chain rule plus fundamental
theorem of calculus on a piecewise C^1 loop (section 2), naturality of d
(section 3), Stokes and Schoenflies on a disc (section 4). Not run: ruff,
the test suite, `--sorries` on `general_theorem.chem.py` (not linked from it).
