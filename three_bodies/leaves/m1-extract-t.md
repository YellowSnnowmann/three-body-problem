# m1-extract-t: mechanical micro-ledger for child T under parent D

Date: 2026-12-14. Read-only extraction. No proof program is written and no existing file is
edited. This file adds one new ledger and closes nothing.

## Scope and sources

Child **T** of parent **D** in [LEAF_B.md](../../LEAF_B.md): "Combine sound certificates with a
proof of termination." Its three children are T1 (every accepted certificate implies its stated
answer), T2 (finite enumeration and validation) and T3 (coverage of every remaining rational
input). Read for this extraction: `LEAF_B.md`; the directly linked T dependency leaves
`b4-t-termination-soundness-ledger.md` (T1), `b4-t-termination-finite-validation-dovetail.md`
(T2/T3) and `b4-t-termination-coverage.md` (T3); and `K7-MICRO-LEDGER.md` for form only. The
inventory `m1-micro-inventory.md` supplied the child list. No other mathematical source was read.

## The exact remaining claim

Fix exact rational starts, `G = 1`, hit distance `d > 0`, and the promise set `X` of LEAF_B
(negative energy, no hit, no positive-speed escape). Write `kind(x) in {B,P,O}` for the bounded,
parting and swinging branches, and `V_j(x,w)` for a verifier on a start and a finite witness.
Let `D` be the dovetail of the verifier list.

**T's claim (the remaining claim).** Assume

- **(T1)** every pair accepted by any `V_j` on any `x` carries the true `kind(x)`;
- **(T2)** each returned witness is checked in finitely many operations, and the dovetail `D`
  runs every search by code length and running time so that no branch waits on a failed search;
- **(T3)** for every rational input of `X` at least one valid certificate exists.

Then for every rational input of `X`, `D` halts in finitely many operations and returns the true
kind.

The ledger below splits T into its cases T1, T2, T3 and its assembly. A row is **ELIGIBLE** only
if it is a self-contained finite implication of set algebra, order, integer arithmetic,
substitution or quotient/remainder that current chemlean can check (the existing @theorem blocks
listed in the route column already check the same finite claims by exact finite search). A row
is **DROPPED** if it needs A06 (definite integral/FTC2), A15 (symbolic trigonometry), the
wave-integral composition, a cited mathematical source, an unproved read-only join, external
analysis, or numerical evidence. No desired conclusion is placed among the hypotheses. Explicit
finite hypotheses are used only where they are the exact antecedents of a one-step implication.

**Hypothesis audit.** The only facts carried as hypotheses are (i) finite set memberships and
inclusions (`A_i <= Q_i`, `alpha`), (ii) the finite acceptance-time table and the definition of
`c(x)`, (iii) the branch predicates `B,P,O` as functions of `(liminf, limsup)`, and (iv) the
three explicitly named open premises `S`, `D`, `C` in the assembly row. Each is an exact
antecedent of a one-step implication. The derivations of `sigma` from the concrete formats, of
the Chazy trichotomy, and of coverage are not assumed anywhere; they are dropped below.

## Coverage of the claim's cases

| Case of T | Eligible rows | Dropped pieces (ids below) |
| --- | --- | --- |
| T1 soundness | T-M01 to T-M05, T-M11, T-M12 | T-D01, T-D02, T-D03, T-D15, T-D18 |
| T2 finite validation | T-M06 to T-M10 | T-D04, T-D05, T-D06, T-D07, T-D19 |
| T3 coverage | T-M13 to T-M15 (finite shadow only) | T-D08, T-D09, T-D10, T-D11, T-D12, T-D13, T-D14 |
| T combine | T-M16 | T-D18, T-D19, T-D20 |
| Cross-cutting exclusions | none | T-D16 (wave integral), T-D17 (numerical) |

## Eligible obligations (dependency order)

