# r3-k2-graph-nf-chart-bounds-uniform-in-d. Is b0 free of d?

Round 3 leaf, kind new-math. It serves `r3-k2-graph-exp-small-drift-in-nf-chart`.
Program: [r3-k2-graph-nf-chart-bounds-uniform-in-d.totum.py](r3-k2-graph-nf-chart-bounds-uniform-in-d.totum.py).

**Status: proved-conditional, after one correction to the statement (section 1).**
Given one named hypothesis on the data (CH-lambda, section 2), the averaging chart
exists, its remainder is `exp(-b0/p^3)` with `b0` free of `d`, and the bounds of the
chart have no `d` in them (sections 3 to 5). The hypothesis CH-lambda is the chart
hypothesis of the arc-field leaf. It is **not proved** there. So nothing here is
unconditional.

The mechanism is not new. It is the lambda-clock idea of the joint-regime leaf, section 4.
What is new here: the iteration is written out with its own constants, including the
cofactors that keep the factor `f` (the "module"), which the joint-regime leaf only sketched.
That gives the C^9 bounds the task asks for (section 5). I also pin down what goes wrong
when the width shrinks like `d^k` (section 7).

## Joins by reading, and sources

* [r2-g2-joint-regime-d-equals-p-to-s.md](r2-g2-joint-regime-d-equals-p-to-s.md), sections 0 to 6 and 9:
  **read** (section 4 is the source of the lambda clock and of the ratio `240 (m+1) n delta`).
  I do not rely on its constants. I redo them in section 4 (my constant is 200, and it comes with a proof).
* [r2-g2-one-frequency-averaging-explicit.md](r2-g2-one-frequency-averaging-explicit.md): **read in full.**
  Its one-step lemma is the model. Its three analytic sorries (kernel, Cauchy and Neumann, injectivity)
  are written inline here and **not machine checked**.
* [r2-g2-arc-field-bounds-chi-clock.md](r2-g2-arc-field-bounds-chi-clock.md), sections 0 to 4: **read.**
  Source of CH and of "R^2/H always stands against a tide". Its three sorries CH_strip, CH_rates,
  CH_p_analytic are open. I use them as the one hypothesis CH-lambda.
* [r2-g2-corrected-interface-contract.md](r2-g2-corrected-interface-contract.md): **read in part**
  (the lines naming S4a, NF_slow, NF_freq, 216 to 221 and 383 to 390). Statements only.
* [r3-k2-graph-exp-threshold-arithmetic.md](r3-k2-graph-exp-threshold-arithmetic.md) and
  [r3-k2-graph-decision-relative-hypothesis.md](r3-k2-graph-decision-relative-hypothesis.md): **read in part.**
  Source of the target form `K exp(-(b0 - a)/p^3)` and of the C^4 threshold `b0 > 48 a`.
* The statement of `r3-k2-graph-exp-small-drift-in-nf-chart` itself: **it is in this tree** (checked in
  the adversarial pass; section 2, statement E1: remainder `C p^3 exp(-c0 y)` after `n ~ p^-3` Newton steps on a
  strip of mass-only width, `c0` free of `d`). It matches Theorem A, and it is conditional on the same CH.
* Neishtadt 1984, Arnold-Kozlov-Neishtadt, note 183: **not read.** Nothing here rests on them.
* Cauchy estimates, Neumann series, Taylor with a disc: standard, written inline, not looked up.

Joins that no program checks: the analytic steps K1 to K3, Cauchy, Neumann, the disc estimates
(section 3), and the named sorries CH-lambda, CMP-lambda-row, ORBIT-IN-X, NF-ham.

No number here is a float run.

## 1. What is wrong with the statement

The task gives bounds of the form `Cb d^(-B') p^m` for the slow field and the frequency, and
also says the contraction ratio has `delta ~ p^3` free of `d`. These cannot both be read as
hypotheses on the same field.

* If the *field fed to the averaging* had a bound `C d^(-B') p^3` with `B' > 0`, then
  `delta = M/sigma` would carry `d^(-B')`, and `n = floor(c/delta)` would be `c d^(B')/p^3`.
  Then `b0` depends on `d` (section 7). The route fails at `d = exp(-a/p^3)`.
* The `d`-powers are real, but they belong to the **frequency** `omega = 1/(f Fhat^theta)` in the
  chi clock, not to the field in the lambda clock. In the lambda clock the frequency is exactly `1`.

