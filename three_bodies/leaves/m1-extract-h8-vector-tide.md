# m1-extract-h8-vector-tide: mechanical micro-ledger for child H8 under parent H-I-close-to-one

**Scope.** Child **H8-vector-tide** of the parent **H-I-close-to-one** (H cluster). The
child is carried by [`h8-i-close-to-one-normal-form.md`](h8-i-close-to-one-normal-form.md)
and its program
[`h8-i-close-to-one-normal-form.chem.py`](h8-i-close-to-one-normal-form.chem.py). This
is a ledger, not a proof. It writes no chemlean program, edits no existing file, and
closes no node. H8 stays **sound-with-fixes, `strict_closed = false`**. Nothing here
declares a strict closure.

**Sources, and read status.**

- Read in full: `h8-i-close-to-one-normal-form.md` (279 lines) and
  `h8-i-close-to-one-normal-form.chem.py` (491 lines).
- Read as the directly linked dependency ledger needed for the blockers: the
  statement, sections B to F, and the consumer section of
  [`h7-shared-1-h-i-close-to-one-a1.md`](h7-shared-1-h-i-close-to-one-a1.md), which
  H8 repairs. No other leaf, note, or paper was read at first hand.
- The notes (95, 183, 185) reach this ledger only through the join text quoted in
  the two h8 files and in a1. No paper is imported. Nothing rests on a source that
  was not read here, because every source statement enters only as a dropped
  antecedent (section 3).
- The chemlean constructs named below (`show`, `given`, `exact`) are the ones
  already used in the h8 program; no new rule of proof is proposed.

**Method.** Every eligible row is one self-contained elementary implication. It has
exact hypotheses, one exact conclusion, and exactly one proof step, which is finite
polynomial/rational algebra, an order comparison, a substitution, or a
quotient/remainder identity. A scalar or geometric hypothesis is admitted only as the
exact antecedent of the implication. No desired conclusion is hidden as a hypothesis.
No step assumes `A06`, `A15`, wave-integral composition, a cited source, an unproved
read-only join, external analysis, or numerical evidence.

**Legend.** CHECKED = the h8 program already proves the row in this exact form under
the named theorem. CHECKABLE = the row is not a separate theorem there but follows by
the named current construct from the stated antecedents. DROPPED = the piece is
ineligible for one of the reasons in section 3.

## 0. The exact remaining claim

Units and definitions are those of a1/h8 section 2. Fix `alpha, beta, lambda, rho > 0`
with `alpha + beta = 1`, and constants `eta > 0`, `0 < b0_p <= b1_p`, `c_p, rmax_p > 0`,
`0 < b0_n <= b1_n`, `c_n, rmax_n > 0`, `dM, cn >= 0`, all independent of `p` and of the
band width `d`. Put

    Lambda_p = 18 alpha beta lambda rmax_p / c_p^2,
    Lambda_n = 18 alpha beta lambda rmax_n / c_n^2,
    K_phys   = eta + rho b1_p + Lambda_p,
    K_nf     = eta + rho b1_n + Lambda_n + dM + cn,
    p_scalar(K) = 1/(1 + 80 K),
    p_geom_p = sqrt(c_p/(2 rmax_p)),   p_geom_n = sqrt(c_n/(2 rmax_n)),
    p_phys = min(p_scalar(K_phys), p_geom_p),   p_nf = min(p_scalar(K_nf), p_geom_n),
    p_inf = p_scalar(eta),   p0 = min(p_phys, p_nf, p_inf).

The remaining claim is **SJ7 with both forms preserved** (h8 section 6), on the three
separate packages (P), (N), (I), with no estimate transferred between routes:

1. **Physical action.** For `0 < p <= p_phys`, `|1/(2 I_phys^2) - 1/2| <= K_phys p^2`
   and `|I_phys - 1| <= 4 K_phys p^2`, `|I_phys - 1| <= 1/20`.
2. **Changed action.** For `0 < p <= p_nf`, `|1/(2 I^2) - 1/2| <= K_nf p^2` and
   `|I - 1| <= 4 K_nf p^2`, `|I - 1| <= 1/20`.
3. **Action at infinity.** For `0 < p <= p_inf`, `|1/(2 I_inf^2) - 1/2| <= eta p^2` and
   `|I_inf - 1| <= 4 eta p^2`, `|I_inf - 1| <= 1/20`.
