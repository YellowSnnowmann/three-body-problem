# m1-extract-p3: mechanical micro-ledger for child P3 under parent P

Scope. Child **P3** of parent **P** in [`LEAF_B.md`](../../../LEAF_B.md): "That departure —
verify the floor on the whole tail including equality at the limiting periapse." Carried by
[`b4-p-parabolic-a7-limit-binary-exists-corrected-rate.md`](b4-p-parabolic-a7-limit-binary-exists-corrected-rate.md)
and its program
[`b4-p-parabolic-a7-limit-binary-exists-corrected-rate.chem.py`](b4-p-parabolic-a7-limit-binary-exists-corrected-rate.chem.py).
Read for this extraction: those two files, the P table of [`LEAF_B.md`](../../../LEAF_B.md),
and the dependency ledger [`m1-micro-inventory.md`](m1-micro-inventory.md), which lists P3 under
P with the evidence line "future clearance of the remaining binary; tail open". No other leaf
was opened.

What the child's exact remaining claim is. The leaf's theorem is conditional on H1 to H5. Its
items are (a) the bootstrap bounds, (b) the radial law, (c) the time law, (d) the `R^-3` energy
rate, (e) convergence of `s` and `A` and their exact `R^(-3/2)` rate, (f) the limit binary and
the periapse floor, (g) the exact `R^(-1/2)` outer-direction rate, and the two propositions of
section 5 plus the invalidity of the note-132 route in section 6. The blockers are exactly H2
and H5 (the departure, which the leaf assigns to P1/P2) and the open phase condition `H_phase`.
None of those is discharged here.

Method. Every eligible row is one self-contained obligation over scalars, fixed rational data, or
one exact rational computation, with an exact antecedent and a single proof step: substitution,
one rearrangement, one order comparison, one sign division, or one finite exact computation.
No row uses A06 (definite integral/FTC2), A15 (symbolic trigonometry), wave-integral
composition, a cited source, an unproved read-only join, external analysis, or numerical
evidence. No desired conclusion is placed among a row's hypotheses. No float appears; every
sample below is exact rational.

Standing notation, as in leaf section 1. `G = 1`. `m = m1+m2`, `K = m+m3`, `M_in = m1 m2/m`,
`M_out = m m3/K`, `nu = m1 m2/m^2`. `q`, `u`, `r = abs(q)`; `Y`, `R = abs(Y)`, `N = Y/R`,
`h = Y x Y'`; `s = q x u`; `eps = abs(u)^2/2 - m/r`; `A = u x s/m - q/r`; `a = m/(2 abs(eps))`;
`e = abs(A)`; `E` total energy; `L = M_in s + M_out h`. `a_max = m1 m2/abs(E)`;
`H = (abs(L) + 2 M_in sqrt(m a_max))/M_out`; `c_s = 19 m3 a_max^2`; `c_V = 8 m3 a_max^2`.
`abs(x)` is the absolute value or Euclidean norm of a scalar or vector `x`.

Status words. **CHECKED** = the leaf program already proves the row in this exact form.
**CHECKABLE** = the row is not a separate theorem there but follows by the named current
chemlean construct (`given`/`show`, exact rational computation) from the stated antecedents.
No row closes P3, and no strict closure is claimed.

## 1. Eligible obligations, dependency order

### 1.1 Exact finite identities of the mechanics

