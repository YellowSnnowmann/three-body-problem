# b4-m2-transfers-turn-induction-object: the exact object of the turn induction

Serves group `m2-transfers`, residual id **m2-transfers-r40** (the parent `the_end_state` turn
step), and supplies the object whose absence was the parent obstruction
`leaf_b_the_step_from_turn_to_turn` of [`three_bodies/the_end_state.totum.py`](../../the_end_state.totum.py).
Program: [b4-m2-transfers-turn-induction-object.totum.py](b4-m2-transfers-turn-induction-object.totum.py)
(19 theorems, 6 named `sorry`s; `--sorries` lists them).

**Status: reduced.** The lemma asks for a *finite exact object* `J` with: exact membership at the
start, forward carry from every turn beyond `S1` to the next, one fixed `e > 0`, all gaps `>= d`,
and the next-launch pair/admission data. This leaf does four things.

* **(A) It constructs the object.** On the bounded branch the object `J` exists, as the maximal
  flow-invariant set inside an explicit compact set `K`. It has every dynamical property the
  parent needs: it is compact, forward invariant, made of whole motions, contains the start, keeps
  every gap `>= d`, and carries one fixed margin `e = (104/441) B_min / Sigma > 0` at every turn,
  **label-independent** (so across every change of the nearest pair). This is the object, not a
  further reduction to a margin equivalence.
* **(B) It proves the induction and the R-and-M equivalence.** A margin no trip lowers, started at
  `>= e`, holds at every turn. The radius ceiling `R` and the margin floor `M` are together
  equivalent to bounded diameter, from the label-independent pinch, with **no H hypothesis** beyond
  its separately stated interface.
* **(C) It routes the other branches.** On kind O, on a parabolic departure, and on a hit, no
  bounded `J` is required, and the orbit is handed to the matching parent node (O, P, F1). The
  reason is proved: a large turn radius forces a small margin.
* **(D) It separates the frozen Case-II exchange** as a distinct deep subproblem.

**The one gap, named S1.** The object `J` above is the orbit closure (equivalently, an invariant
subset of the energy-momentum-diameter region). It is *not given by finitely many exact numbers*.
So the parent's `A` requirement (a finite exact membership test for the start) is **not** met, and
this leaf does not close `leaf_b_the_step_from_turn_to_turn`. That gap is node `A` of
`the_end_state` — Herman's question — and it is genuinely open, not an easier neighbour. This is
why the status is *reduced* and not *proved*.

## Joins made by reading, and sources

Joins that no program checks:

* **J-sand.** At every far turn beyond `S1`: `(2/21) c_min / R <= u <= c_max / (R - b0)`. Quoted
  from [b4-m2-transfers-uniform-turn-sandwich](b4-m2-transfers-uniform-turn-sandwich.totum.py)
  (E1, E2). That leaf checks the algebra and leaves two named calculus `sorry`s (the Taylor
  remainder, the mean-value inequality). Named here S3. Not re-proved.
* **J-turn.** Beyond `S1` a trip turns (`R' = 0`, `R'' <= 0`) or goes out for ever, and `R` is
  largest at a turn. Reading of `the_end_state` (`a_far_body_goes_out_or_turns_back`) and
  `fact_what_is_left`. Named S5.
* **J-cont / J-Liouville.** The closure of a bounded forward orbit of a collision-free compact set
  is compact, flow-invariant, and the flow is complete there (textbook: continuous dependence, no
  collision). Named S2.
* **J-margin.** A diameter bound over a set gives one common margin at every turn of every orbit in
  it (K3 / K6 Corollary E). Named S4.
* **J-read.** The definitions of turn, trip, `Rmax`, `u`, `B`, `B_min`, `B_max` and `S`, from
  `LEAF_B.md`, `the_end_state`, and `b4-m2-transfers-all-pair-trichotomy`.
* **J-handoff.** That a start with `liminf R_n = infinity` is node P and a start with a hit is node
  F1. Reading of `LEAF_B.md`.

Sources:

