# m1-extract-t1: mechanical micro-ledger for child T1

Scope. Child **T1** ("Every accepted certificate implies its stated answer") of parent **T** in
[`LEAF_B.md`](../../../LEAF_B.md), as carried by the leaf
[`b4-t-termination-soundness-ledger.md`](b4-t-termination-soundness-ledger.md) and its program
[`b4-t-termination-soundness-ledger.chem.py`](b4-t-termination-soundness-ledger.chem.py). The
directly linked dependency read to locate the blocker is
[`b4-x-integration-verifier-ledger.md`](b4-x-integration-verifier-ledger.md) section 1 and the
T1/T2 rows of `LEAF_B.md`; the witness-format source
[`t2-finite-checkability-of-witnesses.md`](t2-finite-checkability-of-witnesses.md) is referred to
but not re-derived here.

Exact claim. For each composite `V_k`, `k in {B, P, O}`: for every exact start `x` with
`E(x) < 0` and every finite witness `w`, if `V_k(x, w) = accept(k)` then `x in X` and
`kind(x) = k`. Equivalently `S+(V_k) = S(V_k) and C(V_k)`. In the leaf's decomposition the finite
part of this claim is the set algebra of `sigma` (format soundness), `alpha` (the assembly), and
`S+`; the open part is `sigma(V_j)` for the repo's three composites.

Method. Every eligible row is one self-contained finite-set or finite-order implication with an
explicit antecedent and a single proof step that current chemlean checks by finite membership,
intersection, subset or enumeration. No cited paper, no A06, no A15, no wave-integral
composition, no read-only join, no external analysis, and no numerical evidence enters an
eligible row. A physical reading that only *identifies* a checked finite relation with the flow
or with a repo component is in the dropped section, never in the antecedent of a row. No desired
conclusion is placed among a row's hypotheses.

Notation. `U = {B0, P0, O0, H1, E0, Z0}`; `GOOD[B] = {B0}`, `GOOD[P] = {P0}`,
`GOOD[O] = {O0}`, `X = GOOD[B] cup GOOD[P] cup GOOD[O]`. A composite has components `i` with
accept set `A_i` (starts on which `i` accepts some witness) and claimed property `Q_i`; the
composite's accepted set is `A = cap_i A_i`. Then
`sigma = forall i, A_i subset Q_i`; `alpha = (cap_i Q_i) subset GOOD[k]`;
`S+ = A subset GOOD[k]`; `EX = GOOD[k] subset A`.

Status words. **CHECKED** = the cited theorem in the leaf program already proves the row in this
exact form. **CHECKABLE** = no separate theorem, but the row follows by the stated one-step
argument from the listed antecedents with current chemlean constructs. No row closes T1, and no
strict closure is claimed.

