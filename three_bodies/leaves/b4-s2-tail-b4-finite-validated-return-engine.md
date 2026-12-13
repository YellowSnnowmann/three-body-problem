# b4-s2-tail-b4: the finite validated return engine

Serves node S2 of `LEAF_B.md` (the finite half, case (a)), kind computation.
Covers residuals **s2-tail-r19** (L2), **s2-tail-r20** (L3), **s2-tail-r21**
(validated segment floor), **s2-tail-r27** (box transversality) and **s2-tail-r41**
(m1o re-entry), for the finite S2(a) engine. The residual ids are the ones of
`B-NONH-AUDIT.md` section 4 (r18-r22 lists ID/L2/L3/segment floor/H-jump; r23-r29
lists box transversality at r27; r36-r41 lists m1o re-entry at r41).

Program: `b4-s2-tail-b4-finite-validated-return-engine.chem.py`.
`uv run chemlean`: **31 theorems, 8 resting on a named `sorry`, 19 on `with given`
assumptions.** `--sorries` lists exactly the eight named below.

## Status

**proved-conditional.** The *engine* is assembled from its three parts and the
*termination and cost bound is proved*. Soundness, completeness, the L2 admission
step, the L3 chain and the same-pair map are each proved by hand **except for the
eight named `sorry` steps** (three textbook enclosure facts, one completeness
constant existence, one mean value inequality, one ODE/IVT continuation, the
regularised spatial form, and the S2 next-launch identity) and the joins made by
reading listed in section 12. No step is a float result. This is not closure: a
`sorry` and read-only joins remain, so `strict_closed = false`.

What is new here over the source leaves:

