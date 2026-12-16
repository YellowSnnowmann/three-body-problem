# Lemma L2: launch admission from an enclosure

Serves node g4-ledger (S2.NEXT_LAUNCH, class L, the admission half). Kind: reduction. Round 2.

Status: **proved-conditional, corrected statement.** Every step is shown except two textbook
`sorry`s and the Lipschitz constant imported from `s2-exit-margin-lipschitz`. The statement as
given is true but has two weaknesses (section 1). Program:
`r2-g4-ledger-L2-launch-admission-from-enclosure.totum.py`. It runs: 12 theorems, 10 on
assumptions, 2 on `sorry`.

## Joins made by reading, and sources

- **H-A, resolved by definition (a join by reading).** The repo defines no `A(x)`. I define
  `A_u` in section 2. The definition is mine. If the real certificate asks more of an admitted
  launch than the five margin slots, each extra slot needs its own Lipschitz constant (as in the
  Lipschitz leaf, section 4) and the lemma holds with the max.
- `s2-exit-margin-lipschitz.md`: read in full (headers, sections 1 to 8). Its margin vector
  `mu`, constants `L_E, L_f, L_R`, hypotheses H-box, H-vel, H-label, H-A, and the box lemma are
  used as stated. Its calculus step (mean value inequality) is a `sorry` there and stays one here
  (`the_lipschitz_bound_on_the_ball`).
- `s2-transversal-exit-section.md`: **read in part** (header, problems list, Parts A and C up to
  the derivative formula and the grazing remark). Used: the section is `{R = S}`, a transversal
  zero gives a unique analytic crossing time, grazing breaks it, label switches need (H-simple).
  Part D (choosing S) was not read. Nothing here rests on it.
- `s2-jacobi-change-map.md`: not opened. Only as cited in the Lipschitz leaf (rows `(1,0)`,
  `(a,1)`, `(-a2,1)`; `a = m_j/kappa < 1`).
- `r2-g4-ledger-L1-validated-return-enclosure.md`: header and joins read. Used only as the source
  of the enclosure of the state (a box, or a tube over a time window). Not re-proved.
- Textbook, **not read from a source**: continuation of ODE solutions inside a compact set of the
  domain; intermediate value theorem; mean value inequality; Newton's equations. Named `sorry`s
  or hand joins below.
- Float runs: none.

## 1. Problems with the statement as given

1. **It is trivially a corollary if `B` already contains the crossing state.** The text says `B`
   contains the true state at the crossing. Then the true crossing state `z*` lies in `B`, the
   Lipschitz leaf applies on the convex set `K = conv(B)`, and no time step is needed
   (Theorem 1). The loss is exactly `L_j w(B)`, no more. This is the "tube" case: `B` encloses
   the orbit for every `t` in the enclosed time interval `[t_lo, t_hi]`, and the crossing time lies
   in it, so `z*` is in `B`. A straddle of the section by the time interval changes nothing.
2. **The hard case is when the enclosure is of the state at a time `t'`, not at `t*`.** Then
   `z*` is not in `B`. The radius must grow by the distance flown, `F |t* - t'|`. Transversality
   bounds `|t* - t'|`. This is Theorem 2. Its loss is `L_j (w + F (|rho(c)| + w)/tau)`, bigger
   than `L_j w` by the factor `1 + F/tau` and an additive `F |rho(c)|/tau`. This is the corrected
   form, and for a box that straddles the section (`0 in rho(B)`) it is the one needed.
3. **The hypotheses must hold on the larger ball `B(c, r)`, not on `B`.** `K` must contain the
   flown arc. The text takes `K` as the hull of `B`. With `K = B(c,r)` closed ball, `r` of
   Theorem 2, it is fine. The checker takes `r` first, then checks H-box, H-vel, H-trans on the
   ball by interval arithmetic.
4. **The energy `E` in `j_0` is a constant that is generally only enclosed.** The margin slot
   `j_0 = E_pair - E - theta_E` needs `E` exactly. `E` is a sum of square roots of rationals
   (a1). Use `E <= E_hi`, a rational upper bound. Then `j_0(c)` is replaced by its lower bound.
   Soundness holds, completeness loses `E_hi - E`.
5. **Transversality needs `|Y| > 0` on the ball and the label fixed on the window.** (H-label)
   is a hypothesis on the whole window, not on each point of `K`, because the hysteresis label
   depends on the past.

