# Round 3 of subtree H

This file records round 3 of the H leaves. It follows [ROUND2.md](ROUND2.md) and the round 1 index in [README.md](README.md). The parent is node H of [LEAF_B.md](../../LEAF_B.md). Each leaf has a `.md` proof and a `.totum.py` program with the same stem. One leaf, schwarz-relative-weight, has no program. Links go to the `.md`.

## How to read this file

- Statuses are the leaf's own: **proved**, **proved-conditional** (named `sorry` or read joins), **reduced** (only cut into smaller open items), **refuted**.
- The check column is the second checker's verdict: **sound**, **sound-with-fixes**, **gap**. "none" means the leaf was not checked, because it was reduced or refuted without a check. A checker may downgrade a status. The table shows the checker's verdict.
- A float run is a guess and not a proof. Where a leaf quotes one, it says "evidence".
- **Strict closure** of a gap needs all of these: every leaf checked and sound, no `sorry`, no step joined only by reading, no open reduction, and no unread source that something rests on.
- By that rule **no gap is closed in round 3.** Each section says what blocks it.
- I did not run `--sorries` on `general_theorem.totum.py`, the full tests, or ruff. I did not open every `.totum.py` for a sorry count. The counts below are the ones the leaf authors and checkers reported.
- Three agents were cancelled. The Opus retries on `k7-clock-anchor-hit-test` and `k9-uc-uc-p0-threshold-computation` were cancelled, so those rows carry the Sonnet result. The check on `k5-tie-a-a-b1-leading-scalars` was cancelled, so that row is **unverified**.
- Only this file was written by this synthesis.

## Summary table

| Gap | Leaves | Proved | Cond. | Reduced | Refuted | Checker gaps | Closed? |
|---|---|---|---|---|---|---|---|
| k1 data and tube | 10 | 0 | 9 | 0 | 1 | 1 | no |
| k2 graph and shear chart | 9 | 2 | 4 | 3 | 0 | 0 | no |
| k3 twist error | 8 | 0 | 4 | 4 | 0 | 1 | no |
| k4 C_new | 10 | 0 | 5 | 5 | 0 | 1 | no |
| k5 tie sign, note 187 | 10 | 0 | 8 | 1 | 1 (unverified) | 1 | no |
| k6 Herman constants | 10 | 0 | 5 | 5 | 0 | 0 | no |
| k7 clock, inner floor | 11 | 0 | 9 | 2 | 0 | 0 | no, nearest |
| k8 topology | 8 | 1 | 6 | 1 | 0 | 0 | no |
| k9 U_c and U_b | 10 | 1 | 3 | 5 | 1 | 1 | no |

The totals are 86 leaves: 4 proved, 53 proved-conditional, 26 reduced, 3 refuted. The refuted k9 row is also a checker gap. The k1 checker gap is a proved-conditional leaf, and so are the k3, k4 and k5 gaps.

Only 4 leaves are "proved". Two of them (graph-separation, faa-di-bruno) still show named sorries in their programs. The label means the hand proof in the .md is complete.

## k1: Data D1 to D4, tube N0, d-free constants

| Leaf | Status | Check | Note |
|---|---|---|---|
| [k1-data-schwarz-relative-weight](r3-k1-data-schwarz-relative-weight.md) | proved-conditional | sound-with-fixes |  |
| [k1-data-relative-branch](r3-k1-data-relative-branch.md) | proved-conditional | sound |  |
| [k1-data-real-identification](r3-k1-data-real-identification.md) | proved-conditional | sound |  |
| [k1-data-real-set-constants](r3-k1-data-real-set-constants.md) | proved-conditional | sound-with-fixes |  |
| [k1-data-relative-cauchy](r3-k1-data-relative-cauchy.md) | proved-conditional | sound-with-fixes |  |
| [k1-data-reality-of-generators](r3-k1-data-reality-of-generators.md) | proved-conditional | sound-with-fixes |  |
| [k1-data-s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md) | proved-conditional | sound-with-fixes |  |
| [k1-data-saturated-tube](r3-k1-data-saturated-tube.md) | proved-conditional | sound-with-fixes |  |
| [k1-data-d-free-induction-constants](r3-k1-data-d-free-induction-constants.md) | proved-conditional | gap |  |
| [k1-data-outer-relative-chart](r3-k1-data-outer-relative-chart.md) | refuted | sound-with-fixes |  |

**Found.**
- The relative tube works. Width sigma = 1/24 gives explicit bounds with no d: root bounds 1.09 and 2.1, and a Schwarz weight M = 2.1 lambda k1 Rq0^2/c^2 ([relative-branch](r3-k1-data-relative-branch.md), [schwarz-relative-weight](r3-k1-data-schwarz-relative-weight.md)).
- The saturated tube lies in T_{C sigma}, C = exp(2 pi Lambda), Lambda <= 900. The checker fixed one error: the omega threshold 1/304 did not follow ([saturated-tube](r3-k1-data-saturated-tube.md)).
- On the real set, r0 = 1/16 and Rq0 = 169/100 are sharp ([real-set-constants](r3-k1-data-real-set-constants.md)). The identification of real p needs q bounded, or the physical Psi has a pole ([real-identification](r3-k1-data-real-identification.md)).
- S4a holds with beta0 = 9 and beta1 = 0 ([s4a-chart-transfer](r3-k1-data-s4a-chart-transfer.md)). Reality of the generators is shown on four joins by reading ([reality-of-generators](r3-k1-data-reality-of-generators.md)).
- Every constant of the H21 induction is a function of n, sigma, M, r0, K, rho and the inner widths only. So the d exponents are 0 ([d-free-induction-constants](r3-k1-data-d-free-induction-constants.md)).

