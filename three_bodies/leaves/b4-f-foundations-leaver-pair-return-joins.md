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

**Status: proved-conditional, and it does not close the parent.** This leaf does what the earlier
attempt at this file did not: it turns the **vector facts of r15** and the **h/c push bound of
r16** into checked statements (parts 3 and 4 below), and it states the **code join** — the one join
of r15/r16 that is not algebra — as a **precise obstruction** with machine evidence (part 2).
`strict_closed = false`: the code join and the limit/naming joins of r15 stay open, and no node is
closed.

## 1. What the earlier attempt did, and what it left

The earlier `b4-f-foundations-leaver-pair-return-joins` attacked only the join *"the code of the
tests computes the formulas that are named for them"*, by **restating** the code's formulas as
definitions and checking the algebra between those definitions. That is not a reduction of the
join, for two reasons read off its own program:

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
facts** (r15's `vector facts` and case (F)'s `r'' >= -K/t^2`), and the **h/c push bound** (r16's
"h and c here are those of the pair, with the push"). Those are parts 3 and 4 here, and they are
not the earlier reduction.

## 2. The code join is a precise obstruction, not a reading

**Claim (obstruction).** "The code of the tests says yes on a body `b`" is not a
chemlean-expressible statement about the theorems' unknowns.

**Why, exactly.** The theorems of `fact_someone_leaves` and `fact_the_pair_returns` quantify over
symbolic numbers: `unknown(...)`, whose type is `chemlean.prover.Unknown`. `Unknown` has ring
arithmetic and order — `x > 0` returns a `Claim`, checked over every case — but it has **no**
`.least`, `.most`, `.value`, `.error` accessor. The tests and their input check read exactly those:

* `three_body_fates.body` reads `size.error` of the mass, place and velocity (its `if size.error:`
  guard), and `.least` / `.most` throughout its tests;
* `for_ever_parting.all_part` branches on `growing.least > 0` and `(slow[k] - lost).least > 0`;
* `for_ever_parting.leaves_a_loose_pair` and `never_this_near` branch on `.least` / `.most`;
* `tree_escapes_sooner.every_hold` branches on `near.most < reach.least` and `spare.least > 0`.

So a symbolic body cannot be built (`body` raises `AttributeError` on `size.error`), and the tests
cannot be evaluated on one. The left side of "code yes ⟺ predicate" is therefore not a formula in
the unknowns, so no `show` over those unknowns can state it. The join is a **software-verification**
obligation with two parts, neither of them mathematics:

1. the **control flow** of each test computes the named predicate on exact values; and
2. the **interval arithmetic** (`Quantity`/`Ball`'s `.least`/`.most`) is sound, so a yes on bounds
   is a yes on the true values (the tests are deliberately conservative).

Chemlean, as specified, can host none of this: its symbolic number is a polynomial-with-denominators
over named unknowns, and its concrete number is a rounded ball; there is no bridge that lets a
concrete decision procedure be a term in a symbolic claim. This is sharper than "the transcription
is a reading": it names *what kind of object* is missing (a symbolic mirror of a bound-decision
procedure) and *why the two kinds do not meet*.

**Evidence (machine).** `the_tests_do_not_take_a_symbolic_body` (rests on nothing but its own
numbers) builds a symbolic body with `_fates.body(unknown(...), ...)`, catches the `AttributeError`,
and reports that `Unknown` has no `error`/`least`/`most` while a `Quantity` has `least`/`most`. This
is evidence, not a proof of the obstruction; the proof is the type statement above.

**Consequence for r15 and r16.** The code joins (r15 item 5, r16 item 2) stay **open** as named
obstructions. They are not dischargeable by any chemlean program without a symbolic
bound-decision type, which would be a new proof rule and belongs in a chemlean PR, not here.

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

* `the_three_cases_of_the_moment_cover_every_one` (rests on nothing): the three cases B, N, F of
  the moment (B = `P_t(d) < -Delta_t`; else N = `P_t(d1) < 7 mu/8`; else F = `P_t(d1) >= 7 mu/8`)
  are the three branches of the decision, exactly one taken, over all four truth values.
