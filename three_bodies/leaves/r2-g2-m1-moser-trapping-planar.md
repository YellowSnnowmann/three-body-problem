# Lemma r2-g2-m1-moser-trapping-planar (serves g2-m1, kind new-math)

Status: **refuted as stated.** The claim is false for the abstract class it is posed in, by an
explicit orbit. Neither route (i) nor route (ii) of the task can be made to work on that class. The
file proves four smaller statements that are true (sections 4 and 5), shows that in the planar
model route (i) fails at the leading order (section 6), and lists the strictly smaller statements
that are still open (section 8). Checks: `r2-g2-m1-moser-trapping-planar.chem.py` (23 theorems,
5 named `sorry`).

## Joins made by reading, and sources

Joins that no program checks:

- **J1.** The counterexample maps are a kick followed by a shear. That each is exact symplectic is
  read off the formulas (section 3). The program checks the orbit recursion and the energy count.
- **J2.** The derivative bounds of `sin`, used for the `C^l` closeness (section 3), are read.
- **J3.** The mean value step in the finite-horizon lemma (section 4) is by hand. The identity under it
  is checked.
- **J4.** The two leading terms of the planar excursion map (a shift of `g'` by the swept angle, a kick
  in `G` by the quadrupole) and their sizes are taken from `r2-g2-m1-planar-slow-reduction`, section 8.
  That file says they are hand sizes and not proved. The twist leaf `r2-g2-m1-twist-nondegeneracy`
  takes the same shift as the planar twist, as its join J8'. I did not re-read that leaf past its header.
  Section 6 rests on J4 and is marked so.
- **J5.** Named `sorry`s, none of them used for the refutation: backward error analysis to order `K`,
  a Riemann sum along a shearing orbit (section 5, part c), action-angle coordinates on the annulus,
  fibred KAM for quasi-periodic forcing, and the J4 sizes.
- **J6.** The reading of the task: "`H~`" is not defined in it. I read it as a Hamiltonian that all
  `T_n` should (nearly) conserve. Section 2 says why it has no other reading.

Sources.

| Source | Status |
| --- | --- |
| `r2-g2-m1-planar-slow-reduction.md`, sections 2, 5, 7, 8, 9 | **read.** Box (K), the excursion map, `C` not reduced, sizes of section 8. |
| `r2-g2-m1-secular-level-set-floor.md` (header, sections 1, 2) | read. |
| `r2-g2-m1-reversibility-sign-cancellation.md` (header) | read. |
| `r2-g2-m1-twist-nondegeneracy.md` (header and joins list) | read (header only). |
| `m1o-no-summable-shortcut.md` (sections 1 to 3) | read. |
| `chemlean/docs/specs/language.md` | read. |
| Moser twist theorem (Siegel-Moser) | recalled, **not read**. Not used. |
| Herman, Ann. IHES 1983 | recalled, **not read**. Not used. |
| Cheng-Wang (fibred KAM) | **not read**. Used only as a named `sorry` in section 8. |
| Hairer-Lubich-Wanner (backward error analysis) | recalled, **not read**. Named `sorry`, section 7. |

No float is used. Every number in the program is exact. The one closed form in section 6 was also
checked by a float quadrature in a scratch run (agreement to 6 digits at three values). That run is
evidence only, and the closed form is proved by the antiderivative identity.

## 1. The verdict in short

1. **The claim is false in the class as posed.** There is a family `T_n` of exact area-preserving maps of
   the annulus, each `exp(tau X_H) + O(tau^2)` in `C^l`, with `H` twist-nondegenerate, and an orbit that
   leaves any strip around its start after about `S^3` steps (section 3). The same holds if the
   `T_n` converge in `C^l` to the unperturbed map (section 3, part c).
2. **So there is no common `H~`.** For every function `F` with `|F - H| <= 1/16`, the orbit raises `F` by
   at least `1/4`. The bound `C S^-K` fails for every `K`.
