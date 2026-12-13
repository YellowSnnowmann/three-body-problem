# r2-g6-r-ch-alpha-below-one-or-refute

Status: **refuted** (the r3 grid route cannot close node R), with a conditional and an
unconditional half.

- *Conditional half (case (b) holds).* The sibling leaf `r2-g6-r-ch-exponent-chain` is now in the
  tree. It shows that the constant from notes 125, 131, 132 satisfies `C(H) > 2H + 5` (planar) and
  `C(H) > 2H + 6` (space) for every `H > 0`. So `alpha >= 2`. Case (a) never applies, and
  r3 section 3 gives no contradiction. This rests on the sibling's two hand steps (named sorries
  there, carried here through `use`).
- *Unconditional half (the missing idea).* For the **best** constant `C*(H)`, and not only the one
  the chain gives, the condition `C*(H) < H` is **equivalent** to the conclusion node R wants: no
  visit meets the conditions at large integer `R`. So (CH) is not a step toward node R. It is node R
  restated. No proof of (H132) with `C < H` can be easier than node R itself. This needs only the
  grid of r3 sections 1 and 2, which is proved there (section 1 below).
- Part (b) is also proved in the form asked: for a general `X` in `[-B,B]^4` the best distance at
  height `R^H` is of order `R^-H`, for every degree bound (section 5).

Files: this note and `r2-g6-r-ch-alpha-below-one-or-refute.chem.py`.
`uv run chemlean` says "not finished (17 theorems; resting 4 on sorry, 13 on assumptions)", no error.
`--sorries` lists 5 sorries: 2 here, 3 in the sibling (section 8).

This version replaces an earlier one, which had no sibling to read and left `alpha` as a parameter.
The earlier sorry on the Cauchy division step is now checked by the prover.

## Joins made by reading, and sources

- J1. (H132), its constants, and the grid: `three_bodies/notes/132-b-integer-crossings.md` and
  `leaves/r3-grid-approximation.md` sections 1 to 3. r3 **read in full**. Note 132 was read by the
  earlier version of this leaf and by r3. I rely on r3's statement of (H132), checked against
  r3's own reading.
- J2. `C(H) > 2H + 5` (planar), `> 2H + 6` (space), and "no explicit upper bound, since `p` is not
  effective": `leaves/r2-g6-r-ch-exponent-chain.md` sections 2, 6 and 8. **Read in full.** Its
  proof uses two hand steps (`j_p_has_a_zero_in_the_family` and
  `j_p_is_lipschitz_with_constant_order_one_in_x`) and its hand joins H1 to H3. I did not re-derive them.
- J3. "X(R) lies in `[-B,B]^4`": r3 section 3, from the compact family of note 132. Read.
- J4. Heights are the note 123 / note 132 heights: the largest absolute coefficient of the primitive
  minimal polynomial over the integers. Read in r3 and note 132.
- J5. The Cauchy lower bound on a root (section 4) is proved by hand here. Its arithmetic is
  checked. The triangle inequality for the complex sum is a named sorry.
- J6. Cassels, *Introduction to Diophantine Approximation*: **not read**, and nothing rests on it.
  Dirichlet's theorem is not used (section 5 says why it is the wrong tool).
- J7. No float run. The one exact search (`far_point_exact_search`) is a sanity check, not a proof.

## 0. The statement, made exact

1. `C(H)` is not one number. Note 132 gives "constants `C` and `R0`". If `C` works, every larger
   `C'` also works: the hypothesis `M >= R^C'` is stronger and the conclusion `dist > R^-C'` is weaker.
   The right object is `C*(H) = inf of admissible C`. The chain gives an upper bound
   `C*(H) <= C_chain(H)`, and nothing else is known.
2. r3 section 3 needs `C < H` *strictly* (to get `R^H >= 2(B+1) R^C` for large R). So the test is
   "`C*(H) < H` for some H". The case `C* = H` is not a case of r3 at all.
