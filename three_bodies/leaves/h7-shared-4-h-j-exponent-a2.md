# h7-shared-4-h-j-exponent-a2: the exponent comparison, independent pass a2

Shared join **4** of the H cluster, obligation **H-J-EXPONENT**: the exponent comparison the
consumer carried as an elementary step. This is an independent second pass. It runs an
adversarial counterexample search first, finds none, and then gives a *different* exact proof
from the first pass: the direct multiplicative split

    p^M = p^5 * p^(M-5),    with M - 5 > 0 and 0 < p^(M-5) < 1,   hence p^M < p^5,

not the first pass's sandwich `p^M <= p^12 < p^5`.

Program: [h7-shared-4-h-j-exponent-a2.chem.py](h7-shared-4-h-j-exponent-a2.chem.py). It checks,
in exact arithmetic with whole-number exponents, the direct split at `M = 13` (`p^13 = p^5 p^8`),
at `M = 12` and `M = 6`, the ratio form, and the shifted-exponent arithmetic. It does not and
cannot check the real-exponent step; that is the analysis base in Appendix A.

**Status: proved; not strictly closed, for the tree's own analysis-base reason.** Every step of
the argument is shown. There is no `sorry`, no join made only by reading, and no open reduction.
The one non-algebraic input is the standard real exponential, stated and proved from its power
series in Appendix A; chemlean cannot check real analysis, so by [H-CLOSURE](H-CLOSURE.md) that
base bars strict closure, as it does for
[h6-shared-join-30-h-j-trig](h6-shared-join-30-h-j-trig.md) and
[h6-shared-join-41-h-j-exponent](h6-shared-join-41-h-j-exponent.md). This pass is a second
independent attempt, not an independent review of the first; the strict rule's second-agent
recheck of the final text is still owed by the tree.

## The exact statement

    (E1)  for every real p with 0 < p < 1 and every real M > 12:   p^5 > p^M;
    (E2)  the sharp form: for every real p with 0 < p < 1 and every real M > 5:  p^5 > p^M;
    (E3)  the first pass's reduction: p^M <= p^12 < p^5 for M > 12;
    (E4)  the consumer program's instance: p^5 > p^13 and p^5 / p^13 > 1 for 0 < p < 1.

`(E1)` is the obligation. `(E2)` is the sharper statement the consumer's own prose carries
("`p^5 > p^M` for `0 < p < 1` and `M > 5`"); it implies `(E1)`, so proving it drops no case.
`(E3)` and `(E4)` are the routes and instances named in the task; `(E4)` is what the consumer's
program actually checks. `p` and `M` are arbitrary reals in the stated ranges; nothing here uses
the consumer's dynamics.

## Consumers

The task lists one consumer.

* **h4-k4-cnew-physical-per-circuit-impossible**
  ([file](h4-k4-cnew-physical-per-circuit-impossible.md)): **read in full**, all 500 lines,
  including the sources list, the joins list, section 12 (what blocks closure), and the checks.
  The places that use the comparison are:
  - section 10(b), lines 411 to 416: "The H44 tube ... has radius `p^M`, `M > 12` ... The
    comparison slack `O(p^5)` is larger: `p^5 > p^M` for `0 < p < 1` and `M > 5` (checked at
    `M = 13`, `the_p5_shift_exceeds_the_pM_tube_for_M_above_twelve`). Hence physical data cannot
    be localized inside the `p^M` tube: the tube statement (about `v*`) does not pull back to
    `v_old`." This uses `(E1)` and its sharp parenthetical `(E2)`, with `(E4)` as the check.
  - section 10(c), lines 418 to 423: "a tube of radius `p^M`, `M > 12`, cannot be pulled back
    beyond `d < p^5` in `v`-units." Again `(E1)`.
  - J-CLASS-C, line 124: "the h44 tube radius is `p^M`, `M > 12`." This is the hypothesis
    `(E1)` consumes, not the inequality itself.
  - the program,
    `the_p5_shift_exceeds_the_pM_tube_for_M_above_twelve` (lines 347 to 355), given
    `p > 0, p < 1`, shows `p**5 > p**13` and `p**5 / p**13 > 1`: the `M = 13` instance `(E4)`.
  - the program's `@main` summary restates "above the `p^M` tube"; it carries no further
    inequality.

  The consumer's verdict is `proved-conditional`, resting on S-SHIFT, S-ROWS, J-NFLAM and
  J-KEPLER. This join is none of those; closing it does not close the consumer.

