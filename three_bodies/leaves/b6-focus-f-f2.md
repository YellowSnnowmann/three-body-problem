# b6-focus-f-f2: a finite HIT or positive-speed-escape witness

Child **f2** of node **F** of [LEAF_B.md](../../LEAF_B.md). This is the canonical leaf, built from
the three independent attempts (`b6-focus-f-f2-a1`, `-a2`, `-a3`). Program:
[b6-focus-f-f2.chem.py](b6-focus-f-f2.chem.py), 36 theorems, `--sorries` prints no `to show:`.

**Status: `reduced`, `strict_closed = false`.** The mathematical content of F2 is proved, up to
named repository theorems, and every piece of it that is algebra or finite logic is machine-checked
in the canonical program. What remains are the **twelve code/read joins** of the residual: they are
statements about which Python object is passed and whether a Python body computes a stated formula.
Chemlean has no rule of proof for Python execution, so those joins cannot be closed inside this
leaf. That is the exact blocker (section 7), not a missing dynamical step. No claim is weakened.

## 0. The child, the readings, and the verdict

An **exact start** has rational masses above 0, rational places and velocities, no two places equal,
and one to three directions (the code refuses four or more, `any_start._read`). The hit size `d > 0`
is exact. The method is `any_start.what_happens_to(rows, d)` with no time, so no horizon and the
default `first=False`.

LEAF_B states F2 as: *under a hit or a positive-speed escape **from a bound pair**, the
corresponding search ends*, and adds *preserve the repository's hit reporting convention*. Three
readings must be separated.

- **Branch reading (the exact child).** If the motion hits or has a positive-speed escape from a
  bound pair, the search returns a finite witness of that event. This is the parent's own wording
  and the statement proved below.
- **Universal reading (false).** "For every exact start the method returns such a witness." The
  exact mirror start refutes it: `stay`, `final`, every gap above `1/10 m`, energy
  `-1/4 - sqrt 2 < 0` (checked in the program, `the_mirror_start_is_valid_and_has_negative_energy`;
  the start and answer are `any_start._mirror` and
  `any_start.a_mirror_is_answered_for_ever_if_the_bodies_are_small_enough`). It is not F2's claim;
  completeness belongs to F3, Q and D.
- **Exact-HIT reading (false).** "A returned `hit` certifies a gap at most `d`." The exact
  counterexample of section 2 refutes it: the report is within 1%, which the repository's answer
  table explicitly permits. The exact child must keep that convention, and it does.

Verdict: the branch reading is reduced to the twelve joins; `strict_closed = false`.

## 1. Judgement of the three attempts

| Attempt | Status claimed | What it proves, and what it misses |
| --- | --- | --- |
| a1 | `reduced` | Sound branch proof of Theorem H and E from named repository theorems; keeps the 1% report; refutes the universal reading with the mirror start. Its 12 joins are a different cut (S1-S4, C1-C2, A1-A3, L1, E1-E2) and include the dovetail schedule and witness count of T2, which F2 does not need. It misses the exact-HIT counterexample and the kind-3 `first` exception. |
| a2 | `stuck` | Sharpest single result: the exact counterexample to the exact-HIT reading (section 2), and the correction that the unqualified escape reading fails on kind 3 without `first`. Its `stuck` label is too pessimistic: it finds no obstruction beyond the same model-to-code rule, and its corrected F2 is the same branch statement a1 and a3 reduce. |
| a3 | `reduced` | Most complete reduction: 30 theorems; the 12 joins mapped to the source leaf's J17-J19; the compactness hand proof of the no-miss property; the `E <= 0` bound-pair energy sign; the 3000-digit cap shown outside the served chain; the kind-3 scope. It is the base of this leaf. |

The canonical route is a3's reduction, with a2's exact counterexample and a1's mirror refutation
folded in. No attempt closes the child, and no attempt weakens it.

## 2. The exact-HIT reading is false

Take masses `1,1,1`; places `-1,0,1`; velocities `-1,0,1`; gravity `G = 1/1000`; size
`d = 100/101`. All data are exact and valid. Checked in the program:

- `E = T - U = 1 - 1/400 = 399/400 > 0`, so `_least_for_ever` returns `None` and the code reads the
  first pair test (`the_counterexample_has_positive_energy`).
- The gaps are `1, 2, 1`, all strictly above `d`
  (`every_gap_of_the_counterexample_at_time_zero_is_strictly_above_the_size`).
- The first test is `apart <= (near * 101/100)^2`. Here `1.01 d = 1` and the first pair's squared gap
  is `1`, so the test fires and reports pair `(0,1)`, time `0`, distance `1`
  (`the_initial_hit_test_fires_at_time_zero_on_the_counterexample`).
