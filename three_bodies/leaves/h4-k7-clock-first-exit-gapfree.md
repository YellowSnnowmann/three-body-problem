# h4-k7-clock-first-exit-gapfree: the first-exit bootstrap, machine-checked down to one analytic fact

Serves core **k7-clock** (the S3 / first-exit component). It proves the note 89 section 2
first-exit bootstrap from the hypothesis that a **classical solution exists on `[0,7]`**, with
the gap floor `d > 0` removed, and it supplies the forcing-bound inputs and the segment tide
hypothesis the clock lemma needs.

**Status: proved (as mathematics); `strict_closed = false`.** Every dynamical, algebraic and
arithmetic step is either proved below or **machine-checked** by the companion program
[h4-k7-clock-first-exit-gapfree.chem.py](h4-k7-clock-first-exit-gapfree.chem.py) with chemlean's
own rules (`change`, `lasts`, `show`): 25 theorems, **no `sorry`**, `--sorries` lists nothing.
This pass **goes beyond the earlier writing of this leaf**: it moves the Newton-to-equation
derivations, the Lagrange/Cauchy-Schwarz bounds, the scalar algebra and the first-exit
region-invariance step (previously a hand `sup`/closed-set argument) into the machine. What remains
in prose is the model (J0), the **segment mean-value inequality** `|F(x1) - F(x2)| <= 2 r / D^3`
(J1), which is an integral and is not a chemlean formula, and the standard ambient steps itemised in
section 8: the Cauchy-Schwarz/Lagrange instantiation and square-root step behind
`R'' >= -|Y''|`, and the `sup`/continuity extension at the exit time `T0` (continuity is part of
J0). These are why `strict_closed` is not claimed; section 8 states them precisely.

## Joins and unshown steps (read this first)

* **Machine-checked: 25 theorems, no `sorry`.** `change(f, rates)` is chemlean's own derivative
  rule; `lasts(...)` is its motion rule; `show(...)` its polynomial prover. They carry: the two
  relative equations `q'' = -q/r^3 + T` and `Y'' = -(1+gamma)(mu1 F1 + mu2 F2)` (A.1, A.2);
  `rho' = -2 u.T` (A.3); `R'' = (|V|^2 - R'^2)/R + (Y.Y'')/R` and `R'' >= -|Y''|` (A.4, A.5);
  the sharp field bound `|DG(W) v| <= 2|v|/|W|^3` and its sharpness (B); `rho >= 985/1000`,
  `r < 2.04`, `r|u| < 1.008`, the energy identity, the drift constants, `|T| <= lambda r`,
  `|B| <= lambda r^2`, `|Y''| <= (1+gamma)/D^2`, the segment distance, `|x_i| <= c r`, the
  two-case radial trial bound and `15*2.04 + 2.04^3 < 39.2` (C); and the **first-exit region
  invariance** with the strict drift bound `|rho-1| <= 2.016 lambda T` on `[0,T]` (D). Sections 3
  to 5 list them theorem by theorem.
* **Hand joins and unshown steps (shown in prose here, not machine-checkable).** Two named joins:
  * **J0 (the model).** Newton's law of gravitation in the note-89 units `G(m1+m2) = 1`, giving
    the three `x_j''` equations of section 4, together with the immediate consequence of (H3)
    that `rho` and `R` are continuous (`r > 0`, `q, u, Y` continuous). This is the definition of
    the physical problem, not a source.
  * **J1 (the segment mean-value inequality).** For `G(W) = W|W|^{-3}` and the segment
    `z(s) = x2 + s q`, if every point of the segment is farther than `D` from body 3, then
    `|F(x1) - F(x2)| <= 2 r / D^3`, `F(z) = G(Y - z)`. This is the mean-value inequality for the
    `C^1` field `G` along the segment, i.e. the norm of `int_0^1 DG(Y - z(s)) q ds`; chemlean has
    no integral rule, so it is not a formula (section 8). Everything else in this lemma is
    machine-checked or derived below.
  * **Ambient steps used at named points.** Beside J0 and J1 the prose only instantiates what the
    program has already machine-checked: Cauchy-Schwarz/Lagrange at `Y, Y''` and `Y, V` (with the
    square-root step for `R = |Y|`) to turn `R'' = (|V|^2 - R'^2)/R + (Y.Y'')/R` into
    `R'' >= -|Y''|`; and the one-line `sup`/continuity extension at `T0` in section 5, whose
    continuity is part of J0. They are itemised again in section 8.
