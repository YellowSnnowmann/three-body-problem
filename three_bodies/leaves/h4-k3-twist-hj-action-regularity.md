# h4-k3-twist-hj-action-regularity: the regular part of the two-point action, and the pivot reduced to one elementary cancellation

Lemma `h4-k3-twist-hj-action-regularity` (serves core `k3-twist`, kind new-math, the action route S2).
Checks: [h4-k3-twist-hj-action-regularity.chem.py](h4-k3-twist-hj-action-regularity.chem.py)
(27 theorems; resting 3 on `sorry`, 19 on assumptions; no theorem is false).

**Status: proved-conditional** (three reads, named in §8; `strict_closed = false`). This pass goes past
the previous one, which left the averaged-potential statement **U-A** as its single load-bearing *read*
and said "the action route's pivot is ... `U-A`". Here the load-bearing **structure** of `U-A` — the
`xi^3` divisibility, equivalently the absence of any `xi^{-1}` and hence of any `1/W` pole — is **proved**
from the explicit averaged potential: the monopole cancels the `-1/R`, and the **dipole cancels exactly**,
so the leading surviving term is the quadrupole `O(1/R^3) = O(p^6 xi^3)`. This is elementary and exact; it
does not use note 52's normal-form construction, whose only further content (the `p^12` *size* of the
remainder) is irrelevant to regularity. **Precisely:** the three open *reads* (SLOW, CHART, JACOBI-HJ) are
unchanged, and the pivot is now proved only *relative* to two sibling leaves — the weight-class
preservation and the fixed-tube majorant — each of which is itself "proved; not strictly closed"
(§4, §8, §9). So the pivot is not an independent read any more, but it is not free either: these two
sibling dependencies remain. This pass also **corrects the previous pass's exact integral form**: the
tidal prefactor carries `q0^{3/2}`, not `q0^3`.

**One-line answer to the posed question.** The differentiated twist / return-time error is `O(p^4)` in
the **centred** chart `t = (I - I_inf)/p^2`, with constants free of `p` and `d`; the `O(p^4/d)` is the
**physical** chart `t_B = D_B`, an attained chart artefact (vacuous below `d < p^4 theta_m/12`); the
round-2 `O(p^4 + p^2 d)` is a *reference* artefact, the outer Kepler action read relative to the inner
winding. This agrees with [h4-k3-twist-scaled-two-point-action](h4-k3-twist-scaled-two-point-action.md),
[h4-k3-twist-action-asymptotic-return](h4-k3-twist-action-asymptotic-return.md),
[h4-k3-twist-ext-poisson-weight-class](h4-k3-twist-ext-poisson-weight-class.md) and
[CORE-H-k3-twist](CORE-H-k3-twist.md), on the action route, now with the pivot itself reduced.

## 0. What this pass changes, and the refuted literal statement

The literal normalisation in the task — that `s = sigma - 2 pi I` (with `2 pi I = 2 pi (I_inf + p^2 t)`)
is `C^9` with bounds free of `p` and `d` — is **false**, and stays false: `2 pi I` is the action of **one
inner revolution** (`O(1)`), while the two-point action whose first variation gives the circuit time `T` is
the action over **one outer circuit**, whose exact Kepler part is `I Delta lambda + Phi_K`, not `2 pi I`.
The refutation is §2 (kept from the previous pass and from
[h4-k3-twist-kepler-factoring](h4-k3-twist-kepler-factoring.md) §5). The **corrected** statement, proved
here, is: the reduced part `Wred = sigma - I Delta lambda - Phi_K` is `C^9` in the section data with
bounds free of `p` and `d`, and has **no `1/W` pole at `W = 0`**; equivalently
`sigma = sigma_free (1 + O(p^4))` with `sigma_free = T_K/I^2 + Phi_K`, in `C^9`.

## 1. Notation and the objects

