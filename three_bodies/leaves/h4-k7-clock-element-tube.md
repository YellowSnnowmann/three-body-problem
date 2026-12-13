# h4-k7-clock-element-tube: the first-exit tube and the osculating-element drift

Serves core **k7-clock** (the S3 / first-exit component), as the **shared interface** for the
two-clock osculating-element closure of Strategy 2. It supplies, with no read join, the
safe-prefix estimates of [note 89](../notes/89-b-binary-clock.md) section 2 and the drift of the
two osculating elements `s = q x u` (specific angular momentum) and `b = u x s - q/r`
(Laplace-Runge-Lenz vector), whose magnitudes are the spin `|s|` and the inner eccentricity
`e = |b|`. The two clocks of Strategy 2 (the lifted angle for `|s0| <= 1/2`, the true anomaly for
`|s0| >= 1/2`) both read this one interface; no Duhamel and no time integral is used.

**Status: proved.** Every analytic step is shown below. The scalar arithmetic and the polynomial
vector identities behind the element rates are checked by
[h4-k7-clock-element-tube.chem.py](h4-k7-clock-element-tube.chem.py) (`--sorries` lists nothing).
There is **no join made only by reading**: no note, paper or sibling leaf is a premise. The only
non-derived ingredients are foundational real-analysis facts (the fundamental theorem of calculus,
the product and chain rules, the triangle inequality for a vector integral, continuity,
Cauchy-Schwarz), all applied to functions shown to be `C^1` or `C^2`; they are named in section 9,
not hidden. The Lagrange identity and the vector triple-product identity are machine-checked.

Strict closure in the sense of [H-README](H-README.md) additionally requires a **second agent**,
independent of the author, to read this argument for missing cases. The re-derivation recorded in
section 10 was done by the authoring pass itself; the reconciliation judges classify such a re-read
as a **self-read**, not an independent second agent. That re-derivation found the argument sound and
supplied one repair, to the reversed-interval addendum, whose existence hypothesis `(H3')` is now
stated in section 7, and after that repair there is no `sorry`, no join made only by reading, no open
reduction and no missing case. But because no genuinely independent agent has checked it,
`strict_closed` is **false**: the argument is complete and sound as mathematics, yet strict closure
is unestablished.

There is a second reason, and the reconciliation disagrees with itself about it.
[CORE-H-k7-clock](CORE-H-k7-clock.md) section 8.1 treats the named ambient one-variable analysis
base (section 9), shared by every leaf of the chain, as an unresolved condition under the strict
rule; under that reading the leaf is proved-conditional on that base alone. Section 4 of the same
file rates this leaf `strict_closed = true`, while [H-CLOSURE](H-CLOSURE.md) section 4 records its
"second agent" pass as a self-read. This file follows the stricter later reading: proved up to the
named analysis base, **not** strictly closed.

## 1. Setting and statement

Masses `m1, m2, m3 > 0`. Put `M = m1 + m2`, `mu_i = m_i/M` (so `mu1 + mu2 = 1`),
`gamma = m3/M > 0`, `c = max(mu1, mu2) > 0`. Units: length `a` is the initial osculating inner
semimajor axis, time is `sqrt(a^3/(G M))`, so `G M = 1` and the pair's inverse axis at time 0 is
`1`. Write `q = x1 - x2`, `u = q'`, `r = |q|`, `Y = x3 - (mu1 x1 + mu2 x2)`, `V = Y'`, `R = |Y|`,
`w0 = Y(0)·V(0)/R(0)`, and

    rho = 2/r - |u|^2,        lambda = 2 gamma / D^3,
    s = q x u,                b = u x s - q/r,        e = |b|.

**Hypotheses.**

(H1) `D > 0` satisfies condition (1) of note 89:

    R(0) + 7 min(0, w0) - 2.04 c > D + 49 (1 + gamma) / (2 D^2),        (1)

and `lambda = 2 gamma / D^3 <= 1/1000`.

(H2) `rho(0) = 1`.

(H3) A **classical solution** of the three-body problem exists on `[0,7]`: `q` and `Y` are `C^2`
on `[0,7]`, all mutual distances are positive there, and Newton's equations hold at every `t` in
`[0,7]` (one-sided at the endpoints).

