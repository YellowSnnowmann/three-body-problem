# r2-g3-shear-chart-c1-small. The shear chart, and when phi is small

Round 2 leaf, kind new-math. It serves Z4 of
[h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md) and J6 of
[h42-area-density-and-crossing](h42-area-density-and-crossing.md). It builds on
[r2-g3-circle-location-and-graph-form](r2-g3-circle-location-and-graph-form.md).
Program: [r2-g3-shear-chart-c1-small.totum.py](r2-g3-shear-chart-c1-small.totum.py)
(15 theorems, one `sorry`: exp beats every power, textbook).

**Verdict: proved-conditional, with a correction that matters.**

- On a d-range with `d >= p^s` (`s` fixed), the lemma is proved from the
  hypotheses (A1) to (A3) below, with an explicit order `J0(c)`. The C^0 and C^1
  claims need `J >= c + b s + 1`. The C^4 claim (the one Herman needs) needs
  `J >= 32 c + b s + 1`.
- On the whole range `d >= exp(-a/p^3)` the lemma **does not follow** from "shear
  plus `K p^J`" for any fixed `J`. Section 7 gives a counterexample that
  satisfies every stated hypothesis. The loss is in the twist, not in the
  chart. The statement must be restricted to `d >= p^s`, or its hypothesis
  made relative (A3'), see section 8.
- Changing the clock to `chi` does not repair it (section 7). It is not
  shown that nothing does.

## Joins by reading, and sources

- **J5 (h42): the graph map is a shear plus `K p^J` in C^5.** Note 184 s3,
  "O(p^J) in C^5", via h42 J5. **Read** in note 184 and in the h42 leaf. Not
  re-derived. It is hypothesis (A1) here, and the constant `K` is **not**
  uniform in `d` (README gap 2).
- **J7 (h42): the powers do not depend on the order.** Note 184 s4, "all
  coordinate costs ... at worst fixed powers of p^-1". **Read**, not shown.
  It is (A2) here, as `M <= p^-c`, `c` independent of `J`.
- **Formula (5), note 185 s4**, `p^3 omega = (K/I^3)(rho/(2D))^(3/2)(1+O(p^4))`.
  **Read** (statement), not re-derived. Used only to size `M`:
  `M ~ p^-3 d^(-3/2)` (section 6), as in the r2-g3 location leaf (its J1).
- **J3 (degree one, location leaf):** `lambda_+ - lambda` lifts to a periodic
  function, so `r` is defined. **Read in part.**
- **h41 section chart.** Only **read via the README** (uniformity in `d` is
  false). Its leaf was not opened here.
- Inverse function theorem, Faa di Bruno for compositions, Taylor with
  remainder: textbook, **used from memory**.
- Nothing here uses Herman's theorem.

## 1. The statement, made exact

Let `S^1 = R/Z`. Let `U = S^1 x I0`, `I0 = {|j - 7/2| <= 2/5}`, a subset of
`B = [2,5] x S^1`. The return map `G` on `U` is written with lifts as

    G(lambda, j) = ( lambda + omega0(j) + e1 , j + e2 ),

with `e = (e1, e2)` periodic in `lambda`. Define
`r(lambda, j) = omega0(j) + e1(lambda, j) - n - gamma_0`. This is
`lambda_+ - lambda - n - gamma_0` (the definition in the location leaf). The
hypotheses:

- **(A1) shear plus error.** `e` is C^5 on `U` with `||e||_{C^5} <= eps`,
  `eps <= 1/100`.
- **(A2) the twist.** `omega0` is C^5 on `I0`. Put
  `M = max_{1<=k<=5} sup |omega0^(k)|`. Then `|omega0'| >= 11` on `I0`, so
  `M >= 11`. The costs are `M <= p^-c`, with `c` independent of `J`.
- **(A3) smallness.** `M eps <= 1/12` (C^0, C^1 claims); for the C^4 claim,
  `C_4 M^32 eps <= 1/4` (section 5).
- **(A4) the offset.** `n` is an integer and `gamma_0` real, with
  `|r(lambda, 7/2)| <= 51/100`. This holds for any `gamma_0` (offset at most
  `1/2`, plus `eps`). If `gamma_0` is free and set to `omega0(7/2) - n`, then
  `|r(lambda, 7/2)| <= eps <= 1/100`.

**Claim.** (a) `Psi(lambda, j) = (lambda, r)` is a C^5 diffeomorphism of `U`
onto an open set containing `S^1 x {|r| <= 2}`; the preimage of that set lies in
`{|j - 7/2| <= 251/1000}`, and in `{|j - 7/2| <= 21/100}` under the free offset.
(b) On `|r| <= 2`, `Psi G Psi^-1 = (lambda + gamma_0 + r mod 1, r + phi)`.
(c) `||phi||_{C^0} + ||D phi||_{C^0} <= 1/4` when `M eps <= 1/12`. (d)
`||phi||_{C^4} <= C_4 eps M^32`.

The task asks for a neighbourhood of `B' = {|j - 7/2| <= 0.2}`. With slope only
`>= 10` and offset up to `1/2`, `B'` alone is **not enough**: `r` at
`j = 7/2 + 0.2` can be `1.5`. A neighbourhood of radius `0.26` is enough, and
this is why `U` is wider than `B'`. If `gamma_0` is free, radius `0.21` is enough
(`the_preimage_is_within_0_21_when_the_offset_is_free`). In the real regime the
slope is huge and the issue disappears.

## 2. The chart (claim a)

1. `r_j = omega0' + e1_j`, so `|r_j| >= 11 - 1/100 >= 10` on `U`
   (`the_slope_of_r_in_j_stays_at_least_ten`). `r_lambda = e1_lambda`, so
   `|r_lambda| <= eps <= 1/100 < 1/20`. This is the pair of bounds (T) of the
   location leaf. In this model it needs no `p^4 omega` bound, because the
   `lambda`-dependence is the error `e1` and not a relative error of (5).
2. `r_j` is continuous and never zero, so it has one sign on the connected
   `I0`. For each `lambda`, `r(lambda, .)` is strictly monotone. So `Psi` is
   injective, and `D Psi` has determinant `r_j != 0`. By the inverse function
   theorem `Psi` is a C^5 diffeomorphism onto its image, which is open.
3. The image is `{ r_-(lambda) < r < r_+(lambda) }`, with `r_pm = r(lambda,
   7/2 pm 2/5)`. At the end of `I0` of radius `0.26` already,
   `|r| >= 10 (0.26) - 51/100 >= 2`
   (`the_box_ends_are_beyond_two_in_r`). So the image contains `|r| <= 2`.
4. If `|r| <= 2` and `h = |j - 7/2|`, then `10 h - 51/100 <= 2`, so
   `h <= 251/1000` (`the_preimage_of_abs_r_at_most_two_is_within_0_251`).
5. `G` moves `j` by `|e2| <= 1/100`, so the image of such a point has
   `|j_+ - 7/2| <= 261/1000 < 4/10`, still in `U`
   (`the_image_of_the_chart_stays_in_the_domain`). So `Psi G Psi^-1` is
   defined on `|r| <= 2`.

## 3. The shear form (claim b)

Take `(lambda, r)` with `|r| <= 2`, `j = j(lambda, r)`. By definition of `r`,
the lifted first coordinate of `G(lambda, j)` is
`lambda_+ = lambda + n + gamma_0 + r`. This is exact, for every `e`. Mod 1
it is `lambda + gamma_0 + r`. The second coordinate of `Psi G` is
`r(G(lambda, j))`, so

    r(G) - r(lambda, j) = phi = F o Psi^-1,
    F(lambda, j) = omega0(j + e2) - omega0(j) + e1(G(lambda, j)) - e1(lambda, j).

For an exact shear (`e = 0`) we get `F = 0`. All of `phi` is the error.

## 4. C^0 and C^1 (claim c)

Write `u = M eps`. All bounds use `M >= 11` and `eps <= 1/100`.

- **C^0.** `|omega0(j + e2) - omega0(j)| <= M eps` by the mean value
  theorem. `|e1(G) - e1| <= 2 eps`. So `|phi| <= (M + 2) eps`.
- **Derivatives of `F`.** `dG/dj = (omega0' + e1_j, 1 + e2_j)`.
  - `|d_j F| <= 2 M eps + eps (M + 11/10) + eps <= 3.2 M eps`
    (`the_partial_in_j_is_below_three_point_two_m_eps`). The first term is
    `|omega0'(j+e2)(1+e2_j) - omega0'(j)| <= M eps + M eps`. The middle term is
    `e1_lambda(G)(omega0' + e1_j)`. The last `eps` stands for
    `e1_j(G)(1+e2_j) - e1_j`, which is `<= 2.01 eps` by bounding each piece
    (not by a difference: `G` moves `lambda` by the large twist). The slack
    in `1.1 eps + eps` covers it (needs `2.02 eps`). Audit note: the original
    text listed only one `eps` here.
  - `|d_lambda F| <= M eps + 1.02 eps + eps` (the term
    `omega0'(j+e2) e2_lambda`, the term `e1_lambda(G)(1 + e1_lambda)` and
    `e1_j(G) e2_lambda`, and the term `-e1_lambda`).
- **The inverse chart.** `d_r j = 1/r_j`, so `|d_r j| <= 1/10`.
  `d_lambda j = - r_lambda / r_j`, so `|d_lambda j| <= eps/10`.
  Then `|d_r phi| = |d_j F| / |r_j| <= 0.32 M eps`, and
  `|d_lambda phi| <= |d_lambda F| + |d_j F| eps/10 <= 1.21 M eps`
  (`the_partial_in_lambda_is_below_one_point_two_one_m_eps`).
- **Sum.** `||phi||_{C^0} + |d_r phi| + |d_lambda phi| <= (M + 2 + 0.32 M +
  1.21 M) eps <= 1/4` once `M eps <= 1/12`
  (`the_c1_total_is_at_most_a_quarter`, `the_c0_bound_is_at_most_a_quarter`).
  Any other usual C^1 norm (max instead of sum) is smaller.

The chart costs nothing here: `d j` is bounded by `1`, not by a power of `M`.
The only price is the `M` in front, from `omega0' e2`.

## 5. C^4 and the order J0 (claim d)

**Inverse derivatives (shown).** Write `D = ` derivative in `(lambda, r)`. Then
`d_r = (1/r_j) d_j` and `d_lambda|_r = d_lambda - (r_lambda/r_j) d_j`. Claim:
`D^k j` is a finite sum of monomials `(product of at most 2k-1 derivatives of r
of orders 1..k) / r_j^(2k-1)`. For `k = 1`: `1/r_j` and `-r_lambda/r_j`. Each
further application of an operator either differentiates one factor (degree
unchanged), or differentiates `r_j^-s` (degree `+1`, power `s+1`), then
multiplies by `1/r_j` or by `r_lambda / r_j` (degree `+0` or `+1`, power
`+1`). So degree and power grow by at most `2` per order
(`the_inverse_derivative_degree_grows_by_two_each_order`). With `|r_j| >= 10`
and `||r||_{C^5} <= M + eps <= 2M`,

    || D^k Psi^-1 || <= C_k M^(2k-1)   (k <= 5).

**Composition (by hand, textbook).** For `F` in `C^k` and `Psi^-1` in `C^k`,
`||F o Psi^-1||_{C^k} <= C_k ||F||_{C^k} (1 + max_{i<=k} ||D^i Psi^-1||)^k`.
This is Faa di Bruno, **from memory**. So the factor is `M^(k (2k-1))`.

**`F` in C^k (k <= 4, by hand).** `omega0(j+e2) - omega0(j) = e2 times the
integral of omega0'(j + t e2) dt`, so its `C^k` norm is `<= C_k M eps` (this
needs `omega0 in C^5`). `e1 o G` costs `(1 + ||G||_{C^k})^k <= C (M)^k`, so
`||e1 o G||_{C^k} <= C_k eps M^k`. So `||F||_{C^k} <= C_k eps M^k`.

**Total.** `||phi||_{C^k} <= C_k eps M^(k + k(2k-1)) = C_k eps M^(2 k^2)`.
At `k = 4` the exponent is `32` (`the_c4_exponent_is_thirty_two`). This
exponent is crude (the true one is smaller; the C^1 case above has exponent
`1`, not `2`). It is **independent of `J`**. That is the content of "J large
enough".

**The order.** Let `eps <= K p^J` (A1) and `M <= p^-c` (A2).

- C^0, C^1: `M eps <= K p^(J - c) <= 1/12` for `p <= p0 := 1/(12K)` if
  `J >= c + 1`. So **`J0 = c + 1`**.
- C^4: `C_4 eps M^32 <= C_4 K p^(J - 32 c) <= 1/4` if `J >= 32 c + 1` and
  `p` small. So **`J0^(4) = 32 c + 1`**.

`p0` depends on `K = K(J)` and on `C_4`. That is fine: `J` is chosen first
from `c`, then `p` small. There is no circle, because `c` does not depend on `J`
(A2). If `c` did grow with `J`, no `J` would work. So the lemma rests on J7
exactly as the task says.

## 6. What `c` is, and the d dependence

By formula (5) (read), `omega0 = A (d j)^(-3/2)(1 + O(p^4))` with
`A = a0 p^-3`, and `d` enters only as the prefactor `d^(-3/2)`: every
`j`-derivative is of the same size as `omega0` itself, because `j` ranges in a
bounded interval (`the_j_twist_exponent_is_three_halves_at_fixed_j` of the
location leaf). So

    M ~ C p^-3 d^(-3/2).

- **`d` in `[d1, d0]` with `d1` fixed:** `M <= p^-(3 + eta)`, so `c = 3 + eta`
  for any `eta > 0` (absorbing `C` for `p` small).
- **`d >= p^s`:** `M <= p^-(3 + 3s/2 + eta)`, so `c = 3 + 3s/2 + eta`
  (`the_d_floor_gives_c_equal_three_plus_three_s_over_two`). If also
  `K(d) <= K0 d^-b` (powers of `1/d`, which is what h41 and H332 report,
  read), then `eps <= K0 p^(J - b s)`, and
  **`J0 = c + b s + 1`** for C^1
  (`j0_for_c1_is_c_plus_b_s_plus_one`), and `32 c + b s + 1` for C^4.
  These are explicit: fixed powers of `p`.

The numbers `b` and `s` are not computed here. `b` is the H41 constant.

## 7. The whole range `d >= exp(-a/p^3)` fails

The twist `M ~ p^-3 d^(-3/2)` at `d = exp(-a/p^3)` is `p^-3 exp(3a/(2p^3))`. It
is not a power of `p`. It is not covered by (A2) with any fixed `c`.

**This is not a defect of the proof.** The hypothesis (A3) is necessary in
substance. Counterexample, satisfying (A1), (A2), exact area preservation:

- `omega0(j) = W0 (7/(2j))^(3/2)` (a twist of the right shape),
  `e1 = 0`, `e2 = eps sin(2 pi lambda)`.
- The map `(lambda, j) -> (lambda + omega0(j), j + eps sin 2 pi lambda)` has
  Jacobian `[[1, omega0'], [2 pi eps cos, 1 + 2 pi eps omega0' cos]]` with
  determinant `1`. It is area preserving. `||e||_{C^5} <= (2 pi)^5 eps`.
- Here `r = omega0 - n - gamma_0` and `phi = omega0(j + e2) - omega0(j)`. At
  `lambda = 1/4`, `phi = omega0(j + eps) - omega0(j)`, and
  `omega0' = (3/(2j)) omega0 >= (3/10) omega0` on `j <= 5`. So
  `|phi| >= (3/10) W eps`, `W = min omega0` on the interval.
  It exceeds `1/4` once `W eps >= 5/6`
  (`a_drift_of_size_eps_moves_r_by_the_twist_times_eps`).
- With `W ~ p^-3 d^(-3/2)` and `d = exp(-a/p^3)` we have
  `W >= exp(3a/(2p^3))`. For `eps = K p^J` with `J` fixed, `W eps >= 5/6` for
  all small `p`, since `exp(x)` beats every power of `x`
  (`sorry` in the program, textbook). So `|phi|_{C^0} > 1/4`: the conclusion
  fails, while the hypothesis "shear plus `K p^J` in C^5" holds.

(The `exp` step: `exp(3a/(2p^3)) p^3 K p^J -> infinity` as `p -> 0`. Shown in
words only.)

So the **d-range must be restricted to `d >= p^s`** (section 6), or the
hypothesis changed to a relative one.

**The clock `chi`.** The task suggests the statement might be proved in the
clock `chi`. The return map `G` and the radius `r` do not depend on the time
parametrisation. The failing quantity is the drift `e2` of `j` per return
measured against `1/omega0'`, a geometric quantity. A change of clock does
not change it. The `chi` clock helps for the field bounds on the arc
(r2-g2-arc-field-bounds-chi-clock), which feed `K` and `eps`, and is
consistent with this: it can make `eps` itself smaller, not remove `M`. I did not
show that no other chart helps.

## 8. The corrected statement

**Lemma (corrected).** Assume (A1), (A2), (A4) and `M eps <= 1/12` (and, for
C^4, `C_4 eps M^32 <= 1/4`). Then claims (a) to (d) of section 1 hold, with
`G` extended periodically. For each fixed `s` and `b`, if
`eps <= K0 p^(J - b s)` and `M <= p^-(3 + 3s/2 + eta)`, then the conditions
hold for `d >= p^s`, `J >= J0`, and `p <= p0(K0, J)`.

**What the whole range needs (relative hypothesis, A3').**
`sup |e2| <= (1/12) / M`, with `M ~ p^-3 d^(-3/2)`; that is, the drift of `j`
per return is at most `p^3 d^(3/2)` (times a constant), in `j` units; in
`t = d j` units, `p^3 d^(5/2)`. Whether the real map has a drift this small down
to `d = exp(-a/p^3)` is **not shown here**. It is a statement about the
actual return map (note 52 and h314 slow drift, h332), not about the chart.
If the real drift is only a power of `p` times powers of `d`, it fails there
too, and then the invariant circle in the chart `r` is out of reach for
`d < p^s` by this route.

## Remaining joins and open items

- Audit (round 2 check): formula (5) gives the size of `omega0` but says
  nothing about the C^5 norm of its `O(p^4)` relative remainder. The sizing
  `M ~ p^-3 d^(-3/2)` for all five derivatives is a hand join, not read.

- J5 and J7 (hypotheses (A1), (A2)), read. J7 includes that the shear part
  `omega0` is the same for all orders, not re-derived.
- Formula (5) used only to size `M`. J2 of the location leaf (relative error
  in `lambda`) is not needed here; (A1) replaces it, but (A1) itself is read.
- The composition bound of section 5 is textbook, by hand, **with unspecified
  constants `C_k`**. The program checks the exponent arithmetic only.
- Whether `K(d) <= K0 d^-b` with a known `b`: open (README gap 2).
- Open: (A3') down to `exp(-a/p^3)`.
- Not claimed: exactness of `G~` in `(lambda, r)`; the area form is not constant
  in `r` (README gap 4). This leaf does not touch Herman's theorem.
- One `sorry`: exp beats powers (section 7).
