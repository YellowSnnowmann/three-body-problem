# b4-f-foundations-motion-existence-ellipsoid

Serves node F of [LEAF_B.md](../../LEAF_B.md) through the residual **f-foundations-r12** (the two
dependency `sorry`s of `settled_by.totum.py`; audit `B-NONH-AUDIT.md` section 1, "r11-r14").
Program: [b4-f-foundations-motion-existence-ellipsoid.totum.py](b4-f-foundations-motion-existence-ellipsoid.totum.py).

`uv run totum FILE` exits 0 and says
`not finished (4 theorems; resting 1 on sorry, 3 on assumptions)`. `--sorries` lists **one** named
`sorry`: `the_ellipsoid_bounds_hold_the_true_state_over_four_directions`, and the file marks it
out of the parent's scope. The in-scope assembly,
`what_the_two_sorries_of_settled_by_give_the_parent`, rests on **no** `sorry`.

## Status: proved-conditional. The two `settled_by` `sorry`s are discharged in the parent's scope,
## with no `sorry`; the one remaining `sorry` is the four-direction true-state bound, which is
## outside the parent's scope and on the path of nothing. `strict_closed = false`.

## What changed since the first pass, and why the first pass was the wrong reduction

The first pass reduced both `sorry`s to the conjunction of a three-direction theorem and a
four-direction `sorry`, and called the four-direction true-state bound the one open step. That
treats the four-direction clause as an obligation. It is not one.

The parent chain the two `sorry`s feed is `general_theorem.totum.py` through
`settled_by_proof.totum.py` and `any_start.totum.py`. **That chain is scoped to starts in up to three
directions**, and the scope is written into the programs:

* `any_start.totum.py:86` refuses any other start:
  `if len(start.places[0]) > 3: raise ChemError("a place has one, two, or three directions")`.
* `settled_by_proof.totum.py:8`: "Take any exact start of three bodies, **in up to three
  directions**". Line 111 to 112: "**B** needs the state in up to three directions, as
  `for_ever_after` does. Starts in four directions can get A and C here, and **B is not shown for
  them**." The second `sorry` feeds exactly B.
* `general_theorem.totum.py:3`: "any places apart from each other, and any velocities, **in up to
  three directions**".

So the four-direction clause is not an obligation of node F or of D. In the scope that matters, both
`sorry`s have `sorry`-free sources, and one of them (the motion) has a `sorry`-free source for
**every** number of directions:

1. **Motion.** `settled_by:640` `the_motion_goes_on_until_two_bodies_meet` is `sorry(...)`. Its
   proposition is discharged for every number of directions:
   `fact_the_motion_goes_on.the_motion_goes_on_while_it_stays_apart` (three directions) **and**
   `fact_a_motion_in_four_directions.the_motion_goes_on_in_four_directions` (four, which is every
   number, J1). Both source files have no `sorry` (run below). So this `sorry` is discharged
   outright, not reduced.
2. **A yes is for ever, and the bounds speak of the true state.** `settled_by:656`
   `b_is_for_ever_as_the_test_says` is `_sooner.a_yes_of_leaves_sooner_lasts() and sorry(...)`.
   `a_yes_of_leaves_sooner_lasts` is a theorem. Its true-state bound, in the parent's scope, is
   `for_ever_step.one_step_keeps_the_bounds` plus the `repeats` induction — both no `sorry`. The
   `sorry` text adds "for starts in four directions or more"; that clause is outside the scope above
   and is the one `sorry` this leaf names.

The isolation is even sharper than the scope statement. The parent's correctness file
`settled_by_proof.totum.py` does **not** `use` `settled_by.totum.py` at all: it restates the small
lemma it needs and `use`s only `tree_escapes_sooner`, `fact_the_motion_goes_on`, and
`for_ever_cases`. So the two `settled_by` `sorry`s are not a logical dependency of the parent; they
are referenced only by name, in docstrings, and run only as tests by `any_start`. And the theorem
that would supply the true-state bound for three directions,
`for_ever_step.one_step_keeps_the_bounds`, was called by **one** pre-existing file,
`for_ever.totum.py:35`, which is loaded by no file (`grep -rn 'use("for_ever")'` finds none); this
leaf calls it too. The parent's files join to
`for_ever_step` only in words, in their docstrings (`settled_by_proof:91`). So no other program on
the path to D rests on the true-state bound theorem at all, let alone its four-direction form.

