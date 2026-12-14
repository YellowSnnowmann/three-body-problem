# h7-shared-4-h-j-exponent-a3: the `p`-power comparison H-J-EXPONENT, an independent derivation

Shared join **H-J-EXPONENT** of the H cluster. Exact statement, as the task gives it and as the
consumer uses it:

    for 0 < p < 1 and real M > 12:      p^5 > p^M,

and the reduction the task names is

    p^M <= p^12 < p^5.

This is the third (a3) independent attempt. It is written self-contained: no step is taken from
another leaf or note. The reduction is proved for every real `M > 12`, and the sharper fact the
consumer's own text states is proved too: for `0 < p < 1` and real `M > 5`, `p^M < p^5`.

Program: [h7-shared-4-h-j-exponent-a3.chem.py](h7-shared-4-h-j-exponent-a3.chem.py). It checks,
in exact arithmetic with whole-number exponents, the algebraic half — `p^12 = p^5 p^7 < p^5`,
the `M = 13` and `M = 14` instances, the integer witnesses of the sharp threshold, and the
exponent arithmetic `5 - M < 0` for `M > 12`.

**Status: proved; not strictly closed, for the tree's own analysis-base reason.** Every step
below is shown and every case is covered. There is no `sorry`, no join made only by reading, and
no open reduction. The single non-algebraic input is the strict monotonicity of the real
exponential, which Appendix A proves from its power series; chemlean cannot check real analysis,
so by [H-CLOSURE](H-CLOSURE.md) that standard analysis base bars strict closure, exactly as it
bars [h6-shared-join-30-h-j-trig](h6-shared-join-30-h-j-trig.md) and
[h6-shared-join-41-h-j-exponent](h6-shared-join-41-h-j-exponent.md). A machine check of the
real-exponent step would need a new chemlean proof rule; it is not made here, and the checker is
not relaxed. No second agent has rechecked this leaf; that recheck is owed by the tree.

**What a3 adds over the earlier leaves.** The derivation is rebuilt from scratch, and it isolates
exactly which half of the reduction is machine-checkable: the whole-number algebra `p^M <= p^12`
*at integer exponents* is proven here directly (`p^M = p^12 * p^(M-12) < p^12` for every integer
`M >= 13`), so the only part that leaves the algebra is the passage across non-integer real `M`.
That is the exact location of the analysis base, and Section 3 states it as a separate corollary
so the tree knows precisely what a new rule would have to license.

## The shared statement

Let `p` be real with `0 < p < 1`, and let `M` be real.

    (E1)  for every real x, the real power p^x is the positive number exp(x ln p);
    (E2)  x -> p^x is strictly decreasing on the reals;
    (E3)  for every real M > 5:   p^M < p^5;                    (sharp threshold)
    (E4)  for every real M > 12:  p^M <= p^12 < p^5, hence p^5 > p^M.

`(E4)` is the instance the tree uses; `(E3)` is the sharper form the consumer's section 10(b)
states. `(E2)` is the single monotonicity in the exponent; `(E1)` is the definition of a real
power. Nothing here uses the dynamics of the consumer: `p` and `M` are arbitrary reals in the
stated ranges. No case is dropped: `p` is any real in `(0, 1)`, `M` any real above the stated
threshold, and the strictness in `(E3)` at `M > 5` is preserved (the endpoint `M = 5` is equality,
`p^5 = p^5`, which the strict statement does not claim).

## Consumers

The task lists one consumer.

* **h4-k4-cnew-physical-per-circuit-impossible**
  ([file](h4-k4-cnew-physical-per-circuit-impossible.md)): **read in full** (the statement, the
  joins list, sections 1 to 12, and the checks) and its
  ([program](h4-k4-cnew-physical-per-circuit-impossible.chem.py)): **read** the docstring, the
  theorem `the_p5_shift_exceeds_the_pM_tube_for_M_above_twelve` (lines 347 to 355), the theorem
  `the_between_sections_slack_is_even_larger` (lines 358 to 365), and the `@main` report;
  **searched** every `p^M` / `p**` use. The places that use the cluster are:
  - section 10(b), lines 411 to 416: "The H44 tube ... has radius `p^M`, `M > 12` ... The
    comparison slack `O(p^5)` is larger: `p^5 > p^M` for `0 < p < 1` and `M > 5` (checked at
    `M = 13`, `the_p5_shift_exceeds_the_pM_tube_for_M_above_twelve`)." That is `(E3)` for the
    stated threshold `M > 5` and `(E4)` for the instance `M > 12`; the `M = 13` case is the
    program instance.
  - section 10(c), lines 418 to 424: "a tube of radius `p^M`, `M > 12`, cannot be pulled back
    beyond `d < p^5` in `v`-units." Again `(E4)`.
  - the joins list, J-CLASS-C, line 124 to 125: "the h44 tube radius is `p^M`, `M > 12`." This is
    the *hypothesis* `(E4)` consumes, not the inequality itself.
  - the program, `the_p5_shift_exceeds_the_pM_tube_for_M_above_twelve`: given `p > 0, p < 1`, it
    shows `p**5 > p**13` and `p**5 / p**13 > 1`. That is the `M = 13` instance of `(E3)`; it is
    re-proved here as `the_consumer_instance_holds`.
  - the program, `the_between_sections_slack_is_even_larger`: it compares the exponents `5` (in
    `v`), `4` (between sections), and `0`, and never uses `p^M`; it is not part of this join.
  - the program's `@main` summary restates "above the `p^M` tube" and carries no further
    inequality.

  The consumer's instance is `M > 12`, so `(E4)` covers it directly; the consumer's stronger
  parenthetical `M > 5` is covered by `(E3)`, so nothing the consumer states is dropped.