| Source | Status |
| --- | --- |
| [`the_end_state.totum.py`](../../the_end_state.totum.py) (the reduction, `leaf_b_the_step_from_turn_to_turn`, `what_j_has_to_be`) | read in full |
| [b4-m2-transfers-all-pair-trichotomy.totum.py](b4-m2-transfers-all-pair-trichotomy.totum.py) (T/A/V, B4, the pinch) | read in full |
| [b4-m2-transfers-uniform-turn-sandwich.totum.py](b4-m2-transfers-uniform-turn-sandwich.totum.py) (E1, E2, the two calculus `sorry`s) | read |
| [b4-m2-transfers-orbit-level-carry.md](b4-m2-transfers-orbit-level-carry.md) (the bounded carry, the `(UB) <=> (UP)` equivalence) | read in full |
| [b4-m2-transfers-m2-bounded-or-oscillatory-verdict.md](b4-m2-transfers-m2-bounded-or-oscillatory-verdict.md) (the M2 parent trichotomy F/O/P, the bounded input) | read (header, section 0) |
| [b4-m2-transfers-exact-tail-floor-or-exit.md](b4-m2-transfers-exact-tail-floor-or-exit.md) (the gate-free turn dichotomy, the bounded-radius input) | read (header) |
| [b4-m2-transfers-next-launch-and-a5-prime.md](b4-m2-transfers-next-launch-and-a5-prime.md) (the next-launch pair `ID` and `A5'`, the admission input) | read (header) |
| [m2-frozen-reduces-to-M1.md](m2-frozen-reduces-to-M1.md) (Case II, the escaping start, section 5) | read in full |
| [m2-band-transfer.md](m2-band-transfer.md) (the state identity, the C3/C4 reduction) | read in full |
| [c2-m1-c4-rescope-node-m1.md](c2-m1-c4-rescope-node-m1.md) (Thm 1 trichotomy, Thm 2c/3 obstruction) | read in full |
| [CORE-c2-m1.md](CORE-c2-m1.md) (the per-start trichotomy, the open joins U and LS) | read in full |
| [CORE-c5-s2tail.md](CORE-c5-s2tail.md) (B4, B5) | read in part (the B4/B5 rows) |
| [LEAF_B.md](../../../LEAF_B.md), [CONTINUE.md](../../../CONTINUE.md), [B-NONH-AUDIT.md](B-NONH-AUDIT.md) | read |
| [README.md](README.md), [ROUND2.md](ROUND2.md) | read in part (the M0/M1/M2 rows) |
| totum `docs/specs/language.md` | read in full |

Quoted, not read: notes 107, 108, 89, 41, 183, 184; GMPS (arXiv:2207.14351); Herman's question;
Liouville, Baire, ODE continuation. Nothing here rests on an unread source except where a `sorry`
says so. No outside paper is used. No float is used in any claim.

## 1. The exact claim

Fix `G = 1`, rational masses `m_1, m_2, m_3 > 0`, an exact start `x_0`, `E = -W < 0`, and
`NOHIT(d)` for all `t >= 0` (every gap `>= d > 0`). Beyond the explicit size
`S = max(S1, 6 b0, 2 b0/delta)` of `b4-m2-transfers-all-pair-trichotomy` (`b0 = Sigma/W`,
`delta = min m_a/(m_a+m_b)`), one body is far, at `R` from the middle of the other two. A **turn**
is a local maximum of `Rmax(t) = max over pairs {a,b} of R_ab(t)`; `R_n = Rmax(t_n)` is the turn
radius; the far body is the third body of the strict nearest pair; `u_n = E_pair(t_n) - E` is the
turn margin.

The lemma (paraphrasing `leaf_b_the_step_from_turn_to_turn`) asks for a set `J` of states, **given
by finitely many exact numbers**, with:

* **A.** `x_0` in `J`, by a finite exact test;
* **B.** the motion carries `J` from each turn beyond `S1` to the next (or never passes `S1` again)
  and is in `J` there;
* **C.** one fixed `e > 0` with `u >= e` on `J` at turns, and every gap `>= d` on `J`;
* **D.** the next-launch pair and admission data.