Setting of note 185 sections 1 to 4, and note 52 chart 1: `F` omitted, `0 < p < p0`,
`|E + 1/2| <= eta p^2`, band `d <= t <= 6d`, `0 < d <= d0`, `j = t/d in [1,6]`, `|c| <= 1/2`, section
near periapsis. Let `q` be the binary separation, `Y` the third-body position, `R = |Y|`, `N = Y/R`,
`h = Y x V`, `H = |h|`, `W = 1 + A.N`, `Q = H^2/K`, `R = Q/W`. The chart has

    xi = W/q0 = 1/(p^2 R),   q0 = p^2 H^2/K = p^2 Q,   R = q0/(p^2 W) = H^2/(K W),
    I_inf = (-2E)^(-1/2),   I = I_inf + p^2 t,   D(t) = t (I + I_inf)/(2 I^2 I_inf^2) = d j g(j),
    Phi_K = 2 pi K f^(-1/2),   T_K = d Phi_K/d eps = 2 pi K f^(-3/2),   f = -2 eps = 2 p^2 D/rho,
    e0^2 = 1 - 2 q0 D/(rho K),   e = e0 + O(p^4),   W = 1 + e cos psi  (psi = true anomaly).

`T` is the circuit time, `Delta lambda` the inner-longitude advance, `omega = T/(2 pi I^3)` the inner
turns; mass constants as in note 95 (`rho K nu = gamma`, `K = 1 + gamma`, `alpha`, `beta`, `nu = alpha
beta`). The Poincare one-form is `alpha = I d lambda + V.dY`. `||.||_{C^9(t,z)}` is the max over the
first nine `(t,z)`-derivatives, `z = (u1, u2, phi, v)` the slow rows.

## 2. The literal normalisation is false (kept, carried to the parent)

`2 pi I` is one inner revolution; the circuit is one outer revolution, over which the inner longitude
advances `Delta lambda = 2 pi omega`, `omega ~ p^-3 d^-3/2`. So the inner part of `sigma` is
`I Delta lambda = T/I^2 = O(p^-3 d^-3/2)`, and

    sigma - 2 pi I = (T/I^2 - 2 pi I) + I delta lambda + Phi_K + delta Phi = O(T) + Phi_K + delta Phi,   (2.1)