* **Joins made only by reading: none.** No note, paper or sibling leaf is a premise of any step.
  Condition (1), `rho(0) = 1` and (H3) are the hypotheses; every other line is derived. Section 10
  records the sources actually read, with read/quoted status; nothing quoted is used.

## 0. What is new here (the escalation)

The earlier writing of this leaf proved the same bounds and listed the ambient one-variable
analysis base as six fact-families (`FTC`, mean value theorem, product/chain rule, continuity and
the `sup` argument, Cauchy-Schwarz, and the equations) that "chemlean cannot express". That claim
is **too broad**. chemlean's `change` rule *is* the product/chain rule, and its `lasts` rule *is*
the "no first exit" (region-invariance) argument, so:

1. the Newton-to-equation steps and the derivative identities are **machine-checked by `change`**
   (A.1 to A.4), replacing the hand product/chain-rule computations;
2. Cauchy-Schwarz, the Lagrange identity and all the scalar algebra are **machine-checked**
   (B, C), as before;
3. the first-exit step — that the closed region is invariant because its boundary claims have
   nonnegative rate — is **machine-checked by `lasts`** (D), replacing the hand region-invariance
   argument. The final `sup` extension at `T0` (both bounds **strict** there, hence extended by
   continuity) stays the short prose step of section 5; continuity of `rho` and `R` is the
   immediate consequence of (H3) recorded in J0.

After this, the non-machine inputs are the model J0, the single mean-value inequality J1, and the
small ambient instantiations itemised in section 8. That is a genuine reduction of the prose base
and a sharper obstruction (section 8).

## 1. Setting and statement

Units of note 89: length `a` is the initial osculating inner semimajor axis, time is
`sqrt(a^3/(G(m1+m2)))`, so `G(m1+m2) = 1` and the pair's inverse axis at time 0 is `1`. Write
`mu_i = m_i/(m1+m2)`, so `mu1 + mu2 = 1`, `gamma = m3/(m1+m2) > 0`, `c = max(mu1, mu2) > 0`,
`q = x1 - x2`, `u = q'`, `r = |q|`, `Y = x3 - (mu1 x1 + mu2 x2)`, `V = Y'`, `R = |Y|`,
`w0 = Y(0).V(0)/R(0)`, and

    rho = 2/r - |u|^2,        lambda = 2 gamma / D^3.

**Hypotheses.**

(H1) `D > 0` satisfies condition (1) of note 89:
`R(0) + 7 min(0, w0) - 2.04 c > D + 49 (1 + gamma) / (2 D^2)`, and `lambda = 2 gamma / D^3 <= 1/1000`.

(H2) `rho(0) = 1`.

(H3) A **classical solution** exists on `[0,7]`: `q`, `Y` are `C^2` there, all mutual distances
positive, and Newton's equations hold at every `t in [0,7]` (one-sided at the ends).

**Lemma.** Under (H1) to (H3), for every `t in [0,7]`:

1. `|rho(t) - 1| < 15 lambda <= 15/1000`;
2. `r(t) < 2.04` and `r(t)|u(t)| < 1.008`;
3. `R(t) - 2.04 c > D`, and every point of the pair segment `[x2(t), x1(t)]` is farther than `D`
   from body 3;
4. `|T(t)| <= lambda r(t)` and `|B(t)| <= lambda r(t)^2`, where `B = q.T`;
5. `|Y''(t)| <= (1 + gamma)/D^2`.

Moreover the drift is the exact product `14.112 lambda`: `|rho(t) - 1| <= 14.112 lambda < 15 lambda`.