So the statement should be split. Corrected statement:

> **Theorem A (averaging in the lambda clock).** Assume CH-lambda (section 2). Then for every
> `0 < d <= d0` there is a chart `Phi_n`, with `n = floor(1/(6400 (m+1) delta))`, `delta = M/sigma0 = C p^3`,
> in which the field is `lambda' = 1`, `x' = f (Fhat_n(x) + Rhat_n(lambda, x))` with
> `|Rhat_n| <= 4 * 32^(-n)` and `b0 = 3 sigma0/(6400 (m+1) C_M)` free of `d`. All C^9 bounds
> of `Phi_n - id`, `Fhat_n`, `Rhat_n` are free of `d` and of `n`.
>
> **Corollary B (the two data of the task, in the chi clock).** The slow field is
> `X_b = Fhat^x_n/Fhat^theta_n`, with mass-only C^9 bounds (`B' = 0`). The frequency is
> `omega = 1/(f Fhat^theta_n)`, with `|D^j omega| <= C_j p^(-3) d^(-2-j)` (NF_freq as in the contract).
> The exponent `B'` of the task is `0` for the slow field and `2 + j` for the frequency. Neither
> depends on `n`.
>
> **Corollary C (drift).** In the relative chart the x-rows drift by at most `K exp(-(b0 - a)/p^3)` per circuit
> on `exp(-a/p^3) <= d <= d0`. This is the form of the arithmetic leaf. For `a < b0/50` it is above the
> C^4 threshold `48 a`. The lambda row and the staying of the orbit in the chart are reduced to named sorries.

The tube of the task has width `sigma0 d` in `t`. In the lambda clock the width is `sigma0`, free of `d`
(section 2). So the saturated tube of the task is smaller than needed.

## 2. The lambda clock and the one hypothesis

Notation of the joint-regime leaf. Phase `(lambda, x)`, `x = (theta, t, z)`, `m = dim x`. In the chi clock
`lambda' = 1/f + g1`, with

    f = K^2 u^2/(H^3 n(a)),    u = 1 + e cos(theta - phi),

`f` free of `lambda`, and `g1` a tide term of size `C p^3`. The slow rows are `X_x`. Divide by `lambda'`:

    1/lambda' = f/(1 + f g1),    x' = f Ghat,    Ghat = X_x/(1 + f g1).

This is the identity `dividing_the_chi_field_by_lambda_prime_gives_f_times_a_tame_field` in the program.
**No division by `f` is made.** `f` vanishes only at complex points, where nothing is divided.

**CH-lambda (named sorry).** There is a complex tube `U = U_{sigma0, tau0}(X)` around the real set `X`
(the real band), with `sigma0`, `tau0`, `C_f`, `m` depending on the masses only, such that for **every**
`d` in `(0, d0]`: `f` and `Ghat` are holomorphic on `U`, real on the real set, `2 pi`-periodic in `lambda`,
`f` independent of `lambda`, and

    |f| <= C_f p^3,    |Ghat| <= g0 := 2 (sup norm of the vector).

Why it is believable (read, not proved): `u` is a trigonometric polynomial in `theta - phi` of degree one,
with coefficient `e(t)`. `e(t) = sqrt(1 - 2 t H^2 p^2/(rho K^2))` is analytic with `e^2 >= 5/12` on
`|Im t| <= sigma0`, `Re t <= 7d` (arc-field section 3). So `f`, a polynomial in `u`, is entire in `theta`
and analytic in `t` on a width **not tied to `d`**. The pole of `1/u^2` at distance `d` (the reason for the
width `sigma0 d` in the chi clock) is exactly what `f` cancels. The tide terms carry `(R^2/H) R^(-3) = 1/(R H)`,
linear in `u` (arc-field section 4, `b_k = 0`). What is **not** shown is the rest of the tameness of the chart and
of the rates (CH_strip, CH_rates). I did not check CH_strip for small `d` beyond `e >= 0.64`.
Adversarial pass: the arc-field leaf proves `e^2 >= 5/12` only on the strip `|Im t| <= sigma0`, `Re t <= 7d`.
CH-lambda needs a full polydisc of radius `sigma0` around every real point (Cauchy), so `Re t` up to `7d + sigma0`.
That is a stronger domain than the one shown there. It is plausible (`1 - e^2` stays below 1 for `sigma0` small in
the masses, because of the factor `H^2 p^2/(rho K^2)`), but it is **not shown anywhere**; it is part of the sorry. If CH-lambda
fails with a `d`-dependent width, Theorem A fails as stated, and section 7 applies.

