# b4-x-integration-assemble-b: A & S & R & M give B on one normalisation

Group `x-integration`, residual id **x-integration-r2** (the assembly implication A & S & R & M => B,
one of the nine missing assembly implications of `B-NONH-AUDIT.md` section 11 and `LEAF_B.md`).
Serves node **B** of `LEAF_B.md`, "Safe and bounded", whose children in the tree are A (verify the
initial state meets the certificate), S (keep the distance floor at every time; S1 & S2), R (exclude
a last outward leg with no return) and M (keep a common positive margin on all turns; M0 & M1 & M2).
Kind: **integration**.

Program: [`b4-x-integration-assemble-b.chem.py`](b4-x-integration-assemble-b.chem.py)
(19 theorems; `--sorries` lists 5 named steps; `ruff check` and `ruff format --check` pass).

**Status: proved-conditional. `strict_closed = false`.** This is a **second pass** on the lemma, not
a repeat. The composition is proved on one normalisation: the arithmetic that turns the four node
inputs into "safe and bounded" is machine-checked (19 theorems, exact rational arithmetic, no float),
and the two real-analysis joins that the first pass listed as additional `sorry`s are now settled --
J5 (the trip maximum is at a turn) is proved by hand in section 4.1, J6 (the trips cover the line) is
`t1-invariant-set-induction` Theorem A, itself a hand proof, so it is a named join by reading and not
a sorry. What the first pass left implicit or wrong is corrected: B is split into three clauses and
each is charged to a child; the off-excursion and bounded-tail regimes are bounded; K3's "kink caveat"
(pair switches) is **closed** (section 4.2); and the composition is identified as an **equivalence**,
not a reduction (section 6). The four node obligations **A, S, R, M are open** (A is T3; S is the S1
true-flow clock and the S2 compact-tail spin floor; R is `R.TRIP` and the equal-mass space case; M is
M0 and M1 outside the polar band, i.e. c1/c2). Nothing here proves B for any start, no node is
closed, and no rational start is decided.

## Joins made by reading, and sources

The whole content of an integration leaf is the shape of its joins; no program checks these.

* **J1.** A node's obligation IS the conjunction of its `LEAF_B.md` children. B = A & S & R & M,
  S = S1 & S2, M = M0 & M1 & M2 (tree lines 33-52). The spine checks the child lists
  (`b4-x-integration-spine`).
* **J2.** A **turn** is a time with `R' = 0`, `R'' <= 0`, `R >= S1`, nearest pair `{i,j}`, far body
  `k`; `u = E_pair - E` at a turn; `B_k = G m_k (M - m_k)` (K3 `J-def`/`J-rad`).
* **J3.** The far-turn sandwich at a turn with `R >= 8r`: `c B_k/R <= u <= B_k/(R - r)`, with
  `c = 104/441` (K3 Claims A/B) and the same sandwich `275/686 <= uR/B <= 345/343` (c2-m1-a1). Only
  positivity of `c` is used.
* **J4.** `r <= P/e` for the nearest gap (K3 (F3), from `m0-confinement-bound`); `R <= diameter`, and
  the far distances `d_ik, d_jk <= R + r` (K3 (F2), (F4), triangle inequality).
* **J5.** On a smooth piece (nearest pair fixed, NOHIT) the largest `R` is at a turn or an endpoint;
  at a switch time it is at most the diameter, which is `<= 2P/e`. **Proved by hand, section 4.1-4.2.**
* **J6.** `t1-invariant-set-induction` Theorem A: the launch states, the map `Phi: K -> K`, the floor
  `d`, the no-Zeno least trip time `tau0` and the margin `u_0` give the orbit for all `t >= 0`,
  NOHIT(d) for all `t`, and a uniform diameter bound. A hand proof by reading, not re-run here.
