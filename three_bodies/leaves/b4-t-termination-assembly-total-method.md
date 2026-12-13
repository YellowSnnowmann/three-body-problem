# b4-t-termination-assembly-total-method: one total method from T1, T2, T3, and the node assembly

Group **t-termination** of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 10 (residual **r1**, "the total
method") and group **x-integration** of section 11 (residuals **r1-r10**, "the nine assembly
implications plus the H interface"). Kind: integration / cross-node assembly. Program:
[b4-t-termination-assembly-total-method.chem.py](b4-t-termination-assembly-total-method.chem.py)
(39 theorems; `--sorries` lists 11 direct sites, 12 resting on `sorry`, 6 on assumptions).

**Status: reduced. `strict_closed = false`.** The assembly is proved to be a
**sound-and-complete-preserving transformer** (unchanged in force from the first pass); **on top of
that, this pass proves the layer the first pass left as a toy: the dovetail is a genuine
semi-decision with the corrected runtime bound, the verifier is total with an explicit operation
bound, and — the new obstruction — the method is total on `X` if and only if coverage (T3) holds.**
So the assembly adds no gap of its own and **cannot be improved past T3**. T3 is the hard core
`c4` and is open, so no node closes, no rational start is decided, and the parent
`what_is_left_is_open` stands. This file **supersedes, without editing**, the assembly sections of
[b4-x-integration-spine](b4-x-integration-spine.md),
[b4-x-integration-assemble-top](b4-x-integration-assemble-top.md),
[b4-x-integration-assemble-t-rm](b4-x-integration-assemble-t-rm.md) and
[b4-t-termination-b4-exact-parent-total-assembly](b4-t-termination-b4-exact-parent-total-assembly.md),
and the first pass of this stem.

## 0. Sources, and whether read

| Source | Read status |
| --- | --- |
| `LEAF_B.md` (tree lines 27-57; the "D to Q", B/M/P/O/T rows); `CONTINUE.md` | **read** |
| `three_bodies/leaves/README.md`; `B-NONH-AUDIT.md` sections 10, 11 and the closing | **read** |
| `CORE-c4-t3.md` (whole); `c4-t3-s3-l1-collapse-off-strata.md` (whole) | **read** |
| `t2-dovetail-semidecision.md`; `t2-finite-checkability-of-witnesses.md` | **read** |
| `r2-g9-t3-chazy-partition.md`; `r2-g9-t3-coverage-reduction.md` | **read** |
| `t1-hypothesis-ledger.md`; `three_bodies/general_theorem.chem.py` (the sole `sorry`, line 328) | **read** |
| `worktrees/chemlean/docs/specs/language.md` and `every-case.md` (next to this worktree) | read in part |
| `b4-x-integration-*`, `b4-f-foundations-parent-d-assembly`, `b4-t-termination-b4-exact-parent-*` | read (first pass) |
| Rogers, Sipser (recursion theory); Chazy 1922; Marchal-Saari 1976; McGehee; Herman; GMPS; Julliard-Tosel | **quoted, not read.** Nothing here rests on them |

No float run is used as proof. Every number in the program is an exact `Fraction` or a boolean.

## 1. Joins made by reading

No program checks these; the program checks the child lists, the identities and the local rules.

* **J-tree.** A node IS the conjunction (resp. union) of its `LEAF_B.md` children (lines 27-57):
  `F = F1 & F2 & F3`, `B = A & S & R & M` (with `S = S1 & S2`, `M = M0 & M1 & M2`),
  `P = P1 & P2 & P3`, `O = O1 & O2 & O3`, `T = T1 & T2 & T3`, `Q = B ∨ P ∨ O`, `D = F ∨ Q ∨ T`.
* **J-induction.** "The local rule holds at every node" implies "it holds at the root". Induction
  over the finite tree; the program checks the local rule for every node shape (arity up to 4).
* **J-cov.** The union covers: `{E <= 0} = F ∪ Q` and `X = B ⊔ P ⊔ O`. Named; not proved here.
* **J-S.** `T1` is `S+(V) = S(V) and C(V)`, the total reading (`t1-hypothesis-ledger`).
* **J-dovetail.** The schedule is `t2-dovetail-semidecision`'s; "`V_j` accepts within `s` steps" is
  a bounded simulation of a universal machine with a fuel counter.
* **J-H.** The only external dependency is `M1`'s unequal-pair high-angular-momentum case (subtree
  `H`). It is an interface, not an imported theorem.