3. **Route (i) as written (common reversing symmetry plus common conserved quantity) cannot be proved
   from the hypotheses.** It holds iff the family of generators commutes (section 5). That is not
   implied by the hypotheses and it fails in the planar model at the leading order (section 6).
4. **Route (ii) needs a restriction on the sequence `M_n`.** Moser and Herman are for one map.
   Fibred KAM needs `M_n` to come from a quasi-periodic or otherwise structured sequence. Arbitrary
   `M_n` is exactly the adversary of section 3.
5. **What is true.** A finite-horizon bound with a telescoping proof (section 4), a necessary condition
   at order `tau^2` (section 5), and a corrected statement that gives a long finite time (section 7).

## 2. What is ill-posed in the statement

- **I1. `H~` is undefined.** Backward error analysis gives a modified Hamiltonian for **one** map, or for
  a family that is smooth in the step. The task has `T_n` with an unstructured remainder `O(S^-3)`. Each
  `T_n` has its own `H~_n`, and a common one is exactly what must be shown.
- **I2. "For every `K`" cannot follow from a remainder of order `S^-3` alone.** Take `H~ = H` and one
  step. The change of `H` is `G0 tau^2 + tau^4/2`, of order `S^-3`, so it exceeds `C S^-K` for every
  `K > 3` and large `S` (`one_step_already_breaks_S_to_minus_K`). So `H~` must differ from `H` by a
  correction that the hypotheses do not give.
- **I3. The limit map is undefined.** "The single exact map `T_infinity-limit`" has no definition. The
  class has no hypothesis that `T_n` converges.
- **I4. `M_n` unbounded leaves the box (K).** In `r2-g2-m1-planar-slow-reduction`, section 2,
  `c = S R'^2 <= c_+ < M0` and `S/M >= 1 - c_+/M0`. So `M_n <= C S` in the box
  (`the_box_K_keeps_mu_away_from_zero`). `M_n` unbounded means `c -> M0`, outside the box.
- **I5. The half-maps are not the return.** The maps `T_n` are excursion maps. The return map is
  `F = C P` and `C`, the compact phase, "is not near the identity" (planar slow reduction, section 7).
  Composing `T_n` alone assumes that `C` acts as the identity on `(G, g')` and as an arbitrary
  change on the parameter `M`. That is not shown to be the dynamics.
- **I6. The order `S^-3` omits the swept angle.** In the planar model the shift of `g'` by the swept
  angle is of size `S^-1/2`, a function of `G` and of `M` (planar slow reduction, section 8, hand size).
  The hypothesis `T_n = exp(tau_n X_H) + O(S^-3)` with one `H` is true only if this shift is part
  of `H` and is the same for every `n`. Section 6 shows it is not.

## 3. The counterexample (Theorem 1, proved)

**Setting.** `tau` is any number in `(0, 1]`. Take `tau = tau_n = c_* S^(-3/2)`, the same for every `n`
(allowed by "`1 + O(S/M_n)`" with the `O` term zero). The annulus is `T x [-2, 2]` with
`omega = dG ^ dg`. `H = G^2/2`. Its time-`tau` map is the shear `phi(G, g) = (G, g + tau G)`. The
twist is `H'' = 1`, so `H` is twist-nondegenerate everywhere.

**The maps.** Let `chi` be smooth, `chi = 1` on `[-3/2, 3/2]`, support in `(-2, 2)`. Let `theta_n` be real
numbers, chosen below. Put `K_n(G, g) = chi(G) cos(g - theta_n)` and

    T_n = phi o exp(tau^2 X_{K_n}).

Where `|G| <= 3/2` we have `chi' = 0`, and `X_{K_n}` gives `dG/dt = sin(g - theta_n)`, `dg/dt = 0`.
So there `exp(tau^2 X_{K_n})(G, g) = (G + tau^2 sin(g - theta_n), g)`: a kick.

