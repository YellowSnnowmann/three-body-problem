# h6-shared-join-20-h-monotonicity-g: the factor `g` is within a quarter of one

Shared join **20** (an analytic rule: monotonicity, not a chemlean rule). It closes, once, the
step that [h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md)
section 1 reads in `the_factor_is_within_a_quarter_of_one`:

    g(x, y) = (x + y) / (2 x^2 y^2)  is decreasing in each variable on (0, oo);
    on |x - 1|, |y - 1| <= 1/20 its four corner values bound it, so 3/4 <= g <= 5/4.

The consumer recorded this as a hand step: its program checks the four corners and the sign of
one sample partial derivative, and states the monotonicity. This file proves the monotonicity,
the corner bound, and the corner values for every case, with no `sorry` and no read join.

**Status: proved and strict on its own terms.** Every claim the shared statement needs is a
`show` in chemlean's own prover, for arbitrary reals with exact rational numbers. Both partial
derivatives are computed by `change` and shown negative; the difference identities are shown
exactly; the two monotonicities, the corner chain and the square bound are shown for every real
in the stated range. There is no `sorry`, no float used as proof, no open reduction, no new
prover rule, and no uncheckable analysis base: the exact quotient identity of section A.2 replaces
the mean value theorem. The `with given` theorems rest on their hypotheses (the antecedent of the
universal statement), not on an unproved step. An independent Sonnet reviewer returned `sound`,
`strict_closed=true`; fresh coordinator checks also passed.

## The shared statement

Let `e = 1/20`, `a = 1 - e = 19/20`, `b = 1 + e = 21/20`. For real `x, y > 0` put

    g(x, y) = (x + y) / (2 x^2 y^2).

**SS (the factor is within a quarter of one).**

1. **(Partial derivatives.)** For `x, y > 0`,

       d g / d x = -(x + 2y) / (2 x^3 y^2) < 0,      d g / d y = -(2x + y) / (2 x^2 y^3) < 0.

2. **(Monotonicity.)** For `0 < x1 <= x2` and `y > 0`, `g(x1, y) >= g(x2, y)`; and for
   `0 < y1 <= y2` and `x > 0`, `g(x, y1) >= g(x, y2)`.

3. **(Corners bound the square.)** For `a <= x <= b` and `a <= y <= b`,

       g(b, b) <= g(x, y) <= g(a, a).

4. **(The quarter.)** `3/4 <= g(x, y) <= 5/4` on that square. In exact values,

       g(a, a) = 8000/6859,   g(a, b) = g(b, a) = 160000/159201,
       g(b, b) = 8000/9261,   g(1, 1) = 1,     3/4 <= 8000/9261,   8000/6859 <= 5/4.

No case is dropped. The square is closed and both ends are attained, at `(b, b)` and `(a, a)`;
the mixed corners lie between. The bound is not widened and the factor is not changed.

## Consumer

The task lists one consumer.

* **h4-k4-cnew-traverse-end-energy-tests**
  ([h4-k4-cnew-traverse-end-energy-tests.md](h4-k4-cnew-traverse-end-energy-tests.md))
  section 1, equation (2), and its program
  [h4-k4-cnew-traverse-end-energy-tests.chem.py](h4-k4-cnew-traverse-end-energy-tests.chem.py),
  theorem `the_factor_is_within_a_quarter_of_one`. There

      t = (I - I_inf)/p^2,   D = g t,   g = (I + I_inf)/(2 I^2 I_inf^2),

  with `|I - 1|, |I_inf - 1| <= 1/20`. That is exactly `g(x, y)` with `x = I`, `y = I_inf` on
  the square, so SS applies with no change of notation. The consumer uses only the two ends:

  - `low_end_test_at_a_remote_point` and `low_end_test_at_the_natural_scale` carry
    `g >= 3/4` (their `e4` uses `2 d (g - 3/4) >= 0`);
  - `high_end_test_at_the_start` carries `g > 0` and `g <= 5/4` (its `s4` uses
    `(5/4 - g) t >= 0`).

  Both follow from `3/4 <= g <= 5/4`, which also gives `g > 0`. Nothing else in the consumer is
  touched: `D = g t`, the error bound and the traverse are separate.

  The consumer's prose writes `e <= 1/20`; its program fixes `e = 1/20`. Our square is the
  `e = 1/20` one. A smaller `e` gives a square contained in ours, so the bound follows a fortiori
  from SS on the larger square; no case of `e <= 1/20` is lost.

A related occurrence, **not** a task consumer: [h4-k4-cnew-map-h4-two-ends]
(h4-k4-cnew-map-h4-two-ends.md) line 155 quotes the same bound in the same form; SS covers it.
I read that excerpt only.

## Sources actually read

* [h4-k4-cnew-traverse-end-energy-tests.md](h4-k4-cnew-traverse-end-energy-tests.md): **read**,
  section 1 (equation (2) and the sentence after it), the statement of the lemma, the use sites at
  lines 157 and 161, and the joins list. That is the task source and the consumer.
