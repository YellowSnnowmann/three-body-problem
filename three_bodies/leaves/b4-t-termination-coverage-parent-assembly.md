# b4-t-termination-coverage-parent-assembly: the coverage chain, the assembly, and the exact obstruction

Node **T** of [`LEAF_B.md`](../../LEAF_B.md) ("combine sound certificates with a proof of
termination"), residual ids **`t-termination-r1`** (the total method), **`t-termination-r13`**
(coverage of every rational input) and **`t-termination-r27`** (the coverage reduction). Kind:
integration / cross-node assembly. Program:
[`b4-t-termination-coverage-parent-assembly.chem.py`](b4-t-termination-coverage-parent-assembly.chem.py).

**Status: reduced. `strict_closed = false`.** T3 coverage is the open hard core `c4`; it is
neither proved nor refuted, and the parent `T` does not close. This escalation pass does **not**
repeat the earlier reduction. It **proves** four things the earlier pass kept open or assumed, and
it **locates the obstruction exactly**:

1. **The partition is pure logic** (Section 2). `X = B ⊔ P ⊔ O` is the case split of the size by
   its limsup and liminf. No dynamics, no Chazy theorem, no textbook `sorry`. The earlier pass and
   its siblings carried this as the hypothesis `J3` / the `sorry chazy_partition_J3`; here it is a
   theorem, machine-checked.
2. **The covers are proved** (Section 6). `Q = B ∪ P ∪ O` is the partition; `F ∪ Q` covers the
   domain by the energy sign. Both were named inputs imported from the spine; here they are shown.
3. **The coverage chain is now unconditional** (Section 3) over the textbook step `J5` alone:
   complete-and-sound `⇔` three `Sigma_1` relative to `X` `⇔` one total method `⇔` each kind
   `Delta_1` relative to `X`.
4. **The obstruction is exact and new** (Sections 4, 5). Coverage for a kind `K` holds **iff the
   single set `(Q^N \ X) ∪ K` is r.e.** (Theorem 3): the maximal sound scheme's accepted set *is*
   `(Q^N \ X) ∪ K`, it is always complete on `X`, and the only question is whether it is r.e. And
   the **frame is silent** (Theorem 4): the partition, the class bounds (`B, P ∈ Sigma_2`,
   `O ∈ Pi_2` rel `X`) and soundness-on-`X`-only do not decide coverage — two explicit frame models
   give the two verdicts.

Consequence: with the partition, the covers and the chain now proved, `T` reduces to **exactly
`(H1) ∧ (H2) ∧ (H3)`** — `(H1)` the textbook `T2` totality, `(H2)` the open soundness `S+`,
`(H3)` coverage (the hard core). The program's named `sorry`s drop from seven to **four** (three
inputs plus the `H` interface). The previous seven included `chazy_partition_J3`, `flow_computable_J1`
and `escape_two_quantifier_J2`; the first is now proved, and the last two are needed only for the
class *bounds*, which this leaf cites and does not use.

**This file supersedes** the earlier version of `b4-t-termination-coverage-parent-assembly`
(the reduction to `(H1) ∧ (H2) ∧ (H3) ∧ (H4)` with `(H4)` an assumed partition). It edits no other
file and no `h-*`, `r3-*`, `h4-*`, `CORE-H-*` file. No refuted leaf is used as a premise.

## Joins made by reading, and sources

No program checks the following. The `.chem.py` checks (i) the size case split, (ii) the coverage
chain on a finite universe, (iii) the maximal-sound-scheme fact, (iv) the assembly composition,
(v) the frame's truth table, (vi) the nine cross-node implications, (vii) the `R ∧ M` arithmetic.
A finite model is evidence, not proof.

- **J2.** The node child lists are `LEAF_B.md`'s tree (lines 27 to 57). The program checks the
  propositional identities, not the reading.
- **J3.** The reading that "size" is the largest pair distance and is continuous on `[0, ∞)` when
  there is no collision, so its limsup and liminf exist and `liminf <= limsup`. Read.
- **J4.** "Decidable acceptance" means a terminating exact-arithmetic program returns accept/reject
  on `(x, w)`; the dovetail's stage arithmetic is textbook. (`t2` hand join 1, Theorem 6.)