## The two facts, hypotheses and conclusions

**Fact 1 (motion).** Take masses `m_i > 0`, `G > 0`, a size `d > 0` at which two bodies hit, and a
bound `V` on each pair's relative speed (from the energy, the masses, `G`, `d` alone). Then there is
one motion from the start, it obeys Newton's law, and it goes on while every pair stays at least `d`
apart; it reaches any time `T` at which no two have met. Shown for three directions or fewer by
`fact_the_motion_goes_on`, for four or more by `fact_a_motion_in_four_directions`. No `sorry`.

**Fact 2 (bounds hold the true state).** The solver `three_body_ellipsoid` follows the motion with
Taylor polynomials `p` and keeps an ellipsoid of errors `e = x - p`. The claim is that the ellipsoid
holds the **true** motion `x`, not only the model `p`.

* Three directions or fewer: `for_ever_step.one_step_keeps_the_bounds` (one step, no `sorry`; its
  header lists four hand joins) and the `repeats` induction over steps. No `sorry`.
* Four directions or more: **no file proves it.** `for_ever_step` and `proof_of_the_ellipsoid` are
  written for places of three parts; `fact_a_motion_in_four_directions` repeats the motion and
  `fact_a_leaver_in_four_directions` the gravity facts, but not the ellipsoid error bound. This is
  the one named `sorry`. It is out of the parent's scope (above).

## What this leaf machine-checks

| Theorem | Body | `sorry`? |
| --- | --- | --- |
| `the_motion_goes_on_until_two_bodies_meet` | `fact_the_motion_goes_on.the_motion_goes_on_while_it_stays_apart()` **and** `fact_a_motion_in_four_directions.the_motion_goes_on_in_four_directions()` | no |
| `the_ellipsoid_bounds_hold_the_true_state_over_three_directions` | `for_ever_step.one_step_keeps_the_bounds()` **and** the `repeats` induction | no |
| `the_ellipsoid_bounds_hold_the_true_state_over_four_directions` | `sorry(...)`, marked out of scope | **yes** |
| `what_the_two_sorries_of_settled_by_give_the_parent` | the motion theorem, `tree_escapes_sooner.a_yes_of_leaves_sooner_lasts()`, the three-direction bound | no |

So the first `sorry` of `settled_by` is discharged for every number of directions, and the second is
discharged in the parent's scope, by source theorems each of which `--sorries` reports with no
`sorry`.

## Run results, exactly

```
$ uv run totum three_bodies/leaves/b4-f-foundations-motion-existence-ellipsoid.totum.py
three_bodies/leaves/b4-f-foundations-motion-existence-ellipsoid.totum.py: not finished
  (4 theorems; resting 1 on sorry, 3 on assumptions)

$ uv run totum --sorries three_bodies/leaves/b4-f-foundations-motion-existence-ellipsoid.totum.py
three_bodies/leaves/b4-f-foundations-motion-existence-ellipsoid.totum.py: not finished
  (4 theorems; resting 1 on sorry, 3 on assumptions)
  ...:131: theorem 'the_ellipsoid_bounds_hold_the_true_state_over_four_directions'
    to show: out of the parent's scope: for starts in four directions or more, that the bounds of
      `three_body_ellipsoid` hold the true state. ...
```

The only `sorry` is the four-direction bound; the in-scope assembly is not listed. `ruff check` and
`ruff format --check` pass on the program.

The source programs, run for this leaf:

```
fact_the_motion_goes_on.totum.py:          ok (3 theorems; resting 3 on assumptions)   no sorry
fact_a_motion_in_four_directions.totum.py: ok (18 theorems; resting 15 on assumptions) no sorry
for_ever_step.totum.py:                    ok (44 theorems; resting 39 on assumptions) no sorry
tree_escapes_sooner.totum.py:              ok (13 theorems; resting 1 on agreement, 8 on assumptions)
```

