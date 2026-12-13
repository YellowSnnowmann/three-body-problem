# h4-k7-clock-osculating-element-tube: the first-exit tube and the osculating-element drift

Serves core **k7-clock** (the S3 / first-exit component), as the **independent
osculating-element route** to the periapsis hit: it avoids Duhamel, the integrated-twice
argument and the Sundman clock altogether. The periapsis estimate is read off directly from
the drift of the two osculating elements `s = q x u` (specific angular momentum) and
`b = u x s - q/r` (Laplace-Runge-Lenz vector), whose magnitudes are the spin `|s|` and the
inner eccentricity `e = |b|`.

**Status: proved.** Every analytic step is shown below. The scalar arithmetic and the three
polynomial vector identities behind the element rates are checked by
[h4-k7-clock-osculating-element-tube.chem.py](h4-k7-clock-osculating-element-tube.chem.py)
(`--sorries` lists nothing). There is **no join made only by reading**: no note, paper or
sibling leaf is used as a premise. The only non-derived ingredients are foundational
real-analysis facts (the fundamental theorem of calculus, the product and chain rules, the
triangle inequality for a vector integral, continuity), all applied to functions shown to be
`C^1` or `C^2`; these are named in section 10, not hidden.

Strict closure in the sense of [H-README](H-README.md) additionally requires a **second
agent** to read this argument for missing cases. That check has not been performed here, so
`strict_closed` is **false** even though every step is shown.

## 1. Setting and statement

Masses `m1, m2, m3 > 0`. Put `M = m1 + m2`, `mu_i = m_i/M` (so `mu1 + mu2 = 1`),
`gamma = m3/M > 0`, `c = max(mu1, mu2) > 0 > 0`. Units: length `a` is the initial osculating
inner semimajor axis, time is `sqrt(a^3/(G M))`, so `G M = 1` and the pair's inverse axis at
time 0 is `1`. Write `q = x1 - x2`, `u = q'`, `r = |q|`, `Y = x3 - (mu1 x1 + mu2 x2)`,
`V = Y'`, `R = |Y|`, `w0 = Y(0)·V(0)/R(0)`, and

    rho = 2/r - |u|^2,        lambda = 2 gamma / D^3,
    s = q x u,                b = u x s - q/r,        e = |b|.

**Hypotheses.**

(H1) `D > 0` satisfies condition (1) of [note 89](../notes/89-b-binary-clock.md):

    R(0) + 7 min(0, w0) - 2.04 c > D + 49 (1 + gamma) / (2 D^2),        (1)

and `lambda = 2 gamma / D^3 <= 1/1000`.

(H2) `rho(0) = 1`.

(H3) A **classical solution** of the three-body problem exists on `[0,7]`: `q` and `Y` are
`C^2` on `[0,7]`, all mutual distances are positive there, and Newton's equations hold at
every `t` in `[0,7]` (one-sided at the endpoints).

`gamma > 0` is part of the setting (the third body is present). If `gamma = 0` then `T = 0`
and `rho` is constant, so `rho == 1` and the strict inequality `|rho - 1| < 15 lambda = 0`
fails; the lemma is stated for `m3 > 0`. Also `lambda > 0` and `D > 0`.

**Lemma (osculating-element tube).** Under (H1)-(H3), for every `t` in `[0,7]`:

1. `|rho(t) - 1| < 15 lambda <= 15/1000`, hence `rho(t) > 0`;
2. `r(t) < 2.04` and `r(t)|u(t)| < 1.008`;
3. `R(t) - 2.04 c > D`, and every point of the pair segment `[x2(t), x1(t)]` is farther
   than `D` from body 3;
4. the **segment tide bound** `|T(t)| <= lambda r(t)`, where `T = gamma (F(x1) - F(x2))` is
   the tide of section 2;
5. the **osculating-element rates**

       s' = q x T,          b' = T x s + u x (q x T);