## Sources actually read

* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read in full**, sections 1 to 12, the sources list, the joins list, and the checks.
  Sections 10(b), 10(c) and J-CLASS-C are the places that use the cluster.
* [h4-k4-cnew-physical-per-circuit-impossible.chem.py](h4-k4-cnew-physical-per-circuit-impossible.chem.py):
  **read** the docstring, the two theorems named above, and the `@main`; **searched** every
  `p^M` / `p**` use.
* [h44-tube-entry-growth](h44-tube-entry-growth.md), section 1 and hypothesis A1: **read.** The
  tube radius is `p^M`, `M > 12`, with `M` a fixed constant of the lemma. The lemma itself takes
  `M` from the interface A1; nothing there fixes `M` as an integer, so this join must hold for
  real `M`.
* [note 185](../notes/185-b-shrinking-band.md), section 5, lines 315 to 340: **read.** The
  sentence "taking `M > 12`" and the later "Choose an integer `J` larger than that bound" show
  `M` is the tube exponent (a real) and `J` is a separate integer, so `M` is not silently an
  integer in the source.
* [H-CLOSURE](H-CLOSURE.md), the strict-closure rule and its node verdicts: **read**, for the
  convention that a complete hand proof barred only by an analysis base and the missing
  second-agent check is not closed.
* [h6-shared-join-30-h-j-trig](h6-shared-join-30-h-j-trig.md) and
  [h6-shared-join-41-h-j-exponent](h6-shared-join-41-h-j-exponent.md): **read in full**, for the
  sibling convention that a join proved from a standard real-analysis base reports `proved` and
  not strictly closed. The earlier exponent leaf is the closest prior route; this attempt rebuilds
  its argument and divides it into an algebraic half and an analysis half (Section 3) instead of
  leaving the split implicit.
* chemlean's language specification: **read** to confirm that the power of an unknown must be a
  whole number, so `p**M` with unknown real `M` cannot be written in a program. No outside paper,
  no textbook, no float run.

## Joins made by reading

None. The cluster is not taken from another leaf or note. The single base is the real
exponential and logarithm in Appendix A, proved there from the power series; it is recalled and
written out, not looked up. Nothing below presupposes a result of another file.

## 1. The real power and its monotonicity (the proof)

Fix `0 < p < 1`. Let `exp` be the real exponential and `ln` its inverse on `(0, infinity)`, as in
Appendix A. Define the real power by

    p^x := exp(x ln p)      for every real x.                                             (1)

This is the standard definition. The integer powers `p^n` agree with it, because
`exp(n ln p) = exp(ln p)^n = p^n` by the addition formula (A.2).

**Step 1: `ln p < 0`.** `p < 1 = exp(0)` and `exp` is strictly increasing (A.3), so applying the
increasing inverse `ln` to both sides gives `ln p < 0`.

**Step 2: `x -> p^x` is strictly decreasing.** Let `a < b` be real. Multiplying the inequality
`a < b` by the negative number `ln p` reverses it:

    a ln p > b ln p.                                                                       (2)

The exponential is strictly increasing, so applying `exp` to (2) gives

    exp(a ln p) > exp(b ln p),   i.e.   p^a > p^b.                                         (3)

This is `(E2)`: one monotonicity in the exponent, and the whole content of the cluster.

**Step 3: the two comparisons.** Since `5 < 12`, Step 2 with `a = 5`, `b = 12` gives

    p^5 > p^12.                                                                            (4)

Since `M > 12`, Step 2 with `a = 12`, `b = M` gives

    p^12 > p^M,   hence   p^M < p^12.                                                      (5)