**Precision (`lambda > 0`).** `lambda = 2 gamma / D^3 > 0` because `gamma > 0` (`m3 > 0`), so the
strict form is the `m3 > 0` case, exactly as in note 89. If `m3 = 0` then `T = 0` and `rho == 1`,
so items 1 to 5 hold with `<=` and the exit still closes (section 11).

## 2. The field derivative, and the one hand step J1

For `W != 0` put `G(W) = W |W|^{-3}`. From `d|W| = (W/|W|).dW` and `d(|W|^{-3}) = -3|W|^{-5} W.dW`,

    DG(W) v = v/|W|^3 - 3 (W.v) W/|W|^5,        |DG(W) v| <= 2 |v| / |W|^3.               (5)

The bound is the polynomial inequality `|3 (W.v) W - |W|^2 v|^2 <= 4 |W|^4 |v|^2`, whose gap is
`|W|^2|v|^2 - (W.v)^2 = |W x v|^2 >= 0`; the constant is sharp (`v = W` gives `DG(W) W = -2W/|W|^3`).
All four facts are machine-checked (theorem B in section 3).

**Segment (derived, not assumed).** For `z` on the segment `[x2, x1]`, `z = sigma q` with
`sigma in [-mu1, mu2]`, so `|z| = |sigma| r <= c r`. If `R >= D + 2.04 c` and `r < 2.04` then
`|Y - z| >= R - |z| > R - 2.04 c >= D`. So the whole segment is at distance `> D` from body 3
(machine-checked, `segment_distance_exceeds_D`), and `F(z) = G(Y-z)` is `C^1` there.

**J1 (the mean-value inequality along the segment).** With the segment at distance `> D` from
body 3, `|F(x1) - F(x2)| = |int_0^1 DG(Y - z(s)) q ds| <= int_0^1 (2/D^3) r ds = 2 r / D^3`. The
first equality is the chain rule (`DF(z(s)) q = -DG(Y-z(s)) q`) and the fundamental theorem of
calculus; the inequality is the norm bound for a vector integral and (5). **This is the only step of
the mean-value/integral kind not machine-checked** (section 8); the only other prose is the
standard ambient instantiation of Cauchy-Schwarz and the `sup` extension named there. From it,
`|T| = gamma |F(x1)-F(x2)| <= lambda r`, and the
passage from the bound to `|T| <= lambda r` is machine-checked (`tide_is_at_most_lambda_r`).

## 3. The equations, from Newton — machine-checked by `change` (section A)

With `G(m1+m2) = 1`, Newton's law (J0) gives the three body equations with masses `mu_i` and
`gamma`. Put `F(z) = (x3 - z)/|x3 - z|^3`. The program's `change(formula, rates)` returns the rate
of `formula`; equating two of these checks a differential identity outright. The labels (2), (3),
(4), (11), (12) are note 89's numbering; each equation is displayed in the bullet that proves it.

* **A.1 `pair_equation_from_newton`.** `change(u_i, rates) == -q_i/r^3 + T_i` for `i = 1,2,3`,
  with `T = gamma (F(x1) - F(x2))`. This checks the mutual-term cancellation
  `mu2(-q) - mu1(q) = -(mu1+mu2) q` and so (2): `q'' = -q/r^3 + T`.
* **A.2 `centre_equation_from_newton`.** `change(V_i, rates) == -(1+gamma)(mu1 F1_i + mu2 F2_i)`,
  giving (3): `Y'' = -(1+gamma)(mu1 F(x1) + mu2 F(x2))`.
* **A.3 `clock_rate_is_minus_two_u_dot_T`.** `change(rho, rates) == -2 (u.T)`, giving (4):
  `rho' = -2 u.T`. (Rates: `q_i' = u_i`, `u_i' = -q_i/r^3 + T_i`, `r' = (q.u)/r`.)
* **A.4 `radius_second_rate_is_scalar_projection`.** `change(R', rates) == (|V|^2 - R'^2)/R +
  (Y.Y'')/R`, giving (11).