- **J5.** Textbook recursion theory: `Sigma_1 = r.e.`; r.e. is closed under finite union; a
  step-bounded universal simulation is total and computable; the halting set `K` is not r.e. Quoted
  from memory (Rogers, Sipser, Post); no text opened. Nothing rests on their wording.
- **J6.** The `R ∧ M ⇔ diameter` vector steps (Jacobi split, `r <= P/e`, `R <= diameter`) are the
  hand facts (F1) to (F5) of `r2-g4-ledger-K3`. Only the arithmetic is checked.
- **J7.** The domain cover's *reading*: on the residual, `F`'s decision leg is the `E = 0` class
  (F3), and `Q`'s leg is the `E < 0` class. Read from `b4-f-foundations-parent-d-assembly`
  Section 2 and `b4-x-integration-spine` section 1.

| Source | Read status |
| --- | --- |
| `LEAF_B.md` (tree, D, Q, B, S, M, P, O, T nodes) | read |
| `CONTINUE.md`, `three_bodies/leaves/README.md`, `ROUND2.md` (g9-t3) | read |
| `CORE-c4-t3.md` (whole) | read |
| `t3-necessary-semidecidability.md`, `r2-g9-t3-coverage-reduction.md`, `r2-g9-t3-chazy-partition.md` | read |
| `b4-x-integration-spine.md`, `b4-f-foundations-parent-d-assembly.md`, `b4-t-termination-b4-exact-parent-total-assembly.md` | read |
| `b4-t-termination-b4-hardness-parent-verdict-and-fallback.md`, `t3-bounded-class-coverage-obstruction.md`, `t3-rational-halting-reduction.md`, `c4-t3-s1-l5-no-robust-hardness-under-herman.md` | read |
| `t1-hypothesis-ledger.md`, `t2-dovetail-semidecision.md`, `t2-finite-checkability-of-witnesses.md` | statements and status read |
| `three_bodies/general_theorem.chem.py` (the sorry `what_is_left_is_open`) | read |
| Herman, Julliard-Tosel, Pila-Wilkie, Chazy, McGehee, GMPS, Moore, Rogers, Sipser | **quoted, not read.** Named only; nothing here rests on them |

## 1. The lemma, split into its two halves

Data. `X ⊆ Q^N` is the promise set: exact rational starts with `E < 0`, `NOHIT(d)` for all
`t >= 0`, no escape with positive limit speed. A **certificate scheme** is three decidable relations
`V_B, V_P, V_O` on (start, witness); `Acc_K = { x : ∃w V_K(x, w) }`.

The lemma asks for two things, kept separate.

- **(a) coverage** (`r13`, `r27`): for every `x ∈ X` of kind `K` there is a `w` with `V_K(x, w)`;
  equivalently `B, P, O` are each `Sigma_1` relative to `X`; equivalently one total decision
  program exists on `X`; equivalently each kind is `Delta_1` relative to `X`.
- **(b) assembly** (`r1`): combine `T1` (`S+` soundness), `T2` (total finite validation plus the
  dovetail) and `T3` (coverage) into one program `D(x)` halting on every `x ∈ X` and returning its
  kind, and check every cross-node implication of the tree.

**(a) splits again.** The *equivalences* in (a) are theorems (Section 3), and the *existence* of
the presentations — coverage — is the open half. This leaf proves the equivalences, *proves* their
missing premise (the partition, Section 2), and gives coverage its exact form (Section 4). It does
not exhibit a complete scheme; by `CORE-c4-t3` section 4.2 none exists in the literature or here.

## 2. The partition is pure logic (J3 proved; new)

**Theorem 1 (partition).** For a start whose size `S(t)` is defined for all `t >= 0`, write
`luf = (limsup S < ∞)`, `lif = (liminf S < ∞)`; `liminf <= limsup` always. With

- `B = { limsup S < ∞ }`,
- `P = { liminf S = ∞ }` (equivalently, `size → ∞`),
- `O = { limsup S = ∞ and liminf S < ∞ }`,

`X = B ⊔ P ⊔ O`.

*Proof.* For a start, `(luf, lif)` is one of three valid pairs: `(true, true)`, `(false, true)`,
`(false, false)` (`lif = false` forces `luf = false`, since `liminf <= limsup`). On `(true, true)`
exactly `B` holds; on `(false, true)` exactly `O`; on `(false, false)` exactly `P`. The fourth pair
`(true, false)` is impossible. So the three predicates are pairwise exclusive and exhaustive. ∎

