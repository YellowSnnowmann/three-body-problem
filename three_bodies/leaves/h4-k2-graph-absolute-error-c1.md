# h4-k2-graph-absolute-error-c1. The absolute C^1 bound: reduction, exact cutoff, obstruction

Round 4 leaf (escalation pass), kind new-math. It serves the core **k2-graph** and the parent
obligation `the_real_error_is_small_in_c1_on_the_whole_range` of
[r3-k2-graph-decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md).
Program: [h4-k2-graph-absolute-error-c1.chem.py](h4-k2-graph-absolute-error-c1.chem.py)
(28 theorems; `--sorries` lists one, textbook).

**Status: proved-conditional. Strict closure: no.** The bound
`N <= 1/(60 kappa + 60)` (so `N <= 1/420` at `kappa <= 6`) is proved as a complete implication
from four hypotheses, three of them substantive: the exponential comparison with rate `c0` free
of `d`, the twist ratio `kappa <= 6`, the H6 cutoff `a = c0/N_H`, and the identification
(J-ident) of the chart error with the return error on the exact graph, a naming step absorbed
into `C`. This pass goes beyond the previous pass in three ways, all proved rather than
asserted. (Second repair round: only the provenance wording changed — the four-hypothesis count,
the label on the `q = 5/2` loss, and the note-185 rate name; the conditional status is
unchanged.)

1. **The cutoff condition is pinned exactly.** The previous pass used the conservative loss
   `q = 17/2` and stated the threshold as `c0 > 17a/2`. The correct statement is: with the loss
   `q` of the chosen comparison, the reduction closes **iff `N_H > q`** (Lemma A, Lemma U*). The
   available losses are `q = 17/2` (return-comparison, conservative), `q = 5/2` (exponential-
   assembly (E3), the smallest loss derived so far, not proved optimal), and `q = B` (note 185's
   `eps^(-B)`, whose comparison carries `p^(-B)`
   in place of `p^(-3)`). The first two satisfy `17/2, 5/2 < 18 <= N_H`; for `q = B` the identity
   `N_H = B + J + 11` gives `N_H - q = J + 11 > 0`. So `N_H > q` in every case, the H6 cutoff is
   comfortable, and the deduction does not depend on which loss is used, the `p^(-B)` being
   absorbed by a matching power of the exponential series.
2. **Necessity is sharp (Lemma U).** A `d`-free power bound on the `t`-drift of any degree is
   useless on the floor; an exponential bound of rate `b` works iff `b > q a`. So the absolute
   bound is *exactly* the exponential estimate with rate beating the loss, and not a weaker kind
   of hypothesis.
3. **The obstruction is non-vacuous (Lemma O).** The previous pass gave an exact area-preserving,
   zero-flux, `kappa = 1` map with `N >= delta`. This pass computes its chart error in closed
   form, `phi = delta sin(2 pi (lambda + r + n + gamma_0))`, so `||phi||_C1 = delta (1 + 4 pi)`;
   at `delta = 1/50` this is `> 1/4`. The model therefore **breaks the chart claim (c) itself**,
   not merely the inequality `N <= 1/420`. This makes precise that the chart-side data (area,
   zero flux, bounded `kappa`) cannot supply the bound: only the exponential smallness does.

The framing "close the chart half with NO averaging and NO exponential smallness" is therefore
correct only for the chart *lemma* (Lemma D of the decision leaf, which turns `N <= 1/(60 kappa+60)`
into (a) to (c)); it is false for `N` itself. Lemma U below is the reason. No claim is weakened:
the full range `exp(-a/p^3) <= d <= d0` is kept and no `d >= p^s` substitute is made.

## Sources, read status, and joins

Read in this worktree:

* [h4-k2-graph-return-comparison](h4-k2-graph-return-comparison.md), all sections. **Read in
  full.** Source of the comparison `||e||_{C^5(lambda,j)} <= C p^(-6) d^(-5) ||R_n|| <= C p^(-3)
  d^(-17/2) exp(-c0/p^3)`, of its CH-H, and of the apocentre exponents. Its `q = 17/2` is the
  conservative loss kept in Lemma A.
