# G2-H41chart. One-frequency averaging with explicit constants

Round 2 lemma `r2-g2-one-frequency-averaging-explicit`. Kind: textbook.
Program: [r2-g2-one-frequency-averaging-explicit.chem.py](r2-g2-one-frequency-averaging-explicit.chem.py).

**Status: proved-conditional, after four corrections to the statement (section 1).** The proof
is written out by hand with explicit constants (sections 3 to 5). The program checks the exact
parts (section 7). Three textbook analytic facts are named `sorry` there. Nothing is a float run.
The statement as given is **ill-posed** (three missing hypotheses) and its quantifier on `delta0` is
empty of content. The corrected theorem is true and has the shape the task wanted:
the `n`-th remainder is `M * Theta^n` with `Theta = 9000 m^2 L n^2 delta / tau`.

## Joins by reading, and sources

* J1. **The setting** (a field `lambda' = omega(x) + g1`, `x' = f`, `theta' = 1` counted in `f`)
  is read from the task text and from [h41 section chart uniform](h41-section-chart-uniform.md),
  where S4a is named. Note 183 section 1 asserts the normal form without constants. I read it
  only as a statement, through the leaf. Nothing here rests on its proof.
* J2. **Size of the data in the application.** That `omega`, `f`, `g1` obey the bounds of section 1
  with `L`, `tau` free of `d` and `p` is **not shown here**. It is the hand join J2 of section 8.
* J3. **Complex strip.** The field is read as holomorphic on a complex neighbourhood of the real
  domain, `|Im lambda| < tau`, `dist(x, X) < sigma`. This is how "width sigma" is read.
* Sources. Arnold (appendix on averaging), Neishtadt 1984, Sanders-Verhulst-Murdock: **not read**,
  quoted from memory in the task, **nothing here rests on them**. The proof is my own, by one
  Newton-type step iterated `n` times (a non-Lie chart; no generating function is exponentiated).
  The Cauchy inequality, Taylor's formula with a disc, the Neumann series: standard, written
  inline, not looked up.

## 1. What is wrong with the statement, and the corrected one

The task says: `delta = (eps+1)/(omega0 sigma)`, `delta <= delta0(m)`, constants depending on `m, k, n`
only, remainder `C_n delta^n (eps+1)/sigma^9`. Four things are off.

1. **`g1` has no bound.** Without `|g1| <= M` the phase has no control and no claim is possible.
   Take `|g1| <= M` with the same `M = eps + 1` as `f`. (This is the natural reading.)
2. **`omega` has no upper bound.** Only `omega >= omega0` is given, so `omega'` is not bounded in
   terms of `omega0`. The phase wobble produced by the slow oscillation `u` of `x` is
   `v ~ omega' u / omega0`. A scaling argument (heuristic, not a proof): with `omega = omega0 + K x`,
   `f = M cos(lambda)` one gets `lambda'' = K M cos(lambda)`, a pendulum, which stops being a
   perturbation of `lambda' = omega0` when `K M ~ omega0^2`. At that size `delta` is still small.
   So the constants cannot depend on `delta` alone. Add `sup |omega| <= L omega0`, `L >= 1`, and
   **`L` enters the ratio**.
3. **The `lambda`-strip needs its own width `tau`.** The change of chart moves `lambda` by
   `v` of size about `L n delta` (section 5). A change of `lambda` by `v` is allowed only if the
   strip has room, so `tau >~ L n^2 delta`. If one insists on `tau = sigma`, the ratio is
   `delta / sigma`, not `delta`, and then the remainder is `(delta/sigma)^n`, which is **not** of
   the form `C_n delta^n sigma^(-9)` for `sigma < 1`. With `tau` of order one it is `delta^n`.
   This is the point S4a must check (J2).