4. **Same threshold.** For `0 < p <= p0` all of 1 to 3 hold simultaneously.
5. **Free of the band width.** The constants and thresholds depend only on the masses
   and the fixed constants, never on `d`; no hypothesis or conclusion links `p` to `d`.

The vector tide steps, the mean contraction, both source identities, the quantitative
consumer estimate `(E)`, and the consumer composition are not part of the eligible
ledger (section 3). The prose chain that assembles the atomic rows into statements 1
to 3 is a sequence of substitutions, not a single elementary step; it is described in
section 4 and not extracted.

## 1. Case coverage of the child's claim

Every case is assigned eligible rows or entered in section 3. No case is omitted.

| case | exact case | disposition |
| --- | --- | --- |
| C01 | Physical energy identity rearranges to its reciprocal form | E01 |
| C02 | Normal-form energy identity rearranges to its reciprocal form | E02 |
| C03 | Infinity definition rearranges to its reciprocal form | E03 |
| C04 | Geometry `r <= R/2` on the physical route | E04 |
| C05 | Geometry `r <= R/2` on the normal-form route | E05 |
| C06 | Physical inverse-distance difference is small | E06 |
| C07 | Normal-form inverse-distance difference is small | E07 |
| C08 | Physical radial/power scaling of the tide | E08, E09 |
| C09 | Physical weighted cancellation and tide size | E10, E11, E12 |
| C10 | Normal-form radial/power scaling of the tide | E13, E14 |
| C11 | Normal-form weighted cancellation and pointwise tide size | E15, E16, E17 |
| C12 | Normal-form remainders are `O(p^2)` | E18, E19 |
| C13 | Physical reciprocal size at most `K_phys p^2` | E20 |
| C14 | Changed reciprocal size at most `K_nf p^2` | E21 |
| C15 | Scalar threshold is positive, at most one, and key product below one | E22, E23, E24 |
| C16 | Threshold gives `K p^2 <= 1/80` and `p <= 1` | E25, E26 |
| C17 | Reciprocal error `<= 1/80` gives `|y-1| <= 1/20` | E27 |
| C18 | Reciprocal error `<= 1/4` gives `|y-1| <= 4 eps` | E28 |
| C19 | Infinity action gets both bounds | E29, E30 |
| C20 | The minimum threshold gives all three routes at once | E31 |
| C21 | Band-width independence of constants and thresholds | dropped (D09) |
| C22 | Coordinate-change transfer physical to normal form | not made; dropped (D10) |
| C23 | Consumer `1/20`/`O(p^2)` supply, `E-identity`, `J-far`, `J-traverse`, `J-conj` | dropped (D07, D08) |
| C24 | Uniformity of the normal-form geometry over the inner-longitude fibre | dropped (D05) |

## 2. Eligible obligations

**E01. Exact physical reciprocal rearrangement.**
*Hypotheses:* `I_phys > 0`, `-1/(2 I_phys^2) + rho B_p - Psi_p = E`.
*Conclusion:* `1/(2 I_phys^2) - 1/2 = -(E + 1/2) + rho B_p - Psi_p`.
*Step:* move `rho B_p - Psi_p` across and negate both sides of the given; field
rearrangement of rationals.
*Route:* CHECKED, `the_physical_reciprocal_rearrangement`.

**E02. Exact normal-form reciprocal rearrangement.**
*Hypotheses:* `I > 0`, `p > 0`,
`-1/(2 I^2) + rho B_n - Psi_n + p^12 D + R_nf = E`.
*Conclusion:* `1/(2 I^2) - 1/2 = -(E + 1/2) + rho B_n - Psi_n + p^12 D + R_nf`.
*Step:* same rearrangement, carrying the two remainder terms.
*Route:* CHECKED, `the_normal_form_reciprocal_rearrangement`.

**E03. Exact infinity reciprocal rearrangement.**
*Hypotheses:* `I_inf > 0`, `-1/(2 I_inf^2) = E`.
*Conclusion:* `1/(2 I_inf^2) - 1/2 = -(E + 1/2)`.
*Step:* substitute the definition into the left and simplify `-1/2` out.
*Route:* CHECKED, `the_infinity_reciprocal_rearrangement`.

