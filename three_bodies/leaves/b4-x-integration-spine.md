# b4-x-integration-spine: the cross-node assembly layer for every non-H obligation

Serves the x-integration group of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 11.
Program: [b4-x-integration-spine.totum.py](b4-x-integration-spine.totum.py)
(28 theorems; `--sorries` lists 9 resting on sorry, 7 on givens). Kind: integration.
**Status: proved-conditional.** The assembly layer is proved. Its premises — the leaf
obligations F1..T3, the covers, and three imported leaves — are open and named.

This is the largest unowned obligation the audit found: "leaves with different
normalisations cannot currently be composed" (section 11, and the closing note "the
largest unowned obligation is the missing assembly layer, not a missing leaf"). The file
supplies that layer. It does **not** declare `D` proved.

## Joins made by reading, and sources

Joins that no program checks (the whole content of the spine is the *shape* of these):

* **J1. Each parent IS the conjunction (or union) of its LEAF_B.md children.** The program
  checks the resulting propositional identities and the child lists; it does not check that
  the reading is right. Source: LEAF_B.md tree, lines 27 to 57.
* **J2. A union node needs a cover.** `D = F u Q u T` is a proof of D only because F, Q, T
  cover every start (the method's case split), and `Q = B u P u O` only because B, P, O
  partition the residual. The covers are the named sorries `f_and_q_cover_every_start` and
  `b_p_o_partition_the_residual`.
* **J3. The S reading.** In the promise reading S is DOM: NOHIT is in the domain, so the
  floor at every time holds by definition (t1-hypothesis-ledger Lemma U). In the total
  reading S must be shown, and S1 (excursions) and S2 (compact segments) cover the line.
  The cover is the named sorry `s1_s2_cover_the_line`.
* **J4. Identical constants.** The shared numbers are defined once and compared with the
  leaves: the close-pair bound `a = G P0 / |E|` (rho0, `P0 = m1m2 + m1m3 + m2m3`), the
  turn-sandwich constants `104/441`, `345/343`, `2325/4802`, and `S1 = max(8 rho, 2C/K)`.
  The comparisons are exact checks (section 2 of the program).
* **J5. R & M <-> bounded diameter.** Uses the hand facts (F1) to (F5) of
  [r2-g4-ledger-K3](r2-g4-ledger-K3-margin-from-diameter-bound.md) (Jacobi split, distance
  bounds `R - r <= d_i, d_j <= R + r`, `r <= P/e`, `R <= diameter`). Only the arithmetic is
  checked. The reduction "at every turn" to "at every t" and the exclusion of a final
  outward leg are the hand joins R and M0 of LEAF_B.md.
* **J6. The dovetail.** The schedule is t2-dovetail-semidecision's. The finite model checks
  the cost arithmetic on every table of a small shape; "verifier steps" is the bounded
  simulation of a universal machine with a fuel counter (taken as given).

Sources, and whether read by this agent:

| Source | Status |
| --- | --- |
| LEAF_B.md; CONTINUE.md; leaves/README.md, ROUND2.md, B-NONH-AUDIT.md | **read** (whole) |
| general_theorem.totum.py lines 1-100, 250-347 | **read** |
| fact_what_is_left.totum.py | **read** (whole) |
| t1-hypothesis-ledger.md; r2-g9-t3-coverage-reduction.md; t2-dovetail-semidecision.md | **read** (whole) |
| t3-necessary-semidecidability.md; r2-g9-t3-chazy-partition.md | **read** (whole) |
| r2-g9-t3-escape-two-quantifier.totum.py; r2-g4-ledger-K3-...md s.0-4 | **read** |
| CORE-c1..c5 | headers and section 1 read |
| Chazy 1922, Marchal-Saari 1976, McGehee, Herman, GMPS, Rogers, Sipser | **named, not read.** Nothing rests on them. |
| notes 16, 41, 89, 107, 108, 132, 178, 182, 183, 184 | not read here; as quoted in the leaves |

Imported leaves (statements taken by reading, not re-audited): r2-g9-t3-flow-computable,
r2-g9-t3-escape-two-quantifier, r2-g9-t3-chazy-partition, t3-necessary-semidecidability
Theorem 1, and the zero-sorry searches of `fact_what_is_left` and `general_theorem` (F2).

## 1. The domain and the two readings

Same data as [general_theorem.totum.py](../../general_theorem.totum.py) lines 1-30: any three
masses above 0, any places apart, any velocities, exact fractions; any `G`; any hit
distance `d > 0`. The node predicates use these exact numbers, once.

Let `D0 = { E < 0, NOHIT(x, d), no positive-speed escape }` — the promise set of
[t1-hypothesis-ledger](t1-hypothesis-ledger.md) section 1. For a verifier V define

* `S(V)`: for every x in D0 and every w, `V(x, w) = accept(k)` implies kind k.
  (The promise reading: V is handed an x it may assume is in D0.)
* `C(V)`: for every exact x with E < 0, `V(x, w) = accept(k)` implies x in D0. (Clearance.)
* `S+(V) = S(V) and C(V)`. (The total reading; what D needs.)

The program proves `S+ = S and C` (a definition) and records the counterexample: `S(V)`
true and `C(V)` false is consistent, so `S(V)` alone is not enough. That is Lemma 4 of
t1-hypothesis-ledger, and it is why the total method uses `S+`. The two readings differ
only in the floor rows and the domain row (t1, section 5); the spine uses `S+`.

## 2. The nine assembly implications

`D`'s children in LEAF_B.md are **F, Q, T** (`D = F u Q u T`); `Q`'s are **B, P, O**
(`Q = B u P u O`). The task wrote "F u Q => D"; F u Q is a sub-cover, and the program
uses the full three. The program checks each parent against its LEAF_B.md children, over
every truth assignment to those children, and the tree closure (no node missing or extra).

| Implication | Reading | Program theorem |
| --- | --- | --- |
| F1 & F2 & F3 => F | F's three routing cases handled | `every_and_node_is_the_conjunction_of_its_children` |
| A & S & R & M => B | B's certificate = A, S, R, M | same |
| S1 & S2 => S | total reading; DOM in the promise reading | same |
| M0 & M1 & M2 => M | the turn cases | same |
| P1 & P2 & P3 => P | P's three steps | same |
| O1 & O2 & O3 => O | O's three steps | same |
| T1 & T2 & T3 => T | soundness, finiteness, coverage | same |
| F u Q u T => D; B u P u O = Q | the two classifications | `every_union_node_is_the_disjunction_of_its_children` |
| all nine together | over every truth assignment | `the_nine_assembly_implications_hold_on_every_truth_assignment` |

Each parent is the exact conjunction of its children, so the implication is the definition
of the composition; the content is that no child is dropped and the constants match. The
child lists are checked against LEAF_B.md by `the_tree_lists_exactly_the_non_h_leaf_b_children`
(nineteen leaves: F1-F3; A; S1, S2; R; M0-M2; P1-P3; O1-O3; T1-T3). This is what makes the
separate leaves compose: every node uses the same predicates and the same `d`, `G`, masses.

The union nodes are the only place a *cover* is needed (J2). Without `f_and_q_cover_every_start`
and `b_p_o_partition_the_residual`, D is not a consequence of F and Q; the program keeps
them as named sorries, so the spine never claims the covers.

## 3. R and M together are equivalent to bounded diameter

LEAF_B.md (B to the encounter problems, line 98): "Under NOHIT, **R and M together are
equivalent to bounded diameter**." Here R is "every far turn has `R'' <= 0`", M is "one
common margin `u* > 0` at every turn", and bounded diameter is "`R <= Dmax` at every turn".

Reading of `u` and the constants, from r2-g4-ledger-K3:

* `u = E_pair - E` at a turn (the margin), `P = m1m2 + m1m3 + m2m3`, `B_k = m_k (M - m_k)`.
* The nearest gap `r <= P/e`, `e = -E` (K3 (F3), from m0-confinement-bound).
* At a turn, `u <= B_k / (R - r)` (K3 (F5)).

**Direction A (bounded diameter => M).** K3 direction A, steps 1-3: with `R >= 8 r`,
`u >= (8/9 - 32/49) B_k / R = 104 B_k / (441 R)`. So `R <= Dmax` gives
`u >= u* := 104 B_k / (441 Dmax) > 0`. The program checks the arithmetic
(`a_diameter_bound_gives_the_common_margin`) and the constant identity
`8/9 - 32/49 = 104/441` (`the_sandwich_constants_are_what_the_leaves_say`). The vector
steps are hand (J5).

**Direction B (M => bounded diameter).** K3 direction B: `u <= B_k/(R - r)` with `R > r`,
and `u >= u* > 0`, give `R - r <= B_k/u*`; with `r <= P/e`, `R <= P/e + B_max/u*` at every
turn, so the diameter is bounded by `P/e + B_max/u* + (turn-to-turn slack)`. The program
checks the two inequalities (`a_common_margin_gives_the_diameter_bound`).

**The equivalence.** `r_and_m_are_equivalent_to_bounded_diameter` joins the two directions.
The residual hand joins are: "at every turn" from "at every t" (a maximum of `R` is taken
at a turn; LEAF_B M0, the_end_state), and "no final outward leg" (R's contradiction
hypothesis). These are the joins R.NO_LAST_LEG and M0.RADIUS_ALL_TIME in the t1 ledger.

## 4. The fixed bound pair in P

The close-pair bound is one constant across the leaves:
`a = G P0 / |E|` with `P0 = m1m2 + m1m3 + m2m3`. This is `rho0 = S/|E|` of
[fact_what_is_left](../../fact_what_is_left.totum.py) `the_nearest_pair_is_at_most_this_far`
(S = G P0) and step 1 of [r2-g9-t3-chazy-partition](r2-g9-t3-chazy-partition.md). The
program checks the identity (`the_close_pair_bound_is_one_constant_across_the_leaves`) and
the cover step (`three_distances_above_a_force_a_gap_below_a`: if every gap exceeds a then
`U < |E|`, contradicting `U = T + |E| >= |E|`).

## 5. The imported results (not proved here)

Each is a named sorry whose docstring names its source, so the assembly theorem's premises
are visible:

* `f2_zero_sorry_search_and_fact_what_is_left_partition`: the zero-sorry F2 search
  (`general_theorem.totum.py` parts 1 and 3: a hit or a positive-speed escape from a bound
  pair is found) and the `fact_what_is_left` partition
  (`what_goes_on_for_ever_is_one_of_three_kinds`, no sorry). Read, not re-audited.
* `computable_flow_on_X`: J1 of the t3 necessity, from r2-g9-t3-flow-computable.
* `two_quantifier_escape_formulation`: J2, from r2-g9-t3-escape-two-quantifier.
* `b_p_o_partition_the_residual`: J3, the Chazy partition, from r2-g9-t3-chazy-partition.
* `f_and_q_cover_every_start`, `s1_s2_cover_the_line`: the two covers (J2, J3).

## 6. The dovetail schedule and its cost bound

t2-dovetail-semidecision refuted "runtime bounded by witness length alone" and gave a
corrected bound. The spine re-checks the corrected cost in verifier steps (not witness
length). The schedule D(x): for `s = 1, 2, 3, ...`; for `j = 1 .. min(n, s)`; for each
witness `w` with code length `<= s` in shortlex; run `V_j(x, w)` for `s` steps; accept on
the first hit.

* `the_schedule_is_the_one_of_t2`: over all acceptance tables of a small shape, D returns
  at stage `s* = min over accepting (j, w) of max(j, |w|, t_j(x, w))`. (Halting/correctness
  is t2; only the cost is new here.)
* `the_cost_is_a_sum_of_per_stage_verifier_steps`: the cost up to `s*` is
  `sum over s = 1..s* of s * runs(s)`, `runs(s) = min(n, s) * #{w : |w| <= s}`. Checked on
  every table.
* `the_cost_is_not_a_function_of_witness_length_alone`: two tables with the same shortest
  witness (empty, length 0) halt at stages 1 and 3, so the cost differs while the witness
  length does not. (The refutation of the task's claim, restated.)
* `the_cost_is_bounded_by_a_computable_function_of_the_stage`: with `n` verifiers, the work
  at stage `s` is at most `n (s + 1) s`, so the total is at most
  `n s* (s* + 1) (s* + 2) / 2`, a computable function of `s*` (and `n`). Checked for every
  `s*` up to 24; the general inequality is the polynomial bound.

So the cost is a computable function of the halting stage `s*`, the verifier count, and the
enumeration cost — the three the corrected t2 statement names. It is not a function of
witness length.

## 7. The t3 necessity

Assembled from the three imports. Theorem 1 of t3-necessary-semidecidability: a decision
method for the kinds exists iff B, P, O are each r.e. relative to X.

* `the_partition_join_is_the_case_split_of_the_size`: the partition of X is by limsup and
  liminf of the size — B (limsup finite), O (limsup infinite, liminf finite), P (liminf
  infinite). The program checks the four cases cover and are disjoint. The reading "these
  are limits of the size function" is J-A of r2-g9-t3-chazy-partition.
* `decision_method_iff_three_r_e_sets`: over every promise X in a 4-point universe, every
  trichotomy, and every triple of accepted sets, a dovetail decides X iff each kind is
  `Sigma_1` relative to X (`K = X n A_K`). This is the recursion-theoretic core.
* `t3_necessity_assembled_from_the_three_imports`: joins the core with J1 (computable flow),
  J2 (two-quantifier escape), J3 (partition join). The three are imported, not reproved.

## 8. The assembly theorem, and what is left

`the_non_h_assembly_spine` is the spine: the nine implications, R & M <-> bounded diameter,
the two covers, the classification, the imported searches, and the t3 necessity. It is the
whole non-H assembly **layer**.

`what_is_left_for_the_non_h_assembly` is the honest status, a named sorry: **D holds once
every non-H leaf obligation F1..T3 holds, and the two covers, the classification and the
imported searches do.** None is shown here. So the spine converts

    (leaves F1..T3) + (covers + classification) + (t3 imports)
        => D,

with every join either checked by the program or listed above. It is an assembly theorem
with explicit remaining premises, not a declaration that D is proved.

### Residual IDs covered (from B-NONH-AUDIT section 11)

* **x-integration-r1..r9** — the nine assembly implications F1&F2&F3=>F, F u Q u T=>D,
  A&S&R&M=>B, S1&S2=>S, M0&M1&M2=>M, P1&P2&P3=>P, O1&O2&O3=>O, T1&T2&T3=>T, and
  Q=B u P u O. Proved as propositional identities (section 2).
* **x-integration-r23** — the zero-sorry F2 search, and the F3 clearance and verdict as
  premises. F2 is imported (section 5); F3's clearance rows are premises of the F node.
* **x-integration-r83** — the c3-p2 s3-l3 arc `sorry`s: these are P-leaf obligations, here
  the P-node premises P1, P2, P3 (section 2). Not discharged; named.
* **x-integration-r85** — the g5 no-open-certificate result: a premise of P2 (equality).
  Named in the P node; not discharged.

The remaining x-integration residuals (r10..r22, r24..r82, r86..r99) are the leaf
obligations themselves, held open and listed in B-NONH-AUDIT section 11 and the t1 ledger.
The spine is not a substitute for them.

## 9. Checks

```sh
uv run totum three_bodies/leaves/b4-x-integration-spine.totum.py
uv run totum --sorries three_bodies/leaves/b4-x-integration-spine.totum.py
```

Result: `not finished (28 theorems; resting 9 on sorry, 7 on assumptions)`. The nine on
sorry are the seven imports/covers plus the two theorems that call them
(`t3_necessity_assembled_from_the_three_imports`, `the_non_h_assembly_spine`). The seven on
givens are the arithmetic theorems of sections 3 and 4, whose hypotheses are the hand facts
of r2-g4-ledger-K3. `ruff check` and `ruff format --check` pass on the file.

No float run is used as proof. Every number is an exact fraction.

## 10. Not done here

* No leaf is discharged. The spine proves only the composition.
* R & M <-> bounded diameter is proved at turn level; the reduction to all t is a hand join.
* The dovetail cost is checked on a small shape and bounded in general on numbers; the
  general schedule is the t2 hand proof.
* The t3 necessity core is a finite model; the general statement is Theorem 1 of
  t3-necessary-semidecidability (by hand), imported.
* `LEAF_B.md` and the indexes are not edited.
