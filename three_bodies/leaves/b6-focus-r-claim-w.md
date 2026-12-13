# b6-focus-r-claim-w: Claim W of node R -- verdict, strongest route, blockers

Serves the exact child **Claim W** of node **R** of [LEAF_B.md](../../LEAF_B.md) (group
x-integration, residual **r46**): *the non-circular departure arithmetic approximant at the
exclusion exponent.* The residual warns that this is "essentially the route target, not a minor
arithmetic lemma; prove the exact non-circular statement with all cases."

This leaf judges the three attempts [a1](b6-focus-r-claim-w-a1.md),
[a2](b6-focus-r-claim-w-a2.md), [a3](b6-focus-r-claim-w-a3.md) and keeps the strongest sound
route. Program: [the checks](b6-focus-r-claim-w.chem.py), 29 exact theorems, no `sorry`, no
float, ruff and format clean.

**Status: Claim W is open. Node R is not closed. `strict_closed = false`.** There is no proof
of W and no unconditional disproof. Three sound statements are kept apart:

1. **Route circularity (hand, from the parent).** W is node R's arithmetic form. If W held at
   the same `C(H,D)` and the note-132 exclusion held for the realising departure, W would
   exclude the departure; so proving W would prove node R. W is not a smaller lemma with an
   independent proof. This is r-node Theorem 3.4.
2. **Conditional incompatibility with note 132.** Note 132 is a proposed hand proof. Its
   conclusion is conditional on its proposed first-leg results and on the crossing meeting its
   hypotheses (planar motion, unequal nearest pair, positive floor, the velocity/spin condition
   (2), and `M >= R^C`; `M` is infinite for a zero-speed departure). It applies to the
   non-circular zero-speed departure only. Granted it, W at the same exponent `C(H,D)` is false
   on the tail for a realising departure. This is conditional: it is not a proof of note 132,
   and not an unconditional refutation of W.
3. **Unconditional residue.** Without note 132, W is a Diophantine condition on the departure
   phase `tau`: generically false at degree one, undecided at degree `>= 2`, and no bound in
   the corpus reaches its scale. This settles neither truth nor falsity.

The exact claim is unchanged below; nothing is widened or weakened. `strict_closed = false`
because the conditional step rests on the hand joins `J1` (note 132) and `J7` (tail quantifier),
and note 132 is a proposed hand proof, not a strict theorem here.

## 0. The exact child, with all quantifiers

Positive rational masses, `G = 1`, `E < 0`, `L`, a positive floor `d` (NOHIT), and a putative
zero-speed final departure with non-circular limiting inner binary, `e_inf > 0`. Let `R(t)` be
its radius, increasing to infinity with `R' -> 0`, crossing every integer `R >= R0` once. Let
`X(R) = (q.e, q.Je, u.e, u.Je)` be the note-132 four-tuple at the integer radius `R`, in the
compact box `[-B,B]^4`.

For `D, H >= 1`, `A_{R^H}` is the set of real algebraic four-tuples whose entries have degree at
most `D` and height at most `R^H` (the note-123/132 height), with the max norm. Write

* **Ex(C):** `dist(X(R), A_{R^H}) > R^-C` for every integer `R >= R0`;
* **App(A):** `dist(X(R), A_{R^H}) < R^-A` for some integer `R >= R0`;
* **W(A):** `dist(X(R), A_{R^H}) < R^-A` for infinitely many integers `R`.

**Claim W** (r46; tradeoff leaf section 6, record coordinates in the record-arithmetic leaf
section 7). There are `H, D` such that `W(C(H,D))` holds:

> for infinitely many integers `R >= R0`, there is a real algebraic four-tuple of entry degree
> at most `D` and entry height at most `R^H` within `R^(-C(H,D))` of `X(R)`.

`H, D` are existential; `C(H,D)` is the exclusion constant of note 132 for that same `H, D`;
the approximation must recur for infinitely many `R`. The statement concerns the record of the
*putative* departure, so it is meaningful only where that departure exists.