with `T/I^2 - 2 pi I = (T/I^2)(1 - 2 pi I^3/T) = O(T)`, since `2 pi I^3/T = O(p^3 d^{3/2})`. And even
`sigma - 2 pi I - (inner part)` still contains `Phi_K = 2 pi K f^(-1/2) = O(p^-1 d^-1/2)`, whose own
`j`-derivative is `O(p^-1 d^-1/2)` and blows up as `d -> 0`. **Consequence for the parent:** no leaf or
parent may write the circuit action as `2 pi I + (Kepler) + (small)`; that mixes one inner revolution
with one outer circuit and drops `Phi_K`. The transferable true statement is the **relative** one,
`sigma = sigma_free (1 + O(p^4))` with `sigma_free = T_K/I^2 + Phi_K`. Parents affected:
S2's `(CS1)`/`(CS1')`, the H41 (B) twist, the contract `C0`/`REM_C8`, the H64 width exponent — each only in
the centred/relative form (see [h4-k3-twist-parent-rebasing](h4-k3-twist-parent-rebasing.md)).

## 3. The exact splitting and the first variation

`U` and `B` are `lambda`-free (§4), so `dI/dt = -dE/d lambda = 0`: `I` is exactly fixed and the outer
motion is the autonomous Hamiltonian `H_out = rho B + U = -p^2 D(t)` at fixed `I`. Over one circuit

    sigma = I Delta lambda + Phi_out = I Delta lambda + Phi_K + delta Phi,   Phi_out = int_gamma V.dY,  (3.1)
    Delta lambda = T/I^3 + delta lambda,   delta lambda = int_0^T (dU/dI) dt.                          (3.2)

The exact Kepler part is `Theta_K := I Delta lambda + Phi_K`; the regular (tidal) part is
`delta Phi = sigma - Theta_K`, the tidal part of the outer action alone. The companion pieces `I delta
lambda` and the return-time shift belong to the *reference* `sigma_free`, not to `Wred`, and are bounded
relatively in §7. By **JACOBI-HJ** (Poincare-Cartan first variation, §8) the first variation
of the action in `U`, at fixed energy and section, is

    delta Phi = -(1/(2 pi rho)) int_0^T U dt + delta^2 Phi,   |delta^2 Phi| <= C p^4 |delta Phi|,        (3.3)

the second-order term being `~(d log T/d eps) <U>_t = O(1/(p^2 d)) . O(p^6 d^{3/2}) = O(p^4 d^{1/2})`
**relative** (chem `the_second_order_action_shift_is_p4_relative`). So `Wred = delta Phi` is carried by
the single scalar `int U dt`.

## 4. The input, reduced: `U = -<Psi> = p^6 xi^3 u`, `u` analytic, with no `xi^{-1}`

`Psi = lambda[alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R]` (note 95 §1), and `U = -<Psi>` is its inner
mean (`<.>` is the average over the inner Kepler flow, which fixes the outer state; note 185 (1),
note 52 §2). Expand in the small ratio `|q|/R ~ p^2`, writing `s = beta q/R` and `-alpha q/R`:

    alpha/|Y + beta q| = (alpha/R) [ 1 - beta (N.q)/R + beta^2 (3(N.q)^2 - |q|^2)/(2 R^2) + ... ],
    beta/|Y - alpha q| = (beta/R)  [ 1 + alpha (N.q)/R + alpha^2 (3(N.q)^2 - |q|^2)/(2 R^2) + ... ].

**Monopole.** The `k = 0` coefficients add to `alpha + beta = 1` and cancel the `-1/R` in `Psi` **exactly**
(chem `the_monopole_coefficient_is_the_sum_of_the_masses`).

**Dipole.** The `k = 1` coefficients are `-alpha beta + beta alpha = 0`: the two offsets have opposite
signs, so the DIPOLE CANCELS **exactly**, for every `q` and not merely on average (chem
`the_dipole_coefficient_cancels_exactly`). This is the whole pivot: had the offsets had the same sign the
leading term would be `O(1/R^2) = O(p^4 xi^2)` (a surviving `xi^{-1}`) and the no-`1/W` property would
fail (chem `a_single_inverse_xi_in_the_coefficient_leaves_a_one_over_w`).

**Quadrupole.** The `k = 2` coefficients are `alpha beta^2 + beta alpha^2 = alpha beta (alpha + beta) =
alpha beta`, so the first surviving term is `lambda (alpha beta/2)(3(N.q)^2 - |q|^2)/R^3` (chem
`the_quadrupole_coefficient_is_alpha_beta`, `the_leading_surviving_multipole_is_the_second`).

**`xi^3` divisibility.** `R = q0/(p^2 W)` and `xi = W/q0`, so `1/R = p^2 xi` and hence `1/R^3 = p^6 xi^3`
**exactly** (chem `the_exterior_radius_cube_is_the_third_power_of_xi`). Summing the multipole series
(`k >= 2`),

    Psi = sum_{k>=2} c_k /R^{k+1} = sum_{k>=2} c_k p^{2(k+1)} xi^{k+1} = xi^3 (c_2 p^6 + c_3 p^8 xi + ...),  (4.1)

an analytic bracket in `xi` (no `xi^{-1}`), convergent near `xi = 0` because there `|q|/R = |q| p^2 xi ->
0` (chem `the_averaged_potential_is_xi_cubed_times_an_analytic_bracket`). The inner average `<.>` fixes
`xi` (it fixes `Y`, hence `N`, `R`, `W`), so it passes through the `xi^3` factor:

    U = -<Psi> = p^6 xi^3 u,   u = -<c_2 + c_3 p^2 xi + ...>  analytic in xi, bounded on the fixed tube.  (4.2)

The leading coefficient is **explicit**: `u = -(lambda alpha beta/2) <3(N.q)^2 - |q|^2> + O(xi)`.

**This is what replaces the read U-A.** U-A (note 52 §1, §3, §4) additionally gives the `p^12` *size* of
the normal-form remainder, which §5 does not use. Its **structural** content — `U = p^6 xi^3 u` with `u`
analytic through `xi = 0` — is (4.1)–(4.2) here: base divisibility is the elementary monopole/dipole
cancellation, and the pipeline of note-52 operations (bracket, inner average `A`, generator `chi`, Lie
pullback `P_v`, halving recursion) preserves the class `W_3 = {F = xi^3 f}` by the proved weight-class
leaf [h4-k3-twist-ext-poisson-weight-class](h4-k3-twist-ext-poisson-weight-class.md) §2–12 and
[h4-k3-twist-centred-twist-c8](h4-k3-twist-centred-twist-c8.md) §2–3 (its tensor is *derived* there) — no
operation manufactures `xi^{-1}`. The fixed-tube `C^r` bounds on smaller tubes are the self-contained
`NF-MAJORANT` of [h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md), and the `C^9` of
`u` in `(t,z)` is the slow flow (SLOW, §8). **Dependency, stated plainly:** that these two sibling leaves
hold is taken from *reading* them, not proved here; both are marked "proved; not strictly closed", and
neither is recycled as a machine check in this leaf's program. So `U-A` and `ROOT` are no longer
*independent* reads (nothing here needs the exceptional `p^12` accuracy, only the `xi^3` structure), but
the `xi^3` structure is proved here only *given* those two siblings. It is not a free standing input and
it is not an unconditional proof.

## 5. The regularity: the exact change of variable, the corrected prefactor, no `1/W`

**5.1 Change of variable.** Parametrize the outer orbit by eccentric anomaly `E`, with
`R = a(1 - e cos E)`, `dt = (1 - e cos E) dE/n`, `W = 1 + e cos psi = (1 - e^2)/(1 - e cos E)`. The two
exact Kepler relations

    dE/d psi = (1 - e^2)^{1/2}/W,   1 - e cos E = (1 - e^2)/W                                       (5.1)

hold (`Kepler`, textbook; `n = (2 p^2 D/rho)^{3/2}/K`). Substituting the `E`-form of `U dt =
p^6 (1 - e^2)^3 u dE /(q0^3 n (1 - e cos E)^2)` and using (5.1), the powers of `(1 - e^2)` cancel
**exactly**:

    (1 - e^2)^3 /(1 - e cos E)^2 . dE/d psi = (1 - e^2)^{3/2} W,                                     (5.2)

so `U dt = p^6 (1 - e^2)^{3/2} W u /(q0^3 n) d psi`, with `W` a bounded multiplicative factor and a fixed
`psi`-interval: no `(1 - e cos E)^{-2}` and no `1/W` (chem
`the_kepler_change_of_variable_removes_the_squared_denominator`).

**5.2 The prefactor (corrected).** `(1 - e^2)^{3/2}/n = q0^{3/2}/(p^3 K^{1/2})`
(chem `the_d_cancellation_gives_the_q0_three_halves_power`). Hence

    U dt = p^3 W u /(K^{1/2} q0^{3/2}) d psi,   and   delta Phi = -(p^3/(2 pi rho K^{1/2} q0^{3/2})) int_0^{2 pi} W u d psi.  (5.3)

The prefactor carries `q0^{-3/2}`, **not** `q0^{-3}`: the previous pass's form is the *square* of the
correct power (chem `the_corrected_prefactor_carries_q0_to_the_three_halves_not_the_cube`; the float check
§10 confirms `q0^{3/2}` and not `q0^3`). Since `q0 = 1 + O(p)` (CHART), `q0^{3/2}` is bounded above and
below, so this changes no order count; it is a normalisation fix.

**5.3 `Wred` is `C^9` and `d`-free, no `1/W`.** Set `s := -(1/(2 pi rho K^{1/2} q0^{3/2})) int_0^{2 pi}
W u(W/q0) d psi`, so `delta Phi = p^3 s`. In (5.3) the integration is over the fixed interval
`psi in [0, 2 pi]`, and the integrand

    g(psi; t, z) := W(psi) u(psi; t, z),   W(psi) = 1 + e(t) cos psi

is smooth in `psi`, jointly `C^9` in `(t, z)` (SLOW, §8), with `|W| <= 2`, `|u| <= C`:
`|s| <= 2C/(2 pi rho K^{1/2} q0^{3/2}) = O(1)`, `d`-free (`rho` is a fixed mass constant, so leaving it
in or out changes no order; it is kept here) (chem `the_clean_remainder_is_bounded`). If `u = u_0 + u_1 xi +
...` then `W u = q0 xi (u_0 + u_1 xi + ...) = q0 u_0 xi + q0 u_1 xi^2 + ...`, a polynomial in `xi` with
**no `xi^{-1}`**, vanishing at `xi = 0` (`W = 0`): the integrand is smooth through the apocentre (chem
`the_integrand_has_no_one_over_w`, `the_apocentre_value_of_the_integrand_is_zero`). Differentiating in
`(t, z)` at fixed `psi` (the limits are fixed, so no endpoint derivative enters there),

    d_t g = (cos psi)(d_t e)[u + W u'(xi)/q0] + W u_t - W^2 u'(xi)(d_t q0)/q0^2,

with `|d_t e| <= M` (`e = e0 + O(p^4)` and `d_t e0 = O(1)` since `e0 >= 1/2`), `|d_t q0| <= M`, `|u|,
|u'|, |u_t| <= C`, `|W| <= 2`: `|d_t g| <= 6 M C + 2 C + 4 C M = O(1)`, `d`-free (chem
`the_clean_remainder_has_d_free_derivatives`). **No step divides by `W`**: `W` occurs only as a bounded
multiplicative factor (and as `xi = W/q0`, the argument of the analytic `u`), and `W u -> 0` as `W -> 0`.
Inductively the Leibniz rule through order nine gives `||s||_{C^9(t,z)} <= C_9`, free of `p` and `d`. A
`j`-derivative is `d` times a `t`-derivative (`d <= d0 <= 1`), so the `t`-bound is a `j`-bound (chem
`the_j_derivative_gains_at_most_a_power_of_d`).

