# h4-k6-herman-i2-twist-error-decision: the centred twist error is `O(p^4)`, not `O(p^4/d)`

Leaf of **k6-herman** in [LEAF_B.md](../../LEAF_B.md), serving the I2 pivot of the twist core (k3)
and the H6/H64 interface. Kind: impossibility/decision. Program:
[h4-k6-herman-i2-twist-error-decision.chem.py](h4-k6-herman-i2-twist-error-decision.chem.py).

**Verdict: the centred twist error is `O(p^4)` with constants free of `p` and `d`; its sharp
centred order is `p^4`, not `p^4/d`.** (`O(p^4)` is the stronger statement: since `d <= d0`, it
also gives the weaker `O(p^4/d)` with a fixed constant. The point is that `p^4/d` is not attained
as a centred rate — the `p^4/d` is a physical-chart factor.) The `O(p^4 + p^2 d)` of round 2 is a
reference artefact of measuring against the
naive `Omega_0(t)`; the `O(p^4/d)` is the *physical* `t_B` chart, attained only for `d >= C p^4`
and vacuous on H6 below the floor `d < p^4 theta_m/12`, where the physical band sits at centred
`t < 0`. The decision turns on one point, now PROVED rather than read: **the relative correction to
the twist integrand is `W_f^{-2}` times `(1 + O(p^4))` with `d`-free constants, and no relative
correction carries a `W^{-1}`; the only negative power of `xi = W/q0` is the exact frozen clock
`W_f^{-2}` itself.**

**What this pass does that the previous ones did not.** Round 5 decided the question by *substituting
the read forms* `N185-3`, `N185-4`, `ETA_SMOOTH` into the integrand and checking no `1/W`. This pass
attacks the walls those reads stood on, and moves several to theorems:

* **The seed's `xi^3` order, and its preservation by the inner mean, are PROVED (§2).** So `U`'s
  role in the pole question — a `xi^3` (positive) factor — is a theorem given the seed, not a read.
  Note 52's `p^12` *accuracy* is a separate question, not needed for the pole, and is not claimed.
* **The two slow rates `KIN` and `RATES` are DERIVED from the seed (§3)**, not read. The tidal
  potential's gradient is `p^8 xi^4`, the torque `h_dot = Y x a_pert` is `p^6 xi^3`, the
  eccentricity-vector rate `dA/dt = O(p^7 xi^3)`, and after dividing by the clock the per-`chi` rates
  are `A' = p^4 xi`, `H' = p^3 xi`, `q0' = p^4 xi`. Round 5's `N185-3(b,c)` (the `q0`-drift and
  `dpsi/dchi - 1`) are the shadow of these.
* **`N185-4` is DERIVED (§5):** the energy-root deviation is `p^4 W^3 g` (the positive `W^3` is the
  seed `xi^3` in disguise), and the `q0`-drift deviation carries the factor `D = O(d)` **exactly**
  (algebra), which is the `d`-cancellation. The root is division-free.
* **The decision is restated as an order-of-`xi` theorem (§6)**, and the sharpness is exhibited
  (§8): the flip is that a `xi^{-1}` in any relative correction would produce `O(p^4/d)` and would
  break H64's twist below `d ~ p^4`.

The reads drop to three: the seed plus the exact identities give the `xi`-order of the
rates (§3) and of the energy root (§5), so `N185-3` and `N185-4` no longer stand as reads for the
order. Two reads still bear on the order — `U-A` (the averaging's corrections keep the `xi^3`
class, which is what rules out a `xi^{-1}` there) and `CHART` (used for the order bounds of §3);
`SLOW-C8` is needed for the `C^8` derivative uniformity of H6's later use. The Kepler mean, the
former fourth read, is now derived by hand in §4 from the program-checked half-power identity
(4.2). So the order rests on the seed, `U-A` and `CHART`; it no longer rests on note 185's asserted
rate, root or mean forms.

**Status: proved-conditional. Strict closure: no.** The order of the decision, the seed, the mean
preservation, the tidal rates, the energy root, the `d`-cancellation and the Kepler mean are proved
or shown. The named reads `U-A`, `CHART`, `SLOW-C8` remain. No float is used; no paper is quoted.

## Sources, and whether they were read

