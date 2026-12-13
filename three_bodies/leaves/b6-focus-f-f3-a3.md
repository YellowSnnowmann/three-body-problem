# b6-focus-f-f3-a3: the F3 clearance child, a third independent pass

Independent Sonnet attempt 3/3 for the exact child **f3** of parent **F**
([LEAF_B.md](../../LEAF_B.md)). The parent routes each exact start to a finite witness or a
settled energy sign: exact sign and finite tracking, a hit or a positive-speed escape, and
zero-energy classification with clearance. The child is:

> On exact rational energy-zero starts that the parent has not resolved as a hit or as a
> positive-speed escape, decide clearance.

**Status: `reduced`, not proved. `strict_closed = false`.** This pass does four things. It
settles the child on the collinear homothetic slice exactly. It machine-checks the
mathematical content of the two verdict-layer read joins, F-a, F-b, F-c, leaving only the
model-to-code step. It **corrects** the inherited `no_bounded_orbit_at_zero_energy` join (the
split is collision / no-collision, not HIT / NOHIT). And it states the blocker of the child
precisely: the decision is a per-start reachability predicate, and the CLEAR side has no open
certificate at a parabolic state. It is not the upstream existence question r38/O1.

Program: [b6-focus-f-f3-a3.chem.py](b6-focus-f-f3-a3.chem.py) (11 theorems; `--sorries` lists
exactly the one open per-start decision).

## Joins made by reading, and sources

No program checks the following. Each is named where it is used.

- **J1 (the model-to-code step).** That the report `CP(x)` in `any_start.chem.py` prints the
  implication with the hypotheses of F-b, including not `ESC`, and that the code's `exit`
  reaches the fact. This is a statement about which Python object is passed to which test.
  Chemlean has no theory of Python programs, so it cannot be a theorem (the same obstruction
  as [b4-f-foundations-three-kinds-and-search-joins](b4-f-foundations-three-kinds-and-search-joins.md)
  section 6). The *mathematical* content is machine-checked here (section 2).
- **J2 (Theorem P attainment).** On a completely parabolic start the minimum gap is attained.
  Hand analysis (section 1, Lemma M); the prover cannot check a minimum over a half-line.
- **J3 (the homothetic ansatz).** That `x_i = s(t) a_i` solves Newton's equations for a
  central configuration `a` when `s'' = -kappa/s^2`, with `s(0) = 1`, `s'(0) = lambda`, and
  `s(t) = (1 + (3/2) lambda t)^(2/3)`. Read from
  [f3-exact-homothetic-clearance](f3-exact-homothetic-clearance.md); the instance arithmetic
  is checked here. The sign `s >= 1` for `lambda > 0` is checked as `s' = lambda/s^(1/2) > 0`
  with `s(0) = 1`.
- **J4 (the sharp E = 0 dichotomy).** At `E = 0`, a start with no collision and not `ESC` is
  completely parabolic. The proof splits on `P` bounded / `P` past every bound. This is F-b of
  `fact_what_is_left.chem.py`; the second case (`P` past every bound) is the positive-speed
  escape and is excluded; the first case,
  `fact_zero_all_part.if_P_is_bounded_all_three_part`, does **not** use `d` (its file top says
  so). So under not-`ESC` the first case needs only no collision. This is a hand re-scoping of
  a checked theorem, not a new proof (section 2).
- **J5 (the non-open obstruction).** That no finite open certificate decides clearance at a
  tie `m(x) = d` is Theorem T of
  [b4-f-foundations-rational-cp-and-pericentre](b4-f-foundations-rational-cp-and-pericentre.md)
  section 2d, proved given its definition of an open certificate. That no open certificate
  decides clearance at a *strict* clearing parabolic state rests on U1 and U2 of
  [f3-no-open-clearance-near-euler-cp](f3-no-open-clearance-near-euler-cp.md), which are open
  there. Only the tie case is used as proved here; the strict case is named as expected
  (section 6).