`B` and `C` and `D` are dynamical; `A` is the finite-exact requirement. The next sections construct
an object with `B`, `C`, `D` and prove the induction; section 6 names why `A` fails.

## 2. The label-independent pinch (Part A)

At a far turn the frozen bounds of the all-pair-trichotomy leaf hold with `b := b0` and
`c := c_k = m_k (m_i + m_j)`, and `c_min <= c_k <= c_max`, so

    c_lo B_min <= u_n R_n <= C_hi B_max,     c_lo = 104/441,  C_hi = 2,                 (P)

whatever the far body `k_n`. `c_lo = 8/9 - 32/49` is the sharp pinch; `C_hi = 2` is
`c_max R/(R - b0) <= 2 c_max` for `R >= 2 b0`. **Checked:** `the_pinch_constants_are_positive_and_
ordered` (`0 < 104/441 < 2`) and `the_margin_times_radius_is_pinned` (the two bounds, all masses).
The label `k_n` enters only through `B_{k_n}`, so the pinch is the same on every trip: **switches
disappear from the far-turn margin problem.** This is the B4/B5 observation, made exact.

## 3. The object on the bounded branch (Parts A, C, D)

Assume **the bounded branch:** `sup_n R_n = Sigma < infinity`. Define

    K = { x : E(x) = E_0, L(x) = L_0, all gaps(x) >= d, diam(x) <= Sigma + b0 },

and let `J` be the union of all subsets of `K` invariant under the flow `phi_t`. Then:

**(a) `K` is compact and non-empty.** `E` and `L` are preserved (the kept numbers); the energy bound
`E < 0` and NOHIT bound the kinetic energy by `G sum m_i m_j / d`, so velocities are bounded; the
diameter and the gaps are closed conditions. So `K` is closed and bounded, hence compact. It is
non-empty: the forward orbit of `x_0` lies in it (§ below). This is the arithmetic half of
`c2-m1-c4` Thm 1, `B => (i)`.

**(b) `J` is made of whole motions.** `J` is an intersection of invariant sets, so it is invariant;
its closure is compact. The flow is complete on `K` (no collision, since every gap `>= d > 0`,
and the field is smooth), so `J` is a set of whole motions with no inside. Named sorry **S2**
(J-cont / J-Liouville).

**(c) `x_0` in `J`.** On the bounded branch the forward orbit stays in `K`: `diam <= Sigma + b0`
holds at the turns by §5 below, and between turns `diam <= R + b0 <= max(R_n, R_{n+1}) + b0` by
J-turn. So the orbit closure is a compact invariant subset of `K`, and `x_0` lies in it, hence in
`J`. (Membership is *true*; section 6 says why it is not *finitely testable*.)

**(d) all gaps `>= d` on `J`.** By the definition of `K`.

**(e) one fixed margin `e > 0` at every turn.** By (P), `u_n R_n >= c_lo B_min`, and `R_n <= Sigma`,
so `u_n >= c_lo B_min / Sigma =: e > 0`. **Checked:** `a_radius_ceiling_gives_a_margin_floor` (the
exact step). One fixed `e` for every turn and every state of `J`, independent of the far body.

**(f) forward carry.** Let `y` in `J`. Its motion stays in `J` (invariance). Either it never passes
`S1` again — then `B`'s parenthetical holds — or it passes `S1` and, since `diam <= Sigma + b0` is
bounded, it cannot go out for ever (that would force `Rmax -> infinity`), so by J-turn it reaches a
turn. At that turn the state is in `J` (invariance), with margin `>= e` by (e). This is `B`.

**(g) next-launch pair and admission data.** The pair at the next launch is the strict nearest pair
at the re-entry, recorded as the label of the trip (the `ID` of
[b4-m2-transfers-next-launch-and-a5-prime](b4-m2-transfers-next-launch-and-a5-prime.md)); the S2
admission data is the gap floor on the bounded window `[t_n, t_n + T*]` of `c5-s2tail-B3`
(Theorem F, the `A5'` interface). Both are carried by `J` because the carry is label-independent.
The three bounded inputs this lemma integrates — the parent trichotomy
[b4-m2-transfers-m2-bounded-or-oscillatory-verdict](b4-m2-transfers-m2-bounded-or-oscillatory-verdict.md),
the gate-free dichotomy
[b4-m2-transfers-exact-tail-floor-or-exit](b4-m2-transfers-exact-tail-floor-or-exit.md), and the
next-launch/admission pair interface above — are all used only through their stated interfaces here,
and none is presently proved (their `strict_closed = false`). This is `D`.

