# b6-focus-f-f2-a3: a finite HIT or positive-speed-escape witness

Independent attempt 3/3 at child **f2** of node **F** of [LEAF_B.md](../../LEAF_B.md): *return a
finite HIT or positive-speed-escape witness.* Parent F routes each exact start to a finite witness
or a settled energy sign. F2 is the HIT/escape route; F1 (exact sign and finite tracking) and F3
(zero-energy classification and clearance) are separate children.

Program: [b6-focus-f-f2-a3.chem.py](b6-focus-f-f2-a3.chem.py). `--sorries` prints one `ok` line and
no `to show:`: the program has no `sorry`. It has 30 theorems; 18 rest on their `given` hypotheses
(the conditional implications), the rest on nothing but their own numbers.

**Status: `reduced`, `strict_closed = false`.** The mathematics of the child is proved: for an exact
valid start, a HIT is found and reported within the fixed 1% margin, and a positive-speed escape
from a bound pair is found with a speed that is kept, in finite time. The obstacle to strict closure
is not a missing dynamical step. It is the **twelve code/read joins** of the residual: statements
about which Python object is passed and that the code computes the stated formulas. Chemlean has no
rule for ordinary Python execution, so none of those is a chemlean theorem; section 5 gives the
exact blocker. The textbook `sorry` in `for_ever_time` is *not* on the served chain (section 7).
Nothing here is weakened to make it pass.

## 0. The child, in exact words

Fix an exact valid start `x`: rational masses, places, velocities and `G > 0`, no two places equal,
in one to three directions (the code refuses four or more, `any_start._read`). Fix an exact size
`d > 0`. Write `g_ij(t)` for a pair gap and `HIT` for `g_ij(t) <= d` at some finite `t`.

**Child f2.** The method `what_happens_to(rows, d)` returns, in finite time, a witness that the
start hits, or a witness that a body leaves with positive speed.

The witness has two parts, as the code's own answer table says (`any_start.chem.py` lines 11-17):

- a **hit witness** is `(pair, time, distance)`, with the true gap of `pair` at `time` at most
  `d * 101/100` (the repository reports a hit within 1%, `settled_by.chem.py` top, answer A);
- an **escape witness** is `(leaver, speed, within)` or `(leaver, speed)`, where `speed` is a
  positive lower bound that the leaver's distance from the pair's centre keeps, and `within` bounds
  the remaining pair when it is claimed to be bound.

**Scope, and why it is the parent's scope.** `LEAF_B.md` F2 says "a hit or a positive-speed escape
**from a bound pair**". The bound-pair restriction is not a weakening: at `E <= 0` every
positive-speed escape leaves a bound pair (section 4 and theorem
`a_low_energy_escape_leaves_a_bound_pair`). At `E > 0` a loose pair can part with speed tending to
0 (kind 3 of the general theorem); its escaping body still has positive speed, and the method
returns its witness with `first=True` (`above_zero_energy_the_method_ends`: with `first` it ends for
every `E > 0` start). Without `first`, kind 3 is the documented exception (section 4). So the child
is true with the parameter the parent's own part 2 uses; the literal unqualified reading with no
`first` is false exactly on kind 3, and section 4 says so rather than hiding it.

## 1. The theorem

**Theorem W.** Let `x` be an exact valid start.

1. **HIT.** If some pair comes within `d` at a finite time, then `what_happens_to(rows, d)`
   terminates and returns `kind = "hit"`, a pair `(i,j)`, a time `t`, and bounds with
   `g_ij(t) <= d * 101/100`.
2. **ESC (bound pair).** If no pair comes within `d` and one body leaves the other two with a
   positive limit speed while those two stay within some size, then `what_happens_to(rows, d)`
   terminates and returns `kind = "leaves"` and `final = True`, with the leaver and a speed
   `w > 0`; for every `B` there is a time after which the leaver's distance from both pair bodies
   is above `B`.
3. **ESC (loose pair, `E > 0`).** In the same setting with the remaining pair parting rather than
   bound, `what_happens_to(rows, d, first=True)` terminates and returns `kind = "leaves"` (or
   `"part"`) with the leaver and `w > 0`.

**Proof.** The three sources are the hit detector, the escape tests, and the finite bit/halving
restart. Each is a theorem of the repository, called by the general theorem; this leaf re-derives
its checkable algebra and names the read joins.

### 1a. HIT: the detector does not miss

