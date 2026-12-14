# m1-extract-h8-scalar-action-package: mechanical micro-ledger for child H8 under parent H-I-close-to-one

**Scope.** Child **H8-scalar-action-package** of the parent **H-I-close-to-one** (H cluster). The
child is carried by [`h8-i-close-to-one-normal-form.md`](h8-i-close-to-one-normal-form.md) and its
program [`h8-i-close-to-one-normal-form.chem.py`](h8-i-close-to-one-normal-form.chem.py). This is a
read-only ledger, not a proof. It writes no chemlean program, edits no existing file, and closes no
node. H8 stays **sound-with-fixes, `strict_closed = false`**. Nothing here declares a strict closure.

**Sources, and read status.**

- Read in full: `h8-i-close-to-one-normal-form.md` and
  `h8-i-close-to-one-normal-form.chem.py`.
- Read as the directly linked dependency ledger needed for the blockers: the statement and sections
  B to F of [`h7-shared-1-h-i-close-to-one-a1.md`](h7-shared-1-h-i-close-to-one-a1.md), the attempt
  H8 repairs, and the statement and residual section of
  [`h7-shared-1-h-i-close-to-one.md`](h7-shared-1-h-i-close-to-one.md).
- Notes 95, 183 and 185 reach this ledger only through text quoted in those files. No paper was
  read. Nothing rests on an unread source, because every source statement enters only as a dropped
  antecedent (D01 to D03).
- The sibling ledger [`m1-extract-h8-vector-tide.md`](m1-extract-h8-vector-tide.md) was read to keep
  the two synthetic children's boundaries consistent. It treats the vector derivation as dropped
  and the scalar consequences as eligible; this file does the same for the scalar action package.
- Chemlean constructs named below (`show`, `given`, `exact`, symbolic `max`) are the ones the h8
  and h9 candidate programs already use; no new rule of proof is proposed.

**Method.** Every eligible row is one self-contained elementary implication, with exact
hypotheses, one exact conclusion, and one proof step: finite polynomial/rational algebra, an order
comparison, a substitution, or a quotient identity. A scalar or geometric hypothesis is admitted
only as the exact antecedent of the implication. No desired conclusion is hidden as a hypothesis. No
step assumes A06, A15, wave-integral composition, a cited source, an unproved read-only join,
external analysis, or numerical evidence.

**Legend.** CHECKED = the h8 program proves the row in this exact form under the named theorem.
CHECKABLE = the row is not a separate theorem there but follows by the named construct from the
stated antecedents (the h9 candidate program checks the generic scalar form). DROPPED = ineligible
for a reason in section 3.

## 0. The exact remaining claim

Fix `alpha, beta, lambda, rho > 0` with `alpha + beta = 1`, and constants `eta > 0`,
`0 < b0_p <= b1_p`, `c_p, rmax_p > 0`, `0 < b0_n <= b1_n`, `c_n, rmax_n > 0`, `dM, cn >= 0`, all
independent of `p` and of the band width `d`. Put

    Lambda_p = 18 alpha beta lambda rmax_p / c_p^2,
    Lambda_n = 18 alpha beta lambda rmax_n / c_n^2,
    K_phys   = eta + rho b1_p + Lambda_p,
    K_nf     = eta + rho b1_n + Lambda_n + dM + cn,
    p_scalar(K) = 1/(1 + 80 K),
    p_geom_p = sqrt(c_p/(2 rmax_p)),   p_geom_n = sqrt(c_n/(2 rmax_n)),
    p_phys = min(p_scalar(K_phys), p_geom_p),   p_nf = min(p_scalar(K_nf), p_geom_n),
    p_inf = p_scalar(eta),   p0 = min(p_phys, p_nf, p_inf).

The remaining claim is **SJ7 with both forms preserved** (h8 section 6), on three separate
packages, with no estimate transferred between routes:

1. **Physical action.** For `0 < p <= p_phys`, `|1/(2 I_phys^2) - 1/2| <= K_phys p^2` and
   `|I_phys - 1| <= 4 K_phys p^2`, `|I_phys - 1| <= 1/20`.
2. **Changed action.** For `0 < p <= p_nf`, `|1/(2 I^2) - 1/2| <= K_nf p^2` and
   `|I - 1| <= 4 K_nf p^2`, `|I - 1| <= 1/20`.