3. "alpha < 1 gives a contradiction, alpha >= 1 does not" is not exact for an affine form
   `C = alpha H + beta`. The test `C < H` reads `(1 - alpha) H > beta`. So `alpha = 1, beta < 0`
   also fires. The exact split: it fires at some `H > 0` iff `alpha < 1`, or `alpha >= 1` and
   `(1 - alpha) H > beta` for some `H > 0` (for `alpha = 1` this is `beta < 0`).
   For the chain this does not matter: section 3 gives `C > 2H + 5 > H` for every `H`.

## 1. The circularity (proved, from r3 sections 1 and 2)

Write `V(C)` for the set of pairs (visit, integer `R`) that meet the conditions of (H132): spin
condition (2) of note 132, and `M >= R^C`. For a parabolic zero-speed departure with `e_inf > 0`,
`M` is infinite, so `V` does not depend on `C`. Write `A_N` for the real algebraic four-tuples of
entry degree `<= D` and entry height `<= N`.

**Grid bound (r3 sections 1 and 2).** If `X` is in `[-B,B]^4` and `N >= 2(B+1)`, then
`dist(X, A_N) <= (B+1)/N`. Proof: `Q = floor(N/(B+1)) >= N/(2(B+1)) >= 1`. Rounding gives a rational
tuple of height `<= (B + 1/2) Q <= N` at distance `<= 1/(2Q) <= (B+1)/N`. Degree 1, so allowed for all D.

**Theorem 1.** Fix `H > 0` and `C < H`. The following are equivalent.

- (i) There is `R0` such that (H132) holds with `(C, R0)`.
- (ii) There is `R2` such that no pair of `V(C)` has `R >= R2`.

Proof. (ii) to (i): take `R0 = R2`. Then (H132) has no case to check, so it holds.

(i) to (ii): let `R1` be large enough that `R1^H >= 2(B+1)` and `R1^(H-C) >= B + 1`. Put
`R2 = max(R0, R1)`. Suppose a pair of `V(C)` has `R >= R2`, with tuple `X = X(R)` in `[-B,B]^4` (J3).
The grid bound with `N = R^H` gives a tuple in `A_N` at distance `d <= (B+1) R^-H`. That is,
`d R^C R^(H-C) <= B+1`. Since `R^(H-C) >= B+1`, this gives `d R^C <= 1`, so `d <= R^-C`
(chemlean `a_visit_beyond_the_gap_breaks_h132`). But (H132) says `d > R^-C`. Contradiction.
(Directly: `d R^H <= B+1` and `d R^C > 1` give `R^(H-C) < B+1`: `grid_and_h132_together_bound_the_gap`.) QED.

**Corollary 2.** `C*(H) < H` for some `H` if and only if, for some `C < H`, the visits with
`M >= R^C` and condition (2) stop at a finite integer radius. For the zero-speed parabolic case
(`M` infinite), this is: **such departures meet condition (2) at only finitely many integer R.**
For returns with a finite peak `M`: every such return has `M^(1/C) < R2`, a bound on the peaks.

Both are exactly what node R is meant to prove. So the dichotomy of this lemma is not between a
proof and a failure. "alpha < 1" (for the true `C*`) is node R's conclusion, and r3 section 3 is
the trivial direction (i) to (ii). The grid adds nothing that the conclusion does not already say.

