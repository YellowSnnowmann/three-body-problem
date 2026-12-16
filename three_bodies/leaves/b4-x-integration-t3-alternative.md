# b4-x-integration-t3-alternative: T3, all rational inputs, alternative routes

Serves node T3 of [LEAF_B.md](../../LEAF_B.md) ("coverage of every remaining rational input") and the
x-integration residual IDs **r84** (t2 finite check / L5'), **r86** (coverage), **r87** (hardness).
Program: [b4-x-integration-t3-alternative.totum.py](b4-x-integration-t3-alternative.totum.py).

## Status

**reduced.** T3 is **not** proved and **not** refuted, for any class of rational starts. None of the
three admissible answers (i) complete decidable `V_B, V_P, V_O`, (ii) a many-one reduction from a
known undecidable set, (iii) an unconditional non-semidecidability / impossibility theorem for a
named wide verifier class is reached. What this leaf adds is: (a) the exact reduction chain and its
dependency DAG, with the two identifications the task warns about kept apart; (b) a proved finite
combinatorial core (four theorems in the program, no `sorry`); (c) the maximal semidecision
boundary, stated exactly; (d) a precise statement of the single dynamic input (UM) and of why the
known embeddings do not supply it. `D` is not declared decided. No finite decision for every input
is claimed.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J3.** Chazy trichotomy: `X = B ⊔ P ⊔ O`. Hypothesis. Sorry `chazy_trichotomy_on_X`. From
  `r2-g9-t3-chazy-partition` (proved up to two textbook sorries), read.
* **J-F.** F1 (hit) and F2 (positive-speed escape) searches sound and halting. Read in
  `general_theorem.totum.py`; sorry `hit_and_escape_searches_are_sigma1`.
* **J-T1.** `t3-necessary-semidecidability` Theorem 1, Corollary 2 (read): T3 for all kinds iff one
  decision method on `X` iff `B, P, O` each `Sigma_1` rel `X`.
* **J-CR.** `r2-g9-t3-coverage-reduction` Theorems A, B and Propositions C, D (read): complete+sound
  iff complete+exclusive; soundness off `X` is free; T3 forces each kind `Delta_1` rel `X`.
* **J-S3.** `c4-t3-s3-l1` Theorem 5 (read): for a `Q`-irreducible invariant stratum `W` with
  `Her(W)`, `T3-BV(W) <=> H0(W) <=> ` the hit-or-escape dovetail is total on `D(W)`.
* **J-Her.** `c4-t3-s1-l4` (read): Herman's condition is **false** on the central, homographic and
  Sitnikov-type strata; and `c4-t3-s1-l3` (read): the hypothesis reached is Herman on the level of
  **all integrals**, not the quoted energy-level question.
* **J-lift.** `c4-t3-s2-l4` (read): a rational start has irrational lift `s_ij = 1/r_ij` in general;
  the S2/S3 frames are for **lifted-rational** starts (`q, v, s` rational), a proper subset.
* **J-A1/PB.** `c4-t3-s2-l6` hypothesis A1 and `c4-t3-s2-l2` PB (read in status/joins): a closed,
  proper, `Q`-defined, invariant `Z(c)` off which `V_x = M_c`; and a computable degree bound. Both
  open; `c4-t3-s2-l3` (read): A1 cannot come from any general D-variety theorem.
* **J-N5/27.** `r2-g9-t3-hardness-or-collapse` Sections 2, 3 (read): the shift embeddings of notes 5
  and 27 give program-input hardness only. Sorry `shift_embedding_gives_only_program_input_hardness`.

Sources. Read: the leaves named above, `LEAF_B.md` T/T3 rows, `B-NONH-AUDIT.md` section 11, `CORE-c4-t3.md`.
Quoted, **not read**: Herman (ICM 1998), Julliard-Tosel, GMPS, Pila-Wilkie, Moore 1990, Smith 2006,
Cardona-Miranda-Peralta-Salas-Presas 2021, McGehee, Moeckel. Nothing rests on an unread source; every
dynamic or arithmetic input is a named `sorry`. No float run is used; the program is exact `Fraction`-free set logic.

## 1. The statement of T3, made exact

A start `x` is a tuple of rationals: masses, positions, velocities. `G = 1`, hit distance `d > 0`.
`X` is the promise set: `E < 0`, NOHIT for all `t >= 0`, no escape with positive limit speed. `B`,
`P`, `O` are the bounded, escaping, and remaining kinds, partitioning `X` (J3). **T3** is:

> There are three decidable relations `V_B, V_P, V_O` on (start, finite witness) such that for every
> `x` in `X` of kind `K` some `w` has `V_K(x, w)` (**complete on X**), and if `x` is in `X` with
> `V_K(x, w)` then `x` has kind `K` (**sound on X**).

An admissible answer is exactly one of: **(i)** such a complete, sound, decidable scheme; **(ii)** a
computable total `f` from a known undecidable set into `X` deciding one kind; **(iii)** an
unconditional impossibility theorem for a named wide verifier class, with a non-vacuous rational
instance. The input set is **every rational start in `X`, including starts with irrational mutual
distances**. That last clause is what the c4 frame does not cover (Section 2).

## 2. Two identifications kept apart (the task's warnings, made exact)

**P1 (reduced Herman is not Herman's energy-level question).** The c4 obstruction (J-S3, J-Her) uses
`Her(W)` = "`X n W` has empty interior in `W`", where `W` is the level of **all** classical
integrals (energy, momentum, centre of mass, angular momentum; `dim W = n-1`) in the lifted
variables. An open set there is a **null** subset of the energy level. Herman's quoted question is
about invariant circles on an energy level. `c4-t3-s1-l3` says neither statement implies the other.
So a proof of the c4 obstruction is **not** a proof about the named open problem. The program's
sorry `reduced_herman_on_M_full` names the variant, not the energy-level question.

**P2 (lifted-rational starts are not all rational starts).** The lift map `q, v -> (q, v, s)` with
`s_ij = 1/r_ij` sends a rational start to a rational point iff every mutual distance `r_ij` is
rational. A rational position with an irrational distance (e.g. `r_ij = sqrt 2`) lifts to an
irrational point `s_ij = 1/sqrt 2`, so `V_x` is **not** a `Q`-variety in the lift. By J-lift the
whole S2/S3 equivalence is stated for lifted-rational starts, a proper subset. The task's input set
is strictly larger. **Theorem M3** of the program makes the gap non-vacuous: a scheme complete and
sound on a proper subset `Y` (the lifted-rational starts) need not be complete on `X`. So no frame
proved only on lifted-rational starts settles T3. This is the omission flagged in `B-NONH-AUDIT.md`
(round-3 addition) and in `CORE-c4-t3.md` section 4.3 item 3.

## 3. The reduction chain and its dependency DAG

By J-T1 and J-CR, the following are the same statement (all relative to the promise `X`):

```text
T3  <=>  a decision method g: X -> {B,P,O}, total and correct   (J-T1 Thm 1)
    <=>  B, P, O are each Sigma_1 rel X                           (J-T1 Cor 2)
    <=>  B, P, O are each Delta_1 rel X    (since they partition X; J-CR Prop C)
    <=>  a complete+sound scheme exists                           (J-CR Thm A)
    <=>  complete+exclusive scheme exists                         (J-CR Prop D)
```

So T3 is equivalent to the **collapse** `C` of `r2-g9-t3-hardness-or-collapse` section 4: each kind
drops from `Sigma_2`/`Pi_2` to `Delta_1`. The DC4-frame (J-S3) refines this off the special strata:

```text
per stratum W with Her(W):
   T3-BV(W)  <=>  H0(W)  <=>  dovetail total on D(W)                (J-S3 Thm 5)
```

At the top `W = M_c`, `D(M_c)` = lifted-rational starts off `Z(c)`, and the "No" branch is exactly
`H0(M_c)`: **no rational start of `X` has `V_x = M_c`**. The frame says something only if `H0(M_c)`
is false (a Zariski-dense rational start exists) - otherwise the obstruction is vacuous. Both sides
are open. Dependency DAG for T3:

```text
T3
├─ (needs) J3 = Chazy partition                       [open, textbook reducible]
├─ (needs) J-F = F1, F2 searches                       [read, not re-proved]
├─ frame route (i): complete scheme per kind
│  ├─ H0(M_c)                                          [open, CORE-c4 4.2]
│  ├─ reduced Herman on M_full                         [open; not the energy-level question, P1]
│  ├─ existence of a Zariski-dense rational start      [open; gate, vacuity risk]
│  ├─ A1 (closed proper Z(c)) and PB (degree bound)    [open; c4-s2-l1/l2/l3]
│  └─ L5' witness-existence for kind P                 [open; r2-g9-t3-parabolic-witness-L5prime]
├─ hardness route (ii): UM                              [open; Section 5]
│  └─ (refutes T3 if found, via J-CR Thm A)
└─ impossibility route (iii): robust-class bound        [partly proved; Section 6]
```

No edge is discharged. The DAG records the two routings as **alternative** (only one is needed), and
records that a proof of route (ii) or (iii) would **refute** T3, while route (i) would prove it.

## 4. Route (i): complete decidable `V_B, V_P, V_O`

This is the constructive outcome. J-CR Proposition D reduces soundness, once completeness is shown,
to pairwise exclusion of the three accepted sets on `X` (a statement about two finite proofs, not
the whole orbit). So route (i) is: (a) completeness for each kind, (b) pairwise exclusion. By J-S3,
completeness is per stratum equivalent to `H0(W)` together with `Her(W)` and OC-rel; the whole frame
is empty unless a Zariski-dense rational start exists (Section 3). Completeness itself is open for
**every** rational start outside the Kepler, homographic and Sitnikov-type strata (`CORE-c4-t3.md`
section 4.2). L5' witness-existence for kind `P` is open and is the separate obstruction r84.

The **degree/orphan bounds** the task names: `V_x` is the intrinsic `Q`-Zariski closure of the orbit
(L5' Theorem 1; exact and finite, program-checked there). The three-body-specific bounds are (a) PB,
a computable `D(c0) >= d*(Y)`, and (b) `O_3b`, finitely many maximal invariant orphans for the
three-body field. `c4-t3-s2-l3` (read) **refutes** any general route to (b): Picard VI is a
`D`-variety over `Q` with no rational first integral but infinitely many invariant curves in no
invariant surface, so no general D-variety theorem supplies it. (a) and (b) are open; a finite
degree search is exact but is evidence only, and `c4-t3-s2-l5` (read) carried it out for the
collinear problem only, degree `<= 3`. Nothing here decides route (i).

## 5. Route (ii): a many-one reduction from a known undecidable set

By J-CR Theorem A (read), **any** undecidable `S` reducing to one kind kills T3; `Sigma_2`-hardness
is not needed. The minimal missing statement (`r2-g9-t3-hardness-or-collapse` section 2, read):

> **UM.** There are fixed masses (or a computable family) and a computable `M |-> x_M` from Turing
> machine descriptions to rational starts `x_M` in `X` with `x_M` in `B` iff `M` never halts.

UM is harder than the known embeddings. Notes 5 and 27 embed a **shift** (symbolic dynamics) with the
program or oracle as input; a shift on infinitely many symbols carries the tape as data and is not a
universal machine. Moore 1990, Smith 2006, CMPP 2021 embed machines in **other** systems (a
constructed map/flow, a many-body configuration, steady Euler flows), not the Newtonian three-body
flow with finite rational data. The precise reason (hand, `r2-g9-t3-hardness-or-collapse` section 2,
read; sorry `finite_data_cannot_hold_witness_bit`): a rational is finite, so it fixes finitely many
symbols; a nested-interval search commits to a rational only at a finite stage, and commitment loses
the "witness exists" bit. To read that bit off finite data the flow would have to **run** the `Pi_1`
search from a finite program. No source supplies UM. Route (ii) is open.

## 6. Route (iii): impossibility for a named wide verifier class

A **robust scheme** (`r2-g9-t3-hardness-or-collapse` section 3, read) is an r.e. family of triples
`(x, e, k)`, `x` rational, `e > 0`, such that every **real** start `y` in `X` with `|y - x| < e`
has kind `k`. Validated numerics and interval/open-set certificates are of this type. Under the
program-input reduction (N27), Theorem E of that leaf proves the union of balls `G` misses infinitely
many computable starts `y_n`, so **no robust scheme is complete on those points**. That is a
conditional impossibility for a named wide class. It does **not** refute T3, because a T3 scheme may
be non-robust (exact-rational-only arguments, radical equality by a1-a4). No unconditional
impossibility for a named class is proved here, and no non-vacuous rational instance is exhibited for
the three-body flow. Route (iii) is partly proved, conditional on N27.

The **finite shadow** of the soundness gap is exact and program-checked: **Theorem M4** shows a
scheme sound on `X` whose accepted set is not inside its kind set (a point off `X` may be accepted
for free). The infinite version, where the two demands differ because `B` is not r.e., is `J-CR`
Theorem B, read; the halting bit cannot be modeled finitely.

## 7. The maximal semidecision boundary

If T3 is false, the task asks for the maximal boundary rather than a false "D decided". The
combinatorial boundary is exact and proved (no `sorry`) in the program:

**Theorem M1.** For a finite system `(X, B, P, O)`, a scheme is complete and sound on `X` iff no
start of `X` is unwitnessed, i.e. every `x` in `X` is accepted by its own kind.

**Theorem M2 (maximal semidecision).** Over all schemes sound on `X`, the accepted set for kind `K`
is pointwise maximal at `A_K = (U \ X) | K`, whose trace on `X` is all of `K`. A sound scheme
semidecides exactly `A_K n X <= K`; the unwitnessed part is `K \ A_K`, and it is non-empty iff the
scheme is not complete for `K`.

So the boundary is not "more search": for each kind the maximal sound semidecision is the kind
itself, reached by a scheme complete for that kind. T3 fails iff for some kind no scheme reaches the
whole kind - i.e. iff some start of `X` has no witness. For the real `X`, by J-S3 the boundary off
the special strata is exactly the arithmetic set `H0(M_c)`; on the special strata it is open. Because
`H0(M_c)` is open, **the maximal boundary is not determined here**, and no semidecision limit is
claimed for the three-body flow.

## 8. Open statements collected (all are named `sorry`s in the program)

1. `chazy_trichotomy_on_X` (J3), `hit_and_escape_searches_are_sigma1` (J-F): textbook / read.
2. `reduced_herman_on_M_full`: the variant (P1), open; not the energy-level question.
3. `h0_Mc`, `zariski_dense_rational_start_exists`: the two sides of the vacuity gate, both open.
4. `um_universal_machine_in_flow`: the route-(ii) input, open.
5. `finite_data_cannot_hold_witness_bit`: hand argument, Sections 5-6.
6. `shift_embedding_gives_only_program_input_hardness`: read join on notes 5, 27.
7. `all_rational_starts_have_irrational_distance_lifts`: standard; the P2 gap is already non-vacuous
   by **M3** without it.

Unproved dependencies inherited (kept open, not re-derived here): A1, PB, `O_3b`, L5', N27, and the
two textbook `sorry`s of the Chazy partition.

## 9. What the program checks, exactly

`uv run totum b4-x-integration-t3-alternative.totum.py`:
`not finished (13 theorems; resting 9 on sorry)`. No theorem is false. The four finite-model theorems
have **no** `sorry`: **M1** (`m1_t3_iff_no_unwitnessed_start`), **M2**
(`m2_maximal_semidecision_boundary`), **M3** (`m3_lifted_rational_gap_nonvacuous`), **M4**
(`m4_soundness_on_X_weaker_than_everywhere`). `--sorries` lists the nine named gaps above. `ruff
check` and `ruff format --check` pass on the program. The program proves no three-body fact; it
verifies the finite combinatorial core of the reduction and the maximal-boundary statement.

## 10. Verdict

**reduced.** T3 is undecided in both directions. This leaf (a) fixes the exact reduction chain and
dependency DAG, separating reduced Herman from Herman's energy-level question (P1) and
lifted-rational from all rational starts (P2, non-vacuous by M3); (b) proves the finite combinatorial
core and the maximal semidecision boundary (M1, M2); (c) shows the soundness-on-`X` gap is real (M4);
and (d) states the single route-(ii) input UM and why the known embeddings do not supply it. None of
(i), (ii), (iii) is reached. The finite decision requested (route (i)) is **not** shown impossible,
so `D` is **not** declared decided.