The program checks this over the valid pairs (`the_partition_is_the_case_split_of_the_size`) and its
non-vacuity (`the_partition_has_all_three_cases_nonempty_in_the_model`). No dynamics is used:
`S(t)` is continuous on `[0, ∞)` because `NOHIT` rules out collision (`J3`), so the limits exist.

**What this closes, and what it does not.** `r2-g9-t3-chazy-partition` section 2 already says "(a) is
a tautology on the function S"; its two textbook sorries (`J-B` the connected half line, `J-C` the
Jacobi split) are for the *shape* of `P` (one body leaving a bound pair, speed → 0), which the
assembly does not use. So the previous `sorry chazy_partition_J3` is discharged as a partition. The
reading that this `P` is the physical "one body escapes" is the borderline `J2` of `t3-necessary`;
no step here needs it.

## 3. The coverage chain (proved, now with the partition)

**Theorem 2 (coverage chain).** The following are equivalent.

1. **T3.** A scheme complete on `X` (`x` of kind `K` has a witness) and sound on `X`
   (`V_K(x, w)` and `x ∈ X` imply kind `K`).
2. **Three `Sigma_1` sets.** `B, P, O` are each `Sigma_1` relative to `X`.
3. **One decision method.** A program `f` total on `X` with `f(x)` the kind of `x`, computable
   from `V_B, V_P, V_O`.
4. **Each kind `Delta_1` relative to `X`.**

*Proof.* (1 ⇔ 2) is by definition: for one kind, `K ⊆ Acc_K` and `Acc_K ∩ X ⊆ K` is exactly
`K = X ∩ Acc_K`. (2 ⇒ 3): dovetail `(K, w)`; on `x ∈ X` return the kind of the first accepting
pair. `x` lies in some kind by Theorem 1; by completeness a witness exists, so the search halts; by
soundness the hit is the true kind; by disjointness it is unique. (3 ⇒ 2): `V_K` says "`f` halts on
`x` within `w` steps with answer `K`". (2 ⇒ 4): by Theorem 1, `X \ K` is the union of the other two
kinds, each `Sigma_1` relative to `X`; `Sigma_1` is closed under finite union (`J5`), so each `K` is
also `Pi_1` relative to `X`. (4 ⇒ 2) is immediate. ∎

This restates `t3-necessary-semidecidability` Theorem 1 and `r2-g9-t3-coverage-reduction`
Theorem A with the partition now *derived*. The program checks (1 ⇔ 2), (2 ⇔ 3) and (2 ⇒ 4) over
**every** promise on a four-point universe, **every** labelling and **every** triple of accepted
sets (1,048,576 cases):
`complete_and_sound_is_three_sigma1_presentations_in_the_model`,
`three_sigma1_presentations_are_one_total_decision_program_in_the_model`,
`partition_and_sigma1_make_each_kind_delta1_in_the_model`.

**Open half.** Nothing shows the presentations exist. Coverage is equivalent to making `B, P, O`
`Delta_1` relative to `X`; the upper bounds are `B ∈ Sigma_2`, `P ∈ Sigma_2` (under the
two-quantifier escape test `J2`) and `O ∈ Pi_2`, and **no hardness and no lower bound is known for
rational starts** (`t3-necessary-semidecidability` Section 4). Both existence and non-existence are
open. On a *finite* promise a complete scheme always exists (`Acc_K = (U \ X) ∪ K`), so the finite
model can never exhibit a coverage failure; coverage is infinite-only
(`on_a_finite_promise_coverage_always_holds_in_the_model`).

## 4. The exact obstruction (new): the maximal sound scheme

Let `U = Q^N` be all rational tuples, off `X` as well.

**Theorem 3 (coverage is one r.e. question).** Fix a kind `K`. Coverage for `K` holds **iff**
`(U \ X) ∪ K` is recursively enumerable. Equivalently, coverage for `T3` holds iff each of
`(U \ X) ∪ B`, `(U \ X) ∪ P`, `(U \ X) ∪ O` is r.e.

