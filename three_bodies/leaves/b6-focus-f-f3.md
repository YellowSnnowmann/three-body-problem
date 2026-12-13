# b6-focus-f-f3: the zero-energy clearance child of F, canonical verdict

This is the judge's synthesis of the three independent attempts
[b6-focus-f-f3-a1](b6-focus-f-f3-a1.md), [b6-focus-f-f3-a2](b6-focus-f-f3-a2.md),
[b6-focus-f-f3-a3](b6-focus-f-f3-a3.md). The exact child, from
[LEAF_B.md](../../LEAF_B.md) node F3 under parent F:

> **f3.** On rational zero-energy starts that the parent has not resolved as a hit or as a
> positive-speed escape, decide clearance.

Program: [b6-focus-f-f3.chem.py](b6-focus-f-f3.chem.py) (21 theorems; `--sorries` lists exactly the
one open per-start decision; 12 rest on `given` hypotheses). This file writes only the two canonical
files and edits nothing else.

**Status: `reduced`, not proved, not refuted. `strict_closed = false`.** No attempt closes the
child. The canonical synthesis keeps every sound result the attempts found, corrects the errors,
and reduces the child to one exact per-start object: decide the comparison `m(x) > d` of the attained
future gap with the fixed hit distance. Off the homothetic slice there is no known finite certificate
for either side at a parabolic state, and the tie `m = d` admits no open certificate. The four named
residuals are covered below: one is the child itself (open), one belongs to the escape branch and is
half proved, and two are supplied with their read join made explicit.

## Sources, and whether they were read

| Source | Read? | Used for |
| --- | --- | --- |
| `LEAF_B.md` (F, F3, D-to-Q) | read | the child obligation |
| `general_theorem.chem.py` (top, hit convention, `what_is_left_is_open`) | read | the parent, the `d` convention |
| `fact_what_is_left.chem.py` (F-a, F-b, F-c, `at_zero_energy_the_push_on_the_size_is_T_and_U`) | read | classification, boundedness, `I'' = U` convention |
| `fact_zero_all_part.chem.py` (top, `if_P_is_bounded_all_three_part`) | read (top, statement) | the `d`-free first case of F-b |
| `b4-f-foundations-f3-clearance-of-parabolic-orbits.md` | read | Theorem P, Theorem R, the residual reduction |
| `b4-f-foundations-rational-cp-and-pericentre.md` (2c-2g, 3a-3f, 4) | read | Lemma S, Theorem T, Lemma M, r37, r38/O1 |
| `b4-x-integration-f3-node.md`, `b4-x-integration-fix-f3-node.md` | read | the node assembly, Claim 7, the corrections |
| `f3-cp-structure.md`, `f3-verdict-semantics-cp.md` | read in part | CP set, report, timeout witness |
| `f3-no-open-clearance-near-euler-cp.md` | read | the non-open obstruction, U1/U2 |
| `r2-g7-f3-gate-holds-at-E0-escape.md` | read | the pair limits `h_inf`, `c_inf` |
| `f3-exact-homothetic-clearance.md` | read in part | the homothetic ansatz |
| Marchal-Saari 1976, Chazy 1922, McGehee 1974, Saari 1971, Fenichel/HPS, Moulton | **not read** | named only where a source leaf names them; nothing rests on them |

No float is used as proof. Every number in the program is exact.

## 1. The child taken: per-start, not vacuous

Fix exact rational masses, `G = 1`, rational places and velocities, `E = T - U = 0`, and the exact
rational hit distance `d > 0` of `general_theorem.chem.py`. Write `r_ij(t)` for the pair gaps and

    g(t) = min_{i<j} r_ij(t),    m(x) = inf_{t >= 0} g(t).

- **HIT(d):** some gap is `<= d` at a finite time (the repository convention; a collision is
  `HIT(0)`). **CLEAR(d):** every gap is `> d` at every finite time; this is `not HIT(d)`.
