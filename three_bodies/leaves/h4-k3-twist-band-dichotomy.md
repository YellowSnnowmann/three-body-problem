# h4-k3-twist-band-dichotomy: the two twist bands nest above the floor and are disjoint below it

Lemma `h4-k3-twist-band-dichotomy`, serving the k3 twist core and the H4/H6 interface.
Kind: computation. Program:
[h4-k3-twist-band-dichotomy.chem.py](h4-k3-twist-band-dichotomy.chem.py). Fifth pass (second repair round).

**Status: proved-conditional.** The four claims below are shown by hand and in the program: above the
floor `d >= 8 M p^4` the two bands nest in each other's `[d/2, 7d]` window; the chart `Phi = T o N` has
slope `ds_B/ds = 1 + O(p^4)` for **every** `d` (no `1/d`, no non-monotonicity); the model-slope mismatch
against `Omega_0(t_B)` is at least `(5/12)(theta_m - M p^2) p^4/d`, with `5/12` the sharp asymptotic
coefficient as `p -> 0` (at fixed `p` the proven constant keeps the `M p^2` loss); and below `d < p^4 theta_m/12`
every point of the physical band maps to centred `t < 0`, disjoint from H6, and the C0 step
`|B - B0|/|B0| <= 1/4` fails there (relative drift at least `1/2`). **Five** reads of note 185 remain
(section 10); no second agent has checked the hand proofs, so strict closure under the repository rule is
**not** met. No float run is used as proof.

## 0. What this pass changes, beyond the third

The third pass localized the pole question to the note-52 averaging remainder and left seven reads. This
pass goes past it in four ways, and a fifth repair round fixed the bookkeeping the independent verdict
found: the headline now states the proven `(5/12)(theta_m - M p^2)` constant with `5/12` only asymptotic
(not ahead of the proof); `theta_m` is one constant, `gamma a^2/(4 q0^3)`, in both section 8.3 and the
program; the shift correction is consistently `p^6 Theta2` (the `D' = 1 + O(p^2)` term, with the `O(p^7)`
outer part absorbed because `p <= 1`), matching the program; "seven reads to five" is corrected to
*independent* reads with the pivot explicitly retained; and three former hand joins (the C0 drift identity,
the reciprocal of `D'`, and the 8.2 exponent comparison) are now scalar checks in the program.