- `all_part` also returns positive slows `1/2, 1, 1/2`, with every `slow - lost > 0`
  (`the_all_part_test_says_yes_on_the_counterexample`), and
  `for_ever_parting.distances_that_outrun_gravity_grow_for_ever` then makes every distance grow, so
  there is no exact `HIT(d)` at any time. (That theorem's gravity facts are joined by reading in its
  own file; the time-0 refutation uses only the exact arithmetic above.)

So the method may report `hit` without an exact crossing of `d`. The report is still true under the
repository's convention ("within size, give or take 1%"), which the code attains exactly here.
F2 therefore says `hit` means a gap at most `d * 101/100`, never an exact `HIT(d)` certification.

## 3. The statement

**Theorem W.** Let `x` be an exact start, `d > 0` exact, and `M = what_happens_to(rows, d)` with no
time and `first=False`.

1. **HIT.** If some pair's gap is at most `d` at a finite time, then `M` terminates with
   `kind = "hit"`, a pair, a time `t`, and bounds on the pair's gap at `t` whose upper end is at
   most `(101/100) d`.
2. **ESC (bound pair).** If no pair comes within `d`, and one body leaves two bound bodies with a
   positive limit speed, then `M` terminates, either with `kind = "leaves"` and `final = True` or
   with a `hit`, and in the first case it names the leaver and a speed `w > 0` that it keeps: for
   every `B` there is a time after which its distance from both pair bodies is above `B`.
3. **Scope, not a hidden case.** If the remaining pair is loose (kind 3 at `E > 0`), the default
   call may not terminate; `what_happens_to(rows, d, first=True)` terminates with `leaves` (or
   `part`). The parent's words "from a bound pair" exclude this, and F2 does not silently cover it.

The proof of (1) is section 4, of (2) section 5, of (3) section 6. Each rests on repository theorems
with no open mathematical `sorry` on its route, plus the read joins of section 7. The two `sorry`s in
the executed `settled_by` are discharged in `fact_what_settled_by_rests_on`; the passage from that
discharge to the executed file is join E1 (section 7, B2).

## 4. HIT: the detector does not miss

