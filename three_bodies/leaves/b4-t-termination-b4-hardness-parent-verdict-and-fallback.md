# b4-t-termination-b4-hardness-parent-verdict-and-fallback

Serves node T3 of [LEAF_B.md](../../LEAF_B.md) ("coverage of every remaining rational input") and the
T / T1 / T2 termination node, through the kind-reduction chain. Inventory residual IDs covered:
**t-termination-r1** (total method), **t-termination-r13** (coverage), **t-termination-r26**
(hardness / lower bounds). Program:
[b4-t-termination-b4-hardness-parent-verdict-and-fallback.totum.py](b4-t-termination-b4-hardness-parent-verdict-and-fallback.totum.py)
(13 theorems; 4 checked outright, 9 resting on a named `sorry`; `--sorries` lists those 9).

Supersedes nothing; it builds explicitly on
[b4-a-admission-t3-coverage-or-hardness](b4-a-admission-t3-coverage-or-hardness.md) and
[b4-x-integration-t3-alternative](b4-x-integration-t3-alternative.md), which pin the fork, and adds
the **verdict function** and the **honest parent consequence** in both outcomes.

## Status

**reduced.** Neither horn of the decision is reached. **T3 is not proved and not refuted, for any
class of rational starts; the parent D is not decided; T is not closed.** What this leaf adds,
by hand with the joins below and with the finite models in the program:

* **V1.** The exact verdict object: the outcome is one of **(P) T3 holds** or **(R) T3 fails**, with
  nothing between (there is no third outcome and no "T3 except one kind"). Proved here (logic).
* **V2.** The **P-witness** (three complete+sound decidable schemes, equivalently a total decision
  method on X) and the **R-witness** (a reduction making a kind non-`Sigma_1` rel X) are *exact
  certificates of the two outcomes*. Proved here as implications (V4, V5).
* **V3.** A correction to the task framing: an undecidable reduction into a kind is a **sufficient**
  witness of (R) and **not necessary**. (R) is exactly "some kind is not `Sigma_1` rel X"; a
  reduction is one way to force that, `co-H`/`Sigma_2` reduction is the exact way to force
  non-`Sigma_1` of the kind itself.
* **V4 (R-horn made rigorous).** *If* a total computable `f` with `f(n)` in X and `n in S` iff
  `f(n)` in `K` exists for an undecidable `S`, *then* T3 fails. Stated and proved (uses only
  textbook recursion theory). This is the formal "reduction succeeds => B, P, O cannot all be
  `Sigma_1`" step.
* **V5 (P-horn made rigorous).** *If* the three `Sigma_1` presentations exist, *then* T3 holds, and
  with T1 (soundness `S+`) and T2 (dovetail totality) the parent D holds on X.
* **V6 (parent consequence, both ways).** The exact statement refuted by (R) and the exact statement
  reached by (P) are named below (Section 5). (R) refutes the coverage/termination obligation
  (`what_is_left_is_open`, node T, node D); it does **not** refute `the_general_theorem` (parts 1 to
  4, the finite F1/F2/F3 searches), which explicitly does not use `what_is_left_is_open`.
* **V7 (coverage).** Both horns are stated for every schema of input: all three kinds, every rational
  start of X including starts with irrational mutual distances (the lift gap), soundness on X only,
  and the special strata cases (Section 6).
* **V8 (the forbidden moves).** The verdict may not be read off measure, Baire category, failure of
  robust formats, or computable-real hardness alone; Section 7 records why, and the program's
  `abstract_frame_is_silent` sorry stands for it.
* **V9 (fallback).** The honest fallback while the fork is open is the maximal semidecision boundary
  plus the decidable restricted classes (Section 8). It is not "D decided".

The verdict, in one line: **neither the finite-rational hardness reduction (UM) nor the three
complete schemes is in hand; the decision between a real counterexample and a positive collapse is
not made; the leaf records both outcomes as precise conditional statements and keeps T3 open.**

## Joins made by reading and sources

Hand joins (no program checks them):

* **J-TRI.** Chazy trichotomy `X = B ⊔ P ⊔ O`. Hypothesis. Sorry `chazy_trichotomy_on_X`. From
  `r2-g9-t3-chazy-partition` (proved up to two textbook sorries), read.