4. **`delta0` depends on `n`.** One step gains `Theta`, and `Theta` carries `n^2` because the width
   budget `sigma/2` is split over `n` steps. The statement "for `delta <= delta0(m)` and every `n`"
   is nevertheless *true*, but empty in the range `delta0(n) <= delta <= delta0(m)`: there
   the identity chart already gives `|R| <= 2M <= C_n delta^n M` for `C_n = 2 delta0(n)^(-n)`
   (checked in the program, `the_trivial_range_is_covered_by_the_identity_chart`).
   Only `delta <= delta0(m, n)` says something. Also, `R_n` has **two** components (the `lambda` row
   is not exactly `omega_n(x)` unless the remainder is put there), so the corrected normal form
   is `lambda' = omega_n(x) + R_n^lambda`, `x' = F_n(x) + R_n^x`, `R_n` small. The task wrote it as
   "`R_n`" for both; I keep that.

**Theorem (corrected).** Let `m >= 1`, `N = m+1`, `n >= 1`. Let `X` in `R^m` be open and
`U_{s,t} = { (lambda, x) : lambda in C/2piZ, |Im lambda| < t, dist_inf(x, X) < s }`.
Let `0 < sigma <= tau <= 1`. Let `omega, f` (vector in `C^m`), `g1` be holomorphic on `U_{sigma,tau}`,
`2 pi`-periodic in `lambda`, with `omega` independent of `lambda`, and

    omega0 <= |omega| <= L omega0,   |f| <= M,   |g1| <= M     on U_{sigma,tau},     L >= 1.

Put `delta = M / (omega0 sigma)` and

    Theta = 9000 m^2 L n^2 delta / tau.

If `Theta <= 1/32` (that is `delta <= delta0 := tau / (288000 m^2 L n^2)`), then there are
holomorphic maps `Phi_n : U_{sigma/2, tau/2} -> U_{sigma,tau}`, injective, near the identity, and
holomorphic `omega_n`, `F_n` on `U_{sigma/2,tau/2}` (functions of `x` only) such that the field
`V = (omega + g1, f)` in the chart `Phi_n` is

    V^(n) = (omega_n(x), F_n(x)) + R_n,
    |R_n^x| <= 2 M Theta^n,       |R_n^lambda| <= 4 (tau/sigma) M Theta^n,

and `|omega_n - omega| <= omega0/8`, `|F_n| <= 2M`, `|Phi_n - id|`: the `x` part at most
`6.5 sigma delta`, the `lambda` part at most `208 m L n delta`.
For `k >= 1`, on `U_{sigma/4,tau/4}`:

    ||R_n||_{C^k} <= k! (4/sigma)^k * 4 (tau/sigma) M Theta^n,    ||Phi_n - id||_{C^k} <= k! (4/sigma)^k * 208 m L n delta
    (the same with the sup bound of `Phi_n - id` above in the `x` row).

Here `||g||_{C^k}` is the sup over all partial derivatives of total order at most `k`.
In words: the remainder is `M` times the `n`-th power of one ratio, with explicit constants
`C_n = (9000 m^2 L n^2 / tau)^n` and `delta0 = tau / (288000 m^2 L n^2)`.

**Use for S4a.** If in the arc `delta = p^6 d^(-a)` and `M`, `L`, `tau`, `sigma` have fixed powers
of `d` (J2), then `R_n` is `M (C n^2 / tau)^n p^(6n) d^(-an)` up to `sigma^(-k-1)`. So
`B_n = a n + b`, with `b` from `M tau^(-n)` and `sigma^(-10)`, linear in `n`. The condition on
`p` is `p^6 <= d^a tau / (288000 m^2 L n^2)`.

## 2. Notation and the plan

`z = (lambda, x)`, `N = m+1`. The index `0` is `lambda`, indices `1..m` are `x`. For a step with
margins `d, e` (the `x` margin and the `lambda` margin, `0 < d <= e <= 1`) use the **weighted norm**
`|z|_w = max(|z_0|/e, |z_i|/d)` and the matrix norm `||A||_w = max_i sum_j |A_ij| w_j / w_i`
with `w_0 = e`, `w_i = d`. Then `|A z|_w <= ||A||_w |z|_w`.

