# r3. Assembly of the inner floor (b') from the hit test and the drift (serves k7-clock)

Status: **proved-conditional**, kind reduction. The conditions are exactly the two leaf statements
below (A1, A2) and the h12 data at t = 0 (A4). Program:
[r3-k7-clock-inner-floor-assembly.totum.py](r3-k7-clock-inner-floor-assembly.totum.py). It runs:
"ok (10 theorems; resting 10 on assumptions)". `--sorries` lists **nothing**: the program has no
`sorry`. The "assumptions" are the `given` lines, which carry the two leaf statements.

## Joins by reading, and sources

* **A1. Hit-test leaf (hypothesis).** At every anchor t0 whose forward window [t0, t0 + W(t0)],
  W = 7 a(t0)^(3/2) < 19.9, lies in [0,T]: a(1-e) >= 1 - theta, theta = 2512 gamma a^4/R^3
  <= C0 p^3, at t0. Nothing here proves it. Its home is r2-g6a-hit-test-contrapositive
  (reduced). Source of its form: r2-g6a-inner-floor-from-periapsis sections 1 and 4, **read in
  full**; the cubic step theta <= C0 p^3 is a program theorem there
  (`the_periapsis_defect_is_cubic_in_p`) and is used here only as part of A1.
* **A2. Energy-drift leaf (hypothesis).** For 0 <= t0 <= t <= T, t - t0 <= 19.9:
  eps(t) >= eps(t0) - (199/10) K3 p^3, K3 = 128 gamma C1 sqrt(2 kappa)/c1^3. Source:
  r3-k7-clock-energy-drift.md, status line and statement **read** (proved-conditional on calculus);
  its proof not rechecked.
* **A3. Quantifiers.** The program proves, for one time t and one chosen anchor, an implication
  between real numbers. That the hypotheses A1, A2 are available at the anchor the case picks, and
  that the case is picked for every t in [0,T], is read in section 2, not programmed. (The case
  cover is a program theorem; the use of A1 at t0 is by reading.)
* **A4. h12 data at t = 0.** |E + 1/2| <= eta p^2 (so E >= -1/2 - eta p^2), -rho B(0) >= b0 p^2
  with b0 >= 0, Psi >= -C p^2 (h12 (ii)), and eps = E - rho B + Psi. From r2-g6a-inner-floor-from-
  periapsis J3, **read in full**; h12 itself not reread here.
* **A5. Kepler:** eps = -1/(2a) at an anchor, a > 0, e >= 0 (e is a square root, J6 there). Read.
* Reused program theorems (via `use`): `the_window_is_below_19_9`,
  `the_axis_is_at_least_the_periapsis`, `the_periapsis_defect_is_cubic_in_p`,
  `the_distance_to_the_third_body_is_half_the_scale` from the r2 program. They have no sorry.
  Nothing from that program that rests on sorry is called.
* No paper. No float run. Every number is exact.

## 1. The statement, checked and made precise

> **Lemma.** Assume A1, A2, A4. Put C' = C0 + eta + C + (199/10) K3. Let 0 < p <= p0 (section 3),
> T >= 0, and t in [0,T]. Then eps(t) >= -1/2 - C' p^2.

True as stated, with p < p0 or p <= p0 alike. One condition is added to the task text: A1 needs
a(t0) <= 2 so that W < 19.9; that is the "C p^2 <= 1/4" smallness item (a <= 1 + 4 C p^2 <= 2).
It is already among the five.

## 2. The three cases (all steps program theorems)

W(t0) < 19.9: W^2 = 49 a^3 <= 392 < 396.01 (`r2.the_window_is_below_19_9`).

**Cover** (`the_three_cases_cover_every_time`). For 0 <= t <= T: either t + 19.9 <= T; or not, and
then T >= 19.9 (case 2) or T < 19.9 (case 3). The test "t > T - 19.9" in case 2 is the negation of
case 1. Exhaustive, and the three can overlap only harmlessly.

**Anchor floor** (`the_floor_at_an_anchor`). From A1, A5, 0 <= theta <= C0 p^3 <= 1/3, 2 a w = 1,
eps = -w: eps(t0) >= -1/2 - C0 p^3. Only e >= 0 is used. (Proof: w(a - 1 + theta) >= 0 gives
w <= 1/2 + theta; the program does it with hints a e, w (a - 1 + theta), w e a.)

1. **t + 19.9 <= T.** Anchor t0 = t. Its window ends at t + W < t + 19.9 <= T, so A1 applies.
   eps(t) >= -1/2 - C0 p^3 >= -1/2 - C' p^2, as p^3 <= p^2 and the other terms of C' are >= 0
   (`case_one_t_is_its_own_anchor`).