**On `C(H,D)`.** The exclusion constant is not a single number: if `C` works, every larger `C'`
also works, so the object is a set of admissible exponents (the alpha-below-one leaf section 0).
Nothing below needs a canonical choice: the argument is uniform in whatever admissible `C` the
route certifies. W at the *smallest* admissible exponent is the weakest useful form.

**The single-`R` form, and the direction of the implication.** The tradeoff leaf section 6 writes
"there is an integer `R >= R0`"; the parent and the record-arithmetic leaf write "infinitely
many". The infinite form implies the single-`R` form: an infinite set of good radii has a member
beyond every bound. The implication is one-way. A refutation of the single form refutes the
infinite form (contrapositive), but a refutation of the infinite form does *not* refute the
single form, and a proof of the single form does not give the infinite form. The note-132
exclusion, if granted, denies even one sufficiently large radius (`dist > R^-C` for every
integer `R >= R0`), so it denies the single form and hence the infinite form. Working with the
infinite form is the stronger obligation; it does not weaken the child.

**The three non-circular cases and the two outside.** The exclusion exponent depends on the
case: planar `C > 2H+5`, spatial `C > 2H+6`, and spatial with the note-182 eccentricity
`R^(-1/2-delta)` gives `C > 2H+7+2 delta` (`delta > 0`). All three are the same statement at the
case's exponent; in all three note 132 is conditional on its proposed first-leg results. The
circular limit `e_inf = 0` is **Statement P**, a different open core; the positive-speed escape
is **F2**. Neither is part of this child.

## 1. Judgment of the three attempts

| Attempt | Strongest sound content | Limit found |
| --- | --- | --- |
| **a1** | 18 theorems, no `sorry`. States the exact boundary `A = C` and proves `App` conflicts with `Ex` there. Proves every corpus bound is coarser than `R^-C`: chain `C > 2H+5`, grid `H`, slope one `H+1/2`, Dirichlet `H/4`. A concrete exact instance (`R=2,H=1,C=5,B=1`) refutes the grid inference. Degree one generically false; large degree open. | Treats W as an open arithmetic fact. It proves W is the route target in the forward direction but does not draw the circularity consequence. Its "infinitely many vs one `R`" correction is right and is kept; the direction of the implication is stated correctly in section 0. |
| **a2** | 22 theorems, no `sorry`. Sharpest unconditional bookkeeping: the boundary and strict/weak separation, the exact degree-`D` count threshold `(D+1)H+1`, the degree-one settled regime, monotonicity in `D`, the model Borel-Cantelli bound `c_D R^((D+1)H-C)`, and the invariable-parameter argument (`tau` is not in the limit data `Z`, so the established inputs cannot decide W). Fails three alternative exact routes. | Also concludes "stuck". Its "not refuted for the true orbit" is correct: without note 132's conditional exclusion, W is open. Its model statement is about a family, not the one record. |
| **a3** | 18 theorems, no `sorry`. Sharpest structural point: W is the route target, and at `A = C_ex` the approximant and the exclusion conflict. Names `J1` (note 132) and `J7` (tail quantifier). | Its "refuted" is overbroad: it turns a conditional incompatibility into a verdict. It also treats the free exponent `A` as if the child could move to a second horn `A < C`, but the child fixes `A = C(H,D)`, so `A < C` is a different statement. Its conclusion that W is false for every realising departure holds only if note 132's `Ex` is granted, and note 132 is a proposed hand proof conditional on its first-leg results. It correctly leaves `strict_closed = false`. |

**Verdict on the three.** a3's structural observation is the right one and is kept: W is the
route target, not a smaller step. Its "refutation" is corrected here. The child fixes its
exponent at `C(H,D)`, so there is no second horn at a lower exponent; and without note 132 W is
open. a1 and a2 supply the unconditional bookkeeping that makes the residue exact (the
boundary, the coarser-bound table, the concrete instance, the count, the genericity). No
attempt contains an arithmetic error. Two points are corrected: a3's "refuted", and a reversed
implication about the single and infinite forms (a refutation of the infinite form does not
refute the single form). The canonical note keeps the three readings above, separated.