Field at the start of a step, on `D = U_{s,t}`:

    V = V_0 + P,   V_0 = (Omega(x), F(x)),   P = (P^mu, P^y),   <P>_lambda = 0,

with `<g>(x) = (1/2pi) int_0^{2pi} g(mu, x) dmu`. Assume on `D`:

    (a) omega0/2 <= |Omega| <= 2 L omega0,   |F| <= 2M;     (b) |P^mu| <= alpha,  |P^y| <= beta.

Put `e_P = max(alpha/e, beta/d)`. The plan: one step maps `(s,t, e_P)` to `(s-2d, t-e, e_P')` with
`e_P' <= Theta e_P` and keeps (a). Start: `Omega = omega + <g1>`, `F = <f>`, `P = (g1 - <g1>, f - <f>)`.

## 3. The kernel

For `g` holomorphic, `2pi`-periodic in `mu`, bounded on a strip, put
`(K g)(mu) = (1/2pi) int_0^{2pi} (s - pi) g(mu + s) ds` (real `s`).

* **K1.** `d_mu K g = g - <g>`. Proof: differentiate, `g'(mu+s)`, integrate by parts:
  `(1/2pi)[(s-pi) g(mu+s)]_0^{2pi} - (1/2pi) int g(mu+s) ds = (pi g(mu+2pi) + pi g(mu))/(2pi) - <g> = g - <g>`.
* **K2.** `<K g> = 0`, since `int_0^{2pi} (s - pi) ds = 0` and `<g(.+s)> = <g>`.
* **K3.** `|K g| <= (pi/2) sup |g|`, since `(1/2pi) int_0^{2pi} |s - pi| ds = pi/2`.
  Shifts are real, so the strip is not left: **no width is lost**.

(Hand proof; program names it as sorry 1. On a mode: `K cos(k mu) = sin(k mu)/k`, checked by hand.)

## 4. One step

**Lemma OS.** Assume (a), (b) on `U_{s,t}`, `2d < s`, `e < t`, and put

    q = pi e_P / omega0,        varpi = 8 m L q / e.

If `N varpi <= 1/2`, then there is a holomorphic `Phi = id + phi`, `phi = (v, u)`, on `U_{s-d,t}`
and a holomorphic field `W` on `U_{s-2d,t-e}` with `(D Phi) W = V o Phi` there, and

    W = V_0 + E,   |E|_w <= 2 kappa e_P,   kappa = max( 4 pi L q/e + 2 varpi + 16 pi m^2 L M/(omega0 e d),
                                                        4 pi M q/(omega0 d) + 2 varpi + 4 pi m M/(omega0 d) ).

Also `|u| <= d q`, `|v| <= e varpi`, and `Phi(U_{s-2d,t-e}) subset U_{s-d,t}`.

**Proof.**

*Step 1, the generator.* Let `u = K(P^y) / Omega` (componentwise) on `U_{s,t}`. By K1, K2,
`Omega u_mu = P^y`, `<u> = 0`, and by K3 and `|1/Omega| <= 2/omega0`:

    |u| <= pi beta / omega0 =: rho_u.

By Cauchy in `x` (a disc of radius `d` around a point of `U_{s-d,t}` stays in `U_{s,t}`),
`|d_{y_i} Omega| <= 2 L omega0 / d` on `U_{s-d,t}`. Put `S = sum_i d_{y_i}Omega u_i`. It has
mean zero (`u` has, `Omega_y` does not depend on `mu`), and `|S| <= 2 pi m L beta / d`. Let
`v = K(P^mu + S) / Omega` on `U_{s-d,t}`. Then `Omega v_mu = P^mu + S` and

    |v| <= (pi/omega0)(alpha + 2 pi m L beta / d) =: rho_v.

Scaled sizes: `u~ = rho_u/d = pi beta/(omega0 d) <= q` (as `beta <= d e_P`), and
`v~ = rho_v/e = pi alpha/(omega0 e) + 2 pi^2 m L beta/(omega0 d e) <= q (1 + 2 pi m L / e) <= 8 m L q / e = varpi`,
using `1 + 2pi < 8`, `e <= 1`, `m, L >= 1`. So `max(u~, v~) <= varpi`; also `|u| <= d q`, `|v| <= e varpi`.