## 1. Eligible obligations, dependency order

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
|---|---|---|---|---|---|
| T1-00 | none | `U`, `GOOD`, `X` as in Notation; `HITS = {H1}` | `GOOD[B]`, `GOOD[P]`, `GOOD[O]` are pairwise disjoint and union `X`; `X cap HITS = emptyset`; `H1, E0, Z0 notin X` | finite membership check on six named states | CHECKED (`the_state_model_separates_the_promise_the_hit_the_escape_and_positive_energy`) |
| T1-01 | none | `A_1 subset Q_1`, `A_2 subset Q_2` | `A_1 cap A_2 subset Q_1 cap Q_2` | both sides: `x in A_1 cap A_2` gives `x in A_1 subset Q_1` and `x in A_2 subset Q_2`, hence `x in Q_1 cap Q_2` | CHECKABLE (two-component instance of T1-02) |
| T1-02 | T1-01 | `forall i in I, A_i subset Q_i` | `cap_i A_i subset cap_i Q_i` | element chase: `x` in the left is in every `A_i`, hence in every `Q_i` | CHECKABLE (finite intersection monotonicity) |
| T1-03 | T1-02 | `forall i, A_i subset Q_i`; `cap_i Q_i subset GOOD[k]` | `cap_i A_i subset GOOD[k]` | transitivity of `subset`: `cap_i A_i subset cap_i Q_i subset GOOD[k]` | CHECKED (`the_soundness_decomposes_into_format_soundness_and_the_assembly`) |
| T1-04 | none | `GOOD[B]={B0}`; `A_1={B0,H1}`, `Q_1={B0}`; `A_2={B0,H1,P0}`, `Q_2={B0,P0}` | `(Q_1 cap Q_2) subset GOOD[B]` and `A_1 not subset Q_1` and `(A_1 cap A_2) not subset GOOD[B]` | compute `Q_1 cap Q_2 = {B0}`; `H1 in A_1 \ Q_1`; `H1 in A_1 cap A_2 \ GOOD[B]` | CHECKED (`the_assembly_alone_does_not_give_soundness_the_previous_reductions_hypotheses`) |
| T1-05 | none | `A = emptyset`; `GOOD[k] != emptyset` for each `k in {B,P,O}` | `S+(V_k)` holds for every `k`; `EX(V_k)` fails for every `k` | `emptyset subset GOOD[k]` is vacuous; `GOOD[k] not subset emptyset` since `GOOD[k]` is nonempty | CHECKED (`the_reject_all_verifier_has_soundness_and_no_completeness`) |
| T1-06 | none | `A = U`; `H1 in U` and `H1 notin GOOD[k]` for each `k in {B,P,O}` | `EX(V_k)` holds for every `k`; `S+(V_k)` fails for every `k` | `GOOD[k] subset U`; `U not subset GOOD[k]` because `H1 in U \ GOOD[k]` | CHECKED (`the_accept_everything_verifier_has_completeness_and_no_soundness`) |
| T1-07 | T1-05, T1-06 | `U`, `GOOD`, kinds `{B,P,O}` | the set of pairs `(S+(A,k), EX(A,k))` over all `A subset U`, `k in {B,P,O}` equals `{(T,T),(T,F),(F,T),(F,F)}` | four witnesses: `A=GOOD[k]` gives `(T,T)`; `A=emptyset` gives `(T,F)`; `A=U` gives `(F,T)`; `A={P0}` with `k=B` gives `(F,F)` | CHECKED (`soundness_and_completeness_are_independent_over_every_verifier`) |
| T1-08 | none | `GOOD[B]={B0}`; `A_conf=Q_conf={B0,H1}`; `A_floor=Q_floor={B0,P0,O0}`; `A_support=U`, `Q_support={B0}` | `not (A_support subset Q_support)` and `cap_i A_i = {B0} subset GOOD[B]` | compute `{B0,H1} cap {B0,P0,O0} cap U = {B0}`; `U not subset {B0}` | CHECKED (`a_redundant_unsound_support_component_does_not_break_soundness`) |
| T1-09 | none | `GOOD[B]={B0}`; `A_conf={B0,H1}`, `Q_conf={B0}`; `A_floor={B0,H1,P0,O0}`, `Q_floor={B0,P0,O0}` | `(Q_conf cap Q_floor) subset GOOD[B]` and `A_conf cap A_floor = {B0,H1} not subset GOOD[B]`, with `H1` in that intersection | compute `Q_conf cap Q_floor={B0}` and `A_conf cap A_floor={B0,H1}`; `H1 notin GOOD[B]` | CHECKED (`an_unsound_conclusion_asserting_component_breaks_soundness`) |
| T1-10 | none | `Q_assert subset GOOD[k]`, `Q_support subset U` | `Q_assert cap Q_support subset GOOD[k]` | `x in Q_assert cap Q_support` implies `x in Q_assert subset GOOD[k]` | CHECKED (`the_assembly_of_each_composite_is_carried_by_its_conclusion_asserting_property_alone`) |
| T1-11 | none | `L, M in {finite, infinite}` ordered by `finite < infinite`; `L <= M` | `not (M = finite and L = infinite)` | two-element order: `M = finite` and `L <= M` force `L = finite` | CHECKABLE (finite order) |
| T1-12 | T1-11 | feasible patterns `P = {(finite,finite),(infinite,finite),(infinite,infinite)}`, `p=(M,L)` | `confinement(p)=p[0]` holds exactly at `(finite,finite)`; `swings(p)=(not p[0]) and p[1]` exactly at `(infinite,finite)`; `departure(p)=not p[1]` exactly at `(infinite,infinite)` | evaluate the three predicates on the three patterns | CHECKED (`each_composites_kind_is_forced_by_one_asserting_property_among_the_feasible_fates`) |
| T1-13 | none | `GOOD[B]={B0}`; `Q_floor={B0,P0,O0}`; `A_val={B0,P0,O0}`; `A_osc={B0,P0,O0,H1}`; `A_conf={B0,H1}` | `(A_conf cap A_val) subset GOOD[B]` and `A_osc not subset Q_floor` and `(A_conf cap A_osc) not subset GOOD[B]` | compute intersections `{B0}` and `{B0,H1}`; `H1 notin Q_floor` and `H1 notin GOOD[B]` | CHECKED (`the_osculating_floor_format_breaks_clearance_and_so_soundness`) |
| T1-14 | T1-03, T1-13 | `A_floor = Q_floor`, `A_conf subset Q_conf`; `Q_conf cap Q_floor subset GOOD[B]` | `S+(V_B)` holds under the validated-floor data | `sigma` holds from the two subset hypotheses, then T1-03 gives `cap_i A_i subset GOOD[B]` | CHECKABLE (application of T1-03) |