## Sources actually read

* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md):
  **read in full** (500 lines), sections 1 to 12, the sources list, the joins list and the checks.
* [h4-k4-cnew-physical-per-circuit-impossible.chem.py](h4-k4-cnew-physical-per-circuit-impossible.chem.py):
  **read** the docstring, the theorem `the_p5_shift_exceeds_the_pM_tube_for_M_above_twelve`, and
  the `@main` report; **ran** the program (exit 0, "not finished (24 theorems; resting 3 on
  sorry, 19 on assumptions)").
* [h6-shared-join-41-h-j-exponent](h6-shared-join-41-h-j-exponent.md): **read in full**, the
  first pass on this obligation, for its route `p^M <= p^12 < p^5`, its Appendix A, its status
  convention, and any error not to repeat.
* [h6-shared-join-41-h-j-exponent.chem.py](h6-shared-join-41-h-j-exponent.chem.py): **read in
  full**, for the checked instances it chose.
* [h6-shared-join-30-h-j-trig](h6-shared-join-30-h-j-trig.md): **read** the status and
  strict-closure sections, for the sibling convention that an analysis base reports `proved` and
  not strictly closed.
* [h44-tube-entry-growth](h44-tube-entry-growth.md), section 1 and the constants of A1:
  **read.** `p` is small, `kappa > 0`, `M`, `N` are fixed, and `p^M < rho`; the tube radius is
  `p^M` with `M > 12`.
* [note 185](../notes/185-b-shrinking-band.md), section 5, lines 285 to 340: **read.** "graph
  size `eps^M` for any one sufficiently large fixed `M`" and "taking `M > 12`"; `M` is a real
  exponent of `p`, not the integer `J` chosen later in that paragraph.
* [H-CLOSURE](H-CLOSURE.md): **read**, the strict-closure rule and the analysis-base convention.
* [SHARED-JOIN-AUDIT](SHARED-JOIN-AUDIT.md): **read**, which joins are counted independently
  strict and the statement that the analytic arguments remain non-strict.
* chemlean's error behaviour for real powers: **probed** directly (see section D). No paper, no
  textbook, no float run rests in the proof. The float search below is evidence only.

## Joins made by reading

None for the inequality. The comparison is not taken from another leaf or note. The single base
is the real exponential in Appendix A, proved there from its power series; it is recalled and
written out, not looked up. Nothing below presupposes a result of another file.

The only read material is the consumer's use of the comparison and the H44 statement that fixes
the range `M > 12`. Neither supplies the inequality itself.

## Adversarial counterexample search

Before proving the claim, I tried to refute it. A float run is a guess and not a proof; this
section is evidence only, and the proof in the next section does not use it.

**Negation to attack.** A counterexample would be real `p` with `0 < p < 1` and real `M > 12`
such that `p^5 <= p^M`, equivalently `p^(M-5) >= 1` after dividing by `p^5 > 0`. Since
`M - 5 > 7 > 0`, this asks whether a positive power of a number below one can reach one. The
answer is no (Lemma 3 below). The search looks for numerical failure of either the claim or the
first pass's reduction `p^M <= p^12`.

**What was tried.** A script (`/tmp`, not in the repo) sampled:

