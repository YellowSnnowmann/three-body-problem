# b6-focus-r-claim-w-a1: exact child Claim W of node R, independent attempt 1

Exact child **Claim (W)** of parent **R** of [LEAF_B.md](../../LEAF_B.md): the non-circular
departure arithmetic approximant at the exclusion exponent. Assigned residuals: the approximant
at the exclusion exponent in the non-circular case, with every case. This file is an independent
attempt; it edits no existing proof.

Program: [b6-focus-r-claim-w-a1.chem.py](b6-focus-r-claim-w-a1.chem.py). It proves **18 exact
theorems with no `sorry`** and no float; run results in section 7.

**Status: stuck, with a precise blocker. `strict_closed = false`.** Claim (W) is not proved and
no counterexample to it is found. This attempt establishes the exact shape of the child and of
the blocker:

1. **The child is the route target, as the assignment says.** (W) is App at exponent
   `A = C(H,D)`, exactly the boundary `A = C` of the corrected exponent dichotomy. Proved: (W)
   contradicts the note-132 exclusion `Ex(C)`, so (W) implies the departure is excluded. It is
   not a smaller step toward node R; it *is* node R's arithmetic form (Theorem 1.1, section 2).
2. **The quantifier is corrected.** The contradiction needs **one** large integer `R`, not
   infinitely many. The r-node form "infinitely many `R`" is strictly stronger than node R
   needs; the exact minimal child is the single-`R` form. Both remain open; nothing is weakened
   (section 1.2).
3. **Every bound the notes supply is at a coarser scale than the required radius.** The exclusion
   obeys `C > 2H+5` (plane), `> 2H+6` (space), so `C > H` and `C > 1/2`. The grid gives only
   `R^-H`; a slope-one expansion gives `H+1/2`; simultaneous Dirichlet gives `H/4`. All are
   below `C`, and a concrete exact instance shows the grid bound does **not** imply the child's
   condition (section 3). All are upper bounds on the distance, while (W) needs a bound in the
   other direction at a finer scale.
4. **Degree one is generically false; large degree is undecided.** At `D=1` the count threshold
   `2H+1` is below every admissible `C > 2H+5`, and the union is summable, so (W) at `D=1` fails
   for almost every clock constant `tau` in the model. For `D` large the threshold `(D+1)H+1`
   can exceed `C`; the notes give only a lower bound on `C`, never an upper bound, so the
   comparison is open. This is why (W) is neither proved nor refuted by the count (section 4).
5. **The blocker is exact:** the clock constant `tau` is not in the limit data, and no note
   supplies a lower bound on `dist(X(R), A_{R^H})` at scale `R^-C`. The count supplies sparsity,
   never existence (section 5).

## 1. The child, stated exactly

### 1.1 Setting and the two statements

Fix masses, `E < 0`, `L`, a positive floor `d` (NOHIT), and a zero-speed **non-circular**
departure, `e_inf > 0` (record coordinates in
[b4-r-return-record-arithmetic](b4-r-return-record-arithmetic.md) section 2). Let `X(R)` be the
note-132 four-tuple at the integer radius `R`, and let

    A_N = { real algebraic four-tuples of entry degree <= D and entry height <= N }.

Write, as in the record-arithmetic leaf:

* **Ex(C):** `dist(X(R), A_{R^H}) > R^-C` for all large integer `R` (the note-132 conclusion);
* **App(A):** `dist(X(R), A_{R^H}) < R^-A` for some large integer `R`.

**Claim (W), single-`R` form (the exact minimal child).** There are integers `H, D >= 1` and an
integer `R >= R0` such that `dist(X(R), A_{R^H}) < R^{-C(H,D)}`.

