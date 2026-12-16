# b4-s1-excursions-explicit-kepler-primitive

Node S1, kind new-math. Status: **proved.** This is the complete analytical content of the
two named sorries `analysis_steps` (in `s1-averaging-remainder-many-revolutions.totum.py`) and
`compact_primitive_W` (in `r2-g1-drift-averaging-remainder-h3.totum.py`). It covers the inventory
residuals **s1-excursions-r6** (averaging analysis) and **s1-excursions-r15** (compact primitive).

It proves, on `Omega = {eps < 0, s != 0}`, for the zero-mean `g = q q^T - Mbar` and the primitive
`W(x) = P(x)^(-1) integral_0^{P(x)} tau g(Phi_tau x) d tau`:

1. smoothness of the Kepler flow `Phi_tau` and of the period `P` (section 3);
2. `L W = g`, `L` the Kepler field (section 4);
3. compactness of every admitted set `K = {a_lo <= a <= a_hi, 0 <= e <= 1 - delta}` (section 5);
4. the explicit eccentric-anomaly closed form of `W` (section 6);
5. explicit constants `C_W`, `C_W'`, `L_M` with `|W| <= C_W`, `|D_u W| <= C_W'`,
   `Lip_K(Mbar) <= L_M` (sections 7, 8);
6. the integration-by-parts identity along the true forced flow, with every constant explicit
   (section 9).

Everything is shown. The only items not reduced to a scalar identity are the standard ODE facts of
section 3 and the Gronwall estimate of section 8, both proved in place. They are joins of this
file, not premises read from elsewhere.

## Joins made by reading, and sources

- J1. `s1-averaging-remainder-many-revolutions.md` sections 5 to 7 (**read**): the proposal of a
  bounded primitive `W` of the zero-mean `q q^T - Mbar`, and one integration by parts. Its section
  5 is the sorry `analysis_steps` closed here, and it explicitly asks for "the Kepler primitive in
  closed form (a trig polynomial of degree 3 in the eccentric anomaly) and a bound on its
  `u`-derivative" (sections 9, 10). Nothing here rests on that leaf unproved: every step is redone.
- J2. `r2-g1-drift-averaging-remainder-h3.md` sections 4 and 5 (**read**): the same primitive and
  the four-term bound (boundary, weight variation, perturbed flow, octupole). Its section 4 is the
  sorry `compact_primitive_W` closed here.
- J3. The eccentric-anomaly parametrisation `q = a(cos E - e) i + a sqrt(1 - e^2) sin E j` with the
  time weight `dt = (1 - e cos E) dE / n`, and the Newtonian inner equation `q'' = -M q / r^3`
  (textbook; the moment values `<cos^2 E> = 1/2`, `<cos E> = <cos^3 E> = <sin E cos E> = 0` are
  checked in the `.totum.py`).
- J4. The force decomposition `T = T0 + T1` and the bounds of note 87 section 2 are **not** used
  here; they are the outer-arc hypotheses of the sibling leaves and remain their own sorries. This
  file only needs the equation `q'' = -M q/r^3 + T` with a force `T` that is a smooth function of
  the outer state, and it needs nothing about `T` beyond the constant `|T| <= C1 r / R^3` of the
  sibling leaf, which enters only the size of the perturbed-flow term (section 9).
- J5. `notes/18-b-kepler-mean.md` is **not read**. The mean tensor is used only through its
  eigenvalues `(a^2/2)(1 + 4 e^2), (a^2/2)(1 - e^2), 0`, re-derived from the eccentric-anomaly
  moments in the `.totum.py`. Nothing rests on note 18.
- No paper was used. The closed form of section 6 was also checked by a float integration outside
  the repo (routine matches the integral definition to 10^-7 at `e = 1/2`); that run is evidence,
  not proof.

## 1. Setting

Units `G = 1`. Inner masses `m1, m2`, `M = m1 + m2`. Inner state `x = (q, u)` in `R^3 x R^3`,
`q = x2 - x1`, `u = q'`, `r = |q|`, `s = q x u`, energy `eps = |u|^2/2 - M/r`. The outer body has
position `Y`, `R = |Y|`; the inner equation is `q'' = -M q/r^3 + T` where `T` is the tidal
acceleration of the outer body (sibling leaf). The inner energy and angular momentum are conserved
by the Kepler part: `d eps/dt = u . T`, `d s/dt = q x T`.

`Omega = {x : eps < 0, s != 0}`: the Kepler orbits of non-positive energy that are not rectilinear.
On `Omega` the orbit is a non-degenerate ellipse: `a = -M/(2 eps) > 0` the semi-major axis,
`e in [0,1)` the eccentricity, `n = sqrt(M/a^3)` the mean motion, `P = 2 pi / n` the period.