* [Note 185](../notes/185-b-shrinking-band.md) sections 1 to 5, equations (1) to (5). **Read**,
  taken as written. (1)-(2) the chart and `U`; section 3 the slow rows and the root (3)-(4);
  section 4 the twist derivation; (5) the centred twist this leaf *derives*, not reads.
* [Note 183](../notes/183-b-polar-torque.md) sections 1 and 2. **Read.** `H = |h|`, `Q = H^2/K`,
  `q0 = p^2 H^2/K`, `H = sqrt(K)/p + O(1)`, the frame `(f, g, m)`, `N = x f + y g`,
  `c = sigma p + O(p^2)`, `p^2 Q = 1 + O(p^2)`, `L = s + rho h` conserved. Used for CHART and the
  order counts of section 3.
* [Note 52](../notes/52-b-averaging.md) sections 1 and 4. **Read.** The exterior chart and its tensor
  `{t, f zeta} = -eps t^2 e`, `{e, f zeta} = eps t (delta - e e)` (s.1); the averaging operations
  `A, chi, P_v` and the halving recursion (s.2-s.3); the divisibility `t^3` statement and the argument
  `the coefficient on d/dt is O(t^2)`, so brackets preserve `t^3` (s.4). This is the read `U-A`,
  scoped to the *class* preservation.
* [Note 95](../notes/95-b-forced-pair.md) section 1. **Read.** `Psi`, `alpha, beta, nu, gamma, rho`, and
  the LRL definition `A = V x h/K - N`.
* [r3-k3-twist-chart-split](r3-k3-twist-chart-split.md), [r3-k3-twist-N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md),
  [r3-k3-twist-N185-4-all-orders](r3-k3-twist-N185-4-all-orders.md), [r3-k3-twist-shift-order-p4](r3-k3-twist-shift-order-p4.md).
  **Read in full.** The chart split, the smooth slow flow, the energy root, and the exact
  `I_1`-cancellation; this leaf reproduces their order content from the seed and names what remains.
* [h4-k3-twist-exact-shift-and-theta](h4-k3-twist-exact-shift-and-theta.md). **Read in full.** Its
  section 6 gives the eccentric-anomaly pole argument; this leaf uses it.
* No paper is used. No float run is made.

## 0. Notation

Units of notes 95, 183, 185. `0 < p < p0`, `|E + 1/2| <= eta p^2`. The band is `d <= t <= 6d`,
`j = t/d`, `0 < d <= d0`; the section is near periapsis (`theta = 0`, `phi` near `0`) or opposition
(`theta = pi`, `phi` near `pi`); in both `x = cos theta = +-1`.

* `I_inf = (-2E)^(-1/2)`, `I = I_inf + p^2 t`, `D(t) = t(I + I_inf)/(2 I^2 I_inf^2) = d j g(j)`.
* `D_B = -rho B_phys/p^2`, `B_phys = |V|^2/2 - K/R`; `Theta := (D_B - D)/p^4`.
* `P(D) = K I^-3 (rho/(2D))^(3/2)`, `Omega_0(s) = K (rho/(2s))^(3/2)`, `c(t) = P(D(t))/Omega_0(t)`.
* `q0 = p^2 H^2/K`, `xi = W/q0`, `W = 1 + e cos psi`, `psi = theta - phi`, `e = |A|`,
  `e0^2 = 1 - 2 q0 D/(rho K)`, `e_f^2 = 1 - 2 q_f D/(rho K)` (frozen `q_f` at entry), `W_f = 1 + e_f cos psi`.
* `E` is the eccentric anomaly; `T` the section return time, `omega` the inner mean-longitude
  increment in turns.

## 1. The statement, and the decision

**Theorem (given U-A, CHART, SLOW-C8).** There are mass-only `p0, d0, C` such that for
every `0 < p < p0` and every `0 < d <= d0`:

1. **(centred, exact main term)** `p^3 omega = P(D(t)) (1 + r)`, `||r||_{C^8(j,z)} <= C p^4`, with `C`
   free of `p` and `d`. This is note 185 (5); its order is derived in sections 2 to 6, its `C^8`
   uniformity is the read `SLOW-C8`.