**Refuted.** [outer-relative-chart](r3-k1-data-outer-relative-chart.md) is false as written. The checker re-derived all three counterexamples (exact rationals):
- A. The energy variable tau-hat has Jacobian of order 1/d near periapsis. At sigma = 1/24 and d <= rho k0/48 the relative tube holds real hyperbolic points with tau < 0.
- B. Far out, V is nearly parallel to Y. For small d the tube holds a radial orbit with Y x V = 0, so m is undefined.
- C. At apoapsis the ratio is 1/(1-e), which is not bounded.

The corrected statement needs sigma <= sigma_F d (the exponent is sharp) and a band Lambda in [Lambda_-, Lambda_+]. Its constants are not collected.

**Checker gap.** [d-free-induction-constants](r3-k1-data-d-free-induction-constants.md) was marked gap. One theorem rests on 3 named sorries: relative Cauchy on nested saturated tubes, flow and Taylor, and D1 to D4 in relative form. The exponent arithmetic holds.

**Closed?** No. D1 to D4 in relative form are not shown. The outer chart holds only with sigma of order d. The Lambda band is a hand join. Textbook sorries remain.

## k2: The d-uniform graph and the shear chart

| Leaf | Status | Check | Note |
|---|---|---|---|
| [k2-graph-exp-threshold-arithmetic](r3-k2-graph-exp-threshold-arithmetic.md) | proved-conditional | sound-with-fixes |  |
| [k2-graph-shear-chart-relative-c1](r3-k2-graph-shear-chart-relative-c1.md) | proved | sound |  |
| [k2-graph-twist-size-five-derivatives](r3-k2-graph-twist-size-five-derivatives.md) | proved-conditional | sound |  |
| [k2-graph-faa-di-bruno-exponent-improvement](r3-k2-graph-faa-di-bruno-exponent-improvement.md) | proved | sound |  |
| [k2-graph-decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md) | reduced | none |  |
| [k2-graph-obstruction-d-below-exp-threshold](r3-k2-graph-obstruction-d-below-exp-threshold.md) | proved-conditional | sound-with-fixes |  |
| [k2-graph-hyperbolic-m-ends-d-range-check](r3-k2-graph-hyperbolic-m-ends-d-range-check.md) | reduced | none |  |
| [k2-graph-exp-small-drift-in-nf-chart](r3-k2-graph-exp-small-drift-in-nf-chart.md) | reduced | none |  |
| [k2-graph-nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md) | proved-conditional | sound-with-fixes |  |

**Found.**
- The shear chart is proved with no sorry. Under M N <= 1/12 and N <= 1/100, Psi is a C^5 diffeomorphism and phi has size at most 2.1 M N <= 1/4 ([shear-chart-relative-c1](r3-k2-graph-shear-chart-relative-c1.md)).
- The Faa di Bruno exponent drops from 32 to 4 ([faa-di-bruno](r3-k2-graph-faa-di-bruno-exponent-improvement.md)). The condition B + J > 38 came only from the 32, and it is gone. The program still lists 3 sorries (the analytic steps).
- The twist has size at most 32 B (1+r) p^-3 d^(-3/2) in five derivatives, given J1 ([twist-size-five-derivatives](r3-k2-graph-twist-size-five-derivatives.md)).
- Below d = exp(-a/p^3) the relative hypothesis fails: the drift has a lower bound L p^-5 exp(-b0/p^3)/d ([obstruction-d-below-exp-threshold](r3-k2-graph-obstruction-d-below-exp-threshold.md)). The exponent arithmetic for the floor is checked ([exp-threshold-arithmetic](r3-k2-graph-exp-threshold-arithmetic.md)).
- In the lambda clock the normal-form bounds are free of d, on one sorry (CH-lambda) ([nf-chart-bounds-uniform-in-d](r3-k2-graph-nf-chart-bounds-uniform-in-d.md)).

**Reduced.**
- [decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md). The "iff sup|e2| <= 1/(12M)" is ill-posed in both directions. The new idea is area preservation plus zero flux. Then M enters only as kappa = M/m. For exact maps M sup|e2| <= 0.037 comes for free, so the relative hypothesis is a consequence.
- [exp-small-drift-in-nf-chart](r3-k2-graph-exp-small-drift-in-nf-chart.md). Three sorries E1, E2, E3: exponentially small remainder with a d-free rate, no j drift, and a loss d^(-17/2). Neishtadt and note 52 were not read.
- [hyperbolic-m-ends-d-range-check](r3-k2-graph-hyperbolic-m-ends-d-range-check.md). The C^4 case now follows from E1 to E3 when a < 2 c0/29. The lift needs only Heine-Cantor and the IVT. A fourth place where S4 uses the chart was found (U3, the intersection property).

**Closed?** No. Three reduced leaves, and the chain rests on E1 to E3. The range d < exp(-a/p^3) stays excluded.

## k3: The twist error

| Leaf | Status | Check | Note |
|---|---|---|---|
| [k3-twist-leaf-edit-list](r3-k3-twist-leaf-edit-list.md) | reduced | none |  |
| [k3-twist-band-recentering](r3-k3-twist-band-recentering.md) | reduced | none |  |
| [k3-twist-chart-split](r3-k3-twist-chart-split.md) | proved-conditional | sound-with-fixes |  |
| [k3-twist-N185-4-all-orders](r3-k3-twist-N185-4-all-orders.md) | proved-conditional | sound-with-fixes |  |
| [k3-twist-C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md) | reduced | none |  |
| [k3-twist-N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md) | proved-conditional | sound-with-fixes |  |
| [k3-twist-frame-term](r3-k3-twist-frame-term.md) | reduced | none |  |
| [k3-twist-shift-order-p4](r3-k3-twist-shift-order-p4.md) | proved-conditional | gap |  |

