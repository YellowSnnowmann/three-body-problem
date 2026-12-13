# r2-g4-stokes-intersection: intersection from an exact two-form of one sign

Serves `h43-herman-hypotheses-and-separation`, step 5-6 of hypothesis (e). Round 2.

## Status

**proved-conditional.** The argument is complete on paper. Two textbook topology facts are
used by reading and are named sorries in the program. Nothing else is open. The statement
as given is true, with the changes noted in section 4.

## Joins made by reading (no program checks these)

- **J-top.** Jordan curve theorem and Jordan-Schoenflies on the cylinder T x R (equal to the
  sphere minus two points): a simple closed curve winding once separates the cylinder into
  two components, one holding each end, and each point of the curve lies in the boundary of both.
  Two disjoint such curves bound a compact annulus. Textbook, not machine checked, not read
  line by line here; I use the standard statements.
- **J-stokes.** Green-Stokes for a C^1 one-form alpha on a compact domain with piecewise
  C^1 boundary, when d(alpha) is continuous. Textbook, not machine checked.
- **J-wind.** An essential simple closed curve in the cylinder has winding number +1 or -1 in
  lambda. Textbook. Reversing the orientation of C swaps the sign, and (b) is
  insensitive to this (both sides of (b) change sign).
- Source: Lazzarini-Marco-Sauzin 1507.02050, sec 3.6, comment 1 (read, by the task text; I did not
  reopen it for this file). Nothing here rests on it. The same argument is used there for a
  symplectic map.

## 1. The statement, with all quantifiers

Let T = R/Z. Let Omega = T x [-2, 2] and Omega' = T x [-3/2, 3/2], coordinates (lambda, r).

Data:

1. omega = a dlambda ^ dr on Omega, with a continuous. **Sign:** a > 0 at every point of Omega
   (or a < 0 at every point). A uniform m > 0 with a >= m is allowed but not needed.
2. alpha is a C^1 one-form on Omega with d(alpha) = omega.
3. F: Omega' -> Omega is a C^1 embedding, F(lambda, r) = (lambda + gamma + r, r + phi(lambda, r)),
   with |phi| <= 1/2 and gamma a real constant.
4. **(b)** For every smooth simple closed curve C in Omega' with winding 1 in lambda:
   the integral of alpha over F(C) equals the integral of alpha over C. Both curves are
   oriented by the parametrisation of C, and F(C) by its image.

**Claim.** For every smooth simple essential closed curve C in Omega', F(C) meets C.

**Which of (a), (b) is assumed.** Only (b), with the sign condition and exactness of omega.
Hypothesis (a), F^* omega = omega, is **not used**. It is not needed and I do not claim it follows.
(The task note says it follows from (b) and F an embedding for a closed 2-form. I did not
prove this and nothing here depends on it.)

Also not used: the C^1 smallness beyond |phi| <= 1/2 and the form of the first component of F,
except for the winding of F(C) (step 2 below).

## 2. Proof

Let C be smooth, simple, essential in Omega'. By J-wind, orient it so that it winds +1 in
lambda (if it winds -1, reverse it; (b) is then used for the reversed curve).

Suppose F(C) is disjoint from C. We derive a contradiction.

**Step 1. F(C) lies in Omega, and C lies in Omega.** C is in |r| <= 3/2, so the second
component r + phi of F satisfies |r + phi| <= 3/2 + 1/2 = 2 (program:
`the_image_stays_in_the_working_band`). So both curves lie in Omega, where alpha is defined.

**Step 2. F(C) is a simple essential closed curve winding +1.** F is injective, so F(C) is
simple; it is a C^1 closed curve since F is C^1 and C is smooth (it is an immersed curve with
the same non-vanishing velocity after F, because dF is invertible for a C^1 embedding of
a surface with its interior; I take "embedding" to mean a C^1 map that is a homeomorphism onto its
image with invertible derivative. If only a topological embedding is given, F(C) is a Jordan curve
and Stokes needs a rectifiable boundary; see section 4.) The first component of F is lambda +
(gamma + r), and gamma + r is a single-valued function on the cylinder. So the lift of the first
component of F(C) goes up by exactly the same amount as the lift for C, namely 1 over a loop.
So F(C) winds +1 and is essential. (Sorry in the program:
`the_image_curve_is_simple_and_winds_once`, a topological read.)

**Step 3. The region between.** Work in the full cylinder Z = T x R. By J-top each of C and
F(C) separates Z into an upper part U_+ (holding the end r -> +infinity) and a lower part U_-.
C is connected and misses F(C), so it lies in U_+(F(C)) or in U_-(F(C)). Take the case
C in U_-(F(C)); the other case is the same with the two curves swapped. Then F(C) lies in
U_+(C). (Proof: F(C) is connected and misses C, so it lies in U_+(C) or U_-(C). If it lay in
U_-(C), then U_+(C), which is connected, holds the end r > 2 and misses F(C), would lie in
U_+(F(C)). A point of C is in the closure of U_+(C), hence in the closure of U_+(F(C)), but C
lies in the open set U_-(F(C)), which misses U_+(F(C)). Contradiction.) So the open set
B = U_+(C) intersect U_-(F(C)) is the open region between them, and R = closure of B is a
compact annulus with boundary C union F(C).

