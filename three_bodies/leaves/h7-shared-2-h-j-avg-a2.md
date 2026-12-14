# h7-shared-2-h-j-avg-a2: the zero mean of `J`, independently rechecked

Shared join **H-J-AVG** (an analytic rule: two elementary cosine integrals and monotonicity of the
average, not a chemlean rule). This is independent attempt 2 of 3 for the last remaining shared
join. It re-derives, without reading any step from the first proof, the exact statement

    int_0^{2 pi} cos 2(lam_0 + A) dlam_0 = 0,     int_0^{2 pi} cos 2 lam_0 dlam_0 = 0,
    hence  avg_{lam_0} J = 0;
    if every increment >= 0 then the average is >= 0, so a negative average forces a
    negative increment.

The consumer is [h4-k4-cnew-physical-per-circuit-impossible]
(h4-k4-cnew-physical-per-circuit-impossible.md), section 7. The first proof is
[h6-shared-join-37-h-j-avg](h6-shared-join-37-h-j-avg.md); it was read, and no step is taken from
it here. The new proof below uses the half-turn pairing `cos(x + pi) = -cos x` and translation
invariance of the integral; it evaluates no antiderivative, no sine at `4 pi`, and uses no
derivative.

**Status: proved; not strictly closed, for the tree's own analysis-base reason.** Every step is
shown. There is no `sorry`, no join made only by reading, no open reduction, and no missing case.
An adversarial counterexample search (section 1) found no counterexample under the statement's
hypotheses; it did find exact counterexamples to two readings that drop a hypothesis, and those
hypotheses are the consumer's own inputs. The proof rests on the elementary-calculus base K1 to K5
of Appendix B, which chemlean cannot check (it has no integral). By [H-CLOSURE](H-CLOSURE.md) that
is the same bar the prior proof records, so `strict_closed = false`; the residual is that base,
not a missing argument.

Program [h7-shared-2-h-j-avg-a2.chem.py](h7-shared-2-h-j-avg-a2.chem.py): `uv run chemlean` says
`ok (7 theorems; resting 4 on assumptions)`; `uv run chemlean --sorries` lists no sorry;
`uv run ruff check` and `uv run ruff format --check` on it both pass. The "assumptions" are the
antecedents of four `with given(...)` implications, not unproved steps.

## The shared statement

Fix slow data. At that data let `A` be a real number, the circuit advance, and let `c_1`, `c_0` be
real numbers. For real `lam` put

    J(lam) = c_1 cos 2(lam + A) - c_0 cos 2 lam,
    avg h   = (1/(2 pi)) int_0^{2 pi} h(lam) dlam.

The two coefficients are allowed to differ: if the slow factor `W = 1 + X` is read at the two
sections of a circuit, the consumer's bracket has `c_1 = (nu K/(4 pi gamma)) W_1^3` and
`c_0 = (nu K/(4 pi gamma)) W_0^3`, both constant in `lam_0` at fixed slow data. The single
coefficient of the task is the case `c_1 = c_0 = C0`. Proving the two-coefficient form is a
strengthening, not a weakening.

**SS (the zero mean and the sign rule).**

1. **Shifted cosine.** For every real `A`, `int_0^{2 pi} cos 2(lam + A) dlam = 0`.
2. **Base cosine.** `int_0^{2 pi} cos 2 lam dlam = 0`.
3. **Shifted and base sine.** For every real `A`,
   `int_0^{2 pi} sin 2(lam + A) dlam = 0` and `int_0^{2 pi} sin 2 lam dlam = 0`.
4. **Zero mean.** For every real `A`, `c_1`, `c_0`, `avg J = 0`. In particular this holds for
   every advance including `A` in `pi Z`, and for every sign and size of the coefficients.
5. **Monotonicity and contrapositive.** Let `g` be Riemann-integrable on `[0, 2 pi]`. If
   `g(lam) >= 0` for every `lam`, then `avg g >= 0`. Hence if `avg g < 0` there is a `lam` with
   `g(lam) < 0`. Mirror: if `g(lam) <= 0` for every `lam` then `avg g <= 0`, so `avg g > 0` gives
   a `lam` with `g(lam) > 0`.