3. **Action at infinity.** For `0 < p <= p_inf`, `|1/(2 I_inf^2) - 1/2| <= eta p^2` and
   `|I_inf - 1| <= 4 eta p^2`, `|I_inf - 1| <= 1/20`.
4. **Same threshold.** For `0 < p <= p0` all of 1 to 3 hold simultaneously.
5. **Free of the band width.** Constants and thresholds depend only on masses and fixed constants,
   never on `d`; no hypothesis or conclusion links `p` to `d`.

The source identities, the vector tide derivation, the mean contraction, the quantitative consumer
estimate `(E)`, and the consumer composition are not part of the eligible ledger (section 3). The
prose chain that assembles the rows into statements 1 to 3 is a sequence of substitutions, not a
single elementary step; it is described in section 4 and not extracted.

## 1. Case coverage of the child's claim

Every case is assigned eligible rows or entered in section 3. No case is omitted.

| case | exact case | disposition |
| --- | --- | --- |
| C01 | Physical energy identity rearranges to its reciprocal form | H8S-01 |
| C02 | Normal-form energy identity rearranges to its reciprocal form | H8S-02 |
| C03 | Infinity definition rearranges to its reciprocal form | H8S-03 |
| C04 | Geometry `r <= R/2`, physical route | H8S-04, H8S-05 |
| C05 | Geometry `r <= R/2`, normal-form route | H8S-04, H8S-06 |
| C06 | Physical inverse-distance difference is small | H8S-07 |
| C07 | Normal-form inverse-distance difference is small | H8S-08 |
| C08 | Physical radial, power, cancellation, tide size | H8S-09 to H8S-13 |
| C09 | Normal-form radial, power, cancellation, pointwise tide size | H8S-14 to H8S-17 |
| C10 | Normal-form remainders are `O(p^2)` | H8S-18, H8S-19 |
| C11 | Physical reciprocal size at most `K_phys p^2` | H8S-20 |
| C12 | Changed reciprocal size at most `K_nf p^2` | H8S-21 |
| C13 | Scalar threshold positive, at most one, key product below one | H8S-22, H8S-23, H8S-24 |
| C14 | Threshold gives `K p^2 <= 1/80` and `p <= 1` | H8S-25, H8S-26 |
| C15 | Reciprocal error `<= 1/80` gives `|y-1| <= 1/20` | H8S-27 |
| C16 | Reciprocal error `<= 1/4` gives `|y-1| <= 4 eps` | H8S-28 |
| C17 | Infinity action gets both bounds | H8S-29, H8S-30 |
| C18 | Minimum threshold gives all three routes at once | H8S-31 to H8S-35 |
| C19 | Band-width independence of constants and thresholds | dropped (D09) |
| C20 | Consumer `1/20`/`O(p^2)` supply, `E-identity`, `J-far`, `J-traverse`, `J-conj` | dropped (D07, D08) |
| C21 | Uniformity of the normal-form geometry over the inner-longitude fibre | dropped (D05) |
| C22 | Vector tide derivation from norms and Cauchy | dropped (D04) |
| C23 | Both source identities and the `I_inf` definition | dropped (D01, D02, D03) |
| C24 | Prose package composition of the rows | dropped (D11) |

## 2. Eligible obligations

**H8S-01. Exact physical reciprocal rearrangement.**
*Hypotheses:* `I_p > 0`, `-1/(2 I_p^2) + rho B_p - Psi_p = E`.
*Conclusion:* `1/(2 I_p^2) - 1/2 = -(E + 1/2) + rho B_p - Psi_p`.
*Step:* move `rho B_p - Psi_p` across the given and negate both sides; field rearrangement.
*Route:* CHECKED, `the_physical_reciprocal_rearrangement`.

**H8S-02. Exact normal-form reciprocal rearrangement.**
*Hypotheses:* `I > 0`, `p > 0`,
`-1/(2 I^2) + rho B_n - Pn + p^12 D + R_nf = E`.
*Conclusion:* `1/(2 I^2) - 1/2 = -(E + 1/2) + rho B_n - Pn + p^12 D + R_nf`.
*Step:* the same rearrangement, carrying `Pn`, `D` and `R_nf` across unchanged.
*Route:* CHECKED, `the_normal_form_reciprocal_rearrangement`.

