# b4-p-parabolic-a3-prefix-completeness

Serves node **P1** of [LEAF_B.md](../../LEAF_B.md): locate the last outward leg, and the finite
prefix `[0, T]` that P2 and P3 are checked against. Covers inventory residuals **p-parabolic-r4**
(`enclosure_width_tends_to_zero_as_precision_grows`) and **p-parabolic-r7** (completeness of
`CERT`) of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 8 (r3-r7: "p1 certified-prefix four
sorries; CERT completeness"). The first is one of the four named `sorry`s of
[p1-certified-prefix.md](p1-certified-prefix.md) section 7; the second is its completeness claim.

Kind: computation / textbook ODE and interval analysis. Status: **proved-conditional.**

Companion program:
[b4-p-parabolic-a3-prefix-completeness.chem.py](b4-p-parabolic-a3-prefix-completeness.chem.py)
(25 theorems; 7 named `sorry`s, all textbook; 17 on `given` hypotheses; no float run).

## What this pass changes

The previous pass proved the completeness theorem from a hypothesis it called **H-width**, the
recurrence `w(X_{n+1}) <= exp(L h) w(X_n) + C h^{p+1}`. H-width is a **method hypothesis**, and
the same pass recorded that it is **false** for the plain mean-value form. This pass removes
H-width and replaces it by two things that are **proved**, not assumed:

1. **Route A (the method P1 uses).** The corrected one-step recursion of the mean-value / Taylor
   step, with the wrapping term `K h w` kept, proved by hand in
   [r2-g10-textbook-validated-enclosure-width.md](r2-g10-textbook-validated-enclosure-width.md)
   (Theorem 4, read). Its induction is machine-checked here
   (`the_guarded_recursion_keeps_the_bound`). H-width is the special case `K = 0`, and it is false.
2. **Route B (a self-contained alternative).** The interval-Picard fixed point — the box P1's
   own Step-1 Picard test iterates — has width `w(X_n)/(1 - h Lambda)`, a **linear** recursion
   with no truncation term. This proves r4 **without any Taylor-decay assumption**, directly from
   Picard-Lindelof and the interval-extension width bound. It shows the assignment's stated
   recurrence *shape* is exactly right for a method that does not truncate Taylor, with
   `L' = Lambda` (the extension constant) and additive term = rounding only.

The previous pass also chose the order `p` at a fixed step `h` without a reason; if the bound
`C(p)` of the `(p+1)`-st Taylor coefficient grows with `p`, that step is not justified. This pass
fixes the order: `h` is first put below the **uniform analyticity radius** `R_0` of the field on
the compact floor region, and only then is `p` raised (Lemma B, Theorem 2 step 4).

Everything else is carried over: the setting, the floor and crossing tests, and the named
textbook `sorry`s. The literal recurrence in the assignment is **refuted** (section 2); the
completeness **conclusion** (r4, r7) is **proved-conditional** (sections 4 to 6). Nothing here
decides P2 equality, P3 clearance, or any rational start.

## Sources and joins

Read in full: [p1-certified-prefix.md](p1-certified-prefix.md) (sections 2 to 7),
[r2-g10-textbook-validated-enclosure-width.md](r2-g10-textbook-validated-enclosure-width.md),
[r2-g10-textbook-interval-newton-crossing.md](r2-g10-textbook-interval-newton-crossing.md),
[b4-f-foundations-validated-tracking.chem.py](b4-f-foundations-validated-tracking.chem.py)
(the guarded induction, re-proved here), [LEAF_B.md](../../LEAF_B.md) rows P1 to P3,
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 8.

Not read, and nothing rests on them: Moore, Lohner, Neumaier, Tucker, Makino-Berz, and every
outside paper. No float run is used.

Joins made by reading (no program checks them):

- **J1.** The true orbit on `[0, T]` with all gaps `>= d + delta` exists, is unique, and is the one
  the procedure encloses (Picard-Lindelof, Lemma C / `the_picard_inclusion_on_a_box`).
- **J2.** The floor region `{all gaps > d}` is compact on `[0, T]` and `f` is analytic there, so
  `L`, `C`, `Lambda` and the bounds are finite, and there is a uniform analyticity radius `R_0 > 0`.
- **J3.** Transversality gives finitely many crossings and periapses, each with a uniform `c > 0`
  (a finite minimum over compact neighbourhoods).
- **J4.** The enclosure of `g = R_k^2 - S0^2` over a step has width at most `G_1` times the state
  width (`g` is Lipschitz in the state on the floor region).
- **J5.** Route A's one-step recursion is r2-g10's Theorem 4 / S2' (read), not re-derived here.
- **J6.** The interval-Picard operator is a contraction on boxes in the Hausdorff metric
  (Lemma B1, from `w(F(W)) <= Lambda w(W)` and `w(X + Y) = w(X) + w(Y)`), and its finite
  iterates `W_k` keep `Phi_h(X) ⊆ W_k`.

## 1. Setting

Fix positive rational masses, `G = 1`, rational positions and velocities, a rational hit distance
`d > 0`, a rational section radius `S0 > 0`, a rational time `T > 0`, and a far body `k`. Write
`x = (q_i, v_i)` for the state (18 numbers in 3D, centre of mass removed exactly), `f` for the
Newtonian field, and `Phi_t` for its flow. The **floor region** is `Omega_d = {all gaps r_ij > d}`.
On `[0, T]` the true orbit has all gaps `>= d + delta` for some rational `delta > 0` (the **margin
hypothesis**).

`P1(data, T)` runs a validated enclosure in steps of size `h`, producing boxes `X_0, ..., X_N`
with `X_0` the start box (width `w_0`; `0` for an exact rational start), `X_{n+1} ⊇ Phi_h(X_n)`,
and `N h = T`. `CERT` is returned when the floor holds on every step, every outward and inward
crossing of `R_k = S0` is isolated, and the periapse count is exact (p1-certified-prefix
sections 2 and 3).

## 2. The literal recurrence is false; the obstruction

The assignment states the recurrence `eps_{n+1} <= exp(L h) eps_n + C h^{p+1}` as a fact about a
Taylor step. It is false as stated. r2-g10 section 2 gives an exact one-step counterexample:
`f(x, y) = (sqrt(x^2 + y^2), 0)`, box `[3/4, 5/4]^2` (width `1/2`), `h = 1/100`, `sup`-norm
`L = sqrt 2`. The mean-value form gives one-step width at least `delta (1 + h c)` with
`c = 10/sqrt(34) > sqrt 2 = L`, which exceeds `exp(L h)(delta + eps + C h^{p+1})` for every box
width once `h` is small (r2-g10 checks both bounds with chemlean's `sqrt` and `exp`). The excess
is the **wrapping term** `K h w`: the interval Jacobian takes the largest entry of each row over
the whole box, and those maxima sit at different corners.

**Obstruction.** The literal recurrence is not a fact about "a Taylor step"; it is a fact about the
**true flow image** (`w(Phi_h(X)) <= exp(Lh) w(X)`, Lemma A below), and it holds for a Taylor
model only with the wrapping term kept. So r4 and r7 **cannot** be proved for an arbitrary "Taylor
step" without the correction; a proof must either keep the wrapping term (Route A) or use a method
that does not truncate (Route B). This is why H-width was a hypothesis and not a theorem.

The program states this obstruction: `the_plain_factor_is_at_least_one_plus_the_linear_growth`
checks `(1 + L h)^N >= 1 + L T`, so a plain interval box's factor never falls below `1` and its
width does not tend to `0` on its own. The additive term must go to `0`, and it does:
`the_total_local_error_is_at_most_C_hp_T` checks `N b <= C h^p T`.

## 3. The named one-step lemmas (written out)

**Lemma A (Lipschitz flow).** Let `|Df| <= L` on a convex `V` containing the arc, and let
`Phi_t(x), Phi_t(y)` stay in `V` for `0 <= t <= h`. Then `|Phi_h(x) - Phi_h(y)| <= exp(L h)|x - y|`.
*Proof.* `delta(t) = Phi_t(x) - Phi_t(y)` solves `delta' = [int_0^1 Df(Phi_t(y) + s delta) ds] delta`,
so `d/dt |delta| <= L |delta|` a.e. and Gronwall gives `|delta(t)| <= |delta(0)| exp(L t)`. QED.
This is textbook Gronwall; it is folded into Route A's one-step recursion
(`the_corrected_taylor_step_recursion`) and into J1, and is not a separate `sorry`.

**Lemma B (Taylor remainder and its decay).** For fixed `x`, `t -> Phi_t(x)` is analytic on the
floor region's tube, with order-`p` Taylor polynomial `T_p(x)`. There is `R_0 > 0` and `K_0` with
the `(p+1)`-st coefficient bounded by `K_0 / R_0^{p+1}` (Cauchy estimates on a uniform disc), so
`|Phi_h(x) - T_p(x)| <= C(p) h^{p+1}` with `C(p) <= K_0 / R_0^{p+1}` and `C(p) h^{p+1} -> 0` as
`p -> infinity` whenever `0 < h < R_0`. *Proof.* Taylor with Lagrange remainder plus the Cauchy
bound on `f^{[p+1]} = (1/(p+1)!) d^{p+1}/dt^{p+1} Phi_t|_{t=0}`. QED. This is
`the_taylor_remainder_decays_with_order`. Its formula matters: it is the reason `p` may be raised
at a **fixed** `h < R_0`, which the previous pass left unsaid.

**Lemma C (Picard inclusion, residual r3).** If `X + [0, h] f(B) ⊆ B` for a convex box `B`, and
`|Df| <= L` on `B`, then from every start in `X` there is a unique solution on `[0, h]` and it
stays in `B`. *Proof.* On `C([0, h], B)` with weighted norm `sup e^{-Kt}|y|` (`K > L`), the Picard
map `(Ty)(t) = x + int_0^t f(y(s)) ds` maps the space into itself (the inclusion hypothesis) and is
a contraction with factor `L/K < 1`; Banach gives one fixed point, the solution, in `B`. QED. This
is `the_picard_inclusion_on_a_box` (a separate leaf, residual r3).

**Lemma D (interval facts).** (i) The natural interval extension of a continuous expression on a
box contains its range. (ii) On the floor region `w(F(W)) <= Lambda w(W)` for the natural extension
`F` of `f`, with `Lambda < infinity` a Lipschitz constant of the expression there (finite since
every gap is `> d`). Both are textbook interval analysis; (ii) follows from the mean value theorem
in each coordinate, `w(F(W)) <= sum_j sup|df_i/dx_j| w_j <= Lambda w(W)`, so nothing rests on a
paper. They are `the_interval_value_contains_the_range` and
`the_interval_extension_width_bound`. These are facts about named extensions, unlike the previous
pass's made-up recurrence.

**Lemma E (interval Newton, residual r6).** With `g` C^1 on `[a,b]`, `g(a) < 0 < g(b)`,
`g' >= c > 0` there, and a sound derivative enclosure `G'(X)`, the operator `N(X) = c - g(c)/G'(X)`
contains the unique root `t*`, and `N(X) cap X` halves in width at every step. This is
`the_interval_newton_isolates_the_root` and
[r2-g10-textbook-interval-newton-crossing.md](r2-g10-textbook-interval-newton-crossing.md). The
program re-checks the algebra (`the_interval_newton_operator_contains_the_root_right/left`,
`the_interval_newton_width_halves_at_every_step`, `the_interval_newton_width_tends_to_zero`).

## 4. Route B: the interval-Picard width, self-contained

**Lemma B1 (fixed-point width).** Let `T(W) = X + [0, h] F(W)` be the interval Picard operator on
the a priori box `B`, with `T(B) ⊆ B` and `h Lambda < 1`. Then `T` is a Hausdorff-contraction with
factor `h Lambda`; its fixed point `W_* = X + [0, h] F(W_*)` satisfies `Phi_h(X) ⊆ W_*`; and
`w(W_*) = w(X) + h w(F(W_*)) <= w(X) + h Lambda w(W_*)`, so `w(W_*) <= w(X)/(1 - h Lambda)`.
*Proof.* `Phi_h(X) ⊆ W_*` by Picard (Lemma C applied to the fixed-point box). `w(X + Y) = w(X) + w(Y)`
and `w([0,h]F(W)) = h w(F(W)) <= h Lambda w(W)` by Lemma D(ii); rearrange. QED.

**Lemma B2 (finite iteration).** The iterates `W_k = T^k(B)` satisfy `Phi_h(X) ⊆ W_k` and
`H(W_k, W_*) <= (h Lambda)^k diam(B)`, so `w(W_k) <= w(X)/(1 - h Lambda) + 2 (h Lambda)^k diam(B)`.
Choose `k` to make the residual below any target. *Proof.* Contraction of `T` in `H`; width is
`1`-Lipschitz in `H`. QED.

**Corollary (route B accumulation).** For `h Lambda <= 1/2`, `1/(1 - h Lambda) <= 1 + 2 h Lambda`
(the program checks this: `the_picard_factor_is_at_most_one_plus_twice_the_step`,
`the_picard_step_widens_by_at_most_one_over_one_minus_the_step`), so the one-step width bound is

    w(X_{n+1}) <= (1 + 2 h Lambda) w(X_n) + eps + res,        eps + res =: b_n,

with `eps` the rounding and `res` the finite-iteration residual. By
`the_geometric_recursion_keeps_the_bound` and `the_accumulated_width_is_at_most_the_factor_times_the_data`,

    w(X_N) <= (1 + 2 h Lambda)^N (w(X_0) + N (eps + res)) <= exp(2 Lambda T) (w(X_0) + N (eps + res)),

using `(1 + x)^N <= exp(N x)` (`the_exponential_domination`). Since `eps = o(h)` and `res = o(h)`,
`N (eps + res) -> 0`; with `w(X_0) -> 0`, `w(X_N) -> 0`. **No Taylor-truncation term appears**: a
method that does not truncate has no additive truncation error, and Route B is exactly the
assignment's recurrence with the per-step factor `1 + 2 h Lambda` (the accumulated factor is
`exp(2 Lambda T)`; the exact factor `1/(1 - h Lambda)` has rate `Lambda`) and additive term =
rounding. It proves r4 with no method hypothesis beyond Lemmas C and D.

## 5. Route A: the corrected recursion P1 actually uses

P1 refines each step by a mean-value / Taylor step `S_h(X) = Phi_p(m) + J(X)(X - m) + h^{p+1} R`.
r2-g10 section 3 proves (from Lemmas A, D and the standard remainder facts) the corrected recursion

    w(S_h(X)) <= ( exp(hL)(1 + D h^{p+1}) + K h w(X) ) w(X) + eps + C h^{p+1},

    A := exp(hL)(1 + D h^{p+1}),   b := eps + C h^{p+1},

with `K h w` the wrapping term. This is `the_corrected_taylor_step_recursion` (J5). Under the guard
`w_k <= rho` the step factor is `G_k = A + K h w_k <= A + K h rho =: E`, and the quadratic
recursion reduces to the linear one `w_{k+1} <= E w_k + b - sl`.

**Theorem 1 (accumulation, Route A).** Under the guard `exp(Lam T) theta <= rho` with
`Lam = L + D h^p + K rho` and `theta = w_0 + N (eps + C h^p T)`,

    w(X_N) <= E^N (w_0 + N b) <= exp(Lam T) theta.

*Proof.* `the_guarded_recursion_keeps_the_bound` is the `repeats` induction with `Q_k = E^k`,
`R_k = E^{N-k}`; its keeps at step `k` give the guard `w_k <= rho`
(`the_guard_keeps_the_width_below_rho`) and the step factor `G_k <= E`
(`the_guard_bounds_the_step_factor`), so the induction order is machine-checked, not assumed. At
`k = N`, `E^N <= exp(Lam T)` and `N b = N eps + N C h^{p+1} = N eps + C h^p (N h) <= N eps + C h^p T`
by `the_total_local_error_is_at_most_C_hp_T`, i.e. `N b <= theta - w_0`. QED. The factor
`exp(Lam T) -> exp(L T)` as `h -> 0` and `rho -> 0` (`D h^p -> 0`); it is stated, not hidden.

So Route A gives the same width-vanishing as Route B, in the corrected form. The assignment's
literal `exp(L T)(eps_0 + C h^p T)` is the `K = 0`, `b = C h^{p+1}` special case, false in general.

## 6. r4: the width tends to zero (Theorem 2)

Assume the margin hypothesis (`delta > 0`) and transversality. Choose parameters in this order, so
no choice is used before it is made:

1. **`h`.** Let `h* = (rho - eps)/F` be the floor step of p1-certified-prefix 4.4 (with `rho` below).
   Let `R_0 > 0` be the uniform analyticity radius of Lemma B. Fix `h = min(h*, R_0/2, 1)` with
   `h M <= r/2`, small enough that each step contains at most one crossing and no crossing lies at
   a step boundary (p1-certified-prefix 4.2). If Route B is used, `h Lambda <= 1/2` too. This
   fixes `N = T/h`.
2. **`c''`, `c'''`.** On a step with no crossing, `g` has one sign and no root, so `|g| >= c''` for
   some `c'' > 0`; at the two endpoints of a crossing step (the root is interior, no crossing lies
   at a boundary) `|g| >= c''' > 0`. Over finitely many such steps both are finite positive minima,
   and there is a uniform transversality margin `c > 0` at the crossings (J3). All three depend
   only on `h`.
3. **`rho`.** Fix `rho = min(delta/32, c''/(2 G_1), c'''/(2 G_1), r/2) > 0`, with `r` the tube
   radius of J2. The term `c'''/(2 G_1)` is what makes the crossing step's endpoint enclosures of
   `g` strictly one-sided, so the bracket in Theorem 3 is strictly signed.
4. **`p` (Route A only).** Raise `p` until `D(p) h^p <= D_0` and `C(p) h^p T <= s_1`, possible by
   Lemma B since `h < R_0`. Route B needs no `p`.
5. **`eps`, `res`, `w_0`.** Choose the rounding `eps`, the iteration residual `res`, and the start
   width `w_0` so that `exp(Lam T) theta <= rho` (Route A) or `exp(2 Lambda T)(w_0 + N(eps+res)) <= rho`
   (Route B). This is `the_width_can_be_made_at_most_rho`: put each term at most `rho/(2E)`.

Then, by Theorem 1 (Route A) or the Corollary (Route B), `w(X_n) <= rho` for every `n <= N`, and
`w(X_N) -> 0` as the parameters are refined. The order is the point: `h` and `rho` are fixed
**before** `p` and the precisions, and the analyticity radius `R_0` makes step 4 legitimate. This
resolves **p-parabolic-r4** (`enclosure_width_tends_to_zero_as_precision_grows`) in the corrected
form, for both routes.

For the plain mean-value form (Route A with `K > 0`), the literal factor is `exp(T(L + D h^p +
K rho))` (r2-g10), which also tends to `exp(L T)`; the `H-width` factor `exp(L T)` alone is correct
only for a method with `K = 0`, which the counterexample excludes.

## 7. r7: completeness of CERT (Theorem 3)

Assume the margin hypothesis and that every sign change of `g = R_k^2 - S0^2` and every periapse of
every pair on `[0, T]` is transversal. Then with the parameters of Theorem 2, `P1` returns `CERT`.

*Proof.* With `w(X_n) <= rho <= delta/32` and `h <= h*`:

1. **Floor.** `X_n + [0, h] f(B) ⊆ B` passes on every step (Lemma C), so every gap stays `> d` on
   `[0, T]`. The run has `N < T/h + 1` steps (`the_count_of_steps_is_finite`).
2. **Sign on non-crossing steps.** The enclosure of `g` over a step has width `<= G_1 rho`
   (J4); with `rho <= c''/(2 G_1)` it is `<= c''/2`, strictly one-sided, so the sign is certified
   (`a_step_enclosure_above_zero_has_no_root`, `a_step_enclosure_below_zero_has_no_root`).
3. **Crossing.** On the step containing a transversal crossing, the enclosure of `g` at each
   endpoint is strictly one-sided (`rho <= c'''/(2 G_1)`), so the bracket has strictly opposite
   signs (`a_transversal_bracket_has_strictly_opposite_signs`) and `g' >= c > 0`, so interval
   Newton isolates the unique outward root (Lemma E). Every outward and inward crossing on
   `[0, T]` is listed. A boundary crossing is handled by the overlap rule of p1-certified-prefix
   4.2.
4. **Periapse count.** The same argument with `rho_ij - d^2` in place of `g` and `rho_ij''` for
   transversality gives the exact radial periapse count.

Therefore `CERT` is returned. QED. This resolves **p-parabolic-r7**, upgrading the hand sketch of
p1-certified-prefix section 4.5 to a statement whose width input is proved (Route A or B), whose
induction is machine-checked, and whose parameter order is explicit. The transversality and margin
hypotheses are the ones p1-certified-prefix section 2 already isolates.

## 8. What this does and does not do

- **Does.** Gives r4 and r7 a proved width input, for two methods: the mean-value / Taylor step P1
  uses (Route A, corrected) and the interval-Picard fixed point (Route B, self-contained). Removes
  the false H-width and repairs the order-`p` selection with a uniform analyticity radius.
- **Does not.** It does not decide P2 equality or P3 clearance: `CERT` supplies an enclosure of the
  crossing state, never an exact state, so it cannot prove equality at the critical speed. It does
  not reach later legs (a rational start whose last leg comes after a return). It does not bound
  runtime and gives no effective size for `p`, `h`, `eps`, or `N`. It does not supply the constants
  `L`, `C`, `Lambda`, `G_1`, `c`, `c''`, `c'''` numerically; it shows they exist and are finite
  (J2, J3, J4).
- **H16.** Not used and not needed: the finite prefix is pure ODE on the floor region, independent
  of the section family. Any outside-H theorem that needs P2 or P3 still needs them; that
  dependency is the H fleet's.

## 9. Checks

`uv run chemlean three_bodies/leaves/b4-p-parabolic-a3-prefix-completeness.chem.py`:
`not finished (25 theorems; resting 7 on sorry, 17 on assumptions)`. The 17 on assumptions are the
`with given` hypotheses of the arithmetic lemmas, which is how a theorem with hypotheses is
reported; one lemma (`the_interval_newton_width_halves_at_every_step`) rests on nothing.

`--sorries` lists exactly the seven named below, each written out above or in r2-g10:

1. `the_picard_inclusion_on_a_box` (Lemma C, section 3; residual r3).
2. `the_interval_extension_width_bound` (Lemma D(ii), section 3).
3. `the_interval_value_contains_the_range` (Lemma D(i), section 3).
4. `the_interval_newton_isolates_the_root` (Lemma E, section 3; residual r6).
5. `the_corrected_taylor_step_recursion` (Route A's one-step recursion, r2-g10 Theorem 4; J5).
6. `the_taylor_remainder_decays_with_order` (Lemma B, the order-`p` repair).
7. `the_exponential_domination` (`1 + x <= exp x`).

No `sorry` is a method hypothesis of the H-width kind: every one is a named textbook fact about
ODE, interval analysis, or analyticity. The `sorry` count rose from six to seven because the
previous pass's single (false) H-width hypothesis is replaced by the corrected recursion plus the
analyticity radius it needs; the set of *assumptions on the method* did not grow. No floats; no
chemlean or other leaf edited; no commit made.
