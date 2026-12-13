# r2-g2-m1-leg-is-secular-flow: is the outer leg a secular flow?

Node M1 of `LEAF_B.md`, kind new-math. Status: **refuted as stated; a corrected statement is
reduced to three named sorries.** The statement fails as written (section 1). F1 (phase, ill-posed
in the full state) holds as stated. F3 (octupole at `S^-5/2`) rests on the mean-torque formula, which an
independent sympy recomputation confirmed, and on AV for the third moment, which is not proved (J5), so
as a refutation of `S^-3` it is conditional on sublemma 1. F2 is a fact about the model for repeated
trips, not a counterexample to one leg, since `tau << T_coll`.
What is true and proved is the leg time tau, the leg turning angle and the leg weight tensor
(section 3.1), and the first-order form of the leg map (section 4). Checks:
`r2-g2-m1-leg-is-secular-flow.chem.py` (14 theorems, 3 named sorries).

## Joins by reading, and sources

- **Read for this version:** `LEAF_B.md`, `leaves/README.md`, `m1o-reentry-same-pair-gap-floor.md`
  (called REENTRY) and `m1o-quadrupole-secular-classification.md` (called CLASS), both in full.
  The chemlean `language.md` and `sorry.md` were read as far as needed.
- **Sources not read:** Kozai 1962, Lidov 1962, the textbook treatments of second-order averaging,
  Gauss planetary equations. Nothing rests on them. Every formula used is re-derived here, taken from
  REENTRY or CLASS, or marked as a hand join.
- **Taken from REENTRY and not audited here:** the Jacobi equations (REENTRY section 1), Theorem A
  (floor, bootstrap, the box), the Kepler moment `M2`, lemma AV (the idea of the corrector) and
  PC. They are hand joins there.
- **Taken from CLASS and not audited here:** the reduced flow `Phi(x, omega; h)`, the cubic `R3`, and
  part (F) (the polar plane `h = 0` reaches `e = 1` in finite time).
- **HAND JOIN J1.** The outer leg is a Kepler conic up to a relative error `O(S^-2)` in `R(t)`.
  Reason: the terms of order `r` in `Y''` cancel (REENTRY section 1, proof of (E): the first-order terms of
  `beta g(Y + alpha q) + alpha g(Y - beta q)` cancel), and the remainder is `12 M0 alpha beta r^2/(theta R)^4`.
  The effect of that remainder on the leg is not integrated here.
- **HAND JOIN J1b (added in review).** J1 bounds `R(t)` only. The pair's quadrupole also exerts a
  torque on the outer body, so `h` changes over the leg by `delta h = O(tau) = O(S^-3/2)`, the size of
  `h` itself in the REENTRY radial family. Then `psi`, `N_eff` and `lambda_2` (which use the constant
  launch `h`) are accurate only to `O(S^-2)` absolute in `psi`. The effect on the spin change is
  `psi * tau = O(S^-7/2)`, so section 4 is unaffected at the orders used, but the closed forms of
  section 3.1 for `psi` and `Q_out` are for constant `h` and are not claimed beyond that.
- **HAND JOIN J2.** Closed forms of `L`, `psi`, `Q_out` (section 3.1) by the angle law `dt/R^3 = dtheta/(h R)`.
  The radial limit is checked by chemlean. The general closed form is checked against a float
  quadrature only (section 8).
- **HAND JOIN J3.** The octupole mean torque formula of section 3.3 was derived with sympy. The chem file
  checks it on 6 values of `e` and 3 directions (exact), not for symbolic `e`.
- **HAND JOIN J4.** The homological equation `X_K G = f - fbar` holds as a polynomial identity. The chem
  file checks it at 14 by 14 rational points. The degree count (at most 5 in `(c, s)` and in `(e, b)`) is
  by hand.
- **HAND JOIN J5.** Everything in sections 4 and 5 that is not marked proved: the second-order averaging
  with explicit constants and the C^1 statement.
- **Float run (evidence, not proof).** Section 8. The script is in the scratch area and is not kept.

## 0. The claim, as it was given

