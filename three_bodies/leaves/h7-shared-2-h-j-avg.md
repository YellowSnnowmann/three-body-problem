# h7-shared-2-h-j-avg: the per-circuit bracket `J` has zero `lam_0`-average (synthesis)

Shared join **H-J-AVG** (formerly shared join 37). This file synthesizes the strongest sound
attempt from the three independent attempts
[a1](h7-shared-2-h-j-avg-a1.md), [a2](h7-shared-2-h-j-avg-a2.md) and
[a3](h7-shared-2-h-j-avg-a3.md), and the prior [h6-shared-join-37](h6-shared-join-37-h-j-avg.md)
with its review. It proves the exact statement as the task gives it:

    int_0^{2 pi} cos 2(lam_0 + A) dlam_0 = 0   and   int_0^{2 pi} cos 2 lam_0 dlam_0 = 0,
    so avg J = 0; if every increment >= 0 then the average >= 0, so a negative average
    forces a negative increment.

The consumer is
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md),
section 7, equation (7.1), and its two program theorems
`the_average_increment_is_p2_Lambda_s_plus_error` and
`a_negative_average_forces_a_negative_increment`.

Program: [h7-shared-2-h-j-avg.chem.py](h7-shared-2-h-j-avg.chem.py).
`uv run chemlean` on it: `ok (16 theorems; resting 8 on assumptions)`, the eight assumptions
being the explicit `given(...)` antecedents of eight implications.
`uv run chemlean --sorries` prints no sorry line (exit 0). `uv run ruff check` and
`uv run ruff format --check` on the program: clean.

**Status: proved; `strict_closed = false`.** Every case of the statement is proved below: every
real advance `A`, every real pair of coefficients, both signs of the average, the degenerate
advance `A` in `pi Z`, and the two-section case where the coefficients differ. There is **no
`sorry`, no join made by reading, no open reduction, and no missing case**. What keeps it from
strict closure under [H-CLOSURE](H-CLOSURE.md) is the elementary-calculus base B1 to B3 of
Appendix B: standard facts about `cos` and the Riemann integral, stated, not machine-checked,
because chemlean has no integral. This is the same boundary recorded in
[SHARED-JOIN-AUDIT](SHARED-JOIN-AUDIT.md) for the analytic joins. No claim is weakened to fit it.
The precise residual is Section D.

## The shared statement

Fix a real advance `A` and real coefficients `c1`, `c0`. For real `lam`, set

    J(lam) = c1 cos 2(lam + A) - c0 cos 2 lam,
    avg h  = (1/(2 pi)) int_0^{2 pi} h(lam) dlam.

Here `lam` is the free inner phase `lam_0`; `A` is the circuit advance; `c1`, `c0` are the
section coefficients. In the consumer `c1 = (nu K/(4 pi gamma)) W_1^3` and
`c0 = (nu K/(4 pi gamma)) W_0^3`, both constant in `lam_0` at fixed slow data. The single
coefficient `C0` of the task is the case `c1 = c0 = C0`; the two-coefficient form is a
strengthening, not a weakening.

**SS (the zero mean and the sign rule).**

1. **Base cosine.** `int_0^{2 pi} cos 2 lam dlam = 0`, hence `avg cos 2 lam = 0`.
2. **Shifted cosine, every `A`.** For every real `A`,
   `int_0^{2 pi} cos 2(lam + A) dlam = 0`, hence `avg cos 2(lam + A) = 0`. Nothing is assumed
   about `A`, including `A` in `pi Z`.
3. **Zero bracket mean.** For all real `A`, `c1`, `c0`, `avg J = c1 * 0 - c0 * 0 = 0`. The
   coefficients may differ, be zero, or have either sign.
4. **Monotonicity and contrapositive.** Let `g` be Riemann-integrable on `[0, 2 pi]`. If
   `g(lam) >= 0` for every `lam`, then `avg g >= 0`; hence if `avg g < 0`, some `lam` has
   `g(lam) < 0`. Mirror: if `g(lam) <= 0` for every `lam`, then `avg g <= 0`; hence if
   `avg g > 0`, some `lam` has `g(lam) > 0`.
