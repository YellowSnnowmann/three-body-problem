# h7-shared-4-h-j-exponent: the `p`-exponent comparison, synthesized

Shared join **H-J-EXPONENT** of the H cluster. The exact claim is

    for 0 < p < 1 and real M > 12:      p^5 > p^M,

and the reduction the task names is

    p^M <= p^12 < p^5.

This file synthesizes the three independent attempts
[a1](h7-shared-4-h-j-exponent-a1.md), [a2](h7-shared-4-h-j-exponent-a2.md) and
[a3](h7-shared-4-h-j-exponent-a3.md), together with the first proof
[h6-shared-join-41-h-j-exponent](h6-shared-join-41-h-j-exponent.md) it descends from. All four
give a complete proof and reach the same verdict; this file keeps the strongest part of each and
states the result once for every consumer.

Program: [h7-shared-4-h-j-exponent.chem.py](h7-shared-4-h-j-exponent.chem.py). It checks the
whole-number algebra of both routes, the `M = 13` and `M = 14` instances, the sharp-threshold
witnesses, the shifted-exponent arithmetic, and — by induction (`repeats`) — **every integer
`M >= 13` at once**, not only the single instance the consumer checks.

**Status: proved; `strict_closed = false`, for the tree's analysis-base reason.** Every step of
the mathematics is shown. There is no `sorry`, no join made only by reading, no open reduction,
and no missing case: `p` ranges over all of `(0, 1)` and `M` over all real numbers above the
stated threshold. The one non-algebraic input is the strict monotonicity of the real exponential
(equivalently of `x -> p^x`), which Appendix A proves from the power series; chemlean cannot
check real analysis, so by [H-CLOSURE](H-CLOSURE.md) this standard analysis base bars strict
closure, exactly as it bars [h6-shared-join-30-h-j-trig](h6-shared-join-30-h-j-trig.md) and
[h6-shared-join-41-h-j-exponent](h6-shared-join-41-h-j-exponent.md). A second thing is owed by
the tree: an independent second-agent recheck of this final text. Neither the mathematics nor the
claim is weakened to get the program to pass.

## The statement and the two exact routes

Let `p` be real with `0 < p < 1`, and let `M` be real. Define the real power by

    p^x := exp(x ln p)      for every real x,                              (1)

with `exp`, `ln` from Appendix A. For whole `n`, (1) agrees with `p^n` by the addition formula.

    (E1)  ln p < 0.
    (E2)  x -> p^x is strictly decreasing on the reals.
    (E3)  for every real M > 5:   p^M < p^5.                (sharp threshold)
    (E4)  for every real M > 12:  p^M <= p^12 < p^5, in particular p^5 > p^M.

`(E4)` is the assigned claim with the reduction written out; `(E3)` is the sharper form the
consumer's own section 10(b) states, and it implies `(E4)`, so proving it drops no case. Two
independent routes reach `(E4)`, and this file records both.

**Route I — the sandwich (a1, a3, and the first proof).** `p < 1 = exp(0)` and `exp` is strictly
increasing, so applying the increasing inverse `ln` gives `(E1)`, `ln p < 0`. Let `a < b` be
real; multiplying by the negative `ln p` reverses the inequality, `a ln p > b ln p`, and the
strictly increasing `exp` gives `p^a > p^b`. That is `(E2)`. With `a = 5`, `b = 12` it gives
`p^5 > p^12`; with `a = 12`, `b = M` and `M > 12` it gives `p^12 > p^M`. Chaining,

    p^5 > p^12 > p^M,   hence   p^5 > p^M   for every real M > 12.          (E4)

The same argument with `a = 5`, `b = M` and `M > 5` gives `(E3)` directly.

