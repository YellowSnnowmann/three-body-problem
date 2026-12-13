# h4-k3-twist-physical-shift-sharpness: the physical-chart shift, its exact twist factor and its range

Lemma `h4-k3-twist-physical-shift-sharpness`, serving the k3 twist core and the H4/H6
interface. Kind: computation. Program:
[h4-k3-twist-physical-shift-sharpness.chem.py](h4-k3-twist-physical-shift-sharpness.chem.py).

**Status: proved-conditional.** The exact shift identity, the two quadrupole means (re-derived
here, not quoted), the coefficient of `Theta`, its positivity, the exact twist factor
`(1+x)^(3/2)` for both `omega` and `T`, the two-sided comparability `x ~ p^4/d`, the attained
leading coefficient, the band nesting, the disjointness below the floor, the monotonicity for
every `d` and the `O(p^4)` change of fixed-`z` twist are all shown, by hand and in the program.
The result rests on four named reads: **U-A** (the weighted normal form and its `xi^3`
divisibility), **CHG**, **N185-3** and **N185-4**. It does not settle the open obligation (1) of
the k3 core — "prove no negative power of `xi` in any correction" — and it says exactly why:
that obligation *is* U-A, and the whole sharp split turns on it. Strict closure under the
repository rule is **not** met: four `sorry` remain and no second agent has checked the hand
proofs. No float run is used as proof.

## 0. What this leaf adds

The round-2 disagreement was `O(p^4 + p^2 d)` against `O(p^4/d)` for the differentiated twist
error. Both are right; they are the two charts. This leaf:

1. re-derives the circular and the eccentric quadrupole means from the elementary circle moments
   (section 2), rather than quoting them;
2. fixes the coefficient `Theta = gamma a^2 (2 - 3 c^2) W^3/(4 q0^3) + O(p^3)` with `C^8` bounds
   free of `d`, and proves `Theta >= theta_m > 0` at **both** periapsis sections `theta = 0` and
   `theta = pi` (section 3);
3. proves the **exact** factor `(1+x)^(3/2)` for `omega` and for the return time `T`, and the
   two-sided comparability `x ~ p^4/d` with the constants (section 4);
4. proves the attained leading coefficient `(3/2) nu p^4 W0^3/(1-e^2)` against the
   physical-chart model `Omega_0(t_B)` (section 4);
5. proves the band nesting `4 p^4 Theta_max <= d`, the disjointness below `d < p^4 theta_m/12`,
   the monotonicity of the chart for **every** `d`, and the separate `O(p^4)` change of the
   fixed-`z` twist under conjugation (section 5);
6. isolates the pivot (section 6) and shows the reduction is tight: a `1/W` (`xi^-1`) pole in a
   correction would change the split to `O(p^4/d^2)`. That is the open obligation (1) of k3.

## 1. Sources, and whether they were read

* [Note 95](../notes/95-b-forced-pair.md) section 1: the definitions of `Psi`, `B`, `lambda`,
  `alpha, beta, delta, nu, gamma, K, rho`, the frame vectors `s, h, q, Y, V`. **Read** in this
  pass. `nu = alpha beta`, `lambda = gamma/nu`, `rho = lambda/K`.
* [Note 183](../notes/183-b-polar-torque.md) sections 1 and 2. **Read** in this pass. `rho = gamma/(K nu)`,
  `K = 1+gamma`, `p = rho sqrt(K)/|L|`, `k = s/|s|`, `m = h/H`, `c = k.m`,
  `N = x f + y g`, `x = cos theta`, `y = sin theta`, `c = sigma p + O(p^2)`, `|b| = O(p^2)`,
  `p^2 Q = 1 + O(p^2)`, section `theta = 0`, and `d(X,Y1)/d theta = nu p^4 (F,G) + O(p^5)`.
* [Note 185](../notes/185-b-shrinking-band.md) sections 1 to 4, equations (1) to (5). **Read** in
  this pass, not re-derived. `D(t) = [-1/(2 I^2) - E]/p^2`, `t = (I - I_inf)/p^2`,
  `q0 = p^2 H^2/K`, `xi = W/q0`, `W = 1 + e cos psi`, the normal form (1)
  `E = -1/(2 I^2) + rho B + U + F`, `U = -<Psi> + O(p^12 xi^3)`, `F = O(exp(-b0/p^3) xi^3)`,
  the change bounds of section 2, the energy relation (3) and the root (4), and the twist (5).
