# r4-exponent-comparison. Can the first-leg exclusion have C(H) < H?

Serves node R of `LEAF_B.md` (round 1, set aside). Kind: new math.
Files: this note and `r4-exponent-comparison.chem.py`
(`uv run chemlean` says "not finished, 13 theorems, 4 resting on sorry"; the four sorries are
named in section 6).

## Status

**Refuted as posed, reduced for the rest.** Two findings.

1. **"C(H) < H" is not a quantitative lemma that feeds node R. It is node R.** For a visit
   or departure whose four numbers X(R) lie in a bounded box, the exclusion "X(R) is farther
   than R^-C from every algebraic tuple of height at most R^H" is false at every point when
   C < H (section 2, proved). So a theorem of the form of note 132 with C < H is equivalent
   to "no such visit exists". It cannot be an input used to derive that.
2. **No first-leg margin can have exponent below H.** Any Lipschitz test that vanishes
   somewhere in the family has margin at most `c R^-H` at some admissible tuple of height
   `R^H` (section 3, proved given a zero and a Lipschitz bound). The parabolic threshold is
   such a zero. Hence the margin exponent kappa(H) is at least H, and with the
   clock chain `C(H) > 2H + 5` (leaf r2-g6-r-ch-exponent-chain). A smaller eccentricity,
   `R^(-1/2-delta)` of note 182, makes it worse, not better (section 4, hand scaling).

So "kappa independent of H" and "kappa(H) < H" are both false for tests of this kind.
What would replace them is in section 5.

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| note 132, all | read (sections 1 to 4) |
| note 180, all | read |
| note 182, all | read |
| note 122, sections 1 and the lead | read. Only the statement that the leading term of J_p is `s^2 (A/m)(z^2/2 - K)` is used, and I take that from the r2-g6 leaf which quotes it as (2). I did not re-derive it. |
| note 131, section 1 | read |
| note 123, 124, 125, 126, 128, 177, 179, 181 | **not read** here. Only as quoted inside 132, 180, 182 and the leaves. |
| leaf r3-grid-approximation | read (sections 1 to 3 and the remark on (CH)) |
| leaf r2-g6-r-ch-exponent-chain | read (sections 1 to 8). Section 2 there is the base of my section 3. |
| leaf r2-g6-r-ch-alpha-below-one-or-refute | read (head: the ill-posedness of C(H)) |
| Dirichlet and Khinchin-Groshev theorems | **quoted from memory, not read.** Used only in the remark in section 5. Nothing rests on them. |

Joins by reading, not checked by any program:

* J1. The hypotheses and conclusion of note 132 are as written there. Note 132 is a
  proposed hand proof. Nothing here says it is right or wrong.
* J2. The test J_p, its comparison with `error_p`, and `C > p + 3` (planar) or `C > p + 4`
  (space) are note 132 section 3 and note 122 as quoted in the r2-g6 leaf.
* J3. In section 3 I take from the r2-g6 leaf the two steps "J_p has a zero in the
  family" and "J_p is Lipschitz in the four numbers". Both are named sorries here (and there).
* J4. Section 4 assumes the leading coefficient scales with the eccentricity. This is
  mine, by hand, and a named sorry.
* J5. No float run is used.

## 0. What is ill-posed in the statement

* "C(H) < H for some admissible H" mixes two things. Note 132 says "there are constants
  C, R0". If C works, every larger C works. The right object is the infimum C*(H) of
  admissible C (same remark as leaf r2-g6-r-ch-alpha-below-one-or-refute).
* "Equivalently the margin is at least R^-kappa" is **not** equivalent to the exclusion.
  The exclusion is about distance of X(R) to algebraic data. The margin is a value of the
  clock test J_p at algebraic data. They are linked through the chain of note 132, with
  `C = p + 4` at the least, where p is the order for which the margin beats the error.
  The task text treats "kappa" as if it were C. The correct link is `C(H) >= p(H) + 4`.
* "Drift/endpoint margin in the first-leg test" is read here as the quantity
  `|J_p(X')|` of note 132 section 3, for X' the reconstruction of an algebraic tuple.