* **J7.** `MG <=> BR` (`b4-x-integration-assemble-m`, on c2-m1-a1 and `c5-s2tail-B5`): one common
  margin at every far turn is equivalent to `sup_n R_n < infinity`. Both directions are re-checked
  in this program (theorems 2 and 3).
* **J8.** `J`-peri: a positive S1 launch margin `J` pins the floor `d` (`qp - d >= J/(2 kappa)`).
  Arithmetic checked; the S1 geometry is the sibling leaf's.

Sources, and whether read:

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `three_bodies/leaves/README.md`, `ROUND2.md`, `B-NONH-AUDIT.md` s.11 | **read** (whole) |
| `c2-m1-a1-margin-iff-bounded-apocentres.md` | **read in full.** The sandwich, `u = E_pair - E`, `275/686`. |
| `r2-g4-ledger-K3-margin-from-diameter-bound.md` | **read in full.** Directions A and B, `S1 = 8P/e`, `c = 104/441`, (F1)-(F5), join 3/4. |
| `t1-invariant-set-induction.md` | **read in full.** Theorem A, the defects D1-D4, the Zeno example. |
| `m0-confinement-bound.md` | **read in full.** `g <= P/e`; diameter `< S1 + 2P/e` for `R <= S1`. |
| `b4-x-integration-assemble-m.md` | **read in full.** `MG <=> BR`; the round trip is expansive. |
| `b4-x-integration-spine.md`, `b4-x-integration-fix-s1-s2-drift.md` | **read in full.** The nine implications; the S1 launch margin `J`, J-peri. |
| `t1-hypothesis-ledger.md` (rows R, M, K) | **read.** R.NO_LAST_LEG, R.TRIP open; class K. |
| `CORE-c1-drift.md`, `CORE-c2-m1.md` (heads, section 1-2) | **read.** c1 is bounded-diameter certification on M1; c2 is M1's magnitude. |
| `three_bodies/general_theorem.chem.py` lines 300-347; `fact_what_is_left.chem.py` | **read.** The parent `sorry` `what_is_left_is_open`. |
| `chemlean/docs/specs/language.md`; `every-case.md`; `cases.md` | **read.** |
| `the_end_state.chem.py`, `m2-turn-margin-formula.md`, `c5-s2tail-B5`, notes 89/108/132/178/182 | **quoted only**, through K3 / c2-m1-a1 / assemble-m. Nothing rests on their wording. |
| GMPS, Chazy, Herman | **quoted, not read.** Orientation only. |

## 1. B is three clauses, and each is charged to a child

B is "safe and bounded". Split it into three clauses, none of which the first pass separated:

* **EXIST**: the orbit of `x0` exists for all `t >= 0`.
* **SAFE**: `NOHIT(d)` -- every pair distance is `>= d` at every time.
* **STAY**: there is ONE number `D_star` with every pair distance `<= D_star` at every time.

The charging, which must be checked rather than assumed:

* **SAFE is S, by definition.** S (node S, = S1 & S2) is "keep the distance floor at every time", with
  one `d`. That is `NOHIT(d)` at every time, word for word. So SAFE is charged to S with **no join**.
  The first pass charged safety to the t1 induction; it does not need to.
* **STAY is R and M together.** This is the whole content (sections 3-4). `LEAF_B.md` line 98:
  "Under NOHIT, R and M together are equivalent to bounded diameter." The forward half (R & M give the
  bound) is the composition; the converse half is K3 direction A, used only to state the equivalence.
* **EXIST is SAFE + STAY.** With the gaps `>= d` (no collision) and the diameter bounded (no blow-up),
  the maximal solution extends to all of `[0, infinity)`; this is the continuation step, a named hand
  join, and it is not the content of the composition.

## 2. The one normalisation (fixed once)

Fix `G > 0`, masses `m_1, m_2, m_3 > 0`, `E = -e < 0`, hit distance `d > 0`,
`P = m_1 m_2 + m_1 m_3 + m_2 m_3`. For the far body `k` of the nearest pair `{i,j}`, with
`B_k = G m_k (M - m_k)` and `B_min`, `B_max` the least and greatest of the three, the section is

    S1 = 8 P/e.

