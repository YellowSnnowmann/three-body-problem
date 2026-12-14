# m1-extract-h43-herman-normal-form: mechanical micro-ledger

Read-only extraction. This file writes no proof program and edits no existing file. It splits the
exact remaining claim of child `h43-herman-normal-form` under parent **H4** into elementary
obligations with one proof step each, and names every piece that is not eligible and why. It claims
no strict closure.

## Sources read

- [`h43-herman-normal-form.md`](h43-herman-normal-form.md), the whole child.
- [`h43-herman-normal-form.chem.py`](h43-herman-normal-form.chem.py), the whole program.
- [`h43-herman-hypotheses-and-separation.md`](h43-herman-hypotheses-and-separation.md), the sibling
  that consumes this child's parts 1 to 4 (sections 2 and 3), read to confirm what the parent H4
  needs from this leaf and which of its inputs are joins.
- [`CORE-H-k6-herman.md`](CORE-H-k6-herman.md), sections 4, 8 and 10, the H4/H43 judge, read to
  place the child's blockers against the parent.
- The child's own quotations of notes 183, 184 and 185. I did not reopen those notes beyond the
  child's text.

No outside paper was read. The child's one float run (`0.3820`) is evidence only and nothing rests
on it.

## The exact remaining claim of the child

The child's verdict is **proved-conditional**. Its parts 1 to 4 rest on exactly five inputs, all
`sorry` in the program:

- **R1**, the exact section return differs from the angle-free model by `O(p^N)` in `C^8` for every
  fixed `N`, from note 184 sections 1 and 3. Read, not re-derived.
- **R2**, `p^3 omega_m` tends to `Omega0(t) = K (rho/(2t))^(3/2)` in `C^8`, also in `z`, from notes
  184 and 185. Read, not re-derived.
- **R3**, the invariant graph is within `O(p^J)` of `z_*(t)` in `C^5` for every fixed `J`, from note
  184. Read, not re-checked.
- **IFT**, the inverse function theorem with a parameter and the derivative bounds for an inverse.
  Textbook, not proved.
- **Faa di Bruno**, the `C^k` bound of a composition. Textbook, not proved.

Given these, the claim is four parts. Let `omega~` be the lifted inner mean longitude increment on
the graph, `tau` the increment of `t`, `gamma0 = (sqrt5 - 1)/2`, `n` an integer, and
`r = omega~ - n - gamma0`.

- **(1) Twist.** `d r/dt = p^-3 (Omega0'(t) + o(1))`; `Omega0'` has one sign, `m_d <= |Omega0'| <=
  M_d` on `2d <= t <= 5d` with `m_d = (3/2) K (rho/2)^(3/2) (5d)^(-5/2) > 0`; so
  `|d r/dt| >= (m_d/2) p^-3`.
- **(2) Strip.** Some integer `n` makes `{|r| <= 2}` lie in `3d <= t <= 4d`, and
  `(lambda,t) -> (lambda,r)` is a `C^5` diffeomorphism of that set onto `(R/Z) x [-2,2]`.
- **(3) Form.** In `(lambda,r)` the graph map is
  `(lambda,r) -> (lambda + gamma0 + r mod 1, r + phi(lambda,r))` with **no correction in the first
  slot**, and `||phi||_{C^4} <= C(p^(N-3) + p^(K-3))` for all fixed `N,K`; `O(p^6)` with
  `tau = O(p^9)`.
- **(4) Diophantine.** `q |q gamma0 - a| >= 1/4` for all integers `q >= 1`, `a`.

Sections 2 to 7 carry the hand proof. Only the finite algebra, order, substitution and exponent
pieces are eligible below. R1, R2, R3, IFT, Faa di Bruno, the real-power calculus, the strip's
monotonicity and diffeomorphism, the integral mean-value step, and the composition machinery are
dropped.

## Coverage of the claim

Every clause is either an eligible row or a named dropped piece. None is omitted.