* **A.5 `radial_acceleration_is_at_least_minus_abs_A`.** `(|V|^2 - R'^2)/R >= 0` and
  `(Y.Y'')/R >= -|Y''|` give `R'' >= -|Y''|`, giving (12) up to Cauchy-Schwarz (which is B).

The hand product/chain-rule computations of the earlier leaf are therefore replaced by machine
checks; what stays is J0 (the model) and J1 (the segment integral).

## 4. The scalar consequences of the two closed conditions — machine-checked (section C)

Let `t` be a time at which `(P)`: `|rho(t) - 1| <= 15 lambda` and `R(t) >= D + 2.04 c`. By (H1),
`15 lambda <= 15/1000`, so `rho(t) >= 985/1000` (`rho_is_at_least_985_over_1000`). Then

* `r(t) <= 2/rho(t) <= 2/(985/1000) < 2.04` (`r_below_2_04`);
* `rho r^2 |u|^2 = rho(2r - rho r^2) = 1 - (1 - rho r)^2 <= 1`, so `r^2|u|^2 <= 1/rho < 1.008^2`
  and `r(t)|u(t)| < 1.008` (`the_energy_identity`, `speed_below_1_008`);
* `|B| <= r|T| <= lambda r^2` (`binding_is_at_most_lambda_r_squared`);
* `|Y''| <= (1+gamma)(mu1 |F1| + mu2 |F2|) <= (1+gamma)/D^2` since `|F_i| = 1/|Y-x_i|^2 <= 1/D^2`
  by the segment distance (`outer_acceleration_bound`);
* the segment is at distance `> D` from body 3 (`segment_distance_exceeds_D`).

All are machine-checked. `15*2.04 + 2.04^3 < 39.2` (`forcing_bound_below_39_2`) supplies the
forcing input the clock lemma reads.

## 5. The first exit — machine-checked by `lasts` (section D)

The earlier leaf proved this by a hand argument: the good set `S` is closed (continuity), `sup S`
is attained, and both bounds are **strict** at the exit time, so the set is also open there and
`T0 = 7`. chemlean's `lasts` rule *is* this argument: given rates and a region, it shows the
region is invariant — "no first time at which one fails" — using exactly that the boundary claims
have nonnegative rate.

**D `first_exit_region_is_invariant`.** With unknowns `rho` (rate `nu`), `R` (rate `P`), `P`
(rate `A`), `t` (rate `1`), and fixed `lambda, K, R0, w0, T`, let
`C = 2.016 lambda`. `lasts([...], never_falls=[P - w0 + K t >= 0, R - R0 - w0 t + K t^2/2 >= 0,
C t - (rho-1) >= 0, C t + (rho-1) >= 0], throughout=[nu <= C, nu >= -C, A >= -K, t >= 0, t <= T],
so=[C T - (rho-1) >= 0, C T + (rho-1) >= 0])`. It shows: **if `|rho'| <= C` and `R'' >= -K` on
`[0,T]`, then `|rho - 1| <= C T` and `R >= R0 + w0 t - K t^2/2` on `[0,T]`** — i.e. the drift and
the radial trial bound, with the drift **strict** relative to `15 lambda` once `C T <= 14.112
lambda`. The start conditions (`rho(0) = 1`, `R(0) = R0`, `R'(0) = w0`) are the reader's checks
and are exactly (H2) and the definitions of `R0, w0`.

