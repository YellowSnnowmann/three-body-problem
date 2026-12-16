# b6-focus-f-f2-a2: the finite HIT / positive-speed-escape witness, attacked (attempt 2)

Child **f2** of parent **F**: *return a finite HIT or positive-speed-escape witness.* The
workflow's residual names twelve code/read joins: search semantics, common certificate length,
answer/kind naming, vector Lagrange identity, and execution/specification interfaces. This leaf
runs the adversarial route: it looks for a counterexample first, and only then states the exact
theorem and the exact blocker.

Program: [b6-focus-f-f2-a2.totum.py](b6-focus-f-f2-a2.totum.py) (13 theorems, no `sorry`, 2 on their
own `given` hypotheses; run results in section 7).

**Status: `stuck` — a precise blocker, with one reading refuted.** Two readings of the child must
be separated:

- **R-exact** (HIT means the repository's exact `HIT(d)`: some gap is at most `d` at a finite
  time) is **false**, and a fully exact counterexample is given in section 1. The method can
  return `hit` at a time when every gap is strictly above `d`.
- **R-repo** (the method's documented answer: a pair within `d (1 + 1/100)` at a finite time, or a
  leaver of a bound pair that keeps a positive speed) is **proved-conditional on the twelve
  code/read joins**, and those joins cannot be closed under any current totum rule (section 5).

So no strict closure is claimed: `strict_closed = false`. The child is not weakened. R-exact is
false as stated, and R-repo is the repository's own convention, read from
`any_start.totum.py:11-19` and `the_method_ends_by_logic.totum.py:30-31`.

## 0. The child, the witness, and where the words come from

The method is `any_start.what_happens_to`. With no time it walks the motion (`settled_by._walk`)
and stops on a final answer or a hit. Its answers and their fields are in `any_start.totum.py`
lines 11-20 and 146-158:

| answer | finite witness it carries |
| --- | --- |
| `hit` | `pair`, `distance` (bounds), `time` |
| `leaves` and final | `leaver`, `speed` (positive, kept), `within` |
| `leaves` and not final | `leaver`, `speed` |
| `stay`, `part`, `together` | no F2 witness |

A **HIT witness** is a pair `(i, j)` and a finite time. A **positive-speed-escape witness** is a
leaver index and a speed `w > 0` that the leaver keeps. The child asks that one of these is
returned whenever the motion has the corresponding event.

The words matter, and the repository says so itself. `the_method_ends_by_logic.totum.py:30-31`:

> "a hit" here is two that come within `d`. The method may say `hit` for two that come within
> `1.01 d` and no nearer. So `hit` as an answer does not say that there was a hit in this sense.

That sentence is the answer/kind naming join (N2 below). It makes R-exact false if the method's
`hit` is read as an exact HIT witness, and it makes R-repo the only exact statement the code can
support.

## 1. R-exact is false: an exact counterexample

**The start.** Masses `1, 1, 1`; places `-1, 0, 1` on a line; velocities `-1, 0, 1`; exact
strength of gravity `G = 1/1000`; hit distance `d = 100/101`. All data are exact rationals, the
three places are distinct, and the start is valid. The centre of mass is at rest.

**Machine-checked at the start** (program theorems `the_counterexample_has_positive_energy`,
`every_gap_of_the_counterexample_at_time_zero_is_strictly_above_the_size`,
`the_initial_hit_test_fires_at_time_zero_on_the_counterexample`):

- `T = 1`, `U = G (1 + 1 + 1/2) = 1/400`, so `E = 399/400 > 0`.
- The gaps are `1, 2, 1`, so the least gap is `1 > d = 100/101`. There is no exact HIT(`d`) at
  time `0`, and no gap is at most `d`.
- The code's first test is `apart <= (near * 101 / 100)^2` with `apart` the squared gap
  (`any_start.totum.py:163-166`). Here `near * 101/100 = 1`, `apart = 1`, so `1 <= 1` holds. The
  first pair of `_PAIRS = ((0,1), (0,2), (1,2))` fires, and the returned witness is pair `(0,1)`,
  time `0`, distance `1`.

`_least_for_ever` returns `None` first, because `E > 0` (`any_start.totum.py:113-114`), so the code
reaches this pair test. The returned HIT witness is false at its own reported time: it asserts a
hit at `t = 0`, where the pair's gap is `1 > d`.