*Step 2, the derivative of `phi`.* By Cauchy (radius `e` in `lambda`, `d` in `x`) on `U_{s-2d,t-e}`:
`|d_lambda v| <= rho_v/e`, `|d_{y_j} v| <= rho_v/d`, same for `u` with `rho_u`. Row `0` of `D phi` gives, in
`|| . ||_w`, `rho_v/e + m (d/e)(rho_v/d) = N v~`. Row `i`: `(rho_u/e)(e/d) + m rho_u/d = N u~`.
So `||D phi||_w <= N varpi <= 1/2`, and the Neumann series gives `||(D Phi)^{-1}||_w <= 2`.
Since `|v| <= e`, `|u| <= d` (as `varpi <= 1`), `Phi` maps `U_{s-2d,t-e}` into `U_{s-d,t}`.

*Step 3, the pull-back.* `V o Phi = (Omega(y+u) + P^mu o Phi, F(y+u) + P^y o Phi)`; `V_0` does not depend on
`mu`. Put `T = V_0(y+u) - V_0(y) - D_y V_0 u` (second-order part, `x`-shift only). Using the two
equations of step 1:

    (D Phi) V_0 = (Omega + P^mu + S + v_y F,  F + P^y + u_y F),
    V o Phi - (D Phi) V_0 = Q,
    Q^mu = T^mu + (P^mu o Phi - P^mu) - v_y F,
    Q^y  = T^y  + (P^y  o Phi - P^y ) + F_y u - u_y F.

(The cancellation of `S` and of `P` is the point. The program checks it, `the_pulled_back_field_is_v0_plus_q`,
for `m = 1`, with the two equations as givens.) Then `W = (D Phi)^{-1} V o Phi = V_0 + (D Phi)^{-1} Q`.
Put `E = (D Phi)^{-1} Q`; `|E|_w <= 2 |Q|_w`.

*Step 4, the five estimates.* All on `U_{s-2d,t-e}`.

* `T`. For a component `h` of `V_0`, `g(tau) = h(y + tau u)` is holomorphic for `|tau| < 1/u~` (the point
  stays in `U_{s-d,t}`), bounded by `sup |h|`. So `|g(1) - g(0) - g'(0)| <= sup|h| sum_{k>=2} u~^k <= 2 sup|h| u~^2`
  for `u~ <= 1/2`. Hence `|T^mu| <= 4 L omega0 u~^2`, `|T^y| <= 4 M u~^2`.
* Shift of `P`. With `theta = max(u~, v~) <= varpi <= 1/2`, the same disc argument along `phi` gives
  `|P^mu o Phi - P^mu| <= 2 alpha theta`, `|P^y o Phi - P^y| <= 2 beta theta`.
* `v_y F`. `|d_{y_i} v| <= rho_v/d`, `|F| <= 2M`: `|v_y F| <= 2 m M rho_v / d = 2 m M v~ e/d`.
* `u_y F` and `F_y u`. Each is at most `2 m M u~` (Cauchy for `F` on `U_{s-d,t}`: `|F_y| <= 2M/d`; `|u| <= d u~`).

Divide by the weights, with `alpha <= e e_P`, `beta <= d e_P`, `u~ <= q`, `v~ <= varpi`, `omega0 q = pi e_P`:

    |Q^mu|/e <= e_P [ 4 pi L q/e + 2 varpi + 16 pi m^2 L M/(omega0 e d) ],
    |Q^y|/d  <= e_P [ 4 pi M q/(omega0 d) + 2 varpi + 4 pi m M/(omega0 d) ].

(For the last term of the first line: `2 m M v~ /d <= 2 m M varpi/d = 16 m^2 L M q/(e d)`.) This is
`|Q|_w <= kappa e_P`. QED.