**Found.**
- **I2 has one answer: a chart split** ([chart-split](r3-k3-twist-chart-split.md)). In the centred chart the relative twist error is O(p^4) with C^8 constants free of d. In the physical chart t_B it is O(p^4/d), and that chart covers only d >= C0 p^4. The p^2 d term appears only if Omega_0(t) replaces the exact form, and then the value picks up p^2(d + eta). So "O(p^4 + p^2 d)" and "O(p^4/d)" were both partial readings of one fact. This holds on four steps taken from note 185 (named sorries).
- The shift between the charts is a translation: its p^4 part depends on z only ([band-recentering](r3-k3-twist-band-recentering.md)). Its leading term is nu p^4 W0^3/(2e) with nu = alpha beta, and it is positive ([shift-order-p4](r3-k3-twist-shift-order-p4.md)).
- N185-4 holds to all orders given four inputs ([N185-4-all-orders](r3-k3-twist-N185-4-all-orders.md)). N185-3 holds without the EXT input ([N185-3-smooth-slow-flow](r3-k3-twist-N185-3-smooth-slow-flow.md)).

**Reduced.**
- [C8-centred-return-time](r3-k3-twist-C8-centred-return-time.md). The task's prefactor was wrong: K/I^3 belongs to the turns, not the time. For T the I^3 cancels. The pole at W = 0 cannot arise in T. Not proved.
- [frame-term](r3-k3-twist-frame-term.md). The frame angle and the inertial apsidal angle share a leading term and cancel in the difference. Four smaller statements remain.
- [leaf-edit-list](r3-k3-twist-leaf-edit-list.md). Conditional on chart-split. Three of its seven items were incomplete. The p0 ledger must be re-based on the centred chart, not just relabelled, because ledger entry (i), 2 C_B p^4 <= d, has the same t_B origin. C0 needs 4 C_B p^4 <= d.

**Checker gap.** [shift-order-p4](r3-k3-twist-shift-order-p4.md) was marked gap. The algebra holds (I_1 was recomputed by quadrature to 15 digits at two points). The checker's downgrade concerns the sign conventions of U and e0^2.

**Closed?** No. Chart-split rests on four read sorries from note 185. C8-centred is reduced. The ledger is not yet re-based.

## k4: Move H3 and H4 to C_new

| Leaf | Status | Check | Note |
|---|---|---|---|
| [k4-cnew-cov-p4-table](r3-k4-cnew-cov-p4-table.md) | proved-conditional | sound-with-fixes |  |
| [k4-cnew-per-circuit-monotone](r3-k4-cnew-per-circuit-monotone.md) | proved-conditional | sound-with-fixes |  |
| [k4-cnew-audit-uses](r3-k4-cnew-audit-uses.md) | reduced | none |  |
| [k4-cnew-h3-transfer](r3-k4-cnew-h3-transfer.md) | reduced | none |  |
| [k4-cnew-cov-rows34](r3-k4-cnew-cov-rows34.md) | proved-conditional | sound-with-fixes |  |
| [k4-cnew-section-shift](r3-k4-cnew-section-shift.md) | proved-conditional | sound-with-fixes |  |
| [k4-cnew-rows](r3-k4-cnew-rows.md) | reduced | none |  |
| [k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md) | reduced | none |  |
| [k4-cnew-hamilton-rows](r3-k4-cnew-hamilton-rows.md) | proved-conditional | gap |  |
| [k4-cnew-definition](r3-k4-cnew-definition.md) | reduced | none |  |

**Found.**
- Label covariance of rows 3 and 4 holds on one join J1 ([cov-rows34](r3-k4-cnew-cov-rows34.md)). The potential-level p^4 table holds for all n >= 2 ([cov-p4-table](r3-k4-cnew-cov-p4-table.md)).
- Section shift: (a), (c), (d) hold with explicit terms. **(b) is false for the physical C_old and true for C_new.** The shift is O(p^7), from the spin ripple ([section-shift](r3-k4-cnew-section-shift.md)).
- Per circuit, C_new is monotone when Lambda |s| >= 2 M_r p ([per-circuit-monotone](r3-k4-cnew-per-circuit-monotone.md)).

**Reduced.**
- [definition](r3-k4-cnew-definition.md). C* is explicit with zero error. The task's C_new = C_old o Phi - {C,G} is only first order. All size claims reduce to the scalar H (S-H). Six sorries.
- [rows](r3-k4-cnew-rows.md). Row 4 is not uniform in v: the frame carries kappa = 1 + p v/sigma. This corrects the second attempt. Three sorries.
- [h3-transfer](r3-k4-cnew-h3-transfer.md). H33 carries over. "Reading 2" is ruled out. The sharp constants are M1 + eta and M2 + eta, at a cost |R| <= K0 p^12.
- [h4-pullback](r3-k4-cnew-h4-pullback.md). The claim was false on units: the test d >= K'' p^4 is wrong, and the tube is 2 p^M, not d p^2. Route B, with hit tests at the two ends only, closes it for every s > 0.
- [audit-uses](r3-k4-cnew-audit-uses.md). Class A uses (h331, h332, h64 S3) already hold for C_new. Classes B and C need work. Three sorries (NF_SIZES, R1, CLASSIFICATION).

**Checker gap.** [hamilton-rows](r3-k4-cnew-hamilton-rows.md) was marked gap. The covariance core is sound (the swap is a Poisson involution that commutes with the flow; 22 theorems). But ROW1 and ROW2 are typed in, not derived from the Hamiltonian. So the aim, to close the sorry of r2-g5-label-covariance, is not met. N1 to N3 remain.

**Closed?** No. Five leaves are reduced, and the round 2 label-covariance sorry is open.

## k5: Tie sign and the repair of note 187

