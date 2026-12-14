# h6-shared-join-37-h-j-avg: the per-circuit bracket `J` has zero mean

Shared join **37** (an analytic rule: evaluation of two elementary cosine integrals, and
monotonicity of the integral, not a chemlean rule). It closes, once, the step that
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md)
section 7 reads in `the_average_increment_is_p2_Lambda_s_plus_error` and
`a_negative_average_forces_a_negative_increment`:

    int_0^{2 pi} cos 2(lam_0 + A) dlam_0 = 0,     int_0^{2 pi} cos 2 lam_0 dlam_0 = 0,
    hence  avg_{lam_0} J = 0;
    if every increment >= 0 then the average is >= 0, so a negative average forces a
    negative increment.

The consumer's program checks only the two-term finite case of the second sentence. This file
proves both sentences for every real advance `A` and every coefficient, gives the integral
evaluation, and proves the monotonicity step for the actual `lam_0`-average.

**Status: proved; not strictly closed for the tree's own analysis-base reason.** Every step of
Appendix A is written out; the only non-finite inputs are the four standard facts B1 to B4 of
Appendix B, which are the conventional elementary calculus of `sin`, `cos` and the Riemann
integral. There is no `sorry`, no open reduction, no float used as proof, and no new read join.
Under the tree's own strict rule ([H-CLOSURE](H-CLOSURE.md)) this is **not strict closure**: the
analysis base is stated, not machine-checked, and no independent second agent has checked this
file; that recheck is owed, as for every leaf. The join is no longer a read join.

Program [h6-shared-join-37-h-j-avg.chem.py](h6-shared-join-37-h-j-avg.chem.py):
`uv run chemlean` says `ok (8 theorems; resting 4 on assumptions)`; `uv run chemlean --sorries`
lists nothing; `uv run ruff check` and `uv run ruff format --check` both pass.

## The shared statement

Let `A` be a real number (in the consumer, the circuit advance, a function of the slow data alone)
and `C0` a real number (in the consumer `C0 = (nu K/(4 pi gamma)) W^3 > 0`). For real `lam`
define the per-circuit bracket

    J(lam) = C0 [ cos 2(lam + A) - cos 2 lam ].

For a real function `h` on one turn, write `avg h = (1/(2 pi)) int_0^{2 pi} h(lam) dlam`. This is
the average over the free inner phase `lam_0` at fixed slow data.

**SS (the zero mean and the sign rule).**

1. **The base cosine.** `int_0^{2 pi} cos 2 lam dlam = 0`.
2. **The base sine.** `int_0^{2 pi} sin 2 lam dlam = 0`.
3. **The shifted cosine, every `A`.** For every real `A`,
   `int_0^{2 pi} cos 2(lam + A) dlam = 0`; likewise `int_0^{2 pi} sin 2(lam + A) dlam = 0`.
4. **The zero mean.** For every real `A` and every real `C0`, `avg J = 0`. In particular this
   holds at every advance, including the degenerate `A` in `pi Z`, and for every sign of `C0`.
5. **Monotonicity, and its contrapositive.** Let `g` be Riemann-integrable on `[0, 2 pi]`. If
   `g(lam) >= 0` for every `lam`, then `avg g >= 0`. Hence, if `avg g < 0`, there is a `lam` with
   `g(lam) < 0`. The mirror also holds: if `g(lam) <= 0` for every `lam` then `avg g <= 0`, so
   `avg g > 0` gives a `lam` with `g(lam) > 0`.
6. **The consumer's form.** Let `p > 0`, `Lambda > 0`, `M > 0`, `s` real, and let `eps` be
   Riemann-integrable with average `e0` and `|e0| <= M p^3`. Put

       g(lam) = p^2 (Lambda s + J(lam)) + eps(lam).

   Then `avg g = p^2 Lambda s + e0`. If `Lambda s < -M p` then `avg g < 0`, so some `lam` has
   `g(lam) < 0`; if `Lambda s > M p` then `avg g > 0`, so some `lam` has `g(lam) > 0`.

No case is dropped: `A` is arbitrary, `C0` is arbitrary, and both signs of the average are
treated. Nothing is weakened: SS4 is an exact zero, not a bound, and SS5 is the integral
statement, not a finite sample.

## Consumer