## 2. The strongest sound route

### Step 1. The exact boundary

For `R > 1`, an approximant at exponent `A` and an exclusion at exponent `C` are contradictory
at a common radius iff `A >= C`. At `A = C` the two strict inequalities `dist < R^-C` and
`dist > R^-C` already conflict. The child is stated at `A = C(H,D)`, the same exponent as the
exclusion for the same `H, D`: it is exactly the boundary case, not a free exponent. Checked:
`an_approximant_at_or_past_the_exclusion_conflicts_with_it`,
`the_boundary_exponent_a_equal_to_c_has_no_room`,
`the_exponent_reaches_the_exclusion_exactly_at_or_above_it`,
`the_child_at_the_exclusion_exponent_is_the_boundary_case`.

The weak failure `dist <= R^-C` is strictly weaker: at equality both strict comparisons fail.
Checked: `a_strict_approximant_is_also_a_weak_one`,
`at_the_exact_radius_neither_strict_comparison_holds`. So `not Ex` alone is not W, and W is the
form the route actually needs.

### Step 2. The child at its single exponent

The child does **not** have a free exponent. For fixed `H, D` its exponent is `A = C(H,D) = C`.
There is no second exponent to move to without changing the claim.

* **With an exclusion at the same exponent.** If `Ex(C)` is available for the same `H, D` and
  the same record, then `dist > R^-C`; the child asks for `dist < R^-C` at infinitely many
  radii. They conflict. So, granted `Ex(C)`, the child is false on the tail. Checked as scalar
  arithmetic: `an_approximant_at_or_past_the_exclusion_conflicts_with_it`,
  `the_boundary_exponent_a_equal_to_c_has_no_room`,
  `the_child_at_the_exclusion_exponent_is_the_boundary_case`.
* **At a lower exponent.** An approximant at `A < C` is a different, weaker statement: then
  `R^-C < R^-A`, the interval `(R^-C, R^-A)` is nonempty, it is compatible with `Ex(C)`, and it
  excludes nothing. It is not the child (`A != C(H,D)`), and proving it would not close node R.
  The scalar fact `below_the_exclusion_the_approximant_does_not_reach_it` records that; it is a
  remark about a variant, not a second horn of Claim W.

The program also checks that for a free pair `(A,C)` the cases `A >= C` and `A < C` exhaust
(`the_two_horns_exhaust_the_exponents`) and that exactly one holds
(`no_exponent_is_both_true_at_the_record_and_sufficient`). That is exponent arithmetic about a
free pair. It does **not** say the child has two horns: the child's exponent is fixed at
`C(H,D)`. The route closes node R only by proving the child at that exponent. This is the route
circularity of the parent, Theorem 3.4: the sufficiency half of the note-178..182 route *is*
node R's arithmetic form.

### Step 3. The conditional incompatibility for a realising departure

Take note 132 as a proposed hand theorem (`J1`), and suppose a non-circular zero-speed departure
realises. Note 132 has these dependencies, which any incompatibility with W inherits:

* **First-leg input.** Its conclusion is conditional on the proposed first-leg results (the
  notes 178/182 chain). It was read for this correction as a proposed hand proof, not as a
  strict theorem here.
* **Hypotheses on the crossing.** Planar motion, `G = 1`, positive rational masses, algebraic
  `E < 0` and `L`, a positive floor `d` (NOHIT), the nearest pair unequal, the velocity/spin
  condition (2) with margin `eta`, and `M >= R^C` (for a final zero-speed departure `M` is
  infinite).
* **Exponent.** Its `C = C(H,D) > 1` is the case's exclusion exponent, with the chain lower
  bounds `C > 2H+5` (planar), `C > 2H+6` (spatial), and `C > 2H+7+2 delta` (`delta > 0`) in the
  note-182 eccentricity case (`J2`).
* **Scope.** It excludes the non-circular (`e_inf > 0`) case on both halves of returning visits
  and on zero-speed departures. Section 4 extends the exclusion to every integer radius in
  `R0 <= R <= M^(1/C)`, which for infinite `M` is the whole tail. The circular limit
  `e_inf = 0` is Statement P and is outside the conclusion.