2. **T >= 19.9 and t > T - 19.9.** Anchor t0 = T - 19.9 >= 0. **It needs its own window inside
   [0,T], and it has one:** W(t0) < 19.9 gives t0 + W < T (strictly;
   `the_anchor_window_in_case_two_ends_before_T`). So A1 holds at t0 and
   eps(t0) >= -1/2 - C0 p^3. Also 0 < t - t0 <= 19.9, so A2 gives
   eps(t) >= -1/2 - (C0 + (199/10) K3) p^3 >= -1/2 - C' p^2 (`case_two_anchor_t_minus_19_9`).
   The anchor is **not** t itself: t has no window (t + W may exceed T), which is why the drift
   step is needed.
3. **T < 19.9.** Anchor t0 = 0, no window needed: eps(0) = E - rho B + Psi
   = E + (-rho B) + Psi >= -1/2 - eta p^2 + b0 p^2 - C p^2 >= -1/2 - (eta + C) p^2, using
   b0 >= 0 (that is -rho B(0) >= 0). Then 0 <= t <= T < 19.9, so A2 at t0 = 0 gives
   eps(t) >= -1/2 - (eta + C) p^2 - (199/10) K3 p^3 >= -1/2 - C' p^2
   (`case_three_short_prefix_anchor_zero`; the term C0 p^2 >= 0 is slack).

The three program theorems and the cover together are `the_inner_floor_assembly`.

## 3. The explicit p0

p0 = min of the five conditions (all constants depend on masses and eta only):

1. p <= 1;
2. p <= c1/(4 C1) (so R >= c1/(2p) and the pair segment is >= c1/(4p) from body three);
3. C p^2 <= 1/4, i.e. p <= 1/(2 sqrt C) (so a <= 1 + 4 C p^2 <= 2 and eps < 0);
4. C0 p^3 <= 1/3, i.e. p <= (1/(3 C0))^(1/3), C0 = 321536 gamma/c1^3 (so theta <= 1/3);
5. p <= the p0 of r2-g6a-hypothesis-check (hypothesis (1), lambda <= .001).

`p0_implies_the_five_conditions`, `p_bound_from_quadratic_condition` and
`p_bound_from_cubic_condition` check that p <= min(b_i) gives each condition (monotonicity of
C p^2 and C0 p^3). The values of the five bounds are read from sections 1 and 6 of the r2 leaf.
Condition 5 is a hypothesis of A1 (it feeds the hit test); I did not reread that leaf.

## 4. Circularity

None enters through h12 (i), (ii). They are bounds r <= C1, R >= c1/p - 2 C1, a <= 1 + 4 C p^2,
|Psi| <= C p^2, E <= -1/4 at every time of a safe prefix of any length, and (r2 J3, read) they do
not use (b'). A1 uses (ii) and hypothesis (1), which uses the floor only at t0 through the hit-test
contrapositive, not (b'). A2 uses only |u|^2 <= 2 kappa (from E <= -1/4) and the tide bound (from
R, r). Case 3 uses -rho B(0) >= 0, a hypothesis of h12 at t = 0. So (b') is not an input to any of
its own hypotheses. I read this from r2 section 4, "Not circular"; I did not reprove h12 (i), (ii).
Open remark: if A1's own proof (the hit-test leaf) were found to use (b') on the window, the
reduction would be circular; the hit-test leaf states it does not (it uses only the floor at t0,
which is what it proves).

## 5. What is and is not shown

* Shown by program, with no sorry: the case cover, the window-fits facts, the anchor floor from
  the periapsis bound, the three case arithmetics, and the p0 monotonicity. Negative control: with
  19 in place of 199/10 in C' the case 2 theorem is rejected.
* Not shown here (the hypotheses): A1 (the hit-test leaf) and A2 (the drift leaf, itself
  proved-conditional on a chain rule and the mean value inequality). So "proved-conditional", not
  "proved".
* Read, not programmed: A3 (use of A1 and A2 at the case's anchor), A4, A5.
* This leaf replaces the summary theorems `the_inner_floor_holds_on_every_safe_prefix` and
  `the_eccentricity_form_at_a_time_with_a_window` of the r2 program, which called the sorried
  `sibling_hit_test_at_a_forward_anchor` and `hand_the_inner_energy_moves_at_the_rate_u_dot_tide`.
  Here those two enter as hypotheses of precise form, not as `sorry`. The eccentricity form is
  not treated (it needs time reversal and is not used by (b')).

## Checks run

`uv run totum three_bodies/leaves/r3-k7-clock-inner-floor-assembly.totum.py`:
"ok (10 theorems; resting 10 on assumptions)". `--sorries`: no gaps. Negative control on a copy
(since deleted): 19 in place of 199/10 in C' is rejected. Four theorems needed `example=` to show
their givens can hold. The full suite and ruff were not run, by instruction.
