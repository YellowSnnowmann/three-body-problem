# b4-a-admission-t3-coverage-or-hardness: the T3 coverage-or-hardness fork, calibrated

Serves node A (admission) residual `a-admission-r35`, and node T3 of
[LEAF_B.md](../../LEAF_B.md) through the kind-reduction chain. Kind: reduction, with the
recursion-theoretic spine proved. Program:
[b4-a-admission-t3-coverage-or-hardness.chem.py](b4-a-admission-t3-coverage-or-hardness.chem.py)
(17 theorems; 7 checked outright, 10 resting on a named `sorry`; `--sorries` lists those 10).

## Status

**reduced.** The fork is not decided in either direction, and no step here decides it. What is
shown, by hand with the joins below, is the *exact calibration* of the fork: which reduction
proves which outcome, why the two outcomes are the only ones, and why no abstract
(measure, category, order-theoretic) argument can settle it. This removes the two common
mis-statements of the target (Section 3) and pins the restricted classes that stay decidable
(Section 8). It does not prove T3 and does not prove hardness.

Proved here (hand; the program checks the finite models):

* T1. T3 ⟺ a total decision method on X exists ⟺ B, P, O are each `Delta_1` rel X.
* T2. Any **undecidable** `S` reducing into a kind (values in X) already kills T3, via T1.
* T3. But `S` reducing into a kind does **not** make the kind non-r.e. The exact hardness for
  `K` **not r.e.** is `Pi_1`-hardness (a co-reduction of `H`) or `Sigma_2`-hardness.
* T4. The two levels are distinct: `H <=_m B` kills T3 and is consistent with `B` r.e.
* T5. No third outcome: T3 fails iff at least one kind is not `Sigma_1` rel X.
* T6. The abstract frame (partition + classes) cannot decide the fork (three decidable
  presentations).

Open, kept as `sorry`s: `T3_coverage_on_X`, `RED_pi1_hardness_of_a_kind`,
`sigma2_hardness_of_a_kind`, `BND`, `MOD`, `EX`, `TAIL`, plus the two dynamics leaves
`strata_with_empty_promise` and `explicit_trap_class_is_decidable`.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J1.** `t3-necessary-semidecidability` Theorem 1: a decision method for the kind on X
  exists iff B, P, O are each `Sigma_1` rel X. Read in full.
* **J2.** `r2-g9-t3-coverage-reduction` Theorems A and B, Propositions C and D: T3 iff three
  `Sigma_1` sets iff one master dovetail; soundness is needed only on X; once complete,
  soundness is pairwise exclusion. Read in full.
* **J3.** Textbook recursion theory, held as the named `sorry` `textbook_recursion_theory`:
  `H` is not decidable; `Sigma_1 =` r.e.; a set both r.e. and co-r.e. is decidable; a
  `Sigma_2`-complete set is not `Sigma_1`. Quoted from memory; no text opened.
* **J4.** `r2-g9-t3-flow-computable` (J1 of `t3-necessary`): `size(x,t)` is a computable real
  uniformly on X, so `size <= R` is `Pi_1` and `size > R` is `Sigma_1`, both relative to X.
  Header, section 0 and section 7 read; the six sorries there not re-derived.
* **J5.** `r2-g9-t3-escape-two-quantifier`: P is `Sigma_2` rel X under the two-quantifier
  escape test, with explicit rational constants. Read in full.
* **J6.** `r2-g9-t3-chazy-partition`: `X = B ⊔ P ⊔ O` by limsup and liminf of the size.
  Read (index); its two textbook sorries inherited.

| Source | Status |
| --- | --- |
| `t3-necessary-semidecidability.md`, `t3-rational-halting-reduction.md`, `t3-bounded-class-coverage-obstruction.md` | read in full |
| `r2-g9-t3-coverage-reduction`, `-hardness-or-collapse`, `-escape-two-quantifier`, `-oscillatory-sigma1`, `-rational-points-on-thin-sets` | read in full |
| `r2-g9-t3-flow-computable` (header, §0, §7), `-effective-thresholds`, `-bounded-certificate-boundary`, `-parabolic-witness-L5prime` | header and key sections read |
| `CORE-c4-t3.md`, `LEAF_B.md`, `leaves/README.md`, `ROUND2.md` (g9-t3), `CONTINUE.md`, `m0-confinement-bound.md` | read |
| Moore 1990, Smith 2006, Alekseev, Guardia-Martín-Paradela-Seara, Moeckel, Pila-Wilkie, Herman, Julliard-Tosel, Bruns, Hasse-Minkowski | **not read**, named from memory only |

