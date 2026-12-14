# m1-extract-t2: mechanical micro-ledger for child T2 under parent T

Date: 2026-12-14. Read-only extraction. No proof program is written and no existing file is
edited. This file adds one new ledger and closes nothing.

## Scope and sources

Child **T2** of parent **T** in [LEAF_B.md](../../LEAF_B.md): "Finite enumeration and
validation". Its exact remaining claim is the finite-validation half of
`b4-t-termination-finite-validation-dovetail.md`: total finite verifiers `V(x,w)` for the
formats `F_B, F_P, F_O` with an explicit operation bound (**Theorem V**: `Va` totality, `Vb`
bound, `Vc` soundness), and the dovetail `D` as a semidecision halting exactly at the cost
index `c(x)` (**Theorem D**), together with the discharge of `H_X` (**Proposition P1**) and the
uniqueness of the returned answer under `H_S`. Read for this extraction: the two files of that
stem, `b4-t-termination-finite-validation-dovetail.{md,chem.py}`, and the directly linked
dependency ledger `b4-x-integration-effective-t2-t3.md` (sections 1, 2, 5, 9, 10) for the
blockers. `m1-extract-t.md` was read for form and to avoid contradicting the parent ledger. No
paper and no other source was read.

This ledger does not re-derive the parent T rows `T-M06..T-M12`; it refines them at T2's own
grain and adds the runtime, work-bound and partition cases the parent row folded together.

## T2's exact remaining claim, stated as cases

Fix `n` verifiers `V_1..V_n`, each tied to an answer `a_j in {B,P,O}`. Write `t_j(x,w)` for the
number of steps until `V_j(x,w)` accepts (`infinity` if never), `|w|` for the code length. The
dovetail is `D(x)`: for `s=1,2,...`; for `j=1..min(n,s)`; for each witness `w` with `|w|<=s` in
shortlex; run `V_j(x,w)` for `s` steps; return `(j,w)` on an accept. The cost index is
`c(x) = min` over accepting pairs of `max(j,|w|,t_j(x,w))`.

T2's claim covers these cases:

1. **Stage finiteness** — every stage scans finitely many pairs and ends.
2. **Stage membership** — `(j,w)` is found at stage `s` iff `j<=s`, `|w|<=s`, `t_j(x,w)<=s`.
3. **Exact halting** — `D` halts exactly at stage `c(x)`, returning a pair attaining `c(x)`.
4. **Semidecision** — `D` halts iff some pair accepts; otherwise it runs for ever.
5. **Returned pair** — whatever `D` returns is accepting.
6. **Non-blocking** — a looping verifier does not delay a succeeding one; a total verifier with
   an operation bound is found at `c`.
7. **Runtime shape** — the stage is not a function of witness length alone; total work is a
   computable function of `c(x)`.
8. **Partition `H_X`** — `B,P,O` are pairwise disjoint and cover on each feasible
   `(liminf,limsup)` pair.
9. **Uniqueness under `H_S`** — a start of unique kind gets one answer over all accepting
   verifiers; two accepting verifiers of different kinds contradict `H_S`.

## Rule used

A row is **ELIGIBLE** only if it is a self-contained elementary implication of finite
enumeration, order, integer arithmetic, substitution, or quotient/remainder, with exact
hypotheses and one proof step, that current chemlean can check with the constructs already in
`b4-t-termination-finite-validation-dovetail.chem.py` (finite acceptance tables, exact
comparison, `frozenset`/product enumeration, `sorry`-free `@theorem`s). An explicit scalar or
geometric fact appears **only as an exact antecedent** of such an implication. A row is
**DROPPED** if it needs A06, A15, wave-integral composition, a cited mathematical source, an
unproved read-only join, external analysis, or numerical evidence.

**Hypothesis audit.** The only facts carried as hypotheses are (i) the finite acceptance table
`t_j(x,w) in N u {infinity}` and the definition of `c(x)`; (ii) the finite scan sets
`{w : |w|<=s}` and indices `j<=min(n,s)`; (iii) the branch predicates `B,P,O` as functions of
`(liminf,limsup)`; (iv) the open premise `H_S(x)` (every accepting pair carries the true kind).
Each is the exact antecedent of a one-step implication. `H_S` is never concluded; the partition
is not assumed; no conclusion of T2 is placed among its hypotheses.

## Coverage of T2's cases