- **noCOLL:** no gap ever reaches `0`. **CP** (completely parabolic): `noCOLL` and all gaps
  `-> infinity`. **ESC:** `noCOLL` and one body leaves a bounded pair with positive limit speed.
  **STAY:** exists for all time and bounded. **ALLPART = CP** at `E = 0`.

The phrase "not already HIT or positive-speed ESC" has two readings.

- **Literal.** A start with `not HIT(d)` clears by definition, so the child is vacuous. This is not
  the intended reading and is not what the parent needs.
- **Procedural (taken).** The parent's finite hit and escape searches have not yet certified an
  event, so the child must decide the whole-future predicate. The child is then the per-start
  decision, for every exact rational `E = 0` start, of

      R(x)  =  "some gap is <= d at a finite time"      (CLEAR(d) = not R(x)).

This is the reading of the prior leaves and of the task's residual list: a finite witness or a
settled sign is not the same as a decision of the whole future. On a resolved start the answer is
already a finite witness; the child supplies the rest, so deciding `R` everywhere is the obligation.
A timeout never decides it: the inward homothetic scaling family hits after any horizon (§3).

## 2. The exact reduction at E = 0

Split every exact start by collision.

- **Collision.** Some gap reaches `0`. Then `m(x) = 0 <= d` and the start is `HIT(d)`; clearance
  fails. On this branch `m` is an infimum, not a value of the classical solution (the motion stops).
- **No collision, not ESC.** By F-b, the start is CP. By Lemma M below, `m(x)` is attained and
  positive. Then CLEAR(d) holds exactly when `m(x) > d` (Lemma V).

These cover every start. The "no collision, not ESC implies CP" step uses the **sharp form of F-b**:
`fact_zero_all_part.if_P_is_bounded_all_three_part` proves `ALLPART` from `E = 0`, no collision and
bounded `P`, and its file top says it does not use `d`. So under not-ESC, no collision alone gives
ALLPART. The named theorem `what_is_left_at_zero_energy` carries a "no hit" hypothesis that uses `d`
only in the escape case; excluding ESC removes that use. This re-scoping is a join by reading (§7),
not a new proof.

**Lemma M (attainment, hand).** Let `x` be CP. Then `g` is continuous on `[0, infinity)`, `g(t) ->
infinity`, and `m(x)` is attained at a finite time with `m(x) > 0`.

*Proof.* No collision keeps the flow smooth, so `g` is continuous. All pairs tend to infinity, so
`g(t) -> infinity`; choose `T` with `g(t) > g(0) + 1` for `t > T`. Then
`inf_{t>=0} g = min(min_{[0,T]} g, inf_{t>T} g)`, and `inf_{t>T} g >= g(0) + 1 > g(0) >=
min_{[0,T]} g`, so the infimum is `min_{[0,T]} g`, attained on the compact interval. It is `> 0`
because every gap is. QED. (Same as Theorem P of
[b4-f-foundations-f3-clearance-of-parabolic-orbits](b4-f-foundations-f3-clearance-of-parabolic-orbits.md)
and Lemma M of the rational-cp leaf. Chemlean has no topology; this is hand.)

**Lemma V (verdict, checked).** On a CP start, `CLEAR(d) <=> m(x) > d`.

*Proof.* If `m > d`, every gap is `>= m > d`: CLEAR. If `m <= d`, the gap attaining `m` at the
finite time `t*` is `<= d`: HIT. The two implications and the trichotomy are theorems
`a_gap_at_least_the_attained_minimum_clears_the_distance`,
`the_attained_minimum_at_most_the_distance_is_a_hit`, `off_the_tie_one_strict_side_holds`. The tie
`m = d` is the only value the two strict sides leave out; on CP it is a genuine finite-time hit, not
a tail tie. QED.