* `the_combined_error_below_d_over_2000_gives_the_clearance`: a step with held length
  `|p| >= 256 d/255`, true `r >= |p| - u`, and `u <= d/2000`, has `r > 1003 d/1000`. The bits that
  give `u <= d/2000` are `settled_by_proof.enough_bits_keep_every_error_below_any_margin`, read.

What stays a reading here: that `h` and `c` (the code's `level` and `spin`) **are** the pair's
energy and spin — the code builds them as `|x'|^2/2 - g/r` and `sqrt(|x|^2|x'|^2 - (x.x')^2)`, and
that this is the pair's energy and spin is the same identification `for_ever_parting` makes in
`the_square_of_r_r_is_what_is_said`.

## 5. Every join, and how it is made

| Join | Where | How |
| --- | --- | --- |
| Code computes the named formula | r15 item 5, r16 item 2 | **obstruction**, part 2; not a reading and not a proof — a missing symbolic decision type |
| r15 vector facts: r', r'', r'' >= -(pulls) | r15 item 2, item 4 | **checked**, part 3 |
| r16 h/c push bound: h', c', their sizes, the parabola | r16 item 3 | **checked**, part 4 |
| r16 three cases cover | r16 item 4 | **checked**, part 4 |
| r16 combined error < d/2000 gives clearance | r16 item 4 | **checked**, part 4 (the bits are read) |
| acceleration is the sum of the three pulls | r15 item 2 | read; the `given` of `the_second_rate_...` |
| unknowns are the three bodies' numbers | r15 item 1, r16 item 1 | read; a naming convention |
| the choices and limits of `fact_steady_pairs`/`fact_steady_speeds` | r15 item 3 | analytic, cited there; not reproved |
| case (F) reduces to `all_part` | r15 item 4 | read: `three_far_for_ever_give_all_part` + `three_that_part_are_found_some_day`; the `all_part` semantics it uses is the obstruction |
| `u <= d/2000` comes from enough bits | r16 item 4 | read: `settled_by_proof.enough_bits_keep_every_error_below_any_margin` |
| h, c are the pair's energy and spin | r16 item 3 | read; matches `the_square_of_r_r_is_what_is_said` |

`the_non_code_joins_of_r15_and_r16_are_checked` is the single statement of every checked step.

## 6. Sources, and whether they were read

| Source | Status |
| --- | --- |
| [`fact_someone_leaves.chem.py`](../../fact_someone_leaves.chem.py) | **read in full** this session (r15's parent and its join list). |
| [`fact_the_pair_returns.chem.py`](../../fact_the_pair_returns.chem.py) | **read in full** this session (r16's parent and its join list). |
| [`for_ever_parting.chem.py`](../../for_ever_parting.chem.py) | **read**: `all_part`, `leaves_a_loose_pair`, `never_this_near`, `the_leaver_pulls_the_two_of_the_pair_almost_alike`, `the_square_of_r_r_is_what_is_said`, `distances_that_outrun_gravity_grow_for_ever`. |
| [`tree_escapes_sooner.chem.py`](../../tree_escapes_sooner.chem.py) | **read**: `leaves_sooner`, `every_hold`, `the_sooner_tests_last`. |
| [`three_body_fates.chem.py`](../../three_body_fates.chem.py) | **read**: `body`, `energy`, `least_speed`, `_length`. The program calls `body`. |
| [`settled_by_proof.chem.py`](../../settled_by_proof.chem.py) | **read**: `enough_bits_keep_every_error_below_any_margin`. Read, not run. |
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
# ok (21 theorems; resting 16 on assumptions)   -- no sorry listed   (~65 s)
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
  the limit joins, and case (F)'s reduction stay read/analytic. The code join is an **obstruction**.
* **r16.** The h/c push bound, the parabola, the three cases and the clearance are **checked**
  (part 4). The naming and the enough-bits joins stay read. The code join is an **obstruction**.
* Not closed: the code joins (r15 item 5, r16 item 2) and the r15 limit/naming joins.
  `strict_closed = false`. This leaf makes the vector and h/c joins a checked statement and pins
  the code join as a precise, evidenced obstruction; it does not pretend to close the parent.