6. **Consumer's form.** Let `p > 0`, `Lambda > 0`, `M > 0`, `s` real, and let `eps` be
   Riemann-integrable with `|eps(lam)| <= M p^3` for every `lam`. Put

       g(lam) = p^2 (Lambda s + J(lam)) + eps(lam).

   Then `avg g = p^2 Lambda s + e0` with `|e0| <= M p^3`. If `Lambda s < -M p` then `avg g < 0`,
   so some `lam` has `g(lam) < 0`; if `Lambda s > M p` then `avg g > 0`, so some `lam` has
   `g(lam) > 0`.

No case is dropped: `A` is every real number, the coefficients are every real pair, and both signs
of the average are treated. Nothing is weakened: SS4 is an exact zero, and SS5 is the statement
about the integral, not about a finite sample.

## 1. Adversarial counterexample search

Before proving the statement, each hypothesis was tested for necessity. A counterexample to a
reading that drops a hypothesis is not a counterexample to the join; it names the hypothesis.

| Attempt | What is varied | Verdict |
|---|---|---|
| E1 | `A` depends on `lam_0` | **Counterexample.** Take `A(lam_0) = -lam_0 + pi/2`. Then `2(lam_0 + A) = pi`, so the integrand is `cos pi = -1` and the integral is `-2 pi != 0`. So SS1 needs `A` independent of `lam_0`. The consumer's advance is slow-data only (its J-NFLAM input), hence constant in `lam_0` at fixed slow data. |
| E2 | a coefficient depends on `lam_0` | **Counterexample.** Take `A = pi/4` and `c_0(lam_0) = cos 2 lam_0`, `c_1 = 1`. Then `J = cos 2 lam_0 [ -sin 2 lam_0 - cos 2 lam_0 ] = -(1/2) sin 4 lam_0 - (1/2)(1 + cos 4 lam_0)`, whose average is `-1/2 != 0`. So SS4 needs the coefficients constant in `lam_0`. The consumer's `W` values are slow, hence constant in `lam_0` at fixed slow data. |
| E3 | the average replaced by one sample | **Counterexample to the sample claim only.** At `A = 0`, the single sample `lam_0 = 0` gives `cos 0 = 1 != 0`. A finite grid can vanish by symmetry (see the program), but no finite sample is the integral. This is why the proof below is analytic, not a grid check. |
| E4 | `A` in `pi Z` | **No counterexample.** `cos 2(lam_0 + A) = cos 2 lam_0` exactly, so both integrals are SS2. The degenerate advance is included, not excluded. |
| E5 | either coefficient negative or zero | **No counterexample.** Linearity gives `avg J = c_1 * 0 - c_0 * 0 = 0` for every real pair. No sign hypothesis is used. |
| E6 | `g` discontinuous at a point | **No counterexample.** Riemann integrability is enough for SS5; continuity is not used. A point value does not change the integral, and if `g >= 0` everywhere the lower Darboux sums are still nonnegative. |
| E7 | average undefined (non-integrable `g`) | **Outside the statement.** The consumer's `g` is smooth at a section, so it is Riemann-integrable. SS5 states integrability as a hypothesis. |
| E8 | `A` complex | **Outside the statement.** The advance is real. For complex `A`, `cos 2(lam + A)` grows in the imaginary direction and the integral is not bounded as stated. |

No counterexample remains under the hypotheses of SS. E1 and E2 are the two hypotheses the proof
must name, and they are exactly the consumer's own inputs; E3 records why the machine-checked grid
identities cannot replace the integral.

## 2. The proof

### A.1 Lemma (half-turn pairing)

For every real `theta`,

    I(theta) := int_theta^{theta + 2 pi} cos v dv = 0.

*Proof.* Split the interval at `theta + pi` (additivity of the integral, K3):

    I(theta) = int_theta^{theta + pi} cos v dv + int_{theta + pi}^{theta + 2 pi} cos v dv.

In the second integral substitute `v = u + pi` (translation invariance, K1); the limits become
`u = theta` to `u = theta + pi`, so

    int_{theta + pi}^{theta + 2 pi} cos v dv = int_theta^{theta + pi} cos(u + pi) du
                                             = - int_theta^{theta + pi} cos u du,

using `cos(u + pi) = -cos u` (K2). The two terms cancel, so `I(theta) = 0`. This uses no
antiderivative, no fundamental theorem, and no value of sine or cosine at a special angle. QED.