## 2. The statement, and the two corrections

The task asks for **one program `D_X`** that halts on every exact rational start of the promise set
`X` and returns the kind `B`, `P` or `O`, where `X = { x : E(x) < 0, NOHIT(x, d) for all t >= 0, no
escape with positive limit speed }` and `B, P, O` are the bounded, escaping and oscillatory kinds.
The parent `what_is_left_is_open` asks for a finite method that decides every exact start with
`E <= 0`.

**Correction 1 (the cover of `D` is `F ∪ Q ∪ T`).** Read as a case split of the *method*,
`F ∪ Q => D` is right; read as the tree identity it is incomplete (`LEAF_B.md` gives
`D = F ∨ Q ∨ T`; `b4-f-foundations-parent-d-assembly` exhibits `F` true, `D` false). The program
checks the sub-cover `(F or Q) -> (F or Q or T)` and the one pattern the cover leaves open,
`(settledF, inX) = (False, False)`.

**Correction 2 (`D` at `E = 0` needs the F3 clearance).** A method that decides every `E = 0`
start must decide `HIT` versus `NOHIT` there; that is `f3_clearance_of_parabolic_orbits` (open),
carried as the clearance row of `C`. Kept as a named `sorry`.

## 3. The tree and the assembler

The tree outside `H` is the seven AND nodes `F, B, S, M, P, O, T` and the two union nodes `Q, D`,
with the nineteen leaves `F1-F3, A, S1-S2, R, M0-M2, P1-P3, O1-O3, T1-T3`. The program checks the
child lists (J-tree) and that no leaf is a node name.

**The assembler.** A leaf carries a truth value `t` and a verdict value `v` in `{False, True}`; a
verifier is **sound** if `v => t` and **complete** if `t => v`. The assembler builds a node's
verdict from its children's verdicts: an AND node's is the conjunction, a union node's the
disjunction, of finitely many booleans.

* **Totality.** `the_assembler_is_total_and_uses_finitely_many_child_checks`: for every node kind
  and every assignment to up to four children, the verdict is defined and equals the conjunction
  (resp. disjunction), with an explicit operation count.
* **Soundness propagation.** `soundness_propagates_through_every_node`: if every child verdict
  implies its child truth, the assembled verdict implies the node truth, for AND and union nodes.
  By J-induction, **leaves sound => root sound**.
* **Completeness propagation.** `completeness_propagates_through_every_node`: if every child is
  complete, the node is complete. At a union node the node truth being the disjunction is the
  cover J-cov. So **covers plus leaves complete => root complete**.
* **Non-vacuity.** `dropping_one_child_breaks_the_parent`: `F1 = F2 = true, F3 = false` makes `F`
  false, and all-false children give a false union.

**What this buys.** The assembly has no soundness or completeness gap of its own: it is a
transformer that preserves both.

## 4. The dovetail is a genuine semi-decision (new this pass)

The first pass modelled the T layer by a fixed table of acceptance times in `{None, 1, 2}` with a
stage cap of 6. This pass models the schedule itself and proves the textbook facts.

**The schedule.** Machines `1..n` (here `n = 3`, for `B, P, O`). A witness is a finite string,
known by its code length `L`. A pair `(j, L)` either never accepts (`t = NEVER`) or accepts at a
time `t >= 1`. At stage `s` the schedule tests the machines `j <= min(n, s)` and the witnesses of
code length `L <= s` in shortlex order, runs each `s` steps, and returns the first pair found.

* `the_schedule_matches_its_specification_over_the_whole_instance_box`: over **every** instance
  (machines `1..3`, lengths `0..2`, times `{NEVER, 1, 2, 3}`), the schedule returns exactly the
  specification `_spec_first`: the stage is `min over accepted pairs of c = max(j, L, t)`, and the
  pair is the first in scan order among those with that `c`. So no accepted pair is starved and no
  rejected pair is returned. This is a finite model of the general lemma; the general proof is the
  next two theorems plus Lemma 1 of `t2-dovetail-semidecision`.