**E04. Physical geometry derives `r <= R/2`.**
*Hypotheses:* `r_p >= 0`, `R_p > 0`, `p > 0`, `c_p > 0`, `rmax_p > 0`,
`r_p <= rmax_p`, `R_p p^2 >= c_p`, `p^2 <= c_p/(2 rmax_p)`.
*Conclusion:* `r_p <= R_p/2`.
*Step:* `r_p/R_p <= r_p p^2/c_p <= rmax_p p^2/c_p <= 1/2`, then multiply by `R_p > 0`.
*Route:* CHECKED, `the_physical_geometric_threshold_derives_the_tide_geometry`.

**E05. Normal-form geometry derives `r <= R/2`.**
*Hypotheses:* `r_n >= 0`, `R_n > 0`, `p > 0`, `c_n > 0`, `rmax_n > 0`,
`r_n <= rmax_n`, `R_n p^2 >= c_n`, `p^2 <= c_n/(2 rmax_n)`.
*Conclusion:* `r_n <= R_n/2`.
*Step:* the same chain with subscript `n`.
*Route:* CHECKED, `the_normal_form_geometric_threshold_derives_the_tide_geometry`.

**E06. Physical inverse-distance difference is small.**
*Hypotheses:* `A_p > 0`, `R_p > 0`, `r_p >= 0`, `beta > 0`, `A_p >= R_p/2`,
`(4 beta + beta^2) r_p >= R_p - A_p`, `(4 beta + beta^2) r_p >= A_p - R_p`.
*Conclusion:* `|1/A_p - 1/R_p| <= (8 beta + 2 beta^2) r_p / R_p^2`.
*Step:* `1/A_p - 1/R_p = (R_p - A_p)/(A_p R_p)`, `|R_p - A_p| <= (4 beta + beta^2) r_p`,
and `A_p R_p >= R_p^2/2`.
*Route:* CHECKED, `the_physical_inverse_distance_difference_is_small`.

**E07. Normal-form inverse-distance difference is small.**
*Hypotheses:* `A_n > 0`, `R_n > 0`, `r_n >= 0`, `beta > 0`, `A_n >= R_n/2`,
`(4 beta + beta^2) r_n >= R_n - A_n`, `(4 beta + beta^2) r_n >= A_n - R_n`.
*Conclusion:* `|1/A_n - 1/R_n| <= (8 beta + 2 beta^2) r_n / R_n^2`.
*Step:* the same quotient bound with subscript `n`.
*Route:* CHECKED, `the_normal_form_inverse_distance_difference_is_small`.

**E08. Physical radial scaling of the tide.**
*Hypotheses:* `r_p >= 0`, `r_p <= rmax_p`, `R_p > 0`, `p > 0`, `c_p > 0`,
`R_p p^2 >= c_p`.
*Conclusion:* `r_p/R_p^2 <= rmax_p p^4/c_p^2`.
*Step:* `R_p p^2 >= c_p` gives `1/R_p^2 <= p^4/c_p^2`; multiply by `r_p <= rmax_p`.
*Route:* CHECKED, `the_physical_tide_is_at_most_Lambda_p_squared` (radial).

**E09. Physical power reduction.**
*Hypotheses:* `Lambda_p >= 0`, `0 < p <= 1`.
*Conclusion:* `Lambda_p p^4 <= Lambda_p p^2`.
*Step:* `p^4 <= p^2` for `0 < p <= 1`; multiply by `Lambda_p >= 0`.
*Route:* CHECKED, `the_physical_tide_is_at_most_Lambda_p_squared` (power).

**E10. Physical weighted cancellation.**
*Hypotheses:* `alpha > 0`, `beta > 0`, `alpha + beta = 1`, `r_p >= 0`, `R_p > 0`,
`|dA_p| <= (8 beta + 2 beta^2) r_p/R_p^2`, `|dB_p| <= (8 alpha + 2 alpha^2) r_p/R_p^2`.
*Conclusion:* `|alpha dA_p + beta dB_p| <= 18 alpha beta r_p/R_p^2`.
*Step:* `alpha(8b+2b^2) + beta(8a+2a^2) = 16ab + 2ab(a+b) = 18ab`; triangle inequality.
*Route:* CHECKED, `the_physical_tide_is_at_most_Lambda_p_squared` (combo).

**E11. Physical substitution into `Lambda_p`.**
*Hypotheses:* `alpha, beta, lambda > 0`, `alpha + beta = 1`,
`Lambda_p = 18 alpha beta lambda rmax_p/c_p^2`,
`r_p/R_p^2 <= rmax_p p^4/c_p^2`, `0 < p <= 1`.
*Conclusion:* `18 alpha beta lambda r_p/R_p^2 <= Lambda_p p^2`.
*Step:* substitute the two identities to get `18ab lambda r_p/R_p^2 <= Lambda_p p^4`,
then `Lambda_p p^4 <= Lambda_p p^2`.
*Route:* CHECKED, `the_physical_tide_is_at_most_Lambda_p_squared` (step).