**Claim (W), infinite-`R` form (the leaf's wording).** The same, with "for infinitely many
integers `R`" in place of "for some `R >= R0`".

The tradeoff leaf section 6 writes the single-`R` form ("there is an integer `R >= R0`");
[b4-x-integration-r-node](b4-x-integration-r-node.md) section 6 and the record-arithmetic leaf
section 7 write the infinite form. The two differ, and the difference matters for what is
claimed, not for what node R needs.

### 1.2 The quantifier correction

**Theorem 1.1 (proved, program).** `App(A)` and `Ex(C)` are contradictory at a common `R` when
`A >= C`; in particular at the boundary `A = C`. Hence (W) implies `not Ex(C)`.

*Proof.* `A >= C > 0` and `R > 1` give `R^-A <= R^-C`. If both `App(A)` and `Ex(C)` held, then
`dist < R^-A <= R^-C < dist`, impossible (`an_approximant_at_or_past_the_exclusion_conflicts_with_it`;
the boundary is `the_boundary_case_has_no_room`). With `A = C(H,D)` this is exactly (W) versus
`Ex(C)` (`the_child_is_an_approximant_at_the_exclusion_boundary`). ∎

**Corollary 1.2.** The infinite form implies the single-`R` form: an infinite set of good `R`
has a member beyond every bound. So the single-`R` form is the minimal exact child. The
implication is elementary logic; the program checks only the finite shape
(`one_good_radius_past_the_eventual_bound_is_all_the_child_needs`).

This is a correction of an overstatement in the leaf, not a weakening made to help a proof:
**neither form is proved here.** The infinite form is stronger than node R needs and is what
the earlier leaves assigned; the single-`R` form is what the `Ex`-contradiction consumes.

### 1.3 The exponent boundary is the whole content

The record-arithmetic leaf's Theorem A states the condition as `A > C`. That is wrong at the
boundary: the direct reading `R^-C < dist < R^-A` is nonempty iff `A < C`, so `App` and `Ex`
conflict iff `A >= C`, as corrected in r-node section 3. Claim (W) is `A = C`, the boundary
case, so under the sibling's `A > C` it would be harmless and its own conclusion would fail.
The program records both `A > C => A >= C` and the boundary
(`a_strictly_larger_exponent_would_be_a_different_and_unneeded_statement`,
`the_boundary_case_has_no_room`). This is why (W) is not a minor arithmetic lemma: it sits on
the sharp side of a strict/non-strict boundary.

## 2. What is proved around the child

**Theorem 2.1 (route target; proved or cited step by step).** Assume the note-132 exclusion
`Ex(C)` is a necessary condition for the departure (record-arithmetic J1, note 132 section 3;
r-node J2). Then (W) implies the departure is excluded: (W) is `App` at `A = C`, so by Theorem
1.1 it contradicts `Ex(C)`, hence `not Ex(C)`, hence no departure. So (W) is exactly the
arithmetic half of node R on the non-circular branch. This confirms the assignment's own
description: it is the route target, not a step toward it.

**What is not proved.** That (W) holds, for any `H, D`, for any departure; that it fails; that
the departure exists; that `tau` is generic or special. No rational start in the
parabolic-elliptic set is known in the notes (record-arithmetic section 9, its sorry
`no_exact_rational_parabolic_witness_is_known`), so there is no instance of a non-circular
departure on which to test (W).

## 3. Every known bound is coarser than the required radius

**Theorem 3.1 (chain; proved).** `C > 2H+5` (plane) and `C > 2H+6` (space) (the exponent chain
of notes 125/131/132, read through the exponent-chain leaf). Hence `C > H`, `C > 1/2`, and
`C > H+1/2 > H/4` for every `H >= 0`
(`the_chain_exponent_is_past_the_height_and_past_one_half`,
`the_exclusion_scale_is_below_the_curve_remainder`,
`the_grid_exponent_is_below_the_exclusion_exponent`).

**Theorem 3.2 (the known upper bounds fall short; proved).** At height `R^H`:

| Source | Exponent / bound | Relation to `C` |
| --- | --- | --- |
| grid (r3) and algebraic points on `Gamma` | `dist <= (B+1) R^-H` | `H < C` |
| slope-one expansion in `R^-1/2` | at best `H/d + 1/2 <= H+1/2` | `H+1/2 < C` |
| simultaneous Dirichlet (4-tuple) | `~ H/4` | `H/4 < C` |
| curve remainder `Gamma(M(R)) + O(R^-1/2)` | `O(R^-1/2)` | `1/2 < C` |

The first three are `the_grid_exponent_is_below_the_exclusion_exponent`,
`a_slope_one_expansion_stops_below_the_exclusion`,
`simultaneous_dirichlet_stops_below_the_exclusion`; the fourth is Theorem 3.1. Every entry is an
**upper bound on a distance** (the grid certainly finds a point; the expansion is close to the
curve; Dirichlet certainly finds a rational point) at a scale **larger** than `R^-C`. Claim (W)
needs the opposite: a **lower** bound on the distance (equivalently, the actual `X(R)` to
precision `R^-C`) at the finer scale.

**Theorem 3.3 (the grid bound does not imply the child; proved by an exact instance).** Take
`R = 2`, `H = 1`, `C = 5`, `B = 1`. The grid bound is `(B+1) R^-H = 1`; the exclusion radius is
`R^-C = 1/32`. A distance `1/2` is within the grid bound and strictly outside the exclusion
radius (`the_grid_bound_is_too_coarse_at_an_exact_instance`). So the inference
"`dist <= (B+1) R^-H` therefore `dist < R^-C`" is false. This is a counterexample to the only
inference the grid route offers, exactly because `H < C`.

## 4. The count: degree one generically false, large degree open

All of this is the tradeoff leaf section 5, quoted; the arithmetic is checked here.

**Theorem 4.1 (degree one; proved arithmetic, cited model theorem).** The degree-one
Borel-Cantelli threshold is `(1+1)H + 1 = 2H + 1`. Every admissible chain exponent has
`C > 2H+5`, so `2H+1 < C`, and the tail exponent is `(D+1)H - C = 2H - C < -1`
(`the_degree_one_count_threshold_is_below_every_admissible_exclusion`,
`the_degree_one_union_is_summable_at_the_exclusion`). With the count's named lemmas (roots of
integer polynomials; Borel-Cantelli on a translated curve), this says: in the model with a free
offset, (W) at `D = 1` holds for only a null set of `tau`. So (W) is **not** a consequence of
the record expansion plus the chain; it is a non-generic arithmetic condition. This does not
refute (W), which allows `D >= 2`.

