# b4-x-integration-fix-d-b-top: the top of the D assembly and of the B assembly

Group **x-integration** (coverage completion). Serves the three residual ids the task assigns:
**x-integration-r1** (`F1 & F2 & F3 => F`), **-r2** (`F u Q => D`), and **-r8**
(`A & S & R & M => B`, whose substantive half is `R` and `M` together iff bounded diameter).
Files: this note and [`b4-x-integration-fix-d-b-top.chem.py`](b4-x-integration-fix-d-b-top.chem.py)
(`uv run chemlean FILE` and `--sorries`; see section 10).

**Status: proved-conditional. `strict_closed = false`.** The two D implications are proved by calling
the already-proved facts; the program's only step that is not shown is the one open parent,
`what_is_left_is_open`. The R & M equivalence is proved in **both** directions on the **one** margin
`u = E_pair - E`, and -- the addition of this pass -- the far-turn **sandwich is derived** from the
three elementary pointwise facts at a turn instead of being assumed. Two precise obstructions are
machine-checked: the sub-cover schema does not entail D, and the round trip bound -> margin -> bound
is strictly expansive. What is **not** shown: the parent D; A, S, R, M (the four open node
obligations, `J4`); the elementary facts (F1),(F2),(K) and the turn-to-time lift (the hand joins
`J5`/`J6`). No node is closed and no rational start is decided.

## 1. Why this leaf exists, and what the second pass adds

The two top-level implications are stated nowhere else.
[`general_theorem.chem.py`](../../general_theorem.chem.py) calls its child programs and leaves the
single `sorry` (`what_is_left_is_open`) but never *states* `F1 & F2 & F3 => F` or `F u Q => D`.
`LEAF_B.md` line 98 asserts "Under NOHIT, **R and M together are equivalent to bounded diameter**"
in prose only, while [b4-m1-margin-a2](b4-m1-margin-a2-margin-iff-bounded-diameter.md) (turn margin
`u` and launch margin `J`), [r2-g4-ledger-K3](r2-g4-ledger-K3-margin-from-diameter-bound.md)
(`c = 104/441`) and [c2-m1-a1](c2-m1-a1-margin-iff-bounded-apocentres.md) (`c2 = 275/686`) prove it
piecewise. The sibling [assemble-top](b4-x-integration-assemble-top.chem.py) proved the two D
implications and the obstruction but has the B side absent; the sibling
[assemble-b](b4-x-integration-assemble-b.md) proved the B side on one normalisation but with six
local `sorry`s.

The **first pass** of this leaf joined them: it kept assemble-top's discipline (only `sorry` is the
parent D) and folded in assemble-b's arithmetic. But it wrote the far-turn sandwich `c B_k/R <= u`
as a bare `given`. **This pass shows it**: `the_far_turn_sandwich_from_the_elementary_facts`
(section 5) takes (F1) the Jacobi split, (F2) the distance bounds, (K) the radial equation at a turn
-- the same three facts K3's program takes -- and derives **both** sides. Nothing in the R & M
equivalence is assumed beyond (F1),(F2),(K).

## 2. Joins made by reading, and sources

Joins that no program checks (the whole content of an integration leaf):

* **J1.** A node's obligation IS the conjunction (resp. the union) of its `LEAF_B.md` children. The
  reading of F, B, S, M, P, O, T as the AND nodes and Q, D as the UNION nodes is the tree
  (lines 27-57); the program checks the resulting identities, not the reading.
* **J2.** F1's **exact-sign decider** -- the field-sign leaves a1-a4 and the finite tracking of
  a1-a7/t1 -- rests on open textbook `sorry`s in its own leaves (a1 `sqrt_independence`, a6
  Tarski-Seidenberg, a7 validated enclosure). It is carried as the named atom `F1_DECIDER` and is
  **not** called; only F1's tracking is called, so those `sorry`s do not enter this file.
  `the_implication_holds_modulo_the_decider` checks that the first implication does not use it.