> Planar, same-pair hypotheses of REENTRY Theorem A. There are `tau(S, M) = c_* S^(-3/2) (1 + O(S/M))` and
> `C_1` with, in C^1 on the box, `|Phi_{S,M} - exp(tau X_Hsec) o R_psi| <= C_1 S^-3`. So the per-trip spin
> change is the time-`tau` flow increment of `H_sec`, and composing trips composes flows of one vector field.

## 1. What is wrong with it

**F1. Full-state C^1 is false and ill-posed.** The state has a fast phase `l` (mean anomaly of the inner
pair). Over the leg `l` advances by `n(I) t*`, with `t* ~ M^(3/2)`. Its derivative in `I` is
`t* n'(I)`, unbounded as `M -> infinity`, not `O(S^-3)`. The right object is the slow part `(I, A)` of
the state, together with the Kepler shear `K_{t*}: l -> l + n(I) t*`. (Section 5.)

**F2. "Bounded rotation along a level set" is false in the planar problem.** (This is a limit of the
model over many trips. It does not contradict one leg: `tau ~ S^-3/2` is far below `T_coll`.) In a planar motion the
tidal axis `N(t)` lies in the orbit plane, so the inner angular momentum is perpendicular to `N`: `h = j.N = 0`
for all time. In CLASS this is the **polar plane**, and CLASS part (F) says every orbit of the frozen-N flow
except the circular pole reaches `e = 1` (pericentre 0) in finite time. So the frozen-axis flow does not
keep a floor. Section 3.2 gives the time.

**F3. The error `S^-3` is false for unequal masses.** The octupole term of the tide has the weight
`(beta - alpha) R^-4` and its mean torque is not zero. Its contribution to the leg map is exactly of order
`S^-5/2`. So `exp(tau X_Hsec)` with the quadrupole `H_sec` is only an `S^-5/2` approximation unless
`m_i = m_j`. The identity (chem `octupole_weight_is_mass_asymmetry`, `octupole_mean_torque_formula`):
`n = 3` term of `W` has coefficient `beta^2 - alpha^2 = beta - alpha`. (Section 3.3.)

Also, in order of lesser weight:

**F4. `R_psi` is the wrong frame change.** The weight `N N^T R^-3` is concentrated at the **apse** of the
leg (the peak), so the effective axis is `N_eff` = the direction of `Y` at the peak. It is turned by `psi/2`
from the launch direction `N0`, not by `psi`. The weighted tensor is also not rank one: its small eigenvalue
is a fraction `nu = O(lambda)` of the trace, with `lambda = L_out^2/(M0 S)`. (Section 3.1.)

**F5. `c_*` is independent of `M` and of `L_out` only in a limit.** The hypothesis `L_out^2 <= c S` gives
`lambda = O(1)`, not small. Then `tau` depends on `lambda`. With the bound `L_out <= H_B` of REENTRY
Theorem A, `lambda = O(1/S)` and `c_*` is as stated. The factor `(1 + O(S/M))` is the explicit
`f(rho) = sqrt(1 - rho)(1 + 2 rho)` with `rho = S/M`. It tends to 0 as `M -> S`. So "tau bounded below
uniformly in M" needs `rho <= rho_max < 1`. (Section 3.1.)

**F6. "Composing trips composes flows of one vector field" does not follow.** Trip `n + 1` has a new
axis `N_{n+1}` and starts after the compact phase (node S2), which is not controlled here. The per-trip
map is the time-`tau_n` flow of the *same family* `H_sec(. ; N)`, but in coordinates relative to
`N_n`. The relative angle `omega_{n+1}` is set by S2. If `N_{n+1} = N_n` and S2 acts as the identity in
relative coordinates, the composition is one flow. Nothing here shows that. (Section 6.)

**F7. At accuracy `S^-5/2` there is no flow content.** `exp(tau X) = id + tau X + O(tau^2)` and
`tau^2 = O(S^-3)`. So the claim "`Phi` is a flow" is a first-order statement (Theorem B of REENTRY already
has it) unless the error is below `S^-5/2`. The second-order term `tau^2 X^2/2` is itself of size `S^-3`,
so with an unspecified `C_1 S^-3` it lies inside the allowed error: the stated claim cannot tell the flow
from `id + tau X`. Flow content needs the constant of the `S^-3` term to be pinned, or an error below
`S^-3`, and F3 and F4 must be repaired first.

## 2. The corrected statement (reduced)