*Proof.* Let `A_K = (U \ X) ∪ K`. *Sound on `X`:* `A_K ∩ X = (X ∩ (U\X)) ∪ (X ∩ K) = K`, since
`K ⊆ X`. *Complete:* `K ⊆ A_K`, so `X ∩ A_K ⊇ K` and with the above `X ∩ A_K = K`. So if `A_K` is
r.e., the relation `V_K(x, w) = (w` codes `A_K`-membership of `x)` is decidable and presents `K`.
Conversely, if `K = X ∩ A` for r.e. `A`, then `A_K = (U \ X) ∪ K ⊆ A ∪ (U \ X) ⊆ A_K`, the last
because `K ⊆ A` and `U \ X ⊆ A ∪ (U \ X)`; so `A_K = A ∪ (U \ X)` is r.e. (a union of two r.e.
sets). ∎ (`J5`.)

**Why this is the obstruction.** `A_K = (U \ X) ∪ K` is the *pointwise-largest* accepted set of a
scheme sound on `X`: a sound scheme's accepted set lies in `A_K` (if it accepted `x`, soundness
would give `x ∈ K`). So a scheme sound on `X` is complete for `K` exactly when its accepted set
already meets `K` everywhere, and the largest such set is `A_K`, whose completeness is automatic.
The whole question is **not** "can we cover `K`" but "**is `A_K` r.e.**", i.e. is `K` r.e. modulo
the complement of `X`. Since `X` is `Pi_1` (`t3-necessary` side remark), `U \ X` is r.e.; so
coverage says each kind's accepted set, off `X`, can be *enumerated*. The program checks the model
fact (`the_maximal_sound_scheme_is_complete_on_x_in_the_model`,
`coverage_is_exactly_the_maximal_sound_scheme_being_r_e_in_the_model`); in the finite model "r.e."
is "any set", so this only shows the *shape*, which is why coverage is always true there.

**Two of three is not enough.** Coverage needs all three `A_K`. A scheme covering `B` and `P` but
leaving an `O` start unwitnessed makes the dovetail run for ever (`two_kinds_covered_do_not_suffice_in_the_model`,
and `termination_needs_coverage_in_the_model`).

## 5. The frame is silent (new): coverage is not a consequence of the abstract data

The natural hope is to get coverage from the partition, the class bounds and soundness alone. They
do not suffice.

**Theorem 4 (frame silence).** The hypotheses

- `(P)` `X = B ⊔ P ⊔ O` (the partition, Theorem 1);
- `(B)` `B ∈ Sigma_2`, `P ∈ Sigma_2`, `O ∈ Pi_2` relative to `X`;
- `(S)` schemes are decidable relations, sound on `X` only;

put **no constraint** on whether coverage holds: there are two models of `(P) ∧ (B) ∧ (S)`, one in
which coverage holds and one in which it fails.

*Proof.* Model **HO.** `X = N`, `B = N`, `P = O = ∅`. Then `(P)` holds; `B = N ∈ Sigma_2` (even
`Sigma_1`), `P = ∅`, `O = ∅`; `(S)` holds. Coverage holds: `B = N = X` is `Sigma_1` relative to
`X`. Model **FAIL.** `X = N`, `B = ∅`, `P = K` (the halting set), `O = N \ K`. Then `(P)` holds;
`B = ∅`, `P = K ∈ Sigma_1 ⊆ Sigma_2`, `O = N \ K ∈ Pi_1 ⊆ Pi_2`; `(S)` holds. Coverage fails:
`O = N \ K` is not `Sigma_1` relative to `X = N`, since `N \ K` is not r.e. (`J5`). Both models
meet the same frame; the verdicts differ. ∎

The program checks the truth-table core (`coverage_is_b_and_p_and_o_sigma1_and_the_frame_permits_both_verdicts`):
coverage is exactly `(B Sigma_1) ∧ (P Sigma_1) ∧ (O Sigma_1)`; all eight assignments are
frame-permitted; coverage is true at `(T,T,T)` and false at `(T,T,F)`.

**Boundary of the theorem.** Theorem 4 is about the *abstract* frame. It does **not** settle the
real three-body `X`, which is one specific `Pi_1` set with a specific dynamics. It says only that
no proof of coverage — and no refutation — can rest on the partition, the class bounds or the
soundness convention. What remains is arithmetic about the actual flow. The concrete named open
statements (Section 10) are exactly such arithmetic.