## 2. Setting and definitions

Units `G = 1`. Masses `m_i, m_j, m_k`, `M = m_i + m_j + m_k`. State `z = (q, Y, u, V)` in the
Jacobi variables of `(i,j;k)`, Euclidean norm (as in the Lipschitz leaf). The orbit `z(t)` solves
`z' = f(z)`, `f = (u, V, q'', Y'')`, on `[0, T*)`, with no collision.

Section function: `rho(z) = |Y| - S`. `Sigma = {rho = 0}`. Along a solution
`d/dt rho = Y . V / |Y|` where `Y != 0`.

**Margin vector** `mu(z) = min(j_0, j_ij, j_ik, j_jk, j_R)` exactly as in the Lipschitz leaf
section 3, with its thresholds `theta`. Write `L_j = Lip_j` for the constant proved there, taken on
the ball `B(c, r)`. Its inputs are `d`, `Delta = S + c0` (the diameter bound on the ball), the
velocity bounds `V_ab`, and the masses.

**Definition (H-A, my reading).**

    A_u = { z : rho(z) = 0,  mu(z) >= u }       (u > 0).

Membership of the exit state in `A_u` means: it lies on `Sigma`, and every slot of the margin
vector is at least `u`. **Adversarial check, slot `j_R`.** In the Lipschitz leaf `j_R(z) = dist(|Y|, Sigma_A) - theta_R`.
With `Sigma_A = {S}` (what this definition uses) and `rho(z*) = 0`, `j_R(z*) = -theta_R`. So
`A_u` is empty unless `theta_R <= -u < 0`, and the admission test `mu(c) - L_j r >= u'` can only
pass in that case (at the centre `j_R(c) = |rho(c)| - theta_R`). The theorem is true as
stated, but the threshold `theta_R` must be negative. Whether the repo's certificate intends
this is a hand join, not checked. Nothing in section 6 ("completeness for one crossing") holds
without it.

Outwardness is not part of `A_u`; it comes from `tau > 0` below. That the
crossing is the first return and that the inbound leg was admitted are other leaves' work.

## 3. Statements

**Hypotheses on a ball.** Let `c` be an exact rational point, `w >= 0`, `tau > 0`, `F >= 0`.
Put

    r = w + F (|rho(c)| + w) / tau,        K = closed ball B(c, r).

- **H-box.** On `K` every gap lies in `[d, Delta]`, `d > 0`.
- **H-vel.** On `K`, `|v_ab| <= V_ab` for the three pairs.
- **H-label.** The far-body label of the orbit is the same, `k`, on the whole time window used.
- **H-trans.** On `K`, `Y != 0` and `Y . V / |Y| >= tau`.
- **H-F.** On `K`, `|f| <= F`.
- **H-enc.** The true orbit passes through a point `z'` with `|z' - c| <= w` at some time `t'`
  (the enclosure). The point `z'` may be on either side of `Sigma`; `0 in rho(B)` is allowed.

**Theorem 1 (tube case).** If `B(c,w)` contains `z*` (the crossing state), H-box, H-vel, H-label
hold on `B(c,w)`, and `j(c) - L_j w >= u' > 0`, then `z* in A_{u'}`. Immediate from the Lipschitz
leaf, section 3 (box lemma), since `rho(z*) = 0` by definition of `z*`.

**Theorem 2 (point case, the corrected L2).** Under H-box, H-vel, H-label, H-trans, H-F, H-enc, with
`j(c)` the margin at the centre and `L_j` the Lipschitz constant of `mu` on `K`:

1. There is exactly one `t*` with `|t* - t'| <= theta := (|rho(c)| + w)/tau` and
   `rho(z(t*)) = 0`. At it the crossing is outward with `d rho/dt >= tau`.
2. `|z* - c| <= w + F |t* - t'| <= r`.
3. If `mu(c) - L_j r >= u' > 0`, then `z* in A_{u'}`. Componentwise the same holds for each slot
   `j_a(c) - L_a r`.

**Corollary (time enclosure given).** If an enclosure `t* in [t_lo, t_hi]` is known from a
validated root, replace `theta` in `r` by `delta = max(t' - t_lo, t_hi - t')` whenever
`delta < theta`. Then `r = w + F delta`. The proof of 2 is unchanged (Lemma A needs only a window
length, section 4). The time enclosure gives no existence or uniqueness by itself, the
transversality does.

