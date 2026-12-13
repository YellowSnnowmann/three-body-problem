# b4-o-oscillatory-arithmetic-t3

Serves node O of [LEAF_B.md](../../LEAF_B.md) (group `o-oscillatory`, residual ids
`o-oscillatory-r46`, `o-oscillatory-r47`), through the T3 kind-reduction chain. Kind:
impossibility / arithmetic classification. Program:
[b4-o-oscillatory-arithmetic-t3.chem.py](b4-o-oscillatory-arithmetic-t3.chem.py)
(`uv run chemlean`: 16 theorems; 7 checked outright and 9 resting on the named `sorry`s below).

## Status

**reduced.** The Sigma-1 question for O and the FH trichotomy (A)/(B)/(C) are **not decided**
here, and no step here decides them. What is shown:

* Proved by hand, and the finite steps checked: the five bookkeeping facts of the task (flow
  computability, the two-quantifier escape test, the Chazy partition with the connectedness and
  Jacobi steps, witness-search semidecidability, and the Pi-2 upper bound for O). Sections 1.
* **Proved and checked, new: the no-smuggle result.** The class-bounds axioms (partition plus
  B, P in Sigma_2 and O in Pi_2) are satisfied by a model with O in Sigma_1 and by a model with
  O not in Sigma_1. So the Pi-2 bound does **not** entail "O is not Sigma_1". This is exactly
  the invalid inference the task warns about, and it is refuted here. Section 2.
* Proved and checked: the reduction O is Sigma_1 rel X iff T3-O holds; T3 is the conjunction
  over the three kinds; two kinds decide the third; and if O has no rational start then
  O-coverage is **vacuous**. Section 3.
* The two effective routes for a fixed rational start are both open (route (N) needs node M or
  node P; route (P) needs A1 / H0(M_c) and an existing thin rational start). Section 4.
* The FH trichotomy (A)/(B)/(C) is proved conditional on the four named facts TS, HS, INV, R3;
  R3 is the one genuine gap. KOL is assessed only as an independent measure question. Section 5.

Nothing here is a positive O1-O3 certificate, and no rational start is decided either way.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J1 (flow).** `size(x,t)` is a computable real, uniformly in the start, for x in X:
  `r2-g9-t3-flow-computable.md`, claim of its section 0, with its six sorries. Read; the
  Pi_1/Sigma_1 read-out of its section 7 is the fact used in Section 1.5 below.
* **J2 (escape).** The two-quantifier escape characterization with explicit constants:
  `r2-g9-t3-escape-two-quantifier.md`, its Theorem. Read; its joins J1 to J4 are not re-derived.
* **J3 (partition).** The Chazy partition X = B ⊔ P ⊔ O by limsup and liminf of the size, the
  connected half-line argument, and the Jacobi energy split:
  `r2-g9-t3-chazy-partition.md`. Read; its two textbook sorries (`a_connected_half_line_...`,
  `the_jacobi_split_of_the_energy`) are inherited and not re-proved.
* **J4 (witness search).** "there is w with V(x,w), V decidable" is the same as "a program halts
  on x exactly then": `r2-g9-t3-coverage-reduction.md`, J5 and Theorems A, B, Propositions C, D.
  Read in full.
* **J5 (classes).** `t3-necessary-semidecidability.md`, Section 3 (the class table) and
  Theorem 1. Read in full.
* **J6 (textbook recursion theory).** Sigma_1 = r.e.; the halting set is Sigma_1-complete; a
  set both r.e. and co-r.e. is decidable; a Sigma_2-complete set is not Sigma_1. Quoted from
  memory, no text opened. Named `sorry` `the_halting_set_is_sigma_1_complete`.
* **J7 (FH and the regime facts).** TS, HS, INV, R3, KOL: as in `r2-g9-t3-oscillatory-sigma1.md`
  and `b4-o-oscillatory-arithmetic-nonwandering.md`. TS is textbook (Lojasiewicz); HS is
  **quoted, not read**; INV is textbook; R3 is a hand argument, open; KOL is open, quoted.

Sources and read status.