## 6. The covers, and the assembly `T1 ∧ T2 ∧ T3 ⇒ T`

**The covers (proved).** `Q` is the negative-energy promise, i.e. `Q = X`; by Theorem 1,
`Q = B ⊔ P ⊔ O`. And the domain of `D` is `{E <= 0}`; `F`'s decision leg on the residual is the
`E = 0` class (F3), `Q`'s is the `E < 0` class, so `F ∪ Q` covers the domain. The program checks
`the_domain_cover_f_leg_and_q_leg_split_by_the_energy_sign`. The reading of the legs is `J7`.

**Theorem 5 (assembly).** Assume

- **(H1)** a finite list `L = {V_1, …, V_n}` of total machines, each with a computable step bound;
- **(H2)** `S+`: every `V_j` is sound on `X`;
- **(H3)** coverage: `B, P, O` are each complete on `X`.

Then the dovetail
`D(x)`: for `s = 1, 2, 3, …`; for `j <= min(n, s)`; for each witness `w` of code length `<= s` in
shortlex; run `V_j(x, w)` for `s` steps; return the first accepting `(j, w)` and stop
is **total on `X`**, returns the **true kind**, and for every `x ∈ X` **exactly one kind** has an
accepting witness.

*Proof.* *Stage arithmetic:* stage `s` is finitely many step-bounded runs, so it ends (`H1`, `J5`).
*Totality:* `x` has a kind by Theorem 1; `(H3)` gives an accepting `(j*, w*)` at time `t* < ∞`, so
`D` returns at stage `<= max(j*, |w*|, t*)`. *Correctness:* an accepting `(j, w)` gives
`x ∈ X ∩ Acc_j`, so `(H2)` gives kind `a_j`. *Exactly one:* two accepting pairs would give `x` two
kinds; by Theorem 1 they are equal. ∎

Theorem 5 is `t3-necessary` Theorem 1, `r2-g9-t3-coverage-reduction` Theorem A and
`t2-dovetail-semidecision` combined; it is pure recursion theory and unconditional **given (H1) to
(H3)** — the fourth input of the earlier version, the partition `(H4)`, is now Theorem 1. The
program checks the composition over every finite case
(`the_assembly_composition_is_total_and_correct_in_the_model`), and the split of "total" into the
proved bookkeeping and the coverage-dependent termination (`termination_needs_coverage_in_the_model`).

**The three inputs.** `(H1)` is proved-conditional on three textbook sorries (`t2-finite-checkability`
Theorem 6); `(H2)` is open on 20 `t1`-ledger rows; `(H3)` is the open hard core. So
`T = assembly ∧ (H1) ∧ (H2) ∧ (H3)` is **reduced**, not closed. These are the program's named
`sorry`s.

## 7. The cross-node implication ledger

Each implication the task lists, its reading, and its status. The **eight** conjunction/union
identities are checked on every truth assignment
(`the_nine_cross_node_implications_hold_on_every_truth_assignment`); the ninth, `R ∧ M ⇔ diameter`,
is genuine arithmetic (Section 8); the `H`-dependent row names the interface (Section 9).

| Implication | Reading | Status | H dependency |
| --- | --- | --- | --- |
| `F1 ∧ F2 ∧ F3 ⇒ F` | `F` is the AND node of its three cases | proved (identity) | none |
| `F ∪ Q ⇒ D` | **corrected**: needs `T` | false as stated; corrected | none |
| `A ∧ S ∧ R ∧ M ⇒ B` | `B` is the AND node | proved (identity) | via `M1` (class `K`) |
| `S1 ∧ S2 ⇒ S` | `S` is the AND node; total reading needs the line cover | identity proved; cover named | none |
| `M0 ∧ M1 ∧ M2 ⇒ M` | `M` is the AND node | proved (identity) | via `M1` |
| `P1 ∧ P2 ∧ P3 ⇒ P` | `P` is the AND node | proved (identity) | none |
| `O1 ∧ O2 ∧ O3 ⇒ O` | `O` is the AND node | proved (identity) | none |
| `T1 ∧ T2 ∧ T3 ⇒ T` | `T` is the AND node; content is Theorem 5 | identity + Theorem 5 | none (`T3` is H-independent) |
| `R ∧ M ⇔ bounded diameter` | arithmetic, not definitional | proved on numbers; vector steps hand | none |
| `Q = B ∪ P ∪ O` | `Q` is the union node | proved: `Q = X` and Theorem 1 | none |