Definitions used below. `U` is a finite set of states. For a composite verifier `V_k`,
component `i` has accept set `A_i <= U` and claimed-property set `Q_i <= U`; `GOOD[k] <= U` is
the set of starts of the promise set with kind `k`. Then `sigma` is `A_i <= Q_i` for every `i`,
`alpha` is `(intersection_i Q_i) <= GOOD[k]`, and `S+(V_k)` is `(intersection_i A_i) <= GOOD[k]`.
`D` scans stage `s = 1,2,...` over indices `j <= min(n,s)` and witnesses `|w| <= s`, running
`V_j(x,w)` for `s` steps; `A = {(j,w) : t_j(x,w) < infinity}` and
`c(x) = min_{(j,w) in A} max(j, |w|, t_j(x,w))`.

### Case T1: the logical and set-algebraic core

| id | exact hypotheses | exact conclusion | one proof step | chemlean route | role |
|---|---|---|---|---|---|
| T-M01 | `U` finite; `A,B,C <= U`; `A <= B`; `B <= C`. | `A <= C`. | Take `x in A`; `A <= B` gives `x in B`; `B <= C` gives `x in C`. | `frozenset` subset chain, checked by exact evaluation as in `the_assembly_of_each_composite_is_carried_by_its_conclusion_asserting_property_alone`. | order transitivity for the assembly. |
| T-M02 | `U` finite; `n >= 1`; `A_i,Q_i <= U`; `A_i <= Q_i` for every `i = 1..n`. | `(A_1 & ... & A_n) <= (Q_1 & ... & Q_n)`. | `x` in every `A_i` is in every `Q_i` by the componentwise inclusion. | finite `frozenset` intersection; the `sigma` step of `the_soundness_decomposes_into_format_soundness_and_the_assembly`. | componentwise soundness passes to the composite. |
| T-M03 | finite components; `sigma`: `A_i <= Q_i` for all `i`; `alpha`: `(Q_1 & ... & Q_n) <= GOOD[k]`. | `S+(V_k)`: `(A_1 & ... & A_n) <= GOOD[k]`. | T-M02 gives `(A_i) <= (Q_i)`; T-M01 with `alpha` gives the conclusion. | the exact theorem `the_soundness_decomposes_into_format_soundness_and_the_assembly` (all accept and property sets on a four-state universe). | `sigma and alpha` imply `S+`. |
| T-M04 | `U = {B0,H1,P0}`; `A_1={B0,H1}`, `Q_1={B0}`; `A_2={B0,H1,P0}`, `Q_2={B0,P0}`; `GOOD[B]={B0}`. | `(Q_1 & Q_2) = {B0} <= GOOD[B]` and `(A_1 & A_2) = {B0,H1} <= GOOD[B]` is false; so `alpha` holds and `S+` fails. | Evaluate the two intersections and compare with `{B0}`. | `the_assembly_alone_does_not_give_soundness_the_previous_reductions_hypotheses`. | `alpha` alone is not a route; `sigma` is required. |
| T-M05 | two atoms `A,B`; a certificate concludes `B` from the implication `A => B` alone. | `B` is not entailed: the assignment `A=false, B=false` satisfies `A => B` and `not B`; `B` follows only with `A` independently established. | Two-row truth table: modus ponens needs both premises. | exact boolean evaluation; the schema behind T1's "conditional statements require independent proofs of their conditions". | a conditional certificate needs its antecedent proved. |

### Case T2: finite schedule, exact stage and uniqueness

