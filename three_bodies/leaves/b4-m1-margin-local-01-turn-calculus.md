# b4-m1-margin-local-01-turn-calculus: the elementary margin calculus at a far turn

Serves group m1-margin (B-NONH-AUDIT.md section 6): M1 outside H and the c1/c2 cores, the local
mechanics only. Residuals covered: **m1-margin-r29** (turn sandwich), **m1-margin-r41**
(turn-margin Jacobi), **m1-margin-r53** (c1 textbook facts).
Program: [the checks](b4-m1-margin-local-01-turn-calculus.chem.py) (37 theorems; `--sorries` lists 7).

**Status: proved-conditional.** Every algebraic and arithmetic step is checked by chemlean for every
case (unknowns, not samples). Seven elementary-analysis steps stay named; each has a complete hand
proof below, and every one is standard calculus or ODE theory, not a dynamical claim. The positive
conclusion the parent needs (a margin `u >= (275/686) B/R > 0` at every far apocentre, and the upper
side `u <= (345/343) B/R`) rests only on these.

**What this settles.** It removes the shared mechanical `sorry`s behind K3, K6, c1-a1, c1-a3, c1-a4
and c2-m1-a1 by giving one place with the Jacobi split, the tide bound, the two push bounds, the
turn formula, the sandwich, and both constants. It **reconciles** K6's `2325/4802` with c2-m1-a1's
`275/686`: both are valid; the stronger stated constant `2325/4802` is proved (sections 5, 7). It
does **not** prove a uniform margin over all trips (that is nodes R and O), and does not touch H.

## Sources, with read/quoted status

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `B-NONH-AUDIT.md` (section 6) | read |
| `r2-g4-ledger-K6-...md` (Theorems S, N, E, sections 2, 3, 9), its `.chem.py` part 1 | read |
| `c2-m1-a1-margin-iff-bounded-apocentres.md` and `.chem.py` (sections 1, 3) | read in full |
| `m2-turn-margin-formula.md` and `.chem.py` (sections 1 to 3) | read in full |
| `c1-a1-launch-J-from-strict-gap-floor.md` and `.chem.py` (sections 1 to 5) | read in full |
| `c1-a4-tangency-class-has-no-open-certificate.md` (sections 2, 4, 5) | read |
| `c1-a3-failure-set-is-O-P-or-tangency.md` (sections 0 to 2) | read |
| chemlean `docs/specs/language.md`, `sorry.md`, `every-case.md`, `growth.md` | read |
| GMPS, KAM (Arnold, Jefferys–Moser, Fejoz), Sitnikov, Chazy, Legendre series/Banach | **quoted, not read.** Nothing here rests on any of them. Section 5 re-derives the second-derivative bound from the explicit formula, so Legendre and Banach are not used at all. |

Joins that no program checks (each is one of the named steps or a definition):

* **J-eq.** Newton's law and the Jacobi variables `q = x_j - x_i`, `Y = x_k - c_ij`. Used only through
  the kinetic identity K1 (checked) and the pair-force cancellation K2 (checked).
* **J-rad.** At `R' = 0`, `R R'' = |Y'|^2 + Y.Y''`: differentiate `R^2 = Y.Y` twice. One line, by hand.
* **J-tri.** `|Y + s q| >= R - |s| r`, and `1/|z|^3` falls as `|z|` grows.
* **J-def.** The turn is an apocentre of the far body (`R' = 0`, `R'' <= 0`); `u = E_pair - E`; `B`,
  `w`, `R`, `r` are those of `LEAF_B.md` and `m2-turn-margin-formula`.
* **J-phys.** The kinetic energy is `(1/2) sum m_i |v_i|^2` and the potential is `-sum G m_i m_j / d_ij`.
  This identification of the polynomial K1 with the physical energy is the `jacobi_split` step.

No float is used in any claim. No source was opened that this file does not mark read.

## 0. Setting and notation

Far body `k`, inner pair `{i, j}`. `G > 0`, masses `m_1, m_2, m_3 > 0`.

    M_p = m_i + m_j,  M = M_p + m_k,  n = m_i m_j / M_p,  f = m_k M_p / M,
    alpha = m_j / M_p,  beta = m_i / M_p   (alpha + beta = 1,  rho = max(alpha, beta)),
    q = x_j - x_i,  r = |q|,  Y = x_k - (m_i x_i + m_j x_j)/M_p,  R = |Y|,
    x_k - x_i = Y + alpha q,  x_k - x_j = Y - beta q,   d_i = |Y + alpha q|,  d_j = |Y - beta q|,
    B = G m_k M_p,  w = B / R,  x := r/R.

