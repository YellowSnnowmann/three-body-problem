# b4-f-foundations-three-kinds-and-search-joins

Serves the F and D-to-Q interfaces of [LEAF_B.md](../../../LEAF_B.md): the three-kinds theorem
`what_goes_on_for_ever_is_one_of_three_kinds` and the fate search of `any_start`. Covers the
inventory residuals **f-foundations-r17** (the joins at the top of
`fact_what_is_left.totum.py`, lines 39-48), **f-foundations-r18** (the joins of `any_start.totum.py`
lines 49-50, `the_loner_is_found.totum.py` and `for_ever_escapes.totum.py`) and **f-foundations-r19**
(the joins of `tree_escapes_sooner.totum.py` / `tree_pair_alone.totum.py`, lines 17-29), of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 1. Program:
[b4-f-foundations-three-kinds-and-search-joins.totum.py](b4-f-foundations-three-kinds-and-search-joins.totum.py).

The sibling leaf [b4-f-foundations-leaver-pair-return-joins](b4-f-foundations-leaver-pair-return-joins.md)
covers r15 and r16 the same way; this leaf covers the three residuals next to them.

**Status: proved-conditional.** The program has **no `sorry`**, and neither does anything it builds
on: `uv run totum --sorries` prints one `ok` line and no `to show:`. Every join that is algebra
or plain logic is a checked theorem A1-A5, B1-B4, C1-C5. What keeps `strict_closed = false` is not
a missing mathematical step: it is the **model-to-code reading** (which Python object a function is
passed, and the use-graph reading of J18.4), the modelling assumptions the parent already carries as
`given`s, and a few joins inherited from called parents that stay open in their own files. Section 6
lists all of them exactly. No node is closed.

## 0. The claim and the route

The three-kinds theorem says: with no hit and no one leaving with speed to spare, at `E < 0` the
motion is kind 1 (bounded), kind 2 (one leaves, speed tends to 0), or kind 3 (one goes out past
every size and returns each time); at `E = 0` all three part and the speeds tend to 0. The search
`any_start.what_happens_to` decides the fate of any exact start. Each rests on joins that no
program checks. This leaf states each join exactly and checks what is algebra.

The route is source-and-assembly: it does **not** reprove the algebra of the parent theorems, and
it does **not** touch the `E = 0` classification (F3, elsewhere). It decides no rational start. No
H dependency.

**Change from the previous attempt** (which named six `sorry`s): the previous attempt turned four
*read joins* into `sorry`s and left two analytic `sorry`s. Four corrections:

1. **Continuation is in the repo, checked.** `the_motion_goes_on_for_ever_under_a_positive_floor`
   calls `fact_the_motion_goes_on.the_motion_goes_on_while_it_stays_apart`, whose top says "no
   `sorry` is under it". It was a `sorry`; it is now a call to a checked theorem.
