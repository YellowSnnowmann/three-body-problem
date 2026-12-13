# b4-f-foundations-leaver-pair-return-joins

Residual ids **f-foundations-r15** and **f-foundations-r16** of the f-foundations inventory
([`B-NONH-AUDIT.md`](B-NONH-AUDIT.md) section 1). They are the joins under two theorems of the
general theorem:

* **r15**, under `general_theorem.above_zero_energy_someone_leaves`: the joins at the top of
  [`fact_someone_leaves.chem.py`](../../fact_someone_leaves.chem.py) (lines 37-47): the unknowns,
  the vector facts, the choices and limits, case (F) reduces to `all_part`, and that the code of
  the three tests computes the named formulas.
* **r16**, under `general_theorem.a_later_hit_is_decided_too`: the joins at the top of
  [`fact_the_pair_returns.chem.py`](../../fact_the_pair_returns.chem.py) (lines 53-64): the same
  unknowns, that `never_this_near` computes the test `2 q' d^2 + 2 g d < p^2`, that h and c are
  the pair's energy and spin with the push bound, the three cases B/N/F, and that the run's errors
  are below `d / 2000`.

Program: [`b4-f-foundations-leaver-pair-return-joins.chem.py`](b4-f-foundations-leaver-pair-return-joins.chem.py).
`uv run chemlean` prints `ok (21 theorems; resting 16 on assumptions)`; `--sorries` lists no
`sorry`.

**Status: proved-conditional, and it does not close the parent.** This leaf turns the **vector
facts of r15** and the **h/c push bound of r16** into checked statements (parts 3 and 4 below), and
it gives the **hand proof of the code join** (part 2): every test's expressions are the named
formulas, its branches are the named conjunction or existential, and each bound decision is sound
because `Quantity`'s intervals enclose the true values. `strict_closed = false`: the naming, the
physics identification, and the limit joins are readings; the code join is a hand proof and not
machine-checked; and an independent recheck has not been run. No node is closed.

## 1. What the earlier attempt did, and what it left