A **turn** is a time with `R' = 0` and `R'' <= 0` (an apocentre). `u = E_pair - E` is the margin, with
`E_pair = (1/2) n |q'|^2 - G m_i m_j / r`. `F(z) = z/|z|^3 = -grad(1/|z|)`.

## 1. The exact Jacobi energy split (K1, `jacobi_split`)

In the centre frame the kinetic energy is `(1/2) n |q'|^2 + (1/2) f |Y'|^2`. This is the polynomial
identity, per coordinate (`M = M_p + m_k`):

    M M_p (m_1 v_1^2 + m_2 v_2^2 + m_3 v_3^2)
      = M_p (m_1 v_1 + m_2 v_2 + m_3 v_3)^2
      + m_1 m_2 M (v_2 - v_1)^2 + m_k (M_p v_3 - m_1 v_1 - m_2 v_2)^2.

The first term is zero in the centre frame. Chem: `kinetic_energy_splits_in_jacobi_variables`
(checked for all masses and velocities). The potential is `-G m_i m_j / r - G m_k m_i / d_i - G m_k m_j / d_j`,
and `Y' = v_k - (m_i v_i + m_j v_j)/M_p`. So

    E = E_pair + (1/2) f |Y'|^2 - G m_k m_i / d_i - G m_k m_j / d_j.        (split)

The only step no program checks is identifying the polynomial with the physical energy (J-phys); that
is the named step `jacobi_split`. The kinetic identity itself is checked.

## 2. The exact turn formula (K3)

`u = E_pair - E = G m_k m_i / d_i + G m_k m_j / d_j - (1/2) f |Y'|^2`. Put
`motion = (1/2) f |Y'|^2` and `tide = G m_k (m_i / d_i + m_j / d_j - M_p / R)`. Then, exactly,

    u = B / R - motion + tide = w - motion + tide.                          (F)

At a turn `R' = 0`, so `|Y'| = h/R` and `motion = f h^2 / (2 R^2)`. Chem:
`the_margin_is_kepler_term_minus_motion_plus_tide` (checked algebra from the split and the definitions
of `tide` and `w`). Formula (F) is an identity: `tide` is the exact remainder, not an estimate.

## 3. The tide bound T1 (K5)

Let `g(t) = 1/|Y + t q|`. Then `1/d_i = g(alpha)`, `1/d_j = g(-beta)`, `1/R = g(0)`, so

    tide = B [ beta (g(alpha) - g(0)) + alpha (g(-beta) - g(0)) ]
         = B [ beta (alpha g'(0) + e_1) + alpha (-beta g'(0) + e_2) ]
         = B (beta e_1 + alpha e_2),

because the first-order terms `beta alpha g'(0) - alpha beta g'(0)` cancel. Here `e_1, e_2` are the
Taylor remainders; `g'' = q^T Hess(1/|.|) q` and, on the segment, `|Y + t q| >= R - rho r > 0`.

**Hessian fact.** `Hess(1/|z|) = (3 z z^T - |z|^2 I)/|z|^5`, symmetric, with eigenvalues `2/|z|^3`
(radial) and `-1/|z|^3` (twice, tangential). For a vector `v`, `v^T Hess v = (3 (z.v)^2 - |z|^2 |v|^2)/|z|^5`.
With `a = (z.v)^2` and `Z = |z|^2 |v|^2`, Cauchy–Schwarz gives `0 <= a <= Z`, hence `-2Z <= 3a - Z <= 2Z`
(chem: `hessian_quadratic_form_is_at_most_twice_the_scale`, checked). So `|v^T Hess v| <= 2|v|^2/|z|^3`.

With `K := 1/(R - rho r)^3`: `|g''| <= 2 r^2 K`, and the Taylor remainder (named step
`taylor_second_order_remainder`) gives `|e_1| <= alpha^2 r^2 K`, `|e_2| <= beta^2 r^2 K`. Therefore

    |tide| <= B (beta alpha^2 + alpha beta^2) r^2 K = B alpha beta r^2 K =: T1,   T1 <= B r^2 /(4(R-r)^3).

