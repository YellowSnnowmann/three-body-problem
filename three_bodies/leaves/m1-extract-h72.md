# m1-extract-h72: mechanical micro-ledger for H72 under parent H7

Read-only extraction. This file writes no proof program and edits no existing file. It splits the
exact remaining claim of child `H72` under parent **H7** into elementary obligations with one proof
step each, and it names every piece that is not eligible and why. It claims no strict closure.

## Sources read

- [`notes/186-b-rational-returns.md`](../notes/186-b-rational-returns.md) section 3, the whole
  child, plus the H7 setup in section 1 and the orbit bounds stated in section 2 (H71), lines
  25-110. This is the only note read in full.
- The directly linked pieces needed to parse the child's objects and its blockers:
  - [`notes/74-b-prime-frequencies.md`](../notes/74-b-prime-frequencies.md) lines 78-110: the
    order convention (`s = R^(-1/2)`, order by powers of `s`), the truncation statement
    `J = B + O(R^(-3))`, `|J(t)-J(0)| = O(s^(m-2))`, and the derivative order `m+1`.
  - [`notes/122-b-eccentric-clock.md`](../notes/122-b-eccentric-clock.md) lines 88-170: the order
    convention `s = R^(-1/2)`, the leading order two term, the truncation `J_p` through order `p`,
    and the normalization by `lambda` (lengths times `lambda`, velocities over `sqrt(lambda)`,
    time times `lambda^(3/2)`).
  - [`notes/130-b-near-circles.md`](../notes/130-b-near-circles.md) section 5, lines 217-239: the
    rotating binary frame, normalization of lengths by the initial binary radius and velocities by
    `sqrt(r)`, and the note that the frame costs finitely many algebraic operations and square
    roots.
  - [`notes/185-b-shrinking-band.md`](../notes/185-b-shrinking-band.md) section 2, lines 53-75, for
    the units and uniform bounds that H7 uses; the specific `R >= const S` and
    `int R^(-2) dtime = O(x)` bounds consumed by H72 are stated in note 186 section 2 (H71).
- [`m1-micro-inventory.md`](m1-micro-inventory.md) row `H72`: "no dedicated leaf; note 186 only".
- `LEAF_B.md` H6/H7 block, lines 164-210: H7 is HAND; H72 is "Transport both finite energy
  expansions back to launch".
- chemlean `docs/specs/language.md`, only to decide what the current prover can express
  (exact rational arithmetic, order, powers, substitution, quotient and remainder).

I opened no other leaf for this ledger. H71, notes 74, 122, 130 and 185 are hand arguments or
read joins, not program-checked dependencies of H72.

## The exact remaining claim of H72

In the H7 setup (`G = 1`, floor one, fixed positive rational masses, first two unequal with sum
one, `S` the launch radius of the third body from the pair centre, `x = S^(-1/2)`), consider the
physical averaging series of note 74 and the polynomial clock of note 122 **separately**, each after
its constant per-orbit normalization. Then:

1. **(a) Normalization.** Each normalization is a constant change for the orbit, with scale factor
   tending to one. The variables `w = N.z`, `T = |N x z|^2` and the two conditions
   `1-(k.N)^2 >= mu`, `1-(k.m)^2 >= mu` are unchanged.
2. **(b) Truncation change.** For either series and every integer `l >= 5`, the truncation through
   order `l` has time derivative `O_l(R^(-(l+1)/2))` on the stopped interval; the clock carries an
   additional bounded factor `1/r`. Its change over the stopped interval is `O_l(x^(l-2))`.
3. **(c) Transport to launch.** At the stop radius `S^n` the truncation is `O_l(S^(-n))`, because
   the series starts at order two in the inverse square root of the radius. With `n > l`, each
   truncation at launch is `O_l(x^(l-2))`.
4. **(d) Equation (4).** Taking `l` larger than any prescribed fixed order `k` and dropping the
   tail gives, for each series in its own scale,
   `sum of orders below k = O_k(x^k)`.
