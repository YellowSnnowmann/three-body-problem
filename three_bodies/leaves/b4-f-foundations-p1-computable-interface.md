# b4-f-foundations-p1-computable-interface: the P1 computable interface (r39, r40, r41)

Status: **proved-conditional**, `strict_closed = false`. The three P1 computability
obligations are stated with exact hypotheses and proved modulo named `sorry` steps. Nine
named `sorry`s remain (was 11). Two are gone, and one old statement was found to be wrong:

* the KS **projection** `ks_regularised_field_projects_to_cartesian` (r40) is now **proved**
  as an exact polynomial identity, after correcting its hypotheses (a fiber condition the
  old statement omitted);
* the **interval-Newton** step (r40) is **dropped**: the CERT contract does not need it, and
  bisection refines the crossing bracket with only monotonicity plus IVT (no mean-value
  theorem).

This leaf attacks the lemma `b4-f-foundations-p1-computable-interface` itself, not a nearby
easier statement. Its parts are the residuals `f-foundations-r39` (zero speed iff zero gap),
`f-foundations-r40` (certified prefix) and `f-foundations-r41` (effective section). Program:
[`b4-f-foundations-p1-computable-interface.chem.py`](b4-f-foundations-p1-computable-interface.chem.py).

## 0. What changed from the previous attempt, and from the three earlier leaves

The body re-derives and cross-checks the three earlier leaves
(`p1-zero-speed-iff-gap-zero`, `p1-certified-prefix`, `p1-effective-section`), which stay in
place; this leaf supersedes their status lines. New in the attack session:

* **Proved (r40):** the KS projection. With `r = |u|^2`, `dt = r dtau`,
  `u'' = (eps/2)u + (r/2)L(u)^T P`, `eps = (2|u'|^2 - kap)/r`, and the KS **fiber condition**
  `a4 b1 - a3 b2 + a2 b3 - a1 b4 = 0`, one has `q'' = -kap q/|q|^3 + P` in the physical time.
  Both the pure (P = 0) and perturbed identities are machine-checked.
* **Correction (r40):** the old statement of the projection omitted the fiber condition and is
  **false** without it. Machine check: the residual `q'' + kap q/|q|^3` equals
  `-(a4 b1 - a3 b2 + a2 b3 - a1 b4) * 4 (a1 b4 + a2 b3 - a3 b2 - a4 b1) / |u|^6`. The fiber
  condition `row4 . u' = 0` makes the fourth component of `2 L(u) u'` vanish; it is a genuine
  hypothesis of the horizontal lift, not a consequence of `q4 = 0` and not a technicality (the
  regularised field preserves it, checked below).
* **Proved (r40):** the KS Jacobian `dq/du = 2 L(u)` (first three rows), and the planar
  Levi-Civita projection `q = w^2`, `dt = |w|^2 dtau`, `w'' = (eps/2)w`, where no fiber
  condition is needed.
* **Dropped (r40):** `interval_newton_contraction`. The CERT contract only needs a closed
  interval containing the one transversal crossing; a step bracket gives it, and bisection
  halves it using only uniqueness (mean-value inequality J10 plus checked arithmetic) and IVT
  (J5). No mean-value contraction estimate is needed.
* **Reduced (r40):** `validated_step_existence_and_inclusion` is re-documented as a rule of the
  language, not new mathematics: the `reaches` rule supplies a validated step with inclusion
  and wrapping control (Taylor model plus Lohner), certificate-checked by a separate checker.
  It is demonstrated on a Newtonian radial field (`a_validated_radial_prefix_...`).
* Everything else is restated with its exact hypotheses. The count went from
  1 + 4 + 7 = 12 (two attempts ago) to 1 + 2 + 6 = 9.

## 1. Joins made by reading (no program checks these)

J1. Notes 15 and 16, sections 1 to 6, are hand proofs under review; note 16 itself says
   "It needs review". They supply `R''` bounds, the compact inner family, spin loss, the
   clock (1), the transport estimate, the cone argument and the section-6 table.
J2. Determinism of the ODE: the shot from crossing data is the actual orbit.
J3. Units `K = G(m1+m2+m3) = 1`; then `G m_k <= 1`. The formulas of note 15 are physical and
   are used after this rescaling.