2. **The radial pull is a naming, not a gap** (A1'): the parent's `given` `R'' == j^2/R^3 - g`
   is A1 with `g := -(Y''.N)`. Checked.
3. **The code joins are joins by reading, not `sorry`s.** `any_start` and `tree_pair_alone` list
   exactly these at their tops as "joined by hand, by reading"; the parent `fact_what_is_left` has
   no `sorry` while listing its own joins. A `sorry` names an unshown *mathematical* step; a
   statement about which argument a Python function receives is not one.
4. **The 3000-digit condition is not in the served chain** (J18.4): the search and the general
   theorem reach the *faster* solver, which caps no digits. Correction of a claimed dependency.

## 1. r17. The joins at the top of `fact_what_is_left.totum.py`

The file lists five joins (its docstring, lines 39-48). Each is stated here and given a status.

### J17.1 The vector calculus behind `R''` and the spin of the far body

**Statement.** With `Y` the far body's place from the pair's middle, `N = Y/R`, `R = |Y|`,
`R' = Y.Y'/R`, `R''` the rate of `R'`, `j = |Y x Y'|` the spin per unit reduced mass, and `g` the
pull toward the pair's middle:

    R'' = j^2 / R^3 + Y''.N,   j^2 = |Y x Y'|^2 = R^2 (|Y'|^2 - R'^2),   Y''.N = -g.

**Proof (hand, checked).** Differentiate `R' = (Y.Y')/R`: `R'' = (|Y'|^2 + Y.Y'')/R - (Y.Y')^2/R^3`.
The Lagrange identity gives `j^2 = R^2(|Y'|^2 - R'^2)`, so `j^2/R^3 = (|Y'|^2 - R'^2)/R`. Adding
`Y''.N = (Y.Y'')/R` gives the first identity. The program proves the scalar core symbolically
(`a_far_body_distance_has_no_across_part_in_its_rate`,
`the_spin_squared_is_R_squared_times_the_across_speed_squared`) and checks all three identities at
four exact rational states (`the_vector_identity_holds_at_rational_samples`).

**The identification `Y''.N = -g` is a naming, not a gap.** A1' proves that A1's identity, with the
pull *named* `g = -(Y''.N)`, is exactly the `given` `R'' == j^2/R^3 - g` that the parent
`the_far_body_is_pulled_as_by_one_mass` starts from (its line `_acc == _j2 / _R**3 - _g`,
`fact_what_is_left.totum.py:372`). So the vector calculus is shown, and calling the radial
acceleration of the far body "the pull of the pair" is a definition. That this pull is (to within
`6 G M rho/R^3`) `G M/R^2` is the parent's checked `the_pull_of_the_pair_is_near_G_M_over_R_squared`,
whose hypotheses about the geometry of the pair are its own `given`s; it is Newton's law of
gravitation, the modelling assumption, held as a `given` and not a `sorry`. Newton (1687) is the
source; **not read here**; it is not a mathematical gap but the physical model the whole program
works in.

### J17.2 The unknowns of one theorem stand for the same quantity in the next

**Statement.** The `Phi` whose rate is taken in `a_far_body_that_goes_out_has_a_slowly_changing_energy`
is the `Phi` that `the_energy_of_a_far_body_settles` settles, with the same `K`, `C`, `R`, `R'`.

**Proof (checked).** The file uses one module-level `_phi = _w**2/2 - _K/_R + _C/(2*_R**2)`, so the
object is the same by construction. Its rate is `R' (R'' + K/R^2 - C/R^3)`, the `throughout` of
`a_far_body_that_goes_out_has_a_slowly_changing_energy`; `change` checks the derivative symbol
(`the_far_body_energy_has_the_rate_that_the_test_uses`). The same matching is used for
`C = 6 K rho + jm^2` and `K = G M`.

### J17.3 The far body is beyond each size from some time on, once it never turns back

**Statement.** If `R' >= 0` at every moment and `R(T) >= B`, then `R(t) >= B` for every `t >= T`.
With `R` unbounded above, for each `B` there is a time from which on `R >= B`.

**Proof (checked, plus a definitional step).** The monotone half is `lasts` with `never_falls =
[R >= B]`, `throughout = [R' >= 0]` (`a_far_body_that_never_turns_back_stays_above_a_passed_size`).
The other half is definitional: "`R` unbounded above" *means* for each `B` some time has `R > B`
(and `R' >= 0` then keeps it). The parent's `a_far_body_in_a_bounded_stretch_turns_back` is the
contrapositive.

### J17.4 The distance sets of `an_unbounded_size_is_unbounded_from_any_time` cover all t

**Statement.** For each time `t`, either `t <= T` or `t >= T`; with `q <= q0 + vm t` before `T`,
`q <= B` from `T` on, `T > 0`, `vm >= 0`, the size is at most `q0 + vm T + B` at every time.

**Proof (checked).** Cases on `t <= T`, joined into one claim over every `t`
(`the_two_cases_of_the_unbounded_size_cover_every_time`). The parent states the two cases apart;
this is the join that the two are all there are.

### J17.5 The split into three kinds is exhaustive (the E = 0 case is not touched here)

The parent's fifth join is "the order of the cases in `the_three_kinds_below_zero` and
`what_is_left_at_zero_energy`". Only its plain-logic core is checked here; the rest stays a read
join in the parent, and the `E = 0` case is F3, elsewhere.

**Statement (checked part).** The three alternatives — bounded; not bounded and eventually above
`L1`; not bounded and again at most `L1` — are a partition of the two yes-or-no facts (bounded,
never back), for every truth value of those two facts.

**Proof (checked).** `the_three_kinds_are_exhaustive` and `a_split_claim_covers_every_state` check
the partition over all four truth values. This is the same plain logic as the parent's
`the_split_is_by_plain_logic`.

**What is not checked here (a read join in the parent).** That the branches *are* kinds 1, 2, 3 in
`the_three_kinds_below_zero`, and the two-case split of `what_is_left_at_zero_energy`, are the
parent's own joins by reading (`the_three_kinds_below_zero`: "The join is by reading";
`what_is_left_at_zero_energy`: "The split ... is by reading"). The `E = 0` classification is F3 and
is not touched by this leaf (section 0). So this leaf supplies the exhaustive partition, not the
branch-to-kind naming or the `E = 0` case; those remain open in the parent's file.