| id | exact hypotheses | exact conclusion | one proof step | chemlean route | role |
|---|---|---|---|---|---|
| T-M06 | `(l,L) in {0,1,2,infinity}^2` with `l <= L`; `B: L < infinity`; `P: l = infinity`; `O: L = infinity and l < infinity`. | Exactly one of `B,P,O` holds for each of the ten feasible pairs; the three kinds partition. | Case on `L < infinity`; if not, case on `l = infinity`. | `the_three_kinds_are_pairwise_disjoint_and_cover` (levels `0,1,2,None`). | defines `kind(x)` as a function of `(liminf, limsup)`. |
| T-M07 | indices `1..n`; `W_s = {w : |w| <= s}` finite; stage `s` loops `j <= min(n,s)` and `w in W_s`. | Stage `s` tests exactly `{(j,w) : j <= min(n,s), |w| <= s}`, a finite set of size `min(n,s) * |W_s|`. | Unfold the two bounded loops; a product of finite sets is finite. | `stage_scans_exactly_the_fuel_window`; `work_per_stage_grows_with_the_stage`. | every stage terminates and scans finitely many pairs. |
| T-M08 | acceptance-time table `t_j(x,w) in N union {infinity}`; stage `s` counts an accept iff `t_j(x,w) <= s`; scan set as T-M07. | `(j,w)` is found accepting at stage `s` iff `j <= s`, `|w| <= s` and `t_j(x,w) <= s`. | Unfold "scanned" from T-M07 and "accepts within `s` steps" from the fuel test. | the acceptance-table model of `halts_exactly_when_some_pair_accepts`. | exact membership in a stage. |
| T-M09 | `A` finite and nonempty; `c = min_{(j,w) in A} max(j,|w|,t_j(x,w))`. | `D` returns at stage exactly `c`, and the returned pair attains `c`. | T-M08 finds the attaining pair at stage `c`; for `s < c` no pair meets the three inequalities by minimality of `c`. | `halting_stage_is_the_least_max_of_index_length_and_time`. | exact halting stage. |
| T-M10 | same finite `A`; each stage terminates by T-M07. | `D` halts with a pair iff `A` is nonempty; if `A` is empty it never halts. | If `A` is nonempty, T-M09 gives stage `c`; if `A` is empty, T-M08 lets no stage find a pair. | `halts_exactly_when_some_pair_accepts`. | the dovetail is a semidecision, not a decision. |
| T-M11 | `x` has the unique kind `k(x)` (T-M06); `H_S(x)`: every accepting pair on `x` carries label `k(x)`; `D` returns a pair `(j,w)` (T-M10). | `label(j,w) = k(x)`. | The returned pair is accepting by T-M09; apply `H_S(x)`. | `a_start_of_unique_kind_has_one_answer_over_all_accepting_verifiers`. | a returned answer is true under the soundness hypothesis. |
| T-M12 | two accepting pairs on `x` carry labels `a != a'`; `x` has the unique kind `k(x)`. | `H_S(x)` fails; at most one of `a,a'` equals `k(x)`. | `a` and `a'` cannot both equal `k(x)`. | `two_accepting_verifiers_of_different_kinds_break_soundness`. | `H_S` is the surviving hypothesis. |

### Case T3: the finite logical shadow

| id | exact hypotheses | exact conclusion | one proof step | chemlean route | role |
|---|---|---|---|---|---|
| T-M13 | `Dense` any predicate on rational starts; `H0 := not Dense`. | Exactly one of `Dense,H0` holds; `{Dense,H0}` is a dichotomy. | Truth table of one atom. | `the_outside_h_content_is_a_two_horn_dichotomy_not_a_triple`. | the arithmetic outside-H content is two horns, not three. |
| T-M14 | finite bit string `s` of length `n` and value `v(s)`; `encode(s) = n + v(s)/2^n`. | `encode` is injective: `s != s'` implies `encode(s) != encode(s')`. | `floor(encode(s)) = n` recovers the length; the fractional part `v(s)/2^n` recovers the bits. | `finite_bit_strings_inject_into_dyadic_rationals`. | finite data can carry finite information losslessly. |
| T-M15 | fixed rule `C(n) = n/2` if `n` is even, else `3n+1`; inputs `2` and `3`. | Equal input size does not determine the first step: `C(2)=1`, `C(3)=10`, and both inputs have bit length `2`. | Evaluate the two rule instances and the two bit lengths. | `input_size_does_not_determine_a_fixed_rule_s_behaviour`. | finite shadow only; it is not the general undecidability claim. |