* [r3-k3-twist-chart-split](r3-k3-twist-chart-split.md): **read**. The centred/physical
  dichotomy, the exact factor `c = I^-3 (t/D)^(3/2)`, the squeeze and the cross-check with
  scaled-secular E1. This leaf re-proves its algebraic core and sharpens the range statements.
* [r3-k3-twist-band-recentering](r3-k3-twist-band-recentering.md): **read**. S-SPLIT
  `t_B - t = p^4 Theta + p^7 Theta1`, POS, the translation `tau(z)`, the monotonicity and the
  conjugation. Sections 5 below follow its steps 3 and 4.
* [r3-k3-twist-shift-order-p4](r3-k3-twist-shift-order-p4.md): **read**. The exact `p^4` shift
  coefficient `(rho K nu/2) p^4 W0^3` and its sign. Its J-chart gap is superseded here only
  given CHG.
* [r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md) and
  [r3-k3-twist-frame-term](r3-k3-twist-frame-term.md): **read (heads and the factorisation)**.
  The centred return time `p^3 T = 2 pi K (rho/(2D))^(3/2)(1+r)`, the `I^-3` cancellation, and
  the frame/apsidal cancellation in `Delta phi`. Nothing new rests on them beyond the two
  charts already stated.
* Standard analysis used by hand and **not looked up**: the Legendre expansion of `1/|Y + s q|`
  in `r/R` (convergent since `r/R = O(p^2)`), the mean value theorem, Faa di Bruno, Leibniz,
  the Neumann series, and the implicit function theorem.
* No paper is used. No float run is made.

## 2. The quadrupole expansion and the two means (re-derived)

### 2.1 The Legendre expansion of Psi

With `q = r e_q`, `n = N.q`, `P_n` the Legendre polynomials and `iR = 1/R`,

    1/|Y + s q| = iR - s n iR^2 + s^2 r^2 P2 iR^3 + s^3 r^3 P3 iR^4 + ...

Summing `alpha/|Y + beta q| + beta/|Y - alpha q|` with `alpha + beta = 1`: the monopole
`alpha + beta = 1` cancels the `-1/R`; the dipole is `alpha beta + beta(-alpha) = 0`; the
quadrupole coefficient is `alpha beta^2 + beta alpha^2 = alpha beta = nu`; the octupole one is
`alpha beta^3 + beta(-alpha)^3 = nu (beta - alpha)`. Hence, with `lambda nu = gamma`,

    Psi = gamma r^2 P2(N.e_q)/R^3 + gamma (beta - alpha) r^3 P3/R^4 + O(r^4/R^5).       (2.1)

The algebra (monopole and dipole zero, quadrupole `nu`, octupole `nu(beta - alpha)`) is the
theorem `the_dipole_cancels_and_the_quadrupole_coefficient_is_nu`.

### 2.2 The circular mean, from the elementary circle moments

For a circular inner orbit `q = a (cos L e1 + sin L e2)` with `(e1, e2, k)` orthonormal and `N`
unit, write `n_i = e_i.N`. Then

    q.N = a (cos L n_1 + sin L n_2),
    <(q.N)^2> = a^2 (<cos^2> n_1^2 + 2 <sin cos> n_1 n_2 + <sin^2> n_2^2)
              = (a^2/2)(n_1^2 + n_2^2) = (a^2/2)(1 - n_3^2),                       (2.2)

using `<cos^2> = <sin^2> = 1/2`, `<sin cos> = 0` and `n_1^2 + n_2^2 + n_3^2 = 1`. This is the
theorem `the_circular_quadrupole_mean_from_the_circle_moments`. With `P2(u) = (3u^2 - 1)/2`,

    <r^2 P2(N.e_q)> = (3/2)<(q.N)^2> - a^2/2 = (a^2/4)(1 - 3 (k.N)^2),               (2.3)