Chem: `tide_bound_T1` (checked from the two calculus facts). With `x <= 1/8`, `rho <= 1`, `alpha beta <= 1/4`:
`T1 <= w (1/4)(1/64)(512/343) = (2/343) w` (chem: `far_tide_is_at_most_2_over_343_of_w`).

## 4. The push bound, first-derivative route (K5')

Newton's law plus the pair-force cancellation (K2, checked) gives

    Y'' = -G M ( beta F(D1) + alpha F(D2) ),   D1 = Y + alpha q,  D2 = Y - beta q.

So `a_tide := Y'' + G M F(Y) = -G M [ beta (F(D1) - F(Y)) + alpha (F(D2) - F(Y)) ]` (using `alpha+beta=1`).

**Directional Jacobian bound.** `DF(z) = (I - 3 n n^T)/|z|^3` with `n = z/|z|`. For a vector `v`,
`|DF(z) v|^2 = (|v|^2 + 3 (n.v)^2)/|z|^6 <= 4 |v|^2 / |z|^6`, since `(n.v)^2 <= |v|^2`
(Cauchy–Schwarz). So `|DF(z) v| <= 2|v|/|z|^3`. No symmetric-matrix operator-norm step is needed. Chem:
`the_jacobian_of_F_is_directionally_at_most_two_over_z_cubed` (checked).

By the mean value inequality for a vector field (named step `mean_value_inequality_for_a_vector`, the
integral of `DF` along the segment) and `|z| >= R - rho r` on the segment:

    |F(D1) - F(Y)| <= 2 alpha r K,   |F(D2) - F(Y)| <= 2 beta r K.

Hence `|a_tide| <= G M (beta 2 alpha r K + alpha 2 beta r K) = 4 G M alpha beta r K`. Chem:
`outer_acceleration_bound_from_the_first_derivative` (checked).

The push is `P := f R |a_tide| / 2`. With `|a_tide| <= 4 G M alpha beta r K` and `f G M = B`:
`P <= 2 w alpha beta x / (1 - rho x)^3`, so `P <= 2 (1/4)(1/8)(512/343) w = (32/343) w`. Chem:
`far_push_from_the_first_derivative_is_at_most_32_over_343_of_w`.

## 5. The push bound, second-derivative route (K6); the exact norm of D^2 F

The first-order terms cancel **exactly**, so `a_tide = -G M [ beta e'_1 + alpha e'_2 ]` with
`e'_1 = F(D1) - F(Y) - DF(Y)(alpha q)`, `e'_2 = F(D2) - F(Y) - DF(Y)(-beta q)`. The Taylor remainder
(named step `taylor_second_order_remainder`, applied to the vector field) gives
`|e'_1| <= (alpha^2/2) r^2 sup ||D^2 F||`, `|e'_2| <= (beta^2/2) r^2 sup ||D^2 F||` on the segment.

**The exact norm `||D^2 F(z)|| = 6/|z|^4`.** Since `F = -grad(1/|z|)`, `D^2 F = -D^3(1/|z|)`. Compute
`F_i = z_i |z|^{-3}`:

    d_j F_i = |z|^{-3} delta_ij - 3 z_i z_j |z|^{-5},
    d_k d_j F_i = -3|z|^{-5}(z_k delta_ij + delta_ik z_j + z_i delta_jk) + 15 z_i z_j z_k |z|^{-7}.

For unit `v`, `D^2 F(z)(v,v)_i = -3|z|^{-5}(2 (z.v) v_i + z_i) + 15 |z|^{-7} (z.v)^2 z_i`. Put
`c = (z.v)/|z|`. A direct calculation gives

    |D^2 F(z)(v,v)|^2 = |z|^{-8} (45 c^4 - 18 c^2 + 9),   |v| = 1.

On `t = c^2 in [0, 1]`, `45 t^2 - 18 t + 9 <= 36` (equivalently `(5t + 3)(t - 1) <= 0`). Chem:
`the_reduction_polynomial_is_at_most_thirty_six` (checked). So `|D^2 F(z)(v,v)| <= 6/|z|^4` for unit
`v`, with equality at `v = +-z/|z|` (`45 - 18 + 9 = 36`) and `3/|z|^4` across `z` (`0 - 0 + 9 = 9`);
chem: `the_two_extremal_directions_give_six_and_three`. Because `D^2 F` is symmetric, its operator norm
is the supremum over the diagonal, so `||D^2 F(z)|| = 6/|z|^4`. **This is the step K6 held as
`tide_acceleration_bound`; it is shown here exactly, with no Legendre series and no Banach fact.**