**Each `T_n` is an exact area-preserving map of the annulus.** It is a composition of two time maps of
Hamiltonians. The kick has compact support in `G`, so it is a diffeomorphism of the annulus onto itself.
A Hamiltonian flow has zero flux. (Join J1.)

**It satisfies the hypothesis.** For `|G| <= 3/2`, `T_n - phi = (tau^2 s, tau^3 s)` with `s = sin(g - theta_n)`.
Every derivative of `s` is bounded by 1. So `||T_n - phi||_{C^l} <= C_l (tau^2 + tau^3) <= 2 C_l tau^2 =
2 C_l c_*^2 S^-3` (`closeness_to_the_shear_is_order_tau_squared`; J2). So `T_n = exp(tau X_H) + O(S^-3)` in
`C^l` for every `l`, with a constant independent of `n` and of the choice of the `theta_n`.

**The orbit.** Start at `x_0 = (G0, g0) = (1/2, g0)`. Define `(G_n, g_n)` by the recursion
`G_{n+1} = G_n + tau^2`, `g_{n+1} = g_n + tau G_{n+1}`. Put `theta_n = g_n - pi/2`, so
`sin(g_n - theta_n) = 1`. The `theta_n` depend only on `n`, `g0`, `tau`. By induction the orbit of `x_0`
under `T_0, T_1, ...` is exactly this one, as long as `|G_n| <= 3/2`. The closed forms

    G_n = G0 + n tau^2,        g_n = g0 + tau (n G0 + tau^2 n (n+1)/2)

satisfy the recursion (`kick_then_shear_orbit_obeys_the_recursion`).

**Theorem 1.** For `x_0 = (1/2, g0)` and the maps above:

- (a) `H(x_n) - H(x_0) = n tau^2 / 2 + n^2 tau^4 / 2` (`energy_change_along_the_orbit`).
- (b) For `n >= 1/(2 tau^2) = S^3 / (2 c_*^2)`, `G_n >= 1` and `H(x_n) - H(x_0) >= 3/8`
  (`exit_step_count`, `exit_from_the_strip_costs_three_eighths`).
- (c) For every `F` with `|F - H| <= 1/16` on the annulus, `F(x_n) - F(x_0) >= 3/8 - 2/16 = 1/4`
  at the first `n` with `G_n >= 1`. So no function `F` within `1/16` of `H` is conserved up to `C S^-K`,
  for any `K > 0`. In particular no common `H~` of the form `H + O(tau)` exists.
- (d) No pair of curves `Gamma_-, Gamma_+` with `G`-width less than `1/2` that contain `x_0` between
  them traps this orbit. It leaves `|G - 1/2| < 1/2` in about `S^3` steps.

**Part (c) does not need the orbit to be exceptional.** The statement of the task says "every orbit". One
orbit is enough to refute it, and the choice of `theta_n` gives one for each start `x_0` (the `theta_n`
depend on `x_0`, but the family `T_n` is fixed once `x_0` is).

**Convergent variant.** Replace `sin(g - theta_n)` by `a_n sin(g - theta_n)` with `a_n = (n+1)^(-1/2)`.
Then `T_n -> phi` in `C^l` as `n -> infinity`. The same orbit has `G_{n+1} = G_n + tau^2 a_n`, so
`G_n >= 1/2 + tau^2 (2 sqrt(n+1) - 2)`. This tends to infinity (`square_root_sum_comparison`,
`inverse_square_root_step` for the comparison). The orbit leaves the strip after about `S^6`
steps. So convergence of `T_n` to a limit map, with no rate, does not help. If `sum a_n < infinity` the drift
is bounded (section 4). This is the same dichotomy as in `m1o-no-summable-shortcut` (sum of
the step bounds finite or not).

**Why Moser cannot repair it.** The limit map here is the shear, which has no isolated invariant
curves. For any fixed single map near it the KAM curves exist. The `T_n` are not iterates of any one
map. Invariant curves of the limit say nothing about orbits of `T_n`: the perturbation can be
tuned to the phase of the orbit.

