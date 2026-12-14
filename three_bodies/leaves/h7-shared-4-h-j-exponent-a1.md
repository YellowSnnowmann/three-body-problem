# h7-shared-4-h-j-exponent-a1: the `p`-exponent comparison, independent attempt 1

Shared join **H-J-EXPONENT**. The exact claim is

    for 0 < p < 1 and real M > 12:     p^5 > p^M,

To be proved by the reduction the task names,

    p^M < p^12 < p^5,

with the sharper threshold `M > 5` that the consumer's own text states.

Program: [h7-shared-4-h-j-exponent-a1.chem.py](h7-shared-4-h-j-exponent-a1.chem.py).
It checks the exponent algebra exactly and proves the whole **integer** family `p^(13+k) < p^5`
(`k >= 0`) by induction; it cannot check the real-exponent step, which is the standard analysis
base written out below.

**Status: proved; `strict_closed = false`, for the tree's analysis-base reason.** There is no
`sorry`, no join made only by reading, no open reduction, and no missing case. The single input
that chemlean cannot check is the strict monotonicity of the real exponential, from which the
real-power comparison follows; Appendix A proves it from the power series, but the language has
no real power of an unknown and no `exp`/`log` of an unknown, so the machine cannot see it. This
is the same bar the tree records for [h6-shared-join-30-h-j-trig](h6-shared-join-30-h-j-trig.md)
and for the earlier write-up [h6-shared-join-41-h-j-exponent](h6-shared-join-41-h-j-exponent.md).
No second agent has rechecked this file; that recheck is owed by the tree.

## The shared statement

Let `p` be real with `0 < p < 1` and `M` real.

    (E1)  p^x := exp(x ln p)  for every real x (Appendix A defines exp and ln);
    (E2)  x -> p^x is strictly decreasing on the reals;
    (E3)  for every real M > 5:   p^M < p^5;
    (E4)  for every real M > 12:  p^M < p^12 < p^5,  in particular p^5 > p^M.

`(E4)` is the assigned claim with the reduction written out. `(E3)` is the sharp form the
consumer states parenthetically. `M` is real, not assumed an integer; the induction in the
program covers the integer sub-family and is labelled as such.

## Consumer actually read

The task lists one consumer.

* **h4-k4-cnew-physical-per-circuit-impossible**
  ([md](h4-k4-cnew-physical-per-circuit-impossible.md),
  [program](h4-k4-cnew-physical-per-circuit-impossible.chem.py)). The md was **read**, sections
  1 to 12, with the joins list (J-CLASS-C at line 124) and the checks. Its program's docstring,
  the theorem `the_p5_shift_exceeds_the_pM_tube_for_M_above_twelve` (lines 347 to 355), and the
  `@main` report were **read**, and every `p**` use was searched. The relevant places are:
  - section 10(b), lines 411 to 416: "`p^5 > p^M` for `0 < p < 1` and `M > 5` (checked at
    `M = 13`, ...)". This is `(E3)`, whose `M > 12` case is `(E4)`.
  - section 10(c), lines 418 to 424: a tube of radius `p^M`, `M > 12`, cannot be pulled back
    beyond `d < p^5` in `v`-units. This is `(E4)`.
  - J-CLASS-C, line 124: "the h44 tube radius is `p^M`, `M > 12`". This is the hypothesis
    `(E4)` consumes, not the inequality itself.
  - the program: given `p > 0, p < 1`, it shows `p**5 > p**13` and `p**5 / p**13 > 1`. That is
    the `M = 13` instance, the `M = 13` case of `(E3)`.

  So the consumer needs `(E4)` for real `M > 12` and states the sharper `(E3)` for `M > 5`.
  Both are covered; no case is dropped.

## The earlier h6 proof and what this attempt adds

[h6-shared-join-41-h-j-exponent](h6-shared-join-41-h-j-exponent.md) and its
([program](h6-shared-join-41-h-j-exponent.chem.py)) were **read in full**. I found no
mathematical error in it: its Steps 1 to 4 and Appendix A are the argument below, and its
program passes. Its verdict — `proved`, not strictly closed for the analysis-base reason — is
correct.

Two points of this independent attempt differ, and neither weakens the claim:

1. The earlier program checks `p^12 < p^5` and the single instance `p^13 < p^12 < p^5`. This
   program adds a `repeats` induction that proves `p^M < p^5` for **every integer `M >= 13` at
   once**, not only `M = 13`. It is the full integer half of the reduction.