| id | deps | exact hypotheses | exact conclusion | one step | status / source |
|---|---|---|---|---|---|
| P3-01 | none | the program's four exact rational states (`POS`, `RAD`, `VEL`, `PERT`); `m = 5/3`; `s = q x u`; `q'' = -m q/r^3 + U` | at each state `s' = q x q''` and `A' = (U x s + u x s')/m` (the Kepler part cancels) | exact rational cross/dot computation at the four listed states | CHECKED (`runge_lenz_derivative_has_only_the_tide_terms`) |
| P3-02 | none | the program's four rational states (`POS`, `RAD`, `VEL`); `m = 5/3`; `s = q x u`; `A = u x s/m - q/r`; `eps = abs(u)^2/2 - m/r` | `abs(A)^2 = 1 + 2 eps abs(s)^2/m^2` at each state | exact rational computation at the four states | CHECKED (`eccentricity_identity_e2_equals_one_plus_two_eps_s2_over_m2`) |
| P3-03 | none | the program's two rational collinear states; `m = m1+m2`, `M_in`, `M_out`; `q = x2-x1`, `u = v2-v1`, `V = v3-(m1 v1+m2 v2)/m`, `rho_i = abs(x3-x_i)`; `E = kin - pot` | `E = M_in eps + (M_out/2) abs(V)^2 - m3 (m1/rho1 + m2/rho2)` at both states | exact rational computation at the two states | CHECKED (`jacobi_energy_splits_at_rational_collinear_states`) |
| P3-04 | none | Kepler ellipse `x = a(cos E - e)`, `y = a g sin E`, weight `dM = (1 - e cos E) dE`; `e` in `{1/3, 1/2, 4/5}` | `mean(x^2) = a^2(1+4e^2)/2` and `mean(y^2) = a^2(1-e^2)/2` | exact moments of `cos^k` over a circle | CHECKED (`kepler_second_moments_are_the_stated_ones`) |
| P3-05 | none | symbols `a`, `e`; `T_x = a^2(1+4e^2)/2`, `T_y = a^2(1-e^2)/2` | `T_x - T_y = (5/2) a^2 e^2` | polynomial expansion | CHECKED (`the_second_moment_difference_is_five_halves_a_squared_e_squared`) |
| P3-06 | none | `T = diag(Tx,Ty,0)`, `N = (nx,ny,nz)`, `abs(N) = 1`, at the program's three exact `(Tx,Ty)` and three exact `N` samples | `(T N) x N = (Ty ny nz, -Tx nx nz, (Tx-Ty) nx ny)` | exact rational cross product at the samples | CHECKED (`the_mean_quadrupole_torque_has_the_stated_components`) |
| P3-07 | none | `Tx = 5/2`, `Ty = 1/2` (so `Tx != Ty`); `N` in `{e_x, e_y, e_z, (3/5,0,4/5), (1/2,1/2,0), (1/3,2/3,2/3)}` | `(T N) x N = 0` exactly on the three axes and nonzero at the three off-axis samples | exact rational computation | CHECKED (`the_mean_quadrupole_torque_vanishes_only_on_the_axes`) |
| P3-08 | none | `V = (m3/(2R^3))(3(q.N)^2 - abs(q)^2)`, `M = (m3/R^3)(3 N N^T - I)`; `q` in `POS[:3]`, `N` in `{(3/5,0,4/5),(0,1,0)}`, `m3 = 7/3`, `R = 5` | `M q = (m3/R^3)(3(q.N) N - q)` and `(1/2) q.M q = V` | exact rational dot product at the samples | CHECKED (`the_gradient_of_the_quadrupole_potential_is_the_compact_tide`) |
| P3-09 | none | `N = Y/R`, `h = Y x Y'`, `R = abs(Y)`, `R' = Y.Y'/R`, at the program's three rational Pythagorean samples | `N' = (h x N)/R^2` | exact rational derivative computation | CHECKED (`the_outer_direction_drift_identity`) |
| P3-10 | none | `h.N = 0`, `abs(N) = 1`, at the program's two samples | `abs(h x N)^2 = abs(h)^2 abs(N)^2 - (h.N)^2 = abs(h)^2` | Lagrange identity plus exact computation | CHECKED (`a_perpendicular_pair_has_cross_norm_equal_to_its_norm`) |
| P3-11 | none | `e` in `{0, 1/3, 4/5}`; `Tx = (1+4e^2)/2`, `Ty = (1-e^2)/2`; `(n1,n3)` in `{(3/5,4/5),(1/2,1/2),(5/13,12/13)}`; `N = (n1,0,n3)`, `TN = (Tx n1, 0, 0)` | the y-component of `(T N) x N` is `-Tx n1 n3`, nonzero; and `Ty > 0` | exact rational computation | CHECKED (`the_secular_torque_is_not_zero_so_the_averaged_rate_is_R_to_minus_3_halves`) |
| P3-12 | none | `L = M_in s + M_out h` and `h = 0` | `s = L/M_in` | substitute `h = 0`, divide by `M_in != 0` | CHECKABLE (substitution; section 4 radial case) |
| P3-13 | none | `N' = (h x N)/R^2` and `h = 0` | `N' = 0` | substitute `h = 0` in a cross product | CHECKABLE (substitution; section 4 radial case) |