**H8S-03. Exact infinity reciprocal rearrangement.**
*Hypotheses:* `I_inf > 0`, `-1/(2 I_inf^2) = E`.
*Conclusion:* `1/(2 I_inf^2) - 1/2 = -(E + 1/2)`.
*Step:* substitute `-1/(2 I_inf^2) = E` and move `-1/2` across.
*Route:* CHECKED, `the_infinity_reciprocal_rearrangement`.

**H8S-04. Positive geometry threshold in squared form.**
*Hypotheses:* `p > 0`, `c > 0`, `rmax > 0`, `p_geom = sqrt(c/(2 rmax))`, `p <= p_geom`.
*Conclusion:* `p^2 <= c/(2 rmax)`.
*Step:* squaring is monotone on positives; `p_geom^2 = c/(2 rmax) > 0`, so `p^2 <= p_geom^2`.
*Route:* CHECKABLE (`show`, substitution and order). Instantiated at `p_geom_p` and `p_geom_n`.

**H8S-05. Physical geometry derives `r_p <= R_p/2`.**
*Hypotheses:* `r_p >= 0`, `R_p > 0`, `p > 0`, `c_p > 0`, `rmax_p > 0`, `r_p <= rmax_p`,
`R_p p^2 >= c_p`, `p^2 <= c_p/(2 rmax_p)`.
*Conclusion:* `r_p <= R_p/2`.
*Step:* `r_p/R_p <= r_p p^2/c_p <= rmax_p p^2/c_p <= 1/2`, then multiply by `R_p > 0`.
*Route:* CHECKED, `the_physical_geometric_threshold_derives_the_tide_geometry`.

**H8S-06. Normal-form geometry derives `r_n <= R_n/2`.**
*Hypotheses:* `r_n >= 0`, `R_n > 0`, `p > 0`, `c_n > 0`, `rmax_n > 0`, `r_n <= rmax_n`,
`R_n p^2 >= c_n`, `p^2 <= c_n/(2 rmax_n)`.
*Conclusion:* `r_n <= R_n/2`.
*Step:* the same chain with subscript `n`; no physical value is used.
*Route:* CHECKED, `the_normal_form_geometric_threshold_derives_the_tide_geometry`.

**H8S-07. Physical inverse-distance difference is small.**
*Hypotheses:* `A_p > 0`, `R_p > 0`, `r_p >= 0`, `beta > 0`, `A_p >= R_p/2`,
`(4 beta + beta^2) r_p >= R_p - A_p`, `(4 beta + beta^2) r_p >= A_p - R_p`.
*Conclusion:* `|1/A_p - 1/R_p| <= (8 beta + 2 beta^2) r_p / R_p^2`.
*Step:* `1/A_p - 1/R_p = (R_p - A_p)/(A_p R_p)`; use `A_p R_p >= R_p^2/2` and
`|R_p - A_p| <= (4 beta + beta^2) r_p`, then double `(4 beta + beta^2)`.
*Route:* CHECKED, `the_physical_inverse_distance_difference_is_small`.

**H8S-08. Normal-form inverse-distance difference is small.**
*Hypotheses:* `A_n > 0`, `R_n > 0`, `r_n >= 0`, `beta > 0`, `A_n >= R_n/2`,
`(4 beta + beta^2) r_n >= R_n - A_n`, `(4 beta + beta^2) r_n >= A_n - R_n`.
*Conclusion:* `|1/A_n - 1/R_n| <= (8 beta + 2 beta^2) r_n / R_n^2`.
*Step:* the same quotient bound with subscript `n`.
*Route:* CHECKED, `the_normal_form_inverse_distance_difference_is_small`.

**H8S-09. Physical radial scaling of the tide.**
*Hypotheses:* `r_p >= 0`, `r_p <= rmax_p`, `R_p > 0`, `p > 0`, `c_p > 0`, `R_p p^2 >= c_p`.
*Conclusion:* `r_p/R_p^2 <= rmax_p p^4/c_p^2`.
*Step:* `R_p p^2 >= c_p` gives `1/R_p^2 <= p^4/c_p^2`; multiply by `r_p <= rmax_p`.
*Route:* CHECKED, `the_physical_tide_is_at_most_Lambda_p_squared` (radial).

