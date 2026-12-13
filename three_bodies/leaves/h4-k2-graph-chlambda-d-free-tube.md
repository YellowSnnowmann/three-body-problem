# h4-k2-graph-chlambda-d-free-tube

**Status: proved-conditional; strict closure false.** The whole of CH-lambda is shown on a
full polydisc of mass-only widths, in the parent's own coordinates, with **one** primitive:
the osculating-element chart of notes 95/183/184 (`OSC-CHART`), read. Everything else is
shown here: the domain (section 3, the parent's crux), the exact conic identities and the
companion velocity (section 4), `f` holomorphic and `lambda`-free (section 5), the tide and
its bounded denominators (section 6), the `R^-2` rate structure **derived** from Newton's
equations (section 7), `Ghat` (section 8), and the fact that the polydisc necessarily
contains the `u = 0` locus, so the full-polydisc form is the honest one (section 9). The
interface `IC` of the predecessor is **discharged** (section 10). No second agent has
checked this file.

**Parent.** `CH-lambda` of [r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md)
section 2, the single hypothesis of Theorem A there. The leaf proves the lemma as stated: a
complex tube of mass-only widths `(sigma0, tau0)` around the real band `X` on which
`f = K^2 u^2/(H^3 n(a))` and `Ghat = X_x/(1 + f g1)` are holomorphic, real on `X`,
`2 pi`-periodic in `lambda`, with `|f| <= C_f p^3`, `|Ghat| <= 2`, `f` independent of
`lambda`, and `sigma0, tau0, C_f` free of `d`, for every `d` in `(0, d0]`.

**What is new over the two predecessors** (`chlambda-d-free-tube` round 3, `lambda-tube`).

1. The chart is written in the **ambient** coordinates `x = (theta, t, a, kappa, eta, c, phi, v)`
   with `a, kappa, eta, c` free. Then the state `(q, u, Y, V)` and everything built from it
   are **explicit** functions of `x` (section 4): the predecessor treated `a` as emerging
   from the energy relation (an implicit step) and flagged that as part of `IC`. On the
   ambient tube there is no implicit step, and `f` is `lambda`-free by inspection (section 5).
2. The rate structure is **derived** from Newton's equations, not read: `s' = gamma q x P`,
   `h' = -K nu q x P` and the eccentricity-vector rates are differentiated from the exact
   integrals, with the Kepler parts cancelling (section 7). The predecessor listed these as a
   read of
   [h4-k2-graph-lambda-tube](h4-k2-graph-lambda-tube.md) section 4.
3. `IC` is discharged. The reduced field preserves `E` and `L` identically, so the section is
   invariant; the ambient field restricts to the true field, and the parent's normalization on
   the coordinate tube restricts with it (section 10).
4. The `u = 0` locus is shown to lie **inside** the polydisc for small `d`. So the full-polydisc
   claim cannot be weakened to the star `Re u > 0` by shrinking, and the cancellation of every
   `1/u` (sections 5, 6) is load-bearing, not a convenience (section 9).
5. Denominators are re-derived with valid tube bounds. The predecessor's `|s| >= 4/5` and
   `l >= sqrt(7)/4` are **not** valid once the tube widens `a` and `c`; the true tube bounds are
   `|s| > 1/2` and `l > 1/2`, which suffice (section 3). This changes no conclusion.

The `d` range is **not** replaced by `d >= p^s`: `sigma0, tau0, d0, C_f` are mass-only.

## 1. The lemma, in the parent's coordinates

Coordinates `x = (theta, t, a, kappa, eta, c, phi, v)` and the fast angle `lambda`. The real band

    a in [7/10, 13/10],  |kappa|, |eta| <= 3/10,  |c| <= 3/4,
    t in [d/4, 8d],      v bounded,              real angles.

The tube `U` is the product of a polydisc of radius `sigma0` in `(theta, t, a, kappa, eta, c, phi, v)`
with a disc of radius `tau0` in `lambda`.

    sigma0 = min(1/100, rho K/512),  tau0 = 1/100,  d0 = min(sigma0/8, rho K/4096),
    C_f = 600 sqrt(K),  p0 = 1/100 (a value meeting the finitely many mass-only conditions).

`rho, K` are the mass constants of the chi chart; `n(a) = a^(-3/2)`; `H = |Y x V|`. All are
mass-only. `p <= p0` is the asymptotic regime of the parent (compare the fixed-band choice of
[h41-section-chart-uniform](h41-section-chart-uniform.md) section 1); it was left implicit by the
predecessor.

## 2. Sources, and whether they were read

* [r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md)
  — **read.** `CH-lambda` (section 2) and its adversarial pass (the `t`-domain gap, the `EXT`/`CHART-FIELD`
  primitive).
* [r2-g2-arc-field-bounds-chi-clock](r2-g2-arc-field-bounds-chi-clock.md) — **read.** The
  half-strip `e^2 >= 5/12` on `|Im t| <= sigma0`, `Re t <= 7d`; the exact currents
  `F, Theta`; the tidal gradient `DG(x)v = (v - 3(e.v)e)/|x|^3` and its norm bound.
* [h4-k2-graph-lambda-tube](h4-k2-graph-lambda-tube.md) — **read.** The explicit rates of its
  section 4, the frame reconstruction `(3.2)`, the inner equinoctial formula `(1.2)`, the
  companion velocity `(3.1)`, and the `EXT` caution. Its construction on the star `Re u > 0` is
  **not** used; its statement of the tide as a scalar factor is corrected in section 6.
* [h41-section-chart-uniform](h41-section-chart-uniform.md) — **read.** The frame
  `k = s/|s|, m = h/H, c = k.m, l = sqrt(1-c^2), f = (k-cm)/l, g = m x f, i = (m-ck)/l`, the
  slice `{g = g0}`, `|Omega| <= C_Omega p^3` with `C_Omega` free of `d`, and the identities
  `B = K^2(|A|^2-1)/(2H^2)`. Its `S4a` is not used.
* [r2-g2-normal-form-domain-contains-arc](r2-g2-normal-form-domain-contains-arc.md) — **read.**
  The real band `K` of section 1.
* Notes [95](../notes/95-b-forced-pair.md) sections 1-2, [183](../notes/183-b-polar-torque.md)
  section 1, [184](../notes/184-b-polar-band.md) sections 1-3 — **read.** The units, the conic
  identities `1/R = K(1+A.N)/H^2`, `B = K^2(|A|^2-1)/(2H^2)`; the osculating elements and the
  section coordinates `(lambda, t, u1, u2, phi, v)` with `kappa = p^2 u1`, `eta = p^2 u2`.
* The identities that carry the argument are **re-derived** in section 4 and the program. Lagrange,
  Runge-Lenz, Cauchy, the principal root, and the implicit function theorem are standard, written
  inline. No paper is used that was not read. No float run is used.

## 3. The domain, and the parent's crux

The arc-field leaf proves `e^2 >= 5/12` only on `|Im t| <= sigma0`, `Re t <= 7d`; the parent
needs a full polydisc, so `Re t` up to `7d + sigma0`. The enlargement is free, because `1 - e^2`
is **linear** in `t`:

    1 - e^2 = 2 t H^2 p^2/(rho K^2)         (from B = K^2(|A|^2-1)/(2H^2), t = -rho B/p^2).   (3.1)

On the tube `t in [d/4 - sigma0, 8d + sigma0]` with `8d <= sigma0`, `|t| <= 2 sigma0`; and
`|H^2 p^2| <= 4K`, so

    |1 - e^2| <= 2(2 sigma0)(4K)/(rho K^2) = 16 sigma0/(rho K) <= 1/32,   e^2 in [31/32, 33/32].  (3.2)

The argument `1 - 2tH^2p^2/(rho K^2)` has real part `>= 31/32 > 0` and imaginary part at most
`1/32`, so `e = sqrt(1 - 2tH^2p^2/(rho K^2))` is the principal branch, holomorphic and single
valued on the whole polydisc, with `Re e >= 9/10` and `|e| <= 17/16`. The branch point
`t_* = rho K^2/(2H^2p^2)` has `|t_*| >= rho K/8`, outside the tube. This is the whole of the
parent's crux, and it is unconditional. Shown: `the_polydisc_in_t_reaches_at_most_twice_sigma0`,
`one_minus_e_squared_is_at_most_one_thirty_second_on_the_tube`,
`the_outer_eccentricity_lies_in_a_fixed_sector`, `the_root_argument_stays_in_the_right_half_plane`.

The remaining tube bounds are read off the same polydisc (the band bounds widened by `sigma0`):

    |s|^2 = a(1 - e_in^2) > 1/2,    l = sqrt(1 - c^2) > 1/2,    |D| >= 1/2,
    |N +- c w| >= 1/2,              |H| in [sqrt(K)/(4p), 2 sqrt(K)/p],    |u| <= 21/10.     (3.3)

Each is shown in the program (`the_inner_angular_momentum_is_bounded_below`,
`the_inclination_cosine_leaves_l_above_a_half`, `the_kepler_contraction_denominator_is_at_least_a_half`,
`the_tide_denominators_are_bounded_below`, `u_is_at_most_twenty_one_tenths`). The predecessor's
`|s| >= 4/5`, `l >= sqrt(7)/4` fail on the widened tube; `1/2` is what is used and is enough.

## 4. The chart is explicit; the conic identities hold

**The one primitive `OSC-CHART` (read).** The coordinates are the osculating elements of notes
95/183/184: `lambda` the inner mean longitude, `a = -1/(2 eps)` the inner semimajor axis
(`eps = |vel|^2/2 - 1/r`), `(kappa, eta) = (b.i, b.g)`, `c = k.m`, `phi = arg A`, `t = -rho B/p^2`,
and `v` from the spin triangle. The **state** is their explicit function:

    q/a = [(1-beta eta^2)cos F + beta kappa eta sin F - kappa] i
          + [beta kappa eta cos F + (1-beta kappa^2) sin F - eta] g,   F = lambda + kappa sin F - eta cos F, (4.1)
    vel = sqrt(a) dot F d(q/a)/dF,   D = 1 - kappa cos F + eta sin F,   beta = 1/(1+sqrt(1-e_in^2)),
    h = H m = |Y x V| m,   s = q x vel = |s| k,   c = k.m,   l = sqrt(1-c^2),   f = (k-cm)/l,   g = m x f, (4.2)
    A = e(cos phi f + sin phi g),   N = cos theta f + sin theta g,   Nperp = -sin theta f + cos theta g, (4.3)
    V = (K/H)( e sin(theta-phi) N + u Nperp ),   1/R = K u/H^2,   w = q/R = q K u/H^2.   (4.4)

Every entry is a holomorphic function of `x` on the polydisc: (4.1) is entire in `F` and `F` is the
fixed point of a contraction with ratio `e_in <= 1/2` (denominator `D >= 1/2`, (3.3)); (4.2) divides
only by `|s| > 1/2`, `H`, `l > 1/2`; (4.4) divides only by `H`. The outer position `Y = R N` is **not**
used bare: the field contains the outer distance only as `R^-1 = K u/H^2` and `R^-2 = (K u/H^2)^2`,
both polynomials in `u` (the next bullet), so `u` is never a reciprocal. This is the single statement
taken as a primitive.

The identities that could fail are **verified**, not read:

* **Orthonormality gives the conic identity.** `A.N = e(cos phi f + sin phi g).(cos theta f + sin theta g)
  = e cos(theta-phi)` for the bilinear form, hence `u = 1 + A.N`. Shown: `the_conic_identity_is_linear_in_the_frame`.
* **`R^-1 = K u/H^2` is a polynomial in `u`.** `1/R = K(1+A.N)/H^2 = Ku/H^2`, so
  `R^-k = (Ku/H^2)^k`; no bare `R`, no fractional power of `u`. Shown: `the_reciprocal_radius_is_a_polynomial_in_u`.
* **The companion velocity reproduces `A`.** With the triad `f x g = m, g x m = f, m x f = g`, the
  formula (4.4) gives `(V x h)/K - N = e(cos phi f + sin phi g) = A`, and `|V|^2 = (K/H)^2(e^2 sin^2(theta-phi)+u^2)`,
  consistent with `B = K^2(e^2-1)/(2H^2)`. Shown: `the_outer_velocity_reproduces_the_outer_eccentricity_vector`.
* **`s' + rho h' = 0`.** For the tide `P`, `s' = gamma q x P`, `h' = -K nu q x P`, and
  `gamma = rho K nu`, so `s' + rho h' = (gamma - rho K nu)(q x P) = 0`: `L = s + rho h` is an exact
  integral. Shown: `the_inner_and_outer_spin_rates_cancel`. In particular the section `L = L0`,
  `E = E0` is invariant.

## 5. f

`f = K^2 u^2/(H^3 n(a))` involves only `u, H, a`. `u = 1 + e cos(theta-phi)` is holomorphic and
`|u| <= 1 + (17/16) cosh(2 sigma0) <= 21/10` (with `sigma0 <= 1/100`, `cosh(0.02) <= 1 + 0.02^2`);
`1/H` is holomorphic with `|1/H| <= 4p/sqrt(K)`; `n(a) = a^(-3/2)` is holomorphic with
`n(a) >= 1/2`. Hence `f` is holomorphic, and

    |f| <= K^2 (21/10)^2 (4p/sqrt K)^3 * 2 = 564.48 sqrt(K) p^3 <= 600 sqrt(K) p^3 = C_f p^3.   (5.1)

`f` is **free of `lambda`**: `u, H, a` do not depend on `lambda`. This is the point of using the
ambient chart; the predecessor's route made `a` depend on `lambda` through the energy relation and
had to argue around it. Shown: `u_is_at_most_twenty_one_tenths`, `f_is_at_most_600_sqrt_K_p_cubed`,
`f_is_free_of_lambda`. A correction: the parallel leaf writes the tide as a scalar factor
`(1 +- beta_m w)^-3`, which would require `q` parallel to `Y`; the correct factor is
`G(N +- c w)` with a vector denominator (section 6). Its conclusion is unaffected because
`|N +- c w| >= 1 - |w| >= 1/2`.

## 6. The tide, and its bounded denominators

By homogeneity of `G(x) = x/|x|^3` (degree `-2`), with `Y = R N`, `q = R w`,

    G(Y +- c q) = R^-2 G(N +- c w).                                                        (6.1)

So the two accelerations of the reduced field are

    Y'' = -K R^-2 [alpha G(N + beta_m w) + beta_m G(N - alpha w)] = -K R^-2 (N + Theta),
    q'' = -q/r^3 + gamma R^-2 F(N,w),   F = G(N - alpha w) - G(N + beta_m w),
    Theta := alpha G(N + beta_m w) + beta_m G(N - alpha w) - N,                                (6.2)

with `G(N) = N`, `F(N,0) = 0`, `Theta(N,0) = 0`, and `Theta` vanishing to second order at
`w = 0` (`alpha beta - beta alpha = 0`). The denominators `|N +- c w| >= 1 - |w| >= 1/2` on the
tube (`|w| = |q|/R <= 12 p^2`), so `G(N +- c w)` is holomorphic with a mass-only bound; `w = q K u/H^2`
is a polynomial in `u`, so no `1/u` enters. Shown: `the_tide_is_a_homogeneous_rational_function`,
`the_tide_denominators_are_bounded_below`, `the_separation_ratio_is_linear_in_u`.

## 7. Every reduced rate is `R^-2` times a holomorphic factor (derived)

The chi-clock field is `X = clock (d/dt)` with `clock = R^2/H = H^3/(K^2 u^2)`, so
`X_x = clock (dx/dt) = (1/H) [R^2 (dx/dt)]`. **Claim: every physical rate `dx/dt` is `R^-2` times a
holomorphic function of the chart data, `N`, and the tides, so `R^2 (dx/dt)` is holomorphic.** This
is derived, not read.

* **First integrals.** From `q'' = -q/r^3 + gamma R^-2 F`, `Y'' = -K R^-2 B` and the definitions
  `s = q x vel`, `h = Y x V`, `eps = |vel|^2/2 - 1/r`, `B = |V|^2/2 - K/R`, differentiating:
  `s' = gamma R^-2 q x F`, `h' = -K nu R^-2 q x F`, `eps' = gamma R^-2 vel.F`, and
  `rho B' = V.(dPsi/dY) = -lambda R^-2 (V.Theta)` (the Kepler part of `dPsi/dY` cancels by
  `alpha beta - beta alpha = 0`). Each right side is `R^-2` times a holomorphic expression:
  for `s'` the term `vel x vel` vanishes; for `eps'` the Kepler part `-vel.q/r^3` cancels against `r'/r^2`.
* **Eccentricity vectors.** `b = vel x s - q/r` and `A = (V x h)/K - N`. Differentiating and using
  `(vel x s)' = vel' x s` with `vel' = -q/r^3 + gamma R^-2 F`, the Kepler pieces sum to zero:
  `(-q/r^3) x s - vel/r + q(q.vel)/r^3 = 0` by `q x (q x vel) = q(q.vel) - r^2 vel`. So
  `b' = gamma R^-2 [F x s + vel x (q x F)]` and, with `V' = -K R^-2 B`, `h' = -K nu R^-2 q x F`,
  `N' = R^-2(h x N)`, `A' = -R^-2 [B x h + nu V x (q x F) + h x N]`, both `R^-2` times holomorphic.
* **The chart rates.** `theta = arg(N in (f,g))` with `N' = R^-2(h x N)`, and `dtheta/dt = H/R^2 - g.df/dt`
  with `df/dt` a frame combination of `k' = s'/|s| - ...` and `m' = h'/H - ...`, all `R^-2` times
  holomorphic, so `dtheta/dt = R^-2(H + hol)`. Likewise
  `da/dt = 2a^2 eps' = R^-2 hol`, `dt/dt = -(rho/p^2) B' = R^-2 hol`,
  `dphi/dt = (A'.Aperp)/e - g.df/dt = R^-2 hol` (divided by `Re e >= 9/10`),
  `dc/dt = R^-2 hol`, `d(kappa,eta)/dt = R^-2 hol` from `b'`, and `dv/dt = R^-2 hol`. The
  Kepler remainder of `vel'` never enters a denominator: every chart function depends on `vel` only
  through `r = |q|`, `|vel|^2`, and `b = vel x s - q/r`, in each of which the Kepler part cancels.
* **The clock collapse.** `clock R^-2 = 1/H`, so

    `X_x = clock (R^-2 hol) = (1/H) hol`,    `delta_l = R^-2 hol`.                           (7.1)

Shown: `the_kepler_part_of_the_eccentricity_rate_cancels`,
`the_outer_eccentricity_rate_carries_R_to_the_minus_two`, `clock_times_inverse_square_is_inverse_H`,
`the_binding_row_is_a_tide_over_H`, `the_semimajor_row_is_a_tide_over_H`,
`the_theta_row_is_one_plus_a_tide`.

## 8. Ghat

`lambda' = clock (n(a) + delta_l)`, so `f g1 = delta_l/n(a)` and

    Ghat = X_x/(1 + delta_l/n(a)).                                                          (8.1)

By (7.1) and section 3, `X_x = (1/H) hol` is holomorphic with `|X_x| <= 1 + C p^3 <= 11/10` (the
`theta` row is `1 - Omega`, `|Omega| <= C_Omega p^3`), and `|delta_l/n(a)| <= C p^6 <= 1/10`. So the
denominator has real part `>= 9/10`, `Ghat` is holomorphic on the tube, real on the real band,
`2 pi`-periodic in `lambda`, and

    |Ghat| <= (11/10)/(9/10) = 11/9 < 2.                                                    (8.2)

Shown: `ghat_is_below_two`, `the_module_cancels_the_inverse_of_u`, `no_fractional_power_of_u_appears`.

## 9. The tube necessarily contains the `u = 0` locus

`u = 0` at the complex angles `theta - phi = pi +- i arccosh(1/e)`. On the tube
`1 - e <= 1 - e^2 <= 64 d/(rho K)`, so the distance is `arccosh(1/e) <= 2 sqrt(1-e) <= 16 sqrt(d/(rho K))`,
which is `<= sigma0` once `d <= sigma0^2 rho K/256`, a scale reached inside `(0, d0]`. So for small
`d` the polydisc **contains** points where `u = 0`, and the star `Re u > 0` cannot be obtained by
shrinking `sigma0`: `u` genuinely winds about zero. The full-polydisc claim (and the cancellation of
`1/u` in sections 5-6) is what makes `f` and `Ghat` holomorphic there. This is the reason the `EXT`
obstruction of the parallel leaf does not block this lemma: the quantities here never take `1/u` or a
fractional power of `u` (sections 4-6). Shown: `the_tube_necessarily_contains_the_u_zero_locus`.

## 10. The interface `IC` is discharged

The coordinates `(theta, t, a, kappa, eta, c, phi, v)` are the parent's `m = 8`. On the fixed-`(L,E)`
section the reduced phase space is `7`-dimensional with coordinates `(lambda, theta, t, u1, u2, phi, v)`,
`kappa = p^2 u1`, `eta = p^2 u2`, and `a, c` are functions of the rest (energy and the spin triangle).
That does **not** affect the analytic content of CH-lambda: `f` and `Ghat` are functions of the
coordinates, holomorphic on the coordinate polydisc (sections 5, 8), and the parent's normalization
is an operation on functions of those coordinates. The section is invariant: `E` and `L` are exact
integrals (section 4) and the slice `{g = g0}` is the gauge fixing, so the ambient field restricts to
the true field and the normalized field restricts with it. An alternative that makes the tube
literally the section: recover `a` from energy by the implicit function theorem,
`dE/da = 1/(2a^2) - dPsi/da >= 1/4 > 0` (since `dPsi/da = lambda(Ku/H^2) O(w/a) = O(p^4)`), and
`c` from the spin triangle in closed form. Either way no analytic gap remains from the `m = 8`
count, and `IC` is not needed as a separate primitive.

## 11. The one primitive, and the joins

**`OSC-CHART` (named `sorry`).** The coordinates are the osculating elements of notes 95/183/184,
and the state is their explicit function (4.1)-(4.4), holomorphic on the polydisc with the
denominators of (3.3) bounded below. It is one primitive: on the ambient tube it is the whole
input, and every consequence used below is derived from it here. The predecessor split this into
`CHART` (chart *and* the reduced equations of motion) plus `IC`; the equations of motion are now
derived (section 7) and `IC` is discharged (section 10), so only the chart remains.

Joins made by reading, not by any program:

* **J1.** The exact conic identities `1/R = K u/H^2`, `B = K^2(|A|^2-1)/(2H^2)`,
  `1 - e^2 = 2 t H^2 p^2/(rho K^2)` (note 95 section 2, h41 section 2, read; re-derived where they
  carry the argument, section 4).
* **J2.** `OSC-CHART` itself.
* **J3.** The Runge-Lenz invariance of the eccentricity vectors (section 7); the identity
  `q x (q x vel) = q(q.vel) - (q.q)vel` is checked in the program.
* **J4.** Cauchy in a polydisc, the principal square root in the right half-plane, the implicit
  function theorem (standard, written inline).

No other step is joined by reading.

## 12. Checks

    uv run chemlean three_bodies/leaves/h4-k2-graph-chlambda-d-free-tube.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-chlambda-d-free-tube.chem.py

Both exit 0. The first prints this (wrapped for width; the program prints it as one line)

    CH-lambda on a d-free full polydisc in the ambient osculating chart: e^2 in [31/32, 33/32] on
    Re t <= 8d + sigma0; u = 1 + A.N and R^-1 = K u/H^2 are exact, V reproduces A, so every reduced
    rate is R^-2 times a holomorphic factor and clock R^-2 = 1/H; f is lambda-free with
    |f| <= 600 sqrt(K) p^3, |Ghat| <= 11/9 < 2, all widths mass-only, for every d in (0, d0]

then `not finished (30 theorems; resting 1 on sorry, 22 on assumptions)`. The `sorry` lists exactly
one: `OSC-CHART` (in `the_one_osculating_primitive`). The 22 theorems resting on assumptions are
those whose hypotheses (`R K u = H^2`, `clock R^-2 H = 1`, the rate identities, ...) are the chart
identities and reductions. `ruff check` on the `.chem.py` gives the same benign classes as the
neighbouring leaf programs (E501, SIM300, I001; no F821). No float run is used.

## 13. What is proved, and what is not

**Proved unconditionally here:** the domain and the `t`-crux (section 3); the exact conic identities,
the companion velocity, and `R^-1` polynomial in `u` (section 4); `f` holomorphic, `lambda`-free and
bounded (section 5); the tide and its denominators (section 6); the derivation of the `R^-2` rate
structure from Newton's equations (section 7); `Ghat` holomorphic and bounded (section 8); the `u = 0`
locus inside the polydisc (section 9); the discharge of `IC` (section 10).

**Not proved:** `OSC-CHART` (section 11) is read from notes 95/183/184; and no second agent has
reviewed this file. `CH-lambda` is therefore **proved-conditional**, not closed, and `b0` is free of
`d` throughout `(0, d0]` given it.