* The three source routines (L1's `V`, `s2-validated-segment-floor`'s step control
  (C1)-(C5), `r2-g3-s2-box-transversality-certificate`'s interval Newton) are **one
  engine** with a single termination proof and a single cost bound (Theorem E1).
* The **cost bound is general**: `N_steps <= T/hmin + 1` and
  `N_trials <= N_steps * (ceil(log2(hmax/hmin)) + 2)`, proved by hand and checked.
* **L2 completeness is quantitative** (`completeness_of_admission_holds_for_a_small_enough_box`):
  a finite box width `w` suffices whenever the true crossing margin `mu(z*) > u'`.
  The source leaf only asserted this in the limit.
* The **regularised spatial form is separated** from the spatial gap-floor claim:
  Form 1 (Cartesian, any dimension D) **covers 3D completely**; the KS form is the
  optional extra and is the one named `sorry`.
* The **same-pair next-launch map** is assembled with the *sharp* `C S^-3/2` loss
  (m1o Theorem A) and the *corrected* dressed energy `Ibar = I - g` (r2-g2
  energy-adiabatic-defect Theorem 1), replacing the refuted `I + <W2>`.

## 1. Setting and the corrected lemma

`G = 1`, exact rational masses `m_i > 0`, `M = m_1+m_2+m_3`, hit distance `d > 0`,
section `S`. Positions `x_i in R^D`, `D = 2` or `3`; state `z = (x, v)`; gap
`r_ij = |x_i - x_j|`. The true orbit is the maximal solution of Newton's equations,
which may end at a collision; the lemma assumes nothing about it. Write `S1` for the
section of `the_end_state` and take `S = max(S1, 6b0)` where a gate width `b0` is used.

**The engine `V*`.** Inputs, all rational: the masses; a rational box `B0` of the
state at a time `t0` (for an exact start, `t0 = 0` and `B0 = {x}` of width `0`); the
floor `d`; the horizon `T`; the Taylor order `p >= 1`; step bounds `0 < hmin <= hmax`;
a gap tolerance `eta > 0`. It runs on the **augmented polynomial field** `F` of
section 3 and returns either **success** with a list of `(B_k, [s_k, s_{k+1}],
lower_k)` and an exit box, or a reported **failure** (a step under `hmin`, or the
gap test failing). Autonomy makes `s_k = t - t0` a relative time, so `t0` is never
used and need not be rational.

**Corrected lemma.** Let the true image of `B0` be the set of true states for
`s in [0,T]`.

1. **(E1, termination and cost)** For every rational input, `V*` stops after at most
   `T/hmin + 1` accepted steps and `(T/hmin + 1)(ceil(log2(hmax/hmin)) + 2)`
   halving-trials, each a finite number of exact rational interval operations on the
   fixed polynomials `F_j`. (section 4.)
2. **(E2, soundness)** If `V*` reports success on `B0` over `[0,T]`, then for **every**
   `z0 in B0` the true orbit exists on `[0,T]`, lies in the recorded tube, and on
   each step every gap is at least the recorded rational `lower_k`. In particular
   the orbit has no collision on `[0,T]` and every gap is `>= d` there. (section 5.)
3. **(E3, completeness)** If `B0` is an exact point (`w_0 = 0`) whose true orbit has
   all gaps `>= g* > d` on `[0,T]`, then for every `eps > 0` there are `p, hmax,
   hmin` for which `V*` succeeds, and:
   * the true orbit is enclosed on `[0,T]` and all gaps `>= d` there;
   * if the crossing `R = S` is transversal (`dR/dt >= tau > 0` at the crossing),
     the interval Newton step encloses a unique exit time `t*` in a rational window
     and an exit box of width `< eps`; the true orbit crosses `R = S` outward there,
     and every gap is `>= d` at the crossing.
   The constant existence is the named `sorry` `validated_enclosure_convergence`.
   (sections 6, 7.)
4. **(L2, admission from an enclosure)** If an enclosure `B(c, w)` at a nearby time
   `t'` satisfies H-box, H-vel, H-label, H-trans (`Y.V/|Y| >= tau`), H-F (`|f| <= F`)
   and H-enc, then with `r = w + F(|rho(c)| + w)/tau` the crossing state `z*` lies in
   `B(c, r)`, and `mu(c) - L_j r >= u' > 0` gives `z* in A_{u'}` (admitted). A finite
   `w` suffices whenever the true `mu(z*) > u'`. (section 8.)
5. **(L3, finite chain)** A finite witness of `k` launches is a sound certificate of
   the past to `t_k` and of the launches being admitted, by induction; and given a
   least trip time `tau0 > 0` its length obeys `k <= Ttot/tau0`. (section 9.)
6. **(same-pair next-launch map)** One leg maps the launch to the re-entry box with
   the sharp floor `d' = d - C S^-3/2`; the dressed energy `Ibar = I - g` is
   conserved to `O(S^-9/2)`. The nearest pair at the **next** outward crossing is
   the `sorry` `next_launch_pair_is_the_s2_conclusion` (node S2), as in m1o
   section 8. (section 10.)

Parts (a)/(b) of S2: (E1)-(E3) + (L2) + (L3) give the whole **finite** engine for
case (a) up to the eight named sorries; case (b), the infinite tail `NB(d, S1)`, is
**not** touched here and stays with the other S2 strategies.

## 2. What is proved and what is conditional

| Item | Kind | Where |
| --- | --- | --- |
| Gap-test soundness (a box floor is a true floor), any D | proved, checked | §3, chem Part 1-2 |
| Termination and cost bound | proved, checked | §4, chem Part 3 |
| Soundness (success is a proof) | conditional on 2 sorries | §5 |
| Completeness (success exists for exact starts) | reduced to 1 sorry | §6 |
| Regularised spatial form | conditional on 1 sorry; Form 1 covers 3D | §7 |
| L2 admission + completeness in `w` | conditional on 1 sorry | §8, chem Part 4 |
| Interval Newton contraction | proved, checked | §8, chem Part 5 |
| L3 chain soundness + length bound | proved + 1 all-time input | §9 |
| Same-pair map, sharp `S^-3/2`, corrected `Ibar` | assembled; next pair is a sorry | §10, chem Part 6 |
| Grazing exclusion | proved | §11 |

## 3. The field, and the gap test

Add `rho_ij`, meant to equal `1/r_ij`, and with `w = x_i - x_j`, `z' = v_i - v_j`:

    x_i' = v_i,   v_i' = sum_{j != i} m_j rho_ij^3 (x_j - x_i),   rho_ij' = - rho_ij^3 (w . z').