## 1. Setup

Fix masses, E, L, floor, degree bound D, and height exponent H. Let K be the compact set
of four-tuples X = (q.e, q.Je, u.e, u.Je) allowed by note 132 (spin slack, floor,
eccentricity at least eta). Let B bound the entries. Say the exclusion
`Ex(C, H, R)` holds for the data X(R) if the distance in max norm from X(R) to every
real algebraic four-tuple of entry degree at most D and entry height at most R^H is
greater than R^-C.

## 2. Theorem A (proved). If C < H then Ex(C, H, R) fails at every X in the box

**Claim.** Let B >= 0 and C < H. Put E = R^(H-C). If R >= (2(B+1))^(1/(H-C)) and
R^C >= 2, then for every X in [-B,B]^4 there is a rational four-tuple (degree 1, so
at most D) of height at most R^H at max-norm distance less than R^-C from X.

**Proof.** Let Q = ceil(R^C). Take p_i the integer nearest to Q X_i, so the error is at
most 1/(2Q) < R^-C. Its height is at most (B + 1/2) Q <= (B + 1/2)(R^C + 1) <= (2B+1) R^C
(R^C >= 1) <= 2(B+1) R^C <= R^C E = R^H. This is leaf r3 sections 1 and 2. In the
program: `grid_point_is_closer_than_the_excluded_radius`,
`grid_point_height_fits_under_r_to_h`, `room_for_the_grid_height_when_c_below_h`. The step
"nearest integer within 1/2" is the definition of the floor and is not repeated.
(I wrote the program with T = R^C and Q = T. The ceiling only adds one to a height
that has room, as in r3.) QED.

**Corollary (the equivalence).** Let `T(C,H)` be the theorem schema: "on every visit or
zero-speed departure with R >= R0, M >= R^C and (2), Ex(C,H,R) holds". For C < H:

* If `T(C,H)` holds, then no such visit or departure exists for any large integer R.
  (By Theorem A, Ex fails at the true X(R); so the premises cannot hold.)
* If no such visit exists, `T(C,H)` is vacuous and true.

So for C < H, `T(C,H)` is *the same statement* as the nonexistence of the last outward
leg with e_inf > 0 (and of long returning visits with (2)). This is exactly what node R
tries to prove. Hence "show C(H) < H" is not a smaller step toward node R. It is node R
restated. Conversely, if one had a proof of node R by other means, `T(C,H)` would follow
for all C. The two-way equivalence is the content of leaf r3 section 3, now stated as an
"if and only if" on the premises. The proved part uses no property of the orbit.

**What this says about "an effective separation of powers lower bound".** Such a bound
cannot be a statement over the whole compact set K. At C < H it is false there. It must
use that X(R) comes from an orbit that stays near the threshold (zero set of J_p). But
every proof of note 132 type does exactly the opposite for the algebraic side: (A) of the
r2-g6 leaf is a bound for all algebraic X' in the family. That is why it cannot reach
C < H, as section 3 shows.

## 3. Theorem B (proved given two named steps). Margin exponent at least H

Let f be a real function on the family K (take f = J_p, the order-p clock test at
the reconstruction of X; the same works for any other test). Assume:

* (Z) f has a zero X0 in K at every large integer R, and the rounded tuple X' stays in the
  admissible family K (true if X0 is interior to K; if X0 is on the boundary of K this is a
  further hidden assumption, unchecked here).
* (Lip) `|f(X') - f(X0)| <= L |X' - X0|` for X', X0 in K, with L independent of R.

**Claim.** For every H > 0 and large R there is an algebraic tuple X' of degree 1 and
height at most R^H with `|f(X')| <= L c R^-H`, where c = 2(B+1) is the constant of the
grid step: `|X' - X0| <= 1/(2Q)` with `Q = floor(R^H/(B+1))`.