J4. The mean-value inequality on a segment: `|f(P)-f(P0)| <= sup|grad f| |P-P0|`. Elementary
   calculus. Used for the segment lemma and, via the transport, for r41.
J5. Connectedness (intermediate value) for the critical speed in note 16 section 2.
J6. Scalar bounds are used one pair at a time, through `|x_j-x_i|/r_ij^3 = 1/r_ij^2`.
J7. The energy law `T = E + U` with `T >= 0`, in the centre-of-mass frame.
J8. The planar Levi-Civita algebra of `s2-validated-segment-floor.chem.py` is the one checked
   again here in `the_planar_levi_civita_projection`; it is not re-read there.
J9. The fiber condition `row4 . u' = 0` is the horizontal-lift choice for the physical KS lift,
   not a consequence of `q4 = 0`. (`q4 = (L(u)u)_4 = 0` holds for every `u`, so `d(q4)/d tau` is
   the zero fourth row of the Jacobian, `0`; it is **not** `2 (L(u)u')_4 = 2 row4 . u'`, which is
   a separate quantity.) The condition is consistent: `row4 . u'' = 0` for the regularised field
   (`the_ks_fiber_condition_is_preserved_by_the_regularised_field`), so once imposed it persists.
   Reading only, for the gauge choice.
J10. The continuous content behind every "checked" scalar step. Where a theorem below is called
   a check, it checks a **discrete arithmetic** statement, not a statement about derivatives:
   a derivative identity such as `d/dt (R'^2 - 4/R) = 2 R' (R'' + 2/R^2)` (section 4.1) is
   computed by hand, and the program checks only the algebraic inequality it reduces to; the
   step from `g' >= c > 0` on `[a,b]` to `g(t2) - g(t1) >= c (t2 - t1)` is the mean-value
   inequality (J4), and the program checks only that two zeros with that difference inequality
   are impossible (`transversal_crossing_is_unique_when_the_derivative_is_positive`); the
   existence of a zero between a negative and a positive value is the intermediate value
   theorem (J5), and the bisection half is checked as arithmetic
   (`bisection_keeps_the_sign_change_and_halves_the_bracket`). These joins are elementary
   calculus and are not re-derived in chemlean. The bisection route needs no mean-value
   *contraction* estimate, which is what the dropped interval-Newton step required; that is the
   only sense in which "no mean-value theorem" is claimed.

## 2. Sources and read status

| Source | Status |
| --- | --- |
| `three_bodies/notes/15-b-excursion.md` | **read** in the attack session, in full |
| `three_bodies/notes/16-b-radial-graph.md` | **read** in the attack session, in full |
| `chemlean/docs/specs/language.md`, `every-case.md`, `orbits.md`, `growth.md`, `each-n.md`, `cases.md`, `sorry.md` | **read** in the attack session |
| `p1-zero-speed-iff-gap-zero.{md,chem.py}` | **read** |
| `p1-certified-prefix.{md,chem.py}` | **read** |
| `p1-effective-section.{md,chem.py}` | **read** |
| `LEAF_B.md`, `CONTINUE.md`, `B-NONH-AUDIT.md`, `leaves/README.md` | **read** |
| `s2-validated-segment-floor.chem.py` | **read** |
| Picard-Lindelof, Gronwall, interval Newton | textbook, **quoted from memory, not read** |
| Kustaanheimo-Stiefel regularisation, Banach trilinear norms | textbook, **quoted, not read** |

Nothing rests on a source that was only quoted: each such step is a named `sorry`, listed in
section 8. The notes were read in the attack session and their constants are re-derived below.

## 3. The lemma and its parts

Throughout: positive masses, `G = 1` unless rescaled, `E < 0`, a hit floor `d > 0`, NOHIT
(every gap stays `> d`), NOPOS (no escape with positive limiting speed). Fix a pair `p`,
`R = R_p`, S0 the section of part C. Put `g = v* - R'` at an outward crossing, `v*` note 16's
unique critical speed.

**P1-CI.** (I) [r39] Under Hypothesis A, `R -> infinity` iff some outward crossing at
`S >= S0` has `g = 0`; the universal "every outward crossing" form is not a consequence.
(II) [r40] A finite certified prefix decides a crossing: the procedure `CERT` is sound, and
complete under a margin; `HIT` completeness is not claimed. (III) [r41] An explicit computable
S0 works for notes 15 and 16, giving `D(t) <= z(t)/1000`; for the note-16 section-7 family the
formula exceeds `10^780`.