| Leaf | Status | Check | Note |
|---|---|---|---|
| [k5-tie-pole-comparison-on-G-eq-F](r3-k5-tie-pole-comparison-on-G-eq-F.md) | proved-conditional | sound-with-fixes |  |
| [k5-tie-wieferich-per-prime-audit](r3-k5-tie-wieferich-per-prime-audit.md) | proved-conditional | sound-with-fixes |  |
| [k5-tie-n1-zero-order-six-audit](r3-k5-tie-n1-zero-order-six-audit.md) | proved-conditional | sound-with-fixes |  |
| [k5-tie-exact-finite-model-check](r3-k5-tie-exact-finite-model-check.md) | proved-conditional | gap |  |
| [k5-tie-a-a-b1-leading-scalars](r3-k5-tie-a-a-b1-leading-scalars.md) | refuted | cancelled | check cancelled; unverified |
| [k5-tie-single-convention-derivation](r3-k5-tie-single-convention-derivation.md) | proved-conditional | sound-with-fixes |  |
| [k5-tie-radial-scalar-frobenius-join](r3-k5-tie-radial-scalar-frobenius-join.md) | proved-conditional | sound-with-fixes |  |
| [k5-tie-reality-parity-principle](r3-k5-tie-reality-parity-principle.md) | proved-conditional | sound-with-fixes |  |
| [k5-tie-ub-excluded-by-hypothesis-and-order-ten](r3-k5-tie-ub-excluded-by-hypothesis-and-order-ten.md) | proved-conditional | sound-with-fixes |  |
| [k5-tie-cancel-branch-next-order](r3-k5-tie-cancel-branch-next-order.md) | reduced | none |  |

**Found.**
- The tie sign is stated without K1, by applying time reversal T at every state ([reality-parity-principle](r3-k5-tie-reality-parity-principle.md)). Conditional. One convention gives eps = (-1)^n q ([single-convention-derivation](r3-k5-tie-single-convention-derivation.md)).
- Pole comparison on G = F holds over a field of characteristic 0 ([pole-comparison-on-G-eq-F](r3-k5-tie-pole-comparison-on-G-eq-F.md)).
- The per-prime argument of note 187 does not need "radial scalar nonzero for all large primes" ([wieferich-per-prime-audit](r3-k5-tie-wieferich-per-prime-audit.md)). For N1 = 0 the order-six pole has coefficient n l N2/(4i), nonzero ([n1-zero-order-six-audit](r3-k5-tie-n1-zero-order-six-audit.md)).
- The radial scalar Frobenius join holds on five read joins NF, OR, ID, AR, W0 ([radial-scalar-frobenius-join](r3-k5-tie-radial-scalar-frobenius-join.md)).
- U_b lies outside the hypotheses of note 187, since x = n^2 - l^2 = 0 there. Note 187 never names Q7 or U_b. The order-ten row is an obstruction near U_b ([ub-excluded-by-hypothesis-and-order-ten](r3-k5-tie-ub-excluded-by-hypothesis-and-order-ten.md)).

**Refuted.** [a-a-b1-leading-scalars](r3-k5-tie-a-a-b1-leading-scalars.md). The claim that the top function's scalar A_a is nonzero is false. Given joins J1 to J3, at every large selected prime the two-tide row has a frequency-sigma-p part divisible by p. It has loss 1 and sits at difference 7 + lambda a > 6. So no A_a occurs up to order six. **The check on this row was cancelled. It is unverified.**

**Reduced.** [cancel-branch-next-order](r3-k5-tie-cancel-branch-next-order.md). In the cancel branch A_a, B_a and the order-six row cancel together. The task's order-six premise is refuted: the pole weight sum is 8A(n^2 - l^2) and the difference is 16 i A n l, which is 0 on Sigma. Two sorries.

**Checker gap.** [exact-finite-model-check](r3-k5-tie-exact-finite-model-check.md) was marked gap. "The halves add" holds only under the note 127 (1) weights, which were not re-derived. Row 1, row 2 and the radial part are never separated from first principles (they live only in model B, read from note 181). The G^p R^(-2p) prefactor is the author's addition.

**Closed?** No. The tie sign is conditional. One row is refuted and unverified. One is a checker gap. The repair of note 187 is not written.

## k6: Herman with corrected constants

| Leaf | Status | Check | Note |
|---|---|---|---|
| [k6-herman-constants-rewrite](r3-k6-herman-constants-rewrite.md) | reduced | none |  |
| [k6-herman-c4-estimates-explicit](r3-k6-herman-c4-estimates-explicit.md) | proved-conditional | sound-with-fixes |  |
| [k6-herman-qualitative-suffices](r3-k6-herman-qualitative-suffices.md) | proved-conditional | sound |  |
| [k6-herman-theorem-hypothesis-lambda-mu](r3-k6-herman-theorem-hypothesis-lambda-mu.md) | reduced | none |  |
| [k6-herman-conclusion-transport](r3-k6-herman-conclusion-transport.md) | reduced | none |  |
| [k6-herman-topology-sources](r3-k6-herman-topology-sources.md) | proved-conditional | sound-with-fixes |  |
| [k6-herman-d-uniformity](r3-k6-herman-d-uniformity.md) | reduced | none |  |
| [k6-herman-flux-zero-slice](r3-k6-herman-flux-zero-slice.md) | proved-conditional | sound-with-fixes |  |
| [k6-herman-intersection-property-on-band](r3-k6-herman-intersection-property-on-band.md) | proved-conditional | sound-with-fixes |  |
| [k6-herman-p-formulas-valid](r3-k6-herman-p-formulas-valid.md) | reduced | none |  |