* [h4-k4-cnew-traverse-end-energy-tests.chem.py](h4-k4-cnew-traverse-end-energy-tests.chem.py):
  **read**, `the_factor_is_within_a_quarter_of_one`, `low_end_test_at_a_remote_point`,
  `low_end_test_at_the_natural_scale` and `high_end_test_at_the_start`, to check the instances.
* [r3-k4-cnew-h4-pullback.md](r3-k4-cnew-h4-pullback.md): **read**, section 1 and the join line
  `Hand step in the_factor_is_within_a_quarter_of_one` (line 44), which is the join this file
  removes. It quotes the same `g` and the same square.
* [note 185](../notes/185-b-shrinking-band.md) section 1: **read**. It defines
  `t = (I - I_inf)/p^2`, `D(t) = [-1/(2I^2) - E]/p^2 = t (I + I_inf)/(2 I^2 I_inf^2)`, and
  `I_inf = (-2E)^(-1/2)`. These are definitions of the objects, not a premise about the range.
* [h4-k4-cnew-map-h4-two-ends.md](h4-k4-cnew-map-h4-two-ends.md): lines 145 to 160 only,
  **read**, the related occurrence above; it is not a premise.
* chemlean's `docs/specs/language.md` and `docs/specs/every-case.md`: **read**, before writing the
  program, for `unknown`, `given`, `show`, `change`, `using` and `theorem.where`.

No paper or textbook is quoted. No float run is used as evidence.

## Joins made by reading (none)

No assertion of another leaf or note is a premise. The only inputs are the definitions of `g`
and of the square, which are the statement being proved, and the elementary ordered-field
arithmetic shown in section A. In particular the consumer's own `the_factor_is_within_a_quarter_of_one`
is not used: its corner check is reproduced here and its monotonicity hand step is replaced by
the proof below. The `r3-k4-cnew-h4-pullback` join line is closed, not cited.

## A. The proof

### A.1 The partial derivatives

Fix `y > 0` and write

    g(x, y) = (1/(2 y^2)) (1/x + y/x^2).

Differentiating in `x`:

    d g/d x = (1/(2 y^2)) (-1/x^2 - 2y/x^3) = -(x + 2y)/(2 x^3 y^2).

For `x > 0`, `y > 0` the numerator `x + 2y` and the denominator `2 x^3 y^2` are positive, so
`d g/d x < 0`. By symmetry `g(x, y) = g(y, x)`, or directly

    d g/d y = -(2x + y)/(2 x^2 y^3) < 0.

This is the infinitesimal form of the monotonicity. The program checks both formulas and both
signs by `change` (sections B.1 and B.2).

### A.2 Monotonicity, by an exact quotient

The derivative sign gives monotonicity by the mean value theorem. That is standard, but we do not
need it: the finite difference has an exact factorisation, and its sign is immediate. For
`x1, x2, y > 0`,

    g(x1, y) - g(x2, y)
      = [ x2^2 (x1 + y) - x1^2 (x2 + y) ] / (2 x1^2 x2^2 y^2)
      = (x2 - x1) [ x1 x2 + y (x1 + x2) ] / (2 x1^2 x2^2 y^2).

The algebra in the second line is: expand the numerator of the first,
`x1 x2^2 - x1^2 x2 + y x2^2 - y x1^2 = x1 x2 (x2 - x1) + y (x2 - x1)(x2 + x1)`, and take out
`x2 - x1`. (Checked exactly in section B.3.)

Now suppose `0 < x1 <= x2`. Then `x2 - x1 >= 0`; `x1 x2 > 0` and `x1 + x2 > 0`, so
`x1 x2 + y (x1 + x2) > 0`; and `2 x1^2 x2^2 y^2 > 0`. The product is `>= 0`, hence

    g(x1, y) >= g(x2, y).

So `g` is decreasing in the first variable on `(0, oo)`. It is strict when `x1 < x2`. The same
computation with the names exchanged gives the second variable: for `0 < y1 <= y2`, `x > 0`,
`g(x, y1) >= g(x, y2)`. These are sections B.4, B.5 and B.6.

### A.3 The corner chain

Let `a = 19/20`, `b = 21/20`. Take `a <= x <= b` and `a <= y <= b`; then `x, y > 0`.

By monotonicity in the first variable, `g(x, y) <= g(a, y)`. By monotonicity in the second
variable, `g(a, y) <= g(a, a)`. Hence

    g(x, y) <= g(a, a).

Likewise `g(x, y) >= g(b, y) >= g(b, b)`. So the square's maximum is at the lower-left corner
`(a, a)` and its minimum at the upper-right corner `(b, b)`. This chain uses only the order in
each coordinate. No continuity, compactness or extreme-value theorem is used, and no case is
missed: every point of the square lies between the corners in each coordinate.

### A.4 The four corner values and the quarter

