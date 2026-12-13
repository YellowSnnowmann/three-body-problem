# r3-k7-clock-anchor-hit-test: the hit test at a forward anchor, in note 95 units (serves k7-clock, kind reduction)

Status: **reduced to one named step**, the hit test (3\*) in axis units. The lemma is true as given,
with the corrections of section 6. Everything else is checked by the program
[r3-k7-clock-anchor-hit-test.chem.py](r3-k7-clock-anchor-hit-test.chem.py), in **one theorem**,
`the_anchor_hit_test_in_95_units`. Its givens are the lemma's hypotheses, the rescaling equalities
and the output of (3\*). Every step between them is a theorem whose givens the program shows again
from those. `uv run chemlean` says "not finished (6 assertions, 20 theorems; resting 2 on sorry, 19
on assumptions)". The two resting on sorry are `sibling_hit_test_star_in_axis_units` and
`the_lemma_with_its_open_step`, which waits on it. `--sorries` is in section 8.

What this pass adds to the first attempt at this leaf (which left three sorries and glued its
theorems by reading):

* **The glue is now checked.** The first attempt could not put the chain into one theorem. The
  cause was the way it was written, not the solver. `show(...)` returns `True`, so passing an
  earlier result in `using=[...]` passes nothing. A *claim* or a *theorem* must go into `using`.
  Done that way, the whole conversion is one theorem, and the old join "glue by symbol" is gone.
* **Hypothesis (1) is no longer a sorry.** It is a hypothesis of the lemma, and here it is used
  only as an input of (3\*). The facts the conversion needs, 1/2 <= a <= 2, are proved here from
  the floor and h12 (ii).
* **H0 (rho = 1) is proved, not assumed.** It follows from the rescaling.
* **The Kepler identity (old J5) is proved.** The 3D identity |A|^2 = 1 + 2 eps |s|^2 is checked
  in coordinates. With the rescaling |s|^2 = a |sax|^2 it gives e = e0.
* **The energy floor does not need e at all.** It needs only e0 >= 0, which (3\*) gives. The
  identity 1/2 + theta - w = w (a - 1 + theta) + theta w (2a - 1) gives it for every theta >= 0,
  with no case split.

## Joins by reading, and sources

Sources, and whether I read them:

* `r2-g6a-inner-floor-from-periapsis.md`: **read in full**. Its section 1 is the statement here, and
  J1 to J4 there are its inputs.
* `r2-g6a-hit-test-contrapositive.md`: **read in full** this pass, for the exact statement of (3\*)
  (its section 1), Step 1 (e0 = sqrt(1 - |s0|^2) >= 0 at rho0 = 1) and section 4 (physical form).
  Its proof of (3\*) is **not audited**. It is status "proved" there with four hand steps, and its
  clock step rests on `r3-k7-clock-continuation`, which is **reduced** (status line read only).
* `r2-g6a-units-dictionary.md`: **read in full** this pass (sections 2 and 4: lengths over a,
  times over a^(3/2), velocities times sqrt(a), gamma does not rescale; the floor 1 is 1/a in axis
  units; the window is 7 a^(3/2)).
* `r2-g6a-hypothesis-check.md`: **read in full** this pass (statement, steps E, (a), (b)). Not
  audited beyond reading. Step (a) is re-proved here (`the_axis_is_at_least_one_half`,
  `the_axis_is_at_most_two`).
* `r2-g6a-kepler-identities.md`: statement and (i) read. Not needed: (i) is re-proved here in 3D.
* `ROUND2.md`, `README.md`, LEAF_B section H: read for the place of this leaf. Note 89, note 95,
  h12: **not read directly**, only through the leaves above. Nothing rests on an outside paper.
  No float run; every number is exact.

Joins that no program here checks:

* **J1. The hit test (3\*)** in axis units, as stated in the hit-test leaf section 1: under H0
  (rho = 1), H1+ (hypothesis (1) of note 89 at D = R_ax/2, with lambda <= 1/1000) and H2 (the
  solution exists on [0, 7]), there is t_m in [0, 6.53] with r(t_m) <= 1 - e0 + 157 lambda, where
  e0 = sqrt(1 - |s0|^2) >= 0. **Named sorry `sibling_hit_test_star_in_axis_units`.** Its output
  enters the main theorem as the givens `tm >= 0`, `tm <= 653/100`, `e0 >= 0`,
  `e0^2 == 1 - s2ax`, `rmax <= 1 - e0 + 157 lam`. Its inputs are met as follows: H0 is proved
  here; H1+ is a hypothesis of the lemma; H2 is J4.