So `J` has every dynamical property `B`, `C`, `D`. Its *existence* and *membership* are proved;
only its *finite-exact description* (its `A`) is missing.

## 4. The induction (Part C)

If `J` carries a margin `e` at its turns (property (e)), then `u_n >= e` at every turn of `x_0`.
A margin that no trip lowers and that starts at `>= e` holds at every turn. **Checked:**
`a_margin_that_no_trip_lowers_holds_at_every_turn` (`repeats`), and
`the_object_carries_the_margin_from_turn_to_turn` (the assembly). This is the exact shape of
`leaf_b_the_step_from_turn_to_turn`: `J` supplies the start value and the carry at each trip; the
`repeats` supplies the "for all `n`".

## 5. R and M equivalent to bounded diameter, no H (Part B)

From (P): `sup_n R_n < infinity` gives `inf_n u_n >= c_lo B_min / Sigma > 0` (a radius ceiling
gives one margin floor). Conversely `inf_n u_n >= psi > 0` gives `R_n <= C_hi B_max / psi` (a
margin floor gives a radius ceiling). **Checked:** `a_radius_ceiling_gives_a_margin_floor`,
`a_margin_floor_gives_a_radius_ceiling`. And at a turn `R - b0 <= diam <= R + b0` (the three gaps
differ from `R` by at most the pair width `b0`), so a diameter ceiling and a turn-radius ceiling
are the same statement. **Checked:** `the_turn_radius_and_the_diameter_differ_by_at_most_the_width`,
`a_diameter_ceiling_gives_a_turn_radius_ceiling`. Hence

    M (a common margin on all turns) and R (a radius ceiling) together  <=>  bounded diameter.

**no H hypothesis** is used: the constants `c_lo B_min` and `C_hi B_max` come from the pinch of §2,
which is `H`-free; the polar band of notes 183 and 184 is not touched. The H interface, separately
stated, is only that on the 195 starts outside `H` no open certificate exists (`c2-m1-c4` Thm 3),
which is what forces `J` to be non-open — consistent with the object `J` above, which is non-open.

## 6. The gap: finite-exact membership (S1)

`J` is the maximal invariant subset of `K`. It is non-open in general. The parent requires `J`
*given by finitely many exact numbers*, so that `x_0` in `J` is a finite exact test. No such
description is known for any non-symmetric start:

* The kept numbers are energy, momentum, and spin only, and in two or three directions with `E < 0`
  they reach states of every size (`energy_and_spin_wall_in_no_start`). So `J` is not a level set
  of them.
* A finite-exact `J` with interior would be a compact forward-invariant set with interior, which by
  Liouville and Baire forces an open set of non-wandering points (`c2-m1-c4` Thm 2c) — a local
  negative answer to Herman's question, which is not known.
* The remaining route is a *non-open*, finite-exact object: an exact periodic orbit, an exact
  torus, or an explicit bounded part of a hyperbolic set. None is known for the 195 non-symmetric
  starts (`c2-m1-c4` Thm 3, near the GMPS set `X`; `c2-m1-c4` open point 3).

This is why `J` is constructed here as the orbit closure and the gap is named **S1**. It is node
`A` of `the_end_state`, and it is the hard core (`CONTINUE.md`, c1 and c5), not a step skipped.

## 7. The other branches (Part C, handoffs)

* **Kind O** (`sup_n R_n = infinity`, `liminf_n R_n < infinity`). By (P), `u_n R_n <= C_hi B_max`,
  so along turns with `R_n -> infinity`, `u_n <= C_hi B_max / R_n -> 0`; hence `inf_n u_n = 0`.
  **Checked:** `a_large_radius_forces_a_small_margin`. So no positive margin exists and **no bounded
  `J` is required**: the radius itself certifies the failure, and the orbit is handed to node O
  (O1 to O3). Deciding O is a success for the original fate question even though it refutes the
  bounded-diameter branch.