6. the **element drift**

       |s(t) - s(0)| <= 29 lambda,     |b(t) - b(0)| <= 29 lambda,
       |e(t) - e(0)| <= 29 lambda;

7. the **eccentricity identity** `e^2 = 1 - rho |s|^2`.

The same seven statements hold on `[-7,0]` under (H1) with `min(0,w0)` replaced by
`min(0,-w0)` (section 7). (In fact `|s - s(0)| < 29 lambda` and `|b - b(0)| < 29 lambda`
strictly; `<=` is what the statement needs.)

## 2. The equations, from Newton (J1)

With `G M = 1`, the masses in the equations are the fractions `mu_i`. Newton's law gives

    x1'' = mu2 (x2 - x1)/|x2 - x1|^3 + gamma (x3 - x1)/|x3 - x1|^3,
    x2'' = mu1 (x1 - x2)/|x1 - x2|^3 + gamma (x3 - x2)/|x3 - x2|^3,
    x3'' = -mu1 (x3 - x1)/|x3 - x1|^3 - mu2 (x3 - x2)/|x3 - x2|^3.

**Relative pair.** `x1 = mu2 q` and `x2 = -mu1 q`: indeed `x1 - x2 = q` and
`mu1 x1 + mu2 x2 = 0`. Hence `|x_i| <= c r`. Put `f(X) = X/|X|^3` and

    F(z) = f(x3 - z) = (Y - z)/|Y - z|^3,

where the second form uses `x3 - x_i = (x3 - xc) - (x_i - xc) = Y - x_i`. Subtracting the
two pair equations, the mutual terms give `-(mu1+mu2) q/r^3 = -q/r^3`, so

    q'' = -q/r^3 + T,        T = gamma (F(x1) - F(x2)).                 (2)

**Pair centre.** With `xc = mu1 x1 + mu2 x2`, the mutual terms cancel, and

    Y'' = -(1 + gamma) (mu1 F(x1) + mu2 F(x2)).                          (3)

**Energy clock.** `r^2 = q·q` gives `r' = q·u/r`. Then `d/dt (2/r) = -2 q·u/r^3` and
`d/dt |u|^2 = 2 u·q'' = -2 q·u/r^3 + 2 u·T`, so `rho = 2/r - |u|^2` is `C^1` on `[0,7]`
(because `r > 0` and `q` is `C^2`) and

    rho' = -2 u·T.                                                       (4)

Equations (2)-(4) are J1.

## 3. The field derivative, the segment, and the tide (J2, J3)

### 3.1 Derivative and operator norm

For `W != 0` put `G(W) = W |W|^{-3}`. From `d|W| = (W/|W|)·dW` and
`d(|W|^{-3}) = -3 |W|^{-5} W·dW`,

    DG(W) = I |W|^{-3} - 3 W W^T |W|^{-5},       DG(W) v = v/|W|^3 - 3 (W·v) W/|W|^5.

Write `W = rho_W n`, `|n| = 1`, split `v = a n + b_det` with `a = n·v`, `b_det·n = 0`;
then `|v|^2 = a^2 + |b_det|^2` and `DG(W) v = -2 a n/rho_W^3 + b_det/rho_W^3`, so

    |DG(W) v|^2 = 4 a^2/rho_W^6 + |b_det|^2/rho_W^6 <= 4 |v|^2/rho_W^6,
    |DG(W) v| <= 2 |v| / |W|^3.                                         (5)

The constant is sharp (`v = W` gives `DG(W) W = -2 W/|W|^3`). In coordinates (5) is the
polynomial inequality `|3 (W·v) W - |W|^2 v|^2 <= 4 |W|^4 |v|^2`, whose gap is
`|W|^2 |v|^2 - (W·v)^2 = |W x v|^2 >= 0`. Both are checked (the program's `jacobian_*`
theorems); the derivation of `DG` itself is the hand computation above.

### 3.2 The pair segment