* `a_finite_accepted_pair_is_reached_by_the_sum_stage`: **for every triple of nonnegative reals**,
  a pair with machine `j`, length `L`, time `t` is tested by stage `j+L+t` (all three bounds hold).
  This is exhaustiveness, shown symbolically.
* `the_first_found_stage_is_at_most_three_times_the_halting_index`: **for every triple**, if `m` is
  at least each of `j, L, t` then `j+L+t <= 3 m`. This is the **corrected runtime bound**: the
  runtime is a computable function of the halting index `c(x) = max(j, L, t)` and the machine
  descriptions, **not** of the witness length alone.
* `runtime_is_not_a_function_of_witness_length_alone`: the negative half. Two starts whose shortest
  accepted witness has the same code length `0` have halting stages `1` and `3`.
* `the_dovetail_does_not_halt_if_no_pair_accepts`: with every machine never accepting, the schedule
  finds nothing. So the semi-decision gives no false halt.

## 5. Totality is exactly coverage (the obstruction, new this pass)

A start of `X` has a true kind in `{B, P, O}`; each kind's verifier has an acceptance time or
`NEVER`. `H_S` is soundness (an acceptance by verifier `K` forces `K` to be the true kind).

* `the_dovetail_halts_iff_some_verifier_accepts`: over every start and every acceptance table, the
  dovetail halts iff some verifier in the list accepts. This is halting, exactly.
* `under_soundness_the_halting_kind_is_the_true_kind`: with `H_S`, a halted answer is the true kind.
* `the_dovetail_is_total_on_a_sound_start_iff_its_kind_is_covered`: **for a sound start, the
  dovetail halts iff the true kind's verifier accepts.** This is the precise obstruction: the
  assembly layer is total on the sound starts of `X` **precisely when T3 holds**, so no smarter
  assembly closes `D`. The first pass said "conditional on T3"; this pass shows T3 is *necessary*,
  so the whole open weight is in T3 and nowhere in the assembly.
* `coverage_is_necessary_for_totality` and `soundness_is_necessary_for_correctness`: both halves of
  the necessity, by witness instances.
* `at_most_one_kind_accepts_under_soundness_and_disjointness`: with `H_S` and the disjointness
  `H_X`, at most one kind accepts, so the answer does not depend on the scan order.

## 6. A total verifier with an explicit operation bound (new this pass)

Format `F_B` (safe and bounded): a closed graph of rational size-cells. A cell is an interval
`[lo, hi]` of squared sizes (`0 < lo <= hi`); `succ` sends every cell to a cell; `start_cell` holds
the start. The verifier `verify_B` parses the witness and checks, in exact rational arithmetic:
every cell nonempty and positive; every successor in range; every cell's floor at least `d` and its
ceiling at most `Rmax`; the start's squared diameter inside the start cell.

* `the_verifier_is_total_over_the_whole_witness_box`: on every witness of the box and every
  rational start, the verifier returns a boolean; there is no partial case.
* `the_verifier_accepts_only_if_the_obligations_hold`: acceptance is exactly the format's
  obligations (floor, ceiling, start membership), read off the checks.
* `the_verifier_operation_count_is_bounded_by_the_cell_count`: the operation count is at most
  `4 + 7 k` for a `k`-cell witness. So "`V` accepts within `s` steps" is a total decidable
  predicate with an explicit bound — the T2 requirement "check each returned witness in finitely
  many operations".
* `a_rejected_witness_is_rejected_for_a_stated_reason`: non-vacuity; a bad floor, a bad ceiling and
  a start outside the cell are each rejected.

**What the verifier does not do.** It checks a *stated* cell graph; that the graph
over-approximates the flow is the **soundness** of the format, which is the named textbook step
`T2_textbook_checker_lemmas` (the Taylor recurrence J2, Picard-Lindelof J3, the interval inclusion
theorem J4, and the width recursion — `t2-finite-checkability-of-witnesses` section 8). The
verifier's totality and bound are proved here; the format's soundness is not.

## 7. The covered-strata decider (new this pass)

The combined method `M = (F route) || (dovetail over V_B, V_P, V_O)`. The `F` route is the
hit/escape dovetail, which halts on a start iff it is **not** in `X`
(`c4-t3-s3-l1-collapse-off-strata` Theorem 1); the `V` dovetail runs the certificate verifiers.