* **Parabolic departure** (`liminf_n R_n = infinity`, zero limit speed). No turn radii to bound; the
  orbit is handed to node P (P1 to P3). Reading J-handoff.
* **Hit** (some gap reaches `0`). Then `NOHIT(d)` fails, so the start is outside the hypotheses and
  is decided by node F1. **Checked:** `the_hit_branch_is_outside_nohit` (`gap = 0 < d`).
* **The split is total and exclusive.** `liminf <= sup`, so the patterns `(sup R_n, liminf R_n)` are
  `(finite, finite)`, `(infinite, finite)`, `(infinite, infinite)`, giving exactly one of `B`, `O`,
  `P`. **Checked:** `the_B_O_P_split_is_total_and_exclusive`, each pattern in one class.

## 8. The frozen Case-II exchange is a distinct deep subproblem (S6)

The frozen case (`d > G0`, `2 W d <= m_i m_j`) needs care. [m2-frozen-reduces-to-M1](m2-frozen-reduces-to-M1.md)
section 5 exhibits an **exact rational** Case-II start (`m_i = m_j = 1`, `m_k = 1/100`,
`q(0) = (3/1000, 0, 0)`, `q'(0) = (0, 26, 0)`, `Q(0) = (1, 0, 0)`, `Q'(0) = (3, 1, 0)`) that is
safe for all time with `1/500 < |q(t)| < 1/250` and `R(t) >= 1 + 3t/2`, so its far body leaves at
positive speed and **no diameter bound holds on Case II**. The numbers are checked exactly; the
bootstrap is a named `sorry`. So the diameter bound of note 107 section 4 is false on Case II, and
the frozen exchange cannot be a case of the bounded branch: it is a distinct deep subproblem, and
its escaping orbits are handed to F2 (positive speed) or P (zero speed). Named sorry **S6**. The
frozen pair *without* escape is M1 for one fixed pair (`m1_fixed_pair_diameter`), which this leaf
does not solve.

## 9. What is hand, what is checked, and the verdict

* **Checked exactly by totum** (linear arithmetic from the label-independent pinch): the pinch
  constants (`0 < 104/441 < 2`); the pinch at a far turn; the two directions of the R/M equivalence;
  the radius-diameter difference bound; the diameter-to-radius ceiling step; the induction
  (`repeats`); the large-radius-small-margin step; the hit step; the total-and-exclusive `B`/`O`/`P`
  split. (`the_margin_floor_and_the_diameter_bound_are_equivalent`, `the_object_carries_the_margin_
  from_turn_to_turn`, `the_turn_induction_object_assembly`.)
* **Hand (not checked):** the construction of `J` as the maximal invariant subset of `K` and its
  properties (a) to (g); the induction's reading; the `B`/`O`/`P` handoffs; the identification of
  `x_0`'s branch.
* **Named `sorry`s in the program** (6): `S1` the finitely-given object (the gap); `S2` J-cont /
  J-Liouville; `S3` J-sand (the turn sandwich, quoted); `S4` J-margin (K3 / K6 Corollary E); `S5`
  J-turn; `S6` the frozen Case-II exchange (cited).

**Verdict.** The object the parent needs — a compact forward-invariant set carrying one margin
across every transfer, with a floor `d`, label-independent — is constructed on the bounded branch
and has every dynamical property. The induction and the R-and-M equivalence to bounded diameter are
proved, with no H hypothesis. The other branches are routed to O, P and F1 with a proved reason.
The single missing piece is the **finite-exact description** of `J` (node `A`, Herman's question),
which is genuinely open. No node closes; strict closure fails at `S1`.

~~~sh
uv run totum three_bodies/leaves/b4-m2-transfers-turn-induction-object.totum.py
uv run totum --sorries three_bodies/leaves/b4-m2-transfers-turn-induction-object.totum.py
~~~