* [h4-k2-graph-exponential-assembly](h4-k2-graph-exponential-assembly.md), header and sections 1,
  5, 6, 7. **Read.** Its (E3) plus (5.1) give the improved loss `q = 5/2`: `||e||_C5 <= C_e p^(-3)
  exp(-(c0 - 5a/2)y)`, with `a = c0/N_H`, `N_H >= 18`. This is the smallest loss derived in the
  tree so far and the sharpest instantiation of the comparison used in Lemma A; it is not proved
  optimal.
* [r3-k2-graph-decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md),
  sections 1 to 9. **Read in full.** Defines `N`, `M`, `m`, `kappa` and supplies Lemma F and
  Lemma D; the chart claims (a) to (c) follow from `N <= 1/(60 kappa + 60)`, `delta <= 1/(25
  kappa)` and `phi_f <= 1/40`. Its section 9 names this leaf's target as an open sorry.
* [r3-k2-graph-shear-chart-relative-c1](r3-k2-graph-shear-chart-relative-c1.md), sections 1 to 6.
  **Read in full.** The chart notation; claim (c) is the bound `||phi||_C1 <= 1/4` on which
  Lemma O is calibrated; only the C^1 derivatives of `e` enter.
* [r3-k2-graph-exp-small-drift-in-nf-chart](r3-k2-graph-exp-small-drift-in-nf-chart.md), all
  sections. **Read in full.** Source of the `j = t/d` unit loss and of the `q = 17/2 = 1 + (5/2+5)`
  bookkeeping; E1, E2, E3 are its three named open inputs.
* [h4-k2-graph-exact-twist-ratio](h4-k2-graph-exact-twist-ratio.md), all sections. **Read in
  full.** Derives `M_tw/m <= 17/3 < 6` and the thresholds `1/420`, `1/150`, conditional on ND and
  ROWS. This is J-twist.
* [h4-k2-graph-absolute-assembly](h4-k2-graph-absolute-assembly.md), sections 1 to 8. **Read in
  full.** Its (ERR), (TW), cutoff ledger and section 5.4 model agree with this leaf; its (ERR)
  is the exponential smallness this leaf consumes.
* [r3-k2-graph-obstruction-d-below-exp-threshold](r3-k2-graph-obstruction-d-below-exp-threshold.md),
  all sections. **Read in full.** The `(L)` lower-bound obstruction; not used (section 3 note).
* [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md), header. **Read.** Its equation
  (20) `||e||_C5 <= C eps^(-B) exp(-b0/p^3)`, `eps = p d`, is the `q = B` instantiation of the
  comparison.
* [h4-k2-graph-exp-remainder](h4-k2-graph-exp-remainder.md), header; and
  [h4-k2-graph-nf-ham-zero-drift](h4-k2-graph-nf-ham-zero-drift.md), header. **Read.** Both
  reduce the exponential remainder to the same analytic inputs (CH-lambda, P-HAM); neither closes
  it. This fixes the honest status.
* [h4-k2-graph-invariant-density](h4-k2-graph-invariant-density.md), header; and
  [h4-k2-graph-full-band-exactness](h4-k2-graph-full-band-exactness.md), header. **Read.** The
  sibling chart inputs J-area and J-flux; not reproved here.
* [LEAF_B.md](../../LEAF_B.md), sections H, H6, H7; [H-ROUND3.md](H-ROUND3.md), k2 section;
  [H-ROUND2.md](H-ROUND2.md), D1 to D3. **Read.** The H6 range and the cutoff exponent
  `a = b0/(B+J+11)`, with `N_H = B+J+11 >= 18` quoted from the exponential-assembly leaf. Note
  185 only requires `B` large enough for its error power and `J` above a finite bound, so the
  integers `B, J` can be taken large enough for `N_H >= 18`; the earlier wording `B+J >= 3`
  was read from the r3 exp-small-drift leaf and does not by itself give `N_H >= 18`. Note 185
  writes the rate `b0`; this leaf identifies it with the comparison rate `c0` (the same
  exponential remainder), a read hypothesis (J-cutoff).

Quoted, not read: [Note 185](../notes/185-b-shrinking-band.md) (1), (6) and [Note 184](../notes/184-b-polar-band.md)
section 3, read *through* the leaves above, not re-read from the note in this pass; their quoted
content (the `eps^(-B) exp(-b0/p^3)` shape and the `O_d` graph remainder) is used only through
those leaves. Neishtadt 1984, Arnold-Kozlov-Neishtadt: **not read, not used.** No paper is used;
nothing rests on a paper seen only quoted.

