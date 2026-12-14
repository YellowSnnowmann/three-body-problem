# b6-focus-f-f1-a2: the actual F1 energy decision tree, and the tracking blocker

Focus attempt 2 of 3 for child **f1** of parent **F**. Child:
*decide the exact energy sign and perform certified finite tracking for each exact start.*
Exact residual: *close the finite validated-flow/Kepler joins and the enclosure interface for
the narrow tower-sign route. General QE, off-path tower induction and transcendental boundary
images are not required.*

Program: [b6-focus-f-f1-a2.chem.py](b6-focus-f-f1-a2.chem.py). It has **33 theorems, no
`sorry`**, and `--sorries` prints no `to show:` entry. Every number in every claim is exact.

**Status: proved-conditional. `strict_closed = false`.** The exact-sign half is proved: the
finite tree below decides the *actual* F1 energy `T - c1 sqrt(z1) - c2 sqrt(z2) - c3 sqrt(z3)`
with `T >= 0` and all three coefficients positive, at every branch, for arbitrary reals. It
needs no independence theorem, no QE, and no induction over tower levels. The Kepler joins and
the enclosure interface are closed as exact algebra. The tracking half is sound for every
certificate and *conditional in its totality*: that a certificate exists for every exact start
and every collision-free horizon is the finite-horizon existence theorem K4 of
[b4-x-integration-validated-flow](b4-x-integration-validated-flow.md), whose proof uses
analytic inputs chemlean cannot express. Section 7 states the blocker exactly. No claim is
weakened, no bound widened, no case dropped, and no axiom added.

This attempt is independent of [b6-focus-f-f1-a1](b6-focus-f-f1-a1.md). It agrees with a1 on
the Kepler and enclosure algebra and on the tracking blocker. It differs in one substantive
way, recorded in section 2: a1's machine-checked depth-two and depth-three chains use *positive
bottom coefficients only* (`a0,...,d1 > 0`), so they exhibit the all-positive sign pattern and
do not decide the F1 energy, whose three radical terms enter with a minus. The tree here is the
actual F1 pattern and checks every branch, including the exact zeros.

## 1. Words, and what F1 reads

A **start** is `(m1,m2,m3,G,x1,x2,x3,v1,v2,v3)` with rational entries, `mi > 0`, `G > 0`,
and `xi != xj` for `i != j`. Write

    q_ij = |xi - xj|^2 in Q_{>0},   r_ij = sqrt(q_ij),   T = centre-frame kinetic energy.

`T` is rational: subtract `M |w|^2 / 2` from the lab kinetic energy, where `w` is the centre
velocity. The total energy is

    E = T - G sum_{i<j} mi mj / r_ij.

Since `1/r_ij = sqrt(1/q_ij)` and `1/q_ij` is a positive rational,

    E = T - c1 sqrt(z1) - c2 sqrt(z2) - c3 sqrt(z3),
    c_i = G mi mj / q_ij > 0 in Q,   z_i = q_ij > 0 in Q.

This is the actual shape F1 must decide: a nonnegative rational `T` and three *negative*
radical terms. F1 reads the start and nothing else; the inner-pair certificate adds
`E_in`, the margin `u`, the eccentricity `e`, and the apsides, each in a tower of depth at
most four. The energy is depth three. The task excludes the depth-above-four induction and the
transcendental boundary images; neither is used.

A **tower** is `K_0 = Q`, and `K_i` consists of records `(x,y)` of `K_{i-1}` with value
`x + y s_i`, `s_i = sqrt(z_i)`, `z_i > 0`. The record is not assumed unique; `z_i` may be a
square below (for example `sqrt 8 = 2 sqrt 2`). Nothing here needs uniqueness.

## 2. The sign rule and the actual F1 tree

**Lemma T (one level).** Let `s = sqrt(z)`, `z > 0`, and `N = x^2 - y^2 z`, all real. Then