the theorem `the_circular_mean_of_the_quadrupole_legendre`. **No mean is quoted from memory**;
(2.2) is the three elementary moments and orthonormality.

### 2.3 The eccentric correction is `O(p^4)`, by evenness in `b`

The true inner orbit is a Kepler ellipse with eccentricity vector `b`, `|b| = O(p^2)` (note
183). The correction to the mean (2.3) is even in `b`: a half turn of the inner plane sends
`q -> -q` and `b -> -b` while `q q` is fixed, so the linear term in `b` cancels and the
correction is `O(|b|^2) = O(p^4)`. Scalar content: a correction `C(b) = c_1 b + c_2 b^2` with
`C` even has `c_1 = 0`, so `C = c_2 b^2` (the theorem
`the_eccentric_correction_is_even_in_b_hence_order_p4`). The octupole `r^3 P3` is odd in `q`,
so its circular mean vanishes and its mean is `O(|b| p^8)`.

### 2.4 At the section

At the section `x = cos theta = +-1` (`theta = 0` at alignment, `theta = pi` at opposition),
`k.N = ell x` with `ell^2 = 1 - c^2` (note 183 section 2). With `x^2 = 1`,

    U_lead = -<Psi>_quad = gamma a^2 (3 (k.N)^2 - 1)/4 iR^3 = gamma a^2 (2 - 3 c^2)/4 iR^3,

the theorem `at_the_section_minus_the_mean_quadrupole_is_gamma_a2_two_minus_three_c2_over_four`.

## 3. The exact shift identity, the coefficient of Theta, its positivity

### 3.1 The exact identity

By definition `p^2 D = -1/(2 I^2) - E` (note 185 section 1) and `E = -1/(2 I^2) + rho B + U + F`
(note 185 (1)), while `p^2 D_B = -rho B_phys` with `D_B` the physical binding. Subtracting,

    p^2 (D_B - D) = U + F + rho (B - B_phys).                                          (3.1)

This is the theorem `the_chart_shift_is_exactly_the_mean_quadrupole_plus_the_outer_change`,
which is eq (2) of note 185 with the error written out. It is **exact**, not an expansion.

### 3.2 Theta at leading order, and its `C^8` bounds

By CHG, `B_phys - B = p^2 (zeta.dz + |dz|^2/2 - K dx)` with `dz = O(p^7 xi^4)`,
`dx = O(p^7 xi^5)`, so `rho (B - B_phys) = O(p^9 xi^4)`; after division by `p^6` this is
`O(p^3)`. `F/p^6` is exponentially small. By U-A, `U = xi^3 u` with `u` `C^8`-bounded on a fixed
domain, and `xi = W/q0`; by (2.3), (2.4) and section 2.3,

    U/p^6 = gamma a^2 (2 - 3 c^2) W^3/(4 q0^3) (1 + O(p^4)).

Writing `D_B = D(t) + p^4 Theta(t, z; p)` (the definition of `Theta`),

    Theta = gamma a^2 (2 - 3 c^2) W^3/(4 q0^3) + O(p^3),                               (3.2)

with `Theta` `C^8` in `(t, z)` on a fixed domain, norms free of `d`. Indeed `W`, `q0` and
`u = gamma a^2 (2 - 3 c^2)/4 (1 + O(p^4))` are smooth in the section data `(t, z)`, with
`t`-derivatives bounded through `t = 0` (N185-3, N185-4); `Theta = W^3 u/q0^3 + O(p^3)` and the
`O(p^3)` part has bounded derivatives by CHG. A `j`-derivative is `d` times a `t`-derivative, so
it gains a factor `d`. This is U-A + CHG + the elementary smoothness; the leading coefficient is
the theorem `theta_leading_term_is_gamma_a2_two_minus_three_c2_w_cubed_over_four_q0_cubed`.

### 3.3 Positivity at both periapsis sections

Near periapsis `cos psi >= 0`, so `W = 1 + e cos psi >= 1` for `0 <= e <= 1`; and `c = O(p)`,
so `c^2 <= 1/3` for small `p`. Then `2 - 3c^2 >= 1 > 0`, and

    Theta >= gamma a^2/(4 q0^3) =: theta_m > 0,                                        (3.3)