### A.2 Corollary (shifted and base cosine)

For every real `A`, `int_0^{2 pi} cos 2(lam + A) dlam = 0`.

*Proof.* Substitute `u = 2 lam + 2 A` (K1); `dlam = du/2`, and the limits `lam = 0, 2 pi` become
`u = 2 A, 2 A + 4 pi`. Hence

    int_0^{2 pi} cos 2(lam + A) dlam = (1/2) int_{2 A}^{2 A + 4 pi} cos u du
        = (1/2) [ I(2 A) + I(2 A + 2 pi) ] = 0,

because the interval of length `4 pi` splits into two intervals of length `2 pi` and each has
integral zero by A.1. The base cosine is the case `A = 0`. This proves SS1 and SS2 for every real
`A`, with no case distinction. QED.

### A.3 Corollary (sine integrals)

For every real `A`, `int_0^{2 pi} sin 2(lam + A) dlam = 0`.

*Proof.* The identity `sin x = cos(x - pi/2)` (K2) gives
`sin 2(lam + A) = cos 2(lam + A - pi/4)`. Apply A.2 with advance `A - pi/4`. The case `A = 0`
gives `int_0^{2 pi} sin 2 lam dlam = 0`. This proves SS3. QED.

### A.4 Theorem (zero mean of `J`)

For all real `A`, `c_1`, `c_0`, `avg J = 0`.

*Proof.* The average is linear (K3): `avg(c_1 f - c_0 h) = c_1 avg f - c_0 avg h`. Take
`f(lam) = cos 2(lam + A)` and `h(lam) = cos 2 lam`. By A.2, `avg f = (1/(2 pi)) * 0 = 0`; by the
case `A = 0` of A.2, `avg h = 0`. Hence

    avg J = c_1 * 0 - c_0 * 0 = 0.

No hypothesis on `A` beyond reality is used: `A` in `pi Z` is included, and `cos 2A < 1` is not
needed. No hypothesis on the signs or sizes of `c_1`, `c_0` is used. This proves SS4. QED.

### A.5 Lemma (monotonicity of the integral)

Let `g` be Riemann-integrable on `[0, 2 pi]` and suppose `g(lam) >= 0` for every `lam`. Then
`int_0^{2 pi} g >= 0`, hence `avg g >= 0`.

*Proof.* A Riemann-integrable function on a compact interval is bounded (K3). For a partition
`P = {0 = t_0 < t_1 < ... < t_n = 2 pi}` let `m_i = inf g` on `[t_{i-1}, t_i]` and let
`L(P, g) = sum_i m_i (t_i - t_{i-1})` be the lower Darboux sum. Since `g >= 0` everywhere, every
`m_i >= 0`, and every length `t_i - t_{i-1} > 0`, so `L(P, g) >= 0`. The lower integral is
`int_- g = sup_P L(P, g)`, a supremum of numbers all `>= 0`, hence `int_- g >= 0` (completeness of
the reals, K5). For Riemann-integrable `g`, `int g = int_- g` (K3). Therefore `int g >= 0`, and
dividing by `2 pi > 0` gives `avg g >= 0`. This route uses Darboux sums, not a limit of tagged
Riemann sums. QED.

### A.6 Theorem (negative average forces a negative increment)

Let `g` be Riemann-integrable on `[0, 2 pi]`. If `avg g < 0`, there is a `lam` with `g(lam) < 0`.
If `avg g > 0`, there is a `lam` with `g(lam) > 0`.

*Proof.* Suppose `avg g < 0`. If `g(lam) >= 0` for every `lam`, A.5 would give `avg g >= 0`, a
contradiction. For real numbers, `g(lam) >= 0` fails exactly when `g(lam) < 0`; so some `lam` has
`g(lam) < 0`. For the mirror, apply the first part to `-g`: `avg(-g) = -avg g < 0`, so some `lam`
has `-g(lam) < 0`, that is `g(lam) > 0`. Equivalently, if `g(lam) <= 0` everywhere then A.5
applied to `-g` gives `avg g <= 0`. QED.

No continuity beyond integrability is used, and no extreme-value theorem.

### A.7 Corollary (the consumer's form)

With `g(lam) = p^2 (Lambda s + J(lam)) + eps(lam)` as in SS6, the average is

    avg g = p^2 Lambda s + p^2 avg J + avg eps = p^2 Lambda s + e0,