| Source | Status |
| --- | --- |
| `t3-necessary-semidecidability.md` (all) | read in full |
| `r2-g9-t3-coverage-reduction.md` (all) | read in full |
| `r2-g9-t3-chazy-partition.md` (all) | read in full |
| `r2-g9-t3-flow-computable.md` | read (header, sections 0 and 7) |
| `r2-g9-t3-escape-two-quantifier.md` | read (header, sections 1, 6, 7) |
| `r2-g9-t3-oscillatory-sigma1.md` (all) | read in full |
| `r2-g9-t3-hardness-or-collapse.md` (all) | read in full |
| `r2-g9-t3-rational-points-on-thin-sets.md` (all) | read in full |
| `b4-o-oscillatory-arithmetic-nonwandering.md` (all) | read in full |
| `b4-a-admission-t3-coverage-or-hardness.md` (header, sections 1-3) | read |
| `CORE-c4-t3.md`, `LEAF_B.md`, `CONTINUE.md`, `README.md`, `ROUND2.md` (g9-t3) | read |
| Chazy 1922, Alekseev, Moeckel 2007, Guardia-Martin-Paradela-Seara 2022, Kolmogorov, Herman | **quoted, not read.** Nothing proved here rests on them; they name the state of the art only. |

A float run is a guess and is not used. The program is exact.

## 0. What the lemma asks, and what "decide" means here

The task asks: prove the five bookkeeping facts; derive that O is Pi_2; then **decide the
separate Sigma-1 question** by a complete sound decidable witness scheme *or* a genuine hardness
reduction; and, under FH, prove TS, HS, INV, R3 and decide which of (A) no rational O start,
(B) O has interior, or (C) every rational O start needs exact thin structure holds.

The reason the Sigma-1 question is separate: **"O is Pi_2 rel X" alone does not imply "O is not
Sigma_1 rel X."** A Pi_2 set can be Sigma_1 (any decidable set is both). Section 2 shows this
directly, by two models of the class-bounds axioms that disagree on O's Sigma-1 status. So the
task's classification cannot be read off the class bounds, and the only routes are the arithmetic
ones of Section 4.

Throughout, X is the **set of rational starts** (rational masses, positions, velocities,
gravity, and a hit distance d > 0) with E < 0, NOHIT(d), and no escape with positive limit
speed. This is a set of finite objects, so "r.e. rel X", "Sigma_1 rel X", "decidable rel X" are
the recursion-theoretic notions on that set (`t3-necessary-semidecidability.md`, Section 2). Z
is the subset of X of oscillatory starts (Z = O under the natural identification).

## 1. The five bookkeeping facts

**1.1 Flow computability (J1).** There is one program F with F(x,t,n) a rational within 2^-n of
`size(x,t)` for every x in X, every rational t >= 0, every n. Proved in
`r2-g9-t3-flow-computable.md` (six named sorries, all textbook or its own Theorem 2'). Used here
only in the read-out form of its Section 7: "size(x,t) <= R" is Pi_1 and "size(x,t) > R" is
Sigma_1, uniformly in x, for rational R, t.

**1.2 Two-quantifier escape (J2).** For x in X, "size(x,t) -> infinity" is equivalent to: there
is a pair {i,j} and a rational T with r_ij(t) <= a and R(t) >= b for all t >= T, where a = P/e
for a rational e in (0, |E|] and b = 4a + 10 h2/M is rational. Proved with explicit constants in
`r2-g9-t3-escape-two-quantifier.md`. Consequently escape is Sigma_2 rel X (its Section 7), and P
is Sigma_2 rel X (the `J6` of that leaf: P = escape and not speed-to-spare).

**1.3 Chazy partition (J3).** X = B ⊔ P ⊔ O. The cover and disjointness are the tautological
case split of (limsup size, liminf size): bounded (limsup finite), oscillatory (limsup infinite,
liminf finite), parabolic (liminf infinite). The content is that P has the shape of 1.2, which
uses (i) "some pair is always within a" (energy: U = K + |E| >= |E|), (ii) "when size > 2a
exactly one pair is within a" (triangle inequality), (iii) the **connected half line** (a finite
disjoint closed cover of a ray has one nonempty member: J-B there), and (iv) the **Jacobi split**
E = E_pair + h - c with h >= 0, c >= 0 (J-C there). Proved in `r2-g9-t3-chazy-partition.md`; the
two textbook steps 1.3(iii) and 1.3(iv) are its named sorries.

**1.4 Witness-search semidecidability (J4).** "there is w with V(x,w), V decidable" is the same
as "some program halts on x exactly then" (run w = 0, 1, 2, ...). So a certificate scheme is an
r.e. presentation, and T3 for one kind K is exactly "K = X ∩ {x : exists w V_K(x,w)}". Proved in
`r2-g9-t3-coverage-reduction.md` (Theorems A, B; propositions C, D). The demand is only on X.