**E12. Physical tide size.**
*Hypotheses:* `Psi_p = lambda (alpha dA_p + beta dB_p)`, `lambda > 0`,
`|alpha dA_p + beta dB_p| <= 18 alpha beta r_p/R_p^2`,
`18 alpha beta lambda r_p/R_p^2 <= Lambda_p p^2`.
*Conclusion:* `|Psi_p| <= Lambda_p p^2`.
*Step:* `|Psi_p| = lambda |alpha dA_p + beta dB_p| <= 18ab lambda r_p/R_p^2 <= Lambda_p p^2`.
*Route:* CHECKED, `the_physical_tide_is_at_most_Lambda_p_squared` (upper and lower).

**E13. Normal-form radial scaling of the tide.**
*Hypotheses:* `r_n >= 0`, `r_n <= rmax_n`, `R_n > 0`, `p > 0`, `c_n > 0`,
`R_n p^2 >= c_n`.
*Conclusion:* `r_n/R_n^2 <= rmax_n p^4/c_n^2`.
*Step:* `1/R_n^2 <= p^4/c_n^2`; multiply by `r_n <= rmax_n`.
*Route:* CHECKED, `the_normal_form_tide_is_at_most_Lambda_n_p_squared` (radial).

**E14. Normal-form power reduction.**
*Hypotheses:* `Lambda_n >= 0`, `0 < p <= 1`.
*Conclusion:* `Lambda_n p^4 <= Lambda_n p^2`.
*Step:* `p^4 <= p^2`; multiply by `Lambda_n >= 0`.
*Route:* CHECKED, `the_normal_form_tide_is_at_most_Lambda_n_p_squared` (power).

**E15. Normal-form weighted cancellation.**
*Hypotheses:* `alpha > 0`, `beta > 0`, `alpha + beta = 1`, `r_n >= 0`, `R_n > 0`,
`|dA_n| <= (8 beta + 2 beta^2) r_n/R_n^2`, `|dB_n| <= (8 alpha + 2 alpha^2) r_n/R_n^2`.
*Conclusion:* `|alpha dA_n + beta dB_n| <= 18 alpha beta r_n/R_n^2`.
*Step:* the same coefficient identity and triangle inequality with subscript `n`.
*Route:* CHECKED, `the_normal_form_tide_is_at_most_Lambda_n_p_squared` (combo).

**E16. Normal-form substitution into `Lambda_n`.**
*Hypotheses:* `alpha, beta, lambda > 0`, `alpha + beta = 1`,
`Lambda_n = 18 alpha beta lambda rmax_n/c_n^2`,
`r_n/R_n^2 <= rmax_n p^4/c_n^2`, `0 < p <= 1`.
*Conclusion:* `18 alpha beta lambda r_n/R_n^2 <= Lambda_n p^2`.
*Step:* substitute to get `<= Lambda_n p^4 <= Lambda_n p^2`.
*Route:* CHECKED, `the_normal_form_tide_is_at_most_Lambda_n_p_squared` (step).

**E17. Normal-form pointwise tide size.**
*Hypotheses:* `Psi_n = lambda (alpha dA_n + beta dB_n)`, `lambda > 0`,
`|alpha dA_n + beta dB_n| <= 18 alpha beta r_n/R_n^2`,
`18 alpha beta lambda r_n/R_n^2 <= Lambda_n p^2`.
*Conclusion:* `|Psi_n| <= Lambda_n p^2`.
*Step:* `|Psi_n| = lambda |alpha dA_n + beta dB_n| <= 18ab lambda r_n/R_n^2 <= Lambda_n p^2`.
*Route:* CHECKED, `the_normal_form_tide_is_at_most_Lambda_n_p_squared`.
*Note:* this is the pointwise bound. The mean over the inner longitude is dropped (D05).

**E18. The `p^12 D` remainder is `O(p^2)`.**
*Hypotheses:* `p > 0`, `p <= 1`, `dM >= 0`, `dM >= D`, `dM >= -D`.
*Conclusion:* `|p^12 D| <= dM p^2`.
*Step:* `|D| <= dM` gives `|p^12 D| <= dM p^12`, and `p^12 <= p^2` with `dM >= 0`.
*Route:* CHECKED, `the_normal_form_remainders_are_at_most_p_squared` (d_up, d_lo).