**No exact hit ever, not only at time 0.** The code's `all_part` at this start returns positive
speeds. Machine-checked in `the_all_part_test_says_yes_on_the_counterexample`: the growth rates
are `1, 2, 1`, the slows `1/2, 1, 1/2`, the shares `2, 1/2, 2`, the losts `13/2000, 1/200,
13/2000`, and every `slow - lost > 0`. The checked theorem
`for_ever_parting.distances_that_outrun_gravity_grow_for_ever` then makes every distance grow from
the start, so no gap ever returns to `1`, and none is ever at most `100/101`. (That theorem's
gravity facts are `throughout` joins by reading in its own file; this strengthens the example but
is not needed for the time-0 refutation, which uses only exact arithmetic.)

**Consequence.** R-exact is refuted, not weakened. No repair of the code's `hit` label can make it
an exact `HIT(d)`: the 1% margin is in the test and in the documented answer. The corrected
statement is R-repo.

## 2. A looser reading fails: the escape must be from a bound pair

LEAF_B states F2 as "under a hit or a positive-speed escape **from a bound pair**, the
corresponding search ends" (lines 68-69). The child's shorter phrase "positive-speed escape" must
keep that qualifier. If it is dropped, it fails. In `_search.ask` (`any_start.totum.py:210-225`) a
found leaver is returned at once only when `first` is set. Without `first`, the code asks
`never_this_near` whether the two that are left stay apart. That test
(`for_ever_parting.totum.py:177-206`) requires the remaining pair to be bound: it returns `None`
unless `level.most < 0` and `turn.least > 0`. A **kind 3** motion (one leaves with positive speed,
the other two part with speeds tending to 0) has no bound pair. So `ask` returns `None` for ever,
and `_walk` with no horizon never stops.

The repository says the same in `general_theorem.totum.py:248-259`: with `E > 0`, "with `first` it
ends for every start. Without, for all but kind 3". So a positive-speed escape of kind 3 is not
returned by the default search. This is a boundary and not a refutation of F2: the bound-pair
wording of LEAF_B excludes kind 3, and the default search returns the bound-pair witness. The
exact repair is to keep the qualifier; nothing is weakened. (The program models the looser mode
too: in `the_first_mode_returns_every_hit_or_leaving_witness`, with `first` every hit,
bound-leaver and loose-leaver event is answered; without it a loose leaver is not. So if the
parent ever wants the unqualified reading, the code change is to pass `first`, not to change a
theorem.)

## 3. The corrected child (R-repo), and its proof route

Define the **F2 search** as `what_happens_to(rows, size)` with no time, no budget, and the
documented default `first=False`. Its witnesses are the `hit` answer (pair, time, distance
bounds) and the `leaves` answer (leaver, speed, and, for the default search, `within`). The
corrected child is:

> **F2.** For every exact start with rational data and every rational `d > 0`: if the motion has a
> hit at a finite time, or a positive-speed escape from a bound pair (no hit, one body leaves with
> positive limit speed, and the other two are bound), then the F2 search returns a finite `hit`
> or `leaves` witness.

**Route for the hit half.** There are two cases at the code's door. If some initial gap is at
most `1.01 d`, the initial pair test fires (`any_start.totum.py:163-166`) and the search returns
`hit` at time 0, a finite witness. (If `_least_for_ever` returns a floor above `d`, the code
returns `stay` before the test, and that answer is true: no hit occurs, so the premise fails.)
Otherwise every initial gap is above `1.01 d`, hence above `d`,
and `settled_by_proof.every_start_is_settled` applies at `T = T0 + 1` (its hypothesis is that `d`
is below all the initial distances). It gives A, B, or C for the twin
algorithm. C says no two came within `d` from `0` to `T` (`a_found_c_is_true`,
`settled_by_proof.totum.py:755`), contradicting the hit. So A or B. A is a pair within `1.01 d`
(`a_found_a_is_true`, line 738), which is the `hit` answer; B is a leaver with a kept speed,
which is a `leaves` answer. The executable program returns whatever the twin algorithm's rule
returns (join E1). If the walk stops before `T0` with `hit`, the first alternative is already met;
with `leaves` (final or open), the second is met; with `stay` or `part`, no hit ever occurs
(`what_is_final_is_true`), a contradiction; with `together`, it says no hit before its time, also
a contradiction. So by `T0 + 1` the answer on record is one of the two witnesses. This is the
same argument as `the_method_ends_by_logic`'s "a hit at some time is found" line, in the default
mode (the hit check does not depend on `first`).

