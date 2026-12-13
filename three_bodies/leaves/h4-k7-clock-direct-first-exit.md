# h4-k7-clock-direct-first-exit: note 89 section 2 without a gap hypothesis

Serves k7-clock (the core's S3 / first-exit component). It replaces the chain of
conditional leaves for the first-exit bootstrap by one self-contained argument.

**Status: proved.** Every analytic step is shown below. The scalar arithmetic and
the polynomial identity behind the field-derivative bound are checked by
[h4-k7-clock-direct-first-exit.chem.py](h4-k7-clock-direct-first-exit.chem.py)
(16 theorems, no `sorry`; `--sorries` lists nothing). There is **no join made only
by reading**: no note, paper or sibling leaf is used as a premise. Standard
one-variable calculus (the fundamental theorem of calculus and the triangle
inequality for the integral) and the Lagrange identity are used; the Lagrange
identity is machine-checked, and the FTC is a foundational theorem, not a source.

## 0. What is new, and what it fixes

The old bootstrap [r2-g6a-bootstrap](r2-g6a-bootstrap.md) proves the same bounds
from the hypothesis that **all gaps stay at least d > 0** on [0,7]. That `d` is
used only to know that the solution exists and is collision free on [0,7]. Here
the hypothesis is exactly that a **classical solution exists on [0,7]**. The
closed-set first-exit argument then needs no `d`: the solution is already defined
at every time, so the sup of the good times is attained, and the bounds are
strict at that time, which makes the good set open as well as closed. No
quantitative gap is assumed or derived for the argument.

The second fix is that the **segment hypothesis of the tide bound is derived**,
not imported. On the maximal good interval, `r < 2.04` and `R >= D + 2.04 c`
give distance `> D` from body 3 to every point of the pair segment; the tide
bound then applies on that same interval. No circularity: the distance estimate
uses only the two closed conditions, not the tide bound.

The third fix is that **the Newtonian equations are derived from Newton's law**
in the units of note 89, rather than read. The derivative of the inverse-square
field is computed, including its sharp operator norm, and `R'' >= -|Y''|` is
derived, not quoted.

Nothing here bounds the eccentricity. [The apoapsis counterexample](r3-k7-clock-apoapsis-counterexample.md)
refutes the unconditional bound `e <= C p^2` and is consistent with this lemma
(section 9). No claim below depends on `e`, and the window clause of
[r3-k7-clock-eccentricity-window](r3-k7-clock-eccentricity-window.md) is not
needed for anything proved here.

## 1. Setting and statement

Masses `m1, m2, m3 > 0`. Put `M = m1 + m2`, `mu_i = m_i/M` (so `mu1 + mu2 = 1`),
`gamma = m3/M > 0`, `c = max(mu1, mu2) > 0`. Units: length `a` is the initial
osculating inner semimajor axis, time is `sqrt(a^3/(G M))`, so `G M = 1` and the
pair's inverse axis at time 0 is `1`. Write `q = x1 - x2`, `u = q'`,
`r = |q|`, `Y = x3 - (mu1 x1 + mu2 x2)`, `V = Y'`, `R = |Y|`,
`w0 = Y(0)·V(0)/R(0)`, and

    rho = 2/r - |u|^2,        lambda = 2 gamma / D^3.

**Hypotheses.**

(H1) `D > 0` satisfies condition (1) of note 89:

    R(0) + 7 min(0, w0) - 2.04 c > D + 49 (1 + gamma) / (2 D^2),        (1)

and `lambda = 2 gamma / D^3 <= 1/1000`.

(H2) `rho(0) = 1`.

(H3) A **classical solution** of the three-body problem exists on `[0,7]`: `q` and
`Y` are `C^2` on `[0,7]`, all mutual distances are positive there, and Newton's
equations hold at every `t` in `[0,7]` (one-sided at the endpoints).

`gamma > 0` is part of the setting, as in note 89 (the third body is present).
If `gamma = 0` then `T = 0` and `rho` is constant, so `rho == 1` and the strict
inequality `|rho - 1| < 15 lambda = 0` is false. The lemma is therefore stated
for `m3 > 0`; this is not a weakening of the task, it is the condition under
which the strict form is true. Also `lambda > 0` because `gamma > 0`, and `D > 0`
because `lambda <= 1/1000` and `D^3 = 2 gamma / lambda`.

**Lemma.** Under (H1) to (H3), for every `t` in `[0,7]`:

1. `|rho(t) - 1| < 15 lambda <= 15/1000`;
2. `r(t) < 2.04` and `r(t)|u(t)| < 1.008`;
3. `R(t) - 2.04 c > D`, and every point of the pair segment `[x2(t), x1(t)]` is
   farther than `D` from body 3;
4. `|T(t)| <= lambda r(t)` and `|B(t)| <= lambda r(t)^2`, where
   `B = q·T`;
5. `|Y''(t)| <= (1 + gamma)/D^2`.

Moreover the drift is the exact product `14.112 lambda`:
`|rho(t) - 1| <= 14.112 lambda < 15 lambda` on `[0,7]`.

The same statements hold on `[-7,0]` under (H1) with `min(0,w0)` replaced by
`min(0,-w0)` (section 8).

## 2. The equations, from Newton (J1)

With `G M = 1`, the masses in the equations are the fractions `mu_i`. Newton's
law gives

    x1'' = mu2 (x2 - x1)/|x2 - x1|^3 + gamma (x3 - x1)/|x3 - x1|^3,
    x2'' = mu1 (x1 - x2)/|x1 - x2|^3 + gamma (x3 - x2)/|x3 - x2|^3,
    x3'' = -mu1 (x3 - x1)/|x3 - x1|^3 - mu2 (x3 - x2)/|x3 - x2|^3.

(Each `G m_j/M = mu_j`; the mutual Kepler parameter is `G M = 1`.)

**Relative pair.** `x1 = mu2 q` and `x2 = -mu1 q`: indeed `x1 - x2 = q` and
`mu1 x1 + mu2 x2 = mu1 mu2 q - mu2 mu1 q = 0`. Hence `|x_i| <= c r`.

Put `f(X) = X/|X|^3` and

    F(z) = f(x3 - z) = (Y - z)/|Y - z|^3,

where the second form uses `x3 - x_i = (x3 - xc) - (x_i - xc) = Y - x_i`.
Subtracting the two pair equations, the mutual terms give
`mu2 (-q/r^3) - mu1 (q/r^3) = -(mu1+mu2) q/r^3 = -q/r^3`, so

    q'' = -q/r^3 + T,        T = gamma (F(x1) - F(x2)).                 (2)

**Pair centre.** With `xc = mu1 x1 + mu2 x2`, the mutual terms cancel:
`mu1 x1'' + mu2 x2'' = gamma (mu1 F(x1) + mu2 F(x2))`. Since
`x3'' = -(mu1 F(x1) + mu2 F(x2))` and `Y = x3 - xc`,

    Y'' = -(1 + gamma) (mu1 F(x1) + mu2 F(x2)).                          (3)

**Energy clock.** `r^2 = q·q` gives `r' = q·u/r`. Then

    d/dt (2/r) = -2 q·u/r^3,
    d/dt |u|^2 = 2 u·q'' = -2 q·u/r^3 + 2 u·T,

so `rho = 2/r - |u|^2` is `C^1` on `[0,7]` (because `r > 0` and `q` is `C^2`)
and

    rho' = -2 u·T.                                                       (4)

Equations (2) to (4) are J1.

## 3. The field derivative and the two estimates (J2, J3)

### 3.1 Derivative and operator norm

For `W != 0` put `G(W) = W |W|^{-3}`. From `d|W| = (W/|W|)·dW` and
`d(|W|^{-3}) = -3 |W|^{-5} W·dW`,

    DG(W) = I |W|^{-3} - 3 W W^T |W|^{-5},
    DG(W) v = v/|W|^3 - 3 (W·v) W/|W|^5.                                (5)

Write `W = rho n` with `rho = |W|`, `|n| = 1`, and split
`v = a n + b` with `a = n·v` and `b·n = 0`; then `|v|^2 = a^2 + |b|^2`.
Substituting in (5),

    DG(W) v = a n/rho^3 + b/rho^3 - 3 a n/rho^3 = -2 a n/rho^3 + b/rho^3,

so

    |DG(W) v|^2 = 4 a^2/rho^6 + |b|^2/rho^6 <= 4 (a^2 + |b|^2)/rho^6
                = 4 |v|^2/rho^6.

Hence

    |DG(W) v| <= 2 |v| / |W|^3.                                          (6)

The constant is sharp: `v = W` gives `DG(W) W = -2 W/|W|^3`. In coordinates the
same fact is the polynomial identity

    |3 (W·v) W - |W|^2 v|^2 = 3 |W|^2 (W·v)^2 + |W|^4 |v|^2
                            <= 4 |W|^4 |v|^2,

whose gap is `|W|^2 |v|^2 - (W·v)^2 = |W x v|^2 >= 0`. The equality and the
inequality are checked in the program (`jacobian_*`). The derivative (5) itself
is the hand computation above.

### 3.2 The pair segment

For `z` on the segment `[x2, x1]` we have `z = sigma q` with
`sigma in [-mu1, mu2]`, hence `|z| = |sigma| r <= c r`.

Suppose `R >= D + 2.04 c` and `r < 2.04`. Then `|z| <= c r < 2.04 c`, so

    |Y - z| >= R - |z| > R - 2.04 c >= D.                                (7)

Thus the whole segment is at distance `> D`, and `F(z) = G(Y-z)` is `C^1` on it.

### 3.3 Tide and outer acceleration (Claim A)

Let `z(s) = x2 + s q`, `s in [0,1]`. By (7) and the chain rule, `s -> F(z(s))` is
`C^1` with derivative `DF(z(s)) q = -DG(Y - z(s)) q`. By the fundamental theorem
of calculus, the triangle inequality for the integral, and (6),

    |F(x1) - F(x2)| = |int_0^1 DF(z(s)) q ds|
                    <= int_0^1 |DG(Y - z(s)) q| ds
                    <= int_0^1 (2/D^3) |q| ds = 2 r/D^3.                 (8)

Therefore, with `lambda = 2 gamma/D^3` and (2),

    |T| <= gamma |F(x1) - F(x2)| <= lambda r.                            (9)

Also `|F(x_i)| = 1/|Y - x_i|^2 <= 1/D^2` by (7) (`x_i` is an endpoint of the
segment), and `mu1 + mu2 = 1`, so (3) gives

    |Y''| <= (1 + gamma) (mu1 |F(x1)| + mu2 |F(x2)|) <= (1 + gamma)/D^2.  (10)

This is Claim A of [r2-g6a-bootstrap](r2-g6a-bootstrap.md), re-derived here with
the segment hypothesis (7) proved rather than assumed. Set `K = (1+gamma)/D^2`.

### 3.4 The scalar radial acceleration (Claim B)

Where `R > 0`, `R' = (Y·V)/R` and

    R'' = (|V|^2 - R'^2)/R + (Y·Y'')/R.                                  (11)

Indeed differentiating `R'` gives
`R'' = (|V|^2 + Y·Y'')/R - (Y·V) R'/R^2` and `R' = (Y·V)/R`.
Now `R'^2 = (Y·V)^2/R^2 <= |V|^2` (Lagrange/Cauchy-Schwarz; the identity is
checked in the program as a sum of squares), so the first term of (11) is
`>= 0`. Also `Y·Y'' >= -|Y||Y''| = -R|Y''|`. Hence

    R'' >= -|Y''| >= -K.                                                 (12)

This is J3. (Using the vector `Y''` instead of the scalar `R''` would be wrong;
only the scalar radius has the one-sided bound.)

## 4. Scalar consequences of the two closed conditions

Let `t` be a time at which

    (P)    |rho(t) - 1| <= 15 lambda     and     R(t) >= D + 2.04 c.

By (H1), `15 lambda <= 15/1000`, so `rho(t) >= 1 - 15/1000 = 985/1000 > 0`.

**Radius.** From `rho = 2/r - |u|^2 <= 2/r`,

    r(t) <= 2/rho(t) <= 2/(985/1000) < 2.04.                             (13)

The last inequality is `2 < 2.04 * .985`, checked in the program
(`r_below_2_04`).

**Speed.** From `rho = 2/r - |u|^2`, `2r - rho r^2 = r^2 |u|^2`, so

    rho r^2 |u|^2 = rho (2r - rho r^2) = 1 - (1 - rho r)^2 <= 1.

Hence `r^2 |u|^2 <= 1/rho <= 1/(985/1000) < 1.008^2` (checked,
`speed_below_1_008`), and therefore

    r(t) |u(t)| < 1.008.                                                 (14)

(The identity `rho(2r - rho r^2) = 1 - (1-rho r)^2` is checked exactly in
`the_energy_identity`.)

**Segment distance.** By (13) and (P), (7) gives for every `z` on the pair
segment

    |Y(t) - z| > D.                                                      (15)

**Binding.** `B = q·T`, so `|B| <= r|T| <= lambda r^2` by (9).             (16)

## 5. The first exit (J4)

Define the closed condition `P(s)` by

    |rho(s) - 1| <= 15 lambda     and     R(s) >= D + 2.04 c,

and let

    S = { t in [0,7] : P(s) holds for every s in [0,t] }.

**Nonempty.** `rho(0) = 1`, so `|rho(0)-1| = 0 < 15 lambda` (`lambda > 0`). By
(1), `R(0) - 2.04 c >= R(0) + 7 min(0,w0) - 2.04 c > D + 49K/2 > D`, hence
`R(0) > D + 2.04 c`. Thus `P(0)` holds and `0 in S`.

**The sup is in S.** `rho` and `R` are continuous on `[0,7]`: `r > 0` and `q, u`
are continuous by (H3), so `rho = 2/r - |u|^2` is continuous; `R = |Y|` is
continuous because `Y` is. Hence each of the two conditions in `P` is closed in
`[0,7]`. If `t_n in S` and `t_n -> t`, then for every `s <= t` we have
`P(s)` (take `n` with `t_n >= s` when `s < t`, and use continuity at `s = t`),
so `t in S`. Thus `S` is closed. Since `0 in S` and `S` is closed under taking
initial intervals, `S = [0,T0]` with `T0 = sup S in S` and `T0 in [0,7]`.

**Bounds on `[0,T0]`.** Let `t in [0,T0]`. Then `P(t)` holds. By section 4,
`r(t) < 2.04`, `r(t)|u(t)| < 1.008`, and the segment is at distance `> D`. So
(9), (10), (12), (16) hold at `t`:

    |T(t)| <= lambda r(t),   |B(t)| <= lambda r(t)^2,   |Y''(t)| <= K,
    R''(t) >= -K.

**Strict drift.** By (4) and (9),

    |rho'(t)| = 2 |u(t)·T(t)| <= 2 |u(t)| |T(t)| <= 2 lambda r(t)|u(t)|
             < 2.016 lambda.

With `rho(0) = 1` and the fundamental theorem of calculus,

    |rho(t) - 1| <= int_0^t |rho'| <= 2.016 lambda t <= 14.112 lambda < 15 lambda  (17)

for every `t in [0,T0]`; the product `2 * 1.008 * 7 = 14.112 < 15` is checked
(`drift_constant_is_14_112`, `drift_below_fifteen_lambda`).

**Strict distance.** Integrating `R'' >= -K` twice from `0` (with `R'(0) = w0`),

    R'(t) >= w0 - K t,     R(t) >= R(0) + w0 t - K t^2/2.                (18)

For `t in [0,T0]` and `t <= 7`: if `w0 >= 0` then `w0 t >= 0 = 7 min(0,w0)`;
if `w0 < 0` then `w0 t >= 7 w0 = 7 min(0,w0)`. Also `-K t^2/2 >= -49K/2`.
Hence

    R(t) >= R(0) + 7 min(0,w0) - 49K/2 > D + 2.04 c,                     (19)

by (1) and `49K/2 = 49(1+gamma)/(2D^2)`. The two cases on the sign of `w0` are
checked in `radial_trial_bound_closes`.

**Closing.** Suppose `T0 < 7`. By (17) at `t = T0`,
`|rho(T0) - 1| <= 14.112 lambda < 15 lambda`, and by (19) at `t = T0`,
`R(T0) > D + 2.04 c`. These are strict. By continuity of `rho` and `R` at `T0`
there is `eps > 0` with `T0 + eps <= 7` and both conditions holding on
`[T0, T0+eps]`. Together with `[0,T0]` they give `P` on `[0,T0+eps]`, so
`T0 + eps in S`, contradicting `T0 = sup S`. Therefore `T0 = 7`.

Consequently `S = [0,7]`: `P` holds on all of `[0,7]`, and every bound derived
on `[0,T0]` holds on `[0,7]`. This proves items 1 to 5, with (17) giving the
exact `14.112 lambda` drift and (15) giving the segment statement. No gap `d`
was assumed; (H3) is used only for the existence and continuity of `rho` and
`R`, and for the differential identities (2) to (4), (11), (12). QED

## 6. Why the closed conditions can be extended (the strictness, restated)

The two closed conditions in `P` are exactly the ones whose consequences give
strict inequalities: (17) is `< 15 lambda`, and (19) is `> D + 2.04 c`. This is
why `S` is not only closed but open at its right end whenever that end is
before 7. If either bound were only non-strict, the argument would stop at the
first exit. It is the strictness that lets the solution be continued in the
bootstrap without knowing a positive gap; `T0 = 7` follows, not a `d`.

## 7. The conclusion in terms of the task's list

On `[0,7]`:

* `|rho - 1| <= 14.112 lambda < 15 lambda` (17);
* `r < 2.04` (13) and `r|u| < 1.008` (14);
* `R - 2.04 c > D` (19), and every pair-segment point is at distance `> D` (15);
* `|T| <= lambda r` (9) and `|B| <= lambda r^2` (16);
* `|Y''| <= (1+gamma)/D^2` (10);
* `R'' >= -|Y''| >= -(1+gamma)/D^2` (12).

## 8. The reversed interval `[-7,0]` (J5)

Let `q~(s) = q(-s)`, `Y~(s) = Y(-s)` for `s in [0,7]`. Then
`q~'(s) = -u(-s)`, `q~''(s) = q''(-s)`, and likewise for `Y~`. Newton's
equations involve positions and second derivatives only, so `(q~, Y~)` is a
classical solution on `[0,7]`. Its data at `s = 0` are

    (q0, -u0, Y0, -V0),        w~0 = Y0·(-V0)/R0 = -w0,

and `rho~(0) = 2/|q0| - |-u0|^2 = rho(0) = 1`. The constants `D`, `lambda`,
`gamma`, `c` are unchanged.

Assume (1) with `min(0,w0)` replaced by `min(0,-w0)`. Then the lemma applied to
`(q~, Y~)` on `[0,7]` gives all the bounds for `s in [0,7]`. Put `t = -s`, so
`t in [-7,0]`. The quantities `r, |u|, R, rho, T, B, |Y''|` of the reversed
solution at `s` equal those of the original at `t`: positions and velocities
are evaluated at `-t`, and `T, B, |Y''|` depend on positions and second
derivatives only. Hence the same bounds hold on `[-7,0]`.

If (1) holds with `7 min(0,w0)` replaced by `-7|w0|`, then it holds in both
forms, because `min(0,w0) >= -|w0|` and `min(0,-w0) >= -|w0|`. So the bounds
hold on `[-7,7]` under the single stronger hypothesis.

## 9. The apoapsis counterexample is not contradicted

[r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md)
exhibits a sequence of starts with `a = 1`, `e = 1/2` and a safe prefix `[0,4]`,
with `e` staying near `1/2`. It refutes any claim `e <= C p^2` uniform over
short safe prefixes. It does not touch this lemma, which makes no eccentricity
claim. On the controlled prefix `[0,4]` its pair stays close to the Kepler
ellipse with `a = 1`, for which `rho = 1`, `r <= 3/2` and
`r^2|u|^2 = r(2-r) <= 1`; the outer body is far. So the size conclusions of
this lemma are consistent with it. The counterexample is the reason no
eccentricity conclusion is drawn here; the window clause remains needed for
`h14` and `h311`, not for S3. Whether that particular start's solution extends
to `[0,7]` is neither shown in the counterexample leaf nor needed here.

## 10. Sources, and whether they were read

Everything used is either in the statement or proved above.

* [Note 89, sections 1 and 2](../notes/89-b-binary-clock.md): **read** in full
  (all five sections). Condition (1), the definitions of `rho`, `lambda`, `c`,
  `w0`, the trial radial bound and the drift step are note 89's; they are
  re-derived here, not assumed, except condition (1) itself, which is a
  hypothesis.
* [r2-g6a-bootstrap](r2-g6a-bootstrap.md): **read** in full. It proves the same
  bounds under an added gap `d > 0`. Its J1 to J4 are re-proved here; its
  statement is not used as a premise.
* [r3-k7-clock-tide-field-bound](r3-k7-clock-tide-field-bound.md): **read** in
  full. The derivative of the inverse-square field and the mean value bound are
  the same mathematics; they are re-derived here in note 89 units.
* [r3-k7-clock-continuation](r3-k7-clock-continuation.md): **read** in full, for
  the way S3 (its J1) is consumed. That leaf uses S3 with `r >= d > 0`; this
  leaf removes the `d`.
* [r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md):
  **read** in full. Section 9 records its relation to this lemma.
* [H-ROUND3.md](H-ROUND3.md), [H-ROUND2.md](H-ROUND2.md) (the G6a section),
  [H-README.md](H-README.md), and `LEAF_B.md` sections H, H6 and H7: **read**.
* Statements and headers of [r3-k7-clock-duhamel](r3-k7-clock-duhamel.md),
  [r3-k7-clock-integrated-twice](r3-k7-clock-integrated-twice.md),
  [r3-k7-clock-turn-integrals](r3-k7-clock-turn-integrals.md),
  [r3-k7-clock-regularised-ode](r3-k7-clock-regularised-ode.md),
  [r3-k7-clock-eccentricity-window](r3-k7-clock-eccentricity-window.md),
  [r3-k7-clock-anchor-hit-test](r3-k7-clock-anchor-hit-test.md): **read**
  (their first sections). None is used as a premise here.
* No outside paper was read, and nothing rests on one. No float run is used.

## 11. Checks

`uv run chemlean three_bodies/leaves/h4-k7-clock-direct-first-exit.chem.py`:
`ok (16 theorems; resting 9 on assumptions)`.
`uv run chemlean --sorries three_bodies/leaves/h4-k7-clock-direct-first-exit.chem.py`:
the same output line; it lists no `sorry`. The "assumptions" are the `given` hypotheses
of the scalar implications (for example `rho > 0`, `R - 2.04 c > D`), which are
discharged in the prose proof.

The program checks: the numbers `2 < 2.04 * .985`, `1 < 1.008^2 * .985`,
`7 * 2.016 = 14.112 < 15`, `15/1000 = .015`; the identity
`rho(2r - rho r^2) = 1 - (1-rho r)^2`; the symbolic drift bound; the two signs
of the tide and binding bounds; the convex-combination bound for `|Y''|`; the
two-case radial trial bound; the segment distance; and the polynomial identity
and inequality giving `|DG(W) v| <= 2|v|/|W|^3`. It does not and cannot check
the calculus (derivatives, the FTC, continuity) or the first-exit topology;
those are the prose proof above.

## 12. What is used, and what a second reader must check

The proof is self-contained in the sense that nothing is imported from a note, a
paper or a sibling leaf: condition (1) is a hypothesis, and every other step is
derived in the body. The only non-derived ingredients are a short list of
foundational real-analysis facts, all applied to functions explicitly shown to be
`C^1` or `C^2`:

* the fundamental theorem of calculus and the triangle inequality for a vector
  integral (section 3.3, one-variable calculus);
* continuity of `t -> rho(t)` and `t -> R(t)` on `[0,7]`, and the intermediate
  value / closed-set argument of section 5;
* Cauchy-Schwarz in `R^3` (`(Y·V)^2 <= |Y|^2|V|^2`, section 3.4) and the
  Lagrange identity `|W|^2|v|^2 - (W·v)^2 = |W x v|^2` (machine-checked);
* the chain rule and the product rule used to write `DG` and `R''` (sections 3.1,
  3.4).

These are the same foundations the whole k7 core rests on, and chemlean has no
derivative or integral, so they cannot be machine-checked; they are named here
rather than hidden. Strict closure in the sense of the H-README additionally
requires a **second agent** to read this argument for missing cases; that
independent check has not been performed here and is what the workflow's judge
supplies. This leaf reports **proved** on its own completeness: every step is
shown, no `sorry`, no join made only by reading, no open reduction.