**1.5 Pi-2 upper bound for O.** O = X \ (B ∪ P). By 1.1 (J1) B and P are Sigma_2 rel X:
B is "exists R for all t: size <= R", and P is "exists pair, T with the closed matrix of 1.2".
Sigma_2 is closed under union, so O is Pi_2 rel X. This is the bound of the task and of
`t3-necessary-semidecidability.md` Section 3; the program checks the complement algebra
(`oscillatory_is_the_complement_of_bounded_and_parabolic`).

The unconditional alternatives (without J2) are: B in Sigma_2, P in Pi_3, O in Pi_2 ∩ Sigma_3,
hence O in Sigma_3. The Pi_2 bound is the best available and is what Section 2 uses.

## 2. The no-smuggle result: Pi-2 does not decide Sigma-1

The task's warning is exact, and here it is proved.

**Theorem (separation).** The class-bounds axioms

> (Ax) u is partitioned into B, P, O; there are families Sigma_1 ⊆ Sigma_2 of subsets of u;
> B, P ∈ Sigma_2; O ∈ Pi_2 := co-Sigma_2,

are satisfied by a model in which O ∈ Sigma_1 and by a model in which O ∉ Sigma_1. Hence (Ax)
does not decide the Sigma_1 status of O; in particular "O ∈ Pi_2 rel X" does not entail
"O ∉ Sigma_1 rel X".

*Proof.* Take u = {0,1,2}, B = {0}, P = {1}, O = {2}. **Model A:** Sigma_1 = Sigma_2 = all
subsets of u. Then B, P ∈ Sigma_2 ✓, O ∈ co-Sigma_2 = all subsets ✓, and O ∈ Sigma_1 ✓.
**Model B:** Sigma_1 = {∅, B, P, B ∪ P}, Sigma_2 = all subsets. Then Sigma_1 ⊆ Sigma_2 ✓,
B, P ∈ Sigma_2 ✓, O ∈ Pi_2 ✓, and O ∉ Sigma_1 ✓. Both are models of (Ax) and disagree on
O ∈ Sigma_1. ∎ (Program: `class_bounds_do_not_decide_the_sigma1_status_of_O`.)

**The classical witness.** The separation is not vacuous. The halting set H is Sigma_1-complete
(J6, named sorry). Its complement is Pi_1-complete, hence not Sigma_1, and is a Pi_2 set. So
there is a genuine Pi_2 set that is not Sigma_1: the class bound Pi_2 does not force non-Sigma_1
*either* — it is simply silent. In the abstract frame of (Ax) the whole range from Sigma_1 to
Pi_2-complete is realised (also three decidable presentations, as in
`t3-necessary-semidecidability.md` Section 6 and `b4-a-admission-t3-coverage-or-hardness.md`
T6). The program checks the positive half too (`pi2_membership_is_consistent_...`): Sigma_1 is
inside both Sigma_2 and Pi_2.

**Consequence for the task.** The invalid inference "O is Pi_2, therefore O is not Sigma_1,
therefore no complete decidable O-witness scheme exists" is refuted. The Sigma-1 question for O
is not implied in either direction by the class bounds. It is a genuine arithmetic-dynamical
problem (Section 4), not a corollary of Section 1.5. This is exactly the point the task marks
"Why needed".

## 3. The reduction: O-Sigma_1, T3, and the vacuous case

**Theorem 3.1 (O-Sigma_1 iff T3-O).** O is Sigma_1 rel X iff there is a decidable scheme
V_O(x,w) that is complete and sound on X for O. Restated: a scheme is complete on X for O when
every x ∈ O has an accepted w, and sound on X for O when every accepted x ∈ X lies in O; these
together are O = X ∩ acc, where acc = {x : ∃w V_O(x,w)}. This is T3 for the single kind O.
(Program: `a_scheme_is_complete_and_sound_exactly_when_its_accepted_set_is_O`, exhaustive over
all schemes on a 3-point X with 2 witnesses.)

**Theorem 3.2 (T3 is three conjuncts; two decide the third).** A decision method on X — a total
program returning the kind of x — exists iff B, P, O are each Sigma_1 rel X (equivalently
Delta_1 rel X). If any two of the three are decidable rel X, the third is the complement in X of
their union, so the method exists. (Program:
`T3_needs_all_three_kinds_and_two_decide_the_third`; the equivalence is
`t3-necessary-semidecidability.md` Theorem 1 and `r2-g9-t3-coverage-reduction.md` Theorem A,
both read.)

So deciding the O question in isolation does not decide T3 unless B and P are also decided. The
O-conjunct is one of three.