5. **Consumer form.** Let `p > 0`, `Lambda > 0`, `M > 0`, `s` real, and let `eps` be
   Riemann-integrable with `|eps(lam)| <= M p^3`. Put

       g(lam) = p^2 (Lambda s + J(lam)) + eps(lam),      e0 = avg eps.

   Then `avg g = p^2 Lambda s + e0` and `|e0| <= M p^3`. If `Lambda s < -M p` then `avg g < 0`,
   so some `lam` has `g(lam) < 0`; if `Lambda s > M p` then `avg g > 0`, so some `lam` has
   `g(lam) > 0`.

No case is dropped: `A` is every real number, the coefficients are every real pair, and both
signs of the average are treated. Nothing is weakened: SS3 is an exact zero, and SS4 is the
integral statement, not a finite sample.

**Scope hypotheses, named rather than hidden.** Two hypotheses are part of the setup, not
conclusions, and both are the consumer's own inputs. (a) `A` must not depend on `lam_0`; this is
the consumer's J-NFLAM (the advance is a function of the slow data alone). (b) `c1`, `c0` must
not depend on `lam_0`; the consumer's `W = 1 + X` is slow, so its value at each section is
constant in `lam_0`, and the drift of `W` across a circuit is inside the consumer's `eps`.
Section 2 shows exactly what fails if either is dropped. SS1 to SS5 are stated for fixed real
parameters and do not assert J-NFLAM; only the application uses it.

## 1. Sources actually read