Combining (4) and (5),

    p^5 > p^12 > p^M,   therefore   p^5 > p^M      for every real M > 12.                  (6)

That is `(E4)`, the reduction `p^M <= p^12 < p^5` the task names. The same argument with the
pair `a = 5`, `b = M` and `M > 5` gives `p^5 > p^M` directly whenever `M > 5`, which is `(E3)`
and the sharp threshold the consumer's section 10(b) states. At the endpoint `M = 12`, (5)
becomes equality; the statement needs `M > 12`, so (5) is strict, and the non-strict form
`p^M <= p^12` includes that endpoint.

**Step 4: the integer-algebra form of (4).** The integer identity

    p^12 = p^5 * p^7,      and for 0 < p < 1,  0 < p^7 < 1,                                (7)

gives (4) without the real power at all: `p^12 = p^5 p^7 < p^5 * 1 = p^5`. This is the half the
program checks in exact arithmetic (`the_exponent_gap_between_five_and_twelve_is_seven`), and it
is the only half that is purely algebraic. The other half, `p^M <= p^12`, uses the real exponent
and is Step 2.

## 2. The integer case, whole-number only (what stays inside the algebra)

For an integer exponent the second half also stays algebraic, with no analysis base. Let `M` be
an integer with `M >= 13`, and write `k = M - 12 >= 1`. Then

    p^M = p^12 * p^k,      and   0 < p^k < 1   (k >= 1, 0 < p < 1),                        (8)

so `p^M < p^12 < p^5`. This is the program's `the_p13_tube_lies_below_the_p12_radius` (`k = 1`)
and `the_p14_tube_lies_below_the_p13_radius` (`k = 2` composed once more with `p < 1`), and it
generalises to every integer `M >= 13` by the same positive factor `p^k`. The consumer's program
checks exactly the instance `M = 13`, which is inside this algebraic case.

The gap between this section and the full real statement is exactly the real exponent `M` in
`(12, 13)`, or more generally the passage `M real -> M integer`. That passage is Step 2; it is
where the analysis base enters, and it is stated separately in Section 3 so the boundary is
visible rather than hidden in prose.

## 3. The exact location of the analysis base

The reduction has two halves.

    (A)  p^12 < p^5                        — pure algebra, whole-number exponents, (7).
    (B)  p^M <= p^12  for real M > 12      — monotonicity of x -> p^x, Step 2.

Half (A) is machine-checked here for every arithmetic witness and, by (8), for every integer
`M >= 13`. Half (B) is the only step chemlean cannot check: its language rejects `p**M` when `M`
is an unknown ("the power of an unknown has to be a whole number") and has no `exp`/`log`. If the
tree restricted the join to integer `M`, half (B) would be replaced by the algebraic (8) and the
whole join would be machine-checkable. The tree does **not** restrict it: [note
185](../notes/185-b-shrinking-band.md) takes `M > 12` as a real tube exponent and keeps the
integer `J` separate, and [h44-tube-entry-growth](h44-tube-entry-growth.md) fixes `M` as a
constant of its interface. So the join is proved for real `M` in Step 2, and the residual is the
analysis base, not an algebra gap. This is a *statement about the proof checker*, not about the
mathematics.

## Appendix A. The analysis base: `exp` and `ln` from the power series

This appendix proves the facts Steps 1 and 2 use: the addition formula, positivity, strict
monotonicity of `exp`, and the existence of `ln` as its inverse. It is the standard real-analytic
development, written out so the leaf records exactly what it assumes; it is not a read join.
Chemlean cannot check it (it is real analysis), which is the strict-closure barrier noted above.

### A.1 Definition

For real `x` set `E(x) = sum_{n>=0} x^n / n!`. The series converges absolutely for every `x`
(the ratio of consecutive term magnitudes tends to `0`), so `E` is smooth and may be
differentiated term by term: `E'(x) = E(x)`. Directly from the constant term, `E(0) = 1`.

### A.2 The addition formula

The Cauchy product of the two absolutely convergent series for `E(x)` and `E(y)` is absolutely
convergent and equals

    E(x) E(y) = sum_{n>=0} ( sum_{k=0}^{n} x^k/k! · y^{n-k}/(n-k)! )
              = sum_{n>=0} (x + y)^n / n!  = E(x + y),

by the binomial theorem. Hence `E(x + y) = E(x) E(y)` for all real `x, y`.

### A.3 Positivity and strict monotonicity

`E(x) E(-x) = E(0) = 1`, so `E(x)` is never zero. `E(1) = sum 1/n! > 0`, and for `x > 0` every
term `x^n/n!` is positive, so `E(x) > 0`; by `E(-x) = 1/E(x)` it is positive everywhere. For
`t > 0`, `E(t) = 1 + t + sum_{n>=2} t^n/n! > 1`, every term positive. For `a < b`,
`E(b) = E(a) E(b - a)` with `b - a > 0`, so `E(b - a) > 1` and `E(a) > 0`, giving

    E(b) > E(a).