**The step bound.** `settled_by._no_nearer_than` returns, for each pair, a lower bound `L` on the
true gap at **every moment** of a step (`settled_by.chem.py`, "How a distance is bounded during a
step"). It is `255/256` of the root of the step's least squared polynomial, exact for the step, and
it rests only on what `_one` checks
(`settled_by.the_true_distance_is_at_least_255_256_of_the_root_of_least`). If the true gap is
at most `d` somewhere in the step, then `L <= d`, so the step is not clear (checked:
`a_step_lower_bound_below_the_size_is_not_a_clear_step`).

**The endpoint report.** On a step that is not clear, `_advance` reads the endpoint enclosures; it
reports a hit when `reached.most <= d * 101/100`, and otherwise halves the step and retries
(`settled_by.chem.py`, `_advance`). The arithmetic is exact: `257/255 < 101/100` and
`255/256 > 100/101` (`the_tightening_beats_the_report_margin`); an
endpoint with polynomial `p <= (256/255) d` and error `<= p/256` reports, since
`p + error <= (257/255) d < (101/100) d` (`an_endpoint_at_the_tight_bound_is_reported`); and with
enough bits the endpoint error is `<= d/200`, where `256/255 + 1/200 < 101/100`
(`an_endpoint_with_a_narrow_bound_is_reported`, `a_narrow_endpoint_passes_the_width_test`).

**Finitely many tries.** The halving limit is `40 + bits//16`, which grows with the bits
(`the_halving_budget_grows_with_the_bits`); a `_Lost` restarts with `bits * 3 // 2`
(`the_restart_by_three_halves_never_shrinks`); and some bit count puts the error below any asked
margin (`more_bits_reach_any_accuracy`, from
`settled_by_proof.enough_bits_keep_every_error_below_any_margin`). The guessed step shrinks by
`256 bits` in log length (`_guess`), so the required halving depth does not grow with the bits while
the allowance does.

**Reachability, shown by hand.** Let `t*` be the first time the pair's gap reaches `d`. Before it the
motion is smooth and the gap is positive. The gap is continuous, so for every `eps > 0` some time
`s` with `|s - t*| < eps` has gap at most `d + eps`; a sub-step ending at `s` has polynomial
`p <= (256/255)(d + eps)` and endpoint error at most `p/256`, so its upper bound is at most
`(257/255)(d + eps)`. Choose `eps` with `(257/255)(d + eps) < (101/100) d`; possible because
`257/255 < 101/100`. Halving a step that contains `t*` produces such an endpoint. This is real
analysis that chemlean cannot express; it is shown here, not assumed (section 7, B3).

**The other answers are impossible.** There is no horizon, so no `together`. `stay` implies no two
ever come within `d` (`fact_stay_is_true`); `part` implies no two ever hit
(`general_theorem.what_is_final_is_true`); `leaves` final says the remaining pair never comes within
`d` (`general_theorem.what_is_final_is_true`), and the leaver's speed `w > 0` carries it clear of the
pair's size for ever (`the_leaver_clears_the_size_after_the_named_time`), so no hit can occur between
the leaver and a pair body either. Each contradicts the hit, so the walk reaches the step containing
`t*` and reports it. This is also the route through
`settled_by_proof.every_start_is_settled` at a time `T > t*`: C is impossible, A is the report, and
B cannot stop the walk before the hit. `every_start_is_settled` audits clean; its stale docstring
about a `sorry` refers to `a_motion_goes_on_while_it_stays_apart`, which now calls the sorry-free
`fact_the_motion_goes_on`.

## 5. ESC: the test's speed is kept

For a bound pair, `tree_escapes_sooner.leaves_sooner` says yes when the pair is inside some `A`,
the leaver's centre distance `R` is above `A`, and
`w^2 = R'^2 - 2 G M/(R-A) > 0` with `n w^2/2 - E > G m1 m2/A`. `the_sooner_tests_last` shows a yes
is for ever: `R' > w` while the pair stays inside `A`. The consequences are checked:
`a_positive_speed_keeps_the_leaver_out_for_good` (distance at least `R0 + w t`) and
`the_leaver_clears_the_size_after_the_named_time` (after `t > (D + A)/w` the gap to each pair body
is above `D`).

**Found in finite time.** `for_ever_escapes.a_clean_escape_is_found_by_the_faster_solver` says: in
a clean escape with no hit, enough bits make one try of `leaves_sooner` after the time it holds say
yes. Its parts are `the_test_holds_from_some_time_on` (the margin from a named time),
`a_distance_has_a_ceiling_up_to_any_time`, `a_try_comes_within_four_steps` (a sample every fourth
step), `steps_reach_every_time_when_the_floor_is_given` (the run reaches the window; the floor is
`d`, since no hit is assumed), and `the_test_passes_on_tight_bounds`.
`the_loner_is_found.loner_names_the_leaver_of_a_bound_pair` and
`a_test_that_holds_with_room_is_said_by_bounds_that_are_tight_enough` turn the true margin into the
yes of the test. The naming inequality is the checked `the_leaver_is_named_by_the_least_square`.

**Ends at any energy.** `each_kind_of_leaving_is_found` kind 2 with `a_later_hit_is_decided_too`,
composed by `the_method_ends_by_logic.a_hit_or_a_leaver_of_a_bound_pair_ends_it_at_any_energy`,
gives the finite end with `leaves` final (or a hit) at any energy. `the_loner_is_found` names the
leaver; `_one_that_leaves` returns `leaver` and `speed`; that record is the finite witness.

**The bound-pair hypothesis is free at `E <= 0`.** With the centre of mass at rest,
`E = mu h + mu3 V^2/2`, `mu, mu3 > 0`. If `V^2 > 0` and `E <= 0`, then `mu h < 0`, so the pair
energy `h < 0` and the pair is bound (`a_low_energy_escape_leaves_a_bound_pair`). So on the `E <= 0`
domain every positive-speed escape leaves a bound pair, and F2's qualifier excludes nothing there.

## 6. The kind-3 scope, and what F2 does not claim

At `E > 0` a loose pair can part with speeds tending to 0 (kind 3 of the general theorem). The
default `_search.ask` asks `never_this_near`, which needs a bound pair (`level.most < 0`,
`turn.least > 0`), so kind 3 is not answered and the no-horizon walk may not stop. The general
theorem's part 2 says exactly this: with `first` it ends for every `E > 0` start; without, for all
but kind 3. `the_loose_pair_kind_needs_the_first_ask` and the finite `first` model
(`the_first_mode_returns_every_hit_or_leaving_witness`) check the table. So the unqualified reading
needs `first=True`; F2's bound-pair wording does not. No counterexample to F2 with the qualifier is
known.

The method has **no cost bound**: it may take arbitrarily many steps and bits. The child asks for
finiteness only, and `any_start` says so ("There is no limit on how long it takes").

## 7. The twelve code/read joins, and the exact blockers

The residual names the joins in five groups. They are these twelve.

| # | Group | Join | Status |
| --- | --- | --- | --- |
| S1 | search semantics | `_walk`/`_advance` in `settled_by` are the walk `any_start` uses: steps, hits and moments of asking are shared (`settled_by._walk` docstring says so) | read |
| S2 | search semantics | every test in `_search.ask` is a function of `run.now()` and the fixed start, never of the true state | read |
| S3 | search semantics | the whole-step lower bound plus halving/bit retry is sound and misses no hit; the proof-side arithmetic is checked in `settled_by_proof` | read; arithmetic checked here and in `settled_by` |
| S4 | search semantics | samples are asked after every fourth step and at the horizon; with no horizon the walk continues to a witness or a final answer | read; four-step count checked |
| C1 | certificate length | each F2 witness has at most four finite fields (pair, time, distance; or leaver, time, speed, within); a numeric field may be a three-integer inexact ball, not an exact rational | read schema; length checked |
| C2 | certificate length | the dovetail's word list at length `s` is finite and computed from `s` | read; counts checked (62, 39) |
| N1 | answer/kind naming | the terminals are exactly `stay, part, leaves_final, leaves_open, hit, together`; F2's are `hit` and the two leaves | read flow; label model checked |
| N2 | answer/kind naming | `hit` means within `1.01 d`, not exact `HIT(d)` | naming read; exact counterexample checked |
| N3 | answer/kind naming | `leaves` means the leaver keeps `w > 0` unless the other two hit later; F2's escape is from a bound pair | read |
| V1 | vector Lagrange identity | `\|a\|^2\|b\|^2 - (a.b)^2 = \|a x b\|^2`; `R'' = j^2/R^3 + Y''.N`; `j^2 = R^2(\|Y'\|^2 - R'^2)`; `Y''.N = -g` | identity, radial rate, and four exact states checked; the naming `Y''.N=-g` read |
| E1 | execution/specification | the executed `settled_by` implements the algorithm proved in `settled_by_proof` (a different `settle`, with a `d/(400V)` cap); "a program is not a theorem" | read |
| E2 | execution/specification | `_one_that_leaves` passes the same `now`, `strength`, `leaver`, `total`; `run.loner()` computes the named formula; `_read` accepts exactly the theorem domain (1 to 3 directions) | read |

What the canonical program checks, by group: S3/S4 and the hit report arithmetic (10 theorems in
section A); ESC persistence, naming and the energy sign (4 in B); labels, witness length and the
four-step ask (7 in C); the Lagrange identity and its two geometric uses (6 in D); the cap
reachability (1 in E); the kind split and the `first` scope (3 in F); the counterexample and the
mirror start (5 in G). What remains in every row is "which Python object is passed / what the code
computes".

**B1. The model-to-code adequacy rule does not exist.** Chemlean checks `@theorem` claims about its
own quantities; it does not parse or reason about the control flow of `any_start._search`,
`settled_by._advance`, `three_body_ellipsoid._one`, or `run.loner`. A join of the form "the function
`f` at call site `s` is passed the object `o`" or "the body computes the formula of theorem `T`" has
no chemlean sentence. The source leaf
[b4-f-foundations-three-kinds-and-search-joins](b4-f-foundations-three-kinds-and-search-joins.md)
section 6 states the same obstruction. Per `CLAUDE.md`, a new rule of proof belongs in chemlean,
with its part in `certificates.py`, its tests and an ADR, as a pull request; no such rule exists. No
amount of further algebra in this leaf removes this.

**B2. The validated-flow interface is inherited, and its discharge is partly a read.** The executed
`settled_by.chem.py` carries two `sorry`s because it does not load `fact_what_settled_by_rests_on`:
`the_motion_goes_on_until_two_bodies_meet` (line 648) and `b_is_for_ever_as_the_test_says` (line
664). The first is shown for every number of directions; the second for one to three directions,
with four or more off the valid domain (`any_start._read` refuses them). Their discharge includes
`for_ever_step`, whose own top says "The program computes these formulas. This was checked by
reading, line by line." So even the exact lower bound `L` that makes the hit detector complete is
tied to the code by a read join. The proof twin `settled_by_proof` audits clean (24 theorems, no
`to show:`), so no `sorry` is on F2's mathematical route; the passage from the twin to the executed
file is join E1.

**B3. The compactness step is a hand proof.** The endpoint-reaches-`t*` argument of section 4 is real
analysis. Chemlean has `lasts`/`reaches` for the motion but no general continuity theorem for a
continuous gap, so this step is shown in words, not checked. It is not assumed: it is the displayed
`eps` argument.

**Not on the served chain.** `for_ever_time.a_motion_ends_only_in_a_collision` (line 1040) carries a
textbook `sorry` (Weierstrass/Painleve, quoted not read). F2 calls the floor-given version,
`steps_reach_every_time_when_the_floor_is_given`, whose docstring says the `sorry` "is not needed,
and is not called here". The parent's sole remaining `sorry`, `what_is_left_is_open`
(`general_theorem.chem.py` line 328), is the zero-energy residual, not F2.

## 8. What would close F2

A chemlean pull request adding a **model-to-code adequacy (refinement) rule**: a certificate that
relates an executable function's returned record, on given bounds, to the formula of a stated
theorem, with its checker in `certificates.py`, its tests, and an ADR. With that rule the twelve
joins become checkable one at a time. Until it lands, the honest status is `reduced` and
`strict_closed = false`.

## 9. Checks run (exact, no float)

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean           three_bodies/leaves/b6-focus-f-f2.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-f-f2.chem.py
uv run chemlean --evidence three_bodies/leaves/b6-focus-f-f2.chem.py
uv run ruff check         three_bodies/leaves/b6-focus-f-f2.chem.py
uv run ruff format --check three_bodies/leaves/b6-focus-f-f2.chem.py
```

Recorded:

- `chemlean`: the five print lines above `@main`, then
  `ok (36 theorems; resting 18 on assumptions)`. The 18 are the `given` hypotheses of the
  conditional implications, not gaps; `--evidence` lists each.
- `--sorries`: the same `ok` line, **no `to show:`**.
- `--evidence`: the Lagrange identity, the rational samples, the label and length models, the
  counterexample, and the mirror start rest on nothing but their own numbers; the rest on their
  `given`s.
- `ruff check`: All checks passed. `ruff format --check`: already formatted.
- The three attempt programs also pass their own checks as recorded in their files (a1 12 theorems,
  a2 13 nearly all on their numbers, a3 30). They are evidence, not part of this program.
- The parent, unchanged: `uv run chemlean --sorries three_bodies/general_theorem.chem.py` gives
  `not finished (10 theorems; resting 1 on sorry, 9 on assumptions)` with the sole `to show:`
  `what_is_left_is_open` at line 328. F2 adds no `sorry` to the parent.

Not run here: `pytest` and the full-tree `ruff`. They belong to the final judge. Only
`b6-focus-f-f2.md` and `b6-focus-f-f2.chem.py` were written; no other file, chemlean source, or H
file was touched.

## 10. Sources, with read status

**Read in this repo.** `LEAF_B.md`; `CONTINUE.md`; the three attempt leaves and their programs;
`b4-f-foundations-three-kinds-and-search-joins.md` (section 6 and the J17-J19 joins);
`b4-x-integration-effective-f1.md`; `b4-x-integration-f3-node.md`;
`b4-f-foundations-f3-clearance-of-parabolic-orbits.md`; `b4-f-foundations-parent-d-assembly.md`;
`general_theorem.chem.py`; `any_start.chem.py`; `settled_by.chem.py` (top, `_no_nearer_than`,
`_advance`, `_walk`, the two `sorry`s); `settled_by_proof.chem.py` (top, `a_found_a_is_true`,
`a_found_b_is_true`, `a_found_c_is_true`, `a_short_step_cannot_reach_a_near_distance`,
`every_start_is_settled`, `enough_bits_keep_every_error_below_any_margin`,
`few_steps_pass_any_time`); `the_method_ends_by_logic.chem.py`; `for_ever_escapes.chem.py` (top,
`a_clean_escape_is_found_by_the_faster_solver`, `the_test_holds_from_some_time_on`);
`for_ever_parting.chem.py` (top, `all_part`, `never_this_near`, `leaves_a_loose_pair`,
`a_leaver_of_a_loose_pair_is_found_some_day`);
`the_loner_is_found.chem.py`; `tree_escapes_sooner.chem.py`;
`fact_what_settled_by_rests_on.chem.py` (top); `for_ever_step.chem.py` (top);
`for_ever_time.chem.py` (the `sorry` and the floor-given theorem);
`chemlean/docs/specs/language.md`.

**Quoted, not read.** Newton 1687 (the modelling assumption carried as a `given`); Chazy 1922;
Marchal and Saari 1976; McGehee 1974; Painleve 1895; Weierstrass. Each reaches this leaf only
through a named `sorry` or a repository theorem; nothing rests on a paper's text. No float or
`Decimal` run is used as proof.