* **J-1.** `t3-necessary-semidecidability` Theorem 1, Corollary 2: a decision method for the kind on
  X exists iff B, P, O are each `Sigma_1` rel X. **Read in full.**
* **J-2.** `r2-g9-t3-coverage-reduction` Theorems A, B, Propositions C, D: T3 iff three `Sigma_1`
  sets iff one dovetail; soundness on X only; once complete, soundness is pairwise exclusion. **Read
  in full.**
* **J-3.** `r2-g9-t3-hardness-or-collapse` Theorem A (any undecidable reduction kills T3), Section 2
  (the finite-data obstruction; UM open), Theorem E (robust schemes miss program points). **Read in
  full.**
* **J-4.** `b4-a-admission-t3-coverage-or-hardness` Theorems 1 to 6: the fork is only T3 / not-T3;
  a reduction is sufficient, not necessary; the abstract frame is silent. **Read in full.**
* **J-5.** `r2-g9-t3-rational-points-on-thin-sets` Theorems B, C: the zero-measure correction. **Read.**
* **J-6.** `t1-hypothesis-ledger`: the soundness statement `S+(V)` that D needs (the strong form,
  with the five clearance rows). **Status read.**
* **J-7.** `t2-dovetail-semidecision`: D(x) is a program, total iff some `V_j(x,w)` accepts;
  soundness `S(V_j)` and disjointness `H_X` are its hypotheses. **Read (setting, Lemmas 1, i).**
* **J-8.** `t3-rational-halting-reduction` Props 1 to 3, Remarks 1 to 3: (RED) is exactly UM for
  `S = H`; the finite-data obstruction. **Read in full.**
* **J-9.** `b4-x-integration-t3-alternative` (read in full), Theorem M3: a scheme complete and sound
  on lifted-rational starts need not be complete on X. The lift gap is non-vacuous.

Sources, read status. **Read:** the nine leaves above, `CORE-c4-t3.md`, `LEAF_B.md` (T rows and
tree), `CONTINUE.md`, `B-NONH-AUDIT.md` section 10, `general_theorem.totum.py` (the sorry
`what_is_left_is_open` and `the_general_theorem`). **Quoted, not read:** Herman (ICM 1998),
Julliard-Tosel, Moore 1990, Smith 2006, Cardona-Miranda-Peralta-Salas-Presas 2021, Pila-Wilkie,
Guardia-Martin-Paradela-Seara, Alekseev, Khinchin, Post/Rogers/Sipser. **Nothing below rests on an
unread source;** every dynamic or arithmetic input is a named `sorry`. No float run is used; the
program is exact finite set logic.

## 1. Setting, made exact

A start is a tuple of rationals (masses, positions, velocities). `G = 1`, hit distance `d > 0`. `X`
is the promise set: `E < 0`, NOHIT(d) for all `t >= 0`, no escape with positive limit speed. Off `X`
a method may do anything. `size(x,t)` is the largest pair distance. By J-TRI, `X = B ⊔ P ⊔ O` with
`B = { x in X : exists R, size(x,t) <= R for all t }`, `P = { x in X : size(x,t) -> infinity }`,
`O = X \ (B u P)`.

`K` is **`Sigma_1` relative to X** if `K = X n A` for an r.e. `A`; equivalently some decidable
`V(x,w)` has `K = X n { x : exists w, V(x,w) }`. This is one kind's half of T3 (J-2).

**T3.** Three decidable relations `V_B, V_P, V_O` complete on X (every `x` of kind `K` has a `w`)
and sound on X (`V_K(x,w)` and `x in X` imply `x` has kind `K`).