by linearity (K3) and A.4. Since `|eps(lam)| <= M p^3` for every `lam`, monotonicity of the
integral (K3) gives `-M p^3 <= eps(lam) <= M p^3` pointwise, hence

    -M p^3 <= e0 = avg eps <= M p^3,     so |e0| <= M p^3.

If `Lambda s < -M p`, then

    avg g = p^2 Lambda s + e0 <= p^2 Lambda s + M p^3 = p^2 (Lambda s + M p) < 0,

and A.6 gives a `lam` with `g(lam) < 0`. If `Lambda s > M p`, then

    avg g = p^2 Lambda s + e0 >= p^2 Lambda s - M p^3 = p^2 (Lambda s - M p) > 0,

and A.6 gives a `lam` with `g(lam) > 0`. This proves SS6. QED.

## 3. The consumer

The task lists one consumer,
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md), and
its program.

* **Section 7, equation (7.1), with sections 2 and 3.** At a section and fixed slow data the
  consumer writes (2.2), (2.3):

      J = (nu K/(4 pi gamma)) W^3 [cos 2 lam_1 - cos 2 lam_0],   lam_1 = lam_0 + A,
      D0 v_old = p^2 (Lambda s + J) + eps,        |eps| <= M p^3.

  `W = 1 + X` is slow, so its value at each of the two sections is a constant in `lam_0`. Thus
  `J` is the SS bracket with `c_1 = (nu K/(4 pi gamma)) W_1^3` and
  `c_0 = (nu K/(4 pi gamma)) W_0^3` (equal to one `C0` when the same `W` is used at both
  sections). A.4 gives `avg J = 0` exactly, with no sign condition on the coefficients.

  The `lam_0`-average of (2.3) is therefore

      avg D0 v_old = p^2 Lambda s + e0,     |e0| <= M p^3,

  which is (7.1). The `p^2 Lambda s` term and the bound on `eps` are the consumer's own inputs;
  this join supplies the exact zero from `avg J` and the sign rule. A.7 gives the section 7
  conclusion: on `Lambda s < -M p` some increment `D0 v_old` is negative (not per-circuit
  increasing), and on `Lambda s > M p` some increment is positive (not per-circuit decreasing).
  This includes the degenerate locus `A` in `pi Z`, where A.4 still gives zero.

* **The consumer's program.** `the_average_increment_is_p2_Lambda_s_plus_error` checks the sign of
  the stated average; `a_negative_average_forces_a_negative_increment` checks the two-term finite
  case. It does not derive `avg J = 0` and does not prove the integral monotonicity; those are
  A.4 and A.5 here. The finite two- and four-term cases are reproved in the companion program,
  not taken from the consumer.

No other consumer is listed, and no consumer statement is changed.

## 4. Sources actually read