**The child, reduced.** On the CP branch the child is exactly the per-start comparison `m(x)` vs `d`.
On the ESC branch it is the clearance of the bound pair left behind, which is the parent's F2/P3
obligation (§4), not a datum of the literal not-ESC class.

## 3. What is decided exactly, with no limit

1. **The homothetic slice, both directions.** Masses `1,1,1` at `-10,0,10`.
   Outward speeds `-1/2,0,1/2`: `T = U = 1/4`, so `E = 0`; the gaps are `10,10,20`, the scale `s`
   has `s(0) = 1` and `s' > 0`, so every gap rises and `m = 10` at `t = 0`; it clears `d = 9`
   (`both_homothetic_directions_have_energy_zero`, `the_outward_homothetic_start_clears_nine`).
   Inward speeds `1/2,0,-1/2`: `E = 0`, the scale obeys `a'^2 = 5/(2a)`, and
   `(3T/2)^2 (5/2) = 10^3` is solved by `T = 40/3`, the total-collision time; `m = 0`, so it does
   not clear (`the_inward_homothetic_start_hits_at_forty_thirds`).
2. **The whole outward homothetic slice is decided** by the single rational comparison
   `min r_ij(0) > d`, because `s >= 1` for outward `lambda > 0`
   (`the_outward_homothetic_start_is_decided_by_its_initial_gap`, instance checked; the inequality
   `s >= 1` is hand, J3).
3. **The tie is attained on rational data.** Masses `2,1,2` at `-3,0,3` with velocities `-1,0,1`
   have `E = 0` (`T = U = 2`) and gaps `3,3,6`; `m = 3` at `t = 0`. At `d = 3` the start is `HIT`
   (`3 <= 3`), and at every rational `d < 3` it clears
   (`the_rational_homothetic_start_is_a_tie_at_gap_three`). So a decision rule must carry equality;
   the tie is not an isolated curiosity.
4. **No horizon fixed from the coarse data certifies clearance.** The scaling family
   `a = 10 mu^2`, `v = 1/(2 mu)` has initial gaps `10 mu^2` and first hit `40 mu^3/3`; for any `H`,
   `d`, choosing `mu` large makes an exact `E = 0` start above `d` at `t = 0` that hits after `H`
   (`no_horizon_from_the_data_certifies_clearance`). So "no hit before `H`, therefore clear" is
   unsound for every `H`. This is a statement about the data-to-horizon map, not a decision rule.

## 4. The escape branch, and the positive spin floor

The literal child excludes ESC, so the spin floor is **vacuous on the child's class**: with no
collision and not ESC, F-b gives ALLPART, there is no bound pair, and F-c makes every speed tend to
`0`, so no body leaves with positive speed. The floor is a datum of the parent's **escape route**
(F2), where the "later hit" of the bound pair is P3's obligation. It is recorded here because the
residual list names it; it is not a datum of f3.

On that escape branch the checkable content, and the correction to the source:

- **The exact criterion.** With the pair energy per reduced mass `h -> h_inf < 0`, pair spin
  `c -> c_inf`, `g = G(m_1+m_2)`, and `Theta(d) = 2 g d + 2 h_inf d^2`, the pair clears `d` on a
  no-hit branch exactly when `c_inf^2 >= Theta(d)`. At a radial apsis `c^2 = 2 r (g + h r)`; the
  smaller apsis is the local minimum; `2 r(g + h_inf r)` is increasing up to the semi-major axis, so
  `q-_inf > d` iff `c_inf^2 > Theta(d)`, and equality means `q-_inf = d`. On a no-hit branch every
  finite gap is `> d`, so equality is CLEAR (the tail tie `r37`); off it equality is the knife edge.
  The program checks the factorisation `c^2 - Theta(d) = 2 (q- - d)(g - H(q-+d))` and the strict
  direction (`the_threshold_factors_through_the_apsis`,
  `an_apsis_above_the_distance_is_above_the_threshold`,
  `the_clearance_threshold_rules_out_the_boundary`).