The **admitted set** is `K = {x : a_lo <= a(x) <= a_hi, 0 <= e(x) <= 1 - delta}` for fixed
`0 < a_lo <= a_hi` and `delta in (0,1)`. It is a set of osculating elements, so it is
rotation-invariant. Write `r_min = a_lo delta`, `r_max = 2 a_hi`.

## 2. The two objects

- Zero-mean tensor. Let `Mbar(x) = <qq^T>` be the mean over one Kepler period of `q q^T` at fixed
  `x`. In the orbital frame `(i, j, k)`, `i = b/|b|` the periapse direction, `b = u x s / M - q/r`
  the eccentricity vector, `j = k x i`:
  `Mbar = (a^2/2)[(1 - e^2) P + 5 b b^T] = (a^2/2) diag(1 + 4e^2, 1 - e^2, 0)`, `P = Id - s s^T/|s|^2`.
  In particular `Mbar` is a smooth function of `(a, b, s)` on `Omega`, and `b` is smooth; there is
  no division by `e` (checked in the `.totum.py`).
- Primitive. `g = q q^T - Mbar` has zero mean (the time-average of `q q^T` over one period is
  `Mbar`). Define
  `W(x) = P(x)^(-1) integral_0^{P(x)} tau g(Phi_tau x) d tau`.

## 3. Smoothness of `Phi` and `P` (claim 1)

**Proposition.** `Omega` is open. On `Omega`, `Phi : (x, tau) -> Phi_tau x` is `C^infinity` in
`(x, tau)` and defined for all `tau in R`; the period `P : Omega -> (0, infinity)`,
`P(x) = 2 pi sqrt(a(x)^3/M)`, is `C^infinity`; and `Phi_{P(x)} x = x`.

*Proof.* `eps` is `C^infinity` on `{r > 0}` and `eps != 0` on `Omega`, so `a = -M/(2 eps)` is
`C^infinity` on `Omega`; then `P = 2 pi (a^3/M)^{1/2}` is `C^infinity`. The Kepler field
`L(q, u) = (u, -M q/r^3)` is `C^infinity` on `{r > 0}`, an open set containing `Omega`. By the
smooth dependence of ODE solutions on initial data, `Phi` is `C^infinity` on the open domain of
definition in `Omega x R`. On `Omega` the motion is bounded (`r <= a(1 + e) <= 2 a`, and
`|u|^2 = M(2/r - 1/a) <= 2M/r`) and the orbit never approaches `q = 0` (since `s != 0` forces
`r >= p = a(1 - e) > 0` along the orbit); so the maximal solution is complete, `Phi_tau x` defined
for all `tau in R`. The orbit is a non-degenerate ellipse, hence closed with period
`P(x) = 2 pi sqrt(a^3/M)`, and `Phi_{P(x)} x = x`. QED

Remark. `Phi_{tau}` is only periodic in `tau` for fixed `x`; `partial_x Phi_tau` is bounded for
`tau in [0, P(x)]` but grows linearly in `tau` beyond one period (the period depends on `x`). Only
the compact interval `[0, P]` is used.

## 4. `L W = g` (claim 2)

Let `L` act by `L f(x) = d/dtau f(Phi_tau x)|_{tau=0}`. For `y = Phi_s x`, periodicity of `g` gives
`W(y) = P^(-1) integral_s^{P+s} (sigma - s) g(Phi_sigma x) d sigma`. Differentiating in `s`:
`L W(y) = P^(-1)[ P g(Phi_{P+s} x) - integral_s^{P+s} g d sigma ] = g(y) - 0`, since `g` has zero
mean. QED (with the sign convention of `Phi_tau` forward in `tau`).

## 5. `K` is compact (claim 3)

**Proposition.** Every admitted `K` is a compact subset of `Omega`.

*Proof.* On `K`, along the orbit, `r = a(1 - e cos E) in [a(1-e), a(1+e)] subset [a_lo delta, 2 a_hi]`
and `|u|^2 = M(2/r - 1/a) <= 2M/r <= 2M/r_min`. So `K` is bounded in `R^6`. The map
`x -> (a(x), e(x))` is continuous where `eps != 0` (indeed `a = -M/(2eps)` and `e = |b|` are
continuous), so `K = {a in [a_lo,a_hi]} intersect {e in [0,1-delta]}` is closed. Closed and bounded
in `R^6` gives compact. Finally `K subset Omega`: `eps = -M/(2a) in [-M/(2a_lo), -M/(2a_hi)] < 0`,
and `|s| = sqrt(M a (1 - e^2)) >= sqrt(M a_lo delta(2-delta)) > 0` (this is where `e <= 1-delta < 1`,
i.e. `delta > 0`, is used). QED