Joins made only by reading (no program checks them):

* **J-E3.** The exponential comparison `||e||_{C^5} <= C p^(-3) d^(-q) exp(-c0 y)` with `C, c0`
  free of `d`. Read from the return-comparison leaf and the exponential-assembly leaf; open there
  (conditional on CH-lambda, P-HAM, TW-data, H-graph). This is the substantive input.
* **J-ident.** The chart error `e` is the return error on the exact invariant graph; the
  difference is the graph's normal displacement and is absorbed into `C`. Read from the
  graph-transform and assembly leaves.
* **J-twist.** `kappa = M_tw/m <= 17/3 < 6`, conditional on ND and ROWS. Read from
  exact-twist-ratio.
* **J-cutoff.** `a = c0/N_H` with `N_H = B+J+11 >= 18`; the primitives `B, J, c0` are not
  extracted. H6's choice, read, not proved. Note 185 states the cutoff with its own rate `b0`,
  `a = b0/(B+J+11)`; identifying `b0` with the comparison rate `c0` is a read hypothesis. The
  deduction uses only the resulting `a = c0/N_H`, so the implication is unaffected by the name.
* **J-textbook.** Mean value theorem, chain rule, inverse function theorem, Stokes, `int w^(-s)`
  apocentre exponents, and `exp(z) >= z^r/r!` for `z >= 0` (the last is the program's one `sorry`).

## 1. Statement

Fix the masses and put `y = p^(-3)`. Let `c0 > 0` be the exponential rate of the comparison. Let
`q >= 1` and `C > 0` be constants of the comparison, free of `d`. Let `N_H >= 18` and set the H6
cutoff exponent `a = c0/N_H`. Let `0 < d0 <= 1`. On the band `U = S^1 x I0`, `I0 = [3.1, 3.9]`,
let

    G(lambda, j) = (lambda + omega0(j) + e1, j + e2),       e = (e1, e2) 1-periodic,

be the exact patched return on the invariant graph, in the shear chart of the decision leaf, and
put

    N = |e1| + |e1_l| + |e1_j| + |e2| + |e2_l| + |e2_j|,
    m = min|omega0'|,  M_tw = max_{1<=k<=5} sup|omega0^(k)|,  kappa = M_tw/m.

> **Lemma (absolute C^1 error).** Assume
>
> * **(CMP-q)** `||e||_{C^5(lambda,j)} <= C p^(-3) d^(-q) exp(-c0 y)`, with `C, c0` free of `d`;
> * **(J-ident)** the chart error equals the return error on the exact graph;
> * **(J-twist)** `kappa <= 6`;
> * **(H6)** `a = c0/N_H` with `N_H > q`.
>
> Then there is `p1 > 0`, depending on `C, c0, q, N_H, d0` but **not on `d`**, such that for every
> `0 < p < p1` and every `d` in `[exp(-a y), d0]`,
>
>     N <= 1/420 = 1/(60 * 6 + 60) <= 1/(60 kappa + 60).

"Uniformly in `d`" means exactly that `p1` is independent of `d`.

## 2. The reduction; the exact form of the cutoff

Write `beta = c0 - q a = c0 (1 - q/N_H)`.

1. **From `d`-power to exponent.** On the floor `d >= exp(-a y)`, `log d >= -a y`, so
   `d^(-q) = exp(-q log d) <= exp(q a y)`
   (`the_floor_turns_the_d_power_into_an_exponent`, with `q > 0`). Hence
   `||e||_{C^5} <= C p^(-3) exp(-beta y)`.
2. **`beta` is fixed and positive exactly when `N_H > q`.** `beta = c0(1 - q/N_H) > 0` iff
   `N_H > q` (`the_net_exponent_positive_iff_N_above_q`), and `beta <= 0` iff `N_H <= q`
   (`comparison_vacuous_when_NH_below_q`). The number `beta` is built from the masses and the
   cutoff integers only; no `d` enters. At `q = 17/2`, `N_H >= 18` gives `beta >= 19 c0/36`
   (`the_cutoff_gives_a_positive_net_exponent`); at the improved `q = 5/2` it gives
   `beta >= 31 c0/36` (`the_sharp_loss_gives_a_positive_net_exponent`). The conservative `17/2`
   is implied by H6's own `a(B+J+10) < b0` (with `b0` read as `c0`), i.e. `a < 2c0/17`
   (`the_cutoff_condition_is_a_times_B_plus_J_plus_ten_below_c0`).
3. **`N <= 6 ||e||_{C^5}`.** Each of the six terms of `N` is a mixed derivative of order at most
   one, and the `C^5` norm maximises over orders up to five, so each term is at most
   `||e||_{C^5}` and the sum is at most six times it
   (`the_sum_norm_is_at_most_six_c5_norms`). Renaming `6C` as `C`,
   `N <= C p^(-3) exp(-beta y)`.
4. **Exp beats the power.** For `z = beta y >= 0`, `exp(z) >= z^4/24`, so
   `exp(-beta y) <= 24/(beta y)^4 = 24 p^12/beta^4`; hence `N <= 24 C p^9/beta^4`
   (`the_prefactor_is_below_the_target_for_small_p`, `the_threshold_power_is_nine`). Choose
   `p1 = min(1, (beta^4/(10080 C))^(1/9))`. Then for `0 < p < p1`, `24 C p^9/beta^4 <= 1/420`.
5. **The chart threshold.** At `kappa <= 6`, `60 kappa + 60 <= 420`, so `1/420 <= 1/(60 kappa+60)`
   (`the_chart_threshold_at_kappa_six_is_one_over_420`; the sharper `kappa <= 17/3` gives `1/400`,
   `the_exact_twist_ratio_gives_one_over_four_hundred`). Therefore `N <= 1/(60 kappa + 60)`
   (`the_error_bound_is_below_the_chart_threshold`). QED.

`p1` depends on `C, beta, c0, q, N_H, d0`, all fixed, and not on `d`. The worst case in `d` is the
floor, since `d^(-q)` is decreasing in `d`; the bound above is at the floor and covers the band.

**Remarks.** (i) The whole deduction is driven by the single number `beta`; only the condition
`N_H > q` matters. Every available loss satisfies it: `17/2, 5/2 < 18 <= N_H`, and for `q = B`,
`N_H - B = J + 11 > 0` since `N_H = B + J + 11`. The `q = B` comparison carries `p^(-B)` rather
than `p^(-3)`; step 4 uses a power of the exponential series above `B`, and the conclusion stands.
(ii) Using RC's own sharper `d^(-5)` gives `beta0 = c0 - 5a >= 13c0/18 > 0`
(`the_sharper_loss_gives_a_better_exponent`). (iii) The constant `C` is not extracted, so `p1` is
ineffective; the lemma is asymptotic in `p`, which is what the chart lemmas use.

## 3. Necessity: the exponential is unavoidable

Let `delta t` be the per-circuit change of the centred action `t`, so that the second row of the
exact return is `e2 = delta j = delta t / d` (the shear variable is `j = t/d`).

> **Lemma U.** On the floor `d >= exp(-a y)`:
>
> 1. **(power is useless.)** A `d`-free power bound `|delta t| <= K p^M` gives
>    `|e2| <= K p^M exp(a y)`, which is unbounded as `p -> 0` for **every** fixed `M >= 0`.
> 2. **(the threshold.)** A `d`-free exponential bound `|delta t| <= K p^(-m) exp(-b y)` gives
>    `|e2| <= K p^(-m) exp((a - b) y)`, small for small `p` iff `b > a`; at the level of the
>    comparison loss `q` the requirement is exactly `b > q a`.

*Proof.* (1) `1/d <= exp(a y)`, so `|e2| <= K p^M exp(a y)`. With `z = a/p^3`,
`exp(z) >= z^(M+1)/(M+1)!` gives `p^M exp(a y) >= a^(M+1) p^(M - 3M - 3)/(M+1)!`, and the exponent
`-2M - 3` is negative for every `M >= 0` (`the_power_bound_exponent_is_negative`), so the quantity
tends to infinity. (2) The net exponent is `a - b`, small iff negative iff `b > a`
(`an_exponential_bound_needs_a_rate_above_the_loss`, `the_c5_reading_needs_the_rate_above_q_times_a`).
For the `C^k` norm the loss is `q`, giving `b > q a`. QED.

This is about the **method**: it does not say the real `delta t` is large. It says that no argument
knowing only a `d`-free power bound can conclude, and that a comparison with loss `q` and rate `c0`
concludes exactly when `c0 > q a`, i.e. `N_H > q` — the condition of Lemma A. The obstruction leaf's
`(L)` (a lower bound on the true drift) would add the converse; it is an unproved, source-less
assumption and is **not** used here. So the absolute bound is the same exponential estimate as the
relative route, with the twist weight `M` removed by the area/flux inputs — a real gain in the
*chart* estimate, not a proof that `e` is small.

## 4. Obstruction: the chart-side inputs do not bound `N`, non-vacuously

The task's Strategy Flux says the chart "closes with three absolute inputs" and hints that the
exponential smallness might be avoidable. The first two of those (a near-constant density and zero
flux) are chart inputs; they cannot produce the third (`N` small). The following exact model makes
this precise, and improves the previous pass by computing the chart error in closed form.

Fix `M > 0`, `0 < delta`, and put on `S^1 x (0, infinity)`

    omega0(j) = M j,   e1(lambda) = delta sin(2 pi lambda),   e2(lambda) = (delta/M) sin(2 pi lambda),
    G(lambda, j) = (lambda + omega0(j) + e1, j + e2).

Write `a(lambda) = 2 pi delta cos(2 pi lambda)`.

1. **Area preserving with constant density.** `DG = [[1 + a, M], [a/M, 1]]` and
   `det DG = (1 + a) - M (a/M) = 1` exactly (`the_model_is_area_preserving`). So `G` preserves
   `d lambda ^ d j`, with `rho = 1` and spread `delta_rho = 0`.
2. **Zero flux.** For `alpha = j d lambda`, `G^* alpha - alpha = (e2 + j e1_lambda + e2 e1_lambda)
   d lambda`; its `lambda`-mean is `(delta/M) mean(sin) + j0 (2 pi delta) mean(cos) +
   (delta/M)(2 pi delta) mean(sin cos) = 0`, since `mean(sin) = mean(cos) = mean(sin cos) = 0`
   (`the_model_has_zero_flux`). So the signed flux through every circle `j = j0` vanishes.
3. **Bounded twist ratio.** `omega0' = M` and `omega0^(k) = 0` for `k >= 2`, so `M_tw = m = M` and
   `kappa = 1` (`the_model_has_kappa_one`), well below `6`.
4. **The error is not small.** `sup|e1| = delta`, so `N >= delta`
   (`the_model_error_is_not_small`); at `delta = 1/50`, `N >= 1/50 > 1/420`.
5. **The chart claim (c) fails.** With `F = omega0(j+e2) - omega0(j) + e1(G) - e1` and
   `phi = F o Psi^(-1)`, the twist term equals `e1`: `M e2 = delta sin(2 pi lambda) = e1`
   (`the_model_twist_slope_times_the_drift_is_e1`), so `F = e1(G)`
   (`the_model_F_reduces_to_e1_after_the_twist_cancels`). That is
   `F(lambda, j) = delta sin(2 pi (lambda + M j + delta sin 2 pi lambda))`. Since
   `r = omega0(j) + e1 - n - gamma0 = M j + delta sin 2 pi lambda - n - gamma0`, we get
   `M j + e1 = r + n + gamma0` (`the_model_chart_argument_reduces_to_lambda_plus_r`). Hence

       phi(lambda, r) = delta sin(2 pi (lambda + r + n + gamma0)),

   so `sup|phi| = delta`, `sup|phi_lambda| = sup|phi_r| = 2 pi delta`, and
   `||phi||_C1 = delta (1 + 4 pi)`. At `delta = 1/50`, `(1 + 12)/50 = 13/50 > 1/4`
   (`the_model_chart_error_exceeds_a_quarter`). **Claim (c) of the chart fails.**

So an exact area-preserving, zero-flux map with `kappa = 1` can have `||phi||_C1 > 1/4`: the three
chart-side properties hold for every `delta > 0`, while `N >= delta` and (c) fails. They are
therefore insufficient for the chart claims; the missing input is a dynamical statement about the
real return, namely the exponential remainder **(CMP-q)**. This is a refutation of the **method**,
not of the real statement: the model is a local annulus map, not the three-body return map, and it
does not show that the real `e` is large. Lemma A shows the real `e` is small under **(CMP-q)**.

**What the area/flux inputs do give.** Lemma F and Lemma C of the decision leaf: the twist weight
`M` cancels from the chart estimate, so the smallness condition is *linear* in `N` rather than
`M N`. That is what makes the constant `1/(60 kappa + 60)` — not `1/(60 M ...)` — the right target.
The gain is not a proof that `N` is small.

## 5. What is shown; relation to the parent; status

Shown here by hand and exact arithmetic:

* Lemma A: `(CMP-q) + J-ident + J-twist + H6 => N <= 1/420`, with the exact cutoff condition
  `N_H > q` and an explicit `p1`;
* Lemma U: the power bound is useless for every degree, and the exponential threshold is exactly
  `b > q a`;
* Lemma O: the exact obstruction, including the closed form `phi = delta sin(2 pi (lambda + r + n
  + gamma_0))` and `||phi||_C1 = delta(1 + 4 pi) > 1/4` at `delta = 1/50`.

Not shown, and named open:

* **(CMP-q) and its analytic inputs.** This is the substantive gap. The exponential comparison is
  conditional on CH-lambda and P-HAM (the exponential-assembly leaf), which are themselves open
  (the exp-remainder leaf reduces them to the arc-field `CH_strip`, `CH_rates`, `CH_p_analytic`).
  If the analytic tube had to shrink with `d`, the rate `c0` would acquire a `d` and the route
  would fail at the floor. Nothing here claims otherwise.
* **J-ident, J-twist (ND, ROWS), J-cutoff.** Read joins; the primitives `B, J, c0` are not
  extracted, so `p1` is ineffective and no constant is claimed sharp.
* **The series bound** `exp(z) >= z^4/24` is the program's one `sorry` (textbook).

The negative statement that does **not** follow and is not claimed: nothing here says the real `e`
fails to be absolutely small, or that the target should be replaced by a polynomial floor
`d >= p^s`. The full exponential range is kept; the only condition on `a` is H6's own cutoff.

**Relation to the parent.** The decision leaf's Lemma C takes `N <= 1/(60 kappa + 60)`,
`delta_rho <= 1/(25 kappa)` and `phi_f = M|Flux|/rho_min <= 1/40` and concludes the chart claims
(a) to (c). This leaf supplies the first input; the density and flux inputs come from
[h4-k2-graph-invariant-density](h4-k2-graph-invariant-density.md) and
[h4-k2-graph-full-band-exactness](h4-k2-graph-full-band-exactness.md), and the C^4 input (d) from
[h4-k2-graph-twist-free-c4](h4-k2-graph-twist-free-c4.md), all conditional. So the parent
obligation `the_real_error_is_small_in_c1_on_the_whole_range` is now: **(CMP-q)** + J-ident +
J-twist + J-cutoff, with no separate absolute smallness assumption. The exponential smallness is
not removed; it is the content of **(CMP-q)**, converted to the fixed constant `1/420` by the H6
cutoff. Since **(CMP-q)** is itself open, k2-graph is not closed.

## 6. Program and checks

    uv run chemlean three_bodies/leaves/h4-k2-graph-absolute-error-c1.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-absolute-error-c1.chem.py
    uv run ruff check three_bodies/leaves/h4-k2-graph-absolute-error-c1.chem.py
    uv run ruff format --check three_bodies/leaves/h4-k2-graph-absolute-error-c1.chem.py

`chemlean` prints `not finished (28 theorems; resting 1 on sorry, 24 on assumptions)`. `--sorries`
lists only `the_series_bound_beats_the_power_prefactor`: `exp(z) >= z^4/24 for z >= 0 (all terms
of the series are positive): textbook`. The 24 "on assumptions" are the `with given(...)` theorems;
they check implications and inequalities, not the real map. `ruff check` prints `All checks
passed!`; `ruff format --check` prints `1 file already formatted`. No float run is used; all
numbers are exact fractions. Only the two owned files were written; no other file was edited and
nothing was committed. Full-repository tests and `general_theorem --sorries` belong to the final
judge and were not run.