With `e = 1/20`, the exact values are

    g(a, a) = (2a)/(2 a^4) = 1/a^3 = (20/19)^3 = 8000/6859,
    g(b, b) = 1/b^3 = (20/21)^3 = 8000/9261,
    g(a, b) = (a + b)/(2 a^2 b^2) = 2/(2 (ab)^2) = 1/(ab)^2
            = (400/399)^2 = 160000/159201,
    g(b, a) = g(a, b) = 160000/159201,
    g(1, 1) = 2/2 = 1.

The extremes are the diagonal corners; the mixed corners lie between them (they are the two
values at the other pair of opposite corners). The two required exact comparisons are

    3/4 <= 8000/9261   because   4 * 8000 = 32000 >= 3 * 9261 = 27783,
    8000/6859 <= 5/4   because   4 * 8000 = 32000 <= 5 * 6859 = 34295.

Therefore, for every `(x, y)` in the square,

    3/4 <= g(b, b) <= g(x, y) <= g(a, a) <= 5/4.

The remaining corner comparisons are also exact: `160000/159201` lies between `8000/9261` and
`8000/6859`, and `1` lies between them. Section B.7 evaluates all five points and checks they
lie in `[3/4, 5/4]`.

### A.5 The consumer's instance

Put `x = I`, `y = I_inf`. The consumer's hypothesis `|I - 1|, |I_inf - 1| <= 1/20` is
`a <= x, y <= b`. Its `g = (I + I_inf)/(2 I^2 I_inf^2)` is `g(x, y)`. By SS,

    3/4 <= g(x, y) <= 5/4.

The low-end tests use `g >= 3/4`; the high-end test uses `g > 0` and `g <= 5/4`. Both hold.
Nothing in the consumer's statement changes.

## B. The program, theorem by theorem

The companion program is
[h6-shared-join-20-h-monotonicity-g.chem.py](h6-shared-join-20-h-monotonicity-g.chem.py).
It proves the following ten theorems.

1. `the_partial_derivative_in_the_first_variable_is_negative`: `change` gives
   `-(x + 2y)/(2 x^3 y^2)`, and it is negative for `x, y > 0`.
2. `the_partial_derivative_in_the_second_variable_is_negative`: `change` gives
   `-(2x + y)/(2 x^2 y^3)`, and it is negative for `x, y > 0`.
3. `the_difference_in_the_first_variable_is_an_exact_quotient`: the identity of section A.2.
4. `g_is_decreasing_in_the_first_variable`: `g(x1, y) >= g(x2, y)` for `0 < x1 <= x2`, `y > 0`.
5. `the_difference_in_the_second_variable_is_an_exact_quotient`: the symmetric identity.
6. `g_is_decreasing_in_the_second_variable`: `g(x, y1) >= g(x, y2)` for `0 < y1 <= y2`, `x > 0`.
7. `the_square_maximum_is_at_the_lower_corner`: `g(p, q) <= g(a, a)` for `a <= p, q <= b`, by the
   chain of theorems 4 and 6 through `theorem.where`.
8. `the_square_minimum_is_at_the_upper_corner`: `g(p, q) >= g(b, b)`, by the same chain.
9. `the_quarter_bound_holds_on_the_square`: `3/4 <= g(p, q) <= 5/4` for `19/20 <= p, q <= 21/20`.
10. `the_four_corner_values_are_in_the_quarter`: all five sample points, exact, in `[3/4, 5/4]`.

Theorems 1 to 9 take their hypotheses in `with given`; these are the universal statement's
antecedent. Theorem 10 has no hypothesis and is unconditional.

## C. Checks and run results

Exact runs in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-20-h-monotonicity-g.chem.py
    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-20-h-monotonicity-g.chem.py
    uv run ruff check three_bodies/leaves/h6-shared-join-20-h-monotonicity-g.chem.py
    uv run ruff format --check three_bodies/leaves/h6-shared-join-20-h-monotonicity-g.chem.py

Results:

    h6-shared-join-20-h-monotonicity-g.chem.py: ok (10 theorems; resting 9 on assumptions)
    h6-shared-join-20-h-monotonicity-g.chem.py: ok (10 theorems; resting 9 on assumptions)
    All checks passed!
    1 file already formatted

Both chemlean runs exit `0`; `--sorries` lists no `sorry`. The nine "on assumptions" are the
`with given` hypotheses of theorems 1 to 9, not missing steps. No other file was edited, no float
run was made, and the general theorem was not touched, so its own `--sorries` output is unchanged.

## D. Relation to the consumer's line, in one paragraph

The consumer's section 1 currently says `g` lies in `[3/4, 5/4]` for
`|I - 1|, |I_inf - 1| <= 1/20`, and its program checks the corners and one sample derivative
while reading the monotonicity as a hand step. This file supplies the monotonicity as a theorem:
both partial derivatives are negative, the exact finite difference is a nonnegative quotient, and
the chain from each point of the square to the extreme corners is shown. The consumer's statement,
its constants `3/4` and `5/4`, and its use of `g` are unchanged. The shared statement is now a
proved scalar fact with no read join.