`K` is rotation-invariant, so a bound on `K` is uniform in the orientation.

## 6. The explicit closed form (claim 4)

Use the eccentric anomaly `E`: `q(E) = a(cos E - e) i + a sqrt(1 - e^2) sin E j`,
`r(E) = a(1 - e cos E)`, time weight `dt = (1 - e cos E) dE / n`, and `tau(E) = [E - E_0 - e(sin E
- sin E_0)]/n` for the state at anomaly `E_0`. Substituting `E` for `tau` in the definition:

    W(x) = (1/n) [ H(E_0) - Hbar - e Q / (2 pi) ],

where `H` is the `2 pi`-periodic antiderivative of `gtil = (1 - e cos E) g`, `Hbar` its mean over
`E`, and `Q = integral_0^{2 pi} sin E gtil(E) dE`. In the orbital frame `gtil = (1 - e cos E) g` is
an explicit trig polynomial, and `H` is its antiderivative:

    g_11/a^2   = (1/2) cos 2E - 2 e cos E - e^2
    g_22/a^2   = -(1 - e^2)/2 cos 2E
    g_12/a^2   = sqrt(1-e^2) [ (1/2) sin 2E - e sin E ]

    H_11/a^2   = (1/4 + e^2/2) sin 2E - (9e/4 - e^3) sin E - (e/12) sin 3E
    H_22/a^2   = -(1 - e^2)/4 sin 2E + (1 - e^2)(e/12) sin 3E + (1 - e^2)(e/4) sin E
    H_12/a^2   = sqrt(1-e^2) [ -(1 + e^2)/4 cos 2E + (e/12) cos 3E + (5e/4) cos E ]

**Derivation.** `W = (1/P) integral_0^P tau g d tau` with `d tau = (1 - e cos E)/n dE` and
`P = 2 pi/n` gives
`W = (1/(2 pi n)) integral_{E_0}^{E_0+2pi} [E - E_0 - e(sin E - sin E_0)] gtil(E) dE`. The first
factor integrates by parts: `integral_{E_0}^{E_0+2pi} (E - E_0) gtil dE = 2 pi (H(E_0) - Hbar)`. The
second is `- e integral_{E_0}^{E_0+2pi}(sin E - sin E_0) gtil dE = - e Q`, using the zero mean of
`gtil`. This is the displayed formula. Verified as a float integral outside the repo.

**`W` is smooth, with no division by `e`.** The closed form makes this manifest in the fixed frame:
each entry is a product of a smooth scalar (`a^2`, `e`, `sqrt(1-e^2)`, `sin kE_0`, `cos kE_0`) with
a rank-one tensor built from `b/|b|` and `k x b/|b|`; the ratios `(H_11/|b|^2) b b^T` etc. are
smooth because the numerator vanishes like `|b|^2` as `e -> 0`. Equivalently, `W` is smooth simply
because it is the integral (section 2) of a `C^infinity` function against a `C^infinity` measure
over the compact interval `[0, P(x)]`, with `P` smooth: differentiate under the integral sign. The
closed form is used below only for the size of `W` and of its phase derivative.

## 7. Explicit `C_W` (claim 5a)

From the definition, `|W(x)| <= (1/P) integral_0^P tau |g| d tau = (P/2) sup_K |g|`. On `K`,
`|q q^T| = r^2 <= (2 a_hi)^2 = 4 a_hi^2` and `|Mbar| <= (5/2) a_hi^2` (largest eigenvalue
`(a^2/2)(1 + 4 e^2) <= (5/2) a_hi^2`), so `sup_K |g| <= (13/2) a_hi^2`. Hence

    C_W = (13/4) P_max a_hi^2 = (13 pi / 2) a_hi^{7/2} / sqrt(M),   P_max = 2 pi a_hi^{3/2}/sqrt(M).

The same order follows from the closed form: `|H_11/a^2| <= 4.1`, `|H_22/a^2| <= 0.6`,
`|H_12/a^2| <= 1.8` on `e <= 1`, giving `|W| <= 3.9 a_hi^2/n`, comparable. At the normalized range
(`M >= 1/4`, `a_hi <= 2`) this is `C_W <= 654` (checked in the `.totum.py`).

## 8. Explicit `C_W'` and `L_M` (claim 5b)

