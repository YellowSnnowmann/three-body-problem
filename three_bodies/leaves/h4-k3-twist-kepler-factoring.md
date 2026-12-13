# h4-k3-twist-kepler-factoring: the exact Kepler factors, the exact Kepler mean, and the derived xi^3 divisibility

Lemma `h4-k3-twist-kepler-factoring` (serves core `k3-twist`, kind computation, tractability
3/5). It is the scalar core of strategy S2 (Hamilton-Jacobi two-point return action): factor the
singular Kepler action out of the circuit action **exactly**, prove the exact Kepler mean, and read
the return time `T` and the turns `omega` off the same object so that the `p^4` error is a scalar
correction with no derivative of `1/W`.

Checks: [h4-k3-twist-kepler-factoring.chem.py](h4-k3-twist-kepler-factoring.chem.py).

**Status: proved-conditional, with the literal headline refuted and corrected.** All the algebra
and calculus is shown here (and, where scalar, chemchecked): the exact inner Kepler action and its
period, the exact angle-increment identity with the `I^3` on the turns, the exact outer Kepler
action and its period, the exact Kepler mean by two routes, the exact prefactors, the **exact
three-term split** of the circuit action, the **derived geometric `xi^3` divisibility** of the
coupling (new this pass), and the exact `W^3 W^{-2} = W` cancellation that removes the pole before
any differentiation.

**What this pass changes.** The previous pass read `U-A` in full — the divisibility `U = p^6 xi^3 u`
**together with** the analytic and `C^k` bounds of its quotient. This pass **derives the
divisibility** from the note-95 potential (the monopole and dipole cancel; the quadrupole survives,
§5), so the previous blanket read shrinks to two strictly smaller inputs: the value-level
decomposition `U = -<Psi> + O(p^12 xi^3)` (note 185 (1)) and the `C^9` quotient bound on the
normal-form remainder (the named sorry **U-CK**). The `xi^3` divisibility is no longer read. What is
*not* shown is the differentiated `C^9` bound on the remainder quotient (`U-CK`), the smooth slow
flow at fixed `psi` (`N185-3`), and the chart (`CHART`); the Kepler closed form and the
Hamilton-Jacobi first variation are textbook.

## Sources, and joins made by reading

Read in this pass:

* [Note 185](../notes/185-b-shrinking-band.md) sections 1 to 6, equations (1) to (6). **Read.**
  Taken as the statement to check, not as a proof: `E = -1/(2I^2) + rho B + U + F`,
  `U = -<Psi> + O(p^12 xi^3)`, `F = O(exp(-b0/p^3) xi^3)`, `D(t)`, `xi = W/q0`, the energy
  relation (3), the root (4), the centred twist (5), the exponential comparison (6).
* [h4-k3-twist-hj-action-regularity](h4-k3-twist-hj-action-regularity.md). **Read in full.** The S2
  sibling whose split, `W^3 W^{-2} = W` cancellation, energy root and no-`1/W` conclusion this leaf
  states and checks; its change of variable `E -> psi` (§4.3-4.4) is the exact-`(1-e^2)`-cancellation
  route.
* [h4-k3-twist-ext-poisson-weight-class](h4-k3-twist-ext-poisson-weight-class.md). **Read in full.**
  It derives the exterior Poisson tensor and the weighted class `W_3 = {F = xi^3 f}`, showing no
  operation of note 52 manufactures `xi^{-1}`; its §9 (COUPLING) and §13 (J-INNER) are the sibling
  forms of §5 below. Its own residual is `SIZE-MAJORANT` (the exact `p`-powers and `C^10` bounds of
  note 52 §3), which is exactly this leaf's `U-CK`.
* [h4-k3-twist-scaled-two-point-action](h4-k3-twist-scaled-two-point-action.md) and
  [h4-k3-twist-first-variation-boundary](h4-k3-twist-first-variation-boundary.md). **Read.** The
  exact split `W = I Dlam + 2 pi J + Wred`, the boundary identity, the `d`-singularity of `Phi_K`,
  and the two explicit models that fix the normalisation and signs.
* [r3-k3-twist-chart-split](r3-k3-twist-chart-split.md),
  [r3-k3-twist-N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md),
  [r3-k3-twist-N185-4-all-orders](r3-k3-twist-N185-4-all-orders.md),
  [r3-k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md). **Read.** They carry
  `CHART`, `N185-3`, `N185-4` and the centred-chart form of (5).
* [CORE-H-k3-twist](CORE-H-k3-twist.md) sections 2 and 4. **Read.** Its verdict that the literal
  Kepler split is false and that the parent must be re-based on the centred `t`.

Also read for the geometric computation: [Note 95](../notes/95-b-forced-pair.md) section 1 (the
Jacobi coordinates and the potential `Psi = lam[alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R]`, the
masses `alpha+beta=1`, `nu = alpha beta`), and [Note 52](../notes/52-b-averaging.md) sections 1 and 4
(the exterior chart `xi = S/R` and the `t^3` divisibility of `U`). **Read.**