The earlier `b4-f-foundations-leaver-pair-return-joins` attacked only the join *"the code of the
tests computes the formulas that are named for them"*, by **restating** the code's formulas as
definitions and checking the algebra between those definitions. That is not a reduction of the
join, for two reasons read off its own program (the earlier file is not in this worktree's history;
this description is taken from the earlier attempt's own record and has not been re-checked, and it
does not affect this leaf's status):

* Its theorems define the very expressions they compare. `_all_part_lost`, `_loose_lost`,
  `_sooner_spare`, `_kc4`, `_kh4` are `def`s written to equal the code's formulas, so
  `show(fading - w == w - lost)`, `show(fading * A**2 == kc)` and the rest are true of the
  definitions, not of the code. Nothing in them mentions `all_part`, `leaves_a_loose_pair` or
  `never_this_near`.
* Two of its theorems are the same theorem. `the_leaves_sooner_test_is_the_energy_condition` and
  `a_yes_of_leaves_sooner_is_the_energy_that_the_last_theorem_is_given` have identical `given`
  blocks and identical `show`, so the file's "20 theorems" is 19 distinct statements.

Genuinely useful there, and kept in view: the spin identity `|x x x'|^2 = |x|^2 |x'|^2 - (x.x')^2`
and the worst-ends-to-true-test step. What the earlier attempt never touched: the **vector rate
facts** (r15's `vector facts` and case (F)'s `r'' >= -K/t^2`), the **h/c push bound** (r16's
"h and c here are those of the pair, with the push"), and the **control flow of the code**. Those
are parts 3, 4 and 2 here, and they are not the earlier reduction.

## 2. The code join: by hand, and the hand proof

### 2.1 Why it is not a chemlean statement

The theorems of `fact_someone_leaves` and `fact_the_pair_returns` quantify over symbolic numbers:
`unknown(...)`, whose type is `chemlean.prover.Unknown`. `Unknown` has ring arithmetic and order —
`x > 0` returns a `Claim`, checked over every case — but it has **no** `.least`, `.most`, `.value`,
`.error` accessor. The tests and their input check read exactly those:

* `three_body_fates.body` reads `size.error` of the mass, place and velocity (its `if size.error:`
  guard), and `.least` / `.most` throughout its tests;
* `for_ever_parting.all_part` branches on `growing.least > 0` and `(slow[k] - lost).least > 0`;
* `for_ever_parting.leaves_a_loose_pair` and `never_this_near` branch on `.least` / `.most`;
* `tree_escapes_sooner.every_hold` branches on `near.most < reach.least` and `spare.least > 0`.

So a symbolic body cannot be built (`body` raises `AttributeError` on `size.error`), and the tests
cannot be evaluated on one. The left side of "code yes" is therefore not a formula in the
unknowns, and no `show` over those unknowns can state the join. This is why the join is made by
hand. It is **not** an obstruction that needs a new chemlean rule: the project allows a hand proof,
and the two ingredients it needs are a finite control-flow check (2.2) and the library's own
interval arithmetic (2.3).

**Evidence (machine).** `the_tests_do_not_take_a_symbolic_body` (rests on nothing but its own
numbers) builds a symbolic body with `_fates.body(unknown(...), ...)`, catches the `AttributeError`,
and reports that `Unknown` has no `error`/`least`/`most` while a `Quantity` has `least`/`most`.
This is evidence for 2.1; the proof of 2.1 is the type statement above.

### 2.2 The control flow computes the named formulas

The run's bodies are built by `three_body_fates.body`, which refuses a body unless every size is
exact (`if size.error`). So on every input the tests receive, each `Quantity` is an exact number
carried with its error interval, and `.least` / `.most` enclose its true value. Write `r`, `s`, `R`,
`R'` for the true pair distance, its rate, the leaver distance, and its rate.

**`all_part`** (`for_ever_parting`). Named, with `w = s/2`, for each of the three pairs:

    s/2 > G (m1 + m2) / (w r) + G m3 / (w' r') + G m3 / (w'' r'').

Code: `size = |x_ij| = r`; `growing = (x_ij . v_ij) / size = r' = s`; `slow = growing/2 = w`.
It returns `None` unless `growing.least > 0` (s > 0) for every pair, then computes
`share_k = 1/(w_k r_k)` and `lost_k = G[(m_i+m_j) share_k + m3 (share_n + share_m)]`, and returns
`None` unless `(slow_k - lost_k).least > 0`. That last is `w_k > G[(m_i+m_j)/(w_k r_k) +
m3(1/(w_n r_n) + 1/(w_m r_m))]`, which is exactly the named inequality. The return value is the
tuple of the three `w`. Thus the branches are the conjunction over the three pairs of (s > 0 and
the named inequality).

**`every_hold` / `leaves_sooner`** (`tree_escapes_sooner`). Named: for a length `A` with
`r < A < R`, `w^2 = R'^2 - 2 G M / (R - A)`, `n = m3 (m1 + m2) / M`, and `K = n w^2 / 2 - E`; yes
if `w^2 > 0` and `K > G m1 m2 / A`; the answer is `w`. Code: `near = r`, `far = R`,
`leaving = (R . R')/R = R'`; `kept = leaving^2 - 2 G M/(far - reach) = w^2`;
`spare = share * kept/2 - total = n w^2/2 - E = K` (with `share = third*inner/every = n` and
`total = E`). It skips a reach unless `near < reach < far`, `kept.least > 0`, `spare.least > 0` and
`G m1 m2/spare < reach`; it then yields `(reach, sqrt(kept)) = (A, w)`. `leaves_sooner` returns the
first yield, `every_hold` yields each in turn. Thus a yes is exactly (r < A < R, w^2 > 0,
K > G m1 m2 / A), existentially over the tried lengths.

**`leaves_a_loose_pair`** (`for_ever_parting`). Named: `w` a share of `R'`,
`B = max(E - n w^2/2, 0)`, `m = m1 m2 / (m1 + m2)`, `u^2 = 2 (B + G m1 m2/A)/m`; yes if `r < R`,
`w > 0`, `u < w`, and `R'^2 > w^2 + 2 w/(w - u) G M/(R - A)`. Code: `_seen` gives `near = r`,
`far = R`, `leaving = R'`; the guards are `near < far` and `leaving > 0`;
`slow = leaving (1 - light/(light+share)/2^k) = w`, a share of `R'`;
`spare = total - share slow^2/2 = E - n w^2/2`; `held = G m1 m2/A`;
`spread` is `sqrt(2 (held + spare)/m)` when `spare` is positive and `sqrt(2 (held + max(spare,0))/m)`
otherwise, i.e. `u` computed in bounds; `lost = 2 slow/(slow - spread) G M/(R - A)`, also in
bounds. It skips a `(reach, k)` unless `spread.most < slow.least` and
`(leaving^2 - slow^2 - lost).least > 0`, and returns the first passing `slow`. Since `spread` and
`lost` are intervals enclosing the true `u` and the true `2w/(w-u) G M/(R-A)`, the first guard gives
`u < w`, and the second gives `R'^2 > w^2 + 2w/(w-u) G M/(R-A)` at the true values. Thus a yes is
exactly (r < R, w > 0, u < w, and the named `R'` inequality), existentially over the tried reaches
and shares.

**`never_this_near`** (`for_ever_parting`), the r16 test. Named, with `L = R - A`,
`g = G (m1 + m2)`, `c` the pair spin and `h` its energy per unit mass:
`p = c - G m3 A^2 / (w L^2)`, `q = h + G m3 sqrt(2 g A) / (w L^2)`; needs `r > d`, `L > d`,
`p > 0`, `q < 0`, and `2 q d^2 + 2 g d < p^2`. Code: `near = r`, `pull = g`;
`level = |x'|^2/2 - pull/near = h`; `turn = |x|^2 |x'|^2 - (x.x')^2 = |x x x'|^2 = c^2`;
`spin = sqrt(turn) = c`. It returns `None` unless `near.least > size.value` (r > d, with
`size.value = d` exact), `turn.least > 0` (c > 0), and `level.most < 0` (h < 0). For each
`(reach, slow)` from `every_hold` it sets `room = far - reach = L`, `fading = G m3/(w L^2)`,
`least = spin - fading*reach^2 = p`, `most = level + fading sqrt(2 pull reach) = q`, skips unless
`room.least > size.value` (L > d), `least.least > 0` (p > 0), `most.most < 0` (q < 0), and returns
`reach` when `(2 most size^2 + 2 pull size - least^2).most < 0`, which is
`2 q d^2 + 2 g d < p^2`. Thus a yes is exactly the named test, existentially over the reaches.

### 2.3 The bound decisions are sound: the library's interval arithmetic

For every `Quantity` `x` the library keeps an interval with `x.least <= true(x) <= x.most`, and
its `+`, `-`, `*`, `/`, `sqrt` widen those intervals so that the enclosure is preserved. Hence
`x.least > 0` implies `true(x) > 0`, and `x.most < 0` implies `true(x) < 0`; and for the exact
input `d`, `near.least > size.value` implies `r > d`. A `None` from a test means only "not shown",
never "the predicate is false": the tests are deliberately conservative. That is exactly the
direction the parents use — a yes of the test is a yes of the predicate.

This enclosure property is chemlean's own, used by every numeric proof in the repository. It is
**trusted** here, not reproved, and it is not a new proof rule.

### 2.4 Consequence

The code joins (r15 item 5, r16 item 2) are **discharged by the hand proof of 2.2 together with
the library property of 2.3**. They are not readings and not open reductions. They are not
machine-checked, so an independent recheck of the tables in 2.2 against the code is still owed.

## 3. r15: the vector facts, now checked

`distances_that_outrun_gravity_grow_for_ever` takes, as its `throughout`, that for each pair
`a_k + own_k/r_k^2 + sum other_k/r_n^2 >= 0`, i.e. `r_k'' >= -(sum of the three pull magnitudes)`.
The earlier attempt called the vector facts a reading. They are now checked, in the coordinates:

* `the_distance_rate_is_the_projection`: `r' = x.v / r`, the rate of `r = |x|`, with `r'` computed
  by chemlean's `change` (chain rule), not stated.
* `the_distance_second_rate_is_the_along_rate`: `r'' = (|v|^2 - r'^2)/r + (x.a)/r`, with `r''` the
  `change` of `r'`.
* `the_across_speed_squared_never_below_zero`: `|v|^2 - r'^2 = |x x v|^2 / |x|^2 >= 0`, so
  `r'' >= (x.a)/r`.
* `the_lagrange_square_for_the_along_and_the_norm` (rests on nothing): `|x|^2|a|^2 - (x.a)^2 =
  |x x a|^2 >= 0`.
* `the_along_pull_is_at_least_minus_the_norm`: `(x.a)/r >= -|a|`.
* `a_dot_is_at_most_the_product_of_norms`: `p.q <= |p||q|`, from the Lagrange square.
* `the_norm_of_the_three_pulls_is_at_most_their_sum`: `|pull+pull+pull| <= q_own+q_other+q_third`.
* `the_second_rate_is_at_least_minus_the_sum_of_the_pulls`: the `throughout` itself,
  `r'' >= -(q_own+q_other+q_third)`.

What stays a reading here: that the pair's acceleration **is** the sum of the three pulls with
magnitudes `own/r^2`, `other/rn^2`, `other/rm^2` (the physics of gravity) — that is the `given` of
the last theorem, and it is the fact file's own `throughout`, not reproved. So r15's "vector facts"
join is reduced to one physical identification and a checked algebra chain.

## 4. r16: the h/c push bound, now checked

`fact_the_pair_returns` says "h and c here are those of the pair, with the push of
`for_ever_parting`: `|f| <= 2 G m3 A / L^3`", and its `the_spin_and_energy_settle_both_ways` uses
that `c` and `h` change by at most `K/L^2`. The |f| bound is
`for_ever_parting.the_leaver_pulls_the_two_of_the_pair_almost_alike` (checked there). The h/c rates
are now checked:

* `the_pair_energy_rate_is_the_push_alone`: with `h = |v|^2/2 - g/r` and `a = f - g x/r^3`,
  `h' = v.f` — the pair's own pull changes nothing.
* `the_pair_spin_rate_is_the_push_alone`: `c' = (x x v).(x x f)/c`, since `x x (g x/r^3) = 0`.
* `the_push_moves_the_energy_by_at_most_this`: `|h'| <= |v||f|`.
* `the_cross_norm_is_lagrange` (rests on nothing): `|x x f|^2 = |x|^2|f|^2 - (x.f)^2`.
* `the_cross_dot_is_cauchy` (rests on nothing): `((x x v).(x x f))^2 <= |x x v|^2 |x x f|^2`.
* `the_cross_dot_is_at_most_the_product_of_norms` and `the_cross_norm_is_at_most_the_product`:
  the two halves of `|x x f| <= |x||f|`.
* `the_push_moves_the_spin_by_at_most_this`: `|c'| <= |x||f|`.
* `the_square_of_r_r_is_the_parabola`: `(r r')^2 = (x.v)^2 = 2 h r^2 + 2 g r - c^2`, the parabola
  that `a_pair_with_this_much_spin_is_never_d_apart` uses.

Also checked:

* `the_three_cases_of_the_moment_cover_every_one` (rests on nothing): B, N, F of the moment are a
  partition of the parent's **case analysis** (B = `P_t(d) < -Delta_t`; else
  N = `P_t(d1) < 7 mu/8`; else F = `P_t(d1) >= 7 mu/8`), exactly one taken, over all four truth
  values. This is not the control flow of `never_this_near`, which is one test, not three branches.