`gamma > 0` is part of the setting, as in note 89 (the third body is present). If `gamma = 0` the
inner pair is exactly Kepler, `T = 0` and `rho` is constant, so `rho == 1` and every conclusion
below holds trivially (section 8.5); the lemma therefore covers every state with `m3 >= 0`. Also
`lambda > 0` and `D > 0` when `gamma > 0`.

**Lemma (element tube).** Under (H1)-(H3), for every `t` in `[0,7]`:

1. the **safe-prefix estimates**

       |rho(t) - 1| <= 14.112 lambda <= 14.112/1000,   r(t) < 2.04,   r(t)|u(t)| < 1.008,
       |T(t)| <= lambda r(t),                          |B(t)| <= lambda r(t)^2,
       B = q·T;

2. the **element rates** `s' = q x T` and `b' = T x s + u x (q x T)`;

3. the **element drift**

       |s(t) - s(0)| <= 7 lambda (400/197)^2 = (1120000/38809) lambda < 29 lambda,
       |b(t) - b(0)| <= 7 · 2 lambda (400/197)(1008/1000) = (5644800/197000) lambda < 29 lambda,
       |e(t) - e(0)| <= |b(t) - b(0)| < 29 lambda.

The same three statements hold on `[-7,0]` under (H1) with `min(0,w0)` replaced by `min(0,-w0)`
together with the past-existence hypothesis (H3') of section 7. The intermediate results `|rho-1| < 15 lambda`, `R(t) - 2.04 c > D`, the segment
distance `|Y(t) - z| > D` for every `z` on the pair segment, and `|Y''(t)| <= (1+gamma)/D^2` are
proved in passing (sections 3-4) and used only to close the first exit.

**A precision point on the constant 29.** The task writes the angular-momentum drift as
`7 lambda 2.04^2 < 29 lambda`. Taken literally that chain is **false**: `7 · 2.04^2 = 29.1312 > 29`.
The bound `r < 2.04` alone is not enough; the proof uses the sharper `r <= 400/197 = 2.030456...`
that the tube gives, for which `7 (400/197)^2 = 1120000/38809 = 28.8592... < 29`. The true
statement `|s - s0| < 29 lambda` is what is proved and what the downstream clocks need. No claim is
weakened; only the intermediate `2.04` is replaced by the exact `400/197`.

## 2. The equations, from Newton (J1)

With `G M = 1`, the masses in the equations are the fractions `mu_i`. Newton's law gives

    x1'' = mu2 (x2 - x1)/|x2 - x1|^3 + gamma (x3 - x1)/|x3 - x1|^3,
    x2'' = mu1 (x1 - x2)/|x1 - x2|^3 + gamma (x3 - x2)/|x3 - x2|^3,
    x3'' = -mu1 (x3 - x1)/|x3 - x1|^3 - mu2 (x3 - x2)/|x3 - x2|^3.

**Relative pair.** `x1 = mu2 q` and `x2 = -mu1 q`: indeed `x1 - x2 = q` and
`mu1 x1 + mu2 x2 = mu1 mu2 q - mu2 mu1 q = 0`. Hence `|x_i| <= c r`. Put `f(X) = X/|X|^3` and

    F(z) = f(x3 - z) = (Y - z)/|Y - z|^3,

where the second form uses `x3 - x_i = (x3 - xc) - (x_i - xc) = Y - x_i`. Subtracting the two
pair equations, the mutual terms give `-(mu1+mu2) q/r^3 = -q/r^3`, so

    q'' = -q/r^3 + T,        T = gamma (F(x1) - F(x2)).                 (2)

**Pair centre.** With `xc = mu1 x1 + mu2 x2`, the mutual terms cancel, and `Y = x3 - xc` gives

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

Write `W = rho_W n`, `|n| = 1`, and split `v = a n + b_det` with `a = n·v`, `b_det·n = 0`; then
`|v|^2 = a^2 + |b_det|^2` and `DG(W) v = -2 a n/rho_W^3 + b_det/rho_W^3`, so

    |DG(W) v|^2 = 4 a^2/rho_W^6 + |b_det|^2/rho_W^6 <= 4 |v|^2/rho_W^6,
    |DG(W) v| <= 2 |v| / |W|^3.                                         (5)

The constant is sharp (`v = W` gives `DG(W) W = -2 W/|W|^3`). In coordinates (5) is the
polynomial inequality `|3 (W·v) W - |W|^2 v|^2 <= 4 |W|^4 |v|^2`, whose gap is
`|W|^2 |v|^2 - (W·v)^2 = |W x v|^2 >= 0`. Both are checked (the program's `dg_*` theorems); the
derivation of `DG` itself is the hand computation above.

### 3.2 The pair segment

For `z` on the segment `[x2, x1]` we have `z = sigma q` with `sigma in [-mu1, mu2]`, hence
`|z| = |sigma| r <= c r`. Suppose `R >= D + 2.04 c` and `r < 2.04`. Then `|z| <= c r < 2.04 c`, so

    |Y - z| >= R - |z| > R - 2.04 c >= D.                               (6)

Thus the whole segment is at distance `> D`, and `F(z) = G(Y-z)` is `C^1` on it.

### 3.3 Tide and outer acceleration

Let `z(s) = x2 + s q`, `s in [0,1]`. By (6) and the chain rule, `s -> F(z(s))` is `C^1` with
derivative `-DG(Y - z(s)) q`. By the fundamental theorem of calculus, the triangle inequality for
a vector integral, and (5),

    |F(x1) - F(x2)| = |int_0^1 DF(z(s)) q ds| <= int_0^1 (2/D^3) |q| ds = 2 r / D^3.   (7)

Therefore, with `lambda = 2 gamma/D^3` and (2),

    |T| <= gamma |F(x1) - F(x2)| <= lambda r.                            (8)

Also `|F(x_i)| = 1/|Y - x_i|^2 <= 1/D^2` by (6), and `mu1 + mu2 = 1`, so (3) gives
`|Y''| <= (1 + gamma)/D^2 =: K`. Finally, `B = q·T` satisfies `|B| <= r|T| <= lambda r^2`.

### 3.4 The scalar radial acceleration

Where `R > 0`, `R' = (Y·V)/R` and

    R'' = (|V|^2 - R'^2)/R + (Y·Y'')/R.                                 (9)

Now `R'^2 = (Y·V)^2/R^2 <= |V|^2` (Cauchy-Schwarz), so the first term of (9) is `>= 0`, and
`Y·Y'' >= -|Y||Y''| = -R|Y''|`. Hence `R'' >= -|Y''| >= -K`. This is J3. (Only the scalar radius
has this one-sided bound; the vector `Y''` does not.)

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

(The identity `rho(2r - rho r^2) = 1 - (1 - rho r)^2` is checked exactly, `the_energy_identity`.)

**Segment distance.** By (10) and (6), every `z` on the pair segment has `|Y(t) - z| > D`.

**First exit.** Define the closed condition `P(s)` by (P) and
`S = { t in [0,7] : P(s) holds for every s in [0,t] }`.

*Nonempty.* `rho(0) = 1`, so `|rho(0) - 1| = 0 < 15 lambda`. By (1),
`R(0) - 2.04 c >= R(0) + 7 min(0,w0) - 2.04 c > D + 49K/2 > D`, so `R(0) > D + 2.04 c`. Thus
`P(0)` holds, `0 in S`.

*The sup is in S.* `rho` and `R` are continuous on `[0,7]` (`r > 0`, `q, u, Y` continuous by
(H3)); so each condition in `P` is closed in `[0,7]`, and `S` is closed and equal to `[0,T0]`
with `T0 = sup S in S`.

*Bounds on `[0,T0]`.* For `t in [0,T0]`, `P(t)` holds, so `r(t) < 2.04`, `r(t)|u(t)| < 1.008`,
the segment is at distance `> D`, and (8), (9) hold at `t`. By (4),

    |rho'(t)| = 2|u(t)·T(t)| <= 2 lambda r(t)|u(t)| < 2.016 lambda.

With `rho(0) = 1` and the fundamental theorem of calculus, for `t in [0,T0]`,

    |rho(t) - 1| <= int_0^t |rho'| <= 2.016 lambda t <= 14.112 lambda < 15 lambda.  (12)

The product `2 * 1.008 * 7 = 14.112 < 15` is checked (`drift_constant_is_14_112`). Integrating
`R'' >= -K` twice from `0` (with `R'(0) = w0`),

    R'(t) >= w0 - K t,     R(t) >= R(0) + w0 t - K t^2/2.               (13)

For `t in [0,T0]`, `t <= 7`: if `w0 >= 0` then `w0 t >= 0 = 7 min(0,w0)`; if `w0 < 0` then
`w0 t >= 7 w0`. Also `-K t^2/2 >= -49K/2`. Hence

    R(t) >= R(0) + 7 min(0,w0) - 49K/2 > D + 2.04 c                      (14)

by (1) and `49K/2 = 49(1+gamma)/(2D^2)`. Both sign cases are checked
(`radial_trial_bound_closes`).

*Closing.* Suppose `T0 < 7`. By (12) at `T0`, `|rho(T0) - 1| <= 14.112 lambda < 15 lambda`, and by
(14) at `T0`, `R(T0) > D + 2.04 c`; both strict. By continuity there is `eps > 0` with
`T0 + eps <= 7` and `P` on `[T0, T0+eps]`, so `T0 + eps in S`, contradicting `T0 = sup S`. Hence
`T0 = 7` and `S = [0,7]`. This proves item 1 of the lemma: (12) gives `|rho - 1| <= 14.112 lambda`
on `[0,7]`, (10) and (11) give `r < 2.04` and `r|u| < 1.008`, (8) gives `|T| <= lambda r`, and
`|B| <= lambda r^2`. No gap `d` was assumed.

## 5. The osculating-element rates (J5)

All the functions below are `C^1` on `[0,7]`: `q, u` are `C^1` (indeed `q` is `C^2`), `r > 0` is
`C^1`, and `T` is continuous by (2). Write `x` for the cross product.

### 5.1 Angular momentum: `s' = q x T`

`s = q x u`, so by the product rule `s' = q' x u + q x u' = u x u + q x (-q/r^3 + T)`. The terms
`u x u` and `q x (-q/r^3) = -(q x q)/r^3` vanish (a vector crossed with itself is zero), leaving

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

the last step being (17) again. This is item 2 of the lemma.

## 6. Drift of the elements (J6)

On `[0,7]` we have `r <= 400/197` and `r|u| < 1008/1000`, by section 4.

### 6.1 The angular momentum

By `|q x T| <= |q| |T| = r|T|` (Cauchy-Schwarz, the Lagrange identity of section 3.1) and (8),

    |s'| = |q x T| <= r |T| <= lambda r^2.                               (19)

Since `r <= 400/197`, `7 r^2 <= 7 (400/197)^2 = 1120000/38809 < 29`. By the fundamental theorem of
calculus and (19), for `t in [0,7]`,

    |s(t) - s(0)| <= int_0^t |s'| ds <= lambda r^2 t <= 7 lambda (400/197)^2
                  = (1120000/38809) lambda < 29 lambda.                  (20)

The number `1120000/38809 = 28.8592... < 29` is checked (`seven_r_squared_is_below_29`).

### 6.2 The eccentricity vector

By (18), `|s| <= r|u|` (from `|q x u| <= |q| |u|`), `|T| <= lambda r`, and `|u| |q| = r|u|`,

    |b'| <= |T||s| + |u| |q| |T| <= lambda r (r|u|) + |u| r (lambda r)
         = 2 lambda r^2 |u| = 2 lambda r (r|u|).                         (21)

With `r <= 400/197` and `r|u| < 1008/1000`, for `t in [0,7]`,

    |b(t) - b(0)| <= int_0^t |b'| ds <= 2 lambda r (r|u|) t
                  <= 7 · 2 · (400/197) · (1008/1000) lambda
                  = (5644800/197000) lambda < 29 lambda.                 (22)

The number `7 · 2 · (400/197) · (1008/1000) = 28.6538... < 29` is checked
(`seven_twice_r_u_times_r_is_below_29`). In particular the per-unit-time rate obeys
`|b'| <= 2 lambda r^2 |u| <= 2 (400/197)(1008/1000) lambda = 4.0934... lambda < 4.12 lambda`
(checked, `b_rate_below_4_12`).

### 6.3 The eccentricity

`e = |b|`. By the reverse triangle inequality `| |b(t)| - |b(0)| | <= |b(t) - b(0)|` and (22),

    |e(t) - e(0)| <= |b(t) - b(0)| < 29 lambda.                          (23)

Items 2 and 3 of the lemma are (15), (18), (20), (22), (23).

## 7. The reversed interval `[-7,0]` (J7)

Items 1-3 on `[0,7]` are the lemma. The addition below extends them to the past interval `[-7,0]`
of a solution that is defined there, so it needs one more hypothesis:

(H3') a classical solution exists on `[-7,0]`: `q` and `Y` are `C^2` there, every mutual distance
is positive, and Newton's equations hold at every `t` in `[-7,0]` (one-sided at the endpoints).

Define `q~(s) = q(-s)`, `Y~(s) = Y(-s)` for `s in [0,7]`, which (H3') makes well defined. Then
`q~'(s) = -u(-s)`, `q~''(s) = q''(-s)`,
and likewise for `Y~`. Newton's equations involve positions and second derivatives only, so
`(q~, Y~)` is a classical solution on `[0,7]` with data

    (q0, -u0, Y0, -V0),        w~0 = -w0,        rho~(0) = 2/|q0| - |-u0|^2 = rho(0) = 1.

The constants `D, lambda, gamma, c` are unchanged. Assume (1) with `min(0,w0)` replaced by
`min(0,-w0)`, i.e. `R(0) + 7 min(0,w~0) - 2.04 c > D + 49(1+gamma)/(2D^2)`. Then the lemma applied
to `(q~, Y~)` on `[0,7]` gives items 1-3 for the reversed solution.

Translate to the original. The quantities `r, |u|, R, rho, T, B, |Y''|` at `s` equal those of the
original at `t = -s` (positions and velocities at `-t`, and `T, B, |Y''|` depend on positions and
second derivatives only). For the elements, using `s~(s) = q~(s) x u~(s)`, `u~(s) = -u(-s)` and
`s(t) = q(t) x u(t)`:

    s~(s) = q(-s) x (-u(-s)) = -s(-s),       b~(s) = u~(s) x s~(s) - q~(s)/r~(s)
           = (-u(-s)) x (-s(-s)) - q(-s)/r(-s) = b(-s).

So `|s~(s) - s~(0)| = | -s(-s) + s(0)| = |s(t) - s(0)|` with `t = -s`, and
`|b~(s) - b~(0)| = |b(t) - b(0)|`, and `e~(s) = e(t)`. Hence items 1-3 hold for the original at
every `t in [-7,0]`. If (1) holds with `7 min(0,w0)` replaced by `-7|w0|`, it holds in both forms
(since `min(0,w0) >= -|w0|` and `min(0,-w0) >= -|w0|`), so the bounds hold on `[-7,7]` under the
single stronger hypothesis.

## 8. The apoapsis counterexample, and the degenerate case `gamma = 0`

### 8.1 The counterexample is consistent

[r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md) exhibits, for every
constant `C_e`, a start with `a = 1`, `e(0) = 1/2` exactly, and a safe prefix `[0,4]` on which `e`
stays within `10^{-3}` of `1/2`. It **refutes** the unconditional bound `e <= C_e p^2` at every
time of a short safe prefix (the form once consumed by h14/h311).

This lemma is consistent with it and does not contradict it. The bound proved here is a **drift**
bound, `|e(t) - e(0)| <= 29 lambda`, not an absolute bound on `e`. In the counterexample `e(0) =
1/2` is large, and the drift is tiny: over `[0,4]` the tide is `|T| <= 32 gamma/R^3` and
`lambda = 2 gamma/D^3` is small, so `29 lambda` is far below the observed `10^{-3}` window for
large `R`. Nothing here bounds `e` by a power of `p`; the window clause of
[r3-k7-clock-eccentricity-window](r3-k7-clock-eccentricity-window.md) remains the correct
statement of the absolute eccentricity bound, and is not needed for anything proved here.

### 8.2 The degenerate case `gamma = 0`

If `gamma = 0` the third body is absent from the pair equations: `T = 0` by (2), so `rho' = 0` by
(4) and `rho == 1` by (H2). Then `q'' = -q/r^3` is a pure Kepler pair with `rho = 1`, i.e. energy
`-1/2` and semimajor axis `1`; the orbit is an ellipse with `r <= 2a = 2 < 2.04` and
`r^2 |u|^2 = r(2 - r) <= 1` (the standard vis-viva identity at `rho = 1`), so `r|u| <= 1 < 1.008`.
Also `T = 0` gives `|T| = 0 <= lambda r` and `|B| = 0 <= lambda r^2`; `s' = q x T = 0` and
`b' = T x s + u x (q x T) = 0`, so `s, b, e` are constant and all three drift bounds are `0`. Thus
every conclusion of the lemma holds for `gamma = 0` as well, and the lemma covers every state with
`m3 >= 0`. (The first-exit argument of section 4 is not needed in this case; the strict inequality
`14.112 lambda < 15 lambda` would fail at `lambda = 0`, but the direct computation above replaces
it.)

## 9. What is shown, what is joined

The proof is self-contained up to the named analysis base: (1) is a hypothesis, and every other
step is derived above. The only non-derived ingredients are foundational real-analysis facts, all
applied to functions explicitly shown to be `C^1` or `C^2`:

* the fundamental theorem of calculus and the triangle inequality for a vector integral
  (sections 3.3, 4, 6);
* the product rule and the chain rule, used to write `rho'`, `R''`, `s'`, `b'` and `(q/r)'`
  (sections 2, 3.4, 5);
* continuity of `rho`, `R`, `T`, `s`, `b` on `[0,7]`, and the first-exit closed-set argument
  (section 4);
* Cauchy-Schwarz in `R^3` and the Lagrange identity `|W|^2|v|^2 - (W·v)^2 = |W x v|^2`
  (machine-checked as a polynomial identity);
* the vector triple-product identity `a x (b x c) = (a·c) b - (a·b) c` (machine-checked in its
  three instances `q x (q x u)`, `u x (q x u)`, `u x (q x T)`).

chemlean has no derivative or integral of a function, so it cannot carry these steps; they are the
prose proof above, not a gap. **No `sorry` is used.** No note, paper or sibling leaf is a premise.
The check recorded in section 10 is the authoring pass's own re-read, **not** the independent
second-agent check that strict closure requires. The named analysis base is the only input that is
neither a step of this argument nor machine-checkable; it is standard one-variable real analysis,
the same ambient input the sibling first-exit leaf and the whole k7 core rest on, and it is not a
join read from any source. A
near-duplicate leaf, [h4-k7-clock-osculating-element-tube](h4-k7-clock-osculating-element-tube.md),
carries the same first-exit tube and the same element drifts plus the extra identity
`e^2 = 1 - rho |s|^2`, and reports `strict_closed = false` only because it makes no second-agent
claim of its own; this file is the duplicate that carries the check of section 10, and neither
leaf is a premise of the other.

**Sources, and whether they were read.**

* [note 89, sections 1-4](../notes/89-b-binary-clock.md): **read** in full (all five sections). Its
  condition (1) is the hypothesis (H1); its section 2 states the same safe-prefix estimates and the
  same drift bounds `|s - s0| <= 29 lambda`, `|e - e0| <= 29 lambda`. Nothing is imported from it;
  the bounds are re-derived here.
* [h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md): **read** in full. It proves the
  same first-exit tube (its items 1-5) by the same closed-set argument; its section 9 records the
  same relation to the apoapsis counterexample. Its statement is not used as a premise; the tube is
  re-proved here.
* [r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md): **read** in full.
  Section 8.1 records its relation to this lemma.
* [r3-k7-clock-eccentricity-window](r3-k7-clock-eccentricity-window.md): **read** (first sections).
  Its window clause is named in section 8.1 and is not used as a premise.
* [H-ROUND3.md](H-ROUND3.md), [H-ROUND2.md](H-ROUND2.md) (the G6a section), [H-README.md](H-README.md),
  and `LEAF_B.md` sections H, H6 and H7: **read**.
* No outside paper was read, and nothing rests on one. No float run is used.

## 10. The authoring pass's re-derivation (a self-check, not an independent agent)

The pass that authored the proof above re-derived each step from Newton's law and re-ran the
programs. This is a **self-check by the authoring pass**, not the independent second-agent check
that strict closure requires (the reconciliation judges classify it as a self-read). It re-derived
each step from scratch rather than reusing the prose. What it checked:

1. **Newton from the law.** Re-derived `x1 = mu2 q`, `x2 = -mu1 q`, the pair equation (2), the
   centre equation (3), and `rho' = -2 u·T` (4). Sound.
2. **Field derivative and segment bound.** Re-derived `DG(W)`, its sharp norm `2/|W|^3`, the split
   `v = a n + b`, and the mean-value bound (7)-(8). Re-checked the step from `r < 2.04` and
   `R >= D + 2.04 c` to `|Y - z| > D`, which uses the strict `r < 2.04`. Sound.
3. **Radial one-sided bound.** Re-derived `R'' = (|V|^2 - R'^2)/R + Y·Y''/R >= -K` (section 3.4).
   Sound.
4. **First exit.** Re-checked that `S` is closed, that `S = [0,T0]` with `T0 = sup S in S`, that
   `0 in S`, that both conditions in `P` are strict at `T0`, and hence `T0 = 7`. Re-checked both
   signs of `w0` in the trial bound (19) and that (1) implies `R(0) > D + 2.04 c`. Sound.
5. **Element rates.** Re-derived `s' = q x T` and, after the `u/r` and `(q·u) q/r^3` cancellations,
   `b' = T x s + u x (q x T)` (section 5). Sound.
6. **Drift constants.** Re-derived `|s'| <= lambda r^2` and `|b'| <= 2 lambda r^2 |u|` and
   recomputed the integrals over at most seven time units: `7 (400/197)^2 = 1120000/38809 =
   28.8593 < 29` and `7 · 2 · (400/197)(1008/1000) = 28224/985 = 28.6538 < 29`. Confirmed that the
   literal `7 · 2.04^2 = 29.1312` exceeds `29`, so the sharp `400/197` is required. Sound.
7. **Eccentricity.** Re-checked the reverse-triangle step `|e(t) - e(0)| <= |b(t) - b(0)|`. Sound.
8. **The constant is load-bearing.** The downstream clock claim `e >= 0.837` (with `e0 >=
   sqrt(3)/2` for `|s0| <= 1/2`) needs the sharp drift: `sqrt(3)/2 - 29/1000 = 0.8370254 >= 0.837`,
   while `sqrt(3)/2 - 29.1312/1000 = 0.8368942 < 0.837`. So the precision point on 29 (section 1)
   is not cosmetic. (Context, not a premise of the lemma.)
9. **Reversed interval.** Found and repaired one precision defect: section 7 used `q(-s)` for
   `s > 0`, which requires the original solution on `[-7,0]`. Hypothesis `(H3')` now states it;
   with it the time-reversal transfer is correct. No other missing case was found.
10. **Programs.** Re-ran `uv run chemlean` and `--sorries`: the same line, listing no `sorry`;
    `ruff check` and `ruff format --check` pass.

After the section-7 repair the argument carries no `sorry`, no join made only by reading, no open
reduction and no missing case, so its mathematics is complete and sound up to the named ambient
one-variable analysis base of section 9. Since no independent agent has checked it — and under
CORE-H-k7-clock section 8.1 that base is itself an unresolved condition — the leaf is **not
strictly closed** under the H-README rule.

## 11. Checks

`uv run chemlean three_bodies/leaves/h4-k7-clock-element-tube.chem.py`:
`ok (27 theorems; resting 12 on assumptions)`.
`uv run chemlean --sorries three_bodies/leaves/h4-k7-clock-element-tube.chem.py`: the same line;
it lists no `sorry`. The "assumptions" are the `given` hypotheses of the scalar implications (for
example `rho > 0`, `R(0) - 2.04 c > D`), which are discharged in the prose proof. `uv run ruff
check` and `uv run ruff format --check` pass on the program.

The program checks: the numbers `15/1000 = .015`, `985/1000`, `2 < 2.04 * .985`,
`1 < 1.008^2 * .985`, `7 * 2.016 = 14.112 < 15`, `7 * (400/197)^2 = 1120000/38809 < 29`,
`7 * 2 * (400/197) * (1008/1000) = 28224/985 < 29`, `2 * (400/197) * (1008/1000) < 4.12`; the identity
`rho(2r - rho r^2) = 1 - (1 - rho r)^2`; the symbolic drift bounds for `rho`, `s` and `b` (both
signs); the reverse-triangle step for `e`; the two-case radial trial bound; the three polynomial
vector identities `q x (q x u) = (q·u) q - r^2 u`, `u x (q x u) = |u|^2 q - (q·u) u`,
`u x (q x T) = (u·T) q - (u·q) T`; the Lagrange identity `|q x u|^2 = |q|^2|u|^2 - (q·u)^2`; and
the polynomial identity and inequality giving `|DG(W) v| <= 2|v|/|W|^3`. It does not and cannot
check the calculus (derivatives, the FTC, continuity) or the first-exit topology; those are the
prose proof above.