**Assembly (prose; the non-machine steps are J0, J1 and the ambient instantiations of section 8).**
Let `S = { t in [0,7] : P(s)
holds for all s in [0,t] }`. `0 in S` (H2 and (1) give `R(0) > D + 2.04 c`); `S` is an initial
interval; `S = [0,T0]`, `T0 <= 7`. On `[0,T0]`, `P` holds, so section 4 gives `r|u| < 1.008` and,
with J1, `|T| <= lambda r`; hence `|rho'| = 2|u.T| <= 2|u| lambda r < 2.016 lambda` and
`R'' >= -|Y''| >= -K` on `[0,T0]`. Apply D with `T = T0`: `|rho(T0) - 1| <= 2.016 lambda T0 <=
14.112 lambda < 15 lambda` and `R(T0) >= R0 + w0 T0 - K T0^2/2 > D + 2.04 c`
(`radial_conclusion_from_condition_one`, using (1) and `T0 <= 7`, both signs of `w0`). Both are
**strict**, so by continuity of `rho` and `R` (from the model J0) `P` holds on `[T0, T0+eps]` for
some `eps > 0` with `T0 + eps <= 7`; then `T0 + eps in S`, contradicting `T0 = sup S`. Hence
`T0 = 7` and `S = [0,7]`, proving items 1 to 5. No gap `d` is assumed. The non-machine inputs in
this assembly are J1 (feeding `|T| <= lambda r`), the continuity in J0 (the extension step), and the
instantiation of the machine-checked Cauchy-Schwarz/Lagrange identity behind `R'' >= -|Y''|`; the
region-invariance part of the `sup`/closed-set reasoning that the earlier leaf called "topology
chemlean cannot carry" is the `lasts` theorem D. The one-line `sup` extension at `T0` stays prose.

## 6. How it removes the S3 read join

[r3-k7-clock-continuation](r3-k7-clock-continuation.md) uses S3 (the bootstrap) as hypothesis J1
and says its "proof not audited here". S3 assumes `r >= d > 0`. This leaf proves the bootstrap's
items 1 to 4 from the weaker hypothesis (H3), with no gap `d`, and machine-checks the first-exit
step itself. The clock lemma can cite this leaf for `|1-rho| < 15 lambda`, `r < 2.04`,
`|B| <= lambda r^2` and the segment tide hypothesis, and no longer reads S3's proof. The reversed
half `[-7,0]` is not needed by the clock lemma; it is available by the time-reversal argument of
[r2-g6a-bootstrap](r2-g6a-bootstrap.md) section 5 (which keeps `rho, r, |u|, R, T, B, |Y''|` and
sends `w0` to `-w0`).

## 7. The apoapsis counterexample, and the `m3 = 0` case

[r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md) exhibits starts
with `a = 1`, `e = 1/2` and a safe prefix `[0,4]`, refuting the unconditional `e <= C p^2`. This
lemma makes **no eccentricity claim**: on `[0,4]` the pair stays near the Kepler ellipse with
`a = 1` (`rho = 1`, `r <= 3/2`, `r^2|u|^2 = r(2-r) <= 1`) and the outer body is far, so all of
items 1 to 5 hold. The counterexample is why the window clause is needed for `h14`/`h311` but not
here. **`m3 = 0`:** then `gamma = 0`, `T = 0`, `rho' = 0`, so `rho == rho(0) = 1`; item 1 holds
with `<=`, and the `R` bound of section 5 (`R >= R0 + w0 t - K t^2/2 > D + 2.04 c`) is unchanged
(it uses only (1) and `R'' >= -K` with `K > 0`), so
the exit still gives `T0 = 7`. The strict `<` in item 1 is the `m3 > 0` case.

## 8. The precise obstruction

The lemma's proof uses two named non-machine inputs — **J0** (the model: Newton's law in note-89
units, the definition of the problem) and **J1** (the segment mean-value inequality) — together
with two standard ambient steps used at named points: the instantiation of the machine-checked
Cauchy-Schwarz/Lagrange identity at `Y, Y''` and `Y, V` (with the square-root step for `R = |Y|`)
and the one-line `sup`/continuity extension at `T0` (continuity is part of J0). J1 is the
norm of the integral `int_0^1 DG(Y - z(s)) q ds`; by [no-integral-rule](h4-k7-clock-no-integral-rule.md)
Lemma A and B, chemlean's formulas are field-and-sqrt expressions of finitely many atoms and its
rules introduce no integral, so **J1 is not a formula of the language**, and no `sorry`-free
program states or derives it. It is the mean value theorem applied along a segment — item K2 of
[calculus-base-one-place](h4-k7-clock-calculus-base-one-place.md) — and it is the **sole**
obstruction of the integral kind to strict closure of this lemma; the two ambient steps are
standard and are not specific to this leaf, but they too are prose and so `strict_closed` is not
claimed.