| case | exact case | disposition |
| --- | --- | --- |
| C01 | part 1: `W_t = a' + b_t` and `d r/dt = p^-3 W_t` | H43NF-05; the identity is substitution |
| C02 | part 1: `\|a' - Omega0'\| <= m_d/4` and `\|b_t\| <= m_d/4` | H43NF-03, H43NF-04 |
| C03 | part 1: `Omega0'` formula, one sign, `m_d <= \|Omega0'\| <= M_d`, `m_d` formula `> 0` | dropped D-CALC |
| C04 | part 1: `\|d r/dt\| >= (m_d/2) p^-3` | H43NF-05 |
| C05 | part 2: `n = floor(...)` gives `r(0,t*)` in `[0,1)` | H43NF-09 |
| C06 | part 2: `\|r(lambda,t*)\| <= 11/10` | H43NF-10, given the `b` difference (D-SPLIT) |
| C07 | part 2: `t -> r` strictly monotone, IVT bijection onto `[-2,2]`, `C^5` diffeo and inverse | dropped D-STRIP |
| C08 | part 2: `delta = 4 p^3/mu <= d/2` and the window inside `[3d,4d]` | H43NF-06 |
| C09 | part 2: at `\|t-t*\| = delta`, `\|r\| >= 29/10` on each side | H43NF-07, H43NF-08 |
| C10 | part 3: `lambda_+ = lambda + gamma0 + r mod 1` (integer `n`), twist coefficient one | H43NF-01 |
| C11 | part 3: `phi = r_+ - r = p^-3 (W_+ - W)` | H43NF-02, H43NF-12 |
| C12 | part 3: `phi = P1 + P2` | H43NF-13 |
| C13 | part 3: `a(T)` cancels in `P2` | H43NF-14 |
| C14 | part 3: `d^k T/dr^k = p^(3k) (d^k/mathcal-T/ds^k)`, `T_r = O(p^3)` | H43NF-11 (k=1, iterated) |
| C15 | part 3: `\|\|T\|\|_{C^5} <= C` and the inverse `C^5` bound | dropped D-IFT |
| C16 | part 3: `P1 = p^-3 tau^ Q`, `Q` the `W_t` integral, `\|\|P1\|\|_{C^4} <= C p^(N-3)` | dropped D-INTEGRAL |
| C17 | part 3: `\|\|P2\|\|_{C^4} <= C p^(K-3)`, composition bounds | dropped D-FAA |
| C18 | part 3: `\|\|phi\|\|_{C^4} <= C(p^(N-3)+p^(K-3))`, choice of `N,K` | dropped D-CLOSURE |
| C19 | part 3: `p^-3 p^9 = p^6` and the general `p^N/p^3 = p^(N-3)` | H43NF-15, H43NF-17 |
| C20 | part 4: `u v q^2 = \|a^2+aq-q^2\|` and `q\|q gamma-a\| = q^2 u` | H43NF-18, H43NF-19 |
| C21 | part 4: `a^2+aq-q^2` is an integer and not zero | H43NF-20 |
| C22 | part 4: `q^2 u >= 1/4` from `u v q^2 >= 1` and `v <= u+3` | H43NF-21 |
| C23 | s.2: `W = a+b`, `\|\|a-Omega0\|\| -> 0`, `\|\|b\|\|_{C^5} <= C(p^J+p^(N+3))` | dropped D-SPLIT |
| C24 | s.2: `tau = O(p^N)` in `C^5`, and `t_+` in the band | dropped D-TAU |
| C25 | s.6: each `r`-derivative gains `p^3`; the `p^-3` of `phi` is paid once | H43NF-11, H43NF-15 |
| C26 | s.6: pessimistic count `p^-15` against `p^18` | H43NF-16 |
| C27 | s.7: area-form change, exact symplecticity, extended base map, band ends | dropped D-OUT (not claimed) |
| C28 | s.8: the three sorries `R1` to `R3`, `IFT`, Faa di Bruno | dropped D-R1, D-R2, D-R3, D-IFT, D-FAA |
| C29 | Herman's theorem and the invariant curve theorem (not used, not read) | dropped D-HERMAN |
| C30 | the one float run `0.3820` | dropped D-FLOAT |
| C31 | any route through A06, A15, wave-integral composition | dropped D-ROUTE (none used) |

## Eligible obligations

Each row is one self-contained implication over the reals, or over the integers where stated. The
hypotheses are the exact antecedents of that one implication. Definitions (such as `r = omega - n -
g` or `u = |gamma - a/q|`) are part of the statement, not assumptions of its conclusion. No row
assumes a floor, a compactness, a smoothness, an estimate from a note, or its own conclusion. The
route column names the child's own chemlean theorem where one exists; a "new" row is a scalar step
of the same size that the child does by hand and does not encode.