Let `D_x g` be the derivative of `g` with respect to the phase variable `x = (q, u)`, and
`D_u W` its `u`-block. Two standard facts bound these on `K`.

**(a) The fundamental matrix.** Let `X(tau) = partial_x Phi_tau(x)`; it solves the variational
equation `X' = DL(Phi_tau x) X`, `X(0) = Id`. The Jacobian `DL` is the block matrix
`[[0, Id], [-(M/r^3)(Id - 3 n_r n_r^T), 0]]` with `n_r = q/r`. Its singular values are bounded by
`max(1, 2M/r^3)`: the curvature block `-(M/r^3)(Id - 3 n_r n_r^T)` has eigenvalues `2M/r^3`
(radial) and `-M/r^3` (transverse, twice). Hence

    ||DL|| <= Lambda := max(1, 2 M / r_min^3),   r_min = a_lo delta.

Gronwall gives `|partial_x Phi_tau| <= exp(Lambda tau)`, so for `tau in [0, P(x)]`,
`|partial_x Phi_tau| <= exp(Lambda P_max) =: M_Phi`. (This is crude; the true growth over one period
is at most linear in `P`, since the only secular part is `partial E_0 Phi ~ L tau`. The exponential
is used only because it is immediate.)

**(b) The phase gradient of `g`.** `D_x(q q^T)[delta q] = delta q q^T + q delta q^T` has norm
`<= 2r <= 4 a_hi`. For `Mbar = (a^2/2) T`, `T = (1 - |b|^2) P + 5 b b^T`, one has
`|D_x Mbar| <= a_hi |D_x a| |T| + (a_hi^2/2)|D_x T|` with `|T| <= 6` and
`|D_x T| <= 12 |D_x b| + |D_x P|`. The ingredients, all explicit:

    |D_x a|  <= (2 a_hi^2 / M) sqrt(2 M / r_min) + 4 a_hi^3 / r_min^3
    |D_x b|  <= 2 r_max |u_max| / M + 4 / r_min,     |u_max| = sqrt(2 M / r_min)
    |D_x P|  <= 4 (|u_max| + r_max) / sqrt(M a_lo delta)

(from `a = -M/(2eps)`, `b = u x s/M - q/r`, `P = Id - s s^T/|s|^2`, with `|s| >= sqrt(M a_lo delta)`).
Set `L_M = sup_K |D_x Mbar|` equal to the right side; this is the Lipschitz constant of `Mbar` on
`K`. Then `sup_K |D_x g| <= 4 a_hi + L_M =: C_g`.

**(c) The `u`-derivative of `W`.** `W(x) = (1/P(x)) integral_0^{P(x)} tau g(Phi_tau x) d tau`.
Differentiate under the integral and in the upper limit:
`|D_u W| <= |D_u(1/P)| (P^2/2)|g| + |g| |D_u P| / P + (P/2) C_g M_Phi`, with
`|D_u P| <= (3 pi a_hi^{1/2}/sqrt(M)) |D_u a| <= (3 pi a_hi^{1/2}/sqrt(M)) (2 a_hi^2/M) sqrt(2M/r_min)`.
All three pieces are explicit, so

    C_W' := (P_max/2) C_g M_Phi + |g|_sup |D_u P| / P_min + |D_u P| |g|_sup P_max / 2

is an explicit finite constant with `|D_u W| <= C_W'` on `K`. It depends only on
`M, a_lo, a_hi, delta`.

**Why the trig polynomial is not enough by itself, and what it does give.** The naive derivative of
the closed form of section 6 produces `1/e` terms: the anomaly `E_0` of the state is not
`u`-differentiable uniformly as `e -> 0` (e.g. `sin E_0 = q.u/(sqrt(Ma) e)` has
`|D_u sin E_0| ~ |q|/(sqrt(Ma) e)`), and `H'(E_0) = gtil(E_0)` is `O(1)`, so
`H'(E_0) D_u E_0 ~ 1/e` term-by-term while `W` itself is smooth. The `1/e` terms cancel between the
phase and orbit contributions; the integral representation of (c) performs this cancellation
automatically and is the tool that gives the `e`-free constant. The trig polynomial still gives the
explicit **phase** derivative `partial W / partial E_0 = (1/n) gtil(E_0)`, bounded by
`(1/n)(1+e)|g| <= (2/n)(13/2) a_hi^2`, which is exactly the weight-variation input of section 9.

## 9. Integration by parts along the true forced flow (claim 6)

Along the true orbit `x(t)`, `x' = L(x) + (0, T)`, so by claim 2

    d/dt W(x(t)) = g(x(t)) + D_u W . T.                                          (9.1)