Setting. Planar, masses `(m_i, m_j, m_k)`, `alpha = m_j/kappa`, `beta = m_i/kappa`, `gamma = M0`. The
launch box of REENTRY Theorem A with the extra data: `L_out = h <= H_B`, eccentricity `e in [e_-, e_+]`
with `0 < e_- < e_+ < 1`, and `rho = S/M <= rho_max <= 3/4`. Slow variables `z = (I, A)` with `A` the
eccentricity vector (inertial frame). Write `w2 = R^-3`, `w3 = R^-4`. Then:

**(C1) proved.** The leg time `tau := integral over the leg of R^-3 dt` of the exact Kepler outer leg is

    tau = (2 gamma/h^3) (phi - eps sin phi),   eps cos phi = 1 - lambda,   lambda = h^2/(gamma S),

with `eps` the outer eccentricity. For `lambda -> 0`:
`tau = c_* f(rho) S^(-3/2)`, `c_* = 2 sqrt 2/(3 sqrt gamma)`, `f(rho) = sqrt(1 - rho)(1 + 2 rho)`. Also

    c_* S^-3/2 <= tau <= sqrt 2 c_* S^-3/2   for 0 < rho <= 3/4 (lambda -> 0),

`f = 1 + 3 rho/2 + O(rho^2)` and `max f = sqrt 2` at `rho = 1/2`. The turning angle of `Y` over the leg is
`psi = 2 phi = 2 sqrt(2 lambda (1 - rho)) (1 + O(lambda))`, that is `psi = O(h/sqrt(gamma S))`.

**(C2) proved (hand + chem).** `Q_out := integral N N^T R^-3 dt = lambda_1 N_eff N_eff^T + lambda_2 N_eff^perp N_eff^perp^T`
with `N_eff` the direction of `Y` at the peak, closed forms in section 3.1, `lambda_1 + lambda_2 = tau` and
`lambda_2/tau = (6/5) lambda (1 + O(rho))`.

**(C3) conditional on AV-explicit, sublemma 1.** The slow part of the leg map satisfies

    z_out = z_in + X_{H[Q_out]}(z_in) + (octupole) + R_2,

where `H[Q]` is the quadrupole secular Hamiltonian, which is **linear in the tensor** `Q` (section 4), and
`R_2 = O(S^-3) + O(tau^2)`, with `O(tau^2) = O(S^-3)`. The octupole term is

    mu (beta - alpha) ( integral R^-4 dt ) X_{H_3}(z_in),   integral R^-4 dt = (2 sqrt 2/(5 sqrt gamma)) S^-5/2 (1 + O(rho + lambda)),

with `H_3` given by section 3.3. It vanishes iff `m_i = m_j` or the angular factor vanishes.

**(C4) not proved.** The C^1 version in the slow variables, and the full ordered-exponential statement
(`exp` of the weighted sum `w2 H_2 + w3 H_3`, with the endpoint corrector) with error `S^-3` uniform in `M`:
sublemma 2.

**(C5) negative, proved from CLASS (F) (section 3.2).** The frozen-axis planar flow has no compact level
sets in `(e, omega)`: each non-circular orbit reaches `e = 1` in a finite `tau`-time.

## 3. Proofs

### 3.1 The exact outer leg (C1, C2)

*J1:* take the outer leg as a Kepler conic with `R'' = -gamma/R^2 + h^2/R^3` (angular momentum `h`,
`R^2 theta' = h`). Then `dt/R^3 = dtheta/(h R)` and `R = p/(1 + eps cos theta)`, `p = h^2/gamma`. So
`1/R = (1 + eps cos theta)/p` and

    integral R^-3 dt = (gamma/h^3) integral (1 + eps cos theta) dtheta.

The leg: `theta` runs from `pi - phi` (where `R = S`) up to the apse `pi` and on to `pi + phi`. Here
`eps cos phi = 1 - p/S = 1 - lambda`. The sine terms add, and

    tau = (gamma/h^3) [2 phi - 2 eps sin phi] = (2 gamma/h^3)(phi - eps sin phi).