Also: `theta' = f (1 + O(p^3))` is `O(p^3)` in the lambda clock. So `theta` is a slow variable. The drift counts
in `M`, and `M = f_inf g0 = 2 C_f p^3`. There is one fast angle, and its frequency is `1`.

## 3. One Newton step with `omega = 1`

Domain `U_s = {(lambda, x): |Im lambda| < tau0, dist_inf(x, X) < s}`. Field on `U_s`:

    lambda' = 1,    x' = F(x) + P(lambda, x),    <P>_lambda = 0,    |F| <= 2M, |P| <= beta.

Mean `<g>(x) = (1/2 pi) int_0^{2 pi} g(mu, x) dmu`. Kernel, for real `s`:

    (K g)(mu) = (1/2 pi) int_0^{2 pi} (s - pi) g(mu + s) ds.

* **K1.** `d_mu K g = g - <g>`. **K2.** `<K g> = 0`. **K3.** `|K g| <= (pi/2) sup|g|`.
  The shifts are real, so **no width is lost in `lambda`**, and `K` keeps functions holomorphic in the strip
  (hand, as in the one-frequency leaf, section 3).

**The step.** Let `u = K P` (a vector in `x`), `Phi(lambda, x) = (lambda, x + u)`. By K1, `u_lambda = P`.
Then `D Phi = [[1, 0], [u_lambda, 1 + u_x]]`. The lambda row of `V o Phi` is `1`, and `D Phi (1, W^x) = (1, u_lambda + (1 + u_x) W^x)`.
So the pulled-back field is `(1, W^x)` with `W^x = F + E`,

    E = (1 + u_x)^(-1) [ F_x u + T + dP - u_x F ],    T = F(x+u) - F - F_x u,    dP = P(x+u) - P(x).

(Program: `the_pulled_back_slow_row_is_F_plus_E`, one slow variable, `u_lambda = P` as a given.) **The lambda row
stays exactly `1`, to all orders**: `S = Omega_x u = 0` because `Omega = 1`, `P^mu = 0`, and `D Phi` has first row `(1, 0)`
(`the_lambda_row_stays_one_when_the_frequency_is_one`). This is why no `n^2` appears: the lambda margin of the
general lemma is not needed.

New field: `F' = F + <E>`, `P' = E - <E>`, so `|P'| <= 2 sup |E|`. `<E>` is free of `lambda` and holomorphic.

## 4. The cofactor recursion (the f-module, with constants)

Write `P = f phat`, `F = f Fhat`. `f` is free of `lambda`, so `u = K P = f w`, `w = K phat`, `|w| <= (pi/2) betahat`.
Initially `Ghat` gives `phat_0 = Ghat - <Ghat>`, `Fhat_0 = <Ghat>`: `betahat_0 <= 2 g0`, `|Fhat_0| <= g0`.

**Parameters.** `n` steps, margin `d_s = sigma/(4n)` per step, each step loses `2 d_s`, after `n` steps the width is `sigma/2`.
Put `delta = M/sigma`, `x = n delta`, `mu = f_inf g0/d_s = 4 x`. Then `f_inf/d_s = mu/g0`.
Put `rho_w = f_inf |w|/d_s <= pi mu` (as `betahat <= 2 g0`) and `eta = m rho_w <= m pi mu`.
Cauchy on the polydisc of radius `d_s` gives `|u_x| <= eta` in row sum. So `|(1 + u_x)^(-1)| <= 1/(1 - eta)`.

**Cofactor of each piece of `E`.** Every piece is `f` times a cofactor:

1. *First order.* `F_x u - u_x F = f [ f (Fhat_x w - w_x Fhat) + Fhat (grad f . w) - w (grad f . Fhat) ]`
   (program: the row-1 identity for two variables). Size: `<= 4 pi m mu betahat`.
   (Each of `Fhat_x w`, `w_x Fhat`, and the two `grad f` terms gives `m` summands of size `(f_inf/d_s)(2 g0)(pi/2) betahat`.)