- **J6 (r37, r38 / O1).** The boundary tie and rational non-homothetic parabolic starts are
  read from the rational-cp leaf and [f3-cp-structure](f3-cp-structure.md); nothing here
  decides them.

**Sources, with read status.** Read this session, in this repo: the four named files
([b4-x-integration-effective-f1](b4-x-integration-effective-f1.md),
[b4-x-integration-f3-node](b4-x-integration-f3-node.md),
[b4-f-foundations-three-kinds-and-search-joins](b4-f-foundations-three-kinds-and-search-joins.md),
[b4-f-foundations-f3-clearance-of-parabolic-orbits](b4-f-foundations-f3-clearance-of-parabolic-orbits.md))
and their programs; [f3-cp-structure](f3-cp-structure.md);
[f3-no-open-clearance-near-euler-cp](f3-no-open-clearance-near-euler-cp.md);
[b4-f-foundations-rational-cp-and-pericentre](b4-f-foundations-rational-cp-and-pericentre.md)
(part A, sections 2a-2g); `fact_what_is_left.chem.py` (the zero-energy theorems and the
`if_P_is_bounded_all_three_part` call); `fact_zero_all_part.chem.py` (top);
`general_theorem.chem.py` (top and `what_is_left_is_open`); `LEAF_B.md`; `CONTINUE.md`.
**Quoted, not read:** Marchal and Saari 1976, Chazy 1922, McGehee 1974, Saari 1971, Fenichel,
Hirsch-Pugh-Shub (all named only where a cited leaf names them; nothing here rests on any).
No float is used as proof; every number in the program is exact.

## 0. The two readings of "not already HIT", and the child taken

Fix an exact rational start `x` with `G = 1`, masses above 0, `E = 0`, and a hit distance
`d > 0`. Write `g(t) = min_{i<j} r_ij(t)` and

    HIT(d):  some finite t has g(t) <= d;        CLEAR(d):  every t >= 0 has g(t) > d.
    m(x) = inf_{t >= 0} g(t).

For `d > 0`, `HIT(d)` and `CLEAR(d)` are exact complements: `CLEAR = ¬HIT` (section 5 of the
program). So "decide clearance" is the same as "decide whether some pair comes within `d` at
some finite time".

The phrase "not already HIT" has two readings.

- **Mathematical.** If the start is literally not `HIT(d)` — no gap ever `<= d` — then it
  clears by definition, and the child is vacuous. This is not the intended reading.
- **Procedural.** The parent's finite tracking has not produced a `HIT` witness at the point
  the child is asked. Then the child must decide the whole-future predicate `HIT(d)`. This is
  the reading taken. It is also why the child is not vacuous, and why it is not decided by a
  timeout (the collapsing homothetic family hits after any horizon,
  [b4-f-foundations-f3-clearance-of-parabolic-orbits](b4-f-foundations-f3-clearance-of-parabolic-orbits.md)
  section 6).

A precision note. "Not already HIT" is a property of the search at a moment, not of the start,
so it is not well defined as a set. The child's decision must not depend on the search budget.
I therefore take the class to be the *math* class "not resolved", and decide the whole-future
predicate on it. This is the same class on every run.

## 1. The exact object the child must decide

At `E = 0` split every start by its collision set.

- **A collision.** Some gap reaches `0` at a finite time. Then `m(x) = 0 <= d`, so the start
  is `HIT(d)`, and clearance fails. The minimum `0` is an infimum, not a value of the
  classical solution: the motion stops at the collision time, so `m(x)` is *not* attained on
  this branch. (This corrects an unqualified "attained" in the inherited residual list;
  attainment holds only on the next branch.)
- **No collision, not `ESC`.** By the sharp dichotomy J4, the start is completely parabolic:
  all `r_ij -> infinity`, and all speeds tend to `0`. Then `g` is continuous on `[0, inf)`
  with `g(t) -> infinity`, so by Lemma M below `m(x)` is attained at a finite time and
  `m(x) > 0`.