**H8S-10. Power reduction for either route.**
*Hypotheses:* `Lambda >= 0`, `0 < p <= 1`.
*Conclusion:* `Lambda p^4 <= Lambda p^2`.
*Step:* `p^4 <= p^2` since `0 < p <= 1`; multiply by `Lambda >= 0`.
*Route:* CHECKED, both tide theorems (power). The constant is `Lambda_p` or `Lambda_n`.

**H8S-11. Physical weighted cancellation.**
*Hypotheses:* `alpha > 0`, `beta > 0`, `alpha + beta = 1`, `r_p >= 0`, `R_p > 0`,
`|dA_p| <= (8 beta + 2 beta^2) r_p/R_p^2`,
`|dB_p| <= (8 alpha + 2 alpha^2) r_p/R_p^2`.
*Conclusion:* `|alpha dA_p + beta dB_p| <= 18 alpha beta r_p/R_p^2`.
*Step:* `alpha(8b+2b^2) + beta(8a+2a^2) = 16ab + 2ab(a+b) = 18ab`; triangle inequality.
*Route:* CHECKED, `the_physical_tide_is_at_most_Lambda_p_squared` (combo).

**H8S-12. Physical substitution into `Lambda_p`.**
*Hypotheses:* `alpha, beta, lambda > 0`, `alpha + beta = 1`,
`Lambda_p = 18 alpha beta lambda rmax_p/c_p^2`, `r_p/R_p^2 <= rmax_p p^4/c_p^2`, `0 < p <= 1`.
*Conclusion:* `18 alpha beta lambda r_p/R_p^2 <= Lambda_p p^2`.
*Step:* substitute to obtain `18 alpha beta lambda r_p/R_p^2 <= Lambda_p p^4`, then `<= Lambda_p p^2`.
*Route:* CHECKED, the same theorem (step).

**H8S-13. Physical tide size.**
*Hypotheses:* `Psi_p = lambda (alpha dA_p + beta dB_p)`, `lambda > 0`,
`|alpha dA_p + beta dB_p| <= 18 alpha beta r_p/R_p^2`,
`18 alpha beta lambda r_p/R_p^2 <= Lambda_p p^2`.
*Conclusion:* `|Psi_p| <= Lambda_p p^2`.
*Step:* `|Psi_p| = lambda |alpha dA_p + beta dB_p| <= 18ab lambda r_p/R_p^2 <= Lambda_p p^2`.
*Route:* CHECKED, the same theorem (upper and lower).

**H8S-14. Normal-form radial scaling of the tide.**
*Hypotheses:* `r_n >= 0`, `r_n <= rmax_n`, `R_n > 0`, `p > 0`, `c_n > 0`, `R_n p^2 >= c_n`.
*Conclusion:* `r_n/R_n^2 <= rmax_n p^4/c_n^2`.
*Step:* `1/R_n^2 <= p^4/c_n^2`; multiply by `r_n <= rmax_n`.
*Route:* CHECKED, `the_normal_form_tide_is_at_most_Lambda_n_p_squared` (radial).

**H8S-15. Normal-form weighted cancellation.**
*Hypotheses:* `alpha > 0`, `beta > 0`, `alpha + beta = 1`, `r_n >= 0`, `R_n > 0`,
`|dA_n| <= (8 beta + 2 beta^2) r_n/R_n^2`,
`|dB_n| <= (8 alpha + 2 alpha^2) r_n/R_n^2`.
*Conclusion:* `|alpha dA_n + beta dB_n| <= 18 alpha beta r_n/R_n^2`.
*Step:* the same coefficient identity and triangle inequality with subscript `n`.
*Route:* CHECKED, the same theorem (combo).

**H8S-16. Normal-form substitution into `Lambda_n`.**
*Hypotheses:* `alpha, beta, lambda > 0`, `alpha + beta = 1`,
`Lambda_n = 18 alpha beta lambda rmax_n/c_n^2`, `r_n/R_n^2 <= rmax_n p^4/c_n^2`, `0 < p <= 1`.
*Conclusion:* `18 alpha beta lambda r_n/R_n^2 <= Lambda_n p^2`.
*Step:* substitute to get `<= Lambda_n p^4 <= Lambda_n p^2`.
*Route:* CHECKED, the same theorem (step).