## 2. r18. The joins of `any_start`, the loner, and `for_ever_escapes`

### J18.1 The tests are asked about the bounds that the steps give

**Statement.** Every test in `any_start._search.ask` is a function of `run.now()` — the bounds of
the last step — and of the fixed start, and never of the true state. In particular `_parting.all_part`,
`_one_that_leaves` (`_settled._sooner.leaves_sooner`, `_parting.leaves_a_loose_pair`) and
`_parting.never_this_near` all take `now`.

**Status: join by reading.** `any_start.totum.py:49-50` lists exactly this ("that the tests are asked
about the bounds that the steps give"). Read from the code: `what_happens_to` (lines 146-178) forms
`near` and the `_Watched` run once; `_search.ask` (lines 210-226) computes `now = run.now()` and
passes it to each test; the `_advance` hit test and the `stay`/`clearance` tests all read `run.now()`.
The earlier program named this `sorry` `bounds_of_the_steps`; it is a join by reading, as the parent
lists it, and is removed from the program. What the tests *rest on* is checked in their own files,
which the parent calls.

### J18.2 `size` means the same everywhere

**Statement.** One `near` is used by the hit test (`_advance` fires when a distance is at most
`near * 101/100`), by the clearance test (`never_this_near(..., near, ...)`), and by the `stay` test
(`_least_for_ever`, `least > near.value`). The run-unit value is `close = near / length`.

**Proof (unit conversion checked; the identity of the object is read).** With `close = near/length`
and `length > 0`, `x >= close` iff `x * length >= near`, and `x * length < near` implies `x < close`
(`a_run_unit_distance_past_close_is_past_near`, `a_distance_below_near_is_below_close`). That the
code passes one object to all three is read from `any_start.totum.py` (`_read` lines 79-95 forms the
one `near`; the hit test line 164, the `stay` test via `_least_for_ever` lines 111-123, `_search.ask`
lines 210-226). Read join, listed by the parent (`any_start.totum.py:50`); named `sorry` in the earlier
program, removed now.

### J18.3 The loner facts match the three leaving kinds

**Statement.** The three leaving kinds of `above_zero_energy_someone_leaves` are: all three part;
one leaves a bound pair; one leaves a loose pair. Kinds 2 and 3 use
`loner_names_the_leaver_of_a_bound_pair` (given `r <= A`, `R >= w t`, `d >= R - r`) and
`loner_names_the_leaver_of_a_loose_pair` (given `r <= v t/6`, `R >= v t`, `d >= R - r`), exactly
the facts of the kinds from `fact_someone_leaves.each_place_is_a_speed_times_time`.

**Proof (checked).** The naming inequality `4(r + eps)^2 < (d - eps)^2` follows from
`d - eps > 2(r + eps)`; the two named times give that gap
(`the_loner_inequality_follows_from_the_gap`,
`the_bound_pair_leaver_is_named_from_three_A_plus_eps_over_w`,
`the_loose_pair_leaver_is_named_from_six_eps_over_v`); the parent theorems are called again
(`the_two_loner_theorems_are_the_checked_ones`). The reading that the code's `loner` asks exactly
this formula is the parent's ("Joined by reading" at the top of `the_loner_is_found.totum.py`).

### J18.4 The 3000-digit condition is not in the served chain — a corrected dependency

**Statement.** `for_ever_escapes.every_clean_escape_is_found` is about the older solver `fate`
(`three_body_fates`), which works out the energy and its test with at most 3000 digits
(`for_ever_escapes.totum.py`, top, lines 12-17; `three_body_fates._enough` caps at 3000). So *that*
claim holds only where `2 c 10^-3000 < room`. There are escapes that need more.

**Finding (read from the `use` graph).** This condition is **not** needed by the search of
`any_start`, nor by the general theorem, which this leaf serves.

* `any_start` builds on `settled_by`, `the_tree`, `for_ever_parting`; those build, transitively, on
  `three_body_fates`, `tree_escapes_sooner`, `three_body_ellipsoid`, `tree_pair_alone`,
  `tree_two_pulls` — none of which uses `for_ever_escapes`.
* `for_ever_escapes.every_clean_escape_is_found` is called from **one** place: `for_ever.totum.py:85`.
* The general theorem calls the *faster* solver instead: `a_clean_escape_is_found_by_the_faster_solver`
  (`general_theorem.totum.py:190`), about `three_body_ellipsoid`/`settled_by`, whose own docstring
  says "The limit of 3000 digits is that of `fate`. `settled_by` has none, unless it is given a
  `budget`."

So the 3000-digit condition belongs to `for_ever.totum.py`'s theorem, not to any start the search or
the general theorem is asked about. The earlier program named it `sorry` `three_thousand_digits` as
if this leaf's claim rested on it; that over-claimed a dependency. The program keeps only the
checked arithmetic: **if** each number is within `c 10^-3000` of the truth and `2 c 10^-3000 < room`,
then a value above `room` is seen above 0
(`three_thousand_digits_are_enough_when_the_margin_beats_the_error`), which is
`the_test_passes_on_tight_bounds` with the floor `10^-3000`. Whether 3000 digits suffice for a
particular `fate` run is left to `for_ever.totum.py`'s leaf, and no start is decided here.

## 3. r19. The joins of `tree_escapes_sooner` / `tree_pair_alone`

`tree_escapes_sooner` says its hand joins are "the joins that `tree_pair_alone.totum.py` lists at its
top" (lines 17-29). Those are five items; each is stated here.

### J19.1 The names of each theorem are those of the next

**Statement.** `x` is `R - A`, `v` is `R'`, `a` is `R''` (`tree_pair_alone.totum.py:19`).

**Status: join by reading.** A naming convention across two files; checked by reading. No totum
theorem about two files' variable names is possible. Listed by reading, not a `sorry`.

### J19.2 The arm length

**Statement.** `R c_i r <= R |offset|`, so `D.u_i <= R d_i`, and
`|u_i|^2 = R^2 +- 2 D.(c_i q) + c_i^2 r^2`, with `o = c_i r < R`. So `d_i >= R - c_i r`.

**Proof (checked).** `tree_two_pulls.an_arm_is_this_long` gives `|D + q_i| >= R - |q_i|`, i.e.
`d_i >= R - c_i r`; the program calls it (`the_arm_length_and_energy_joins_are_checked`).

### J19.3 The energy split

**Statement.** `E = n |D'|^2/2 + mu |q'|^2/2` less the three pulls, with `|D'| >= |R'|` and
`|q'| r >= l`; `E` does not change.

**Proof (checked).** `tree_tide.the_energy_is_that_of_the_two_motions` is the split, called by the
program. That `E` is constant is `for_ever_after.the_energy_stays_the_same`, which the parent calls.

### J19.4 `v >= w` is what the test kept, and the spin rate bound

**Statement.** In `the_spin_of_the_pair_lasts`, `v >= w` is what the passed test keeps (the new one,
or `the_sooner_tests_last`); and `l' >= -2 G m3 r^2/(R - A)^3 >= -2 G m3 A^2/(R - A)^3`, from
`the_third_turns_the_pair_by_this` with `the_two_pulls_are_close` and `r < A`.

**Status.** The `v >= w` step is a join by reading (`tree_pair_alone.totum.py:25-27`); the spin rate
bound is checked in `tree_pair_alone` and called through
`the_two_extra_escape_tests_are_the_checked_ones`.

### J19.5 `K > G m1 m2 / A` puts the larger root below `A`

**Statement.** That `K` is above `G m1 m2 / A`, so that the larger root of `K x^2 - g x + s` is
below `A`, is the test itself.

**Proof (checked).** `the_pair_within_the_quadratic_is_within_g_over_K` shows `r <= g/K` from
`K r^2 - g r + s <= 0`, `K > 0`, `s >= 0`, `r >= 0`; the parent's
`the_spin_keeps_the_pair_within_the_larger_root` is the same step.

### The claim of (c): the tree pair escapes sooner

The two extra tests of `tree_escapes_sooner` say yes at the same states or **earlier** than the pair
test. The program checks the pointwise inequality that makes the each-on-its-own speed floor no
smaller (`the_each_on_its_own_speed_floor_is_no_smaller`) and the spin bound keeping the pair inside
`g/K` (`the_pair_within_the_quadratic_is_within_g_over_K`). The step from that pointwise "holds
where the pair test holds" to "the leaver is found no later" along a motion is a join by reading
(about how the test is run over the motion), not a checked theorem. The two extra tests are the
checked theorems of `tree_pair_alone` (`the_two_extra_escape_tests_are_the_checked_ones`).

## 4. Sources, and whether they were read

**Read this session, in this repo.** `fact_what_is_left.totum.py` (joins 39-48; sections 2 and the
`given` of `the_far_body_is_pulled_as_by_one_mass` line 372); `any_start.totum.py` (joins 49-50;
`_read`, `_least_for_ever`, `what_happens_to`, `_search`, `_one_that_leaves`); `the_loner_is_found.totum.py`
(full); `for_ever_escapes.totum.py` (top 1-22; `every_clean_escape_is_found` 995-1010;
`a_clean_escape_is_found_by_the_faster_solver` 1249-1282); `for_ever.totum.py:82-85`;
`general_theorem.totum.py` (imports 46-57; `each_kind_of_leaving_is_found` 148-200;
`what_goes_on_for_ever_is_one_of_three_kinds` 302-318; `what_is_left_is_open` 321-332);
`settled_by.totum.py` (imports 111-113); `three_body_fates.totum.py` (`_enough` 664-666, top 1-20);
`fact_the_motion_goes_on.totum.py` (full); `tree_escapes_sooner.totum.py` (top 1-43);
`tree_pair_alone.totum.py` (top 1-29, `the_pull_of_each_alone`, `the_spin_of_the_pair`);
`tree_two_pulls.totum.py` (`an_arm_is_this_long`); `tree_tide.totum.py`
(`the_energy_is_that_of_the_two_motions`); `LEAF_B.md`; `CONTINUE.md`; `leaves/README.md`;
`leaves/ROUND2.md`; `B-NONH-AUDIT.md` section 1; the sibling leaf
`b4-f-foundations-leaver-pair-return-joins.{md,chem.py}`.

**Quoted, not read.** Newton (1687): the law of gravitation, the modelling assumption of J17.1;
nothing rests on the text, only on the `given` the parent carries. Chazy (1922), Marchal and Saari
(1976): named in the parent's docstring for the three-kinds classification; the parent says its
papers were not read and nothing rests on them. Weierstrass, Painlevé, KAM / Siegel-Moser: named in
the task's strategy for the F2/D parent; **not read**, and nothing here rests on them — the
continuation uses the repo's own `fact_the_motion_goes_on`, not a citation.

**No float run is used as proof.** Every number in the program is exact.

## 5. The program, and exact run results

    uv run totum      three_bodies/leaves/b4-f-foundations-three-kinds-and-search-joins.totum.py
    uv run totum --sorries three_bodies/leaves/b4-f-foundations-three-kinds-and-search-joins.totum.py

Both print, exactly:

    three_bodies/leaves/b4-f-foundations-three-kinds-and-search-joins.totum.py:
      ok (22 theorems; resting 19 on assumptions)

`--sorries` lists **no** `to show:` entry: the program and everything it builds on have no `sorry`.
The 19 "on assumptions" are the `lasts` / `given` / `joined` start values and the `given`s of the
conditional theorems, as in the sibling leaf; `--evidence` names them. `ruff check` and
`ruff format --check` pass. Runtime about 95 s, most of it checking `tree_tide`, `tree_pair_alone`,
`fact_what_is_left` and `fact_the_motion_goes_on`.

## 6. What stays outside totum, and why (the obstruction)

`strict_closed = false` for the reasons below. Each is a join by reading, a modelling `given` the
parent already carries, or a join inherited from a called parent that stays open in that parent's
file. None is a missing mathematical step and none is a `sorry`.

- **Joins by reading in this leaf:** the definitional half of J17.3 ("`R` unbounded above" means
  for each `B` some time has `R > B`; the monotone half is the checked `lasts`); J18.1 (the tests
  read `run.now()`); J18.2 (one `near` is passed to all three tests; the unit conversion is
  checked); J18.4 (read from the use graph: the 3000-digit cap is not in the served chain); J19.1
  (the variable names); and the `v >= w` half of J19.4 (that `R' >= w` is what the passed test
  kept).
- **The physical `given` of J17.1** (`R'' == j^2/R^3 - g`): the modelling assumption (Newton's
  law), a hypothesis of the conditional theorems.
- **Inherited, and still open in their own files:** the `assumed each` of
  `fact_the_motion_goes_on.spans_reach_any_time` (listed by that file under "Joined by hand");
  `the_loner_is_found`'s code join (that `three_body_ellipsoid._Run.loner` computes the named
  formula); the joins `tree_pair_alone.totum.py` lists at its top; and `fact_what_is_left`'s
  branch-to-kind naming and `E = 0` split (J17.5).

