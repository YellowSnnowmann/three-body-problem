# h6-shared-join-22-h-exponential-remainder-absorbed: the exponential remainder is absorbed into `p^4 xi^3`

Shared join **h-exponential-remainder-absorbed** (an analytic estimate, not a chemlean rule). It
closes once the step that [h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md)
reads in its section 2 table (line 133) and uses to assemble its size bound (E): the remainder
`F = O(exp(-b0/p^3) xi^3)` of note 185 (1) satisfies `exp(-b0/p^3) <= p^6` once `p` is below a bound
that depends on `b0` alone; hence `F/p^2 = O(exp(-b0/p^3) p^-2 xi^3) <= C_f p^4 xi^3`. The same
sentence appears in two further leaves, listed under "Consumers" below.

**Status: proved; not strictly closed, for the tree's analysis-base reason** (and because this single
pass did not obtain the independent second-agent check that [H-CLOSURE](H-CLOSURE.md) also requires).
Every step is shown below. There is no `sorry`, no new read join, no open reduction, and no missing
case. The sole non-algebraic input is B1, the standard power-series lower bound `e^u >= u^3/6` for
`u >= 0`; it is stated and derived from the series, and chemlean cannot check it because `exp` of an
unknown is outside its proof language. Nothing else is assumed.

## The shared statement

Let `b0 > 0` be the fixed positive constant of the normal form of note 185 (1), and set

    p_F := b0/2 > 0.

Let `C_f >= 0` be any constant for which the note 185 (1) remainder obeys

    |F| <= C_f exp(-b0/p^3) xi^3                                         (H)

for every state with `0 < p <= p_F` and `xi >= 0`. (In the consumers, `C_f` is the constant named
in the table of h4-k4-cnew-traverse-end-energy-tests; `xi = 1/(p^2 R)` is the inverse scaled outer
radius of note 185 section 2.)

**SJE.** For every such state, that is for every `0 < p <= p_F` and every `xi >= 0`:

1. **(Threshold.)** `exp(-b0/p^3) <= p^6`. The proof gives the stronger chain
   `exp(-b0/p^3) < 6 p^9 / b0^3 <= (3/4) p^6 <= p^6`.
2. **(Reciprocal form.)** `exp(-b0/p^3) p^{-2} <= p^4`.
3. **(Absorption.)** `|F| / p^2 <= C_f p^4 xi^3`.

The bound `p_F = b0/2` depends only on `b0`, hence only on the mass ratios and the fixed chart
domains that determine `b0` in note 185. It does not depend on `d`, on `xi`, on the orbit, on time,
or on the crossing length. No bound on `xi` is required, and no `p <= 1` is required: SJE holds for
every `xi >= 0` and every `0 < p <= b0/2`.

**Why this is the shared statement.** The consumer's table row is literally
`F/p^2 = O(exp(-b0/p^3) p^-2 xi^3)` leading to `C_f p^4 xi^3` "once `exp(-b0/p^3) <= p^6`". SJE(1)
is that threshold, with `p_F` made explicit; SJE(2) is the division by `p^2`; SJE(3) is the absorbed
bound with the **same** constant `C_f` that the consumer then adds into `C = C_b + C_p + C_r + C_f`.
Nothing is weakened, no constant is changed, and no case (`xi = 0`, `p = p_F`, `b0` large or small)
is dropped.

## Consumers

The task lists one consumer. The other two are additional leaves that use the identical sentence; I
read them at the cited places and they are covered by SJE as written.

* **h4-k4-cnew-traverse-end-energy-tests** ([file](h4-k4-cnew-traverse-end-energy-tests.md)): **read
  in full**, including section 2 with its table (line 133), section 8 item 1, and "Joins made by
  reading". The table row `F/p^2 = O(exp(-b0/p^3) p^-2 xi^3)`, `at most C_f p^4 xi^3` once
  `exp(-b0/p^3) <= p^6`, and the program's own `the_two_sibling_bounds_assemble_the_link_error` and
  header line 7 use exactly (H) and SJE(3). SJE(3) supplies that row with `C_f` free of `d`, so the
  consumer's `A = C p^4` with `C = C_b + C_p + C_r + C_f` is free of `d`, as section 5 requires.
* **h4-k4-cnew-map-h4-two-ends** ([file](h4-k4-cnew-map-h4-two-ends.md)): section 6 bullet **read**
  (`F/p^2 = O(exp(-b0/p^3) p^-2 xi^3) <= C p^4 xi^3` once `exp(-b0/p^3) <= p^6`, i.e. `p <= p_F`) and
  section 10 item 1. Its program theorem `the_F_term_is_below_p4_xi3_once_p_is_small` checks only the
  single instance `b0 = 1`, `p = 1/2` and leaves the general threshold to the prose; SJE(1) is that
  general threshold, and SJE(3) the general absorption. Its `p_A = min(1, p_F, p_m)` stays free of `d`.