### 1.2 Exact constants and rate arithmetic

| id | deps | exact hypotheses | exact conclusion | one step | status / source |
|---|---|---|---|---|---|
| P3-14 | none | none | `2 (4/3)^3 = 128/27 <= 19/4` | exact rational arithmetic | CHECKED (`the_constant_arithmetic_of_the_bounds`) |
| P3-15 | none | none | `3*256/(4*81) = 64/27 <= 12/5` | exact rational arithmetic | CHECKED (`the_constant_arithmetic_of_the_bounds`) |
| P3-16 | none | none | `(19/4)*4 = 19` and `(19/4)*8 = 38` | exact rational arithmetic | CHECKED (`the_constant_arithmetic_of_the_bounds`) |
| P3-17 | none | none | `(3/2)(2/3) = 1`, `(3/2)-(3/2) = 0`, `(3/2)-(1/2) = 1` | exact rational arithmetic | CHECKED (`the_constant_arithmetic_of_the_bounds`) |
| P3-18 | none | none | `2 (256/27)/3 = 512/81` | exact rational arithmetic | CHECKED (`the_theta_of_the_radial_law_is_of_order_R_to_minus_two`) |
| P3-19 | none | `K > 0`, `w > 0`, `w^2 = 2K`, `A0 = (3/2) w` | `A0^2 = 9K/2` | substitute `w^2 = 2K` and expand | CHECKED (`the_time_law_constant_is_nine_halves_K`) |
| P3-20 | none | `K > 0`, `w > 0`, `w^2 = 2K` | `3 (2/(3w)) = 2/w` | cancel `3` in a field | CHECKED (`the_sharp_rate_constants`) |
| P3-21 | none | `K > 0`, `R > 0`, `R'^2 >= 3K/(2R)` | `R'^2 >= K/R` | `3/2 >= 1` | CHECKABLE (order; lower half of (3.4)) |

### 1.3 Scalar order and substitution steps of the proof