**5.4 The anomaly cycle versus the circuit.** (5.3) integrates over one full `psi`-cycle; the circuit
advances `psi` by `2 pi - Delta phi`, `Delta phi = O(p^4)` the apsidal advance with `C^8` bounds (SLOW).
The closed-cycle integral is independent of the starting `psi` (periodicity); the length defect
`Delta phi = O(p^4)` and its `(t,z)`-derivative `O(p^4)` change `s` by `O(p^4)` and `d_t s` by `O(p^4)`,
so they change `delta Phi = p^3 s` by `O(p^7)` and its `eps`-derivative by `O(p^7) O(p^-2) = O(p^5) =
O(p^8 d^{3/2}) <= O(p^4)` relative — below the stated order. This proves §5.3 and the no-`1/W` clause.

## 6. Every `d`-dependent derivative (N185-3, N185-4, frame, chart)

* **N185-3 (SLOW).** The slow state at fixed `psi` is `C^9` in `(t,z)` with `p`- and `d`-free bounds
  through `xi = 0`; this is what makes `u(psi; t, z)` jointly `C^9`. Read (§8).
* **N185-4 (ROOT) not needed here.** This pass uses only `e = e0 + O(p^4)` with `e0 = sqrt(1 - 2 q0
  D/(rho K))`, `e0 >= 1/2`, and `d_t e0 = O(1)` — the elementary part. The full all-orders root
  `e = e0 + p^4 W^3 g` of [r3-k3-twist-N185-4-all-orders](r3-k3-twist-N185-4-all-orders.md) refines the
  size, which no step of §5 needs.