2. This file records the exact machine checks needed to see that the remaining step is not an
   oversight but a language limit: `p**M` with `M` an unknown is refused by chemlean, and
   `exp`/`log` of an unknown are not in the language. The three commands are reproduced in the
   Checks section. The real-exponent step is therefore a standard-analysis base, not a read
   join and not a `sorry`.

## Sources read

* h4-k4-cnew-physical-per-circuit-impossible, md **read** in full and program **read** at the
  cited theorem; **searched** for every `p**` use.
* h6-shared-join-41-h-j-exponent, md and program **read** in full.
* [h44-tube-entry-growth](h44-tube-entry-growth.md), section 1 and A1, A4 (lines 1 to 80):
  **read**. The tube radius is `p^M` and the error gain is `p^(M+5)`, with `M` a fixed real.
* [note 185](../notes/185-b-shrinking-band.md), section 5 lines 295 to 345: **read**. "graph
  size `ε^M` for any one sufficiently large fixed `M` ... taking `M > 12`"; the separate
  "integer `J`" is the error exponent, not `M`.
* [H-CLOSURE](H-CLOSURE.md), the strict-closure rule at the top: **read**.
* chemlean `docs/specs/language.md` (powers, `exp`, `log`), `docs/specs/every-case.md` (the
  proof search, and "`exp` and `log` of an unknown are not in the language"), and
  `docs/specs/each-n.md`: **read**. No paper, textbook or float run is used.

## Joins made by reading

None. The statement is not taken from another leaf or note. The only base is the real
exponential, proved in Appendix A from its power series; it is recalled and written out, not
looked up. Nothing below presupposes a result of another file.

## 1. The real power and its monotonicity

Fix `0 < p < 1`. Let `exp` and `ln` be as in Appendix A and define `p^x := exp(x ln p)` for
real `x`. Integer powers agree with this, because `exp(n ln p) = exp(ln p)^n = p^n` by the
addition formula (A.2).

**Step 1: `ln p < 0`.** `p < 1 = exp(0)` and `exp` is strictly increasing (A.3); applying the
increasing inverse `ln` gives `ln p < 0`.

**Step 2: `x -> p^x` is strictly decreasing.** For real `a < b`, multiplying by the negative
number `ln p` reverses the inequality: `a ln p > b ln p`. Since `exp` is strictly increasing,

    exp(a ln p) > exp(b ln p),   i.e.   p^a > p^b.                                        (1)

This is `(E2)`, and it is the whole content of the join.

**Step 3: the two comparisons.** Since `5 < 12`, (1) with `a = 5`, `b = 12` gives

    p^5 > p^12.                                                                            (2)

Since `M > 12`, (1) with `a = 12`, `b = M` gives

    p^12 > p^M,   hence   p^M < p^12.                                                      (3)

Combining (2) and (3),

    p^5 > p^12 > p^M,   therefore   p^5 > p^M   for every real M > 12.                    (4)

That is `(E4)`. The same argument with `a = 5`, `b = M` and `M > 5` gives `(E3)` directly.
At `M = 12`, (3) is equality; the stated hypothesis `M > 12` makes it strict, so the non-strict
reading `p^M <= p^12 < p^5` also holds on `M >= 12`.

**Step 4: the exact algebraic half.** The integer identity

    p^12 = p^5 * p^7,   and for 0 < p < 1,   0 < p^7 < 1,                                 (5)

gives `p^12 = p^5 p^7 < p^5` without any real power. This is the half the program checks, and
it is the only half that is purely algebraic.

## 2. The integer family, by induction (checked by `repeats`)

The program proves more of the exact half than a finite list of instances. Put `q_0 = p^13` and
`q_{k+1} = p q_k`, and `t_0 = 1`, `t_{k+1} = p t_k`. Then `t_k = p^k` and `q_k = p^13 t_k =
p^(13+k)`, by induction on `k`. The invariant

    q = p^13 t,   0 < t <= 1,   0 < q < p^5

holds at the start (`q = p^13`, `t = 1`, and `p^13 < p^5` by (5)). One step keeps it: from
`0 < p < 1`, `0 < t <= 1` and `q < p^5`,

    t' = p t in (0, 1],    q' = p q < p * p^5 = p^6 < p^5,    q' = p^13 t'.

`repeats` turns this into the claim after any number of steps. So for every integer `M = 13 + k`
with `k >= 0`, `p^M = q_k < p^5`. This is the exact, machine-checked content of `(E4)` on all
integer exponents above twelve; the real exponents are Step 3.

## 3. Why this is not strictly closed, and what a machine check would need

