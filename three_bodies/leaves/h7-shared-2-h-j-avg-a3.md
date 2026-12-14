# h7-shared-2-h-j-avg-a3: the per-circuit bracket has zero phase mean (independent attempt 3)

Shared join **H-J-AVG**. The exact obligation, as the task states it and as
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md)
section 7 carries it:

    int_0^{2 pi} cos 2(lam_0 + A) dlam_0 = 0,     int_0^{2 pi} cos 2 lam_0 dlam_0 = 0,
    hence  avg_{lam_0} J = 0;
    if every increment >= 0 then the average >= 0, so a negative average forces a negative
    increment.

This is elementary calculus (an analytic rule), not a chemlean rule. The consumer's program
checks only the two-term finite case of the second sentence and records the zero mean of `J`
in a docstring; it never derives either integral. This file proves both sentences once, for
every real advance `A`, every real coefficient, and the actual `lam_0`-average, by a route
that uses no derivative, no antiderivative, and no special value of `sin` or `cos`.

Program: [h7-shared-2-h-j-avg-a3.chem.py](h7-shared-2-h-j-avg-a3.chem.py).
`uv run chemlean` says `ok (15 theorems; resting 8 on assumptions)`;
`uv run chemlean --sorries` lists nothing; `uv run ruff check` and
`uv run ruff format --check` both pass.

**Status: proved; not strict.** The whole argument is written out in Appendix A. The only
non-finite input is the elementary Riemann-integral base of Appendix B (existence,
additivity over adjacent intervals, translation invariance, linearity, monotonicity, and the
value 0 for an integrable nonnegative function). That base is stated, not machine-checked and
not read from any leaf, note or paper. Under the tree's strict rule
([H-CLOSURE](H-CLOSURE.md)) an unproved analysis base bars strict closure; the tree's own
summary ([CONTINUE.md](../../CONTINUE.md)) says the definite-integral certificate is the
isolated blocker for its integral rows, and that certificate is only an unapproved chemlean
draft. This leaf neither uses nor edits chemlean. There is no `sorry`, no join made only by
reading, no open reduction, and no missing case; a second-agent recheck is not run here.

## The shared statement

Let `A`, `c0`, `c1` be real numbers. For real `lam` put

    f_A(lam) := cos 2(lam + A),      J(lam) := c1 f_A(lam) - c0 cos 2 lam.

For a real function `h` Riemann-integrable on one turn, put `avg h := (1/(2 pi)) int_0^{2 pi}
h(lam) dlam`. This is the average over the free inner phase `lam_0` at fixed slow data.

**SS (the zero mean and the sign rule).**

1. **Base cosine.** `int_0^{2 pi} cos 2 lam dlam = 0`, hence `avg cos 2 lam = 0`.
2. **Shifted cosine, every `A`.** For every real `A`, `int_0^{2 pi} cos 2(lam + A) dlam = 0`,
   hence `avg f_A = 0`. Nothing is assumed about `A`, including `A` in `pi Z`.
3. **Zero bracket mean.** For all real `A, c0, c1`, `avg J = c1 avg f_A - c0 avg cos 2 lam = 0`.
   The coefficients may differ (the two sections of a circuit), may be zero, and may have
   either sign.
4. **Monotonicity.** Let `g` be Riemann-integrable on `[0, 2 pi]`. If `g(lam) >= 0` for every
   `lam`, then `avg g >= 0`. Hence if `avg g < 0` there is a `lam` with `g(lam) < 0`. Mirror:
   if `g(lam) <= 0` for every `lam` then `avg g <= 0`, so `avg g > 0` gives a `lam` with
   `g(lam) > 0`.
5. **Consumer form.** Let `p > 0`, `Lambda > 0`, `M > 0`, `s` real, and let `eps` be
   Riemann-integrable with `e0 = avg eps` and `|e0| <= M p^3`. Put
   `g(lam) = p^2 (Lambda s + J(lam)) + eps(lam)`. Then `avg g = p^2 Lambda s + e0`. If
   `Lambda s < -M p` then `avg g < 0`, so some `lam` has `g(lam) < 0`; if `Lambda s > M p`
   then `avg g > 0`, so some `lam` has `g(lam) > 0`.

No case is dropped: `A` arbitrary, `c0` and `c1` arbitrary real, both signs of the average
treated. Nothing is weakened: SS3 is an exact zero, and SS4 is the integral statement, not a
finite sample.

## Consumer

The task lists one consumer,
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md)
(program `h4-k4-cnew-physical-per-circuit-impossible.chem.py`).