**Explicit `F`.** Under H-box, H-vel:

    F <= sqrt( V_ij^2 + (V_ij + V_ik)^2 + 20 M^2 / d^4 ).

**Explicit `L_rho = 1`.** `| |Y| - |Y'| | <= |z - z'|`, so `|rho(z) - rho(c)| <= |z - c|`.

## 4. Proof

**Lemma A (the orbit stays in the ball).** Let `theta >= 0` with `w + F theta <= r`. The solution
through `z'` at `t'` exists on `J = [t' - theta, t' + theta]` and stays in `K`.

Proof. Let `S_0` be the set of `s in [0,theta]` such that the solution exists on
`[t' - s, t' + s]` and stays in `K`. `0 in S_0`. While in `K`, `|z(t) - z'| <= F |t - t'|`
(integrate `|f| <= F`), so `|z(t) - c| <= w + F |t - t'|`. *Closed:* the solution stays in the
compact `K`, inside the domain of `f` (gaps `>= d`), so it is continuable to the endpoint of any
convergent `s_n` (textbook ODE, named `sorry`). *Open in `[0,theta]`:* for `s < theta` and
`F > 0`, `w + F s < w + F theta <= r`, so the endpoint states lie in the open ball (chem
`the_a_priori_ball_is_not_left_before_time_theta`); by continuity the solution stays in `K` a
little longer. If `F = 0`, `z` is constant. So `S_0 = [0,theta]`. QED.

**Lemma B (the root).** Let `g(t) = rho(z(t))` on `J` with `theta = (|rho(c)|+w)/tau`. By
Lemma A (with `r` defined from this `theta`, equality `w + F theta = r`), `z(t) in K` on `J`, so
`g' = Y.V/|Y| >= tau` there (H-trans, `Y != 0` on `K`). `|g(t')| = |rho(z')| <= |rho(c)| + w =
tau theta`, using `L_rho = 1`. Then `g(t'+theta) >= g(t') + tau theta >= 0` and
`g(t'-theta) <= g(t') - tau theta <= 0` (chem
`the_section_function_moves_at_least_tau_per_unit_time_so_the_window_brackets_the_root`).
The intermediate value theorem (named `sorry`) gives a zero `t*` in `J`. `g` is strictly
increasing, so it is unique in `J`. Since `g(t*) - g(t') >= tau (t* - t')` in the forward
case, and the mirror one backward, `tau |t* - t'| <= |g(t')|`. That is part 1. The slope at
`t*` is `>= tau`, so the crossing is outward.

**Radius.** `|z* - c| <= |z* - z'| + |z' - c| <= F |t* - t'| + w <= F |g(t')|/tau + w <=
F (|rho(c)| + w)/tau + w = r` (chem
`the_state_radius_of_the_crossing_is_w_plus_F_times_the_time_bound`,
`the_inflation_factor_is_exact`). That is part 2.

**Admission.** `z*` and `c` are in the convex ball `K`, so by the Lipschitz leaf (box lemma)
`mu(z*) >= mu(c) - L_j |z* - c| >= mu(c) - L_j r >= u'` (chem
`a_margin_at_the_centre_beyond_the_inflated_loss_is_an_admission`). With `rho(z*) = 0`, `z* in
A_{u'}`. That is part 3. QED.

**The straddle case.** Nothing was assumed on the sign of `rho(c)` or on `0 not in rho(B)`. If the
time interval `[t_lo, t_hi]` straddles the crossing, take `t'` any point of it with the enclosure at
`t'`. If a tube box `B_T` is available over `[t_lo, t_hi]`, use Theorem 1 with `c` its centre and
`w` its radius: no `tau` is used, and the loss is smaller than in Theorem 2. If only the box at
`t_lo` is available, use Theorem 2 with `t' = t_lo` and the Corollary: `r = w + F (t_hi - t_lo)`,
or the transversality radius, whichever is smaller. Both are explicit.

## 5. The constant `F`, by hand