**Injectivity of `Phi`.** If `Phi(z1) = Phi(z2)` for `z1, z2` in the smaller domain, then
`|z1 - z2|_w = |phi(z1) - phi(z2)|_w <= 2 varpi`, so the segment from `z1` to `z2` stays within
weighted distance `2 varpi` of `z1`. On it the Cauchy radii are only `(1 - 2 varpi)(d, e)`, so
`||D phi||_w <= N varpi / (1 - 2 varpi)` there. (The first draft said `varpi` and `1/2` with no loss of
margin; that is not enough from `N varpi <= 1/2` alone: for `N = 2` it gives the bound 1.) In the
theorem `N varpi_j <= 810 Theta_* <= 0.003`, so `||D phi||_w <= 0.003/(1-0.006) < 1/2` on the
segment, and `|z1 - z2|_w <= 1/2 |z1 - z2|_w`. So `z1 = z2`. (Hand join, sorry 3.)

## 5. Iteration: the theorem

**Parameters.** `d = sigma/(4n)`, `e = tau/(2n)`. Since `sigma <= tau`, `d <= e`. Step `j` runs on
`U_{s_j, t_j}` with `s_j = sigma - 2jd`, `t_j = tau - je`. After `n` steps `s_n = sigma/2`, `t_n = tau/2`
(program: exact for `n <= 2000`; it is `n * sigma/(2n)` and `n * tau/(2n)`).

**The constants at the start.** `M = delta omega0 sigma`. `e_0 = max(2M/e, 2M/d) = 2M/d = 8 n M/sigma`.
Then, using `M/(omega0 d) = 4 n delta` and `M/(omega0 d e) = 8 n^2 delta/tau`:

    q_0 = pi e_0/omega0 = 8 pi n delta,    varpi_0 = 8 m L q_0 / e = 128 pi m L n^2 delta / tau.

Put `Theta_* = m^2 L n^2 delta / tau`. Then:

* `N varpi_0 <= 2 m varpi_0 = 256 pi m^2 L n^2 delta/tau <= 810 Theta_*`.
* First bracket of `kappa`: `4 pi L q_0/e = 64 pi^2 L n^2 delta/tau`; `2 varpi_0 = 256 pi m L n^2 delta/tau`;
  `16 pi m^2 L M/(omega0 e d) = 128 pi m^2 L n^2 delta/tau`. Sum `<= (64 pi^2 + 384 pi) Theta_* <= 1900 Theta_*`.
* Second bracket: `4 pi M q_0/(omega0 d) = 128 pi^2 n^2 delta^2 <= 128 pi^2 n^2 delta/tau`
  (as `delta <= 1`, `tau <= 1`); `2 varpi_0`; `4 pi m M/(omega0 d) = 16 pi m n delta`.
  Sum `<= (128 pi^2 + 256 pi + 16 pi) Theta_* <= 2200 Theta_*`.

So `kappa <= 2200 Theta_*` as long as `e_P <= e_0`. (Program: these numbers with `pi` at both ends of
`(3.1415, 3.1416)`.) A step gives `P' = E - <E>`, `|P'|_w <= 2 |E|_w <= 4 |Q|_w <= 4 kappa e_P`, so

    e_{j+1} <= 8800 Theta_* e_j <= Theta e_j,    Theta := 9000 Theta_*.

`Theta <= 1/32` is the hypothesis, hence `Theta_* <= 1/288000`, `delta <= 1/288000`, and `e_j <= e_0` for all `j`,
so the bound on `kappa` holds at every step. `<E>` is a function of `x` only, and holomorphic: the mean over
real `mu` does not depend on `Im mu`. It does not depend on `lambda`; the new `V_0'` is `V_0 + <E>` and the
new oscillating part is `P'`.

