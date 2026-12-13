# r3-k2-graph-obstruction-d-below-exp-threshold. Where the chart route stops

Round 3 leaf, kind impossibility. It serves k2-graph. It sharpens section 7 and 8 of
[r2-g3-shear-chart-c1-small](r2-g3-shear-chart-c1-small.md).
Program: [r3-k2-graph-obstruction-d-below-exp-threshold.chem.py](r3-k2-graph-obstruction-d-below-exp-threshold.chem.py)
(10 theorems, one `sorry`, which is the converse direction).

**Verdict: proved-conditional (necessary condition), with one correction to the task text.**

Under a quoted lower bound on the drift (hypothesis (L) below), the relative hypothesis
`M sup|e2| <= 1/12` is false for every small `p` once `a >= 2 b0/5`, where `d = exp(-a/p^3)`.
So the chart route reaches only `a < 2 b0/5` for the C^1 claim, and only `a < b0/49` for the
C^4 claim with the exponent 32 of the r2-g3 leaf. This is a necessary condition of the route.
It is not a proof that the route works below the threshold, and it is not a proof that
`S4` fails for `a` above it.

**The correction.** The number `2 b0/5` comes out only if the exp-small drift `b0` is the
drift in the coordinate `t = d j`, so that the drift in `j` is that divided by `d`. If instead
the drift of `j` itself is `p^-5 exp(-b0/p^3)`, as the task wording reads, the same
computation gives `2 b0/3` (section 4). The task asks for `2 b0/5`, and the r2-g3 leaf
section 8 states its relative hypothesis in both units, so I take the `t` reading as the
intended one, and say so wherever it matters. The two readings must not be mixed.