| id | deps | exact hypotheses | exact conclusion | one step | status / source |
|---|---|---|---|---|---|
| P3-22 | none | `R > 0`, `E > 0`, `mm = m3 m > 0`, `R E >= (8/3) mm` | `(4/3) mm/R <= E/2` | multiply the given by `4/(3R)` | CHECKED (`energy_step_keeps_the_binary_bound`) |
| P3-23 | none | `K > 0`, `H2 >= 0`, `R > 0`, `R K >= 8 H2` | `H2/R^3 <= K/(8R^2)` | multiply both sides by `1/(8R^2)` | CHECKED (`the_radial_error_terms_are_below_a_quarter_of_the_kepler_term`, first `show`) |
| P3-24 | none | `K > 0`, `amax >= 0`, `R > 0`, `R^2 >= 256 amax^2` | `(256 K amax^2)/(27 R^4) <= K/(8 R^2)` | substitute `R^4 >= 256 amax^2 R^2` and use `256/27 <= 8` | CHECKED (same, second `show`) |
| P3-25 | none | `m > 0`, `p >= x >= 0`, `w >= y >= 0`, `e^2 = 1 - 2 p w/m^2` | `e^2 <= 1 - 2 x y/m^2` | multiply `p >= x`, `w >= y`, then subtract | CHECKED (`the_spin_bound_makes_the_limit_eccentricity_less_than_one`) |
| P3-26 | none | `m > 0`, `x > 0`, `y > 0` | `1 - 2 x y/m^2 < 1` | `2 x y/m^2 > 0` | CHECKABLE (order; the `< 1` half) |
| P3-27 | none | `m1 > 0`, `m2 > 0`, `E > 0`, `eps < 0`, `m = m1+m2`, `eps m1 m2 = -E m`, `a = m/(2(-eps))` | `a = m1 m2/(2E)` | substitute and use `m = m1+m2` | CHECKED (`the_limit_semi_major_axis_is_fixed_by_the_total_energy`) |
| P3-28 | none | `a > 0`, `d > 0`, `m1m2 > 0`, `E > 0`, `a = m1m2/(2E)`, `a(1-e) = d` | `e = 1 - 2 d E/(m1m2)` | solve the linear equation for `e` | CHECKED (`equality_fixes_the_limit_eccentricity`) |
| P3-29 | none | `0 < x < 1` | `x^6 < x^3` | `x^3 > 0` and `x^3 < 1` | CHECKED (`the_note_132_distance_is_below_the_known_element_error`) |
| P3-30 | none | `eps d^2 + m d - s2/2 = 0` | `s2 = 2(eps d^2 + m d)` | add `s2/2` and double | CHECKED (`the_phase_condition_is_one_real_equation_in_the_limit_elements`) |
| P3-31 | none | `m > 0`, `abs(s)^2 <= 2 m r`, `r <= 2 a_max` | `abs(s)^2 <= 4 m a_max` | multiply the two inequalities | CHECKABLE (order; section 3.2) |
| P3-32 | none | `m1 > 0`, `m2 > 0`, `E > 0`, `m = m1+m2`, `M_in = m1m2/m`, `eps <= -E/(2M_in)`, `a = m/(2(-eps))` | `a <= m1m2/E` | `abs(eps) >= E/(2M_in)` gives `a <= m M_in/E` | CHECKABLE (order; section 3.2) |
| P3-33 | none | `W >= 0`, `W^2 = m a_max`, `M_in > 0`, `M_out > 0`, `H = (abs(L) + 2 M_in W)/M_out`, `M_out abs(h) <= abs(L) + M_in abs(s)`, `abs(s) <= 2W`, `abs(L) >= 0` | `abs(h) <= H` | substitute `abs(s) <= 2W` and divide by `M_out > 0` | CHECKABLE (order; section 3.2) |
| P3-34 | none | `a > 0`, `e < 1`, `rho = a(1-e)`, `abs(s_inf)^2 = m a(1-e^2)`, `m > 0` | `rho = abs(s_inf)^2/(m(1+e))` | factor `1-e^2 = (1-e)(1+e)` and substitute | CHECKABLE (algebra; section 3.8) |
| P3-35 | none | `m > 0`, `0 <= e <= 1`, `rho = abs(s_inf)^2/(m(1+e))`, `abs(s_inf)^2 >= sigma^2/4` | `rho >= sigma^2/(8m)` | `1+e <= 2` gives `m(1+e) <= 2m` | CHECKABLE (order; section 3.8) |
| P3-36 | none | `m > 0`, `E > 0`, `M_in > 0`, `e^2 = 1 - 2 abs(eps) abs(s)^2/m^2`, `abs(eps) >= E/(2M_in)`, `abs(s)^2 >= sigma^2/4` | `e^2 <= 1 - E sigma^2/(4 M_in m^2)` | multiply the two lower bounds | CHECKABLE (order; section 3.8) |
| P3-37 | none | `abs(s(t_c)) >= sigma > 0`, `abs(s_inf - s(t_c)) <= sigma/2` | `abs(s_inf) >= sigma/2` | reverse triangle inequality, then order | CHECKABLE (order; section 3.8) |

## 2. Coverage of the child's claim

| child's claim item | eligible rows | dropped |
|---|---|---|
| (a) bootstrap bounds `r`, `eps`, `s`, `h` | P3-22, P3-31, P3-32, P3-33; sample split P3-03 | D06, D07 |
| (b) radial law `R'`, `R'^2`, `theta` | P3-18, P3-21, P3-23, P3-24 | D08, D09, D10 |
| (c) time law | P3-19 | D11 |
| (d) energy rate `R^-3` | P3-08 | D12, D13, D29 |
| (e) `s`, `A` convergence and exact `R^(-3/2)` rate | P3-01, P3-02, P3-05, P3-06, P3-07, P3-11, P3-16, P3-20 | D14, D15, D16, D17 |
| (f) limit binary and periapse floor | P3-02, P3-26, P3-27, P3-34, P3-35, P3-36, P3-37 | D18, D19 |
| (g) outer-direction `R^(-1/2)` rate | P3-09, P3-10, P3-20 | D20, D21 |
| section 4 degenerate cases | P3-07, P3-12, P3-13 | D22 |
| Proposition A | P3-27 | D23 |
| Proposition B | P3-28 | D24 |
| section 6 note-132 route | P3-29, P3-30 | D25, D26, D27 |
| P3's own floor and equality claim | (none beyond the above) | D28 |