**Route II — the direct split (a2).** The same base, used differently and without comparing two
exponents. For real `u < 0`, put `s := -u > 0`; then `E(s) > 1` (every non-constant term of the
series is positive) and `E(u) E(s) = E(u + s) = E(0) = 1`, so `E(u) = 1 / E(s)` lies in `(0, 1)`.
Hence for real `t > 0`, `p^t = E(t ln p)` with `t ln p < 0`, so `0 < p^t < 1`. Now put
`t := M - 5 > 7 > 0`; by the addition formula,

    p^M = E(M ln p) = E(5 ln p) * E((M - 5) ln p) = p^5 * p^(M-5),
    p^M = p^5 * p^(M-5) < p^5 * 1 = p^5.                                    (E4)

The sharp form needs only `M > 5`, since then `M - 5 > 0`; at `M = 5` the split is `p^M = p^5`,
so `M = 5` is the exact threshold. Route II never uses strict monotonicity of `p^x`, only the
reciprocal identity `E(u) E(-u) = 1` and `E(s) > 1`.

**The algebraic half, machine-checked.** Both routes have a whole-number half that is pure
algebra:

    p^12 = p^5 * p^7,   0 < p^7 < 1,   so p^12 < p^5;                       (5)
    p^M = p^5 * p^(M-5), with 0 < p^(M-5) < 1 for integer M - 5 > 0.

The program checks (5), the `M = 13` and `M = 14` instances, the direct split `p^13 = p^5 p^8`,
and the ratio `p^5 / p^13 = 1 / p^8 > 1`. Crucially it checks the **whole integer family**
`p^(13+k) < p^5` for every `k >= 0` by a `repeats` induction: with `q_0 = p^13`,
`q_{k+1} = p q_k` and `t_0 = 1`, `t_{k+1} = p t_k`, the invariant `q = p^13 t`, `0 < t <= 1`,
`0 < q < p^5` holds at the start and is preserved in one step, so `p^M < p^5` for **every
integer `M >= 13`**, not merely `M = 13`. This is a genuine strengthening over the first proof's
finite instance check. The only exponent the induction does not reach is a non-integer real `M`,
which is exactly where the analysis base of Route I or II enters.

## Consumers

The task lists one consumer.

* **h4-k4-cnew-physical-per-circuit-impossible**
  ([md](h4-k4-cnew-physical-per-circuit-impossible.md),
  [program](h4-k4-cnew-physical-per-circuit-impossible.chem.py)), **read in full**, sections 1
  to 12, the sources list, the joins list, and the checks; its program **read** at the relevant
  theorems and **searched** for every `p**` use. The places that use this join are:
  - section 10(b), lines 411 to 416: "The H44 tube ... has radius `p^M`, `M > 12` ... The
    comparison slack `O(p^5)` is larger: `p^5 > p^M` for `0 < p < 1` and `M > 5` (checked at
    `M = 13`, `the_p5_shift_exceeds_the_pM_tube_for_M_above_twelve`)." This is `(E4)` for
    `M > 12`, its sharp parenthetical `(E3)` for `M > 5`, and the `M = 13` program check.
  - section 10(c), lines 418 to 424: "a tube of radius `p^M`, `M > 12`, cannot be pulled back
    beyond `d < p^5` in `v`-units." Again `(E4)`.
  - the joins list, J-CLASS-C, line 124: "the h44 tube radius is `p^M`, `M > 12`, in weighted
    normal coordinates." This is the **hypothesis** `(E4)` consumes, not the inequality itself;
    it is a read join of the consumer, not of this file.
  - the program, `the_p5_shift_exceeds_the_pM_tube_for_M_above_twelve` (lines 347 to 355):
    given `p > 0, p < 1`, it shows `p**5 > p**13` and `p**5 / p**13 > 1`. That is the `M = 13`
    instance, re-proved here as `the_consumer_instance_holds`.

  | Consumer place | Needed | Covered by |
  | --- | --- | --- |
  | 10(b), `p^5 > p^M`, `M > 12` | `p^M < p^5` | `(E4)`, Route I or II |
  | 10(b), parenthetical `M > 5` | sharp threshold | `(E3)`, Route I or II |
  | 10(b), "checked at `M = 13`" | `p^13 < p^5` | program `the_p13_and_p14_tubes_lie_below_the_p5_slack` |
  | 10(c), tube not pullable beyond `p^5` | `p^5 > p^M` | `(E4)` |
  | J-CLASS-C, tube radius `p^M` | hypothesis of `(E4)` | `(E4)` |
  | program `the_p5_shift_exceeds...` | `p^5 > p^13` | `the_consumer_instance_holds` |

  Nothing the consumer states is dropped. `M` is real: [note 185](../notes/185-b-shrinking-band.md)
  section 5 takes `M > 12` as a real tube exponent and keeps a separate integer `J`;
  [h44-tube-entry-growth](h44-tube-entry-growth.md) section 1 and A1 fixes `M` as a constant of
  its interface, with no integer restriction. So the join must hold for real `M`, and it does.