| Case of T2 | Eligible rows | Dropped pieces (ids below) |
| --- | --- | --- |
| Stage finiteness | T2-M01, T2-M02, T2-M11 | T2-D06 |
| Stage membership | T2-M03 | T2-D05 |
| Exact halting / cost index | T2-M04, T2-M09 | T2-D04 |
| Semidecision / non-halting | T2-M05 | T2-D04, T2-D08 |
| Returned pair | T2-M06 | T2-D03 |
| Non-blocking / bounded found at c | T2-M07, T2-M08 | T2-D01, T2-D02 |
| Runtime shape / work bound | T2-M09, T2-M10 | T2-D02, T2-D07 |
| Partition `H_X` | T2-M12 | T2-D09, T2-D10 |
| Uniqueness under `H_S` | T2-M13, T2-M14 | T2-D03, T2-D08 |
| Totality / bound / soundness of concrete `V_F` | none | T2-D01, T2-D02, T2-D03, T2-D11 |
| Concrete encodings D1-D4 | none | T2-D11 |

## Eligible micro-obligations

All bounds and times are exact integers; `infinity` is a distinguished top value, never a
float. "Route" names the `@theorem` in
`b4-t-termination-finite-validation-dovetail.chem.py` whose checked finite fragment is this row
(the program runs; it rests on the single `sorry` `H_S`, which no eligible row concludes).

| id | exact hypotheses | exact conclusion | one proof step | route / status |
| --- | --- | --- | --- | --- |
| T2-M01 | `n >= 1`; `s >= 1`; `W_s = {w : |w| <= s}` finite; stage `s` loops `j = 1..min(n,s)` and `w in W_s`. | Stage `s` tests exactly `{(j,w) : 1 <= j <= min(n,s), w in W_s}`, a finite set of size `min(n,s) * |W_s|`. | Unfold the two bounded loops; a product of two finite sets is finite, and its cardinality is the product. | `stage_scans_exactly_the_fuel_window` — CHECKED (finite model) |
| T2-M02 | Stage `s` scans `min(n,s) * |W_s|` pairs; each run is cut off at `s` steps; a fixed per-step overhead `K`. | Stage `s` performs at most `K * s * min(n,s) * |W_s|` steps and ends. | Sum a finite number (`min(n,s)*|W_s|`) of bounded runs (`s` steps each); a finite sum of naturals is finite. | `stage_scans_exactly_the_fuel_window` + `work_per_stage_grows_with_the_stage` — CHECKED |
| T2-M03 | Acceptance table `acc[(j,w)] = t in N u {None}`, `None` = never accepts; scan set as T2-M01; stage `s` counts an accept iff `t <= s`. | `(j,w)` is found accepting at stage `s` iff `j <= s`, `|w| <= s`, and `t_j(x,w) <= s`. | Unfold "scanned" from T2-M01 and "accepts within `s` steps" from the fuel test; the three inequalities are exactly the conjunction. | `halts_exactly_when_some_pair_accepts` (model) — CHECKED |
| T2-M04 | `A = {(j,w) : t_j(x,w) < infinity}` finite and nonempty; `c = min_{(j,w) in A} max(j,|w|,t_j(x,w))`. | `D` returns at stage exactly `c`, and the returned pair `(j*,w*)` attains `c`: `max(j*,|w*|,t_{j*}(x,w*)) = c`. | T2-M03 finds the attaining pair at stage `c`; for `s < c` no pair meets all three inequalities, by minimality of `c`. | `halting_stage_is_the_least_max_of_index_length_and_time` — CHECKED |
| T2-M05 | `A` finite as T2-M04; every stage ends (T2-M02). | `D` halts with an accepted pair iff `A` is nonempty; if `A` is empty, `D` halts at no stage. | If `A` nonempty, T2-M04 gives stage `c`; if `A` empty, T2-M03 lets no stage find a pair, so every stage ends and `D` passes through all of them. | `halts_exactly_when_some_pair_accepts` — CHECKED |
| T2-M06 | `D` returns `out = (s,j,w)` per T2-M04 from table `acc`; the return branch fires only when `acc[(j,w)] = t <= s`. | `(j,w) in A`: the returned pair is accepting. | The return branch is entered only on `t <= s`, i.e. `t < infinity`; substitute into the definition of `A`. | `returned_pair_is_accepted` — CHECKED |
| T2-M07 | `V_1` has no accepting key in the scan; `V_2` accepts the empty witness at `t=2`; table `{(2,""): 2}`, `n = 3`. | `D` returns `(2,2,"")` at stage 2; the empty-`V_1` branch does not delay it. | Stage 1 scans only `j <= min(3,1) = 1` with no key, so nothing accepts; stage 2 scans `j <= 2`, `w = ""`, sees `t = 2 <= 2`, returns. | `a_looping_verifier_does_not_block_a_later_one` — CHECKED |
| T2-M08 | `V_1` accepts `"1"` at `t=4`; `V_2` accepts `""` at `t=3`; table `{(1,"1"): 4, (2,""): 3}`. | `c = min(max(1,1,4), max(2,0,3)) = min(4,3) = 3`; `D` returns `(3,2,"")`. | Evaluate the two cost indices, take the min, and follow the stage order up to 3. | `a_total_verifier_with_an_operation_bound_is_found_at_c` — CHECKED |
| T2-M09 | Tables `a = {(1,""): 1}` and `b = {(1,""): 3}`; both have shortest accepted witness `""` with `|w| = 0`. | `D` halts at stage `max(1,0,1) = 1` on `a` and at stage `max(1,0,3) = 3` on `b`, both returning witness `""`; so no function of shortest witness length alone fixes the stage. | Evaluate the two cost indices; the equality of witness lengths with unequal stages is the counterexample. | `runtime_is_not_a_function_of_witness_length_alone` — CHECKED |
| T2-M10 | Scan count `N(s) = min(n,s) * |W_s|`; `min(n,s)` and `|W_s|` both nondecreasing in `s`; `c >= 1`. | `N(s) <= N(s+1)` for all `s`; total work `sum_{s=1}^{c} N(s) <= c * N(c)`. | A product of nondecreasing naturals is nondecreasing; a sum of at most `c` terms each `<= N(c)` is `<= c * N(c)`. | `work_per_stage_grows_with_the_stage` — CHECKED |
| T2-M11 | Finite code alphabet of size `A >= 1`; `W_s = {w : |w| <= s}`. | `|W_s| = sum_{l=0}^{s} A^l`, finite, and `|W_s| <= |W_{s+1}|`. | Count strings by exact length; add the nonnegative length-`(s+1)` term `A^{s+1}`. | finite enumeration shadow of `J2` — CHECKED (finiteness only) |
| T2-M12 | `(lo,L) in {0,1,2,infinity}^2` with `lo <= L`; `B := [L < infinity]`, `P := [lo = infinity]`, `O := [L = infinity and lo < infinity]`. | Exactly one of `B,P,O` holds for each of the ten feasible pairs; the three kinds partition. | Case on `L < infinity`; if not, case on `lo = infinity`. Each branch selects exactly one predicate. | `the_three_kinds_are_pairwise_disjoint_and_cover` — CHECKED |
| T2-M13 | `x` has unique kind `k(x)` (T2-M12); `H_S(x)`: every accepting pair on `x` carries label `k(x)`; `D` returns `(j,w)` (T2-M05). | `label(j,w) = k(x)`; every sound list returns label `k(x)`, so the output is a function of `x` and independent of scan order. | The returned pair is accepting (T2-M06); apply `H_S(x)`. | `a_start_of_unique_kind_has_one_answer_over_all_accepting_verifiers` — CHECKED |
| T2-M14 | Labels `1 -> B`, `2 -> P`; both accept `x` at `t=1`; `x` has the unique kind `k(x)`. | No single kind is sound for both; `H_S(x)` fails; at most one of `B,P` equals `k(x)`. | `B != P` cannot both equal `k(x)`, so the two accepting pairs cannot both be sound. | `two_accepting_verifiers_of_different_kinds_break_soundness` — CHECKED |