**Route for the escape half.** Suppose no hit, one body leaves with positive limit speed, and the
other two are bound. The theorem

`the_method_ends_by_logic.a_hit_or_a_leaver_of_a_bound_pair_ends_it_at_any_energy` (line 156)

gives the finite end at any energy, from
`each_kind_of_leaving_is_found`'s kind 2 and `a_later_hit_is_decided_too`, and it uses nothing
about kinds 1 and 3. At the sample where `leaves_sooner` says yes
(`fact_someone_leaves.a_test_says_yes_some_day`), `never_this_near` returns a finite `within` for
the bound pair, so `_search.ask` returns the `leaves` answer with `leaver` and `speed`. The
default search asks both tests at the same sample (join S4/E2). If the child is read without
"from a bound pair", kind 3 is the missing case of section 2.

Every mathematical premise named above is a theorem of the repository. `every_start_is_settled`'s
docstring (`settled_by_proof.totum.py:839-844`) still says what is not shown is in the `sorry` of
`a_motion_goes_on_while_it_stays_apart`. That reading is stale: the theorem (line 727) calls
`fact_the_motion_goes_on.the_motion_goes_on_while_it_stays_apart`, whose header states at lines
6, 27 and 102 that it rests on assumptions and no `sorry`, and `uv run totum --sorries
three_bodies/settled_by_proof.totum.py` completed with `ok (24 theorems; resting 21 on
assumptions)` and listed no `to show:` entry. So no `sorry` is on this route. What is left is the
passage from those theorems to the executed Python. That passage is the twelve joins.

Two `sorry`s do remain in the executed `settled_by.totum.py`:
`the_motion_goes_on_until_two_bodies_meet` (line 648) and
`b_is_for_ever_as_the_test_says` (line 664). F2's route does not use them; it
uses the proof twin `settled_by_proof` and the recovered `fact_the_motion_goes_on`. The passage
from that twin to the executed file is join E1. The general theorem's one open name,
`what_is_left_is_open` (line 328), is the zero-energy residual, not F2.

## 4. The twelve code/read joins, exactly

Each is a proposition about the Python, not a mathematical gap. "Read" means it is true by reading
the code and the docstring; "checked" means the program checks the arithmetic/logic of the join's
mathematical content.

