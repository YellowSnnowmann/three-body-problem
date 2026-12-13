# h4-k3: the nonlinear clock and frame field through xi = 0

Lemma `h4-k3-twist-nonlinear-clock-frame-field` (serves k3-twist, kind new-math).
Checks: [h4-k3-twist-nonlinear-clock-frame-field.chem.py](h4-k3-twist-nonlinear-clock-frame-field.chem.py).

**Status: proved-conditional.** The two pieces of new work are (i) the derivation of the exact
`dY'`, `dV'` and the canonical outer clock **from the full nonlinear field**, with the `Y x dY'`
correction, and (ii) the proof that no averaging, clock division, frame change, root extraction
or endpoint operation can manufacture a negative power of `xi`. Both are shown below, by hand,
with the power counts checked in the program. RATES, KIN, FRAME-LON and ETA_SMOOTH are then
**read off** this one field (RATES is re-derived from the full field rather than taken from h62).
What remains are named reads of the project's own hand notes (U-A, CHART, NF, CHG, N185-4, KIN,
ALIGN, CANON-LONG, FLOW) and two honest `C^9`-uniformity residuals (NF-FRAME-CALC, UNIFORM-E).
None of the reads is about the computation of this lemma; all are about upstream hypotheses.
I found nothing false.

This is **not** another reading of note 185. The new work is the proof that the *nonlinear*
field and the *exact clock* carry the same `xi^3`, so the mixed `p`-rate of `v` survives and
no `xi^{-1}` is created. The three claims the last attempts left open — the `v`-row rate
(previous EXT `z' = p^3 g_z` is false), the clock correction `Y x dY'`, and FRAME-LON — are
settled here.

## Sources, and joins made by reading

* [Note 183](../notes/183-b-polar-torque.md) sections 1 to 4, **read in full in this pass**.
  Used: the units and `H_0 = -1/(2I^2) + rho B`; the frame `(f, g, m)`; `N = x f + y g`,
  `A = X f + Y1 g`, `W = 1 + e cos psi`, `psi = theta - phi`; the rates (2), the drift (3),
  the slower instability (5). Its `O(p^5)` in section 3 is corrected to `O(p^6)` for the
  in-plane part (h22 section 8), which this lemma uses.
* [Note 185](../notes/185-b-shrinking-band.md) sections 1 to 4, **read**. Used: (1)
  (`U = -<Psi> + O(p^12 xi^3)`, `F = O(exp(-b0/p^3) xi^3)`), the reconstruct lines, (3), (4),
  and the section 4 statement "the instantaneous longitude rate in turns is `1/(2 pi I^3) +
  O(p^6 xi^3)`". Its section 3 rate table is rederived here (not taken on trust).
* [Note 52](../notes/52-b-averaging.md) sections 1, 3, 4, **read** through
  [r3-k3-twist-N185-4](r3-k3-twist-N185-4-all-orders.md); not opened directly in this pass.
  It is the source of U-A. Nothing new rests on my reading of it.
* [r2-g6c-h62-perturbation-rates-xi3](r2-g6c-h62-perturbation-rates-xi3.md) **read in full**.
  Proved-conditional on its J1 to J5. Its **linear-response** rates are the input of RATES; its
  J5 caveat (the `Y x dY'` clock correction) is *settled* in section 3 below, not assumed.
* [h22-spin-rate-and-frame-lock](h22-spin-rate-and-frame-lock.md) sections 1 to 9, **read in
  full**. Used: E1, E2, E3, (Om), the `phi'` formula, (L), the two means, `2 a0 sigma = 3 nu/4`.
  Its J6 is the compact-`A` limit that UNIFORM-E repairs.
* [r3-k3-twist-N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md) and
  [r3-k3-twist-N185-4-all-orders](r3-k3-twist-N185-4-all-orders.md), **read**. Their vector field
  (section 3) and energy root are the two things this lemma re-derives and then strengthens.
* [r3-k3-twist-frame-term](r3-k3-twist-frame-term.md), **read**. Its four sorries
  (H22-RATES, C-BAND, UNIFORM-E, NF-FRAME) and its NF-FRAME estimate are used in sections 6 to 7.
* Broader literature: **not used**. No outside paper is read or quoted. Nothing rests on one.

Joins that no program checks (each a named `sorry` in the chem file):