## What the synthesis of the attempts adds

The three attempts are independent and agree. Each proves the claim completely and reports the
same `proved` / not-strictly-closed verdict for the same analysis-base reason; none has a
mathematical error and none was weakened. This synthesis keeps:

* Route I of a1 and a3 (the sandwich), and Route II of a2 (the direct split): two genuinely
  different proofs from the same power-series base, so the join no longer rests on one argument.
* a1's `repeats` induction, the strongest machine-checked statement in the four files: every
  integer `M >= 13`, not only `M = 13`.
* a3's isolation of the exact boundary: the whole-number half is algebra, and the only step that
  leaves the algebra is crossing a non-integer real `M`, which is where the analysis base enters.
* the first proof's structure and its Appendix A, reproduced below.

This file does not repeat the attempts' limitation; it inherits and states it precisely: the
residual is a standard analysis base, not a read join and not a `sorry`.

## Sources read

* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md),
  **read** in full, and its program at the cited theorem, **searched** for every `p**` use.
* [h7-shared-4-h-j-exponent-a1](h7-shared-4-h-j-exponent-a1.md),
  [a2](h7-shared-4-h-j-exponent-a2.md), [a3](h7-shared-4-h-j-exponent-a3.md), md and program
  each **read in full**.
* [h6-shared-join-41-h-j-exponent](h6-shared-join-41-h-j-exponent.md) and its program, **read in
  full**; no error found in it.
* [h6-shared-join-30-h-j-trig](h6-shared-join-30-h-j-trig.md), the sibling convention that an
  analysis base reports `proved` and not strictly closed: **read**.
* [h44-tube-entry-growth](h44-tube-entry-growth.md) section 1 and A1, and
  [note 185](../notes/185-b-shrinking-band.md) section 5: **read**, for the real range `M > 12`.
* [H-CLOSURE](H-CLOSURE.md) and [SHARED-JOIN-AUDIT](SHARED-JOIN-AUDIT.md): **read**, the
  strict-closure rule and the analysis-base convention.
* chemlean `docs/specs/language.md` and `docs/specs/every-case.md`: **read**, to confirm the
  power of an unknown must be a whole number and `exp`/`log` of an unknown are not in the
  language.

No paper, textbook or float run is used as proof.

## Joins made by reading

None. The inequality is not taken from another leaf or note; both routes are proved here from the
power series of Appendix A, which is written out and not looked up. The only outside facts used
are the consumer's *statement* of the range `M > 12` and the H44 tube's fixing of `M` as real —
neither supplies the inequality.

## Appendix A. The analysis base: `exp` and `ln` from the power series

This appendix proves exactly what both routes use: the addition formula, positivity, strict
monotonicity of `exp`, and `ln` as its inverse. It is a written proof, not a read join; chemlean
cannot check it (real analysis), which is the strict-closure barrier above.

**A.1 Definition.** For real `x` set `E(x) = sum_{n>=0} x^n / n!`. The ratio of consecutive term
magnitudes tends to `0`, so the series converges absolutely for every `x`; `E` is smooth and may
be differentiated term by term, `E'(x) = E(x)`, and `E(0) = 1`.

**A.2 Addition formula.** The Cauchy product of the absolutely convergent series for `E(x)` and
`E(y)` is absolutely convergent and equals

    E(x) E(y) = sum_{n>=0} ( sum_{k=0}^{n} x^k/k! * y^(n-k)/(n-k)! )
              = sum_{n>=0} (x + y)^n / n!  =  E(x + y),