## 4. Part I (r39): zero speed iff zero gap, under Hypothesis A

### 4.1 Speed range and the two monotone tests

At an admissible outward crossing at `S >= S0`, the data lie in the compact inner family (J1)
and `v = R'` lies in `[0, 3/sqrt S]`. If `R'^2 > 4/S`, the fast test `R'^2 - 4/R` only grows
(the derivative identity `d/dt (R'^2 - 4/R) = 2R'(R''+2/R^2)` is hand calculus, J10; the
checked `the_fast_test_only_grows` verifies its algebraic reduction
`2R'(R''+2/R^2) >= 0` for `R' >= 0`, `R'' >= -2/R^2`), so a
positive limit speed follows (`a_fast_ascent_has_a_positive_limit_speed`) and NOPOS excludes
it. Hence `R'^2 <= 4/S`, giving `R' <= 2/sqrt S <= 3/sqrt S`
(`the_gap_is_never_negative_under_no_fast_escape`). So `g >= 0`.

### 4.2 Part (a): a critical crossing forces a zero-speed escape

At a crossing with `g = 0`, `R' = v*`. By J2 the tail is the critical shot of its own data, so
on it `R'^2 <= 4/R` and `R'^2 >= 1/R` (note 16 section 2). Thus `R' > 0`, `R` is strictly
increasing, `R -> infinity`, and `R' -> 0`. Since `R'^2 - 4/R` cannot increase from `<= 0`, no
fast escape occurs, and no turn occurs (a turn needs `R'=0` with `R''<0`, excluded by
`R'^2 >= 1/R`). Every later outward crossing of any `S' > S` is on the same ascent, with data
in the family; by uniqueness of `v*` at `S'` (J1) it again has `g = 0`. This uses no NOPOS.

### 4.3 Part (b'): escape plus Hypothesis A forces zero gap

Hypothesis A: the last outward crossing `t_c` of `R = S1` (`S1 >= S0`) is admissible
(`r_p <= a`, inner state in the compact family). `R -> infinity` alone does **not** give A: if
the other pair is the bound one, `r_p` grows and no crossing of `R_p` is admissible. Reading
note 15's persistence (J1): if pair `p` stays bound, then `r_p < a` for all large `t`, so A
holds for large `S1`. **So A is not an independent hypothesis for the bound pair**; it is a
consequence of NOHIT plus `E < 0`, read from note 15. No program checks this (join).

Proof. Let `tau = sup{t : R(t) <= S1}` (finite). On `[t_c, infinity)` there is one exterior
ascent with the inner state in the family, so `R'' <= -1/(2R^2) < 0` (J1). Hence `R` is
concave. A concave function with `R -> infinity` cannot have `R' <= 0` anywhere (then `R'`
stays non-positive and `R` decreases). So `R' > 0` throughout and `R'` decreases to a limit
`c >= 0`; NOPOS gives `c = 0`. Then `R'^2 <= 4/R` eventually, and since `R'^2 - 4/R` is
non-decreasing it is `<= 0` for all later times: fast escape never occurs. So the orbit is
unresolved forever with `R -> infinity`, `R' -> 0`. `R` is strictly increasing, so each
`S >= S1` is crossed once, with data in the family and speed in `[0,3/sqrt S]`. By uniqueness
of `v*` at that `S`, `R' = v*`, i.e. `g = 0`. QED.

### 4.4 Why the universal form is not a consequence (r39)