- **The source's strict `>` is not sharp.** `b4-x-integration-fix-f3-node` Claim 7 states
  `clears d <=> c_inf^2 > Theta(d)` with strict `>`. Its own program derives `c_inf^2 >= Theta(d)`.
  On a no-hit branch the sharp condition is `>=`, with equality the open tail tie. This is a
  correction, not a weakening: it adds the boundary case, which is `r37`.
- **Positivity of `c_inf` is provable; its value is not.** At an apsis with `H = -h > 0`,
  `2 H x^2 - 2 g x + c^2 = 0`, and Vieta gives `c^2/(2g) <= q- <= c^2/g`
  (`the_smaller_apsis_is_at_least_c_squared_over_two_g`,
  `the_smaller_apsis_is_at_most_c_squared_over_g`). Hence any positive pericentre floor `q- >= q0`
  gives `c^2 >= g q0 > 0`
  (`a_positive_pericentre_floor_gives_a_positive_spin_floor`). The hand limit argument then gives
  `c_inf > 0` (indeed `c_inf^2 >= g d` on `NOHIT(d)`): either infinitely many local pericentres, or
  monotone `r` settling at the circular radius `Q/2 = g/(2(-h_inf))`. What stays open is the
  **value** `c_inf = L_tot - mu_R b_inf`, a scattering datum (the leaver's impact parameter times
  speed), not a function of `(E, L_tot, masses, d)`. Deciding `c_inf^2` against `Theta(d)` is `r37`
  on the escape branch.

The formula `L_tot = c + mu_R (R x R')` is exact and is the structural content of the split. The
gaps in this paragraph are the reads listed in §7: the pair limits of the gate leaf and `f_r -> 0`.

## 5. The precise blocker: the effective attained future gap

On the CP branch the child is `m(x) > d` with `m` attained (Lemma V). Two things block a finite
exact per-start decision.

**(a) CLEAR_CERT.** No finite exact whole-future certificate for `m(x) > d` is known for a
non-homothetic rational CP start. `m` is an attained infimum of the motion, not a finite-time datum;
Lemma M's horizon is chosen from the motion, not from the rational data, so the attainment proves
the number exists but not that it is computable. An escape certificate bounds a pair's energy, not
its clearance; the strict speed test cannot certify that all limiting speeds vanish. Off the
homothetic slice the CLEAR set has no known interior certificate: at a parabolic state every
neighbourhood is expected to contain a state that comes within `d` (U1 and U2 of
[f3-no-open-clearance-near-euler-cp](f3-no-open-clearance-near-euler-cp.md), open there).

**(b) TIE.** At `m(x) = d` no relatively open set certifies either verdict. Under the scaling
symmetry `x_lam = (lam^2 x, v/lam)`, `m(x_lam) = lam^2 m(x)` and `E = 0`; a neighbourhood of a tie
contains scaled starts with `m < d` and with `m > d`, so neither CLEAR nor HIT can be certified on
an open set (Theorem T of
[b4-f-foundations-rational-cp-and-pericentre](b4-f-foundations-rational-cp-and-pericentre.md)
section 2d). The tie is attained by rational data (§3.3), so the boundary cannot be assumed away.

Off the tie a strict dip `m < d` is semidecidable (a validated enclosure finds gap `< d` while the
flow is smooth) and a strict margin `m > d` needs CLEAR_CERT. So a decision exists off the tie iff
the CLEAR starts of the branch are recursively enumerable; no such enumeration is known. On the tie
neither side halts. These are per-start limit conditions.

**This is not the upstream existence question, and the prior "reduce to r38/O1 plus r37" is not a
reduction.** The prior leaf
[b4-f-foundations-f3-clearance-of-parabolic-orbits](b4-f-foundations-f3-clearance-of-parabolic-orbits.md)
section 8 says the residual reduces to `(r38/O1 decidable) plus (r37 decidable)`, with
`r38/O1` read as "decide `m(x) > 0`" and `r37` as the tie. The task forbids replacing the per-start
decision with an existence question, and the reduction fails even on the per-start reading:

- As an **existence** question ("is there a rational non-homothetic `E = 0` start on
  `W^s(N)\N`?"), `r38/O1` evaluates nothing at the given `x`. A yes or no about a set decides no
  member. (A rational CP start does exist — the outward homothetic one — but that is homothetic, so
  it does not even settle the non-homothetic existence question, and in any case it decides no other
  start.)
- As the **per-start** predicate `m(x) > 0`, it does not decide `m(x) > d` when `0 < m(x) < d`
  (those starts are HIT). Nor does deciding the tie `m(x) = d` decide the strict sides. To get
  `m(x) > d` one needs the value comparison, which is the child itself. Calling `r37` "the gap
  comparison" makes the reduction circular; calling it "the tie" leaves `m` vs `d` undecided.

The precise object is therefore the **effective attained future-gap comparison** `m(x) > d`, a
per-start condition. It is at least as fine as the per-start parabolic-membership predicate and is
not implied by any answer to the existence question. A concrete pair on the same rational data
shows the difference: the outward homothetic start has `m = 10 > 0` and clears `d = 9`; the inward
homothetic start has the same `E = 0` and initial gaps above `d`, is not a positive-speed escape,
and hits at `t = 40/3`. Knowing that a clearing start exists does not decide the inward one.

**What is decidably special.** The only known exact closed certificates are the homothetic ansatz
(§3) and discrete symmetries. `W^s(e)` has no known algebraic description; Bruns/Poincare (quoted,
not read) rule out a new algebraic integral but not a rational point on `W^s(e)`. So the child is
open, not refuted: no counterexample to its truth was found, and no decidability claim is made.

## 6. The four residuals

| Residual | State after this verdict |
| --- | --- |
| **Effective attained future gap `m(x) > d`** | **OPEN**, the child itself: per-start, no finite exact CLEAR certificate off the homothetic slice (CLEAR_CERT), no open certificate at the tie (TIE). Not `r38/O1`. |
| **Positive limiting / scattering spin floor** | **Positivity proved by hand** (`c_inf > 0`, `c_inf^2 >= g d` on `NOHIT(d)`) with the apsis algebra checked; the **value** `c_inf = L_tot - mu_R b_inf` is open (`r37` on the escape branch). Vacuous on the literal not-ESC class; belongs to F2/P3. |
| **`conditional_report_is_sound` restoring not-ESC** | **Mathematical content supplied** by F-b then F-c (called, no `sorry`) and F-a; the `not ESC` is F-b's own hypothesis and is needed (ESC and ALLPART are incompatible). Only the **model-to-code read join** remains. |
| **`no_bounded_orbit_at_zero_energy` joining HIT/NOHIT** | **Conclusion true; the stated HIT/NOHIT join is unsound.** `HIT(d)` with `d > 0` is not a collision, and an exact rational start HITs `d = 10` at `t = 0` yet has an all-time solution. The correct split is **collision / no-collision**; the truth table and the positive pull floor are checked. |

Details of the two supplied residuals:

- **The report.** For every exact `E = 0` start: `noCOLL` and not `ESC` imply ALLPART and all
  limiting speeds `0`. F-b (`what_is_left_at_zero_energy`) gives ALLPART; F-c
  (`at_zero_energy_all_three_part_and_the_speeds_tend_to_0`) gives the speeds. Both have no
  `sorry`; the program calls them (`the_zero_energy_report_is_checked`). The report's prose names
  NOHIT, ESC, ALLPART, speeds and size are F-b/F-c's own — a definitional model-to-code join that no
  chemlean program can check, the same boundary as
  [b4-f-foundations-three-kinds-and-search-joins](b4-f-foundations-three-kinds-and-search-joins.md)
  section 6. The `not ESC` hypothesis is genuinely needed: at `E = 0` a body leaving a bound pair is
  exactly the case F-b excludes, and F-c's docstring omits it.
- **Boundedness.** At `E = 0`, STAY is false for every exact start. If some gap reaches `0`, the
  motion has no all-time solution. If `noCOLL`, F-a makes the largest distance pass every bound.
  The upstream proof's "Case HIT: no all-time solution" is false for `HIT(d)` with `d > 0`; the
  exact rational counterexample is masses `2,1,2` at `-3,0,3`, velocities `-1,0,1`, which HITs
  `d = 10` at `t = 0` and whose outward homothetic scale `s(t) = (1+t/2)^{2/3} >= 1` exists for all
  time (`a_hit_with_positive_distance_keeps_the_all_time_solution`). The corrected split is checked
  over the truth table (`the_corrected_split_covers_every_start`). The algebra `U >= c > 0` on a
  bounded configuration is checked (`a_bounded_configuration_has_a_positive_pull_floor`); with the
  repository's `I` (half the moment of inertia), `I'' = 2T - U = U` at `E = 0`
  (`at_zero_energy_the_push_on_the_size_is_T_and_U`), and the repository's
  `a_quantity_pushed_by_at_least_c_goes_past_every_bound` finishes it.

## 7. Joins made by reading

No program checks the following. Each is named where used.

- **J1 (model-to-code).** That the report's `NOHIT`, `ESC`, `ALLPART`, speeds and size are the
  hypotheses of F-b/F-c/F-a, and that the Python solver passes the same objects, is a statement
  about code. Chemlean has no theory of Python programs, so it cannot be a theorem, for the same
  reason as [b4-f-foundations-three-kinds-and-search-joins](b4-f-foundations-three-kinds-and-search-joins.md)
  section 6. The mathematical implication is checked; only this reading remains.
- **J2 (Lemma M).** The attainment of `m` on a CP start is continuity plus compactness on `[0,T]`;
  hand, not machine-checked. The same step is Theorem P / Lemma M in the sources.
- **J3 (homothetic ansatz).** That `x_i = s(t) a_i` solves Newton when `s'' = -kappa/s^2` for a
  central configuration `a`, and that outward `lambda > 0` gives `s(0) = 1`, `s' > 0`, hence
  `s >= 1`, is read from
  [f3-exact-homothetic-clearance](f3-exact-homothetic-clearance.md); the instance arithmetic is
  checked.
- **J4 (sharp F-b).** That `if_P_is_bounded_all_three_part` uses no `d` (its file top says so), so
  under not-ESC no collision suffices for ALLPART, is a hand re-scoping of a checked theorem.
- **J5 (non-open obstruction).** Theorem T is read from the rational-cp leaf, proved given its
  definition of an open certificate and the scaling Lemma S. At a strict clearing parabolic state
  non-openness rests on U1/U2 of [f3-no-open-clearance-near-euler-cp](f3-no-open-clearance-near-euler-cp.md),
  open there; only the tie case is used as proved.
- **J6 (escape branch).** The pair limits `h_inf < 0`, `c_inf` exist and `f_r -> 0`
  ([r2-g7-f3-gate-holds-at-E0-escape](r2-g7-f3-gate-holds-at-E0-escape.md)); the apsis equation and
  the identification of local minima with the smaller root are hand. The c_inf positivity lemma is
  hand, conditional on these reads.
- **J7 (r37, r38/O1).** The tie and rational non-homothetic parabolic starts are read from the
  rational-cp leaf, [f3-cp-structure](f3-cp-structure.md) and
  [r2-g7-f3-rational-cp-non-homothetic](r2-g7-f3-rational-cp-non-homothetic.md); nothing here
  decides them.
- **J8 (the 3-D correction).** The vector identity for the spatial Lagrange configuration is
  checked; `kappa = 3/(2 sqrt 2)` is irrational and stated, not machine-evaluated. That no rational
  equilateral triangle exists in the plane is a source theorem (shoelace plus `sqrt 3` irrational);
  in space it is false, as the explicit config shows.

## 8. Checks run

```sh
uv run chemlean           three_bodies/leaves/b6-focus-f-f3.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-f-f3.chem.py
uv run ruff check         three_bodies/leaves/b6-focus-f-f3.chem.py
uv run ruff format --check three_bodies/leaves/b6-focus-f-f3.chem.py
```

Recorded exactly (in `worktrees/leaf-b-leaves`):

- `chemlean`: prints `child f3 verdict: per-start verdict and homothetic slice checked; HIT is not
  a collision; apsis bounds and threshold checked; 3D rational Lagrange config checked;
  F-a/F-b/F-c called; one open per-start clearance decision carried`, then
  `not finished (21 theorems; resting 1 on sorry, 12 on assumptions)`.
- `--sorries`: lists exactly `the_per_start_clearance_decision` (the open child in §5). The 12
  "on assumptions" are `given` hypotheses of conditional algebra, not hidden gaps.
- `ruff check`: All checks passed. `ruff format --check`: 1 file already formatted.

Not run here (they belong to the final judge of the parent): `pytest`, and `--sorries` on
`general_theorem.chem.py`. Only the two owned files were written; no existing proof, chemlean file,
or H file was edited; nothing was committed.

## 9. Verdict

**The child is not closed. `strict_closed = false`.** No attempt, and no synthesis of them, decides
clearance for every exact rational `E = 0` start. The reduction is exact and lands on one per-start
object:

> decide, at a given exact rational `E = 0` start, whether some gap is at most `d` at a finite
> time; equivalently, on the completely parabolic branch, the effective attained comparison
> `m(x) > d`.

The blockers are named precisely:

1. **CLEAR_CERT** — no finite exact whole-future certificate for `m(x) > d` at a non-homothetic
   rational CP start; `m` is attained but not effective, and no uniform horizon exists.
2. **TIE** — `m(x) = d` is attained by rational data, and no open certificate decides it (Theorem
   T).
3. **The escape value** — on the ESC branch, `c_inf > 0` is proved but the value
   `c_inf = L_tot - mu_R b_inf` (hence the comparison with `Theta(d)`) is open (`r37`); that branch
   is F2/P3, not the literal not-ESC child.

What is supplied: the per-start verdict on an attained minimum (Lemma V), the exact decision of the
whole homothetic slice, the tie witness, the no-uniform-horizon refutation, the corrected
collision/no-collision boundedness split with its counterexample and algebra, the `not-ESC` report
(called from F-a/F-b/F-c), the positivity half of the spin floor, and the explicit 3-D Lagrange
correction. What remains open is exactly the per-start clearance decision, which is real new
mathematics (or a new rule of proof), not an existence question and not a weakened claim.

## 10. Residual map

| ID | Part | State |
| --- | --- | --- |
| f3 clearance | the child | **reduced**: per-start `m(x) > d`; homothetic slice decided; open off it |
| CLEAR_CERT | non-homothetic `m > d` | **open**, precise blocker |
| TIE | `m(x) = d` | **open**, attained by rational data; no open certificate |
| spin floor value | F2/P3, escape branch | positivity **proved by hand**; value **open** (`r37`); vacuous on the literal class |
| `conditional_report_is_sound` | verdict layer | **supplied** from F-a/F-b/F-c; only model-to-code join J1 remains |
| `no_bounded_orbit_at_zero_energy` | verdict layer | **corrected**: collision / no-collision, not HIT/NOHIT; counterexample and truth table checked |
| 3-D Lagrange / rational central configs | correction | spatial rational non-collinear CC exists; source sentence false in space; no rational homothetic start (irrational `kappa`) |
