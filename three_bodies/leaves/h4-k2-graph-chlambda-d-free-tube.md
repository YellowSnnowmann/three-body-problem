# h4-k2-graph-chlambda-d-free-tube

**Status: proved-conditional; strict closure false.** CH-lambda of the parent is shown on a full
polydisc of mass-only widths, in the parent's own coordinates. Over the two predecessors this file
takes three steps that they left open or read:

1. **The equations of motion are derived from Newton's law** (section 3), not read. The
   predecessors carried `q'' = -q/r^3 + gamma R^-2 F`, `Y'' = -K R^-2 (N + Theta)` as part of their
   primitive. Here they are the four-line consequence of Newton's law in relative coordinates.
2. **The osculating state reconstruction is derived** (section 4): the eccentric-longitude
   contraction, the equinoctial position, the companion velocity, and the frame reconstruction are
   all written out and their needed identities checked. The predecessor `h4-k2-graph-lambda-tube`
   read these; the parent `r3-k2-graph-nf-chart-bounds-uniform-in-d` treated the chart as the whole
   of `CH-lambda`.
3. **The parent's named crux is resolved unconditionally** (section 5): the arc-field leaf proves
   `e^2 >= 5/12` only on the half-strip `Re t <= 7d`, while Cauchy needs `Re t <= 7d + sigma0`.
   `1 - e^2` is **linear** in `t`, so the wider polydisc is free.

The rate *formulas* of section 7 agree with `h4-k2-graph-lambda-tube` section 4, but they are
re-derived here from the equations of motion of section 3; what is genuinely new in section 7 is
the `R^-2` bookkeeping (review issue 2). The conic identities are likewise derived from the
definitions (section 4), not read from note 95. This second repair round also (i) states the
`p <= p0` regime explicitly in the lemma, (ii) names the two on-disk defects of the sibling
program and confirms nothing rests on them, and (iii) corrects the branch-point distance to
`31 rho K/256` (the old `rho K/4` was false).

**The one remaining primitive, `OSC-CHART`,** is now only the standard identification: the
explicit state built in sections 4-6 is the reduced three-body flow in the coordinates of notes
95/183/184, i.e. that `(lambda, theta, t, a, kappa, eta, c, phi, v)` really is a chart of the
reduced section and the ambient field of section 3 restricts to the physical field. The reduced
equations of motion, the conic identities, every denominator bound, the rate structure and the
bounds on `f` and `Ghat` are proved outside it (sections 3-8). It is standard (Jacobi reduction +
osculating elements) but is read from the notes, not re-derived from scratch here. No second agent
has checked this file. Nothing here replaces the `d`-range: `sigma0, tau0, C_f, d0` are mass-only,
and `p <= p0` is stated explicitly.

**Parent.** `CH-lambda` of [r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md)
section 2, the single hypothesis of Theorem A there. The lemma is proved as stated: a complex tube
`U` of mass-only widths `(sigma0, tau0)` around the real band `X` on which
`f = K^2 u^2/(H^3 n(a))` and `Ghat = X_x/(1 + f g1)` are holomorphic, real on `X`, `2 pi`-periodic
in `lambda`, with `|f| <= C_f p^3`, `|Ghat| <= 2`, `f` independent of `lambda`, and `sigma0, tau0,
C_f` free of `d`, for every `d` in `(0, d0]` and every `p` in `(0, p0]`.

## 1. The lemma, in the parent's coordinates

Coordinates `x = (theta, t, a, kappa, eta, c, phi, v)` and the fast angle `lambda`. The real band

    a in [7/10, 13/10],  |kappa|, |eta| <= 3/10,  |c| <= 3/4,
    t in [d/4, 8d],      v bounded,               real angles.

The tube `U` is the product of a polydisc of radius `sigma0` in `(theta, t, a, kappa, eta, c, phi, v)`
with a disc of radius `tau0` in `lambda`.

    sigma0 = min(1/100, rho K/512),  tau0 = 1/100,  d0 = min(sigma0/8, rho K/4096),
    C_f = 600 sqrt(K),  p0 = 1/100 (a value meeting the finitely many mass-only conditions).