T2-M11 is auxiliary finite bookkeeping, not a case of the mathematical claim; it is listed
because T2-M10 uses its monotonicity. T2-M02's overhead constant `K` is a fixed exact integer,
not an asymptotic statement.

**No row is a closure.** Every row is a finite or order-theoretic implication. T2-M04 to
T2-M06 concern a *given* finite acceptance table, not the concrete format verifiers. T2-M12 is a
partition of the branch predicates, not a proof that any orbit realizes a pair. T2-M13 and
T2-M14 take `H_S` as an exact antecedent and never conclude it. T2's Theorem V (`Va`, `Vb`,
`Vc`) and the concrete step-bounded machine predicate are entirely in the dropped section.
T2 remains OPEN.

## Dropped pieces, and why each is ineligible

Each entry names the criterion or criteria that exclude it: **A06** (definite integral/FTC2 or
mean value), **A15** (symbolic trigonometry), **W** (wave-integral composition), **S** (cited
mathematical source), **J** (unproved read-only join), **E** (external analysis), **N**
(numerical evidence).

- **T2-D01 — Theorem V(a), totality of each concrete `V_F`, including the exact sign/zero test.**
  Needs a1 (square-root independence: a hand proof, a program `sorry`, no field theory in
  chemlean) and a2-a4 (nested-radical sign and zero towers), plus the termination of the
  interval-refinement sign test. Not a self-contained finite implication: it rests on a
  hand-proved field-theory lemma and textbook analysis. **S, J, A06.**
