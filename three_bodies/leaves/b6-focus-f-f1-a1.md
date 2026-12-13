# b6-focus-f-f1-a1: exact energy sign and the enclosure interface on the tower route

Focus attempt 1 of 3 for child **f1** of parent **F**. Child:
*decide the exact energy sign and perform certified finite tracking for each exact start.*
Exact residual: *close the finite validated-flow/Kepler joins and the enclosure interface for
the narrow tower-sign route. General QE, off-path tower induction and transcendental boundary
images are not required.*

Program: [b6-focus-f-f1-a1.chem.py](b6-focus-f-f1-a1.chem.py). It has **25 theorems, no
`sorry`**, and `--sorries` prints no `to show:` line. Every number is exact.

**Status: proved-conditional. `strict_closed = false`.** The exact sign route is proved in
full. The Kepler joins and the enclosure interface are closed as exact algebra. The one thing
not proved is the *totality* of certified tracking: that a validated certificate exists for
every exact start and every admissible finite horizon. That is the finite-horizon existence
theorem K4 of the validated-flow leaf, whose proof uses four analytic inputs chemlean cannot
express, plus the open question of deciding a start's collision-free horizon. Section 6 names
this precisely. No statement is weakened, no bound widened, no case dropped, and no axiom is
added.

## 0. What the child needs, and what this file supplies

F1 has two deliverables.

1. **The exact energy sign**, including the exact zero, at a rational start. The start has
   rational masses, gravity, places and speeds, and no two places coincide.
2. **Certified finite tracking** of the flow from that start, so that later checks are made
   against a certified enclosure rather than a simulation.

The residual narrows (2) to the *narrow tower-sign route*: the sign is decided by the nested
square-root tower at the start, and the enclosure is used only to locate the state. General
QE, tower induction beyond depth 4, and transcendental boundary images are excluded.

| Item | Where | State |
| --- | --- | --- |
| one tower level: all six rows, both mirrors, both zeros | section 2 | proved (machine-checked over arbitrary reals) |
| the depth-3 energy chain and depth-4 certificate chain | section 2 | proved (finite chain, no induction schema) |
| the exact energy sign for rational data | section 3 | proved; grid and figure-eight cross-checks |
| eps, e^2, periapse, apoapse, apsis quadratic | section 4 | proved exact algebra |
| strict sign from a signed enclosure; no equality from a positive-width box | section 5 | proved |
| energy sign decided at the start and conserved | section 5 | exact at start; conservation is a checked repo theorem |
| one exact start tracked with a checked certificate | section 5 | proved for that start |
| a certificate for every exact start and horizon | section 6 | **not proved**: K4's analytic inputs, and the open horizon question |

## 1. Words, and the start data

A **start** is `(m_1,m_2,m_3,G,x_1,x_2,x_3,v_1,v_2,v_3)` with rational entries,
`m_i > 0`, `G > 0`, and `x_i != x_j` for `i != j`. Write

    q_ij = |x_i - x_j|^2  in Q_{>0},     r_ij = sqrt(q_ij),     T = centre-frame kinetic energy.

`T` is rational: subtract `M |w|^2 / 2` from the lab kinetic energy, where `w` is the centre
velocity. The total energy is

    E = T - G sum_{i<j} m_i m_j / r_ij.

Since `1/r_ij = sqrt(1/q_ij)` and `1/q_ij` is a positive rational, `E` lies in the span of
three square roots of positive rationals. The inner-pair certificate of F1 adds `E_in`, the
margin `u = E_in - E`, the eccentricity squared `e^2`, the eccentricity `e = sqrt(e^2)`, the
semi-major axis `a`, and the two apsides. Each is built from rationals by `+ - * /` and
`sqrt` of a nonnegative element, so each lies in a tower of at most four levels:
`E` at depth 3 (three `1/r_ij`), and `e` at depth 4 on top of them.

A **tower** is `K_0 = Q`, and `K_i` consists of pairs `(x,y)` of elements of `K_{i-1}` with
value `x + y s_i`, where `s_i = sqrt(z_i)` and `z_i` is an element of `K_{i-1}` with value
`> 0`. The pair is not assumed unique: `z_i` may be a square in `K_{i-1}` (for example
`z_2 = 8` over `K_1 = Q(sqrt 2)`). Nothing below needs uniqueness.