1. **The S3 premise is tested and corrected.** The proposed mechanism ("eccentric anomaly `E`, where the
   only degenerate factor is `(1-e^2)^(1/2) ~ d^(1/2)`") is **false**: the exact return-time density in
   `E` is `p^3 dt/dE = K (rho/(2D))^(3/2) (1 - e cos E)`, whose prefactor is `(1-e^2)^(-3/2) ~ d^(-3/2)`,
   a **negative** power of `d`. The factor `(1-e^2)^(1/2)` the task names is the numerator of the true-
   anomaly Jacobian `dpsi/dE`, not the density. Section 3 derives this. So the eccentric-anomaly change
   of variable does **not** make the `d`-powers positive; it only removes the `psi`-pole and exhibits the
   `d`-powers as the explicit, absolute ones.
2. **The reads drop from seven to five *independent* reads.** `N185-4` (the root `e - e_0 = p^4 W^3 g`)
   and `POS` (`Theta >= theta_m`) are no longer independent reads: both follow from the single read U-A
   plus exact, elementary algebra (the Kepler energy identity; the circular quadrupole mean). This does
   **not** remove the pivot: U-A remains the one load-bearing read, and the form `e - e_0 = O(p^4 W^3)`
   holds only where `W >= c p` (equivalently `d >= c p`); below that the `O(p^7)` part of `p^4 Theta` is
   not dominated. Section 8.3.
3. **The obstruction is made precise.** Section 8 shows the centred `C^8(j,z)` bound
   `||r|| <= C p^4` with `d`-free `C` holds exactly when the `xi^3` divisibility of U-A holds: the
   forward direction is the d-counting theorem of section 4, and the converse (the necessity) is the
   apocentre scaling argument of 8.2. The eccentric-anomaly route re-organizes the read; it does not
   remove it.
4. **Every `d`-dependent derivative is exhibited.** Section 4 lists each factor of the twist integral,
   each of its `(j,z)`-derivatives, and its `d`-power, including the apocentre region where `W_f ~ d`, and
   the `z`-derivative subtlety of N185-3 section 5. The only `d`-powers are the absolute ones.

## 1. Sources, and whether they were read

* [Note 185](../notes/185-b-shrinking-band.md) sections 1 to 7, equations (1) to (6). **Read** this pass,
  not re-derived: (1) is U-A (N185-1); the change bounds of section 2 are CHG; section 3 is SLOW (N185-3);
  (5) is ETA-SMOOTH; (6) is G6.
* [Note 183](../notes/183-b-polar-torque.md) sections 1 to 3. **Read**: the frame `k, m, f, g`,
  `N = x f + y g`, `c = k.m = sigma p + O(p^2)`, `|b| = O(p^2)`, `p^2 Q = 1 + O(p^2)`, section
  `theta = 0` or `pi`, `d(X, Y1)/dtheta = nu p^4 (F, G) + O(p^5)`.
* [Note 95](../notes/95-b-forced-pair.md) section 1: `Psi`, `B`, `lambda = gamma/nu`, `alpha, beta, nu,
  gamma, K, rho`. **Read.** The Legendre expansion of `1/|Y + s q|` in `r/R` is standard and is used by
  hand (H-LEG).
* [Note 52](../notes/52-b-averaging.md) sections 1 to 4: the exterior chart and the `xi^3` divisibility of
  the averaging remainder. **Quoted** through the `r3-k3-twist-N185-4-all-orders` leaf; not read here.
  Nothing rests on note 52 beyond the named sorry U-A.
* [r3-k3-twist-chart-split](r3-k3-twist-chart-split.md) sections 1 to 3. **Read.** The exact prefactor
  `c(t) = I^-3 (t/D)^(3/2)`, the exact shift identity, the squeeze, the dictionary.
* [r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md) sections 0 to 4. **Read.**
  Its `psi`-density factorisation `F1 F2 F3 F4` (its (2.3)) and `eps_T = O(p^4)` in `C^8` is the model for
  section 4. Its `EXACT_CHI` gives `dchi/dt = sqrt(K q0) p^3 xi^2`.
* [r3-k3-twist-N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md) sections 0 to 6.
  **Read.** Its SLOW vector-field lemma and its section-5 caution on `z`-derivatives at fixed `psi`.
* [r3-k3-twist-N185-4-all-orders](r3-k3-twist-N185-4-all-orders.md) sections 1 to 6. **Read.** Its (P) is
  the root; section 8.3 derives it from U-A.
* [r3-k3-twist-band-recentering](r3-k3-twist-band-recentering.md), and the two sibling passes
  [h4-k3-twist-physical-shift-sharpness](h4-k3-twist-physical-shift-sharpness.md) and
  [h4-k3-twist-eccentric-anomaly-integrand](h4-k3-twist-eccentric-anomaly-integrand.md). **Read.** The
  same shift, coefficient, squeeze, band geometry and obstacle, proved independently. The last of these
  also refutes the `d^(1/2)` prefactor, which section 3 re-derives here.
* Kepler ellipse geometry: standard, derived by hand, checked in the program. **No paper is used. No
  float run is made.**

## 2. Notation, the two normalisations of `t_B`, and the four claims

Units of notes 95, 183, 185. `0 < p < p0`, `eta = O(p^2)`, `|E + 1/2| <= eta p^2`. Band `d <= t <= 6d`;
`j = t/d`, `s = t/d`, `t = d s`. `D(t) = t (I + I_inf)/(2 I^2 I_inf^2)` is the centred binding, with
`I = I_inf + p^2 t`, `I_inf = (-2E)^(-1/2)`, so `D(t) = t (1 + O(p^2 (d + eta)))` and `D'(t) = I^-3 in
[1/2, 2]` (H-DPRIME). `D_B = -rho B_phys/p^2` is the physical binding. `Theta(t, z; p)` and `Theta2(t, z; p)` are the shift
functions (the `p^6` correction collects the `D'(t) = 1 + O(p^2)` term and the `O(p^7)` outer-change
term); `M` bounds their `C^8` norms on a fixed `(t, z)` domain, free of `d`;
`theta_m := gamma a^2/(4 q0^3) <= Theta <= Theta_max` with `theta_m > 0` at the periapsis section
(POS, now derived in 8.3). `Omega_0(t) = K (rho/(2t))^(3/2)`, `P(D) = K I^-3 (rho/(2D))^(3/2)`,
`x = p^4 Theta/D`. The inner true anomaly `psi`, `e = |A|`, `W = 1 + e cos psi`, `Q = H^2/K`,
`q0 = p^2 H^2/K`, `xi = W/q0`, the eccentric anomaly `E`, `g = 1 - e cos E`, `e0^2 = 1 - 2 q0 D/(rho K)`,
`W0 = 1 + e0 cos psi`, `e_f` and `W_f` the same frozen at entry.

**The normalisation of `t_B`.** The shift is exact in the `D` variable: `D_B = D(t) + p^4 Theta(t, z)`,
i.e. `p^2 (D_B - D) = U + F + rho (B - B_phys)` (chart-split (Theta-exact)). Two centred variables carry
it:

* `t_B = D^-1(D_B)`: the centred action whose `D`-value is `D_B`. Then `t_B - t = (D_B - D(t))/D'(xi) =
  p^4 Theta/D'(xi)` for some `xi` between; `D' = 1 + O(p^2)` and `D' in [1/2, 2]`, so `1/D' = 1 + O(p^2)`,
  hence `t_B - t = p^4 Theta + p^6 Theta2` with `Theta, Theta2` `C^8` in `(t, z)` with norms at most `M`,
  free of `d`. **This is the variable the band claims use.**
* the contract's literal `t_B = D_B`, in `D`-units: then `t_B - t = (D(t) - t) + p^4 Theta =
  O(p^2 d (d + eta)) + p^4 Theta`. The exact factor `D/t = 1 + O(p^2 (d + eta))` is `O(p^2)` relative, not
  `O(p^4)`, so `D_B` is **not** `O(p^4)`-comparable to `t`. Nothing below needs this normalisation.

**Theorem (given N185-1, CHG, SLOW, ETA-SMOOTH, G6).** Let `p` be small (`4 M p^4 <= 1`, `p <= 1`), and
`t_B = D^-1(D_B)`.

1. **Slope, every `d`.** `Phi = T o N` has `ds_B/ds = 1 + p^4 Theta_t(ds, z) + p^6 Theta2_t`, in
   `[1/2, 3/2]` for **every** `d > 0`. So `ds_B/ds = 1 + O(p^4)` with a constant free of `d`; `Phi` is
   monotone in `t` at fixed `(lambda, z)`, and the twist at fixed `(lambda, z)` changes by a relative
   `O(p^4)` with no `1/d`.
2. **Nesting above the floor.** For `d >= 8 M p^4`, `|t_B - t| <= M p^4 + M p^6 <= d/4`, so
   `{d <= t <= 6d}` and `{d <= t_B <= 6d}` each lie in the other's `[d/2, 7d]` window.
3. **Model-slope mismatch.** On `{d <= t <= 6d}`, `(1+x)^(5/2) - 1 >= (5/2) x >= (5/12)(theta_m - M p^2)
   p^4/d`; the model-value mismatch `(1+x)^(3/2) - 1 >= (1/4)(theta_m - M p^2) p^4/d`. The constant `5/12`
   is the sharp asymptotic coefficient as `p -> 0`, approached as `d/p^4 -> oo` at the extremal
   `Theta = theta_m`, `t = 6d`; at fixed `p` the proven constant keeps the `M p^2` loss.
4. **Below the floor.** For `d < p^4 theta_m/12` (with `M p^2 <= theta_m/2`) every point of the physical
   band `{d <= t_B <= 6d}` has centred `t < 0`, disjoint from H6's `t > 0`. The C0 step
   `|B - B0|/|B0| <= 1/4` fails: the relative drift of the osculating binding over one circuit is at least
   `1/2`.

## 3. The eccentric anomaly: the exact density, and the S3 premise tested

The core's named pivot, and the S3 mechanism. Write the return-time and twist over one circuit in the
eccentric anomaly `E`. Everything below is exact; the algebra is checked in the program.

**3.1 K1 (the exact Kepler relations).** For `0 <= e < 1`, `E` the eccentric anomaly,

    W = 1 + e cos psi = (1 - e^2)/(1 - e cos E),     1/W = (1 - e cos E)/(1 - e^2),
    dpsi = sqrt(1-e^2) dE/(1 - e cos E),              g := 1 - e cos E >= 1 - e > 0.

Hence `dpsi/W = dE/sqrt(1-e^2)` and `dpsi/W^2 = g (1-e^2)^(-3/2) dE`; and, since `int_0^(2 pi) cos E dE
= 0`, the mean integrals are `int_0^(2 pi) dpsi/W = 2 pi (1-e^2)^(-1/2)`, `int_0^(2 pi) dpsi/W^2 =
2 pi (1-e^2)^(-3/2)`. On `E in [0, 2 pi]` there is **no** singularity: `g >= 1 - e > 0`. The whole `1/W`
singularity of the `psi`-integral is the explicit clock `(1-e^2)^(-3/2)`. [Program:
`w_times_denominator_is_one_minus_e_squared`, `the_kepler_psi_forms`,
`the_kepler_mean_integrals_are_the_clock`.]

**3.2 K1' (the exact density, and the corrected `d`-power).** `H^2 = K a (1-e^2)` and `q0 = p^2 H^2/K`
give `p^2 a = q0/(1-e^2) = rho K/(2D)` exactly, using `1-e^2 = 2 q0 D/(rho K)` (note 185 (3)). Kepler's
equation `M = E - e sin E` gives `dt/dE = (1 - e cos E) a^(3/2)/sqrt(K)`. Therefore

    p^3 dt/dE = K (rho/(2D))^(3/2) (1 - e cos E) = q0^(3/2) K^(-1/2) (1-e^2)^(-3/2) (1 - e cos E).

Integrating, `int_0^(2 pi)(1-e cos E) dE = 2 pi`, so `p^3 T = 2 pi K (rho/(2D))^(3/2) = 2 pi Omega_0(D)`:
the contract's main term at `t_B = D`, exactly. Because `1 - e^2 = 2 q0 D/(rho K)` is comparable to `d`
(section 4.1), the prefactor `(1-e^2)^(-3/2)` is **comparable to `d^(-3/2)`**, a negative power of `d`.
[Program: `p_squared_a_is_rho_K_over_two_D`, `the_density_squared_is_K_squared_w_cubed`,
`the_density_prefactor_falls_like_d_to_the_minus_three_halves`.]

**The S3 premise.** The proposed mechanism says the degenerate factor is `(1-e^2)^(1/2) ~ d^(1/2)`. That
factor is the **numerator of `dpsi/dE = sqrt(1-e^2)/g`** (K1), the Jacobian of the change of variable, not
the density. The density prefactor is `(1-e^2)^(-3/2) ~ d^(-3/2)`. The two differ by `(1-e^2)^2`, i.e. by
`O(d^2)`. So the change of variable removes the `psi`-pole but leaves a `d`-power, and it does **not** by
itself make the `d`-counting "positive". [Program: `the_stated_half_power_premise_is_false`.]

**3.3 K2 (the pole is a negative power of `xi`).** `xi = W/q0 = (1-e^2)/(q0 g)`, so for integer `m`,
`xi^m = (1-e^2)^m/(q0^m g^m)`. A term `xi^m u` with `u` smooth is, in `E`, the explicit scalar `(1-e^2)^m`
times `u` times `g^(-m)`, and conversely `1/xi = q0 g/(1-e^2)` is the **largest** inverse power available.
With `1 - e <= W <= 2` and the band's `1 - e^2 >= dd > 0`, `xi <= 2/q0 = O(1)` and `1/xi = q0/W <=
2 q0/dd = O(1/d)`. So a positive power of `xi` is bounded, and one inverse power is the most that can
occur: it is at most a single `1/d`, only at apocentre (`E = pi`, `W = 1 - e`). **No higher inverse power
occurs.** A correction carrying `xi^-1` worsens the relative error by at most `1/d`, i.e. `O(p^4/d)`
pointwise; a `xi^-2` would give `O(p^4/d^2)`. [Program:
`the_pole_is_a_rewriting_of_the_xi_power`,
`a_positive_power_of_xi_is_bounded_and_its_inverse_is_the_pole`.]

**3.4 K2' (the `(j,z)`-derivative that the core asks about; the `d` cancels).** The core's differentiated
error is the `(j,z)`-derivative at fixed `psi`: the return map is a function of the section data `(t, z)`
and the circuit is integrated with the exact kernel `1/W_f^2`. For a factor `W > 0` with a relative
`(j,z)`-derivative bound `|d_j W| <= K W` (the correct invariant, free of `d`: `d_j W_f = (d_j e_f) cos
psi` with `d_j e_f = O(d)` and `W_f >= c d`, so `K` is free of `d`), one has `|d_j(1/W)| = |d_j W|/W^2 <=
K/W`. So a term `xi^m u`, `m >= 0`, has a `(j,z)`-derivative that is again `O(1)` relative: **no `1/d` is
manufactured by differentiating in `j`.** [Program:
`a_correction_xi_power_keeps_a_bounded_relative_derivative`.]

The `E`-derivative, by contrast, is not bounded: `d/dE(xi^m) = -m xi^m e sin E/(q0 g)`, of size
`O(e sin E/g) = O(d^(-1/2))`, attained near `E ~ sqrt(1-e)`. This is harmless because `E` is only the
integration variable: the `(j,z)`-derivative of `int h(E; j, z) dE` is `int d_j h(E; j, z) dE` (the
`E`-interval over a circuit has fixed length `2 pi`, so the endpoint terms cancel), which uses K2' and
never a `d_E`. The third pass's claim that the `E`-derivative is `O(1)` was wrong and is withdrawn.

**3.5 K3 (the `xi^3` structure of the multipole mean, proved).** Note 95 gives `Psi = lambda [ alpha/|Y +
beta q| + beta/|Y - alpha q| - 1/R ]`. With `1/|Y+s q| = (1/R) - s n/R^2 + s^2 r^2 P2/R^3 + ...`,
`n = N.q`, `alpha + beta = 1`, `alpha beta = nu`, the monopole and dipole cancel and

    Psi = gamma r^2 P2(q.N/r)/R^3 + gamma (beta - alpha) r^3 P3/R^4 + O(r^4/R^5),   gamma = lambda nu.

Every term is `(q0/Q)^(n+1) xi^(n+1) c_n r^n P_n` because `1/R = q0 xi/Q`. The `n = 2` term is `xi^3`
times a smooth factor; the `n >= 3` terms are `xi^3` times the positive power `xi^(n-2)`. The inner mean
`<r^n P_n>` over the inner mean longitude is a smooth function of the inner elements `(a, b)` and the
direction of `N`, i.e. of the section data `(t, z)`, with no `xi` (H-MEAN). Therefore

    <Psi> = xi^3 u,     u smooth (`C^8`-bounded, `d`-free) through `xi = 0`,

and `U = -<Psi> + O(p^12 xi^3)` is `xi^3` times smooth **provided** the averaging remainder is
`O(p^12 xi^3)`. [Program: `the_multipole_mean_is_xi_cubed_times_smooth`,
`the_remainder_keeps_the_xi_cubed_structure`.]

**So the pivot is one size statement.** A correction can manufacture a relative `1/d` on top of the
explicit clock **iff** it carries `xi^-1`, i.e. iff the size in N185-1 is larger than `O(p^12 xi^3)`.
Section 8 makes this an equivalence. The structure of `-<Psi>` is proved here; the one read is the size
of the note-52 remainder.

## 4. Every `d`-dependent derivative of the twist, in the two charts

**4.1 The density factor and the `d`-powers.** `1 - e^2 = 2 q0 D/(rho K) = 2 q0 t f(t)/(rho K)` with
`f = D/t = I_inf^-3 (1 + O(p^2 t))`, `f'(t) = O(p^2)`. A `j`-derivative is `d` times a `t`-derivative,
so `d_j(1-e^2)/(1-e^2) = d (f + t f')/(t f) = (1/j)(1 + O(p^2)) = O(1)` on `j in [1, 6]`, a `d`-free
bound. Hence `d_j (1-e^2)^m/(1-e^2)^m = O(1)` for every integer `m`, and every `(j,z)`-derivative of the
explicit scalar `(1-e^2)^(-3/2)` is a **`d`-free multiple of itself**. There is no `1/d` in any derivative
of the model factor. [Program: `every_j_derivative_of_the_model_factor_is_free_of_d`.]

**4.2 The five factors of the `psi`-density and their derivatives.** By EXACT_CHI and the frame, the
`psi`-density of the return time factors as (C8-return leaf (2.3))

    p^3 dt/dpsi = q_f^(3/2) K^(-1/2) W_f^(-2) F1 F2 F3 F4,
    F1 = (q0/q_f)^(3/2),   F2 = (W_f/W0)^2,   F3 = (W0/W)^2,   F4 = dchi/dpsi,

and `eps_T := F1 F2 F3 F4 - 1` has `||eps_T||_{C^8(j,z)} <= C p^4` at fixed `psi`, uniformly on the
circuit. Factor by factor:

* **F1.** `q0 - q_f = O(p^4)` in `C^8` on a circuit (SLOW), `q_f >= 1/2`, so `F1 - 1 = O(p^4)`.
* **F2.** With `W0 = W_f(1 + X)`, `X = (e0 - e_f) cos psi/W_f`. The exact identity `e0^2 - e_f^2 =
  2 (q_f - q0) D/(rho K)` gives `|e0 - e_f| <= C p^4 d`; and `W_f >= 1 - e_f >= (1-e_f^2)/2 >= c d`.
  Hence `|X| <= (C/c) p^4`: **the apocentre denominator `1/W_f ~ 1/d` is cancelled by the eccentricity
  shift `e0 - e_f = O(p^4 d)`.**
* **F3.** `W = W0 (1 + p^4 W0^2 k)`, so `F3 = (1 + p^4 W0^2 k)^(-2)`; here the deviation is `O(p^4 W^2)`,
  a **positive** power of `W`, smaller near apocentre. No `1/W` pole (this is the old `N185-4`, now
  derived in 8.3).
* **F4.** The frame and apsidal rates cancel in `psi' = 1 - a + kappa` (SLOW), `F4 = 1 + O(p^4)`.

**Derivatives (the `d`-bookkeeping).** `d_j = d d_t`. The leading `t`-deviation is `d_t X = O(p^4/d)`
(from `d_t(e0 - e_f) = O(p^4)` over `W_f ~ d`), so `d_j X = O(p^4)`. All other factors have bounded `t`-
and `psi`-derivatives. Thus `||d_j eps_T||_{C^8} <= C p^4` with `d`-free `C`. The `z`-derivative subtlety
of N185-3 section 5 (that a function of `psi - psi_0` picks up `d_z psi_0`) is cancelled here for the
same reason as F2: at fixed absolute `psi`, `d_z W_f = (d_z e_f) cos psi` with `d_z e_f = O(d)`
(`d_z D = 0`, since `D = D(t)`), and `W_f >= c d`. So `d_z(1/W_f^2)` is `O(1)` relative, and the old
`d^(-1/2)` worry does not arise for `(j,z)`-derivatives. The **only** `d`-powers in the centred chart are
the absolute ones: the density `~ d^(-3/2)` and the time `~ d^(-3/2)`. In the physical chart,
`||x||_{C^8(j,z)} <= C p^4/d`.

**4.3 The centred differentiated error is `O(p^4)`, `d`-free.** Partition the twist into the exact main
term and the correction: `p^3 omega = P(D(t)) (1 + r)`, `p^3 T = 2 pi Omega_0(D(t)) (1 + R)`, where `r`,
`R` collect the `eps_T`-correction and the `p^6 xi^3` longitude-rate error (ETA-SMOOTH) and satisfy
`||r||_{C^8(j,z)}, ||R||_{C^8(j,z)} <= C p^4`, constants free of `p` and `d`. The `j`-derivative of the
leading term `P(D(t))` is `P` times `d_j log P = d_j log D^(-3/2) + O(p^2 d) = O(1)`, so `d_j(P r) =
P (O(1) O(p^4) + O(p^4)) = O(p^4) P`. **Every** `(j,z)`-derivative of the twist and return time in the
centred chart is `O(p^4)` relative, with a `d`-free constant. This is the clean row.

**4.4 The physical chart.** `D_B = D(t) + p^4 Theta`, so `P(D(t)) = P(D_B)(1+x)^(3/2)` exactly with
`x = p^4 Theta/D ~ p^4/d`. By 4.1-4.3 the twist and time in the `D_B` chart carry the **exact** factor
`(1+x)^(3/2)`: `p^3 omega = P(D_B)(1+x)^(3/2)(1+r)`, and `4.1` gives `d_j x = p^4 (d_j Theta D - Theta
d_j D)/D^2 = O(p^4/d)` (the only denominator is the explicit `D ~ d`). So the physical differentiated
error against `P(D_B)` is `(1+x)^(3/2) - 1 + O(p^4) = O(p^4/d)`. [Program:
`the_j_derivative_of_the_centred_frame_factor_is_order_p2_d`,
`the_j_derivative_of_the_physical_shift_is_order_p4_over_d`.]

**Dictionary.** With `c(t) = P(D(t))/Omega_0(t) = I_inf^(3/2)(1 + O(p^2 t))` exact:

| chart, compared with | value error | differentiated error | `p^4/d` attained? |
|---|---|---|---|
| centred `t`, against `P(D(t))` | `O(p^4)` | `O(p^4)` | no |
| centred `t`, against `Omega_0(t)` | `O(p^4 + p^2(d + eta))` | `O(p^4 + p^2 d)` | no |
| physical `D_B`, against `P(D_B)`, `d >= C p^4` | `(1+x)^(3/2) - 1 + O(p^4)`, `x ~ p^4/d` | `O(p^4/d)` | yes |
| physical `D_B`, against `Omega_0(D_B)`, `d >= C p^4` | adds `I^-3 - 1 = O(p^2(d + eta))` | `O(p^4/d + p^2 d)` | yes |

The return time shares the twist's row: `T = 2 pi I^3 omega` up to the `O(p^6 xi^3)` longitude-rate error
(C8-return leaf), so the `I^-3` of `P` cancels and the same `(1+x)^(3/2)` sits in `T`. [Program:
`the_return_time_carries_the_twist_chart_factor`,
`the_return_time_in_the_centred_chart_is_order_p4_plus_p2_d`.]

## 5. The slope is `1 + O(p^4)` for every `d`

By N185-1, `t_B - t = p^4 Theta(t, z) + p^6 Theta2(t, z)`. In `s = t/d` units, with `t = d s`,

    s_B = s + p^4 Theta(0, z)/d + p^4 (Theta(d s, z) - Theta(0, z))/d + p^6 Theta2/d.

The first term is a translation `tau(z) = p^4 Theta(0, z)/d` in `s`, with zero `s`-derivative.
Differentiating the rest and using `d_s = d d_t`, `d s_B/d s = 1 + p^4 Theta_t(d s, z) + p^6 Theta2_t`.
`Theta` is `C^8` in `(t, z)` with norms at most `M` free of `d`, so a `t`-derivative is `O(M)`, **not**
`O(M/d)`; the `d` in `d_s = (1/d) d_t` cancels the `d` in the shift. With `p <= 1`,
`|d s_B/d s - 1| <= M p^4 + M p^6 <= 2 M p^4 <= 1/2` (`4 M p^4 <= 1`). So the slope lies in `[1/2, 3/2]`
whatever `d` is. Conjugating by `Phi` fixes `lambda` and `z`; the new slope is `1/(1+x')` with
`|x'| <= 2 M p^4 <= 1/2`, so the twist at fixed `(lambda, z)` changes by a relative `O(p^4)`. The first
pass wrongly concluded non-monotonicity below `d ~ p^4` by reading `Theta` as `C^1` in `s`. [Program:
`the_slope_perturbation_has_no_one_over_d`, `the_fixed_z_twist_changes_by_order_p4`.]

## 6. The two bands nest above the floor, and are disjoint below it

**Above the floor.** By N185-1 and `p <= 1`, `S := t_B - t` has `|S| <= M p^4 + M p^6 <= 2 M p^4`. For
`d >= 8 M p^4` this gives `2 M p^4 <= d/4`, hence `|t_B - t| <= d/4`. Then `d <= t <= 6d` gives
`3d/4 <= t_B <= 25d/4`, and `d <= t_B <= 6d` gives `3d/4 <= t <= 25d/4`, and `[3d/4, 25d/4]` lies inside
`[d/2, 7d]`. [Program: `the_shift_is_at_most_a_quarter_of_d_above_the_floor`,
`the_two_bands_nest_in_the_wide_window`.]

**Below the floor.** `t = t_B - p^4 Theta - p^6 Theta2`. If `t_B <= 6d` and `6d + M p^6 < p^4 theta_m`,
then `t <= 6d - p^4 theta_m + M p^6 < 0`. For `d < p^4 theta_m/12` and `M p^2 <= theta_m/2` the hypothesis
holds (`6d < p^4 theta_m/2`, `M p^6 = p^4 M p^2 <= p^4 theta_m/2`). So below the floor every point of the
physical band has centred `t < 0`, while H6 has `t > 0`: the two are disjoint. The domain `|t| <= t1` of
S-SPLIT contains these `t`. This uses S-SPLIT on centred `t < 0`; note 185 section 3 states it on a
signed neighbourhood of `t = 0`, so the extension is part of the read. [Program:
`below_the_floor_the_physical_band_has_negative_centred_t`,
`the_floor_condition_holds_for_d_below_a_fixed_multiple_of_p4`,
`below_the_floor_the_physical_band_is_disjoint_from_H6`.]

**C0 fails.** At the periapsis section `D_B = t + x`, at apocentre `D_B = t + y`, with
`x = p^4 Theta_section`, `y = p^4 Theta_apocentre`; the relative drift is `(x - y)/(t + x)` (checked as
exact algebra in the program). With
`t + x > 0` and `x >= t + 2y` it is at least `1/2`. Below the floor `x >= p^4 theta_m - M p^6`, `t < 0`,
and `|y| <= B := C' p^4 d^3 + M p^6` for a fixed `C'`: the apocentre shift is small because there
`W0 = 1 - e0 = O(d)`, so `Theta` carries `W0^3 = O(d^3)` (section 3.5 at `psi = pi`). Choose `p, d` with
`M p^2 <= theta_m/16` and `2 C' d^3 <= theta_m/8`; then `x >= p^4(theta_m - M p^2) >= (3/4) p^4 theta_m
>= 2B >= t + 2y`, so the relative drift is at least `1/2 > 1/4`. [Program:
`the_relative_drift_of_the_binding_is_at_least_one_half`,
`below_the_floor_the_relative_drift_is_at_least_one_half`.]

## 7. The model mismatch against `Omega_0(t_B)`, and its sharp asymptotic coefficient

The model slope `Omega_0'(t)` is proportional to `t^(-5/2)`, so reading it at `t_B` instead of `t` gives
the ratio `(1+x)^(5/2)` with `x = (t_B - t)/t`. For `y = sqrt(1+x) >= 1`,

    2 (y^5 - 1) - 5 (y^2 - 1) = (y - 1)^2 (2 y^3 + 4 y^2 + 6 y + 3) >= 0,

so `(1+x)^(5/2) - 1 >= (5/2) x`. Likewise `2(y^3-1) - 3(y^2-1) = (y-1)^2 (2y+1) >= 0`, so the
model-**value** ratio obeys `(1+x)^(3/2) - 1 >= (3/2) x`. On `t <= 6d`, `t_B - t = p^4 Theta + p^6
Theta2 >= p^4 theta_m - M p^6`, so `x >= p^4 (theta_m - M p^2)/(6d)`. Multiplying,

    (1+x)^(5/2) - 1 >= (5/12)(theta_m - M p^2) p^4/d,
    (1+x)^(3/2) - 1 >= (1/4)(theta_m - M p^2) p^4/d.

[Program: `the_five_halves_bound_for_the_model_slope`, `the_three_halves_bound_for_the_model_value`,
`the_model_mismatch_is_at_least_five_twelfths`, `the_model_value_mismatch_is_at_least_one_quarter`.]

**Attainment.** The first inequality is strict for `x > 0`; the coefficient `5/12` is the exact
coefficient of the linearization and is approached as `d/p^4 -> oo` at the extremal `Theta = theta_m`,
`t = 6d`, where `x = p^4 theta_m/(6d)` and `(5/2) x = (5/12) theta_m p^4/d`. The exact inequality carries
the factor `(1 - M p^2/theta_m)`, so for every `eps > 0` there is `p1` with the mismatch
`>= (5/12 - eps) theta_m p^4/d` for `p < p1`; `5/12` is sharp as an asymptotic coefficient as `p -> 0`,
not a constant at fixed `p`. It is not
claimed that the extremal `(Theta, t)` is a physical section point. [Program:
`the_attained_mismatch_coefficient_is_five_twelfths`.]

## 8. The precise obstruction, and the two reductions

**8.1 Sufficiency.** Given U-A (`U = xi^3 u`, `u` `C^8`-bounded, `d`-free, plus the `O(p^12 xi^3)`
remainder), sections 3.4-3.5 and 4.2 show no correction carries a negative power of `xi`; hence the
centred differentiated error is `O(p^4)` with a `d`-free constant, and the physical defect is the exact
`(1+x)^(3/2) - 1 = O(p^4/d)`.

**8.2 Necessity (the apocentre scaling).** Read `xi = W/q0` pointwise, as note 185 (1) writes it. On
one circuit `W` ranges from about `2` (periapsis) to about `c d` (apocentre), so `xi` ranges from
`O(1)` down to `O(d)`, and the residual `R := U + <Psi>` is `O(p^12 xi^3)` pointwise **iff** it carries
the factor `xi^3`. If instead `R` carried a term `p^j xi^m w` with `w` smooth and `m < 3` (a lower power
of `xi`), then at apocentre the leading value `-<Psi> = xi^3 u` is `O(d^3)` while the term is `O(p^j
d^m)`, a ratio `p^j d^(m-3)` that is **unbounded** as `d -> 0`. In particular a single `xi^-1` term gives
`1/xi = q0/W = O(1/d)` at apocentre, so `Theta = U/p^6` gains an `O(1/d)` and the physical shift
`x = p^4 Theta/D` becomes `O(p^4/d^2)`, not `O(p^4/d)` — the same negative control as the sibling
`h4-k3-twist-physical-shift-sharpness` section 6.2. So a lower `xi` power in the residual breaks the
`d`-uniformity of the measured error, and the sharp split **rests on** U-A. The eccentric-anomaly route
confirms U-A by a third organization; it cannot decide it, because the perturbation itself (the
`delta n/n` and the Jacobian shift of the moving anomaly) enters through the same `xi`-power (see the
sibling `h4-k3-twist-eccentric-anomaly-integrand` section 8(iii)). This is the honest, precise
obstruction to a strict closure. The exponent comparison `m < 3 => m - 3 < 0` (hence `d^(m-3)` growing
as `d -> 0`) is a scalar check in the program. [Program: `the_necessity_exponent_comparison`.]

**8.3 `N185-4` and `POS` are not independent reads.** Both follow from U-A plus exact algebra, so the
number of *independent* reads shrinks from seven to five; the base still rests on U-A.

* **`N185-4`.** The exact Kepler energy identity in physical coordinates is `e^2 = 1 - 2 q0 D_B/(rho K)`
  (`B_phys = -K/(2a)`, `e^2 = 1 + 2 B_phys H^2/K^2`, `q0 = p^2 H^2/K`), and the centred root is `e0^2 =
  1 - 2 q0 D/(rho K)` (note 185 (3)). Subtracting, `e^2 - e0^2 = -2 q0 p^4 Theta/(rho K) =
  (e - e0)(e + e0)`, and `e + e0 >= 1`, so `|e - e0| <= 2 q0 p^4 |Theta|/(rho K)`. Since `Theta =
  xi^3 u + O(p^3)` (3.5), `e - e0 = O(p^4 W^3 + p^7)`; the form `e - e0 = O(p^4 W^3)` of `N185-4` is
  asserted where `W >= c p` (equivalently `d >= c p`), so that `p^4 W^3` dominates `p^7`. Below that the
  `O(p^7)` part is not dominated and the form is not claimed. This derivation uses U-A, so `N185-4` is a
  consequence of the pivot, not an independent read. [Program:
  `the_eccentricity_shift_follows_from_the_energy_identity`.]
* **`POS`.** By 3.5 the section quadrupole mean is `U/p^6 = gamma a^2 (2 - 3 c^2) W^3/(4 q0^3)(1 +
  O(p^4)) + O(p^3)`, and `<r^2 P2> = (a^2/4)(1 - 3 (k.N)^2)` with `k.N = l x`, `x^2 = 1`, `l^2 = 1 - c^2`
  (H-MEAN). At the periapsis section `psi ~ 0`, so `W = 1 + e cos psi >= 1` (in fact `W ~ 2`); with
  `c = O(p)` (so `c^2 <= 1/3`), `W^3 >= 1`, `2 - 3 c^2 >= 1`, giving `Theta >= gamma a^2/(4 q0^3) =:
  theta_m > 0`, at **both** alignments `theta = 0` and `theta = pi`. [Program:
  `the_section_quadrupole_is_positive`.]
  This uses U-A through the quadrupole mean, so it too is a consequence of the pivot.

## 9. Re-basing h41 (B), C0, the ledger, and H64 on the centred chart

This section states the corrected (centred) forms; it edits no other file.

* **h41 (B), contract C0 and REM_C8, ledger (i) and (ii-b), h43 TWIST-ERR.** Each is stated in `t_B` with
  `4 C_B p^4 <= d` or `p^4 <= M d`. For `d >= 8 M p^4` they stand as written. For `exp(-a/p^3) <= d <
  p^4 theta_m/12` their band is at centred `t < 0` (section 6) and they are vacuous for H6; restated in
  the centred `t`, the error is `O(p^4)` with no `1/d` (section 4) and the floor `4 C_B p^4 <= d` goes
  away. The C0 step must be the centred-closeness statement, not `|B - B0|/|B0| <= 1/4` in `B`, which
  fails (section 6).
* **Ledger exponent.** Written in `t_B`, (i) and (ii-b) give `p0(d) = c d^(1/4)`. In the centred chart the
  twist term is `p^4` with no `d`, so it contributes exponent `0` and no longer ties the bottleneck; the
  largest exponent is then set by the other entries.
* **H64 width.** H64 uses the centred `j`, so the `d <= p^4` branch is not taken and the twist survives
  down to `exp(-a/p^3)`; the width exponent keeps, in addition to note 185's `a (B + J + 10) < b0`, the
  twist condition `a (B - 3/2) < b0` (C8-return leaf section 5).
* **TWIST-ERR, exact centred form.** `|p^3 T - 2 pi Omega_0(D(t))| <= C p^4 Omega_0(D(t))` and its first
  `t`-derivative is at most `C p^4 Omega_0'(t)`, `C` free of `d`, for every `d in (0, d0]`. Against
  `Omega_0(t)` add the exact prefactor's `O(p^2(d + eta))` value and `O(p^2 d)` derivative.

## 10. What is shown, and the five named sorries

**Shown (hand, with the scalar algebra in the program).** The exact Kepler relations (K1); the exact
density and the corrected `d`-power (K1', 3.2); the pole rewriting and the honest scalar bound (K2); the
`(j,z)`-derivative d-cancels step (K2'), with the withdrawal of the false `E`-derivative claim; the `xi^3`
structure of the multipole mean (K3); the `d`-free derivative count of the model factor and of every
factor of the `psi`-density (4.1, 4.2); the centred `O(p^4)` and the physical `(1+x)^(3/2)` (4.3, 4.4);
the slope `1 + O(p^4)` for every `d`; the `[d/2, 7d]` nesting; the `(5/12)(theta_m - M p^2)` and
`(1/4)(theta_m - M p^2)` mismatches and `5/12` as the sharp asymptotic coefficient; the negative centred
`t`, the disjointness and the `1/2` drift; the derivation of `N185-4` and `POS` from U-A; the four-row
dictionary.

**Not shown (named sorries, `--sorries`).**

* **N185-1.** `E = -1/(2I^2) + rho B + U + F` in the transformed chart, `U = -<Psi> + O(p^12 xi^3)`,
  independent of the inner longitude, the value `U` of the note-52 averaging. Section 3.5 proves the
  `xi^3` structure of `-<Psi>` and of any remainder of that size; only the **size** is read. By 8.2 this
  read **is** the pivot.
* **CHG.** Note 185 section 2: the physical-to-transformed changes of `N, zeta, xi` are
  `O(p^7 xi^4), O(p^7 xi^4), O(p^7 xi^5)`, with derivatives. Read, not rederived. Its `O(p^7)` part is
  absorbed into the `p^6 Theta2` shift correction because `p <= 1`.
* **SLOW.** `dy/dpsi = G(psi, t, y)` with `G` of `C^9` norm bounded uniformly in `p`, `d` through
  `W = 0`; the `q0`, `phi` and `dpsi/dchi - 1` parts are `p^4`. Note 185 section 3 (via
  `r3-k3-twist-N185-3`).
* **ETA-SMOOTH.** The longitude rate in turns is `1/(2 pi I^3) + p^6 xi^3 h`, `h` `C^9`-bounded — a
  positive power of `xi`, hence no pole (3.3). Note 185 section 4.
* **G6.** `F` restored, the circuit map differs from `P0` by `C eps^(-B) exp(-b0/p^3)`. Note 185 (6),
  quoted.

The hand joins that remain (no program checks them): the Legendre expansion of `1/|Y + s q|` in `r/R`;
the inner mean `<r^n P_n>` smooth in `(a, b, N)`; the normalisation remark of section 2 (the `D/t`
factor); the apocentre bound `|y| <= C' p^4 d^3 + M p^6`; S-SPLIT extended to centred `t < 0`; the
`psi`-density `F1 F2 F3 F4` factorisation; Faa di Bruno. These are standard analysis or exact algebra, not
sources. Three scalar steps formerly listed here are now machine-checked: the C0 drift identity
`(x - y)/(t + x)`, the consequence `D'(t) = 1 + O(p^2) => 1/D' = 1 + O(p^2)` on `[1/2, 2]`, and the 8.2
exponent comparison. [Program: `the_c0_drift_is_the_relative_binding_change`,
`the_reciprocal_of_dprime_is_one_plus_order_p2`, `the_shift_correction_is_order_p6`,
`the_necessity_exponent_comparison`.]

## 11. Strict closure

**No.** Five named `sorry`, the hand joins above, and no second agent check of the hand proofs. The
lemma proves the dichotomy given the reads, exhibits every `d`-dependent derivative, corrects the S3
`d^(1/2)` premise to `d^(-3/2)`, reduces the number of *independent* reads from seven to five, and makes
the obstruction precise and two-sided (8.1-8.2). It does **not** independently decide the pivot: U-A is the
size of the note-52 averaging remainder, and the eccentric-anomaly route re-organizes it rather than
removing it. The two reductions `N185-4` and `POS` follow from U-A, so they shrink the list of independent
reads but do not remove the pivot.

## 12. Checks run

```
uv run chemlean three_bodies/leaves/h4-k3-twist-band-dichotomy.chem.py
uv run chemlean --sorries three_bodies/leaves/h4-k3-twist-band-dichotomy.chem.py
```

Result: `not finished (38 theorems; resting 1 on sorry, 35 on assumptions)`, exit 0. No theorem fails and
chemlean reports no counterexample. `--sorries` lists exactly N185-1, CHG, SLOW, ETA-SMOOTH, G6. The
task's `ruff check` and `ruff format --check` were run on the owned program. This repair adds no new
lint finding: `ruff check` reports the same 32 pre-existing findings as the committed file before the
repair (long docstring lines, `SIM300` on uppercase names, the import line), and `ruff format --check`
would reformat the file exactly as it would have before the repair. These are pre-existing and outside
the listed repairs; they were not mass-reformatted, to keep the owned diff to the repair. The full test
suite and `general_theorem.chem.py` were not run (full-repo checks belong to the final judge). No float
run was made. No other file was edited.

Re-verified in the continuing pass (same two files, no content change): the program and `--sorries` were
re-run with the results above, and the sibling leaves this one rests on were re-read for consistency.
`r3-k3-twist-band-recentering` (16 theorems, 4 sorries) and `r3-k3-twist-chart-split` state the same band
geometry (nesting above `8 M p^4`, disjoint centred `t < 0` below `p^4 theta_m/12`, the `5/12` model
mismatch). `h4-k3-twist-eccentric-anomaly-integrand` phrases the pivot as "decided conditional on U-A and
N185-3"; that is the same content as section 8 here (no-pole `<=>` the `xi^3` divisibility of U), since U-A
is exactly the read both leaves carry. No inconsistency was found.