## 4. What is true, route one: telescoping (Lemma A, proved)

**Lemma A.** Let `T_n = phi_n o E_n` with `phi_n = exp(tau_n X_H)` exact, and `E_n` any maps with
`|E_n x - x| <= delta_n`. Let `H = H(G)` have `|H'| <= Lam` on the region the orbit stays in. Then for
an orbit that stays in that region,

    | H(x_N) - H(x_0) | <= Lam * sum_{n<N} delta_n.

*Proof.* `phi_n` does not change `G`, so `H(T_n x) = H(E_n x)`. Then
`|H(E_n x) - H(x)| = |(G' - G)(G' + G)/2| <= Lam |G' - G| <= Lam delta_n`
(`one_degree_of_freedom_difference_of_energies`, J3). Sum over `n`. QED.

**Corollary.** If `T_n = phi_n + r_n` with `|r_n|_{C^0} <= rho = C S^-3` and `tau_n L <= (ln 2)`, where
`L` is the Lipschitz constant of `X_H`, then `E_n = phi_n^-1 o T_n` has
`|E_n x - x| = |phi_n^-1(T_n x) - phi_n^-1(phi_n x)| <= 2 rho`. So

    sup_{n <= N} | H(x_n) - H(x_0) | <= 2 Lam C N S^-3.

This is a bound for `N << S^3`. It is the bound of Theorem 1(a), and it is sharp in `N` there.
It does not give `S^-K`. It also says: if `sum_n delta_n < infinity` the orbit is trapped with loss
`Lam sum delta_n`.

**Lemma A' (slow parameter).** Let `T_n` be exact maps with `T_n = exp(X_{F_n}) + r_n`, `F_n = F(mu_n)` a
`C^1` family of functions and `|mu_{n+1} - mu_n| <= varsigma`. Then
`|F_N(x_N) - F_0(x_0)| <= N ( varsigma |dF/dmu| + Lip(F) |r|_{C^0} )`.
*Proof.* `F_{n+1}(x_{n+1}) - F_n(x_n) = [F_{n+1} - F_n](x_{n+1}) + [F_n(T_n x_n) - F_n(x_n)]`. The first
term is at most `varsigma |dF/dmu|`. The second is `F_n(exp(X_{F_n}) y + r_n) - F_n(y)` with
`F_n(exp(X_{F_n}) y) = F_n(y)`, so it is at most `Lip(F) |r_n|`. QED (hand, two lines).
Use: inside one excursion the flow reduction keeps `L` to `S^(-3(N+1)/2)` for any `N`
(planar slow reduction, section 6), so `mu` moves by that amount per excursion. Across the compact
phase `C` nothing is known (I5).

## 5. What is true, route two: commuting generators and a necessary condition

**Lemma B (common integral, proved).** Let `T_mu = exp(X_{A_mu})`, `mu` in any index set, with Hamiltonians
`A_mu` satisfying `{A_mu, A_nu} = 0` for all `mu, nu`. Then `F = A_{mu_0}` is conserved by every
`T_mu`, hence by every composition `T_{mu_N} o ... o T_{mu_1}`, for **every** sequence `(mu_n)` and every
`N`. No regularity or smallness is needed.
*Proof.* `d/dt F(exp(t X_{A_mu}) x) = {F, A_mu} = 0`. QED.
This is route (i) in its exact form. The reading "common reversing symmetry plus common conserved
quantity" is replaced by "pairwise commuting generators". A common reversing symmetry
does not give a conserved quantity (planar slow reduction section 4, and the reversibility leaf,
which shows reversibility gives no cancellation over trips).

**The order-by-order form.** Write `A_mu = tau H + tau^2 K_mu + tau^3 L_mu + ...` (backward error analysis,
a smooth family; section 7). Then

    {A_mu, A_nu} = tau^3 { H, K_nu - K_mu } + tau^4 ( {H, L_nu - L_mu} + {K_mu, K_nu} ) + ...