at **both** sections `theta = 0` and `theta = pi` (the same `W >= 1` holds at each, by the
half-turn symmetry of the section; note 185 section 3). This is the theorem
`theta_is_bounded_below_near_periapsis`. `Theta` is not identically zero; at `phi = 0` it is
about `4 gamma` (there `W ~ 2`, `2 - 3c^2 ~ 2`).

## 4. The exact twist factor, the comparability, the attained coefficient

### 4.1 The exact factor `(1+x)^(3/2)`

Put `x = p^4 Theta/D`. Since `D_B = D + p^4 Theta`, `D_B/D = 1 + x` exactly, so

    P(D) = P(D_B) (D_B/D)^(3/2) = P(D_B) (1 + x)^(3/2),   P(D) = K I^-3 (rho/(2D))^(3/2),

the theorem `the_exact_twist_factor_equals_one_plus_x_to_the_three_halves`. The twist `omega`
satisfies `p^3 omega = P(D(t)) (1 + r)` with `||r||_{C^8} <= C p^4` (note 185 (5), N185-3,
N185-4), so

    p^3 omega = P(D_B) (1 + x)^(3/2) (1 + r),                                          (4.1)

and, since `T = 2 pi I^3 omega` up to the `O(p^6 xi^3)` longitude-rate error
(r3-k3-twist-C8-centred-return-time; the `I^-3` cancels),

    p^3 T = 2 pi Omega_0(D_B) (1 + x)^(3/2) (1 + r_T),   Omega_0(D) = K (rho/(2D))^(3/2),  (4.2)

with `||r_T||_{C^8} <= C p^4`. The factor `(1+x)^(3/2)` is **exact**, for both `omega` and `T`.
For `x >= 0` it is squeezed by

    1 + (3/2) x <= (1 + x)^(3/2) <= 1 + (3/2) x + (3/8) x^2,                           (4.3)

the theorem `the_ratio_of_the_twists_is_squeezed_by_three_halves_x`.

### 4.2 Two-sided comparability `x ~ p^4/d`

On the band `D = d j g(j)` with `j in [1,6]` and `g` bounded above and below by constants
`g_+ >= g >= g_ > 0` (here `1 - e0^2 = 2 q0 D/(rho K)`, note 185 (3)), and `Theta` bounded by
`theta_m <= Theta <= Theta_max` (section 3.3), so

    theta_m/g_+ * p^4/d <= x <= Theta_max/g_ * p^4/d,                                  (4.4)

the theorem `the_physical_shift_x_is_comparable_to_p4_over_d`. Thus `x` is comparable to `p^4/d`
from above **and** below, with constants free of `p` and `d`. In particular `x -> 0` for fixed
`d` as `p -> 0`, and `x` is large when `d << p^4`.

### 4.3 The attained leading coefficient

Since `1 - e0^2 = 2 q0 D/(rho K)` and `gamma = rho K nu`, (3.2) gives

    x = nu a^2 (2 - 3 c^2) p^4 W^3/(2 q0^2 (1 - e0^2)) = nu p^4 W0^3/(1 - e0^2) (1 + O(p^2)),

the theorem `x_equals_nu_a2_two_minus_three_c2_p4_w_cubed_over_two_q0_squared_one_minus_e0_squared`.
The leading relative term of (4.1) is therefore

    (3/2) x = (3/2) nu p^4 W0^3/(1 - e^2) (1 + O(p^2)).                                (4.5)

It is **attained**: against `P(D_B)` the relative error of `p^3 omega` is `(1+x)^(3/2)(1+r)-1`,
whose leading term is `(3/2) x >= (3/2)(theta_m/g_+) p^4/d`, which dominates `|r| <= C p^4` once
`d <= c_0` for a fixed `c_0`. Against the **model** `Omega_0(t_B)` the same term is a genuine
relative error of size `(3/2) nu p^4 W0^3/(1-e^2)`. Cross-check with scaled-secular E1: at
`a = 1, c = 0, q0 = 1`, `(3/2) x` is `(3/2) nu p^4 W0^3 u^-2`, and times `J_2 = 2 pi u^-3` this
is `3 pi nu p^4 W0^3 u^-5`, term A of E1 (the theorem
`the_attained_coefficient_is_the_derivative_of_the_secular_period`).

