# h7-shared-2-h-j-avg-a1: the per-circuit bracket `J` has zero `lam_0`-average

Shared join **H-J-AVG** (formerly shared join 37). This is independent attempt 1 of 3. The exact
statement, as the task gives it:

    int_0^{2 pi} cos 2(lam_0 + A) dlam_0 = 0   and   int_0^{2 pi} cos 2 lam_0 dlam_0 = 0,
    so avg J = 0; if every increment >= 0 then the average >= 0, so a negative average
    forces a negative increment.

The consumer is
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md),
section 7, equation (7.1), and its two program theorems
`the_average_increment_is_p2_Lambda_s_plus_error` and
`a_negative_average_forces_a_negative_increment`.

Program: [h7-shared-2-h-j-avg-a1.chem.py](h7-shared-2-h-j-avg-a1.chem.py).
`uv run chemlean` on it: `ok (9 theorems; resting 8 on assumptions)`, the eight assumptions being
the explicit `given(...)` hypotheses of eight theorems. `uv run chemlean --sorries` prints no
sorry line (exit 0). `uv run ruff check` and `uv run ruff format --check` on the program: clean.

**Status: proved; `strict_closed = false`.** Every case of the statement is proved below: every
real advance `A`, every real coefficient `C0`, both signs of the average, and the degenerate
advance `A` in `pi Z`. There is **no `sorry`, no join made by reading, no open reduction, and no
missing case**. What keeps it from strict closure under [H-CLOSURE](H-CLOSURE.md) is the
elementary-calculus base B1 to B4 of Appendix B: those four standard facts about `sin`, `cos`
and the Riemann integral are stated, not machine-checked, and chemlean has no integral. A second
agent has also not checked this first attempt. This is the same boundary the tree records in
[SHARED-JOIN-AUDIT](SHARED-JOIN-AUDIT.md) for the other analytic joins; it is not a flaw in the
argument and no claim is weakened to avoid it. The precise residual is Section D.

## The shared statement

Fix a real advance `A` and a real coefficient `C0`. For real `lam`, set

    J(lam) = C0 [ cos 2(lam + A) - cos 2 lam ].

For a Riemann-integrable real function `h` on one turn, write

    avg h = (1/(2 pi)) int_0^{2 pi} h(lam) dlam.

Here `lam` is the free inner phase `lam_0`, `A` the circuit advance, and `C0` the section
coefficient; all three are real, and `C0` does not depend on `lam`.

**SS (the zero mean and the sign rule).**

1. **Base cosine.** `int_0^{2 pi} cos 2 lam dlam = 0`.
2. **Base sine.** `int_0^{2 pi} sin 2 lam dlam = 0`.
3. **Shifted cosine and sine, every `A`.** For every real `A`,
   `int_0^{2 pi} cos 2(lam + A) dlam = 0` and `int_0^{2 pi} sin 2(lam + A) dlam = 0`.
4. **Zero mean of `J`.** For every real `A` and every real `C0`, `avg J = 0`, including
   `C0 = 0`, either sign of `C0`, and every advance `A` (in particular `A` in `pi Z`).
5. **Monotonicity and contrapositive.** Let `g` be Riemann-integrable on `[0, 2 pi]`. If
   `g(lam) >= 0` for every `lam`, then `avg g >= 0`; hence if `avg g < 0`, some `lam` has
   `g(lam) < 0`. Mirror: if `g(lam) <= 0` for every `lam`, then `avg g <= 0`; hence if
   `avg g > 0`, some `lam` has `g(lam) > 0`.
6. **Consumer form.** Let `p > 0`, `Lambda > 0`, `M > 0`, `s` real, and let `eps` be
   Riemann-integrable with `|eps(lam)| <= M p^3`. Put

       g(lam) = p^2 (Lambda s + J(lam)) + eps(lam),      e0 = avg eps,   |e0| <= M p^3.

   Then `avg g = p^2 Lambda s + e0`. If `Lambda s < -M p`, then `avg g < 0`, so some `lam` has
   `g(lam) < 0`; if `Lambda s > M p`, then `avg g > 0`, so some `lam` has `g(lam) > 0`.