The task lists one consumer,
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md)
(program `h4-k4-cnew-physical-per-circuit-impossible.chem.py`).

* **Section 7, equation (7.1), and section 2, equation (2.3).** The consumer writes, at a section
  of the true flow and at fixed slow data,

      D0 v_old = p^2 (Lambda s + J) + eps,          |eps| <= M p^3,                          (2.3)
      J = (nu K/(4 pi gamma)) W^3 [cos 2 lam_1 - cos 2 lam_0],   W = 1 + X,                  (2.2)

  with `lam_1 = lam_0 + A` (section 4, from `lam_1 = lam_0 + A(slow)`). So `J` is exactly the SS
  bracket with `C0 = (nu K/(4 pi gamma)) W^3`. This is positive (section 3 says `C0 > 0`), but
  SS4 does not use the sign. In the consumer's notation `B = cos 2(lam_0 + A) - cos 2 lam_0`, so
  `J = C0 B`, the same `J`.

  SS3 gives `avg cos 2(lam_0 + A) = 0` and SS1 gives `avg cos 2 lam_0 = 0`; by SS4,
  `avg J = C0 (0 - 0) = 0` exactly. At fixed slow data `C0 = (nu K/(4 pi gamma))(1 + X)^3` does
  not depend on `lam_0` (`X` is slow), so it factors out of the average; the consumer's `(1 +
  O(p))` and the variation of `W` over a circuit are already inside its `eps`/`e0`. Hence the
  average of (2.3) is

      avg_{lam_0} D0 v_old = p^2 Lambda s + e0,      |e0| <= M p^3,                          (7.1)

  where `e0 = avg eps` and `|e0| <= M p^3` is the consumer's own bound on its residual. **The
  `p^2 Lambda s` term and the `e0` bound are the consumer's input, not part of this join; the
  zero from `avg J` is exact and contributes no error.**

  If `Lambda s < -M p`, then `avg D0 v_old <= p^2 Lambda s + M p^3 = p^2 (Lambda s + M p) < 0`.
  SS5 then gives a `lam_0` with `D0 v_old(lam_0) < 0`. So `v_old` is not per-circuit monotone
  increasing there. Symmetrically, if `Lambda s > M p`, `avg D0 v_old >= p^2 (Lambda s - M p) >
  0`, and SS5 (mirror) gives a `lam_0` with `D0 v_old(lam_0) > 0`, so it is not per-circuit
  monotone decreasing there. This is exactly the consumer's conclusion in section 7, including
  the degenerate advance `A` in `pi Z` (SS4 does not need `cos 2A < 1`).

* **The consumer's program.** `the_average_increment_is_p2_Lambda_s_plus_error` assumes
  `p > 0`, `Lambda > 0`, `M > 0`, `Lambda s < -(M p)`, `e0 <= M p^3` and concludes
  `p^2 Lambda s + e0 < 0`. It checks the sign of the stated average; it does not derive the zero
  mean of `J`, and its docstring records that the average of `J` vanishes. That missing step is
  SS4. `a_negative_average_forces_a_negative_increment` assumes `a >= 0`, `b >= 0` and concludes
  `(a + b)/2 >= 0`: the two-term finite case. SS5 is its passage to the `lam_0`-average, which
  the consumer's prose explicitly names ("the passage from a finite sum to the `lam_0`-average is
  the monotonicity of the integral"). The program's finite cases are reproved in section C, not
  taken from it.

No other consumer is listed. The SS statement covers every quantity the consumer uses: `A`
arbitrary, `C0 = (nu K/(4 pi gamma)) W^3`, `lam_0` free over one turn, and both signs of the
average.

## Sources actually read

* [h4-k4-cnew-physical-per-circuit-impossible.md](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read**, sections 2 and 3 (equations (2.2), (2.3), (3.1) to (3.3)), section 7 (equation (7.1)
  and the two sentences after it), and the joins list (the J-NFLAM and J-TRIG entries, lines 107
  to 122). This is the task source ("section 7") and the consumer.
* [h4-k4-cnew-physical-per-circuit-impossible.chem.py](h4-k4-cnew-physical-per-circuit-impossible.chem.py):
  **read in full**, in particular `the_average_increment_is_p2_Lambda_s_plus_error`,
  `a_negative_average_forces_a_negative_increment`, and the docstrings of
  `the_per_circuit_increment_of_v_old_takes_both_signs` and
  `the_leading_coefficient_is_nu_K_over_four_pi_gamma`, to check the instances.
* [r2-g5-source-ledger.md](r2-g5-source-ledger.md): **read**, section 6 (the derivation of (6.2),
  the same `J`) and section 7 (what remains). It records the same bracket and the same
  telescope; it does not prove the average, and nothing here rests on it.
* [H-CLOSURE.md](H-CLOSURE.md): **read**, the strict closure rule, to state the status honestly.
* chemlean's `docs/specs/language.md` and `docs/specs/every-case.md`: **read**, before writing
  the program, for `unknown`, `given`, `show`, `theorem`, `turn`, `@main`.

No paper or textbook is quoted. No float run is used as evidence. Note 183 and the other H notes
were **not** read for this join and nothing here rests on them; the coefficient `C0` comes from
the consumer's equations (2.2) and (2.3), not from a note.

## Joins made by reading (none)

No assertion of another leaf or note is a premise. The inputs are the definition of `J` and of
the average, which are the statement being proved, and the elementary calculus base B1 to B4 of
Appendix B. That base is stated here, not read from any leaf or note, so it is not a read join
in the tree's sense (compare [h6-shared-join-10-h-action-angle-generator]
(h6-shared-join-10-h-action-angle-generator.md), which states its analysis base the same way). In
particular, the consumer's `the_average_increment_is_p2_Lambda_s_plus_error` and
`a_negative_average_forces_a_negative_increment` are not used: their finite cases are reproved in
section C, and their integral passage is Appendix A.5.

## A. The proof

### A.1 The antiderivatives

Fix real `X` and put `u(lam) = 2 lam + X`. By the chain rule,

    d/dlam [ (1/2) sin(2 lam + X) ] = (1/2) cos(2 lam + X) * 2 = cos(2 lam + X),
    d/dlam [ -(1/2) cos(2 lam + X) ] = -(1/2) (-sin(2 lam + X)) * 2 = sin(2 lam + X).

These use only `(sin)' = cos`, `(cos)' = -sin` and the derivative of a linear function, all in
B1 and B3. The identities hold for every real `X`, in particular for `X = 0` and `X = 2 A`.

### A.2 The two base integrals, and the shifted one

By the fundamental theorem B4 applied to the antiderivative of A.1 with `X = 0`:

    int_0^{2 pi} cos 2 lam dlam = [ (1/2) sin 2 lam ]_0^{2 pi}
                                 = (1/2) ( sin 4 pi - sin 0 ) = (1/2)(0 - 0) = 0,
    int_0^{2 pi} sin 2 lam dlam = [ -(1/2) cos 2 lam ]_0^{2 pi}
                                 = -(1/2) ( cos 4 pi - cos 0 ) = -(1/2)(1 - 1) = 0.

The values `sin 0 = 0`, `sin 4 pi = 0`, `cos 0 = 1`, `cos 4 pi = 1` are B2: `4 pi = 0 + 2(2 pi)`
and `sin`, `cos` have period `2 pi`. This proves SS1 and SS2.

For every real `A`, apply B4 to the antiderivative of A.1 with `X = 2 A`:

    int_0^{2 pi} cos 2(lam + A) dlam = [ (1/2) sin(2 lam + 2 A) ]_0^{2 pi}
        = (1/2) ( sin(4 pi + 2 A) - sin(2 A) ) = (1/2) ( sin(2 A) - sin(2 A) ) = 0,

because `4 pi + 2 A = 2 A + 2(2 pi)` and `sin` has period `2 pi`. The same computation with the
sine antiderivative gives `int_0^{2 pi} sin 2(lam + A) dlam = 0`. This proves SS3 for every real
`A`, with no case distinction.

**A second derivation of SS3, by linearity.** The addition formula (B1)

    cos 2(lam + A) = cos 2 lam cos 2 A - sin 2 lam sin 2 A

and linearity of the integral (B4) give

    int_0^{2 pi} cos 2(lam + A) dlam = cos 2 A * int_0^{2 pi} cos 2 lam dlam
                                      - sin 2 A * int_0^{2 pi} sin 2 lam dlam = 0,

using SS1 and SS2. This route does not evaluate a sine at `4 pi + 2 A`; it agrees with the direct
route. Both are shown; neither is a new input.

### A.3 The zero mean of `J`

By SS3, `avg cos 2(lam + A) = (1/(2 pi)) * 0 = 0`; by SS1, `avg cos 2 lam = 0`. The average is
linear (B4), so

    avg J = C0 [ avg cos 2(lam + A) - avg cos 2 lam ] = C0 (0 - 0) = 0

for every real `C0`, including `C0 = 0` and either sign. This proves SS4. No hypothesis on `A`
is used: `A` in `pi Z` (the degenerate advance) is included, and `cos 2A < 1` is not needed.

### A.4 Monotonicity and its contrapositive

Let `g` be Riemann-integrable on `[0, 2 pi]` and suppose `g(lam) >= 0` for every `lam`. Every
Riemann sum `sum_j g(xi_j) (lam_j - lam_{j-1})` has nonnegative terms (each `g(xi_j) >= 0` and
each length `lam_j - lam_{j-1} > 0`), so every Riemann sum is `>= 0`. The integral is the limit
of such sums (B4), and a limit of numbers `>= 0` is `>= 0`, so `int_0^{2 pi} g >= 0`. Since
`1/(2 pi) > 0`, also `avg g >= 0`. This is the monotonicity of the integral. It holds term by
term; no continuity beyond integrability and no extreme-value theorem is used.

**Contrapositive.** Suppose `avg g < 0`. If `g(lam) >= 0` for every `lam`, the previous paragraph
would give `avg g >= 0`, a contradiction. For real numbers, `g(lam) >= 0` is false exactly when
`g(lam) < 0`; hence there is a `lam` with `g(lam) < 0`. This proves SS5. The mirror statement is
the same argument applied to `-g`: `-g >= 0` gives `avg(-g) = -avg g >= 0`, so `g <= 0`
everywhere gives `avg g <= 0`, and `avg g > 0` gives a point with `g > 0`.

No case is lost: the argument covers every integrable `g`, positive, negative, or of either
sign at different points. It does not assume `g` is continuous, only that its integral exists and
is monotone, which B4 supplies for Riemann-integrable `g`.

### A.5 The consumer's instance

Take `g(lam_0) = D0 v_old(lam_0)` at fixed slow data, with the consumer's decomposition (2.3):

    g(lam) = p^2 (Lambda s + J(lam)) + eps(lam),     |eps(lam)| <= M p^3,

and `J` the SS bracket with `C0 = (nu K/(4 pi gamma)) W^3`. By SS4, `avg J = 0`; by linearity
(B4) and the definition `e0 = avg eps`,

    avg g = p^2 Lambda s + p^2 avg J + e0 = p^2 Lambda s + e0.

The consumer's bound `|eps| <= M p^3` gives `|e0| <= M p^3` (the average of a function bounded by
`M p^3` is bounded by `M p^3`).

If `Lambda s < -M p`, then

    avg g = p^2 Lambda s + e0 <= p^2 Lambda s + M p^3 = p^2 (Lambda s + M p) < 0.

By SS5 there is a `lam_0` with `g(lam_0) < 0`, i.e. `D0 v_old(lam_0) < 0`. If `Lambda s > M p`,
then `avg g >= p^2 (Lambda s - M p) > 0`, and the mirror of SS5 gives a `lam_0` with
`g(lam_0) > 0`. This is the consumer's section 7 conclusion. It uses SS4 (the exact zero mean)
and SS5 (the integral monotonicity); the consumer's `p^2 Lambda s`, its `M p^3` bound, and its
identification `e0 = avg eps` are its own inputs and are not changed here. The consumer's equation
(7.1) already defines the average, so `g` is integrable in its framework; SS5 applies to that `g`,
and its pointwise-to-average step is the only property of `g` used.

### A.6 A cross-check by translation invariance

Independent of the antiderivative evaluation, `f(lam) = cos 2(lam + A)` has period `pi`, hence
period `2 pi`, and B4's change of variables over a full period gives

    I := int_0^{2 pi} f(lam) dlam = int_0^{2 pi} f(lam + pi/2) dlam
       = int_0^{2 pi} cos(2 lam + pi + 2 A) dlam
       = -int_0^{2 pi} cos(2 lam + 2 A) dlam = -I,

using `cos(x + pi) = -cos x` (B1) and the periodicity of `f` in the first equality. Hence
`2 I = 0` and `I = 0`. This proves SS1 and SS3 again without evaluating `sin 4 pi`. It is a
check on the main route, not a replacement for it, and it uses the same base (change of variables
and periodicity, both B4/B2).

## B. The elementary-calculus base

These four facts are the whole analytic input. They are stated here in the form used, and are
not read from any leaf, note or paper.

* **B1 (the trigonometric functions).** `sin, cos : R -> R` are `C^1`, with `(sin)' = cos` and
  `(cos)' = -sin`; `sin 0 = 0`, `cos 0 = 1`; both have period `2 pi` (so `sin(x + 2 pi) = sin x`
  and `cos(x + 2 pi) = cos x`); and the addition formulas hold, in particular
  `cos(x + y) = cos x cos y - sin x sin y` and `cos(x + pi) = -cos x`. Equivalently, these are
  the usual power-series definitions and their standard consequences.