* **r2-g6c-h61-centred-action-identity** ([file](r2-g6c-h61-centred-action-identity.md)): section 3
  **read** (`F/p^2 = O(p^-2 exp(-b0/p^3) xi^3)`, "which is `O(p^4 xi^3)` for small `p`"). SJE(3) makes
  the phrase "for small `p`" explicit as `p <= b0/2` and supplies the bound.

No statement of any consumer is a premise of the proof; each is the same inequality being certified.

## Sources actually read

* [Note 185](../notes/185-b-shrinking-band.md), sections 1 to 5: **read directly** in this pass. Used:
  `E = -1/(2I^2) + rho B + U + F` with `U = -<Psi> + O(p^12 xi^3)` and `F = O(exp(-b0/p^3) xi^3)` for
  some `b0 > 0` (section 2, (1)); `xi = 1/(p^2 R)` (section 2); and section 5, where `b0` is a fixed
  constant and `a, B, J` are finite choices independent of the orbit (`a(B+J+10) < b0`). Section 7 was
  seen only through the consumer's quotation; nothing here rests on it.
* The three consumer leaves above: the task consumer **in full**; the other two at the cited sections.
* [language.md](../../../chemlean/docs/specs/language.md) and
  [every-case.md](../../../chemlean/docs/specs/every-case.md): **read**, to write the program. They
  state that `exp` and `log` of an unknown are not in the proof language, which is why B1 is a hand
  step.
* [h6-shared-join-4-h-weierstrass-theorem](h6-shared-join-4-h-weierstrass-theorem.md),
  [h6-shared-join-6-h-real-slice-identity](h6-shared-join-6-h-real-slice-identity.md) and
  [h6-shared-join-17-h-physical-energy-lower-bound](h6-shared-join-17-h-physical-energy-lower-bound.md):
  **read** for the shared-join format and the strict-closure convention. They are not premises.
* [H-CLOSURE](H-CLOSURE.md): **read** for the strict-closure rule (no `sorry`, no read-only join, no
  open reduction, no missing case, and a second-agent check).
* No external paper or textbook is quoted. B1 is standard analysis, recalled and stated below, **not
  looked up**.

## Joins made by reading (none)

The leaf adds no read join. Its one input beyond exact algebra is (H), the note 185 (1) size estimate
on `F`, which every consumer already carries as a given; (H) is the hypothesis of SJE, not a step that
this leaf replaces. The step this leaf replaces is the qualitative "`exp` beats any power for small
`p`", which the consumers read as standard; it is proved below. B1 is a standard analytic fact about
the exponential series, stated exactly in section A.1. No other leaf or note is a premise.

## A. The proof

### A.0 Notation

All quantities are real. Fix `b0 > 0`, `C_f >= 0`, and `p_F = b0/2`. Let `0 < p <= p_F` and
`xi >= 0`. Write `u = b0/p^3 > 0`.

### A.1 B1: the exponential is at least its cubic term

**Lemma B1.** For every real `u >= 0`, `e^u >= u^3/6`; for `u > 0` the inequality is strict.

*Proof.* The exponential is defined by its everywhere-convergent power series
`e^u = sum_{k>=0} u^k/k!`. For `u >= 0` every term `u^k/k!` is nonnegative. The partial sum through
the term `k = 3` is `1 + u + u^2/2 + u^3/6`, and it is a lower bound for the sum of all the
nonnegative terms; hence `e^u >= u^3/6`. For `u > 0` the terms `k = 0, 1, 2` are strictly positive,
so the inequality is strict. ∎

B1 is the sole input that chemlean cannot check: the proof search has no rule for `exp` of an
unknown (see every-case.md, "Products of given facts"). It is a definition-level property of `exp`,
not a result borrowed from another leaf.

### A.2 The threshold, SJE(1)

Apply B1 to `u = b0/p^3 > 0`:

    e^{b0/p^3} >= (b0/p^3)^3 / 6 = b0^3 / (6 p^9).

Both sides are positive. Taking reciprocals reverses the inequality:

    exp(-b0/p^3) = e^{-b0/p^3} <= 6 p^9 / b0^3.                              (A.1)

Now `p <= p_F = b0/2` gives `p^3 <= b0^3/8`, hence

    6 p^3 <= (6/8) b0^3 = (3/4) b0^3 < b0^3.

Multiplying `6 p^3 < b0^3` by the positive number `p^6/b0^3` gives

    6 p^9 / b0^3 = p^6 (6 p^3 / b0^3) <= (3/4) p^6 < p^6.                    (A.2)

Combining (A.1) and (A.2),

    exp(-b0/p^3) < 6 p^9 / b0^3 <= (3/4) p^6 < p^6,

