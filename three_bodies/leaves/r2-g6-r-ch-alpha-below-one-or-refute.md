# r2-g6-r-ch-alpha-below-one-or-refute

Status: **reduced.** The task premise is missing, so the dichotomy on `alpha` cannot be decided
here. What is proved is the dichotomy itself, both halves, as theorems about a parameter.
Part (b) is proved in a stronger form than asked: it holds for every degree bound D.

Files: this note and `r2-g6-r-ch-alpha-below-one-or-refute.chem.py`
(`uv run chemlean --sorries` lists 3 named sorries: one division step, the missing affine form,
and the complex Cauchy bound, which is proved by hand in section 3).

## Joins made by reading, and sources

- J1. Hypothesis (H132) and the form of its constants. Source: `notes/132-b-integer-crossings.md`
  and `leaves/r3-grid-approximation.md` section 3. **Read in full.**
- J2. **The input is not in the tree.** The task says "given the explicit `C(H) = alpha H + beta`
  from `r2-g6-r-ch-exponent-chain`". No such file exists in this worktree, on any branch, or in
  `README.md`. So `alpha` and `beta` are parameters here. Nothing below decides their value.
- J3. Note 125 (read, sections 1 to 4) says the order `p` of the descent is not effective
  ("No effective p or R0 is obtained by the descent"), and the descent runs on Noether
  normalization and a dimension count. Note 132 sets `C > p + 3`. So as the notes stand, `C(H)`
  is defined through a non-effective `p(H)`, and an affine formula for it is not available from
  the notes. This is a reading of mine, not checked by a program.
- J4. The Cauchy lower bound on a root (section 3) is proved by hand here. No source needed.
- J5. Cassels, *Introduction to Diophantine Approximation*: **not read**, not needed. The Dirichlet
  remark is replaced by a direct two-sided bound (section 4).
- J6. The heights are the note 123 / note 132 heights (largest absolute coefficient of the
  primitive minimal polynomial). Read in note 132.

## 0. What is ill-posed in the statement, and the corrected one

1. `C(H)` is not a function. Note 132 says "there are constants `C > 1` and `R0`". If `C` works,
   so does every larger `C'`: the hypothesis `M >= R^C'` gets stronger and the conclusion
   `dist > R^-C'` gets weaker. So the right object is `C*(H) = inf { admissible C }`.
   It is nondecreasing in `H` (a larger `H` forbids more tuples).
2. "alpha < 1 gives a contradiction, alpha >= 1 does not" is not exact. `C* < H` is the test,
   and for an affine `C* = alpha H + beta` it reads `(1 - alpha) H > beta` for some `H` with
   `C* > 1`. So `alpha = 1` with `beta < 0` also gives a contradiction, and `alpha > 1` with
   `beta < 0` does for small `H` (in note 132 `C > p + 3 >= 8` rules the small `H` out, since
   `H > C` is needed). The clean cases:
   - `alpha < 1`: contradiction for every `H > beta/(1 - alpha)` (and `H > 0`).
   - `alpha >= 1` and `beta >= 0`: `C* >= H` for every `H`, no contradiction.
   - `alpha = 1`, `beta < 0`: `C* = H + beta < H` for every `H`: contradiction.
3. The boundary `C = H` is decided by constants. Section 4 shows the true worst case distance at
   height `N` lies between `1/(2(N+1))` and `(B+1)/N`. Neither side decides `R^-H`.
4. Statement (b) as asked ("the best exponent for a general X is exactly H") is true, but only
   because the sandwich of section 4 is proved for algebraic numbers of every degree. A Dirichlet
   argument on denominators `q <= N` gives `|x - p/q| < 1/(q N^(1/4))` and this is *not* better
   in the worst case, because `q` may be small. (Dirichlet is the wrong tool and is not used.)

## 1. The criterion (proved, given (H132) as a parameter)

Hypothesis (H132) as in r3 section 3: for the pair `(H, D)` there are `C` and `R0` such that
the four-tuple `X(R)` is at distance `> R^-C` from every real algebraic four-tuple of entry
degrees `<= D` and heights `<= R^H`, on every visit with `R >= R0`, `M >= R^C` and condition (2).