## 2. Coverage of the child's claim

- **Statement and decomposition.** T1-03 is the exact implication `sigma and alpha => S+`; T1-01
  and T1-02 are its set-theoretic engine. T1-04 shows `alpha` alone is insufficient, so `sigma`
  is a genuine separate obligation. These rows are the whole finite content of "acceptance implies
  the stated answer", once `A_i`, `Q_i`, `GOOD[k]` are supplied.
- **Reject / accept extremes.** T1-05 and T1-06 give the two vacuous verifiers; T1-07 collects the
  four `(S+, EX)` pairs. Together they show soundness is independent of the existence half. They
  do not assert anything about the repo's composites.
- **Support versus conclusion.** T1-08 shows a redundant unsound support component preserves
  `S+`; T1-09 shows an unsound conclusion-asserting component destroys it; T1-10 shows `alpha` is
  carried by the asserting property alone. So the finite residual is exactly the format soundness
  of the conclusion-asserting and floor components.
- **Fates.** T1-11 is the pure two-element order fact (no `(limsup finite, liminf infinite)`);
  T1-12 is the finite predicate table of the three feasible patterns. The physical
  identification of these patterns with `B, P, O` is dropped (D06).
- **Floor.** T1-13 is the conditional finite failure of `S+` for an accept set
  `{B0,P0,O0,H1}` larger than `Q_floor`; T1-14 is the conditional success for
  `A_floor = Q_floor`. The physical claim that the repo's osculating `S1` has the former accept
  set, and that a real `H1` exists, is dropped (D03).
- **Capstone.** The general implication T1-03 is eligible. Its instantiation to the repo's three
  composites needs `sigma(V_j)`, which is dropped (D01/D08); no eligible row asserts `S+(V_j)`
  for a repo composite.

## 3. Dropped pieces and why each is ineligible