| `sg x` | `sg y` | `sg(x + y s)` |
| --- | --- | --- |
| any | 0 | `sg x` |
| 0 | any | `sg y` |
| + | + | + |
| - | - | - |
| + | - | `sg N` |
| - | + | `-sg N` |

*Proof.* `s > 0`, so `y s` has the sign of `y`; the first four rows are immediate. Row `(+,-)`:
`x > 0 > y`, so `x + y s > 0` iff `x > |y| s` iff `x^2 > y^2 z` iff `N > 0`, because both
sides are nonnegative; `= 0` and `< 0` likewise. Row `(-,+)` is the mirror. QED.

The ten rows (six nonzero cases, two zero cases, and the two mirrors) are theorems about
arbitrary reals in the program: `row_pp`, `row_mm`, `row_pm_gt`, `row_pm_eq`, `row_pm_lt`,
`row_mp_gt`, `row_mp_eq`, `row_mp_lt`, `row_y_zero`, `row_x_zero`. The value rules are
`the_product_rule_is_the_tower_value` and `the_norm_is_the_pair_times_its_conjugate`, also
over arbitrary reals.

**The F1 tree.** Put `X1 = T - c1 s1`, `X2 = X1 - c2 s2`, `N1 = T^2 - c1^2 z1`,
`N2 = X1^2 - c2^2 z2`, `N3 = X2^2 - c3^2 z3`, and `E = X2 - c3 s3`. The decision is:

| test | conclusion |
| --- | --- |
| `T = 0` | `E < 0` |
| `T > 0`, `N1 = 0` | `E < 0` |
| `T > 0`, `N1 < 0` | `E < 0` |
| `T > 0`, `N1 > 0`, `N2 = 0` | `E < 0` |
| `T > 0`, `N1 > 0`, `N2 < 0` | `E < 0` |
| `T > 0`, `N1 > 0`, `N2 > 0`, `N3 = 0` | `E = 0` |
| `T > 0`, `N1 > 0`, `N2 > 0`, `N3 < 0` | `E < 0` |
| `T > 0`, `N1 > 0`, `N2 > 0`, `N3 > 0` | `E > 0` |

The tests are exactly the tower's norm at levels 1, 2, 3, and each level uses the row table
with `y = -c_i < 0`. The branches are exhaustive by trichotomy. The program checks the six
two-radical leaves `two_neg_from_T_zero`, `two_neg_from_N1_zero`, `two_neg_from_N1_neg`,
`two_zero_from_N2_zero`, `two_neg_from_N2_neg`, `two_pos_from_N2_pos`, then the tree
`the_f1_energy_sign_is_decided`. Each leaf proves its sign; the tree's eight paths therefore
decide `E` for every real `T >= 0`, `c_i > 0`, `z_i > 0`. This is a finite chain of the
machine-checked per-level step, not an induction schema, and no intermediate sign is assumed:
the leaves derive `X2`'s sign from the bottom data.

The composition is a finite induction on the level count, and it is the whole of what the
certificate scalars need. Level 1's true sign is Lemma T applied to the bottom (rational)
pair; if level `i-1`'s record has its true sign by this rule, then level `i`'s record's
value `X + Y s_i` has its true sign by Lemma T applied once, because the rule reads only the
signs `sg(X)`, `sg(Y)` and `sg(X^2 - Y^2 z_i)`, all level-`i-1` records whose signs are
correct by the hypothesis. For F1 and its inner-pair certificate the level count is at most
4, so this is a chain of at most four applications, and the induction frame for more than
four levels is the item the task excludes. Nothing about the level count is assumed in the
sign rule itself.

**Why a1's chain does not cover this.** In
[b6-focus-f-f1-a1](b6-focus-f-f1-a1.md), `a_depth_two_chain_follows_the_table` and
`a_depth_three_chain_follows_the_table` are given `a0,a1,b0,b1,... > 0`; they prove that a
sum of *positive* tower values is positive. The F1 energy has negative coefficients on all
three radical terms, and its sign can be either sign or zero. The hand Lemma T is general, and
a1's .md proves it, but the *machine-checked* chain in a1 is not the F1 decision. The tree
above is.

