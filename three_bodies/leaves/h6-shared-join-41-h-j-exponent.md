# h6-shared-join-41-h-j-exponent: the `p`-exponent comparison, proved once

Shared join **41** of the H cluster: the exponent comparison that the consumer carried as an
elementary step, `p^5 > p^M` for `0 < p < 1` and `M > 12`. It closes, once, the cluster

    for 0 < p < 1 and real M > 12:     p^5 > p^M,

by the reduction the task names,

    p^M <= p^12 < p^5,

and it proves the sharper fact the consumer's own text states, that the true threshold is
`M > 5`: for `0 < p < 1` and real `M > 5`, `p^M < p^5`.

Program: [h6-shared-join-41-h-j-exponent.chem.py](h6-shared-join-41-h-j-exponent.chem.py). It
checks, in exact arithmetic with whole-number exponents, the algebra `p^12 = p^5 p^7 < p^5`,
the `M = 13` instance `p^13 < p^12 < p^5` that the consumer's program checks, the first
whole-number cases of the sharp threshold, and the exponent arithmetic `5 - M < 0` for `M > 5`.

**Status: proved; not strictly closed, for the tree's own analysis-base reason.** Every step of
the argument below is shown. There is no `sorry`, no join made only by reading, and no open
reduction. The one non-algebraic input is the monotonicity of the real exponential
`t -> e^t`, which Appendix A proves from its power series; chemlean cannot check real analysis,
so by [H-CLOSURE](H-CLOSURE.md) that standard analysis base bars strict closure, exactly as it
bars [h6-shared-join-30-h-j-trig](h6-shared-join-30-h-j-trig.md). No second agent has rechecked
this leaf; that recheck is owed by the tree, not by this file.

## The shared statement

Let `p` be real with `0 < p < 1`, and let `M` be real.

    (E1)  for every real x, the real power p^x is the positive number exp(x ln p);
    (E2)  x -> p^x is strictly decreasing on the reals;
    (E3)  for every real M > 5:   p^M < p^5;
    (E4)  for every real M > 12:  p^M <= p^12 < p^5,  in particular p^5 > p^M.

`(E3)` is the sharp form; `(E4)` is the instance the tree uses, with the reduction the task
names written out. `(E2)` is the single monotonicity in the exponent; `(E1)` is the standard
definition of a real power, and `(E3)`-`(E4)` are its consequences. Nothing here uses the
dynamics of the consumer: `p` and `M` are arbitrary reals in the stated ranges.

## Consumers

The task lists one consumer.

* **h4-k4-cnew-physical-per-circuit-impossible**
  ([file](h4-k4-cnew-physical-per-circuit-impossible.md)),
  **read in full** (all 500 lines, the joins list and the checks), and its
  ([program](h4-k4-cnew-physical-per-circuit-impossible.chem.py)), the docstring, the theorem
  `the_p5_shift_exceeds_the_pM_tube_for_M_above_twelve` (lines 347 to 355), and the `@main`
  report **read**, with every use of `p^M`/`p**` found by search. The places that use the
  cluster are:
  - section 10(b), lines 411 to 416: "The H44 tube ... has radius `p^M`, `M > 12` ... The
    comparison slack `O(p^5)` is larger: `p^5 > p^M` for `0 < p < 1` and `M > 5` (checked at
    `M = 13`, `the_p5_shift_exceeds_the_pM_tube_for_M_above_twelve`)." This is `(E3)`
    (`M > 5`) and its `M > 12` case `(E4)`; the `M = 13` check is the program instance.
  - section 10(c), lines 418 to 424: "a tube of radius `p^M`, `M > 12`, cannot be pulled back
    beyond `d < p^5` in `v`-units." Again `(E4)`.
  - the joins list, J-CLASS-C, line 124: "the h44 tube radius is `p^M`, `M > 12`." This is the
    hypothesis `(E4)` consumes, not the inequality itself.
  - the program, `the_p5_shift_exceeds_the_pM_tube_for_M_above_twelve`: given `p > 0, p < 1`,
    it shows `p**5 > p**13` and `p**5 / p**13 > 1`. That is the `M = 13` instance of `(E3)`,
    and it is `the_p13_tube_lies_below_the_p12_radius` in the companion program here.
  - the program's §10 summary line (its `@main`) restates "above the `p^M` tube"; it carries
    no further inequality.

  The consumer's instance is `M > 12`, so `(E4)` covers it directly; the consumer's stronger
  parenthetical `M > 5` is covered by `(E3)`, so nothing it states is dropped.