* **J3.** `F u Q => D` is exactly the parent `sorry` `what_is_left_is_open`. The full cover of D is
  `F u Q u T`; the termination/clearance layer T is folded into D's own words ("a finite calculation
  that tells"), which carry T2/T3 (finiteness) and T1 (soundness and clearance).
* **J4 (the open node inputs of B).** A, S, R, M are carried as boolean atoms and are **not**
  claimed. A = admission (T3: no single admission predicate); S = the all-time floor (S1 the
  exterior legs, S2 the compact segments and tails); R = `R.TRIP` (later crossings) and the
  equal-mass space case; M = M0 and M1 outside the polar band (the c1/c2 hard core).
* **J5 (the elementary facts at a turn).** A turn is a time with `R' = 0`, `R'' <= 0`, the nearest
  pair `{i,j}` fixed and the far body `k`; the margin is `u = E_pair - E`; `B_k = G m_k (M - m_k)`.
  The three facts the sandwich rests on are (F1) the Jacobi split `E = E_pair + (f/2)|Y'|^2 -
  m_k(m_i/d_i + m_j/d_j)`, (F2) `R - r <= d_i, d_j <= R + r`, and (K) at a turn `R'' <= 0` the radial
  equation `R R'' = |Y'|^2 + Y.Y''` with Cauchy-Schwarz gives `(f/2)|Y'|^2 <= B_k R/(2(R-r)^2)`.
  These are K3's joins 2 and c2-m1-a1's J-def/J-rad; the vector calculus behind them (no vectors in
  chemlean) is **not** machine-checked. What **is** machine-checked, here, is the scalar step from
  (F1),(F2),(K) to the two sides of the sandwich.
* **J6 (turns to time).** The lift from "at every turn" to "at every time" is
  [t1-invariant-set-induction](t1-invariant-set-induction.md) Theorem A (a hand proof), with the
  joins "the largest `R` on a trip is at a turn" and RETURN (every trip turns). A non-strict maximum
  (a plateau of `R`) or a final outward leg is not covered.

Sources, and whether read by this agent:

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `B-NONH-AUDIT.md` section 11 and the closing | **read** (whole) |
| `three_bodies/general_theorem.chem.py`; `three_bodies/fact_what_is_left.chem.py` | **read** (whole) |
| `t1-invariant-set-induction.md`; `r2-g4-ledger-K3-....{md,chem.py}`; `c2-m1-a1-....md` | **read** (whole) |
| `b4-m1-margin-a2-margin-iff-bounded-diameter.md`; `b4-x-integration-assemble-b.md` | **read** (whole) |
| `b4-x-integration-assemble-top.chem.py`; leaf `README.md`; `chemlean/docs/specs/language.md`, `every-case.md` | **read** (whole) |
| Chazy 1922, Marchal-Saari 1976, McGehee, Herman, GMPS | **quoted, not read**; nothing here rests on them |

No float run is used as proof; every program number is an exact fraction (`104/441`, `275/686`,
`345/343`).

## 3. D's exact hypotheses and the two implications (r1, r2)

**D's exact hypotheses.** D is stated for every **exact rational start** (rational masses, places,
velocities, `G`, and hit distance `d`), with **energy `E <= 0`**, with **`NOHIT(d)` at every
`t >= 0`**, and with **no positive-speed escape**. That is the domain of `what_is_left_is_open`.
Under it, `fact_what_is_left` shows the three kinds below zero (B, P, O) and all-part at zero, both
with no `sorry`.

The route facts, each a proved theorem the program calls:

* **F1** (tracking): `by_any_time_there_is_an_answer` and `above_zero_energy_the_method_ends`.
  F1's decider is the open atom J2.
* **F2**: `a_hit_or_a_leaver_with_speed_to_spare_is_always_found` (part 3).
* **F3**: `what_is_left_at_zero_energy` and `at_zero_energy_all_three_part_and_the_speeds_tend_to_0`.
* **Q**: `the_three_kinds_below_zero`.

> **Implication 1 (r1).** `F1 & F2 & F3 => F`. F is the AND node `F1 & F2 & F3`, so the implication
> is the node identity (`every_and_node_is_the_conjunction_of_its_children`, checked over every truth
> assignment) with the three route facts in hand. **Proved**, up to J1 and the decider atom J2
> (`the_implication_holds_modulo_the_decider` checks that the decider is not used).