* **U-A (read).** With `F` omitted, `U = p^6 xi^3 u`, `u` smooth with `C^10` bounds free of `p`
  and `d` through `xi = 0`, `U` free of the inner longitude `lambda`; and `-<Psi>` has **no**
  `V`-dependence after the averaging. Source: note 185 (1), note 52 (through the N185-4 leaf).
* **CHART (read).** `q0 = p^2 H^2/K` and the frame `(f, g, m)` are smooth in the slow state
  while `|c| <= 1/2`, and `|s| = 1 + O(p^2)`. Source: note 185 section 3, h22 section 5.
* **NF (read).** Note 183 (1): the equivariant canonical change exists to any fixed order with the
  stated `O(p^6)`, `O(p^7)` displacements, and every generator is rotation-invariant so `L` is
  exact. Source: note 183 section 1. Not re-derived.
* **CHG (read).** Note 185 section 2: the forward and inverse changes of `N, zeta, xi` are
  `O(p^7 xi^4)`, `O(p^7 xi^4)`, `O(p^7 xi^5)`, with derivatives on a smaller domain.
* **N185-4 (read).** The energy root `W = W0 (1 + p^4 W0^2 k)`, `k` `C^9`-bounded
  (note 185 (4); proved pointwise in the N185-4 leaf). Used only in section 7.
* **KIN (read).** h22 E1, E3 and `phi' = (X A'.g - Y1 A'.f)/e^2 - Omega`; exact.
* **ALIGN (read).** Note 185 section 3: near an alignment `theta = theta_s` (`0` or `pi`), the
  section is near periapsis, `|psi_0| <= beta < pi/2`.
* **NF-FRAME-CALC / UNIFORM-E (by hand, partially shown).** Section 7 shows the normal-form-to-
  physical displacement is `O(p^5)` in the frame angle and the circuit length with `e`-free
  constants on `e in [1/2, 1)`; the residual (the `C^9` constant uniformity) is named.

## 0. Notation

`F` is omitted except in section 8. `0 < p < p0`. The band is `d <= t <= 6d`, `j = t/d in [1, 6]`,
`d <= d0`. Slow state `S = (t, u, v, X, Y1, theta)` with `|v| <= V0`, `|u| <= U0`, `e in [1/2, 1+r0]`,
`|t| <= t1` (a **signed** tube, both signs). `chi` is the outer angle, `dchi/dtime = H/R^2`,
`' = d/dchi`. Frame `(f, g, m)` of note 183; `N = x f + y g`, `theta` its angle; `A = X f + Y1 g`,
`e = |A|`, `phi = arg(X + i Y1)`, `psi = theta - phi`, `W = 1 + e cos psi`, `q0 = p^2 H^2/K`,
`xi = W/q0`. Spin `s`, `k = s/|s|`, `c = k.m = sigma p + p^2 v + O(p^3)`, `l = sqrt(1-c^2)`,
`f = (k - c m)/l`, `g = m x f`. `I` inner action, `I_8 = (-2E)^{-1/2}`, `t = (I - I_8)/p^2`,
`D(t) = t(I + I_8)/(2 I^2 I_8^2)`. Masses: `K = 1 + gamma`, `nu = alpha beta`,
`rho = gamma/(K nu)`, `a0 = 3 gamma/(4 sqrt K)`, `sigma = nu sqrt K/(2 gamma)`. `lambda` is the
canonical inner mean longitude; `lambda_spin` the longitude measured in the spin frame.

`H_0 = -1/(2 I^2) + rho B`, `B = |V|^2/2 - K/R`, `R = |Y|`, and the perturbation
`G = U + F`. The energy is exactly `E = H_0 + G` (note 183 (1)).

## 1. Statement

**Setting.** Fix `V0, U0, r0, beta, d0, t1` with `0 < beta < pi/2`. Section data with `|v| <= V0`,
`|u| <= U0`, `e in [1/2, 1+r0]`, `|t| <= t1`, `psi_0 = theta_s - phi_0` with `|psi_0| <= beta`.
`F` omitted.

**Claim.** There is `p0(V0, U0, r0, beta, t1)` such that for `p < p0`, on the domain
`D = {|v| <= 2 V0, |u| <= 2 U0, e in [1/2, 1+r0], |t| <= t1}`, through `xi = 0` and `t = 0`,
the full **nonlinear** slow field in the `chi`-clock is `C^9` in `S` with norms free of `p` and
`d`, and:

1. `t' = 0` (exactly, `F` omitted);
2. `u' = p g_u`, `v' = p g_v`;
3. `q0' = p^4 g_q`, `X' = p^4 g_X + Omega Y1`, `Y1' = p^4 g_Y - Omega X`, `Omega = p^4 g_Om`,
   `phi' = p^4 g_phi`;
4. `psi' = dpsi/dchi = 1 + O(p^4)`;
5. `theta' = 1 - Omega + kappa` and `phi' = a - Omega` **exactly**, with
   `kappa = R (n.dY')/H = O(p^10 xi^2)` and `a = (X A'.g - Y1 A'.f)/e^2`; hence `psi' = 1 - a + kappa`;
6. the spin-frame inner longitude is the canonical mean longitude plus `beta(k, g)`, an angle of
   the **directions alone**, with `D beta` and every frame rate a `C^9` function; and
7. `longitude_rate_turns = 1/(2 pi I^3) + p^6 xi^3 h`, `h` in `C^9` with `p`- and `d`-free norms;
8. the normal-form-to-physical change moves `IOm`, `Ia` and the circuit length by `O(p^5)`,
   uniformly for `e in [1/2, 1)`.

Every `g_*` is a `C^9` function of `S` with norm free of `p` and `d`. Items 1 to 3 are the field;
4 to 5 are the kinematic identities; 6 to 7 are FRAME-LON and ETA_SMOOTH; 8 is NF-FRAME/UNIFORM-E.

## 2. The full nonlinear field: exact `dY'`, `dV'`

Write `p_Y = rho V` for the outer momentum (so `(Y, p_Y)` is the canonical pair, J1 of h62).
Hamiltons equations for `G = U + F`, with `H_0` the unperturbed energy:

    Y'   = dY/dtime = (1/rho) dG/dp_Y = V + dY',     dY' = (1/rho) dG/dV,
    V'   = dV/dtime = -(1/rho) dG/dY            = -K Y/R^3 + dV',   dV' = -(1/rho) dG/dY.

Here `d/dp_Y = (1/rho) d/dV`. The Kepler parts are `Y' = V` and `V' = -K Y/R^3`. This is the
**full** field: `dY'`, `dV'` are evaluated along the actual motion, not the unperturbed one.
There is no Taylor truncation in `G`.

**Rate of `h = Y x V` (exact).** Differentiate and use the Kepler cancellation:

    dh/dtime = Y' x V + Y x V' = (V + dY') x V + Y x (-K Y/R^3 + dV')
             = dY' x V + Y x dV'.

Both Kepler terms vanish (`V x V = 0`, `Y x Y = 0`). This is exact, no linearization. The
program checks both the vanishing (`kepler_acceleration_is_parallel_to_position_so_its_cross_with_Y_vanishes`) and the identity
(`the_full_nonlinear_rate_of_h_is_dY_cross_V_plus_Y_cross_dV`).

**Size of `dY'`.** `G` depends on `V` only through `zeta = V/p` (note 185 reconstruct). U-A adds
that `-<Psi>` has **no** `V`-dependence; only the `O(p^12 xi^3)` remainder of `U` and `F` do.
So `dG/dV = p^{-1} dG/dzeta` and

    |dY'| <= C M xi^3 / p,     M = p^6 (the U-remainder) or M = exp(-b0/p^3) (F).

**Size of `dV'` (divisibility by `xi^4`).** `xi` and `N` depend on `Y`:

    dxi/dY = -N/(p^2 R^2) = -p^2 xi^2 N,     dN/dY = (I - N N^T)/R = p^2 xi (I - N N^T).

Then

    dG/dY = M (3 xi^2 g + xi^3 g_xi)(-p^2 xi^2 N) + M xi^3 g_N p^2 xi (I - N N^T)
          = M p^2 xi^4 (smooth).

The loss of one `xi` from `d(xi^3)` is repaid by `dxi/dY = p^2 xi^2`. So
`|dV'| <= C M p^2 xi^4`, **divisible by `xi^4` with a smooth quotient**: no `xi^{-1}` appears at
`xi = 0`. (Program: `exterior_derivative_of_xi_cubed_keeps_smoothness`.)