(Hand join. Newton's equations and the Jacobi map are not re-derived.) With `G = 1`, body `a`
has `|acc_a| <= sum_{b != a} m_b / |r_ab|^2 <= (M - m_a)/d^2`. So
`|r_ab''| <= |acc_a| + |acc_b| <= 2M/d^2` (chem
`each_accel_difference_is_at_most_two_M_over_d_squared`). In Jacobi variables `q = r_ij`,
`Y = r_ik - a q` with `a = m_j/kappa < 1`. So `|q''| <= 2M/d^2` and
`|Y''| <= |r_ik''| + a |q''| <= 4M/d^2` (chem
`the_jacobi_coordinate_Y_has_accel_at_most_four_M_over_d_squared`). Velocities: `|u| = |v_ij| <= V_ij`,
`V = v_ik - a u`, `|V| <= V_ik + V_ij` (chem `the_velocity_block_V_is_at_most_Vik_plus_Vij`). The
squares of the two acceleration blocks add to `20 M^2/d^4` (chem
`the_vector_field_norm_squared_is_the_sum_of_its_four_blocks`). So
`|f|^2 <= V_ij^2 + (V_ij + V_ik)^2 + 20 M^2/d^4`.
Not sharp. A box check can give a smaller `F` directly by interval arithmetic on `K`.

## 6. What the transversality constant is, and what it costs

- `tau` is the lower bound of `Y.V/|Y|` on `K`. On `Sigma` it is the outward radial speed of the
  far body. It is positive only for non-grazing crossings. With `tau -> 0` the radius `r` blows up
  like `1/tau`, as it must: a nearly tangent crossing moves a lot in time for a small change in
  `rho`. Grazing (`tau = 0`) is excluded, as in `s2-transversal-exit-section` Part C.
- The cost over Theorem 1 is the factor `(1 + F/tau)` on `w` plus `F |rho(c)|/tau`. If the centre
  is chosen on `Sigma` (`rho(c) = 0`; possible for a tube centre after one Newton step) the
  additive term is zero.
- Admission needs `mu(c) > L_j r`, that is `u' = mu(c) - L_j (w (1 + F/tau) + F |rho(c)|/tau) > 0`.
  Since `w` comes from L1 and shrinks with the box, and `tau, F` are fixed by the orbit, this holds
  for `w` small enough whenever `mu(c) > 0` at a point of the true orbit. That is
  "completeness for one crossing". It needs `mu(z*) > 0` for the true crossing, which is the
  hypothesis of the induction, not shown here.

## 7. What this does not do

- It closes **one launch**: admission of one exit state by one enclosure. It does not say the next
  trip's enclosure (L1) has small `w`. L1 gives soundness and termination, with `eps(T)` not
  uniform in `T`.
- It does not control the sum of losses over trips (`m1o-no-summable-shortcut`). Each trip
  recomputes `mu` at its own centre from scratch. No error carries over, so nothing is summed. That is
  an advantage of the exact-restart design, and it needs `w` small at each trip. How small
  across all trips is node K, not this leaf.
- `mu` at the centre is a number the checker computes in exact rational arithmetic (with `E_hi`).
  The pair floor `|r x v|^2/(2 kappa)` is exact rational. `E_pair` has `1/|q|`, so `|q|` is a
  square root: use an interval bound (join with a2/a4 for sign decisions).
- H-vel needs `H <= 0` on `K` or a direct interval bound. Not carried out here.
- The first-return property (no earlier crossing of `Sigma`) is not shown here. A later crossing at
  `t*` is outward by `tau`, but earlier crossings of the same orbit are other leaves' work.

## 8. Sorries and joins

`--sorries` on the program lists exactly two:

1. `the_lipschitz_bound_on_the_ball`: imported from `s2-exit-margin-lipschitz` (the gradient
   bounds are shown there by hand; its mean value step is a `sorry`).
2. `the_orbit_stays_in_the_ball_for_time_theta_and_the_root_is_unique`: textbook ODE continuation
   and the intermediate value theorem. Written out by hand in section 4.

Hand joins (no program checks them): the definition of `A_u` (H-A); Newton's equations and the
bound in section 5; the identification of the far-body label with a window-constant `k`; the
rationality of `c` and of the thresholds; `E_hi` as a replacement for `E`.

Evidence marked as such: none. No float computation was made.

## 9. Verdict

**Proved-conditional.** The statement is true if `B` contains the crossing state (Theorem 1, the
leaf's own box lemma). The substantive form, with an enclosure at a nearby time, needs the
transversality bound and the loss `L_j (w + F (|rho(c)| + w)/tau)` (Theorem 2). The only unshown
steps are the two named `sorry`s and the hand joins of section 8. H-A is defined, not found.