**No independence theorem is used.** The rule tests real inequalities only. It never says
`sqrt(z_i)` is outside the lower field. The program checks the dependent case:
`the_tower_is_exact_on_dependent_radicals` decides `sqrt 2 - sqrt 8 / 2 = 0`,
`sqrt 2 + sqrt 8 > 0`, and `sqrt 8 - 3 sqrt 2 < 0` (so `sqrt 8 - 3 sqrt 2` is negative)
through the same tower `sign`.

## 3. Adversarial counterexample search

We looked for a start or a value at which the child fails. Six candidates, and what happens.

1. **An exact zero hidden by dependent radicals** (e.g. `sqrt 2 + sqrt 8 - 3 sqrt 2`). The
   tower reports `0`; `row_pm_eq` is the branch; the concrete check is
   `the_tower_is_exact_on_dependent_radicals`. No counterexample.
2. **A radicand that is zero, or negative.** At an exact valid start `q_ij > 0` because the
   places are distinct, and `1/q_ij > 0`; the energy's three radicands are positive. The
   fourth tower level (`e = sqrt(e^2)`) can have `e^2 = 0`; that level is *not added* — the
   procedure returns the constant `0` for a zero radicand (the `sqrt` method in the program).
   A negative radicand is refused. No counterexample.
3. **Order of the three radicals.** The sign rule returns the true value sign whatever the
   record; the three radicands can be added in any order, and the result is the same real
   number. We state this, and the exhaustive grid in section 4 uses several gap patterns; the
   grid compares the ordered tower against the order-free flat-sum oracle. No counterexample.
4. **`T = 0` or `T > 0` with ties.** Every branch of the tree is checked, including `T = 0`,
   `N1 = 0`, `N2 = 0`, `N3 = 0`. The tree is exhaustive by trichotomy. No counterexample.
5. **A float or a rounded decimal.** No claim uses one; the figure-eight data is read as
   `exact` fractions. No counterexample.
6. **Tracking past a hit.** The literal reading "track every exact start for every finite
   horizon" is **false**, and this is the one real correction. The collapsing Euler homothetic
   start (masses `1,1,1`; places `-10,0,10`; speeds `1/2,0,-1/2`; `E = 0`) hits at
   `t = 40/3` ([b4-f-foundations-f3-clearance-of-parabolic-orbits](b4-f-foundations-f3-clearance-of-parabolic-orbits.md),
   section 4). For `T > 40/3` there is no motion to track. The correct statement is: track
   every start until its first hit or the requested horizon. This is a scope correction, not
   a weakening of a bound; a hit at `40/3` is F2's witness.

So the sign half has no counterexample; the tracking half is false only under the
unqualified "every horizon" reading, and open (not false) on the qualified reading.

## 4. The exact energy sign for rational data

`T`, the `c_i` and the `z_i` are rational at a rational start. Build `E` in one tower with the
three positive radicands; apply Lemma T. The result is `-1`, `0` or `+1`, and it is the true
sign for every rational start. The program checks the arithmetic two other ways:

- `the_tower_and_oracle_agree_on_a_finite_grid` compares the tower with an independent
  flat-sum bracket oracle on an exhaustive grid of squared gaps, masses and rational kinetic
  energies. The oracle merges terms by square-free class and brackets each `sqrt(part)` by
  `isqrt(part 4^b)/2^b`; it returns a sign only when the bracket excludes zero. The comparison
  checks the arithmetic; the proof is Lemma T and the finite tree.
- `the_energy_sign_is_exact_on_the_figure_eight_start` checks the exact figure-eight rational
  start, where both methods give `-1`.

The inner-pair certificate applies the same rule to `E_in`, the margin `u`, `e^2`, `a`, and
the apsides; the only extra level is `e = sqrt(e^2)`, depth at most four. That depth-four
chain is the same finite chain; the task excludes the induction beyond it.

## 5. The Kepler joins, closed as algebra