This `F` is polynomial of degree 4, with no division and no singularity, on
`R^(6D+3)`. The constraint `c = rho^2 |w|^2 - 1` satisfies `c' = -2 rho^2 (w.z') c`,
so `c = 0` at one time holds for all time, and a solution on the constraint never
has a zero gap. This is Part A of `s2-validated-segment-floor` and Part A of L1;
the invariance identity is checked in both programs (and in
`the_inverse_gap_constraint_is_invariant_in_space` of the L1 program). Reusing it
here is a **join by reading** between this file and that program; the identity is
elementary and is re-stated, not re-derived.

**Gap test.** For a pair `p` and coordinate `a`, let `delta_a` be the interval of
`w_a` over a box `D`, and `g_a` the distance from `0` to it (`0` if it contains `0`).
The squared-gap lower bound is `Gsq = g_1^2 + ... + g_D^2`, a rational. It is sound:

* `the_difference_interval_contains_every_difference`: the difference of two boxes
  is a box;
* `a_positive_lower_end_gives_a_square_lower_bound` /
  `a_negative_upper_end_gives_a_square_lower_bound`: the endpoint rule for a square;
* `a_component_bound_below_the_true_component_gives_a_norm_bound_below_the_true_norm`
  and `the_box_gap_test_implies_the_true_gap_above_d`: `sum g_a^2 >= d^2` implies
  `|w|^2 >= d^2`.

No square root is taken anywhere. The width of the pair test is linear in the box:
`the_square_interval_width_is_linear_in_the_box_half_width` records the single
coordinate fact `(d+e)^2 - (d-e)^2 = 4 d e`; the three-coordinate sum is `4e(|d1|+
|d2|+|d3|) + 6e^2` in the s2 leaf, which is not re-checked.

## 4. Termination and the cost bound (Theorem E1)

Every accepted step has length `min(hmax, T - s_k) >= hmin` except possibly the
last, of length `T - s_k > 0`. So `k hmin <= T` for the steps before the last, and
`at_most_T_over_hmin_accepted_steps` gives `k <= T/hmin`. Each trial of step 2
halves `h`; `halvings_bring_the_step_below_hmin_when_the_ratio_is_at_least_two_to_the_m`
shows that with `m = ceil(log2(hmax/hmin)) + 1` (so `2^m hmin >= 2 hmax`) one has
`hmax/2^m <= hmin/2 < hmin`, so at most `m` halvings occur before the cap `h < hmin`
is hit. Each trial is finitely many interval additions and multiplications on the
fixed polynomials `F_j`, exact in `Q`. Hence the total trial bound
`the_total_trial_cost_is_the_product_of_steps_and_halvings`. This is the same count
as L1 Theorem 1; the exponent `3/2`, the masses, `E(x)` and rationality of `x` do
**not** enter. Termination is independent of the orbit.

**Cost remark.** The bit size of the endpoints grows with `k`. Rounding outward to a
bounded denominator keeps the proof unchanged (a hand remark, not part of E1).
`V*` is a finite certificate generator, not a decision procedure: it succeeds only
if the true orbit keeps all gaps above `d` on the window.

## 5. Soundness (Theorem E2)

Induction on `k`. Let `y(s)` be the lift of the true state to the augmented
variables with `rho = 1/r`. Take `Z_0 = B0` to contain the lift of `z0`.

* **Existence and inclusion.** `B` is a closed convex box and `F` is polynomial, so
  Lipschitz on `B`. The a priori inclusion `Z_k + [0,h] F(B) subset B` makes the
  Picard operator on `C([0,h], B)` a contraction of ratio `1/2` in the weighted
  (Bielecki) norm. Its fixed point `u` solves the system on `[0,h]`, valued in `B`.
  This is the named `sorry`
  `picard_a_priori_enclosure_gives_existence_and_inclusion`.
* **Constraint.** `u` satisfies `c = 0` (holds at 0, section 3), so `|w|^2 =
  1/rho^2 > 0`: `u` projects to a collision-free solution of the true field, which
  therefore agrees with the maximal true orbit. So the true orbit exists on `[s_k,
  s_{k+1}]` and is enclosed.
* **Taylor step.** Lagrange gives `y_c(s_k+t) = sum_{j<p} t^j y_c^{(j)}(s_k)/j! +
  t^p y_c^{(p)}(xi_c)/p!`, `xi_c in [s_k, s_k+t]`, and `y_c^{(j)} = F_{j,c}(y)` is a
  fixed polynomial, so `y(xi_c) in B` gives `y_c^{(p)}(xi_c) in F_{p,c}(B)`. Outward
  interval arithmetic then gives `y(s_{k+1}) in Z_{k+1}`. This is the named `sorry`
  `lagrange_remainder_encloses_the_taylor_step`.