* **B2 (exact full-turn values).** `sin 0 = 0`, `cos 0 = 1`, and by the period `2 pi`,
  `sin 4 pi = sin 0 = 0`, `cos 4 pi = cos 0 = 1`. Likewise `sin 2 pi = 0`, `cos 2 pi = 1`.
* **B3 (chain rule).** For differentiable `F` and affine `u(lam) = a lam + b`, the derivative of
  `F(u(lam))` is `a F'(u(lam))`. Used only for `F = sin` and `F = cos` with `a = 2`.
* **B4 (the Riemann integral on a closed interval).** For a continuous, or more generally a
  Riemann-integrable, real function on `[a, b]`: the integral `int_a^b` exists; it is linear;
  it is monotone (`f <= g` pointwise gives `int f <= int g`); the fundamental theorem holds for a
  `C^1` primitive `F`, `int_a^b F' = F(b) - F(a)`; and it is invariant under a translation of the
  interval over a full period of the integrand (the change of variables used in A.6).

There is no other input. The derivative and antiderivative computations are exact and are
re-checked in the program as far as chemlean can (the endpoint values at exact turns). The
existence, linearity, monotonicity and fundamental theorem of the Riemann integral are classical
analysis, stated here and not machine-checked; that is the one reason the file is not strictly
closed under H-CLOSURE.