Let `q` and `u` be the inner pair's relative position and velocity, `r = |q|`, `uu = |u|^2`,
`qu = q.u`, `h^2 = |q x u|^2`, and `K = G(mi+mj) > 0`. All of `r^2, uu, qu, h^2, K` are
rational at a rational start.

- **Lagrange identity.** `the_lagrange_identity_for_three_vectors` proves
  `|q|^2 |u|^2 = |q x u|^2 + (q.u)^2` and `|q x u|^2 >= 0` over arbitrary reals. So `h^2` is
  a square of a real.
- **`eps` is radical-free.** `eps = uu/2 - K/r`, `r > 0`, `uu >= 0`. Multiplying by `2r > 0`
  and squaring a nonnegative comparison gives
  `eps >= 0 iff uu r >= 2K iff uu^2 q >= 4K^2` (`q = r^2`). Both directions are
  `the_eps_sign_is_a_radical_free_rational_comparison`.
- **`e^2 >= 0` is shown, not assumed.** With `e^2 = 1 + 2 eps h^2/K^2`,
  `the_eccentricity_squared_is_a_sum_of_squares` proves
  `1 + 2 eps h^2/K^2 = (1 - h^2/(rK))^2 + qu^2 h^2/(rK)^2`, using the Lagrange identity; so
  `e^2 >= 0` (`the_eccentricity_squared_is_not_below_zero`). Thus `e = sqrt(e^2)` is a real
  number and the fourth tower level is legal.
- **The apsides solve the quadratic.** For `eps < 0`, set `a = -K/(2 eps)`, `e = sqrt(e^2)`,
  `peri = a(1-e)`, `apo = a(1+e)`.
  `the_periapse_and_apoapse_solve_the_apsis_quadratic` proves
  `2 eps rho^2 + 2K rho - h^2 = 0` at `rho = peri` and `rho = apo`, and
  `peri + apo = 2a`, `peri apo = -h^2/(2 eps)`, all over arbitrary reals. This is the Kepler
  join: the turning radii of the osculating conic are these roots. That the actual pair
  reaches them is not used at the start and is not claimed for later times; the tidal terms
  make the osculating elements vary.

The critical speed `v*` is not on the route. It is a limit of the flow; its equality is the
transcendental boundary case the task excludes. F1 reads only start scalars, all in the tower.

## 6. The enclosure interface

An enclosure is a rational closed interval `[low, high]` known to contain a real `value`.

- `low > 0` gives `value > 0`; `high < 0` gives `value < 0`
  (`a_positive_lower_bound_decides_positivity`, `a_negative_upper_bound_decides_negativity`).
- If `low < 0 < high`, the box holds a negative number and a positive one, so it cannot decide
  `value = 0` or `value != 0`
  (`a_positive_width_box_at_a_boundary_never_decides_equality`). This is the same correction
  the validated-tracking leaf records, stated as exact algebra.
- A point box (`low = high`) with `value` in it decides `value = low`
  (`a_point_box_decides_equality`).

So on the tower-sign route the interface is: use an enclosure only for a strict sign with a
margin, and decide equality and the exact start sign in the tower. A positive-width enclosure
around a boundary is never accepted as an equality test.

For the energy the interface is simpler still. `E` is an exact integral of the flow: it does
not change while no two bodies meet (`for_ever_after.the_energy_stays_the_same`, a checked
repository theorem with no `sorry` under it; cited, not re-proved). If a caller needs the sign
at a later section point, it is the sign at the start, already decided in section 4. No
enclosure and no boundary image is needed for the energy sign. The enclosure locates the
*state*, which is F2's and F3's work, not F1's sign.

## 7. Certified finite tracking: the sound rule, an instance, and the precise blocker

**The rule.** Chemlean has a proof rule `reaches`: given polynomial rates, a rational start
box, and a goal, it writes a tube-and-error certificate; the independent checker in
`chemlean/certificates.py` accepts only if no motion from the box leaves a tube and the goal
holds at the end. An accepted certificate is a proof about every motion in the box, including
a point box at one exact start. Its soundness is part of the prover's certificates, not an
added axiom; `docs/specs/orbits.md` and `docs/specs/certificates.md` were read.