**E19. The `R_nf` remainder is `O(p^2)`.**
*Hypotheses:* `p > 0`, `p <= 1`, `cn >= 0`, `R_nf <= cn p^4`, `-R_nf <= cn p^4`.
*Conclusion:* `|R_nf| <= cn p^2`.
*Step:* `|R_nf| <= cn p^4 <= cn p^2` with `cn >= 0`.
*Route:* CHECKED, `the_normal_form_remainders_are_at_most_p_squared` (r_up, r_lo).

**E20. Physical reciprocal size.**
*Hypotheses:* `I_phys > 0`, `p > 0`, `rho > 0`, `eta >= 0`, `b1_p >= 0`,
`Lambda_p >= 0`, `K_phys = eta + rho b1_p + Lambda_p`,
`1/(2 I_phys^2) - 1/2 = -(E + 1/2) + rho B_p - Psi_p`, `|E + 1/2| <= eta p^2`,
`|rho B_p| <= rho b1_p p^2`, `|Psi_p| <= Lambda_p p^2`.
*Conclusion:* `|1/(2 I_phys^2) - 1/2| <= K_phys p^2`.
*Step:* triangle inequality on the four bounded terms of the rearranged identity;
sum the constants.
*Route:* CHECKED, `the_physical_reciprocal_bound`.

**E21. Changed reciprocal size.**
*Hypotheses:* `I > 0`, `p > 0`, `rho > 0`, `eta >= 0`, `b1_n >= 0`, `Lambda_n >= 0`,
`dM >= 0`, `cn >= 0`, `K_nf = eta + rho b1_n + Lambda_n + dM + cn`,
`1/(2 I^2) - 1/2 = -(E + 1/2) + rho B_n - Psi_n + p^12 D + R_nf`,
`|E + 1/2| <= eta p^2`, `|rho B_n| <= rho b1_n p^2`, `|Psi_n| <= Lambda_n p^2`,
`|p^12 D| <= dM p^2`, `|R_nf| <= cn p^2`.
*Conclusion:* `|1/(2 I^2) - 1/2| <= K_nf p^2`.
*Step:* triangle inequality on the six bounded terms; sum the constants.
*Route:* CHECKED, `the_changed_reciprocal_bound`.

**E22. The scalar threshold is positive.**
*Hypotheses:* `K >= 0`, `p_scalar = 1/(1 + 80 K)`.
*Conclusion:* `p_scalar > 0`.
*Step:* numerator `1 > 0`, denominator `1 + 80K > 0`.
*Route:* CHECKED, `the_action_threshold_is_positive`.

**E23. The scalar threshold is at most one.**
*Hypotheses:* `K >= 0`, `p_scalar = 1/(1 + 80 K)`.
*Conclusion:* `p_scalar <= 1`.
*Step:* `1 <= 1 + 80K`, so the reciprocal is at most one.
*Route:* CHECKED, `the_action_threshold_is_positive`.

**E24. The scalar threshold key product.**
*Hypotheses:* `K >= 0`, `p_scalar = 1/(1 + 80 K)`.
*Conclusion:* `80 K p_scalar^2 <= 1`.
*Step:* `80K/(1+80K)^2 <= 1` iff `80K <= (1+80K)^2`, a polynomial order fact.
*Route:* CHECKED, `the_action_threshold_is_positive`.

**E25. The scalar threshold gives `K p^2 <= 1/80`.**
*Hypotheses:* `K >= 0`, `p > 0`, `p <= p_scalar`, `p_scalar = 1/(1 + 80 K)`.
*Conclusion:* `K p^2 <= 1/80`.
*Step:* `p <= p_scalar` gives `K p^2 <= K p_scalar^2 = (80 K p_scalar^2)/80 <= 1/80` by E24.
*Route:* CHECKABLE (`show`, order and substitution).

**E26. The scalar threshold gives `p <= 1`.**
*Hypotheses:* `K >= 0`, `p > 0`, `p <= p_scalar`, `p_scalar = 1/(1 + 80 K)`.
*Conclusion:* `p <= 1`.
*Step:* chain `p <= p_scalar <= 1` by E23.
*Route:* CHECKABLE (`show`, order).