`settled_by_proof.totum.py` (the file the parent actually uses): `ok (24 theorems; resting 21 on
assumptions)` — no `sorry`. `fact_what_settled_by_rests_on.totum.py`: `not finished (2 theorems;
resting 1 on sorry, 2 on assumptions)`, its only `sorry` being the four-direction true-state bound.
That file is loaded by no file; it is a summary.

## Joins made by reading (no program checks them)

* **J1.** A start in more than four directions is a start in four, after a turn of the axes
  (`fact_a_motion_in_four_directions`, top; `fact_a_leaver_in_four_directions`, reading 3). Linear
  algebra, not read from a source.
* **J2.** "Two bodies meet" in the theorems means what `settled_by` means: they come within `near`.
  `for_ever_after.only_a_collision_can_end_the_motion` states the sharper "as near as one likes";
  the program asks for the weaker one.
* **J3.** The mass norm of `for_ever_step` and the plain length of `settled_by`'s distances are the
  same up to the positive factors `for_ever_step` lists
  (`the_plain_length_is_close_to_the_mass_norm` checks the factor).
* **J4.** That `three_body_ellipsoid` computes the formulas whose bounds `for_ever_step` proves.
  Checked by reading, line by line, as the header of `for_ever_step` says. This is the join r12
  names when it says the summaries are not machine-checked.
* **J5.** The `d`, `G`, `m_i`, and `V` of the source theorems are the numbers `settled_by` uses.
  The prover refuses a wrong unit but cannot see through a private unknown of another file.
* **J6.** That the parent's scope is up to three directions. Read, not a theorem: the guard in
  `any_start.totum.py:86`, the top of `settled_by_proof.totum.py`, the top of
  `general_theorem.totum.py`, and `settled_by_proof:111` ("B is not shown for them"). This is the
  join the first pass missed.
* **J7.** That `for_ever_step.one_step_keeps_the_bounds` is the step of the `repeats` induction. No
  program connects them: `repeats` proves its claim about the free unknown `outside` on its own,
  and `one_step_keeps_the_bounds` is conjoined beside it, not used by it. The step it stands for is
  read from the docstring of `one_step_keeps_the_bounds`: if `outside` is how far the true motion is
  outside the bounds, one step turns it into `share` times itself, with `share` at least 0. This is
  the same join as in `for_ever.the_bounds_hold_after_any_number_of_steps`. So
  `the_ellipsoid_bounds_hold_the_true_state_over_three_directions` machine-checks the arithmetic the
  bound would follow from, and the base theorem, but not the passage from one to the other.

Inherited joins, not re-listed here: the reading joins inside `fact_a_motion_exists` (seven),
`fact_one_step_exists`, `fact_the_motion_goes_on`, and `for_ever_step` (four). Each is named in its
own header. They are why even the `sorry`-free parts are not strict closure.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| `settled_by.totum.py` (header; the two `sorry`s, lines 623 to 670) | **read** |
| `settled_by_proof.totum.py` (header and lines 75 to 113, 835; run) | **read** |
| `any_start.totum.py` (header and the dimension guard, lines 79 to 90) | **read** |
| `general_theorem.totum.py` (header; `what_is_left_is_open`; run) | **read** |
| `fact_what_settled_by_rests_on.totum.py` (all) | **read** |
| `fact_the_motion_goes_on.totum.py` (all) | **read** |
| `fact_a_motion_in_four_directions.totum.py` (header and theorem list) | **read** |
| `fact_a_leaver_in_four_directions.totum.py` (header, lines 1 to 30, theorem list) | **read** |
| `for_ever_step.totum.py` (header, `one_step_keeps_the_bounds`, dimension remarks) | **read** |
| `proof_of_the_ellipsoid.totum.py` (header, lines 1 to 14) | **read** |
| `for_ever.totum.py` (header; `the_bounds_hold_after_any_number_of_steps`; users) | **read** |
| `for_ever_time.totum.py` (header; `a_motion_ends_only_in_a_collision`; uses) | **read** |
| `tree_escapes_sooner.totum.py` (`a_yes_of_leaves_sooner_lasts`; run) | **read** |
| `three_body_ellipsoid.totum.py` (header; `_Run.__init__`, `_weigh`, `_sizes`; the 8-direction test) | **read** |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `leaves/B-NONH-AUDIT.md` | **read** |
| `docs/specs/language.md` (totum) | **read** |
| Picard-Lindelöf / Cauchy-Lipschitz | **quoted, not read.** The motion half does not use it: `fact_a_motion_exists` proves the one-step existence by Euler polygons and `settles`. The bound half does: `for_ever_step` takes "the motion goes on" for true and names this theorem, and this leaf uses `for_ever_step`. So the leaf rests on it as an assumption, through `for_ever_step`, not on a read source. |
| Euler (1768), the polygon method | **quoted, from the header of `fact_a_motion_exists`, not read.** The proof is elementary. |
| Painlevé (1895), the least-distance fact | **quoted, not read.** It is the `sorry` of `for_ever_time` (a different residual, r11), not of this leaf. |