5. The two series are **not** equated. The common physical endpoint and the claim that both would
   have to vanish to every fixed order on a sequence of counterexamples is the use made of (4); it
   is not itself an estimate of H72.

The exponent bookkeeping in (d) needs the exact condition `l - 2 >= k`, that is `l >= k + 2`, not
merely `l > k`; the note's "l larger than k" is made exact here. This is a condition on the
truncation order, not a weakened conclusion.

## Eligible obligations

Every row is a self-contained implication over the reals. Hypotheses are exact scalar antecedents;
no row assumes (a), (b), (c), (d), equation (4), the existence of either series, or its own
conclusion. In the route column, `rule` means the row is the kind of exact power, order, division,
substitution or quotient/remainder step chemlean already checks in its scalar programs; no H72
program exists, so no row is marked `shown` and none was separately run.

| id | exact hypotheses | exact conclusion | one proof step | supplies | chemlean route |
|---|---|---|---|---|---|
| H72-01 | `S > 0`, `x = S^(-1/2)` | `x > 0` and `S = x^(-2)` and `1/S = x^2` | substitute `x^2 = 1/S`; a positive square root is positive | (c), change of variable | rule · substitution, negative power |
| H72-02 | `R > 0`, `l = 5` | `R^(-(l+1)/2) = R^(-3) = R^(-2) * R^(-1)` | exponents: `-2 + (-1) = -3` | (b), split off the `R^(-2)` budget | rule · exponent addition |
| H72-03 | `R > 0`, `c > 0`, `S > 0`, `R >= c*S` | `R^(-1) <= 1/(c*S)` | take positive reciprocals; `R >= c*S > 0` reverses to `1/R <= 1/(c*S)` | (b), factor `R^(-1)` against the budget | rule · reciprocal reverses order |
| H72-04 | `S > 0`, `x = S^(-1/2)`, `c > 0` | `1/(c*S) = x^2/c` | substitute `1/S = x^2` | (b), write the factor in `x` | rule · substitution |
| H72-05 | `R > 0`, `c > 0`, `S > 0`, `R >= c*S`, `l = 5` | `R^(-(l+1)/2) <= (1/c) * x^2 * R^(-2)` | H72-02, then H72-03 and H72-04, multiplied by `R^(-2) > 0` | (b), pointwise derivative order at `l = 5` | rule · compose power split, reciprocal, substitution |
| H72-06 | `R > 0`, `c > 0`, `S > 0`, `R >= c*S`, `l = 7` | `R^(-(l+1)/2) <= (1/c^2) * x^4 * R^(-2)` | `R^(-4) = R^(-2)*R^(-2)`; `R^(-2) <= (c*S)^(-2) = x^4/c^2`; multiply by `R^(-2) > 0` | (b), pointwise derivative order at `l = 7` | rule · exponent and order |
| H72-07 | `x > 0`, `l = 5` | `x^2 * x = x^3 = x^(l-2)` | exponents: `2 + 1 = 3 = l - 2` | (b), change is `O(x^(l-2))` | rule · exponent addition |
| H72-08 | `x > 0`, `l = 7` | `x^4 * x = x^5 = x^(l-2)` | exponents: `4 + 1 = 5 = l - 2` | (b), change is `O(x^(l-2))` | rule · exponent addition |
| H72-09 | `0 < r_min <= r`, `R > 0`, `|g| <= C * R^(-3)` | `|g/r| <= (C/r_min) * R^(-3)` | `1/r <= 1/r_min` and multiply; `r > 0` | (b), clock's bounded factor `1/r` | rule · reciprocal bound, positive multiplication |
| H72-10 | `S > 0`, `x = S^(-1/2)`, `n = 6` | `S^(-n) = x^(2n) = x^12` | `S^(-6) = (S^(-1/2))^12` | (c), stop error in powers of `x` | rule · power of a power |
| H72-11 | `S > 0`, `x = S^(-1/2)`, `n = 8` | `S^(-n) = x^(2n) = x^16` | `S^(-8) = (S^(-1/2))^16` | (c), stop error in powers of `x` | rule · power of a power |
| H72-12 | integers `n`, `l` with `n > l >= 0` | `2n > l - 2` | `n > l` gives `2n > 2l`; `2l >= l - 2` because `l >= -2` | (c), stop error below the launch error | rule · order arithmetic |
| H72-13 | `0 < x <= 1`, `l = 5`, `k = 3`, `n = 6` | `x^(2n) = x^12 <= x^(l-2) = x^3 = x^k` | `0 < x <= 1` and `12 >= 3`; a larger exponent gives a smaller power | (c), stop error absorbed in `O(x^3)` | rule · order of powers on `(0,1]` |
| H72-14 | `0 < x <= 1`, `l = 7`, `k = 5`, `n = 8` | `x^(2n) = x^16 <= x^(l-2) = x^5 = x^k` | `0 < x <= 1` and `16 >= 5` | (c), second concrete instance | rule · order of powers on `(0,1]` |
| H72-15 | `A >= 0`, `B >= 0`, `0 < x <= 1`, `|T_stop| <= A*x^(2n)`, `|Delta| <= B*x^(l-2)`, `2n >= l - 2`, `T_launch = T_stop - Delta` | `|T_launch| <= (A+B) * x^(l-2)` | triangle inequality and `x^(2n) <= x^(l-2)` | (c), launch truncation from stop value and change | rule · triangle inequality and order |
| H72-16 | `0 < x <= 1`, integers `k <= j` | `x^j <= x^k` | a larger exponent gives a smaller power | (d), every tail monomial is `O(x^k)` | rule · order of powers on `(0,1]` |
| H72-17 | `0 < x <= 1`, fixed real `a_k,...,a_l`, `tail(x) = sum_{j=k}^{l} a_j*x^j` | `|tail(x)| <= (sum_{j=k}^{l} |a_j|) * x^k` | triangle inequality and H72-16 for each `j` | (d), the dropped tail | rule · finite triangle and power order |
| H72-18 | `0 < x <= 1`, fixed real `a_0,...,a_l`, `P(x) = sum_{j=0}^{l} a_j*x^j`, `Q(x) = sum_{j=0}^{k-1} a_j*x^j`, `|P(x)| <= A*x^(l-2)`, `l - 2 >= k` | `|Q(x)| <= (A + sum_{j=k}^{l} |a_j|) * x^k` | `P = Q + tail`; subtract, triangle, use H72-17 and `x^(l-2) <= x^k` | (d), equation (4) at concrete fixed `k,l` | rule · quotient/remainder and triangle |
| H72-19 | `mu > 0`, `T >= mu`, `1/2 <= c <= 2`, `T' = c*T` | `T' >= mu/2` | multiply `T >= mu` by `c >= 1/2`; `T' = cT` | (a), scale factor near one preserves a lower bound | rule · order multiplication by a positive |
| H72-20 | `E <= -1/4`, `lambda = -2*E` | `lambda >= 1/2 > 0` | multiply the inequality by `-2 < 0`, reversing it | (a), clock normalization positivity | rule · order multiplication by a negative |
| H72-21 | `lambda > 0`, `S > 0` | `lambda*S > 0` | a product of positive numbers is positive | (a), normalized initial radius `lambda*S` | rule · product of positives |

