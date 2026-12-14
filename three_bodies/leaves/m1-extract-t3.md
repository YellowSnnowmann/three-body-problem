# m1-extract-t3: mechanical micro-ledger for child T3 under parent T

Extraction only. This file breaks the remaining claim of **T3** ("coverage of every remaining
rational input", child of parent **T** in [LEAF_B.md](../../LEAF_B.md)) into elementary
obligations. It writes no proof program and edits no existing file. It claims no closure.

Sources read for this extraction: [b4-t-termination-coverage.md](b4-t-termination-coverage.md)
and its program, [b4-t-termination-coverage-parent-assembly.md](b4-t-termination-coverage-parent-assembly.md)
(the directly linked dependency ledger that states the exact obstruction), and
[r2-g9-t3-coverage-reduction.md](r2-g9-t3-coverage-reduction.md) (the definitional reduction).
`LEAF_B.md` was read for the T and T3 rows. Nothing else was opened.

## Status

This is an **eligibility split**, not a proof. The eligible obligations are the mechanical
skeleton: finite set algebra, a finite truth table, order on naturals, and one quotient/remainder
recovery. The substance of T3 — whether the r.e. set exists, and every dynamical, arithmetic or
textbook input — is **dropped** in the last section with the reason. No obligation below is
asserted proved; each is a candidate one-step implication whose step is elementary.

## Joins by reading

The eligible obligations use **no** join by reading. Their steps are set extensionality, a finite
truth table, integer evaluation, and quotient/remainder. Every join named in the child leaf and
the parent ledger (`J3`, `J5`, `J1`, `J2`, `J-S3`, `J-Her`, `J-L5'`, `J-N27`, `J-P3`, `J6`, `J7`)
appears in the dropped section, because each is a read-only or textbook step that no program
checks. `A06`, `A15` and wave-integral composition are not invoked anywhere in the T3 dependency
chain (grep returns nothing); there is nothing of theirs to retain.

## Notation (used by every obligation)

* `U` = all rational starts (rational tuples). `X ⊆ U` = the promise set of T3.
* Kinds `K ∈ {B, P, O}`, each `K ⊆ X`, with `X = B ⊔ P ⊔ O` (pairwise disjoint, exhaustive).
* A **certificate relation** is a decidable `V ⊆ U × W`. Its accepted set is
  `Acc_V := { x ∈ U : ∃ w, V(x,w) }`.
* **Sound on X** for `K`: `Acc_V ∩ X ⊆ K`. **Complete on X** for `K`: `K ⊆ Acc_V`.
* `A_K := (U \ X) ∪ K`, the pointwise-largest accepted set of a scheme sound on `X` for `K`.

## The exact remaining claim

T3 = `Coverage`: there are decidable `V_B, V_P, V_O` such that for every `x ∈ X`, the relation of
the kind of `x` accepts `x` (complete on `X`), and no relation accepts an `x ∈ X` of another kind
(sound on `X`). Equivalently: each kind is `Sigma_1` relative to `X`, i.e. `K = X ∩ Acc` for a
decidable presentation `Acc`. Equivalently (the parent's Theorem 3 form): each
`A_K = (U \ X) ∪ K` supports a decidable presentation. The last equivalence's *r.e.* half is
recursion theory and is dropped; the *set-identity* half is eligible below.

The cases the claim ranges over: the three kinds `B, P, O`; every `x ∈ X`; starts off `X`
(unconstrained); lifted-rational starts versus the strictly larger un-lifted set; the named
strata. Each case is assigned to an eligible obligation or to a dropped entry in the two sections
after the obligations.

## Eligible obligations

Each has exact hypotheses (H), an exact conclusion (C), and ONE proof step. They are stated for a
generic kind `K`; instantiating `K = B`, `K = P`, `K = O` gives the three-kind case split without
new work.

### T3-01 Maximum sound set is sound on X

* **H:** `X ⊆ U`; `K ⊆ X`; `A_K = (U \ X) ∪ K`.
* **C:** `A_K ∩ X = K`.
* **Step:** set extensionality. For `x ∈ X`: `x ∈ A_K` iff `x ∈ U \ X` or `x ∈ K`; the first is
  false because `x ∈ X`, and `K ⊆ X`, so `A_K ∩ X = K`.

### T3-02 Maximum set is complete on X

* **H:** `X ⊆ U`; `K ⊆ X`; `A_K = (U \ X) ∪ K`.
* **C:** `K ⊆ A_K ∩ X`.
* **Step:** union inclusion gives `K ⊆ A_K`; with `K ⊆ X` this gives `K ⊆ A_K ∩ X`.

### T3-03 Every sound scheme is dominated by A_K

* **H:** `K ⊆ X`; `A_K = (U \ X) ∪ K`; `Acc ⊆ U`; `Acc ∩ X ⊆ K`.
* **C:** `Acc ⊆ A_K`.
* **Step:** suppose `x ∈ Acc` and `x ∉ A_K`. Then `x ∉ U \ X` and `x ∉ K`, so `x ∈ X` and
  `x ∉ K`; but `x ∈ Acc ∩ X ⊆ K`, a contradiction.

### T3-04 Coverage follows from a decidable presentation of A_K

* **H:** `X ⊆ U`; `K ⊆ X`; `A_K = (U \ X) ∪ K`; decidable `V` with `Acc_V = A_K`.
* **C:** `V` is sound on `X` and complete on `X` for `K`; hence `Coverage(K)` holds.
* **Step:** substitute `Acc_V = A_K` into T3-01 (soundness) and T3-02 (completeness).

### T3-05 Set identity for the converse direction

* **H:** `X ⊆ U`; `K ⊆ X`; `A` a set with `K = X ∩ A`; `A_K = (U \ X) ∪ K`.
* **C:** `A_K = A ∪ (U \ X)`.
* **Step:** double inclusion. `K = X ∩ A ⊆ A`, so `A_K ⊆ A ∪ (U \ X)`. Conversely, if `x ∈ A`
  then `x ∈ X` gives `x ∈ K` and `x ∉ X` gives `x ∈ U \ X`, so `A ⊆ K ∪ (U \ X) ⊆ A_K`, and
  `U \ X ⊆ A_K`. (The further step "a union with an r.e. set is r.e." is dropped, D3.)

### T3-06 Sound-plus-complete is relative Sigma_1 (one kind)

* **H:** `X ⊆ U`; `K ⊆ X`; decidable `V`; `Acc := {x ∈ U : ∃ w, V(x,w)}`.
* **C:** `(K ⊆ Acc and Acc ∩ X ⊆ K) ⟺ (K = X ∩ Acc)`.
* **Step:** double inclusion. From `K = X ∩ Acc`: `K ⊆ Acc`, and `Acc ∩ X = K ∩ X ⊆ K`. From
  `K ⊆ X`, `K ⊆ Acc`, `Acc ∩ X ⊆ K`: `K ⊆ X ∩ Acc` and `X ∩ Acc ⊆ K`.

### T3-07 The three kinds are a finite case split

* **H:** booleans `luf` (limsup size `< ∞`) and `lif` (liminf size `< ∞`) with `luf ⇒ lif`;
  `B := luf`; `O := (¬ luf) ∧ lif`; `P := ¬ lif`.
* **C:** exactly one of `B, O, P` is true.
* **Step:** truth table over the valid pairs `(luf, lif) ∈ {(T,T), (F,T), (F,F)}`; `(T,F)` is
  excluded by `luf ⇒ lif`. Verdicts: `(T,T) ↦ B`; `(F,T) ↦ O`; `(F,F) ↦ P`. (The existence of
  the two limits is dropped, D1.)

### T3-08 Two kinds do not suffice

* **H:** `B, P, O` pairwise disjoint with union `X`; `x ∈ O`; for each kind `j`,
  `Acc_j ∩ X ⊆ j` (soundness); `x ∉ Acc_O` (O is unwitnessed at `x`).
* **C:** `x ∉ Acc_B ∪ Acc_P ∪ Acc_O`; no kind accepts `x`.
* **Step:** `x ∈ O` gives `x ∉ B, P`; soundness at `x ∈ X` gives `x ∈ Acc_B ⇒ x ∈ B` and
  `x ∈ Acc_P ⇒ x ∈ P`, so `x ∉ Acc_B, Acc_P`; and `x ∉ Acc_O` is hypothesis.

### T3-09 The accepting kind is unique

* **H:** `B, P, O` pairwise disjoint with union `X`; `x ∈ X`; `Acc_j ∩ X ⊆ j` for each kind `j`.
* **C:** at most one kind `j` has `x ∈ Acc_j`.
* **Step:** if `x ∈ Acc_j ∩ Acc_k`, soundness gives `x ∈ j ∩ k`, which is empty for `j ≠ k`.

### T3-10 Restriction to the lifted-rational subset

* **H:** `L ⊆ X`; a decidable `V` that is complete on `X` for `K` (`K ⊆ Acc_V`).
* **C:** the same `V` is complete on `L` for `K ∩ L`.
* **Step:** universal instantiation: `K ∩ L ⊆ K ⊆ Acc_V`; restricting the relation to `L × W`
  keeps it decidable.

### T3-11 Subset coverage does not cover the un-lifted remainder (finite witness)

* **H:** `U = {0,1}`; `L = {0}`; `X = {0,1}`; `K = {1} ⊆ X`; `V` the relation accepting no pair.
* **C:** `V` is complete on `L` for `K ∩ L = ∅`, but not complete on `X` for `K`; so coverage
  restricted to a subset does not imply coverage on the superset.
* **Step:** finite evaluation: `K ∩ L = ∅` makes completeness on `L` vacuous, while `1 ∈ K` and
  `1 ∉ Acc_V`, so completeness on `X` fails.

### T3-12 Finite bit strings inject into dyadic rationals (P3(a))

* **H:** `s = (s_0, …, s_{n-1}) ∈ {0,1}^n`; `v(s) = Σ_{i=0}^{n-1} s_i 2^{n-1-i}`, so
  `0 ≤ v(s) < 2^n`; `e(s) = n + v(s)/2^n`.
* **C:** `s ↦ e(s)` is injective.
* **Step:** quotient/remainder: `0 ≤ v(s)/2^n < 1`, so the integer part is `n = floor(e(s))` and
  the fractional part is `v(s)/2^n = frac(e(s))`; hence `v(s)` is recovered, and the `n`-bit
  string is recovered from `(n, v(s))`. Distinct strings give distinct `e(s)`. (The finite shadow
  to length 7 is what the program checks.)

### T3-13 Input size does not determine a fixed rule's behaviour (P3 finite shadow)

* **H:** `c(n) = n/2` if `n` even, `3n+1` if `n` odd; pairs `(2,3), (4,5), (6,7), (8,9), (10,11)`.
* **C:** for each pair `(a,b)`, `a.bit_length() = b.bit_length()` and `c(a) ≠ c(b)`.
* **Step:** exact integer evaluation of the ten arguments (no float).

### T3-14 Acceptance off X is free

* **H:** `X ⊆ U`; `V ⊆ U × W`; fix `w0`; define `V'(x,w) := (x ∉ X) ∨ V(x,w)`.
* **C:** `Acc_{V'} ∩ X = Acc_V ∩ X`; soundness on `X` and completeness on `X` are unchanged.
* **Step:** set extensionality on `X`: for `x ∈ X` the disjunct `x ∉ X` is false, so
  `∃w V'(x,w)` iff `∃w V(x,w)` for each `x ∈ X`.

### T3-15 Two-horn boolean identity (P1 finite core, bookkeeping)

* **H:** `D` a boolean ("some rational start of `X` has `V_x = M_c`"); `H0 := ¬ D`.
* **C:** `H0 = ¬ D`, `¬(H0 ∧ D)`, and `H0 ∨ D`.
* **Step:** truth table on `D ∈ {false, true}`. This is definitional bookkeeping; it carries no
  coverage content and is not evidence for T3.

## Case coverage of the child's claim

| Case | Eligible handling | Dropped handling |
| --- | --- | --- |
| Kind `B` | T3-01…T3-06 at `K = B` | — |
| Kind `P` | T3-01…T3-06 at `K = P` | physical identification of `P` (D2) |
| Kind `O` | T3-01…T3-06 at `K = O`; T3-08 | — |
| All three needed | T3-08, T3-09 | — |
| Every `x ∈ X` | kind by T3-07; witness by T3-04/T3-06 | existence of the presentation (D4) |
| Off `X` | T3-14; T3-01/T3-05 (`U \ X ⊆ A_K`) | — |
| Lifted vs un-lifted | T3-10 (restriction); T3-11 (subset is not enough) | frame stated only for lifted starts (D18) |
| Collinear, mirror-isosceles strata | — (vacuous under the promise) | stratum-membership dynamics (D17) |
| Kepler, homographic, Sitnikov strata | — | stratum-membership dynamics (D17) |
| Generic asymmetric stratum | — | open dynamics (D15) |
| Auxiliary `P1` | T3-15 | dynamical two-horn reduction (D21) |
| Auxiliary `P2` | — | arithmetical hierarchy (D12) |
| Auxiliary `P3(a)` | T3-12 | — |
| Auxiliary `P3` finite shadow | T3-13 | — |
| Auxiliary `P3(b)` | — | textbook UTM (D11) |

No case of the claim is silently omitted: each is either an eligible obligation or a named
dropped entry. The coverage claim itself is not discharged by any eligible obligation; the
eligible set only reduces it to the presentation-of-`A_K` question.

## Dropped pieces (ineligible, with reason)

**D1.** Existence of `limsup S` and `liminf S` of the size `S(t)` and `liminf ≤ limsup` when
`NOHIT` holds. Reason: unproved read-only join `J3` (continuity of `S`, real analysis). Only the
boolean case split T3-07 is retained; the instantiation to actual orbits is dropped.

**D2.** Chazy trichotomy `X = B ⊔ P ⊔ O` as a dynamical classification, and the reading of `P` as
"one body escapes a bound pair with speed → 0". Reason: cited mathematical source (Chazy) and read
join; not a self-contained elementary implication.

**D3.** Textbook recursion theory: `Sigma_1 = r.e.`, r.e. closed under finite union, the halting
set is not r.e. Reason: cited textbook (`J5`, no text opened), external analysis. This drops the
r.e.-closure step after T3-05 and the converse of T3-04.

**D4.** "Coverage for `K` holds iff `A_K = (U \ X) ∪ K` is r.e." (parent Theorem 3). Reason:
requires D3. This is the exact remaining hard question; only its set-algebra half (T3-01…T3-06)
is eligible.

**D5.** Flow computability on `X` (`J1`). Reason: unproved read-only join, external numerical /
integration analysis.

**D6.** The two-quantifier escape test for `E < 0` (`J2`). Reason: note 5, cited source, unproved
join; constants not re-derived.

**D7.** `c4-t3-s3-l1` Theorem 5 (`J-S3`): per-stratum equivalence `T3-BV(W) ⇔ H0(W) ⇔` total
hit-or-escape dovetail. Reason: cited source, reached only through citing leaves.

**D8.** Reduced Herman on `M_full` and the `c4-t3-s1-l3` / `s1-l4` obstruction (`J-Her`). Reason:
cited mathematical source (Herman; Julliard-Tosel), unproved; also a dynamical hypothesis, not an
elementary antecedent.

**D9.** `V_x` is the computable intrinsic `Q`-Zariski closure (`J-L5'`). Reason: unproved
read-only join, cited source.

**D10.** Robust scheme incompleteness under the program-input reduction (`J-N27`; notes 5 and 27).
Reason: cited source, unread.

**D11.** "A fixed finite machine has undecidable finite-input behaviour" (textbook UTM, `J-P3`).
Reason: cited textbook / external analysis. This drops `P3(b)` and the conclusion that the
finite-data principle is false.

**D12.** `P2`: the gate `P` is `Sigma^0_2`, `H0` is `Pi^0_2`, and `X` is lightface `Pi^0_1`.
Reason: needs the repo's read join on `X` plus recursion theory; not elementary.

**D13.** `H0(M_c)` ("no rational start of `X` has `V_x = M_c`") and its negation. Reason: open
dynamical/arithmetic input; needs the Zariski/Herman sources (D8, D9, D14); not finite.

**D14.** Existence of a Zariski-dense rational start and the thin-set arithmetic. Reason: cited
sources (Pila-Wilkie, Bruns), external analysis.

**D15.** `no_certificate_outside_kepler_homographic_sitnikov`: completeness open for the generic
asymmetric stratum. Reason: open dynamics, external analysis.

**D16.** `um_universal_machine_in_flow` (a dynamics-preserving universal embedding). Reason:
external/dynamical open statement; also rests on the textbook halting facts of D11.

**D17.** Stratum facts: collinear and mirror-isosceles never meet `X` (vacuous); Kepler,
homographic and Sitnikov-type strata meet `X`. Reason: dynamical, cited-source facts, not
elementary set membership.

**D18.** Lift-frame reading: the `S2`/`S3` frames are stated only for lifted-rational starts, a
proper subset of `X ∩ Q^N` (`b4-x-integration-t3-alternative` Theorem M3). Reason: read-only
join. Only the set restriction T3-10 and the counterexample T3-11 are retained.

**D19.** Class bounds `B, P ∈ Sigma_2` and `O ∈ Pi_2` relative to `X`. Reason: needs `J1`, `J2`
and recursion theory (D3, D5, D6).

**D20.** Dovetail totality and the soundness of the full scheme (parent Theorem 5, inputs `(H1)`
and `(H2)`, siblings `T1` and `T2`). Reason: outside child T3; termination also relies on `J5`.
Coverage is only one consumed input of the assembly.

**D21.** The claim that the outside-`H` content is exactly two inputs `(Her, H0)` and that the
`c4` obstruction is applicable exactly in the `P` horn. Reason: cited sources and read join
`J-P1` for the dynamical applicability. Only the definitional boolean identity T3-15 is retained.

**D22.** Every quoted-but-unread source: Herman (ICM 1998), Julliard-Tosel, Bruns, Pila-Wilkie,
Chazy (1922), Moore (1990), Smith (2006), GMPS (2022), notes 5 and 27. Reason: cited sources,
marked as not read in the child leaf; nothing may rest on them.

**D23.** Numerical or float evidence. Reason: ineligible by rule; none is used by the child leaf,
whose checks are exact integer and set logic. The two exact finite checks (T3-12 shadow, T3-13)
are the only numeric content and are integer-exact.

**D24.** `A06`, `A15`, and wave-integral composition. Reason: not invoked anywhere in the T3
dependency chain (grep finds no occurrence in the child leaf, its program, or the parent
assembly); nothing to retain or drop beyond recording their absence.

## What this extraction does and does not do

* **Does:** give the exact remaining claim, split its mechanical skeleton into fifteen one-step
  obligations, and assign every case of the claim to an obligation or a dropped entry.
* **Does not:** prove any obligation, write a proof program, discharge any `sorry`, close T3 or
  the parent T, or claim `strict_closed`. The hard core (whether the presentation exists) is D4
  and remains open. Every dropped entry is excluded for one of the stated reasons: read-only
  join, cited source, external analysis, recursion theory, or out-of-scope sibling input.