**The instance.** The exact figure-eight start (masses `1,1,1`; the decimals of
`examples/follow_an_orbit.chem.py` read verbatim as exact fractions) is tracked to the rational
time `1/2` by `reaches`, with the clock added to the rates:
`the_figure_eight_start_is_tracked_to_one_half`. The theorem passes. This is a genuine
certified finite tracking of that start, not a simulation.

**The blocker for "each exact start".** What is missing is not the soundness of the rule but
its *existence* for every start and horizon. That is K4 of
[b4-x-integration-validated-flow](b4-x-integration-validated-flow.md): on a finite horizon
`[0,T]` with the orbit in a compact collision-free set of gap floor `d > 0`, for every
`eps > 0` there are rational `h`, a start box and chain boxes the verifier accepts with final
width below `eps`. K4 cannot be expressed in chemlean. Its proof uses analytic inputs that the
repository records as named `sorry`s: in
[b4-x-integration-validated-flow](b4-x-integration-validated-flow.md), K4 cites its own J1
(the field is real analytic off collisions), J3 (the interval value contains the range) and
J4 (the preconditioned Lohner/mean-value width step), and K3 uses the Taylor remainder. The
leaves name them as `sorry`s in two places:

- [b4-x-integration-validated-flow](b4-x-integration-validated-flow.md):
  `the_field_is_real_analytic_off_collisions`,
  `picard_inclusion_gives_existence_and_containment`,
  `interval_extension_encloses_the_range`,
  `lohner_preconditioned_step_shrinks_the_enclosure`,
  `analytic_ift_for_the_transversal_exit_map`;
- [b4-f-foundations-validated-tracking](b4-f-foundations-validated-tracking.md):
  `picard_lindelof_local_existence_and_uniqueness`,
  `the_interval_value_contains_the_range`,
  `taylor_remainder_with_integral_form`,
  `mean_value_theorem_for_a_C1_crossing`,
  `intermediate_value_theorem_for_a_continuous_crossing`.

Chemlean has no real analysis: no ODE existence theorem, no Taylor theorem with remainder, no
interval range theorem, and no analytic implicit function theorem.
The continuation of the motion while gaps stay positive
(`fact_the_motion_goes_on.the_motion_goes_on_while_it_stays_apart`, no `sorry` under it) is
shown by the repository, but it also rests on a hand join about functions of time. So K4's
*existence half* cannot be checked by the present rule set. Closing totality therefore has
exactly two routes, and this leaf takes neither: prove the analytic inputs by hand (an ODE
existence theorem, Taylor with remainder, an interval range theorem, the width recursion),
which is a hand proof, not a chemlean theorem; or add a validated-flow/tube rule to chemlean
with its part in `certificates.py`, its tests and an ADR, which per the repository rules is a
separate pull request. What this leaf establishes is the soundness of every certificate that
does exist, and that the sign half is independent of this question.

There is also the scoping fact of section 3 item 6: a start that collides before the horizon
has no motion to track past the collision. The correct statement is "every start, until its
first hit or the requested horizon". Deciding, from the exact data alone, whether the horizon
is collision-free is the open T2/T3 question.

## 8. Checks run

In `/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves`:

```sh
uv run chemlean          three_bodies/leaves/b6-focus-f-f1-a2.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-f-f1-a2.chem.py
uv run ruff check        three_bodies/leaves/b6-focus-f-f1-a2.chem.py
uv run ruff format --check three_bodies/leaves/b6-focus-f-f1-a2.chem.py
```

Results, exactly:

```
exact figure-eight energy sign: -1
F1 energy tree: T>=0 and three negative radical terms decided at every branch
three_bodies/leaves/b6-focus-f-f1-a2.chem.py: ok (33 theorems; resting 29 on assumptions)
```