Thus `E` is strictly increasing.

### A.4 The logarithm

`E` is continuous (a power series), strictly increasing, `E(t) >= 1 + t -> infinity` as
`t -> infinity`, and `E(t) = 1/E(-t) -> 0` as `t -> -infinity`. By the intermediate value
theorem `E` maps the reals onto `(0, infinity)`; let `ln : (0, infinity) -> R` be its inverse,
which is strictly increasing, with `ln(1) = 0`.

This completes the base: `exp = E`, with A.2, A.3 and A.4 supplying exactly what Steps 1 and 2
use.

## B. How the consumer's instances are covered

| Consumer place | Statement needed | Clause here |
| --- | --- | --- |
| section 10(b), `p^5 > p^M` for `M > 12` | `p^M < p^5` | `(E4)`, Step 3, (6) |
| section 10(b), parenthetical `M > 5` | sharp threshold | `(E3)`, Step 3 |
| section 10(b), "checked at `M = 13`" | `p^13 < p^5` | program `the_consumer_instance_holds` |
| section 10(c), tube `p^M`, `M > 12`, not pullable beyond `p^5` | `p^5 > p^M` | `(E4)` |
| J-CLASS-C, tube radius `p^M`, `M > 12` | the hypothesis of `(E4)` | `(E4)` |
| program `the_p5_shift_exceeds_the_pM_tube_for_M_above_twelve` | `p^5 > p^13` | `the_consumer_instance_holds` |

Every place the task names and every place the consumer's program uses is covered by one of the
clauses. No case is dropped.

## C. What is not claimed

* This file proves no dynamics. It does not prove the H44 tube lemma, nor any statement about
  `v*`, `C_old` or `C_new`; it proves only the exponent comparison those statements cite.
* It does not make the consumer strictly closed. Its other inputs (S-SHIFT, S-ROWS, J-NFLAM,
  J-KEPLER, J-CLASS-C) are untouched.
* It does not prove that `M` is an integer; the note's `M` is real, and the proof covers every
  real `M > 12` (in particular every `M > 5`).
* No float is used. The program's checks are exact rational arithmetic, not decimals.

## D. What bars strict closure, and the rule a machine check would need

Two things, both owned by the tree, not by the statement:

1. **The analysis base.** Steps 1 and 2 use the strict monotonicity of the real exponential and
   its inverse, proved in Appendix A from the power series. Chemlean cannot check real analysis,
   and its language has no real power of an unknown. By the strict-closure rule of
   [H-CLOSURE](H-CLOSURE.md) this standard analysis base bars strict closure, as it does for
   [h6-shared-join-30-h-j-trig](h6-shared-join-30-h-j-trig.md).
2. **The second-agent recheck.** The strict rule asks for an independent second agent on every
   node; this pass is one agent and does not claim it.

**Is a new proof rule essential?** Not for the mathematics: the argument is complete as written.
A new chemlean rule would be needed only to *machine-check* the analysis base. If the tree insists
on that, the minimal change is a rule for the strict monotonicity of `exp` (equivalently, for a
real power `p**M` with `p` in `(0,1)` and `M` a real unknown strictly above a whole number),
with its part in `chemlean/src/chemlean/certificates.py`, its tests beside the existing
certificate tests, and an ADR; it belongs in chemlean as a pull request and is **not** made here.
The checker is not relaxed. The join itself is a theorem with a complete written proof, and the
parts the consumer's program actually consumes are checked exactly by the companion program.

## Checks

Run in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```
uv run chemlean three_bodies/leaves/h7-shared-4-h-j-exponent-a3.chem.py
# ok (8 theorems; resting 8 on assumptions), exit 0
uv run chemlean --sorries three_bodies/leaves/h7-shared-4-h-j-exponent-a3.chem.py
# ok (8 theorems; resting 8 on assumptions), exit 0; no sorry listed
uv run ruff check three_bodies/leaves/h7-shared-4-h-j-exponent-a3.chem.py
# All checks passed!, exit 0
uv run ruff format --check three_bodies/leaves/h7-shared-4-h-j-exponent-a3.chem.py
# 1 file already formatted, exit 0
```

The eight "resting on assumptions" are the `with given` proofs of the scalar facts and instances;
none is a `sorry`, and no theorem rests on a sorry. `--sorries` on `general_theorem.chem.py` was
not run: this leaf edits no file that program imports. Only the two owned files were written; no
other file was edited, and nothing was committed.