**The `F ∪ Q ⇒ D` correction.** The task writes `F ∪ Q ⇒ D`. This is false under the two faithful
readings of `D` and true only under a reading that drops `T`:

- **Reading A (AND DAG):** `D = F ∧ Q ∧ T`. With `F = Q = true`, `T = false`, `F ∪ Q` is true and
  `D` is false.
- **Reading M (method split):** `D = (F ∪ Q) ∧ T`. Same assignment: `F ∪ Q` true, `D` false.
- **Reading U (union):** `D = F ∪ Q ∪ T`. Then `F ∪ Q ⇒ D` holds trivially, but `D` is true when
  only `T` holds (`F = Q = false`), with no route and no split: not faithful.

The honest clause is `(F ∪ Q) ∧ T ⇒ D`. The program checks all three readings
(`f_union_q_alone_does_not_give_d_but_f_union_q_and_t_does`). The three readings are recorded
because the repo uses all three (the tree uses A, the spine uses U).

## 8. `R ∧ M` is equivalent to bounded diameter

`LEAF_B.md` (B to the encounter problems): under `NOHIT`, `R` and `M` together are equivalent to
bounded diameter. At a turn `u = E_pair - E`, `r <= P/e`, `u <= B_k/(R - r)`.

- **(BD ⇒ M).** `R >= 8r` gives `u >= (8/9 - 32/49) B_k/R = 104 B_k/(441 R)`; with `R <= Dmax`,
  `u >= 104 B_k/(441 Dmax) = u* > 0` (`a_diameter_bound_gives_the_common_margin`).
- **(M ⇒ BD).** `u <= B_k/(R - r)` and `u >= u* > 0` give `R - r <= B_k/u*`; with `r <= P/e`,
  `R <= P/e + B_k/u*` (`a_common_margin_gives_the_diameter_bound`).

The equivalence is `r_and_m_are_equivalent_to_bounded_diameter`; the constant identity is checked
(`the_sandwich_constants_are_what_the_leaves_say`, `8/9 - 32/49 = 104/441`). Only the arithmetic is
checked; the vector steps are hand (`J6`), and the reduction "every `t`" to "every turn" and the
exclusion of a final outward leg are the hand joins `R.NO_LAST_LEG` and `M0.RADIUS_ALL_TIME`.

## 9. The H interface