## C. What the program checks

[h6-shared-join-37-h-j-avg.chem.py](h6-shared-join-37-h-j-avg.chem.py) is exact throughout, no
float, no `sorry`, no new read join. It checks:

* `the_full_turn_endpoint_values`: `sin 0 = sin 2 pi = sin 4 pi = 0` and
  `cos 0 = cos 2 pi = cos 4 pi = 1`, as exact values of `turn`;
* `the_uniform_grid_cosine_sum_vanishes`: the uniform-grid shadow
  `sum_{k<N} cos(4 pi k/N) = 0` for `N = 3, 4, 5, 6, 8, 12` of SS1;
* `the_shifted_grid_cosine_sum_vanishes`: the shifted shadow
  `sum_{k<N} cos(4 pi k/N + 2A) = 0` for `N = 4, 8, 12` and rational advances `A = m pi/4`, of
  SS3 (the grid sums are exact spot checks, not the integral);
* `the_half_turn_negates_the_cosine`: `cos(x + pi) = -cos x` at exact turns, the identity of
  A.6;
* `the_average_of_J_is_C0_times_the_difference_of_the_means`: two zero means give `avg J = 0`
  for every `C0`, the exact algebra of SS4;
* `two_nonnegative_increments_have_a_nonnegative_average` and
  `four_nonnegative_increments_have_a_nonnegative_average`: the finite two- and four-term cases
  of SS5, the first being the consumer's own finite check, reproved here;
* `the_average_sign_forcing_collects_the_steps`: the combination at the consumer's level.

It does not check the integral `int_0^{2 pi} cos 2 lam dlam = 0` itself, the passage from a
finite sum to the integral, or the monotonicity of the integral: chemlean has no integral. Those
are Appendix A on base B4. The program says so in its header, and its header comment matches its
printed output. No new chemlean proof rule is needed or used: every machine-checked step is `show`
on exact algebra or on exact `turn` values, and chemlean is not edited.