> **Implication 2 (r2).** `F u Q => D`. F holds (the three facts), Q holds
> (`the_three_kinds_below_zero`), and the sub-cover `(F or Q) -> (F or Q or T)` is checked, so the
> only step left is D itself, the parent `sorry`. **Proved up to D**, the open parent (J3).

**The precise obstruction (r2).** `the_subcover_schema_does_not_entail_d` shows the sub-cover schema
does **not** entail D's content `(F and Q and cover) -> D`: the assignment `F = Q = T = cover = True`,
`D = False` satisfies the schema and falsifies the content (a counterexample assignment is checked).
So `F u Q => D` is reached only by *calling* D; it is not a consequence of the assembly identities.
D is not weakened and no case is dropped.

## 4. The one normalisation

Fix `G > 0`, masses `m_1, m_2, m_3 > 0`, `E = -e < 0`, hit distance `d > 0`,
`P = m_1 m_2 + m_1 m_3 + m_2 m_3`. For the far body `k` of the nearest pair, `B_k = G m_k (M - m_k)`,
with `B_min`, `B_max` the least and greatest of the three. The section is `S1 = 8 P/e`. The **margin**
is fixed once, as in `LEAF_B.md` and c2-m1-a1, and its two faces are pinned together:

    u = E_pair - E = pot - T_out     (the Jacobi split, F1).

The constants are `c = 104/441 = 8/9 - 32/49` and `c2 = 275/686 = 1/2 - 34/343`, with `c <= c2`
(program `104 * 686 <= 275 * 441`), so the composition uses the **single** safe constant
`c = 104/441`: wherever the larger c2-m1-a1 bound holds it implies the `c` bound. The launch margin
`J` of the S1 leaves is a different object; it enters only through the floor `d` (section 6).

## 5. The sandwich, derived (the missing step now shown)

`the_far_turn_sandwich_from_the_elementary_facts` takes (F1), (F2), (K) **as the only hypotheses**
and derives, at a turn with `R >= 8 r`,

    c B_k/R <= u <= B_k/(R - r).

* **Lower side.** By (F2), `pot >= B_k/(R+r) >= 8 B_k/(9R)` (since `R + r <= 9R/8`). By (K) and
  `R - r >= 7R/8`, `T_out <= B_k R/(2(R-r)^2) <= 32 B_k/(49R)`. So by (F1)
  `u = pot - T_out >= (8/9 - 32/49) B_k/R = 104 B_k/(441R)`. Each of the three inequalities is
  machine-checked (`show`), as in K3's `a_far_turn_keeps_a_fixed_part_of_B_over_R`.
* **Upper side.** `u = pot - T_out <= pot <= B_k/(R-r)` by (F2) and `T_out >= 0` (K3 F5).

The vector content of (F1),(F2),(K) is the hand join J5; what this pass adds is that the **scalar
sandwich is no longer assumed**: it follows from the three facts by checked arithmetic.

## 6. R & M <=> bounded diameter, both directions, on one margin (r8)

* **Direction (<=)** (`direction_A_bounded_diameter_gives_the_margin`, K3 direction A). At an
  arbitrary turn, with `u >= c B_k/R`, a uniform radius bound `R <= D_max` and `B_k >= B_min`:

      u >= c B_k/R >= c B_min/R >= c B_min/D_max =: u_*      for every turn.

  One inequality, one constant, nothing summed.
* **Direction (=>)** (`direction_B_the_margin_gives_bounded_diameter`, K3 direction B). At a turn
  `u <= B_k/(R - r)` (the upper side), `u >= u_* > 0`, `B_k <= B_max`, `r <= P/e`. Then
  `R - r <= B_max/u_*` and `R <= P/e + B_max/u_* =: S_*` for every turn. With the far distances
  `d_ik, d_jk <= R + g` (triangle) and `g <= P/e`, every pair distance is at most `S_* + P/e`
  (`the_radius_bound_gives_the_diameter_bound`).