* **Gap bound.** A true component `w_a` at a time in the step lies in the interval
  over `B`, so `|w_a| >= g_a`, and `|w|^2 >= Gsq >= d^2` (section 3). This is item 3;
  it is what makes a success a proof of *no collision*, not a search that fell
  silent.

Failure has no conclusion. A false enclosure is unreachable. This holds for any `T`,
masses and `E(x)`.

## 6. Completeness (Theorem E3)

The unshown step is the constant existence, the named `sorry`
`validated_enclosure_convergence`. What is shown by hand:

* **Width recursion.** Interval evaluation of `F_j` on a box of width `w` has width
  at most `lambda_j w`. So the Taylor part of step 3 is `w_k(1 + L h + O(h^2))`, and
  the remainder adds `h^p/p! * width(F_p(B))`, where `B` contains `Z_k + [0,h]F(B)`
  and so has width `w_k + O(h)`. Thus `width(Z_{k+1}) <= (1 + (L+eta) h) w_k +
  C h^{p+1}` for a constant `C` on a fixed tube, and unrolling over `T/h` steps
  gives `width(Z_N) <= e^{(L+eta)T}(w_0 + C h^p T)`.
* **Exact starts.** For `w_0 = 0` no input width is needed. For any `kappa > 0`
  choose `h` with `e^{(L+eta)T} C h^p T < kappa/2`; then every box has width
  `< kappa` and the induction stays in the tube. The gap test passes because the
  true minimum gap on `[0,T]` is `>= g* = d + (g* - d)` with a strict margin.
* **What the sorry names.** That `C` and the a priori box exist uniformly, i.e. that
  the `F_j` are bounded on a `kappa/2` neighbourhood of the true image. True by
  compactness of the tube and the strict gap (`g* > d`); the explicit size is not
  given. A reader accepting Makino-Berz or Lohner as a black box closes it.

The boundary `g* = d` is never recognised: a grazing minimum is exactly the case no
gap-floor certificate can settle (section 11).

## 7. The regularised spatial form

Form 1 (Cartesian, section 3) works in `R^3` verbatim: the augmented field has no
division, and the gap test is on the three Cartesian components. So the **spatial
gap-floor claim is covered completely by Form 1**, in `D = 3`.

Form 2 (regularised) runs the same engine on a second polynomial field. The planar
Levi-Civita system is derived and checked in `s2-validated-segment-floor` Part F
(q = w^2, dt = |w|^2 dtau; constraint `c0 = ep|w|^2 - 2|omega|^2 + kappa = 0`
conserved; `t' = |w|^2 = r_12 >= m > d > 0`, so no fixed point and monotone time).
The **spatial** KS system with the third-body tide is written there only as a
statement and is named `spatial_ks_equations_with_third_body`. It is the only
`sorry` of this section. Regularisation buys larger steps near a close pair (an
efficiency remark); it is not needed for soundness, and it changes nothing in E1-E3.
The start of Form 2 is a rational box around the square root `w` of `q0` (a Gaussian
rational has no Gaussian-rational square root); its width enters the Part E bound,
so "for every eps" still holds after shrinking the input box (a hand join).

## 8. L2 admission from a nearby-time enclosure

Setting: state `z = (q, Y, u, V)` in Jacobi variables of `(i,j;k)`; section function
`rho(z) = |Y| - S`; `Sigma = {rho = 0}`; `d/dt rho = Y.V/|Y|` for `Y != 0`. The
margin vector `mu` is as in `s2-exit-margin-lipschitz` with the Lipschitz constant
`L_j` on the convex ball `K = B(c, r)`. `A_u = {rho = 0, mu >= u}` is **defined**
here (a join by reading; the repo does not define it).

**Hypotheses on the ball** `K = B(c, r)`, `r = w + F(|rho(c)| + w)/tau`: H-box (gaps
in `[d, Delta]`), H-vel, H-label, H-trans (`Y.V/|Y| >= tau > 0`), H-F (`|f| <= F`),
H-enc (the true orbit passes through `z'` with `|z' - c| <= w`).