2. *Second order.* `T = [f(x+u) - f - grad f . u] Fhat(x+u) + (grad f . u)[Fhat(x+u) - Fhat] + f [Fhat(x+u) - Fhat - Fhat_x u]`
   (program: `the_second_order_rest_of_a_product_splits_into_three_cofactor_pieces`). With `u = f w` each piece has
   the factor `f`. Taylor along `tau -> x + tau u` with a disc of radius `d_s (1 - rho_w)` gives the three cofactors
   `<= pi^2 mu^2 betahat/(1 - rho_w)^2`, `m pi^2 mu^2 betahat/(1 - rho_w)`, `pi^2 mu^2 betahat/(1 - rho_w)`.
   Together `<= pi^2 mu^2 (m + 2) betahat/(1 - rho_w)^2`.
3. *The shift of `P`.* `dP = f [phat(x+u) - phat] + (f(x+u) - f) phat(x+u)`, and `f(x+u) - f = f (int grad f . w ds)`.
   Cofactor `<= pi (m + 1) mu betahat/(1 - rho_w)`.

So `|Qhat| <= betahat mu [4 pi m + pi (m+1)/(1 - rho_w) + pi^2 mu (m+2)/(1 - rho_w)^2]`, and

    betahat' <= 2 |Ehat| <= Theta_step betahat,    Theta_step = 2 mu [ ... ]/(1 - eta).

**Scalar check (program).** `cofactor_ratio` evaluates this bound. At the largest allowed `x = 1/(6400 (m+1))`,
for `1 <= m <= 30` and `pi = 3.1416`, it is `<= 200 (m+1) x = 1/32`, with `rho_w, eta <= 1/100`. The bound is increasing in
`x` (positive coefficients), so the endpoint decides. In fact it is `<= 132 (m+1) x`. **So Theta := 200 (m+1) n delta, and
`Theta <= 1/32` is the hypothesis.** The joint-regime leaf has 240. Mine is smaller because the first-order terms
are counted with the weights of this case. The checked range `m <= 30` is a finite check, not a proof for all `m`. Here `m = 8`
(`theta, t`, six more).

**Persistence.** `betahat_j <= 2 g0 Theta^j`, `|Ehat_j| <= betahat_{j+1}/2 <= g0 Theta^(j+1)`.
`Fhat_{j+1} = Fhat_j + <Ehat_j>`. The sum of the means is `<= g0/31` (`the_cofactor_of_the_mean_stays_below_two_g0`).
So `|Fhat_j| <= 2 g0` at every step, which is the bound used in the recursion. Induction closes.

**Injectivity and composition.** `|u| <= f_inf (pi/2) betahat <= d_s/8`. If `Phi(z1) = Phi(z2)` then `z1`, `z2` share `lambda`,
and `|x1 - x2| = |u(x1) - u(x2)| <= 2 eta |x1 - x2|` (on the segment, with Cauchy radius `d_s/2`), so `x1 = x2`.
(Hand join, as in the one-frequency leaf.) A composition of `n` such maps, each defined on the smaller domain, is
injective and maps `U_{sigma/2}` into `U_sigma`. Reality: `K`, products, inverses preserve "real on the real set".

**Result of section 4 (Theorem A, first part).** If `Theta <= 1/32`: on `U_{sigma/2, tau0}`,

    field = (1, f (Fhat_n(x) + Rhat_n(lambda, x))),
    |Rhat_n| <= 2 g0 Theta^n,   |Fhat_n - <Ghat>| <= g0/31,
    |Phi_n - id| <= (32/31) pi M <= 3.25 M      (x part; the lambda part is 0).

The last line is `the_total_displacement_is_at_most_3_25_M`. All of these bounds have no `d` and no `n` except through `Theta`.

## 5. The exponent: b0 free of d

**Choice of n.** `n = floor(1/(6400 (m+1) delta))`. Then `Theta = 200 (m+1) n delta <= 1/32` and
`n > 1/(6400 (m+1) delta) - 1` (`the_choice_of_n_gives_theta_at_most_one_32nd_and_n_large`). With CH-lambda,
`delta = M/sigma0`, `M = C_M p^3`, `C_M = 2 C_f`, so

    n > sigma0/(6400 (m+1) C_M p^3) - 1,        i.e. n = floor(c/p^3),  c = sigma0/(6400 (m+1) C_M).