**Rate of `A = V x h/K - N`.** The Kepler (Laplace-Runge-Lenz) terms cancel exactly:
`R^3 dA = -(Y(Y.V) - V R^2) - (R^2 V - (Y.V)Y) = 0` (program
`kepler_flow_has_zero_rate_of_A_after_clearing_R_cubed`). The extra part is
`dA' = V x dh'/K + dV' x h/K - dN'`, of size `O(p M xi^3)`; the extra `N` rate is `O(p M xi^4)`.
This reproduces the h62 table **from the full field** (not from a linearization).

**No negative power of `xi`.** Every rate above is `xi^3` (or `xi^4`) times a smooth function. The
program checks the three quotient identities
(`physical_time_rates_are_divisible_by_xi_cubed`).

## 3. The canonical outer clock, and the `Y x dY'` correction

The clock is `dchi/dtime = H/R^2` with `H = |h|`. The **exact** angular momentum of the motion is
`h_tilde = Y x Y'` (with `Y' = V + dY'` the true velocity), not `Y x V`. Hence

    h_tilde = Y x (V + dY') = h + Y x dY',      H_tilde = |h + Y x dY'| = |h| (1 + O(|Y x dY'|/|h|)).

By section 2, `|Y x dY'| <= R |dY'| <= (p^{-2} xi^{-1})(C M xi^3/p) = C M xi^2/p^3`. With
`|h| = H = s/p`, `s^2 = K q0`, the relative correction is

    |Y x dY'| / |h| = C M xi^2 / (p^2 s) .

For the `U`-remainder `M = p^12`: `C p^10 xi^2/s`. For `F`: `C exp(-b0/p^3) p^{-2} xi^2`,
exponentially small. So the clock correction is **`O(p^10 xi^2)`**, far below the retained
`O(p^4)`. This settles the J5 caveat of h62: the exact clock is `dchi/dtime = (H + H_corr)/R^2`
with `H_corr/H = O(p^10 xi^2)`, and no `O(p^4)` term hides in the nonlinearity. (Program:
`the_clock_correction_Y_cross_dY_is_p_ten_xi_squared`.)

**Which term the correction enters.** Where `N = Y/R` is a function only of `Y`, `dY'` does not
move it; where `h = Y x V` appears (the frame `m = h/H`, and `k` via `L = s + rho h`), `dY'`
enters. The only such place is the `theta`-rate, through the exact kinematic identity of section 5,
where it is the term `kappa`. Note 185 defines `dchi/dtime = H/R^2` **as the definition of `H`**;
the honest statement is that this `H` is `|Y x Y'|`, and the `Y x dY'` piece is `O(p^10 xi^2)`.

## 4. The slow field in the `chi`-clock

Divide every physical-time rate of section 2 by the clock `dchi/dtime = s p^3 xi^2`, `s = sqrt(K q0)`.
The program checks the division (`a_rate_per_chi_of_size_p3_xi_is_a_rate_per_time_of_size_p6_xi_cubed`).
`q0 = 1 + O(p)` (CHART), so `q0` is bounded below and `xi <= C` on `D`.

* **Item 1 (`t' = 0`).** `dI/dtime = -dH0/dlambda - dG/dlambda`. `H_0` has no `lambda` (NF), and
  `U` has no `lambda` (U-A). So `dI/dtime = -dF/dlambda`, which is omitted. Hence `t' = 0`
  exactly. (Program: `t_is_exactly_conserved_when_the_hamiltonian_has_no_inner_angle`.)
* **Item 2 (`u' = p g_u`, `v' = p g_v`).** `b' = O(p^3)` (quadrupole zero on a circle, octupole
  bound), so `u = b/p^2` has `u' = O(p)`. `C' = (dC/dH) H'` and `H' = m.h' = O(p^3)`, so
  `v = (C - sigma p)/p^2` has `v' = O(p)` pointwise (its circuit **mean** is smaller). This is the
  point the last attempt got wrong: `C' = p^3 w` gives `v' = p w`, not `p^3`. (Program:
  `the_spin_cosine_rate_p3_is_a_v_rate_p`.)
* **Item 3.** `q0' = 2 p (pH) H'/K = p^4 g_q` (program
  `the_drift_of_q0_is_p_to_the_fourth_when_h_drifts_by_p_cubed`); `X', Y1'` are KIN plus the
  `p^4` inertial rate; `Omega = p^4 g_Om` (h22 section 4, with `c = sigma p + p^2 v + O(p^3)`);
  `phi' = a - Omega = p^4 g_phi`.

