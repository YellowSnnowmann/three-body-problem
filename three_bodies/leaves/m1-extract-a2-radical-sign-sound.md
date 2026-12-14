# m1-extract-a2-radical-sign-sound: mechanical micro-ledger for a2 under A

This is a read-only extraction, not a proof and not a closure. It breaks the exact
remaining claim of the child **a2-radical-sign-sound** under parent **A** into one-step
elementary obligations, keeps only those that are self-contained elementary implications
current chemlean can check, and names every excluded piece with the reason it is
ineligible. **a2 stays OPEN and parent A stays OPEN.** No node or leaf is closed, no
`sorry` is discharged, and no proof program is written or edited. This file is new.

## Read basis

- [`a2-radical-sign-sound.md`](a2-radical-sign-sound.md): the claim, the four theorem
  parts, and the stated joins J1 and J2. Read in full.
- [`a2-radical-sign-sound.chem.py`](a2-radical-sign-sound.chem.py): read in full. Its only
  `sorry` is `a_nonzero_sum_halts_and_zero_returns_zero`, which stands for Lemma a1.
- [`a1-sqrt-independence.md`](a1-sqrt-independence.md): the directly linked dependency
  ledger, read in full. It is the source of the blocker: the linear independence of
  square roots in pairwise distinct square classes is a hand proof, held as the named
  `sorry` `sqrt_independence`, and a cited literature item is named but **not read**.
- `three_bodies/b_radical_sign.py` and `_rational_sqrt` in
  `three_bodies/b_critical_energy.py`: read to fix the code's literal operations.