1. 200,000 random pairs: `p` log-uniform over `[1e-14, 1)`, `M = 12 + delta` with `delta`
   log-uniform over `[0.02, 200]`. It tested `p^5 > p^M` and `p^M <= p^12` at every point.
2. The boundaries: `M` just above `12` (`12.000001`, `12.0001`, `12.1`, `12.5`); `p` near one
   (`0.999999`), near one half, and near zero (`1e-6`, `1e-9`); non-integer `M`.
3. Large `M` (`1000`) and `M` depending on `p` (`M = 12 + 1/(1-p)` for `p = 0.9, 0.5, 0.1,
   0.001`), to cover a tube exponent that is not a fixed independent constant.
4. The excluded boundaries `p = 1` and `M = 12`, to check what the hypotheses are excluding.

**Result.** Zero failures of `p^5 > p^M` and zero failures of `p^M <= p^12`, at every sampled
point. The smallest sampled margin `p^5 - p^M` was about `1.0e-70`, at
`p = 1.0000189587e-14`, `M = 12.0492877`: positive, and due to `p^5` staying above an
underflowed `p^M`. At `p = 1`, `p^5 = p^M = 1`, so strictness fails but `p < 1` excludes it. At
`M = 12`, `p^12 < p^5` still holds; the statement is strict there too, and needs only `M > 5`.
No counterexample.

The search also exposed no defect in the first pass's reduction: `p^M <= p^12` held whenever
`M >= 12`. The first pass's route is correct; this pass simply takes a different one.

## 1. The different exact proof (the direct split)

Fix real `p` with `0 < p < 1` and real `M > 12`. Let `E` be the real exponential and `ln` its
inverse on `(0, infinity)`, as in Appendix A. Define the real power by

    p^x := E(x ln p)      for every real x.                                               (1)

For a whole number `n`, `E(n ln p) = E(ln p)^n = p^n` by the addition formula (A.2), so (1)
agrees with the usual integer powers.

**Lemma 1: `ln p < 0`.** `p < 1 = E(0)`, and `E` is strictly increasing (A.3); applying the
increasing inverse `ln` gives `ln p < 0`.

**Lemma 2: for every real `u < 0`, `0 < E(u) < 1`.** Let `s := -u > 0`. By (A.3),
`E(s) > 1` (every term of the series beyond the constant is positive). By (A.2),
`E(u) E(s) = E(u + s) = E(0) = 1`. Hence `E(u) = 1 / E(s)`, which lies in `(0, 1)` because
`E(s) > 1`. This is the reciprocal form, not the monotonicity of `x -> p^x` that the first pass
used.

**Lemma 3: for every real `t > 0`, `0 < p^t < 1`.** By (1), `p^t = E(t ln p)`. Since `t > 0` and
`ln p < 0`, the product `u := t ln p` is negative. Lemma 2 gives `0 < E(u) < 1`, which is
`0 < p^t < 1`.

**Main step.** Put `t := M - 5`. Since `M > 12`, `t > 7 > 0`. By the addition formula (A.2),

    p^M = E(M ln p) = E(5 ln p + (M - 5) ln p)
        = E(5 ln p) * E((M - 5) ln p)
        = p^5 * p^(M-5).                                                                  (2)

Lemma 3 with `t = M - 5` gives `0 < p^(M-5) < 1`. Multiplying (2) by the positive number `p^5`,

    p^M = p^5 * p^(M-5) < p^5 * 1 = p^5.                                                  (3)

That is `(E1)`: `p^5 > p^M` for every real `M > 12`.

**The sharp form.** The same argument with `t = M - 5` needs only `M > 5`, because then
`t > 0` and Lemma 3 applies. So `(E2)` holds: `p^5 > p^M` for every real `M > 5`. At `M = 5`,
(2) gives `p^M = p^5`, so the strict inequality is sharp; `M = 5` is the exact threshold.