The only uncheckable step is `(E4)` for real `M`, and it is uncheckable for a reason inside the
statement's own vocabulary:

    uv run chemlean ... :  "the power of an unknown has to be a whole number"   (for p**M)
    uv run chemlean ... :  "cannot take log of p: it is not an exact number or quantity"

and `docs/specs/every-case.md` states "`exp` and `log` of an unknown are not in the language."
So no chemlean program can express `p^M` with `M` a real unknown, let alone prove its
monotonicity. The real-power comparison is equivalent to the strict monotonicity of `exp` (or
the completeness of the reals through `ln`); that is a standard analysis base, intrinsic to any
statement about `p` raised to a real exponent. By the strict-closure rule of
[H-CLOSURE](H-CLOSURE.md) this bars strict closure, as it does for the sibling real-analysis
joins. There is no `sorry`, no read join and no open reduction in this file; the bar is the
unshown machine base, not a missing step.

A new chemlean rule would be needed only to *machine-check* that base: a rule for a real power
`p**M` with `0 < p < 1` and `M` a real unknown above a whole number, with its part in
`chemlean/src/chemlean/certificates.py`, tests beside the existing certificate tests, and an
ADR; it belongs in chemlean as a pull request and is **not** made here. The join itself is
discharged mathematically: it is a theorem with a complete written proof, and every exact
integer instance the consumer's program consumes is checked, for all integers `M >= 13`.

## 4. What is not claimed

* No dynamics. This file does not prove the H44 tube lemma or anything about `v*`, `C_old` or
  `C_new`; it proves only the exponent comparison those statements cite.
* No strict closure, for the analysis-base reason above. The consumer's other inputs
  (S-SHIFT, S-ROWS, J-NFLAM, J-KEPLER) are untouched.
* No claim that `M` is an integer. `M` is real; the induction is only the exact sub-family.
* No float is used as proof; the program is exact rational arithmetic and induction.

## Checks

Run in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```
uv run chemlean three_bodies/leaves/h7-shared-4-h-j-exponent-a1.chem.py
# ok (6 theorems; resting 6 on assumptions), exit 0
uv run chemlean --sorries three_bodies/leaves/h7-shared-4-h-j-exponent-a1.chem.py
# ok (6 theorems; resting 6 on assumptions), exit 0; no sorry listed
uv run ruff check three_bodies/leaves/h7-shared-4-h-j-exponent-a1.chem.py
# All checks passed!, exit 0
uv run ruff format --check three_bodies/leaves/h7-shared-4-h-j-exponent-a1.chem.py
# 1 file already formatted, exit 0
```

The six "resting on assumptions" are the `with given` proofs; none is a `sorry`, and no theorem
rests on a sorry. Only the two owned files were written; no other file was edited, and nothing
was committed.

## Appendix A. The analysis base: `exp` and `ln` from the power series

A.1 **Definition.** For real `x` let `E(x) = sum_{n>=0} x^n/n!`. The ratio of consecutive term
magnitudes tends to `0`, so the series converges absolutely for every `x`, and `E` may be
differentiated term by term: `E'(x) = E(x)`, `E(0) = 1`.

A.2 **Addition formula.** The Cauchy product of the absolutely convergent series for `E(x)` and
`E(y)` is absolutely convergent and equals

    E(x) E(y) = sum_{n>=0} ( sum_{k=0}^{n} x^k/k! · y^(n-k)/(n-k)! )
              = sum_{n>=0} (x + y)^n / n! = E(x + y),

by the binomial theorem.

A.3 **Positivity and strict monotonicity.** `E(x) E(-x) = E(0) = 1`, so `E(x)` is never zero;
on `(0, oo)` all terms are positive, so `E(x) > 0`, and `E(-x) = 1/E(x)` makes it positive
everywhere. For `t > 0`, `E(t) = 1 + t + sum_{n>=2} t^n/n! > 1`. For `a < b`,
`E(b) = E(a) E(b-a)` with `b-a > 0`, so `E(b-a) > 1` and `E(a) > 0`, hence `E(b) > E(a)`. Thus
`E` is strictly increasing.

A.4 **The logarithm.** `E` is continuous, strictly increasing, `E(t) >= 1 + t -> oo` as
`t -> oo`, and `E(t) = 1/E(-t) -> 0` as `t -> -oo`. By the intermediate value theorem `E` maps
the reals onto `(0, oo)`; let `ln` be its inverse. It is strictly increasing and `ln(1) = 0`.

This is the standard real-analytic development, written out so the file records exactly what it
assumes. Chemlean cannot check it (real analysis), which is the strict-closure barrier of
section 3; it is not a read join.