**E27. A reciprocal error at most `1/80` puts the action within `1/20`.**
*Hypotheses:* `y > 0`, `eps >= 0`, `eps <= 1/80`,
`|1/(2 y^2) - 1/2| <= eps`.
*Conclusion:* `|y - 1| <= 1/20`.
*Step:* with `z = 1/y^2`, `|z - 1| <= 2eps`, so `|y^2 - 1| <= 2eps/(1 - 2eps) <= 1/39`;
then `|y - 1| = |y^2 - 1|/(y+1) <= |y^2 - 1| <= 1/39 < 1/20`.
*Route:* CHECKED, `the_action_is_within_one_twentieth`.

**E28. A reciprocal error at most `1/4` gives the `O(p^2)` form.**
*Hypotheses:* `y > 0`, `eps >= 0`, `eps <= 1/4`,
`|1/(2 y^2) - 1/2| <= eps`.
*Conclusion:* `|y - 1| <= 4 eps`.
*Step:* `|y^2 - 1| <= 2eps/(1 - 2eps) <= 4eps` since `1 - 2eps >= 1/2`, and
`|y - 1| <= |y^2 - 1| <= 4eps`.
*Route:* CHECKED, `the_action_is_one_plus_O_p_squared`.

**E29. Infinity action within `1/20`.**
*Hypotheses:* `I_inf > 0`, `eta >= 0`, `p > 0`, `p (1 + 80 eta) <= 1`,
`-1/(2 I_inf^2) = E`, `|E + 1/2| <= eta p^2`.
*Conclusion:* `|I_inf - 1| <= 1/20`.
*Step:* `p(1+80eta) <= 1` gives `p <= 1` and `eta p^2 <= eta p <= 1/80`; apply E27 to
`y = I_inf` with `eps = eta p^2`, using E03.
*Route:* CHECKED, `the_infinity_action_has_both_bounds` (close).

**E30. Infinity action in the `O(p^2)` form.**
*Hypotheses:* `I_inf > 0`, `eta >= 0`, `p > 0`, `p (1 + 80 eta) <= 1`,
`-1/(2 I_inf^2) = E`, `|E + 1/2| <= eta p^2`.
*Conclusion:* `|I_inf - 1| <= 4 eta p^2`.
*Step:* `eta p^2 <= 1/4` follows from the threshold; apply E28 with `eps = eta p^2`.
*Route:* CHECKED, `the_infinity_action_has_both_bounds` (asymptotic).

**E31. The minimum threshold gives every route at once.**
*Hypotheses:* `p > 0`, `p <= p0`, `p0 <= p_phys`, `p0 <= p_nf`, `p0 <= p_inf`.
*Conclusion:* `p <= p_phys`, `p <= p_nf`, and `p <= p_inf`.
*Step:* three order chains `p <= p0 <= p_route`.
*Route:* CHECKABLE (`show`, order). Each conjunct is one order comparison; it is the
only conjunctive row and is the exact content of the `min`.

## 3. Dropped pieces and why each is ineligible

**D01 — The physical energy identity (P-energy).** That
`E = -1/(2 I_phys^2) + rho B_p - Psi_p` with `rho B_p = rho(|V_p|^2/2 - K/R_p)` and
`Psi_p` the note 95 tide. Cited mathematical source (note 95 section 1), read only
through quoted text. E01 takes the identity as an exact antecedent; no program checks
it.

**D02 — The normal-form energy identity (N-energy).** That
`E = -1/(2 I^2) + rho B_n - <Psi_n> + p^12 D + R_nf` with `|D| <= dM`, `|R_nf| <= cn p^4`,
and that this `I` is the note 183/185 changed action. Cited mathematical source (note
183 (1), note 185 (1)), and an identification of the changed action. E02, E18, E19,
E21 take the displayed forms as antecedents; the identity and the action identification
are not discharged.

**D03 — The definition `I_inf = (-2E)^(-1/2)`.** Cited source (note 185 section 1). Only
its reciprocal consequence `-1/(2 I_inf^2) = E` is kept, as a hypothesis of E03.

**D04 — The vector tide steps.** That `|Y.q| <= R r` (Cauchy), that
`R^2 - |Y + beta q|^2 = -2 beta (Y.q) - beta^2 r^2` (difference of squares), that both
`|Y + beta q|` and `|Y - alpha q|` are at least `R/2`, and the triangle bounds
`|R - d_+| <= (4 beta + beta^2) r`, `|R - d_-| <= (4 alpha + alpha^2) r`. Unproved
read-only vector/algebra joins; chemlean checks only the scalar consequences. E06, E07
take those difference bounds as exact scalar hypotheses; the vector derivation is not
extracted.