**Found.**
- A qualitative threshold suffices: any theorem with threshold eps0 and bound K p gives p0 = min(1, eps0/K) ([qualitative-suffices](r3-k6-herman-qualitative-suffices.md)). The statement of Herman, Asterisque 103-104, ch. IV, Thm 5.4 was read from page images. Its proof was not read.
- Composition and inverse bounds in C^4 with explicit constants, by hand ([c4-estimates-explicit](r3-k6-herman-c4-estimates-explicit.md)).
- The eight topology statements of r2-g4 were checked against Hatcher, Milnor, Lee, Hirsch and Willard. One page number was wrong and is fixed ([topology-sources](r3-k6-herman-topology-sources.md)).
- The intersection property on the band holds under four conditions. Zero flux is the open fifth ([intersection-property-on-band](r3-k6-herman-intersection-property-on-band.md)). Flux zero holds for p <= p0(d), conditional ([flux-zero-slice](r3-k6-herman-flux-zero-slice.md)).

**Reduced, with corrections.**
- [theorem-hypothesis-lambda-mu](r3-k6-herman-theorem-hypothesis-lambda-mu.md). The task's premise is ill-posed. In ch. VII, lambda and mu are read off the solution graph, not given. mu = 0 follows from the intersection property. lambda = 1 holds at the invariant graph. At non-invariant points of K_x, lambda(psi_1) < 1 even when phi = 0. So remark 11.10.1 does not license formula (15) inside the Schauder map.
- [constants-rewrite](r3-k6-herman-constants-rewrite.md). The threshold 5.8/16 = 29/80 is exact arithmetic. **The priority between the pairs is reversed.** The pair (5.8, 0.081) uses formula (15), which needs lambda = 1. Use the pair (5, 0.154), threshold 5/16, with existence from formula (14). Then (15) applies a posteriori at the fixed point. Three sorries.
- [p-formulas-valid](r3-k6-herman-p-formulas-valid.md). The formulas match Herman VII 1 to 11.11 term by term. Five smaller statements replace sorry P. The strip condition is delta > 0.0089 gamma, not delta >= 0.123 Gamma. The sign of mu is flipped between statement and proof in 11.3. Uniqueness of (mu, psi) has no printed argument there.
- [d-uniformity](r3-k6-herman-d-uniformity.md). Herman's side adds no d. The window condition is nu = p^3 d^(3/2) <= m/16. Flux zero holds uniformly in d, with flux at most 4 pi p^2 d, which is below the quantum 2 pi s/p once 4 p^3 < s.
- [conclusion-transport](r3-k6-herman-conclusion-transport.md). Invariance of the graph follows from E1 and E2. Four sorries.

**Closed?** No. Herman's theorem is still a `sorry` in the programs, since its proof was not read. Five of ten leaves are reduced.

## k7: Clock lemma and inner floor

| Leaf | Status | Check | Note |
|---|---|---|---|
| [k7-clock-duhamel](r3-k7-clock-duhamel.md) | proved-conditional | sound |  |
| [k7-clock-integrated-twice](r3-k7-clock-integrated-twice.md) | proved-conditional | sound |  |
| [k7-clock-turn-integrals](r3-k7-clock-turn-integrals.md) | proved-conditional | sound |  |
| [k7-clock-regularised-ode](r3-k7-clock-regularised-ode.md) | proved-conditional | sound |  |
| [k7-clock-energy-drift](r3-k7-clock-energy-drift.md) | proved-conditional | sound-with-fixes |  |
| [k7-clock-continuation](r3-k7-clock-continuation.md) | reduced | none |  |
| [k7-clock-inner-floor-assembly](r3-k7-clock-inner-floor-assembly.md) | proved-conditional | sound |  |
| [k7-clock-eccentricity-window](r3-k7-clock-eccentricity-window.md) | proved-conditional | sound-with-fixes |  |
| [k7-clock-tide-field-bound](r3-k7-clock-tide-field-bound.md) | proved-conditional | sound-with-fixes |  |
| [k7-clock-apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md) | proved-conditional | sound-with-fixes |  |
| [k7-clock-anchor-hit-test](r3-k7-clock-anchor-hit-test.md) | reduced | none | Opus retry cancelled; Sonnet result |

**Found.** Nine leaves are checked sound or sound with fixes, conditional on small named steps.
- [duhamel](r3-k7-clock-duhamel.md) (one sorry: sine of a difference), [integrated-twice](r3-k7-clock-integrated-twice.md) (two sorries: Fubini and the kernel integral), [turn-integrals](r3-k7-clock-turn-integrals.md), [regularised-ode](r3-k7-clock-regularised-ode.md).
- [energy-drift](r3-k7-clock-energy-drift.md), [tide-field-bound](r3-k7-clock-tide-field-bound.md) (|T| <= 2 gamma r/D^3; J1 to J3 are hand joins), [eccentricity-window](r3-k7-clock-eccentricity-window.md) (the window clause cannot be dropped; two sorries).
- [inner-floor-assembly](r3-k7-clock-inner-floor-assembly.md). Sound. The program has no sorry, but its `given` hypotheses are the anchor hit test and the drift, which are not proved there.

**Refuted (conditionally).** [apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md). The hypotheses of h12 are consistent with an inner ellipse a = 1, e = 1/2 and the third body at R of order p^-2. So "e <= C p^2 at every time of a short safe prefix" is false for every C. Three named hand steps.

**Reduced.**
- [continuation](r3-k7-clock-continuation.md). True with T* > 2 pi strictly. The four leaves do not give it taken literally: four small calculus steps are in no leaf. 10 sorries.
- [anchor-hit-test](r3-k7-clock-anchor-hit-test.md). Three sorries. The unit conversion is checked (157 x 16 = 2512; C0 = 321536 gamma/c1^3; mutants are refused). **Opus retry cancelled; this is the Sonnet result.**

**Closed?** No, but this gap is the nearest. Open: three calculus identities, the continuation sorries, the anchor hit test, J1 to J3 of the tide bound.

## k8: Topology joins (Jordan and Schoenflies)