* [h4-k4-cnew-physical-per-circuit-impossible.md](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read**, sections 2, 3 and 7 (equations (2.1), (2.2), (2.3), (7.1)), and the joins list
  (J-NFLAM, J-TRIG). This is the task source ("section 7") and the consumer.
* [h4-k4-cnew-physical-per-circuit-impossible.chem.py](h4-k4-cnew-physical-per-circuit-impossible.chem.py):
  **read**, `the_average_increment_is_p2_Lambda_s_plus_error`,
  `a_negative_average_forces_a_negative_increment`, and the docstrings naming the average step.
* [h6-shared-join-37-h-j-avg.md](h6-shared-join-37-h-j-avg.md) and its `.chem.py`: **read in
  full**, as the prior proof and review target. Its conclusion agrees with this file. Its route
  through antiderivatives and the fundamental theorem is different and is not used; its program's
  grid checks are not used as proof here.
* [SHARED-JOIN-AUDIT.md](SHARED-JOIN-AUDIT.md): **read**; join 37 is not in the strict list, so the
  recheck was still owed.
* [H-CLOSURE.md](H-CLOSURE.md): **read**, the strict closure rule, for the status.
* chemlean's `docs/specs/language.md`, the entries for `@theorem`, `turn`, `unknown`, `given`,
  `show`: **read** before writing the program.

No paper or textbook is quoted. No float run is used as evidence; the hand counterexamples E1 and
E2 are exact rational or exact-symbol identities, and the program works at exact rational turns.
Note 183 was not read for this file, and nothing here rests on it.

## 5. Joins made by reading (none)

No assertion of another leaf or note is a premise of the proof. The inputs are the definitions of
`J` and of the average, the hypothesis that `A` and the coefficients are constants in `lam_0` (part
of the statement's setup; E1, E2 show it cannot be dropped), and the elementary-calculus base K1
to K5 of Appendix B. That base is stated here, not read from any leaf or note, so it is not a read
join in the tree's sense (compare [h6-shared-join-37-h-j-avg](h6-shared-join-37-h-j-avg.md), which
states its base the same way). The consumer's J-NFLAM supplies the `lam_0`-independence of `A` in
the application; this file does not assert J-NFLAM and does not use any other leaf's statement. In
particular the consumer's two program theorems are not used.

## B. The elementary-calculus base

These five facts are the whole analytic input. They are stated here, not read from any leaf, note
or paper.

* **K1 (translation invariance).** For a Riemann-integrable `f` on `[a, b]` and real `c`,
  `int_a^b f(x + c) dx = int_{a+c}^{b+c} f(u) du`. Used in A.1 and A.2.
* **K2 (half-turn and phase identities).** For every real `x`, `cos(x + pi) = -cos x` and
  `sin x = cos(x - pi/2)`.
* **K3 (the Riemann integral on a compact interval).** The integral exists for continuous, hence
  for every Riemann-integrable, real function; it is additive over adjacent intervals, linear, and
  monotone (`f <= g` pointwise gives `int f <= int g`); a Riemann-integrable function is bounded;
  and its integral equals its lower Darboux integral (the supremum of the lower sums).
* **K4 (integrability of the integrands).** `cos` and `sin` are continuous, hence Riemann-
  integrable on compact intervals. The consumer's `g` is smooth at a section; SS5 states
  integrability as a hypothesis for general `g`.
* **K5 (order completeness).** A supremum of a nonempty set of real numbers that is bounded above
  exists; a supremum of numbers all `>= 0` is `>= 0`. Used in A.5.

There is no other input. The half-turn pairing is exact; the program rechecks its finite shadow at
exact rational turns. The existence, translation invariance, linearity, monotonicity and Darboux
description of the Riemann integral, and order completeness, are classical analysis, stated here
and not machine-checked; that is the one reason the file is not strictly closed under H-CLOSURE.

## C. What the program checks

[h7-shared-2-h-j-avg-a2.chem.py](h7-shared-2-h-j-avg-a2.chem.py) is exact throughout, no float as
proof, no `sorry`, no new read join. It checks:

* `the_half_turn_negates_the_cosine`: `cos(x + pi) = -cos x` at exact rational turns, the K2
  identity used in A.1.
* `the_paired_grid_terms_cancel`: at the uniform grid `lam_k = 2 pi k/N`, the terms at
  `lam_k` and `lam_k + pi/2` cancel exactly, for `N = 4, 8, 12` and rational advances
  `A = m pi/4`. This is the finite mirror of the pairing in A.1, not a proof of the integral.
* `a_varying_advance_samples_nonzero`: at `lam_0 = 0` and `A(lam_0) = -lam_0 + 1/4`, the sampled
  integrand is `-1`, the finite trace of counterexample E1. It shows the hypothesis of E1 is
  needed; it does not refute the join.
* `two_coefficients_give_a_zero_mean`: given `m1 = 0` and `m0 = 0`, `c_1 m1 - c_0 m0 = 0` for
  arbitrary `c_1`, `c_0`, the exact algebra of A.4.
* `two_nonnegative_increments_have_a_nonnegative_average` and
  `four_nonnegative_increments_have_a_nonnegative_average`: the finite two- and four-term cases of
  A.5.
* `the_average_sign_forcing_collects_the_steps`: the combination at the consumer's level.

It does not check the integral `int_0^{2 pi} cos 2(lam + A) dlam = 0`, the passage from a finite
sum to the integral, the Darboux monotonicity, or translation invariance: chemlean has no
integral. Those are Appendix A on base K1 to K5. No new chemlean proof rule is needed or used;
every machine-checked step is a `show` on exact algebra or an exact `turn` value, and chemlean is
not edited.