## 2. The sign rule, and the finite chain for F1

**Lemma T.** Define `sg_i` on level-`i` records by

* `sg_0(q) = sign(q)` for `q` in `Q`;
* for `i >= 1`, write `a = (x,y)`, `N = x^2 - y^2 z_i`, `sx = sg_{i-1}(x)`, `sy = sg_{i-1}(y)`:
  if `sy = 0` return `sx`; if `sx = 0` or `sx = sy` return `sy`; otherwise return
  `sx * sg_{i-1}(N)`.

Then `sg_i(a)` is the sign in `{-1,0,+1}` of the real value of `a`, including zero, and the
recursion stops after at most `i + 1` calls.

*Proof.* By the finite chain below. At level 0 a rational sign is read exactly. Suppose
`sg_{i-1}` is correct on every level-`(i-1)` record. Take `a = (x,y)` and let
`X = value(x)`, `Y = value(y)`, `s_i > 0`. The value is `X + Y s_i`. There are three
possibilities for each of `X` and `Y`, and they are exhaustive.

1. `Y = 0`: the value is `X`, and its sign is `sx`.
2. `X = 0`: the value is `Y s_i`, and `s_i > 0`, so its sign is `sy`.
3. `X > 0`, `Y > 0`: a sum of two positive numbers is positive.
4. `X < 0`, `Y < 0`: a sum of two negative numbers is negative.
5. `X > 0`, `Y < 0`: `X + Y s_i > 0` iff `X > (-Y) s_i = |Y| s_i`. Both sides are
   nonnegative, so this is iff `X^2 > Y^2 z_i`, i.e. `N > 0`; likewise `= 0` and `< 0`.
   So the sign is `sg(N) = sx * sg(N)` because `sx = +1`.
6. `X < 0`, `Y > 0`: the mirror. `X + Y s_i` has the opposite sign to `(-X) + (-Y) s_i`,
   where both terms are handled by case 5; the rule returns `sx * sg(N) = -sg(N)`.

In cases 5 and 6, `N` is a level-`(i-1)` record computed by the tower's `add`, `mul` and
`neg`, whose values are correct by the induction hypothesis; its sign is `sg_{i-1}(N)`.
Each recursive call drops the level by one, so the recursion terminates. QED.

The six rows and the two zero rows are theorems about arbitrary reals in the program
(`row_pp`, `row_mm`, `row_pm_gt`, `row_pm_eq`, `row_pm_lt`, `row_mp_gt`, `row_mp_eq`,
`row_mp_lt`, `row_y_zero`, `row_x_zero`). The value rules are the polynomial identities for
`add`, `mul`, `neg`, and `norm`, also about arbitrary reals.

**Why F1 needs no induction schema.** For a tower of depth `d`, correctness is the statement
"apply Lemma T at levels 1, 2, ..., d". For F1, `d <= 4`, so this is a chain of four
instances, not an induction over an unbounded data structure. The program exhibits the chain
with `a_depth_two_chain_follows_the_table` and `a_depth_three_chain_follows_the_table`: each
starts from the signs of the bottom rational coefficients only, proves the intermediate signs
with the table, and uses the table again one level up. Nothing is assumed about the
intermediate values. The general frame for depth > 4 is the off-path item the task excludes;
it is not used here.

**No independence theorem is used.** The proof above tests real inequalities only. It does
not say that `s_i` is outside `K_{i-1}`. The program checks the dependent-radical case
`sqrt 2`, `sqrt 8`: `sqrt 8 - 2 sqrt 2` is decided to be exactly 0, and the tower still gives
the right strict signs (`the_tower_route_is_a1_free_on_dependent_radicals`).

## 3. The exact energy sign

Build `E` in one tower with the three radicands `1/q_12`, `1/q_13`, `1/q_23`. Each is a
positive rational, so each `sqrt` appends one level; `E` is at depth at most 3. Apply Lemma T.
The result is `-1`, `0` or `+1`, and it is the true sign of `E` for every rational start.