* **L2.1 (the window brackets the root).** `g = rho o z(t)`; `|g(t')| = |rho(z')| <=
  |rho(c)| + w = tau theta` (`L_rho = 1`), and `g' >= tau` on `K`. So
  `g(t'+theta) >= 0 >= g(t'-theta)`
  (`the_section_window_brackets_the_root`), and the intermediate value theorem gives
  a zero `t*` in `J = [t'-theta, t'+theta]`. `g` is strictly increasing, so `t*` is
  unique, `tau|t*-t'| <= |g(t')|`, and the crossing is outward with slope `>= tau`.
  The textbook continuation and IVT step is the named `sorry`
  `ode_continuation_and_the_root_is_unique`; the algebra is checked.
* **L2.2 (radius).** `|z* - c| <= |z* - z'| + |z' - c| <= F|t*-t'| + w <= r`
  (`the_state_radius_of_the_crossing_is_w_plus_F_times_the_time_bound`), and
  `r = w(1 + F/tau) + F|rho(c)|/tau` (`the_inflation_factor_is_exact`). With the
  centre on `Sigma` (`rho(c) = 0`, possible after one Newton step) the additive term
  vanishes.
* **L2.3 (admission).** `z*, c in K` convex, so `mu(z*) >= mu(c) - L_j r`
  (`a_margin_at_the_centre_beyond_the_inflated_loss_is_an_admission`); with
  `rho(z*) = 0` this is `z* in A_{u'}`. The mean value inequality is the named
  `sorry` `the_mean_value_inequality_on_the_ball`.
* **L2.4 (completeness in `w`).** If `mu(z*) = mstar > u'`, then for `w` with
  `w + L_j w(1 + F/tau) <= mstar - u'` one has `mu(c) - L_j r >= u'`
  (`completeness_of_admission_holds_for_a_small_enough_box`). So a **finite** `w`
  suffices — the source L2 asserted this only as `w -> 0`. The radius `r` blows up
  like `1/tau` as `tau -> 0`, as it must: a nearly tangent crossing moves far in
  time for a small change in `rho`. Grazing (`tau = 0`) is excluded.

The straddle case needs nothing extra: use L2.1 with `rho(c)` of either sign, or the
tube form (centre on `Sigma`, no `tau`). `F` is explicit: `F^2 <= V_ij^2 +
(V_ij+V_ik)^2 + 20M^2/d^4` (checked in the L2 program; a hand join for the Jacobi
split).

## 9. L3: the finite chain, soundness and termination

A **witness** is `k`, times `t_0 = 0 < t_1 < ... < t_k` given as rational intervals
`T_i` with `sup T_{i-1} < inf T_i`, and boxes `B_0 = {x}, ..., B_k`. **L1(a-c)** for
each `i`: `X` is enclosed by a tube on `[t_{i-1}, t_i]` (a); `t_i in T_i` is an
outward crossing with `X(t_i) in B_i` (b); there is **no** outward crossing in
`(t_{i-1}, t_i)` (c). **L2** for each `i`: `B_i` lies in the admitted set.

**Soundness (proved, hand induction).** Claim `Q(i)`: `X` on `[0, t_i]` lies in the
union of tubes of steps `1..i`; `X(t_i) in B_i`; `B_0..B_i` are admitted; the
outward crossings of `X` on `[0, t_i]` are exactly `t_1..t_i`. Base `i = 0`: `X(0) =
x in B_0`, admitted by the exact test. Step: L1(a) encloses, L1(b) puts `X(t_i) in
B_i` and says it is an outward crossing, L1(c) excludes one in between, L2 admits
`B_i`; the crossing list gains exactly `t_i`. So `accept(P)` implies the claim
(soundness). The check is `2k` tests plus the P2/P3 inputs at `B_k`, finite.

**Termination of the check** is E1 per window (each interval-Newton enclosure is a
finite exact computation). **Termination of the chain length** needs a least trip
time: `k` launches each separated by `>= tau0 > 0` within `Ttot` give `k tau0 <=
Ttot`, so `k <= Ttot/tau0` (`a_least_trip_time_bounds_the_chain_length`). Without
`tau0` the chain need not terminate (trip times can shrink; L3 section 4). This is
an **all-time input**, not an engine output; it is listed as a join.