The first condition for commuting is `{H, K_nu - K_mu} = 0`, that is `d/dg (K_nu - K_mu) = 0` when `H = H(G)`
with `H' != 0`: the `g`-dependent part of the order-`tau^2` generator must not depend on `mu`.

**Theorem N (necessity at order `tau^2`; parts (a) and (b) proved, part (c) uses a named `sorry`).**
Let `H = H(G)` with `omega = H' >= omega_0 > 0` on a strip. Let `K_mu(G, g)`, `mu` in a compact set `M`, be
`C^2` and jointly continuous in `mu`. Let `T_mu = phi o exp(tau^2 X_{K_mu})` with `phi` the shear.
Put `D(G, g) = max_mu ( - d_g K_mu(G, g) )`, a continuous function.

- (a) For every `G`, `integral D(G, g) dg >= 0`.
- (b) Equality at some `G` holds iff `d_g K_mu(G, .)` does not depend on `mu`.
- (c) If `integral D(G_*, g) dg > 0` at some `G_*`, then there are `c, eta > 0`, `tau_0 > 0` such that for
  every `tau <= tau_0` there is a sequence `(mu_n)` in `M` and a start near `G_*` with
  `G_n - G_0 >= c n tau^2` for all `n <= eta / tau^2`. So the orbit drifts linearly.

*Proof of (a) and (b).* Fix `mu_0`. `D >= - d_g K_{mu_0}` pointwise, and
`integral d_g K_{mu_0} dg = 0` since `K` is periodic. So `integral D >= 0`. If `integral D = 0`, the
continuous function `D + d_g K_{mu_0} >= 0` has zero integral, so it is zero: `D = - d_g K_{mu_0}` for every
`mu_0`. That is (b). The converse of (b) is clear.
*Proof of (c).* At each step the adversary takes `mu_n` that attains `D(G_n, g_n)`. One step gives
`G_{n+1} = G_n + tau^2 D(G_n, g_n) + O(tau^3)` (kick of time `tau^2`, error `tau^4`, and the
shear does not move `G`). The angle advances by `tau omega(G_n) + O(tau^2)`, monotonically. Over
`N ~ eta/tau^2` steps `G` moves by at most `eta`, and the angle covers the circle about `eta omega / tau` times,
which is large. A Riemann sum along a monotone orbit then gives
`sum D(G_n, g_n) >= N ( mean_g D - C (tau + N tau^2 + 1/(N tau)) )`. This is the named `sorry`
`riemann_sum_along_a_shearing_orbit`. QED up to that `sorry`.

**Reading.** If the family `K_mu` has a `mu`-dependent `g`-part, an arbitrary `(mu_n)` pumps `G` at
rate `tau^2` per step. If it does not, the first obstruction moves to the next order and the commutator
`{K_mu, K_nu}` and `{H, L_nu - L_mu}` must be treated. They can be solved order by order when the
`g`-average of `{K_mu, K_nu}` vanishes. No all-order statement is proved here.

## 6. The planar model: the leading generator already depends on `M` (uses J4)