`rho, K` are the mass constants of the chi chart; `n(a) = a^(-3/2)`; `H = |Y x V|`. All are
mass-only. The lemma is stated for `d` in `(0, d0]` **and** `p` in `(0, p0]`. The `p`-range is the
parent's asymptotic regime; it was implicit before and is stated here explicitly (review issue 4),
because `|f| <= C_f p^3` uses `|H| >= sqrt(K)/(4p)` and `|Ghat| <= 2` uses `|Omega| <= C_Omega p^3
<= 1/10`, both of which hold only for `p <= p0(masses)`. `p0` is mass-only and does not depend on
`d`. The band is the one of [h41-section-chart-uniform](h41-section-chart-uniform.md)
(`d <= t <= 6d`), enlarged to `[d/4, 8d]` so that the polydisc of radius `sigma0` stays inside
`|t| <= 2 sigma0`; the actual band is a subset, so the bound on the larger tube covers it.

## 2. Sources, and whether they were read

* [r3-k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md) — **read.**
  `CH-lambda` (section 2) and its adversarial pass (the `t`-domain gap; `CMP-lambda-row`,
  `ORBIT-IN-X`, `NF-ham`).
* [r2-g2-arc-field-bounds-chi-clock](r2-g2-arc-field-bounds-chi-clock.md) — **read.** The
  half-strip `e^2 >= 5/12` on `|Im t| <= sigma0`, `Re t <= 7d`; the exact currents `F, Theta`; the
  tidal gradient `DG(x)v = (v - 3(e.v)e)/|x|^3`.
* [h4-k2-graph-lambda-tube](h4-k2-graph-lambda-tube.md) — **read.** Its star-shaped tube, the frame
  reconstruction `(3.2)`, the equinoctial formula, the companion velocity, and its `EXT`/`IC`
  cautions. Its star restriction is **not** used; the `EXT` obstruction does not arise here
  (section 9). **Its program is broken on disk:** `the_two_separations_are_rational_squares` is
  false (line 107) and the apse reduction raises a `TypeError` (line 193). None of its program
  theorems is used here; its chart formulas `(3.1)` and `(3.2)` are re-derived in sections 3-4 and
  re-checked by this leaf's program, so nothing rests on the broken file.
* [h41-section-chart-uniform](h41-section-chart-uniform.md) — **read.** The frame
  `k = s/|s|, m = h/H, c = k.m, l = sqrt(1-c^2), f = (k-cm)/l, g = m x f, i = (m-ck)/l`, the slice
  `{g = g0}`, `C = (|L|^2-1)/(2 rho H) - rho H/2`, `H = (S-C)/rho`, and the conic identities
  `B = K^2(|A|^2-1)/(2H^2)`. Its `S4a` clause was refuted elsewhere and is **not used** here.
* Notes [95](../notes/95-b-forced-pair.md) sections 1-2 (lines 1-120) — **read**: units, the
  definitions of `q, Y, s, h, b, A, B, Psi, E, L`, and the identities `1/R = K(1+A.N)/|h|^2`,
  `B = K^2(|A|^2-1)/(2|h|^2)`. Note 95 is read for the **definitions and units only**; those two
  identities are re-derived algebraically from the definitions in section 4, not read. Note
  [184](../notes/184-b-polar-band.md) section 1 — **read**: the band `d <= t <= 6d`, `t = (I-1)/p^2`,
  and the offset `-rho B_phys/p^2 = t - (E+1/2)/p^2 + O_d(p^2)`.
  Notes [183](../notes/183-b-polar-torque.md) and the rest of 184 — **quoted only**; nothing below
  rests on them.
* Newton's law, the Jacobi/relative-coordinate reduction, Kepler's laws (the conic identities, the
  area law, the mean-motion relation), Cauchy estimates in a polydisc, the contraction principle,
  and the principal square root in the right half-plane — **standard, written inline, not looked up.**
  No external paper is used that was not read. No float run is used.

## 3. Newton's law gives the reduced flow (derived, not read)

The discrepancies below are all the standard Jacobi reduction, written out so nothing is read.

Units: floor one, `G(m1+m2) = 1`; so `Gm1 = alpha`, `Gm2 = beta = 1-alpha`, `Gm3 = gamma`,
`K = 1+gamma`, `nu = alpha beta`, `lambda = gamma/nu`, `rho = lambda/K`. Let
`q = r2 - r1`, `Y = r3 - (alpha r1 + beta r2)`; then `r3 - r2 = Y - alpha q`, `r3 - r1 = Y + beta q`.