**Theorem 3.3 (vacuous O-coverage).** If Z = ∅ (no rational O start), then O = ∅, and O is
Sigma_1 rel X by the empty scheme V_O ≡ false: O = X ∩ ∅. So the O-conjunct of T3 is discharged,
and T3 reduces to deciding B and P on the rational starts of X. (Program:
`no_rational_oscillatory_start_makes_O_coverage_vacuous`.)

This is the task's "a negative result routes the exact input to B/P and resolves O coverage
vacuously". It is a legitimate verdict — an exclusion, not a positive O certificate. It is also
the reason (A) of the trichotomy is a *good* outcome for coverage: it makes the hardest kind
disappear.

Note the contrast with a measure statement: "O has measure zero" is **not** the hypothesis;
Thm 3.3 needs Z = ∅, i.e. no single rational O start. A null set can hold every rational point
(`r2-g9-t3-rational-points-on-thin-sets.md`, Theorem B, Corollary B.1: only for a non-open set
that is not the complement of a box-and-variety accepted set). So the vacuous case is genuinely
arithmetic, not measure-theoretic.

## 4. Routes (N) and (P): both blocked

Fix a rational x0 in X. To decide its kind by arithmetic, there are two effective routes
(`b4-o-oscillatory-arithmetic-nonwandering.md`, Section 6; restated here).

**Route (N), effective exclusion.** Certify x0 ∈ B or x0 ∈ P by a finite rational trapping
region. For B this is node M (M0/M1/M2): a forward-invariant rational region `{gap >= d, size <=
R}`-type bound. For P this is node P: an outward crossing state whose radial speed equals the
critical value of note 16 (P2 equality) plus clearance (P3). Both are open in the tree. Route (N)
is arithmetic in form — finitely many rational inequalities, checked exactly — but as hard as
confinement and P2 equality, which are open **hard cores** (c1, c3 in `CONTINUE.md`).

**Route (P), thin-structure certificate.** Place x0 on a proper invariant Q-variety V of its
level and decide the itinerary on V. Membership x0 ∈ V is a finite exact test (rational
arithmetic). This is the "exact thin-structure membership certificate". It is blocked by A1 /
H0(M_c) (open, `CORE-c4-t3.md` Section 4.2) and by the existence of such an x0 (none known,
`CORE-c4-t3.md` Section 4.3; `r2-g9-t3-rational-points-on-thin-sets.md` Theorem C shows the
frame alone does not force one).

**Why no cheaper route exists.** A robust (open-ball) verifier cannot cover every rational start
(`r2-g9-t3-hardness-or-collapse.md` Theorem E, conditional on N27). And by Section 2 no measure
or category argument decides x0, since the class bounds are silent on O's Sigma-1 status and a
null set can hold every rational. Any decision of x0 must use exactness (an algebraic identity)
or a finite trapping certificate — that is the whole content of (N) and (P). Both remain open for
every x0. (`the_arithmetic_route_is_open`, named sorry.)

## 5. The FH trichotomy: TS, HS, INV, R3; (A)/(B)/(C); KOL

This section restates `r2-g9-t3-oscillatory-sigma1.md` Sections 4, 5, 7 with the four named facts
made explicit and R3 isolated as the single gap. It does not reprove Theorem D; it fixates its
hypotheses.

**FH (format hypothesis).** Every accepted O-witness w for x supplies a rational time t_w and a
set T_w = Y_w ∩ V_w with Y_w a closed rational box and V_w either M or a flow-invariant real
algebraic set over Q, such that Phi_{t_w}(x) ∈ T_w and every point of T_w has kind O. This is
`t2` Theorem 5 read as a hypothesis on the format (`format_hypothesis_FH`).

**Theorem D (restated).** Assume FH and completeness for O on Z. Then (A) Z = ∅, or (B) O has
nonempty interior in M (positive measure), or (C) every accepted witness is of type 2 (a proper
invariant real algebraic Q-variety) or type 3 (a degenerate box), so Z lies in a countable union
of sets of empty interior. (Program: `a_complete_scheme_for_O_satisfies_A_or_B_or_C`, finite
model; proved by hand in the sigma1 leaf.)

**The four named facts.**

* **TS** (type 2 sets are null/nowhere dense): proper real algebraic subset of a connected
  analytic manifold. Textbook (Lojasiewicz), `sorry` `TS_proper_algebraic_subsets_are_null`. The
  program checks the finite core: a nonzero degree-d polynomial has at most d roots
  (`a_nonzero_degree_d_polynomial_...`). TS is used only to *read* (C) as null, not in the
  trichotomy.
* **HS** (the known regimes are nowhere dense): Moeckel 2007, GMPS 2022 build hyperbolic Cantor
  sets. **Quoted, not read**; `sorry` `HS_moeckel_gmps_are_hyperbolic_cantor`. So they give no
  type-1 witness, hence no (B), and they do not name a given rational start.