No case is dropped and nothing is weakened. SS4 is an exact zero, not a bound and not a finite
sample; SS5 is the integral statement, not a two-point or finite-grid substitute. The scope note
that matters is stated here, not hidden: `C0` must be independent of `lam`. In the consumer it is
the coefficient evaluated at the section, `C0 = (nu K/(4 pi gamma)) W^3` with `W = 1 + X` slow,
so it is constant in `lam_0`; the variation of `W` across the circuit is in the consumer's `eps`.
If `C0` varied with `lam`, `avg J` need not vanish, and this join would not apply. That
independence is the consumer's own normal-form input (its J-NFLAM), not re-proved here.

## Consumer, and coverage of its instance

**Section 7, equation (7.1), and section 2, equations (2.2) and (2.3).** The consumer writes, at
a section of the true flow and at fixed slow data,

    D0 v_old = p^2 (Lambda s + J) + eps,          |eps| <= M p^3,                            (2.3)
    J = (nu K/(4 pi gamma)) W^3 [cos 2 lam_1 - cos 2 lam_0],   W = 1 + X,                     (2.2)

with `lam_1 = lam_0 + A(slow)` (section 4). This is exactly the SS bracket with
`C0 = (nu K/(4 pi gamma)) W^3`, a real constant in `lam_0` at fixed slow data. SS1 and SS3 give
`avg cos 2 lam_0 = 0` and `avg cos 2(lam_0 + A) = 0`; SS4 gives `avg J = 0` exactly, with no
error term. Averaging (2.3) and writing `e0 = avg eps` gives (7.1),

    avg_{lam_0} D0 v_old = p^2 Lambda s + e0,      |e0| <= M p^3.

The `p^2 Lambda s` term and the bound on `e0` are the consumer's inputs, not part of this join;
the zero from `avg J` is exact. On `Lambda s < -M p`, SS6 gives `avg D0 v_old < 0`, and SS5
gives some `lam_0` with `D0 v_old(lam_0) < 0`: `v_old` is not per-circuit monotone increasing
there. Symmetrically on `Lambda s > M p` it is not monotone decreasing. This is precisely the
consumer's section 7 conclusion, and it includes the degenerate locus `A` in `pi Z` because SS4
never uses `cos 2A < 1`.

**The consumer's program.** `the_average_increment_is_p2_Lambda_s_plus_error` assumes
`p > 0`, `Lambda > 0`, `M > 0`, `Lambda s < -(M p)`, `e0 <= M p^3` and concludes
`p^2 Lambda s + e0 < 0`. It checks the sign of the stated average; it does not derive `avg J = 0`.
That missing step is SS4, proved here. `a_negative_average_forces_a_negative_increment` assumes
`a >= 0`, `b >= 0` and concludes `(a + b)/2 >= 0`: the two-term finite case. SS5 is its passage
to the `lam_0`-average, which the consumer's prose names explicitly ("the passage from a finite
sum to the `lam_0`-average is the monotonicity of the integral"). Both finite cases are reproved
in the program here (two terms and four terms), not taken from the consumer.

No other consumer is listed. The statement covers every quantity the consumer uses: `A`
arbitrary, `C0 = (nu K/(4 pi gamma)) W^3` constant in `lam_0`, `lam_0` free over one turn, and
both signs of the average.

## Relation to the previous attempt, and its review

The earlier file [h6-shared-join-37-h-j-avg](h6-shared-join-37-h-j-avg.md) and its program were
**read in full**. Its proof is mathematically sound: it evaluates the two antiderivatives and the
two base integrals, uses linearity for the zero mean, and proves monotonicity from Riemann sums.
It is not strictly closed for the same analysis-base reason, and its header says so. No
mathematical error was found in it, and nothing here repeats a known error: in particular this
file does not claim strict closure, does not use a finite grid as a substitute for the integral,
and does not assume `cos 2A < 1` anywhere.