Nothing below rests on an unread source. No float run is used. The program is exact rational
and finite.

## 1. The fork, made exact

A start is a rational tuple (masses, positions, velocities). `G = 1`, hit distance `d > 0`.
X is the promise: `E < 0`, NOHIT(d) for all `t >= 0`, no escape with positive limit speed.
Off X a method may do anything. `size(x,t)` is the largest pair distance. By J6,
`X = B ⊔ P ⊔ O` with

* `B = { x in X : exists R, size(x,t) <= R for all t }`,
* `P = { x in X : size(x,t) -> infinity }`,
* `O = X \ (B u P)`.

`K` is **`Sigma_1` relative to X** if `K = X n A` for an r.e. `A`; equivalently some decidable
`V(x,w)` has `K = X n { x : exists w, V(x,w) }`. This is one kind's half of T3 (J2).

**T3.** Three decidable relations `V_B, V_P, V_O` that are complete on X (every `x` of kind `K`
has a `w`) and sound on X (`V_K(x,w)` and `x in X` imply `x` has kind `K`).

The task names two outcomes and nothing else:

* **(C) coverage.** Build the three schemes and prove the dovetail total.
* **(H) hardness.** Give one kind no such scheme. The task adds the calibration warning: for
  `B` *non-r.e.* one must use `Pi_1`-hardness or `Sigma_2`-hardness, "not merely
  halting-to-B/O".

Sections 2 to 5 show that (C) and (H) exhaust the possibilities (T5), that the warning in (H)
is exactly a statement about a **second** level (T3, T4), and that neither (C) nor (H) follows
from the abstract data (T6).

## 2. The coverage side is one statement

**Theorem 1 (J1, J2, J6).** These are equivalent:

1. T3;
2. B, P, O are each `Sigma_1` rel X;
3. B, P, O are each `Delta_1` rel X;
4. there is a total computable `f` on X with `f(x)` the kind of `x`.

*Proof.* (1 ⟺ 2) is the definition of T3 kind by kind (J2, Section 1). (2 ⟹ 3): the three sets
partition X (J6), so each is the complement in X of the union of the other two, a `Sigma_1` set;
hence each is `Pi_1` rel X, and `Sigma_1 ∩ Pi_1 = Delta_1`. (3 ⟹ 2) is trivial. (2 ⟹ 4): run
the three semi-decisions in lockstep; by J6 exactly one halts. (4 ⟹ 2): `V_K(x,w)` says `f`
halts on `x` within `w` steps with answer `K`. ∎

So the coverage side is not three separate problems: it is the single statement that all three
kinds collapse to `Delta_1` rel X. The program checks the three finite models
(`scheme_complete_iff_accepts_each_kind`, `scheme_sound_iff_accepts_only_its_kind`,
`dovetail_returns_the_kind`) and the failure mode where a scheme accepts a foreign kind
(`unsound_scheme_accepts_a_foreign_kind`).

**Corollary 1a (no partial coverage).** T3 is not reached by soundness for all three plus
completeness for one kind: an uncovered start of a kind makes the dovetail run for ever. Nor by
completeness for a dense or full-measure part: a start of `K` outside the accepted set leaves
the dovetail non-total (`t3-necessary`, Section 8, read).

## 3. The two levels of hardness, calibrated

**Definition (reduction into X).** A set `S` of whole numbers *reduces to* a kind `K` if there
is a total computable `f` with `f(n) in X` for every `n` and `n in S ⟺ f(n) in K`. (Values must
land in the promise X, or T1 cannot read them off.)

**Theorem 2 (Level 1: any undecidable reduction kills T3).** If an **undecidable** `S` reduces
to a kind `K`, then T3 fails.

*Proof.* T1 gives a decision method `g`, and `K` is decided rel X by `g`. Then
`n in S ⟺ g(f(n)) = K` is a computable test for `S`, contradiction. ∎