* `the_combined_method_decides_every_start_that_a_route_reaches`: over all 32 boolean start
  profiles, if the `F` route settles the start, or a verifier covers it, then `M` halts and returns
  the true fate (given the soundness of the route used). So the assembly **decides a real,
  non-empty set** — the covered strata — without T3; the rest is T3.

This is the "decide the covered strata, reduce the rest to T3" content of the strategy, and it
needs no Herman and no arithmetic of Zariski-dense starts.

## 8. The three-body flow layer, named (new this pass)

The method runs on the three-body flow. The layer is stated as three named facts, not proved here:

* **(flow-1) Chazy cover.** `X = B ⊔ P ⊔ O` by the limsup and liminf of the size. Proved
  (`r2-g9-t3-chazy-partition`) up to two textbook sorries (a connected half-line has one close
  pair; the Jacobi split of the energy). This is the cover of `Q`.
* **(flow-2) Computable flow.** On any finite horizon with a gap floor the flow is enclosed by a
  finite validated Taylor chain with an explicit bound, up to L1 and the width recursion
  (`t2-finite-checkability-of-witnesses` Theorems 1, 2, 6).
* **(flow-3) Two-quantifier escape.** The escape event and the final zero-speed escape are
  `Sigma_1` resp. `Pi_2` statements with computable witnesses (`r2-g9-t3-escape-two-quantifier`,
  `r2-g9-t3-effective-thresholds`). The **effective thresholds** are where the algorithm lives, and
  they are not proved here.

By `r2-g9-t3-coverage-reduction` Theorem A, T3 is the same as a program total on `X`; by
`c4-t3-s3-l1` Theorem 5, under reduced Herman on the level it is the arithmetic statement
`H0(M_c)`. So `T3 = (flow layer) ∧ (coverage core)`, and the coverage core is `H0(M_c)` / the
existence of a Zariski-dense rational start — the c4 hard core, owned elsewhere.

## 9. The nine cross-node implications

| Implication | Kind | Carried by |
| --- | --- | --- |
| `F1 & F2 & F3 => F` | AND | `general_theorem` parts 1-3 |
| `A & S & R & M => B` | AND | `b4-a-admission-*`, `s1/s2/r/m0/m1/m2-*` |
| `S1 & S2 => S` | AND | `s1-*`, `s2-*` (total reading) |
| `M0 & M1 & M2 => M` | AND | `m0-*`, `m1o-*`, `m2-*`; `M1` meets `H` |
| `P1 & P2 & P3 => P` | AND | `p1-*`, `p2-*`, `p3-*` |
| `O1 & O2 & O3 => O` | AND | `o1-*`, `o2-*`, `o3-*` |
| `T1 & T2 & T3 => T` | AND | sections 4-7; `t1/t2/t3-*` |
| `Q = B ∨ P ∨ O` | union | `r2-g9-t3-chazy-partition` |
| `D = F ∨ Q ∨ T` | union | the method split (Correction 1) |

`the_nine_assembly_implications` collects them; `the_total_method_is_assembled_from_the_nodes`
conjoins them with the dovetail, the verifier, the method and `R & M <=> BD`. Both rest only on the
named premises, so neither closes a node.

## 10. `R & M` iff bounded diameter, one margin

`r_and_m_are_equivalent_to_bounded_diameter`, machine-checked. Under `NOHIT` and the section
`S1 = 8 P/e`: a far turn has `R' = 0`, `R'' <= 0`, `R >= S1`; the margin is `u = E_pair - E`; `R`
is `RETURN`; `M` is `u >= u* > 0` at every far turn; `BD` is `R_n <= Dmax`.

* **Direction A (`BD => M`).** `a_diameter_bound_gives_the_common_margin`: from `u >= 104 B_k/(441
  R)`, `R <= Dmax`, `B_k >= B_min`, get `u >= u* = 104 B_min/(441 Dmax) > 0`. One margin, uniform.
* **Direction B (`R & M => BD`).** `a_common_margin_and_returns_give_the_diameter_bound`: from `u
  <= B_k/(R - r)`, `u >= u*`, `r <= P/e`, get `R <= P/e + B_max/u* = Dmax`. One `Dmax`, uniform.