| Leaf | Status | Check | Note |
|---|---|---|---|
| [k8-topology-graph-separation](r3-k8-topology-graph-separation.md) | proved | sound |  |
| [k8-topology-local-barrier](r3-k8-topology-local-barrier.md) | proved-conditional | sound |  |
| [k8-topology-invariance-of-domain-and-bookkeeping](r3-k8-topology-invariance-of-domain-and-bookkeeping.md) | proved-conditional | sound |  |
| [k8-topology-essential-jordan-separates-cylinder](r3-k8-topology-essential-jordan-separates-cylinder.md) | proved-conditional | sound-with-fixes |  |
| [k8-topology-smooth-jordan-mod2](r3-k8-topology-smooth-jordan-mod2.md) | proved-conditional | sound |  |
| [k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md) | reduced | none |  |
| [k8-topology-two-curves-three-components](r3-k8-topology-two-curves-three-components.md) | proved-conditional | sound-with-fixes |  |
| [k8-topology-schoenflies-source-and-collar](r3-k8-topology-schoenflies-source-and-collar.md) | proved-conditional | sound-with-fixes |  |

**Found.**
- [graph-separation](r3-k8-topology-graph-separation.md) proves (a) to (d) by hand with no Jordan or Schoenflies. The program lists exactly four topology sorries, matching the four steps in the .md.
- [local-barrier](r3-k8-topology-local-barrier.md): the barrier holds from T3 and the edge circles.
- [essential-jordan-separates-cylinder](r3-k8-topology-essential-jordan-separates-cylinder.md): true with degree != 0. [smooth-jordan-mod2](r3-k8-topology-smooth-jordan-mod2.md): written in full for C-infinity curves. Sard and transversality (D1 to D5) are quoted, not read.
- [invariance-of-domain-and-bookkeeping](r3-k8-topology-invariance-of-domain-and-bookkeeping.md) and [two-curves-three-components](r3-k8-topology-two-curves-three-components.md).
- [schoenflies-source-and-collar](r3-k8-topology-schoenflies-source-and-collar.md). A readable source was found: Thomassen 1992, linked from Ranicki's Jordan page. Thm 2.12 (p. 122, Jordan) and Thm 3.1 (p. 123, Jordan-Schoenflies) were read as page images.

**Reduced.** [audit-global-extension](r3-k8-topology-audit-global-extension.md). Nothing on the path of H needs Jordan, Schoenflies, invariance of domain or a winding number about a point. Only graph separation (T1 to T3) and the IVT are left. The lift f = id + b with Lip b < 1 is a homeomorphism of the whole cylinder by Banach. So no band extension, no step bound S and no degree count are needed. Five sorries.

**Closed?** No by the strict rule (four sorries in graph-separation, five in the audit). But the gap has changed: the Jordan and Schoenflies facts are no longer on the path.

## k9: U_c and U_b

| Leaf | Status | Check | Note |
|---|---|---|---|
| [k9-uc-ub-lucas-drop-J3-proof](r3-k9-uc-ub-lucas-drop-J3-proof.md) | proved | sound |  |
| [k9-uc-ub-v4-outer-bracket-rule](r3-k9-uc-ub-v4-outer-bracket-rule.md) | proved-conditional | sound-with-fixes |  |
| [k9-uc-uc-near-exact-test-and-statement](r3-k9-uc-uc-near-exact-test-and-statement.md) | reduced | none |  |
| [k9-uc-ub-order-ten-pole-not-in-span](r3-k9-uc-ub-order-ten-pole-not-in-span.md) | reduced | none |  |
| [k9-uc-uc-escape-open-set-and-refutation](r3-k9-uc-uc-escape-open-set-and-refutation.md) | proved-conditional | sound-with-fixes |  |
| [k9-uc-ub-order-eight-nine-rows](r3-k9-uc-ub-order-eight-nine-rows.md) | refuted | gap |  |
| [k9-uc-ub-order-ten-row-J5](r3-k9-uc-ub-order-ten-row-J5.md) | reduced | none |  |
| [k9-uc-uc-fall-tracks-kepler](r3-k9-uc-uc-fall-tracks-kepler.md) | proved-conditional | sound-with-fixes |  |
| [k9-uc-uc-kick-formula-and-sign](r3-k9-uc-uc-kick-formula-and-sign.md) | reduced | none |  |
| [k9-uc-uc-p0-threshold-computation](r3-k9-uc-uc-p0-threshold-computation.md) | reduced | none | Opus retry cancelled; Sonnet result |

**Found.**
- [ub-lucas-drop-J3-proof](r3-k9-uc-ub-lucas-drop-J3-proof.md): proved for every odd prime p. The sign is always +1, and P_l = P_{p-1-l} mod p for all 0 <= l <= p-1.
- [ub-v4-outer-bracket-rule](r3-k9-uc-ub-v4-outer-bracket-rule.md): V4 proved with no sorry (`--sorries` on its file lists nothing). Conditional on reading note 129's series and budget.
- [uc-fall-tracks-kepler](r3-k9-uc-uc-fall-tracks-kepler.md): a corrected version holds for P >= P0 = 3 x 10^4 (crude constants) and S >= P^3.
- [uc-escape-open-set-and-refutation](r3-k9-uc-uc-escape-open-set-and-refutation.md): given the quantitative kick lemma H (not shown), the claim "under NOHIT, R <= S^c for all later times on U_c-mid" is false.

**Refuted, and a checker gap.** [ub-order-eight-nine-rows](r3-k9-uc-ub-order-eight-nine-rows.md). Order eight is clean: setting every unknown to zero satisfies it, so it gives no contradiction. Order nine: the second p-adic digit holds a term with a log branch at the zeros of G, which are disjoint from the zeros of F because AD + JC = -nl/2. The refutation rests on hand joins: K4 item 3 (only an outline), a sorry on the meromorphy of arc variations, and K5 (second-digit unknowns are finite and independent of j; note 129 says this only for the first digit). The checker marked it gap.