Every case of the child's claim appears either as an eligible row or as a named dropped piece.
The eligible rows cover only the finite arithmetic, order and substitution content; they do not
prove any item of the theorem.

## 3. Dropped pieces and why each is ineligible

**D01 — J1 inner tide bound** `abs(U) <= 2 m3 r/(R-r)^3`. Vector calculus: Hessian eigenvalues
of `1/abs(x)`, operator norm `2/abs(x)^3`, mean value form on a segment. External analysis;
hand join, no program checks it.

**D02 — J2 outer quadrupole bound** `abs(Z) <= 3 K nu r^2/(R-r)^4`. Second-derivative norm,
dipole cancellation, Taylor remainder. External analysis.

**D03 — J3 conservation of energy and angular momentum, and "the exact Jacobi split."** Cited
textbook conservation, read not proved. Only the exact sample split P3-03 is eligible.

**D04 — J4/H5: a classical solution on `[t_c, inf)`.** A hypothesis, not shown. It is exactly
the departure obligation the leaf assigns to P1/P2.

**D05 — H2: `R >= S0`, `R -> infinity`, `R' -> 0`.** Unproved read-only join to the departure
(P1/P2).

**D06 — J5 continuity bootstrap.** `T = sup{...}`, strict inequality at `T`, `T = infinity`, and
the bound `m3 m/(R-r) <= abs(E)/2`. External analysis (supremum, continuity/IVT). Only P3-22
survives.

**D07 — (a) `r <= 2 a_max <= R/8`.** The strict inequality at `T` and its propagation to all
times. External analysis. Only P3-22, P3-31, P3-32, P3-33 survive.

**D08 — (b) `R' > 0` and `sqrt(K) R^(-1/2) <= R' <= sqrt(5K/2) R^(-1/2)`.** Monotone `R''`,
integration of `R''`, `R'^2/2 = -int_R^inf R''`. Requires A06 (FTC2) and external analysis.
Only P3-21, P3-23, P3-24 survive.

**D09 — (b) `theta = -2 int_R^inf (h^2/rho^3 + Z.N) d rho`, `abs(theta) <= b R^-2`.** A06
(integration) plus asymptotics. Only the constant arithmetic P3-18 survives.

**D10 — (b) `R' = sqrt(2K/R)(1 + O(1/R))`.** Asymptotic `O`-notation. External analysis.

**D11 — (c) `R = (9K/2)^(1/3) t^(2/3)(1 + O(t^(-2/3)))`.** A06 (integration) plus asymptotics.
Only P3-19 survives.

**D12 — (d) `eps` converges at `R^-3`.** `U = grad_q W~`, the Taylor series `W~ = sum W_n`, the
rewrite `u.U = dW~/dt + O(R^(-9/2))`, and convergence of an improper integral. A06 plus external
analysis. Only the gradient identity P3-08 survives.

**D13 — (d) `abs(W~(t)) <= c_V R^-3`, `c_V = 8 m3 a_max^2`.** Remainder estimate. External
analysis.

**D14 — (e) convergence of `s` and `A`.** Cauchy via `int_t^inf abs(s') dt'`,
`int_t^inf abs(A') dt' <= ... R^(-3/2)`. A06 plus external analysis.

**D15 — J6 averaging lemma** `abs(int_t^inf tilde F) <= C R^-3`. Mean anomaly, periodic
antiderivative `Psi`, integration by parts, zero-mean phase splitting. A06 (integration), A15
(symbolic trigonometric phase), and external analysis. This is the only averaging step.

**D16 — (e) exact spin rate.** `int R^-3 dt = (2/(3 sqrt(2K)))R^(-3/2)(1+O(1/R))`, substitution
of `T_inf N_inf`, cancellation of the oscillation remainder against the mean torque. A06 plus
asymptotics. Only P3-06, P3-20 survive.