**H8S-17. Normal-form pointwise tide size.**
*Hypotheses:* `Psi_n = lambda (alpha dA_n + beta dB_n)`, `lambda > 0`,
`|alpha dA_n + beta dB_n| <= 18 alpha beta r_n/R_n^2`,
`18 alpha beta lambda r_n/R_n^2 <= Lambda_n p^2`.
*Conclusion:* `|Psi_n| <= Lambda_n p^2`.
*Step:* `|Psi_n| = lambda |alpha dA_n + beta dB_n| <= 18ab lambda r_n/R_n^2 <= Lambda_n p^2`.
*Route:* CHECKED, `the_normal_form_tide_is_at_most_Lambda_n_p_squared`.
*Note:* pointwise only. The inner-longitude mean is dropped (D05).

**H8S-18. The `p^12 D` remainder is `O(p^2)`.**
*Hypotheses:* `p > 0`, `p <= 1`, `dM >= 0`, `|D| <= dM`.
*Conclusion:* `|p^12 D| <= dM p^2`.
*Step:* `|p^12 D| = p^12 |D| <= dM p^12`, and `p^12 <= p^2` with `dM >= 0`.
*Route:* CHECKED, `the_normal_form_remainders_are_at_most_p_squared` (d_up, d_lo).

**H8S-19. The `R_nf` remainder is `O(p^2)`.**
*Hypotheses:* `p > 0`, `p <= 1`, `cn >= 0`, `|R_nf| <= cn p^4`.
*Conclusion:* `|R_nf| <= cn p^2`.
*Step:* `|R_nf| <= cn p^4 <= cn p^2` with `cn >= 0`.
*Route:* CHECKED, the same theorem (r_up, r_lo).

**H8S-20. Physical reciprocal size.**
*Hypotheses:* `I_p > 0`, `p > 0`, `rho > 0`, `eta >= 0`, `b1_p >= 0`, `Lambda_p >= 0`,
`K_phys = eta + rho b1_p + Lambda_p`, `1/(2 I_p^2) - 1/2 = -(E + 1/2) + rho B_p - Psi_p`,
`|E + 1/2| <= eta p^2`, `|rho B_p| <= rho b1_p p^2`, `|Psi_p| <= Lambda_p p^2`.
*Conclusion:* `|1/(2 I_p^2) - 1/2| <= K_phys p^2`.
*Step:* triangle inequality on the three bounded terms of the rearranged identity; sum constants.
*Route:* CHECKED, `the_physical_reciprocal_bound`.

**H8S-21. Changed reciprocal size.**
*Hypotheses:* `I > 0`, `p > 0`, `rho > 0`, `eta >= 0`, `b1_n >= 0`, `Lambda_n >= 0`, `dM >= 0`,
`cn >= 0`, `K_nf = eta + rho b1_n + Lambda_n + dM + cn`,
`1/(2 I^2) - 1/2 = -(E + 1/2) + rho B_n - Pn + p^12 D + R_nf`, `|E + 1/2| <= eta p^2`,
`|rho B_n| <= rho b1_n p^2`, `|Pn| <= Lambda_n p^2`, `|p^12 D| <= dM p^2`, `|R_nf| <= cn p^2`.
*Conclusion:* `|1/(2 I^2) - 1/2| <= K_nf p^2`.
*Step:* triangle inequality on the five bounded terms; sum the five constants.
*Route:* CHECKED, `the_changed_reciprocal_bound`.

**H8S-22. The scalar threshold is positive.**
*Hypotheses:* `K >= 0`, `p_scalar = 1/(1 + 80 K)`.
*Conclusion:* `p_scalar > 0`.
*Step:* numerator `1 > 0`, denominator `1 + 80K >= 1 > 0`.
*Route:* CHECKED, `the_action_threshold_is_positive`.

**H8S-23. The scalar threshold is at most one.**
*Hypotheses:* `K >= 0`, `p_scalar = 1/(1 + 80 K)`.
*Conclusion:* `p_scalar <= 1`.
*Step:* `1 <= 1 + 80K`, so the positive reciprocal is at most one.
*Route:* CHECKED, `the_action_threshold_is_positive`.