* [h4-k4-cnew-physical-per-circuit-impossible.md](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read**, sections 2 and 3 (equations (2.1), (2.2), (2.3)), section 7 (equation (7.1) and the
  two sentences after it), section 8 (telescoping), and the joins list (J-NFLAM, J-TRIG). This
  is the consumer and the task source ("section 7").
* [h4-k4-cnew-physical-per-circuit-impossible.chem.py](h4-k4-cnew-physical-per-circuit-impossible.chem.py):
  **read in full**, in particular `the_average_increment_is_p2_Lambda_s_plus_error` and
  `a_negative_average_forces_a_negative_increment`, to check the instances.
* [h7-shared-2-h-j-avg-a1.md](h7-shared-2-h-j-avg-a1.md),
  [a2](h7-shared-2-h-j-avg-a2.md), [a3](h7-shared-2-h-j-avg-a3.md) and their programs: **read in
  full**. Every proof step was re-derived; no error was found in any of the three. Their three
  routes (antiderivative/FTC, half-turn pairing with translation invariance, quarter-turn
  pairing) agree, and this synthesis combines them.
* [h6-shared-join-37-h-j-avg.md](h6-shared-join-37-h-j-avg.md) and
  [its program](h6-shared-join-37-h-j-avg.chem.py): **read in full**. The prior proof and the
  recorded review verdict: mathematics sound, the sole bar to strict closure the unproved
  analysis base. No mathematical error found, and no strict-closure overclaim is repeated here.
* [H-CLOSURE.md](H-CLOSURE.md) and [SHARED-JOIN-AUDIT.md](SHARED-JOIN-AUDIT.md): **read**, the
  strict closure rule. H-J-AVG is not among the eight independently strict joins, whose scopes
  are finite algebra and mechanical micro-obligations; an analytic base is not counted as strict.
* chemlean `docs/specs/language.md`: **read**, the entries for `@theorem`, `@main`, `unknown`,
  `given`, `show`, `turn`, before writing the program.

No paper or textbook is quoted. No float run is used as evidence. Note 183 was not read for this
file; the coefficient comes from the consumer's (2.2) and (2.3), not from a note.

## 2. Joins made by reading (none), and hypotheses that cannot be dropped

No assertion of another leaf or note is a premise. The inputs are the definitions of `J` and of
the average, the two scope hypotheses above, and the base B1 to B3 of Appendix B, stated here and
read from nowhere. In particular the consumer's two program theorems are not used: their finite
cases are reproved in Section 6, and their integral passage is Appendix A.

Two dropped-hypothesis readings are **false**, and naming them shows why the setup is what it
is. Neither is a counterexample to the join.

* **E1, `A` depends on `lam_0`.** Take `A(lam_0) = -lam_0 + pi/2`. Then `2(lam_0 + A) = pi`, the
  integrand is `cos pi = -1`, and the integral is `-2 pi != 0`. So SS2 needs `A` fixed in
  `lam_0`; that is J-NFLAM.
* **E2, a coefficient depends on `lam_0`.** Take `A = pi/4`, `c1 = 1`, `c0(lam_0) = cos 2 lam_0`.
  Then `cos 2(lam_0 + A) = -sin 2 lam_0` and
  `J = -sin 2 lam_0 - cos^2 2 lam_0 = -sin 2 lam_0 - (1 + cos 4 lam_0)/2`, whose average is
  `-1/2 != 0`. So SS3 needs the coefficients fixed in `lam_0`. The consumer's `W` is slow.
* **E3, the average replaced by a sample.** At `A = 0`, `lam_0 = 0` gives `cos 0 = 1 != 0`. A
  finite grid can vanish by symmetry, but no finite sample is the integral. The proof is
  analytic; the program's grid checks are shadows only.
* **E4, `A` in `pi Z`.** No failure: `cos 2(lam_0 + A) = cos 2 lam_0` exactly, so both integrals
  are SS1. The degenerate advance is included, not excluded.
* **E5, coefficients zero or of either sign.** No failure: SS3 is linear and uses no sign.
* **E6, `g` discontinuous at a point.** No failure: Riemann integrability suffices for SS4; a
  point value does not change the integral.

## A. The proof

Fix a real `A` and write `f(lam) = cos 2(lam + A)`. The main route is the quarter-turn pairing;
it uses no derivative, no antiderivative, no fundamental theorem, and no special value of `sin`
or `cos`.

### A.1 The pairing identities

For every real `x`, `cos(x + pi) = -cos x` and `cos(x + 2 pi) = cos x` (B1). Taking
`x = 2 lam + 2 A`,

    f(lam + pi/2) = cos(2 lam + 2 A + pi) = -cos(2 lam + 2 A) = -f(lam),                     (A.1)
    f(lam + pi)   = cos(2 lam + 2 A + 2 pi) = f(lam).                                         (A.2)

Every real `A` satisfies these; no condition on `cos 2A` is used.

### A.2 Two pairs of quarters cancel

Put `I_j = int_{j pi/2}^{(j+1) pi/2} f(lam) dlam` for `j = 0, 1, 2, 3`. Each exists because `f`
is continuous, hence Riemann-integrable (B2). Translation invariance (B2) gives
`I_j = int_0^{pi/2} f(lam + j pi/2) dlam`, and (A.1), (A.2) give

    I0 = I0,   I1 = -I0,   I2 = I0,   I3 = -I0.

Linearity and additivity of the integral (B2), with the integral of the zero function equal to
`0` (B2), give

    I0 + I1 = int_0^{pi/2} [f(lam) + f(lam + pi/2)] dlam = int_0^{pi/2} 0 dlam = 0,
    I2 + I3 = int_0^{pi/2} [f(lam + pi) + f(lam + 3 pi/2)] dlam = 0.

### A.3 The full turn

Additivity over adjacent intervals (B2):

    int_0^{2 pi} f(lam) dlam = I0 + I1 + I2 + I3 = (I0 + I1) + (I2 + I3) = 0.

Since `1/(2 pi) > 0`, `avg f = 0`. This proves SS2 for every real `A`; `A = 0` gives SS1.

### A.4 The zero mean of the bracket

By SS1 and SS2, `avg cos 2 lam = 0` and `avg cos 2(lam + A) = 0`. The average is linear (B2), so
for all real `c1`, `c0`,

    avg J = c1 avg cos 2(lam + A) - c0 avg cos 2 lam = c1 * 0 - c0 * 0 = 0.

This proves SS3, with no sign hypothesis and no requirement `c1 = c0`. The degenerate advance
`A` in `pi Z` is included: there `f = +-cos 2 lam`, whose mean is zero by SS1.

### A.5 Monotonicity and its contrapositive

Let `g` be Riemann-integrable on `[0, 2 pi]` with `g(lam) >= 0` for every `lam`. Two independent
readings of the same fact (B2 monotonicity):

* **Riemann sums.** Every tagged Riemann sum `sum_j g(xi_j)(lam_j - lam_{j-1})` has nonnegative
  terms, so every sum is `>= 0`; the integral is their limit, and a limit of numbers `>= 0` is
  `>= 0`.
* **Darboux sums.** For a partition `P`, every lower summand `m_i = inf g >= 0` and every length
  `> 0`, so `L(P, g) >= 0`; the lower integral is `sup_P L(P, g) >= 0` by order completeness
  (B3), and for a Riemann-integrable `g` the integral equals the lower integral (B2).

Either way `int_0^{2 pi} g >= 0`, and `1/(2 pi) > 0` gives `avg g >= 0`. **Contrapositive:**
if `avg g < 0` and `g >= 0` everywhere, then `avg g >= 0`, a contradiction; for real numbers
`g(lam) >= 0` fails exactly when `g(lam) < 0`, so some `lam` has `g(lam) < 0`. The mirror applies
the argument to `-g`: `g <= 0` everywhere gives `avg(-g) >= 0`, so `avg g <= 0`, and `avg g > 0`
gives a point with `g > 0`. This proves SS4 for every integrable `g`, continuous or not. No
extreme-value theorem is used.

### A.6 The consumer's instance

Take `g(lam_0) = D0 v_old(lam_0)` at fixed slow data, with the consumer's decomposition (2.3),

    g(lam) = p^2 (Lambda s + J(lam)) + eps(lam),     |eps(lam)| <= M p^3,

and `J` the SS bracket with the consumer's coefficients. By SS3, `avg J = 0`; by linearity (B2),
with `e0 = avg eps`,

    avg g = p^2 Lambda s + p^2 avg J + e0 = p^2 Lambda s + e0.

The pointwise bound gives `|e0| <= M p^3` by SS4 applied to `M p^3 +- eps >= 0`. If
`Lambda s < -M p`, then, since `p > 0`,

    avg g = p^2 Lambda s + e0 <= p^2 Lambda s + M p^3 = p^2 (Lambda s + M p) < 0,

so SS4 gives a `lam_0` with `g(lam_0) < 0`: `v_old` is not per-circuit monotone increasing
there. If `Lambda s > M p`, then `avg g >= p^2 (Lambda s - M p) > 0`, and the mirror gives a
`lam_0` with `g(lam_0) > 0`: not per-circuit monotone decreasing. This is exactly the consumer's
section 7 conclusion, including `A` in `pi Z`. Only SS3 and SS4 are supplied; the consumer's
`p^2 Lambda s`, its `M p^3` bound, its `e0 = avg eps` and its J-NFLAM remain its own.

### A.7 Independent cross-checks of the zero mean

Three other routes agree with A.2 and A.3, so the result does not rest on one chain of algebra.

* **Antiderivative and the fundamental theorem (the h6/a1 route).** By the chain rule (B3) and
  `(sin)' = cos`, `(cos)' = -sin` (B1),
  `d/dlam [(1/2) sin(2 lam + X)] = cos(2 lam + X)`. Then, for every real `A`, the fundamental
  theorem (B2) with `X = 2 A` gives

      int_0^{2 pi} cos 2(lam + A) dlam = [ (1/2) sin(2 lam + 2 A) ]_0^{2 pi}
          = (1/2)( sin(4 pi + 2 A) - sin(2 A) ) = (1/2)( sin(2 A) - sin(2 A) ) = 0,

  using `sin(4 pi + 2 A) = sin(2 A)` by the period `2 pi` (B1). The program checks the exact
  endpoints `sin 0 = sin 2 pi = sin 4 pi = 0`, `cos 0 = cos 2 pi = cos 4 pi = 1`.
* **Difference of cosines (the a1 A.6 route).** The product-to-sum identity (B1) gives
  `cos 2(lam + A) - cos 2 lam = -2 sin(2 lam + A) sin A`. Its average is
  `-2 sin A * avg sin(2 lam + A)`, and the sine mean is zero by `sin x = cos(x - pi/2)` (B1)
  applied to SS2. For `A` not in `pi Z` the bracket is a nonzero multiple of a pure sine; for `A`
  in `pi Z`, `sin A = 0` and the bracket vanishes identically.
* **Half-turn pairing with translation invariance (the a2 route).** With
  `I(theta) = int_theta^{theta + 2 pi} cos v dv`, splitting at `theta + pi` and substituting
  `v = u + pi` gives `I(theta) = -I(theta) = 0`; substituting `u = 2 lam + 2 A` in the shifted
  integral splits it into two such intervals, giving SS2 and SS1 again.

### A.8 The finite shadow in the program

At the four phases `lam = j pi/4` (`j = 0, 1, 2, 3`), `2 lam` runs over `0, pi/2, pi, 3 pi/2`
and, by the addition formula (B1), `cos 2(lam + A) = cos 2A cos 2 lam - sin 2A sin 2 lam` takes
the four values `cos 2A, -sin 2A, -cos 2A, sin 2A`, whose sum is zero for every `A`. The
program checks the four exact pairs `(cos 2 lam, sin 2 lam)` and this cancellation for every `A`
through symbolic `c = cos 2A`, `s = sin 2A`. This is the finite shadow of A.1; the integral step
is A.2 and A.3, not the four-point sum.

## B. The elementary-calculus base

These three facts are the whole analytic input; they are stated here, not read from any leaf,
note or paper.

* **B1 (the cosine).** `cos : R -> R` satisfies `cos(x + pi) = -cos x`, `cos(x + 2 pi) = cos x`,
  and the addition formula `cos(x + y) = cos x cos y - sin x sin y`; also `sin x = cos(x - pi/2)`
  and the product-to-sum identity `cos X - cos Y = -2 sin((X+Y)/2) sin((X-Y)/2)`. Equivalently,
  the usual power-series facts. Only the first two are used in Appendix A.1 to A.4; the rest
  support the cross-checks and the finite shadow.
* **B2 (the Riemann integral on a closed interval).** For a continuous, or more generally a
  Riemann-integrable, real function on `[a, b]`: the integral exists; it is additive over
  adjacent intervals; it is invariant under translating the interval; it is linear; it is
  monotone; the integral of the zero function is `0`; a Riemann-integrable function is bounded;
  it equals its lower Darboux integral; and the fundamental theorem holds for a `C^1` primitive
  (used only in the cross-check A.7).
* **B3 (order completeness and the chain rule).** A supremum of a nonempty bounded-above set of
  reals exists, and a supremum of numbers all `>= 0` is `>= 0`; for differentiable `F` and
  affine `u(lam) = a lam + b`, `d/dlam F(u(lam)) = a F'(u(lam))` (used only in A.7).

There is no other input. The pairing is exact; the program rechecks its finite shadow at exact
rational turns. The existence, translation invariance, linearity, monotonicity and Darboux
description of the Riemann integral, order completeness, and the fundamental theorem are
classical analysis, stated here and not machine-checked; that is the one reason the file is not
strictly closed under H-CLOSURE.

## C. The consumer, and its two program theorems

The task lists one consumer,
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md). A
search of the leaves found no other file that uses H-J-AVG; the sibling `h7-shared-*` files are
other joins (H-J-BAND, H-J-EXPONENT, H-J-IVT, H-J-SADDLE, H-J-SIGN-ORIENT), not consumers.