**Proof.** Round X0 to multiples of 1/Q as in section 2. The height is at most
(B+1/2) Q <= R^H, and `|X' - X0| <= 1/(2Q) <= (B+1) R^-H` for R^H >= 2(B+1). Then (Lip)
gives the claim (program: `margin_at_the_grid_point_is_order_r_to_minus_h`). QED.

Consequences.

1. A first-leg test that is Lipschitz and has a zero in the family has margin exponent
   kappa(H) >= H. "Independent of H" and "kappa(H) < H" are false for it.
2. For J_p the zero (Z) is physical: the leading term is `s^2 (A/m)(z^2/2 - K)`, the sign of
   `z^2/2 - K` (the parabolic threshold). A departure at zero speed sits at that zero.
   So no change of test (by a nonvanishing replacement) is available inside the same
   mechanism: a margin that is bounded below on K would need the test to have no zero there.
3. Comparison with the error. Node 132 needs `margin > 2 error_p >= 2 c0 R^-((p-2)/2)`.
   Combined with Theorem B this needs `(p-2)/2 >= H`, so `p >= 2H + 2`. With
   `C > p + 3` (planar) we get `C > 2H + 5`, and `C - H > H + 5 > 0`. This is the same
   result as leaf r2-g6-r-ch-exponent-chain, proved there by the same grid argument. What
   is new here is that it does not depend on the details of J_p: any Lipschitz test with a
   zero has the same obstruction (the Lipschitz constant and the zero are all that is used).
   Program: `a_positive_gap_fails_at_a_large_radius`, `clock_order_with_fixed_eccentricity`.

## 4. The eccentricity R^(-1/2-delta) (note 182) does not help

Note 182 lowers the eccentricity hypothesis from a constant eta to `R^(-1/2-delta)` for some
fixed delta > 0, with delta < 1/2 allowed, but it keeps the same exclusion shape
(distance greater than a power of R from algebraic data of bounded degree and polynomial
height). It does not change the grid argument of section 2: Theorem A holds for any
eccentricity. So C < H is equally impossible as a family-wide exclusion.

For the margin: if the leading coefficient `A/m` of J_p is of size `R^(-1/2-delta)`, then
by the form `s^2 (A/m)(z^2/2 - K)` the Lipschitz constant in X scales by the same factor
(hand scaling, J4, a named sorry). The margin at the grid point is then of order
`R^(-H-1/2-delta)` and the comparison with `error_p ~ R^-((p-2)/2)` needs
`p >= 2H + 3 + 2 delta` (program `clock_order_with_small_eccentricity`), so
`C > 2H + 6 + 2 delta` (program `exponent_c_exceeds_h_by_more_than_h_small_eccentricity`).
Smaller eccentricity raises the needed order. This is a scaling of the quoted leading
term. Note 182 states its test as `H >= s^(1+gamma)` and not as J_p, so the transfer is a
join by reading and I make no claim that it is sharp.

## 5. What replaces it

The three possible escapes, none of them an extraction from the notes.

(a) **X(R) itself is algebraic of bounded degree and height at most R^H.** Then the distance
is 0, and Ex fails at any C. This is the first-launch case of notes 180 and 182. It is exactly
the missing "height hypothesis at later crossings" of LEAF_B node R. No C(H) is involved.
It needs a proof that records of a rational start have polynomial height. They do not in
general: the true X(R) is a value of a flow and is not algebraic by any known argument.