The **margin** is fixed once, as in `LEAF_B.md` and c2-m1-a1:

    u = E_pair - E,

the two-body energy of the nearest pair minus the total energy. The constants are

    c  = 104/441 = 8/9 - 32/49      (K3 direction A)
    c2 = 275/686 = 1/2 - 34/343     (c2-m1-a1 lower side)
    C2 = 345/343 = 1 + 2/343        (c2-m1-a1 upper side)

Both lower constants are positive and `c <= c2` (`the_sandwich_constants_are_one_positive_pair`), so
using the single safe constant `c = 104/441` is valid wherever the larger c2-m1-a1 bound holds: no
mismatched constant is used. `S1` is one positive number (`the_section_is_one_number`), the turn
threshold of R and M and the launch section of S2. The S1 launch margin `J` is **not** used in R or M;
it enters only through `d` (section 5).

## 3. The composition A & S & R & M => B

**Theorem.** Let `K` be the launch set of real states (A's certificate), `x0` a rational start, `Phi`
the next-launch map, `tau` the trip time. Suppose

* **(A)** `chi_K(x0) = true`, `x0 in K`, and the diameter at the start is the finite `D_0`;
* **(S)** on every trip and on the compact tail, every pair gap is `>= d` (one `d`);
* **(R)** for every launch of the orbit, at any trip index, the trip ends in a turn, or a global
  radius bound `R_in` is already in hand (no last outward leg with no return);
* **(M)** one `u_* > 0` with `u_n >= u_*` at every far turn `n`.

Then the maximal orbit of `x0` is defined for all `t >= 0`, and

1. **SAFE**: every pair distance is `>= d` for all `t`;
2. **STAY**: every pair distance is `<= D_star` for all `t`, with

       D_star >= D_0,                        the start,
       D_star >= S1 + 2 P/e,                 off an excursion, and at a switch,
       D_star >= (P/e + B_max/u_*) + P/e,    an excursion that turns,
       D_star >= R_in + P/e,                 a final outward leg with a bound in hand,

   one number, uniform in the trip index, nothing summed.

*Proof, mirrored by the program.*

### 3.1 SAFE

SAFE is S by definition (section 1); the program's `S_the_all_time_floor` carries it. Done.

### 3.2 STAY in the four regimes

Every time is in exactly one of four regimes (the cover is J1 plus the definition of a trip and of
the section S1; a discrete reading, no dynamics):

* **Regime 0 (the start).** At `t = 0` the diameter is `D_0`, finite, from A.
* **Regime 1 (off an excursion).** The chosen nearest pair has `R <= S1`. By `m0-confinement-bound`
  (b), with the nearest gap `g <= P/e` (m0 (a), the same (F3)), the two far distances are
  `R + g <= S1 + 2 P/e`, so the diameter is `< S1 + 2 P/e`
  (`the_bounded_tail_has_the_one_diameter_bound`). This is the **M0** case, and the bounded tail.
* **Regime 2 (an excursion that turns).** The trip is beyond S1, and (R) gives a turn at which (M) is
  read. At the turn, direction B (`direction_B_gives_the_radius_bound`, K3 (F5)) gives
  `R <= P/e + B_max/u_*`; with the nearest gap `<= P/e` (F3), the far distances are `R + g`, so the
  diameter is `<= (P/e + B_max/u_*) + P/e` (`the_radius_bound_gives_the_diameter_bound`). The turn
  bound holds at **every** far turn at once (the unknowns of the program stand for an arbitrary `n`;
  nothing is summed) -- this is the substance of J7.
* **Regime 3 (a final outward leg).** There is a last outward leg, and R's second branch supplies the
  global radius bound `R_in`; with the nearest gap `<= P/e`, the diameter is `<= R_in + P/e`.

**The switch times (closing K3's kink caveat).** This is what the first pass and K3 left out ("a
maximum of `R` at a switch is not covered; that is M2"). At a **switch** of the nearest pair, two gaps
tie for the minimum. If the nearest pair is `{i,j}` just before and `{i,k}` just after, continuity of
the gap functions gives `r_ij = r_ik = rho`, the nearest gap at the switch. Then the third gap
`r_jk <= r_ij + r_ik = 2 rho` (triangle inequality through `x_i`), so the diameter
`max(rho, rho, r_jk) = r_jk <= 2 rho`. The nearest gap obeys `rho <= P/e` (F3), so every distance at
a switch, and the far radius `R` for either pair, is at most `2 P/e <= S1 + 2 P/e`
(`the_switch_time_is_at_the_off_excursion_bound`). So switch times sit inside regime 1's bound and
need no new obligation. The first pass's J5 assumed no switch occurred; this closes that assumption.

### 3.3 One number

The four regime bounds are combined by `the_four_regimes_fit_in_one_number`: a case split over which
regime a time is in shows that on every regime any distance is at most `D_star`, once `D_star`
dominates that regime's bound. So `D_star` is one number, no term depends on the trip index, and
nothing is summed. This is the point the assembled margin needs: the bound is a function of the
inputs, never a running total (compare the round-trip obstruction, section 6).

### 3.4 EXIST

Let `[0, T_max)` be the maximal interval of the orbit. On it, SAFE keeps the gaps `>= d > 0` (no
collision) and STAY keeps the diameter `<= D_star` (no blow-up), so the phase point stays in a compact
set and the solution extends past any finite time (the repo's `only_a_collision_can_end_the_motion`,
quoted). Hence `T_max = infinity`. This is the continuation join, named, and it is separate from the
per-trip work.

## 4. The two real-analysis joins

### 4.1 J5: the trip maximum is at a turn

**Lemma J5.** Let `I = [alpha, beta]` be a closed interval on which (i) the flow exists, (ii) the
nearest pair `{i,j}` and far body `k` are constant, (iii) NOHIT holds. Then the far radius
`R(t) = |x_k(t) - c_ij(t)|` is real-analytic on `I`, and `sup_I R` is attained at `alpha`, at `beta`,
or at an interior point `t*` with `R'(t*) = 0` and `R''(t*) <= 0` (a turn).

*Proof.* Under NOHIT the three-body vector field is real-analytic in a neighbourhood of the orbit (no
collision), so the flow, and hence `R`, is real-analytic on `I`. The compact `I` has a point `t*`
with `R(t*) = sup_I R`. If `t*` is an endpoint, done. If `t*` is interior, it is a local maximum, so
`R'(t*) = 0` (Fermat, `R` differentiable). If `R''(t*) > 0`, Taylor's formula makes `t*` a strict
local minimum, contradicting local maximum; so `R''(t*) <= 0`. If `R` is constant on a subinterval
through `t*`, then `R' = R'' = 0` there, so `R''(t*) <= 0` again. In every case `t*` is a turn. `[]`

**The trip version.** A trip is a finite chain of such smooth pieces `I_1, ..., I_m`, separated by
switch times and by the section crossings `R = S1` (the launches and returns). On each piece, J5 gives
`sup_{I_l} R = max` of the two endpoint values and the interior turn values. The endpoint values are:
`R = S1` at a section crossing, and `R <= 2 P/e` at a switch time (section 3.2). Summing over the
pieces,

    sup over the trip of R <= max( S1, 2 P/e, sup over turns beyond S1 of R_n ).

So the turn bound `R_n <= P/e + B_max/u_*` (direction B) lifts to every time of the trip. This is
K3's join 4, made precise: the maximum is at a turn, or at an endpoint, and endpoint values are
`S1` or `<= 2 P/e`. The first pass quoted join 4 as an extra `sorry`; here it is proved, with the
pair-switch case (K3's kink caveat) closed by the tie argument.

### 4.2 J6: the trips cover the line

`t1-invariant-set-induction` Theorem A is a hand proof, not a program: with a set `K`, a map
`Phi: K -> K`, a floor `d` on each trip, a least trip time `tau0 > 0` and a margin `u >= u0 > 0` on
`K`, it gives the orbit for all `t >= 0`, NOHIT(d) for all `t`, and a uniform diameter bound. The
arithmetic of the covering (`T_n >= n tau0 -> infinity`) is `the_trips_cover_every_time` in this
program; the induction on real states is t1's sections 3-4. So J6 is a **join by reading**, named and
not re-proved, and it is the one step that turns the per-trip facts into an all-time statement.
The no-Zeno hypothesis `tau0 > 0` is the t1 defect D2; without it the trips can cover only a bounded
interval (t1's Zeno example), so a least trip time is part of what S or R must deliver.

## 5. The mismatched-normalisation discharge

R reads the margin at a turn (its RETURN branch lands on a turn) and M bounds it; both read the
**same** `u = E_pair - E`, the **same** section `S1 = 8 P/e`, the **same** constants `B_min`, `B_max`,
`P`, `e`, `c`. `the_one_margin_and_the_one_section_are_shared_by_R_and_M` is the machine-checked
discharge: from `u >= u_*`, `u <= B_k/(R - r)`, `r <= P/e` it derives the one chain
`R <= P/e + B_max/u_* = S1/8 + B_max/u_*`, using only these shared numbers. Nothing in it is a second
margin or a second section. The two constant systems (`104/441` and `275/686`) are reconciled by
`c <= c2`. The S1 leaves' launch margin `J` is a sufficient certificate for the floor `d` and does not
entry into R or M (section 9 of the program, J-peri, J8); so the S normalisation does not leak into R
and M. This is the whole of the task's "discharge the mismatched-normalisation objection".

## 6. The precise obstruction: this is an equivalence, not a reduction

At a far turn, `u` and `B_k/R` are pinned together (J3, J7). Reading the pinch both ways:

    BR => MG.   R_n <= Sigma  =>  u_n >= c B_k/R_n >= c B_min/Sigma =: u_* > 0.
    MG => BR.   u_* <= u_n <= B_k/(R_n - r_n),  r_n <= P/e  =>  R_n <= P/e + B_max/u_*.

Both directions are machine-checked (`direction_A_gives_the_one_margin`,
`direction_B_gives_the_radius_bound`, `the_two_directions_are_one_statement`). So M and a uniform
turn-radius bound are **one statement**: M is not cheaper than boundedness. Worse, the round trip
bound -> margin -> bound is **strictly expansive**: substituting gives the fixed-point equation
`D = P/e + (B_max/(c B_min)) D`, whose slope is `B_max/(c B_min) >= 1/c = 441/104 > 1`, with
`P/e > 0`. So the map has **no positive solution** (`the_round_trip_is_expansive`): A and B are an
equivalence of statements, but not inverse maps of constants. The bound cannot be read off the margin;
it must come from outside the sandwich -- M0's case (easy), M1/M2's hard core (c1/c2), or H's diameter
bound. Consequence:

> The composition A & S & R & M => B is **not a reduction** of B to anything easier. In the
> infinite-turn case M IS the boundedness, so the four children are as hard as B. This leaf cannot be
> **closed** by reworking its own steps; the only remaining content is the four node obligations.

This is the requested "precise obstruction": it locates exactly why no amount of assembly in this
leaf can close the node, and it tells the parent that the open work is the four children, not the
composition.

## 7. The exact outside-H M1 interface

M's M1 half is the same-pair clause: it must supply `RETURN` (the turn sequence `R_n` is defined), the
identity of the nearest pair at the next launch (`ID`), **and** `BR` in the infinite-turn case. By
section 6 the last is the magnitude, i.e. the c1/c2 hard core, and is **open** outside the polar band.
Inside the polar band H is one route: if H holds it gives ONE number `D_max` with `diameter <= D_max`
on every safe prefix; feeding `D_max` into direction A gives `u_* = 104 B_min/(441 D_max)`, and
through the equivalence that is `BR`. That is the exact interface: H is a route to `BR`, not a separate
use, and **no other step of this composition uses H**. H is left to the H fleet.

## 8. The five named sorries, and the machine-checked steps

`--sorries` lists exactly these five (each waiting for `the_assembly_A_S_R_M_give_B`):

* `A_the_decidable_start` -- A: `chi_K(x0)` true, `D_0` finite. **Open** (T3: no single admission
  predicate; the family tests diverge).
* `S_the_all_time_floor` -- S = S1 & S2, one `d`, one `S1`. **Open**: the S1 true-flow clock and the
  grazing band; the S2 compact-tail spin floor / `NB(d, S1)`.
* `R_no_last_outward_leg` -- R: return or a radius bound in hand. **Open**: `R.TRIP` (later crossings)
  and the equal-mass space case.
* `M_one_margin_for_every_trip` -- M = M0 & M1 & M2, equivalent to `BR`. **Open**: M0 and M1 outside
  the polar band (c1/c2). H is one route, owned elsewhere.
* `what_the_assembly_leaves_open` -- the honest status.

The machine-checked, non-`sorry` theorems (13 assumptions are the `given` hypotheses of the
arithmetic, i.e. the joins J2-J4, J7-J8): `the_sandwich_constants_are_one_positive_pair`,
`the_section_is_one_number`, `direction_A_gives_the_one_margin`, `direction_B_gives_the_radius_bound`,
`the_one_margin_and_the_one_section_are_shared_by_R_and_M`, `the_two_directions_are_one_statement`,
`the_radius_bound_gives_the_diameter_bound`, `the_bounded_tail_has_the_one_diameter_bound`,
`the_switch_time_is_at_the_off_excursion_bound`, `the_four_regimes_fit_in_one_number`,
`the_trips_cover_every_time`, `the_launch_margin_enters_only_through_the_floor`,
`the_round_trip_is_expansive`. All are exact-fraction arithmetic.

## 9. What is shown, and what is not

* **Shown (machine-checked, exact fractions, no float):** the two constant systems are one positive
  pair; `S1` is one positive number; directions A and B; the two directions are one statement on the
  one margin; the radius-to-diameter step; the bounded-tail bound; the switch-time bound (closing K3's
  kink caveat); the four-regime combination into one number; the trip-time bookkeeping; J-peri; the
  strict expansion of the round trip.
* **Shown (hand):** J5 (the trip maximum is at a turn, section 4.1), with the pair-switch case.
* **Named inputs (open):** A, S, R, M (the four node obligations), and J6 (t1 Theorem A) and the
  continuation step of EXIST.
* **Not shown:** any of the four node obligations; that any rational start is in `K`; the H theorem;
  any rational start's fate. **No node is closed and `D` is still open.**

## 10. Checks run

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-x-integration-assemble-b.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-assemble-b.chem.py
uv run ruff check three_bodies/leaves/b4-x-integration-assemble-b.chem.py
uv run ruff format --check three_bodies/leaves/b4-x-integration-assemble-b.chem.py
```

Exact results:

* `uv run chemlean`: `not finished (19 theorems; resting 6 on sorry, 13 on assumptions)`. Every
  theorem is `True`; `not finished` is the expected report while `sorry` steps remain.
* `--sorries` lists exactly the five steps of section 8.
* `ruff check`: `All checks passed!`; `ruff format --check`: `1 file already formatted`.

No float literal appears in the program and no float run is used as proof. Full `pytest` and
`--sorries` on `general_theorem.chem.py` belong to the final judge: no file there was changed. This
leaf writes only its own two files; it edits no other leaf, does not touch chemlean, and adds no proof
rule.