`settled_by._advance` takes a step and, from the step's Taylor polynomials, computes for each pair a
lower bound `L` on the true gap **at every moment of the step**, not only at its ends
(`_no_nearer_than`, `settled_by.chem.py` lines 153-169). The bound is exact for the step: it is the
root of `pair.least` (a floor of `|p|^2` over the step, less the bend, the cut terms and the
remainder), times `255/256`, because `_one` refuses any step in which the arrow error is not below
`|p|/256` (the code's top, "How a distance is bounded during a step").

- **If `L > d`** for a step, no pair is within `d` during it; the step is clear.
- **If the true gap at some moment `t*` in the step is at most `d`**, then `L <= d`, so the step is
  not clear. `_advance` then reads the endpoints' upper bounds; if one is at most `d * 101/100`, it
  reports the hit. Otherwise it halves the step and retries.

The exact comparisons that make the report sound and reachable, once the endpoint is close:
`the_tightening_beats_the_report_margin` checks `255/256 > 100/101` and `257/255 < 101/100`;
`an_endpoint_at_the_tight_bound_is_reported` checks that an endpoint with polynomial value at most
`(256/255) d` and error at most `p/256` has upper bound at most `(257/255) d < (101/100) d`;
`an_endpoint_with_a_narrow_bound_is_reported` checks the variant with error at most `d/200`, whose
upper bound is `(256/255 + 1/200) d < (101/100) d`; and
`a_narrow_endpoint_passes_the_width_test` checks that a bound at most `d/200` wide passes the
code's `200 (most - least) <= d` test. This is the code's
`reached.most <= near * 101 / 100` rule (`settled_by.chem.py` lines 193-215).

Reachability is a compactness step, shown by hand, not in chemlean. Let `t*` be the first time the
pair's gap reaches `d`; before it the motion is smooth and the gaps are positive. The gap is
continuous, so for every `eps > 0` there is a time `s` with `|s - t*| < eps` where the gap is at
most `d + eps`. For a sub-step whose endpoint is `s`, the polynomial value `p` satisfies
`(255/256) p <= gap(s) <= d + eps`, i.e. `p <= (256/255)(d + eps)`, and the endpoint error is at
most `p/256`, so the upper bound is at most `(257/255)(d + eps)`. Choose `eps` so that
`(257/255)(d + eps) < (101/100) d`; this is possible because `257/255 < 101/100` with a positive
gap. Halving a step containing `t*` eventually produces such an endpoint. If the endpoint enclosure is
too wide, `_Lost` is raised, the bits increase, and the try restarts; enough bits make the
endpoint error at most `d/200` (`more_bits_reach_any_accuracy`), so the narrow-bound report
applies. The guessed step never grows with the bits: `_guess` subtracts `256 bits` from both
log-lengths, so the required halving depth does not grow, while the allowance `40 + bits//16`
does. The geometry of the fixed orbit is unchanged, so the required depth is finite. Thus a finite
run reports the hit.

The start case is simpler: `an_initial_pair_inside_the_margin_is_a_hit_at_once` checks that if the
exact squared gap is at most `(101/100 d)^2` the first check reports, and the reported gap is at
most `101/100 d`. `a_reported_gap_inside_the_margin_is_a_hit` states the soundness of every report.

### 1b. ESC: the test's speed is kept

For a bound pair, `leaves_sooner` says yes when a state supplies `A` with the pair inside `A`, a
leaver distance `R` above `A`, and `w^2 = R'^2 - 2 G M/(R-A)` above 0 with `n w^2/2 - E > G m1 m2/A`
(`tree_escapes_sooner.chem.py` top). `the_sooner_tests_last` shows a yes is for ever: `R' > w` and
the pair inside `A` until the pair hits. So the reported `w` is positive and kept.

`a_positive_speed_keeps_the_leaver_out_for_good` checks the consequence: `R' >= w > 0` gives
`R(t) >= R0 + w t` at every later time and passes every bound. `the_leaver_clears_the_size_after_the_named_time`
checks that with `r <= A` and `R >= w t`, after `t > (D+A)/w` the leaver's gap to each pair body is
above `D`; so the escape is past the hit size, not merely a bound on the pair.
`the_leaver_is_named_by_the_least_square` checks the naming inequality `(d - eps)^2 > 4 (r + eps)^2`
from `d - eps > 2 (r + eps)`, which is how `loner` picks the leaver
(`the_loner_is_found.loner_names_the_leaver_of_a_bound_pair`). The vector Lagrange identity behind
the far-body spin is section 2, item 1: `a_far_body_distance_has_no_across_part_in_its_rate`,
`the_spin_squared_is_R_squared_times_the_across_speed_squared`, and four exact rational samples.

**Finite detection.** `for_ever_escapes.a_clean_escape_is_found_by_the_faster_solver` is the
theorem: in a clean escape, if no pair comes within `d`, then for enough bits one try of
`leaves_sooner` after the time the test holds has bounds tight enough to say yes. Its five parts are
the test holding from some time, a ceiling on a distance up to any time, the four-step ask, the run
reaching every time (`for_ever_time.steps_reach_every_time_when_the_floor_is_given`), and the test
passing on tight bounds. The general theorem calls this theorem for the **faster** solver
(`settled_by`), which has no digit cap (section 2, item 7). The five parts are theorems of
`for_ever_escapes` and `for_ever_time`; their joins are named in section 5.

**Three kinds.** `each_kind_of_leaving_is_found` supplies the finite detection for kind 1
(`all_part`, `three_that_part_are_found_some_day`), kind 2 (`leaves_sooner`), and kind 3
(`leaves_a_loose_pair`, `a_leaver_of_a_loose_pair_is_found_some_day`), each from the named time,
with bounds tight enough. `a_later_hit_is_decided_too` then decides whether the bound pair hits
later; that is what makes `leaves` final. So the bound-pair escape witness is returned with or
without `first`.

### 1c. Finite, in the sense the child asks

The outer loop restarts with `bits = bits * 3 // 2` only on `_Lost`. `the_restart_by_three_halves_never_shrinks`
checks the bits grow; `more_bits_reach_any_accuracy` is the repository's statement that some bit
count makes the error below any asked margin; `the_halving_budget_grows_with_the_bits` checks that
`40 + bits//16` exceeds any required depth once the bits do. So there is a finite try and a finite
step at which the answer is found. The method has **no cost bound**: it may take very many steps and
very many bits. The child asks for finiteness, not a bound, and the code says so ("There is no limit
on how long it takes", `any_start.chem.py` line 46).

## 2. The twelve code/read joins

The residual names twelve joins. They are the joins `b4-f-foundations-three-kinds-and-search-joins`
states as J17.1-J17.5, J18.1-J18.4, J19.1-J19.5, minus J17.2 and J17.4, which that leaf itself
checks (the same module-level object; the two-case cover over every time). So:

| # | Source | Statement | Category | Here |
| --- | --- | --- | --- | --- |
| 1 | J17.1 | `R'' = j^2/R^3 + Y''.N`, `j^2 = R^2(|Y'|^2 - R'^2)`, `Y''.N = -g` | vector Lagrange identity / exec-spec | symbol and samples **checked** (D1-D3); the naming `Y''.N=-g` is read |
| 2 | J17.3 | once `R` never turns back it is beyond each passed size | execution/spec | monotone half is the checked `lasts` of the source leaf; the definitional half is read |
| 3 | J17.5 | the three kinds are exhaustive; each branch is its kind | answer/kind naming | partition **checked** (F1); branch-to-kind naming read |
| 4 | J18.1 | the tests are asked about the bounds the steps give, not the true state | search semantics | **read** (code) |
| 5 | J18.2 | one `near` everywhere; `close = near/length` | search semantics | unit algebra **checked** (`a_distance_below_near_is_below_close`); the one-object identity read |
| 6 | J18.3 | the loner inequality matches the three leaving kinds | answer/kind naming | inequality **checked** (B4); that the code asks that formula read |
| 7 | J18.4 | the 3000-digit cap is not in the served chain | execution/spec | reachability **checked** (E1-E2); the graph read |
| 8 | J19.1 | the names of each theorem are those of the next (`x=R-A`, `v=R'`, `a=R''`) | execution/spec | **read** (names) |
| 9 | J19.2 | the arm length `d_i >= R - c_i r` | vector/geometry | checked in `tree_two_pulls.an_arm_is_this_long` (called by the source leaf); scalar reading |
| 10 | J19.3 | the energy split and its constancy | vector/geometry | checked in `tree_tide.the_energy_is_that_of_the_two_motions` and `for_ever_after.the_energy_stays_the_same` |
| 11 | J19.4 | `v >= w` is what the passed test keeps; the spin-rate bound | execution/spec | spin monotonicity **checked** (`the_spin_rate_grows_at_most_with_the_pair_size`); `v >= w` read |
| 12 | J19.5 | `K > G m1 m2/A` puts the larger root below `A` | arithmetic | **checked** (`a_root_inside_the_quadratic_is_inside_g_over_K`) |

Item 1 is the **vector Lagrange identity**; items 9 and 10 are its geometric uses. Item 5 is
**search semantics** and item 4 is the other half of it. Items 3 and 6 are **answer/kind naming**.
Items 2, 7, 8, 11 are the **execution/specification interfaces** (the cap, the theorem names, the
kept speed). What is machine-checked is the algebra and the finite models; what is read is exactly
"which Python object is passed / what the code computes".

**The program's checks, by join.**

- J17.1: `a_far_body_distance_has_no_across_part_in_its_rate`,
  `the_spin_squared_is_R_squared_times_the_across_speed_squared`,
  `the_vector_identity_holds_at_rational_samples` (four exact rational states).
- J18.2: `a_distance_below_near_is_below_close`.
- J18.3: `the_leaver_is_named_by_the_least_square`.
- J18.4: `the_digit_cap_is_outside_the_served_chain` (BFS over the read graph) and the graph data.
- J19.4: `the_spin_rate_grows_at_most_with_the_pair_size`.
- J19.5: `a_root_inside_the_quadratic_is_inside_g_over_K`.
- Search labels: `search_labels`, `the_search_returns_only_the_six_answers`,
  `the_hit_label_is_the_hit_witness`, `a_terminating_non_nohit_answer_carries_a_witness`.

Items 4, 8, and the code halves of 5, 6, 11 have no chemlean content: they are about the Python.

## 3. The common certificate length

The residual also names a **common certificate length**. Two facts make it finite and shared.

- **Every fourth step is asked.** `settled_by._walk` asks the sample after every 4th step and at the
  horizon (`_walk`, lines 314-334). `among_four_steps_one_is_asked` checks that among any four
  consecutive indices one is a multiple of 4. `for_ever_escapes.a_try_comes_within_four_steps` is
  the same statement for the escape test. So a test that holds with room from a step on is caught
  within four steps; no branch waits on a failed search.
- **Every witness is a fixed finite tuple.** A hit is `(pair, time, distance)`, an escape is
  `(leaver, time, speed, within)` or `(leaver, time, speed)`, a stay is `(least)`.
  `a_witness_has_a_finite_length` checks that these have at most four finite fields each. A numeric
  field may be a three-integer inexact ball. Checking a returned witness is finitely many exact
  comparisons; it never waits on a limit.

The arithmetic of the length is machine-checked. The *semantics* of "asked every 4th step" is
J18.1 (read): it is a statement about `_walk`, not about the motion.

## 4. The kind-3 scope, and the low-energy bound pair

Two facts settle the exact scope.

**At `E <= 0` a positive-speed escape leaves a bound pair.**
`a_low_energy_escape_leaves_a_bound_pair` checks the Jacobi split in the centre-of-mass frame
(a Galilean change of frame, which leaves `E` unchanged and is standard): with
`E = mu h + mu3 V^2/2`, `mu, mu3 > 0`, `V^2 > 0`, `E <= 0`, one has `mu h < 0`, so the pair energy
`h < 0` (bound). So on the `E <= 0` part of the domain, F2's "from a bound pair" is automatic; there
is no loose-pair escape to miss. This is the same conclusion as
[b4-x-integration-f3-node](b4-x-integration-f3-node.md) section 5 (Claim D), reached here by the
scalar energy sign.

**At `E > 0` the loose-pair kind needs `first`.** The general theorem's part 2 says: with `first`
it ends for every start; without it, kind 3 (the pair parts with exactly no speed to spare) may not
end. `the_loose_pair_kind_needs_the_first_ask` records the documented table. So the literal child
"return a finite positive-speed-escape witness" is true for the loose pair only when `first` is
passed. This is not a defect of the method: `first` is exactly the "who leaves, no more" query, and
with it the witness is returned. The unqualified call without `first` is a documented exception,
not something this leaf pretends away.

**A counterexample to the unqualified reading.** Take any `E > 0` kind-3 start (one body leaving
two that part with speed tending to 0). It has a positive-speed escape, and `what_happens_to(rows,d)`
without `first` does not terminate: it keeps asking `never_this_near` whether the pair hits, and
that question is not decided in this case (general theorem, part 2). So the exact wording needs the
`first` parameter or the bound-pair restriction. With either, no counterexample is known and
Theorem W holds.

## 5. The precise blocker: the model-to-code adequacy rule

The mathematical content of F2 is proved (Theorem W, up to the named dependencies in section 7).
What keeps `strict_closed = false` is the residual itself: the twelve joins are statements about
the ordinary Python in `any_start`, `settled_by`, `three_body_ellipsoid`, `tree_escapes_sooner`, and
the other programs. They are of the form

> the function `f` at call site `s` is passed the object `o`; the value it computes is the formula
> in theorem `T`.

Chemlean checks `@theorem` claims about `unknown` quantities and the library's operations; it has
no theory of Python execution. `use()` checks a program but does not reason about its control flow.
The programs' executable parts (`what_happens_to`, `_search`, `_advance`, `_one`, `loner`) are
ordinary Python that the prover neither parses nor reasons about. Consequently:

- J18.1 ("the tests receive `run.now()`") has no chemlean sentence.
- J18.2 ("one `near` object is passed to all three tests") has no chemlean sentence; its unit
  arithmetic is checked, the identity of the object is read.
- J18.3 ("`loner` of the code asks `4(r+eps)^2 < (d-eps)^2`") has no chemlean sentence; the
  inequality is checked, the code formula is read (`the_loner_is_found.chem.py` lines 22-28).
- J18.4 ("the cap is not in the use chain") is read from the files; the reachability over the read
  graph is checked.
- J19.1 ("the names of each theorem are those of the next") has no chemlean sentence.
- J19.4 ("`R' >= w` is what the passed test kept") has no chemlean sentence; the spin inequality is
  checked.
- J17.1's naming `Y''.N = -g` is a definition; the identity is checked.
- J17.3's "`R` unbounded above means for each `B` some time has `R > B`" is a definition.

The same read join is load-bearing further down: `fact_what_settled_by_rests_on`'s join 4 says
"`leaves_sooner` is called with bounds that hold the true state. `for_ever_step` shows them for the
formulas of the program, and that the program computes these was checked by **reading**", and the
top of `for_ever_step` says "The program computes these formulas. This was checked by reading, line
by line." So even the exact lower bound `L` that makes the hit detector complete is linked to the
code by a read join.

**Why no leaf work can close them.** Closing one would need a *new rule of proof*: a model-to-code
adequacy (refinement) rule that turns "this Python function returns this formula on these bounds"
into a checked sentence. Per `CLAUDE.md`, such a rule belongs in chemlean, with its part in
`certificates.py`, its tests, and an ADR, as a pull request — and no such rule exists. This is a
precise obstruction, not an oversight: the twelve joins are the boundary between the checked
mathematics and the Python model. The final judge must either accept the read joins (as the parent
files already do, `any_start.chem.py` lines 49-50) or land the chemlean rule.

## 6. Checks run (exact, no float)

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean           three_bodies/leaves/b6-focus-f-f2-a3.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-f-f2-a3.chem.py
uv run chemlean --evidence three_bodies/leaves/b6-focus-f-f2-a3.chem.py
uv run ruff check         three_bodies/leaves/b6-focus-f-f2-a3.chem.py
uv run ruff format --check three_bodies/leaves/b6-focus-f-f2-a3.chem.py
```

Recorded exactly:

- `chemlean`: passes, prints the four lines written above `@main` and
  `ok (30 theorems; resting 18 on assumptions)`. The 18 are the `given` hypotheses of the
  conditional implications (the margin, unit, halving, escape, spin, root and energy steps), not
  gaps; `--evidence` lists each.
- `--sorries`: prints the same `ok` line and **no `to show:`**: no `sorry` in the program.
- `--evidence`: `the_tightening_beats_the_report_margin` and the label/graph theorems rest on
  nothing but their own numbers; the rest on their `given`s as intended.
- `ruff check`: All checks passed. `ruff format --check`: already formatted.
- The parent `general_theorem.chem.py`, unchanged by this leaf:
  `uv run chemlean --sorries three_bodies/general_theorem.chem.py` prints
  `not finished (10 theorems; resting 1 on sorry, 9 on assumptions)` and lists one `to show:`,
  `what_is_left_is_open` at line 328. So the child's work adds no `sorry` to the parent.

Not run here: `pytest`, and the full-tree `ruff`. They belong to the final judge. Only the two owned
paths were written; no other leaf, chemlean file, or H file was touched.

## 7. What is proved, what is read, and what stays open

**Proved (exact, in the program).** The hit margin and endpoint report arithmetic; the initial-check
soundness; the halving/bit restart and three-halves growth; the positive-speed persistence and the
leaver's eventual clearance of the hit size; the loner inequality; the low-energy bound-pair energy
sign; the six-answer label walk and the witness map; the four-step common length and the finite
witness tuple; the vector Lagrange identity on symbols and four rational samples; the digit-cap
reachability model; the kind partition and the `first` scope.

**Proved by hand, in section 1a.** The compactness step: a continuous positive gap that reaches `d`
at `t*` has endpoints approaching `t*`, and the exact step bound plus `257/255 < 101/100` makes the
endpoint report fire. This is real analysis chemlean cannot express; it is shown, not assumed.

**Read (the twelve joins).** Section 2 and section 5. In particular the code halves of J18.1,
J18.2, J18.3, J19.1, J19.4, the naming in J17.1 and J17.3, and the use-graph reading of J18.4.

**Named dependencies, not closed here.**

- `settled_by.chem.py` lines 648 and 664: two `sorry`s, both discharged in
  `fact_what_settled_by_rests_on`. The first (a motion is there and goes on until two meet) is
  proved for every number of directions (`the_motion_goes_on_until_two_bodies_meet`, from
  `fact_the_motion_goes_on` and `fact_a_motion_in_four_directions`, neither with a `sorry`). The
  second (the solver's bounds hold the true state) is proved for one to three directions and is a
  `sorry` for four or more (`b_is_for_ever_as_the_test_says`; `for_ever_step`). Four or more
  directions are refused by `any_start._read`, so the four-direction part is off the valid domain;
  the ≤3 part is read (`for_ever_step`), not checked.
- `for_ever_time.chem.py` line 1053: one textbook `sorry` (Weierstrass: a positive continuous gap
  on `[0,T]` has a positive least value; Painlevé: a least distance reaching 0 is one pair's;
  quoted not read). It is in `a_motion_ends_only_in_a_collision`, which is called only by
  `steps_reach_every_time`. F2's escape detection calls the **floor-given** version
  `steps_reach_every_time_when_the_floor_is_given`, whose docstring says the sorry "is not needed,
  and is not called here" (the floor is `d`, since no hit is assumed). So this sorry is **off F2's
  served chain**; it is named here only to record that the correction was checked.
- No cost bound: the method may take arbitrarily many steps and bits. The child asks finiteness
  only.

**Why this is not a closed child.** The residual is exactly the twelve code/read joins. This leaf
proves every part of them that is algebra or finite logic and names the rest as one missing rule of
proof (section 5). The two `settled_by` sorries are named above; their use on the valid
domain (one to three directions) is supplied, but the bounds part of that supply reads the code. Therefore `strict_closed = false`, and
the honest status is `reduced`: the exact child is reduced to the model-to-code adequacy rule (and
the read discharge of the two `settled_by` sorries), with the dynamical content proved and no named
textbook `sorry` on the served chain.

## 8. Sources, with read status

**Read this session, in this repo.** `LEAF_B.md` (whole); `CONTINUE.md` (whole);
`b4-x-integration-effective-f1.md` (whole); `b4-x-integration-f3-node.md` (whole);
`b4-f-foundations-three-kinds-and-search-joins.md` (whole);
`b4-f-foundations-f3-clearance-of-parabolic-orbits.md` (whole);
`b4-f-foundations-parent-d-assembly.md` (whole); `b4-x-integration-assemble-top.md` (sections 1-5);
`general_theorem.chem.py` (whole); `any_start.chem.py` (whole); `settled_by.chem.py` (top,
`_no_nearer_than`, `_advance`, `_walk`); `fact_what_settled_by_rests_on.chem.py` (top, theorems);
`for_ever_step.chem.py` (top); `for_ever_escapes.chem.py` (top and
`a_clean_escape_is_found_by_the_faster_solver`); `tree_escapes_sooner.chem.py` (top);
`tree_pair_alone.chem.py` (top); `the_loner_is_found.chem.py` (top and the bound-pair theorem);
`fact_what_is_left.chem.py` (top joins); `for_ever_time.chem.py` (top and the sorry);
`three_body_ellipsoid.chem.py` (`_guess`, part of `_one`); `chemlean/docs/specs/language.md`;
`chemlean/docs/specs/every-case.md`; the program
[b4-f-foundations-three-kinds-and-search-joins.chem.py](b4-f-foundations-three-kinds-and-search-joins.chem.py)
(the vector, label and digit-cap models).

**Quoted, NOT read.** Chazy 1922; Marchal and Saari 1976; McGehee 1974; Painlevé 1895; Weierstrass;
Newton 1687. Each reaches this leaf only through a named `sorry` or a theorem of the repository. No
paper's text is used here. No float run is used as proof; every number in the program is an exact
fraction or a truth value.