Not opened in this pass: notes 89, 183, 184, 186, 187. Their content reaches this leaf only through
note 185 and the leaves above; marked quoted-via-leaf. **No paper is used, and nothing rests on a
paper.** No float run was made; no number here is a float.

Named sorries (each is a `sorry` in the program):

* **U-CK** (read; note 185 (1) and note 52 sections 3-4, through the weight-class sibling): the tidal
  quotient `u = U/(p^6 xi^3)` of the F-free averaged potential has `|D^alpha u| <= C_alpha` for
  `|alpha| <= 9` in the section data `(t, z)`, with `C_alpha` free of `p` and `d`; and `U` is free of
  the inner longitude. (The **divisibility** `U = p^6 xi^3 u` is *not* part of this sorry: it is
  derived in §5. `U-CK` stands for the remainder's `C^9` quotient bound.)
* **CHART** (read; note 185 section 3): `q0 = p^2 H^2/K` and the frame `(f, g, m)` are smooth in the
  slow state for `|c| <= 1/2`, `q0 = 1 + O(p)`, `q0 >= 1/2`.
* **N185-3** (read; note 185 section 3, reduced by its r3 leaf): the F-free slow flow at fixed `psi`
  is smooth in the section data `(t, z)` with `p`- and `d`-free bounds through `xi = 0`; the apsides
  move by `O(p^4)` per circuit, so the circuit's `psi`-range differs from `2 pi` by
  `||Delta phi||_{C^8} <= C p^4`.
* **KEPLER-CLOSED** (textbook, quoted; hj-action-regularity): `Phi = int_gamma V.dY = 2 pi L + dPhi`,
  `L = K(-2 eps)^(-1/2)`, `Phi_K = 2 pi L`; `d Phi_K/d eps = 2 pi K(-2 eps)^(-3/2) = T_K`.
* **JACOBI-HJ** (standard HJ, hand; hj-action-regularity): the two-point action solves the
  Hamilton-Jacobi equation on the energy shell and `T = d Phi/d eps`; the first-order tidal shift is
  `dPhi = -(1/(2 pi rho)) int_0^T U dtime`; the apsidal fold is repaired in Delaunay variables.
* **FORCED** (read, quoted; note 185 (6)): restoring `F` changes the circuit action, return time,
  turns and lifted section map in `C^8` by `C eps^(-B) exp(-b0/p^3)`; on the H6 range
  `d >= exp(-a/p^3)` with `a(B - 3/2) < b0` this is below the `O(p^4)` relative error.

## 0. Notation and hypotheses

Note 185 sections 1 to 4. `0 < p < p0`, `|E + 1/2| <= eta p^2` (`E < 0`), fixed unequal inner masses,
fixed bounded slow data, `|c| <= 1/2`. Band `d <= t <= 6d`, `0 < d <= d0`, `j = t/d in [1, 6]`, `F`
omitted unless said. Both sections are near periapsis: `theta = 0` (alignment) or `theta = pi`
(opposition); in both `x = cos theta = +-1`. Write `lam` for the note-95 mass parameter (not the
inner longitude `lambda`), and `gamma = lam nu = rho K nu`.

    I_inf = (-2E)^(-1/2),  I = I_inf + p^2 t,  t = (I - I_inf)/p^2,
    D(t) = t (I + I_inf)/(2 I^2 I_inf^2),  Omega_0(t) = K (rho/(2t))^(3/2),
    q0 = p^2 H^2/K,  xi = W/q0,  W = 1 + e cos psi,  psi = theta - phi,
    e0^2 = 1 - 2 q0 D/(rho K),  W0 = 1 + e0 cos psi,
    e_f^2 = 1 - 2 q_f D/(rho K),  W_f = 1 + e_f cos psi   (frozen at entry),
    P(D) = K I^(-3) (rho/(2D))^(3/2),  tp = 2 pi,  eps = H_out/rho = -p^2 D/rho.

`T` is the elapsed time over one circuit (one outer revolution); `omega` is the number of inner
turns in it, `Dlam = 2 pi omega`. A value statement is about `C^0`; a `C^k(j,z)` statement is about
`d`-differentiated quantities (a `j`-derivative is `d` times a `t`-derivative).

## 1. The lemma, split into claims

* **(K1) Inner Kepler, exact.** Over one revolution of `lambda` the abbreviated action is
  `contour I d lambda = 2 pi I`; the inner period is `T_K = 2 pi I^3`.
* **(K2) Angle increment, exact.** `Dlam = T/I^3 + dlam` with `dlam = int_0^T (dU/dI) dtime`; in
  turns `T = 2 pi I^3 omega - I^3 dlam`. The tidal part is `O(p^4)` relative.
* **(K3) Kepler mean, exact.** The `psi`-mean of `(1 + e_f cos psi)^(-2)` is `(1 - e_f^2)^(-3/2)`,
  and of `(1 + e_f cos psi)^(-1)` is `(1 - e_f^2)^(-1/2)`.
* **(D1) Divisibility, derived.** `Psi = p^6 xi^3 (lam nu r^2 P2 + O(p^2 xi))`, hence (with note 185
  (1)) `U = p^6 xi^3 u`, and no correction carries a `xi^(-1)`.
* **(K5) The split of the circuit action.** **Corrected** (C1): `W = I Dlam + 2 pi J + Wred`, with
  `2 pi J = Phi_K` and `Wred = dPhi = p^3 s`, `s` a scalar of class `C^9`, `d`-free, no `1/W`.
* **(K6) Prefactors and the differentiated error.** `p^3 omega = (K/I^3)(rho/(2D))^(3/2)(1+O(p^4))`
  and `p^3 T = 2 pi K(rho/(2D))^(3/2)(1+O(p^4)) = 2 pi Omega_0(t)(1+O(p^4+p^2(d+eta)))`, each relative
  error `O(p^4)` in `C^8(j,z)` at fixed `psi`, constants free of `p` and `d`.

(K1), (K2), (K3), (K4) and the algebra of (K5) are proved below; (D1) is derived below; the `C^k`
content of (K5) and the sizes in (K6) are the reads `U-CK`, `CHART`, `N185-3`.

## 2. (K1) and (K2): the inner Kepler action and the angle increment (exact)

**The inner Kepler problem.** After the single coordinate change of note 185 section 2 the inner pair
is a Kepler problem with action-angle `(I, lambda)`, `H_K = -1/(2I^2)`. Over one revolution of
`lambda` the abbreviated action is `contour I d lambda = tp I = 2 pi I` exactly: linear in `I` with
`I`-derivative the constant `tp = 2 pi`, so the singular factor is exact and nondegenerate
(`I = 1 + O(p^2) >= 1/2`). Its period is Kepler's: `dI/dE_K = I^3` (`I = (-2E_K)^(-1/2)`), so
`T_K = d(2 pi I)/dE_K = 2 pi I^3` (chem `the_inner_kepler_action_is_exact_and_gives_the_inner_period`).

**The angle increment.** By `U-CK`, the F-free energy `E_0 = -1/(2I^2) + rho B + U` has no inner
longitude, so `I` is constant on the shell and `dlambda/dtime = dE_0/dI = 1/I^3 + dU/dI`. Integrating
over the circuit of time `T`,

    Dlam = T/I^3 + dlam,      dlam = int_0^T (dU/dI) dtime.                              (K2)

With `Dlam = tp omega` this is `T = tp I^3 omega - I^3 dlam` exactly
(chem `the_angle_increment_is_the_circuit_time_over_the_action_cube_plus_the_tidal_part`).

**Size of the tidal part.** By §5 and `U-CK`, `U = p^6 xi^3 u` with `u` of class `C^9` free of `p`
and `d`, `xi = W/q0` and `0 < W = 1 + e cos psi <= 2`, `q0 = 1 + O(p)` (`CHART`). Hence `sup_psi xi <= C`
and `|dU/dI| <= C p^4`: the `I`-derivative acts through `dt/dI = 1/p^2` on a function whose
`t`-derivatives are bounded (the section data are the scaled variables), giving
`|dU/dI| <= C p^6/p^2 = C p^4`. Therefore `|dlam| <= C p^4 T` and the relative size is

    |dlam| / (T/I^3) <= C p^4 I^3 <= C' p^4   (p <= 1, I = 1 + O(p^2) <= 2).              (K2')