Granted those dependencies, on a parabolic departure with noncircular limit the exclusion holds
at every sufficiently large integer radius. W at the same `C(H,D)` asks for `dist < R^-C` at
infinitely many `R`; at least one of them is `>= R0` (`J7`), contradicting `dist > R^-C`. Even
one sufficiently large radius is excluded, so the single form fails and hence the infinite form
fails. This is the conditional incompatibility. It is **not** an unconditional refutation: it
assumes note 132's first-leg results, which are themselves a proposed hand proof. If note 132
does not hold, there is no exclusion for W to contradict, and W is open (Step 4).

### Step 4. The unconditional residue, and why W is open without note 132

Without taking `Ex` as true, W is a Diophantine condition on the departure's phase constant
`tau`. The record has the form `X(R) = Gamma(M(R)) + O(R^-1/2)`, `M(R) = n_inf t(R) + tau`, and
`tau` is not a function of the limit data `Z = (e,h,s,A)` (`J4`, note 41). The corpus supplies
only upper bounds on `dist` at coarser scales:

| Source | Bound / exponent | Relation to `C` |
| --- | --- | --- |
| grid (r3) and algebraic points on `Gamma` | `dist <= (B+1) R^-H` | `H < C` |
| slope-one expansion in `R^-1/2` | at best `H/d + 1/2 <= H+1/2` | `H+1/2 < C` |
| simultaneous Dirichlet (four-tuple) | `~ H/4` | `H/4 < C` |
| curve remainder `Gamma(M(R)) + O(R^-1/2)` | `O(R^-1/2)` | `1/2 < C` |

The chain gives `C > 2H+5 > H` and `C > 1/2`. Every entry is an *upper* bound on a distance at a
scale larger than `R^-C`. W needs the opposite: the actual `X(R)` to precision `R^-C`, or a
lower bound at the finer scale. Checked: `the_chain_bound_is_above_the_height_and_above_one_half`,
`the_grid_exponent_never_reaches_the_chain_exclusion`,
`a_slope_one_expansion_stops_below_the_exclusion`,
`simultaneous_dirichlet_stops_below_the_exclusion`.

The concrete instance `R = 2, H = 1, C = 5, B = 1` shows the grid bound `1` does not imply
`dist < 1/32`: the distance `1/2` is inside the grid bound and outside the exclusion radius
(`the_grid_bound_is_too_coarse_at_an_exact_instance`). This refutes the only inference the grid
route offers.

The count supplies sparsity, never existence. The degree-`D` threshold is `(D+1)H+1`; at `D=1`
it is `2H+1 < 2H+5 <= C`, so the bad-offset union is summable (`2H-C < -1`) and W at degree one
is generically false in the model. At degree `D` the threshold offset from `2H+5` is `(D-1)H-4`;
for `D >= 2` it can meet or exceed the chain bound, and the notes give no effective upper bound
on `C`, so the comparison is undecided (`H=2,D=5`: threshold 13, chain 9; both `C=10` and
`C=20` are admissible). Checked: `the_degree_one_count_threshold_is_below_the_chain_bound`,
`the_degree_one_union_is_summable_at_the_exclusion`,
`the_degree_d_count_offset_is_d_minus_one_times_h_minus_four`,
`large_degree_can_meet_the_planar_bound`,
`large_degree_leaves_the_exclusion_comparison_undecided`.

Finally the structure alone cannot decide W: the record's known form
`X(R) = Gamma(M(R)) + rho(R)`, `|rho| <= R^-1/2`, is shared by a model where W holds (the grid
point, slack `R^-H`) and a model where W fails at degree one for almost every phase (the exact
curve, bad measure `O(R^-(H+6))`, summable). Checked:
`model_n_bad_phase_measure_is_summable`, `the_two_models_share_the_transverse_slack`.

## 3. The exact blockers

- **B1 (phase constant `tau`).** W is a Diophantine condition on `tau` (and the sub-`R^-1/2`
  corrections). `tau` is fixed by the start but is not a function of the limit data. No note
  computes it for any rational start, and the model count shows the good set of offsets is null
  at degree one.