by the binomial theorem. Hence `E(x + y) = E(x) E(y)` for all real `x, y`.

**A.3 Positivity and strict monotonicity.** `E(x) E(-x) = E(0) = 1`, so `E(x)` is never zero.
For `x > 0` every term is positive, so `E(x) > 0`; by `E(-x) = 1/E(x)` it is positive everywhere.
For `t > 0`, `E(t) = 1 + t + sum_{n>=2} t^n/n! > 1`, every term positive. For `a < b`,
`E(b) = E(a) E(b - a)` with `b - a > 0`, so `E(b - a) > 1` and `E(a) > 0`, giving `E(b) > E(a)`.
Thus `E` is strictly increasing. `E(s) > 1` for `s > 0` is the fact Route II uses.

**A.4 The logarithm.** `E` is continuous and strictly increasing, `E(t) >= 1 + t -> oo` as
`t -> oo`, and `E(t) = 1/E(-t) -> 0` as `t -> -oo`. By the intermediate value theorem `E` maps
the reals onto `(0, oo)`; let `ln` be its strictly increasing inverse, with `ln(1) = 0`.

This completes the base: `exp = E`, with A.2, A.3 and A.4 supplying exactly what the two routes
use. It is the standard real-analytic development, recorded so the file says what it assumes.

## Why this is not strictly closed, and what a machine check would need

Strict closure is barred by two things, both owned by the tree, not by the statement.

1. **The analysis base.** Both routes use the strict monotonicity of the real exponential and its
   inverse, proved in Appendix A from the power series. Chemlean cannot check real analysis, and
   probed directly in this worktree its language gives:

   ```
   p**M   ->  error: the power of an unknown has to be a whole number
   log(p) ->  error: cannot take log of p: it is not an exact number or quantity
   ```

   So no chemlean program can even express `p^M` with a real unknown `M`, let alone prove its
   monotonicity. By the strict-closure rule of [H-CLOSURE](H-CLOSURE.md) this standard analysis
   base bars strict closure, as for joins 30 and 41.

2. **The second-agent recheck.** The strict rule asks for an independent second agent on the
   assembled argument. This synthesis is one agent; that recheck is owed by the tree.

A new chemlean rule would be needed only to *machine-check* the analysis base — a rule for the
strict monotonicity of `exp`, equivalently for a real power `p**M` with `p` in `(0,1)` and `M` a
real unknown above a whole number — with its part in `chemlean/src/chemlean/certificates.py`, its
tests beside the existing certificate tests, and an ADR. It belongs in chemlean as a pull request
and is **not** made here; the checker is not relaxed. The join itself is a theorem with a complete
written proof, proved two ways, with the whole integer family machine-checked.

## What is not claimed

* No dynamics. This file does not prove the H44 tube lemma, nor anything about `v*`, `C_old` or
  `C_new`; it proves only the exponent comparison those statements cite.
* No strict closure, for the two reasons above. The consumer's other inputs (S-SHIFT, S-ROWS,
  J-NFLAM, J-KEPLER, J-CLASS-C) are untouched; closing this join does not close the consumer.
* No claim that `M` is an integer. `M` is real; the induction is only the exact sub-family.
* No float is used as proof; the program is exact rational arithmetic and induction.

## Checks

Run in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves` on the companion program:

```
uv run chemlean three_bodies/leaves/h7-shared-4-h-j-exponent.chem.py
uv run chemlean --sorries three_bodies/leaves/h7-shared-4-h-j-exponent.chem.py
uv run ruff check three_bodies/leaves/h7-shared-4-h-j-exponent.chem.py
uv run ruff format --check three_bodies/leaves/h7-shared-4-h-j-exponent.chem.py
```

The "resting on assumptions" theorems are the `with given` proofs of the scalar facts and
instances; none is a `sorry`, and `--sorries` lists nothing. `--sorries` on
`general_theorem.chem.py` was not run: this leaf edits no file that program imports. Only the two
owned files were written; no other file was edited and nothing was committed.