**Theorem 1.** If `C < H` then (H132) is contradicted by every visit with the conditions and `R`
a large integer. In particular for a zero-speed departure with `e_inf > 0` (so `M = infinity`).

Proof. This is r3 section 3, which is proved there. The point to check is the requirement
`R^H >= 2(B+1) R^C`. Put `E = R^(H-C) > 1` growing with `R`. For `R >= (2(B+1))^(1/(H-C))` we get
`E >= 2(B+1)` and `R^H = R^C E >= 2(B+1) R^C`. (Chemlean: `height_room_for_the_grid_point`.)
The grid point `p/Q`, `Q = ceil(R^C)`, has height `<= (B + 1/2)(R^C + 1) <= R^H` and distance
`<= 1/(2Q) < R^-C`. QED.

## 2. Case (a): the affine form with alpha < 1 (proved as a conditional)

**Theorem 2.** Let `C*(H) = alpha H + beta` (a parameter) with `alpha < 1`. For `H > 0` with
`(1 - alpha) H > beta` we have `C* < H`. So Theorem 1 applies at that `H`, with
`H - C* = (1 - alpha) H - beta > 0`, and the contradiction holds for every parabolic zero-speed
departure with `e_inf > 0`. The threshold is `H > beta/(1 - alpha)` when `beta > 0`, and every
`H > 0` when `beta <= 0` (then also `C* > 1` must be checked, and holds for large `H`).
Chemlean: `affine_gap_formula`, `alpha_below_one_threshold`, `affine_gap_exact_example`
(`alpha = 3/4`, `beta = 20`: threshold 80, `H = 81` gives `C = 80.75`), `affine_alpha_one_cases`.

Two requirements need the hypotheses of note 132 to hold *at this H*. The constants `C`, `R0`
depend on `eta`, `H`, `D`. Fix `eta` from the limiting binary first, then `H`, then take `C`,
`R0`. No circularity: `eta` does not depend on `H`.

**What this does not show.** That `alpha < 1`. Section 5.

## 3. A bound on algebraic numbers near zero (proved by hand)

**Lemma 3 (Cauchy).** Let `P = sum a_j X^j` have integer coefficients, `|a_j| <= N`, `P != 0`,
and `alpha != 0` a complex root. Then `|alpha| >= 1/(N+1)`.

Proof. Let `k` be least with `a_k != 0`, so `|a_k| >= 1`. Divide by `X^k`:
`a_k = - sum_{j>k} a_j alpha^(j-k)`. If `|alpha| >= 1` the claim is trivial. Otherwise with
`t = |alpha| < 1` we get `|a_k| <= N (t + t^2 + ...) = N t/(1 - t)`, so `|a_k| (1 - t) <= N t`
and `t (|a_k| + N) >= |a_k|`. Since `|a_k| >= 1` we have `|a_k|(1+N) >= |a_k| + N`, hence
`t >= |a_k|/(|a_k| + N) >= 1/(1+N)`. QED.
(Chemlean checks the three algebra steps: `cauchy_lower_root_bound_step_one` to `_three`. The
final division by the positive number `a_k + N` and the complex sum are the named sorries.)

An algebraic number of height `<= N` (primitive minimal polynomial, so `P != 0`) is a root of a
polynomial of this type. So a nonzero one has absolute value `>= 1/(N+1)`.

## 4. Case (b): the Dirichlet-grid argument is sharp at exponent H (proved)

Let `rho_N(B, D)` be the supremum, over `X` in `[-B,B]^4`, of the max-norm distance from `X` to
the set of real algebraic four-tuples with entry degrees `<= D` and entry heights `<= N`.

**Theorem 4.** For integers `N >= 2(B+1)` and every `D >= 1`

    1/(2(N+1))  <=  rho_N(B, D)  <=  (B+1)/N.

Lower bound. Take `x0 = 1/(2(N+1))` and `X = (x0, 0, 0, 0)` (inside the box). For a tuple
`(a1, ..., a4)` the distance is at least `|a1 - x0|`. If `a1 = 0` this is `x0`. Otherwise by
Lemma 3 `|a1| >= 1/(N+1) = 2 x0`, so `|a1 - x0| >= x0`. (Chemlean: `far_point_distance`,
and `far_point_exact_search`, an exact check over all fractions of height `<= 12`.) No degree
bound was used, so the bound holds for all `D`.