What L3 does **not** give: completeness (a tangent crossing has no L1(b) certificate;
section 11), existence of a witness for every `x` (T3), any statement past `t_k`, or
that `t_k` is the *last* outward crossing. The chain index is not claimed to equal
the M/S trip index.

## 10. The corrected same-pair next-launch map

One leg is a launch `L` (`R = S`, `R' > 0`) to the re-entry `E` (`R = S`, `R' < 0`).
The map `Phi: K_ret -> re-entry box` is (m1o sections 3, 7, 8):

* **sharp floor.** `d' = d - C S^-3/2`, with `C = (4096 sqrt2/3) mu a0^(5/2)
  (kappa M0)^(-1/2) + o(1)`; the exponent `3/2` is sharp — the refuted claim was
  `S^-2` (m1o Theorem B). The constants are re-checked in
  `the_theorem_a_loss_constants`; the linear-in-drift loss
  `a0(1-e0) - d' <= a0 De + 2 a0^2 DI/kap` is re-checked in
  `the_pericentre_floor_loss_is_of_order_S_to_the_minus_three_halves`.
* **corrected `Ibar`.** The nearly conserved quantity is `Ibar = I - g`, `g = W2 -
  <W2>` (the whole tide minus its Kepler mean), **not** `I + <W2>` (the refuted sign
  of `r2-g2-m1-energy-adiabatic-defect` F1). The dressing identity `I' = dW2/dt -
  grad_Y W2 . Y'` is re-checked (`the_algebraic_dressing_identity`), the Legendre
  coefficient is `0` at the dipole and `1` at the quadrupole
  (`the_legendre_coefficient_vanishes_at_the_dipole`), and the dressed margin
  telescopes: `u_N - u_0 = (g_N - g_0) + sum_n kappa_n + sum_n O(S^-9/2)`
  (`the_dressed_margin_telescopes_the_first_order_drift`, a `N = 4` model). The
  first-order drift of `u` is a coboundary; only the compact-phase jump `kappa_n`
  (node S2) and the `S^-9/2` residuals remain.
* **who owns the floor.** The routing test (`route` of L4) says whether the launch
  pair is still nearest. The decision margin says *which pair* owns the floor; the
  gap floor `d'` says *how much*. One must not be used for the other (L4 section 4).
* **next launch.** The nearest pair at the **next** outward crossing is the `sorry`
  `next_launch_pair_is_the_s2_conclusion`. It is not reducible to a finite step on
  the re-entry box, because the compact phase in between can change the pair (m1o
  section 8, L4 section 1). This is the one genuinely open item of the map.

The correct M1 handoff is therefore: if the launch pair stays nearest, apply the
floor `d - C S^-3/2` (not `S^-2`); if not, run the M2 gate on the candidates. The
gate reads the masses, `W`, `L^2`, **not** the box width (L4 section 8).

## 11. Grazing handling

Two distinct facts:

1. **A grazing minimum is not certifiable by a gap floor.** If the true minimum gap
   on a window is exactly `d`, no positive-width box passes the test `Gsq >= d^2`,
   and a zero-width box cannot cover the window's trajectory. So `V*` reports
   failure. This is not a flaw: case (a) of S2 asks for a floor at `>= d`, and a
   grazing orbit is a boundary case that belongs to T3/E.
2. **The exit is grazing exactly when the interval Newton fails.** The box
   transversality certificate (`r2-g3-s2-box-transversality-certificate`) needs a
   definite sign of `J = grad I . f` on the band `[S-delta, S+delta]`. If `J`
   changes sign in the band (a fold of `I(Phi(t,y))`), the cell test (C) fails and
   the lemma is silent. This is the grazing band of
   `s1-compact-launch-set-interval-validation`. The engine's exit step inherits this:
   `tau > 0` in section 8 is exactly the non-grazing condition.

## 12. Joins made by reading, and sources

Joins that no program checks (the same list is at the top of the program):

1. **The augmented field maps to the true field.** That a solution of the
   `(x,v,rho)` system on `c = 0` projects to a solution of Newton's equations, and
   the invariance of `c`, is Part A of `s2-validated-segment-floor` and L1; here it
   is read across, not re-derived (the invariance identity is elementary and is
   re-stated).