## Sources actually read

* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read in full**, sections 1 to 12, the sources list, the joins list, and the checks.
  Sections 10(b), 10(c) and J-CLASS-C are the places that use the cluster.
* [h4-k4-cnew-physical-per-circuit-impossible.chem.py](h4-k4-cnew-physical-per-circuit-impossible.chem.py):
  **read** the docstring, the theorem `the_p5_shift_exceeds_the_pM_tube_for_M_above_twelve`
  (lines 347 to 355), and the `@main` report; **searched** every `p^M`/`p**` use.
* [h44-tube-entry-growth](h44-tube-entry-growth.md), section 1 and hypothesis A1 (lines 1 to 80,
  and the grep hits 17, 43): **read.** The tube radius is `p^M`, `M > 12`, with `M` fixed real.
* [note 185](../notes/185-b-shrinking-band.md), section 5, lines 285 to 340: **read.** The
  sentence "taking `M > 12`" and "Choose an integer `J` larger than that bound" fix `M` as a
  real exponent of `p`, distinct from the integer `J`.
* [H-CLOSURE](H-CLOSURE.md), the strict-closure rule at the top: **read**, for the convention
  that a standard analysis base bars strict closure.
* [h6-shared-join-30-h-j-trig](h6-shared-join-30-h-j-trig.md): **read in full**, for the
  sibling convention that a join proved from a standard real-analysis base reports `proved`
  and not strictly closed.
* chemlean's `docs/specs/language.md` (the words `unknown`, `given`, `show`, powers, exact
  fractions) and `docs/specs/each-n.md`: **read**, to know that the power of an unknown must
  be a whole number, so the real-exponent step cannot be machine-checked. No outside paper,
  no textbook, no float run.

## Joins made by reading

None. The cluster is not taken from another leaf or note. The single base is the real
exponential in Appendix A, proved there from its power series; it is recalled and written out,
not looked up. Nothing below presupposes a result of another file.

## 1. The real power and its monotonicity (the proof)

Fix `0 < p < 1`. Let `exp` be the real exponential and `ln` its inverse on `(0, infinity)`, as
in Appendix A. Define the real power by

    p^x := exp(x ln p)      for every real x.                                             (1)

This is the standard definition; the integer powers `p^n` agree with it, because
`exp(n ln p) = exp(ln p)^n = p^n` by the addition formula of Appendix A (A.2).

**Step 1: `ln p < 0`.** `p < 1 = exp(0)` and `exp` is strictly increasing (Appendix A, A.3), so
applying the increasing inverse `ln` to both sides gives `ln p < 0`.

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
and the sharp threshold the consumer's section 10(b) states. The non-strict endpoint
`p^M <= p^12` also holds at `M = 12`, where it is equality; the statement needs `M > 12`, so
(5) is strict.

**Step 4: the algebraic form of (4).** The integer identity

    p^12 = p^5 * p^7,      and for 0 < p < 1,  0 < p^7 < 1,                                (7)

gives (4) without the real power: `p^12 = p^5 p^7 < p^5 * 1 = p^5`. This is the half the
program checks in exact arithmetic, and it is the only half that is algebraic. The other half,
`p^M <= p^12`, uses the real exponent and is Step 2.

## Appendix A. The analysis base: `exp` and `ln` from the power series

This appendix proves the facts used in Steps 1 and 2: the addition formula, positivity,
strict monotonicity of `exp`, and the existence of `ln` as its inverse. It is the standard
real-analytic development, written out so that the leaf records exactly what it assumes; it is
not a read join. Chemlean cannot check it (it is real analysis), which is the strict-closure
barrier noted at the end.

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

`E(x) E(-x) = E(0) = 1`, so `E(x)` is never zero, and `E(x)` has the sign of `E(1) > 0` on
`(0, infinity)` (all terms positive); by `E(-x) = 1/E(x)` it is positive everywhere. For
`t > 0`, `E(t) = 1 + t + sum_{n>=2} t^n/n! > 1` because every term is positive and `t > 0`.
For `a < b`, `E(b) = E(a) E(b - a)` with `b - a > 0`, so `E(b - a) > 1` and `E(a) > 0`, giving

    E(b) > E(a).

Thus `E` is strictly increasing.

### A.4 The logarithm

`E` is continuous (a power series), strictly increasing, `E(t) >= 1 + t -> infinity` as
`t -> infinity`, and `E(t) = 1/E(-t) -> 0` as `t -> -infinity`. By the intermediate value
theorem `E` maps the reals onto `(0, infinity)`; let `ln : (0, infinity) -> R` be its inverse.
It is strictly increasing, and `ln(1) = 0`.