H72-01 to H72-21 are all the elementary arithmetic that remains once the analytic inputs are
named. The two concrete instances `l = 5` and `l = 7` stand for the fixed truncation orders; the
general symbolic-`l` identity is D-EXP-SCHEMA below, not a row.

## Coverage of the claim

- **(a).** H72-19 gives only the scalar arithmetic of a scale factor near one, and H72-20 and
  H72-21 give the positivity of `lambda = -2E` and of the normalized radius `lambda*S`. The exact
  invariance of `w`, `T` and (2) is D-SCALE, and the identification of the clock's `lambda`, its
  normalized energy and time scale is D-CLOCK-NORMALIZATION. So (a) is **not** proved here; only
  its positivity and near-one arithmetic are eligible.
- **(b).** H72-02 to H72-06 split `R^(-(l+1)/2)` into the `R^(-2)` factor times `x^(l-3)` at
  `l = 5, 7`; H72-07 and H72-08 multiply that factor by the integral budget's `x` to give
  `x^(l-2)`. H72-09 carries the clock's `1/r`. The derivative bound itself is D-SERIES-DERIV, the
  interval bound `R >= const S` is D-H71-BOUNDS, and the time integration that turns the pointwise
  bound into an interval change is D-INTEGRATION (A06). So (b) is **not** proved here.