(b) **Approximants of better ratio.** Ex at the chain's value `C(H) > 2H + 5` is contradicted
only if X(R) has algebraic approximants of height R^H and error better than R^(-2H-5),
approximation exponent ratio more than 2. The grid gives ratio 1. Dirichlet gives
ratio 5/4 for four numbers (error N^-(5/4) at height N). Almost every X is not better than
5/4 + epsilon (Khinchin-Groshev, quoted, not read; the program names it as a sorry).
So node R at later crossings would need X(R) to be Liouville-like at ratio above 2.
**Caveat added in review (hand, not checked).** The 5/4 and Khinchin-Groshev figures are for
four *rationals with one common denominator* (degree 1, one height). Section 1 allows entries
of degree up to D with *entrywise* height. Then each entry may use its own denominator, and
for D >= 2 a count of integer polynomials of height N (about N^(D+1) of them, roots spaced
about N^-(D+1) apart) suggests a uniform ratio of order D+1 for every X, not 5/4. If that
holds, then for D >= 2 and large H, `(D+1)H > 2H + 6` and (AP) holds for every X with no
dynamics at all, so notes 132/180/182 with the chain's `C > 2H + 5` could not exclude
anything, and the "Liouville-like" remark above applies only to D = 1 with one common
denominator. I did not prove this count (the roots may cluster) and did not read the
sources. So the remark is only a reading for D = 1. Theorems A and B are unaffected: they
use degree 1 only, as an upper bound on what an exclusion can claim. The
sequence has no known reason to be. Nothing in the notes says it is. This is a precise
open statement: **(AP) for the true records X(R) of a zero-speed departure there are
`H` and algebraic four-tuples of degree at most D and height at most R^H within
R^(-2H-6) of X(R), for infinitely many integer R.** (AP) would make notes 132/180/182
exclude the departure, and nothing else in this lemma would be needed. I do not claim
(AP) holds or fails. The grid cannot supply it (Theorem A and section 3 give ratio 1).
The dynamics would need to: for example if X(R) were explicitly the value at R of an
algebraic function of low height. The limit data (e_inf, s_inf, h_inf, A_inf) are
algebraic functions of the start only in the case of a first launch.

(c) **Replace the exclusion test.** The mechanism that avoids the grid is a test not of the
form "distance to all algebraic tuples" but using the orbit's own structure, for example
that the integer-radius records at different R are related by the flow. No such test
is in the notes. I flag it only as the shape of what could replace the descent and make
no claim about it.

Also the effectiveness issue stays as the r2-g6 leaf says: the clock order p of note 125
is not effective, so even the affine form `C <= alpha H + beta` cannot be read from the
notes. Theorem B gives the lower bound `C(H) > 2H + 5` only.

## 6. What is shown and what is not

Shown by hand and in the program (all arithmetic steps):

* grid point is within `R^-C` and has height at most `R^H` when C < H and R large
  (Theorem A);
* the equivalence corollary: `T(C,H)` for C < H is equivalent to nonexistence of the
  premises;
* the margin bound `L c R^-H` for any Lipschitz test with a zero (Theorem B, given
  the two sorries below);
* the exponent bookkeeping `p >= 2H + 2`, `C > 2H + 5` and the small-eccentricity variant.

Named sorries (`uv run chemlean --sorries`, four):

* `j_p_has_a_zero_in_the_family`: IVT in the family (hand, r2-g6 section 2 (a)).
* `j_p_is_lipschitz_in_the_four_numbers`: the Lipschitz bound (hand, r2-g6 section 2 (c)).
* `leading_coefficient_scales_with_the_eccentricity`: section 4, J4.
* `dirichlet_and_khinchin_groshev_quoted`: section 5 remark, quoted, not read.

Not shown, and not claimed:

* that note 132, 180 or 182 is true;
* that (AP) holds or fails;
* any upper bound on C(H).

## 7. The corrected statement

**Refuted:** "there are admissible H, delta < 1/2 with `C(H) < H`, or a first-leg margin
exponent kappa(H) < H, for the notes 180/182 family at later crossings." The first form is
equivalent to node R itself (Theorem A and corollary). The second is false for any
Lipschitz test with a zero in the family (Theorem B), and for the clock chain it is
`C(H) > 2H + 5` (and `2H + 6 + 2 delta` with the eccentricity R^(-1/2-delta), by the
hand scaling).

**Open and precise (replaces it):** (AP) of section 5(b), or a height bound on records
(section 5(a)), or a test of a different shape (5(c)).

## Checks run

* `uv run chemlean three_bodies/leaves/r4-exponent-comparison.chem.py`: "not finished
  (13 theorems, resting 4 on sorry, 7 on assumptions)". No error.
* `--sorries` lists the four named above.
* No float run, no full test suite, no ruff, by instruction.