The program checks the arithmetic two ways. `the_energy_sign_is_complete_on_a_finite_grid`
compares the tower with an independent flat-sum bracket oracle on an exhaustive grid of
squared gaps (`1,2,4,8,9,18`), masses (`1,2,3`) and rational kinetic energies
(`-2,0,1/3,5`). The oracle merges by squarefree class and brackets each `sqrt(s)` by
`isqrt(s 4^b)/2^b`; a sign is returned only when the bracket excludes zero. The comparison is
a check of the arithmetic, not the proof: the proof is Lemma T and the finite chain. The
figure-eight start is also checked exactly, with tower and oracle both returning `-1`
(`the_energy_sign_is_exact_on_the_figure_eight_start`).

For the inner-pair certificate the same rule is applied to `E_in`, `u`, `e^2`, `a`, and the
apsides. The only extra level is `e = sqrt(e^2)`, depth at most 4.

## 4. The Kepler joins, closed as algebra

Let `q` and `u` be the inner pair's relative position and velocity,
`r = |q|`, `uu = |u|^2`, `qu = q.u`, `h^2 = |q x u|^2`, and `K = G(m_i + m_j) > 0`.
All of `r^2, uu, qu, h^2, K` are rational at a rational start.

**J1, eps is radical-free.** `eps = uu/2 - K/r`. Since `r > 0` and `uu >= 0`,

    eps >= 0  iff  uu r >= 2 K  iff  uu^2 r^2 >= 4 K^2  iff  uu^2 q >= 4 K^2.

Both directions are exact (`the_eps_sign_is_a_radical_free_rational_comparison`): the
forward direction multiplies by `2r > 0`; the reverse squares a nonnegative comparison.
This is the a5 eps branch, proved rather than read.

**J2, `e^2 >= 0` is shown, not assumed.** The Lagrange identity for three vectors gives

    uu q = h^2 + qu^2,

machine-checked as `the_lagrange_identity_for_three_vectors` together with `h^2 >= 0`.
Substituting `eps = uu/2 - K/r` and `q = r^2` gives the polynomial identity

    1 + 2 eps h^2 / K^2 = (1 - h^2/(r K))^2 + qu^2 h^2 / (r K)^2.

This is `the_eccentricity_squared_is_a_sum_of_squares`, and its sign consequence
`1 + 2 eps h^2 / K^2 >= 0` is `the_eccentricity_squared_is_not_below_zero`. So `e = sqrt(e^2)`
is a real number; the square-root step of the tower is legal.

**J3, the apsides solve the apsis quadratic.** With `eps < 0` set `a = -K/(2 eps)`,
`e = sqrt(1 + 2 eps h^2/K^2)`, `peri = a(1-e)`, `apo = a(1+e)`. Then

    2 eps peri^2 + 2 K peri - h^2 = 0,
    2 eps apo^2  + 2 K apo  - h^2 = 0,
    peri + apo = 2a,          peri apo = -h^2/(2 eps),

all machine-checked over arbitrary reals (`the_periapse_and_apoapse_solve_the_apsis_quadratic`).
This is the Kepler join: the turning radii of the osculating conic are exactly these roots.
The geometric reading, that the actual pair reaches them, is not used at the start and is
not claimed for later times; the tidal terms make the osculating elements vary.

The critical speed `v*` is not on this route. It is a limit of the flow, and its equality is
the transcendental boundary case the task excludes. F1 reads only the start scalars, all of
which are in the tower.

## 5. The enclosure interface

An enclosure is a rational closed interval `[low, high]` known to contain a real scalar
`value`.

* If `low > 0` then `value > 0`. If `high < 0` then `value < 0`. Both are order arithmetic
  (`a_positive_lower_bound_decides_positivity`,
  `a_negative_upper_bound_decides_negativity`).
* If `low < 0 < high` then the box contains a negative number (`low`) and a positive number
  (`high`). So the box itself never proves `value = 0` or `value != 0`
  (`a_positive_width_box_at_a_boundary_never_decides_equality`). Equality needs exact
  algebra, or a point box.
* If `low = high` and `value` lies in `[low, high]`, then `value = low`
  (`a_point_box_decides_equality`).