The two cases cover every start (collision or no collision). On the child's class, therefore,

    CLEAR(d)  <=>  (no collision) and (m(x) > d)  <=>  m(x) > d.

The last equivalence holds because `m(x) > d > 0` already forces no collision. So the child is
exactly:

> For an exact rational `E = 0` start with not `ESC`, decide whether `m(x) > d`, i.e. whether
> the trajectory ever has a gap at most `d` at a finite time.

This is a reachability predicate on the flow, not a comparison of conserved numbers.

**Lemma M (attainment).** Let `x` be completely parabolic. Then `g(t) = min over pairs r_ij(t)`
is continuous on `[0, inf)`, `g(t) -> infinity`, and its infimum `m(x)` is attained at a
finite time.

*Proof.* No collision keeps the three-body flow smooth on `[0, inf)`, so `g` is continuous.
Every pair tends to infinity, so `g(t) -> infinity`; choose `T` with `g(t) > g(0) + 1` for
`t > T`. Then `inf_{t>=0} g = min( min_{[0,T]} g, inf_{t>T} g )`, and
`inf_{t>T} g >= g(0) + 1 > g(0) >= min_{[0,T]} g`, so the infimum is `min_{[0,T]} g`, attained
on the compact interval. QED (hand, J2; the same as Lemma M of the rational-cp leaf).

A consequence used later: a **tail tie** (`inf = d`, not attained, all gaps `> d`) cannot occur
on the parabolic branch. So on the parabolic branch `m(x) = d` forces a genuine finite-time
equality `g(t*) = d`, which is a `HIT`.

## 2. The classification, and the two verdict-layer joins

The classification is F-b, plus the split of section 1. The program calls the three facts of
`fact_what_is_left.chem.py` (`the_zero_energy_facts_are_checked`):

- F-a `at_zero_energy_the_size_grows_for_ever`: `E = 0`, no collision, the largest distance
  tends to infinity.
- F-b `what_is_left_at_zero_energy`: the two-case split, with the escape case excluded by not
  `ESC`.
- F-c `at_zero_energy_all_three_part_and_the_speeds_tend_to_0`: the speeds tend to `0`.

`--sorries` on the program lists no gap under this theorem, and neither does
`fact_what_is_left` (its sibling leaf states the same). So the *mathematical* content of the
inherited residual `conditional_report_is_sound` and of F-a is machine-checked. What remains
is J1, the model-to-code reading that the report carries these hypotheses. That join cannot be
a chemlean theorem, exactly as
[b4-f-foundations-three-kinds-and-search-joins](b4-f-foundations-three-kinds-and-search-joins.md)
section 6 argues.

**A sharper true report.** F-b's docstring needs not `ESC` *and* no hit (in the `HIT(d)` sense)
because the escape case uses `d` for the spin bound. But under not `ESC`, the escape case does
not occur, and the surviving case `if_P_is_bounded_all_three_part` does not use `d` at all
(its file top says so). Hence the sharper true implication

    E = 0 and no collision and not ESC  =>  all three part and the speeds tend to 0.

This has a *weaker hypothesis* than the report's `NOHIT`, so it is a *stronger* implication,
not a weakening. It matters because it does not presuppose the clearance the child is trying
to decide. I state it here; the program does not machine-check the re-scoping (it is J4), only
the underlying F-b call.

## 3. Correction: the boundedness join is collision / no-collision, not HIT / NOHIT

The inherited residual `no_bounded_orbit_at_zero_energy` and node Claim B say: "At `E = 0`,
STAY is false for every exact start. Case HIT: no all-time solution. Case NOHIT: F-a makes the
size unbounded."