**The parent.** Node **T** is "combine sound certificates with a proof of termination". Its parts are
**T1** (every accepted certificate implies its stated answer — soundness, the statement `S+` of J-6),
**T2** (finite enumeration and validation — the dovetail of J-7), and **T3** (coverage of every
rational input). Node **D** is "decide every required fate in finite time", the top of the tree; in
`general_theorem.totum.py` it is the single `sorry` `what_is_left_is_open` ("a finite calculation that
tells, for every exact start with energy of 0 or below, ..."). D = T1 ∧ T2 ∧ T3.

## 2. The verdict object: exactly two outcomes

**Theorem V1 (no third outcome).** Assume J-TRI. Exactly one of:

* **(P)** T3 holds: three decidable `Sigma_1` presentations complete and sound on X.
* **(R)** T3 fails: at least one of B, P, O is **not** `Sigma_1` rel X.

*Proof.* By J-1, J-2, T3 ⟺ B, P, O each `Sigma_1` rel X. The propositions "all three are `Sigma_1`"
and "not all three are `Sigma_1`" exhaust classical logic. ∎ (Program: over every finite promise,
`verdict_is_exhaustive_and_disjoint` checks T3 ⟺ complete+sound ⟺ the dovetail decides, and that
not-T3 has exactly the two failure modes — some `x in X` unwitnessed, or some `x in X` accepted by a
foreign kind.)

There is **no** "T3 except one kind": by J-2 the dovetail is total iff all three are `Sigma_1`, so a
single uncovered start of a single kind makes the search run for ever. (Program: the third check in
`verdict_scan`.)

**Remark V1a.** (P) is not three separate problems: it is the single statement that B, P, O collapse
to `Delta_1` rel X (J-2, Prop C). The class table of J-1/J-4: `B` is `Sigma_2`, `P` is `Sigma_2`
(under J-7's two-quantifier escape), `O` is `Pi_2` rel X; T3 forces all three to `Delta_1`.

## 3. The two witnesses, and correcting the task framing

An **R-witness** is data that forces (R); a **P-witness** is data that forces (P).

**Definition (reduction into X).** A set `S` of whole numbers *reduces to* a kind `K` if there is a
total computable `f` with `f(n) in X` for every `n` and `n in S ⟺ f(n) in K`. Values must land in
the promise X.

**Theorem V4 (R-horn, rigorous).** If an **undecidable** `S` reduces to a kind `K`, then T3 fails.

*Proof.* Suppose T3. By V1, a total decision method `g` on X exists (J-1). Then
`n in S ⟺ g(f(n)) = K` is a computable test, so `S` is decidable — contradiction. ∎ This is the
task's step "if the finite rational reduction succeeds, B, P, O cannot all be `Sigma_1`". (Program:
`a_faithful_reduction_transfers_decidability`; the collapse obstruction
`a_collapsing_reduction_transfers_nothing` shows a non-faithful `f` transfers nothing.)

**Theorem V5 (P-horn, rigorous).** If B, P, O each have a decidable complete+sound presentation on
X, then T3 holds, and (with T1 = `S+` and T2 = the dovetail total) the parent D holds on X.

*Proof.* T3 is exactly the hypothesis. T2 (J-7) makes the dovetail a program that halts and returns
the kind; T1 (`S+`, J-6) makes the answer correct; D = T1 ∧ T2 ∧ T3. ∎

**Theorem V3 (the framing correction).** An R-witness is **sufficient** for (R) and **not
necessary**. (R) is exactly "some kind is not `Sigma_1` rel X"; a many-one reduction into X forces
it, but a kind can be non-`Sigma_1` without any such reduction existing. The exact witness for the
kind itself being non-r.e. is a `co-H` reduction (then `K` is not `Sigma_1`, since `co-H` r.e. would
make `H` decidable) or a `Sigma_2`-complete reduction.

*Proof.* For sufficiency, V4. For failure of necessity, the reductions are a strict subclass of the
ways a set can fail to be `Sigma_1`: a set can be non-`Sigma_1` and `Sigma_2`-complete-hard-in-no-
`Sigma_1`-sense without being a range of a computable total function into X; there is no theorem that
every non-`Sigma_1` set many-one reduces into X. ∎ (Same calibration as J-4, Theorems 2 to 4.)

## 4. The finite rational reduction: replacing the oracle tape

The open R-witness is UM (J-3, J-8):

> **UM.** There are fixed masses (or a computable family) and a total computable `M |-> x_M` from
> Turing-machine codes to rational starts `x_M` in X with `x_M in B` iff `M` never halts.

UM is exactly (RED) of J-8 for `S = H`. The known embeddings (notes 5, 27; **read only as the
leaves report them, papers not read**) embed a **shift** with the program or oracle as input: the
infinite code lives in the digits of the start and the flow only shifts along it. They give
program-input hardness, not UM. The reason, stated precisely (J-3 Section 2, J-8 Remark 3):

**Obstruction FD (hand, open).** A rational is a finite object. The nested-interval search of the
program-input reduction commits to a rational only at a finite stage `s`, and commitment fixes only
the first `s` symbols; the "witness exists" bit is never present in the finite data. To read it off a
finite rational the flow must itself **run** the `Pi_1` search from a finite program — a universal
machine inside the flow, driven by finite rational data. No source supplies this. (Program sorry
`finite_data_cannot_hold_witness_bit`; J-8 Remark 3, `programmable_rational_tails`.)

So "replace the infinite oracle tape by finite rational program data" is precisely the open content
of UM, and it is **not** discharged here. Every embedding of Moore 1990, Smith 2006, CMPP 2021,
Moser/Alekseev/Sitnikov that I name is a shift or a machine in **another** system, not the Newtonian
three-body flow on finite rational data (J-3 Section 2, Section 5). None of those papers was read;
nothing rests on the wording.

**Remark FD1.** J-8 Remarks 1 and 2 rule out the *easy* obstructions: lengths and Kolmogorov
complexity do not forbid a rational coding an infinite trip sequence. The only gap is FD itself:
whether the limit point is rational, i.e. whether the flow can run a machine. This is why FD is a
genuine open problem and not a counting argument.

## 5. The verdict and the parent consequence

**The decision is not made.** Neither V4's hypothesis (UM) nor V5's hypothesis (the three schemes)
is in hand. Therefore, honestly:

* **T3 is not refuted.** No R-witness exists in the literature or here. (The task permits the
  hardness alternative; the alternative is open, not established.)
* **T3 is not proved.** No P-witness exists outside the Kepler, homographic and Sitnikov-type strata
  (J-4 Section 4.2, read; `CORE-c4-t3.md` 4.2).
* **T is not closed, D is open.**

**The exact false parent, if (R) holds.** Under an R-witness, the statements refuted are:

* the T3 row of `LEAF_B.md` ("prove that at least one valid certificate exists for every input");
* node **T** ("combine sound certificates with a proof of termination");
* node **D** ("decide every required fate in finite time"), i.e. the sorry `what_is_left_is_open`.

**What (R) does NOT refute** (this is the honest boundary the task demands):

* `the_general_theorem` (parts 1 to 4 of `general_theorem.totum.py`): the finite-time F1/F2/F3
  searches. Its docstring says it "does not need `what_is_left_is_open`", and (R) is only about
  that sorry.
* the decidable restricted classes of Section 8: zero and positive energy (F1 to F3), the strata
  that never meet X, relative-equilibrium orbits, certified traps.
* D "on a decidable cover of X" with the undecidability carried by a residue — a refutation of T3 is
  a resolution of the **coverage** obligation, **not** automatically of D for every restricted input
  (J-4 Section 9, read; the task's rule "a refutation of T3 is converted into an explicit statement
  about the parent, not presented as closure of T").

**The exact statement reached, if (P) holds.** T3, hence D on X, hence `what_is_left_is_open`
discharged for the whole promise X: every exact rational start with `E <= 0` is decided in finite
time by the dovetail.

## 6. Coverage of every case

Both horns are stated for every schema of the input, checked case by case.

* **Kinds.** All three of B, P, O are required; two are not enough (V1, J-2 Remark 3). The R-witness
  need hit only one kind (V4); the P-witness must cover all three.
* **Inputs, lifted vs un-lifted.** The S2/S3 frames (J-9) are stated for **lifted-rational** starts
  (`q, v, s = 1/r` rational), a proper subset. A rational start with an irrational mutual distance
  (e.g. `r_ij = sqrt 2`) lifts to an irrational point, and by J-9 Theorem M3 a scheme complete and
  sound on the lifted-rational starts need not be complete on X. So the R-witness must land in X for
  **every** code, and the P-witness must cover the **un-lifted** starts too. The task's input set
  `X n Q^N` is strictly larger than the lifted-rational starts; this leaf's coverage statement is for
  the larger set.
* **Off X.** Nothing is asked of a scheme off X; soundness is needed on X only (J-2 Theorem B). A
  point off X may be accepted for free (program: the third check of `verdict_scan` accepts arbitrary
  sets off X and still matches).
* **Strata.** Collinear and mirror-isosceles strata never meet X (vacuous; J-4 Section 8.1, read).
  Kepler, homographic and Sitnikov-type strata meet X. The generic asymmetric case at a level of all
  integrals is open. The two horns partition the cases: either every case has a scheme (P), or some
  case lacks one (R).

So the two horns cover every case of the original claim; no case is dropped. The program's
`verdict_scan` ranges over **every** promise on four points, **every** trichotomy and **every**
triple of accepted sets, and `maximal_semidecision_boundary` over the same, so no finite case is
omitted in the model.

## 7. The zero-measure correction, preserved, and the forbidden moves

**Preserved (J-5, J-4 Section 7, read).** The T3 row of `LEAF_B.md` says "exceptional sets of zero
measure can contain every rational point". This is **corrected**: for an **open** piece `U`, a null
exceptional set `X n U` cannot contain all rationals of `U` (a null set containing a dense set has
empty interior). The sentence holds only for a **non-open** piece. The sharp form (r2-g9-t3-thin-sets
Theorem C, a model proved there): a closed nowhere dense null invariant set **can** carry a
Zariski-dense set of rational starts that no box-and-variety scheme accepts. Corrected statement:

> Exceptional sets of zero measure can contain every rational point of a non-open piece, but not of
> an open piece; and they can contain a Zariski-dense set of rational points of a closed nowhere
> dense invariant set.

**The forbidden moves (V8).** The verdict may **not** be read off:

* **measure:** by J-5 there is a model with a positive-measure exceptional set that misses rationals
  and a null one that carries a Zariski-dense rational set. A "for almost every start" result (KAM,
  positive-measure stability) gives no coverage of any individual rational start.
* **Baire category:** a comeager exceptional set can miss a Zariski-dense rational set and vice
  versa (J-5 Proposition E: the KAM exceptional set is comeager for the union over constants).
* **failure of robust formats:** J-3 Theorem E shows a robust (ball) scheme misses infinitely many
  program points **conditional on N27**, but a T3 scheme may be non-robust (exact-rational-only:
  equalities of radicals, `a1` to `a4`). Robustness is not coercive.
* **computable-real hardness:** the program-input reductions are hardness for **programs**, not
  rationals; they do not transfer (Section 4).
* **the abstract frame:** the three definitions, the partition `X = B ⊔ P ⊔ O` and the upper classes
  `Sigma_2 / Sigma_2 / Pi_2` do not decide the fork; there are sets meeting all constraints that are
  decidable and sets with a `Sigma_2`-complete kind (J-4 Theorem 6; program sorry
  `abstract_frame_is_silent`).

None of these is a proof of an R-witness (a lower bound), and this leaf claims none.

## 8. The fallback: maximal semidecision boundary and restricted decidable classes

While the fork is open, the honest fallback is what the parent can still claim.

**Theorem V9 (maximal boundary, J-4 Sections 7, program `maximal_semidecision_boundary`).** Over all
schemes **sound on X**, the accepted set for kind `K` is pointwise maximal at `A_K = (U \ X) u K`,
whose trace on X is exactly `K`. A sound scheme semidecides exactly `A_K n X <= K`; the unwitnessed
part is `K \ A_K`, non-empty iff the scheme is not complete for `K`. So the boundary is not "more
search": for each kind the maximal sound semidecision is the kind itself. T3 fails iff some start of
X has no witness. For the real X, by J-9 the boundary off the special strata is the arithmetic
statement `H0(M_c)`; on the special strata it is open. Because `H0(M_c)` is open, the maximal
boundary is not determined, and no semidecision limit is claimed for the three-body flow.

**Restricted decidable classes** (J-4 Section 8, read; these T3 need not reach, and an R-witness
leaves them decided):

1. **Strata with `X` empty:** collinear and mirror-isosceles (never meet X);
2. **Relative equilibria:** Kepler/central, homographic, and Sitnikov-type orbits with `E < 0` are
   periodic or closed-form (Lagrange equilateral has no rational central configuration,
   `f3-no-rational-lagrange-cp`);
3. **Certified traps:** a start confined by a compact input-supplied trap is in B, decided from the
   trap (the `X0` of `m0-confinement-bound`);
4. **Energy branches F:** zero and positive energy starts, handled by the exact sign test F1 to F3
   outside X.

Everything else — asymmetric rational starts at a generic level of all integrals — is open.

## 9. Independent review of the reduction / verifier list

A second-agent sound check of this leaf's two claimed implications and the finite models.

* **V4 reviewed.** The only ingredients are: (i) T3 ⟹ a total decision method on X (J-1, read in
  full — its own joins J-TRI, flow computability, two-quantifier escape are not used by V4 beyond
  the trichotomy through Theorem 1); (ii) composing a computable total `f` with `g` decides `S`;
  (iii) `S` undecidable. No missing case: `f` total and landing in X is exactly the hypothesis. The
  proof is pure recursion theory. **Sound.**
* **V5 reviewed.** T3 ⟹ T1∧T2∧T3 = D needs T1 (`S+`, J-6) and T2 (dovetail, J-7). Both are read,
  not re-proved here; V5 is conditional on them. **Sound as stated, with those two dependencies
  open.**
* **V1/V9 reviewed.** Pure finite combinatorics; the program exhausts every promise on four points
  and every labelling and accepted-set triple. No finite case omitted. The infinite content (the
  actual non-`Sigma_1`-ness) is a named sorry, not proved by the model. **Sound, and honest about
  what the finite model can and cannot show: on a finite promise T3 always holds (each point gets its
  own witness), so the model validates the equivalences and the boundary, never the non-existence,
  which is infinite-only.**
* **V3 reviewed.** The claim "reduction is sufficient, not necessary" is correct: a non-`Sigma_1` set
  need not be the range of a total computable map into X. **Sound.**
* **Verifier list.** No verifier list exists in the repository (J-5 J2, read): the KAM route is a
  hand plus one-orbit program, the polar band is subtree H, the distance floor is node S. So "the
  union over implemented verifiers" is undefined; the scheme reading of J-5 is the honest object.
  Recorded, not resolved.

## 10. Remaining assumptions (all named `sorry`s in the program)

1. `chazy_trichotomy_on_X` — J-TRI; textbook reducible.
2. `witness_search_is_semidecision` — J-2; textbook (`Sigma_1 = r.e.`).
3. `textbook_recursion_theory` — J-4; quoted, no text opened.
4. `t3_coverage_three_sigma1` — the positive horn (V5's hypothesis); open.
5. `um_universal_machine_in_flow` — the R-witness (V4's hypothesis); open.
6. `finite_data_cannot_hold_witness_bit` — FD; hand, not a proof.
7. `abstract_frame_is_silent` — V8; hand (J-4 Theorem 6).
8. `reduced_herman_on_M_full` — the c4 variant (J-9 P1); open.
9. `h0_Mc_and_zariski_dense_start_gate` — the c4 vacuity gate; open.

Inherited open dependencies, kept open, not re-derived: A1, PB, `O_3b`, L5', N27, the direct
Herman question, and the two textbook `sorry`s of the Chazy partition. No `sorry` stands for a step
shown elsewhere in this file; each names a step that is not shown. No `sorry` is replaced by cases.

## 11. Checks run

* `uv run totum three_bodies/leaves/b4-t-termination-b4-hardness-parent-verdict-and-fallback.totum.py`
  → `not finished (13 theorems; resting 9 on sorry)`. No theorem is false; the four finite-model
  theorems (`verdict_is_exhaustive_and_disjoint`, `maximal_semidecision_boundary`,
  `a_collapsing_reduction_transfers_nothing`, `a_faithful_reduction_transfers_decidability`) have no
  `sorry`.
* `uv run totum --sorries ...` → the nine names above, in order.
* `uv run ruff check` and `uv run ruff format --check` on the program: pass.
* Not run: pytest, `--sorries` on `general_theorem.totum.py`. No file outside this leaf changed; the
  sorry list of `general_theorem.totum.py` is unchanged.

## 12. Verdict

**reduced.** The decision between a real counterexample and a positive collapse is **not made**. The
verdict object is exact (V1): one of (P) T3 holds or (R) T3 fails. The R-horn is made rigorous as a
conditional theorem (V4) and the P-horn as a conditional theorem (V5); the task's framing is
corrected (V3: a reduction is sufficient, not necessary); the finite-rational reduction is named UM
and its known obstruction FD is stated; coverage is checked for every schema of input (V7);
the zero-measure correction is preserved and the forbidden moves are recorded (V8); the fallback is
the maximal semidecision boundary plus the restricted decidable classes (V9). **T3 is not refuted,
T is not closed, D is open.** The exact false parent under (R) is `what_is_left_is_open` / node T /
node D, not `the_general_theorem`.