Adversarial check: the algebra and the 10 theorems were re-run and hold (9 on assumptions, 1
sorry). The `t` reading is backed by r2-g3 section 8 (drift bound `p^3 d^(5/2)` in `t = d j`
units, `p^3 d^(3/2)` in `j` units) and by ROUND2 ("one circuit changes `t` by
`O(p^-5 exp(-b0/p^3))`"). ROUND2 does not say that its `t` is the chart's `d j`; that
identification is still a hand join. "Best `a` achievable" means an upper bound on what the
route can reach (necessary condition), not an `a` shown to work.

## Joins by reading, and sources

- **r2-g3-shear-chart-c1-small.md, sections 6 to 8: read in full.** It gives
  `M ~ C p^-3 d^(-3/2)` (a hand join there, not derived from the notes) and that the
  hypothesis `M sup|e2| <= 1/12` is needed for the model map (section 7). It gives the
  C^4 power `M^32` (its section 5, "crude").
- **Formula (5), note 185 section 4**, `p^3 omega = (K/I^3)(rho/(2D))^(3/2)(1+O(p^4))`:
  **read through the r2-g3 leaf only**, not re-read in the note. Used only as the lower
  bound (M) below. The relative `O(p^4)` error is assumed not to cancel the leading term in
  `omega0'`; that is part of (M), a hand join.
- **The lower bound on the drift: NOT READ, no source in the repo.** The task names a Stokes
  constant or an exponentially small splitting estimate. No paper was opened. It is stated
  as hypothesis (L), and **nothing rests on it** except the conditional conclusion of this
  leaf.
- `exp` multiplies by adding exponents, `exp(x) >= 1` for `x >= 0`, and
  `exp(x) >= x^4/24` for `x >= 0`: textbook, from memory.
- The numbers `b0` (the exponent of the exp-small drift) and the power `p^-5` are **not
  extracted** from the notes here. They are parameters.
- Nothing is quoted from a paper. This leaf does not touch Herman's theorem.

## 1. Setting

Use the notation of r2-g3 section 1: `G(lambda, j) = (lambda + omega0(j) + e1, j + e2)` on
`U = S^1 x I0`, `M = max_{1<=k<=5} sup_U |omega0^(k)|`. The relative hypothesis of
r2-g3 section 8 and of
[r3-k2-graph-shear-chart-relative-c1](r3-k2-graph-shear-chart-relative-c1.md) contains
`M sup|e2| <= 1/12`. Put `d = exp(-a/p^3)`, `a > 0`.

Hypotheses of this leaf (all quoted or assumed, none proved here):

- **(M)** `M >= m0 p^-3 d^(-3/2)` for some `m0 > 0` and all small `p`. This is formula (5):
  `omega0 = A (d j)^(-3/2)`, `omega0' = (3/(2j)) omega0 >= (3/10) omega0` for `j <= 5`, and
  `omega0` on `U` is at least of order `p^-3 d^(-3/2)` (r2-g3 section 7: `W`). Hand join:
  the `O(p^4)` remainder does not undo it.
- **(L)** The drift of `t = d j` per circuit, measured as `sup_U |d e2|`, is at least
  `D_t = L p^-5 exp(-b0/p^3)`, with `L > 0`, `b0 > 0`, for all small `p`, and for every
  `d` in the range. Equivalently `sup|e2| >= D_t / d`. This is the hypothesis the task
  names: "true drift only of order `p^-5 exp(-b0/p^3)` with no extra decay". It is
  an assumption about the real return map, not about the chart. A real lower bound of this
  shape would come from a Stokes-constant or splitting estimate. None is read here.

(L) is a lower bound on the **sup** of `e2` over `U`. A small average drift is no escape: the
hypothesis `M sup|e2| <= 1/12` bounds the sup, and (L) bounds the sup from below.

## 2. The computation

With `d = exp(-a/p^3)`:

    d^(-3/2) = exp(3a/(2 p^3)),      1/d = exp(a/p^3).

From (M) and (L):

    M sup|e2| >= m0 p^-3 exp(3a/(2p^3)) . L p^-5 exp(-b0/p^3) exp(a/p^3)
              =  m0 L p^-8 exp( ((5/2) a - b0) / p^3 ).

The exponent coefficient is `(3/2) a + a - b0 = (5/2) a - b0`
(`the_c1_exponent_threshold_is_two_fifths_of_b0`). It is `>= 0` exactly when `a >= 2 b0/5`.

## 3. The statement

**Proposition (necessary threshold, C^1).** Assume (M) and (L). If `a >= 2 b0/5`, there is
`p1 > 0` such that for all `p < p1`, `M sup|e2| > 1/12`. So the relative hypothesis of the
chart lemma fails, and (a), (b), (c) cannot be reached by that lemma at `d = exp(-a/p^3)`.

*Proof.* `exp` of a nonnegative number is `>= 1`, so by section 2
`M sup|e2| >= m0 L p^-8`. Choose `p1` with `p1^8 < 12 m0 L` (and `p1 <= 1`). For `p < p1`,
`m0 L p^-8 > 1/12` (`the_prefactor_beats_one_twelfth_for_small_p`,
`a_drift_at_or_above_the_threshold_breaks_the_relative_hypothesis`). QED.

Notes.

- The endpoint `a = 2 b0/5` is **excluded** too: the exponential is `1`, and the
  prefactor `p^-8` alone decides (`the_endpoint_a_equal_two_fifths_b0_is_also_excluded`).
  So the supremum of admissible `a` is `2 b0/5` and it is not attained.
- No `exp`-beats-power step is needed in this direction. It is the point of using the
  assumed lower bound: the threshold is where the exponent changes sign.

**The exact exponent, answer to the task.** The best `a` the chart route can reach with the
C^1 relative hypothesis is any `a < a_1* := 2 b0/5`. For a general power `M^q` of the
twist in the smallness condition `M^q sup|e2| <= const`, the coefficient is
`(3q/2 + 1)` and the threshold is `a < b0/(3q/2 + 1)`.

- `q = 1` (C^0, C^1): `a < 2 b0/5`.
- `q = 32` (C^4, with the crude exponent of r2-g3 section 5): `a < b0/49`
  (`the_c4_exponent_threshold_is_b0_over_49`). The true exponent in r2-g3 is smaller than
  32 (that leaf says so), so `b0/49` is a **lower** estimate of the C^4 threshold and the
  real one lies in `[b0/49, 2 b0/5)`. With any `q`, the threshold is at most `2 b0/5`.

## 4. The other reading

If `b0` is the exponent of the drift of `j` itself, `sup|e2| >= L p^-5 exp(-b0/p^3)`, the
factor `exp(a/p^3)` is absent. The exponent becomes `(3/2) a - b0`, and the thresholds are
`2 b0/3` for C^1 and `b0/48` for C^4. The same proof applies
(`if_the_drift_is_exponent_in_j_units_the_threshold_would_be_two_thirds_of_b0`). Which
reading is the real one is not decided here. It is a question about what `b0` means in
the notes that fix it, and the primitives `b0, B, J` are not extracted (ROUND2, D1 to D3).
The task's numbers (`2 b0/5`, `b0/49`) match the `t` reading.

## 5. What this does and does not show

- **Shown (conditionally on (M), (L)):** `a >= 2 b0/5` cannot be reached through the
  relative C^1 hypothesis. The quantifier `a` in H6 is therefore constrained: if the H6
  statement is to go through the chart route, `a < 2 b0/5` (C^1) and `a < b0/49` (C^4
  with the crude power), where `b0` is the true exponent of the drift.
- **Not shown:** that `S4` fails at `d = exp(-a/p^3)` for larger `a`. A different chart,
  or a method that does not need `M sup|e2| <= 1/12`, is not excluded. r2-g3 says so
  for the clock `chi`; the same open end holds here.
- **Not shown:** the converse. Below the threshold, `M sup|e2| < 1/12` needs the drift
  to be **at most** of the order `p^-5 exp(-b0/p^3)` as well, which (L) does not give.
  With such an upper bound the product is `<= C p^-8 exp(-kappa/p^3)`, `kappa > 0`, which
  is small by `exp(x) >= x^4/24`. That is one `sorry`
  (`the_sufficiency_direction_needs_exp_to_beat_a_power`).
- **The hypothesis (L) is the weak point.** It is a lower bound on the true drift, assumed
  from an unread source. If the true drift has an extra exponentially small factor
  (smaller `exp(-b0'/p^3)`, `b0' > b0`), the argument gives the larger threshold
  `2 b0'/5`. The leaf is a statement about `b0` as the **best** exponent that is also a
  lower bound.
- A float run is not used. No number here is a float.

## Remaining joins and open items

- (M): hand join, from formula (5) read via r2-g3 only.
- (L): quoted hypothesis. No source read. Nothing rests on it beyond the conditional.
- The meaning of `b0` (units of `t` or `j`): section 4, open.
- The power `q = 32` is the crude one of r2-g3 section 5, with unspecified `C_4`.
- Chemlean checks the exponent arithmetic and the final comparison with `1/12`, with the
  exponentials entered as positive unknowns. It does not check that `d^(-3/2)` equals
  `exp(3a/(2p^3))`, or that the exponentials multiply by adding exponents.
- One `sorry`: exp beats a power, plus the missing upper bound on the drift (converse).