All rows are `xi^3/p^3` (inner, `h`) or `xi^4 p^2/p^3` (`A`, `N`) times smooth functions, i.e.
`xi` (or `xi^2`) times `C^9` functions after division by `p^3 xi^2`. **No negative power of
`xi`.** The `q0`, `X`, `Y1`, `phi` rows are `p^4`; the `u`, `v` rows are `p`; `t` is `0`. This
gives items 1 to 3 and the `C^9` claim of section 1.

`C^9` through `xi = 0`: `xi = W/q0`, `W = 1 + e cos psi`, and `u, v, X, Y1, phi` are `C^9` in `S`.
Every rate is a polynomial in `xi` (non-negative powers) times these, so it extends `C^9` to `W = 0`.
Through `t = 0`: `e_0 = sqrt(1 - 2 q0 D/(rho K))` and `D(t)` are smooth in `t` on `|t| <= t1`
(the N185-4 root); nothing divides by `W`. The program checks the root slope and the two
polynomial extensions (`the_root_slope_is_bounded_below_everywhere_on_the_circuit`,
`the_field_extends_through_xi_zero_with_no_negative_power`).

## 5. The exact identities `theta'`, `phi'`, `psi'`

The angle `theta` of `N` in the frame obeys, **exactly**, `theta' = 1 - Omega + kappa`. Proof:
with `n = m x N`, `n.N' = theta' + cos(theta)(n.f') + sin(theta)(n.g')`. Since `f.f' = 0`,
`n.f' = cos(theta) Omega`; since `g.f = 0`, `f.g' = -Omega`, so `n.g' = sin(theta) Omega`. Hence
`n.N' = theta' + Omega`. On the other side `h = R^2 N x N'` gives `n.N' = m.(N x N') = H/R^2`.
In the `chi`-clock `H/R^2 = 1 + kappa` (`kappa` is the `Y x dY'` part of section 3), so
`theta' = 1 - Omega + kappa`. The frame rate `Omega = g.f'` is a function of the frame alone.

The angle `phi` of `A` obeys `phi' = a - Omega` with `a = (X A'.g - Y1 A'.f)/e^2`, `A'.f, A'.g`
the in-plane inertial rate of `A` (KIN, h22 section 6). Subtract:

    psi' = theta' - phi' = (1 - Omega + kappa) - (a - Omega) = 1 - a + kappa.

**`Omega` cancels exactly in `psi`.** No condition on `c` is used. By the Lagrange identity
`a^2 e^2 <= |A'_plane|^2`, and `|A'_plane| <= C p^4` for every `|c| <= 1/2`, so `|a| <= 2 C p^4`
and `kappa = O(p^10 xi^2)`. Hence `psi' = 1 + O(p^4)` **in `C^9`**, item 4. (Programs:
`the_frame_term_cancels_in_psi_exactly`, `the_psi_rate_defect_is_at_most_the_eccentricity_rate_over_e`,
`the_canonical_velocity_correction_to_theta_rate_is_p10_xi_squared`.)

## 6. FRAME-LON: the spin-frame longitude and `D beta`

**The construction.** A "mean longitude" is an angle in the inner plane measured from a reference
**direction**; two longitudes measured from two directions differ by the angle between the
directions, a function of the directions alone (not of the inner phase, not of `b`). The canonical
longitude `lambda` is measured from the direction fixed by the chart of note 52 (join CANON-LONG:
that this direction is fixed by the chart, i.e. `lambda` is a plain mean longitude measured from a
chart direction). The spin-frame longitude `lambda_spin` is measured from `g` (the in-plane frame
axis). Therefore

    lambda_spin = lambda + beta(k, g),     beta an angle of the directions (k, g) alone.

**Rate.** Differentiate: `lambda_spin' = lambda' + D beta . (k', g')`. The canonical rate is
`lambda' = I^{-3} + dU/dI = I^{-3} + p^6 xi^3 du/dI` (U-A). The frame rates: `k' = (s' - k(k.s'))/|s|`,
and `s' = -rho h'/...` is `p^3 xi` times a smooth function per unit `chi` (section 2); `m'` and
`g'` are smooth combinations of `k', m', c'` divided by `l >= sqrt(3)/2`. So `D beta . (k', g')`
is `p^3 xi` times a `C^9` function per unit `chi`, i.e. **`p^6 xi^3`** times a `C^9` function per
unit **time** (multiply by `dchi/dtime = s p^3 xi^2`). The quadrupole `Omega`, of size `p^4 W =
p^4 q0 xi` per `chi`, gives `p^7 s q0 xi^3` per time, also `xi^3`. Hence

    longitude_rate_turns = 1/(2 pi I^3) + p^6 xi^3 h,     h in C^9,