- [`LEAF_B.md`](../../LEAF_B.md) line 106 (node A, "Decide membership with its actual
  hypotheses") and [`m1-micro-inventory.md`](m1-micro-inventory.md): read for the parent
  and child framing. The two format exemplars
  [`m1-extract-b.md`](m1-extract-b.md) and
  [`m1-extract-what-is-left-is-open.md`](m1-extract-what-is-left-is-open.md): read for
  the row conventions.

**Joined by reading.** That `_rational_sqrt` is the exact rational square test used by
the merge, that `isqrt` is the library integer square root, and that the code's
`1 if value > 0 else -1` is a two-case sign return. No program checks these joins.
Besicovitch (1940) is **quoted by name only and not read**; nothing below rests on it.

## The exact remaining claim

Let `terms = [(a_1, x_1), .., (a_m, x_m)]` with each `a_i` a `Fraction` or int and each
`x_i` a positive `Fraction`; pairs with `a_i = 0` or `x_i = 0` are dropped. Let
`V = sum_i a_i sqrt(x_i)` be the true real value. The leaf claims:

1. **Merge.** If `r^2 = x_i/x_j` with `r` rational, then `a_i sqrt(x_i)` may be replaced
   by `(a_i r) sqrt(x_j)` without changing `V`; after the merge pass the representatives
   are pairwise not in rational square ratio, and the rational-square test is exact.
2. **Value zero.** Assuming a1, `V = 0` iff every merged coefficient is 0; the code
   returns 0 exactly in that case.
3. **Stop test.** If the loop returns at precision `b`, the returned number is `sign(V)`.
4. **Termination.** Assuming a1, a nonzero merged coefficient makes the loop return.

The load-bearing split is: clause 3 is sound **without** a1; clauses 2 (the "only if"
half) and 4 need a1. The mechanical eligible content is the merge algebra of exact
rationals, the exact bracket/quotient arithmetic, and the order reasoning of the stop
test. All of it is stated below as self-contained one-step implications; the joins that
supply their scalar antecedents are dropped, not claimed.

## Conventions

"One step" is one substitution, one order comparison, one addition of inequalities, one
division by a positive quantity, one product of nonnegative factors, or one Euclidean
quotient/remainder. A row's scalar antecedents are exact. Where a geometric/scalar
antecedent is itself a hand join (an `isqrt` spec, a floor identity, a floor bracket, a
real square root), it appears only as an explicit hypothesis of a self-contained
implication and is listed in the dropped section. No row states as a hypothesis the
conclusion it is meant to prove.

## Eligible ledger

### Group M: merge algebra and the exact rational-square relation

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| A2-M01 | `x` rational, `x > 0` | `x/x = 1` and `1 = 1^2` | divide by the nonzero `x`; `1*1 = 1` |
| A2-M02 | `x, y > 0` rational, `r` rational, `r != 0`, `r^2 = x/y` | `(1/r)^2 = y/x` | reciprocate both sides: `1/r^2 = y/x` |
| A2-M03 | `x, y, z > 0`, `r, s` rational, `r^2 = x/y`, `s^2 = y/z` | `(r s)^2 = x/z` | multiply the two equalities: `r^2 s^2 = (x/y)(y/z)` |
| A2-M04 | `x, y1, y2 > 0`, `r1, r2` rational nonzero, `r1^2 = x/y1`, `r2^2 = x/y2` | `y1/y2 = (r1/r2)^2` | divide the first equality by the second |
| A2-M05 | `x, y, r, t, u` real; `x > 0`, `y > 0`, `t >= 0`, `u >= 0`, `t^2 = x`, `u^2 = y`, `r >= 0`, `r^2 = x/y` | `t = r*u` | `t^2 = x = r^2 y = (r u)^2`, both sides `>= 0`; factor `(t-ru)(t+ru)=0` and `t+ru >= 0` |
| A2-M06 | `a, x, y, r, t, u, S` real; `t^2 = x`, `u^2 = y`, `t = r*u`; `V = S + a*t`, `V' = S + (a*r)*u` | `V = V'` | substitute `a*t = (a*r)*u` into the sum |
| A2-M07 | `a, x, t` real; `x >= 0`, `t >= 0`, `t^2 = x`; `a = 0` or `x = 0` | `a*t = 0` | if `a = 0` the product is 0; if `x = 0` then `t = 0` from `t >= 0`, `t^2 = 0` |
| A2-M08 | `m, n` positive integers; `p = m^2`, `q = n^2` | `p/q = (m/n)^2` | substitute `p`, `q`: `m^2/n^2 = (m/n)^2` |
| A2-M09 | none (exact rational constants) | `8 = 2^2*2`, `12 = 2^2*3`, `1/2 = (1/2)^2*2` | exact integer and fraction multiplication in each |

### Group B: the exact bracket and `isqrt` arithmetic

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| A2-B01a | integers `p >= 0`, `q > 0`; `n = p // q`, `r = p - n*q` | `p = n*q + r` and `0 <= r < q` | Euclidean quotient/remainder (division algorithm) |
| A2-B01b | `p = n*q + r`, `0 <= r < q`, `q > 0` | `n <= p/q < n + 1` | divide `p = n q + r` by `q > 0` and add `n` |
| A2-B02 | `x = num/den` a `Fraction` with `num > 0`, `den > 0`; `b >= 0` integer | `(num << 2b) = num * 4^b` and `x * 4^b = (num * 4^b)/den` | shifting left by `2b` multiplies by `2^(2b) = 4^b`; substitute `x = num/den` |
| A2-B03 | integers `s, n`, real `N`; `s^2 <= n`, `n <= N`, `N < n+1`, `n+1 <= (s+1)^2` | `s^2 <= N < (s+1)^2` | chain the two pairs of inequalities through `n` and `n+1` |
| A2-B04 | real `s, t`; `s >= 0`, `t >= 0`, `s^2 <= t^2` | `s <= t` | `t^2-s^2 = (t-s)(t+s) >= 0` and `t+s >= 0`; if `t+s = 0` then `s = t = 0` |
| A2-B05 | real `s, t`; `s >= 0`, `t >= 0`, `t^2 < (s+1)^2` | `t < s+1` | `(t-(s+1))(t+(s+1)) < 0` and `t+(s+1) > 0` |
| A2-B06 | real `s, t`; `s >= 0`, `s <= t`, `t < s+1` | `0 <= t - s < 1` | subtract `s` from both inequalities |

### Group C: the stop test's finite error and sign arithmetic

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| A2-C01 | real `a_i, u_i, s_i, V`; `V = sum_i a_i u_i`; `t_i = 2^b u_i`; `S = sum_i a_i s_i`; `e_i = t_i - s_i` | `2^b V - S = sum_i a_i e_i` | distribute `2^b` over the finite sum and subtract termwise |
| A2-C02 | real `a, e`; `0 <= e < 1` | `abs(a*e) <= abs(a)` | `abs(a*e) = abs(a)*e <= abs(a)` since `abs(a) >= 0`, `e <= 1` |
| A2-C03 | finite `m`; real `a_i, e_i` with `0 <= e_i < 1` for each `i` | `abs(sum_i a_i e_i) <= sum_i abs(a_i)` | triangle inequality, then A2-C02 term by term |
| A2-C04 | `D = sum_i abs(a_i)` over a finite list | `D >= 0` | a finite sum of nonnegative absolute values |
| A2-C05 | real `S, E`; `D >= 0`; `abs(S) > D`; `abs(E - S) <= D` | `E != 0` and `sign(E) = sign(S)` | if `S > 0` then `E >= S - D > 0`; if `S < 0` then `E <= S + D < 0`; `abs(S) > D` excludes `S = 0` |
| A2-C06 | integer `b >= 0` | `2^b > 0` | a positive integer to a nonnegative power |
| A2-C07 | real `c, E`; `c > 0` | `sign(c*E) = sign(E)` | multiplying an inequality by `c > 0` preserves order |
| A2-C08 | real `S, V`; integer `b >= 0`; real `D >= 0`; `abs(S) > D`; `abs(2^b V - S) <= D` | `S != 0` and `sign(V) = sign(S)` | A2-C05 gives `sign(2^b V) = sign(S)`; A2-C06, A2-C07 give `sign(2^b V) = sign(V)` |
| A2-C09 | `S != 0`; `sign(V) = sign(S)`; the code returns `1` if `S > 0` and `-1` if `S < 0` | the returned value equals `sign(V)` | two-case substitution: `S > 0` gives `1`, `S < 0` gives `-1`, and `S != 0` is the only split needed |
| A2-C10 | every merged coefficient `a_i = 0`; `V = sum_i a_i u_i` with `u_i >= 0` | `V = 0` | each summand `a_i u_i = 0`; a finite sum of zeros is zero |

## Coverage of every case of a2's claim

| Clause or case of the claim | Where it enters | Status |
|---|---|---|
| Merge: `x/x` is a rational square (reflexive) | A2-M01 | eligible |
| Merge: inverse of a rational square ratio is one (symmetric) | A2-M02 | eligible |
| Merge: product of rational square ratios is one (transitive) | A2-M03 | eligible |
| Merge: a match, if any, is unique (scan order irrelevant) | A2-M04 for the algebra | eligible; the code-invariant and scan reading are **dropped**, D-06 |
| Merge: replacement leaves `V` unchanged | A2-M05, A2-M06 | eligible |
| Merge: dropping `a = 0` or `x = 0` leaves `V` unchanged | A2-M07 | eligible |
| Merge: reps pairwise inequivalent after the pass | none | **dropped**, D-06 (and D-02) |
| Square test, forward: squares give a rational square | A2-M08, A2-M09 | eligible |
| Square test, converse: a rational square has square numerator and denominator | none | **dropped**, D-02 |
| Bracket: code expression is `floor(x 4^b)` | A2-B01a, A2-B01b, A2-B02 | eligible given the library `isqrt`/floor joins (D-03, D-04) |
| Bracket: `s^2 <= N < (s+1)^2` | A2-B03 | eligible giving `isqrt` result as hypothesis (D-03) |
| Bracket: `0 <= sqrt(x) 2^b - s < 1` | A2-B04, A2-B05, A2-B06 | eligible given the real square root as hypothesis (D-05) |
| Stop test: `2^b V - S_b = sum a_i e_i` and its `D` bound | A2-C01, A2-C02, A2-C03, A2-C04 | eligible |
| Stop test: `abs(S_b) > D` forces `sign(V) = sign(S_b)` | A2-C05, A2-C06, A2-C07, A2-C08 | eligible |
| Stop test: the code's return equals `sign(V)` | A2-C09 | eligible given the two-case return face (D-15) |
| Value zero, "if": all merged coefficients zero gives `V = 0` | A2-C10 | eligible |
| Value zero, "only if": `V = 0` forces all merged coefficients zero | none | **dropped**, D-01 |
| Code returns 0 exactly when the merged list is empty | none (arithmetic part is A2-C10) | **dropped**, D-07 |
| Termination with a nonzero merged coefficient | none | **dropped**, D-08 |
| Empty input / all terms dropped | A2-C10 with an empty sum | eligible |
| One term, several reps, match and no-match cases | A2-M05, A2-M06, A2-M07, A2-C10 | eligible (the loop control that chooses them is D-06) |
| Input-domain correction (`x_i` must be a `Fraction`) | none | **dropped**, D-10 |
| Regression grid, oracle and close-call cases | none | **dropped**, D-11 and D-12 |
| Running time bound | none | **dropped**, D-13 (not claimed even by a2) |

## Dropped pieces and why each is ineligible

- **D-01. Lemma a1 (linear independence of distinct square classes).** The named hand join
  J1 and the `sorry` `a_nonzero_sum_halts_and_zero_returns_zero`. The source is
  Besicovitch (1940), **quoted by name only and not read**; the actual proof is the
  multiquadratic-field hand proof in `a1-sqrt-independence.md`, held there as the named
  `sorry` `sqrt_independence`. It is what converts "all merged coefficients zero" into
  "`V = 0`", and it is the only thing that makes a nonzero-coefficient list with `V = 0`
  impossible. **Ineligible: cited mathematical source and unproved read-only join.** No
  row above uses it; clause 2's "only if" half stays open with it.
- **D-02. Exactness converse of the rational-square test.** "If `p/q` is a rational
  square in lowest terms then `p` and `q` are integer squares" needs uniqueness of the
  reduced fraction (equivalently a coprime-divisibility step). This is not one
  substitution or order step and no chemlean certificate checks divisibility. It is what
  makes the test accept a rational square and what makes "no match" mean "not in rational
  square ratio". **Ineligible: unproved number-theoretic read join for this ledger.** Only
  the forward direction is A2-M08.
- **D-03. The `isqrt` specification (J2).** "`isqrt(n)` is `floor(sqrt(n))` for integer
  `n >= 0`", read from the Python documentation. It supplies `s^2 <= n < (s+1)^2` from
  `s = isqrt(n)`. **Ineligible: unproved read-only join (library documentation).** Rows
  A2-B03, A2-B04, A2-B05 take its conclusion as an explicit hypothesis.
- **D-04. The floor identity for the code's `//`.** That
  `(x.numerator << 2b) // x.denominator` equals `floor(x 4^b)` for a positive-denominator
  `Fraction`. Its arithmetic core is A2-B01a, A2-B01b and A2-B02; the identification of
  the code's expression with the floor is read from the code. **Ineligible: unproved
  read-only (code) join.**
- **D-05. The real square root as a function.** That `sqrt(x) 2^b` exists, is
  nonnegative, has square `x 4^b`, and is monotone. The extraction rows A2-B04 to A2-B06
  replace it by the elementary order content over a real `t` with `t >= 0`, `t^2 = N`;
  the existence and identification of that `t` with `sqrt(x) 2^b` is a real-analysis
  join, not checked. **Ineligible: unproved read-only join (real analysis).**
- **D-06. The merge loop and scan invariant.** That the dict scan stops at the first
  match, that a unique match makes scan order irrelevant, and that the representative
  list stays pairwise inequivalent after each insertion (`break`/`else`, dict order, the
  loop invariant). This is code-level structural reading; the pairwise-inequivalence
  conclusion also needs D-02. **Ineligible: unproved read-only (code) join and D-02.**
  A2-M04 is only the algebra behind match uniqueness.
- **D-07. Code fact "the only `return 0` is the empty merged list".** That the code
  returns 0 exactly when the merged coefficient list is empty is read from the two
  branches of `radical_sign`. **Ineligible: unproved read-only (code) join.** The
  arithmetic half (all merged coefficients zero implies `V = 0`) is A2-C10.
- **D-08. Termination (clause 4).** Needs a1 to know `V != 0`, then an Archimedean choice
  of `b` with `2^b abs(V) > 2D`, and then that the doubling sequence `b = 16, 32, ...`
  reaches such a `b`. The choice of `b` is real analysis. **Ineligible: cited source
  (a1, D-01) and external analysis.** No termination row is kept.
- **D-09. "Running time / number of doublings".** a2 explicitly claims no bound (the
  bound would involve a root separation that can be tiny). **Ineligible: open external
  analysis; there is no obligation to extract.**
- **D-10. Input-domain correction (`x_i` must be a `Fraction`).** a2 corrects the
  statement: a plain `int` radicand makes `x / rep` a float and `_rational_sqrt` fails.
  This is a type/domain precondition on the caller, not a mathematical implication.
  **Ineligible: structural input and float behaviour.**
- **D-11. The regression grid and the independent oracle.**
  `floor_root_brackets_the_root` and `the_stop_test_is_never_wrong_on_a_grid` are finite
  grid checks, and the oracle compares `a^2 x` with `b^2 y` on hand-picked small cases.
  **Ineligible: numerical/grid evidence.** A finite grid does not cover all `x` and `b`;
  a2 itself says the grid is evidence, not the proof.
- **D-12. The named cancellation and close-call cases.** `sqrt 2 + sqrt 8 - 3 sqrt 2 = 0`,
  `sqrt 12 - 2 sqrt 3 = 0`, `sqrt(1/2) - sqrt(2)/2 = 0`, the `sqrt 30` and `sqrt 5`
  comparisons, and `99 sqrt 2` versus `140`, `70 sqrt 2` versus `99`. These are checked
  instances and hand-known signs, not the general claim. **Ineligible: numerical/instance
  evidence.** The exact square-factor identities behind them are A2-M09; the sign
  instances are not obligations of the general theorem.
- **D-13. "Returns 0 iff all merged coefficients are 0" as a code statement.** The
  "if" direction is A2-C10; the "only if" direction is the code reading D-07 combined
  with a1, and the link to the true value zero is D-01. **Ineligible: code join plus
  cited source.**
- **D-14. Docstring and `pytest` housekeeping.** The duplicated docstring line in
  `b_radical_sign.py` and a proposed `tests/test_b_radical_sign.py` are not mathematics.
  **Ineligible: out of scope for the claim.**
- **D-15. The literal loop control flow.** `bits = 16` then `bits *= 2`, the `while
  True`, the `abs(value) > sum(abs(a))` test, and the `1 if value > 0 else -1` return
  face are read from the code. A2-C09 takes the two-case return face as an explicit
  hypothesis. **Ineligible as a mathematical step: unproved read-only (code) join.**

## What this ledger does and does not do

- It isolates the **only** mechanical part of a2: the merge algebra of exact rationals,
  the exact quotient/remainder bracket, and the finite error/sign arithmetic of the stop
  test.
- It does **not** prove a1, so it does not prove clause 2's "only if" half or clause 4
  (termination). It does not prove the exactness converse of the rational-square test,
  the `isqrt`/floor identities, the real square-root extraction, or the merge loop
  invariant. Those are dropped with named reasons.
- It writes no proof program and edits no existing file. Every `sorry`, open reduction and
  hand join of a2 and a1 remains open.
- **No strict closure is claimed.** The eligible rows are one-step implications; several
  take dropped joins as explicit scalar antecedents, which is allowed, but the joins
  themselves are not claimed. Child **a2 stays OPEN** and parent **A stays OPEN**.