**Theorem 4.2 (large degree; proved arithmetic, open comparison).** The degree-`D` threshold is
`(D+1)H+1`; its offset from the chain bound is `(D-1)H - 4`
(`the_degree_d_count_offset_is_d_minus_one_times_h_minus_four`). For `H = 2, D = 5` the
threshold is `13` and the chain bound is `9`; both `C = 10` (below the threshold, count gives
nothing) and `C = 20` (above it, count gives generic failure) are consistent with `C > 9`
(`the_notes_leave_the_large_degree_comparison_undecided`,
`the_chain_gives_a_lower_bound_only_so_the_degree_window_stays_open`). The notes give only
`C >= C(H,1) > 2H+5` for every `D`, and no upper bound, because the clock order `p` of note 125
is not effective. So whether (W) is generically true or false for large `D` is undecided.

**Consequence for "all cases".** The non-circular case splits by dimension (plane `C>2H+5`,
space `C>2H+6`) and by outer geometry (`h_inf = 0` radial, `h_inf != 0` non-radial). Theorem 3.1
gives the same conclusion in both dimensions, and record-arithmetic section 8 (read) shows both
geometries carry the same inner phase `M(R)` and hence the same (W). The circular (`e_inf = 0`)
and positive-speed (`v_inf > 0`) cases are other children (statement P, F2). So the exact
non-circular child is one statement, not a family of unrelated ones.

## 5. The precise blocker

Claim (W) asserts proximity at scale `R^-C` for the true record. Two inputs are missing, and no
note contains either.

1. **The clock constant `tau`.** `X(R) = Gamma(M(R)) + O(R^-1/2)`, `M(R) = n_inf t(R) + tau`,
   and `tau` is not determined by the limit data (note 41 section 2, quoted in the tradeoff leaf
   sections 2-3; r-node J5). The departure fixes `tau`, but no note computes it for any rational
   start. A proof of (W) would need the sequence `X(R)` itself, or the value of `tau`.
2. **A lower bound at the fine scale.** Every available dynamical estimate is an upper bound on
   `dist(X(R), A_{R^H})` at scale `R^-H` or `R^-1/2`, both **larger** than `R^-C`
   (Theorem 3.2). To prove (W) one must show the distance is *smaller* than `R^-C`, which an
   upper bound at a coarser scale cannot do (Theorem 3.3 is the exact counterexample to that
   inference). The count supplies the opposite kind of statement, sparsity, and only for almost
   every `tau` (at `D=1`, and at any `D` whose `C` is above the threshold; Theorems 4.1-4.2); it
   never proves existence at a specified `tau`.

The child therefore requires new mathematics of one of these forms:

* **(A)** an explicit non-circular departure from a rational start, with `tau`, and a proof that
  some large `R` is unusually close to a low-height algebraic tuple at scale `R^-C`; or
* **(B)** a dynamical argument that the same holds for the true `tau` without computing it,
  beating the generic count at the relevant `(H,D)`; or
* **(C)** a different exclusion at exponent `C' < H`, so that the grid or curve error at height
  `R^H` is already inside `R^-C'`; the exponent chain says the note-125/131/132 route cannot
  give this, but a different mechanism might.

None is in the notes. This is a precise blocker: not a matching of quantifiers, not a missing
constant, but a two-sided gap (unknown fine-scale distance; unknown `tau`).

## 6. Sources, and whether they were read