**H8S-24. The scalar threshold key product.**
*Hypotheses:* `K >= 0`, `p_scalar = 1/(1 + 80 K)`.
*Conclusion:* `80 K p_scalar^2 <= 1`.
*Step:* equivalent to `80K <= (1+80K)^2`, i.e. `0 <= 1 + 80K + 6400K^2`, a polynomial order fact.
*Route:* CHECKED, `the_action_threshold_is_positive`.

**H8S-25. Threshold gives `K p^2 <= 1/80`.**
*Hypotheses:* `K >= 0`, `p > 0`, `p <= p_scalar`, `p_scalar = 1/(1 + 80 K)`.
*Conclusion:* `K p^2 <= 1/80`.
*Step:* `K p^2 <= K p_scalar^2 = (80 K p_scalar^2)/80 <= 1/80` by H8S-24.
*Route:* CHECKABLE (`show`, order and substitution).

**H8S-26. Threshold gives `p <= 1`.**
*Hypotheses:* `K >= 0`, `p > 0`, `p <= p_scalar`, `p_scalar = 1/(1 + 80 K)`.
*Conclusion:* `p <= 1`.
*Step:* chain `p <= p_scalar <= 1` by H8S-23.
*Route:* CHECKABLE (`show`, order).

**H8S-27. A reciprocal error at most `1/80` puts the action within `1/20`.**
*Hypotheses:* `y > 0`, `eps >= 0`, `eps <= 1/80`, `|1/(2 y^2) - 1/2| <= eps`.
*Conclusion:* `|y - 1| <= 1/20`.
*Step:* with `z = 1/y^2`, `|z - 1| <= 2eps`; `1 - 2eps >= 39/40`, so
`|y^2 - 1| = |z - 1|/z <= 2eps/(39/40) <= 1/39`; then `|y - 1| = |y^2 - 1|/(y+1) <= |y^2 - 1| < 1/20`.
*Route:* CHECKED, `the_action_is_within_one_twentieth`.

**H8S-28. A reciprocal error at most `1/4` gives the `O(p^2)` form.**
*Hypotheses:* `y > 0`, `eps >= 0`, `eps <= 1/4`, `|1/(2 y^2) - 1/2| <= eps`.
*Conclusion:* `|y - 1| <= 4 eps`.
*Step:* with `z = 1/y^2`, `1 - 2eps >= 1/2`, so `|y^2 - 1| <= 2eps/(1/2) = 4eps`, and
`|y - 1| <= |y^2 - 1| <= 4eps`.
*Route:* CHECKED, `the_action_is_one_plus_O_p_squared`.

**H8S-29. Infinity action within `1/20`.**
*Hypotheses:* `I_inf > 0`, `eta >= 0`, `p > 0`, `p <= p_scalar(eta)`,
`-1/(2 I_inf^2) = E`, `|E + 1/2| <= eta p^2`.
*Conclusion:* `|I_inf - 1| <= 1/20`.
*Step:* H8S-03 gives `|1/(2 I_inf^2) - 1/2| <= eta p^2`; H8S-25 gives `eta p^2 <= 1/80`; apply H8S-27 with `eps = eta p^2`.
*Route:* CHECKED, `the_infinity_action_has_both_bounds` (close).

**H8S-30. Infinity action in the `O(p^2)` form.**
*Hypotheses:* `I_inf > 0`, `eta >= 0`, `p > 0`, `p <= p_scalar(eta)`,
`-1/(2 I_inf^2) = E`, `|E + 1/2| <= eta p^2`.
*Conclusion:* `|I_inf - 1| <= 4 eta p^2`.
*Step:* H8S-25 gives `eta p^2 <= 1/80 <= 1/4`; apply H8S-28 with `eps = eta p^2`.
*Route:* CHECKED, `the_infinity_action_has_both_bounds` (asymptotic).

**H8S-31. `p <= p0` gives `p <= p_phys`.**
*Hypotheses:* `p > 0`, `p <= p0`, `p0 <= p_phys`.
*Conclusion:* `p <= p_phys`.
*Step:* order transitivity through the minimum.
*Route:* CHECKABLE (`show`, order).