### 4.4 The dichotomy, settled

The two round-2 readings are the two charts, and both are exact:

| chart | error of `p^3 omega` against its main term | `p^4/d` attained? |
|---|---|---|
| centred `t`, against `P(D(t))` | `O(p^4)`, constants free of `p` and `d` (N185-3, N185-4) | no |
| centred `t`, against `Omega_0(t)` | value `O(p^4 + p^2(d + eta))`; j-differentiated `O(p^4 + p^2 d)` | no |
| physical `t_B = D_B` | `(1+x)^(3/2) - 1 + O(p^4)`, `x ~ p^4/d`, valid for `d >= C p^4` | yes, `(3/2) nu p^4 W0^3/(1-e^2)` |

The `p^2(d + eta)` is the exact prefactor `c(t) = I^-3 (t/D)^(3/2) = I_inf^(3/2)(1 + p^2 t/(2
I_inf))^(-3/2)`: its value is `1 + O(p^2(d + eta))` and its `j`-derivative is `O(p^2 d)`, which is
the differentiated `p^2 d`. The `p^4/d` of the physical chart is the relative size of the
**absolute** shift `p^4 Theta` (`Theta` of order one) on a variable of size `d`; the centred chart
absorbs the shift into `t`. Both match `r3-k3-twist-chart-split` (a) to (d).

## 5. Band geometry: nesting, disjointness, monotonicity, conjugation

### 5.1 Nesting when `4 p^4 Theta_max <= d`

`D' in [1/2, 2]` on the band (H-DPRIME), and `D' (t_B' - t) = D_B - D = p^4 Theta >= 0` for the
`t_B'` with `D(t_B') = D_B`. So `0 <= t_B' - t <= 2 p^4 Theta <= 2 p^4 Theta_max` (the theorem
`the_chart_shift_in_t_is_comparable_to_the_shift_in_d`). If `4 p^4 Theta_max <= d`, then
`t_B' - t <= d/2` and

    d <= t_B' <= 6d  ==>  d/2 <= t <= 6d,     d <= t <= 6d  ==>  d <= t_B' <= 13d/2,

the theorem `the_two_bands_nest_when_the_shift_is_at_most_half_d`. Each band lies in the other's
`[d/2, 13d/2]` window, so invariant sets transfer. The condition `4 p^4 Theta_max <= d` is the
contract's `4 C_B p^4 <= d`; I do not identify its `C_B` (I did not check it).

### 5.2 Disjointness below the floor `d < p^4 theta_m/12`

By S-SPLIT (band-recentering; note 185 (1)-(2), note 183 (1)), `t_B - t = p^4 Theta + p^7 Theta1`
with `|Theta1| <= M`. If `t_B <= 6d` and `6d + M p^7 < p^4 theta_m`, then

    t = t_B - p^4 Theta - p^7 Theta1 <= 6d - p^4 theta_m + M p^7 < 0,