* **Frame and chart terms.** The frame `(f, g, m)`, the spin cosine `c = sigma p + p^2 v`, and the chart
  change enter only through `u` (they deform `Psi`) and through `W`; `d psi/d chi = 1 + O(p^4)` with the
  frame and apsidal terms cancelling in `psi` (note 185 §3; the frame one-form contributes relative
  `p^7 d^{3/2} <= p^4`, [h4-k3-twist-scaled-two-point-action](h4-k3-twist-scaled-two-point-action.md)
  §5). Neither adds a `p^3` or a `p^4/d`.
* **Every `d`-derivative.** `d` enters only through `t = d j` (in `e0`, `D`, `q0`) and through the floor
  `W_f >= c d` in relative form; `d_j^k = d^k d_t^k` with `d <= 1`. The outer Kepler action's
  `j`-derivative is the **only** `d`-singular piece, and it is closed form (`T_K`, `Phi_K`) and removed.
  No operation produces `xi^{-1}` (chem `the_j_derivative_gains_at_most_a_power_of_d`).

## 7. `T` and `Delta lambda` off one generating function; the decision

`T = d Phi_out/d eps = T_K + d(delta Phi)/d eps` (Jacobi, JACOBI-HJ), so with `delta Phi = p^3 s`,

    T = T_K(1 + R),   R = p^3 (ds/d eps)/T_K,   ds/d eps = (dt/d eps) d_t s = O(p^-2),   T_K^{-1} = O(p^3 d^{3/2}),
    R = O(p^4 d^{3/2}) <= O(p^4),                                                                     (7.1)