* **Section 7, equation (7.1), and section 2, equation (2.3).** At a section of the true flow
  and at fixed slow data the consumer writes

      D0 v_old = p^2 (Lambda s + J) + eps,        |eps| <= M p^3,                          (2.3)
      J = (nu K/(4 pi gamma)) W^3 [cos 2 lam_1 - cos 2 lam_0],   lam_1 = lam_0 + A,      (2.2)

  with `W = 1 + X` slow at the section. So `J` is SS3's bracket with `c1 = (nu K/(4 pi
  gamma)) W_1^3` and `c0 = (nu K/(4 pi gamma)) W_0^3`; both are constant in `lam_0` at fixed
  slow data, and SS3 does not need them equal or positive. At fixed slow data, `avg J = 0`
  exactly, and linearity gives

      avg_{lam_0} D0 v_old = p^2 Lambda s + e0,      e0 = avg eps,   |e0| <= M p^3.        (7.1)

  If `Lambda s < -M p` then `avg D0 v_old <= p^2(Lambda s + M p) < 0`, so SS4 gives a `lam_0`
  with `D0 v_old(lam_0) < 0`: `v_old` is not per-circuit monotone increasing there.
  Symmetrically `Lambda s > M p` gives a `lam_0` with `D0 v_old(lam_0) > 0`. This is the
  consumer's conclusion, including the degenerate advance `A` in `pi Z` (SS2 never uses
  `cos 2A < 1`). The `p^2 Lambda s` term and the `|e0| <= M p^3` bound are the consumer's own
  inputs and are untouched.

* **The consumer's program.** `the_average_increment_is_p2_Lambda_s_plus_error` assumes
  `p > 0`, `Lambda > 0`, `M > 0`, `Lambda s < -(M p)`, `e0 <= M p^3` and concludes
  `p^2 Lambda s + e0 < 0`; it checks the sign of the stated average, not the zero mean of `J`.
  `a_negative_average_forces_a_negative_increment` assumes `a >= 0`, `b >= 0` and concludes
  `(a + b)/2 >= 0`: the two-term finite case. SS3 and SS4 are the missing upgrades: the exact
  zero mean and the passage to the `lam_0`-average. Both finite cases are reproved in the
  program (section 3), not taken from the consumer.

**What the consumer supplies and this join does not.** (i) The advance `A` is a function of
the slow data alone, so it is constant in `lam_0` over the circuit. This is the consumer's
J-NFLAM premise, read from note 183 (1); it is stated here so the application is honest, but
the join's SS1 to SS3 hold with `A` a fixed real parameter and do not assert it. (ii) The
consumer's `|eps| <= M p^3` pointwise bound (its residual) and its identification
`e0 = avg eps`; SS5 only uses that `|avg eps| <= M p^3`, which follows from the pointwise
bound by SS4. (iii) The variation of the slow data across one circuit, including the
variation of `W`, is inside the consumer's own `eps`; SS3 needs the coefficients fixed in
`lam_0`, which the consumer's `eps` absorbs.

No other consumer is listed, and a search of the leaves found none.

## Sources actually read

* [h4-k4-cnew-physical-per-circuit-impossible.md](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read**, the head and verdict, section 1 (notation), section 2 (equations (2.1) to (2.3)),
  section 3, section 7 (equation (7.1) and the two sentences after it), and the joins list
  (J-NFLAM, J-TRIG). This is the task source and the consumer.
* [h4-k4-cnew-physical-per-circuit-impossible.chem.py](h4-k4-cnew-physical-per-circuit-impossible.chem.py):
  **read in full**, in particular `the_average_increment_is_p2_Lambda_s_plus_error`,
  `a_negative_average_forces_a_negative_increment`, and the docstring of
  `the_per_circuit_increment_of_v_old_takes_both_signs`.
* [h6-shared-join-37-h-j-avg.md](h6-shared-join-37-h-j-avg.md) and
  [h6-shared-join-37-h-j-avg.chem.py](h6-shared-join-37-h-j-avg.chem.py): **read in full**,
  with the independent review verdict on them recorded in the shared-join workflow journal.
  That review found the mathematics sound and the sole bar to strict closure the unproved
  analysis base B1 to B4 (the fundamental theorem, chain rule, derivative of `sin` and `cos`,
  and the Riemann integral). This attempt does not repeat that route: Appendix A uses the
  quarter-turn pairing, with no derivative and no antiderivative, and proves a two-coefficient
  bracket (SS3), which is stronger than the single-coefficient `J`. The review also noted that
  the prior file did not name J-NFLAM among the consumer inputs; that is fixed in the
  paragraph above.
* [SHARED-JOIN-AUDIT.md](SHARED-JOIN-AUDIT.md): **read**. It lists the eight independently
  strict shared joins; H-J-AVG is not among them.
* [CONTINUE.md](../../CONTINUE.md) and [H-CLOSURE.md](H-CLOSURE.md): **read**, for the strict
  closure rule and for the status of the definite-integral certificate `A06` and the symbolic
  trigonometry `A15` (unapproved drafts; no leaf dependency). Nothing here uses them.
* chemlean's `docs/specs/language.md` and `docs/specs/every-case.md`: **read**, before writing
  the program, for `unknown`, `given`, `show`, `theorem`, `turn`, `@main`.

No paper or textbook is quoted. No float run is used as evidence. The notes 183 to 187 were
**not** read for this join; the coefficient comes from the consumer's equations (2.2) and
(2.3), not from a note.

## Joins made by reading (none)

No assertion of another leaf or note is a premise of the proof. The inputs are the definition
of `J` and of the average, which are the statement being proved, and the base facts of
Appendix B, stated here and read from nowhere. The consumer's J-NFLAM (advance independent of
`lam_0`) is stated as the consumer's application premise and is **not used** in SS1 to SS5,
which hold for a fixed real parameter `A`. So there is no read join in the tree's sense:
nothing here rests on an unproved claim of another leaf.

## A. The proof

Fix a real `A`, and write `f(lam) = cos 2(lam + A)`.

### A.1 The quarter-turn negation, every real `A`

For every real `x`, `cos(x + pi) = -cos x` (B1). Taking `x = 2 lam + 2 A`:

    f(lam + pi/2) = cos(2(lam + pi/2) + 2 A) = cos(2 lam + 2 A + pi) = -cos(2 lam + 2 A)
                  = -f(lam).                                                              (A.1)

Also, by the period `2 pi` of `cos` (B1), `cos(2 lam + 2 A + 2 pi) = cos(2 lam + 2 A)`, so

    f(lam + pi) = f(lam).                                                                 (A.2)

The whole argument needs only (A.1) and (A.2). No derivative, no antiderivative, no value of
`sin`, and no condition on `A` (in particular none on `cos 2A`) is used.

### A.2 Two quarters cancel

Put

    I0 := int_0^{pi/2} f(lam) dlam,     I1 := int_{pi/2}^{pi} f(lam) dlam,
    I2 := int_{pi}^{3 pi/2} f(lam) dlam,   I3 := int_{3 pi/2}^{2 pi} f(lam) dlam.

Each `I_j` exists because `f` is continuous, hence Riemann-integrable (B2, existence).
Translation invariance of the integral (B2) gives, for each `j`,

    I_j = int_0^{pi/2} f(lam + j pi/2) dlam.

By (A.1) and (A.2): `f(lam + pi/2) = -f(lam)`, `f(lam + pi) = f(lam)`,
`f(lam + 3 pi/2) = f(lam + pi/2 + pi) = f(lam + pi/2) = -f(lam)`. Hence

    I0 = I0,   I1 = -I0,   I2 = I0,   I3 = -I0.

Linearity of the integral (B2) now gives, in pairs,

    I0 + I1 = int_0^{pi/2} [f(lam) + f(lam + pi/2)] dlam = int_0^{pi/2} 0 dlam = 0,
    I2 + I3 = int_0^{pi/2} [f(lam + pi) + f(lam + 3 pi/2)] dlam = int_0^{pi/2} [f - f] dlam
            = 0,

the value of the integral of the zero function being 0 (B2). This is exactly the algebra the
program checks as `two_cancelling_pairs_have_zero_mean`.

### A.3 The full turn, every real `A`

Additivity of the integral over adjacent intervals (B2):

    int_0^{2 pi} f(lam) dlam = I0 + I1 + I2 + I3 = (I0 + I1) + (I2 + I3) = 0 + 0 = 0.

Since `1/(2 pi) > 0`, also `avg f = 0`. The argument made no choice depending on `A`: it
covers every real `A`, including `A` in `pi Z`, in one line. This proves SS2. Taking `A = 0`
gives SS1, `int_0^{2 pi} cos 2 lam dlam = 0`.

**Second reading of the same identity, on four points.** At the four phases `lam = j pi/4`,
(j = 0, 1, 2, 3), `2 lam` runs over `0, pi/2, pi, 3 pi/2` and `cos 2(lam + A) =
cos(2A) cos 2lam - sin(2A) sin 2lam` takes the four values `cos 2A, -sin 2A, -cos 2A, sin 2A`,
whose sum is zero. The program checks the four exact pairs `(cos 2lam, sin 2lam)` at those
phases (`the_quarter_turn_cosines_and_sines_are_exact`) and the symbolic cancellation for
every `A` through `c = cos 2A`, `s = sin 2A`
(`the_four_quarter_values_cancel_for_every_advance`). This is the finite shadow of (A.1); the
integral step is A.2 and A.3, not the four-point sum.

### A.4 The zero mean of the bracket

By SS1, `avg cos 2 lam = 0`; by SS2, `avg f_A = 0`. The average is linear (B2), so for all
real `c0`, `c1`,

    avg J = c1 avg f_A - c0 avg cos 2 lam = c1 * 0 - c0 * 0 = 0.

This is SS3, checked exactly by `the_two_zero_means_give_a_zero_bracket_mean`. No hypothesis
on the signs of `c0`, `c1` is used, and they need not be equal.

### A.5 The sign rule

Let `g` be Riemann-integrable on `[0, 2 pi]` with `g(lam) >= 0` everywhere. Monotonicity of
the integral (B2), applied to `g >= 0` (the zero function), gives `int_0^{2 pi} g >= 0`; since
`1/(2 pi) > 0`, `avg g >= 0`. This is SS4. **Contrapositive.** If `avg g < 0` and `g >= 0`
everywhere, the previous line would give `avg g >= 0`, a contradiction; for real numbers
`g(lam) >= 0` fails exactly when `g(lam) < 0`, so some `lam` has `g(lam) < 0`. The mirror
applies the same argument to `-g`: `g <= 0` everywhere gives `avg(-g) = -avg g >= 0`, so
`g <= 0` everywhere gives `avg g <= 0`, and `avg g > 0` gives a point with `g > 0`. The finite
two-, four- and weighted-increment forms are checked in the program; the integral form is
this paragraph.

### A.6 The consumer's instance

Take the consumer's `g(lam_0) = D0 v_old(lam_0)` at fixed slow data, with its decomposition
(2.3), `J` the SS3 bracket with the consumer's coefficients, and `eps` its residual. By SS3,
`avg J = 0`; by linearity (B2) and `e0 = avg eps`,

    avg g = p^2 Lambda s + p^2 avg J + e0 = p^2 Lambda s + e0,

which is (7.1); this is the algebra checked by
`the_consumer_mean_is_p2_Lambda_s_plus_e0`. The pointwise bound `|eps(lam)| <= M p^3` gives
`|e0| <= M p^3` by SS4 applied to the constant functions `M p^3 +- eps >= 0`.

If `Lambda s < -M p`, then, since `p > 0`,

    avg g = p^2 Lambda s + e0 <= p^2 Lambda s + M p^3 = p^2 (Lambda s + M p) < 0,

so SS4 gives a `lam_0` with `g(lam_0) < 0` (program:
`a_negative_mean_forces_a_negative_increment`). If `Lambda s > M p`, then
`avg g >= p^2(Lambda s - M p) > 0`, and the mirror of SS4 gives a `lam_0` with
`g(lam_0) > 0` (program: `a_positive_mean_forces_a_positive_increment`). This is the
consumer's section 7 conclusion, degenerate advance included. Only SS3 and SS4 are supplied;
the consumer's `p^2 Lambda s`, its `M p^3` bound, its `e0 = avg eps` and its J-NFLAM remain
its own.

## B. The elementary-calculus base

These two facts are the whole analytic input; they are stated here, not read from any leaf,
note or paper.

* **B1 (the cosine).** `cos : R -> R` satisfies `cos(x + pi) = -cos x` and `cos(x + 2 pi) =
  cos x` for every real `x`, and `cos(x + y) = cos x cos y - sin x sin y`. (Equivalently,
  these are the usual power-series facts. Only the first two are used in Appendix A; the
  addition formula is used only to read the four-point shadow.)
* **B2 (the Riemann integral on a closed interval).** For a continuous, or more generally a
  Riemann-integrable, real function on `[a, b]`: the integral exists; it is additive over
  adjacent intervals, `int_a^c = int_a^b + int_b^c`; it is invariant under translating the
  interval, `int_a^b h(lam + c) dlam = int_{a+c}^{b+c} h`; it is linear; it is monotone,
  `h <= k` pointwise giving `int h <= int k`; and the integral of the zero function is `0`.

Compared with the prior leaf's base, there is no derivative, no fundamental theorem, no chain
rule, and no evaluation of `sin` or `cos` at `4 pi`. The base is smaller but it is still
unproved analysis, and that is the sole reason this file is not strictly closed.

## C. Counterexamples and edge cases (no counterexample to SS)

* **C.1 `A` must not depend on `lam_0`.** If `A(lam_0) = -lam_0`, then `cos 2(lam_0 + A) =
  cos 0 = 1`, whose mean is `1`, not `0`. The program checks this exactly
  (`an_advance_that_tracks_the_phase_breaks_the_zero_mean`). So SS is conditional on `A`
  fixed in `lam_0`; that is the consumer's J-NFLAM, which this join states but does not
  assert.
* **C.2 The coefficients must be constant in `lam_0`.** A `lam_0`-dependent coefficient
  changes the mean: `avg cos^2 2 lam_0 = avg (1 + cos 4 lam_0)/2 = 1/2 != 0`. SS3 therefore
  assumes `c0`, `c1` are fixed in `lam_0`; the consumer's `W` is slow, and its variation over
  a circuit is inside its `eps`.
* **C.3 The degenerate advance does not break SS.** `A` in `pi Z` gives `f_A = +-cos 2 lam`,
  whose mean is `0`; the program checks `A = 0` and `A = pi/2` at exact phases
  (`the_degenerate_advance_still_has_zero_quarter_sum`). No `cos 2A < 1` is needed.
* **C.4 Signs of the coefficients.** `c0` and `c1` may be zero or of either sign; SS3 is
  linear in them and the program proves it for unrestricted reals.
* **C.5 The average must be the integral, not a finite sample.** A uniform grid sum vanishes
  only through the exact symmetry `turn(s + 1/2) = -turn(s)`; a generic sample does not
  (`a_single_sample_of_the_shifted_cosine_is_not_its_mean`: at `lam_0 = 0`, `A = 0` the value
  is `1`). The grid identities are shadows; the integral is A.2 and A.3. This is the failure
  mode the exact-check route must not fall into, and the program says so.
* **C.6 Integrability.** SS4 and SS5 need `g` and `eps` Riemann-integrable. The consumer's
  fields are smooth, so this holds; if only a non-integrable `eps` were allowed the average
  need not exist. No such case occurs in the consumer.
* **C.7 Slow-data drift across the circuit.** `A` and the coefficients are fixed in `lam_0`
  at fixed slow data; their slow drift over one circuit is the consumer's residual `eps`, not
  a hypothesis of this join. The exact zero is at fixed slow data, which is how (7.1) reads.

## D. What the program checks

[h7-shared-2-h-j-avg-a3.chem.py](h7-shared-2-h-j-avg-a3.chem.py) is exact throughout: no
float, no `sorry`, no new read join, no chemlean edit. Its fifteen theorems check:

* `the_quarter_turn_shift_negates_the_cosine`: (A.1) at rational phases and advances, through
  `turn`;
* `the_four_quarter_values_add_to_zero` and
  `the_degenerate_advance_still_has_zero_quarter_sum`: the four quarter values sum to zero,
  including `A = 0` and `A = pi/2`;
* `the_quarter_turn_cosines_and_sines_are_exact`: the four exact `(cos 2lam, sin 2lam)` pairs;
* `the_four_quarter_values_cancel_for_every_advance`: the symbolic `c, s` cancellation for
  every `A`;
* `two_cancelling_pairs_have_zero_mean`: the algebra of A.2;
* `the_two_zero_means_give_a_zero_bracket_mean`: SS3 for arbitrary `c0`, `c1`;
* `the_consumer_mean_is_p2_Lambda_s_plus_e0`: (7.1);
* `two_nonnegative_increments_have_a_nonnegative_mean`,
  `four_nonnegative_increments_have_a_nonnegative_mean` and
  `a_weighted_mean_of_nonnegative_increments_is_nonnegative`: the finite monotonicity of SS4,
  equal and unequal weights;
* `a_negative_mean_forces_a_negative_increment`, `a_positive_mean_forces_a_positive_increment`:
  the consumer's sign step and its mirror;
* `a_single_sample_of_the_shifted_cosine_is_not_its_mean` and
  `an_advance_that_tracks_the_phase_breaks_the_zero_mean`: the two cautions C.5 and C.1.

It does not check the integral `int_0^{2 pi} cos 2 lam dlam = 0` itself, the passage from a
finite sum to the integral, or the monotonicity of the integral: chemlean has no integral.
Those are Appendix A on base B. No new chemlean rule is needed or used; every machine-checked
step is `show` on exact algebra or exact `turn` values.
