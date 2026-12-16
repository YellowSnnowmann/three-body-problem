# G1-H21 round 2. The interaction has weight 6, in closed form

Lemma `r2-g1-h21-data-exact-weights`, kind computation. Serves G1-H21.
Program: [r2-g1-h21-data-exact-weights.totum.py](r2-g1-h21-data-exact-weights.totum.py).

**Status: proved-conditional.** The algebra (cancellation, scaling, weight of the
field of rho B) is checked by the program in exact arithmetic. The analytic part
(complex tube, Schwarz step, Cauchy estimates) is a short hand proof below.
The program names it as four `sorry` in one theorem. The claim is true with
three small corrections (section 5). It closes J2 and the data half of J6 of
[h21 equivariant normal form](h21-equivariant-normal-form.md) with no multipole series.

## Joins by reading, and sources

* J1. **Setting.** `E = eps + rho B - Psi` and `Psi = lambda [alpha/|Y+beta q| +
  beta/|Y-alpha q| - 1/|Y|]` are note 95 lines 48 and 49 (**read**, those lines only).
  `alpha + beta = 1`. That the outer bracket is `{Y, V} = 1/rho`, so that in
  `(p^2 Y, V/p)` it is `p/rho`, is note 183 section 1 (**read**). Taken, not rederived.
* J2. **Which `q` and `Y'` occur.** That a bound Kepler pair has `|q| <= a(1+e)` and
  `a'(1-a1) <= |Y'| <= a'(1+a1)` with `a' = K/(2|J'|)` is the textbook ellipse
  (Kepler orbit, `r` between `a(1-e)` and `a(1+e)`). Stated, not cited.
* J3. **Standard complex analysis.** Principal branch of a square root on the
  right half plane, the maximum modulus principle, Cauchy estimates on a polydisc.
  Textbook, used by name, no source read.

Sources: note 95 line 48 to 49 (read). Note 183 section 1 (read). Nothing else.
A CAS check (sympy 1.14) was run in a scratch file, not kept: it gave the series
of `F` below, `0, 0, a(1-a)(3 s^2 - m)/2, ...`, as the program does. A float run of
`Psi / p^6` at `p = 0.2, 0.1, 0.05` for `q`, `Y'` of length `1.2`, `2.5` gave
`-0.01245, -0.01589, -0.00348` against the limit formula `-0.01254, -0.01589, -0.00347`.
That is evidence, not proof.

## 1. Notation and the fixed constants

Norms: `|z|` is the Hermitian norm on `C^3`; `z.w = sum z_i w_i` is the bilinear
product (no conjugation), which agrees with the real dot product on real vectors.
Write `t = p^2`.

The real compact sets give three numbers (J2):

* `Rq0 = (3/2)(1 + c0)`, an upper bound for `|q|` on `K_in` (`a <= 1+c0`, `e <= 1/2`).
  No lower bound on `|q|` is needed: `Psi` has no singularity in `q`.
* `r0 = (K/(2 b1)) (1 - a1)`. Since `b1 < K/2` this is `> 1 - a1 > 0`. It is a
  lower bound for `|Y'|` on `K_out`.
* `R0 = (K/(2 b0)) (1 + a1)`, an upper bound for `|Y'|` on `K_out`.

Choose, in this order (they depend only on `alpha, beta, lambda, K, rho, c0, b0, b1, a1`;
`rho` and `K` enter only through these numbers):

    sigma0 = r0^2 / (24 R0),
    Rq = Rq0 + sigma0,
    t*  = min( 1 , r0^2 / (16 Rq (R0 + sigma0 + Rq)) ),    p* = sqrt(t*).

Then `2 R0 sigma0 + sigma0^2 <= r0^2/8` (as `R0 >= r0`). The tube of the claim is
`T_sigma` with `sigma = sigma0 / 2`.

The wide domain `U` is: `q` with `|q - q_r| <= sigma0` for some real `q_r` in the
projection of `K_in` to `q`; `Y' = y + eta`, `y` in the real outer set, `|eta| <= sigma0`,
`t` complex, `|t| <= t*`.

## 2. The scaling, and the field of rho B (claim (a))

As in the claim: `Y' = p^2 Y`, `V' = V/p`.