### Case T: the assembly

| id | exact hypotheses | exact conclusion | one proof step | chemlean route | role |
|---|---|---|---|---|---|
| T-M16 | (S) every accepted pair on any input carries the true kind; (D) for every finite list and input, if some pair accepts then `D` halts at the finite stage `c(x)` with an accepted pair; (C) every rational input of the promise set has an accepting pair. | Every rational input of the promise set makes `D` halt in finitely many operations with the true kind. | (C) gives an accepting pair; (D) gives the finite stage `c(x)` and an accepted pair; (S) labels that pair with the true kind. | composition of T-M09, T-M10 and T-M11; pure finite logic, no dynamics. | the exact combine step of T, conditional on T1, T2, T3. |

## Coverage of T's cases

- **T1** is covered by T-M01 to T-M05, T-M11 and T-M12: the set-algebraic assembly, the need for
  `sigma`, the conditional-antecedent requirement, and the uniqueness of a sound answer.
- **T2** is covered by T-M06 to T-M10: the kind partition, the finite stage scan, the exact stage
  `c(x)`, halting iff some pair accepts, and the two uniqueness facts.
- **T3** is covered by T-M13 to T-M15 for its finite logical part only. Coverage itself is
  dropped; see T-D08.
- **T** is covered by T-M16. It is an implication whose three hypotheses are exactly the open
  children T1, T2 and T3. It decides no input by itself.

The eligible rows are a complete mechanical skeleton of T. They do not supply, and are not
claimed to supply, the format soundness, the coverage, or the totality of the concrete
verifiers. Every such piece is in the dropped section. **No node closes and no strict closure
is claimed.**

## Dropped pieces and why each is ineligible

Each entry names the criterion or criteria that exclude it: **A06** (definite integral/FTC2 or
mean value), **A15** (symbolic trigonometry), **W** (wave-integral composition), **S** (cited
mathematical source), **J** (unproved read-only join), **E** (external analysis), **N**
(numerical evidence).