| Source | Status |
| --- | --- |
| `LEAF_B.md` row R and the B-row equivalence; `CONTINUE.md` | **read** |
| [b4-x-integration-r-node](b4-x-integration-r-node.md) and `.chem.py` | **read in full** (the parent node, the corrected exponent dichotomy, the route circularity, the three remaining sorries) |
| [b4-r-return-record-arithmetic](b4-r-return-record-arithmetic.md) | **read in full** (the lemma, `Ex`/`App`, Theorem A, the record-coordinate form of (W)) |
| [r2-g6-r-ch-use-of-degree-and-height-tradeoff](r2-g6-r-ch-use-of-degree-and-height-tradeoff.md) | **read in full** (record expansion, `tau`, the model count and its threshold) |
| [r2-g6-r-ch-exponent-chain](r2-g6-r-ch-exponent-chain.md) | **read** sections 1-3 and the status; used for `C > 2H+5` / `> 2H+6` and no effective upper bound |
| [r2-g6-r-ch-alpha-below-one-or-refute](r2-g6-r-ch-alpha-below-one-or-refute.md) | **read** section 5 and the status (grid sharpness, why Dirichlet is the wrong tool) |
| notes 41, 125, 131, 132, 178, 182 | **not read as files.** Used only as quoted inside the leaves above |
| any external paper (Dirichlet, Borel-Cantelli, Khinchin-Groshev, Hermite-Lindemann) | **not read.** Named only as the standard content of cited steps |

Joins made by reading, not checked by a program:

* **J1.** `Ex(C)` is a necessary condition for a crossing (note 132 section 3, through
  record-arithmetic J1; r-node J2).
* **J2.** The chain lower bounds `C > 2H+5` (plane), `> 2H+6` (space) and "no effective upper
  bound on `C`" (exponent-chain leaf sections 2 and 6).
* **J3.** The grid bound and its sharpness at exponent `H` (r3 sections 1-3, through the
  alpha-below-one leaf section 5).
* **J4.** `X(R) = Gamma(M(R)) + O(R^-1/2)`, `M(R) = n_inf t(R) + tau`, `tau` not in the limit
  data (tradeoff leaf sections 2-3; note 41 quoted).
* **J5.** The degree-`D` count threshold `(D+1)H+1` and the model Borel-Cantelli conclusion
  (tradeoff leaf section 5, given its named sorries).
* **J6.** The radial/non-radial split and that both carry the same inner phase (record-arithmetic
  section 8).

## 7. Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run ruff check        three_bodies/leaves/b6-focus-r-claim-w-a1.chem.py
uv run ruff format --check three_bodies/leaves/b6-focus-r-claim-w-a1.chem.py
uv run chemlean          three_bodies/leaves/b6-focus-r-claim-w-a1.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-r-claim-w-a1.chem.py
```

Recorded exactly:

* `ruff check`: `All checks passed!`; `ruff format --check`: already formatted.
* `chemlean`: `ok (18 theorems; resting 14 on assumptions)`, prints
  `child Claim W attempt 1: boundary and exponent arithmetic checked; every known bound is
  coarser than the exclusion; degree one generically false; large degree undecided; the child is
  an arithmetic condition on tau and is carried open, no sorry`.
* `chemlean --sorries`: same `ok (18 theorems; resting 14 on assumptions)`, no `to show:` line.
  The 14 "on assumptions" are the `given(...)` hypotheses of the conditional arithmetic, not
  gaps. No `sorry`, no float.

## 8. What this attempt establishes, and what it does not

**Established.** (1) The child's exact boundary: (W) is `App` at `A = C`, and at that boundary
it contradicts `Ex(C)`; so (W) implies the departure is excluded (Theorems 1.1, 2.1). (2) The
quantifier correction: one large `R` suffices; "infinitely many `R`" is stronger than needed
(Corollary 1.2). (3) Every bound the notes supply is coarser than `R^-C`, and the grid bound
provably does not imply the child; an exact instance refutes that inference (Theorems 3.1-3.3).
(4) At `D=1` the child is generically false in the model; for large `D` the comparison is open
because the chain gives only a lower bound on `C` (Theorems 4.1-4.2). (5) The blocker is exactly
the missing `tau` and a missing lower bound at the fine scale (section 5).

**Not established.** Claim (W) itself, in either quantifier form, for any `H, D`; its negation;
the existence of a non-circular departure from a rational start; any value of `tau`; any upper
bound on `C(H,D)`. The child is **not** proved and **not** refuted. `strict_closed = false`.

A full proof needs new mathematics: an explicit departure with its clock constant, or a
dynamical lower bound on the distance at the exclusion scale that beats the generic count, or a
different exclusion at exponent below `H`. None is supplied here, and none is hidden as a
weaker statement.