The spin obeys `s' = q x T = q x T0 + q x T1`, and `q x T0 = B[q q^T]` with
`B[Q] := (3 m3/R^3)(Q N) x N`, `N = Y/R` (the Kepler term `q x (-M q/r^3)` vanishes). Writing
`q q^T = Mbar + g`:

    Delta s = integral_0^t B[Mbar] dt + integral_0^t B[g] dt + integral_0^t (q x T1) dt.

Substituting (9.1), `g = d/dt W - D_u W . T`, and integrating by parts the term `B[dW/dt]`:

    integral_0^t B[g] dt = [B[W]]_0^t - integral_0^t B'[W] dt - integral_0^t B[D_u W . T] dt,

where `B' = d/dt B` is the weight variation. Assembling,

    Delta s = integral_0^t B[Mbar] dt + [B[W]]_0^t - integral_0^t B'[W] dt
              - integral_0^t B[D_u W . T] dt + integral_0^t (q x T1) dt.            (9.2)

Each term is bounded explicitly with the constants of sections 7 and 8:

- boundary: `|B[W]| <= (3 m3/R^3) C_W`, so both ends `<= 3 m3 C_W S^{-3}`;
- weight variation: `|B'| <= 3 m3 (3 |R'| R^{-4} + 2 |N'| R^{-3})` and `|N'| = |V_perp|/R`, so
  `integral |B'| |W| <= 3 m3 C_W integral (3|R'| R^{-4} + 2|V| R^{-5}) dt`;
- perturbed flow: `|B[D_u W . T]| <= (3 m3/R^3) C_W' |T| <= (3 m3/R^3) C_W' C1 r/R^3`, using the
  sibling-leaf bound `|T| <= C1 r/R^3`;
- octupole: `|q x T1| <= r |T1| <= r C2 r^2/R^4`, the sibling-leaf bound.

The outer-motion integrals `integral |R'| R^{-4} dt`, `integral |V| R^{-5} dt`, `integral R^{-k} dt`
are supplied by the outer-arc hypotheses (V), (I) of `s1-averaging-remainder-many-revolutions` and
Lemma I of `r2-g1-drift-averaging-remainder-h3`; they belong to those leaves, not here. With the
`C_W, C_W'` of sections 7, 8 every constant in (9.2) is explicit.

## 10. What this discharges, and what it does not

**Discharged.** The sorry `analysis_steps` (s1 section 5: smoothness of `Phi, P`, `L W = g`,
compactness of `K`, the integration-by-parts identity) is proved in sections 3 to 9. The sorry
`compact_primitive_W` (r2-g1 section 4: the primitive is smooth on `Omega`, `K` is compact in
`Omega`, and `|W|, |D_u W|` are bounded on `K`) is proved in sections 3, 5, 7, 8, now with explicit
constants `C_W, C_W', L_M`. Residuals **s1-excursions-r6** and **s1-excursions-r15** are covered.

**Not discharged (interface left to the sibling leaves).**
- The outer-arc hypotheses: the note-87 force bounds `|T| <= C1 r/R^3`, `|T - T0| <= C2 r^2/R^4`,
  `|R'|, |N'|` bounds, and the clock integrals `integral dt/R^k`. These are the sorries
  `note87_force_bounds_H1` and `outer_arc_perturbation_join`, untouched here.
- `K`-invariance for the true (forced) orbit: that the inner elements stay in `K` for the whole
  trip. This file proves the bounds hold on `K`; keeping the orbit inside `K` is the separate
  `keep_in_K` step of the sibling leaf.
- Nothing here decides the sign or the mean of the averaged torque; only `Delta s - integral B[Mbar]`
  is bounded.

## 11. Files and checks

`three_bodies/leaves/b4-s1-excursions-explicit-kepler-primitive.totum.py`: exact rational algebra.
Run: `uv run totum three_bodies/leaves/b4-s1-excursions-explicit-kepler-primitive.totum.py` ->
`ok (15 theorems; resting 2 on assumptions)`; `--sorries` -> no sorry. The two assumptions are the
`given` ranges in `periapsis_floor_is_a_lo_times_delta` and `fourth_moment_dominates_cube`. The
program checks the eccentric-anomaly moments, the diagonal gap `(5/2) e^2`, the trace identity
`<r^2> = a^2(1 + 3 e^2/2)`, the zero mean of `gtil` and of its `11`-entry harmonic expansion, the
tangent-block norm, and the rational bounds `r_min >= 1/40`, `|g| <= (13/2) a_hi^2`, `C_W <= 654`,
and the exponent comparisons. It sees no vectors, flows, or integrals; those are the hand work above.