the theorem `below_the_floor_the_physical_band_has_negative_centred_t`. For `d < p^4 theta_m/12`
and `M p^3 <= theta_m/2` the hypothesis holds (the theorem
`the_floor_condition_holds_for_d_below_a_fixed_multiple_of_p4`). So below the floor the physical
band is a band of **negative** centred `t`, disjoint from the H6 range `t > 0`; a statement about
`t_B` in that range is not a statement about H6. This is exactly band-recentering (ii'), reproved.

### 5.3 Monotonicity for every `d`

`d s_B/d s = 1 + p^4 Theta_t(ds, z) + p^7 Theta1_t`. With `|Theta_t|, |Theta1_t| <= M` and
`4 M p^4 <= 1`, the slope lies in `[1/2, 3/2]` **whatever `d` is** (the theorem
`the_slope_perturbation_has_no_one_over_d`). There is no `1/d`: a `t`-derivative of `Theta` is
`O(M)`, not `O(M/d)`, because `Theta` is `C^8` in `t` with `d`-free norms (section 3.2). The
first pass that read `Theta` as `C^1` in `s` with `d`-free norm lost a `1/d` and wrongly
concluded non-monotonicity below `d ~ p^4`. Under the correct `(t, z)` reading the chart is
monotone for every `d`.

### 5.4 The separate `O(p^4)` change of the fixed-`z` twist

Conjugation by `Phi = (lambda, t, z) -> (lambda, t_B, z)` fixes `lambda` and `z`. At fixed
`(lambda, z)` the new slope is `g_s = 1/(1 + x')` with `|x'| <= 2 M p^4`; so `|g_s - 1| <= 4 M p^4`
(the theorem `the_inverse_slope_is_within_four_m_q_of_one`). Hence the twist at fixed `(lambda, z)`
changes by a **relative `O(p^4)` with no `1/d`**, and the sign is kept. The `p^4/d` is not a
distortion of the fixed-`z` twist; it is the change of **band position** (a translation
`tau(z) = p^4 Theta(0,z)/d` in `s`) and the mismatch of the model read at the wrong point
(`Omega_0(t_B)` instead of `Omega_0(t)`). This is band-recentering (i') and the "what loses
`p^4/d`" remark.

## 6. The pivot: no operation manufactures a negative power of `xi`

### 6.1 The operations of the shift

Starting from the exact identity (3.1) and the weighted normal form (U-A), the shift is built by
four operations on the frozen band:

1. **Definition of `D`**: divide by `rho K p^2`. `p` powers only; the `xi` power is unchanged.
2. **Inner mean of the quadrupole**: (2.3) with the correction (2.3)-(2.4). By U-A this keeps the
   factor `xi^3`, with a `C^8`-bounded quotient.
3. **Division by `D = d g`**: gives `xi^3/d`; the only denominator is `d`, not `xi`.
4. **The power `(1+x)^(3/2)`**: a function of `x = p^4 Theta/D` alone, no `xi`.

A few scalar consequences are the theorems
`the_weighted_operations_do_not_lower_the_xi_power` (the `xi^3` factor extracts cleanly, `s/xi^3 = u`)
and the negative control `a_negative_xi_power_would_flip_the_split` (section 6.2).

### 6.2 The reduction is tight

The pivot is exactly **U-A**: the assertion that `U = xi^3 u` with `u` `C^8`-bounded, i.e. that no
averaging, clock division, frame change or root extraction manufactures a `xi^-1` (`= q0/W = O(1/d)`)
factor. If a correction carried `xi^-1`, then `U/p^6 = xi^-1 u/p^6` would be of size `1/W ~ 1/d`, so
`Theta = Theta_lead + O(1/d)` and, by (4.4), the physical shift `x = p^4 Theta/D` would be
`O(p^4/d^2)`, not `O(p^4/d)` (the negative control). The centred split would then also change. So
the sharp split **rests on** the absence of a negative `xi` power, and is not proved without it.

### 6.3 Why the naive "weighted algebra" does not close it

The strategy proposed promoting `xi^3` divisibility to an invariant Banach-algebra property. A
direct form of this fails: `d/d psi (W^k g) = W^k g' + k W^{k-1} (-e sin psi) g` loses one power of
`W`, and `W` can be as small as `c d`, so a bare `psi`-derivative costs `1/W`. The correct
invariant is **at fixed `psi`**, on `(j, z)`-derivatives: there `d_j W_f = (d_j e_f) cos psi` with
`d_j e_f = O(d)` and `W_f >= c d`, so `d_j W_f = O(W_f)` and `d_j(1/W_f) = O(1/W_f)` — the `d`
cancels (this is h4-k2-graph-centered-twist section 4.3, and h63 steps 3a to 3c). The `psi`
derivatives are handled by the **exact** Kepler integrand `1/W_f^2`, whose integral
`2 pi (1-e_f^2)^(-3/2)` carries the `d^(-3/2)` and no error. What is left is precisely the
pointwise regularity of the slow field at fixed `psi` through `W = 0`, which is N185-3, N185-4 and
U-A. No claim here removes that dependence.

## 7. Joins made only by reading

| Join | Statement | Source, and status |
|---|---|---|
| **U-A** | `U = xi^3 u + O(p^12 xi^3)`, `u` `C^8`-bounded on a fixed domain; no operation sends `xi^3` to a negative power of `xi` | note 185 (1) / note 52 (read through the r3-k3 leaves). **The pivot.** |
| **CHG** | `N, zeta, xi` changes `O(p^7 xi^4), O(p^7 xi^4), O(p^7 xi^5)`, with derivatives | note 185 section 2. Read, not rederived. |
| **N185-3** | slow field in the `psi` clock `C^8`-bounded through `W = 0`; `q0, phi, d psi/d chi` parts `p^4` | note 185 section 3. Read. |
| **N185-4** | `W = W0 (1 + p^4 W0^2 k)`, `k` `C^8`-bounded | note 185 (4). Read. |
| **H-LEG** | the Legendre expansion (2.1) | standard, by hand; the coefficients in chemlean |
| **H-MEAN** | the eccentric correction is even in `b`, hence `O(p^4)` | by hand (section 2.3) |
| **H-FDB** | `||(1+x)^(3/2) - 1||_{C^8} <= C(M) p^4/d` when `||x||_{C^8} <= C p^4/d <= M` | by hand (Faa di Bruno) |
| **H-DPRIME** | `D'(t) = 1 + O(p^2)` on the band, so `D' in [1/2, 2]` | by hand, from the explicit `D(t)` |

The four named sorries in the program are U-A, CHG, N185-3 and N185-4. The joins H-LEG, H-MEAN,
H-FDB, H-DPRIME are hand steps of standard analysis, shown in the text above.

## 8. What is shown, and what is not

**Shown (hand, with the scalar algebra in the program).** The exact shift identity (3.1); the
Legendre expansion (2.1); the two quadrupole means (2.2)-(2.3) re-derived; the eccentric
correction `O(p^4)` (2.3); the coefficient (3.2) and positivity (3.3) of `Theta`; the exact
factor `(1+x)^(3/2)` for `omega` (4.1) and `T` (4.2) and the squeeze (4.3); the two-sided
comparability (4.4); the attained coefficient (4.5) and its cross-check with E1; the dichotomy
table of 4.4; the band nesting (5.1); the disjointness below the floor (5.2); the monotonicity
for every `d` (5.3); the `O(p^4)` fixed-`z` conjugation (5.4).

**Not shown.** (i) U-A, CHG, N185-3 and N185-4 (the four reads). (ii) The obligation (1) of the
k3 core — the absence of a negative `xi` power — which *is* U-A; section 6.3 shows the naive
weighted-algebra route does not supply it and locates the correct fixed-`psi` invariant. (iii) The
`C^8` constants are asserted free of `d` through U-A; the r3-k3 leaves read them that way, and
h4-k2-graph-exact-twist-ratio section 5 notes that a `d`-dependent constant in U-A would give the
same power of `1/d` and break the sharp split at `d = exp(-a/p^3)`.

## 9. Strict closure

**No.** Four named `sorry` (U-A, CHG, N185-3, N185-4) and eight read-only joins remain, and no
second agent has checked the hand proofs of sections 2 to 5. The lemma reduces the physical-chart
sharpness to the pointwise regularity of the weighted normal form, and it proves everything else.
It does not close the k3 pivot; it shows the pivot is exactly the `xi^3` divisibility of U-A, and
that without it the split would be `O(p^4/d^2)`.

## 10. Checks run

```
uv run chemlean three_bodies/leaves/h4-k3-twist-physical-shift-sharpness.chem.py
uv run chemlean --sorries three_bodies/leaves/h4-k3-twist-physical-shift-sharpness.chem.py
```

Result: `not finished (22 theorems; resting 1 on sorry, 21 on assumptions)`. No theorem fails.
`--sorries` lists exactly `U-A`, `CHG`, `N185-3`, `N185-4`. `ruff format` was run on the program;
`ruff check` still reports line-length warnings in the `sorry` strings, as the other leaf programs
do. The test suite and `general_theorem.chem.py` were not run, as the task said (full-repo checks
belong to the final judge). No float run; the two exact rational samples are labelled as arithmetic.