**D05 — Mean contraction and averaging-fibre uniformity.** That
`|<Psi_n>| <= sup |Psi_n|`, that the inner-longitude mean of the pointwise bound is the
same bound, and that the normal-form geometry holds uniformly over the averaging fibre.
Unproved read-only join. E17 supplies only the pointwise `|Psi_n| <= Lambda_n p^2`; the
mean is not kept.

**D06 — The geometric tide identification.** That the abstract bracket
`alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R` equals `alpha dA + beta dB` with
`dA = 1/A - 1/R`. Read-only definitional join. E10 to E12 and E15 to E17 take the
scalar decomposition `Psi = lambda(alpha dA + beta dB)` as an exact antecedent.

**D07 — The quantitative consumer estimate (E).** That
`D(t) = -rho B_phys/p^2 + e`, `|e| <= A xi^3`, `A = C p^4`. External analysis (the
coordinate-change and remainder assembly in the consumer's section 2) and a cited
source; h8 explicitly neither proves nor claims it. Not part of SJ7.

**D08 — The consumer composition.** That the changed `I` and `I_inf` here are the
consumer's `I` and `I_inf`, that the two `1/20` rows are exactly its factor-bound
hypotheses, and the consumer's `J-far`, `J-traverse`, `J-conj`. Read-only name join and
consumer-side obligations (external). E27 to E30 stop at the `1/20` and `O(p^2)` forms.

**D09 — Band-width independence (SJ7 statement 5).** That the constants and thresholds
do not depend on the shrinking width `d`, and that no hypothesis links `p` to `d`. This
is a structural claim about the definitions, verified by inspection, not a finite
implication with a proof step. No row is extracted.

**D10 — A physical-to-normal-form size transfer.** No such transfer is made; the two
routes are independent. Recorded so that no reader supplies a missing coordinate-change
estimate: any step asserting one would be an unproved read-only join and is ineligible.

**D11 — The prose package composition.** Instantiating the generic scalar and sum
theorems with `K_phys`, `K_nf`, `eta` and chaining E20+E25+E26+E27 (and its siblings) is
a sequence of substitutions and modus ponens, not one elementary implication. Each link
is an eligible row; the chaining itself is not extracted and is not a strict-closure
claim.

**D12 — Real square roots and threshold definitions.** That `sqrt(c/(2 rmax))` exists as
a positive real and that `p_phys = min(p_scalar, p_geom)` is attained. External analysis
(completeness of the reals). E04 and E05 take the squared inequality `p^2 <= c/(2 rmax)`
as an exact hypothesis, so no root is needed.

**D13 — Sources not read and any paper.** Note 52 (averaging), note 183 section 2, note
185 sections 3 to 7, and every outside paper are not read here. Nothing rests on them;
a cited source is ineligible in any case.

**D14 — Numerical evidence.** No value of `alpha, beta, lambda, eta, b0, b1, c, rmax,
dM, cn` is computed, and no float run is offered. A float run is a guess, not a proof;
it is ineligible.

**D15 — A06, A15, wave-integral composition.** This child's sections contain none of
these. Any decomposition step requiring `A06`, `A15`, or a wave-integral composition is
ineligible by the same rule, whether or not it appears here.

## 4. What this ledger does and does not do

- It gives 31 eligible elementary implications, 27 already CHECKED by the h8 program and
  4 CHECKABLE by `show` and order (E25, E26, E31).
- It covers every case of the child's claim in section 1, with the boundary cases
  assigned to section 3.
- It does not prove the two source identities (D01, D02), does not perform the vector
  tide bounds (D04), does not contract the mean (D05), does not identify the consumer's
  objects or discharge `E-identity`, `J-far`, `J-traverse`, `J-conj` (D07, D08), and does
  not assert band-width independence as a finite step (D09).
- The composition from an eligible reciprocal row, through E25/E26, E27/E28, to the
  `1/20` and `O(p^2)` conclusions is left as chaining (D11); this ledger supplies the
  links, not a closure.
- It declares no strict closure. H8 stays **sound-with-fixes, `strict_closed = false`**,
  blocked by the unproved joins D01, D02, D04, D05 and the consumer obligations D07, D08.
