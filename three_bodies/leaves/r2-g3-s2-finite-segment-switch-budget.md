# R2 / G3 / S2: a finite switch budget on a finite segment

Serves `g3-s2`. Kind: reduction. Program: `r2-g3-s2-finite-segment-switch-budget.chem.py`
(6 theorems, 1 named sorry, 5 resting on assumptions; `--sorries` lists the one).

**Status: proved-conditional.** The inequalities are shown (algebra in chemlean, the rest by
hand). They rest on the dwell-time leaf, and on one hypothesis that this leaf does not prove: a
uniform loss c per switch. The statement as given needs one correction (section 3, point 1).
It closes only the **finite-segment half**. For an infinite tail nothing follows (section 5).

## Sources and joins by reading

| Source | Status |
| --- | --- |
| `s2-switch-certificate-carry.md`, sections 3 and 4 | read in full. Section 3 point 2 (the dwell time is a lower bound on the gap between changes) and section 4 (a fixed loss per switch uses up any margin) are used. |
| `s2-hysteresis-dwell-time.md` | read in full. Steps 1 to 5 and the rule of section 3 are used as stated. Not re-proved here. |
| `s2-jacobi-change-map.md` | read in full. Only the norm facts of section 5 are used (weighted norm exactly 1, Euclidean norm at most the golden ratio phi). Not re-proved. |
| Outside papers | none. |

Hand joins:

- J1. The dwell-time lemma (leaf `s2-hysteresis-dwell-time`): consecutive changes are at least
  tau_h = (h-1)d/(2V) apart, V^2 = 2S/(d mu_min). Taken from that leaf, which proves it.
- J2. The per-switch loss c. It is a hypothesis (section 2). No program here derives it.
- J3. That the margin does not lose anything **between** switches (section 2, H3). Also a
  hypothesis.
- J4. The clearing of the division in `below_tau_star_the_budget_is_not_used_up`: the program
  proves the cleared form. The step from `tau < tau_star` to the cleared form is one
  multiplication by 2Vc > 0, by hand.

No float run.

## 1. Setting

Masses, G = 1, E < 0, rule and notation of the dwell-time leaf: a change from the pair P to a
pair Q happens when g_P = h gmin, with Q a minimizing pair, h > 1. All three gaps are at least
d > 0 on [0, tau]. V bounds every relative speed, V^2 = 2S/(d mu_min). The changes in [0, tau]
are at times t_1 < ... < t_N (a change at t = 0, if there is one, counts).

## 2. Hypotheses on the margin

Let mu(x) be the margin as a function of the state, written in the chart of the current pair.

- H1. Lipschitz and chart change. At each change the new state is the image of the old one by the
  map of `s2-jacobi-change-map`. The margin, read in the new chart, is at least the old margin
  minus c, c > 0. The same c is used for every change. Caution on where c comes from: Lip(mu) times the
  width of the enclosure times the change of norm bounds only the loss from re-expressing an
  **enclosure** in the new chart. It does not bound the jump between the two margin
  functions at the same physical state, mu_Q(x) against mu_P(x) (different pair energies;
  `s2-switch-certificate-carry` section 3 point 1: the gate gives no lower bound on the
  defect of the new pair). That jump is also part of c in H1, and nothing here controls it.
- H2. The constant c is the same for all N changes. This holds for widths measured in the
  weighted norm (factor exactly 1, jacobi leaf section 5) with a Lipschitz constant in that
  norm, valid in each of the three charts (the forms W differ between charts; a maximum over
  three charts exists if each is finite). It does **not** follow if widths are taken in the Euclidean norm. There each change may
  multiply the width by up to phi, and N changes give phi^N, so the loss is not constant.
  This is a point the original request did not state; I take H2 as part of the hypotheses.
- H3. Between changes the margin does not drop. It is carried by the flow within one chart, by
  whatever lemma gives the carry for one binary (M1). H3 is close to node B (the carry of the
  margin along a segment) and is not shown. Without H3 only the bookkeeping at the
  changes is controlled.

H1 to H3 are the hypotheses. They are not proved here (J2, J3).

## 3. Theorem and proof

**Theorem.** Under section 1 and H1 to H3:

1. N <= 1 + 2 V tau / ((h-1) d).
2. If e is the margin at time 0 and tau < tau* := ((e/c - 1)(h-1)d)/(2V), then the margin at
   time tau is at least e - N c > 0.
3. tau* > 0 if and only if e > c.

**Proof.**