2. **(against the naive reference)** `P(D(t)) = c(t) Omega_0(t)`, `c(t) = 1 + O(p^2(d + eta))` in
   value and `d_j c = O(p^2 d)`; so `p^3 omega = Omega_0(t)(1 + O(p^4 + p^2(d + eta)))` in value and
   `O(p^4 + p^2 d)` differentiated.
3. **(physical chart)** `p^3 omega = P(D_B)(1 + x)^(3/2)(1 + r)`, `x = p^4 Theta/D`, comparable to
   `p^4/d`; the relative error over `P(D_B)` is `(1+x)^(3/2) - 1`, leading term
   `(3/2) nu p^4 W0^3/(1 - e^2)`, attained.
4. **(floor)** For `d < p^4 theta_m/12` (with `M p^3 <= theta_m/2`) every point of the physical band
   `{d <= t_B <= 6d}` has centred `t < 0`, disjoint from H6's band `{t in [d, 6d]}`.

**The decision (§6).** The *centred* error (item 1) is `O(p^4)` — there is no `O(p^4/d)`. The
`O(p^4 + p^2 d)` (item 2) is item 1 expanded against `Omega_0(t)`; on `d <= p^2` it gives
`p^2 d <= p^4`, on `p^2 < d <= d0` it is `O(p^2 d)`, larger than `p^4`. The `O(p^4/d)` (item 3) is
the physical chart, valid on H6 only for `d >= C p^4`; below the floor (item 4) the physical band is
not on H6 at all. Hence the twist used by H64 — the centred one — is `O(p^4)` with `d`-free
constants for every `d` down to `exp(-a/p^3)`.

## 2. The seed, and `U`'s `xi^3` order (proved)

The third body sits at `Y = R e`; the two inner bodies are at `-beta q` (mass `m1`) and
`+alpha q` (mass `m2`), `alpha + beta = 1`. The bare weighted potential is

    Psi = lambda [ alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R ].

With `e = Y/R` and `w = q/R`, `Psi = (lambda/R)[G(w, e) - 1]` and `G = alpha/|e + beta w| +
beta/|e - alpha w|`. Expanding in `w`, the `w^n` coefficient of `G` is `c_n = alpha beta^n +
beta (-alpha)^n`, so `c_0 = 1` (subtracted), `c_1 = 0` (dipole), `c_2 = nu` (`the_monopole...`,
`the_dipole...`, `the_quadrupole...`, `the_vanishing_linear...`). Hence `G - 1 = w^2(analytic)` and,
with `w = q p^2 xi` and `(1/R)^3 = p^6 xi^3` (`an_inverse_distance_cubed...`),

    Psi = lambda r^2/R^3 h(q/R, e) = p^6 xi^3 (lambda r^2 h) = p^6 xi^3 u,   U = -f Psi = p^6 xi^3 u,  (2.1)

`u = -f lambda r^2 h` analytic through `xi = 0` (`the_seed_potential_is_xi_cubed_times_analytic`).
This is BASE-DIV, **proved**: the positive `xi^3` is the pair's zero monopole and zero dipole.

**The mean preserves the order (proved, new).** The inner mean is a linear combination with weights
`A, B`; for `f_i = xi^3 g_i` with `g_i` free of the mean variable,

    A f_1 + B f_2 = xi^3 (A g_1 + B g_2)   (`the_mean_of_a_xi_cubed_function_stays_xi_cubed`).

So the mean `<Psi>` of the seed is `xi^3` times the mean of an analytic function: **the averaged
potential `U = -<Psi>` is `xi^3` times an analytic function, with no negative power of `xi`, as a
theorem** — the seed plus linearity, not a read. The *corrections* to `U` from the canonical change
retain the class `xi^3` (`U-A`, note 52 s.4); this is the one part of `U`'s order that stays read.
The `p^12` accuracy of the averaging (note 185 (1)) is not needed and is not claimed.

## 3. The tidal rates, derived from the seed

Write `xi = 1/(p^2 R)`. Differentiating `U = p^6 xi^3 u` in `Y` uses `d_R xi = -xi/R`, giving
`1/R = p^2 xi` and

    d_R U = -3 p^6 xi^3 (1/R) u + p^6 xi^3 (d_R u) = -3 p^8 xi^4 u + p^8 xi^4 (.),   (3.1)