This completes the base: `exp = E`, with A.2, A.3 and A.4 supplying exactly what Steps 1 and 2
use.

## B. How the consumer's instances are covered

| Consumer place | Statement needed | Clause here |
| --- | --- | --- |
| section 10(b), `p^5 > p^M` for `M > 12` | `p^M < p^5` | `(E4)`, Step 3, (6) |
| section 10(b), parenthetical `M > 5` | sharp threshold | `(E3)`, Step 3 |
| section 10(b), "checked at `M = 13`" | `p^13 < p^5` | program `the_p13_tube_lies_below_the_p12_radius` |
| section 10(c), tube `p^M`, `M > 12`, not pullable beyond `p^5` | `p^5 > p^M` | `(E4)` |
| J-CLASS-C, tube radius `p^M`, `M > 12` | the hypothesis of `(E4)` | `(E4)` |
| program `the_p5_shift_exceeds_the_pM_tube_for_M_above_twelve` | `p^5 > p^13` | `the_p13_tube_lies_below_the_p12_radius` |

Every place the task names and every place the consumer's program uses is covered by one of
the clauses. No case is dropped: `p` is any real in `(0, 1)`, `M` any real above the stated
threshold, and the strictness at `M > 5` is the sharp form.

## C. What is not claimed

* This file proves no dynamics. It does not prove the H44 tube lemma, nor any statement about
  `v*`, `C_old` or `C_new`; it proves only the exponent comparison those statements cite.
* It does not make the consumer strictly closed. Its other inputs (S-SHIFT, S-ROWS, J-NFLAM,
  J-KEPLER) are untouched.
* It does not prove that `M` is an integer; the note's `M` is real, and the proof covers every
  real `M > 5` (in particular every `M > 12`).
* No float is used. The program's checks are exact rational arithmetic, not decimals.

## D. What bars strict closure, and the rule a machine check would need

Two things, both owned by the tree, not by the statement:

1. **The analysis base.** Steps 1 and 2 use the strict monotonicity of the real exponential and
   its inverse, proved in Appendix A from the power series. Chemlean cannot check real analysis,
   and its `.chem.py` language has no real power of an unknown: `p**M` with `M` unknown is
   rejected ("the power of an unknown has to be a whole number"), and `exp(M * log(p))` is
   rejected ("cannot take log of p"). So the real-exponent step is not machine-checked. By the
   strict-closure rule of [H-CLOSURE](H-CLOSURE.md) this standard analysis base bars strict
   closure, as it does for [h6-shared-join-30-h-j-trig](h6-shared-join-30-h-j-trig.md).
2. **The second-agent recheck.** The strict rule asks for an independent second agent on every
   node; this pass is one agent and does not claim it.

**Is a new proof rule essential?** No: the mathematical proof is complete as written, and the
tree already accepts this kind of real-analysis base as barring only strict closure, not the
`proved` status. A new chemlean rule would be needed only to *machine-check* the analysis base.
If the tree insists on that, the required change is a rule for the strict monotonicity of
`exp` (equivalently, for a real power `p**M` with `p` in `(0,1)` and `M` a real unknown
strictly above a whole number), with its part in `chemlean/src/chemlean/certificates.py`, its
tests beside the existing certificate tests, and an ADR; it belongs in chemlean as a pull
request and is **not** made here. The join itself is discharged: it is no longer a read join
but a theorem with a complete written proof, and the parts the consumer's program actually
consumes are checked exactly for every case by the companion program.

## Checks

Run in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```
uv run chemlean three_bodies/leaves/h6-shared-join-41-h-j-exponent.chem.py
# ok (6 theorems; resting 6 on assumptions), exit 0
uv run chemlean --sorries three_bodies/leaves/h6-shared-join-41-h-j-exponent.chem.py
# ok (6 theorems; resting 6 on assumptions), exit 0; no sorry listed
uv run ruff check three_bodies/leaves/h6-shared-join-41-h-j-exponent.chem.py
# All checks passed!, exit 0
uv run ruff format --check three_bodies/leaves/h6-shared-join-41-h-j-exponent.chem.py
# 1 file already formatted, exit 0
```

The six "resting on assumptions" are the `with given` proofs of the scalar facts and instances;
none is a `sorry`, and no theorem rests on a sorry. `--sorries` on `general_theorem.chem.py`
was not run: this leaf edits no file that program imports. Only the two owned files were
written; no other file was edited, and nothing was committed.