| id | exact hypotheses | exact conclusion | one proof step | supplies | route |
|---|---|---|---|---|---|
| H43NF-01 | `lam, r, n, g` reals, `n` an integer | `(lam + (r + n + g)) - n = lam + g + r` | regroup the sum and cancel `-n + n` | C10 | `the_twist_coefficient_is_one_by_construction` |
| H43NF-02 | `w1, w2, n, g` reals | `(w2 - n - g) - (w1 - n - g) = w2 - w1` | expand both sides and cancel `-n - g` | C11 | `the_growth_of_r_is_exactly_the_change_of_omega` |
| H43NF-03 | `w > 0`, `\|a1 - w\| <= w/4`, `\|bt\| <= w/4` | `w/2 <= a1 + bt <= 3w/2` | `3w/4 <= a1 <= 5w/4`; add `-w/4 <= bt <= w/4` | C02, C25 | `r_derivative_in_t_has_the_size_of_the_period_gradient` |
| H43NF-04 | `w > 0`, `\|a1 + w\| <= w/4`, `\|bt\| <= w/4` | `a1 + bt <= -w/2`, `\|a1 + bt\| >= w/2` | `-5w/4 <= a1 <= -3w/4`; add the `bt` bounds | C02, C04 | new (sign form, same size as H43NF-03) |
| H43NF-05 | `p > 0`, `m > 0`, `\|Wt\| >= m/2`, `drdt = Wt/p^3` | `\|drdt\| >= (m/2) p^-3` | `\|Wt/p^3\| = \|Wt\|/p^3 >= (m/2)/p^3` | C01, C04, C25 | new (quotient form) |
| H43NF-06 | `p > 0`, `mu > 0`, `d > 0`, `p^3 <= mu d/8` | `4p^3/mu <= d/2`, `(7/2)d - d/2 = 3d`, `(7/2)d + d/2 = 4d` | multiply the first by `4/mu > 0`; then arithmetic | C08 | `the_window_of_the_strip_fits_in_the_band` |
| H43NF-07 | `p > 0`, `mu > 0`, `-11/10 <= rstar <= 11/10`, `gain = (mu/p^3)(4p^3/mu)`, `rend >= rstar + gain` | `gain = 4`, `rend >= 29/10`, `rend > 2` | cancel `mu` and `p^3`; add `11/10 + 4` | C09 | `the_strip_edges_are_reached_inside_the_window` |
| H43NF-08 | `p > 0`, `mu > 0`, `-11/10 <= rstar <= 11/10`, `gain = (mu/p^3)(4p^3/mu)`, `rend <= rstar - gain` | `gain = 4`, `rend <= -29/10`, `rend < -2` | cancel `mu` and `p^3`; subtract `11/10 + 4` | C09 | new (the other side of H43NF-07) |
| H43NF-09 | `s, g, n` reals, `n` an integer, `n <= s - g < n + 1`, `r0 = s - g - n` | `0 <= r0 < 1` | subtract `n` from both inequalities | C05 | new (floor characterisation, subtraction only) |
| H43NF-10 | `0 <= r0 < 1`, `\|rstar - r0\| <= 1/10` | `\|rstar\| <= 11/10` | `\|rstar\| <= \|r0\| + \|rstar - r0\| < 1 + 1/10` | C06 | new (triangle inequality) |
| H43NF-11 | `p > 0`, `mu > 0`, `Wt >= mu`, `omega_t = Wt/p^3` | `1/omega_t = p^3/Wt`, `p^3/Wt <= p^3/mu` | reciprocal of a positive quotient; compare positive denominators | C14, C25 | `the_inverse_in_r_gains_p_cubed_per_derivative` |
| H43NF-12 | `p > 0`, `W1 = p^3 omega1`, `W2 = p^3 omega2`, `r1 = omega1 - n - g`, `r2 = omega2 - n - g` | `r2 - r1 = p^-3 (W2 - W1)` | subtract the `r` definitions, substitute `omega = W/p^3`, divide by `p^3` | C11 | new (the `phi` identity) |
| H43NF-13 | `A, B, C` reals | `A - C = (A - B) + (B - C)` | add and subtract `B` | C12 | `the_increment_splits_into_a_time_part_and_a_longitude_part` |
| H43NF-14 | `a, b1, b2` reals | `(a + b1) - (a + b2) = b1 - b2` | cancel `a` | C13 | `the_longitude_part_does_not_see_the_averaged_rate` |
| H43NF-15 | `p > 0`, `p <= 1` | `p^9/p^3 = p^6`, `p^6 <= p` | quotient of powers; `p^5 <= 1` | C19, C25 | `the_error_budget_closes_with_o_p_nine_in_t` |
| H43NF-16 | `p > 0`, `p <= 1` | `p^18/p^15 = p^3`, `p^3 <= 1` | quotient of powers; `p <= 1` | C26 | `even_four_derivatives_at_p_cubed_each_need_only_a_fixed_power` |
| H43NF-17 | `p > 0`, `N >= 3`, `J >= 3` integers | `p^N/p^3 = p^(N-3)`, `p^J/p^3 = p^(J-3)` | quotient of powers | C19 | new (general form of H43NF-15) |
| H43NF-18 | `gamma, gamma', a, q` reals, `gamma + gamma' = -1`, `gamma gamma' = -1`, `u = \|gamma - a/q\|`, `v = \|gamma' - a/q\|`, `q != 0` | `u v q^2 = \|a^2 + a q - q^2\|` | multiply the two absolute values; expand with the two symmetric relations; multiply by `q^2` | C20 | new (substitution and expansion) |
| H43NF-19 | `q > 0`, `u = \|gamma - a/q\|` | `q \|q gamma - a\| = q^2 u` | `q gamma - a = q(gamma - a/q)`, `\|q\| = q` | C20 | new (substitution) |
| H43NF-20 | `a, q` integers, `q >= 1` | `a^2 + a q - q^2 != 0` | minimal-`q` infinite descent: `(2a+q)^2 = 5q^2`, so `5 \| 2a+q`, `5 \| q`, `5 \| a`, and `(a/5, q/5)` is a smaller solution | C21 | new (integer descent) |
| H43NF-21 | `q >= 1`, `u > 0`, `v > 0`, `v <= u + 3`, `u v q^2 >= 1` | `q^2 u >= 1/4` | if `u >= 1/4` then `q^2 u >= 1/4`; else `v <= u + 3 < 4` and `q^2 u >= 1/v > 1/4` | C22 | `golden_ratio_is_badly_approximable_core_step` (its `u < 1` branch) |