so the perturbation gradient `a_pert = -grad_Y U` is `O(p^8 xi^4)`
(`the_outer_energy_gradient_is_p_to_the_eighth_xi_to_the_fourth`). The torque is `h_dot = Y x a_pert`,
with `|Y| = 1/(p^2 xi)`, so `|h_dot| = p^8 xi^4/(p^2 xi) = p^6 xi^3`
(`the_tidal_torque_is_p_to_the_sixth_xi_cubed`) — the read `RATES`' `dh/dtime = O(M xi^3)`, `M = p^6`.

The outer eccentricity vector is the LRL vector `A = V x h/K - Y/R`. Its Kepler part is conserved: a
short vector identity gives `-(Y/R) x h/R^2 - d(Y/R)/dt = 0`, so

    dA/dt = (a_pert x h + V x h_dot)/K.

Here `|a_pert x h| = p^8 xi^4 . O(1/p) = O(p^7 xi^4)` (since `|h| = H = O(1/p)`) and
`|V x h_dot| = O(p) . p^6 xi^3 = O(p^7 xi^3)`, so `dA/dt = O(p^7 xi^3)`
(`the_eccentricity_vector_rate_is_at_most_p_to_the_seventh_xi_cubed`). Dividing by the clock
`dchi/dt = sqrt(K q0) p^3 xi^2` (`the_per_chi_rates_are_p4_xi_and_p3_xi`):

    A' = O(p^4 xi),    H' = O(p^3 xi).                                               (3.2)

The angle `phi = arg(X + i Y1)` has, with `X' = p^4 g_X + Omega Y1`, `Y1' = p^4 g_Y - Omega X`,

    phi' = p^4 (X g_Y - Y1 g_X)/e^2 - Omega =: a - Omega,   a = O(p^4 xi)/e = O(p^4 xi),  (3.3)

and `theta' = 1 - Omega + kappa`. Hence **`psi' = theta' - phi' = 1 - a + kappa` with `Omega`
cancelling exactly**, so

    dpsi/dchi - 1 = -a + kappa = O(p^4 xi) + O(p^10 xi^2) = O(p^4 xi).               (3.4)

The `kappa` here is the canonical-velocity correction of the N185-3 leaf, `kappa = p^10 xi^2` times
a bounded factor (from `U-A`), so `O(p^10 xi^2) <= O(p^4 xi)` since `p^6 xi <= 4`. Note that `U-A`
is what enters through `kappa`, so row 1 of §6 is not read-free of `U-A`.

This is the read `KIN` (note 185 s.3's `dpsi/dchi = 1 + O(p^4)`, here sharper: the correction carries
a **positive** `xi`). Finally `q0 = p^2 H^2/K`, so `q0' = 2 p^2 H H'/K = O(p^2 . (1/p) . p^3 xi) =
O(p^4 xi)` per `chi`, and over a circuit

    q0 - q_f = O(p^4)   (`the_q0_drift_is_p_to_the_fourth`).                         (3.5)

This is the read `RATES`. The bounds (3.2)-(3.5) use only (3.1), the exact LRL identity, and the
bounded chart quantities of `CHART`; no rate table is read.

## 4. Exact identities: the eccentric anomaly, the clock, the Kepler mean

With `E` the eccentric anomaly of the outer Kepler ellipse, `cos psi (1 - e cos E) = cos E - e`, so

    W (1 - e cos E) = 1 - e^2,   i.e.   1/W = (1 - e cos E)/(1 - e^2)                (4.1)
    (`the_eccentric_anomaly_factorises_one_over_w`),