This independent attempt differs in two useful ways. First, it proves SS4 a second time by a
direct product-to-sum identity on the difference of cosines (A.6), which cancels the shift
without splitting it into two separate means and makes the degenerate case transparent. Second,
it states explicitly the `lam`-independence of `C0` as a scope condition (the only hypothesis a
reader might otherwise supply silently), rather than leaving it implicit. The closure boundary is
the same, and is recorded honestly in Section D.

## Sources actually read

* [h4-k4-cnew-physical-per-circuit-impossible.md](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read**, sections 2 and 3 (equations (2.1), (2.2), (2.3)), section 7 (equation (7.1) and its
  two sentences), and the joins list (J-NFLAM, J-KEPLER, J-TRIG, J-DEF). This is the consumer
  and the task source ("section 7").
* [h4-k4-cnew-physical-per-circuit-impossible.chem.py](h4-k4-cnew-physical-per-circuit-impossible.chem.py):
  **read in full**, in particular `the_average_increment_is_p2_Lambda_s_plus_error` and
  `a_negative_average_forces_a_negative_increment`, to check the instances.
* [h6-shared-join-37-h-j-avg.md](h6-shared-join-37-h-j-avg.md) and
  [its program](h6-shared-join-37-h-j-avg.chem.py): **read in full**. The previous proof and its
  status note. Nothing here depends on it; it is read as the prior attempt, not as a premise.
* [H-CLOSURE.md](H-CLOSURE.md): **read**, the strict closure rule, to state the status honestly.
* [SHARED-JOIN-AUDIT.md](SHARED-JOIN-AUDIT.md): **read**, the rule that explicit analysis bases
  are not counted as strict, which fixes the status below.
* chemlean `docs/specs/language.md`: **read**, the entries for `@theorem`, `@main`, `unknown`,
  `given`, `show`, `turn`, `sin`, `cos`, `pi`, before writing the program.

No paper or textbook is quoted. [r2-g5-source-ledger.md](r2-g5-source-ledger.md) was **not**
read this session; the bracket and coefficient here come from the consumer's (2.2) and (2.3),
not from the ledger. No float run is used as evidence.

## Joins made by reading (none)

No assertion of another leaf or note is a premise. The inputs are the definitions of `J` and of
the average, which are the statement being proved, plus the elementary-calculus base B1 to B4 of
Appendix B. That base is stated here and is not read from any leaf or note, so it is not a read
join in the tree's sense; it is an explicit analysis base, which is the separate reason for the
non-strict status. In particular, the consumer's two program theorems are not used: their finite
cases are reproved in Section C, and their integral passage is Appendix A.5.

## A. The proof

### A.1 The antiderivatives

Fix real `X` and put `u(lam) = 2 lam + X`. By the chain rule (B3) and the derivatives in B1,

    d/dlam [ (1/2) sin(2 lam + X) ] = (1/2) cos(2 lam + X) * 2 = cos(2 lam + X),
    d/dlam [ -(1/2) cos(2 lam + X) ] = -(1/2) (-sin(2 lam + X)) * 2 = sin(2 lam + X).

These hold for every real `X`, in particular for `X = 0` and for `X = 2 A`.

### A.2 The two base integrals, and the shifted one

By the fundamental theorem (B4) applied to A.1 with `X = 0`,

    int_0^{2 pi} cos 2 lam dlam = [ (1/2) sin 2 lam ]_0^{2 pi}
        = (1/2)( sin 4 pi - sin 0 ) = (1/2)(0 - 0) = 0,
    int_0^{2 pi} sin 2 lam dlam = [ -(1/2) cos 2 lam ]_0^{2 pi}
        = -(1/2)( cos 4 pi - cos 0 ) = -(1/2)(1 - 1) = 0.

The endpoint values are B2: `4 pi = 0 + 2(2 pi)`, and `sin`, `cos` have period `2 pi`. This
proves SS1 and SS2.

For every real `A`, apply B4 to A.1 with `X = 2 A`:

    int_0^{2 pi} cos 2(lam + A) dlam = [ (1/2) sin(2 lam + 2 A) ]_0^{2 pi}
        = (1/2)( sin(4 pi + 2 A) - sin(2 A) ) = (1/2)( sin(2 A) - sin(2 A) ) = 0,

because `4 pi + 2 A = 2 A + 2(2 pi)` and `sin` has period `2 pi`. The sine integral is the same
computation with the cosine antiderivative. This proves SS3 for every real `A`, with no case
distinction. Continuity of `lam |-> cos 2(lam + A)` and `lam |-> sin 2(lam + A)` gives
Riemann integrability (B4), so both sides exist.

### A.3 The zero mean of `J`

By SS3, `avg cos 2(lam + A) = (1/(2 pi)) * 0 = 0`; by SS1, `avg cos 2 lam = 0`. The average is
linear (B4), so

    avg J = C0 [ avg cos 2(lam + A) - avg cos 2 lam ] = C0 (0 - 0) = 0

for every real `C0`, including `C0 = 0` and either sign. This proves SS4. No property of `A` is
used. In particular `A` in `pi Z` is included: there `cos 2(lam + A) = cos 2 lam` for every
`lam`, so `J` is identically zero and its average is zero. The degenerate advance needs no
separate treatment and `cos 2A < 1` is never assumed.

### A.4 Monotonicity and its contrapositive

Let `g` be Riemann-integrable on `[0, 2 pi]` and suppose `g(lam) >= 0` for every `lam`. Take any
sequence of tagged partitions whose mesh tends to zero. Every Riemann sum
`sum_j g(xi_j) (lam_j - lam_{j-1})` has nonnegative terms: `g(xi_j) >= 0` and each length
`lam_j - lam_{j-1} > 0`. So every Riemann sum is `>= 0`. The integral is their limit (B4), and a
limit of numbers `>= 0` is `>= 0`; hence `int_0^{2 pi} g >= 0`. Since `1/(2 pi) > 0`, also
`avg g >= 0`. This is the monotonicity of the integral, and it uses only integrability, not
continuity or an extreme-value theorem.

**Contrapositive.** Suppose `avg g < 0`. If `g(lam) >= 0` held for every `lam`, the previous
paragraph would give `avg g >= 0`, a contradiction. For real numbers, `g(lam) >= 0` is false
exactly when `g(lam) < 0`; hence some `lam` has `g(lam) < 0`. This proves SS5. The mirror is the
same argument applied to `-g`: if `g <= 0` pointwise then `-g >= 0`, so `avg(-g) = -avg g >= 0`
and `avg g <= 0`; hence `avg g > 0` gives a point with `g > 0`.

No case is lost: the argument covers every integrable `g`, of one sign, either sign, or zero
on part of the interval. It also covers the consumer's `g`, which is continuous at fixed slow
data and therefore integrable.

### A.5 The consumer's instance

Take `g(lam) = D0 v_old(lam)` at fixed slow data, with the consumer's decomposition (2.3),

    g(lam) = p^2 (Lambda s + J(lam)) + eps(lam),     |eps(lam)| <= M p^3,

and `J` the SS bracket with `C0 = (nu K/(4 pi gamma)) W^3`. By SS4, `avg J = 0`; by linearity
(B4) and `e0 = avg eps`,

    avg g = p^2 Lambda s + p^2 avg J + e0 = p^2 Lambda s + e0.

The pointwise bound `|eps| <= M p^3` gives `|e0| <= M p^3` by monotonicity of the integral
applied to `eps <= M p^3` and `-eps <= M p^3`. If `Lambda s < -M p`, then

    avg g = p^2 Lambda s + e0 <= p^2 Lambda s + M p^3 = p^2 (Lambda s + M p) < 0,

using `p^2 > 0`. By SS5 there is a `lam` with `g(lam) < 0`, i.e. `D0 v_old(lam) < 0`. If
`Lambda s > M p`, then `avg g >= p^2 (Lambda s - M p) > 0`, and the mirror of SS5 gives a `lam`
with `g(lam) > 0`. This is exactly the consumer's section 7 conclusion. The consumer's
`p^2 Lambda s`, its `M p^3` bound and its identification `e0 = avg eps` are its own inputs and
are unchanged here; the only extra property of `g` used is the pointwise-to-average step, which
is SS5.

### A.6 A second route to SS4: the difference of cosines as a sine

The product-to-sum identity (B1) gives, for every real `A` and `lam`,

    cos 2(lam + A) - cos 2 lam = -2 sin( (2(lam + A) + 2 lam)/2 ) sin( (2(lam + A) - 2 lam)/2 )
                              = -2 sin(2 lam + A) sin A.

By linearity (B4) and SS3,

    avg J = C0 * (-2 sin A) * avg sin(2 lam + A) = C0 * (-2 sin A) * 0 = 0.

This proves SS4 directly from the difference, without splitting it into two means. It also shows
the structure: for `A` not in `pi Z`, `J` is a nonzero multiple of the pure sine
`sin(2 lam + A)`, whose mean is zero; for `A` in `pi Z`, `sin A = 0` and `J` is identically zero.
This route assumes no case distinction and agrees with A.3.

### A.7 A cross-check by translation over a full period

Independently of evaluating an antiderivative, let `f(lam) = cos 2(lam + A)`. Then
`f(lam + pi/2) = cos(2 lam + pi + 2 A) = -cos(2 lam + 2 A) = -f(lam)`, using
`cos(x + pi) = -cos x` (B1). Also `f` has period `2 pi` (indeed period `pi`), so the integral
over any interval of length `2 pi` equals `I := int_0^{2 pi} f`. Change variables `u = lam + pi/2`
and use the period:

    I = int_{pi/2}^{2 pi + pi/2} f(u) du = int_0^{2 pi} f(u) du,
    I = int_0^{2 pi} f(lam) dlam = int_0^{2 pi} f(lam + pi/2) dlam = -int_0^{2 pi} f(lam) dlam = -I.

Hence `2 I = 0` and `I = 0`. This proves SS1 and SS3 again without evaluating `sin 4 pi`. It is a
check on the main route, not a replacement, and it uses the same base (periodicity, change of
variables and linearity, all in B4/B1).

## B. The elementary-calculus base

These four facts are the whole analytic input. They are stated here in the form used and are not
read from any leaf, note or paper.

* **B1 (the trigonometric functions).** `sin, cos : R -> R` are `C^1`, with `(sin)' = cos` and
  `(cos)' = -sin`; `sin 0 = 0`, `cos 0 = 1`; both have period `2 pi`; and the addition and
  product-to-sum formulas hold, in particular
  `cos(x + y) = cos x cos y - sin x sin y`, `cos(x + pi) = -cos x`, and
  `cos X - cos Y = -2 sin((X + Y)/2) sin((X - Y)/2)`.
* **B2 (exact full-turn values).** `sin 0 = 0`, `cos 0 = 1`, and by the period `2 pi`,
  `sin 4 pi = sin 0 = 0`, `cos 4 pi = cos 0 = 1` (likewise at `2 pi`).
* **B3 (chain rule).** For differentiable `F` and affine `u(lam) = a lam + b`, the derivative of
  `F(u(lam))` is `a F'(u(lam))`. Used only for `F = sin`, `cos` and `a = 2`.
* **B4 (the Riemann integral on a closed interval).** For a Riemann-integrable real function on
  `[a, b]`: the integral exists; it is linear; it is monotone (`f <= g` pointwise gives
  `int f <= int g`); the fundamental theorem holds for a `C^1` primitive `F`,
  `int_a^b F' = F(b) - F(a)`; and the integral is invariant under a translation of the interval
  over a full period of the integrand (the change of variables used in A.7).

There is no other input. The derivative and antiderivative computations are exact and are
re-checked in the program as far as chemlean can (the endpoint values at exact turns). The
existence, linearity, monotonicity and fundamental theorem of the Riemann integral are classical
analysis, stated here and not machine-checked; that is the one reason the file is not strictly
closed under H-CLOSURE.

## C. What the program checks

[h7-shared-2-h-j-avg-a1.chem.py](h7-shared-2-h-j-avg-a1.chem.py) is exact throughout: no float,
no `sorry`, no new read join. It checks:

* `the_full_turn_endpoint_values`: `cos 0 = cos 2 pi = cos 4 pi = 1` and
  `sin 0 = sin 2 pi = sin 4 pi = 0`, as exact values of `turn`, the endpoint values in A.2;
* `the_two_zero_means_give_a_zero_average`: the exact algebra of SS4, that two zero means give
  `avg J = 0` for every `C0`;
* `the_bracket_is_a_combination_of_the_base_means`: the expanded form
  `B = (cos 2A - 1) cos 2 lam - sin 2A sin 2 lam` and its zero mean when the two base means
  vanish, for every advance coefficient and every `C0`;
* `the_degenerate_advance_kills_the_bracket`: `cos 2A = 1` and `sin 2A = 0` give `B = 0` at
  every `lam`, the degenerate case `A` in `pi Z`;
* `nonnegative_increments_have_a_nonnegative_two_term_average` and
  `nonnegative_increments_have_a_nonnegative_four_term_average`: the finite two- and four-term
  cases of SS5, the first being the consumer's own finite check, reproved here;
* `nonpositive_increments_have_a_nonpositive_two_term_average`: the mirror used for the
  positive-average branch;
* `a_negative_average_forces_a_negative_increment` and
  `a_positive_average_forces_a_positive_increment`: the consumer's exact sign arithmetic,
  `avg g = p^2 Lambda s + e0` with `|e0| <= M p^3`, under `Lambda s < -M p` and `Lambda s > M p`.

It does **not** check the integral `int_0^{2 pi} cos 2 lam dlam = 0` itself, the passage from a
finite sum to the integral, or the monotonicity of the integral: chemlean has no integral. Those
are Appendix A on base B4. The program's header matches its printed output and says so. No new
chemlean proof rule is needed or used, and chemlean is not edited.

## D. The precise residual to strict closure

The mathematical argument is complete and has no open step. The residual is exactly two items,
neither a `sorry`, neither a read join, neither an open reduction of the claim:

1. **The analysis base B1 to B4 is stated, not machine-checked.** chemlean has no integral, so
   the integral evaluations, the linearity, the monotonicity and the fundamental theorem cannot
   be checked there. The program checks the discrete shadows it can (endpoints, exact algebra,
   finite monotonicity); the analytic steps are Appendix A and B. Under
   [SHARED-JOIN-AUDIT](SHARED-JOIN-AUDIT.md), an explicit analysis base is not counted as strict,
   so `strict_closed = false`.
2. **This is an independent attempt, not yet an independent check.** The tree's strict rule also
   asks a *second* agent to check the argument. This file can be that check of the earlier h6
   file, but it cannot independently check itself; that recheck is owed to whichever agent reviews
   attempt 1.

No claim is weakened to fit either item: SS4 is an exact zero for every real `A` and `C0`, and
SS5 is the full integral statement. When a reviewer confirms Appendix A and the consumer match,
this join can be promoted in the registry; the code and the mathematics will not change.