## What the rows give and do not give

- They give the finite skeleton of the child: the twist coefficient and the growth of `r`
  (H43NF-01, H43NF-02, H43NF-12); the twist sign and size once `m_d` and the error bound are granted
  (H43NF-03 to H43NF-05); the strip window and the two edges (H43NF-06 to H43NF-10); the inverse
  derivative gain and the `phi` split (H43NF-11 to H43NF-14); the exponent budgets (H43NF-15 to
  H43NF-17); and the golden-ratio arithmetic once the integer nonvanishing is granted (H43NF-18 to
  H43NF-21).
- They do **not** prove the child. R1, R2, R3, IFT and Faa di Bruno are dropped. So the rows do not
  establish that the return differs from the model, that `p^3 omega` tends to `Omega0`, that the
  invariant graph is close to `z_*`, that `W = a + b` with the stated bounds, that `tau` is small in
  `C^5`, that the inverse `T` is `C^5` with a `p`-free norm, or that `phi` is small in `C^4`.
- They do not give the strip's monotonicity, IVT bijection or diffeomorphism (D-STRIP), the
  real-power calculus of `Omega0'` (D-CALC), or the integral mean-value form of `P1`
  (D-INTEGRAL).
- **No strict closure.** `strict_closed` is not asserted. The child's `proved-conditional` verdict
  stands.

## DROPPED (ineligible, with reason)

- **D-R1 the exact-return estimate.** The exact section return differs from
  `(lambda + omega_m, t, Z_m)` by `O(p^N)` in `C^8` for every fixed `N`, note 184 sections 1 and 3.
  Reason: unproved read-only join and cited source (note 184). H43NF-03 to H43NF-05 take the
  resulting scalar bounds as explicit hypotheses; they do not produce them.
- **D-R2 the limit of `p^3 omega_m`.** `p^3 omega_m -> Omega0(t) = K (rho/(2t))^(3/2)` in `C^8`,
  also in `z`, notes 184 and 185. Reason: unproved read-only join and cited source. Ineligible.
- **D-R3 the invariant graph.** `\|\|h - z_*\|\|_{C^5} <= C p^J` for every fixed `J`, note 184.
  Reason: unproved read-only join and cited source. Ineligible.
- **D-CALC the `Omega0'` power law (C03).** `Omega0'(t) = -(3/2) K (rho/2)^(3/2) t^(-5/2)`, its one
  sign on the band, and the range `m_d <= |Omega0'| <= M_d` with `m_d = (3/2) K (rho/2)^(3/2)
  (5d)^(-5/2)`. Reason: real-variable calculus on a rational power (the power rule and monotonicity
  of `t -> t^(-5/2)`); this is analysis of a real function and is not in the current chemlean
  finite-algebra fragment. The eligible rows H43NF-03 to H43NF-05 take `m_d, M_d` and the error
  bound as explicit antecedents; they do not derive them.