**Remainder.** `|Rhat_n| <= 4 * 32^(-n)`, and `32^(-n) <= e^(-3 n)` (as `e^3 < 2.72^3 < 32`, in the program).
So

    |R_n| = |f| |Rhat_n| <= 4 C_f p^3 * e^3 * exp(-b0/p^3),      b0 = 3 sigma0/(6400 (m+1) C_M).

`b0` is a ratio of masses-only constants. **It has no `d`.** (`b0_is_free_of_d_when_sigma0_and_C_M_are`.) It
holds for every `d` in `(0, d0]`, not only on `exp(-a/p^3) <= d <= d0`. The range of `d` enters
only afterwards (Corollary C).

The number `b0` is tiny (a factor `1/6400`). That does not matter for the argument: the later leaves
pick `a < b0/50` after `b0` is fixed. It would matter for any statement with numbers.

**What is not claimed:** that this `b0` is the best, or that `3` or `6400` are sharp. They are not.

## 6. The task's data, and the drift

**NF_slow (Corollary B).** `F_n = f Fhat_n` with `Fhat_n` within `g0/31 < 0.065` of `<Ghat>` (sup norm). `<Ghat^theta>`
is `1 + O(p^3)` (theta row of the chi-clock field is `1 - Omega`, `|Omega| <= C p^3`, divided by `1 + f g1`).
So `Fhat^theta_n in [0.9, 1.1]` for small `p` (program). The slow field in the chi clock is
`X_b = Fhat^x_n/Fhat^theta_n`: holomorphic on `U_{sigma0/2}`, bounded by a mass constant, and C^9 on `U_{sigma0/4}` by Cauchy,
`k! (4/sigma0)^k` times the bound. No power of `d`. No dependence on `n`. (`f` cancels. This is the module at work.)

**NF_freq.** `omega = 1/F^theta_n = 1/(f Fhat^theta_n)`. `1/Fhat^theta_n` is bounded with mass-only C^9 norms
(lower bound 0.9). `1/f = H^3 n(a)/(K^2 u^2)`, and on the real band `u >= c d` (arc-field, `u >= d/(8 rho K)`). Each derivative of
`u^(-2)` costs `u^(-1)` (`u` is a trigonometric polynomial with derivatives `O(1)` in `t`, `phi`, `z`, and
`O(sqrt u)` in `theta`). So `|D^j omega| <= C_j p^(-3) d^(-2-j)`. This is the shape in the contract, now with `n`-independent
constants. The `p^(-3)` is the Kepler time. **Given CH-lambda.**

**Generating function.** `|Phi_n - id| <= 3.25 M` on `U_{sigma0/2}`, so C^9 on `U_{sigma0/4}` is
`k! (4/sigma0)^k 3.25 M`. In the form `Cb d^(-B') p^m`: `B' = 0`, `m = 3`.

**Drift per circuit, x rows (Corollary C).** In the tau clock (`d tau = f d lambda`):

    dx/dtau = Fhat_n(x) + Rhat_n(lambda, x),    dlambda/dtau = 1/f(x).

The comparison flow `xbar' = Fhat_n(xbar)` has a `d`-free Lipschitz constant `L <= 2 m g0 * 4/sigma0`, and a circuit has
`tau`-length `<= 4 pi/0.9`. Gronwall: `|delta x| <= (4 pi/0.9) * 4 * 32^(-n) * exp(L * 4 pi/0.9)`. This is `K e^(-b0/p^3)` with `K` free of `d`.
It also holds on a polydisc of initial data of radius `r0 = (sigma0/8) exp(-L 4 pi/0.9)` (the orbits stay in the tube), so
C^k bounds follow by Cauchy with `d`-free constants.

In the relative chart `j = t/d`, the `j`-error is the `t`-error divided by `d`:

    d^(-1) K e^(-b0/p^3) <= K exp(-(b0 - a)/p^3)        on d >= exp(-a/p^3).

This is exactly the form `K exp(-(b0 - a)/p^3)` of the arithmetic leaf. With `a < b0/50` one has `b0 - a > 49 a`, above
the C^4 threshold `48 a` (`the_x_row_drift_in_the_relative_chart_has_beta_b0_minus_a`). The derivatives
in `j` gain a factor `d` each, so they do not make it worse.

**What I do not close.**