so `exp(-b0/p^3) <= p^6`. This is SJE(1), and it holds at the endpoint `p = p_F` as well, because
B1 is strict at `u > 0`.

Only `b0 > 0` and `0 < p <= b0/2` were used. In particular `p_F = b0/2` depends on `b0` alone.

### A.3 The reciprocal form, SJE(2)

Divide SJE(1) by the positive number `p^2`:

    exp(-b0/p^3) / p^2 <= p^6 / p^2 = p^4.

This is SJE(2).

### A.4 The absorption, SJE(3)

By (H), `|F| <= C_f exp(-b0/p^3) xi^3`. Divide by `p^2 > 0`:

    |F| / p^2 <= C_f exp(-b0/p^3) xi^3 / p^2
              = C_f (exp(-b0/p^3) / p^2) xi^3
              <= C_f p^4 xi^3,

using SJE(2) and `xi^3 >= 0` in the last step. This is SJE(3).

### A.5 Only `b0` enters the bound

`p_F = b0/2`. The constant `b0` is fixed in note 185 (1) by the mass ratios and the fixed chart
domains, before any orbit, width `d`, or crossing length is chosen (note 185 section 5 chooses `a, J, B`
after `b0`). Therefore `p_F` and the consumer's `p_A = min(1, p_F, p_m)` carry no dependence on `d`.
No step above uses the sign or size of `F` beyond (H); in particular (H) is applied at the same
constant `C_f` that the consumer sums into `C`.

### A.6 Cases

The proof separates no case. It covers every `b0 > 0` (the threshold scales with `b0`), every
`C_f >= 0` (the absorption is monotone in `C_f`), every `0 < p <= p_F` including the endpoint, and
every `xi >= 0` including `xi = 0` (where SJE(3) reads `0 <= 0`). Nothing is missing.

## B. The companion program

[h6-shared-join-22-h-exponential-remainder-absorbed.chem.py](h6-shared-join-22-h-exponential-remainder-absorbed.chem.py)
checks the two exact-algebra gates of the proof and a concrete instance; it does **not** check B1.

* `the_threshold_clears_the_cubic_power`: from `b0 > 0` and `0 < p <= b0/2`,
  `6 p^3 <= b0^3` — the algebra of A.2.
* `the_threshold_gives_the_p_nine_bound` and `the_three_quarter_form`: the cleared form
  `6 p^9 <= p^6 b0^3` and `6 p^9 <= (3/4) p^6 b0^3`.
* `the_absorption_under_the_exponential_threshold`: with a nonnegative factor `E` obeying
  `E <= p^6`, `C E xi^3 / p^2 <= C p^4 xi^3` — the exact algebra of A.4, taking `E` for the
  exponential factor. This is the same device as the consumer, where `exp` of an unknown cannot be
  named.
* `the_concrete_exponential_bound_is_below_p_six` and `the_concrete_absorption_holds`: the exact
  instance `b0 = 1`, `p = 1/2`, `xi = 3`, `C = 7`. These use chemlean's `exp` on an exact number and
  are **evidence only**, as the tree requires; the proof is A.1-A.4.

The program has no `sorry`. Its `with given` theorems are stated for every case of their hypotheses
(the repo's usual scalar idiom) and rest on assumptions, not on missing steps.

## C. What this closes, and the strict status

This leaf discharges the read step at the three consumers' citations of `exp(-b0/p^3) <= p^6` and
`F/p^2 <= C_f p^4 xi^3`. No consumer statement, constant, threshold or case is altered; `C_f` is the
consumer's own constant and `p_F = b0/2` sits inside the consumer's `min(1, p_F, p_m)`.

Strictly closed: **no**, and the reasons are the tree's, not a gap in the argument.

1. **Analysis base.** B1 (`e^u >= u^3/6`, `u >= 0`) is a standard property of the exponential series
   that chemlean's proof search cannot express for an unknown `u` (it has no rule for `exp` of an
   unknown). This is the same kind of unshown analytic base that bars
   [h6-shared-join-4-h-weierstrass-theorem](h6-shared-join-4-h-weierstrass-theorem.md) and
   [h6-shared-join-6-h-real-slice-identity](h6-shared-join-6-h-real-slice-identity.md) from strict
   closure under [H-CLOSURE](H-CLOSURE.md). It is stated and proved in A.1, not read from a source.
2. **Second-agent check.** H-CLOSURE also requires an independent check of the assembled argument;
   this single-agent pass did not perform one. This is the only reason
   [h6-shared-join-17-h-physical-energy-lower-bound](h6-shared-join-17-h-physical-energy-lower-bound.md)
   is not strictly closed as well.

There is no `sorry`, no read-only join, no open reduction, and no missing case. The remaining bar is
the standard analytic base plus the absent second reader, exactly the two bars H-CLOSURE names.