**D17 — (e) exact rate of `A`.** `abs(A)^2 - abs(A_inf)^2` expansion with `O`-terms,
`s_hat.[(T_inf N_inf) x N_inf] = (5/2) a_inf^2 e_inf^2 n_x n_y`, and the `R^(-3/2)` order. The
asymptotic order and `O`-calculus are external analysis. Only P3-02, P3-05, P3-06 survive as
algebra.

**D18 — (f) passing the bounds and the `abs(A)^2` identity to the limit.** `eps_inf <=
-abs(E)/(2M_in)`, `abs(s_inf) >= sigma/2`, and `e_inf^2 = 1 - 2 abs(eps_inf) abs(s_inf)^2/m^2`
as a limit. Limit passage is external analysis. Only P3-02, P3-26, P3-35, P3-36, P3-37 survive.

**D19 — (f) `rho_inf = a_inf(1-e_inf)` as a limit object, and `e_inf < 1` from the limit.** The
limit existence is external analysis. Only the algebra P3-34 and the order P3-35 survive.

**D20 — (g) exact `N` rate.** `N(t)-N_inf = -int_t^inf (h x N)/R^2 dt'`, convergence of `h`,
and the coefficient `(2/sqrt(2K)) abs(h_inf)`. A06 plus asymptotics. Only P3-09, P3-10,
P3-20 survive.

**D21 — (g) upper bound `abs(N-N_inf) <= 2 H K^(-1/2) R^(-1/2)`.** Integral bound. A06 plus
external analysis.

**D22 — section 4 degenerate exact-rate claims.** "Faster than `R^(-3/2)` when `N_inf` is an
orbit axis", "faster than `R^(-1/2)` when `h_inf = 0`", "the exact rate is not a function of
H1 to H5 alone". Asymptotic and meta statements, not elementary implications. Only the algebra
P3-07, P3-12, P3-13 survives.

**D23 — Proposition A's limit step `eps_inf = E/M_in`.** Jacobi split, `R' -> 0`, `rho_i ->
infinity`, then a limit. External analysis and a read-only join. Only the algebra P3-27
survives.

**D24 — the equality `rho_inf = d` for any start.** Explicitly not claimed by the leaf
(section 7). It is a hypothesis of Proposition B, not a derived result. Only the conditional
algebra P3-28 survives.

**D25 — section 6 note-132 route (precision and frame gaps).** Cited note 132 (crossing-record
exclusion beyond `R^(-C)`, `C >= 3`), marked not read, plus external analysis of the record and
frame. Only the exact order fact P3-29 survives.

**D26 — section 6 phase gap and `H_phase`.** `H_phase` is an open statement, not a theorem. The
equation P3-30 shows only that the equality is one scalar equation; the phase condition itself
stays open.

**D27 — section 6 "rational versus algebraic".** That `E` lies in a multiquadratic field of
degree at most 8, and that no rational condition is equivalent to the phase condition. Field
theory, a cited/read-only input; the leaf also explicitly declines the stronger negative.

**D28 — P3's own unclosed claim.** "Verify the floor on the whole tail including equality at
the limiting periapse." The tail part is conditional on H2/H5 (the departure, P1/P2); the
equality part is `H_phase` (open). This is the blocker that keeps P3 non-strict; it is not an
elementary step.

**D29 — the Taylor coefficients `W_n`, `n >= 2`.** Octupole and higher terms `O(r^(n+1)/R^(n+2))`
and their remainder bounds. Taylor remainder/external analysis. Only the `n = 1` quadratic form
P3-08 survives.

**D30 — A06, A15, wave-integral composition.** Every definite integral (FTC2) and every
trigonometric phase average in items (b) to (g) is dropped by D08 to D21. Wave-integral
composition does not occur anywhere in P3, so no row invokes it.

**D31 — numerical evidence.** None is used. The program's every sample is exact rational; no
float run enters any row or any dropped item as proof.

## 4. What is claimed

Nothing here closes P3, closes the parent P, or resolves the P3 residual. The 37 rows are
exactly the eligible mechanical obligations: the exact finite identities, the exact constants,
and the scalar order and substitution steps that sit beneath the theorem's items (a) to (g),
Propositions A and B, and the note-132 distance fact. Every analytic input, cited source,
read-only join, open statement and the child's own floor/equality claim is named in section 3
with its reason. `strict_closed` is not claimed. No proof program is written and no existing
file is edited.