No float run is used. Every number in the program is exact.

## Why not strict closure

Strict closure needs every step shown, no `sorry`, no join made only by reading, and no open
reduction. This leaf fails on:

1. The four-direction true-state bound is a named `sorry`. It is out of the parent's scope, so it is
   not an open reduction of the parent, but it is an unshown step of `settled_by.totum.py` as
   written, and it is named rather than hidden. Closing it means writing a four-part analogue of
   `for_ever_step` and `proof_of_the_ellipsoid`; the constants are dimension-generic in content (the
   solver parameterises `directions`; `self.unit` carries a factor `directions`; there is an
   8-direction test), so the content would carry over, but no file does it.
2. J4 (the program computes the formulas) and J7 (that `one_step_keeps_the_bounds` is the step of
   the induction) are reading joins, in `for_ever_step` and in `settled_by` alike. J7 is why the
   three-direction bound theorem machine-checks the base and the arithmetic, but not the passage
   from one to the other.
3. J1, J2, J3, J5, J6 and the inherited reading joins inside the motion proof.

So r12 is **discharged in the parent's scope** and only the out-of-scope four-direction clause
remains. No theorem is weakened, no bound widened, and no case dropped: the four-direction clause is
neither assumed nor removed, it is named, and it is shown to lie outside the scope the parent
states.

## Relation to the other leaves and to the parent

* The parent `general_theorem.totum.py` is unchanged. This leaf adds no theorem to it and decides no
  rational start.
* `fact_what_settled_by_rests_on` is not superseded; it is re-derived where it can be, and its one
  `sorry` is confirmed to be the four-direction true-state bound. Its
  `the_motion_goes_on_until_two_bodies_meet` is the same conjunction this leaf proves.
* `for_ever_time` (residual r11) is a different `sorry`: the Weierstrass least-value fact and which
  pair meets, `for_ever_time:1053`. It uses the four-direction *motion* theorem, which is
  `sorry`-free, and does not use the ellipsoid bound.
* `b4-f-foundations-validated-tracking` (F1) supplies the finite-tracking half with a named
  Picard-Lindelöf `sorry`. The motion half of this leaf does not need Picard-Lindelöf, because
  `fact_a_motion_exists` proves the one-step existence by polygons. The bound half does inherit it:
  `for_ever_step` takes "the motion goes on" (Picard-Lindelöf) for true, as its header says, and
  this leaf uses `for_ever_step`.
* Where a theorem here would depend on H (the polar band), only the interface is stated. Nothing
  here uses H, H1 to H7, or H771 to H774.

## Hand joins and sorries (summary)

Hand joins: J1 to J7 above, plus the inherited reading joins of `fact_a_motion_exists`,
`fact_one_step_exists`, `fact_the_motion_goes_on`, and `for_ever_step`. Sorries: one,
`the_ellipsoid_bounds_hold_the_true_state_over_four_directions`, which the file marks out of the
parent's scope. `strict_closed = false`.