With `K4 := 1/(R - rho r)^4 = K^{4/3}` (write the two remainders with `sup ||D^2 F|| <= 6 K4`):

    |a_tide| <= G M ( beta (alpha^2/2) 6 K4 + alpha (beta^2/2) 6 K4 ) r^2 = 3 G M alpha beta r^2 K4.

Chem: `outer_acceleration_bound_from_the_second_derivative` (checked). Then
`P <= (3/2) w alpha beta x^2 / (1 - rho x)^4 <= (3/2)(1/4)(1/64)(4096/2401) w = (24/2401) w`. Chem:
`far_push_from_the_second_derivative_is_at_most_24_over_2401_of_w`.

## 6. The apocentre inequality (K7)

At `R' = 0`, `R R'' = |Y'|^2 + Y.Y''` (J-rad) and `Y.Y'' = -G M / R + Y.a_tide`. If `R'' <= 0` then
`|Y'|^2 <= G M / R + R |a_tide|`. Multiply by `f/2`, with `f G M = B`:

    motion = (f/2)|Y'|^2 <= w/2 + P,    P = (f/2) R |a_tide|.

Chem: `at_an_apocentre_the_motion_is_at_most_half_the_kepler_term_plus_the_push` (checked). This is
the only place the apocentre condition enters. `w/2 + P` is the motion of a radial deplenishment at
the turn; without `R'' <= 0` the motion can exceed `w` (a hyperbolic flyby).

## 7. The sandwich, and the two constants (K8)

At every time with `R >= 8 r` (turn or not), `motion >= 0` and `tide <= T1 <= 2w/343`, so

    u <= w + (2/343) w = (345/343) w.     (upper)

At a far apocentre, using `motion <= w/2 + P` and `tide >= -T1`:

    u >= w - (w/2 + P) - T1.

* **First-derivative route** (`P <= 32w/343`, `T1 <= 2w/343`): `u >= (1/2 - 32/343 - 2/343) w = (275/686) w`.
* **Second-derivative route** (`P <= 24w/2401`, `T1 <= 2w/343`): `u >= (1/2 - 24/2401 - 2/343) w = (2325/4802) w`.

Chem: `at_every_far_turn_the_margin_is_at_most_345_over_343_of_B_over_R`,
`at_every_far_apocentre_the_margin_is_at_least_275_over_686_of_B_over_R`,
`at_every_far_apocentre_the_margin_is_at_least_2325_over_4802_of_B_over_R` (all checked).