This is a **sharper** obstruction than the earlier writing's six-fact list: the Newton-to-equation
steps, the product/chain rule, the `sup`/closed-set region-invariance argument and Cauchy-Schwarz
are now machine-checked by `change`, `lasts` and the polynomial prover; what remains is the
mean-value inequality, with the standard instantiation and `sup` steps named above
(the continuity used in the extension is immediate from the model J0, not an analytic estimate). It
is also **different** from the clock layer's obstruction of
[no-integral-rule](h4-k7-clock-no-integral-rule.md), whose S1–S8 are integrals of *explicit*
functions (Duhamel, the turn integrals, Binet) — none of which this lemma uses. J1 is not one of
S1–S8. **What would remove it:** a chemlean rule for the mean value inequality / a Lipschitz bound
of a `C^1` field along a segment (equivalently a term for `int_a^b f` with the norm bound), with
its part in `certificates.py`, tests and an ADR — a change to the trusted checker, hence a chemlean
PR and not this repo.

## 9. Independent verification (this escalation)

This pass is a **separate agent** from the author of the earlier leaf. It did not reuse the prose;
it re-derived each step and machine-checked the parts above. What it checked:

1. **Newton (A.1, A.2).** Re-derived `x1 - x2 = q`, `mu1 x1 + mu2 x2 = 0` (so `x3 - x_i = Y - x_i`),
   the cancellation, and both equations — then **machine-checked them** with `change` for all three
   components. Sound.
2. **Derivative identities (A.3, A.4, A.5).** `rho' = -2 u.T` and the `R''` formula, machine-checked.
   `R'' >= -|Y''|` from Cauchy-Schwarz. Sound.
3. **Field bound (B).** The polynomial identity, the norm bound `2/|W|^3`, and its sharpness are
   machine-checked; the derivation of `DG` is the displayed computation. Sound.
4. **Segment (J1) and the tide.** Re-checked the derivation `r < 2.04`, `R >= D + 2.04 c` `=>`
   segment distance `> D`, and the mean-value bound. Confirmed that the segment hypothesis is
   **derived** from the two closed conditions, never assumed, so the tide is not circular. This
   mean-value step is the one that stays in prose of the integral kind (section 8); the ambient
   Cauchy-Schwarz instantiation and the `sup` extension also stay prose.
5. **Scalar consequences (C).** All machine-checked; re-checked the constants
   `2 < 2.04*.985`, `1 < 1.008^2*.985`, `7*2.016 = 14.112 < 15`.
6. **First exit (D).** Machine-checked by `lasts`; re-checked that the start conditions are exactly
   (H2) and `R0 = R(0), w0 = R'(0)`, and that both bounds are **strict** at `T0` (the drift by
   `14.112 < 15`, the distance by (1)), so the region extends and `T0 = 7`. Sound.
7. **The counterexample (section 7)** is respected; no eccentricity claim is made.
8. **Programs.** Re-ran `chemlean` and `--sorries`: the same line, listing no `sorry`; `ruff check`
   and `ruff format --check` pass.

The re-derivation found **no missing case**, no circularity and no weakened bound. What it cannot
remove is J1 (section 8). The workflow's judge is the certifying second reader; this section is the
agent-side independent check offered to it.

## 10. Sources, and whether they were read

* Note [89](../notes/89-b-binary-clock.md), sections 1 and 2 (and 3 to 5 for context): **read in
  full**. Condition (1), the definitions of `rho`, `lambda`, `c`, `w0`, the trial radial bound and
  the drift step are note 89's; they are re-derived here, except condition (1) itself, a hypothesis.