| # | Category | Join, exactly | Where | Status |
| --- | --- | --- | --- | --- |
| S1 | search semantics | `_walk`/`_advance` in `settled_by` are the walk `any_start` uses, so the steps, hits and moments of asking are the same in both. `_walk`'s own docstring says exactly this: "`what_happens_to` of `any_start.totum.py` walks with this too. So what `settled_by_proof` says of the steps, the hits, and the moments of asking is said of both." | `settled_by.totum.py:314-341`; `any_start.totum.py:227`; `general_theorem.by_any_time_there_is_an_answer` | read |
| S2 | search semantics | every test in `_search.ask` is a function of `run.now()` (the last step's bounds) and the fixed start, never of the true state | `any_start.totum.py:210-225`; parent lists it at lines 49-50 | read |
| S3 | search semantics | `_advance`'s hit is sound and no hit is missed: the whole-step lower bound `_no_nearer_than` (255/256 of the step minimum) plus step halving and bit retry; a distance that reaches `d` in a step is reported, not passed | `settled_by.totum.py:193-244`; `settled_by_proof.a_short_step_cannot_reach_a_near_distance` (509), `a_found_a_is_true` (738) | read; the proof-side arithmetic is checked in `settled_by_proof` |
| S4 | search semantics | the test is asked after every 4th step and at the horizon; with no horizon the walk continues until a witness or a final answer | `settled_by.totum.py:314-341`; `any_start.totum.py:216-227` | read |
| C1 | certificate length | each F2 witness has at most four finite fields (`pair`,`distance`,`time` or `leaver`,`speed`,`within`,`time`); a numeric field may be a three-integer inexact ball, so the old "all exact rationals" wording was false | `any_start._fate` 181-192; checked: `each_f2_witness_has_at_most_four_finite_fields` | read + schema checked |
| C2 | certificate length | the dovetail's code-length list is finite and computed from the length alone: `sum_{k=1}^s a^k` words over `a` letters | T2's schedule; checked: `the_words_of_bounded_code_length_are_finitely_many` | read + count checked |
| N1 | answer/kind naming | the terminals of the search are exactly `stay, part, leaves_final, leaves_open, hit, together`; F2's are `hit, leaves_final, leaves_open` | `any_start` 146-246; checked: `the_search_answers_are_exactly_the_six_labels`, `the_f2_answers_are_the_hit_and_the_two_leaves` | read + control-flow model checked |
| N2 | answer/kind naming | `hit` means a pair within `1.01 d`, **not** an exact `HIT(d)`; R-exact is false | `the_method_ends_by_logic.totum.py:30-31`; section 1 counterexample | naming read; refutation checked exactly |
| N3 | answer/kind naming | `leaves` means "leaver keeps speed `w > 0`, unless the other two hit later", not `NOHIT`; a positive-speed escape witness is not a clearance certificate; F2's escape is from a bound pair (kind 2) | `for_ever_parting` top; LEAF_B "a positive-speed escape alone does not certify the later binary clearance" (lines 71-73) | read |
| V1 | vector Lagrange identity | `j^2 = |Y x Y'|^2 = R^2(|Y'|^2 - R'^2)` and `R'' = j^2/R^3 + Y''.N`, with `Y''.N = -g` (the radial pull is a naming) | `b4-f-foundations-three-kinds-and-search-joins` A1; checked: `the_lagrange_identity_holds_in_three_components`, `the_vector_identity_holds_at_exact_rational_states`, and the two scalar radial theorems | **checked** (the one closable join) |
| E1 | execution/specification | `settled_by.totum.py` (executed) implements the algorithm proved in `settled_by_proof.totum.py` (specification); the proof describes a different code (`settle`, with a `V` cap) and says "a program is not a theorem" | `settled_by.totum.py:63-73`; `settled_by_proof.totum.py:86-125` (joins 9-16) | read; no totum rule |
| E2 | execution/specification | `_one_that_leaves` asks exactly the two leaver tests with the same `now`, `strength`, `leaver`, `total`; `run.loner()` computes the named `loner` formula; `_read` accepts exactly the theorem's domain (exact starts, 1-3 directions, `G > 0`, distinct places) | `any_start.totum.py:79-96, 238-246`; `the_loner_is_found.totum.py` top; `tree_escapes_sooner.leaves_sooner` 75-158 | read |

No join is a `sorry`: a `sorry` names a missing mathematical step, and none of these is one. They
are the boundary between the proved mathematics and the Python model.

## 5. Why the twelve cannot be closed under the current rule

Each join is a proposition of the form "the Python function `f` at call site `s` is passed the
object `o`", or (E1) "the executable program computes the function the proof describes". Totum
checks `@theorem` claims about `unknown` quantities and the library's operations. It has no theory
of Python programs. The repository states this obstruction itself in
[b4-f-foundations-three-kinds-and-search-joins](b4-f-foundations-three-kinds-and-search-joins.md)
section 6, and `any_start.totum.py:49-50`, `settled_by.totum.py:63-73` and `for_ever_parting.totum.py`
items 11-13 list the same reads. There is no rule of proof that turns "the code passes `now` to
`all_part`" into a checked sentence.

Closing them would need one of:

1. a new totum rule of **model-to-code adequacy**, with its part in `certificates.py`, its
   tests and an ADR, as a pull request (per `CLAUDE.md`, "Do not trust the prover" / new rules);
2. a verified re-implementation of the F2 search inside totum, which the language cannot
   currently express (no Python semantics, no machine model, no limits for the motion beyond
   `lasts`/`reaches`).

Neither exists. This is the precise blocker: the child's mathematics is complete (sections 3 and
4), but its statement is about the executed program, and the prover cannot see the execution.
Claiming `strict_closed = true` would be claiming a theorem totum did not check.

## 6. What is shown, and what is not

**Shown, machine-checked (program, no `sorry`):**

- the full three-dimensional Lagrange identity
  `(a.a)(b.b) - (a.b)^2 = |a x b|^2` as a polynomial identity, and at four exact 3-D states;
- the two scalar radial identities behind `R'' = j^2/R^3 + Y''.N`;
- the counterexample's `E = 399/400 > 0`, its three gaps `1, 2, 1`, the least gap `1 > 100/101`,
  and the initial test firing with margin exactly `1`;