So the tidal part is `O(p^4)` relative, and the exact identity (K2) puts the `I^3` on the turns, not
on the time (chem `the_tidal_angle_part_is_p4_relative`).

## 3. (K4): the outer Kepler action and the return time (exact)

The outer motion at the conserved outer energy `H_out = E + 1/(2I^2) = -p^2 D(t)` (exact, since
`E = -1/(2I^2) + H_out` and `D = (-1/(2I^2) - E)/p^2`) is a fixed-`I` autonomous one-degree-of-freedom
problem. Its action over one revolution is, by `KEPLER-CLOSED`,

    Phi = 2 pi L + dPhi,   L = K(-2 eps)^(-1/2),   Phi_K = 2 pi L = 2 pi K(-2 eps)^(-1/2),  eps = H_out/rho.

By Jacobi, the return time is the energy derivative of the same scalar,

    T = d Phi/d eps,   T_K = d Phi_K/d eps = 2 pi K(-2 eps)^(-3/2)  (Kepler's third law).

Substituting `-2 eps = 2 p^2 D/rho` and `(-2 eps)^(-3/2) = p^(-3)(rho/(2D))^(3/2)`:

    p^3 T_K = 2 pi K (rho/(2D))^(3/2).                                                    (K4)

These are exact algebra (chem `the_outer_kepler_action_is_exact_and_gives_the_return_time`,
`the_outer_kepler_period_matches_the_twist_prefactor`). The `dPhi` term is (K5)'s remainder.

## 4. (K3): the exact Kepler mean (proved by hand, two routes)

Let `0 <= e < 1`, `W = 1 + e cos psi`.

**(a) Half-angle reduction (base mean).** With `t = tan(psi/2)`, `d psi = 2 dt/(1+t^2)`,
`cos psi = (1-t^2)/(1+t^2)`, so `W = [(1+e) + (1-e)t^2]/(1+t^2)` and `d psi/W = 2 dt/((1+e) + (1-e)t^2)`.
With `a^2 = 1+e`, `b^2 = 1-e`, `ab = sqrt(1-e^2)`, the standard arctan integral
`int_R dt/(a^2 + b^2 t^2) = pi/(ab)` gives

    int_0^(2 pi) d psi/W = 2 pi/(a b) = 2 pi (1-e^2)^(-1/2),   mean(1/W) = (1-e^2)^(-1/2),

(chem `the_half_angle_reduction_gives_the_base_mean`).

**(b) Square, by a total derivative.** `(y/W)' = (cos psi + e)/W^2` (from `y' = cos psi`,
`W' = -e sin psi`), so

    (1-e^2)/W^2 = 1/W - e (y/W)'   (the polynomial identity (1-e^2) = W - e(e + cos psi)),

and the total derivative `e (y/W)` integrates to `[e y/W]_0^(2 pi) = 0`. Hence
`mean(1/W^2) = (1-e^2)^(-3/2)` exactly (chem `the_total_derivative_identity_for_the_kepler_mean`,
`the_kepler_mean_of_w_inverse_square_is_exact`).

**(c) Eccentric-anomaly route ("by the Kepler period").** Kepler gives
`W = 1 + e cos psi = (1-e^2)/(1 - e cos E)` and `dE/d psi = (1-e^2)^(1/2)/W` (the same orbit relation
solved twice). Substituting `d psi = W dE/(1-e^2)^(1/2)`:

    d psi/W^2 = dE (1 - e cos E)/(1-e^2)^(3/2).

Integrating `E` over `[0, 2 pi]` (the `cos E` term has mean zero, and `int_0^(2 pi) dE = 2 pi`) gives
`mean(1/W^2) = (1-e^2)^(-3/2)` — the note's "by the Kepler period". The algebraic content is the
substitution `W(1 - e cos E) = 1-e^2` and `(1-e^2)/W = 1 - e cos E`
(chem `the_kepler_anomaly_substitution_gives_the_mean`).

Both (b) and (c) are complete hand proofs; the polynomial and substitution identities are
chemchecked, the arctan and the vanishing of `int cos E` are standard calculus. The mean is over one
full turn of the true anomaly; the circuit's `psi`-range is `2 pi + O(p^4)` (`N185-3`), an additive
defect handled in (K5)-(K6).

## 5. (D1): the exact geometric `xi^3` divisibility of the coupling (derived)

This is the new content, and it is what the previous pass read as part of `U-A`.

**The potential, in the exterior chart.** With `Y = R N` (`|N| = 1`) and `z = q/R` (the third body's
offset over the pair, `|z| = r/R`), note 95's potential and `1/|Y + s q| = p^2 xi/|N + s z|`
(`1/R = p^2 xi`) give

    Psi = lam p^2 xi [ alpha/|N + beta z| + beta/|N - alpha z| - 1 ].                    (D1.1)

On the fixed tube `|z|` is small (`|z| = r/R = r p^2 xi <= C p^2 < 1/2`, `r` the bounded inner
radius), so the Legendre expansion of `1/|N + w|` converges uniformly with all derivatives:
`1/|N+w| = 1 - N.w + (3(N.w)^2 - |w|^2)/2 + O(|w|^3)`.

**The two cancellations and the surviving quadrupole.** Summing the two offsets:

* **Monopole:** `alpha + beta - 1 = 0`.
* **Dipole:** `alpha(-beta) + beta(alpha) = 0` — the linear terms cancel (`-alpha beta + beta
  alpha`). Had this failed the leading term would be `O(p^4 xi^2)` and the divisibility below would
  fail; this is the k3 pivot at the geometric level.
* **Quadrupole:** the quadratic terms sum to `(1/2)(alpha beta^2 + beta alpha^2)(3(N.z)^2 - |z|^2)
  = nu |z|^2 P2(N.zhat)` with `nu = alpha beta` and `P2(u) = (3u^2-1)/2`
  (chem `the_monopole_and_dipole_of_the_two_offsets_cancel`, `the_quadrupole_coefficient_is_nu`).

Hence `Psi = lam nu p^2 xi |z|^2 P2 + O(p^2 xi |z|^3)`. With `|z| = r p^2 xi`,

    Psi = lam nu r^2 p^6 xi^3 P2 + O(r^3 p^8 xi^4) = p^6 xi^3 (lam nu r^2 P2 + O(p^2 xi r^3)).  (D1.2)

So `Psi` is **exactly** `xi^3`-divisible, with a holomorphic bounded coefficient on the tube, and no
`xi^(-1)`: the leading factor is `p^6 xi^3`, next `p^8 xi^4 = xi^3(p^8 xi)`
(chem `the_coupling_is_xi_cubed`).

**The mean preserves divisibility.** `xi = W/q0` is independent of the inner longitude `lambda`
(`psi`, `e`, `q0` are slow), so the inner mean satisfies

    <Psi> = xi^3 lam nu <r^2 P2> + O(p^8 xi^4).

**The mean is bounded and smooth with bounded `(t,z)`-derivatives.** `r = |q|` is the inner radius,
bounded in `[1-cp^2, 1+cp^2]` and bounded away from `0`; `P2(N.zhat)` is a bounded trigonometric
polynomial in the inner phase times the slow directions. The inner Kepler circle action is smooth
and nondegenerate on a fixed tube with uniformly bounded derivatives (the leaf
[h4-k3-twist-ext-poisson-weight-class](h4-k3-twist-ext-poisson-weight-class.md) §6/§13, **J-INNER**;
standard: the inner energy is bounded from `0`). Averaging a bounded smooth function of the inner
phase over the mean anomaly is therefore bounded and smooth in the slow state, with `p`- and
`d`-free `C^m(t,z)`-bounds for every fixed `m`. So `<r^2 P2>` is `C^9` in `(t,z)`, `d`-free.

**The averaged potential.** Note 185 (1) writes, with `F` omitted,
`U = -<Psi> + O(p^12 xi^3)` (the normal-form remainder). The remainder is `O(p^12 xi^3)
= xi^3 . O(p^12)`, so its quotient by `xi^3` is bounded. Therefore

    U = p^6 xi^3 u,     u = -lam nu (<r^2 P2> + O(p^2 xi)) + (u_rem),   u_rem = O(p^6).    (D1.3)

The leading coefficient `-lam nu(<r^2 P2> + O(p^2 xi))` is **derived** here: bounded, `C^9` in
`(t,z)`, `d`-free. The only non-derived part is the `C^9` bound on the remainder quotient `u_rem`,
which is the named sorry **U-CK**. **In particular no correction carries a `xi^(-1)`**: (D1.2) shows
the coupling is divisible exactly, and (D1.3) shows the averaged potential is `xi^3` times bounded
data. This is the previous pass's "sole genuine pivot", now resolved at the level of the leading
term and localized, for the remainder, into `U-CK` (the sibling's `SIZE-MAJORANT`).

## 6. (K5) the exact split, and the refutation of the literal "2 pi I + R_K" (correction C1)

**The literal claim is false.** The task states "the circuit action splits exactly into the Kepler
action `2 pi I` plus a tidal remainder `R_K` that is `O(p^4)` relative". Take it literally:
`W - 2 pi I = R_K`, `|R_K| <= C p^4 |2 pi I| = O(p^4)`. But by (K2) the inner part of the circuit
action is the **winding** `I Dlam`, of order `T ~ p^(-3) d^(-3/2)`, while `2 pi I` is `O(1)`. So

    W - 2 pi I = (I Dlam - 2 pi I) + Phi_K + dPhi,   I Dlam - 2 pi I = O(T) = O(p^(-3)d^(-3/2)),

not `O(p^4)`; the claim fails even before `Phi_K = O(p^(-1)d^(-1/2))` is counted. Two independent
reasons (the inner term is the winding, not `2 pi I`; the outer Kepler action is a third,
`d`-singular term) — the same two the S2 siblings record (chem `the_literal_kepler_split_is_false`).

**The exact split.** The circuit is one outer revolution. The inner part is `int_gamma I d lambda =
I Dlam` (`I` constant), and the outer part is `int_gamma V.dY = Phi`. Hence

    W = I Dlam + Phi = I Dlam + Phi_K + dPhi,    Wred := dPhi = W - I Dlam - 2 pi J,         (K5)

with `2 pi J = Phi_K` the outer Kepler action (`J = L = K(-2 eps)^(-1/2)` the outer Delaunay action).
This is exact once `I` is constant and the outer one-form is the Delaunay circulation
(chem `the_circuit_action_split`).

**Sizes.** `I Dlam ~ T ~ p^(-3)d^(-3/2)`; `Phi_K = O(p^(-1)d^(-1/2))`; `Wred = dPhi = p^3 s`,
`s = O(1)` absolute (§7), so

    Wred/(I Dlam + Phi_K) = O(p^6 d^(3/2)) <= O(p^4):

`Wred` **is** `O(p^4)` relative — but relative to the **full** Kepler action `I Dlam + 2 pi J`, not to
`2 pi I` alone (chem `the_tidal_remainder_is_p4_relative_to_the_full_kepler_action`). Any leaf that
writes the circuit action as "`2 pi I` + (Kepler) + (small)", or states an absolute `d`-free object
"`W - 2 pi I`", is wrong. The transferable statement is the relative one,
`W = (I Dlam + 2 pi J)(1 + O(p^4))`, equivalently `T = T_K(1 + O(p^4))` in `C^8`.

## 7. (K5) content: the no-`1/W` cancellation, and the exact mechanism

The k3 pivot is whether a correction can carry a `xi^(-1) = q0/W` pole, which would turn the centred
`O(p^4)` into `O(p^4/d)`. §5 shows the coupling has no `xi^(-1)`; here the action integrand does the
same at the level of the one-form.

**(a) The action route (the S2 mechanism).** The first-order tidal shift of the action is
`dPhi = -(1/(2 pi rho)) int_0^T U dtime` (`JACOBI-HJ`). Parametrize by the true anomaly `psi`. The
exact outer clock gives `dtime/d psi = q0^(3/2)/(sqrt(K) p^3 W^2)` (from `dchi/dtime =
sqrt(K q0) p^3 xi^2`, `xi = W/q0`, `dchi/d psi = 1 + O(p^4)`). With `U = p^6 xi^3 u = p^6 (W/q0)^3 u`,

    U dtime = p^6 (W/q0)^3 u . q0^(3/2)/(sqrt(K) p^3 W^2) d psi = (p^3/sqrt K) W u/q0^(3/2) d psi.

The `xi^3` meets the clock's `1/W^2`: `W^3/W^2 = W`, **one positive power** of `W`. With `u` bounded
(D1.3) the integrand `W u` is a bounded smooth function of `psi` and the section data (no `1/W`), so

    dPhi = p^3 s,    s = -(1/(2 pi rho sqrt K q0^(3/2))) int_0^(2 pi) W(psi) u(psi; t,z) d psi,

with `|s| = O(1)` and, differentiating at fixed absolute `psi` with `D(Wu) = (cos psi D e) u + W D u`
and `|De|, |Du| <= C` (`U-CK`), `||s||_{C^9(t,z)} <= C` `d`-free (chem `the_w_cubed_measure_cancellation`).

**(b) The frozen-limit dichotomy, exactly.** If a correction carried one factor `xi^(-1) = q0/W`
(weight 2, not 3), the same measure would leave a single `1/W`: `int d psi/W =
(1-e^2)^(-1/2) = O(d^(-1/2))` at the apocentre (an integrable square-root, not a log), and the
relative error below is `O(1/d)`. So the no-`1/W` property is **exactly** the
boundedness of `u` after the `xi^3` extraction — the content of §5. Quantitatively, with
`mean(1/W^n) = c_n (1-e^2)^(1/2-n)` (`c_1 = c_2 = 1`, `c_3 = 1+e^2/2`), a `1/W` in a correction
gives a relative error
`mean(1/W^3)/mean(1/W^2) = (c_3/c_2)(1-e^2)^(-1) = O(1/d)` (exponent `(1/2-3)-(1/2-2) = -1`); this is the
exact mechanism by which the centred `O(p^4)` would degrade to `O(p^4/d)`
(chem `a_one_over_w_correction_would_cost_the_inverse_width`).

## 8. (K5) content: the `psi`-clock factoring (the direct turns route)

For the turns directly, the `psi`-clock form of the time integrand factors through the **frozen**
denominator. From `dtime/d psi = q0^(3/2)/(sqrt(K) p^3 W^2)`,

    p^3 dT/d psi = (q_f^(3/2)/sqrt K) W_f^(-2) F1 F2 F3 F4,
    F1 = (q0/q_f)^(3/2),  F2 = (W_f/W0)^2,  F3 = (W0/W)^2,  F4 = d psi/dchi,          (8.1)

checked in integer powers in the program
(`the_time_integrand_factors_through_the_frozen_denominator`). The only singular factor is the exact
`W_f^(-2)`. Each `F_i = 1 + X_i` is pole-free:

* **F1.** `|q0 - q_f| <= C p^4` (`N185-3`), `q_f >= 1/2` (`CHART`), so `|X_1| <= C p^4`, no `W_f`.
* **F2.** `(W_f - W0)/W0 = -(e0 - e_f) cos psi/W0` exactly
  (chem `the_frozen_weight_difference_factors_through_the_eccentricity_shift`); `|e0 - e_f| <= C p^4 d`
  and `W0 >= c d`, so the `d` cancels: `|(W_f - W0)/W0| <= C p^4`
  (chem `the_eccentricity_ratio_over_the_frozen_weight_is_relative_p4`). The division is by `W0`, not
  `W_f`.
* **F3.** By `U-CK`, `F3 = (1 + p^4 W0^2 k)^(-2)`; `W0 <= 2`, so `|X_3| <= C p^4`, no division by `W`.
* **F4.** `F4 = dpsi/dchi = (1 + p^4 G_psi)^(-1)` (`N185-3`); `|X_4| <= C p^4`.

So `F1 F2 F3 F4 = 1 + X`, `||X||_{C^8(j,z)} <= C p^4` at fixed `psi`, and `X` carries no `W_f^(-1)`.

**The frozen reciprocal-power bound.** `W_f >= c d` (floor, chem `the_frozen_denominator_floor`) and
`D^m(W_f) = O(d)` for `m >= 1` (from `1 - e_f^2 = 2 q_f D/(rho K)`, `D = d j g(j)`), so
`|D^m W_f/W_f| <= C` and Faa di Bruno gives `D^m(W_f^(-n)) = O(W_f^(-n))` for every `n >= 1` and
`m <= 8` (chem `the_relative_derivative_of_the_frozen_reciprocal_power_stays_bounded`). No
differentiation creates a `1/W` pole.

## 9. (K6): the prefactor assembly and the differentiated error

**The time.** Integrate (8.1) over the circuit's `psi`-range, splitting
`p^3 T = (q_f^(3/2)/sqrt K)[ M + E_bulk + E_end ]` with `M = int_{psi_0}^{psi_0+2 pi} d psi/W_f^2 =
2 pi(1-e_f^2)^(-3/2) = 2 pi S` by (K3). `M` is `psi_0`-independent (periodic integrand). Leibniz and
the reciprocal bound give `||E_bulk||_8 <= C p^4 S`, and `E_end` (a sliver of length `<= C p^4` where
`W_f >= 1`) gives `||E_end||_8 <= C p^4`. With `R = (E_bulk + E_end)/(2 pi S)` and
`(q_f^(3/2)/sqrt K) 2 pi S = 2 pi K(rho/(2D))^(3/2)` exactly (chem `the_exact_prefactor_of_the_twist`),

    p^3 T = 2 pi K (rho/(2D))^(3/2)(1 + R),   ||R||_{C^8(j,z)} <= C p^4,   C free of p and d.

**The turns.** From (K2), `p^3 omega = p^3 T/(2 pi I^3) + p^3 dlam/(2 pi)`; the second term is
`O(p^4)(K(rho/(2D))^(3/2))` by (K2'), so

    p^3 omega = (K/I^3)(rho/(2D))^(3/2)(1 + O(p^4))     in C^8(j,z),  free of p and d.        (K6a)

*(Correction to the earlier pass's literal T-prefactor: `T = 2 pi I^3 omega` gives
`p^3 T = 2 pi K(rho/(2D))^(3/2)`, so a literal `p^3 T = 2 pi(K/I^3)(rho/(2D))^(3/2)` — with `I^3` in
`T` — is false; `I^3` cancels in `T` (chem `the_return_time_prefactor_has_no_action_cube`).)*

**Against `Omega_0(t)`.** Dividing the (K6) form for `T` by `2 pi I^3`,
`t/D = 2 I^2 I_inf^2/(I + I_inf) = I_inf^3(1 + O(p^2 t))`, so `(t/D)^(3/2) = 1 + O(p^2(d+eta))`
(chem `the_chart_ratio_t_over_D_is_one_plus_order_p_squared`) and

    p^3 T = 2 pi Omega_0(t)(1 + O(p^4 + p^2(d+eta))),
    p^3 omega = Omega_0(t) I^(-3)(1 + O(p^4 + p^2(d+eta))).

**The differentiation is at fixed absolute `psi`.** There is no `psi_0`-shift inside the integrand,
so no apocentre term enters. This is obligations (1) and (5) of k3: the `O(p^4)` is a **scalar
multiplicative correction** to a mean at the same scale (chem
`the_multiplicative_correction_keeps_the_mean_scale`), not a differentiated `1/W`.

## 10. Frame and chart terms, and every `d`-dependent derivative

* **Frame.** The frame one-form contributes one frame angle per circuit
  `IOm = -(3 pi nu/4) p^4 + O(p^5)`, absolute `O(p^4)`; against the leading circuit action
  `~ p^(-3) d^(-3/2)` this is relative `O(p^7 d^(3/2)) <= O(p^4)`. The frame terms cancel in `psi`
  exactly (`N185-3`); they enter `U` only by deforming the coefficient `u` (`U-CK`).
* **Chart.** The physical-minus-transformed changes of `N, zeta, xi` are `O(p^7 xi^4)` with
  derivatives (note 185 section 2, read); after extracting `xi^3` they are below the `p^4` relative
  scale. `D`'s own `j`-derivative is `O(d)`, so `D = d j g(j)` with `g, g' in [1/2, 2]`.
* **The `t_B` shift.** In the **physical** chart `t_B = D_B = -rho B_phys/p^2` the exact shift is
  `D_B - D(t) = p^4 Theta`, `Theta = (gamma/2) W0^3(1 + O(p^2)) > 0` at a periapsis section, so
  `x = p^4 Theta/D ~ p^4/d` and the twist relative error is `(1+x)^(3/2) - 1 = O(p^4/d)`
  (chem `the_physical_chart_shift_is_relative_p4_over_d`). This is a chart artefact, valid only for
  `d >= C p^4`; below `d < p^4 theta_m/12` the physical band maps to centred `t < 0`, so the
  `O(p^4/d)` form is vacuous over most of H6.
* **Every `d`-power.** `d` enters only through `t = d j` (a `j`-derivative gains a factor `d`,
  chem `the_j_derivative_gains_at_most_a_power_of_d`) and through the floor `W_f >= c d` used in
  relative form. Neither produces `xi^(-1)`. The only `d`-singular piece is the closed-form `Phi_K`,
  and it is removed exactly.

## 11. Restoring `F`

Sections 2 to 10 omit `F`. Note 185 (6) compares the circuit map with `F` and without it in the same
coordinates: the difference is `C eps^(-B) exp(-b0/p^3)` in `C^8`, for a fixed `B`. With
`d >= exp(-a/p^3)` and `a(B - 3/2) < b0`, `eps^(-B) exp(-b0/p^3) <= p^(-B)exp(-(b0 - aB)/p^3)` is
below the twist-relative `p^4`. **This is the read FORCED**, quoted from note 185 (6).

## 12. What is proved, what is conditional, what is open

| Item | Status |
|---|---|
| (K1) inner Kepler action `2 pi I` exact, period `2 pi I^3` | proved (exact; chemlean) |
| (K2) `Dlam = T/I^3 + dlam`, `T = 2 pi I^3 omega - I^3 dlam` | proved (exact; chemlean) |
| (K2') tidal part `O(p^4)` relative | proved given §5/U-CK/CHART |
| (K3) `mean(1/W^2) = (1-e^2)^(-3/2)`, base mean | proved by hand (two routes); polynomial/substitution part chemchecked |
| (K4) outer action `Phi_K`, `T_K = dPhi_K/deps`, `p^3 T_K = 2 pi K(rho/(2D))^(3/2)` | proved (exact; chemlean) given KEPLER-CLOSED |
| (D1) mixing: monopole and dipole cancel, quadrupole `nu` survives | **proved** (exact; chemlean) |
| (D1) `Psi = p^6 xi^3(lam nu r^2 P2 + O(p^2 xi))`; `U = p^6 xi^3 u`; no `xi^(-1)` in the coupling | **proved** (exact powers; chemlean) given note 185 (1) |
| (D1) leading tidal coefficient bounded, `C^9(t,z)`, `d`-free | proved given the standard inner-flow uniformity (J-INNER) |
| (K5) exact split `W = I Dlam + 2 pi J + Wred` | proved (exact; chemlean) |
| (K5,C1) literal "`W = 2 pi I + R_K`, `R_K = O(p^4)` relative" | **REFUTED** here and in the S2 siblings |
| (K5) `Wred` is `O(p^4)` relative to the full Kepler action | proved (exact order count; chemlean) |
| (§7a) no-`1/W` `W^3 W^(-2) = W` (action integrand) | proved (exact; chemlean) given §5/U-CK |
| (§7b) the `1/W` counter-model mechanism `O(p^4/d)` | proved (exact exponent; chemlean) |
| (§8) `psi`-clock factoring through `W_f^(-2)`; F1-F4 pole-free; reciprocal bound | proved (exact) given N185-3/CHART/U-CK |
| (K6) `p^3 T`, `p^3 omega` prefactors and the `O(p^4)` differentiated error | proved given §5/U-CK/CHART/N185-3 |
| (C2) literal `I^3` in the `T` prefactor | **REFUTED** (the `I^3` cancels in `T`) |
| frame/chart terms, `t_B` shift `O(p^4/d)` | proved (exact) given note 185 §2 |
| (§11) `F`-restoration | read (FORCED = note 185 (6)) |
| `U-CK` (remainder quotient `C^9` bound) | **read** (note 52 §3-4) — the leaf's residual analytic input |

**Where this could still fail.** If the normal-form remainder quotient `u_rem` carried a `xi^(-1)`
(weight 2, not 3), then in (§7b)'s mechanism `W^3 W^(-2) = W` would become a `1/W`, the `psi`-integral
would gain a `(1-e^2)^(-1/2)` square-root factor, and the centred error would become `O(p^4/d)`. §5 shows the **coupling** has
no `xi^(-1)` and its leading tidal coefficient is bounded smooth, so this danger is located exactly
in the remainder quotient bound `U-CK` (equivalently `SIZE-MAJORANT`), which is note 52's content. No
fresh failure mode exists in the exact algebra: (K1)-(K5) and the (D1) power count are exact.

**What this pass changes over the previous one.** The previous pass read `U-A` in full and carried
the tidal part `O(p^4)` on it. This pass derives the `xi^3` divisibility geometrically (§5), so the
read shrinks to `U-CK` (the remainder quotient's `C^9` bound) and the value-level note-185 (1); the
Kepler mean is given a second (eccentric-anomaly) proof; and the `1/W` failure mode is stated with
its exact exponent. What it supplies to the parent: the exact Kepler actions and periods, the exact
angle-increment identity with the `I^3` on the turns, the exact Kepler mean the `C^8` error is
measured against, the corrected three-term split (C1), the derived coupling divisibility (D1), the
exact no-`1/W` cancellation, and the differentiated `O(p^4)` prefactors (C2).

**Strict closure: no.** `U-CK`, `CHART`, `N185-3` (reads), the textbook `KEPLER-CLOSED`/`JACOBI-HJ`
and the quoted `FORCED` remain; no second agent has checked this whole argument. This leaf closes no
H node and supplies neither S, T2 nor T3.

## 13. Checks run

`uv run chemlean three_bodies/leaves/h4-k3-twist-kepler-factoring.chem.py` prints

    not finished (29 theorems; resting 1 on sorry, 23 on assumptions)

and exits 0. `uv run chemlean --sorries` on the same file lists exactly `U-CK`, `CHART`, `N185-3`,
`KEPLER-CLOSED`, `JACOBI-HJ`, `FORCED`. `uv run ruff check` -> `All checks passed!`;
`uv run ruff format --check` -> `1 file already formatted`. The program checks scalar, polynomial
and geometric-power identities and bounds only; it proves no dynamics and no integral. No float run
was made. The full-repo checks (`ruff`, `pytest`, `--sorries general_theorem.chem.py`) belong to the
final judge. Only this file and its program were written; no round-1/2/3 leaf, no note and no
chemlean source was edited; no commit was made.