**Reconciliation (the task's discrepancy).** `2325/4802 > 0.4841` and `275/686 > 0.4008`, and
`2325/4802 > 275/686` (chem: `the_constants_are_what_the_md_says`). Both constants are **valid lower
bounds**: they differ only in the route to the push `P`. K6 uses the second derivative of `F` (order
`x^2`, cancelling the first order exactly); c2-m1-a1 uses only the first derivative (order `x`, no
cancellation). The exact norm in section 5 shows the second-derivative route is sound, so **the
stronger stated constant `2325/4802` is proved**, and no counterexample is needed. Neither constant is
sharp: c2-m1-a1's two-million-draw float run found `u R / B >= 0.4994`, whose edge looks like `1/2`
(that run is evidence only, and not used). Nothing here depends on the value of the constant, only on
its positivity — so the `275/686` route remains a valid fallback if one avoids the exact-norm step.

## 8. No far apocentre sequence has u_n <= 0; the spin branch

**Theorem N.** At every far apocentre (`R' = 0`, `R'' <= 0`, `R >= 8 r`), `u >= (275/686) w > 0`, since
`w = B/R > 0`. So no sequence of far apocentre turns of one pair has `u_n <= 0`. Chem:
`no_far_apocentre_turn_has_a_margin_at_or_below_zero`.

**The spin branch `R >= 2 h^2/(G M)` (m2-turn-margin-formula, used when the apocentre is not known).**
Here `h^2 <= G M R / 2`, so `motion = f h^2/(2 R^2) <= f G M /(4 R) = w/4`. Then
`u >= w - w/4 - T1 >= (3/4 - 2/343) w = (1021/1372) w > 0.74 w` and `u <= w + T1 <= (345/343) w < 1.01 w`.
Chem: `with_a_spin_bound_the_motion_is_at_most_a_quarter_of_the_kepler_term`, `the_spin_branch_sandwich`,
`the_spin_branch_constants`. This is the `R >= 2 h^2/(G M)` branch the task asks for; K6's Theorem S
replaces it (no `h` hypothesis) at the cost of the constant `1/4 -> 1/2` on the motion term.

**R-sandwich.** With `c = 275/686` and `C = 345/343`: `c B <= u_n R_n <= C B`. Both thresholds are
converted by division: a margin `u_n >= e` gives `R_n <= C B/e`; a bound `R_n <= S` gives
`u_n >= c B/S`; and `u_n -> 0` iff `R_n -> infinity`. (Pointwise, checked in `c2-m1-a1`; the sequence
step is J-seq there.)

## 9. The c1-a1 steps (discharged)

**Tide-from-S1.** With `T = m_k [F(Y - l_2 q) - F(Y + l_1 q)]`, `l_1 + l_2 = 1`, write
`T = -m_k int_{-l_2}^{l_1} DF(Y + s q) q ds` (an interval of length `1`). On it `|Y + s q| >= R - r >= R/2`
(the hypothesis `r <= R/2`), and `|DF(z) q| <= 2|q|/|z|^3 <= 2 r/(R/2)^3 = 16 r / R^3` (section 4). So

    |T| <= m_k * 1 * 16 r / R^3 = 16 m_k r / R^3.

Complete. The single non-algebra step is "the integral of a bounded vector field is bounded by length
times the bound" (named `tide_bound_from_s1`; chemlean cannot integrate).

**Volterra comparison.** Claim: if `|e''| <= L |e| + tau` on `[t_0, t]` and `e(t_0) = e'(t_0) = 0`, then
`|e(t)| <= tau (cosh(sqrt(L)(t - t_0)) - 1)/L`. Proof. Let `W(t) = tau (cosh(sqrt(L)(t-t_0)) - 1)/L`;
then `W'' = L W + tau`, `W(t_0) = W'(t_0) = 0`. Put `w = |e|`. Since `e(t) = int_{t_0}^t (t-s) e''(s) ds`,
`w(t) <= int_{t_0}^t (t-s)(L w(s) + tau) ds`. Also `W(t) = int_{t_0}^t (t-s)(L W(s) + tau) ds` (both
sides solve `X'' = L X + tau` with `X = X' = 0` at `t_0`). So `D := w - W` obeys
`D <= int_{t_0}^t (t-s) L D(s) ds <= int_{t_0}^t (t-s) L D_+(s) ds`, `D_+ = max(D, 0)`. Let
`M = sup D_+`. Iterating the positive kernel: `D_+(t) <= M L^m (t-t_0)^{2m} / (2m)!` for every `m`
(the kernel of `m` iterations is the same one, and `int_{t_0}^t (t-s)(s-t_0)^{2m} ds = (t-t_0)^{2m+2}/((2m+1)(2m+2))`).
The right side tends to `0`, so `D_+ = 0` and `w <= W`. Complete.

**The c1-a1 algebra** is checked: `J_factorisation` (`J = (kappa/a)(q_p - d)(Q - d)`), `margin_from_pericentre_gap`
(`q_p - d >= eta` gives `J >= kappa (1 - d/a_lo) eta`), `converse_gap_from_margin`, `tide_error_gives_the_CT_constant`.
These are K11 in the program. This discharges c1-a1's two `sorry`s (`volterra_comparison`, `tide_bound_from_s1`)
by the proofs above; in the program they remain named only because chemlean cannot integrate. c1-a1's
other steps were already shown there; nothing here weakens it.

## 10. The c1-a4 steps (discharged)

**Scaling law.** For `lam > 0`, `s_lam(q, v) = (lam q, lam^{-1/2} v)`. If `(q(t), v(t))` solves Newton
on `[0, T]` without collision, then `y(t) = lam q(lam^{-3/2} t)` solves it on `[0, lam^{3/2} T]` with
start `s_lam(q, v)`. Proof: `y'(t) = lam^{-1/2} q'(tau)`, `y''(t) = lam^{-2} q''(tau)`, `tau = lam^{-3/2} t`;
and the field `sum_j G m_j (q_j - q_i)/|q_j - q_i|^3` is homogeneous of degree `-2`, i.e.
`(lam u)/(lam |u|)^3 = u/(lam^2 |u|^3)`. Chem: `the_kepler_scaling_law_keeps_start_and_gaps`
(checked, the homogeneity identity). Gaps scale by `lam`; energy by `1/lam`, so its sign is kept (chem:
`the_scaling_law_sends_energy_to_energy_over_lam`); and uniqueness of the solution from a start gives
`s_lam(x) -> x` as `lam -> 1`.

**Kepler existence and periodicity (c1-a4 J2).** The planar Kepler problem `u'' = -mu u/|u|^3`, `u_0 != 0`:
there is a unique maximal solution off collision; for negative energy it is periodic and passes every
phase. Proof (standard): the angular momentum `u x u'` is a nonzero constant, so the motion stays in a
plane and in polar form `r'' = -mu/r^2 + L^2/r^3`, `L = |u x u'|`; the effective potential gives bounded
motion with `r` between the two roots of `mu/r - L^2/(2 r^2) = -E`, `r'' = 0` there, so the solution is
periodic; `theta' = L/r^2` has a fixed sign so every phase is passed. Named `kepler_existence_periodicity`
(chemlean has no ODE solver). Used by c1-a4 (Example 1, the Lagrange triangle) and c1-a1 (the osculating
ellipse over one period).

**Finite-time C^1 dependence (c1-a4 J3).** For a smooth ODE `x' = X(x)` on a compact time interval
`[0, T]` whose solution avoids collision, the flow `(t, x_0) -> Phi_t(x_0)` is `C^1` (indeed `C^infty`)
in `x_0`. Proof (standard): the variational equation `d/dt (D Phi) = DX(Phi) D Phi`, `D Phi(0) = I`, is
linear with continuous coefficients on `[0, T]` (compactness of the trajectory), so its solution exists
and is continuous by the integral-equation/Gronwall argument. Named `flow_is_c1_in_its_start`. This is
the fact c1-a4 uses in its section 4 to differentiate `eps -> gap(Phi_{t*}(x + eps v))`.

## 11. Status, sorries, joins

**Status: proved-conditional.** All algebra and arithmetic is checked by chemlean for every case (K1 to
K12). Seven named steps remain, each with the complete hand proof above:

| Named step | Where | Proof |
| --- | --- | --- |
| `jacobi_split` | section 1 | kinetic identity K1 checked; the rest is J-phys (the physical energy) |
| `taylor_second_order_remainder` | sections 3, 5 | integral remainder of Taylor's formula |
| `mean_value_inequality_for_a_vector` | section 4 | integral of `DF` along a segment |
| `volterra_comparison` | section 9 | iteration on the positive kernel |
| `tide_bound_from_s1` | section 9 | `|DF| <= 2/|z|^3` on an interval of length 1 |
| `kepler_existence_periodicity` | section 10 | angular momentum and the effective potential |
| `flow_is_c1_in_its_start` | section 10 | linear variational equation on a compact interval |

**What this closes for the parent.** The local turn calculus behind K3, K6, c1-a1, c1-a3, c1-a4 and
c2-m1-a1 no longer rests on any of the shared mechanical `sorry`s: they are either checked here (the
Jacobi identity, the turn formula, the two push bounds, both constants, the sandwich, `u_n > 0`) or
proved by hand (the seven rows above). The stronger constant `2325/4802` is proved; the weaker
`275/686` is kept as a fallback with the same positive consequence.

**What this does not do.** It is one excursion / one turn: it does not prove a *uniform* margin over all
trips, a bound on `sup_n R_n`, the identity of the pair across trips, or anything about H. Margin loss
by `R_n -> infinity` (node R/O) is untouched. Strict closure of the parent M1 node is not claimed.
`strict_closed = false`: the seven steps above are analysis (integrals, ODE theory) that chemlean cannot
check, not dynamic gaps — but they are unshown in the program, so the node is not closed by this file.

**Program results.** `uv run chemlean three_bodies/leaves/b4-m1-margin-local-01-turn-calculus.chem.py`
reports `not finished (37 theorems; resting 14 on sorry, 25 on assumptions)`. `--sorries` lists exactly
the seven steps in the table above.