**(a) persists.** Initially `|Omega_0 - omega| = |<g1>| <= M = delta omega0 sigma <= omega0/8`, so
`7omega0/8 <= |Omega_0| <= L omega0 + omega0/8`; and `|F_0| <= M`. At step `j` the change of `Omega` is
`|<E^mu>| <= e |E|_w <= 2 e kappa e_j`, summing (ratio `<= 1/32`, sum `<= 32/31`) to at most
`2.1 e kappa e_0 = 8.4 kappa M tau/sigma = 8.4 kappa delta tau omega0`, which is at most `omega0/8`
since `kappa <= 2200/288000 < 0.008` and `delta <= 1/288000`. The change of `F` sums to at most
`2.1 d kappa e_0 = 4.2 kappa M <= M`. So `|Omega_j - omega| <= omega0/4`, hence `omega0/2 <= |Omega_j| <= 2 L omega0`
and `|F_j| <= 2M`: (a) holds with the same constants at every step. (Program: the numeric inequalities.)

**The output.** After `n` steps the field in the chart `Phi_n = Phi_1 o ... o Phi_n` (each `Phi_j` maps
`U_{s_j,t_j}` into `U_{s_{j-1},t_{j-1}}`; `Phi_n` is injective as a composition of injective maps, with
all pieces restricted to the smaller domains) is `(Omega_n(x), F_n(x)) + P_n` on `U_{sigma/2,tau/2}`, with
`omega_n = Omega_n`. And

    |P_n^x| <= d e_n <= (sigma/4n)(8 n M/sigma) Theta^n = 2 M Theta^n,
    |P_n^lambda| <= e e_n <= (tau/2n)(8 n M/sigma) Theta^n = 4 (tau/sigma) M Theta^n.

The displacement: `|u_j| <= d q_j`, `|v_j| <= e varpi_j`, `q_j <= q_0 Theta^j`. Summing with `32/31`:
`sum |u_j| <= (32/31) d q_0 = (64/31) pi sigma delta <= 6.5 sigma delta`, and
`sum |v_j| <= (32/31) e varpi_0 = (32/31) 64 pi m L n delta <= 208 m L n delta`. (Program.)

**Derivatives.** On `U_{sigma/4,tau/4}`, a holomorphic `g` bounded by `H` on `U_{sigma/2,tau/2}` has
`|d^a g| <= a! (4/sigma)^{|a|} H` for every multi-index (Cauchy in the polydisc of radius `sigma/4 <= tau/4`; `|a| <= k`
gives `a! <= k!`). That is the `C^k` claim. For `k = 9` the remainder is `<= 9! 4^9 (4 tau/sigma) M Theta^n / sigma^9`.
QED for the theorem, modulo the three sorries.

## 6. What the corrected result says about S4a

1. **Order `n` is a power `Theta^n` of one number**, with `Theta` linear in `delta`, quadratic in `n`,
   quadratic in `m`, linear in `L`, inverse in `tau`. The task wanted `delta^n`, and that is what one
   gets if `L`, `m`, `tau` are `O(1)`. So `B_n = a n + b`, with `a` the power of `d` in `delta`, and
   `b` the powers of `d` in `M`, `1/tau`, `sigma^(-k-1)` (and `(1/tau)^n` adds to `a`).
2. **`tau` is the dangerous parameter.** If the angle strip has width `tau = c d^g` then `a` becomes `a + g`.
   If `tau = sigma`, as the task's "same width in all variables" reads, then `a` is replaced by `a + (power of sigma)`.
   This must be read off from the analytic strip of the Kepler-type normal form in the arc.
3. **`L = sup|omega| / omega0` must be bounded on the arc.** If `omega ~ d^{-3/2}` varies by a bounded factor
   across the `x`-width, it is. This is the content of J2.
4. **The theta direction** (`theta' = 1`) lies in `f`, so `|f| <= M` with `M = eps + 1`, and `F_0 = <f>` carries it.
   Nothing is lost: the oscillating part is `f - <f>`, the rate `1` is part of `F_n`.
5. **`delta0` depends on `n`.** In S4a "for every `n` there is `p0(n)`" is what is needed. That is exactly the
   statement here.

## 7. The program, and what it does not check