- **B2 (fine-scale lower bound).** No lower bound on `dist(X(R), A_{R^H})` at scale `R^-C`
  exists in the corpus. All dynamical bounds are upper bounds at `R^-H` or `R^-1/2`, both
  coarser than `R^-C`, because `C > H` and `C > 1/2`. The concrete instance shows an upper
  bound at the coarser scale cannot yield the finer one.
- **B3 (degree `>= 2` window).** The count threshold `(D+1)H+1` can exceed the known lower bound
  `C > 2H+5`, while no effective upper bound on `C` is available (the clock order `p` of note
  125 is ineffective). So whether W is generically true or false at large `D` is undecided.
- **B4 (note 132 is a hand join).** The conditional incompatibility rests on `Ex`, a proposed
  hand proof whose chain has named sorries and whose conclusion is conditional on its proposed
  first-leg results and on the crossing's hypotheses. It was read for this correction, not
  proved here. Its exponent is the case's `C(H,D)`, not an effective number.
- **B5 (existence).** No non-circular zero-speed departure from a rational start is known
  (`CORE-c3-p2` Q1). In the empty world W is vacuous; the conditional incompatibility concerns a
  realising departure.
- **B6 (circular case).** `e_inf = 0` is Statement P, a separate open core, not this child.

What would settle the child's truth: an explicit rational departure with its `tau` and a
fine-scale proximity proof at scale `R^-C` (a proof of W). No such proof is in the corpus: the
corpus's bounds are upper bounds at coarser scales, and the count gives sparsity, not existence.
A dynamical lower bound at scale `R^-C` would supply the other side, `Ex`, which the route
already takes as its standing input; a lower bound alone does not exclude the departure. A proof
of W would, granted the note-132 exclusion, prove node R, because W at the exclusion exponent is
exactly what the exclusion forbids. That is why the child is the route target.

## 4. What the canonical program checks

`uv run chemlean three_bodies/leaves/b6-focus-r-claim-w.chem.py`:

```text
b6-focus-r-claim-w: exact scalar and exponent arithmetic only; the verdict is by hand.  Claim W
is open, not proved.  Conditional on note 132's proposed first-leg exclusion, at the same
C(H,D) and under its hypotheses, the child's approximant is incompatible with the record on the
tail; without that exclusion W is a Diophantine condition on tau, generically false at degree
one, undecided at degree >= 2.  This program checks no orbit and no note 132, and does not
refute W.  No sorry.
three_bodies/leaves/b6-focus-r-claim-w.chem.py: ok (29 theorems; resting 21 on assumptions)
```

`--sorries` prints the same line and lists **no** `sorry`: the program has no dynamical claim
and no W predicate. The 21 "on assumptions" are the `given(...)` hypotheses of the conditional
scalar arithmetic, not gaps in W. The program checks only the exponent and scalar facts named
above; it does not encode the record, note 132, or the departure, and it is **not** a formal
refutation of W. `ruff check` says `All checks passed!`; `ruff format --check` says already
formatted. No float is used: concrete numbers are exact `Fraction`s and every other claim is
linear exponent arithmetic on unknowns. `general_theorem.chem.py --sorries` was not run: no file
it depends on changed.

## 5. Sources, read status, joins