- *B is not empty.* A point p of C lies in the boundary of U_+(C) (J-top) and in the open set
  U_-(F(C)). So a small ball around p lies in U_-(F(C)) and meets U_+(C). So B is nonempty
  and open, and its area is positive.
- *R lies in Omega.* The set E_+ = {r > 2} is connected, contains the end, and misses both
  curves (both are in |r| <= 2, step 1). So E_+ lies in U_+(C) and in U_+(F(C)). It is therefore
  disjoint from U_-(F(C)), hence from B. As E_+ is open, it misses the closure R of B. The same
  for E_- = {r < -2}, which lies in U_-(C) and U_-(F(C)), hence misses U_+(C). So R lies in
  |r| <= 2, which is Omega. This step is the reason the curves must stay in |r| <= 2:
  alpha is only defined there.

**Step 4. Stokes.** On R, alpha is C^1 and d(alpha) = omega is continuous. By J-stokes,
the integral of omega over R, with the orientation dlambda ^ dr, equals the integral of alpha over
the boundary of R, with the boundary orientation. Both curves are oriented by growing
lambda. With the orientation dlambda ^ dr, the upper curve F(C) is traversed against growing
lambda and the lower curve C with it. So
I := integral of omega over R = s (J_F - J_C), with s = +1 or -1, where J_F, J_C are the integrals
of alpha over F(C), C oriented by growing lambda (in the case above s = -1; in the other case
s = +1). The sign is irrelevant. By (b), J_F = J_C. So I = 0 (program:
`equal_boundary_integrals_leave_no_room_for_a_nonzero_area_integral`).

**Step 5. Positivity.** On R, omega = a dlambda ^ dr with a > 0 continuous, so
I = integral over R of a dlambda dr. B is open and nonempty, so contains a small ball
on which a >= a_0 > 0 (continuity; or a >= m). So I >= a_0 * area(ball) > 0
(program: `a_pointwise_positive_density_has_positive_integral_on_a_set_of_positive_area`; for the
case a < 0, `the_negative_density_case_is_the_same_by_a_sign`). The integrand is
one sign on all of R, so no cancellation. This contradicts I = 0
(`the_integral_cannot_be_both_zero_and_positive`).

Hence F(C) meets C. QED.

## 3. What each step used

| Step | Uses |
| --- | --- |
| 1 | the bounds |r| <= 3/2 and |phi| <= 1/2 (checked) |
| 2 | F injective; first component lambda + gamma + r; J-wind (read) |
| 3 | J-top (read); the curves lie in |r| <= 2 |
| 4 | J-stokes (read); exactness omega = d(alpha); hypothesis (b) |
| 5 | one sign of a, continuity; B nonempty open |

The program shows the five scalar steps and has two sorries: the annulus with Stokes
(steps 3, 4), and the winding and simplicity of F(C) (step 2).

## 4. Corrections and remarks on the statement

1. **The density need not be bounded below.** a > 0 pointwise and continuous is enough. The
   uniform m in the statement is a convenience. (R is compact so a has a positive minimum
   on R anyway.)
2. **(a) is not needed.** See section 1. Do not list it as a hypothesis of the lemma;
   list it only as a consequence if it is wanted elsewhere.
3. **"Smooth" in (b).** (b) is asked for smooth C. F(C) is only C^1, so the integral over F(C)
   is of a C^1 curve; this is fine for a C^1 one-form. If F is only a topological embedding,
   F(C) is a Jordan curve and the line integral of alpha over it is not defined; one
   must then assume (b) for a different class or approximate. In the use in h43, F is a
   C^1 diffeomorphism onto its image (note 184), so this does not arise.
4. **Where alpha lives.** alpha is needed on all of Omega (|r| <= 2), not only over Omega'.
   Step 3 shows the region R can reach |r| = 2 and no further. If alpha were given only on
   |r| <= 3/2, the argument would fail for curves whose image leaves that band. This is the
   one place where the width 2 versus 3/2 matters.
5. **Orientation.** Because (b) is stated with the same orientation for C and F(C), and
   step 2 shows these both wind +1, the boundary of R carries opposite signs on the two
   curves in the Stokes formula. If F reversed the winding, (b) would have to be stated
   with a minus sign. It does not, because the first component is lambda + gamma + r.
6. **Why (b) cannot be dropped for a one-sign density.** A twist map with the same
   density can have F(C) disjoint from C for every essential C. With (b) false, the integral
   over R need not be 0. So all the content of the lemma is the single step "I = 0 by (b)".
   It is shown here, but (b) itself is not: in the h43 application (b) comes from h42 and its
   join J3, which is **not** shown for every choice of g. Nothing in this lemma shows (b).

## 5. Use in h43

Take Omega the band |r| <= 2, a = 2 pi p^2 (1 + o(1)) times dT/dr (of one sign; read,
note 184 sec 4), alpha the primitive on M, and F the restricted return map. The lemma then gives step 6
of (e) from step 4 (this is (b)) and step 5 (this is the sign). It does not remove the join J3.
The non-constant density is settled: only the sign and continuity of a are used.

## 6. Remaining open items

- **O1.** (b), that is, J3 of h42. Unchanged by this lemma.
- **O2.** J-top and J-stokes as formal statements; textbook. Marked sorries.
- **O3.** Whether alpha is C^1 on the full |r| <= 2 for the actual M; read in note 184.