`psi = 2 phi`. For the tensor put `chi = theta - pi` and `N = -(cos chi, sin chi)` in the apse frame, so

    lambda_1 = (2 gamma/h^3) [ (phi/2 + sin(2 phi)/4) - eps (sin phi - sin^3 phi/3) ],
    lambda_2 = (2 gamma/h^3) [ (phi/2 - sin(2 phi)/4) - eps sin^3 phi/3 ],

the cross term cancelling between the outgoing and returning halves. Their sum is `tau`.

*Radial limit* (`h -> 0` at fixed `M`, so `lambda -> 0` and `eps -> 1 - lambda rho`; the leg is then the
radial Kepler leg with peak `M`). Directly: `R'^2 = 2 gamma (1/R - 1/M)`. Put `R = S x`, `rho = S/M`:

    tau = (2/sqrt(2 gamma)) S^-3/2 integral_1^(1/rho) x^(-5/2) (1 - rho x)^(-1/2) dx.

An antiderivative is `F = -(2/3) sqrt(1 - rho x) x^(-3/2) (1 + 2 rho x)`. Its derivative times
`x^(5/2) sqrt(1 - rho x)` is 1: chem `radial_antiderivative`, an exact polynomial identity. `F(1/rho) = 0`,
so the integral is `(2/3) f(rho)` and `tau = (2 sqrt 2/(3 sqrt gamma)) f(rho) S^-3/2`. The facts on `f`
(chem `radial_leg_factor_squared`, `radial_leg_factor_is_at_least_one_for_small_rho`): `f^2 = 1 + 3 rho - 4 rho^3`,
`2 - f^2 = (2 rho - 1)^2 (rho + 1)`, and `f >= 1` for `rho <= 3/4`. QED for the limit.

The `lambda` correction: expanding `phi - eps sin phi` in `lambda` gives `1 + O(lambda)`; the float check of
section 8 shows `0.15 lambda` to `0.2 lambda`. The coefficient is not derived here. For the whole box
(REENTRY Theorem A: `h <= H_B`), `lambda <= H_B^2/(gamma S)`.

*Axis defect.* For `rho = 0`, `phi^2 = 2 lambda`, `1 - cos chi ~ chi^2/2`: `lambda_2 ~ phi^5/10` and
`tau ~ phi^3/6` (chem `weighted_axis_is_rank_one_up_to_lambda`), so `lambda_2/tau = (3/5) phi^2 = (6/5) lambda`.
For `rho > 0` the ratio is smaller (float: 0.96 lambda at `rho = 0.1`). So `Q_out` is a rank-one matrix
`tau N_eff N_eff^T` only up to a relative `O(lambda)`.

### 3.2 The planar flow is the polar flow (F2, C5)

In the plane every `N(t)` is in the plane and `s = q x u` is perpendicular to it, so `h_CLASS = j.N = 0`,
`Theta = 0`. With the notation of CLASS section 2, `x = 1 - e^2 = eta^2`, and `R3 = x (F + 5 - 6x)(10 - F - 9x)`
(CLASS 5.5). For `-5 < F < 10` the orbit reaches `x = 0` after the **finite** time

    T_coll(F) = (1/(4 eps)) integral_0^(x_max) dx / sqrt(R3),   x_max = min((F + 5)/6, (10 - F)/9),

since `R3 ~ c x` near 0. At `x = 0` the pericentre is `a (1 - e) = 0`. The level `F = 1` is the circular
saddle (only the circular orbit and its stable and unstable manifolds, which also reach `e = 1`).

In the signed planar variable `G = L eta` the averaged flow could be continued through `G = 0`. Physically
this is a collision of the inner pair. The floor `d` is violated first. The averaged model is also invalid
before this (the eccentricity near 1 breaks the averaging constants, which carry `1/(1 - e)`).

**Consequence.** Let `tau_n >= tau_min = c_* S^-3/2` for all `n`. If all axes were the same `N0` and the
compact phase were the identity on `(x, omega)` (F6), then after `T_coll(F)/tau_min` trips the pericentre
reaches the floor. So at most about `T_coll(F)/tau_min` trips. This is the planar form of REENTRY's remark that the sign of the loss is the
sign of `(P.N0)(Q.N0)`. It is a statement about the model and says nothing about the real orbit unless
S2 and AV hold.

### 3.3 The octupole term (F3)