Newton's law `ri'' = sum_j Gm_j (r_j - r_i)/|r_j-r_i|^3`. Subtracting the two inner equations, the
third-body pull appears as a difference of two unit-cube forces, and `Gm1 + Gm2 = 1`:

    q''   = -q/r^3 + gamma [G(Y - alpha q) - G(Y + beta q)]   = -q/r^3 + gamma P,
    Y''   = -K [alpha G(Y + beta q) + beta G(Y - alpha q)]     = -K (N/R^2 + T),

with `G(x) = x/|x|^3`, `r = |q|`, `R = |Y|`, `N = Y/R`. The `Y''` line is
`r3'' - (alpha r1'' + beta r2'')`; the `q/r^3` pieces of `alpha r1'' + beta r2''` cancel
(`alpha beta - beta alpha = 0`), leaving the factor `(1+gamma) = K`. With `s = q x u`, `h = Y x V`,
and `L = s + rho h`, the pair `s' = gamma q x P`, `h' = -K nu q x P` gives
`rho h' = -rho K nu q x P = -gamma q x P = -s'`, so `L` is conserved. This is
[h41](h41-section-chart-uniform.md) section 3 re-derived; the program checks `rho K nu = gamma` and
`s' + rho h' = 0`.

**The two Kepler problems.** Away from the tide (`gamma = 0` in `q''`, and freezing `Y`), the inner
pair is a unit Kepler problem with potential `-1/r`, and the third body is a unit Kepler problem
with potential `-K/R`. Its osculating elements are defined from the instantaneous state by the
standard conic identities (section 4). These are the only dynamics used below; the tide is treated
exactly, as `R^-2` times a function of `(N, w)`, `w = q/R`.

## 4. The osculating chart, and the state reconstruction (derived)

**Frame.** `h = H m`, `k = s/|s|`, `c = k.m`, `l = sqrt(1-c^2)`, `f = (k-cm)/l`, `g = m x f`,
`i = (m-ck)/l`. The frame reconstruction from `(L, |s|, H, c, g0)`: with `nL = L/|L|` and `g0` a
fixed unit vector with `g0 . nL = 0`, the identity `L = |s| k + rho H m` and `k.m = c` give
`m = mu nL + (|s| l/|L|) j`, `k = (|L| nL - rho H m)/|s|`, `j = nL x g0` (this is
[lambda-tube](h4-k2-graph-lambda-tube.md) (3.2), re-derived from the identity
`|L|^2 = |s|^2 + rho^2 H^2 + 2 rho |s| H c`; the program checks the identity). Every denominator
is bounded below on the tube by section 6.

**Inner pair.** Given `(a, kappa, eta, lambda)`, let `b = kappa i + eta g`, `e_in^2 = kappa^2+eta^2`.
The eccentric longitude solves `F = lambda + kappa sin F - eta cos F` (sign convention of
[h41](h41-section-chart-uniform.md) section 2). `dlambda/dF = 1 - (kappa cos F + eta sin F)
= D >= 1 - e_in >= 1/2`, so `F` is the unique fixed point of a contraction of ratio `e_in <= 1/2`
(section 6), hence holomorphic in `(lambda, kappa, eta)` and `2 pi`-periodic in `lambda`. The
position is the equinoctial formula

    q/a = [(1 - beta eta^2) cos F + beta kappa eta sin F - kappa] i
        + [ beta kappa eta cos F + (1 - beta kappa^2) sin F - eta] g,  beta = 1/(1+sqrt(1-e_in^2)),

and `u = sqrt(a) (dot F) d(q/a)/dF`, `dot F = n(a)/D`. That this is the standard eccentric-anomaly
parametrization `q/a = (cos E - e_in) P + sqrt(1-e_in^2) sin E Q` (with `F = E + varpi`,
`kappa = e_in cos varpi`, `eta = e_in sin varpi`) is an algebraic identity: expanding `cos F`,
`sin F` in `(E, varpi)` and using `beta(1+sqrt(1-e_in^2)) = 1` gives it term by term. **No division
by `e_in` occurs**: `beta` and the coefficients are polynomial in `(kappa, eta)` once `sqrt(1-e_in^2)`
is used, and `e_in <= 1/2 < 1` keeps that root in a fixed half-neighbourhood of `1`. The program
checks the focus-distance identity `(c-e)^2 + (1-e^2) s^2 = (1 - e c)^2` (`c = cos E`, `s = sin E`,
`c^2+s^2 = 1`), i.e. `|q| = a(1 - e_in cos E)`, and `|s|^2 = a(1-e_in^2)`.