For `z` on the segment `[x2, x1]` we have `z = sigma q` with `sigma in [-mu1, mu2]`, hence
`|z| = |sigma| r <= c r`. Suppose `R >= D + 2.04 c` and `r < 2.04`. Then
`|z| <= c r < 2.04 c`, so

    |Y - z| >= R - |z| > R - 2.04 c >= D.                               (6)

Thus the whole segment is at distance `> D`, and `F(z) = G(Y-z)` is `C^1` on it.

### 3.3 Tide and outer acceleration

Let `z(s) = x2 + s q`, `s in [0,1]`. By (6) and the chain rule, `s -> F(z(s))` is `C^1` with
derivative `-DG(Y - z(s)) q`. By the fundamental theorem of calculus, the triangle
inequality for a vector integral, and (5),

    |F(x1) - F(x2)| = |int_0^1 DF(z(s)) q ds| <= int_0^1 (2/D^3) |q| ds = 2 r / D^3.  (7)

Therefore, with `lambda = 2 gamma/D^3` and (2),

    |T| <= gamma |F(x1) - F(x2)| <= lambda r.                            (8)

Also `|F(x_i)| = 1/|Y - x_i|^2 <= 1/D^2` by (6), and `mu1 + mu2 = 1`, so (3) gives
`|Y''| <= (1 + gamma)/D^2 =: K`. Finally, `B = q·T` satisfies `|B| <= r|T| <= lambda r^2`.

### 3.4 The scalar radial acceleration