* `the_combined_error_below_d_over_2000_gives_the_clearance`: this is the parent's full chain
  `fact_the_pair_returns.a_step_that_is_passed_never_came_within_1003_thousandths`, with its
  `root <= held` step: `255/256 root >= d` and `root <= |p|` give `|p| >= 256 d/255`, and
  `r >= |p| - u` with `u <= d/2000` gives `r > 1003 d/1000`. The bits that give `u <= d/2000` are
  `settled_by_proof.enough_bits_keep_every_error_below_any_margin`, read.

What stays a reading here: that `h` and `c` (the code's `level` and `spin`) **are** the pair's
energy and spin — the code builds them as `|x'|^2/2 - g/r` and `sqrt(|x|^2|x'|^2 - (x.x')^2)`, and
that this is the pair's energy and spin is the same identification `for_ever_parting` makes in
`the_square_of_r_r_is_what_is_said`.

## 5. Every join, and how it is made

| Join | Where | How |
| --- | --- | --- |
| Code computes the named formula | r15 item 5, r16 item 2 | **hand proof**, part 2 (control flow + the library's interval arithmetic) |
| r15 vector facts: r', r'', r'' >= -(pulls) | r15 item 2, item 4 | **checked**, part 3 |
| r16 h/c push bound: h', c', their sizes, the parabola | r16 item 3 | **checked**, part 4 |
| r16 three cases cover the case analysis | r16 item 4 | **checked**, part 4 |
| r16 combined error < d/2000 gives clearance | r16 item 4 | **checked**, part 4 (the bits are read) |
| acceleration is the sum of the three pulls | r15 item 2 | read; the physics, and the `given`/`throughout` of `the_second_rate_...` |
| unknowns are the three bodies' numbers | r15 item 1, r16 item 1 | read; a naming convention of the model |
| the choices and limits of `fact_steady_pairs`/`fact_steady_speeds` | r15 item 3 | read; analytic, and listed as joins in those files; not reproved here |
| case (F) reduces to `all_part` | r15 item 4 | read: the step inside the parent (`three_far_for_ever_give_all_part` + `three_that_part_are_found_some_day`); its `all_part` semantics is the hand-proved code join |
| `u <= d/2000` comes from enough bits | r16 item 4 | read: `settled_by_proof.enough_bits_keep_every_error_below_any_margin`, not run here |
| h, c are the pair's energy and spin | r16 item 3 | read; matches `the_square_of_r_r_is_what_is_said` |

`the_non_code_joins_of_r15_and_r16_are_checked` is the single statement of every checked step
(parts 3 and 4). The code join is the hand proof of part 2, not in that theorem.

## 6. Sources, and whether they were read

| Source | Status |
| --- | --- |
| [`fact_someone_leaves.chem.py`](../../fact_someone_leaves.chem.py) | **read**: the head and its join list, and `a_test_says_yes_some_day`, `three_far_for_ever_give_all_part`. |
| [`fact_the_pair_returns.chem.py`](../../fact_the_pair_returns.chem.py) | **read**: the head and its join list, and `a_step_that_is_passed_never_came_within_1003_thousandths`, `a_late_moment_that_is_not_a_yes_has_a_hit_to_come`, `the_test_says_yes_when_the_value_at_d_is_low_enough`, `the_pair_that_stays_is_decided_in_the_end`. |
| [`for_ever_parting.chem.py`](../../for_ever_parting.chem.py) | **read**: `all_part`, `_seen`, `leaves_a_loose_pair`, `_above`, `never_this_near`, and the head. |
| [`tree_escapes_sooner.chem.py`](../../tree_escapes_sooner.chem.py) | **read**: `leaves_sooner`, `every_hold`, `_pair_and_leaver`. |
| [`three_body_fates.chem.py`](../../three_body_fates.chem.py) | **read**: `body`, `energy`, `_length`, `_pair_and_leaver`. The program calls `body`. |
| [`settled_by_proof.chem.py`](../../settled_by_proof.chem.py) | **read**: `enough_bits_keep_every_error_below_any_margin` and its neighbourhood. Read, not run. |
| [`general_theorem.chem.py`](../../general_theorem.chem.py) | **read**: the two parents. |
| [`b4-f-foundations-three-kinds-and-search-joins.md`](b4-f-foundations-three-kinds-and-search-joins.md) | **read**: the sibling leaf; its partition technique is reused in part 4. |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md`, `B-NONH-AUDIT.md` | **read**. |
| `CORE-c1..c5` | **not used**. No hard core bears on r15 or r16. |

No paper is named or used, and nothing rests on a paper. No float run is used: every number in the
program is an exact fraction (the probes are `exact(...)` fractions). No H dependency. No Lean; no
change to chemlean or to any existing leaf.

## 7. Runs

```sh
uv run chemlean three_bodies/leaves/b4-f-foundations-leaver-pair-return-joins.chem.py
# ok (21 theorems; resting 16 on assumptions)
uv run chemlean --sorries three_bodies/leaves/b4-f-foundations-leaver-pair-return-joins.chem.py
# ok (21 theorems; resting 16 on assumptions)   -- no sorry listed   (~67 s)
uv run chemlean --evidence three_bodies/leaves/b4-f-foundations-leaver-pair-return-joins.chem.py
# the 16 "on assumptions" are the given hypotheses; these five rest on nothing:
#   the_tests_do_not_take_a_symbolic_body
#   the_lagrange_square_for_the_along_and_the_norm
#   the_cross_norm_is_lagrange
#   the_cross_dot_is_cauchy
#   the_three_cases_of_the_moment_cover_every_one
uv run ruff check three_bodies/leaves/b4-f-foundations-leaver-pair-return-joins.chem.py
# All checks passed!
uv run ruff format --check three_bodies/leaves/b4-f-foundations-leaver-pair-return-joins.chem.py
# 1 file already formatted
```

Full checks (repo ruff, pytest, `--sorries` on `general_theorem.chem.py`) belong to the final
judge and were not run here.

## 8. Verdict

* **r15.** The vector facts and the `r'' >= -(pulls)` fact are **checked** (part 3). The unknowns,
  the limit joins, and case (F)'s reduction stay read/analytic. The code join is **hand-proved**
  (part 2).
* **r16.** The h/c push bound, the parabola, the case partition and the clearance are **checked**
  (part 4). The naming and the enough-bits joins stay read. The code join is **hand-proved**
  (part 2).
* Not strict-closed: the code join is a hand proof and not machine-checked, the naming/physics/limit
  joins are readings, and an independent recheck is still owed. `strict_closed = false`. This leaf
  makes the vector and h/c joins checked statements, hand-proves the code join with its two defect
  fixes (the case-partition docstring and the parent's `root <= held` clearance chain), and does not
  pretend to close the parent.