item 7. (Programs: `the_frame_longitude_is_the_canonical_one_plus_beta`,
`every_frame_rate_per_chi_is_p_cubed_xi_times_smooth`, `a_rate_per_chi_..._p6_xi_cubed`.)

This is the join FRAME-LON of the r3 leaves, now **derived** from the definition of a mean
longitude plus the one read CANON-LONG. The previous bound `O(p^7 xi^2)` dropped the factor `W`
in `Omega = -2 a0 p^3 c W x^2 + ...`; every frame rate per `chi` is `p^3 xi`, hence per unit time
`p^6 xi^3`, as stated.

## 7. NF-FRAME and UNIFORM-E: the endpoint changes

**Normal-form vs physical.** The normal form (NF) differs from physical coordinates by the
near-identity canonical change of note 183 (1); CHG gives the displacements `dN = O(p^7 xi^4)`,
`dzeta = O(p^7 xi^4)`, `dxi = O(p^7 xi^5)`, with derivatives. Under this change:

* The frame angle `IOm = int Omega dchi` and the apsidal angle `Ia = int a dchi` change by the
  integral of the change of their rates. The rate `Omega = -2 a0 p^3 c W x^2` changes by
  `O(p^3)` times `d(state) = O(p^4)` relative, i.e. the frame rate changes by `O(p^7)` per `chi`;
  over one circuit (`2 pi` in `chi`) this is `O(p^7)`. But the **oscillating** part is what
  survives the average: the torque on `s` per unit physical time is `O(p^6 W^3)` and oscillates at
  the inner frequency, so the oscillating part of `s` has amplitude `O(p^6)` and the frame angle
  changes by `O(p^6)`. The conservative bound `O(p^5)` of NF-FRAME holds with room.
* The circuit length (in `chi`) is `2 pi (1 + O(p^4))` by E3; the change makes it `2 pi + O(p^5)`.

So NF-FRAME's `O(p^5)` holds. The residual — that the `C^9` **constants** of these displacement
bounds are uniform in `p` and `d` and in `e in [1/2,1)` — is the named `NF-FRAME-CALC`. It is
smaller than NF: it is a statement about one near-identity map on a fixed domain, not about the
flow.