* *Lambda row* (`e1` of the decision leaf, C0m). `delta lambda = int [1/f(x) - 1/f(xbar)] dtau`. The integral exponent
  is `int (d + y^2)^(-k) dy ~ d^(1/2 - k)`, so `d^(-3/2-j)` for `k = 2 + j` (program, `the_integral_of_u_to_the_minus_two_minus_j...`).
  The joint-regime leaf writes `d^(3/2 - 2 - j)` for this, which is `d^(-1/2-j)`: a slip, harmless because its final
  `d^(-5/2-k)` is weaker. In `j` the derivatives gain `d^k`, so the lambda row loses `d^(-5/2)` in the relative chart,
  including the change of return time. With `a < b0/60`: `beta = b0 - 6 a > 54 a`. This is the sorry CMP-lambda-row.
  The exponent `5/2` is read from the joint-regime leaf, not rechecked, and the p^(-3) and the change of section are
  folded into the `6a`, **by me, without proof**.
* *The orbit stays in `X`.* The real set `X` of the chart is a thin band in `t`. The normal-form `t` drift over a
  circuit must be small against it, or the chart must be centred (CHART-centering). Sorry ORBIT-IN-X. The averaging
  lemma itself does not need it: it is a statement about the field on the tube.
* *Symplectic chart.* `Phi_n` is a Newton chart. The decision leaf uses area preservation for `e2`. A Lie version with the
  same constants is not written. Sorry NF-ham.

## 7. What happens when the width shrinks like d^k (the method, not the truth)

Suppose CH-lambda is replaced by: width `sigma = sigma0 d^k` and `M = C d^(-B1) p^3`. Then
`delta = (C/sigma0) d^(-(k + B1)) p^3` and `n_max = c d^(k + B1)/p^3`, so **`b0(d) = c' d^(k + B1)`**.
At `d = exp(-a/p^3)`: `n_max = c exp(-a (k+B1)/p^3)/p^3`, which is below `1` once `p` is small (using `exp(z) >= z^2/2`). So no step
is possible, and only the identity chart is left: no smallness at all. This is the case the task fears.

It is a limit of **this method**. It does not show that the true remainder is not exponentially small.
The chi clock is a real example: there `sigma = sigma0 d`, `L = C d^(-2)`, and the explicit lemma has
ratio `n^2 p^3 d^(-3)` (joint-regime section 3), so `b0(d) ~ d^(3/2)` at best.

So the answer to the task's fork: **b0 is free of d if and only if the tube and the field are d-free in the
lambda clock**. That is CH-lambda. Section 2 gives the reason to expect it, not a proof.

## 8. What is proved, what is not

**Proved here (given the standard analytic steps K1 to K3, Cauchy, Neumann, written inline):**

* the lambda-clock factorisation (program);
* the Newton step with `omega = 1`, the lambda row staying `1`, the cofactor decomposition (program, identities);
* the recursion `betahat' <= Theta_step betahat` with `Theta = 200 (m+1) n delta`, as a hand proof with the scalar chain
  checked for `m <= 30`;
* Theorem A and the arithmetic of `b0` **given CH-lambda**;
* Corollary B and the x rows of Corollary C given the same.

**Not proved:** CH-lambda (the one input of substance), CMP-lambda-row, ORBIT-IN-X, NF-ham.
The statement "the generating function of the exponentially optimal averaging" is read as the Newton chart
`Phi_n`, not a Hamiltonian generating function. Whether a Lie-series generating function has the same
bounds is NF-ham.

**Smaller precise statements this leaf reduces to**

1. *CH-lambda:* `f`, `Ghat` holomorphic and bounded (`C_f p^3`, `2`) on a `d`-free tube, for all `d` in `(0, d0]`
   (CH_strip, CH_rates of the arc-field leaf, for small `d`).
2. *CMP-lambda-row:* the lambda-row return error in C^4 in the relative chart is `<= K exp(-(b0 - 6a)/p^3)`.
3. *ORBIT-IN-X:* the real orbit over a circuit stays in the real band of the chart.
4. *NF-ham:* a symplectic chart with the same bounds.

Run `uv run totum three_bodies/leaves/r3-k2-graph-nf-chart-bounds-uniform-in-d.totum.py`
and `--sorries` (it lists the four above). No test suite and no ruff were run, as instructed.