**The HIT case is wrong as stated.** `HIT(d)` with `d > 0` is *not* a collision. A start that
merely passes within `d` has a perfectly good all-time solution. The program checks an exact
rational counterexample (`a_hit_with_d_positive_keeps_the_all_time_solution`): masses `2, 1, 2`
at `-3, 0, 3`, velocities `-1, 0, 1`, have `E = 0` (`T = U = 2`); the gaps at `t = 0` are
`3, 3, 6`, all at most `d = 10`, so the start is `HIT(10)` at `t = 0`; and the outward
homothetic orbit has `s(t) = (1 + t/2)^(2/3) >= 1`, so it exists for all time. Thus
`HIT(d)` does **not** imply "no all-time solution".

**The correct split.** Let `A` be "the motion exists for all time" and `B` "bounded"; `STAY = A
and B`. The two true facts are:

    collision  =>  not A;        no collision  =>  not B   (F-a).

Each case kills one conjunct. Over every truth value of `(collision, A, B)` meeting both facts,
`not (A and B)` holds, and at least one value is met. The program checks this truth table
(`the_corrected_boundedness_split_covers_every_start`). So the *claim* "STAY is false at
`E = 0`" stands, but its join is collision / no-collision. The residual ID keeps its content
with the corrected split; only the word "HIT" is replaced by "collision".

## 4. The homothetic slice is decided, and the tie is nonempty at rational data

Let `a` be a collinear central configuration with centre `0` and `r_ij(0) > d`. Take the
outward homothetic start `x_i(0) = a_i`, `v_i(0) = lambda a_i`, `lambda > 0`, with `E = 0`.
By J3, `x_i(t) = s(t) a_i` with `s(t) = (1 + (3/2) lambda t)^(2/3)`. The base is `>= 1` and
the power `2/3 > 0`, so `s(t) >= 1` for all `t >= 0` (and `s' = lambda / s^(1/2) > 0`). Every
gap is `s(t) r_ij(0) >= r_ij(0)`, so

    m(x) = min_{i<j} r_ij(0),   attained at t = 0, and   CLEAR(d) <-> min r_ij(0) > d.

This is a single rational comparison, so **the child is decided on the whole homothetic
slice** of exact rational starts.

The program checks the exact instance `the_rational_homothetic_start_is_a_tie_at_gap_three`:
masses `2, 1, 2` at `-3, 0, 3`, velocities `-1, 0, 1` (`lambda = 1/3`), have `E = 0` and gaps
`3, 3, 6` at `t = 0`, so `m(x) = 3`. Hence at `d = 3` the start is `HIT` (gap `3 <= 3`) and
for every rational `d < 3` it clears. **The tie `m(x) = d` is attained at `t = 0` for exact
rational data.** This is the "trivial rational tie" of the rational-cp leaf (there at the
equal-mass data `d = 10`); it is not new, but it is load-bearing: a rule that decides
`m(x) > d` must carry the equality case, and cannot assume `m(x) != d`. A scaling argument
alone pins the fixed `d` only against a rational square ([b4-f-foundations-rational-cp-and-pericentre](b4-f-foundations-rational-cp-and-pericentre.md)
section 2f, R2), so the tie is not an isolated curiosity.

## 5. The spin-floor residual belongs to F2, and its checkable algebra

The inherited residual list includes "positive limiting / scattering spin floor". On the
child's class this is **vacuous**: the class excludes `ESC`, and a positive limiting spin is
needed only to clear the bound pair left behind by a positive-speed escape. The floor is the
`ESC` branch of the parent, i.e. F2, not f3. This is a scope fact, not a dropped case: the
`ESC` starts are handled by F2, whose obligation is the floor.