Remark. r3 says the same in one line ("the contradiction therefore is exactly the claim that
`C(H) < H` is possible"). Theorem 1 makes it a two-sided theorem, with the quantifiers.

## 2. Case (a), conditional on an affine form (proved)

**Theorem 3.** If `C = alpha H + beta` with `alpha < 1`, then `C < H` for every `H > 0` with
`(1 - alpha) H > beta`. Then r3 section 3 applies at that `H`. The height room
`R^H >= 2(B+1) R^C` holds once `R^(H-C) >= 2(B+1)`, that is for
`R >= (2(B+1))^(1/((1-alpha)H - beta))`. Chemlean: `affine_gap_formula`, `alpha_below_one_threshold`,
`height_room_for_the_grid_point`, and the example `alpha = 3/4`, `beta = 20`, threshold 80
(`affine_gap_exact_example`). The order of constants is: `eta` from the limiting binary, then `H`,
then `C` and `R0`. No circularity in the constants.

By Theorem 1 the hypothesis of Theorem 3, for the true `C*`, already says that the visits stop.
So Theorem 3 is correct and empty: it can be used only by someone who has proved node R some other
way.

## 3. Case (b) holds for the chain (conditional on the sibling)

From J2: `C_chain(H) > p(H) + 3 >= 2H + 5` (planar) and `> 2H + 6` (space), for every `H > 0`. So:

- `C_chain(H) > H` for every `H` (`the_chain_constant_exceeds_h`). (CH) fails for the chain.
- No affine form `C = alpha H + beta` with `alpha < 1` fits it. At any `H > 0` with
  `(2 - alpha) H > beta - 5`, such a form gives `C < 2H + 5`, against the sibling
  (`no_affine_form_below_slope_one_fits_the_chain`). The sibling shows more: `alpha >= 2`.
- The value of `beta`, and any upper bound on `C_chain`, cannot be read from the notes. The order
  `p` of note 125 is not effective (sibling section 6). This does not matter here: a lower bound
  is enough to kill case (a).

Both theorems call `exponent_chain_summary` of the sibling, so they rest on its three sorries.

## 4. The Cauchy bound on a small root (proved by hand, arithmetic checked)

**Lemma 4.** Let `P = sum a_j X^j` have integer coefficients with `|a_j| <= N`, `P != 0`, and let
`alpha != 0` be a complex root. Then `|alpha| >= 1/(N+1)`.

Proof. If `|alpha| >= 1` there is nothing to show. Let `t = |alpha| < 1`. Let `k` be least with
`a_k != 0`, so `|a_k| >= 1`. Since `alpha != 0`, `P(alpha)/alpha^k = 0` gives
`a_k = - sum_{j>k} a_j alpha^(j-k)`. By the triangle inequality and the geometric sum,
`|a_k| <= N (t + t^2 + ...) = N t/(1-t)` (sorry `geometric_sum_bound_over_the_complex_numbers`).
So `|a_k| (1 - t) <= N t`. With `a0 = |a_k| >= 1`, `M = N >= 0`, `t > 0` the prover shows
`t (1 + N) >= 1` (`cauchy_root_bound_from_the_geometric_sum`; steps `cauchy_step_one`,
`cauchy_step_two`). QED.

A nonzero algebraic number of height `<= N` is a root of its primitive minimal polynomial, which is of
this kind. So it has absolute value `>= 1/(N+1)`.

## 5. Part (b): the grid is sharp at exponent H, for every degree (proved)

Let `rho_N(B, D) = sup over X in [-B,B]^4 of dist(X, A_N)` (max norm).

**Theorem 5.** For `N >= 2(B+1)` and every `D >= 1`:

    1/(2(N+1))  <=  rho_N(B, D)  <=  (B+1)/N.

Lower bound. Let `x0 = 1/(2(N+1))` and `X = (x0, 0, 0, 0)`, inside the box. For any tuple in
`A_N`, the distance is at least `|a1 - x0|`. If `a1 = 0`, this is `x0`. Otherwise Lemma 4 gives
`|a1| >= 1/(N+1) = 2 x0`, so `|a1 - x0| >= x0` (`far_point_distance`). No degree bound was used.
Upper bound: the grid bound of section 1. (`sandwich_is_consistent` checks the two sides agree.)

**Corollary 6 (the impossibility asked in (b)).** The best exponent for a general `X` in
`[-B,B]^4` at height `R^H` is exactly `H`: the distance is between `R^-H/(2 + 2R^-H)` and
`(B+1) R^-H`. If `C > H`, then for all large `R` (`R^C >= 4 R^H`, `R^H >= 1`) the point
`(x0, 0, 0, 0)` with `N = floor(R^H)` is at distance `>= 1/(2(N+1)) >= R^-C` from every tuple in
`A_N`, of any degree (`far_point_survives_when_C_exceeds_H`). So no argument that uses about
`X(R)` only that it lies in the box can produce a tuple within `R^-C`, and so cannot contradict
(H132). This holds for every `H`, since `C_chain(H) > H` always (section 3).

Why Dirichlet is the wrong tool. Simultaneous Dirichlet gives `|x - p/q| < 1/(q Q^(1/4))` with
`q <= Q`. The height of `p/q` is about `B q`, and the bound is good only when `q` is large. In the
worst case `q` is small, and the bound is no better than the grid. Section 5 shows the grid is
already sharp up to a constant. A "typical X" improvement would need to know that `X(R)` is typical,
which is a fact about the orbit and not about the box.

## 6. What node R needs (open, none tried)

Theorem 1 says: any route through (H132) and the grid must first prove that the visits stop.
Corollary 6 says: no box-only Diophantine argument helps. So node R needs facts about the orbit itself.

1. A direct argument that the departure meets condition (2) at only finitely many integer R.
   This is the conclusion, and it must use the dynamics (for example the asymptotics of
   `r1-parabolic-asymptotics`, or a monotone quantity as for M1).
2. If note 132 is kept: show that `X(R)` lies on an algebraic set `W` of the visits, of dimension
   below 4, defined over a fixed field. Then the right comparison is the distance from `X(R)` to the
   points of `W` of small height, not to all of `A_N`. Theorem 5 does not apply to `W`, and the
   counting may differ. Precise open statement: *there are `H`, `c < H` such that every point of
   `W` near the family is within `R^-c'` (some `c' > C_chain(H)`) of a point of `W` of height
   `<= R^H`.* Whether this can hold is not known. By Theorem 1 it would again imply that the visits stop.
3. An effective note 125, which would give an upper bound on `C_chain`. By section 3 this cannot
   bring `C_chain` below `H`. It would only measure the gap.

## 7. What is shown, and what is not

Shown, with every step checked or written out:

- Theorem 1 and Corollary 2: (CH) for the best constant is equivalent to "the visits stop". This
  uses only the r3 grid (proved there) and J3.
- Theorem 3 (case (a) for an affine form), Lemma 4 (one sorry: the triangle inequality for a
  complex series), Theorem 5 and Corollary 6 (part (b), every degree).

Shown, resting on the sibling: `C_chain(H) > 2H + 5 > H` for all `H`, so `alpha >= 2` and case (b)
holds for the chain.

Not shown: the value of `C*(H)` (by Theorem 1 that is node R itself), any upper bound on
`C_chain(H)` (note 125 is not effective), and any route for node R.

## 8. The sorries (`uv run chemlean --sorries`)

Here:

- `geometric_sum_bound_over_the_complex_numbers`: the triangle inequality and geometric series for
  `|sum_{j>k} a_j alpha^(j-k)|` (Lemma 4). Standard. Shown in words in section 4.
- `chain_constant_is_all_that_is_known_of_c`: not a proof step. It records that `C*(H)` is not
  decided, and that by Theorem 1 deciding it is node R.

Carried from the sibling through `exponent_chain_summary` (they make `the_chain_constant_exceeds_h`
and `no_affine_form_below_slope_one_fits_the_chain` rest on sorry):

- `j_p_has_a_zero_in_the_family` (intermediate value step).
- `j_p_is_lipschitz_with_constant_order_one_in_x`.
- `clock_order_is_not_effective_in_note_125` (a record that something is missing).

## 9. Corrected statement

**Ill-posed as asked:** "given the explicit `C(H) = alpha H + beta`". No explicit form exists. The
chain gives a lower bound only, and `C` is defined up to enlargement.

**Corrected, and decided:**

- (b) holds for the chain of notes 125, 131, 132: `C_chain(H) > 2H + 5 > H` for all `H > 0`
  (conditional on the sibling's two hand steps). r3 section 3 gives no contradiction for any `H`.
- For the best constant: `C*(H) < H` for some `H` **iff** the visits stop at a finite integer
  radius (Theorem 1, unconditional given r3). So no form of (CH) is a reduction of node R.
- The grid is sharp: the worst-case distance at height `N` lies in `[1/(2(N+1)), (B+1)/N]` for
  every degree bound (Theorem 5). The failure of (CH) for the chain is therefore a theorem, and
  node R needs a route that uses the orbit and not only the box.

## Checks run

- `uv run chemlean three_bodies/leaves/r2-g6-r-ch-alpha-below-one-or-refute.chem.py`: "not finished
  (17 theorems; resting 4 on sorry, 13 on assumptions)". No error.
- `--sorries` on the same file: the 5 sorries of section 8.
- No float run. No full test suite or ruff, by instruction.