`--sorries` prints the same `ok` line and **no `to show:` entry**: the program has no
`sorry`. The 29 "resting on assumptions" are the `given` hypotheses of the conditional
theorems: the sign hypotheses of the row and leaf theorems, the branch conditions of the
tree, the defining relations `uu r^2 = h^2 + qu^2`, `eps = uu/2 - K/r`,
`e^2 = 1 + 2 eps h^2/K^2`, the positivity of each radicand and each coefficient, and the
exact start data of the tracking instance. Each is either discharged by a theorem of this
file or is true of the rational start it is applied to; none is a gap in a proof.
`ruff check` prints `All checks passed!` and `ruff format --check` prints `1 file already
formatted`.

No float or `Decimal` is used in any claim. The only decimal text is `exact("...")`, an exact
rational.

## 9. Joins, sources, and what remains

**Proved in this file, machine-checked:** the ten sign-table rows over arbitrary reals; the
product and norm value rules; the six two-radical leaves and the actual three-radical F1
decision tree, including the exact zeros; the exact tower versus the independent bracket
oracle on a finite grid, on dependent radicals, and on the exact figure-eight start; the
Lagrange identity; the radical-free `eps` comparison; the eccentricity sum-of-squares identity
and its sign; the apsis quadratic and its sum and product; the four enclosure-interface facts;
and the figure-eight tracking instance.

**Cited, not re-proved here:** the conservation of the three-body energy
(`for_ever_after.the_energy_stays_the_same`, checked, no `sorry`), used only to say that the
start sign serves for later times; the Euler collapsing start's hit time `40/3` and the
finite-time continuation (`fact_the_motion_goes_on`); the `reaches` rule's soundness
(`docs/specs/orbits.md`, `docs/specs/certificates.md`).

**Not used:** the general Tarski-Seidenberg algorithm; the tower induction for depth above 4;
the critical-speed equality; any transcendental boundary image; any independence theorem.
These are the items the residual excludes or the sign route does not need.

**The exact residual that remains.** Close totality of certified tracking: prove K4's
existence for every exact start and every collision-free finite horizon, which needs the
analytic inputs above and a decision of the collision-free horizon (T2/T3). The validated-flow,
Kepler and enclosure *joins* on the narrow tower-sign route are closed here; what is open is
the universal existence of the tracking certificate, not its soundness and not the sign.

Sources read for this attempt: the brief of
[b6-focus-f-f1-a1](b6-focus-f-f1-a1.md) and its program (read in full, audited in section 2);
[b4-x-integration-effective-f1](b4-x-integration-effective-f1.md);
[b4-x-integration-fix-effective-f1](b4-x-integration-fix-effective-f1.md);
[b4-x-integration-f3-node](b4-x-integration-f3-node.md);
[b4-f-foundations-three-kinds-and-search-joins](b4-f-foundations-three-kinds-and-search-joins.md);
[b4-f-foundations-f3-clearance-of-parabolic-orbits](b4-f-foundations-f3-clearance-of-parabolic-orbits.md);
[b4-f-foundations-validated-tracking](b4-f-foundations-validated-tracking.md);
[b4-x-integration-validated-flow](b4-x-integration-validated-flow.md);
[b4-f-foundations-kepler-table-complete](b4-f-foundations-kepler-table-complete.md);
[a4-sign-tower](a4-sign-tower.md); `LEAF_B.md`; `CONTINUE.md`;
`three_bodies/leaves/B-NONH-AUDIT.md` (F section); `three_bodies/general_theorem.chem.py`
(F1 wording); `three_bodies/fact_the_motion_goes_on.chem.py`;
`three_bodies/fact_one_step_exists.chem.py`. Read in chemlean: `docs/specs/language.md`,
`docs/specs/cases.md`, `docs/specs/every-case.md`, `docs/specs/each-n.md`,
`docs/specs/orbits.md`, `docs/specs/certificates.md`. Quoted, **not** read: Picard-Lindelof
(Coddington-Levinson, Hartman); Moore, Neumaier, Lohner, Makino-Berz, Tucker; Tarski, Collins,
Basu-Pollack-Roy. Nothing in the proved part rests on them.