The planar slow reduction (section 8, hand sizes, not proved there) gives the leading excursion map

    g' -> g' - Dphi(G; M),        G -> G - k(M) sin(2 g'),        Dphi = h integral R^-2 dt,
    k = const * integral R^-3 dt,   h = J - G.

As a generator, `A_M = F(M) w(G, g') + U(M) v(G)`, with `F = integral R^-3 dt`, `U = integral R^-2 dt`, `w` the
averaged quadrupole `(1/2 - 3e^2 + (15/2) e^2 cos^2 g')` up to a constant, and `v(G)` from `h`.
The twist is `U v''`.

**The two integrals along the radial arc (proved here).** Let the outer arc be radial, `R'^2 = 2 M0 (1/R - 1/M)`,
from `R = S` to the peak `M` and back. Put `x = R/M`, `mu = S/M`, `s^2 = 1 - x`. The antiderivatives are

    int x^(-3/2) (1-x)^(-1/2) dx = -2 s x^(-1/2),
    int x^(-5/2) (1-x)^(-1/2) dx = -(2/3) s (1 + 2x) x^(-3/2).

Both are checked by differentiation (`antiderivative_of_the_swept_angle_integrand`,
`antiderivative_of_the_quadrupole_integrand`). Both vanish at `x = 1`. So

    int_mu^1 x^(-3/2) (1-x)^(-1/2) dx = 2 sqrt(1-mu) mu^(-1/2),
    int_mu^1 x^(-5/2) (1-x)^(-1/2) dx = (2/3) sqrt(1-mu) (1 + 2 mu) mu^(-3/2).

With `dt = dR / R'` and `R'^2 = 2 M0 (1/R - 1/M)`, one has `int R^-p dt = u_0 M^(3/2-p) int_mu^1 x^(1/2-p)
(1-x)^(-1/2) dx` for the outward half, with the same constant `u_0` for every `p` (it cancels below). Doubling for
the return and using `M = S/mu`:

    U(M) = u_0' S^(-1/2) 2 sqrt(1-mu),
    F(M) = u_0' S^(-3/2) (2/3) sqrt(1-mu) (1 + 2 mu).

The factor `sqrt(1 - mu)` is common. The ratio is

    U / F = 3 S / (1 + 2 mu)        (the_two_integrals_have_a_mu_dependent_ratio).

For `mu = 1/10, 1/4, 1/2` the factor `3/(1 + 2 mu)` is `5/2, 2, 3/2`
(`ratio_at_three_arc_shapes_is_not_constant`). Also `F(M) ~ S^(-3/2) (2/3)(1 + (3/2) mu)`, which is the
"`1 + O(S/M)`" of the task. The **swept angle has a different dependence on `M`**: its factor has no `(1 + 2 mu)`.
(A scratch float quadrature agrees with both closed forms to 6 digits at `mu = 0.001, 0.01, 0.1`. Evidence only.)

**Brackets.** `{w, v} = - w_g v'(G)`. For two arcs with `(F_1, U_1)` and `(F_2, U_2)`,

    { F_1 w + U_1 v, F_2 w + U_2 v } = (F_1 U_2 - U_1 F_2) { w, v }
    (bracket_of_two_combinations_is_a_determinant_times_the_bracket).

`w_g = -15 e^2 cos g' sin g'`-type, not zero, and `v' != 0` is exactly the twist. The determinant is non-zero
as soon as the ratios differ, which they do for different `mu`. **So in this model the generators do not
commute, and the first commutation condition of section 5 fails at the leading order.** The twist that Moser
needs (`v' != 0`) and the commutation that route (i) needs are in conflict in the planar model. This uses J4.

**Hence the planar hypothesis is not "`exp(tau_n X_H) + O(S^-3)` with one `H`".** The `S^-1/2`
shift of `g'` depends on `mu_n` at relative order `mu`, which is far larger than `S^-3`. The
`mu`-dependence enters at the leading order, not in `tau_n` only. The correct class is a one-parameter family
`T(mu)` with `A_mu = F(mu) w + U(mu) v + ...`.

**Heuristic (not proved) for the adversary in that class.** `U` is `S^-1/2` and `F` is `S^-3/2`, so the
angle goes round in `~ S^(1/2)` steps. If `mu_n` is chosen as a function of the phase, the dwell time per
phase interval changes by a factor in the ratio `3/(1 + 2 mu)`. This gives a net kick per revolution
`(r_+ - r_-) integral (w_g)^- dg > 0`, with `r = F/U` ranging in `[r_-, r_+]`. That is a drift of order `S^-3/2`
per step, far faster than the `S^3` steps of section 3. It is the same mechanism as Theorem N (c) with
`D` the best response. I did not prove this: the sizes are J4, and the effect of `g'` changing within one
excursion (a relative `S^-1/2`) is not included.

## 7. A corrected statement (conditional)

**Corrected claim C.** Let `T(mu)`, `mu` in compact `M`, be exact symplectic, smooth in `(mu, tau)`, and equal
to `exp(tau X_{A_mu})`, `A_mu = H + tau H_2(mu) + ... `, up to `O(tau^(K+1))` in `C^l` after
backward error analysis (named `sorry` `backward_error_analysis_to_order_K`). Suppose the truncated
generators commute up to `epsilon`: `|{A_mu^[K], A_nu^[K]}|_{C^0} <= epsilon`. Then for every sequence
`(mu_n)` and every orbit that stays in the region,

    | A_{mu_0}^[K](x_N) - A_{mu_0}^[K](x_0) | <= N ( epsilon + Lam C_K tau^(K+1) ).

*Proof.* The same telescoping as in Lemma A, with `F = A_{mu_0}^[K]`:
`d/dt F(exp(t X_{A_mu})) = {F, A_mu}`, bounded by `epsilon`, plus the remainder times `Lam`. QED
(hand, given backward error analysis).

This is a **finite** time bound, of length `N ~ eta / (epsilon + C tau^(K+1))`. It is long (powers of `S`)
and it grows with `K` when `epsilon = 0`, but it does not give "for all `n`". For all `n` one needs exact
conservation (Lemma B with true commuting Hamiltonians, so not a truncation) or a KAM curve (one autonomous map).
So the target `sup_n <= C S^-K for every K` is out of reach even in the best case. What is reachable is
`sup_{n <= N_K} <= C S^-K` with `N_K` a power of `S` growing with `K`, in a commuting family.

## 8. Strictly smaller statements that remain open

- **Q1 (commutation of the real generators).** Compute `A_mu` for the real planar excursion map to the first
  two orders and decide whether `{A_mu, A_nu}` is `O(S^-K)` for the actual `mu`. Section 6 says no at the
  leading order if J4 holds. A proof or a refutation of J4 (the swept-angle weight `U`, the twist, and
  the `mu`-dependence of both) is a precise leaf.
- **Q2 (what `mu_n` can do).** Replace "`M_n` arbitrary" by a statement about how `M_{n+1}` depends on
  the state after the compact phase. Without it Theorem N says no trapping. Candidates: (i) `mu_{n+1} - mu_n`
  summable (Lemma A' applies), (ii) `mu_n = m(theta_n)` with `theta_{n+1} = theta_n + alpha`, `alpha`
  Diophantine (fibred KAM, Cheng-Wang, unread; the named `sorry` `fibred_invariant_tori_for_quasi_periodic_forcing`),
  (iii) `mu_n` a smooth function of the state `(L, l, G, g')`, which is the autonomous 4-dimensional map
  and not a non-autonomous 2-dimensional one.
- **Q3 (the compact phase).** Show that `C` leaves `(G, g')` fixed to a stated order, or give its effect.
  This is node S2 and is not reduced (planar slow reduction, section 7).
- **Q4 (definition of `H~`).** State the family for which backward error analysis is valid (smooth in
  `tau`), and which `K` and `l` are needed.
- **Q5 (the target).** Replace "`sup_n <= C S^-K` for all `n`" by "`sup_{n <= N_K}`" unless an exact common
  integral or a KAM curve is proved.

## 9. What this means for g2-m1

- The gap floor of the secular-level-set leaf holds for the **model flow** on each level. It holds for a finite
  number of excursions with loss `~ N S^-3` (Lemma A). It is not shown for all `n`.
- The abstract class of `m1o-no-summable-shortcut` is **not** escaped by the structure assumed in this lemma.
  The counterexample here is a different one (an adaptively tuned kick, rather than a divergent sum of signs),
  and it lies inside the class "exact, symplectic, near the time-`tau` map of a twist `H`".
- The structure that could escape it is a restriction on `mu_n` (Q2) or a commuting family (Q1), each a new leaf.

## Not done here

Full tests, ruff, and `--sorries` on `general_theorem.chem.py` were not run. No other file was edited.