* **J2. Vector rescaling** (dictionary section 2, with mu = 1 and floor 1). With axis quantities
  marked ax: r = a rax, R = a Rax, |uax|^2 = a |u|^2, |s|^2 = a |sax|^2 (s = q x u is bilinear:
  q scales by a, u by 1/sqrt(a)), t = a^(3/2) tax, and gamma is the same in both. Written as the
  givens `rax0 * a == r0`, `usqax == a * usq`, `s2 == a * s2ax`, `R == a * Rax`, `rm == a * rmax`,
  `sc * sc == a^3`.
* **J3. h12 and the safe prefix at t0.** h12 (ii): R >= c1/p - 2 C1 (given times p > 0), and
  eps <= -1/2 + C p^2 (given as w >= 1/2 - x, x = C p^2). The floor: every gap >= 1 on [0, T], so
  d12(t0) >= 1 and d12(t_m) >= 1. The inner energy eps = |u|^2/2 - 1/r (note 95 units).
* **J4. H2 from the window.** [t0, t0 + 7 a^(3/2)] lies in the safe prefix [0, T], so the
  solution exists on it. That is H2 for the rescaled solution on [0, 7].
* **J5. The minimum is in the window.** `the_minimum_of_the_clock_is_inside_the_window` checks
  sc tm < 7 sc. That this makes the gap floor hold at t0 + sc tm is reading (the floor holds on the
  whole prefix).
* **J6. e is a norm.** The osculating eccentricity in note 95 units is e = |A|,
  A = u x s - q/r. So e >= 0. Its square is checked here.

## 1. The statement, with quantifiers

Setting. A safe prefix [0, T] of any length, in note 95 units: the pair floor is 1, mu = 1,
eps = |u|^2/2 - 1/r, w = -eps, a = 1/(2w). R = |Y|. gamma = m3/(m1+m2). p is the small parameter
of h12.

**Lemma.** Let t0 be in [0, T] with [t0, t0 + 7 a^(3/2)] in [0, T], a = a(t0). Assume:

* (h12) at t0: R >= c1/p - 2 C1 and eps <= -1/2 + C p^2; and p <= c1/(4 C1), C p^2 <= 1/4;
* (floor) all three gaps >= 1 on [0, T];
* (1) hypothesis (1) of note 89 at t0, in axis units, with D = R/(2a), and lambda <= 1/1000.

Then, at t0, with theta = 2512 gamma a^4/R^3:

1. 1/2 <= a <= 2, and the rescaled state has rho = 1 (H0);
2. a (1 - e) >= 1 - theta, e the osculating eccentricity;
3. a >= 1 - theta, and -eps <= 1/2 + theta;
4. theta c1^3 <= 321536 gamma p^3, so theta <= C0 p^3 with C0 = 321536 gamma/c1^3;
5. c1^3 (-eps - 1/2) <= 321536 gamma p^3, that is eps(t0) >= -1/2 - C0 p^3.

The main theorem shows all of 1 to 5, given (3\*).

## 2. The unit conversion

Five symbols clash between note 95 / h12 and note 89 (the dictionary lists four, plus p):

| symbol | note 95 / h12 | note 89 (axis units) | here |
| --- | --- | --- | --- |
| length unit | the pair floor, 1 | a | 95 units; axis values end in `ax` |
| d | the floor, 1 | hit distance, 1/a | not used: (3\*) is d-free |
| lambda | gamma/nu | 2 gamma/D^3 | `lam` = note 89's |
| rho | mass ratio | 2/r - \|u\|^2 | note 89's, only in H0 |
| p | small parameter | the periapsis (hit-test leaf section 4) | h12's; periapsis written a(1-e) |

**U1. H0** (`the_rescaled_inverse_axis_is_one`). rho_ax rax = 2 - |uax|^2 rax. With
rax = r/a, |uax|^2 = a |u|^2: |uax|^2 rax = |u|^2 r. With w r + |u|^2 r/2 = 1 (definition of eps)
and 2 a w = 1: rax = r/a = 2 w r = 2 - |u|^2 r. So rho_ax = 1.