**H8S-32. `p <= p0` gives `p <= p_nf`.**
*Hypotheses:* `p > 0`, `p <= p0`, `p0 <= p_nf`.
*Conclusion:* `p <= p_nf`.
*Step:* order transitivity through the minimum.
*Route:* CHECKABLE (`show`, order).

**H8S-33. `p <= p0` gives `p <= p_inf`.**
*Hypotheses:* `p > 0`, `p <= p0`, `p0 <= p_inf`.
*Conclusion:* `p <= p_inf`.
*Step:* order transitivity through the minimum.
*Route:* CHECKABLE (`show`, order).

**H8S-34. The common threshold is positive.**
*Hypotheses:* `K_phys, K_nf, eta >= 0`, `c_p, rmax_p, c_n, rmax_n > 0`,
`p_phys = min(p_scalar(K_phys), p_geom_p)`, `p_nf = min(p_scalar(K_nf), p_geom_n)`,
`p_inf = p_scalar(eta)`, `p0 = min(p_phys, p_nf, p_inf)`.
*Conclusion:* `p0 > 0`.
*Step:* each of `p_scalar(K_phys)`, `p_geom_p`, `p_scalar(K_nf)`, `p_geom_n`, `p_scalar(eta)` is
positive by H8S-22 and `c,rmax > 0`; a finite minimum of positives is positive.
*Route:* CHECKABLE (`show`, order). The symbolic-`max` case split is the one used in the h9
candidate program.

**H8S-35. The common threshold is at most one.**
*Hypotheses:* as in H8S-34, with `K_phys, K_nf, eta >= 0`.
*Conclusion:* `p0 <= 1`.
*Step:* `p_phys <= p_scalar(K_phys) <= 1`, `p_nf <= p_scalar(K_nf) <= 1`, `p_inf <= 1` by H8S-23;
the minimum is at most one.
*Route:* CHECKABLE (`show`, order).

## 3. Dropped pieces and why each is ineligible

**D01 — The physical energy identity (P-energy).** That
`E = -1/(2 I_phys^2) + rho B_p - Psi_p` with `rho B_p = rho(|V_p|^2/2 - K/R_p)` and `Psi_p` the
note 95 tide. Reason: cited mathematical source (note 95 section 1), read only through quoted text.
H8S-01 and H8S-20 take the displayed identities as exact antecedents; no program checks them.

**D02 — The normal-form energy identity (N-energy).** That
`E = -1/(2 I^2) + rho B_n - <Psi_n> + p^12 D + R_nf` with `|D| <= dM`, `|R_nf| <= cn p^4`, and that
this `I` is the note 183/185 changed action. Reason: cited mathematical source (note 183 (1), note
185 (1)) and a name identification of the changed action. Its averaging derivation (note 52) is not
re-proved in-tree. H8S-02, H8S-18, H8S-19 and H8S-21 take the displayed forms as antecedents; the
identity and the identification are not discharged.

**D03 — The definition `I_inf = (-2E)^(-1/2)`.** Reason: cited source (note 185 section 1). Only its
reciprocal consequence `-1/(2 I_inf^2) = E` is kept, as a hypothesis of H8S-03 and H8S-29/30.

**D04 — The vector tide derivation.** That `|Y.q| <= R r` (Cauchy), that
`R^2 - |Y+beta q|^2 = -2 beta (Y.q) - beta^2 r^2`, that both `|Y+beta q|` and `|Y-alpha q|` are at
least `R/2`, and the triangle bounds `|R - d_+| <= (4 beta + beta^2) r`,
`|R - d_-| <= (4 alpha + alpha^2) r`. Reason: unproved read-only vector/algebra joins; chemlean
checks only their scalar consequences. H8S-07 and H8S-08 take those difference bounds as exact
scalar hypotheses; the vector derivation is not extracted.

**D05 — Mean contraction and averaging-fibre uniformity.** That
`|<Psi_n>| <= sup |Psi_n|`, that the inner-longitude mean of the pointwise bound has the same bound,
and that the normal-form geometry holds uniformly over the averaging fibre. Reason: unproved
read-only join and external analysis. H8S-17 supplies only the pointwise `|Psi_n| <= Lambda_n p^2`;
the mean is not kept, so H8S-21's `|Pn| <= Lambda_n p^2` stays an explicit scalar antecedent.