2. **Picard inclusion and Lagrange remainder** (section 5) are textbook, not read
   this session. Named sorries.
3. **Mean value inequality on a convex set** (section 8), proved in
   `s2-exit-margin-lipschitz` section 4; its own calculus step is a sorry there.
4. **ODE continuation and IVT** (section 8), textbook, named sorry.
5. **`A_u` is defined here**, not found in the repo; the far-body label is a
   window-constant `k`.
6. **`E_hi` for `E`.** The margin slot `j_0` needs exact `E`; use a rational upper
   bound `E_hi`, losing `E_hi - E` in completeness only.
7. **Reusing `d' = d - C S^-3/2` and the gates** from m1o/L4: this file adds nothing
   to those rules, only assembles the map (section 10).
8. **The regularised spatial form** is a statement, not a derivation (section 7).
9. **The residual-id mapping** to `B-NONH-AUDIT.md` section 4 (r18-r22, r23-r29,
   r36-r41) is by my reading of that index.

Sources, with read status (all in this repo; **no outside paper was read** for this
file):

| Source | Status |
| --- | --- |
| `r2-g4-ledger-L1-validated-return-enclosure.md` | read in full |
| `r2-g4-ledger-L2-launch-admission-from-enclosure.md` | read in full |
| `r2-g4-ledger-L3-p1-launch-finite-chain.md` | read in full |
| `r2-g4-ledger-L4-reentry-pair-identity-handoff.md` | read in full |
| `s2-validated-segment-floor.md` | read in full |
| `r2-g3-s2-box-transversality-certificate.md` | read in full |
| `m1o-reentry-same-pair-gap-floor.md` | read in full |
| `r2-g2-m1-energy-adiabatic-defect.md` | read in full |
| `m1o-trip-map-normal-form.md` | read (head) |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `B-NONH-AUDIT.md`, `CORE-c5-s2tail.md` | read in full |
| Lohner, Moore, Tucker, Makino-Berz; GMPS; Fejoz; Zhao; Herman; Meyer; Levi-Civita; Kustaanheimo-Stiefel | **not read.** Named only as where the textbook facts are |

Notes 51, 49, 92, 125, 105, 108, 107 were **not opened**; nothing here rests on
them. No float run was used.

## 13. The eight named sorries

`chemlean --sorries` lists exactly these:

1. `picard_a_priori_enclosure_gives_existence_and_inclusion` (textbook).
2. `lagrange_remainder_encloses_the_taylor_step` (textbook).
3. `validated_enclosure_convergence` (completeness constants, by compactness; the
   one that blocks E3).
4. `the_mean_value_inequality_on_the_ball` (inherited from
   `s2-exit-margin-lipschitz`).
5. `ode_continuation_and_the_root_is_unique` (textbook).
6. `spatial_ks_equations_with_third_body` (regularised spatial form; Form 1 covers
   3D without it).
7. `next_launch_pair_is_the_s2_conclusion` (node S2; the genuine open item).
8. `a_least_trip_time_bounds_the_chain_length` (the all-time input for L3 length).

## 14. What is not shown

* **Case (b), `NB(d, S1)`.** Nothing here touches the infinite compact tail; that
  is `spin_floor_for_all_time` and `is_kind_O_empty_in_case_II` of `CORE-c5-s2tail`.
* **Completeness constants.** `C` and `eps` of E3 are not derived (sorry 3).
* **T3.** That a witness exists for every rational input is not shown; the engine
  gives a semi-decision on the finite window.
* **The next-launch pair identity** (sorry 7).
* **Uniform cost across many windows.** The width multiplies by `e^{L T_i}` per
  window unless `B0` is re-derived from a smaller object; node K, not this leaf.
* **Completeness at a grazing crossing** (section 11): none, by design.

## Checks

```sh
uv run chemlean three_bodies/leaves/b4-s2-tail-b4-finite-validated-return-engine.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-b4-finite-validated-return-engine.chem.py
uv run ruff check three_bodies/leaves/b4-s2-tail-b4-finite-validated-return-engine.chem.py
```

The first reports **31 theorems, 8 resting on `sorry`, 19 on assumptions**; the
second lists exactly the eight sorries of section 13; ruff passes. No float run. No
other file was edited. Nothing was committed.