**Reduced.**
- [uc-near-exact-test-and-statement](r3-k9-uc-uc-near-exact-test-and-statement.md). A rational horizon N0. N0 > 2 t1 is proved. Five sorries.
- [uc-kick-formula-and-sign](r3-k9-uc-uc-kick-formula-and-sign.md). First-order kick derived: delta(B) = -(1/rho) A_1 sin(l0 + 2 varpi), m = 3/4, c = n/(3 sqrt K). Not proved: the remainder (Rem) in section 6. The o(1) needs P >= P1 large, and P0 < P < P1 is uncovered.
- [uc-p0-threshold-computation](r3-k9-uc-uc-p0-threshold-computation.md). **No certified P0.** The numbers are float DOP853 runs, so they are evidence only. Prograde P0 is about 11.9 at S = 200 and rises slowly (a limit near 12.4 to 12.8 looks plausible); retrograde is at most 5. The earlier guess 7 < P0 < 9 is too low. **Opus retry cancelled; this is the Sonnet result.**
- [ub-order-ten-pole-not-in-span](r3-k9-uc-ub-order-ten-pole-not-in-span.md). The R^-9 pole of F10 on U_b is nonzero, with coefficient -105 N1 n^4.
- [ub-order-ten-row-J5](r3-k9-uc-ub-order-ten-row-J5.md). The order-ten row is derived from note 129's Neumann series. Four sorries.

**Closed?** No. U_b at order ten is reduced. U_c has no certified P0 and no proved kick remainder.

## Every refutation

1. [k1 outer-relative-chart](r3-k1-data-outer-relative-chart.md). The relative outer chart claim is false (counterexamples A, B, C). Checked, upheld.
2. [k5 a-a-b1-leading-scalars](r3-k5-tie-a-a-b1-leading-scalars.md). No A_a scalar exists. **Unverified, check cancelled.**
3. [k9 ub-order-eight-nine-rows](r3-k9-uc-ub-order-eight-nine-rows.md). Conditional refutation. Checker: gap.

Claims shown false inside other leaves (the leaf status is not "refuted"):
- k7 [apoapsis-counterexample](r3-k7-clock-apoapsis-counterexample.md): "e <= C p^2 at every time" (h12).
- k9 [uc-escape-open-set-and-refutation](r3-k9-uc-uc-escape-open-set-and-refutation.md): "R <= S^c under NOHIT on U_c-mid", given H.
- k4 [section-shift](r3-k4-cnew-section-shift.md): item (b) for the physical C_old.
- k5 [cancel-branch-next-order](r3-k5-tie-cancel-branch-next-order.md): the order-six premise.
- k2 [obstruction-d-below-exp-threshold](r3-k2-graph-obstruction-d-below-exp-threshold.md): the relative hypothesis below d = exp(-a/p^3).
- Ill-posed as worded: k2 decision lemma, k6 lambda-mu premise, k6 pair priority, k4 h4-pullback test, k3 C8 prefactor, k7 continuation as literally stated.

## Every checker gap

| Leaf | Why |
|---|---|
| [k1 d-free-induction-constants](r3-k1-data-d-free-induction-constants.md) | 3 named sorries carry the relative tube, flow and D1 to D4. |
| [k3 shift-order-p4](r3-k3-twist-shift-order-p4.md) | Sign conventions of U and e0^2. The algebra itself holds. |
| [k4 hamilton-rows](r3-k4-cnew-hamilton-rows.md) | ROW1 and ROW2 are typed in, not derived. N1 to N3 open. |
| [k5 exact-finite-model-check](r3-k5-tie-exact-finite-model-check.md) | Rows not separated from first principles. Note 127 weights not re-derived. |
| [k9 ub-order-eight-nine-rows](r3-k9-uc-ub-order-eight-nine-rows.md) | Refutation rests on hand joins K4, K5 and a sorry. |
| [k5 a-a-b1-leading-scalars](r3-k5-tie-a-a-b1-leading-scalars.md) | Not a gap but no check: cancelled. |

## What changed for round 1 and round 2 leaves

Round 2 leaves:
- `r2-g1-h21-data-exact-weights`: the relative tube (sigma = 1/24) now carries the constants. Its four hand steps are shown in k1 leaves, still conditional.
- `r2-g1-h21-induction-and-p-analyticity`: constants are d-free in relative form (conditional on D1 to D4). `delta = sigma/(6n)` stays.
- `r2-g2-normal-form-domain-contains-arc`: the outer relative chart as posed is refuted. The corrected tube is sigma of order d with a Lambda band. N0 holds only there.
- `r2-g2-corrected-interface-contract`: S4a is shown with beta0 = 9, beta1 = 0 on the induction leaf.
- `r2-g2-p0-ledger-h41-h43`: TWIST-ERR is settled by the chart split. Entries (i) and (ii-b) must be re-based on the centred chart. C0 needs 4 C_B p^4 <= d.
- `r2-g2-graph-transform-d-dependent-constants`: the exponent 32 is now 4. The condition B + J > 38 is gone. The relative hypothesis fails below d = exp(-a/p^3).
- `r2-g2-scaled-secular-d-powers`: N185-3 and N185-4 are shown on read inputs. The "p^2 d" reading is a partial one.
- `r2-g4-*` (Herman): constants pair priority reversed. Use (5, 0.154), threshold 5/16, then (15) a posteriori. The strip condition and the sign of mu are corrected. Topology sources checked.
- `r2-g5-label-covariance`: its sorry is still open (hamilton-rows is a checker gap). Rows 3 and 4 are covariant on J1.
- `r2-g6a-*`: the clock lemma is cut into small named calculus steps, not closed. The inner floor is assembled on `given` hypotheses.
- `r2-g6b-*` and note 187: U_b is outside note 187's hypotheses. The tie sign is conditional. The A_a scalar claim is refuted (unverified).
- `r2-g6c-h63` and `h64`: I2 is settled (chart split). `h64` S4 still needs the d-uniform graph.
- `r2-g3-*` (cylinder): the shear chart is proved (no sorry). The topology audit removes the need for Jordan and Schoenflies on the path of H.