**U2. D and lambda** (`the_tide_coefficient_in_95_units`, `theta_is_157_a_lam`). D = Rax/2 = R/(2a),
lambda = 2 gamma/D^3 = 16 gamma a^3/R^3. So theta = 2512 gamma a^4/R^3 = 157 a lambda. The factor a
comes from the next step. 157 * 16 = 2512.

**U3. The window** (`the_minimum_of_the_clock_is_inside_the_window`). t_m <= 6.53 axis units is
a^(3/2) t_m < 7 a^(3/2) in 95 time. So the floor holds at t_m: rm = a rmax >= 1.

**U4. Multiply by a** (`periapsis_from_the_hit_test_in_95_units`). a rmax >= 1 and
rmax <= 1 - e0 + 157 lambda give a (1 - e0) >= 1 - 157 a lambda = 1 - theta.

**U5. e0 is the osculating e** (`the_eccentricity_vector_has_square_one_plus_two_eps_s_squared`,
`the_osculating_eccentricity_is_e0`). In coordinates, with r^2 = |q|^2:
r^2 |A|^2 = r^2 + r^2 |u|^2 |s|^2 - 2 r |s|^2, that is |A|^2 = 1 + 2 eps |s|^2. So
e^2 = 1 - 2 w |s|^2 = 1 - |s|^2/a = 1 - |sax|^2 = e0^2, and e, e0 >= 0 give e = e0. e is
dimensionless, so this is the same number in both units.

## 3. From periapsis to the energy floor

* **Axis in [1/2, 2]** (`the_axis_is_at_least_one_half`, `the_axis_is_at_most_two`). w = 1/r - |u|^2/2
  <= 1/r <= 1 by the floor, so a >= 1/2. w >= 1/2 - C p^2 >= 1/4 by h12 (ii), so a <= 2. This is
  step (a) of the hypothesis-check leaf, re-proved, so it is not a join.
* **Axis** (`the_axis_is_at_least_one_minus_theta`). a e0 >= 0 gives a >= a (1 - e0) >= 1 - theta.
  Only e0 >= 0 is used, so U5 is not needed for the energy floor.
* **Energy** (`the_energy_floor_from_the_axis_all_theta`). With 2 a w = 1:

      1/2 + theta - w = w (a - 1 + theta) + theta w (2a - 1).

  Both terms are >= 0 (a >= 1 - theta, a >= 1/2, theta >= 0). So w <= 1/2 + theta for **every**
  theta >= 0. No smallness of theta, no case split.
* **theta >= 0** (`theta_is_not_negative`): theta = 157 a lambda, and lambda D^3 = 2 gamma > 0.

## 4. theta is cubic in p

* `the_distance_to_the_third_body_is_half_the_scale`: p R >= c1 - 2 C1 p and 4 C1 p <= c1 give
  2 p R >= c1.
* `the_axis_to_the_fourth_is_at_most_sixteen`: a <= 2 gives a^4 <= 16.
* `the_periapsis_defect_is_cubic_in_p`: theta c1^3 <= theta (2 p R)^3 = 8 p^3 2512 gamma a^4
  <= 321536 gamma p^3, since 8 * 2512 * 16 = 321536.
* `the_floor_in_terms_of_c0`: c1^3 (w - 1/2) <= c1^3 theta <= 321536 gamma p^3.

## 5. The one theorem

`the_anchor_hit_test_in_95_units` takes as given exactly: the 95-unit state at t0 (a, w, r0, |u|^2,
|s|^2, R), the floor at t0 and t_m, h12 (ii) and the two smallness conditions, the rescaling
equalities (J2), the output of (3\*) (J1), e >= 0 and e^2 = 1 - 2 w |s|^2 (J6, U5), and the
definition of theta. It shows the conclusions 1 to 5 of section 1. Each `show` names step theorems
in `using`. chemlean then shows each step theorem's givens from the main givens, so no step is
joined by symbol. Each step theorem in turn calls the ones before it the same way. One example
state, a circular pair with a = 1 and R = 100, shows that the givens can all hold at once.

## 6. Corrections to the statement as given

1. **"For p <= c1/(4 C1), theta <= C0 p^3" also needs a <= 2.** That comes from h12 (ii) only when
   C p^2 <= 1/4, a second smallness condition on p. It is in the hypothesis-check leaf's p0. It is
   a hypothesis here.