Run: `uv run chemlean three_bodies/leaves/r2-g2-one-frequency-averaging-explicit.chem.py`
gives "not finished (6 theorems; resting 1 on sorry, 2 on assumptions)". The `assumptions` are the two
homological equations used as `given`. The `--sorries` list names three steps:

1. The kernel `K` (K1 to K3, section 3).
2. Cauchy in the weighted polydisc, the weighted operator norm bound, the Neumann series, and the two disc
   estimates `|g(1)-g(0)| <= 2 theta sup|g|`, `|g(1)-g(0)-g'(0)| <= 2 theta^2 sup|g|`.
3. Injectivity of `Phi`, holomorphy of the pull-back, and composition of the `n` charts.

These are standard and written out in sections 3 and 4. They are not machine checked.

**Checked exactly:** the cancellation of the pulled-back field (one slow variable); `1 + 2 pi <= 8`;
the coefficients 1900, 2200 and `4 * 2200 <= 9000`; the side conditions under `Theta <= 1/32`; the width
budget for `n <= 2000`; the geometric sum `32/31`; the empty-range covering in `n < 40`, `m <= 3`, `L <= 5`.
For `m > 1` the pulled-back identity is the same line with sums; it is not run for `m = 2`.

## 8. Residual joins (not shown)

* **J2.** In the application, `omega`, `f`, `g1` are holomorphic in a strip with `L`, `tau`, `M` as in
  section 1, with the powers of `d` stated in section 6. Not read, not shown.
* **J4.** The hypothesis `omega0 <= |omega|` on the **complex** tube. The task says "real part". If
  `|omega| <= L omega0` on `U_sigma`, Cauchy gives `|d_i omega| <= L omega0/(sigma - s)` on `U_s`, so
  `|omega(x+iy) - omega(x)| <= m s L omega0/(sigma - s)`. This is `<= omega0/2` only for `s <= sigma/(2 m L + 1)`,
  **not** `sigma/4` (the first draft said `sigma/4`, which is false for `m L > 1/2`). Then use `s` in place of
  `sigma` and `omega0/2` in place of `omega0`: `delta` grows by a factor about `2 m L`, so `Theta` gets
  `m^2 L^2` instead of `m^2 L` in that application. Constants not redone.
* **J5.** The tube shape `dist_inf(x, X) < s`. For another norm the Cauchy step needs "a polydisc of
  radius `d` around `U_{s-d}` stays in `U_s`".
* **J6.** Analyticity in an extra parameter `p`: not touched. The one-step lemma is for a frozen `p`.
  Analytic dependence on `p` follows if `K`, division by `Omega`, Cauchy and composition are applied with `p`
  as a further variable; not written.
* **J7.** The `x`-component of `f` along `theta` counts as `M` in `|F| <= 2M`. If the real size of `F` is `M_F >> M`
  (the rate `1` against a tiny `eps`), replace `2M` by `2 M_F` in (a) and in the constants; then `M/(omega0 d)`
  becomes `M_F/(omega0 d)` in the terms with `F` (the `v_y F`, `u_y F`, `F_y u` terms). This **can** change `delta`
  to `max(M, M_F) / (omega0 sigma)`. With `M = eps + 1` as in the task it is the same.
* Reading of the task: `eps + 1` is taken as `M`. If `g1` is smaller (size `eps`), nothing is lost.

## 9. Verdict

* The statement as given: **ill-posed** (missing bound on `g1`, missing bound on `omega`, one width for two
  different variables, `delta0` independent of `n`), and the remainder bound `delta^n sigma^(-9)` holds
  only with `tau` of order one. The `delta0(m)` version is true but vacuous for `delta >= delta0(m,n)`.
* The corrected theorem (section 1) is **proved by hand with explicit constants**, `proved-conditional`
  because three analytic facts are named `sorry` in the program and J2 (the application) is open.
* For S4a: `B_n = a n + b` follows, provided `L`, `tau`, `M`, `sigma` have bounded powers of `d`. The leaf
  `arc-field-bounds` has to supply them.