So the interface on the tower-sign route is: use an enclosure only for a strict sign with a
margin, and decide equality and the exact start sign in the tower. A positive-width enclosure
around a boundary is never accepted as an equality test. This is the same correction that the
validated-tracking leaf records, now stated as exact algebra.

For the energy the interface is even simpler. `E` is an exact integral of the flow: it does
not change while no two bodies meet (`for_ever_after.the_energy_stays_the_same`, a checked
repository theorem with no `sorry` under it; cited here, not re-proved). So if a caller needs
the sign at a later section point, it is the sign at the start, already decided by section 3.
No enclosure and no boundary image is needed for the energy sign. The decision of F1 itself
uses only the start. The enclosure is used only to locate the state, which is the work of F2
and F3, not of F1's sign.

## 6. Certified finite tracking: soundness, an instance, and the precise blocker

**The rule.** Chemlean has a proof rule `reaches`: given polynomial rates, a rational start
box, and a goal, it writes a certificate of tubes and errors; the independent checker in
`chemlean/certificates.py` accepts only if no motion from the box leaves a tube and the goal
is true at the end. An accepted certificate is therefore a proof about every motion in the
box, including a point box at one exact start. Its soundness is part of the prover's
certificates, not an added axiom; the orbits and certificates specifications were read
(`docs/specs/orbits.md`, `docs/specs/certificates.md`).

**The instance.** The exact figure-eight start (masses 1, 1, 1; the decimal data of
`examples/follow_an_orbit.chem.py` read verbatim as exact fractions) is tracked to the
rational time `1/2` by `reaches`, with the clock added to the rates:
`the_figure_eight_start_is_tracked_to_one_half`. The theorem passes. The proof file written by
`--proofs` is re-read by the independent checker, which prints the rates, the exact start, and
`so, at some later moment: t - 1/2 == 0`. This is a genuine certified finite tracking of that
start, not a simulation.

**The blocker for "each exact start".** What is missing is not the soundness of the rule but
its *existence* for every start and horizon. That is K4 of
[b4-x-integration-validated-flow](b4-x-integration-validated-flow.md): on a finite horizon
`[0,T]` with the orbit in a compact collision-free set of gap floor `d > 0`, for every
`eps > 0` there are rational `h`, a start box and chain boxes the verifier accepts with final
width below `eps`. K4's proof uses four analytic inputs:

* `the_field_is_real_analytic_off_collisions` (J1);
* `picard_inclusion_gives_existence_and_containment` (J1/J2);
* `interval_extension_encloses_the_range` (J3);
* `lohner_preconditioned_step_shrinks_the_enclosure` (J4, the pre-conditioned width recursion).

Chemlean has no real analysis: it has no ODE existence theorem, no Taylor theorem with
remainder, no interval range theorem, and no analytic implicit function theorem. These inputs
are named `sorry`s in
[b4-f-foundations-validated-tracking](b4-f-foundations-validated-tracking.md). A second input
is the continuation of the motion while gaps stay positive,
`a_motion_goes_on_while_it_stays_apart` in `settled_by`, also analytic.

There is also a scoping fact. A start that collides before the horizon has no motion to track
past the collision. The collapsing Euler homothetic start (masses 1,1,1; places `-10,0,10`;
speeds `1/2,0,-1/2`; `E = 0`) hits at `t = 40/3`
([b4-f-foundations-f3-clearance-of-parabolic-orbits](b4-f-foundations-f3-clearance-of-parabolic-orbits.md),
section 4). For `T > 40/3` no tracking certificate exists; the correct output is a hit
witness, which is F2's job. So the literal "every start, every horizon" is false, and the
correct statement is "every start, until the first hit or the requested horizon". This is a
scope correction, not a weakening of a bound.

Deciding, from the exact data alone, whether the horizon is collision-free is the open
T2/T3 question. The parent's finite-time theorem answers by walking, and its continuation
rests on the same analytic input. So totality of tracking stays open.

## 7. Checks run

In `/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves`:

```sh
uv run chemlean          three_bodies/leaves/b6-focus-f-f1-a1.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-f-f1-a1.chem.py
uv run chemlean --proofs /tmp/f1a1-proofs.json three_bodies/leaves/b6-focus-f-f1-a1.chem.py
uv run python -m chemlean.certificates /tmp/f1a1-proofs.json
uv run ruff check        three_bodies/leaves/b6-focus-f-f1-a1.chem.py
uv run ruff format --check three_bodies/leaves/b6-focus-f-f1-a1.chem.py
```

Recorded exactly:

* `chemlean`: `ok (25 theorems; resting 21 on assumptions)`, and prints
  `exact figure-eight energy sign: -1` and the enclosure-interface line. The 21 "on
  assumptions" are the `given` hypotheses of the row, chain, Kepler, enclosure and tracking
  theorems: the sign hypotheses of the table and the finite chain, the defining identities
  `uu r^2 = h^2 + qu^2`, `eps = uu/2 - K/r`, `e^2 = 1 + 2 eps h^2/K^2`, the positivity of a
  gap or a radicand, and the exact start data of the tracking instance. `--evidence` lists
  every one. None is a gap in the proof; each is either discharged by a theorem of this file
  or is true of the data it is applied to.
* `--sorries`: the same line and **no `to show:` entry** (grep count 0). The per-level table,
  the finite chain, the Kepler identities, the enclosure interface, and the tracking instance
  have no `sorry`.
* `--proofs` and the independent checker: `ok (22 theorems about every case, checked again)`.
  The checker prints the tracking theorem's rates, the exact start, and
  `at some later moment: t - 1/2 == 0`.
* `ruff check`: `All checks passed!`. `ruff format --check`: `1 file already formatted`.

No float or `Decimal` is used in any claim. The only decimal text is `exact("...")`, which is
an exact rational.

## 8. Joins, sources, and what remains

**Proved in this file, machine-checked:** all ten sign-table theorems over arbitrary reals;
the depth-two and depth-three finite chains; the Lagrange identity; the eps comparison; the
eccentricity sum-of-squares identity and its sign; the apsis quadratic and the sum/product
identities; the four enclosure-interface facts; the exact energy sign on the exhaustive grid,
on dependent radicals, and on the figure-eight start; and the tracking theorem for the
figure-eight start.

**Cited, not re-proved here:** the conservation of the three-body energy
(`for_ever_after.the_energy_stays_the_same`, checked, no `sorry` under it), used only to say
that the start sign serves for later times. The sign decision itself does not use it.

**Not used:** the general Tarski-Seidenberg algorithm; the tower induction for depth above 4;
the critical-speed equality; any transcendental boundary image; any independence theorem.
These are exactly the items the residual excludes or the sign route does not need.

**The exact residual that remains.** Close totality of certified tracking: prove K4's
existence for every exact start and every collision-free finite horizon, which needs the four
analytic inputs above, and decide the collision-free horizon (T2/T3). The validated-flow,
Kepler and enclosure *joins* on the narrow tower-sign route are closed here; what is open is
the universal existence of the tracking certificate, not its soundness, and not the sign.

Sources read for this attempt: `b4-x-integration-effective-f1.md`,
`b4-x-integration-fix-effective-f1.md`, `b4-x-integration-f3-node.md`,
`b4-f-foundations-three-kinds-and-search-joins.md`,
`b4-f-foundations-f3-clearance-of-parabolic-orbits.md`,
`b4-f-foundations-validated-tracking.md`, `b4-x-integration-validated-flow.md`,
`b4-a-admission-kepler-total-table.md`, `a4-sign-tower.md`,
`r2-g10-textbook-sign-tower-induction.md`, `t1-sign-and-equality-verifier.md`,
`LEAF_B.md`, `CONTINUE.md`, `three_bodies/leaves/B-NONH-AUDIT.md` (F section). Read in
chemlean: `docs/specs/language.md`, `docs/specs/orbits.md`, `docs/specs/certificates.md`,
`examples/follow_an_orbit.chem.py`. Quoted, NOT read: Picard-Lindelof (Coddington-Levinson,
Hartman); Moore, Neumaier, Lohner, Makino-Berz, Tucker; Tarski, Collins, Basu-Pollack-Roy.
Nothing in the proved part rests on them.