The tide potential of the pair on the third body is `W = mu [1/(beta |Y - beta q|) + 1/(alpha |Y + alpha q|)]`
(REENTRY section 1). By Legendre's expansion, the order `n` part is

    W_n = mu r^n R^-(n+1) P_n(q.N/r) (beta^(n-1) + (-1)^n alpha^(n-1)).

With `alpha + beta = 1`: `n = 2` has coefficient 1, `n = 3` has `beta^2 - alpha^2 = beta - alpha`,
`n = 4` has `beta^3 + alpha^3 = 1 - 3 alpha beta` (chem `octupole_weight_is_mass_asymmetry`).
So the octupole `W_3 = mu (beta - alpha) R^-4 ((5/2)(q.N)^3 - (3/2) r^2 (q.N))` is absent exactly for equal
masses (this is the sibling leaf `m1o-equal-mass-octupole-vanishing`, where the hexadecapole survives, weight
`R^-5`).

The z-part of `q x grad W_3` averaged over a Kepler orbit (`a = 1`, `N = (cos th, sin th)` in the `(P, Q)`
frame) is

    <q x grad W_3>_z = mu (beta - alpha) (15/16) a^3 e (35 e^2 sin^2 th - 27 e^2 - 1) sin th.

It is not identically zero. The same program computes the quadrupole value `(15/2) a^2 e^2 cos th sin th`
that REENTRY uses (chem `quadrupole_mean_torque_formula`). At the REENTRY family (`P.N0 = 3/5`, `Q.N0 = -4/5`)
and `e = 1/2` the angular factor `e (35 e^2 sin^2 th - 27 e^2 - 1) sin th` is `0.86`: nonzero.
The `R^-4` weight on the parabolic leg: `integral R^-4 dt = 2 integral_S^infty R^-4 sqrt(R/(2 gamma)) dR
= (2 sqrt 2/(5 sqrt gamma)) S^-5/2`. So the octupole change of the spin over a leg is of exact order
`S^-5/2`.

**Why it is not cancelled by the other terms.** In the REENTRY radial family `h = O(S^-3/2)`
(REENTRY section 6, step 3), so `lambda = O(S^-3)` and F4 is absent. The remaining errors are of order
`S^-3` (endpoint corrector, `tau^2`). Hence `Delta s - Delta s_quad = Delta s_oct + O(S^-3)` with `Delta s_oct`
of exact order `S^-5/2` when the angular factor is non-zero. This step uses AV for the third moment
`q (x) q (x) q`, whose corrector has the same shape as in section 5; it is conditional on sublemma 1.
It is consistent with the float run (section 8) at `S = 200` and no better than noise below.

## 4. The leg map to first order: one Hamiltonian, linear in the weight tensor

Let `T(z)` be the symmetric tensor `-(mu/2)(3 M2(z) - tr M2(z) Id)` per unit reduced mass, so that the
averaged tide energy for an axis `N` and weight `w` is `w N^T T N`. The quadrupole torque on `s` and the
rates of `(I, A)` are Hamilton's equations of `H[Q] := <Q, T(z)>` with the weight `Q = integral N N^T w dt`
(by the linearity of the averaged tide in `N N^T`). Planar and a general symmetric `Q = lambda_1 N N^T + lambda_2 N^perp N^perp^T`:

    H[Q] = (lambda_1 - lambda_2) H_sec(z; N) + lambda_2 m(a, e),   m = -(1/2) tr M2 = -(a^2/2)(1 + (3/2) e^2),

with `H_sec(z; N) = -(a^2/4) Phi` per CLASS (the identity `N^perp.M2 N^perp = tr M2 - N.M2 N` in the plane).
So the flow of the leg is, to first order:

- the flow of `H_sec(.; N_eff)` for the time `lambda_1 - lambda_2 = tau (1 - 2 nu)`, with `nu = O(lambda)`;
- plus a pure precession term `lambda_2 m(e)`, which moves `omega` by `O(lambda tau)` and does not change `e`.