Its checkable algebra is in the program. At an `E = 0` escape the Jacobi split is
`0 = mu h + mu_R V^2/2 + Uc` with `Uc >= -m3 Mtot/Lam`; with `V >= w` and `Lam` beyond the
threshold this gives `mu h <= -mu_R w^2/2 + m3 Mtot/Lam < 0`, so the pair is bound
(`the_escape_forces_a_pair_energy_ceiling`, `the_pair_ceiling_is_negative_beyond_the_threshold`,
`the_pair_energy_is_negative_at_zero_energy_escape`). The gate-free clearance inequality
`p^2 > 2 q d^2 + 2 g d` clears `d` whatever the sign of the pair energy `q`
(`the_clearance_threshold_holds_for_any_sign_of_the_pair_energy` and its boundary complement
`the_clearance_threshold_rules_out_the_boundary`). What is **not** closed is the
floor `c_inf > 0` itself: by the angular-momentum split `L_tot = c + mu_R (R x R')`, the
limiting pair spin `c_inf = L_tot - mu_R b_inf` is the leaver's impact parameter times speed,
a scattering datum not fixed by `(E, L_tot, masses, d)`. That is F2's open statement, recorded
here, not decided.

## 6. The precise blocker: a per-start reachability predicate

By section 1 the child is: for a rational `E = 0` start with not `ESC`, decide `m(x) > d`.
By section 4 this is decided on the homothetic slice. Off it, the decision is the predicate

    R(x) = "some finite t has g(t) <= d"      (so CLEAR = not R).

`R` is a reachability predicate for a smooth flow: semidecidable in principle (`Sigma^0_1`),
with `CLEAR` its `Pi^0_1` complement. No finite exact test is known for `CLEAR` off the
homothetic slice. The obstruction is exact and has three parts.

1. **No open certificate at a tie.** At `m(x) = d`, Theorem T of
   [b4-f-foundations-rational-cp-and-pericentre](b4-f-foundations-rational-cp-and-pericentre.md)
   section 2d (proved given J5) shows that no relatively open set containing `x` is certified
   `CLEAR`, nor certified `HIT`: the scaled copies `x_lam` land on both sides of `d`. The tie
   is attained on rational data (section 4). So any method that decides by interval enclosure,
   Lipschitz box, or a cone condition with margin cannot decide the child at a rational tie.
2. **No open certificate at a strict clearing parabolic state (expected).** At a parabolic
   state the `CLEAR` set has no interior: every neighbourhood contains a state whose orbit
   comes within `d`. This is U1 + U2 of
   [f3-no-open-clearance-near-euler-cp](f3-no-open-clearance-near-euler-cp.md), which are open
   there. I use it only as the expected reason, not as a proved step; the proved part is
   item 1.
3. **Only exact closed forms survive.** The certificates that do work are non-open: a symmetry,
   or a closed-form orbit. On the child's class these decide the homothetic slice (section 4).
   No closed form is known for a rational start off it. Whether such a start even exists is
   r38 / O1 (open); whether, if it exists, its `m(x)` sits above or below the fixed `d` is the
   tie question r37 (open).

**Why this is not the upstream existence question.** The task forbids replacing the per-start
decision with an upstream existence question. The two are different predicates:

- r38 / O1 asks: does *some* rational non-homothetic parabolic `E = 0` start exist? This is a
  yes/no about a set. It evaluates nothing at the given `x`.
- The child asks, at the given `x`: is `m(x) > d`?

Knowing r38 / O1, either way, decides no particular start: an existence statement about a set
says nothing about a given member. Conversely, a per-start decision of *parabolic membership*
(`m(x) > 0`) for every rational `x` would settle r38 / O1, so the per-start object is at least
as strong. The child's fixed-`d` predicate `R(x)` is the same kind of per-start object and is
implied by neither answer to r38 / O1. So the child *strictly needs* the per-start predicate;
it is not a restatement of r38 / O1. This is the correction of the prior reduction, which
reduced the child *to* r38 / O1. The honest residual is the per-start predicate, whose only
known-decidable part is the homothetic slice.

The prior leaves' `f3_clearance_of_parabolic_orbits` said "equivalent to r38/O1 plus r37". That
is correct as a *sufficient route* (decide parabolic membership and the tie) but it is the
wrong shape for the child, which is per-start. I record both: the per-start predicate `R(x)`,
and the two open global facts that bracket it.