* **Section 7, equation (7.1), with sections 2 and 3.** At a section of the true flow and fixed
  slow data the consumer writes (2.2), (2.3) as above, and defines
  `avg_{lam_0} D0 v_old = p^2 Lambda s + e0`, `|e0| <= M p^3`. This file supplies the exact
  `avg J = 0` and the sign rule SS4; the rest is the consumer's own input. The conclusion holds
  on both `Lambda s < -M p` and `Lambda s > M p`, and on the degenerate locus `A` in `pi Z`.
* **The consumer's program.** `the_average_increment_is_p2_Lambda_s_plus_error` assumes `p > 0`,
  `Lambda > 0`, `M > 0`, `Lambda s < -(M p)`, `e0 <= M p^3` and concludes `p^2 Lambda s + e0 < 0`.
  It checks the sign of the stated average, not the zero mean of `J`; that missing step is SS3.
  `a_negative_average_forces_a_negative_increment` assumes `a >= 0`, `b >= 0` and concludes
  `(a + b)/2 >= 0`, the two-term finite case; SS4 is its passage to the `lam_0`-average. Both
  finite cases are reproved in this file's program, not taken from the consumer.

## D. What the program checks

[h7-shared-2-h-j-avg.chem.py](h7-shared-2-h-j-avg.chem.py) is exact throughout: no float, no
`sorry`, no new read join, no chemlean edit. Its sixteen theorems check:

* `the_full_turn_endpoint_values`: the exact endpoints of the antiderivative cross-check A.7;
* `the_quarter_turn_shift_negates_the_cosine`: (A.1) at rational phases and advances via `turn`;
* `the_four_quarter_values_add_to_zero` and
  `the_degenerate_advance_still_has_zero_quarter_sum`: the four quarter values sum to zero,
  including `A = 0` and `A = pi/2`;
* `the_quarter_turn_cosines_and_sines_are_exact`: the four exact `(cos 2 lam, sin 2 lam)` pairs;
* `the_four_quarter_values_cancel_for_every_advance`: the symbolic `c, s` cancellation for
  every `A`;
* `two_cancelling_pairs_have_zero_mean`: the algebra of A.2;
* `the_two_zero_means_give_a_zero_bracket_mean`: SS3 for arbitrary `c0`, `c1`;
* `the_consumer_mean_is_p2_Lambda_s_plus_e0`: (7.1);
* `two_nonnegative_increments_have_a_nonnegative_mean`,
  `four_nonnegative_increments_have_a_nonnegative_mean` and
  `a_weighted_mean_of_nonnegative_increments_is_nonnegative`: the finite monotonicity of SS4,
  equal and unequal weights;
* `a_negative_mean_forces_a_negative_increment` and
  `a_positive_mean_forces_a_positive_increment`: the consumer's sign step and its mirror;