The statement "if `R -> infinity`, every outward crossing of every `S >= S0` has `g = 0`" does
not follow: an orbit may cross `S0` outward, turn (`g > 0`), re-enter, interact, and leave for
good only later; the early crossing then has `g > 0`. Note 15 has a concrete such crossing: in
its planar example with `w = 3/10` the third body crosses `R = 100` outward, turns at
`R <= 500`, and returns; that crossing has `g > 0`. The proof of (b') genuinely uses A to
discard all crossings before `t_c`. **Obstruction, precise:** this leaf proves the universal
form is *not implied*; it does **not** construct an orbit with an early noncritical crossing
followed by a critical escape. That would need one three-body orbit that both turns early and
later escapes at zero speed, which is an open choreography question; note 15 leaves the fate of
its own example open. The correct usable form is (b'): every outward crossing **after the last
admissible one** has `g = 0`.

**Named `sorry` for Part I** (S1): `p1_zero_speed_iff_gap_zero` stands for J1: the note 15/16
`R''` bounds, the compact inner family along the whole later ascent, and uniqueness of `v*` at
every `S >= S0` with the same constants.

## 5. Part II (r40): a certified prefix decides a crossing

### 5.1 The procedure (sound, finite prefix)

Data: rational masses, `G`, states, `d > 0`, `S0`, time `T > 0`, far body `k`. On `[0,T]` the
procedure takes validated steps, certifies the floor `r_ij > d`, and lists the outward and
inward transversal roots of `g(t) = R_k(t)^2 - S0^2`, with interval enclosures of the crossing
state and an exact periapse count of each pair. `CERT(T,...)` asserts exactly those facts on
`[0,T]` and nothing beyond.

**Theorem (soundness, proved-conditional).** Every returned `CERT` is correct.

Proof. A validated step: if `X_n` encloses the state at `t_n` and `X_n + [0,h]f(B) subseteq B`
with `r_ij(B) > d`, then the solution exists, is unique and stays in `B` on `[t_n, t_n+h]`
(S2, the `reaches` rule), so every true gap is `> d` (checked scalar
`the_floor_is_sound_from_an_enclosure`). The box test needs `eps + hF <= rho`, not `hF <= rho`
(checked `a_box_that_Picard_maps_into_itself_needs_eps_plus_h_F_at_most_rho`). `X_0` is exact,
so induction covers `[0,T]`. If `h` has a floor there are at most `T/h + 1` steps (checked
`the_count_of_steps_is_finite_and_explicit`). A crossing step with `g` of one sign has no root;
a step with `g' > 0` and `g(t_n) < 0 < g(t_{n+1})` has exactly one root, since `g` is strictly
increasing (`g' > 0` gives `g(t2)-g(t1) >= c(t2-t1)` by the mean-value inequality, J10; the
discrete contradiction is checked by
`transversal_crossing_is_unique_when_the_derivative_is_positive`; existence is IVT, J5). The
floor, the root count and the periapse count are therefore correct. QED.

**Completeness (S3).** If the true prefix has all gaps `>= d + delta` and all roots are
transversal, then with small enough `h`, high enough order and fine enough rounding the
procedure returns `CERT`. The *true* propagation width obeys
`eps_N <= exp(LT)(eps_0 + C h^p T) -> 0` (Gronwall). That the *computed* enclosure has this
width (no extra wrapping blow-up) is what the `reaches` rule controls with its Taylor model and
Lohner box. What is **not** shown is termination within budget for every concrete input; the
residual is that the rule accepts given enough precision, which is a statement about parameters,
not a running time.

**HIT is not decided complete.** If an enclosure shows a gap `< d` the run may report `HIT`,
which is sound; but a tangent touch at exactly `d` is never resolved by interval arithmetic, and
whether the run returns `HIT` rather than `FAIL` is not claimed (r40). Exact equality at `d`
belongs to the F-branch.

### 5.2 The crossing bracket: bisection, not interval Newton

The CERT contract needs, for each crossing, a closed interval containing exactly one transversal
root. A *step* already gives that: the step where `g` changes sign, with `g' > 0` certified, has
one root (uniqueness: mean-value inequality J10 plus the checked arithmetic; existence by IVT,
J5). To narrow the interval, bisection suffices:
with midpoint `m` and `g(m) < 0 < g(b)` the right half `[m,b]` still has a sign change and width
`(b-a)/2` (checked `bisection_keeps_the_sign_change_and_halves_the_bracket`). The halving is
checked arithmetic; monotonicity and the sign change are J10 and J5. This uses no mean-value
*contraction* estimate; so it replaces the old interval-Newton step,
which needed one and is dropped. The contract is met by the step bracket, so
nothing is lost.

### 5.3 The spatial KS geometry and projection are proved (r40)

With `u = (a1,a2,a3,a4)` and the KS matrix `L(u)` (rows `(a1,-a2,-a3,a4)`, `(a2,a1,-a4,-a3)`,
`(a3,a4,a1,a2)`, `(a4,-a3,a2,-a1)`), the program proves exactly:

* `q = L(u)u` has fourth component `0` (`the_ks_map_lands_in_three_space`);
* `|q|^2 = q1^2+q2^2+q3^2 = (a1^2+a2^2+a3^2+a4^2)^2`
  (`the_ks_gap_is_the_four_square_length`), so the physical gap is `|q| = |u|^2` and the floor
  test `r > d` is `|u|^2 > d`;
* `L(u)^T L(u) = (u.u) I_4` (`the_ks_matrix_is_a_scaled_rotation`);
* the contracted velocity relation `q.(L(u)u')_{1,2,3} = (u.u)(u.u')`
  (`the_ks_velocity_relation_through_orthogonality`);
* the **Jacobian** `dq/du = 2 L(u)` on the first three rows
  (`the_ks_jacobian_is_twice_L_row1/2/3`), the derivative of `q = L(u)u`;
* the **projection** (`the_ks_regularised_field_projects_to_cartesian`): with `r = |u|^2`,
  `dt = r dtau`, `u'' = (eps/2)u + (r/2)L(u)^T P`, `eps = (2|u'|^2 - kap)/r`, and the KS fiber
  condition `a4 b1 - a3 b2 + a2 b3 - a1 b4 = 0`, one gets `q'' = -kap q/|q|^3 + P`;
* the planar Levi-Civita projection `q = w^2`, `dt = |w|^2 dtau`, `w'' = (eps/2)w`, giving
  `q'' = -kap q/|q|^3` with no fiber condition (`the_planar_levi_civita_projection`);
* the fiber condition is a **consistent hypothesis**, not a consequence of `q4 = 0`:
  `row4 . u'' = 0` for the regularised field, so once `row4 . u' = 0` holds it persists
  (`the_ks_fiber_condition_is_preserved_by_the_regularised_field`,
  `the_fiber_components_vanish`).

**The correction.** Without the fiber condition the projection is FALSE. The program proves
`q'' + kap q/|q|^3 = -(a4 b1 - a3 b2 + a2 b3 - a1 b4) * 4 (a1 b4 + a2 b3 - a3 b2 - a4 b1)/|u|^6`
(`the_ks_projection_fails_without_the_fiber_condition`), which is **not identically zero** (e.g.
at `a=(1,1,1,1)`, `b=(0,0,0,1)` it equals `1/16`), so the bare statement is false. The fiber
condition is `row4 . u' = 0`, the horizontal-lift choice; it is consistent because the
regularised field preserves it (`row4 . u'' = 0`, checked). It is **not** forced by `q4 = 0`:
`q4 = (L(u)u)_4 = 0` for every `u`, so `d(q4)/d tau` is the zero fourth row of the Jacobian and
says nothing about `row4 . u'`. So the old statement was incomplete, and the corrected one is now
machine-checked.

**Named `sorry`s for Part II.** S2 `validated_step_existence_and_inclusion` (a rule of the
language, not new mathematics; demonstrated by
`a_validated_radial_prefix_decides_an_outward_crossing`); S3
`enclosure_width_tends_to_zero_as_precision_grows` (termination of the rule within budget for
each input). The old `ks_regularised_field_projects_to_cartesian` and `interval_newton_contraction`
sorries are gone.

## 6. Part III (r41): an explicit computable S0

### 6.1 Corrected statement (P1-ES)

Fix masses, `G`, a pair `(i,j)` with third body `k`, `K = 1`; `eps0 < 0`, `sigma > 0`, a
crossing `R = S` with inner energy `eps0`, inner spin `s0 >= sigma`, outer `|b| <= H`, and
`v in [0,3/sqrt S]`. Put `W = -n eps0/2`, `a = 2A/W`, `f = G m_k(m_i+m_j)`, `J = max(1,f/n)`,
`C = 64 J B^2`. Then there is an explicit computable `S0` such that for all `S >= S0` the total
energy is `<= -W`, the pair stays in `D = {eps <= -W/(2n), h >= sigma/(2n)}` while the ascent is
unresolved, and the conclusions of note 16 sections 3 and 4 hold, in particular
`D(t) <= z(t)/1000`.

### 6.2 The constants and the nine conditions

With `w0 = W/(2n) = -eps0/4`, `h0 = sigma/(2n)`, `w1 = w0/2`, `h1 = h0/2`, `r1 = h1^2/(2 kappa)`,
`u1 = sqrt(2 kappa/r1)`, `r_max = kappa/w1`, `P1 = 2 pi kappa (2 w1)^(-3/2)`, the Kepler
variation bounds give `M1 = exp(P1 + 4 pi kappa^2/h1^3)`, `M2 = L2 P1 M1^2` with
`L2 = 6 kappa/r1^4`, and then an explicit `B >= M1`. `S0` is the maximum of nine explicit
numbers: `4a`, `a+2f/W`, `8H^2/3`, `100`, `1024a`, `(4096H)^2`, `(20000C)^2`, `f(9+H^2)/W`,
`(56 n G m_k a^2/(3 sigma))^(2/3)`. Each is a computable function of `(masses, G, eps0, sigma,
L, H)`. That every `S >= S0` meets all nine is checked
(`the_nine_condition_list_is_met_by_every_section_above_the_maximum`).

The scalar steps that close the chain are all checked: the clock (1)
(`two_shots_unresolved_past_the_clock_have_a_small_speed_gap`); the transport closing
`D <= C(3z+8(z+D))` with `C/sqrt S <= 1/20000` gives `D <= z/1000`
(`the_transport_inequality_closes_for_a_large_section`); the cone estimate
(`the_cone_estimate_keeps_the_cone`); the direction condition
(`the_direction_condition_follows_from_two_size_conditions`); the inner-energy lower bound
(`inner_energy_is_bounded_below_by_the_spin`), the periapse lower bound
(`periapse_is_at_least_half_the_semilatus_rectum`); the trilinear diagonal bound
(`the_diagonal_value_of_the_third_derivative_of_one_over_r_is_at_most_six`); the revolution
integral (`the_revolution_integral_of_the_tidal_norm_is_four_pi_kappa_squared_over_h_cubed`);
and the Part-2 spin inequality chain (`the_tidal_spin_inequality_chain_of_part_two`).

### 6.3 The segment lemma (proved, unchanged)

`neighbourhood_segment_in_D_prime` was a `sorry` two attempts ago and is discharged. On the
`r1/2`-ball around `D`, `r >= r1/2`, so `|grad_q eps| = kappa/r^2 + |u| <= 4 kappa/r1^2 + u1` and
`|grad h| <= |u| + |q| <= u1 + r_max`; the cross-norm gradients are the exact identities
`| |w|^2 p - (p.w) w |^2 = |w|^2 h^2` and `| |p|^2 w - (p.w) p |^2 = |p|^2 h^2`
(`the_gradient_in_position_of_the_cross_norm_is_the_velocity_norm`,
`the_gradient_in_velocity_of_the_cross_norm_is_the_position_norm`). With
`Gm = 4 kappa/r1^2 + u1 + r_max + 1` and `rho = min(r1/2, (w0/2)/Gm, (h0/2)/Gm)`, the mean-value
inequality (J4) gives the two margin chains
(`a_segment_point_close_to_the_family_keeps_the_energy_margin`,
`a_segment_point_close_to_the_family_keeps_the_spin_margin`). Only J4 is a hand join.

### 6.4 Size: the corrected 10^780

The `K = 1` formula needs `B >= exp(4 pi kappa^2/h1^3)`. For the note-15 pair rescale time by
`c^2 = 1/6`: `kappa' = 2/3`, `h1' = 1/(2 sqrt 6)`, so
`4 pi kappa'^2/h1'^3 = (768/9) pi sqrt 6 > 656` using `pi > 314/100` and `sqrt 6 > 2449/1000`
(`the_generic_threshold_is_far_above_the_special_family_threshold` checks the integer
inequalities and `2449^2 < 6*1000^2`). Then `C >= B^2`, `S0 >= (20000C)^2 >= B^4 >= exp(4*656)`,
and `exp(2624) > 2^2624 > 10^780`. The earlier draft's `10^1900` is **withdrawn**: it fed the
physical `K = 6` numbers into the `K = 1` formula. The value `10^780` is a conservative lower
bound (the chain actually gives `10^1139`), a bound on the *formula*, not the true threshold.

### 6.5 Part 2: the spin floor from `d`

For an actual orbit with `E < 0`, NOHIT at `d`, and a crossing at `R = S`, note 16 section 6
gives the inner spin `>= sigma` with `sigma = n sqrt(kappa d)/4`, `V = 2 sqrt(2 P_pot/(d m_min))`,
`T = 5 a^2 V/kappa`, `S >= 2VT`, plus two tidal conditions with factor `128`. The argument: if
the spin were `<= sigma`, then `r'' <= -kappa/(2a^2)` for time `T` while `|r'| <= V`, impossible.
The chain is the checked `the_tidal_spin_inequality_chain_of_part_two`. The reading of note 16
section 6 that produces `V`, `T`, `sigma` is the named `sorry` S6.

**Named `sorry`s for Part III.** S4 `transport_estimate_with_B`; S5
`kepler_flow_variation_bounds`; S6 `spin_and_energy_persist_on_ascent`; S7 `cone_improvement`;
S8 `critical_shot_exists` (J5); S9 `spin_floor_from_hit_floor`.

## 7. What the interface supplies to P2 and P3, and what it does not

* P2 needs one crossing with `g = 0`. Part I gives that the final ascent's crossings are all
  critical, and Part III gives that S0 is computable, so a candidate crossing can be tested by a
  finite check. **But** an enclosure of a crossing state cannot prove equality `R' = v*`; it only
  gives brackets. Exact `g = 0` is the open core c3, untouched here.
* P3 needs the tail after the critical crossing. Part I gives `R > S1`, `R -> infinity`,
  `R' -> 0`, no fast escape and no turn; that is the single shot P3 must check.
* The prefix `CERT` gives an exact finite past with floor `> d` and exact counts. It says nothing
  for `t > T`. The `a_validated_radial_prefix_...` theorem shows the crossing step is a language
  rule, not new mathematics.
* The interface does **not** show that a crossing of `S0` exists on a given orbit, nor that
  Hypothesis A holds for a given orbit, nor that the inner spin is `>= sigma` except under
  Part 2's explicit conditions. Those are P's remaining content.

## 8. Checks

```sh
uv run chemlean three_bodies/leaves/b4-f-foundations-p1-computable-interface.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-f-foundations-p1-computable-interface.chem.py
```

Results this session (verbatim):

```text
... .chem.py: not finished (46 theorems; resting 9 on sorry, 26 on assumptions)
--sorries lists exactly: p1_zero_speed_iff_gap_zero; validated_step_existence_and_inclusion;
   enclosure_width_tends_to_zero_as_precision_grows; transport_estimate_with_B;
   kepler_flow_variation_bounds; spin_and_energy_persist_on_ascent; cone_improvement;
   critical_shot_exists; spin_floor_from_hit_floor.
```

The 26 theorems "resting on assumptions" are the checked conditional implications (their
`given` hypotheses); they are verified, not open. The KS projection, the Jacobian, the planar LC
projection, the fiber correction, the fiber-preservation identity and the `reaches` crossing are
among the non-`sorry` theorems.
No claim was weakened to pass: the withdrawn `10^1900`, the withdrawn `delta^{3/2}` step-size
claim, the universal "every crossing" form, and the corrected fiber hypothesis are all recorded,
not hidden. One wrong join was found and corrected in this review: the fiber condition is the
horizontal-lift choice, **not** a consequence of `q4 = 0` (J9 and section 5.3 were rewritten; the
preservation is now machine-checked).

Second repair round (this session): the independent verdict's one unfixed item, that the two
crossing theorems are scalar arithmetic while the calculus around them was called "checked",
is repaired by join J10 and matching wording in sections 0, 4.1, 5.1 and 5.2 and in the two
theorem docstrings. No theorem statement, hypothesis or constant changed; the count is the same
46/9/26 and the `--sorries` list is identical. Ruff reports the same 38 pre-existing style
findings as the committed file (none in the edited lines); `ruff format --check` fails on this
file, but it failed identically before the edits and the repo-wide check reports 436 files to
reformat, so this is the repository's known state, not a regression from this round.

## 9. Remaining blockers (honest)

1. J1: notes 15 and 16 are hand proofs under review. Every part inherits them.
2. S2: the validated step is the `reaches` rule; its *general* termination-in-budget is not a
   theorem chemlean proves, so completeness (S3) stays a named `sorry`.
3. S4 to S9: the transport / Kepler / spin / cone / spin-floor steps are inherited note
   constants; S8 is IVT.
4. Exact equality `g = 0` (P2, core c3), existence of an admissible crossing, and iff-ness of
   Hypothesis A are **not** closed by this interface.

`strict_closed = false`. This is progress on the pieces, not a closed node.