**Outer pair.** With `e = |A|`, `A = e(cos phi f + sin phi g)`, `N = cos theta f + sin theta g`,
`Nperp = -sin theta f + cos theta g`, the osculating companion velocity is

    V = (K/H)(e sin(theta - phi) N + u Nperp),   u = 1 + A.N,   1/R = K u/H^2,   w = q/R = q K u/H^2.

The program checks `(V x h)/K - N = A` (frame basis `f=(1,0,0)`, `g=(0,1,0)`, `m=(0,0,1)`,
`theta=0`), so `V` reproduces `A`. The conic identities `A.N = e cos(theta-phi)`,
`1/R = K(1+A.N)/H^2` and `B = K^2(|A|^2-1)/(2H^2)` are **derived algebraically from the
definitions**, not read from note 95:

* `h = Y x V` with `N = Y/R` gives `(V x h).Y = (Y x V).h = |h|^2 = H^2` (the first equality is the
  invariance of the scalar triple product under cyclic permutation; the second is the definition of
  `h`). Hence
  `A.N = (V x h).Y/(R K) - 1 = H^2/(R K) - 1`, so `u = 1 + A.N = H^2/(R K)`, i.e.
  `1/R = K u/H^2` (`the_reciprocal_radius_identity_follows_from_the_definitions`).
* `V` is perpendicular to `h = Y x V`, so with `h = (0,0,H)` its `H`-component vanishes:
  `|V x h|^2 = |V|^2 H^2`, while `(V x h).N = H^2/R`. Thus
  `|A|^2 - 1 = |V|^2 H^2/K^2 - 2 H^2/(R K)` and
  `K^2(|A|^2-1)/(2H^2) = |V|^2/2 - K/R = B`
  (`the_binding_identity_follows_from_the_definitions`).
* With `e = |A|` and `B = -t p^2/rho`, the last identity gives
  `1 - e^2 = -2 H^2 B/K^2 = 2 t H^2 p^2/(rho K^2)`
  (`one_minus_e_squared_is_linear_in_t`). This is the parent's crux as a linear identity.  (4.1)