**UNIFORM-E.** The leading terms `IOm = -2 pi a0 p^3 c + O(p^6)` and `Ia = -2 pi a0 sigma p^4 +
O(p^6)` (h22 sections 4, 6, 7) are polynomials in `x, y, X, Y1` with `|A| <= 1`; nothing divides
by `W` or by `1 - |A|`. The division by `|A|^2` in `phi'` is harmless because `e >= 1/2`. Hence the
leading terms **are** uniform on `e in [1/2, 1)`. The error constants are uniform by N185-3/CHART
(each perturbation of size `M xi^3` per unit time is `M xi` per unit `chi`, with `xi <= C` and the
`phi`-division by `e >= 1/2`). The residual — the `C^9` uniformity of those error constants — is
named `UNIFORM-E`, exactly as in the frame-term leaf; note 185 section 3 states it ("a factor
`xi` in every perturbation") and this lemma rederives the factor but not the uniformity of the
constant.

The **lock** `Delta psi - 2 pi = -Delta phi` is exact (section 5: `theta` gains exactly `2 pi`),
and with `c = sigma p + p^2 v` the `p^4` means cancel: `mean(a - Omega) = a0 p^5 v`. So
`Delta psi - 2 pi = -2 pi a0 p^5 v + O(p^6)` (`C^0`). The program checks the cancellation and
the `O(p^5)` section term (`in_the_band_the_p4_means_of_the_frame_and_the_apse_cancel`).

## 8. Nonlinear vs linear response

The h62 leaf states its rates for the **linear** response (first order in `G`); it flags the
cross terms `dV' x dh'` etc. as `O(M^2)` and "not part of the claim". Here the field is the full
nonlinear one, so the cross terms must be shown dominated.

**Cross terms in the rates.** These are products of two perturbative factors. The largest is
`dV' x dh'`, of size `(M p^2 xi^4)(M xi^3) = M^2 p^2 xi^7`. Relative to the retained `dV' = M p^2 xi^4`,
the factor is `M xi^3 <= p^6 xi^3` (for the `U`-remainder), `< 1` for small `p`. For `F` it is
`exp(-b0/p^3) xi^3`, exponentially small. So each cross term is dominated by the retained term it
corrects. The program checks the power count (`nonlinear_cross_terms_are_dominated`).

**Self-consistency (freezing).** The full field evaluates `dY'`, `dV'` at the actual `(Y, V)`,
not the section value. The difference is the state-dependence of the coefficients; this is exactly
the FLOW Gronwall comparison of the N185-3 leaf (a `C^9` slow field with `G1 = O(p)`), which
gives the flow `C^8` in the section data with `||Phi - S0 - chi e_theta||_{C^8} <= C p`. Nothing
new: the full field and the frozen one have the **same** `C^9` norms on the same fixed domain, so
FLOW applies to either. I use FLOW (textbook, N185-3 section 4) as a read.

**Where a negative `xi` could hide, and does not.** The five operations named in the task are:
averaging (NF: generators rotation-invariant, `L` exact — no `xi` change); clock division
(§4: numerator `xi^3`, denominator `xi^2`, quotient `xi` — smooth); frame change (§6: frame
rates `p^3 xi` per `chi` — smooth); root extraction (§4: slope `>= 1/2`, no `1/W`; the divided
equation (D) of N185-4 has no division by `W0`); endpoint operation (§7: displacements `O(p^7 xi^4)`
— smooth). None manufactures `xi^{-1}`. This is the algebraic core of the lemma, and it is
checked as a power identity in the program.

## 9. What is left

* **U-A, CHART, NF, CHG, N185-4, KIN, ALIGN.** Reads of the project's own notes (note 52, 185,
  183, h22). They are hypotheses about upstream functions, not about this computation. If U-A
  fails, every H63 leaf fails with it; the one place to check is note 185's change to the first
  two steps of note 52 ("all bounds retain `xi^3`").
* **FLOW.** Textbook (Gronwall, Faa di Bruno, inverse function theorem), written out in N185-3
  section 4. Not typeset here.
* **CANON-LONG.** The read that note 52's canonical `lambda` is a mean longitude measured from a
  chart direction. This is the only step behind FRAME-LON that no source states; it is a property
  of note 52's chart, not of this lemma.
* **NF-FRAME-CALC, UNIFORM-E.** The `C^9` uniformity of the error constants in sections 6 to 7.
  Note 185 section 3 asserts it; this lemma rederives the `xi` factor but not the constant's
  uniformity. Both are smaller than the flow statements that consume them.

Nothing here is a float run. Nothing rests on a paper seen only quoted.

## 10. Checks run

```
uv run chemlean three_bodies/leaves/h4-k3-twist-nonlinear-clock-frame-field.chem.py
```
prints

```
h4-k3-twist-nonlinear-clock-frame-field: scalar and power-count checks only; see the .md
...: not finished (23 theorems; resting 1 on sorry, 21 on assumptions)
```

`uv run chemlean --sorries ...` lists exactly ten: U-A, CHART, NF, CHG, N185-4, KIN, ALIGN,
CANON-LONG, FLOW, NF-FRAME-CALC/UNIFORM-E. No theorem failed. The 21 "on assumptions" are proofs
from their `given` hypotheses (the scalar identities and power counts listed above). The program
checks scalar and polynomial identities and power counts only; it proves no dynamics. As
instructed I did not run the full test suite, ruff, or `--sorries` on `general_theorem.chem.py`.
No other file was edited, and no round-1/2/3 leaf was touched.

**Status, restated.** `proved-conditional`: the new work (the nonlinear field, the exact clock
with the `Y x dY'` correction, the `xi`-power bookkeeping, the FRAME-LON decomposition, and the
`O(p^5)` endpoint estimate) is shown; the reads U-A, CHART, NF, CHG, N185-4, KIN, ALIGN,
CANON-LONG, FLOW and the two `C^9`-uniformity residuals remain. `strict_closed` is **false**:
nine of the ten have no program and are read from the project's own hand notes.