* **Constants.** `the_margin_constants_are_what_the_leaves_say`: `104/441 = 8/9 - 32/49 > 0` and
  `275/686 < 345/343`.

Both directions use the same margin. The joins are `the_sandwich_joins` and
`bounded_diameter_returns`.

## 11. The H interface

The only external dependency of the assembly is node `M1` (the same inner pair on consecutive
trips). Outside `H` there is no common turn margin, and `M1` is open. `the_H_interface_for_M1`
states this as the single named external obligation `H_invariant_bound`; **nothing here imports an
H theorem**. Node `T3` coverage is independent of `H`.

## 12. What is shown, and what is not

| Piece | Status |
| --- | --- |
| Tree, assembler, soundness/completeness propagation, non-vacuity | **checked** |
| The schedule matches its specification over the whole instance box | **checked** (finite model) |
| Exhaustiveness and the runtime bound `<= 3 c(x)` | **proved** (symbolic, every triple) |
| Totality is exactly coverage (`D_X` total on `X` iff T3) | **proved** (exact iff) |
| The verifier is total, with operation bound `4 + 7 k` | **proved** (machine-counted) |
| The combined method decides every covered start | **proved** (composition) |
| `R & M <=> BD`, one margin | **proved** (arithmetic) |
| The nine implications as compositions | **proved** (tree + assembler) |
| `T1`; `T2` textbook + existence; `T3`; the two covers; the flow layer; the sandwich; RETURN-from-BD; the clearance; the H interface | **open** (named `sorry`) |

**Not shown.** `T1, T2, T3`; the covers `{E <= 0} = F ∪ Q` and `X = B ⊔ P ⊔ O`; the flow layer; the
sandwich; the five clearance rows; the H interface. **No node closes, no rational start is decided,
and the parent `what_is_left_is_open` stands.** `status = reduced`, `strict_closed = false`.
Nothing here weakens a theorem, widens a bound, drops a case, or treats a refutation as closure.

## 13. Checks

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b4-t-termination-assembly-total-method.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-t-termination-assembly-total-method.chem.py
uv run chemlean --evidence three_bodies/leaves/b4-t-termination-assembly-total-method.chem.py
uv run ruff check three_bodies/leaves/b4-t-termination-assembly-total-method.chem.py
uv run ruff format --check three_bodies/leaves/b4-t-termination-assembly-total-method.chem.py
uv run chemlean --sorries three_bodies/general_theorem.chem.py
```

Recorded exactly:

* `chemlean`: `not finished (39 theorems; resting 12 on sorry, 6 on assumptions)`, no error.
* `--sorries` lists exactly eleven direct sites: `T1_soundness_S_plus`, `T2_textbook_checker_lemmas`,
  `T2_existence_of_witnesses`, `T3_coverage`, `the_two_covers`, `the_sandwich_joins`,
  `bounded_diameter_returns`, `the_five_clearance_rows_and_lemma_U`, `the_three_body_flow_layer`,
  `the_H_interface_for_M1`, `what_is_left_for_the_total_method`. Twelve theorems rest on `sorry`
  (those eleven, and `the_total_method_is_assembled_from_the_nodes`).
* `--evidence`: the dovetail, verifier and assembly theorems rest on nothing but their own numbers.
  Six rest on their stated `given`s: the two symbolic dovetail facts
  (`a_finite_accepted_pair_is_reached_by_the_sum_stage`,
  `the_first_found_stage_is_at_most_three_times_the_halting_index`), the two margin directions
  (`a_diameter_bound_gives_the_common_margin`,
  `a_common_margin_and_returns_give_the_diameter_bound`), their composition
  (`r_and_m_are_equivalent_to_bounded_diameter`) and the top composition
  (`the_total_method_is_assembled_from_the_nodes`, which also rests on `sorry`). The named `sorry`s
  are as listed.
* `ruff check`: All checks passed. `ruff format --check`: already formatted.
* `uv run chemlean --sorries three_bodies/general_theorem.chem.py`: the parent is only run, never
  edited; its sole `sorry` is `what_is_left_is_open` at line 328.

No float run is used for any claim. `pytest` and the full checks belong to the final judge. No
chemlean file and no old leaf was edited; only the two files of this stem were written.
