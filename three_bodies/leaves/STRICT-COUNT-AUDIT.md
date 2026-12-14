# Strict-count audit: hand proofs are reviewed, not strict

**Post-audit addition:** the standalone `a3-multiquad-scalar-package` later passed independent
chemlean-only review as one non-H micro-leaf. The current count is **468 = 220 H + 248 non-H**;
the current pre-K7 overall comparison is **463**. The 467-count audit below remains the record of
the five hand-proof reclassifications.

Date: 2026-12-14. This applies the monitoring session's chemlean-only rule: a strict leaf has its
whole stated implication checked by chemlean, no `sorry`, and no read-only join. Independent review
of a hand proof is valuable, but does not make that hand proof strict.

## Reclassified entries

| Leaf | What chemlean checks | Why it is not strict |
| --- | --- | --- |
| `h5-extended-cylinder-lipschitz` | No vector-calculus program | Smoothing, Banach inverse and quotient descent are a hand proof. |
| `h4-k3-twist-ext-poisson-weight-class` | Scalar coefficient/order parts | Analytic weight-class, flow, Cauchy and reciprocal arguments are by hand. |
| `h4-k5-tie-clock-t-even-intrinsic` | Scalar inputs and a finite bracket test | The parity and invariance proof is written in Markdown, not chemlean. |
| `h4-k8-topology-graph-separation-elementary` | Scalar order algebra | Continuity, connectedness and the homeomorphism are hand arguments. |
| `h6-shared-join-0-h-jacobi-canonical-two-form` | Determinant, mass and coefficient algebra | The exterior-form identity and Jacobi consequence are proved by hand. |

All five remain independently reviewed mathematical results. Their old `strict_closed=true` review
verdicts used the earlier, broader rule and are superseded for counting, not refuted mathematically.
Explicit antecedents such as (D1)/(G1) remain valid hypotheses; that was not the counting defect.

## Corrected arithmetic

- **439** mechanical registry obligations: 192 H and 247 non-H. Every row has a chemlean program,
  independent review, and fresh chemlean/`--sorries` checks.
- **22** retained older H leaves, after removing four hand proofs from the former 26.
- **1** chemlean-checked scalar action package.
- **5** chemlean-checked K7 leaves: I01a, I06a, I07a, I08a and I11a.

Total: **467 strict leaves / 0 tree nodes**, namely **220 H** and **247 non-H**.

The pre-K7 comparison totals are **215 H** and **462 overall**. The H5 Lipschitz proof is not in
either strict total. No canonical child or parent is promoted by this reclassification.