| Source | Status |
| --- | --- |
| `b6-focus-r-claim-w-a1`, `-a2`, `-a3` (markdown and programs) | **read in full** |
| [b4-x-integration-r-node](b4-x-integration-r-node.md) and program | **read in full** -- parent R, corrected dichotomy, Theorem 3.4 route circularity |
| [b4-r-return-record-arithmetic](b4-r-return-record-arithmetic.md) | **read in full** -- `Ex`/`App`, Theorem A, record-coordinate W |
| [r2-g6-r-ch-use-of-degree-and-height-tradeoff](r2-g6-r-ch-use-of-degree-and-height-tradeoff.md) | **read in full** -- expansion, `tau`, count and threshold |
| [r2-g6-r-ch-exponent-chain](r2-g6-r-ch-exponent-chain.md) | **read** sections 1-3, 6 -- `C > 2H+5`/`2H+6`, `p` ineffective |
| [r2-g6-r-ch-alpha-below-one-or-refute](r2-g6-r-ch-alpha-below-one-or-refute.md) | **read** sections 0-3, 5 -- `C(H)` not a number, grid sharpness, no box-only route |
| [b4-r-return-ap-height-at-records](b4-r-return-ap-height-at-records.md) | **read** section 4 -- the two models and the shared slack (through a3) |
| note 132 | **read in full for this correction** -- the conditional exclusion `J1`; its conclusion is conditional on its proposed first-leg results |
| notes 41, 125, 131, 178, 182 | **not read as files here.** Used as quoted in the leaves above |
| Borel-Cantelli, Weil height, Khinchin-Groshev, Hermite-Lindemann, Dirichlet | **quoted, not read.** Only in the model remarks and the count step |

Joins made by reading, not checked by any program:

* **J1.** Note 132 sections 3-4: for each `H, D` there are `C = C(H,D) > 1` and `R0` with
  `dist(X(R), A_{R^H}) > R^-C` for every integer `R >= R0` on the tail, on both halves of
  returning visits and on zero-speed departures. Conditional on the proposed first-leg results
  and on the crossing meeting the hypotheses (planar, unequal nearest pair, positive floor, the
  velocity/spin condition (2), and `M >= R^C`; `M` infinite for a zero-speed departure); the
  non-circular case only. Read in full, but a hand proof, not a strict theorem.
* **J2.** The chain gives `C > 2H+5` (planar), `> 2H+6` (spatial), `> 2H+7+2 delta` with the
  note-182 eccentricity, and no effective upper bound on `C` (exponent-chain sections 2, 6).
* **J3.** The degree-`D` count threshold `(D+1)H+1` and the model Borel-Cantelli conclusion
  (tradeoff leaf section 5).
* **J4.** `X(R) = Gamma(M(R)) + O(R^-1/2)`, `M(R) = n_inf t(R) + tau`, and `tau` is not in the
  limit data `Z` (tradeoff sections 2-3; note 41 quoted).
* **J5.** Monotonicity of `t -> R^-t` for `R > 1`.
* **J6.** Borel-Cantelli and countable unions of null sets; used only for the model statements.
* **J7.** The tail quantifier: `Ex` on every integer `R >= R0` plus W at infinitely many `R`
  forces a W radius on the tail. Equivalently, `Ex` denies even one sufficiently large radius,
  so it denies the single form and the infinite form.

## 6. Verdict

- The exact child W is **open**: not proved and not unconditionally refuted. No rational start
  is shown to realise a non-circular departure, and no value of `tau` is known.
- **Route circularity.** W is node R's arithmetic form: granted the note-132 exclusion, a proof
  of W at the same `C(H,D)` would exclude the departure, hence prove node R. W is not a smaller
  lemma with an independent proof (r-node Theorem 3.4).
- **Conditional incompatibility.** Granted note 132's proposed first-leg exclusion, its
  hypotheses, and a realising non-circular departure, W at the same exponent is false on the
  tail. This is conditional on note 132 and is not an unconditional refutation of W.
- The strongest unconditional content is a1/a2's bookkeeping: the boundary, the coarser-bound
  table, the concrete grid counterexample, the count and its degree-one genericity, and the
  `tau` / fine-scale blockers. a3's structural point -- W is the route target -- is kept, with
  its "refutation" corrected to the conditional statement above.
- The exact blockers are B1 (`tau`), B2 (fine-scale lower bound), B3 (large-`D` window), and the
  hand joins B4 (note 132), J7 (the tail quantifier), B5 (existence), B6 (circular case P).
  `strict_closed = false`.

No other leaf or proof was edited; no chemlean source was changed; only this leaf's two files
were committed, on branch `leaf-b-leaves`. The exact claim is unchanged: nothing below widens a
bound, drops a case, or moves W to an easier exponent to make it pass.
