# b6-focus-f-f2-a1: a finite HIT or positive-speed-escape witness

Independent attempt 1/3 for the exact child **f2 of parent F** of
[LEAF_B.md](../../LEAF_B.md): *return a finite HIT or positive-speed-escape witness*. The exact
residual is the twelve code/read joins grouped as **search semantics, common certificate length,
answer/kind naming, the vector Lagrange identity and the execution/specification interfaces**.

Program: [b6-focus-f-f2-a1.chem.py](b6-focus-f-f2-a1.chem.py) (12 theorems; `--sorries` lists
none; 4 rest on the `given` hypotheses of their conditional theorems). Exact run results are in
section 7.

**Status: `reduced`, `strict_closed = false`.** The two-mathematical branch theorems of F2 are
sound and their analytic inputs are repo theorems with no open mathematics inside the domain (up to
three directions). Six of the twelve joins have a checked mathematical core, in this program; the
other six, and the execution half of the first six, are the **model-to-code interface** — statements
about which Python object is passed to which function and whether a Python body computes a stated
formula. Chemlean has no rule of proof for that interface, so no strict closure is claimed. The
obstruction is stated exactly in section 5. The *universal* reading of the child ("for every exact
start") is false; the counterexample is in section 6. The branch reading, which is the one F2
carries, is not refuted.

## 0. The exact child, and the two readings

A start is exact when the masses, `G`, the places and the velocities are exact fractions, the masses
and `G` are positive, and no two places coincide; the repository's hit size `d > 0` is exact. The
method is `any_start.what_happens_to` and its walk is `settled_by._walk`.

The child's sentence has two readings.

- **Universal reading (FALSE).** "For every exact start, the method returns a finite HIT or
  positive-speed-escape witness." Refuted by the exact rational mirror start of section 6: its
  answer is `stay, final`, every gap stays above `1/10 m`, and its energy is `-1/4 - sqrt 2 < 0`.
  It neither hits nor escapes. So the child cannot mean every start.
- **Branch reading (the exact child of F, and the one proved here).** On the branch where a start
  HITs or has a positive-speed escape, the method returns a finite witness of a fact about that
  branch: a pair and a time for HIT, or a leaver and a positive speed it keeps for ESC. This is the
  reading used by the sibling F3, which begins "on rational zero-energy starts **not already HIT or
  positive-speed ESC**". It is also the wording of `general_theorem.a_hit_or_a_leaver_with_speed_to
  _spare_is_always_found`, whose docstring says the two cases "are the statement, and not a claim
  that they cover every start."

The verdict below is for the branch reading. The universal reading is refuted separately.

## 1. Sources, and whether they were read

**Read this session, in this repository.** `LEAF_B.md` (the F tree and the D-to-Q note);
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) (the focused ranking, section 1);
[b4-x-integration-effective-f1](b4-x-integration-effective-f1.md) and
[b4-x-integration-f3-node](b4-x-integration-f3-node.md) (full);
[b4-f-foundations-three-kinds-and-search-joins](b4-f-foundations-three-kinds-and-search-joins.md)
(full); [b4-f-foundations-f3-clearance-of-parabolic-orbits](b4-f-foundations-f3-clearance-of-parabolic-orbits.md)
(full); [b4-t-termination-dovetail](b4-t-termination-dovetail.md) (the schedule and its model);
[b4-t-termination-eff-witness-verifiers](b4-t-termination-eff-witness-verifiers.md) (the total
witness checker, r11). Programs: `three_bodies/any_start.chem.py` (top, `_read`, `what_happens_to`,
`_fate`, `_search`, `ask`, `_one_that_leaves`, `_followed`, the tests' theorems);
`three_bodies/general_theorem.chem.py` (full); `three_bodies/settled_by.chem.py` (top, `_advance`,
`_walk`, `_settle`, the two `sorry` theorems at 640-670); `three_bodies/settled_by_proof.chem.py`
(top and the answer theorems `a_found_a_is_true`, `a_found_b_is_true`, `a_found_c_is_true`,
`every_start_is_settled`); `three_bodies/fact_what_settled_by_rests_on.chem.py` (full);
`three_bodies/the_method_ends_by_logic.chem.py` (full); `three_bodies/the_loner_is_found.chem.py`
(full); `three_bodies/for_ever_escapes.chem.py` (top and
`a_clean_escape_is_found_by_the_faster_solver`); `three_bodies/for_ever_parting.chem.py` (the
tests, `the_square_of_r_r_is_what_is_said`, `three_that_part_are_found_some_day`,
`a_leaver_of_a_loose_pair_is_found_some_day`); the tops of `tree_escapes_sooner.chem.py` and
`tree_pair_alone.chem.py` through the b4-f leaf.

**Quoted, not read.** Newton (1687): the law of gravitation, the modelling `given` of the whole
program, not a mathematical gap. Marchal and Saari 1976: named in the parent docstring for the
three-kinds classification; the parent says its papers were not read, and nothing here rests on
them. Chazy 1922, McGehee, Fenichel, Saari, Weierstrass, Painlevé: named in the b4 leaves, not read,
and not used. `b4-t-termination-dovetail` names Rogers and Sipser; not read; its schedule is
self-contained and this leaf only checks its arithmetic shadow.

No float is used as proof. Every number in the program is an exact integer or `Fraction`.

## 2. Words, and the two witness formats

Fix an exact valid start `x`, exact `G > 0`, masses `> 0`, and hit size `d > 0`.

- **HIT:** some pair's gap is at most `d` at a finite time. **NOHIT** is its negation.
- **ESC:** no hit, and one body's distance from the centre of the other pair has a positive limit
  speed; in the repository's numerical form, past some time `R' >= w > 0` and the other pair is
  within a size `A`. This is the "clean escape" of `for_ever_escapes.chem.py` top. The two are
  exclusive: ESC contains "no hit", so HIT and ESC cannot both hold.
- **Residual:** neither. F3 owns this branch; F2 does not claim it.
- **HIT witness:** a pair `(i, j)` and a finite time `t`, with the certified enclosure of the gap
  at `t` at most `d` times `1 + 1/100` (the repository's reporting convention) or a whole-history
  certificate `never_this_near`. The finite witness is the pair and time; the clearance form is the
  one F3 sharpens.
- **ESC witness:** a leaver `k`, a finite time `T`, and a positive speed `w` that `k` keeps from
  `T` on, together with the pair size `A` that the test used (`for_ever_parting.leaves_sooner`
  returns `w`; `leaves_a_loose_pair` returns a `w` too, with the pair growing at most linearly).

Both witnesses are finite strings over a finite alphabet: a fixed number of indices and exact
rationals. That is the "common certificate length" object: both formats can be placed in one
shortlex enumeration and checked in finitely many exact operations.

## 3. The branch theorems of F2

**Theorem H (HIT branch).** Let `x` be an exact start in at most three directions. If a pair's gap
is at most `d` at some finite time `T0`, then the default method (`first=False`) ends with the
answer `hit` for that pair at a finite time. The finite witness is the pair and the reported time,
and the certified gap there is at most `d (1 + 1/100)`, the repository's reporting convention; the
event witnessed is the exact hit at `T0`.

*Proof.* Choose `T > T0`. `settled_by_proof.every_start_is_settled` gives exactly one of A, B, C
for `(x, T, d)`:

- **A:** two named bodies are within `d (1 + 1/100)` at a time up to `T`; that is the HIT witness
  (`a_found_a_is_true`). Done.
- **C:** no two came within `d` from `0` to `T` (`a_found_c_is_true`), contradicting the hit at
  `T0 < T`. So C cannot be the answer.
- **B:** one body leaves for good, "until the other two hit" (`a_found_b_is_true`). B itself does
  not exclude the later hit. In `any_start._search`, after `gone` is set, the walk does not stop
  unless `never_this_near` returns a value; that return is a whole-history certificate that the
  pair never comes within `d` (`never_this_near`, and F3's `a_spin_floor_above_the_threshold_clears_d`
  for the clearance form). Since the pair does hit at `T0`, no such certificate exists, so `ask`
  returns `None`, `_walk` continues, and `_advance` reports the hit at the step that contains
  `T0`.

The step that contains `T0` is not missed: `_advance` takes the certified lower bound of every gap
over the whole step (not only its ends); a step containing a moment of gap `<= d` therefore fails
the "clear" test, and the end-and-halving rule either reports A or shortens the step, never passing
the moment (`settled_by.chem.py` top, "How a distance is bounded during a step"; `_advance` lines
193-224). The answers that could end the walk before the hit are excluded by the same checked
theorems: `_least_for_ever` returns `stay` only when
`fact_stay_is_true.stay_is_true` says no two ever hit, and `part` is `what_is_final_is_true`'s
"no two ever hit" (`general_theorem.what_is_final_is_true`); both are impossible for a start that
hits. QED, with the step/no-miss property and the "B does not stop" composition the two read
joins S2 and A1 of section 4.

**Theorem E (ESC branch).** Let `x` be an exact start. If `x` has a clean escape with limit speed
`v > 0`, then the method ends with a `leaves` witness: a leaver `k`, a time `T`, and a speed
`w > 0` that `k` keeps from `T` on.

*Proof.* By the case classification of the escape: at `E > 0` the kinds 2 and 3 of
`above_zero_energy_someone_leaves` each have a body with speed to spare; at `E < 0` a positive-speed
escape forces the remaining pair's energy to be negative once the leaver is far enough (the Jacobi
split, as in F3's Claim D), so the pair is bound; at `E = 0` the `q > 0` branch is empty by F3's
Claim D; in every case the leaver is one of the two tested kinds.

1. **A positive limit speed gives a positive floor.** From `R' -> v > 0`, past some time
   `R' >= v - e` with `e < v`, hence `R' > 0` (the program's
   `a_positive_limit_speed_leaves_a_positive_floor`). This is the number `w` (or `w = R'(1-e)`
   for the loose-pair test).
2. **The test holds with room from a named time.** For the bound-pair kind,
   `for_ever_escapes.the_test_holds_from_some_time_on` gives the margin; for the loose-pair kind,
   `for_ever_parting.a_leaver_of_a_loose_pair_is_found_some_day` gives it. Both are about the exact
   motion, not a solver.
3. **A sample is taken after that time, with bounds tight enough.** `settled_by._walk` asks after
   every fourth step and at the horizon; `for_ever_time.steps_reach_every_time_when_the_floor_is
   _given` and `settled_by_proof.few_steps_pass_any_time` make the walk reach the window;
   `settled_by_proof.enough_bits_keep_every_error_below_any_margin` makes the bounds tighter than
   the margin; `the_loner_is_found.a_test_that_holds_with_room_is_said_by_bounds_that_are_tight
   _enough` turns a true margin into a yes of the test. The program's W4 checks the sample-existence
   logic and W6 the loner inequality `(d - eps)^2 > 4 (r + eps)^2`.
4. **`loner` names the right body.** `the_loner_is_found.loner_names_the_leaver_of_a_bound_pair`
   and `..._of_a_loose_pair` prove `4 (r + eps)^2 < (d - eps)^2` from the gap, for both kinds.
5. `_one_that_leaves` returns `{"leaver": k, "speed": w}`; that record is the finite witness. QED,
   with the code-reading joins S1, S3, A1, A3, E1.

Two cautions are part of the statement, not a weakening. First, the HIT witness uses the
repository's `1 + 1/100` reporting margin: an exact hit is always witnessed, but the report itself
may be a near-hit rather than a gap exactly `<= d`. Second, an ESC witness does **not** certify
`NOHIT`: the pair may still hit later. `for_ever_parting.leaves_a_loose_pair` says "one leaves for
good, unless two of them hit"; `fact_zero_one_leaves` assumes no hit. F2 returns the escape fact
only; clearance is F3's comparison `m(x) > d`. This is the same correction as
[b4-f-foundations-f3-clearance-of-parabolic-orbits](b4-f-foundations-f3-clearance-of-parabolic-orbits.md)
section 6, and the child is read that way.

## 4. The twelve joins, with their status

The residual names twelve. The following is the exact ledger; "checked" means a theorem of the
program or of a named repo file, with no `sorry`; "read" means a statement about the Python code
that chemlean cannot express.

| ID | Join | Category | Status |
| --- | --- | --- | --- |
| S1 | `ask` computes `now = run.now()` once and passes it to every test; the tests are functions of those bounds and the fixed start, never of the true state (`any_start.chem.py:210-226`) | search semantics | **read** (J18.1) |
| S2 | A hit at `T0` is not missed: `_advance` bounds every gap over the whole step, so a step containing a gap `<= d` is not clear, and the end-and-halving rule reports A or shortens without skipping the moment (`settled_by.py` top and `_advance`) | search semantics | **read** + validated flow; the arithmetic of "not clear" is code |
| S3 | One `near` is passed to the hit, stay and clearance tests; `close = near / length` is the run unit (`any_start._search`, `settled_by._walk`) | search semantics | **read**; the unit conversion is checked in the b4-f leaf B3 |
| S4 | The walk samples after every fourth step and at the horizon, so a test that holds from `T_K` is asked at a sample at or after `T_K` (`settled_by._walk:326-334`; `few_steps_pass_any_time`) | search semantics | **read**; sample-existence checked here (`a_test_that_holds...`) |
| C1 | Both witness formats are finite strings over a finite alphabet, and a total checker makes finitely many exact operations on them (r11 of `b4-t-termination-eff-witness-verifiers`) | common certificate length | **read** format; the count `E(s) = 2^(s+1) - 1` checked here |
| C2 | The common dovetail over stage `s = max(j, abs(w), t_j(x,w))` halts iff some witness accepts, at the least such stage; a failed branch delays no other (`b4-t-termination-dovetail` Lemma 1, Theorem 1) | common certificate length | **read** model; the schedule checked here for every monotone predicate on a small shape |
| A1 | `ask` returns only `part`, `leaves` (with and without `final`), `hit`, `together`, and the answer table is exactly the report; after a hit the answer is a hit (`general_theorem.by_any_time...`, "joined by reading") | answer/kind naming | **read** |
| A2 | `hit` is the HIT kind; `leaves` with a positive speed is the ESC kind; HIT and ESC are exclusive; the other names are the residual/other kinds | answer/kind naming | partition and injectivity **checked here**; the name-to-string table read |
| A3 | `loner` names the right body from `4 (r + eps)^2 < (d - eps)^2`, for a bound pair and for a loose pair | answer/kind naming | inequality **checked here**; that the code squares arrows rather than lengths is read |
| L1 | `R'' = j^2/R^3 + Y''.N`, `j^2 = |Y x Y'|^2 = R^2(|Y'|^2 - R'^2)`, and the naming `Y''.N = -g` | vector Lagrange identity | **checked here** (scalars and four exact states); the code's use is E1 |
| E1 | Each named test (`all_part`, `leaves_sooner`, `leaves_a_loose_pair`, `never_this_near`, `loner`) is passed the bound object and computes the formula its theorem states; the solver's bounds are the `w` of the test (`for_ever_escapes` part 4; `the_loner_is_found` top; `settled_by` top) | execution/specification | **read** |
| E2 | The solver's bounds hold the true motion and `run.clock()` is the time it speaks of (rounding down by less than `2^-64`) | execution/specification | **read** for at most three directions (from `for_ever_step`); a `sorry` only outside the domain, in `fact_what_settled_by_rests_on` |

Six IDs (S4, C1, C2, A2, A3, L1) have a checked mathematical shadow, which the program proves.
Every one of the twelve still has a **code half**: the identification of a Python call site with the
abstract object of its theorem. That is the interface of section 5.

## 5. The precise blockers

**B1. The execution/specification interface is not a chemlean sentence.** Each of S1, S3, A1, A3,
E1, E2 (and the code half of C1, C2) is a proposition of the form *"the Python function `f` at call
site `s` is passed the object `o`"*, or *"the Python body computes the formula `F`"*. Chemlean
checks `@theorem` claims about its own `unknown` quantities and operations. It has no theory of
Python: it neither parses `any_start._search` nor reasons about what `run.now()` returns. There is
no rule of proof that turns a code reading into a checked sentence. `b4-f-foundations-three-kinds
-and-search-joins.md` section 6 states the same obstruction for the same joins and identifies the
only fix: a new **model-to-code adequacy rule**, which per `CLAUDE.md` belongs in chemlean with its
part in `certificates.py`, its tests and an ADR, as a pull request. No such rule exists. So F2
cannot be strictly closed in chemlean as the prover stands; the residual text says "code/read
joins" for exactly this reason. This is a precise obstruction, not a missing mathematical step, and
it is not removed by any amount of further algebra in this leaf.

**B2. F2 inherits the validated-flow interface from F1.** The HIT witness is a certified enclosure
of the state at a finite time; the ESC witness is a certified enclosure of the leaver's rate and the
pair's size. Both need the solver's bounds to hold the true motion and the exact time arithmetic.
For starts in at most three directions this is shown in `for_ever_step`/`proof_of_the_ellipsoid` and
read in `fact_what_settled_by_rests_on` (S2, E2); `settled_by` itself carries the two theorems
`the_motion_goes_on_until_two_bodies_meet` and `b_is_for_ever_as_the_test_says` on `sorry` because
it does not load the file that shows them, and the latter's `sorry` for four or more directions is
outside the repository's domain (`any_start._read` refuses more than three directions). So F2's
witnesses are conditional on F1's enclosure interface, not independent of it. F1 is itself
`proved-conditional` with five named sorries ([b4-x-integration-effective-f1](b4-x-integration-effective-f1.md)),
none of which this leaf can close.

**B3. The HIT no-miss property is not a single theorem.** S2 combines three things: the validated
lower bound over a step, the end-and-halving rule, and the `if shortened: run.next = ...` jump. The
docstring of `settled_by` argues it, and `settled_by_proof` proves the A/B/C answer is always given
and true, but the exact statement "the walk misses no moment at which a gap is `<= d`" is assembled
across the code and the validated step, and its code half is B1. The mathematical part — a step that
is not clear cannot contain a moment of gap `<= d` — is the checked `the_true_distance_is_at_least
_255_256_of_the_root_of_least` in `settled_by`; the rest is reading.

Beyond these, no mathematical gap in F2's branch is known. The specific analytic theorems it needs
— `for_ever_escapes.the_test_holds_from_some_time_on`, `a_try_comes_within_four_steps`,
`for_ever_parting.a_leaver_of_a_loose_pair_is_found_some_day`,
`settled_by_proof.few_steps_pass_any_time`, `enough_bits_keep_every_error_below_any_margin`,
`for_ever_time.steps_reach_every_time_when_the_floor_is_given`, and the two loner theorems — are
`sorry`-free. The nearest `sorry` is `for_ever_time.a_motion_ends_only_in_a_collision` (Weierstrass
plus Painlevé), and the cited `steps_reach_every_time_when_the_floor_is_given` says in its own
docstring that it does not call it: in F2's branch the motion is given and the floor is `d`.
`for_ever_escapes.chem.py` and `for_ever_parting.chem.py` contain no `sorry` at all.

## 6. The universal reading is false: the mirror start

The exact start of `any_start.a_mirror_is_answered_for_ever_if_the_bodies_are_small_enough`:

    masses       1, 1, 1
    places      (1,0,0), (-1,0,0), (0,0,1)
    velocities  (0,1/2,0), (0,-1/2,0), (0,0,0)
    G = 1, d = 1/100 m

It is valid: three positive masses, three distinct places. Its kinetic energy is
`T = (1/2)(1/4 + 1/4 + 0) = 1/4`. Its pair gaps are `2`, `sqrt 2`, `sqrt 2`, so
`U = 1/2 + 1/sqrt 2 + 1/sqrt 2 = 1/2 + sqrt 2`, and `E = 1/4 - 1/2 - sqrt 2 = -1/4 - sqrt 2 < 0`
(checked exactly in the program, with `s = sqrt 2 > 0`). The checked theorem reports `stay`,
`final`, `steps = 0`, `least = 1/10 m`: every gap stays above `1/10 m` for ever and no two ever hit,
so the start is not HIT; and the motion is bounded, so it is not ESC. The method returns no HIT or
positive-speed-escape witness at all.

So "for every exact start the method returns such a witness" is false. The branch reading of
section 0 is the only true one, and it is the one the parent F uses. This also shows that the
residual's twelve joins cannot be a completeness proof for all starts: coverage of the residual
belongs to F3 and to D/T3, not to F2.

## 7. Checks (exact; no float)

```sh
uv run chemlean           three_bodies/leaves/b6-focus-f-f2-a1.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-f-f2-a1.chem.py
uv run ruff check         three_bodies/leaves/b6-focus-f-f2-a1.chem.py
uv run ruff format --check three_bodies/leaves/b6-focus-f-f2-a1.chem.py
```

Results:

```
F2 finite witness: common length checked; schedule checked for 4096 predicates
HIT and ESC names are exclusive; Lagrange identity holds at 4 exact states
mirror start has energy -1/4 - sqrt 2 < 0
ok (12 theorems; resting 4 on assumptions)
```

`--sorries` prints no `to show:` entry. `ruff check` passes and `ruff format --check` reports the
file already formatted. `--evidence` shows that eight theorems rest on nothing but their own
numbers, and four rest on the `given` hypotheses of their conditional theorems
(`the_loner_gap_inequality_is_exact`, `a_far_body_distance_has_no_across_part_in_its_rate`,
`the_spin_squared_is_R_squared_times_the_across_speed_squared`,
`a_positive_limit_speed_leaves_a_positive_floor`). Those four are conditioned on exactly the
hypotheses their statements name, not on a gap.

**Shown, machine:** the two-letter witness count for length at most `s` and its shortlex order; the
common dovetail schedule for all `4^6` monotone acceptance predicates on the shape `N = 2`,
`|w| <= 1`, stages `1..3`; the exclusivity and injectivity of the HIT and ESC names; the sample
existence for a test that holds from a named time; the positive-floor arithmetic of a positive limit
speed; the vector Lagrange identity as scalars and at four exact rational states; the loner gap
inequality; the mirror start's validity and negative energy.
**Shown, hand:** Theorem H and Theorem E of section 3, from the named repo theorems and the twelve
joins. **Not done:** the code half of any join (B1); the validated-flow interface (B2); a single
theorem for the no-miss property (B3); and no assembly into `general_theorem.chem.py`.

## 8. What is not claimed, and what changed

- No node or parent is closed. `strict_closed = false` because six joins are pure reading and six
  more have a read half; no amount of exact algebra in this file can turn a statement about Python
  code into a chemlean theorem.
- F2 is not a completeness statement: the mirror start, and every bounded negative-energy start,
  has neither witness. F3 owns that branch.
- The ESC witness is not a `NOHIT` certificate; it is one fact, and the pair clearance is F3's
  `m(x) > d`.
- No claim is weakened. Theorem H keeps the repository's `1 + 1/100` reporting convention rather
  than pretending the report is an exact hit; Theorem E keeps both the bound-pair and the loose-pair
  kinds and the `E < 0`, `E = 0`, `E > 0` cases. The exact wording "return a finite HIT or
  positive-speed-escape witness" is not replaced by a nearby weaker statement.
- The universal reading is refuted, not silently dropped; section 6 names the exact start.