- **D-SPLIT the splitting `W = a + b` and its bounds (C06, C23).** `a(t) = p^3 omega_m(t, z_*(t))`,
  `b = p^3[omega_m(t,h) - omega_m(t,z_*)] + p^3 omega_e`, `\|\|a - Omega0\|\|_{C^5} -> 0`,
  `\|\|b\|\|_{C^5} <= C(p^J + p^(N+3))`. Reason: needs R1, R2, R3 and the integral of the
  `z`-derivative of `p^3 omega_m` (a mean-value step). Unproved read-only join and analysis.
  Ineligible.
- **D-TAU the small `t`-increment (C24).** `tau(lambda,t) = tau_e(lambda,t,h(lambda,t))`, so
  `\|\|tau\|\|_{C^5} <= C p^N`, and `t_+` stays in the band. Reason: needs R1 and a margin estimate.
  Ineligible.
- **D-STRIP monotonicity and diffeomorphism (C07).** `t -> r(lambda,t)` is strictly monotone with
  slope at least `mu p^-3`, the IVT makes it a bijection onto an interval containing `[-2,2]`, the
  slope is nonzero so `(lambda,t) -> (lambda,r)` is a `C^5` diffeomorphism, and its inverse is
  `C^5`. Reason: external analysis (monotonicity, intermediate value theorem, inverse function
  theorem). Ineligible.
- **D-IFT the inverse-function bound (C15, C28).** A `C^5` bound for the inverse of
  `t -> W(lambda,t)` depending only on `\|\|W\|\|_{C^5}` and `1/min W_t`. Reason: textbook external
  analysis; a named `sorry` in the child's program. Ineligible.
- **D-FAA composition bounds (C17, C28).** `\|\|g o (f1,f2)\|\|_{C^k} <= C(k) \|\|g\|\|_{C^k}
  (1+\|\|f\|\|_{C^k})^k`, for `b(lambda+g+r, T)` and `tau(lambda, T)`. Reason: textbook Faa di
  Bruno, external analysis; a named `sorry`. Ineligible.
- **D-INTEGRAL the `P1` integral form and bound (C16).** `P1 = p^-3 tau^ Q` with
  `Q = int_0^1 W_t(lambda_+, T + s tau^) ds`, and `\|\|P1\|\|_{C^4} <= C p^-3 \|\|tau\|\|_{C^4}`.
  Reason: fundamental theorem of calculus / integral mean value, external analysis. Ineligible.
- **D-CLOSURE the final `C^4` bound (C18).** `\|\|phi\|\|_{C^4} <= C(p^(N-3)+p^(K-3))` and the
  choice of `N,K` large enough. Reason: inherits D-SPLIT, D-TAU, D-FAA, D-INTEGRAL; it is not an
  independent scalar step. Ineligible.
- **D-HERMAN Herman's theorem and the invariant curve theorem (C29).** The child explicitly does
  not use it and did not read Lazzarini-Marco-Sauzin section 3.6. Reason: cited mathematical source
  and not part of this child's form claim. Ineligible. No eligible row uses it.
- **D-OUT the parts the child does not claim (C27).** The change of the area form to
  `2 pi p^5 |Omega0'|^-1 dr^dlambda`, any question of exact symplecticity for `dlambda ^ dr`, the
  extended base map and the two ends of the band. Reason: the child marks these as the H43 step
  that applies the theorem, not this leaf; not claimed here. No obligation.
- **D-FLOAT numerical evidence (C30).** The minimum of `q |q gamma0 - a|` over `q < 200000` is
  `0.3820`, a float run the child labels evidence and not proof. Reason: numerical evidence.
  Ineligible, and nothing rests on it.
- **D-ROUTE any route through A06, A15, or wave-integral composition (C31).** No eligible row uses a
  definite integral (A06), a symbolic angle (A15), a trigonometric parametrisation, or a
  phase/wave composition. Such a route is excluded.
- **D-GENERAL-EXP symbolic exponents beyond H43NF-17.** The arbitrary `N, J` form is the same
  one-step quotient of powers; H43NF-17 records it for integer `N, J >= 3`. A symbolic-exponent
  arithmetic beyond integer exponents is not in the current fragment, but needs no new idea.

## What this ledger does not do

No row closes a node, and no row is a strict closure. The child's `proved-conditional` verdict
stands: it rests on R1, R2, R3, IFT and Faa di Bruno, and its hand proof (D-CALC, D-SPLIT, D-TAU,
D-STRIP, D-IFT, D-FAA, D-INTEGRAL, D-CLOSURE) is not machine-checked here. The eligible rows are
only the finite algebra, order, substitution and exponent subset, recorded so a reviewer can see
exactly what is left. I wrote no proof program, used no float run, and edited no existing file.