**D01 — `sigma(V_j)` for the repo's three composites.** The leaf's one remaining `sorry`
(`the_residual_of_soundness_is_the_witness_format_not_the_seven_true_orbit_classes`). It is
supplied by `t2-finite-checkability-of-witnesses` Theorems 1 to 4 (cited mathematical source,
resting on three textbook sorries: Taylor recurrence, Picard-Lindeloef, interval arithmetic) and
its J6 (that the repo's integrator is an instance of the scheme) is unshown. Cited source plus an
unproved read-only join. This is the sole blocker; no eligible row reproduces it.

**D02 — Component-to-verifier split and claimed properties (J-ledger).** That
`V_STAY = A,S1,S2,R,M0,M1,M2`, `V_PARTING = P1,P2,P3`, `V_SWINGING = O1,O2,O3`, and which
property each asserts, is a reading of `t1-hypothesis-ledger` and
`b4-x-integration-verifier-ledger` section 2. Unproved read-only join; the program does not
re-derive it. Only the abstract finite rows survive.

**D03 — Osculating bound positive at `H1`; `H1` is a real confined-but-hitting start (J-osc).**
That the `S1` bounds are for the osculating ellipse with no bound to the true flow, and that a
real `E<0` bounded start exists whose gaps dip below `d`, is external dynamics read from
`t1-hypothesis-ledger` section 5 and the `H1` model. Read-only join; only the conditional finite
row T1-13 is eligible.

**D04 — `NOHIT(x,d)` is `r12,r13,r23 >= d` for all `t >= 0` (J-nohit).** Definitional read-only
join from `the_end_state.chem.py` line 11 and `negative_energy_tree.chem.py` line 9. The all-time
quantifier ("its whole relevant future") is not a finite statement. Ineligible.

**D05 — `X = B |_| P |_| O` (Chazy partition, J-chazy).** Cited mathematical source
`r2-g9-t3-chazy-partition`, read through another leaf. The partition of the promise set is not
re-derived here; only the finite kind bookkeeping T1-00 survives.

**D06 — Dynamical reading of the fate table.** That `confinement`, `swings`, `departure`
correspond to `B, P, O` and that `(limsup finite, liminf finite)`, `(infinite, finite)`,
`(infinite, infinite)` are the physical fates is a real-analysis/dynamics reading (Chazy plus
`liminf <= limsup`). Read-only join. Only the pure order fact T1-11 and the finite predicate table
T1-12 are eligible.

**D07 — "Exclusion of a positive-speed escape is automatic for B and O".** Relies on identifying
positive-speed escape with growth of the size and on `liminf` finite. Physical/read-only reading;
ineligible.

**D08 — The composite conclusion `S+(V_j)` for the repo's three verifiers.** Depends on D01, D02
and D03. No eligible row asserts it; T1-03 is only the general conditional implication.

**D09 — Energy-sign and `E(x) < 0` handling.** The sign decision for exact starts is not stated or
proved in these two files; it belongs to the F1 line. External to this leaf.

**D10 — The seven true-orbit classes `L, K, Rt, Z, E, W, C`.** Their content and statuses are a
reading (J-ledger); they are the completeness side (T3), not this child's finite soundness rows.
The leaf's independence theorems (T1-05 to T1-07) use only abstract accept sets.

**D11 — Floor rows `M0.FLOOR_TAIL`, `P3.FLOOR_TAIL`, and the clearance class `C`.** Which rows are
floors and that they are clearance is a read of the component ledger, not a finite implication.

**D12 — Dovetail applicability (J-dovetail).** That the method needs exactly `S+` and disjointness
of answers is taken from `t2-dovetail-semidecision`, read. Cited source/read-only join.

**D13 — T1's prose clauses "hypotheses refer to this exact input" and "conditional statements
require independent proofs of their conditions".** These name a property of the verifier code and
an identification with the input; not a finite implication and not checked by any program.

**D14 — State model as an abstraction of exact starts (J-model).** That the six states faithfully
abstract the cases `S+` quantifies over is a read-only join; only the finite bookkeeping T1-00 is
eligible.

**D15 — Numerical evidence.** None is used in the source files; every number there is an exact
fraction or integer. No row rests on a float run, and none is admitted.

**A06, A15, wave-integral composition.** The source leaf and program contain no obligation
depending on A06, A15, or wave-integral composition. No eligible row uses them; nothing is dropped
for these reasons beyond the absence noted here.

## 4. What is claimed

Nothing here closes T1, closes the parent T, or decides any rational start. The 15 rows are
exactly the eligible mechanical obligations: finite set algebra, finite order, and finite
enumeration. The single remaining blocker `sigma(V_j)` is D01, ineligible on the source grounds
above, and the conditional capstone is D08. `strict_closed` is not claimed. No proof program is
written and no existing file is edited.