* **INV** (the symmetric strata are invariant): equal-mass mirror data and collinear data leave
  invariant linear subspaces. Textbook, `sorry` `INV_symmetric_data_leave_invariant_subspaces`.
* **R3** (degenerate boxes reduce to varieties): a preserved slicing is a level set of an exact
  integral, so a type-3 witness is a type-2 one. Hand argument, open, `sorry`
  `R3_a_degenerate_box_reduces_to_a_variety`. **This is the one genuine gap in Theorem D**: with
  R3 the trichotomy is (A) ∨ (B) ∨ (C-type-2); without it, type 3 must be carried separately.

**The non-wandering collapse.** Under the non-wandering corollary of
`b4-o-oscillatory-arithmetic-nonwandering.md` (Corollary 5.1, no open O- or B-certificate; needs
only Liouville and the Herman time change, no measure premise (Z)), O has empty interior, so (B)
is false in every realisation and the trichotomy collapses to (A) ∨ (C). (Program:
`under_the_nonwandering_obstruction_the_trichotomy_collapses_to_A_or_C`.) This collapse uses **no
measure input**.

**KOL is independent.** Whether O has positive measure (Kolmogorov/Alekseev) is open, quoted,
`sorry` `KOL_measure_of_the_oscillatory_set`. It enters only the reading of (B): by the collapse
above, the trichotomy does not need KOL. So KOL is assessed only as an independent measure
question, exactly as the task permits, and no result here rests on it.

**Which of (A)/(B)/(C) holds: open.** No rational start is decided either way. (A) would make
O-coverage vacuous (Thm 3.3). (B) is contradicted by the non-wandering collapse (no open O-
certificate). (C) routes the exact input to thin structure (route (P)), blocked by A1/H0(M_c).
The verdict is (A) ∨ (C) under non-wandering, with both disjuncts open.

## 6. What is proved, and what is open

Proved by hand (finite steps checked):

* Section 1: the five bookkeeping facts, cited to the r2 leaves, with the Pi-2 bound re-derived.
* Section 2: the no-smuggle separation — Pi-2 does not decide Sigma-1 (refutes the invalid
  inference; the classical witness is the halting set, J6).
* Section 3: O-Sigma_1 iff T3-O; T3 is three conjuncts; two decide the third; the vacuous case.

Open (named sorries), each a genuine gap:

* `the_arithmetic_route_is_open` — routes (N) and (P) for any fixed x0.
* `R3_a_degenerate_box_reduces_to_a_variety` — the one gap in Theorem D.
* `HS_moeckel_gmps_are_hyperbolic_cantor` — quoted, not read.
* `TS_proper_algebraic_subsets_are_null`, `INV_symmetric_data_leave_invariant_subspaces` —
  textbook, not proved here.
* `KOL_measure_of_the_oscillatory_set` — open, quoted, independent.
* `the_halting_set_is_sigma_1_complete` — textbook, J6.

**Not closed.** The Sigma-1 question for O and the trichotomy (A)/(B)/(C) are open. A second
agent must check Sections 2 and 3 (the new content) and confirm the open items stay open. This
leaf does not close node O.

## 7. Sorries, by name

1. `the_halting_set_is_sigma_1_complete` (J6). Textbook recursion theory.
2. `TS_proper_algebraic_subsets_are_null`. Textbook (Lojasiewicz); finite core checked.
3. `HS_moeckel_gmps_are_hyperbolic_cantor`. Quoted, not read.
4. `INV_symmetric_data_leave_invariant_subspaces`. Textbook.
5. `R3_a_degenerate_box_reduces_to_a_variety`. Hand argument, open.
6. `KOL_measure_of_the_oscillatory_set`. Open, quoted; independent.
7. `the_arithmetic_route_is_open`. Routes (N) and (P), open for every x0.

## 8. Checks

```
uv run chemlean three_bodies/leaves/b4-o-oscillatory-arithmetic-t3.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-arithmetic-t3.chem.py
uv run ruff check three_bodies/leaves/b4-o-oscillatory-arithmetic-t3.chem.py
uv run ruff format --check three_bodies/leaves/b4-o-oscillatory-arithmetic-t3.chem.py
```

Results: `chemlean`: not finished (16 theorems; 7 resting on `sorry`). `--sorries` lists exactly
the seven names above. `ruff check`: all checks passed. `ruff format --check`: already formatted.
No change to `general_theorem.chem.py`; no repository `sorry` is discharged.