In particular `H <=_m B` (the halting set reducing to `B`, values in X) kills T3: `H` is
undecidable. This is the target the task calls "halting-to-B/O", and at Level 1 it is enough.
The program checks the transfer (`reduction_transfers_decidability`).

**Theorem 3 (Level 2: the exact hardness for non-r.e.-ness).** A kind `K` is **not** `Sigma_1`
rel X if either

* (a) `co-H` reduces to `K` (`Pi_1`-hardness: `n` in `co-H` iff `f(n) in K`), or
* (b) a `Sigma_2`-complete `S` reduces to `K`.

*Proof.* (a) If `K` were `Sigma_1` rel X, then `{ n : f(n) in K }` would be r.e. by enumerating
the witness, so `co-H` would be r.e.; with `H` r.e. this makes `H` decidable (J3), absurd.
(b) If `K` in `Sigma_1` then `S` in `Sigma_1`, but a `Sigma_2`-complete set is not `Sigma_1`. ∎

Both are open for rational three-body starts. There is no source that puts a universal machine
inside the flow on finitely many rational bits (`t3-rational-halting-reduction`, Remarks 1 to 3;
`r2-g9-t3-hardness-or-collapse`, Section 2). The program holds them as `RED_pi1_hardness_of_a_kind`
and `sigma2_hardness_of_a_kind`.