Round 1 leaves:
- `h12`: the claim "e <= C p^2 at every time of a short safe prefix" is false (apoapsis counterexample). The eccentricity bound holds only with the window clause.
- `h331`, `h332`, `h64` S3: already hold for C_new (class A).
- `h41-chart-and-return` (B): the twist row has the chart split. (D) stays `C_N(d) p^N`.
- `h44`: the pullback test d >= K'' p^4 is wrong. Use route B.
- `h21-equivariant-normal-form`: unchanged beyond round 2.

## Final verdict on the two hard-core items

### Item 1. H21 bounds uniform as the band shrinks, including the twist error

**Not closed.** What round 3 settled:
- The twist error (I2) is one fact, not a dispute: O(p^4) in the centred chart, O(p^4/d) in t_B, which covers only d >= C0 p^4. This rests on four read sorries from note 185.
- The d-free constants of the induction are shown to be d-free, given D1 to D4.
- The shear chart and the Faa di Bruno exponent are proved.

What blocks it:
- D1 to D4 and N0 in relative form are not shown. The outer relative chart as posed is refuted. The corrected tube has width of order d.
- The checker marked the d-free induction constants a gap (3 sorries).
- The exponentially small drift (E1 to E3) is reduced. Below d = exp(-a/p^3) the graph transform does not apply.
- The centred return time (C8) and the frame term are reduced.
- The ledger is not yet re-based on the centred chart.

**Single best next step.** Prove D1 to D4 for the corrected outer chart: state them on the tube of [outer-relative-chart](r3-k1-data-outer-relative-chart.md) section 4 (sigma' <= sigma_I, forward direction sigma <= sigma_F d, Lambda in [Lambda_-, Lambda_+], d <= d0 with 16 d0 Lambda_+^2 <= rho k0^2/2), with all constants collected. Then rerun [d-free-induction-constants](r3-k1-data-d-free-induction-constants.md) on that tube until its three sorries (relative Cauchy on nested saturated tubes, flow and Taylor, D1 to D4) are discharged and the checker accepts it. Unlocking this unlocks S4a, E1 to E3 (k2) and the C^8 constants of the centred chart (k3).

### Item 2. The invariant circle, Herman's theorem and the cylinder barrier

**Not closed.** What round 3 settled:
- The cylinder barrier no longer needs Jordan or Schoenflies. Graph separation (T1 to T3) and the IVT suffice, and the lift f = id + b is a homeomorphism of the cylinder by Banach. Local barrier is sound. Sources for the textbook facts were read.
- Herman's constants are pinned: use the pair (5, 0.154) with threshold 5/16, existence by formula (14), and (15) a posteriori. The formulas match Herman term by term. Herman adds no d, with window nu = p^3 d^(3/2) <= m/16.
- Flux zero holds uniformly in d (flux at most 4 pi p^2 d).

What blocks it:
- Herman's theorem is still a `sorry`. Its proof was not read, only its statement from page images.
- The lambda = 1 step inside the Schauder map is not licensed. It is recovered only a posteriori. It is three sorries in constants-rewrite and five in p-formulas-valid.
- The conclusion transport (E1, E2) has four sorries.
- Hypothesis (ii), zero flux, is conditional. The intersection property rests on it.
- Graph separation carries four topology sorries.

**Single best next step.** Discharge the a posteriori step in [constants-rewrite](r3-k6-herman-constants-rewrite.md): show that the Schauder fixed point built with formula (14) at the pair (5, 0.154) has mu = 0 (intersection property, [intersection-property-on-band](r3-k6-herman-intersection-property-on-band.md) with flux zero from [flux-zero-slice](r3-k6-herman-flux-zero-slice.md)) and lambda = 1 (V 6.6 at the invariant graph). Then apply the 10.6 bound with (15) to psi = Phi(psi), and check the strip condition delta > 0.0089 gamma. Its three sorries then reduce to the exact-arithmetic chain `herman_chain` of r2-g4. Do this before any further topology work.

## Ranked list for what is left in H

1. D1 to D4 and N0 on the corrected outer relative chart (item 1). Unlocks k1, k2, k3.
2. The a posteriori lambda = 1 step and zero flux for Herman (item 2).
3. E1 to E3, the exponentially small drift in the normal-form chart (k2).
4. Re-base the p0 ledger on the centred chart, and finish C8-centred return time (k3).
5. Derive rows 1 and 2 from the Hamiltonian in the C_new frame, and close N1 to N3 (k4).
6. Write the repair of note 187 and verify the cancelled check on A_a (k5).
7. The calculus sorries of the clock lemma, continuation, and the anchor hit test (k7).
8. The kick remainder and a certified P0 for U_c; the second-digit joins K4 and K5 for U_b (k9).
9. The four topology sorries of graph separation (k8).

## Unread sources

Not read, and nothing rests on them without a named join: Arnold-Kozlov-Neishtadt, Neishtadt, Sanders-Verhulst-Murdock, Hirsch-Pugh-Shub, Fenichel, the proof of Herman's theorem (statement only, from page images), the textbook proofs behind D1 to D5 of the smooth Jordan leaf, note 52 in k2, notes 41, 87, 101, 105, 122, 124, 127, 128 (as listed in round 2; not rechecked here). Read in round 3: Hatcher, Milnor, Lee, Hirsch, Willard (checked), Thomassen 1992 pp. 122 to 123, Herman VII 1 to 11.11 (numdam scan), notes 95, 183, 185 (parts), note 129 (parts).

## Files edited

Only this file was written by this synthesis. The leaves were written and edited by their authors and checkers as reported above.