Upper bound. This is r3 section 1 and 2 with `Q = floor(N/(B+1)) >= N/(2(B+1))`. Then the
grid point has height `<= (B + 1/2) Q <= N` and distance `<= 1/(2Q) <= (B+1)/N`. It has degree 1
so it is allowed for every `D >= 1`.

**Corollary 5 (impossibility, the honest part (b)).** Take `N = floor(R^H)`. If `C > H` then
for all large `R` the point `X_N = (x0, 0, 0, 0)` of Theorem 4 has distance
`>= 1/(2(R^H + 1)) > R^-C` from every algebraic tuple of any degree and height `<= R^H`
(for `R^C >= 4 R^H`, and `R^H >= 1`; chemlean `far_point_survives_when_C_exceeds_H`).
So *no argument that uses about `X(R)` only that it lies in `[-B,B]^4`* can produce a tuple
within `R^-C`. The grid is optimal, and no better "typical-X" claim can be used either unless
`X(R)` is shown to be typical, which is a statement about the orbit.

At `C = H` the sandwich leaves a constant factor, from `1/(2(N+1))` to `(B+1)/N`, to settle.
That is the only place a constant decides, and it is not decided here.

So the dichotomy is a theorem: **the grid route closes node R iff `C*(H) < H` for some `H`
(or `C* = H` and the constants favour it). If `C*(H) > H` for all `H` the route is dead
for any degree bound.** Note 132 as it is does not say which.

## 5. What can be said about alpha (not decided)

- `C* >= p + 3` and `p` comes from a non-effective descent (J3), so there is no formula in the
  notes. A reading of notes 123 and 125: the height exponent `A` in "`R^A` denominators" is
  linear in `H`, so the constant of (4) in note 125 is `C0 >= a H` for an `a >= 1` (a
  coordinate is a square-root/product expression of inputs of height `R^H`). Whether the
  descent then needs `p >= C0 l(p)`-type growth with slope above or below 1 is exactly what the
  missing sibling lemma had to compute. Note 125 degrees satisfy `l(p) = O(p)` (degree `l + C1 j`
  at step `j`), so a slope below 1 would need a degree bound `l(p) < p / C0`, which is not
  what linear degree growth with `C1 >= 1` gives. This is a heuristic warning for `alpha`,
  not a proof that `alpha >= 1`.
- Only an effective version of note 125 can fix `alpha`. That is the named join, here as the
  sorry `affine_form_of_C_is_supplied`.

## 6. What node R needs if C*(H) > H

Corollary 5 kills any proof that takes only `X(R)` in a box and a Diophantine approximation of
it. Other routes (all open, none tried here):

1. Use more than `X in [-B,B]^4`: the tuple `X(R)` satisfies equations (energy, momentum, the
   expansion (3) of note 132). A grid on the *variety* of the visit, not on the box, has fewer
   effective coordinates and a smaller height cost.
2. Replace "distance to algebraic tuples" by "distance to the algebraic set of exact records":
   use the rigid structure from `r1-parabolic-asymptotics` for the departure orbit.
3. Make note 132 itself effective in `H`, giving `alpha < 1`, via an effective descent.
4. A different invariant (a valuation or monotone quantity), as for M1.

## What is shown, and what is not

Shown: Theorem 1 (criterion), Theorem 2 (affine case, conditional on the parameter), Lemma 3,
Theorem 4 (two-sided worst-case approximation, every `D`), Corollary 5.
Not shown: the value of `alpha` (the input lemma is missing and note 125 is not effective),
the case `C = H`, and anything about the actual orbit `X(R)`.

Named joins and sorries: the division step, `affine_form_of_C_is_supplied`, and the complex
Cauchy sum (in the file, `cauchy_root_bound_over_the_complex_numbers`). (H132) itself is
conditional on first-leg results (note 132).

## Status

`reduced`. The dichotomy is proved in the corrected form: the grid route closes node R if and
only if some `H` has `C*(H) < H`, and is impossible when `C*(H) > H`. Deciding `alpha` needs the
sibling lemma, which was not in the tree, or an effective version of note 125.