`the numerator `1 - e cos E in [1-e, 1+e]` bounded (`the_regularised_clock_is_between_one_minus_e...`),
the only degenerate factor the **scalar** `1 - e^2 = 2 q0 D/(rho K) = O(d)`. So `1/W` has no pole in
`E`, and every **nonnegative** power of `xi` is bounded, free of `d`; the sole small denominator is a
**negative** power `xi^{-1} = q0/W <= 2/(1-e^2) = O(1/d)`
(`the_inverse_weight_is_at_most_two_over_one_minus_e_squared`). A `xi^{-1}` pole **is exactly** the
`O(p^4/d)` reading (`a_negative_power_of_xi_is_exactly_what_would_give_p4_over_d`).

The clock integrand: `dpsi/dE = s2/(1 - e cos E)`, `s2^2 = 1-e^2`, so

    W^-2 (dpsi/dE) = (1 - e cos E)/(1 - e^2)^(3/2)                                    (4.2)
    (`the_clock_integrand_has_only_the_half_power_degeneracy`),

a bounded trigonometric polynomial over the scalar `(1-e^2)^(3/2)`. **The Kepler mean follows from
(4.2) by integrating in `E`** (a hand step, no source): with `e = e_f`, `W_f = (1-e_f^2)/(1-e_f cos E)`
by (4.1), so `W_f^-2 (dpsi/dE) = (1 - e_f cos E)/(1-e_f^2)^(3/2)` by (4.2). The period in `E` is `2 pi`
and `int_0^(2 pi) (1 - e_f cos E) dE = 2 pi` (the cosine integrates to zero). Hence

    int_0^(2 pi) W_f^-2 dpsi = 2 pi (1 - e_f^2)^(-3/2),   mean(1/W_f^2) = (1 - e_f^2)^(-3/2).

Only `int_0^(2 pi) cos E dE = 0` is used. The algebra of the main term is checked separately
(`the_kepler_mean_algebra`, `the_kepler_mean_main_term...`); this replaces the former read `KEP-mean`
with a shown line. With `q^(3/2)/(sqrt(K)(1-e^2)^(3/2)) = P(D)`, the frozen main term of the twist is
exactly `P(D)`.

## 5. The energy root and the `d`-cancellation

Note 185 (3): `e^2 = 1 - 2 q0 D/(rho K) - 2 q0 (U+F)/(rho K p^2)`. With `U = p^6 xi^3 u =
p^6 W^3 u/q0^3` (2.1) and `1 - e_0^2 := 2 q0 D/(rho K)`,

    e^2 - e0^2 = -2 q0 U/(rho K p^2) = -2 p^4 W^3 u/(rho K q0^2),
    e - e0 = p^4 W^3 g,   g = -2 u/(rho K q0^2 (e + e0))                             (5.1)
    (`the_seed_substitution`, `the_energy_root_gives_the_w_cubed_deviation`).

The factor `W^3` is the seed `xi^3` in disguise: a **positive** power, so `e - e0` vanishes as
`W -> 0`, and `(e-e0)/W_f` is bounded (`the_w_cubed_deviation_over_w_f_is_bounded`), using `W <= C W_f`
(h63 s.3a). The root equation is division-free: with `d1 = e - e0`, `d1(2 e0 + d1) = -2 p^4 W^3 u/(rho K q0^2)`,
and `2 e0 + d1 >= 3/2` near `e = 1`, so the implicit-function theorem gives a `C^8` root with
`p`/`d`-free bounds. This is `N185-4`, **derived**.

**The `d`-cancellation (exact algebra).** `e_f` and `e0` are read off the **same** section variable
`D = D(t)`, differing only in `q0` vs `q_f`:

    e0^2 - e_f^2 = 2 (q0 - q_f) D/(rho K),   so   e0 - e_f = 2 (q0 - q_f) D/(rho K (e0 + e_f))  (5.2)
    (`the_q0_drift_deviation_carries_the_distance_factor_exactly`).

The factor `D = O(d)` is **exact**, not read. With `W_f >= c d` (`the_distance_factor_bounds...`,
`the_drift_deviation_over_w_f_is_bounded`), `|e0 - e_f|/W_f <= C p^4 d/(c d) = O(p^4)`. **This is the
`d`-cancellation**: the numerator's `d` cancels the `1/W_f`.

## 6. The pole decision: the only negative power of `xi` is the exact clock

`p^3 omega` is `p^3` times the integral of the inner mean-longitude rate over a circuit. In the frame
attached to the spins the rate in turns is `1/(2 pi I^3) + p^6 xi^3 g_l` (a *positive* power of `xi`,
N185-3(d)). The time element is `p^3 dt = dchi/(sqrt(K q0) xi^2)` and `dpsi = (1 + O(p^4 xi)) dchi`
(3.4), so, writing everything as a **relative** correction to the frozen main integrand `W_f^-2`:

    p^3 omega = (q_f^{3/2}/(2 pi I^3 sqrt K)) int_0^{2 pi} W_f^-2 (1 + eps(psi)) dpsi + O(p^6),   (6.1)

and the relative corrections `eps` are:

| # | Source | `eps` at fixed `psi` | `xi`-order |
| --- | --- | --- | --- |
| 1 | `dpsi/dchi - 1 = O(p^4 xi)` (3.4) | `O(p^4 xi)` | `+1` |
| 2 | `q0 -> q_f`, `q0 - q_f = O(p^4)` (3.5) | `O(p^4)` | `0` |
| 3 | `W -> W_f`: `e - e0 = p^4 W^3 g` | `O(p^4 W^3/W_f) = O(p^4)` | `>= 0` |
| 4 | `W -> W_f`: `e0 - e_f` (5.2), divided by `W_f >= c d` | `O(p^4)` | `0` |
| 5 | the rate correction `p^6 xi^3` | `O(p^6 xi^3)` | `+3` |

Rows 1 to 5 are `O(p^4) . xi^{>= 0}` at fixed `psi`
(`no_correction_carries_a_negative_power_of_xi`, `the_rate_correction_is_a_positive_power_of_w`,
`the_twist_integrand_deviation_is_p4`). With `q0 >= 1/2` and `W <= 2` the outer variable `xi = W/q0`
lies in `(0, 4]`, so `xi^{>= 0}` is bounded by a `d`-free constant. **The only negative power of
`xi` in (6.1) is the exact frozen clock `W_f^-2 = xi^{-2} q0^2`, whose circuit integral is the
classical `2 pi (1 - e_f^2)^{-3/2}` — the main term.** There is no `xi^{-1}` in any relative
correction and no `xi^{-3}` anywhere
(`the_clock_is_the_only_negative_power_of_xi`, `the_centred_error_is_order_p4_free_of_d`). The
intrinsic relative order is `O(p^4)`, `d`-free, for every `d` down to `exp(-a/p^3)`. This is (5)'s
order, **derived**.

The residue is the `C^8` **uniformity**: differentiating (6.1) in `(j, z)` at fixed absolute `psi`
costs, for `W_f^{-2}`, a factor `d_j W_f = O(d)` per derivative, so `d_j^8 W_f^{-2} = O(W_f^{-2})`
(relative `O(1)`); the subtlety is that the integrand is a function of `psi - psi_0` with `psi_0 =
psi_0(z)`, whose `z`-derivative would cost `d^{-1/2}` near apocentre unless the integration is over a
full period in absolute `psi` (note 185 s.4). That the differentiated reduced return field is `d`-free
`C^8` in `(t,z)` through `xi = 0` is the read `SLOW-C8`.

## 7. The physical chart, the floor, and the reference artefact

`P(D) = K I^{-3} (rho/(2D))^{3/2}`, `D_B = D + p^4 Theta`, so with `x = p^4 Theta/D` the twist ratio
is **exactly** `(1+x)^(3/2)` (`the_ratio_of_the_twists_is_exactly_one_plus_x_to_the_three_halves`):

    p^3 omega = P(D_B) (1 + x)^(3/2) (1 + r).                                        (7.1)

For `x >= 0` the squeeze `1 + (3/2)x <= (1+x)^(3/2) <= 1 + (3/2)x + (3/8)x^2` holds
(`the_exact_factor_is_squeezed_by_three_halves_x`). `Theta >= theta_m > 0`, `D in [c1 d, c2 d]`, so
`x ~ p^4/d` with leading coefficient `(3/2) nu p^4 W0^3/(1-e^2)`, positive and attained
(`the_attained_coefficient...`). This `O(p^4/d)` is a statement about the **physical** `t_B` chart.

**The floor.** For `d < p^4 theta_m/12` (with `M p^3 <= theta_m/2`), `t_B <= 6d` forces
`t = t_B - p^4 Theta - p^7 Theta1 < 0` (`below_the_floor_the_physical_band_has_negative_centred_t`,
`the_floor_condition_holds_for_d_below_a_fixed_multiple_of_p4`): below the floor the physical band is
disjoint from H6, so the physical `O(p^4/d)` is not attained on any H6 orbit. It is the wrong chart.

**The reference artefact.** The `p^2 d` of round 2 is the exact prefactor `c(t) = P(D(t))/Omega_0(t) =
I_inf^{3/2}(1 + p^2 t/(2 I_inf))^{-3/2} = 1 + O(p^2 (d + eta))`, with `d_j c = O(p^2 d)`. On `d <= p^2`
it gives `p^2 d <= p^4` (`below_p_squared_the_p2_d_term_is_below_p4`); on `p^2 < d <= d0` it is
`O(p^2 d)`. Either way it labels the reference, not an intrinsic loss: against the exact centred main
term `P(D(t))` the error is `O(p^4)`, `d`-free.

## 8. The precise obstruction, and the flip

The strategy carried an obstruction: *if* the centred error were `O(p^4/d)` below `d ~ p^4`, the twist
hypothesis (T) — a lower bound on `|omega'|` and an upper bound on the twist variations needed by the
invariant-circle theorem — would fail, the barrier would not reach `exp(-a/p^3)`, and H6's claim would
be false. The decision is the contrary, and the flip is exactly the `xi`-order statement:

* A relative correction carrying `xi^{-1} = q0/W`, with `W <= C d` at apocentre, gives a relative error
  `>= p^4 xi^{-1} >= p^4/(C d)` (`a_negative_power_of_xi_is_exactly_what_would_give_p4_over_d`).
  Section 6 shows no relative correction carries `xi^{-1}`.
* **The obstruction route does not fire.** The `O(p^4/d)` is the physical-chart factor `(1+x)^{3/2}-1`,
  valid only where the two bands are comparable (`d >= C p^4`) and vacuous below the floor (§7).

**Consequences for the parents.** (i) The k3 twist / I2: the centred twist error is `O(p^4)`,
`d`-free; the `O(p^4 + p^2 d)` and `O(p^4/d)` readings are one reference artefact and one chart. (ii)
H64 uses the centred `j`, so the `d <= p^4` branch is not taken; the twist is available on
`exp(-a/p^3) <= d <= d0`. (iii) H6/H43/H44: the twist is **not** the failure point; what still blocks
H6 are separate objects — the `d`-uniform graph `S4(EXCL)`, zero flux / the intersection property, the
`C^4` smallness at the corrected constants, and the transport to the exact return map — all outside
this leaf. (iv) **No hidden false result:** the lemma's own failure mode (a `W^{-k}`, `k >= 3`, pole;
or a `xi^{-1}` in a relative correction) was searched for at each of the five sources (§6) and found
absent; nothing is weakened to make the decision come out.