Hence: **the first-order leg map is the time-`(lambda_1 - lambda_2)` flow of one fixed Hamiltonian
`H_sec(.; N_eff)` in relative variables, up to the precession `lambda_2 m(e)` of size `lambda tau`.**
The sign of the change of the spin `s` over the leg (to first order) is the sign of
`Phi_omega(x_in, omega_in - angle_to_N_eff)`. That is `(P.N_eff)(Q.N_eff)`, which differs from the
`(P.N0)(Q.N0)` of the statement by `O(psi) = O(sqrt lambda)`. The sign of the spin loss of REENTRY is
governed by the flow, as claimed, at the level of first order, with `N_eff` in place of `N0`.

## 5. Second-order averaging, with explicit corrector (toward C3, C4)

Fix `a = 1` by scaling (`G` scales as `a^2/n = a^(7/2) kappa^(-1/2)`). In the ellipse frame `(P, Q)`, with
`c = cos E`, `s = sin E`, `b = sqrt(1 - e^2)`, `l = E - e s`, `dl = (1 - e c) dE`, and
`f = q q^T` having `f_xx = (c - e)^2`, `f_xy = b (c - e) s`, `f_yy = b^2 s^2`:

- `fbar_xx = (1 + 4 e^2)/2`, `fbar_xy = 0`,
  `fbar_yy = (1 - e^2)/2`. Equivalently `fbar = ((1 - e^2)/2) Id + (5/2) A A^T` (a polynomial in `A`, so smooth in the
  state at `e = 0`). Chem `fbar_means_are_the_second_moments`, exact.
- The zero-mean corrector solves `dG/dl = f - fbar`. Explicitly

      G_xx = (e^3 - (5/2) e + (e^2 + 1/2) c + (e/3) s^2) s,
      G_xy = b (-((e^2 + 1)/2) c^2 + (7/8) e^2 + 1/4 + (e/3) c^3 + e c),
      G_yy = (1/6) ((2 e^3 - 2 e) s^2 - 3 e^3 + 3 e + (3 e^2 - 3) c) s,

  times `a^2/n`. Chem `corrector_solves_the_homological_equation` checks `dG/dE = (f - fbar)(1 - e c)` at 14
  circle points for each of 14 rational `(e, b)`; the count exceeds the degrees (J4). This replaces the
  "exists by compactness" of REENTRY section 5: `G` is explicit.
- **Explicit sup bounds** (chem `corrector_entry_bounds`, arithmetic): `|G_xx| <= 16/3`, `|G_xy| <= 7/2`,
  `|G_yy| <= 8/3`, in units `a^2/n`, for all `e in [0, 1]`.

What this gives. In the identity of AV, `integral w (f - fbar) dt = [w G/n] - integral w' G/n dt - integral w (D_u G . F) dt/n`,
the first two terms are bounded using only `|G|`, `|w'| <= 3|R'| R^-4 + 2 h R^-5` and
`integral R^-4 |R'| dt <= (2/3) S^-3` (REENTRY): this is `O(S^-3)` with the **explicit** constant
`(16/3)(a^2/n)(1 + ...)`, no compactness. The third term needs `D_u G`, that is the derivative of `G` in the
velocity direction. By the explicit form, `D_u G` is a polynomial in `(e, c, s)` times
`(partial_e, partial_omega, partial_l)` applied to `(a, e, omega, l)` along `F`. The rates of `(a, e, omega)`
are the Gauss equations (REENTRY section 2 already bounds `|A'| <= 2 sqrt(2 kappa r) |F|/kappa` and `|I'| <= |u||F|`), with
`1/e` in `omega'`. The rate of `l` under `F` and the Jacobian of `(q, u) -> (a, e, omega, l)` on
`Z(e_-, e_+)` are **not bounded here** (chem sorry `explicit_state_derivative_of_the_corrector`).

So what has become explicit: `fbar`, `G`, `|G|`. What has not: `|D_u G|` and so `C_Z`.

## 6. What this does to M1 (the use in the proof tree)

1. **Per trip, to first order:** the leg is a time-`tau_n` flow of the same Hamiltonian family, in relative
   variables, with `tau_n = c_* S^-3/2 f(rho_n)(1 + O(lambda))` in `[c_*, sqrt 2 c_*] S^-3/2` (C1). This is
   uniform in the peak `M_n` for `rho_n <= 3/4`. This is true and proved (modulo J1, J2).
2. **No cancellation is implied.** The flow coupling holds across trips only if the relative variables
   `(x, omega)` at launch `n + 1` are the ones left by trip `n`. That is S2 and the choice of `N_{n+1}`.
   Reentry's `m1o-no-summable-shortcut` stays as it is.