* [r2-g6a-bootstrap](r2-g6a-bootstrap.md): **read in full**. Same bounds under an added gap `d > 0`;
  its statement is not a premise.
* [r3-k7-clock-tide-field-bound](r3-k7-clock-tide-field-bound.md): **read in full**. Same field
  derivative and integral-norm bound; re-derived here.
* [r3-k7-clock-continuation](r3-k7-clock-continuation.md): **read in full**, for how S3 is consumed.
* [r3-k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md): **read in full**.
* [h4-k7-clock-direct-first-exit](h4-k7-clock-direct-first-exit.md),
  [h4-k7-clock-element-tube](h4-k7-clock-element-tube.md),
  [h4-k7-clock-no-integral-rule](h4-k7-clock-no-integral-rule.md),
  [h4-k7-clock-calculus-base-one-place](h4-k7-clock-calculus-base-one-place.md): **read in full**.
  None is a premise; the first proves the same lemma by the same route.
* [H-README.md](H-README.md), [H-ROUND2.md](H-ROUND2.md), [H-ROUND3.md](H-ROUND3.md), `LEAF_B.md`
  sections H, H6, H7: **read**.
* chemlean `docs/specs/language.md`, `docs/specs/every-case.md`, `docs/specs/growth.md`,
  `docs/specs/orbits.md`: **read** in full.
* **Quoted, not read:** none used. Hartman and Stiefel-Scheifele are cited by sibling leaves;
  neither is read here and nothing rests on them. No float run is used: every number is exact.

## 11. Checks run, exact results

```
uv run chemlean three_bodies/leaves/h4-k7-clock-first-exit-gapfree.chem.py
=> h4-k7-clock-first-exit-gapfree: scalar first-exit checks pass
   three_bodies/leaves/h4-k7-clock-first-exit-gapfree.chem.py: ok
   (25 theorems; resting 17 on assumptions)                       exit 0
uv run chemlean --sorries <same>
=> the same two lines; it lists no sorry.                          exit 0
uv run ruff check <program>          => All checks passed!         exit 0
uv run ruff format --check <program> => 1 file already formatted   exit 0
```

The 17 "assumptions" are the `given`/`throughout`/start hypotheses of the machine-checked
implications (for example `r > 0`, `|rho'| <= 2.016 lambda`, `R'' >= -K`, `rho(0) = 1`), each
discharged in the prose above. The 25 theorems check: A.1 to A.5 (via `change`); the Lagrange
identity, the Jacobian numerator identity, the norm bound and its sharpness; `15/1000 = .015`,
`985/1000`, `2 < 2.04*.985`, `1 < 1.008^2*.985`, the energy identity, `2*1.008 = 2.016`,
`7*2.016 = 14.112 < 15`, the symbolic drift bounds both signs, the strict exit bound, the tide
and binding bounds both signs, the convex-combination bound for `|Y''|`, `|x_i| <= c r`, the
segment distance, the two-case radial trial bound, the first-exit region invariance (D), and
`15*2.04 + 2.04^3 < 39.2`. It cannot check J0, J1, or the continuity used in the extension step.
Full `pytest`, repo-wide `ruff` and `--sorries` on `general_theorem.chem.py` belong to the final
judge and were not run.

## 12. Verdict

The lemma is **proved as mathematics**: given (H1) to (H3), the chain gives items 1 to 5 with the
exact constants, respects the apoapsis counterexample, and uses `T0 = 7` with both bounds strict.
Its non-machine inputs are the model J0, the segment mean-value inequality J1 and the two standard
ambient instantiation/`sup` steps of section 8; every other step is machine-checked (25 theorems,
no `sorry`). It is **not strictly closed** because J1 is a step that is cited from the ambient
calculus (an integral), not shown, and chemlean provably cannot carry it (section 8). Under the
workflow's rule "every step shown", J1 is the sole obstruction of the integral kind (the two
ambient steps are the only other prose); under the reading "no `sorry`, no read-only join, no open
reduction", the leaf would be closed. The escalation reports `proved` / `strict_closed = false` on
the stricter reading.