**Comparison with the first pass.** The first pass proved that `x -> p^x` is strictly decreasing
and sandwiched `p^M <= p^12 < p^5`. That proof used strict monotonicity of `E` twice. This proof
uses only the reciprocal identity `E(u)E(-u) = 1` and `E(s) > 1` for `s > 0`, and never compares
two different exponents. It also obtains the sharp threshold `M > 5` directly rather than as a
second application. Both proofs are complete; they share only the power-series base of
Appendix A.

## Appendix A. The analysis base: the real exponential

This appendix records exactly what the proof assumes. It is a written proof, not a read join,
but chemlean cannot check real analysis, which is the strict-closure barrier in section D.

### A.1 Definition

For real `x`, set `E(x) = sum_{n>=0} x^n / n!`. The ratio of consecutive term magnitudes tends to
`0`, so the series converges absolutely for every `x`; `E` is smooth and may be differentiated
term by term, giving `E'(x) = E(x)`. The constant term gives `E(0) = 1`.

### A.2 The addition formula

The Cauchy product of the absolutely convergent series for `E(x)` and `E(y)` is absolutely
convergent and equals

    E(x) E(y) = sum_{n>=0} ( sum_{k=0}^{n} x^k/k! * y^(n-k)/(n-k)! )
              = sum_{n>=0} (x + y)^n / n!  =  E(x + y),

by the binomial theorem. Hence `E(x + y) = E(x) E(y)` for all real `x, y`.

### A.3 Positivity and strict monotonicity

`E(x) E(-x) = E(0) = 1`, so `E(x)` is never zero. For `x > 0`, every term of the series is
positive, so `E(x) > 1 > 0`; for `x < 0`, `E(x) = 1 / E(-x) > 0`. Thus `E` is positive
everywhere. For `a < b`, `E(b) = E(a) E(b - a)` with `b - a > 0`, so `E(b - a) > 1`; as
`E(a) > 0`, this gives `E(b) > E(a)`. Thus `E` is strictly increasing.

### A.4 The logarithm

`E` is continuous (a power series) and strictly increasing. Also `E(t) >= 1 + t -> infinity` as
`t -> infinity`, and `E(t) = 1 / E(-t) -> 0` as `t -> -infinity`. By the intermediate value
theorem, `E` maps the reals onto `(0, infinity)`; let `ln : (0, infinity) -> R` be its inverse.
It is strictly increasing, and `ln(1) = 0`.

This supplies exactly Lemmas 1 and 2: `ln p < 0` from A.3 and A.4, and `0 < E(u) < 1` for
`u < 0` from A.2 and A.3.

## B. How the consumer's places are covered

| Consumer place | Statement needed | Clause here |
| --- | --- | --- |
| section 10(b), `p^5 > p^M` for `M > 12` | `p^M < p^5` | `(E1)`, equation (3) |
| section 10(b), parenthetical `M > 5` | sharp threshold | `(E2)`, sharp form |
| section 10(b), "checked at `M = 13`" | `p^13 < p^5` | `(E4)`; program `the_direct_split_at_thirteen` |
| section 10(c), tube `p^M`, `M > 12`, not pullable beyond `p^5` | `p^5 > p^M` | `(E1)`, equation (3) |
| J-CLASS-C, tube radius `p^M`, `M > 12` | the hypothesis of `(E1)` | `(E1)` |
| program `the_p5_shift_exceeds_the_pM_tube_for_M_above_twelve` | `p^5 > p^13` | `(E4)`; program `the_direct_split_at_thirteen` |

No case is dropped: `p` is any real in `(0, 1)`, and `M` any real above `12` (indeed above `5`).
The `M = 13` check is one instance, not a reduction of the general statement.

## C. The program, and what it checks

[h7-shared-4-h-j-exponent-a2.chem.py](h7-shared-4-h-j-exponent-a2.chem.py) has six theorems,
all resting on `given(...)` antecedents, none on a `sorry`:

* `the_direct_split_at_thirteen`: `p^13 = p^5 * p^8`, `0 < p^8 < 1`, `p^13 < p^5`. This is the
  direct split at the consumer's checked instance; the first pass obtained `p^13 < p^5` through
  `p^13 = p^12 * p < p^12 < p^5`.
* `the_direct_split_at_six_and_twelve`: `p^6 = p^5 * p` and `p^12 = p^5 * p^7`, both below
  `p^5`.
* `the_p5_ratio_at_thirteen_exceeds_one`: `p^5 / p^13 = 1 / p^8 > 1`.
* `the_direct_split_shift_is_positive`: for symbolic `M > 12`, `M - 5 > 0` and `M - 5 > 7`, and
  `5 - M < 0`, with the witnesses `12` and `13`.
* `the_sharp_threshold_in_direct_split_form`: for symbolic `M > 5`, `M - 5 > 0`, and the first
  whole-number instances `p^6, p^7, p^8, p^12, p^13` below `p^5`.
* `the_checked_instance_collects`: the `M = 13` instance with its ratio.

The program does not check `p^M` for symbolic real `M`, and does not claim to. The real-exponent
step is Appendix A. No float appears in the program.

## D. What bars strict closure

Two things, both owned by the tree, not by the statement.

1. **The analysis base.** Lemmas 1 and 2 use the real exponential and its inverse, proved in
   Appendix A from the power series. Chemlean cannot check real analysis. Its language has no
   real power of an unknown and no symbolic logarithm; probed directly in this worktree:

   ```
   p**M        -> error: the power of an unknown has to be a whole number
   log(p)      -> error: cannot take log of p: it is not an exact number or quantity
   ```

   So the step `0 < p^(M-5) < 1` for the real unknown `M - 5` is not machine-checked. By the
   strict-closure convention recorded in [H-CLOSURE](H-CLOSURE.md) and applied by
   [SHARED-JOIN-AUDIT](SHARED-JOIN-AUDIT.md) to the analytic arguments, this standard analysis
   base reports `proved` and not strictly closed. No new chemlean rule is proposed here; adding
   one would be a separate pull request with its certificate, tests and ADR, and is outside this
   task.
2. **The second-agent recheck.** The strict rule asks for an independent second agent on the
   final text. This is pass a2, independent of pass a1, but it is another authoring attempt, not
   a review verdict on a1 or on itself. That recheck is owed by the tree.

There is no `sorry`, no read join and no open reduction in this leaf. The verdict is therefore
`proved` (the mathematics is complete) and `strict_closed = false` (the analysis base cannot be
machine-checked), matching the sibling analytic joins 30 and 41.

## Checks

Run in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```
uv run chemlean three_bodies/leaves/h7-shared-4-h-j-exponent-a2.chem.py
# ok (6 theorems; resting 6 on assumptions), exit 0
uv run chemlean --sorries three_bodies/leaves/h7-shared-4-h-j-exponent-a2.chem.py
# ok (6 theorems; resting 6 on assumptions), exit 0; no sorry listed
uv run ruff check three_bodies/leaves/h7-shared-4-h-j-exponent-a2.chem.py
# All checks passed!, exit 0
uv run ruff format --check three_bodies/leaves/h7-shared-4-h-j-exponent-a2.chem.py
# 1 file already formatted, exit 0
```

The six "resting on assumptions" are the `with given` proofs of the scalar facts and instances;
none is a `sorry`, and no theorem rests on a sorry.

For the consumer, I also ran:

```
uv run chemlean three_bodies/leaves/h4-k4-cnew-physical-per-circuit-impossible.chem.py
# exit 0; "not finished (24 theorems; resting 3 on sorry, 19 on assumptions)"
```

The consumer's own `p^5 > p^13` theorem passes inside that run. The consumer has three `sorry`
steps, none of them this comparison.

`general_theorem.chem.py --sorries` was not run: this leaf edits no file that program imports.
Only the two owned files were written; no other file was edited and nothing was committed.