`|V|^2 = p^2 |V'|^2` and `1/|Y| = p^2/|Y'|`, so `rho B = rho p^2 J'` with
`J' = |V'|^2/2 - K/|Y'|`. Then, with `{Y, V} = 1/rho` (so `{Y', V'} = p/rho`):

    dY'/dtau = p^2 * (1/rho) d(rho B)/dV = p^2 V = p^3 V' = p^3 dJ'/dV',
    dV'/dtau = (1/p) * ( -(1/rho) d(rho B)/dY ) = -(1/p) K Y/|Y|^3
             = -p^3 K Y'/|Y'|^3 = -p^3 dJ'/dY'.

This is `X_{rho B} = p^3 (dJ'/dV', -dJ'/dY')` in `(Y', V')`: weight 3. The program checks
both lines and the energy identity exactly at the point `Y' = (3,4,12)`, `V' = (1,2,2)`,
`rho = 2`, `K = 5`, `p = 1/3` (a point where every norm is rational). The general
case is the two-line computation above.

## 3. The closed form of Psi (claim (b))

For a real `p > 0` and `c` in `{beta, -alpha}`:

    p^4 |Y + c q|^2 = Y'.Y' + 2 c t Y'.q + c^2 t^2 q.q =: Q_c        (1)

(program, exact at three rational points; it is a polynomial identity of degree 2.)
Since `|Y + c q| = p^-2 sqrt(Q_c)` with the positive root,

    Psi = lambda p^2 [ alpha Q_beta^(-1/2) + beta Q_(-alpha)^(-1/2) - (Y'.Y')^(-1/2) ].

Write `Q_c = (Y'.Y') (1 + w_c)` with

    w_c = 2 c t s + c^2 t^2 m,   s = Y'.q / Y'.Y',   m = q.q / Y'.Y'.

Then `Psi = lambda p^2 (Y'.Y')^(-1/2) F`, where

    F(t; s, m) = alpha f_beta + beta f_(-alpha) - 1,   f_c = (1 + 2 c s t + c^2 m t^2)^(-1/2).

**Series.** `(1+x)^(-1/2) = 1 - x/2 + 3x^2/8 - ...` gives
`f_c = 1 - c s t + (3 c^2 s^2 - c^2 m)/2 t^2 + O(t^3)`. So

* `t^0` coefficient of `F`: `alpha + beta - 1 = 0`.
* `t^1` coefficient: `-alpha beta s + beta alpha s = 0`.
* `t^2` coefficient: `(3 s^2 - m)/2 * (alpha beta^2 + beta alpha^2) = alpha beta (3 s^2 - m)/2`,
  using `alpha + beta = 1`.

The program does the same as polynomials in `(alpha, s, m)` with `beta = 1 - alpha`, by the
binomial series to order 3, and checks the three coefficients as polynomial identities,
and that the `t^2` coefficient is not zero. No float, no sampling.

**Reading of the limit.** At `t = 0`, `psi_0 = lambda alpha beta (3 (Y'.q)^2 - |q|^2 |Y'|^2) / (2 |Y'|^5) =
lambda alpha beta |q|^2 P2(cos theta) / |Y'|^3`. This is the quadrupole. It is not zero, so
weight 6 is exact and cannot be improved.

## 4. The analytic part (claim (c))

**Step A. The branch.** On `U`, `Y'.Y' = |y|^2 + 2 y.eta + eta.eta`, so
`| Y'.Y' - |y|^2 | <= 2 R0 sigma0 + sigma0^2 <= r0^2/8 <= |y|^2/8`. Hence `Re(Y'.Y') > 0`,
`|Y'.Y'| >= (7/8) r0^2`, and `(Y'.Y')^(-1/2)` (principal) is holomorphic with
`|(Y'.Y')^(-1/2)| <= 1.07 / r0`. It equals `1/|Y'|` at real points.

For `|t| <= t*`: `|Y'.q| <= (R0 + sigma0) Rq`, `|q.q| <= Rq^2`, `t* <= 1`, so

    |2 c t Y'.q + c^2 t^2 q.q| <= t* Rq (2 (R0 + sigma0) + Rq) <= 2 t* Rq (R0 + sigma0 + Rq) <= r0^2/8,

by the choice of `t*`. Divide by `|Y'.Y'| >= (7/8) r0^2`: `|w_c| <= 1/7` (`|c| <= 1`).
So `1 + w_c` stays in the disc of radius `1/7` about 1, the principal root
`(1 + w_c)^(-1/2)` is holomorphic in `(q, Y', t)` on `U`, `|f_c| <= (6/7)^(-1/2) < 1.09`,
and `|F| <= alpha 1.09 + beta 1.09 + 1 < 2.1`. At real points everything is the
positive root, so `Psi` of note 95 is `lambda p^2 (Y'.Y')^(-1/2) F` for real `p`.