Note 95 is read only for the definitions, units and notation; the three identities are proved here
(the program's theorems named above), so J4 below is no longer a read.

Everything in sections 5-9 is a holomorphic function of `x` built from `F` (a contraction fixed
point), the equinoctial polynomials, `A, N, Nperp, V`, and the frame of `(3.2)`; the divisors used
are exactly `|s|, l, D, H, |N +- c w|`, bounded below in section 6.

**The one primitive, `OSC-CHART` (named sorry).** That the objects above are the **physical**
reduced three-body flow in the coordinates of notes 95/183/184 (that `x` is a chart of the reduced
section, and the ambient field of section 3 restricts to the physical field on the slice `{g = g0}`).
The formulas and their consistency are derived here; the identification with the notes' section is
read. This is the whole input.

## 5. The domain: the parent's crux, resolved unconditionally

The arc-field leaf proves `e^2 >= 5/12` only on `|Im t| <= sigma0`, `Re t <= 7d`. The parent needs
a full polydisc, so `Re t` up to `7d + sigma0`. The enlargement is **free**, because `1 - e^2` is
**linear** in `t` by (4.1). On the tube `t in [d/4 - sigma0, 8d + sigma0]` with `8d <= sigma0`,
`|t| <= 2 sigma0`; and `|H^2 p^2| <= 4K`, so

    |1 - e^2| <= 2 (2 sigma0)(4K)/(rho K^2) = 16 sigma0/(rho K) <= 1/32,   e^2 in [31/32, 33/32].

The argument `1 - 2 t H^2 p^2/(rho K^2)` has modulus within `1/32` of `1`, hence real part
`>= 31/32 > 0`, so `e = sqrt(1 - 2 t H^2 p^2/(rho K^2))` is the **principal** branch, holomorphic
and single-valued on the whole polydisc, with `Re e >= 9/10`, `|e| <= 17/16`. The branch point
`t_* = rho K^2/(2 H^2 p^2)` has `|t_*| >= rho K/8`, while `|t| <= 2 sigma0 <= rho K/256`, so it is
at distance at least `rho K/8 - rho K/256 = 31 rho K/256 > 0` (`31/256 < 1/4`, so the old claim
`>= rho K/4` was false and is not used;
`the_branch_point_distance_is_thirty_one_over_two_fifty_six`). This is the whole of the parent's
crux, and it is unconditional. Program: `the_polydisc_in_t_reaches_at_most_twice_sigma0`,
`one_minus_e_squared_is_at_most_one_thirty_second_on_the_tube`,
`the_outer_eccentricity_lies_in_a_fixed_sector`, `the_root_argument_stays_in_the_right_half_plane`.

The remaining tube bounds are read off the same polydisc (band bounds widened by `sigma0`):

    |s|^2 = a(1 - e_in^2) > 1/2,   l = sqrt(1-c^2) > 1/2,   |D| >= 1/2,   |N +- c w| >= 1/2,
    |H| in [sqrt(K)/(4p), 2 sqrt(K)/p],   |u| <= 21/10.

Each is a program theorem (section 6). The predecessor's `|s| >= 4/5`, `l >= sqrt(7)/4` fail on the
widened tube; `1/2` is what is used and is enough.

## 6. Bounded denominators, and the two small quantities

`|kappa|, |eta| <= 3/10 + sigma0 <= 31/100`, so `e_in <= 1/2`, `D >= 1/2`
(`the_inner_eccentricity_is_at_most_zero_point_five`,
`the_kepler_contraction_denominator_is_at_least_a_half`). `|c| <= 3/4+sigma0 <= 4/5`, so
`l >= 3/5 > 1/2` (`the_inclination_cosine_leaves_l_above_a_half`). `|s|^2 = a(1-e_in^2)` with
`a >= 7/10 - sigma0 >= 2/3`, so `|s| >= 1/sqrt 2 > 1/2`
(`the_inner_angular_momentum_is_bounded_below`). `|q| = a(1 - e_in cos E) <= (13/10+sigma0)(1+1/2)
< 2`, so `|w| = |q|K|u|/H^2 <= 2 K (21/10)(16p^2/K) = 67.2 p^2 <= 1/2` for `p <= p0`, and hence
`|N +- c w| >= 1 - |w| >= 1/2` (`the_tide_denominators_are_bounded_below`). `|u| <= 1 + (17/16)
cosh(2 sigma0) <= 21/10` (`u_is_at_most_twenty_one_tenths`).

## 7. Every reduced rate is `R^-2` times a holomorphic factor (derived)

The chi-clock field is `X = clock (d/dt)` with `clock = R^2/H = H^3/(K^2 u^2)`, so
`X_x = clock (dx/dt) = (1/H)[R^2 (dx/dt)]`. **Claim:** every physical rate `dx/dt` is `R^-2` times a
holomorphic function of the chart data, `N`, and the tides, so `R^2 (dx/dt)` is holomorphic and
`X_x = (1/H) hol`. Each rate below is obtained here by differentiating the defining state formulas
and first integrals with the equations of motion of section 3. The resulting expressions agree with
`h4-k2-graph-lambda-tube` section 4, (4.1)-(4.4), but none is taken from there. What this section
establishes is the `R^-2` bookkeeping: the degree `-2` homogeneity of the tide plus the cancellation
of the Kepler parts. (Review issue 2: earlier drafts said the rates were "derived, not read" while
restating the predecessor's formulas; the formulas are now re-derived from section 3, and the
novelty claimed is only the bookkeeping.)

* **First integrals.** Differentiating `s = q x u`, `h = Y x V`, `eps = |u|^2/2 - 1/r`,
  `B = |V|^2/2 - K/R` and using section 3: `s' = gamma R^-2 q x F`, `h' = -K nu R^-2 q x F`,
  `eps' = gamma R^-2 u.F`, and `rho B' = V.(dPsi/dY) = -lambda R^-2 (V.Theta)` (the Kepler part of
  `dPsi/dY` cancels by `alpha beta - beta alpha = 0`). Each right side is `R^-2` times a holomorphic
  expression: in `s'` the term `u x u` vanishes, and the Kepler part of `eps'` cancels against `r'/r^2`.
* **Eccentricity vectors.** `b = u x s - q/r` and `A = (V x h)/K - N`. Differentiating and using
  `u' = -q/r^3 + gamma R^-2 F`, the Kepler pieces sum to zero by
  `q x (q x u) = q(q.u) - r^2 u` (BAC-CAB, checked in the program). So `b' = gamma R^-2 F_b` and,
  with `V' = -K R^-2 (N+Theta)', h' = -K nu R^-2 q x F, N' = R^-2 (h x N)`,
  `A' = -R^-2 [ (N+Theta) x h + nu V x (q x F) + h x N ]`, both `R^-2` times holomorphic
  (`the_kepler_part_of_the_eccentricity_rate_cancels`,
  `the_outer_eccentricity_rate_carries_R_to_the_minus_two`).
* **Chart rates.** `theta = arg(N in (f,g))` with `N' = R^-2 (h x N)` gives
  `dtheta/dt = H/R^2 - g.df/dt`, and `df/dt` is a frame combination of `k' = s'/|s| - ...` and
  `m' = h'/H - ...`, all `R^-2` times holomorphic; hence `X_theta = 1 - clock (g.df/dt)`, and the
  tide part is `q` (bounded, the **inner** separation) times a bounded frame factor times `F/H`.
  Likewise `da/dt = 2a^2 eps' = R^-2 hol`, `dt/dt = -(rho/p^2) B' = R^-2 hol`,
  `dphi/dt = (A'.Aperp)/e - g.df/dt = R^-2 hol` (divided by `Re e >= 9/10`), `dc/dt = R^-2 hol`,
  `d(kappa,eta)/dt = R^-2 hol` from `b'`, and `dv/dt = R^-2 hol`. No Kepler remainder enters a
  denominator: every chart function depends on `u` only through `r = |q|`, `|u|^2`, and
  `b = u x s - q/r`, where the Kepler part cancels.
* **The clock collapse.** `clock R^-2 = 1/H`, so

      X_x = clock (R^-2 hol) = (1/H) hol,     delta_l = R^-2 hol,     f g1 = delta_l/n(a).      (7.1)

Program: `the_kepler_part_of_the_eccentricity_rate_cancels`,
`the_inner_and_outer_spin_rates_cancel`, `clock_times_inverse_square_is_inverse_H`,
`the_binding_row_is_a_tide_over_H`, `the_semimajor_row_is_a_tide_over_H`,
`the_theta_row_is_one_plus_a_tide`.

## 8. The two functions, and their bounds

`f = K^2 u^2/(H^3 n(a))` involves only `u, H, a`, none of which depends on `lambda`, so **`f` is
`lambda`-free**; it is holomorphic by sections 4-6, and with `|u| <= 21/10`, `|1/H| <= 4p/sqrt K`,
`n(a) >= 1/2`,

    |f| <= K^2 (21/10)^2 (4p/sqrt K)^3 * 2 = 564.48 sqrt(K) p^3 <= 600 sqrt(K) p^3 = C_f p^3.  (8.1)

Program: `f_is_at_most_600_sqrt_K_p_cubed`, `f_is_free_of_lambda`.
`lambda' = clock (n(a) + delta_l)`, so `Ghat = X_x/(1 + f g1) = X_x/(1 + delta_l/n(a))`. By (7.1)
and section 6, `|X_x| <= 1 + C p^3 <= 11/10` (the `theta` row is `1 - Omega`, `|Omega| <= C p^3`),
and `|delta_l/n(a)| <= C p^6 <= 1/10`. So the denominator has real part `>= 9/10`, `Ghat` is
holomorphic on the tube, and

    |Ghat| <= (11/10)/(9/10) = 11/9 < 2.                                                     (8.2)

Program: `ghat_is_below_two`, `the_module_cancels_the_inverse_of_u`, `no_fractional_power_of_u_appears`,
`the_separation_ratio_is_linear_in_u`, `the_tide_is_a_homogeneous_rational_function`. Reality on `X`
and `2 pi`-periodicity in `lambda` follow from the formulas (section 9).

## 9. The tube necessarily contains the `u = 0` locus

`u = 0` at the complex angles `theta - phi = pi +- i arccosh(1/e)`. On the tube
`1 - e <= 1 - e^2 <= 64 d/(rho K)` (using `t <= 8d`, `H^2 p^2 <= 4K`), so the distance is
`arccosh(1/e) <= 2 sqrt(1-e) <= 16 sqrt(d/(rho K)) <= sigma0` once `d <= d* := sigma0^2 rho K/256`.
Both `d*` and `d0` are positive, so every `d <= min(d0, d*)` lies in the lemma's `d`-range and puts
the `u = 0` locus inside the polydisc (if `d* >= d0`, every `d` in `(0, d0]` does). So for small `d`
the polydisc **contains** points where `u = 0`, and the star `Re u > 0` cannot be obtained by
shrinking `sigma0`: `u` genuinely winds about zero. (The earlier parenthetical "`sigma0^2 rho K/256
< d0`" is not needed and is false when `rho K` is large; the existence of a suitable `d` is all that
is used.)
`f` and `Ghat` are holomorphic there because neither takes `1/u` or a fractional power of `u`
(sections 4, 7, 8). This is why the `EXT` obstruction of [lambda-tube](h4-k2-graph-lambda-tube.md)
does **not** block this lemma: the objects here are polynomials in `u` (the module `f`), and every
`R^-2`-times-tide rate has `R^-2 = (Ku/H^2)^2`, a quadratic in `u`; the only `1/u^2` sits in
`clock = R^2/H = H^3/(K^2 u^2)`, which multiplies the `lambda` row that is divided out — the exact
identity `1/f = n(a) R^2/H` is that cancellation. Program:
`the_tube_necessarily_contains_the_u_zero_locus`.

## 10. Reality, periodicity, and the section inside the tube

Reality and `2 pi`-periodicity are properties of the explicit formulas: for real `x` every entry of
section 4 is real, so `X_x`, `f`, `g1`, `Ghat` are real on `X`; and `q`, `V` depend on `lambda`
only through `cos F, sin F` with `F(lambda + 2 pi) = F(lambda) + 2 pi`, so all are `2 pi`-periodic.

The parent's reduced section fixes `E` and `L` and uses `(lambda, t, u1, u2, phi, v)`. On the fixed-`(E,L)`
section the ambient coordinates `a, c` become functions of the rest: `a` from the energy by the
implicit function theorem, `dE/da = 1/(2a^2) - dPsi/da >= 1/4 > 0` (since
`dPsi/da = gamma P . dq/da = O(p^6)`), and `c` from the spin triangle `|L|^2 = |s|^2 + rho^2 H^2 +
2 rho |s| H c` in closed form. Both `a = 1 + O(p^2) in [7/10, 13/10]` and `c = O(p) in [-3/4, 3/4]`
lie inside the ambient polydisc uniformly in `d`. So the section lies in the tube, and the ambient
field restricts to the physical field on the invariant slice `{g = g0}` (`E` and `L` are exact
integrals, section 3). The `IC` count of [lambda-tube](h4-k2-graph-lambda-tube.md) therefore adds no
separate assumption: the `m = 8` formal coordinates are harmless because `f` and `Ghat` are
functions of the coordinates, holomorphic on the coordinate polydisc, and normalization is an
operation on such functions. The identification of the section's coordinates `(u1, u2, phi, v)` with
the ambient `(theta, t, a, kappa, eta, c, phi, v)` is part of `OSC-CHART`, not a separate sorry.

## 11. The one primitive, and the joins

**`OSC-CHART` (named `sorry`).** After the repair round it carries **only the identification**: the
explicit state of sections 4-6 is the physical reduced three-body flow in the coordinates of notes
95/183/184, i.e. that `x` is a chart of the reduced section and the ambient field of section 3
restricts to the physical field on `{g = g0}`. The reduced equations of motion (section 3), the
conic identities (section 4), every denominator bound (section 6), the rate structure (section 7)
and the bounds on `f` and `Ghat` (section 8) are **outside** the sorry and proved here. Read from the
three notes; not re-derived from scratch. This is the whole input.

Joins proved in prose (not read), listed for the checker:

* **J1.** The Jacobi reduction and Newton's law give section 3's `q''`, `Y''`, and `L` conservation.
* **J2.** The eccentric-longitude contraction, the equinoctial formula, and `|q| =
  a(1-e_in cos E)`, `|s|^2 = a(1-e_in^2)` (Kepler, standard).
* **J3.** The frame reconstruction `(3.2)` from `L = |s|k + rho Hm`, `k.m = c`, `{g = g0}`.
* **J4.** The conic identities `1/R = K u/H^2`, `B = K^2(|A|^2-1)/(2H^2)`,
  `1-e^2 = 2 t H^2 p^2/(rho K^2)`, **derived algebraically in section 4** from
  `A = (V x h)/K - N`, `B = |V|^2/2 - K/R`, `h = Y x V`; three program theorems check the algebra.
  These were previously marked read from note 95; they are now derived, so J4 is not a read.
* **J5.** Cauchy in a polydisc, the contraction principle, the principal square root in the right
  half-plane, the identity theorem, the implicit function theorem (standard, written inline).

The only step joined by reading is `OSC-CHART` (J2 of the program's header). The sibling's broken
program (`h4-k2-graph-lambda-tube.chem.py` lines 107 and 193) is not used.

## 12. Checks

    uv run chemlean three_bodies/leaves/h4-k2-graph-chlambda-d-free-tube.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-chlambda-d-free-tube.chem.py

Both exit 0. The first prints

    CH-lambda on a d-free full polydisc in the ambient osculating chart: e^2 in [31/32, 33/32] on
    Re t <= 8d + sigma0; u = 1 + A.N and R^-1 = K u/H^2 are exact, V reproduces A, so every reduced
    rate is R^-2 times a holomorphic factor and clock R^-2 = 1/H; f is lambda-free with
    |f| <= 600 sqrt(K) p^3, |Ghat| <= 11/9 < 2, all widths mass-only, for every d in (0, d0] and
    every p in (0, p0]

then `not finished (35 theorems; resting 1 on sorry, 26 on assumptions)`. The `sorry` lists exactly
one: `OSC-CHART` (in `the_one_osculating_primitive`, line 569). The theorems resting on assumptions
are those whose hypotheses (`R K u = H^2`, `clock R^-2 H = 1`, `rho K nu = gamma`, the rate
identities, `c^2 + s^2 = 1`) are the chart identities and reductions of sections 3-7. `ruff check` on
the `.chem.py` reports 49 errors, all of the same pre-existing benign classes as the neighbouring
leaf programs (40 E501, 8 SIM300, 1 I001; no F821); the repo as a whole is not ruff-clean on leaf
files (the whole tree reports 9727). `ruff format --check` would reformat the file, as it would the
neighbouring leaves; the file is left in the repo's existing style. No float run is used; the
equinoctial identity was additionally confirmed by a throwaway numeric evaluation (not part of the
proof).

## 13. What is proved, and what is not

**Proved unconditionally here:** the domain and the `t`-crux (section 5); the reduced equations of
motion from Newton's law (section 3); the equinoctial formula, the companion velocity and their
identities, the frame reconstruction, and the conic identities derived from the definitions
(section 4); `f` holomorphic, `lambda`-free and bounded (section 8); the tide and its denominators
(section 6); the derivation of the `R^-2` rate structure from the equations of motion (section 7);
`Ghat` holomorphic and bounded (section 8); the `u = 0` locus inside the polydisc and the failure of
the star restriction (section 9); reality, periodicity, and the section inside the tube (section 10).

**Not proved:** `OSC-CHART` (section 11) is read from notes 95/183/184; it now carries only the
chart/flow identification. No second agent has reviewed this file. `CH-lambda` is therefore
**proved-conditional**, not closed, and `b0` is free of `d` throughout `(0, d0]` given it. The
`d`-range is kept: the tube and all constants are mass-only; the `p`-range is stated explicitly and
`p0` is mass-only. After this second repair round no further issue from the independent verdict is
open: the primitive is narrowed and precisely stated, the overstatement is corrected, the source
defects are named and unused, `p <= p0` is in the statement, and the branch-point number is fixed.
What still blocks strict closure is exactly `OSC-CHART`, plus the absence of an independent recheck
of this repaired file.