* **One statement** (`the_one_margin_is_shared_by_R_and_M`, `the_margin_iff_bounded_diameter`). Both
  directions read the **same** `u = E_pair - E` (the program pins `u == E_pair - E`), the **same**
  section `S1 = 8 P/e`, the **same** constants. With `u_* = c B_min/D_max`, the one pair
  `(u_*, D_max)` delivers both M's conclusion (`u >= u_*`) and R's conclusion (`R <= S_*`). So
  **R & M together iff bounded diameter**, in both directions, on one margin.
* **The launch margin `J`** (`the_launch_margin_enters_only_through_the_floor`, J-peri). From
  `J = kappa (q_p - d)(Q - d)/a`, `d <= q_p` and `Q - d <= 2a`: `q_p - d >= J/(2 kappa)`. So a
  positive launch margin gives the floor `d`, and R and M never mention `J`.

The reduction "at every turn" to "at every time" is t1's Theorem A (J6); R's "no last outward leg"
is the RETURN half, named, not proved here.

## 7. The B assembly `A & S & R & M => B`, and the round-trip obstruction

**B = A & S & R & M** by the tree (J1). The substantive conjunct is **R & M**: by
`the_margin_iff_bounded_diameter` (section 6) R and M together *are* the bounded-diameter statement,
so B's "bounded" half is not vacuous; S is the floor and A admits the start.
`A_and_S_and_R_and_M_give_B` joins the identity, the equivalence and the J-peri discharge. The four
node inputs A, S, R, M are the open inputs (J4) and are **not** claimed.

**The round-trip obstruction** (`the_round_trip_is_expansive`). Direction A turns a diameter `D` into
`u_* = c B_min/D`; direction B turns a margin into the diameter `P/e + B_max/u_*`. The round trip is
`f(D) = P/e + (B_max/(c B_min)) D`, whose slope is `B_max/(c B_min) >= 1/c = 441/104 > 1`. Hence
`f(D) > D` for every `D >= 0`: the map has **no positive fixed point**. So A and B are an
equivalence of statements, but not inverse maps of constants; the four children of B are as hard as
B, and this leaf cannot be closed by reworking its own steps. The remaining content is exactly the
four input atoms and D.

## 8. What the program checks, theorem by theorem

* **Route facts (section 1):** `F1_tracking_is_proved`, `F2_is_proved`, `F3_is_proved`,
  `Q_is_proved` each call a proved fact; `D_what_is_left` calls `what_is_left_is_open`.
* **Identities (section 2):** the seven AND nodes and the two UNION nodes equal their
  conjunctions/disjunctions over every truth assignment.
* **The two implications (section 3):** `the_subcover_F_or_Q_implies_D`,
  `the_implication_holds_modulo_the_decider`, `F1_and_F2_and_F3_give_F`, `F_union_Q_gives_D`; and
  `the_subcover_schema_does_not_entail_d` (the obstruction for r2).
* **The sandwich (section 5):** `the_far_turn_sandwich_from_the_elementary_facts`.
* **The one margin (section 4):** `the_sandwich_constants_are_one_positive_pair`,
  `the_section_is_one_number`, `the_margin_is_the_pair_energy_minus_the_total`.
* **Both directions and the equivalence (section 6):** `direction_A_bounded_diameter_gives_the_
  margin`, `direction_B_the_margin_gives_bounded_diameter`,
  `the_radius_bound_gives_the_diameter_bound`, `the_one_margin_is_shared_by_R_and_M`,
  `the_margin_iff_bounded_diameter`, `the_launch_margin_enters_only_through_the_floor`.
* **The B assembly and the round trip (section 7):** `the_round_trip_is_expansive`,
  `A_and_S_and_R_and_M_give_B`, `the_d_and_b_top`.

## 9. Residual map