## 7. What is decided, and what stays open

Decided (machine-checked or hand-proved here):

- The child is decided on the collinear homothetic slice by the rational comparison
  `min r_ij(0) > d` (section 4).
- The tie `m(x) = d` is attained and realised by exact rational data (section 4).
- The two verdict-layer joins have their mathematical content machine-checked; only the
  model-to-code reading J1 remains (section 2).
- The boundedness join is corrected to collision / no-collision, with an exact rational
  counterexample to the HIT form and a checked truth table (section 3).
- The spin-floor residual is F2's, with its checkable algebra recorded (section 5).

Open, precisely:

1. **`R(x)` off the homothetic slice.** Decide, at an exact rational `E = 0` start with not
   `ESC`, whether some gap is at most `d` at a finite time. This is the child. Items 1-3 of
   section 6 are the obstruction. Not proved, not refuted.
2. **r38 / O1.** Whether a rational non-homothetic parabolic `E = 0` start exists. Open.
3. **r37.** Whether a rational tie `m(x) = d` exists with the minimum not at `t = 0`. Open.
4. **J1.** The model-to-code reading; unclosable in current chemlean (a new rule of proof is
   needed, per `CLAUDE.md`).

The child as literally worded ("decide clearance") is **not proved**. It is not refuted
either: I do not claim the per-start predicate is undecidable, only that no method is known
and the natural certificate families fail for the exact reasons of section 6.

## 8. Checks run (today, in `worktrees/leaf-b-leaves`)

```sh
uv run chemlean           three_bodies/leaves/b6-focus-f-f3-a3.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-f-f3-a3.chem.py
uv run chemlean --evidence three_bodies/leaves/b6-focus-f-f3-a3.chem.py
uv run ruff check         three_bodies/leaves/b6-focus-f-f3-a3.chem.py
uv run ruff format --check three_bodies/leaves/b6-focus-f-f3-a3.chem.py
```

Recorded exactly:

- `chemlean`: `not finished (11 theorems; resting 1 on sorry, 6 on assumptions)`. Prints
  `zero-energy facts checked; corrected split checked; HIT is not a collision; homothetic tie;
  clearance is the negation of a hit; gate-free threshold and pair ceiling checked; one open
  per-start clearance decision`.
- `--sorries` lists exactly one step:
  `the_per_start_clearance_decision`, the open per-start decision of section 6.
- `--evidence`: `the_corrected_boundedness_split_covers_every_start`,
  `a_hit_with_d_positive_keeps_the_all_time_solution`,
  `the_rational_homothetic_start_is_a_tie_at_gap_three`, and
  `a_gap_is_hit_or_clear_and_never_both` rest on nothing but their own numbers. The
  gate-free threshold and the pair-ceiling theorems rest on their `given` hypotheses (the
  conditional setting), and `the_zero_energy_facts_are_checked` rests on the `given`s of
  F-a / F-b / F-c, as those files intend; none of these is a gap (no `sorry`).
- `ruff check`: All checks passed. `ruff format --check`: already formatted.

Not run here (belongs to the final judge): `pytest`, and `--sorries` on
`general_theorem.chem.py`. Only the two owned files were written; no other leaf, chemlean
file, or H file was touched.

## 9. Residual map

| ID | Part | State after this leaf |
| --- | --- | --- |
| f3 clearance | the child | **reduced**: per-start reachability predicate `R(x)`; decided on the homothetic slice; open off it (section 6) |
| conditional_report_is_sound | verdict layer | math content machine-checked (F-a/F-b/F-c); only code join J1 remains |
| no_bounded_orbit_at_zero_energy | verdict layer | **corrected**: split is collision / no-collision, not HIT/NOHIT (counterexample checked) |
| spin floor (`c_inf > 0`) | F2, not f3 | vacuous on the child's class; checkable algebra recorded; the floor itself is a scattering datum, open in F2 |