* `a_single_sample_of_the_shifted_cosine_is_not_its_mean` and
  `an_advance_that_tracks_the_phase_breaks_the_zero_mean`: cautions E3 and E1.

It does **not** check the integral `int_0^{2 pi} cos 2 lam dlam = 0` itself, the passage from a
finite sum to the integral, or the monotonicity of the integral: chemlean has no integral. Those
are Appendix A on base B. Every machine-checked step is a `show` on exact algebra or an exact
`turn` value. No new chemlean proof rule is needed or used.

## E. The precise residual to strict closure

The mathematical argument is complete and has no open step. The residual is exactly two items,
neither a `sorry`, neither a read join, neither an open reduction of the claim:

1. **The analysis base B1 to B3 is stated, not machine-checked.** chemlean has no integral, so
   the integral evaluations, the linearity, the monotonicity and the fundamental theorem cannot
   be checked there. The program checks the discrete shadows it can (endpoints, exact algebra,
   finite monotonicity); the analytic steps are Appendix A and B. Under
   [SHARED-JOIN-AUDIT](SHARED-JOIN-AUDIT.md), an explicit analysis base is not counted as strict,
   so `strict_closed = false`.
2. **This synthesis is not its own independent check.** It does recheck the three attempts and
   h6 line by line, and finding them sound is recorded in Section 1; but under H-CLOSURE the
   strict rule asks a second agent to check the final file as well. That recheck is owed.

No claim is weakened to fit either item: SS3 is an exact zero for every real `A` and coefficient
pair, and SS4 is the full integral statement. When a reviewer confirms Appendix A and the
consumer match, this join can be promoted in the registry; the code and the mathematics will not
change.