**Theorem 4 (the two levels differ; the task's warning is exact).** `H <=_m B` (Level 1) is
consistent with `B` in `Sigma_1` rel X and with T3: there is an abstract model with `B` r.e., the
halting set reducing to `B`, and T3 true. A `co-H` reduction (Level 2) is not consistent with
`B` r.e. Hence:

* "halting reduces to `B`" — enough to **kill T3** (T2), and *not* enough to show `B` **non-r.e.**;
* "`co-H` or a `Sigma_2`-complete set reduces to `B`" — enough for both, and is the correct
  statement of the hardness target for the kind itself (T3).

*Proof sketch.* For the first, take the finite model: `H_toy = n mod 3 = 0` is r.e., the
identity reduces it to itself, and the scheme is complete and sound. For the second, T3(a).
The program checks `sigma1_hardness_is_consistent_with_r_e` and
`complement_closure_gives_decidability`. ∎

This corrects two mis-statements seen in the leaves. (i) "Prove `Sigma_2`- or `Pi_2`-hardness" is
stronger than T3 needs: undecidability of the reduction already kills T3 (T2), as
`r2-g9-t3-hardness-or-collapse` Theorem A says. (ii) But "halting-to-`B`" alone is *not* enough
to conclude the kind is non-r.e.: that is a Level-2 claim and needs the co-reduction (T3).

## 4. The fork has no third outcome, and the abstract data cannot decide it

**Theorem 5 (T5; no partial T3).** T3 fails iff at least one of `B, P, O` is not `Sigma_1`
rel X. There is no "T3 except one kind": the dovetail is total iff all three are `Sigma_1`
(Theorem 1). And T3 and hardness are exhaustive because `K in Sigma_1` and `K not in Sigma_1`
exhaust the possibilities (classical logic, no dynamics).

**Theorem 6 (T6; the abstract frame is silent).** Using only (i) the three definitions, (ii)
`X = B ⊔ P ⊔ O`, and (iii) the upper classes `B in Sigma_2`, `P in Sigma_2`, `O in Pi_2` rel X
(from J4, J5), no better conclusion follows: on `N` there are sets meeting all constraints with
`B` decidable, and sets with `B` `Sigma_2`-complete and `P = empty, O = N \ B`. So the fork must
be decided by the arithmetic of the three-body flow, and no measure, category or
order-theoretic argument can settle it.

*Proof.* `t3-necessary`, Section 6, read; the constructions are elementary. The program's finite
models are the positive half; the two hard models are abstract, not finite. ∎

## 5. The computability interface, exactly

Two facts are used everywhere; both are discharged leaves, and both are conditional on
textbook steps.

* **J4 (flow computable).** `size(x,t)` is a computable real, uniformly in `x in X`, so
  `size(x,t) <= R` is `Pi_1` and `size(x,t) > R` is `Sigma_1` rel X
  (`r2-g9-t3-flow-computable`). This is J1 of `t3-necessary`. Its program returns the size
  within `2^-n` by a verified box chain; the six named sorries are Taylor recurrence, Picard
  containment, interval enclosure, the width recursion, the blow-up alternative and a linear
  uniqueness fact.
* **J5 (two-quantifier escape).** On X, `size -> infinity` iff there are a pair `{i,j}` and a
  rational `T` with `r_ij(t) <= a` and `R(t) >= b` for all `t >= T`, where `a = P/(-E)` and
  `b = 4a + 10 h2/M` are explicit rationals (`r2-g9-t3-escape-two-quantifier`). The matrix
  `for all t >= T` is `Pi_1`, so P is `Sigma_2` rel X. This is J2 of `t3-necessary`.

Consequence (class table, relative to X):

| Set | without J5 | with J4, J5 |
| --- | --- | --- |
| B | `Sigma_2` | `Sigma_2` |
| P | `Pi_3` | `Sigma_2` |
| O | `Pi_2 ∩ Sigma_3` | `Pi_2` |

T3 forces all three to `Delta_1` (Theorem 1). So T3 is exactly the collapse of this table.

## 6. BND / MOD: the two half-statements

Both are candidate positive routes; both are open.

* **(BND).** There is a computable `beta` with `diam(x) <= beta(bitlength x)` for every rational
  `x in B`. Under BND, for rational `x in X`, `x in B ⟺ for all t, size(x,t) <= beta(bitlength x)`,
  a `Pi_1` statement, and `x not in B ⟺ exists t, size > beta`, `Sigma_1`. So BND makes `B`
  `Pi_1` rel X on rationals — it gives the co-r.e. half. It makes (RED) fail: if a computable `f`
  had `f(n) in B` iff `n` halts, then `n halts ⟺ for all t size <= beta` is `Pi_1`, so `H` is
  `Pi_1 ∩ Sigma_1 = Delta_1`, absurd (`t3-rational-halting-reduction`, Corollary 2b, read).
* **(MOD).** `B` is `Sigma_1` rel X on rationals — the r.e. half, i.e. the positive half of T3
  for `B`. MOD is what a box-and-variety or integral-based certificate scheme would supply.

**Proposition 6a.** `BND ∧ MOD` gives `B` `Delta_1` rel X on rationals. T3 for the kind `B`
then needs the same for `P` and `O` (Theorem 5). Neither BND nor MOD is proved, and neither is
refuted. BND is a rigidity statement about bounded orbits; MOD is a certificate-existence
statement.

The **bounded-class** statements S3 to S6 of `t3-bounded-class-coverage-obstruction`, Section 6
(open), are the concrete forms:

* **S3.** Is there a time `T` and a finite union of boxes with `phi_T(P) = P` exactly, proved by
  a finite computation, containing a non-integrable orbit? (No box is flow-invariant:
  `t3-bounded-class` Theorem 1, read.)
* **S4.** The impossibility route: `Pi_1`-hardness or `Sigma_2`-hardness of `B` rel X (this is
  Theorem 3 above).
* **S5.** Is there a rational start in `B` outside `int B_R`, the interior of the real bounded
  set? (Theorem 3 there: open-type schemes cannot cover such a start.)
* **S6.** Is `int B_R ∩ Q^N` r.e.? The best an open-type scheme could give.

## 7. The zero-measure / open-stratum correction

The T3 row of `LEAF_B.md` says "exceptional sets of zero measure can contain every rational
point". `r2-g9-t3-rational-points-on-thin-sets` Theorem B corrects this: for an **open** piece
`U`, a null exceptional set `X ∩ U` cannot contain all rationals of `U` (a null set containing a
dense set must have empty interior, so the complement has full measure and is dense). The
sentence is true only for a **non-open** piece.

The sharp form (Theorem C there, a model proved in that leaf): a closed nowhere dense null
invariant set **can** carry a Zariski-dense set of rational starts that no box-and-variety
scheme accepts. So a "for almost every start" result (KAM, positive-measure stability) gives no
coverage of any individual rational start. The corrected statement:

> Exceptional sets of zero measure can contain every rational point of a non-open piece, but
> not of an open piece; and they can contain a Zariski-dense set of rational points of a closed
> nowhere dense invariant set.

This belongs in any assembly of T3 and is not a closure of it.

## 8. Restricted classes that remain decidable

Independently of the fork, the following classes are decidable; they are the part of D that T3
does not have to reach.

1. **Strata with `X` empty.** The collinear stratum and the mirror-isosceles stratum never meet
   X (`c4-t3-s1-l4`, read): for any masses (`t3-necessary` used the mass hypothesis of an older
   leaf; `c4-t3-s1-l4` drops it). A start there is outside the promise, and T3 is vacuous. The
   program holds this as `strata_with_empty_promise`.
2. **Relative-equilibrium orbits.** The Lagrange equilateral and Euler collinear homographic
   orbits with `E < 0` are periodic, hence in `B`, and decided in closed form. (The Lagrange
   equilateral has no rational central configuration, `f3-no-rational-lagrange-cp`; the Euler
   `E = 0` ones exist. Read, not re-proved.)
3. **Explicit invariant traps.** A start confined by a compact set supplied with the input (the
   `X0` of `m0-confinement-bound`, diameter `< S1 + 2P/(-E)`) is in `B`, decided from the trap.
   The case hypothesis `R <= S1` is not derived here; where it is certified, `B` is decided.
4. **The energy branches F.** Zero and positive energy starts are handled by F1 to F3 of
   `LEAF_B.md` outside X, by the exact sign test (`a1` to `a4`, hand). These are not T3 inputs
   but are decidable.

Everything else — asymmetric rational starts at a generic level of all integrals — is open.
Sections 3 to 7 pin what is missing there: a `Pi_1`- or `Sigma_2`-hardness reduction (H), or the
three `Sigma_1` schemes (C).

## 9. What the negative outcome would and would not settle

If Theorem 3 is proved (a `co-H` or `Sigma_2`-complete reduction into some kind):

* **Settled:** T3 is impossible on the promise X; so the requested total D/T3 method does not
  exist; the dovetail of T2 cannot be made total on X.
* **Not settled:** D itself. The restricted classes of Section 8 stay decidable, and D may
  still hold on a decidable cover of X, with the residue of X carrying the undecidability. A
  refutation of T3 is a resolution of the *coverage* obligation, not of the parent D.
* The outcome must name the kind: a co-reduction into `B` says nothing directly about `O`; by
  Theorem 5 the failure of one kind already fails T3, but the class of starts of the other kinds
  remains as stated.

If Theorem 1's schemes are built (coverage), the same table collapses to `Delta_1` and D is
reached on X. Neither is available, and per `CLAUDE.md` no `sorry` here is discharged by cases.

## 10. The program and the sorries

`uv run chemlean three_bodies/leaves/b4-a-admission-t3-coverage-or-hardness.chem.py` prints:

    not finished (17 theorems; resting 10 on sorry)

`uv run chemlean --sorries ...` lists, in order:

1. `textbook_recursion_theory` — J3 (Post's theorem, decidability of `H`, `Sigma_1 = ` r.e.).
2. `T3_coverage_on_X` — the positive half; not proved, not refuted.
3. `RED_pi1_hardness_of_a_kind` — `Pi_1`-hardness of a kind; open.
4. `sigma2_hardness_of_a_kind` — `Sigma_2`-hardness of a kind; open.
5. `BND_computable_diameter_modulus` — open.
6. `MOD_effective_separation_modulus` — open.
7. `EX_rational_oscillatory_start` — a rational O start; open.
8. `TAIL_programmable_rational_tails` — the flow as a universal machine; open.
9. `strata_with_empty_promise` — `c4-t3-s1-l4`, read, not re-proved.
10. `explicit_trap_class_is_decidable` — needs the trap hypothesis; open in general.

Sorries 2 to 8 stand for **every case** and are not replaced by cases. The seven checked
theorems are finite models of the recursion-theoretic facts of Sections 2 to 4; they are
evidence for the hand proofs, not a replacement, and none is a statement about the three-body
flow.

## 11. Checks run

* `uv run chemlean three_bodies/leaves/b4-a-admission-t3-coverage-or-hardness.chem.py`:
  not finished; 17 theorems; 10 on `sorry`; no theorem false; the 7 finite models pass.
* `uv run chemlean --sorries ...`: the ten names above.
* Not run here: ruff, pytest, `general_theorem.chem.py --sorries`. No file outside this leaf
  changed; the sorry list of `general_theorem.chem.py` is unchanged.