Everything else the leaf states — A1-A5, B1-B4, C1-C5 — is a checked theorem with no `sorry`.

Each join by reading is a proposition of the form **"the Python function `f` at call site `s` is
passed the object `o`."** Totum checks `@theorem` claims, which are statements about `unknown`
quantities and the library's operations. Its logic has **no theory of Python programs**:
`any_start.totum.py` is a totum *program*, but its executable part (`what_happens_to`, `_search`,
`ask`) is ordinary Python that the prover neither parses nor reasons about. There is no rule of
proof that turns "the code passes `now` to `all_part`" into a checked sentence. So these joins
cannot be closed inside totum as it stands; they are read, exactly as the parent files read
theirs. Closing them would need a *new rule of proof* — a "model-to-code adequacy" rule — which per
`CLAUDE.md` belongs in totum, with its part in `certificates.py`, its tests and an ADR, as a pull
request; and no such rule exists. This is a precise obstruction, not an oversight: the residual
r17-r19 is the boundary between the checked mathematics and the Python model, and it is not a
mathematical gap.

The physical `given` of J17.1 (`R'' == j^2/R^3 - g`) is the modelling assumption (Newton's law); the
parent carries it as a `given`, and totum treats it as a hypothesis of the conditional theorems,
not as a `sorry`.

## 7. What is not claimed, and what changed from the previous attempt

- No rational start is decided. The `E = 0` classification and clearance (F3) are not touched.
- `strict_closed = false`: the joins by reading of section 6 remain, and they are not totum
  theorems. Everything the program *does* claim is checked, with no `sorry`.
- **Removed from the previous attempt**: the six named `sorry`s. `continuation` is now the checked
  `fact_the_motion_goes_on.the_motion_goes_on_while_it_stays_apart`; the radial pull is A1' (a
  naming plus the parent's `given`); the code and naming items (`bounds_of_the_steps`,
  `size_is_one_length`, `tree_pair_join_list`, `three_thousand_digits`) are joins by reading or an
  out-of-chain condition, as the parent files list them, not `sorry`s.
- **Corrected**: the 3000-digit condition is not a dependency of `any_start` or the general theorem
  (section J18.4); the earlier program claimed it was.
- No H dependency: nothing here needs the polar band.