- the all-part certificate's exact values at the counterexample (rates `1,2,1`; slows
  `1/2,1,1/2`; shares `2,1/2,2`; losts `13/2000,1/200,13/2000`; all differences positive);
- the witness field schema (at most four finite fields, six field names across the two answers);
- the code-length counts (`62` and `39` words) and the finite-model `first` search;
- the six answer labels and the F2 subset.

**Shown by hand, with sources read:** the F2a/F2b routes of section 3, resting only on named
repository theorems, with the one stale-docstring caveat recorded there; the twelve joins of
section 4; the obstruction of section 5.

**Not shown / not claimed:** that the executed Python implements any of the proof-side theorems
(E1), or that any of S1-S4, N2, N3, E1, E2 holds (they are read, not checked); no exact HIT
witness for the counterexample start (the growth theorem says there is none, with its own gravity
`throughout` joined by reading); no strict closure of F2 or F.

## 7. Checks run (exact, no floats)

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run totum           three_bodies/leaves/b6-focus-f-f2-a2.totum.py
uv run totum --sorries three_bodies/leaves/b6-focus-f-f2-a2.totum.py
uv run totum --evidence three_bodies/leaves/b6-focus-f-f2-a2.totum.py
uv run ruff check          three_bodies/leaves/b6-focus-f-f2-a2.totum.py
uv run ruff format --check three_bodies/leaves/b6-focus-f-f2-a2.totum.py
```

Recorded exactly:

```
F2 witness leaf: exact-HIT reading refuted; the bound-pair search returns the witness;
twelve code/read joins named in the .md
three_bodies/leaves/b6-focus-f-f2-a2.totum.py: ok (13 theorems; resting 2 on assumptions)
```

`--sorries` lists no `to show:` entry. `--evidence`: the Lagrange identity, the samples, the four
counterexample theorems, the schema, the counts, the `first` model, and the label theorems "rest
on nothing but their own numbers"; the two radial scalar theorems rest on their `given` hypotheses
(`R > 0` and the `j^2` identity), not on a `sorry`. `ruff check` (All checks passed) and
`ruff format --check` (already formatted) pass.

`uv run totum --sorries three_bodies/settled_by_proof.totum.py` also completed:
`three_bodies/settled_by_proof.totum.py: ok (24 theorems; resting 21 on assumptions)`, with no
`to show:` entry. That is the parent's heavy proof twin, and the audit found no `sorry` on the
route of section 3.

## 8. Sources, with read status

**Read in full:** the four workflow sources:
[b4-x-integration-effective-f1](b4-x-integration-effective-f1.md),
[b4-x-integration-f3-node](b4-x-integration-f3-node.md),
[b4-f-foundations-three-kinds-and-search-joins](b4-f-foundations-three-kinds-and-search-joins.md),
[b4-f-foundations-f3-clearance-of-parabolic-orbits](b4-f-foundations-f3-clearance-of-parabolic-orbits.md);
[LEAF_B.md](../../LEAF_B.md), [CONTINUE.md](../../CONTINUE.md),
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) (the focused parent ranking, lines 16-33),
[b4-x-integration-inventory](b4-x-integration-inventory.md),
[b4-f-foundations-parent-d-assembly](b4-f-foundations-parent-d-assembly.md).

**Read in the code (statements and the used lines):**
`general_theorem.totum.py` (all), `any_start.totum.py` (all), `settled_by.totum.py` (header, `_walk`,
`_advance`, the answers), `settled_by_proof.totum.py` (header, joins 9-16, and the short-step /
A / C / every-start theorems), `for_ever_parting.totum.py` (header and joins 1-13, `all_part`,
`leaves_a_loose_pair`, `never_this_near`, `distances_that_outrun_gravity_grow_for_ever`),
`tree_escapes_sooner.totum.py` (header, `leaves_sooner`, `every_hold`, `the_sooner_tests_last`),
`fact_zero_one_leaves.totum.py` (header and the leaver theorem), `fact_someone_leaves.totum.py`
(header, `a_test_says_yes_some_day`), `the_method_ends_by_logic.totum.py` (all),
`the_loner_is_found.totum.py` (top).

**Quoted, not read:** Newton (1687) is the modelling assumption carried as the parent's `given`;
Chazy 1922, Marchal-Saari 1976, McGehee 1974, GMPS: named only in the parent and its leaves, **not
read**, and nothing here rests on them. No float or `Decimal` run is used as proof.