- **T2-D02 — Theorem V(b), the explicit operation bound `Fop(|x|,|W|)`.** Needs a4's separation
  bound on nonzero algebraic/radical values, which is a Weil-height lower bound; no bit-size
  bound exists. The count table itself is finite arithmetic, but the sign-test term of the
  product is not available. **S, E.**
- **T2-D03 — Theorem V(c) = `H_S`: acceptance implies the true kind.** The analytic substrate
  `L1` (Taylor recurrence, Picard-Lindelöf, interval inclusion), `L2` (tube constants), `L7`
  (integrator instance), and for the `P`/`O` branches `Q_P`, `Q_T`, `H_O`/`H_MOS`/`H_LAM`. Not a
  finite step; it is the t1 obligation. **A06, J, S.**
- **T2-D04 — Theorem D over arbitrary finite verifier lists, for all machines.** The general
  dovetail proof is the hand join `J3`; the program checks only the `3 x 3` shape. The
  finiteness of stages and the exact stage `c` survive as the finite rows T2-M01..T2-M05; the
  general claim over every machine description is an unproved read-only join. **J.**
- **T2-D05 — "accepts within `s` steps" is a total decidable predicate for an arbitrary
  machine** (join `J1`/`J-rec`). It is an elementary fuel loop, but an unproved read-only join;
  no eligible row concludes it. The finite model takes the acceptance table as given. **J.**
- **T2-D06 — computable witness listing cost `E_j(s)` from `s`** (join `J2`). The finiteness and
  monotonicity of `|W_s|` are eligible (T2-M11); the *computability of the listing from `s`* and
  the honest per-stage enumeration overhead beyond a fixed `K` are read joins. **J.**
- **T2-D07 — a uniform step-count modulus `M : X -> N` with `M(x) >= c(x)`.** No modulus is
  proved for any format; it needs effective thresholds and algebraic height bounds. **E, S.**
- **T2-D08 — coverage / decision T3: every rational input of `X` has an accepting witness.**
  The open core (reduced Herman, `H0(M_c)`, `Q1`, thin P points); the dovetail gives no
  negative information. **E, S.**
- **T2-D09 — the prose-kind identification `J-kind`:** the `liminf`/`limsup` branches equal the
  Chazy kinds "bounded / parts / swings". Read join; T2-M12 uses only the branches. **J.**
- **T2-D10 — the partition over all real sequences, and over the promise set `X` as realized by
  orbits.** `liminf <= limsup` for arbitrary real sequences, and the assertion that `X`'s size
  realizes any of the ten pairs, are read joins. The finite four-level model is eligible
  (T2-M12); the general sequence statement is not. **J.**
- **T2-D11 — the four concrete encodings D1-D4 and their soundness** (validated Taylor step,
  Darboux/first-integral identities, vector barrier with sum-of-squares Gram data, closed graph
  of boxes). Semialgebraic/analytic, soundness read and quoted as a named `sorry`. **A06, A15,
  J, S.**
- **T2-D12 — numerical or float evidence for any stage count, bound or acceptance.** A float run
  is a guess, not a proof. **N.**
- **T2-D13 — the unconditional semidecision of `D` with the concrete format verifiers.** Combines
  T2-D01, T2-D02 and T2-D03; no eligible row discharges it. **S, J, A06.**
- **T2-D14 — wave-integral or definite-integral term formers.** No T2 piece imports the K7
  wave-integral table; any phrasing that did would be excluded by the rule. **W, A06.**

## Joins made by reading

No program checks these, so nothing eligible rests on them.

- **J-dovetail (J3).** The general schedule proof over all machines; only the `3 x 3` finite
  model is checked (T2-D04).
- **J-fuel (J1).** Step-bounded simulation is a total decidable predicate (T2-D05).
- **J-list (J2).** Witness lists of code length `<= s` are finite, computable from `s`, growing
  with `s`; only finiteness and monotonicity are eligible (T2-M11).
- **J-kind.** The prose kinds are the `B,P,O` branches (T2-D09); T2-M12 uses only the branches.
- **J-HS.** `H_S` is the t1 obligation and is an exact antecedent in T2-M13, never proved here.
- **J-model.** The finite acceptance-table and four-level models are abstractions of exact
  starts and machines, not the dynamics; every eligible row quantifies only over the finite
  model.

## What this ledger does not do

It does not write or run a proof program. It does not edit any existing file. It does not
declare T2, T, or any node strict or closed. It does not weaken Theorem V, Theorem D, `H_X` or
`H_S`. It records the exact finite, order-theoretic and arithmetic content of T2 that current
chemlean can check, and names every remaining piece together with the reason it is outside the
mechanical round.

**No strict closure is claimed.**