| id | dropped piece | why ineligible |
|---|---|---|
| T-D01 | T1 `sigma(V_j)`: the repo's witness formats accept only their claimed property, for `V_B, V_P, V_O`. | Needs the Taylor recurrence, Picard-Lindeloef, interval inclusion and interval arithmetic (textbook sorries), the integrator-instance join J6, and the analytic substrate L1/L2/L7. That is S, J, A06. |
| T-D02 | T1 obstruction: `S1.TRUE_ORBIT` is the osculating floor, so a floor certificate accepts the confined-but-hitting state `H1`. | The identification "S1 bounds are for the osculating ellipse and positive at H1" is the read-only join J-osc, and the dynamism "H1 is confined yet hits" is read, not computed. The finite set shadow is eligible (T-M04), the identification is J. |
| T-D03 | T1 repair: a validated enclosure makes `sigma` hold and `S+` follow (t2 Theorem 1). | Rests on an interval Taylor enclosure and its inclusion theorem: A06/A07, S and J. |
| T-D04 | T2 Theorem V(a): each format verifier is total, including the exact zero test. | Needs a1 (square-root independence, a hand proof with a program `sorry`), a2-a4 (radical sign and nested towers), i.e. field theory with no current chemlean certificate; also S. |
| T-D05 | T2 Theorem V(b): an explicit operation bound `Fop(|x|,|W|)`. | Needs a4's separation bound on nonzero algebraic/radical values, a Weil-height lower bound from S; no bit-size bound exists. S and E. |
| T-D06 | T2 Theorem V(c): acceptance implies the true kind (`H_S`). | Exactly the analytic substrate L1/L2/L7, tube constants, Picard-Lindeloef and the integrator instance. A06, J, S. |
| T-D07 | T2/T3: a uniform step-count modulus for `D`. | No modulus is proved; it needs effective thresholds and algebraic height bounds. E and S. |
| T-D08 | T3 coverage: every rational input has at least one valid certificate. | Open core. Needs Chazy's trichotomy, reduced Herman, `H0(M_c)`, L5' and effective thresholds. E and S. |
| T-D09 | T2/T3 Chazy trichotomy `X = B |_| P |_| O` for true orbits. | Read join J3 with textbook sorries; cited source. The finite liminf/limsup partition is eligible (T-M06); the dynamical trichotomy is J and S. |
| T-D10 | T3: a zero-measure exceptional set can contain every rational point. | External analysis (rational points on thin sets, Pila-Wilkie) and cited sources. E and S. |
| T-D11 | T3: an ineffective threshold needs a separate effective way to recognize a certificate. | Computability and effective real algebraic geometry, height bounds. E and S. |
| T-D12 | T3 P2: the arithmetic horn is `Pi^0_2` and the gate is `Sigma^0_2`. | Recursion theory plus the read join J-L5' (`V_x` computable from the start). E and J. |
| T-D13 | T3 P3: the general "finite-data" principle refutation. | Its substantive half is a universal machine with undecidable halting, a textbook source, plus the hand join J-P3. S and J. The encoding and Collatz shadows are eligible (T-M14, T-M15). |
| T-D14 | T3 hardness route UM: a dynamics-preserving universal embedding from machine codes to rational starts. | An open external dynamical statement. E. |
| T-D15 | T1 T2 applications of the conditional schema to concrete certificate conditions (P2 hypothesis (H), S2 (H-jump), a7 validated enclosure, H-bd). | Each condition is an analytic or dynamical statement needing A06/A15 or S. The schema itself is eligible (T-M05); the applications are not. |
| T-D16 | Any row requiring wave-integral composition. | No T piece imports the K7 wave-integral table. A phrasing that used it would need W, the definite-integral term former and A06. Excluded by rule; nothing here depends on it. |
| T-D17 | Numerical or float evidence for any coverage, threshold or enclosure. | A float run is a guess, not a proof. N. |
| T-D18 | T1 as an unconditional claim: every accepted certificate implies its stated answer. | Its logical half is T-M03/T-M05, but the premise `sigma(V_j)` is T-D01/T-D02. The unconditional claim is not available. S, J, A06. |
| T-D19 | T2 as an unconditional claim: each returned witness is checked in finitely many operations. | The dovetail is eligible (T-M07-T-M12), but the format checkers need T-D04/T-D05 and a1/a4. A06, S, J. |
| T-D20 | T as a closed decision procedure. | Depends on T-D18, T-D19 and T-D08. The assembly T-M16 is eligible only as a conditional on those three open children. No strict closure. |

## Joins made by reading

No program checks these, so nothing eligible rests on them.

- **J-kind.** The prose kinds "stays / parts / swings" are the branches `B,P,O` of
  `(liminf, limsup)`. T-M06 uses only the branches.
- **J-HS.** `H_S` ("acceptance implies the true kind") is T1's obligation, not proved by
  T-M11; T-M11 takes it as the exact antecedent.
- **J-format.** The concrete witness formats and their soundness are read from t2; T-D01.
- **J-osc.** `S1.TRUE_ORBIT` is the osculating floor; T-D02.
- **J-coverage.** T3's coverage and the Chazy/Herman inputs are read and open; T-D08, T-D09.
- **J-model.** The finite state and acceptance-table models are abstractions of exact starts,
  not the dynamics; every eligible row quantifies only over the finite model.

## What this ledger does not do

It does not write or run a proof program. It does not edit any existing file. It does not
declare any node strict or closed. It does not weaken T1, T2, T3 or T. It records the exact
finite logical, order-theoretic and arithmetic content of T that current chemlean can check,
and names every remaining piece together with the reason it is outside the mechanical round.