- **(c).** H72-10 to H72-14 turn the stop error `S^(-n)` into `x^(2n)` and place it below
  `x^(l-2)` for the concrete choices `(l,n) = (5,6)` and `(7,8)`; H72-15 assembles the launch
  truncation by the triangle inequality. The stop at radius `S^n` is D-H71-STOP, and "starts at
  order two in the inverse square root" is D-SERIES-STRUCTURE. So (c) is **not** proved here.
- **(d).** H72-16, H72-17 and H72-18 perform the quotient/remainder extraction at `(k,l) = (3,5)`
  and, through the same rows, `(5,7)`: the truncation at launch is `O(x^(l-2))`, the terms of order
  `k` and above are `O(x^k)`, and the remainder below `k` is `O(x^k)`. The launch bound is part
  (c) and is not derived again. The general symbolic statement for arbitrary `k,l`, the uniformity
  of `O_k` along the counterexample sequence, and the sequence-dependent coefficients are
  D-SCHEMA-4 and D-SEQUENCE. So (d) is **not** proved here.
- **The use of (4).** The common physical endpoint, the statement that both series would vanish to
  every fixed order on a sequence of counterexamples, and the exclusion of simultaneous vanishing
  are H73's argument. They are D-TWO-SERIES below and are not obligations of H72.

Every clause (a) to (d) and the restriction that the series are not equated is either covered by
an eligible row or named in DROPPED. Nothing is left unaccounted for.

## DROPPED (ineligible, with reason)

**D-SERIES-CONSTRUCTION.** The existence of the two formal series: the finite averaging of note 74
with zero-mean primitives `chi` and successive transformations `P`, and the recurrence and Lie
transform `T` of note 122, with each bracket vanishing through the stated order. Reason: a cited
mathematical source read from notes 74 and 122, and formal construction plus bracket cancellation.
Neither is scalar algebra, and neither is proved in any program read here.

**D-SERIES-DERIV.** The time derivative bound `O_l(R^(-(l+1)/2))` from "formal bracket cancellation
and Taylor remainder on the compact domain of section 2", and the clock's extra `1/r`. Reason:
external analysis: differentiation of the formal series, Taylor remainder, and compact-domain
majorants. H72-05, H72-06 and H72-09 keep only the scalar order arithmetic once such a derivative
bound is granted.

**D-INTEGRATION.** Integrating the pointwise bound `O_l(R^(-(l+1)/2))` against
`int R^(-2) dtime = O(x)` to obtain a change `O_l(x^(l-2))` on the stopped interval, and the same
step for the clock. Reason: it requires FTC2 / definite integrals, which is A06 and is explicitly
ineligible in this extraction. Monotonicity of the integral is the same obstruction. H72-07 and
H72-08 only record the exponent product `x^(l-3) * x = x^(l-2)` that this dropped step consumes.

**D-H71-BOUNDS.** `R >= const S`, `R*|V|^2 = O(1)` and `int R^(-2) dtime = O(x)` on the stopped
interval. Reason: hand joins stated in note 186 section 2 (H71), read and not rechecked. H71 has no
dedicated leaf and is an unproved sibling child.

**D-H71-STOP.** Reaching radius `S^n` for each fixed `n > 1` before accumulating the stated angle,
and stopping there. Reason: hand proposition H71, an unproved dependency. H72-10 to H72-15 assume
the stop but do not produce it.