with `d`-free `C^8(j,z)` bounds (each `j`-derivative is `d` times a `t`-derivative, chem
`the_relative_error_against_the_exact_kepler_scale_is_p4`). This is `(CS1)` in the centred chart.
Likewise `Delta lambda = T/I^3 + delta lambda` with `delta lambda = int_0^T (dU/dI) dt`; `dU/dI = p^6
xi^3 h` with `h` `C^9`-bounded and `d`-free (note 185 §4: "the instantaneous longitude rate in turns is
`1/(2 pi I^3) + O(p^6 xi^3)`"), so `delta lambda = O(p^6) T` and
`delta lambda/Delta lambda = O(p^6) <= O(p^4)`; hence
`p^3 omega = (K/I^3)(rho/(2D))^{3/2}(1 + O(p^4))`, `(CS1')`.

**The decision.** `T` and `Wred` are scalars on the **centred** section `(t, z)`, and `s` is `C^9`
`d`-free, so the differentiated error is `O(p^4)` with constants free of `p` and `d`, for every
`0 < d <= d0`. The **physical** chart reads the same orbit at `t_B = D_B`; the exact shift `D_B - D = p^4 Theta`
([h4-k3-twist-exact-shift-and-theta](h4-k3-twist-exact-shift-and-theta.md) (2.2) and its `Theta`
definition; note 185 (2) supplies only `D(t) = -rho B_phys/p^2 + O(p^4 xi^3)`, and the `Theta`
notation is that sibling leaf's) gives `x = p^4 Theta/D ~ p^4/d`, and the twist responds through
`(1 + x)^{3/2}`, squeezed by `1 + (3/2)x <= (1+x)^{3/2} <= 1 + (3/2)x + (3/8)x^2` (chem
`the_physical_chart_squeeze_lower/upper`). So the physical error is `O(p^4/d)` — attained, but a chart
artefact, vacuous below `d < p^4 theta_m/12`. Against the benchmark `Omega_0(t) = K(rho/(2t))^{3/2}` the
same centred error acquires the exact scalar `c(t) = I_inf^{3/2}(1 + p^2 t/(2 I_inf))^{-3/2}`, whose
`j`-log-derivative is `O(p^2 d)`; that is exactly `Phi_K/(T_K/I^2) = I^2 f = 2 p^2 D I^2/rho = O(p^2 d)`
(chem `the_outer_kepler_action_is_p2_d_relative_to_the_winding`), i.e. the round-2 `O(p^4 + p^2 d)` is a
**reference** artefact. **Verdict: `O(p^4)` centred; the `O(p^4/d)` is the physical chart; the
`O(p^4 + p^2 d)` is a reference artefact.**

## 8. Sources, reads, and joins

Read/quoted status is stated for each. No program checks the joins below.

* **Note 185** sections 1 to 6, (1) to (6). **Read in full.** Supplies SLOW, CHART, the energy relation,
  the root (used only as read), the centred twist (5) and the exponential comparison (6). Its (1) is now
  *reduced* by §4 (only its `xi^3` structure is used, and that is proved).
* **Note 52** sections 1 to 4. **Read.** Section 1 (the chart, the tensor, `t^3` divisibility, the
  averaging) and section 4 ("extracted from a uniform bound at constant cost"). **This leaf's §4 does not
  rest on note 52's claims**: the tensor and the weight class are *derived* in
  [h4-k3-twist-ext-poisson-weight-class](h4-k3-twist-ext-poisson-weight-class.md) §2–12 and
  [h4-k3-twist-centred-twist-c8](h4-k3-twist-centred-twist-c8.md) §2–3, and the fixed-tube `C^r` bounds
  are the self-contained `NF-MAJORANT` of
  [h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md) (both siblings "proved; not
  strictly closed"). Only the `p^12` *size* the note gives is left unused.
* **Note 95 §1** (the potential `Psi`, `A`, `B`, `h`) and **note 183 §1–2** (the chart, `W = 1 + A.N`,
  `R = Q/W`, `q0`, the frame): **read**, used only through SLOW/CHART.
* **Sibling leaves read in full**: [h4-k3-twist-scaled-two-point-action](h4-k3-twist-scaled-two-point-action.md),
  [h4-k3-twist-action-asymptotic-return](h4-k3-twist-action-asymptotic-return.md),
  [h4-k3-twist-kepler-factoring](h4-k3-twist-kepler-factoring.md),
  [h4-k3-twist-first-variation-boundary](h4-k3-twist-first-variation-boundary.md),
  [h4-k3-twist-ext-poisson-weight-class](h4-k3-twist-ext-poisson-weight-class.md),
  [h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md),
  [r3-k3-twist-N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md),
  [r3-k3-twist-N185-4-all-orders](r3-k3-twist-N185-4-all-orders.md),
  [r3-k3-twist-chart-split](r3-k3-twist-chart-split.md). Their statements are the neighbours this leaf
  reaches; only the named reads below are used as inputs.

**Named sorries** (listed by `--sorries`):

* **SLOW** (read, note 185 §3 / the N185-3 leaf): the F-free slow state at fixed `psi` is `C^9` in
  `(t,z)` with `p`- and `d`-free bounds through `xi = 0`, and the apsidal advance is `Delta phi = O(p^4)`
  with `C^8` bounds. Its own reads are note 185 (1), CHART, RATES, KIN and a hand `FLOW`.
* **CHART** (read, note 185 §3 / note 183 §2, derived in the centred-twist leaf §4): `q0 = p^2 H^2/K`
  and the frame `(f, g, m)` are smooth in the slow state while `|c| <= 1/2`; `q0 = 1 + O(p)`, so
  `q0^{3/2}` is bounded above and below.
* **JACOBI-HJ** (standard Hamilton-Jacobi, hand): `Phi_out = int V.dY` solves the Hamilton-Jacobi
  equation on the energy shell, `S_R = p_R`; `T = d Phi_out/d eps` (Jacobi); the first-order action shift
  is `delta Phi = -(1/2 pi rho) int_0^T U dt` with a `p^4`-relative second-order correction; the apsidal
  fold of one position-space revolution is repaired in Delaunay variables by the inverse function theorem.
  The first variation is written out in
  [h4-k3-twist-first-variation-boundary](h4-k3-twist-first-variation-boundary.md) §2 and
  [h4-k3-twist-scaled-two-point-action](h4-k3-twist-scaled-two-point-action.md) §2; the Delaunay fold is
  not written out here.

**Joins made only by reading**, beyond the named reads: the account of the inner average `<.>` as the
Kepler circle action at fixed outer state (note 52 §1–2); the weight-class preservation
(ext-poisson-weight-class §2–12, itself "proved; not strictly closed"); `NF-MAJORANT`
(fixed-tube-majorant, itself "proved; not strictly closed"). These last two are the pivot's
dependencies (§4); they are not free inputs, and neither is machine-checked here. **Textbook, not looked
up this pass:** the Poincare-Cartan first variation and Jacobi's theorem; differentiation under an
integral sign in its parameters with a uniform bound through order nine; Faa di Bruno; the Kepler
eccentric/true-anomaly relations (5.1) and the closed-form Kepler actions. **No paper is used.** The
float check of §10 is evidence, not proof.

## 9. Status table

| Item | Status |
| --- | --- |
| Literal `sigma - 2 pi I` is `d`-singular (§2) | **REFUTED**, two magnitudes (chem); parent consequence stated |
| Circuit action splits exactly as `sigma = I Delta lambda + Phi_K + delta Phi` (§3) | proved (chem, sibling leaves) |
| `Psi`'s monopole cancels, dipole cancels exactly, quadrupole survives (§4) | **proved here** (chem), elementary |
| `U = p^6 xi^3 u`, `u` analytic, no `xi^{-1}` (§4) | **proved here**, given the weight-class preservation and the fixed-tube majorant (both proved in siblings, both "proved; not strictly closed") |
| Exact Kepler change of variable (5.2); `D`-cancellation (5.2) | proved here (chem) |
| Tidal prefactor `q0^{-3/2}` (correcting the pass's `q0^{-3}`) (§5.2) | **proved here** (chem) + float check |
| `delta Phi = p^3 s`, `s` `C^9` `d`-free, no `1/W` (§5) | **proved here**, given SLOW + CHART |
| `T = T_K(1+O(p^4))`, `p^3 omega = (K/I^3)(rho/(2D))^{3/2}(1+O(p^4))` centred (§7) | proved here (chem), given §5 |
| Two-chart shift and squeeze (§7) | proved here (chem) |
| SLOW, CHART, JACOBI-HJ | **read / standard**, not rederived |

**Where this could still fail.** The residual analytic inputs are **SLOW** (the slow flow's `C^9`
`d`-free smoothness through `xi = 0`) and the hand **JACOBI-HJ** package (first variation, Delaunay fold);
JACOBI-HJ contains one genuinely **unwritten** step — the Delaunay fold repair of one position-space
revolution — so it is an open reduction, not only a read. The *pivot* itself — the absence of a `xi^{-1}`
and hence of any `1/W` — no longer rests on a read of note 52: it is the elementary dipole cancellation of
§4 (chem), and the preservation of the `xi^3` class under note-52's operations is proved in the
weight-class leaf. But that pivot proof depends on two sibling leaves, and **both are "proved; not
strictly closed"**: so the pivot is proved relative to them, not absolutely. What remains genuinely
unshown is the Delaunay fold repair, the slow-flow estimate, and the strict closure of the two
pivot siblings; and no second agent has checked the whole argument.

**Strict closure: no.** Three open reads (SLOW, CHART, JACOBI-HJ, the last with an unwritten Delaunay
fold), the two pivot siblings ("proved; not strictly closed"), and the textbook calculus all remain.
**No H node is closed by this leaf.** What it adds over the previous pass: the pivot's load-bearing
structure is proved (elementary dipole cancellation plus the proved weight class) instead of read, so
`U-A` is no longer an independent read; the exact integral form is corrected; and the `O(p^4)` centred
verdict is given with its derivative bookkeeping. It is still **proved-conditional** and should be parked
until the two pivot siblings and SLOW/CHART/JACOBI-HJ close and an independent agent rechecks the chain.

## 10. Checks run

```
uv run chemlean three_bodies/leaves/h4-k3-twist-hj-action-regularity.chem.py
  -> h4-k3-twist-hj-action-regularity: scalar checks ran
  -> not finished (27 theorems; resting 3 on sorry, 19 on assumptions)   [exit 0, no theorem fails]

uv run chemlean --sorries three_bodies/leaves/h4-k3-twist-hj-action-regularity.chem.py
  -> not finished (27 theorems; resting 3 on sorry, 19 on assumptions)   [exit 0]
     ... input_slow_the_slow_state_is_c9_through_xi_zero
     ... input_chart_q0_and_the_frame_are_smooth
     ... input_jacobi_hj
```

Repair of check strength (this pass). Six checks that an independent review found vacuous or partly
tautological now check the stated content rather than restating a hypothesis: `the_monopole_...` checks the
coefficient `(alpha+beta-1)/R = 0`; `the_dipole_...` carries the offsets `+beta q` and `-alpha q` (with
`q`) and contrasts the same-sign value `2 alpha beta q`; `the_quadrupole_...` checks
`alpha beta^2 + beta alpha^2 = alpha beta` under `alpha+beta = 1` (false without it);
`the_leading_surviving_...` checks `c0 = alpha+beta-1 = 0` and `c1 = alpha beta - beta alpha = 0`;
`the_corrected_kepler_action_derivative_...` checks the chain-rule coefficient `(-1/2)(-2) = 1` (it was
`show(x == x)`); `the_apocentre_...` checks the polynomial factor `q0 xi (u0+u1 xi) = 0` at `xi = 0` (it
was `show(0 * 1 == 0)`). No theorem was weakened or removed; these are the same claims checked properly.

Float check (**evidence only, not proof**). (a) The tidal prefactor: with `p = 1/10`, `K = 2`, `q0 =
13/10`, `H^2 = K q0/p^2`, `p^6 H^3/(K^2 q0^3) = 4.7706e-4` equals `p^3/(sqrt K q0^{3/2}) = 4.7706e-4`
(ratio `1.0000000000`), while `p^3/(sqrt K q0^3) = 3.2185e-4` (ratio `1.4822 = q0^{3/2}`) — so the
correct power is `q0^{3/2}`, confirming §5.2. (b) The no-`1/W`/pivot dichotomy in the `psi` clock:
`int_0^{2 pi} W^3 d psi = 2 pi(1 + 3e^2/2)` and its `e`-derivative stay `O(1)` as `e -> 1`
(`15.7078`, `-18.849`), whereas `int_0^{2 pi} d psi/W = 2 pi(1 - e^2)^{-1/2}` grows like `d^{-1/2}`
(`44.5`, `140.5`, `444.3`, `1405` at `1 - e = 10^{-2},...,10^{-5}`) — so a bare `1/xi` (a surviving
dipole) would indeed be `d`-singular. No float number is used as a proof. Only the two files of this leaf
were written; no round-1/2/3 leaf, no note and no chemlean source was edited; no commit. Full-repo
`ruff`/`pytest`/`general_theorem --sorries` belong to the final judge and were not run.