3. **A mass asymmetry adds an `S^-5/2` term per trip** (octupole), of either sign, with weight `S^-5/2`.
   It is summable over trips only if the `S_n` grow. If `S` is fixed and the number of trips is infinite
   it behaves like the quadrupole term in size ratio `S^-1`: weaker, not absent.
4. **In the planar problem the same-axis flow ends in collision** (C5). A hypothetical infinite same-`N`
   itinerary with the floor is impossible in the model after `T_coll/tau_min` trips. So the coupling that
   would make the signs cancel must come from a changing `N_n` or from the compact phase.

## 7. Sublemmas left

1. `explicit_state_derivative_of_the_corrector`: bound `D_u G` (Gauss rates, phase rate, Jacobian) on
   `Z(e_-, e_+)`. Needs only calculus. Then C3 holds with an explicit `S_0`.
2. `second_order_averaging_with_octupole`: the ordered exponential of `w2 H_2 + w3 H_3` along the leg with
   endpoint corrector `K_in, K_out`, giving `Phi_slow = K_out^-1 o (ordered flow) o K_in + O(S^-3)`
   in C^1, uniformly in `rho <= 3/4`. `K = id + R^-3 G/n`, near-identity of size `S^-3`.
3. `composition_across_trips_needs_the_compact_map`: S2 in relative variables. Without it, no composition.
4. (Smaller) the coefficient of `lambda` in `tau` and `lambda_2/tau` for `rho > 0` and the J1 effect of the
   outer deviation from Kepler; both enter at relative order `S^-1` or smaller than the main terms.
5. (Smaller) the phase: `Phi = K_{t*} o (slow flow)` with a C^1 bound including the Kepler shear.

## 8. What each number is

Exact (chemlean, `r2-g2-m1-leg-is-secular-flow.chem.py`): the radial antiderivative, `f^2`, the bound
`f >= 1`, `max f^2 = 2`, the means of `f`, the corrector identity on a finite grid (J4), the Legendre
coefficients `beta - alpha` and `1 - 3 alpha beta`, the octupole and quadrupole mean torque formulas on a grid.

Float, evidence only (scratch, not kept; DOP853, rtol 1e-12, Jacobi equations of REENTRY section 1):

- Closed form `tau = (2 gamma/h^3)(phi - eps sin phi)` against a direct quadrature of
  `2 integral R^-3 / sqrt(...) dR`: agreement to 1e-9 for `lambda = 1e-3 .. 0.1`, `rho = 0.01, 0.2`.
  At `lambda = 0`, `rho = 0.01, 0.2`: agreement with `c_* f(rho)` to 1e-7. Ratio to the radial value:
  1.0015 (`lambda = 0.01`), 1.016 (`lambda = 0.1`) at `rho = 0.01`.
- `lambda_2/tau` divided by `lambda`: 0.96 (`lambda = 1e-3 .. 0.01`), 0.94 (`lambda = 0.1`) at `rho = 0.1`.
- Planar launch family of REENTRY (`e0 = 1/2`, `a0 = 1`, `P.N0 = 3/5`, `Q.N0 = -4/5`, radial third body),
  masses `(1, 1, 1)` and `(1, 3, 1)`, `S = 25, 50, 100, 200` (measured peak `M = 2 S`). The change of `s`
  from launch to inbound crossing, minus the quadrupole prediction `(15/2) mu a^2 e^2 (P.N0)(Q.N0) tau`
  (with the measured `tau`), times `S^3`: equal masses `-1.8, -0.03, -0.43, -2.6`; masses `(1, 3, 1)`:
  `-0.81, -1.7, -0.80, 0.19` after subtracting the predicted octupole term. The octupole prediction is
  `-0.168 S^-5/2` at every `S` and the measured residual times `S^2.5` for `(1, 3, 1)` is
  `-0.33, -0.40, -0.25, -0.155`. The scatter of `+-2 S^-3` is the osculating endpoint term of section 5, so the
  octupole term is resolved only at `S = 200` (`-0.155` against `-0.168`). **This supports F3 weakly.** It
  does not prove it; section 3.3 is the argument.

No float is used in any proof above.