**Step B. Schwarz.** Fix `(q, Y')` in `U`. `F(., q, Y')` is holomorphic on `|t| <= t*`,
`F(0) = 0` and `F'(0) = 0` (section 3). So `G = F / t^2` is holomorphic on the disc, and
by the maximum modulus principle on `|t| = t*`, `|G| <= 2.1 / t*^2`. `G` is jointly
holomorphic in `(q, Y', t)` (a quotient of holomorphic functions with a removable
singularity, or `G = integral of F''` along the segment). Define

    psi(q, Y', t) = lambda (Y'.Y')^(-1/2) G(q, Y', t).

Then `Psi = p^2 * lambda (Y'.Y')^(-1/2) * t^2 G = p^6 psi`. It is holomorphic on `U`,
and `|psi| <= M := 2.3 lambda / (r0 t*^2)`.
Because `psi` depends on `p` only through `t = p^2`, `Psi_p := p^6 psi(q, Y', p^2)`
is holomorphic in `p` on `|p| <= p*` (even in `p` apart from the factor `p^6`).

**Step C. Estimates.** For complex `p` with `|p| <= p*`, on `T_sigma`
(`sigma = sigma0/2`, contained in `U` with room `sigma` in every coordinate):

* `|Psi| <= M |p|^6`.
* The Cauchy estimate in each coordinate of `q` and `Y'` over a disc of radius `sigma`:
  `|d psi / d q_i|, |d psi / d Y'_i| <= M / sigma`, so each gradient has norm at most
  `sqrt(3) M / sigma`, and `|dPsi/dq|, |dPsi/dY'| <= sqrt(3) (M / sigma) |p|^6`.
  `Psi` has no `u` dependence, so `dPsi/du = 0`. In the original variables
  `dPsi/dY = p^2 dPsi/dY'` is smaller, which only helps.
* The derivative in `p` (this is what J6 of the h21 leaf uses): for `|p| <= p*/sqrt(2)`,
  Cauchy in `t` on `|t - p^2| <= t*/2` gives `|d psi / d t| <= 2 M / t*`, so
  `|d Psi_p / d p| = |6 p^5 psi + 2 p^7 psi_t| <= (6 M + 4 M p*^2 / t*) |p|^5 <= 10 M |p|^5`.

With `C = max( M, sqrt(3) M / sigma )`, the lemma holds with the constants
`sigma, p*, C` above, which depend only on `alpha, beta, lambda, K, rho, c0, b0, b1, a1`
(through `Rq0, r0, R0`; `rho` and `K` through `r0, R0` only).

## 5. Corrections to the statement as given

1. `|q|` on `K_in` lies in `[(1-c0)/2, 3(1+c0)/2]`, not `[1/2, 3/2]`. Only the upper
   bound is used.
2. The condition `|t||q| < |Y'|/4` is enough for real `Y'` only. On a complex tube
   `|Y'.Y'|` can be much smaller than `|Y'|^2`. The condition used here is the one
   of section 1: `t*` from `r0, R0, Rq`, and `Re(Y'.Y') > 0` on the tube. This is
   a repair of wording, not a weakening: the same lemma holds.
3. For complex `p` the object bounded is `Psi_p := p^6 psi(q, Y', p^2)`, which is
   the continuation of the real `Psi` in `p` at fixed scaled variables. It is not
   the physical `Psi` at complex `Y = Y'/p^2`. This is exactly what J6 needs.
4. Not a correction but a sharpening: `Psi = sum_k p^(6+2k) psi_k`, so only even
   weights occur in `Psi`. The weight 7 of the h21 toy comes from elsewhere.

## 6. What this leaves

* The tube `T_sigma` here is around `K_in x K_out` in `(q, Y')` only. The h21 leaf also
  needs the tube in `(u, V')`, but `Psi` does not depend on `(u, V')`, so the estimates
  hold there with the same constants. How `K_in` is complexified in `u` is part of
  J3 of the h21 leaf (the Kepler circle action), not shown here.
* Not shown: that `Psi`, after the change to action-angle variables, has the same
  bounds. That is J3 and J4 of the h21 leaf. This lemma gives the data in Cartesian
  `(q, Y')`, where the flow is analytic away from collision.
* Nothing is assumed about the quoted multipole expansion. The result does not
  depend on it. It agrees with it: the first term is the quadrupole.