## 9. Joins made only by reading, and the named `sorry`

The seed (§2), the mean preservation (§2), the tidal rates (§3), the eccentric-anomaly identities
(§4), the energy root and the `d`-cancellation (§5), the pole decision (§6) and the chart dichotomy
(§7) are proved in the program. The reads:

* **U-A.** Note 52 s.1, s.4: the exterior Poisson tensor has `d_t = O(t^2)`, so brackets, the circle
  action, the generator `chi`, the Lie pullback `P_v` and the halving recursion preserve the class
  `xi^3 (analytic)`. The seed `xi^3` is proved (§2); the *mean* preservation of the class is proved
  (§2); what is read is the preservation under the *corrections* of the averaging. The `p^12`
  accuracy is not read and not used.
* **CHART.** Note 183 s.2 / note 185 s.3: `q0 = p^2 H^2/K` and the frame `(f, g, m)` with the inner
  elements and spins are smooth functions of the section data, `q0 = 1 + O(p^2)`. Used for the
  smoothness of `u` and of the chart, i.e. for the order bounds of §3.
* **SLOW-C8.** Note 185 s.3 (N185-3(a)): the reduced return field and its derivatives through order 8
  are `d`-free `C^8` in `(t, z)` through `xi = 0`. This is the derivative uniformity only; the *order*
  of every entry is derived in §3.

Standard hand steps, stated and used, not machine-checked: the LRL cancellation `-(Y/R) x h/R^2 -
d(Y/R)/dt = 0`; the Kepler measure and mean (the mean derived in §4, only `int cos E dE = 0` used);
Faa di Bruno; Gronwall; the implicit and inverse function theorems. The program checks the multipole
coefficients and the seed, the mean preservation, the tidal-rate orders, the eccentric-anomaly
factorisation, the clock integrand, the Kepler-mean algebra, the energy-root `W^3`, the exact `D`
factor, the `d`-cancellation, the `xi`-order table, the exact chart factor, the pivot, the floor and
the reference artefact; it checks no dynamics.