The T-node's only dependence on `H` is in the ledger: the class `K` rows `M1.MARGIN_COMMON` and
`M1.TRIP` have node `H` as one route. This leaf states the exact interface and leaves it to the `H`
fleet: the `A ∧ S ∧ R ∧ M ⇒ B` row emits the single external obligation `H_invariant_bound` ("an
all-time diameter bound on the polar band") and makes **no** dynamical conclusion. No correctness
step of the chain or the assembly rests on an unproved `H` result: Theorem 2 and Theorem 5 are
`H`-independent, and `T3` coverage is `H`-independent (`CORE-c4-t3` is outside the polar band; the
task excludes `H, H1-H7, H771-H774`). The interface is the named `sorry h_interface_for_M1_margin`.

## 10. Coverage of every case

Theorem 3 and Theorem 5 are stated for every schema of input, so no case is dropped.

- **Kinds.** All three of `B, P, O`; two are not enough (Section 4). The program ranges over all
  three.
- **Lifted vs un-lifted.** The `S2`/`S3` frames of `CORE-c4-t3` are for *lifted-rational* starts
  (`q, v, 1/r` rational), a proper subset. The input set `X ∩ Q^N` is strictly larger; coverage must
  hold for the larger set (`b4-x-integration-t3-alternative` Theorem M3, read there).
- **Off `X`.** Nothing is asked off `X`; soundness is needed on `X` only (Theorem 2). The program's
  accepted triples are arbitrary off `X`.
- **Strata.** Collinear and mirror-isosceles strata never meet `X` (vacuous); Kepler, homographic
  and Sitnikov-type strata meet `X`; the generic asymmetric case is open. The chain holds
  regardless of stratum.
- **The concrete named open statements.** `H0(M_c)` (no rational start of `X` has an orbit
  Zariski-dense in its level of all integrals); reduced Herman on `M_full`; existence of a
  Zariski-dense rational start (`c4-t3-s2-l7`); `L5'` (a rational `P` start on a codimension-`>= 2`
  invariant variety in the stable manifold of parabolic infinity). Under reduced Herman and
  `OC-rel`, `T3-BV` off the special strata is equivalent to `H0(M_c)` (`CORE-c4-t3` section 4.1).
  These are the concrete content of `(H3)`; by Theorem 4 no softer datum reaches them.

## 11. What is shown, what is not, and the residuals

**Shown (machine-checked):** the size case split (Theorem 1); the chain (Theorem 2) on 1,048,576
cases; the maximal-sound-scheme fact (Theorem 3's shape) and "two kinds insufficient" (Section 4);
the domain cover (Section 6); the assembly composition (Theorem 5); the frame's truth table
(Theorem 4); the eight propositional identities and the `F ∪ Q` correction (Section 7); the `R ∧ M`
arithmetic (Section 8).

**Shown by hand, with `J5`:** Theorem 3 (coverage = `(U \ X) ∪ K` r.e.); Theorem 4's two models
(the halting set is not r.e.).

**Conditional:** `(H1)` T2 totality on three textbook sorries; `(H2)` `S+` open on 20 ledger rows;
`(H3)` coverage — the hard core, neither proved nor refuted. `T = assembly ∧ (H1) ∧ (H2) ∧ (H3)`.

**Inventory residuals covered** (`B-NONH-AUDIT.md` section 10): `t-termination-r1` (the total
method), `r13` (coverage), `r27` (the coverage reduction). `r27` is discharged (Theorem 2, an
equivalence, now with its premise proved); `r1` and `r13` are **reduced** to `(H1) ∧ (H2) ∧ (H3)`,
with `(H3)` open and now given its exact form (Theorem 3) and its frame-silence (Theorem 4).

## 12. Checks

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b4-t-termination-coverage-parent-assembly.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-t-termination-coverage-parent-assembly.chem.py
uv run chemlean --sorries three_bodies/general_theorem.chem.py
uv run ruff check three_bodies/leaves/b4-t-termination-coverage-parent-assembly.chem.py
uv run ruff format --check three_bodies/leaves/b4-t-termination-coverage-parent-assembly.chem.py
```

Recorded exactly:

- `chemlean` → exit 0, prints `promise sets: 16`, `coverage cases checked: 1048576`,
  `size cases (limsup,liminf): ((True, True), (False, True), (False, False))`,
  `8/9 - 32/49 = 104/441 (want 104/441)`, and
  `not finished (23 theorems; resting 4 on sorry, 3 on assumptions)`. The 3 on assumptions are the
  `R ∧ M` arithmetic theorems (their `given` hypotheses). No theorem is false.
- `--sorries` lists exactly four: `T3_coverage_is_open`,
  `T1_soundness_S_plus_is_open_on_ledger_rows`, `T2_finite_validation_and_dovetail_are_total`,
  `h_interface_for_M1_margin`. (`chazy_partition_J3` is gone: it is Theorem 1. `flow_computable_J1`
  and `escape_two_quantifier_J2` are not program `sorry`s here: they serve only the class *bounds*,
  cited from `t3-necessary`, not used by the chain or the assembly.)
- `--sorries three_bodies/general_theorem.chem.py` → `not finished (10 theorems; resting 1 on
  sorry, 9 on assumptions)`, one `sorry`: `what_is_left_is_open` at line 328. Unchanged.
- `ruff check` and `ruff format --check` pass on the program.

No float is used for any claim; the models and the arithmetic are exact. No source outside the
repo was read. Full `pytest` and the second-agent sound check belong to the final judge.

## 13. Verdict

**reduced.** The coverage obligation is the open hard core `c4`: neither a complete scheme nor a
hardness/lower bound exists for rational starts. This pass proves the partition (closing a named
`sorry`), the covers, and the coverage chain unconditionally over the textbook step `J5`, and it
gives coverage its exact form (Theorem 3: `(U \ X) ∪ K` must be r.e. for all three kinds) and shows
the abstract frame does not decide it (Theorem 4). With these, `T` reduces to `(H1) ∧ (H2) ∧ (H3)`.
`strict_closed = false`; the parent `T` and the sorry `what_is_left_is_open` remain open.