(1) The dwell-time leaf, step 4, gives t_{n+1} - t_n >= tau_h = (h-1)d/(2V) for consecutive
changes. So t_N >= t_1 + (N-1) tau_h >= (N-1) tau_h. Since t_N <= tau, (N-1) tau_h <= tau, that is
N <= 1 + tau/tau_h = 1 + 2V tau/((h-1)d). This is step 5 of that leaf. Chem
`the_switch_count_bound_from_the_dwell_time` checks the arithmetic in the form (N-1)k <= 2V tau
implies N k <= k + 2V tau, with k = (h-1)d > 0.

(2) Put k = (h-1)d. The hypothesis tau < tau* means 2V tau c < (e - c) k (multiply by 2Vc > 0).
With N k <= k + 2V tau, we get N k c <= k c + 2V tau c < k c + (e - c) k = e k. Divide by k > 0:
N c < e. Chem `below_tau_star_the_budget_is_not_used_up`. Then by H1 to H3 the margin after N
changes is at least e - N c, which is positive (chem `margin_survives_below_tau_star`).

(3) With h > 1, d > 0, V > 0, c > 0: tau* has the sign of e/c - 1, which has the sign of e - c.
Chem `tau_star_is_positive_exactly_when_the_margin_exceeds_the_loss` (e > c gives tau* > 0) and
`tau_star_is_not_positive_when_the_loss_is_at_least_the_margin` (e <= c gives tau* <= 0). []

**Corrections to the statement as given.**

1. "Explicit and positive" holds only when e > c. If e <= c, tau* is not positive and the
   bound certifies no time at all. The count N >= 1 is allowed by the count (the switch at
   t = 0), so a margin e <= c is not covered even for a short segment. The claim is: positive
   iff e > c.
2. The count is a bound on **how many** changes can happen, from the lower bound on the gap
   between them. It is not a bound on how large the state drifts. The statement uses it only
   for N. That is what the dwell time gives, and what `s2-switch-certificate-carry` section 3
   point 2 asked to be separated.
3. The bound on N is sharp for this method only. It is not claimed that N changes occur. The
   real N may be 0 (for example on a gated level, `s2-switch-certificate-carry` Theorem A).
4. H2 (a uniform c) is needed and was not in the request (section 2).

## 4. Why it is explicit

All of e, c, d, V, h are numbers given by the data of the orbit and the level. For masses
and the energy level, V^2 = 2S/(d mu_min) is a formula in the masses and d. So tau* is a
closed form. Example only, to show the shape and not as a claim about any orbit: h = 1.002,
d = 1, V = 1, e/c = 10 gives tau* = 9 * 0.002 / 2 = 0.009. The dwell time is short when h is
close to 1, and so is tau*. A larger h raises tau*, but the gate leaf wants h at most hg.
This is a remark about the size of the bound, not part of the proof.

## 5. What does not follow (the infinite tail)

The theorem bounds N on [0, tau] for **finite** tau, and tau* is finite. It gives:

- No bound on tau for an infinite orbit. tau* is a number depending on e, c, d, V, h only. For
  every fixed e, c the segment [0, tau*] is a finite part of the orbit.
- No carry past tau*. At tau* the budget N c < e may fail: the bound allows N = 1 + 2V tau*/
  ((h-1)d) = e/c, and then e - N c = 0 (this equality is the algebra of
  `below_tau_star_the_budget_is_not_used_up` at the edge, not an orbit that attains it).
- Restarting does not help by itself. At tau* one would re-certify with a fresh margin e'. That
  needs a lower bound on e' from the history, which is C2 of `s2-switch-certificate-carry`
  section 5, and it is open. Re-using the same e after the restart would need the margin to
  have returned, which is node B.
- The number of changes over [0, infinity) may be infinite: the dwell leaf says only that they are
  locally finite.

So this leaf closes the finite-segment half of g3-s2 only. The infinite-tail half (C1, C3 of
`s2-switch-certificate-carry`) stays open. A summable loss, or a proof that the total number of
changes is finite, is still needed there.

## 6. What is not done

- H1 to H3 are hypotheses, with no derivation of c or of the no-loss-in-flow step. Named sorry
  `per_switch_loss_c` in the program.
- The dwell-time lemma is used from its own leaf, not re-run. Its chemlean file is separate.
- No test suite and no ruff were run, by instruction. Only this program was run:

      uv run chemlean three_bodies/leaves/r2-g3-s2-finite-segment-switch-budget.chem.py
      uv run chemlean --sorries three_bodies/leaves/r2-g3-s2-finite-segment-switch-budget.chem.py

  The first reports 6 theorems, 1 resting on a sorry, 5 on assumptions. The second lists
  `the_per_switch_loss_is_a_hypothesis`.