**Strict closure: no.** The order of the decision is derived, but the `C^8` derivative uniformity is
the read `SLOW-C8`, the averages' class preservation is `U-A`, and the chart is `CHART`; a second
independent agent has not re-derived the reads. Under the repository rule (no join made only by
reading) the core is not closed, though the pole question itself is now a theorem.

## 10. Checks run

```
cd -- "/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves"
uv run chemlean three_bodies/leaves/h4-k6-herman-i2-twist-error-decision.chem.py
uv run chemlean --sorries three_bodies/leaves/h4-k6-herman-i2-twist-error-decision.chem.py
uv run ruff check three_bodies/leaves/h4-k6-herman-i2-twist-error-decision.chem.py
uv run ruff format --check three_bodies/leaves/h4-k6-herman-i2-twist-error-decision.chem.py
```

Exact results: `chemlean` prints `h4-k6-herman-i2-twist-error-decision checks done` then
`not finished (39 theorems; resting 1 on sorry, 30 on assumptions)`; no theorem fails. `--sorries`
lists exactly **U-A, CHART, SLOW-C8**. `ruff check` prints `All checks passed!`;
`ruff format --check` prints `1 file already formatted`. Only the two owned files were written. No
float run is used as proof.

## 11. Independent re-derivation (round 6)

This pass re-derived the decision from the sources, treating the round-4/5 text as a claim to audit,
and re-ran the program (`39 theorems`, three sorries). It also removes the former `KEP-mean` read:
the Kepler mean now follows by hand in §4 from the checked identity (4.2), so the remaining reads are
`U-A`, `CHART`, `SLOW-C8`.

**The pivot, re-derived.** H-ROUND3 k3 obligation (1) asks one to prove that no correction in
`N185-3`, `N185-4` or `ETA_SMOOTH` carries a `1/W` (`xi^{-1}`) pole, or else to exhibit it. This pass
re-derived the three inputs instead of substituting them: the seed gives `U = p^6 xi^3 u` and the
mean preserves the class (§2); the energy root gives `e - e0 = p^4 W^3 g` with `W^3` positive, and
`e0 - e_f = 2 (q0 - q_f) D/(rho K (e0 + e_f))` with `D` exact (§5); the rate is
`1/(2 pi I^3) + p^6 xi^3 g_l` (§6). Substituting the **relative** corrections into the frozen
integrand `W_f^{-2}` gives the five rows of §6, each `O(p^4) . xi^{>= 0}`. The only `1/W` is the exact
`W_f^{-2}`; its one-period integral is the classical `(1 - e_f^2)^{-3/2}`. Hence the centred relative
error is `O(p^4)`, free of `d`.

**The rates, re-derived.** Round 5's `KIN` and `RATES` (the `dpsi/dchi` and `q0`-drift rows) were read
from note 185's rate table and note 183's `F, G`. This pass derives the per-`chi` rates `A' = p^4 xi`,
`H' = p^3 xi`, `q0' = p^4 xi` from the seed alone, through the tidal torque `h_dot = Y x a_pert` and
the exact LRL identity `dA/dt = (a_pert x h + V x h_dot)/K`. The `Omega` cancellation in
`psi' = 1 - a + kappa` is an exact algebraic identity, not a read. So `KIN` and `RATES`, as *orders*,
are theorems given `CHART`.

**Answer to the two candidate forms.** Against the naive `Omega_0(t)` the value error is
`O(p^4 + p^2(d + eta))` and the differentiated error `O(p^4 + p^2 d)`; this is the exact prefactor
`c(t) = P(D(t))/Omega_0(t)`, a reference artefact. Against the exact centred main term `P(D(t))` the
error is `O(p^4)` for every `d`. The `O(p^4/d)` is the physical chart. Of the task's two forms the
correct one is the first, and the centred twist that H64 uses is `d`-free down to `exp(-a/p^3)`.

**What stays read.** `U-A` (the averaging's class preservation), `CHART` (the chart and `u`'s
smoothness), `SLOW-C8` (the `C^8` derivative uniformity); the Kepler mean is no longer read (§4). No
second agent re-derived the three reads, so under the strict rule (no join made only by reading) the
core is **not closed**.