**D06 — The geometric tide identification.** That the bracket
`alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R` equals `alpha dA + beta dB` with `dA = 1/A - 1/R`.
Reason: read-only definitional join over vector norms. H8S-11 to H8S-13 and H8S-15 to H8S-17 take
the scalar decomposition `Psi = lambda(alpha dA + beta dB)` as an exact antecedent.

**D07 — The quantitative consumer estimate (E).** That
`D(t) = -rho B_phys/p^2 + e`, `|e| <= A xi^3`, `A = C p^4`, `C` free of `d`. Reason: external
analysis (the coordinate-change and remainder assembly in the consumer's section 2) and a cited
source; h8 explicitly neither proves nor claims it. Not part of SJ7.

**D08 — The consumer composition.** That the changed `I` and `I_inf` here are the consumer's `I` and
`I_inf`, that the two `1/20` rows are exactly its factor-bound hypotheses, and the consumer's
`J-far`, `J-traverse`, `J-conj`. Reason: read-only name join and consumer-side obligations
(external). H8S-27 to H8S-30 stop at the `1/20` and `O(p^2)` forms.

**D09 — Band-width independence (SJ7 statement 5).** That the constants and thresholds do not
depend on the shrinking width `d`, and that no hypothesis links `p` to `d`. Reason: a structural
claim about the definitions, verified by inspection, not a finite implication with a proof step. No
row is extracted.

**D10 — A physical-to-normal-form size transfer.** Reason: no such transfer is made or valid; the
two routes are independent. Recorded so that no reader supplies a missing coordinate-change
estimate. Any step asserting one is an unproved read-only join and is ineligible.

**D11 — The prose package composition.** Instantiating the generic scalar and sum theorems with
`K_phys`, `K_nf`, `eta` and chaining H8S-20 + H8S-25 + H8S-26 + H8S-27 (and its siblings) into
statements 1 to 3 is a sequence of substitutions and modus ponens, not one elementary implication.
Reason: the chain is not a single proof step. Every link is an eligible row; the chaining is not
extracted and is not a strict-closure claim.

**D12 — Real square roots and threshold attainment.** That `sqrt(c/(2 rmax))` exists as a positive
real and that the minima are attained. Reason: external analysis (completeness of the reals). H8S-04
takes `p <= p_geom` with `p_geom^2 = c/(2 rmax)` as an exact antecedent, so the eligible rows use no
root construction.

**D13 — Sources not read and any paper.** Note 52 (averaging), note 183 section 2, note 185 sections
3 to 7, and every outside paper are not read here. Reason: a cited mathematical source is ineligible
in any case, and nothing may rest on an unread one.

**D14 — Numerical evidence.** No value of `alpha, beta, lambda, eta, b0, b1, c, rmax, dM, cn` is
computed, and no float run is offered. Reason: a float run is a guess, not a proof; it is
ineligible.

**D15 — A06, A15, wave-integral composition.** This child's sections contain none of these. Reason:
any decomposition step requiring the definite integral/FTC2 (`A06`), symbolic trigonometry (`A15`),
or a wave-integral composition is ineligible by the same rule, whether or not it appears here. The
list is empty for this child.

## 4. What this ledger does and does not do

- It gives 35 eligible elementary implications: 25 are CHECKED by the h8 program (H8S-01 to H8S-24,
  H8S-27 to H8S-30), and 10 are CHECKABLE by `show` and order (H8S-04, H8S-25, H8S-26, H8S-31 to
  H8S-35).
- It covers every case of the child's claim in section 1; the boundary cases are assigned to
  section 3.
- It does not prove the two source identities (D01, D02), does not perform the vector tide bounds
  (D04), does not contract the mean (D05), does not identify the consumer's objects or discharge
  `E-identity`, `J-far`, `J-traverse`, `J-conj` (D07, D08), and does not assert band-width
  independence as a finite step (D09).
- The assembly from an eligible reciprocal row, through H8S-25/H8S-26 and H8S-27/H8S-28, to the
  `1/20` and `O(p^2)` conclusions is left as chaining (D11); this ledger supplies the links, not a
  closure.
- It declares no strict closure. H8 stays **sound-with-fixes, `strict_closed = false`**, blocked by
  the unproved joins D01, D02, D04, D05 and the consumer obligations D07, D08.