| ID | Obligation | State after this leaf |
| --- | --- | --- |
| **r1** | `F1 & F2 & F3 => F` | **proved** by calling the proved F1-tracking/F2/F3 facts; the decider atom (J2) is named and shown unused |
| **r2** | `F u Q => D` | **proved up to D** = `what_is_left_is_open` (J3); the sub-cover `(F or Q) -> (F or Q or T)` and its non-entailment of D are both machine-checked |
| **r8** | `A & S & R & M => B` | **proved as a composition** on one normalisation; the sandwich is **derived** from (F1),(F2),(K); the round-trip is strictly expansive; A, S, R, M are open inputs (J4) |
| (both) | `R & M <=> bounded diameter` | **proved** at turn level, one margin `u = E_pair - E`; the turn-to-time lift and the vector facts are the hand joins J5, J6 |

## 10. Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b4-x-integration-fix-d-b-top.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-fix-d-b-top.chem.py
uv run ruff check three_bodies/leaves/b4-x-integration-fix-d-b-top.chem.py
uv run ruff format --check three_bodies/leaves/b4-x-integration-fix-d-b-top.chem.py
```

Exact results:

    $ uv run chemlean three_bodies/leaves/b4-x-integration-fix-d-b-top.chem.py
    F1, F2, F3 hold; F = F1 & F2 & F3     (AND identity checked)
    F1 & F2 & F3 => F                     (proved; F2 called; decider atom J2)
    F u Q => D                            (proved; D = what_is_left_is_open)
    R & M <=> bounded diameter, both ways (one margin u = E_pair - E; sandwich derived)
    A & S & R & M => B                    (one normalisation; A,S,R,M open inputs)
    three_bodies/leaves/b4-x-integration-fix-d-b-top.chem.py: not finished
    (20 assertions, 25 theorems; resting 5 on sorry, 32 on assumptions)

    $ uv run chemlean --sorries three_bodies/leaves/b4-x-integration-fix-d-b-top.chem.py
    three_bodies/leaves/b4-x-integration-fix-d-b-top.chem.py: not finished
    (20 assertions, 25 theorems; resting 5 on sorry, 32 on assumptions)
      .../three_bodies/general_theorem.chem.py:328: theorem 'what_is_left_is_open'
        to show: open: a finite calculation that tells, for every exact start with energy of 0
        or below, whether the three stay within some size, or one leaves with no speed to spare,
        or one swings out for ever
        waiting for it: assert F_union_Q_gives_D(), assert the_d_and_b_top(),
        theorem 'D_what_is_left', theorem 'F_union_Q_gives_D', theorem 'the_d_and_b_top'

    $ uv run ruff check ...            -> All checks passed!
    $ uv run ruff format --check ...   -> 1 file already formatted

So `--sorries` lists **exactly one** step: `what_is_left_is_open`, the open parent D -- the
requirement the task set. Every other step is a call of a proved theorem, a `given` hypothesis (the
elementary facts (F1),(F2),(K), the far-turn and margin inequalities), or a checked truth
assignment; none is a `sorry`. No false claim. The 32 "on assumptions" rest on their `given`
hypotheses, not on a `sorry`. No float literal and no float run appear.

## 11. What is shown, and what is not

* **Shown (machine-checked, exact fractions, no float):** the two D implications call the proved
  F2 search and the three-kind / all-part theorems; the node identities; the sandwich, both sides,
  from (F1),(F2),(K); the two directions of the equivalence on the one margin; the constant
  reconciliation `104/441 <= 275/686`; the radius-to-diameter step; J-peri; the two obstructions
  (sub-cover non-entailment; round-trip expansiveness).
* **Conditional on the parent `sorry`:** D itself (`what_is_left_is_open`), the second implication's
  only unshown step.
* **Open inputs, not claimed (J4):** A, S, R, M and the F1 decider (J2). **Hand joins (J5, J6):** the
  vector facts (F1),(F2),(K) and the turn-to-time lift.
* **Not shown:** that any rational start has a common margin, a diameter bound, or a decided fate.
  **No node is closed and D is still open. `strict_closed = false`.**

This leaf writes only its own two files, edits no other leaf, touches no `h-*`, `r3-*`, `h4-*` or
`CORE-H-*`, does not touch chemlean, and adds no proof rule. Full `ruff`/`pytest` and `--sorries` on
`general_theorem.chem.py` belong to the final judge (no file there was changed).