2. **"a >= 1 - theta gives eps >= -1/2 - theta" needs a lower bound on a** when theta > 1/2 (with
   a = 1/20, theta = 19/20: -eps = 10 > 1/2 + theta). That bound, a >= 1/2, follows from the floor
   r(t0) >= 1 and eps < 0. So it is not an extra hypothesis. With it the step holds for every
   theta >= 0.
3. **The gaps are not the hit distance d.** (3\*) is d-free. "All gaps >= 1 on the window" is used
   only for H2 (J4) and for the pair gap at t_m (U3).
4. **Hypothesis (1) "in form (1) only" is enough.** (3\*) needs H0, H1+, H2. H0 is proved here,
   H2 is J4, and H1+ is the form (1) at D = R/(2a) together with lambda <= 1/1000. The
   hypothesis-check leaf gives both (its (b)). Its -7|w'| form implies the +7 min(0, w') form. Note
   89's other conditions (its (2), d <= 1/2) are not used. |rho - 1| <= .015 holds since rho = 1.
5. **Symbol p.** The hit-test leaf calls the periapsis p. Here p is only h12's parameter.

## 7. Negative controls

* **Rational, run in the program** (plain `assert`s at the end, exact fractions): at a = 2,
  R = 500, gamma = 1, D = R/(2a) gives 157 a lambda = theta exactly. D = R/a misses by the factor
  8. Forgetting the factor a (157 lambda) is wrong. D = R/2 (no rescaling of R) is wrong.
  157 * 16 = 2512 and 8 * 2512 * 16 = 321536. A Kepler orbit with a = 2, e = 1/2 has
  a(1-e) = 1 and -1/(2a) >= -1/2.
* **Mutated copies, in the scratch folder, each refused** (section 8 gives the messages):
  M1, 2511 in place of 2512 in the definition of theta; M2, 321535 in place of 321536 in the cubic
  step; M3, the rescaling of |u|^2 the wrong way (|u|^2 = a |uax|^2); M4, D = Rax in place of
  D = Rax/2; M5, the floor r0 >= 1/20 in place of r0 >= 1 in the a >= 1/2 step.

## 8. Checks run, and what is open

`uv run chemlean three_bodies/leaves/r3-k7-clock-anchor-hit-test.chem.py`: "not finished
(6 assertions, 20 theorems; resting 2 on sorry, 19 on assumptions)". It takes about 4 minutes.

`--sorries` lists one step:

    theorem 'sibling_hit_test_star_in_axis_units'
      to show: J1 r2-g6a-hit-test-contrapositive (3*): under rho = 1, hypothesis (1) at
      D = Rax/2 with lam <= 1/1000, and existence on [0,7], some t_m in [0, 6.53] has
      r(t_m) <= 1 - e0 + 157 lam; its clock step is r3-k7-clock-continuation (reduced)
      waiting for it: theorem 'the_lemma_with_its_open_step'

Mutations: each copy is refused at the step it breaks.

* M1 (2511): "cannot show '- 157 a lam + th == 0'" in `theta_is_157_a_lam`.
* M2 (321535): "cannot show '321535 g p^3 - c1^3 th >= 0'" in the cubic step.
* M3 (|u|^2 rescaled the wrong way): "cannot show '2 - rax0 - rax0 usqax == 0'" in the H0 step.
* M4 (D = Rax, example moved to D = 100): "'- 16 a^3 g + R^3 lam == 0' does not hold in every
  case: it fails for a = 1/50, R = 2, g = 500000000, lam = 1000, D = 100, Rax = 100".
* M5 (floor 1/20): "'- 1/2 + a >= 0' does not hold in every case: it fails for a = 1/10, w = 5,
  r0 = 2/11, usq = 1". So the floor is what gives a >= 1/2.

Open, precisely:

* **O1. `sibling_hit_test_star_in_axis_units`** (J1): (3\*) of the hit-test leaf. Its clock step
  is `r3-k7-clock-continuation`, which is reduced to calculus leaves and the bootstrap S3. Until
  those close, this leaf is reduced.
* The hand joins J2 to J6 are definitions and the rescaling of the dictionary. None of them is
  a sorry. They are reading.

Not run: the full test suite and ruff, as instructed.