Where `R > 0`, `R' = (Y·V)/R` and

    R'' = (|V|^2 - R'^2)/R + (Y·Y'')/R.                                 (9)

Now `R'^2 = (Y·V)^2/R^2 <= |V|^2` (Cauchy-Schwarz), so the first term of (9) is `>= 0`, and
`Y·Y'' >= -|Y||Y''| = -R|Y''|`. Hence `R'' >= -|Y''| >= -K`. This is J3. (Only the scalar
radius has this one-sided bound; the vector `Y''` does not.)

## 4. The first-exit control tube (J4)

Let `t` be a time at which

    (P)    |rho(t) - 1| <= 15 lambda     and     R(t) >= D + 2.04 c.

By (H1), `15 lambda <= 15/1000`, so `rho(t) >= 1 - 15/1000 = 985/1000 > 0`.

**Radius.** From `rho = 2/r - |u|^2 <= 2/r`,

    r(t) <= 2/rho(t) <= 2/(985/1000) = 400/197 < 2.04.                   (10)

The last inequality is `2 < 2.04 * .985` (checked, `r_below_2_04`); `400/197 = 2.03046...`.

**Speed.** From `rho = 2/r - |u|^2`, `2r - rho r^2 = r^2 |u|^2`, so
`rho r^2 |u|^2 = rho(2r - rho r^2) = 1 - (1 - rho r)^2 <= 1`. Hence
`r^2 |u|^2 <= 1/rho <= 1/(985/1000) < 1.008^2` (checked, `speed_below_1_008`), and

    r(t) |u(t)| < 1.008.                                                 (11)

(The identity `rho(2r - rho r^2) = 1 - (1 - rho r)^2` is checked exactly,
`the_energy_identity`.)

**Segment distance.** By (10) and (6), every `z` on the pair segment has `|Y(t) - z| > D`.

**First exit.** Define the closed condition `P(s)` by (P) and
`S = { t in [0,7] : P(s) holds for every s in [0,t] }`.

*Nonempty.* `rho(0) = 1`, so `|rho(0) - 1| = 0 < 15 lambda`. By (1),
`R(0) - 2.04 c >= R(0) + 7 min(0,w0) - 2.04 c > D + 49K/2 > D`, so `R(0) > D + 2.04 c`.
Thus `P(0)` holds, `0 in S`.

*The sup is in S.* `rho` and `R` are continuous on `[0,7]` (`r > 0`, `q, u, Y` continuous by
(H3)); so each condition in `P` is closed in `[0,7]`, and `S` is closed and equal to
`[0,T0]` with `T0 = sup S in S`.

*Bounds on `[0,T0]`.* For `t in [0,T0]`, `P(t)` holds, so `r(t) < 2.04`,
`r(t)|u(t)| < 1.008`, the segment is at distance `> D`, and (8), (9) hold at `t`. By (4),

    |rho'(t)| = 2|u(t)·T(t)| <= 2 lambda r(t)|u(t)| < 2.016 lambda.

With `rho(0) = 1` and the fundamental theorem of calculus, for `t in [0,T0]`,

    |rho(t) - 1| <= int_0^t |rho'| <= 2.016 lambda t <= 14.112 lambda < 15 lambda.  (12)

The product `2 * 1.008 * 7 = 14.112 < 15` is checked. Integrating `R'' >= -K` twice from `0`
(with `R'(0) = w0`),

    R'(t) >= w0 - K t,     R(t) >= R(0) + w0 t - K t^2/2.               (13)

For `t in [0,T0]`, `t <= 7`: if `w0 >= 0` then `w0 t >= 0 = 7 min(0,w0)`; if `w0 < 0` then
`w0 t >= 7 w0`. Also `-K t^2/2 >= -49K/2`. Hence

    R(t) >= R(0) + 7 min(0,w0) - 49K/2 > D + 2.04 c                      (14)

by (1) and `49K/2 = 49(1+gamma)/(2D^2)`. Both sign cases are checked
(`radial_trial_bound_closes`).

*Closing.* Suppose `T0 < 7`. By (12) at `T0`, `|rho(T0) - 1| <= 14.112 lambda < 15 lambda`,
and by (14) at `T0`, `R(T0) > D + 2.04 c`; both strict. By continuity there is `eps > 0`
with `T0 + eps <= 7` and `P` on `[T0, T0+eps]`, so `T0 + eps in S`, contradicting
`T0 = sup S`. Hence `T0 = 7` and `S = [0,7]`. This proves items 1-4 of the lemma (item 1 is
(12) together with `rho >= 985/1000 > 0`; item 2 is (10), (11); item 3 is (14) and (6);
item 4 is (8)). No gap `d` was assumed.

## 5. The osculating-element rates (J5)

All the functions below are `C^1` on `[0,7]`: `q, u` are `C^1` (indeed `q` is `C^2`), `r > 0`
is `C^1`, and `T` is continuous by (2). Write `x` for the cross product.

### 5.1 Angular momentum: `s' = q x T`

`s = q x u`, so by the product rule `s' = q' x u + q x u' = u x u + q x (-q/r^3 + T)`. The
terms `u x u` and `q x (-q/r^3) = -(q x q)/r^3` vanish (a vector crossed with itself is
zero), leaving

    s' = q x T.                                                          (15)

### 5.2 The Laplace-Runge-Lenz vector: `b' = T x s + u x (q x T)`

`b = u x s - q/r`, so by the product rule

    b' = u' x s + u x s' - (q/r)'.

Use `u' = -q/r^3 + T` and `s' = q x T` from (15). First,

    u' x s = (-q/r^3 + T) x s = -(q x s)/r^3 + T x s,
    q x s = q x (q x u) = (q·u) q - |q|^2 u = (q·u) q - r^2 u,           (16)

by the triple-product identity `a x (b x c) = (a·c) b - (a·b) c` with `a = b = q`, `c = u`
(the program's `q_cross_q_cross_u`). Hence `u' x s = u/r - (q·u) q/r^3 + T x s`. Next,

    u x s' = u x (q x T) = (u·T) q - (u·q) T,                            (17)

again by the triple-product identity (`triple_product_u_q_T`). Finally, since `r' = q·u/r`,

    (q/r)' = u/r - q (q·u)/r^3,        so   -(q/r)' = -u/r + q (q·u)/r^3.

Adding the three pieces, the `u/r` terms and the `q (q·u)/r^3` terms cancel:

    b' = [u/r - (q·u) q/r^3 + T x s] + [(u·T) q - (u·q) T] + [-u/r + q (q·u)/r^3]
       = T x s + (u·T) q - (u·q) T
       = T x s + u x (q x T),                                            (18)

the last step being (17) again. This is the second rate.

## 6. Drift of the elements, and the eccentricity identity (J6)

On `[0,7]` we have `r < 2.04 = 204/100` and `r|u| < 1.008 = 1008/1000`, by section 4.

### 6.1 The angular momentum

By `|q x T| <= |q| |T| = r|T|` (Cauchy-Schwarz / the Lagrange identity of section 3.1) and
(8),

    |s'| = |q x T| <= r |T| <= lambda r^2.                               (19)

Since `r <= 400/197`, `7 r^2 <= 7 (400/197)^2 = 1120000/38809 < 29`. By the fundamental
theorem of calculus and (19), for `t in [0,7]`,

    |s(t) - s(0)| <= int_0^t |s'| ds <= lambda r^2 t <= 7 lambda (400/197)^2
                  = (1120000/38809) lambda < 29 lambda.                  (20)

### 6.2 The eccentricity vector

By (18), `|s| <= r|u|` (from `|q x u| <= |q| |u|`), `|T| <= lambda r`, and
`|u| |q| = r|u|`,

    |b'| <= |T||s| + |u| |q| |T| <= lambda r (r|u|) + |u| r (lambda r)
         = 2 lambda r^2 |u| = 2 lambda r (r|u|).                         (21)

With `r < 204/100` and `r|u| < 1008/1000`, for `t in [0,7]`,

    |b(t) - b(0)| <= int_0^t |b'| ds <= 2 lambda r (r|u|) t
                  <= 7 * 2 * (400/197) * (1008/1000) lambda
                  = (5644800/197000) lambda < 29 lambda.                 (22)

The number `7 * 2 * (400/197) * (1008/1000) = 28.6538... < 29` is checked exactly.

### 6.3 The eccentricity

`e = |b|`. By the reverse triangle inequality `| |b(t)| - |b(0)| | <= |b(t) - b(0)|` and
(22),

    |e(t) - e(0)| <= |b(t) - b(0)| < 29 lambda.                          (23)

### 6.4 The identity `e^2 = 1 - rho |s|^2`

Expand the square:

    |b|^2 = |u x s - q/r|^2 = |u x s|^2 - 2 (u x s)·q / r + |q/r|^2
          = |u x s|^2 - 2 (u x s)·q / r + 1.                            (24)

First, `u·s = u·(q x u) = 0`, so `|u x s|^2 = |u|^2 |s|^2 - (u·s)^2 = |u|^2 |s|^2`. Second,
`(u x s)·q = (u x (q x u))·q = |q|^2 |u|^2 - (q·u)^2 = |s|^2`, using the triple-product
identity `u x (q x u) = (u·u) q - (u·q) u` and the Lagrange identity
`|s|^2 = |q|^2 |u|^2 - (q·u)^2` (the program's `u_cross_s_dot_q_is_s_squared` and
`lagrange_identity_squared`). Substituting both into (24),

    |b|^2 = |u|^2 |s|^2 - 2 |s|^2 / r + 1 = 1 + (|u|^2 - 2/r) |s|^2
          = 1 - (2/r - |u|^2) |s|^2 = 1 - rho |s|^2.                     (25)

This is item 7. Since `|b|^2 >= 0`, (25) also shows `rho |s|^2 <= 1` where the elements are
defined; it is an identity, not an estimate.

Items 5, 6, 7 of the lemma are (15), (18), (20), (22), (23), (25).

## 7. The reversed interval `[-7,0]` (J7)

Let `q~(s) = q(-s)`, `Y~(s) = Y(-s)` for `s in [0,7]`. Then `q~'(s) = -u(-s)`,
`q~''(s) = q''(-s)`, and likewise for `Y~`. Newton's equations involve positions and second
derivatives only, so `(q~, Y~)` is a classical solution on `[0,7]` with data

    (q0, -u0, Y0, -V0),        w~0 = -w0,        rho~(0) = 2/|q0| - |-u0|^2 = rho(0) = 1.

The constants `D, lambda, gamma, c` are unchanged. Assume (1) with `min(0,w0)` replaced by
`min(0,-w0)`, i.e. `R(0) + 7 min(0,w~0) - 2.04 c > D + 49(1+gamma)/(2D^2)`. Then the lemma
applied to `(q~, Y~)` on `[0,7]` gives items 1-7 for the reversed solution.

Translate to the original. The quantities `r, |u|, R, rho, T, B, |Y''|` at `s` equal those of
the original at `t = -s` (positions and velocities at `-t`, and `T, B, |Y''|` depend on
positions and second derivatives only). For the elements, using `s~(s) = q~(s) x u~(s)`,
`u~(s) = -u(-s)` and `s(t) = q(t) x u(t)`:

    s~(s) = q(-s) x (-u(-s)) = -s(-s),       b~(s) = u~(s) x s~(s) - q~(s)/r~(s)
           = (-u(-s)) x (-s(-s)) - q(-s)/r(-s) = b(-s).

So `|s~(s) - s~(0)| = | -s(-s) + s(0)| = |s(t) - s(0)|` with `t = -s`, and
`|b~(s) - b~(0)| = |b(t) - b(0)|`, and `e~(s) = e(t)`. Hence items 1-7 hold for the original
at every `t in [-7,0]`. If (1) holds with `7 min(0,w0)` replaced by `-7|w0|`, it holds in
both forms (since `min(0,w0) >= -|w0|` and `min(0,-w0) >= -|w0|`), so the bounds hold on
`[-7,7]` under the single stronger hypothesis.

## 8. Relation to the apoapsis counterexample

[r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md) exhibits, for
every constant `C_e`, a start with `a = 1`, `e(0) = 1/2` exactly, and a safe prefix `[0,4]`
on which `e` stays within `10^{-3}` of `1/2`. It **refutes** the unconditional bound
`e <= C_e p^2` at every time of a short safe prefix (the form once consumed by h14/h311).

This lemma is consistent with it and does not contradict it. The bound proved here is a
**drift** bound, `|e(t) - e(0)| <= 29 lambda`, not an absolute bound on `e`. In the
counterexample `e(0) = 1/2` is large, and the drift is tiny: over `[0,4]` the tide is
`|T| <= 32 gamma/R^3` and `lambda = 2 gamma/D^3` is small, so `29 lambda` is far below the
observed `10^{-3}` window for large `R`. Nothing here bounds `e` by a power of `p`; the
window clause of [r3-k7-clock-eccentricity-window](r3-k7-clock-eccentricity-window.md)
remains the correct statement of the absolute eccentricity bound.

## 9. Downstream use: the periapsis radius (why it is needed)

At a periapsis of the inner pair, `y = q·u = 0` and `r = (1 - e)/rho` (the standard
osculating relation; with `s = q x u`, `|s|^2 = r^2|u|^2 - y^2 = r^2|u|^2` there, and
`e^2 = 1 - rho|s|^2` gives `rho r^2 |u|^2 = 1 - e^2`, i.e. `r = (1-e)/rho` at `y = 0`).
By items 1 and 6, on `[0,7]`,

    r_peri = (1 - e)/rho <= (1 - e(0) + 29 lambda) / (1 - 15 lambda).     (26)

For `lambda <= 1/1000`, `1/(1 - 15 lambda) <= 1 + 16 lambda`, so
`r_peri <= (1 - e(0)) (1 + 16 lambda) + 29 lambda (1 + 16 lambda)
<= 1 - e(0) + 16 lambda (1 - e(0)) + 30 lambda`. When `1 - e(0)` is of order `lambda`
(the hit-test regime), this is `1 - e(0) + O(lambda)`, which is the radius estimate the
downstream `h12` assembly needs (it asks for a bound well below `157 lambda`). In particular
`r_peri < 157 lambda` whenever `1 - e(0) + 46 lambda (1 - e(0)) + 30 lambda < 157 lambda`.
The osculating-element drift therefore supplies the periapsis control **without** Duhamel,
the integrated-twice argument, or the Sundman clock.

## 10. What is shown, what is joined

The proof is self-contained: (1) is a hypothesis, and every other step is derived above.
The only non-derived ingredients are foundational real-analysis facts, all applied to
functions explicitly shown to be `C^1` or `C^2`:

* the fundamental theorem of calculus and the triangle inequality for a vector integral
  (sections 3.3, 4, 6);
* the product rule and the chain rule, used to write `rho'`, `R''`, `s'`, `b'` and `(q/r)'`
  (sections 2, 3.4, 5);
* continuity of `rho`, `R`, `T`, `s`, `b` on `[0,7]`, and the first-exit closed-set argument
  (section 4);
* Cauchy-Schwarz in `R^3` and the Lagrange identity `|W|^2|v|^2 - (W·v)^2 = |W x v|^2`
  (machine-checked as a polynomial identity);
* the vector triple-product identity `a x (b x c) = (a·c) b - (a·b) c` (machine-checked in
  its three instances `q x (q x u)`, `u x (q x u)`, `u x (q x T)`).

chemlean has no derivative or integral of a function, so it cannot carry these steps; they
are the prose proof above, not a gap. **No `sorry` is used.** No note, paper, or sibling
leaf is a premise. The single thing not supplied here is the independent second-agent check
that strict closure requires.

## 11. Checks

`uv run chemlean three_bodies/leaves/h4-k7-clock-osculating-element-tube.chem.py`:
`ok (21 theorems; resting 8 on assumptions)`.
`uv run chemlean --sorries ...`: the same line; it lists no `sorry` (the 8
"assumptions" are the `given` hypotheses of the scalar implications, for example `r > 0` and
`R(0) - 2.04 c > D`, discharged in the prose proof). `uv run ruff check` and
`uv run ruff format --check` pass on the program.

The program checks: the numbers `15/1000 = .015`, `985/1000`, `2 < 2.04 * .985`,
`1 < 1.008^2 * .985`, `7 * 2.016 = 14.112 < 15`, `7 * (400/197)^2 = 1120000/38809 < 29`,
`7 * 2 * (400/197) * (1008/1000) < 29`; the identity `rho(2r - rho r^2) = 1 - (1-rho r)^2`;
the symbolic drift bounds for `s` and `b` (both signs); the reverse-triangle step for `e`;
the three polynomial vector identities `q x (q x u) = (q·u) q - r^2 u`,
`u x (q x u) = |u|^2 q - (q·u) u`, `u x (q x T) = (u·T) q - (u·q) T`; the Lagrange identity
`|q x u|^2 = |q|^2|u|^2 - (q·u)^2`; the dot-product identity `(u x (q x u))·q = |s|^2`; and
the eccentricity identity `|u x s - q/r|^2 = 1 - (2/r - |u|^2)|s|^2` assembled from those
pieces. It does not and cannot check the calculus or the first-exit topology; those are the
prose proof above.

Assets: [program](h4-k7-clock-osculating-element-tube.chem.py). Note 89 sections 1-4
(**read**, all five sections): its condition (1) is the hypothesis (H1); sections 2-4 state
the same drift bounds `|s - s0| <= 29 lambda`, `|e - e0| <= 29 lambda` and the identity
`e^2 = 1 - rho|s|^2`; nothing is imported from it. The program re-derives them.