**D-SERIES-STRUCTURE.** "It starts at order two in inverse square root of the radius", so at
`R = S^n` the truncation is `O_l(S^(-n))`. Reason: a structural fact of the note 74 and note 122
series (leading order two, `J = B + O(R^(-3))`). It is read from the notes, not proved by a scalar
program. H72-10 and H72-11 keep only the power arithmetic `S^(-n) = x^(2n)`.

**D-SCALE.** The exact invariance of `w = N.z`, `T = |N x z|^2` and the two conditions (2) under
the constant per-orbit scaling by the initial binary radius and the rotation to the binary frame,
with scale factors tending to one (note 130 section 5). Reason: read-only join, and it needs
vector algebra, cross products and a rotation (hence A15's trigonometry or an equivalent
orthogonal-map fact) outside chemlean's scalar fragment. The frame is built by finitely many
algebraic operations and square roots, as note 130 says, but its invariance argument is not
elementary scalar algebra. H72-19 keeps only the scalar fact that a factor near one preserves a
positive lower bound.

**D-CLOCK-NORMALIZATION.** `lambda = -2E`, the statement that the physical energy in the clock's
units is `nu*E`, the normalized initial radius `lambda*S`, the time scale `lambda^(3/2)` and the
normalized energy `-n/2`. Reason: read join from note 122 section 3 and the units of note 95; the
identification is not derived here. H72-20 and H72-21 keep only positivity.

**D-EXP-SCHEMA.** The general symbolic exponent arithmetic for arbitrary integer `l`: the identity
`R^(-(l+1)/2) = R^(-2) * R^((3-l)/2)`, the bound `R^((3-l)/2) <= (c*S)^((3-l)/2)` for `l >= 5`,
the substitution `(c*S)^((3-l)/2) = c^((3-l)/2) * x^(l-3)`, the product `x^(l-3) * x = x^(l-2)`,
and the comparison `2n` against `l - 2`. Reason: chemlean has no symbolic integer exponent
variables in this form; only the concrete instances H72-02 to H72-14 are expressible. The schema is
outside the prover's fragment, not a mathematical gap.

**D-SCHEMA-4.** The general equation (4) for arbitrary fixed `k` and `l >= k + 2` with the
sequence-dependent coefficients and a uniform constant `A`. Reason: same symbolic-order limitation
as D-EXP-SCHEMA, together with D-SEQUENCE. H72-16 to H72-18 give only the concrete quotient and
remainder at `(k,l) = (3,5)` and `(5,7)`.

**D-SEQUENCE.** The uniformity of all `O` constants along the unbounded counterexample sequence,
and the coefficient limits (for example the leading order-two coefficient tending to zero) that
make (4) an asymptotic statement rather than a fixed-polynomial identity. Reason: quantifier
uniformity and a limit, external analysis. No eligible row takes a sequence as a variable.

**D-TWO-SERIES.** The demand that the two series not be equated, and the use of a common physical
endpoint to show both would have to vanish to every fixed order on a sequence of counterexamples.
Reason: this is the hand argument of H73, not an estimate of H72, and it is a read join between
two different expansions. H72's rows apply to each series separately and never compare them.

**D-NUM.** Any float run or numerical order test. Reason: the child uses none as proof, and this
ledger uses none.

**D-A06.** Empty among eligible rows; it occurs only inside D-INTEGRATION, which is dropped.

**D-A15.** Trigonometry is used only by the binary-frame rotation in D-SCALE, which is dropped.

**D-WAVE.** No wave-integral composition or phase averaging is used by H72; empty for this child.

## What this does and does not do

This file isolates 21 eligible elementary obligations. They are the power, order, reciprocal,
substitution, triangle and quotient/remainder arithmetic that the transport estimate needs; none
was separately run because no H72 program exists. They do **not** prove (a), (b), (c) or (d). The
series construction, the differentiation of the series, the time integration (A06), the H71 orbit
bounds and stop, the series' order-two structure, the scaling and rotation invariance (A15), the
clock normalization, the general exponent schema, the general equation (4) and the sequence
uniformity all remain in DROPPED, unweakened and unproved. The common-endpoint argument is H73's.
No existing file was edited and no chemlean program was written. This is not a strict closure.
