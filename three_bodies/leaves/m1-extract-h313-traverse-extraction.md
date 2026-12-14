# m1-extract-h313: mechanical micro-ledger for h313-traverse-extraction under parent H1

**Scope.** Child **h313-traverse-extraction** under node **H1** (and hence under **H**, **M1**),
with the statement in [`h313-traverse-extraction.md`](h313-traverse-extraction.md) and its scalar
checks in [`h313-traverse-extraction.chem.py`](h313-traverse-extraction.chem.py). This is a ledger,
not a proof: it writes no chemlean program, edits no existing file, and closes no node. h313 stays
**proved-conditional**. Nothing here declares a strict closure.

**The remaining claim, exactly.** Fix the masses and `b0 > 0`. Suppose (H1) fails for every triple
`(eta, p0, C0)`. Then there is a sequence of safe prefixes `P_n` with
`p_n < 1/n`, `|zeta_n| <= 1/n` (`zeta_n = (E_n + 1/2)/p_n^2`), and `R(s_n) p_n^2 > n - 1` for large
`n`. For every `d` obeying `0 < d`, `6d < b0`, `12d < rho K`, some `N(d)` makes every `n >= N(d)`
produce `t1 < t2` in `P_n` with `f(t1) = 6d`, `f(t2) = d`, `d < f < 6d` between, then `s1 < s2` in
`[t1,t2]` with `t(s1) = 5d`, `t(s2) = 2d`, `2d < t < 5d` between, where `f = -rho B/p^2`,
`t = (I-1)/p^2`, and on the band

    f = t - zeta_n - Psi/p^2 - theta,    0 <= theta <= 4 p^2 X^2,
    |zeta_n + Psi/p^2 + theta| <= kappa_n,   X = zeta_n + f + Psi/p^2,   kappa_n -> 0.

The child splits this into six read joins, two uses of the intermediate value theorem, and a
scalar chain. Only the scalar chain is eligible here.

**Sources, and read status.** Read in full: `h313-traverse-extraction.md` (285 lines) and
`h313-traverse-extraction.chem.py` (101 lines). Read only the directly linked dependency material
needed for the blockers: `LEAF_B.md` (the H tree and the H1 line) and the sibling
[`h15-traverse-selection.md`](h15-traverse-selection.md) (its J6 references h313; its section 5
margin point is addressed by h313 section 8). The child names notes 95, 183 and 184 as its only
sources and says it read them. They are represented here only through the six joins J1-J6; none
of their content is re-proved. No outside paper. The intermediate value theorem and Taylor's
formula are marked by the child as elementary and are not looked up.

**Method.** Each eligible row is one self-contained elementary implication: exact hypotheses, one
exact conclusion, exactly one proof step. The step is a finite polynomial identity, an order or
quotient comparison, a substitution, or a reciprocal/square step. A row names the routine that
checks it (`show`, `change`, `given`); where the child's `.chem.py` already checks it, the theorem
name is given. No new or lax proof rule is proposed. A scalar or geometric hypothesis is admitted
only as the exact antecedent of the implication. A join's conclusion may appear as a hypothesis;
the join itself is not asserted by the row and is entered in section 4. No desired conclusion is
hidden as a hypothesis.

**Legend.** ELIGIBLE = finite algebra, order, substitution or quotient that current chemlean can
check and that needs none of the excluded inputs. DROPPED = needs A06 (FTC2), A15 (symbolic
trigonometry), wave-integral composition, a cited source, an unproved read-only join, external
analysis, or numerical evidence, or is the open dynamical conclusion itself.

## 1. The exact remaining claim, split

The claim decomposes into the six joins J1-J6 (dropped), the negation/sequence construction
(dropped), two intermediate-value selections and two continuity claims (dropped), and the
following scalar chain, which is eligible:

1. `|E+1/2| <= p^2/n` gives `|zeta| <= 1/n`; the triple choice gives `p < 1/n`.
2. `diam <= R + rmax`, `diam p^2 > n`, `rmax p^2 <= 1` give `R p^2 > n - 1`.
3. `M = R p^2 >= rho K/d` and `B >= -K/R` give `f <= rho K/M <= d`.
4. `f >= d > 0` gives `B < 0`; the outer identity and `|x| < 1` give `R >= |h|^2/(2K) >= 1/(4p^2)`.
5. `|h| >= k/p - S` with `S p <= k/4` gives `|h|^2 >= K/(2p^2)`.
6. `12d < rho K` and `0 < f <= 6d` give `1 - 2f/(rho K) > 0`.
7. The dipole coefficient: `alpha beta^2 + beta alpha^2 = nu`.
8. `|Psi| <= 8 gamma r^2/R^3`, `r <= rmax`, `R p^2 >= 1/4` give `|Psi| <= C3 p^6`,
   `|Psi|/p^2 <= C3 p^4`.
9. `E = eps + rho B - Psi`, `f = -rho B/p^2`, `zeta = (E+1/2)/p^2` give `eps = -1/2 + p^2 X`,
   `I^{-2} = 1 - 2y`.
10. `f` in `[d,6d]` and the small terms give `0 < X <= 7d` and `0 < y <= 1/4`.
11. `s^2 = 1-2y`, `y <= 1/4` give `s >= 7/10`; the exact remainder identity and cubic bound give
    `I - 1 - y <= 4y^2`.
12. The remainder gives `t = X + theta`, `0 <= theta <= 4p^2 X^2`, hence
    `f = t - zeta - Psi/p^2 - theta` and the `kappa_n` bound.
13. `|k| <= kappa_n < d` gives `t(t1) > 5d`, `t(t2) < 2d`, and `2d <= t <= 5d` gives
    `d < t - k < 6d`.

## 2. Case coverage

Every case of the child's claim is assigned eligible rows or entered in section 4. No case is
omitted.

| case | exact case | disposition |
| --- | --- | --- |
| C01 | (H1) fails; a sequence is built with `eta = p0 = 1/n`, `C0 = n` | quantifier construction dropped (D01); scalar consequences H313-E01, H313-E02 |
| C02 | Item 1: `p_n < 1/n` and `|zeta_n| <= 1/n` | H313-E01, H313-E02 |
| C03 | Item 2: `R(s_n) p_n^2 > n - 1` for large `n` | H313-E03; the threshold `rmax p^2 <= 1` dropped (D12) |
| C04 | `d` obeys `0 < d`, `6d < b0`, `12d < rho K` | `d > 0` in H313-E05, H313-E14; `6d < b0` H313-E06; `12d < rho K` H313-E10 |
| C05 | `M_n >= rho K/d` for `n >= N1(d)` | H313-E04; the threshold choice dropped (D12) |
| C06 | Far point `f_n(s_n) <= d` | H313-E05 |
| C07 | Initial value `f_n(0) >= b0 > 6d` | H313-E06 |
| C08 | `f` continuous on `[0,s_n]` and IVT selects `t1 < t2` with `f = 6d`, `f = d` | dropped (D08); no eligible row establishes existence |
| C09 | Band `d <= f <= 6d` on `[t1,t2]` | hypothesis of H313-E14 to H313-E24; derived through D08 |
| C10 | `B < 0` on the band | H313-E07 |
| C11 | `|A| < 1` and `|A.N| < 1` | dropped (D05); H313-E08 takes `x` in `(-1,1)` |
| C12 | `R >= |h|^2/(2K) >= 1/(4p^2)` | H313-E08; the `|h|` bound dropped (D04) and `2H2 p^2 >= K` supplied by H313-E09 |
| C13 | `1 - |A|^2 > 0`, `|A|` bounded from zero via `12d < rho K` | H313-E10; the identity and limit dropped (D11) |
| C14 | `|Psi| <= 8 gamma r^2/R^3` | dropped (D10); H313-E12 takes it as hypothesis |
| C15 | `|Psi| <= C3 p^6` and `|Psi|/p^2 <= C3 p^4` | H313-E12, with `C3 = 512 gamma rmax^2` |
| C16 | `eps = -1/2 + p^2 X` and `I^{-2} = 1 - 2y` | H313-E13 |
| C17 | `0 < X <= 7d` on the band | H313-E14 |
| C18 | `0 < y <= 1/4` | H313-E15 |
| C19 | `s >= 7/10` | H313-E16 |
| C20 | Exact remainder `I-1-y = (s-1)^2(s+2)/(2s)` | H313-E17 |
| C21 | Cubic bound and `4y^2` | H313-E18, H313-E19 |
| C22 | `0 <= theta <= 4p^2X^2` and `t = X + theta` | H313-E20 |
| C23 | Item 5 formula `f = t - zeta - Psi/p^2 - theta` | H313-E21 |
| C24 | `|zeta + Psi/p^2 + theta| <= kappa_n` | H313-E22 |
| C25 | `C2 = 4` for `d <= 1/8`; `C2 = 196d^2` for larger `d` | H313-E23, H313-E24 |
| C26 | `kappa_n` in terms of `n`, and `kappa_n < d` | H313-E25; existence of `N2(d)` dropped (D12) |
| C27 | `t = f + k` with `|k| <= kappa_n` | H313-E26 |
| C28 | `t(t1) > 5d` and `t(t2) < 2d` | H313-E27 |
| C29 | Existence of `s1 < s2` with `t = 5d`, `t = 2d` | dropped (D09) |
| C30 | Middle band `d < t < 6d` on `[s1,s2]` | H313-E28 |
| C31 | `t` continuous on `[t1,t2]` | dropped (D09) |
| C32 | Normal-form comparison `O(p^6)`, `t` by `O(p^4)`, `B` by `O(p^7)` | dropped (D07) |
| C33 | Diagonal `d_k -> 0`, `n_k >= N(d_k)` | dropped (D12) |
| C34 | (H1) holds, the complementary branch | outside this child; it is H1's positive case, no row here |
| C35 | Any route through A06, A15, or wave-integral composition | excluded (D13) |
| C36 | Numerical or float evidence | none used (D14) |

## 3. Eligible obligations

**H313-E01. The scaled energy is small.**
*Hypotheses:* `p2 > 0`, `|E + 1/2| <= p2/n`, `zeta = (E + 1/2)/p2`.
*Conclusion:* `|zeta| <= 1/n`.
*Step:* divide the inequality by `p2 > 0` and substitute `zeta`.
*Route:* `show`; quotient and order.

**H313-E02. The parameter choice gives the small `p`.**
*Hypotheses:* `n >= 1`, `p0 = 1/n`, `0 < p < p0`.
*Conclusion:* `p < 1/n`.
*Step:* substitute `p0 = 1/n` into `p < p0`.
*Route:* `show`; substitution.

**H313-E03. The diameter forces a large scaled radius.**
*Hypotheses:* `p2 > 0`, `rmax >= 0`, `rmax p2 <= 1`, `diam <= R + rmax`, `diam p2 > n`.
*Conclusion:* `R p2 > n - 1`.
*Step:* `(R + rmax) p2 >= diam p2 > n`, then subtract `rmax p2 <= 1`.
*Route:* `show`; `the_diameter_forces_a_large_scaled_radius`.

**H313-E04. The scaled-radius threshold gives `M >= rho K/d`.**
*Hypotheses:* `d > 0`, `M > n - 1`, `n - 1 >= rho K/d`.
*Conclusion:* `M >= rho K/d`.
*Step:* chain `M > n - 1 >= rho K/d`.
*Route:* `show`; order.

**H313-E05. The far point has small binding.**
*Hypotheses:* `rho > 0`, `K > 0`, `R > 0`, `p2 > 0`, `d > 0`, `T >= 0`,
`R p2 d >= rho K`, `B = T - K/R`, `f = -rho B/p2`.
*Conclusion:* `f <= rho K/(R p2)` and `rho K/(R p2) <= d`.
*Step:* `B >= -K/R`, so `f <= rho K/(R p2)`; then `R p2 d >= rho K` gives the second.
*Route:* `show`; `far_point_has_small_binding`.

**H313-E06. The initial value is above the upper endpoint.**
*Hypotheses:* `d > 0`, `6d < b0`, `f0 >= b0`.
*Conclusion:* `f0 > 6d` and `6d > d`.
*Step:* chain `f0 >= b0 > 6d > d`.
*Route:* `show`; `initial_value_is_above_the_upper_endpoint`.

**H313-E07. A positive scaled binding makes the outer energy negative.**
*Hypotheses:* `rho > 0`, `p2 > 0`, `d > 0`, `f >= d`, `f = -rho B/p2`.
*Conclusion:* `B < 0`.
*Step:* `f > 0` gives `-B = f p2/rho > 0`.
*Route:* `show`; quotient and order.

**H313-E08. The outer pericentre is bounded below.**
*Hypotheses:* `K > 0`, `H2 > 0`, `p2 > 0`, `x > -1`, `x < 1`, `R > 0`,
`R K (1 + x) = H2`, `2 H2 p2 >= K`.
*Conclusion:* `2 K R >= H2` and `4 p2 R >= 1`.
*Step:* `1 + x < 2` gives `H2 < 2KR`; multiply by `2p2/K > 0` and use `2H2 p2 >= K`.
*Route:* `show`; `pericentre_floor_on_the_outer_radius`.

**H313-E09. The spin lower bound gives the half-power form.**
*Hypotheses:* `k > 0`, `k^2 = K`, `p > 0`, `S >= 0`, `H > 0`, `H >= k/p - S`,
`S p <= k/4`.
*Conclusion:* `H >= 3k/(4p)` and `H^2 >= K/(2p2)`.
*Step:* `S <= k/(4p)`, so `H >= k/p - k/(4p) = 3k/(4p)`; square and use
`9/16 > 1/2`, `k^2 = K`, `p2 = p^2`.
*Route:* `show`; order, square, exact rational comparison.

**H313-E10. The eccentricity stays real on the band.**
*Hypotheses:* `rho > 0`, `K > 0`, `d > 0`, `12d < rho K`, `f > 0`, `f <= 6d`.
*Conclusion:* `2f/(rho K) > 0` and `1 - 2f/(rho K) > 0`.
*Step:* `2f <= 12d < rho K`, so `2f/(rho K) < 1`; positivity is a product of positives.
*Route:* `show`; `twelve_d_below_rho_K_keeps_eccentricity_real`.

**H313-E11. The dipole coefficient is `nu`.**
*Hypotheses:* `alpha > 0`, `beta > 0`, `alpha + beta = 1`, `nu = alpha beta`.
*Conclusion:* `alpha beta^2 + beta alpha^2 = nu`.
*Step:* factor `alpha beta (beta + alpha) = nu * 1`.
*Route:* `show`; polynomial identity.

**H313-E12. The tide is sixth order in `p`.**
*Hypotheses:* `gamma > 0`, `rmax >= 0`, `R > 0`, `p2 > 0`, `r <= rmax`, `R p2 >= 1/4`,
`|Psi| <= 8 gamma r^2/R^3`, `C3 = 512 gamma rmax^2`.
*Conclusion:* `|Psi| <= C3 p^6` and `|Psi|/p2 <= C3 p^4`.
*Step:* `r^2 <= rmax^2` and `1/R^3 <= (4p2)^3 = 64 p2^3`; multiply by `8 gamma` and
`C3 = 8 * 64 gamma rmax^2 = 512 gamma rmax^2`; divide by `p2 > 0`.
*Route:* `show`; order and quotient.

**H313-E13. The exact inner action identity.**
*Hypotheses:* `E = eps + rho B - Psi`, `zeta = (E + 1/2)/p2`, `f = -rho B/p2`,
`X = zeta + f + Psi/p2`, `eps = -1/(2 I^2)`, `p2 > 0`, `y = p2 X`.
*Conclusion:* `eps = -1/2 + p2 X` and `I^{-2} = 1 - 2y`.
*Step:* `E = -1/2 + p2 zeta` and `-rho B = p2 f`, so
`eps = E - rho B + Psi = -1/2 + p2 X`; multiply `-1/(2I^2) = -1/2 + p2 X` by `-2`.
*Route:* `change` then `show`; substitution and polynomial identity.

**H313-E14. `X` stays positive and bounded on the band.**
*Hypotheses:* `d > 0`, `n > 0`, `f >= d`, `f <= 6d`, `|zeta| <= 1/n`,
`|Psi|/p2 <= C3 p^4`, `X = zeta + f + Psi/p2`, `1/n + C3 p^4 <= d`.
*Conclusion:* `0 < X <= 7d`.
*Step:* `X >= d - (1/n + C3p^4) > 0` and `X <= 6d + (1/n + C3p^4) <= 7d`.
*Route:* `show`; triangle inequality and order.

**H313-E15. `y` is small.**
*Hypotheses:* `p2 > 0`, `0 < X <= Bx`, `Bx p2 <= 1/4`, `y = p2 X`.
*Conclusion:* `0 < y <= 1/4`.
*Step:* multiply `0 < X <= Bx` by `p2 > 0`.
*Route:* `show`; order.

**H313-E16. `s` lies in the working range.**
*Hypotheses:* `s > 0`, `y <= 1/4`, `s^2 = 1 - 2y`.
*Conclusion:* `s^2 >= 1/2` and `s >= 7/10`.
*Step:* `1 - 2y >= 1/2`, and `s > 0` with `s^2 >= 1/2 > 49/100` gives `s > 7/10`.
*Route:* `show`; `y_small_puts_s_in_the_working_range`.

**H313-E17. The action remainder identity is exact.**
*Hypotheses:* `s > 0`, `y = (1 - s^2)/2`, `I = 1/s`.
*Conclusion:* `I - 1 - y = (s - 1)^2 (s + 2)/(2s)`.
*Step:* clear the denominator: `1 - s - s y = (s-1)^2(s+2)/2`, a polynomial identity.
*Route:* `show`; `action_identity_term_is_exact`.

**H313-E18. The cubic bound on the remainder.**
*Hypotheses:* `s >= 7/10`.
*Conclusion:* `(s - 1)^2 (s + 2)/(2s) <= (s - 1)^2 (1 + s)^2`.
*Step:* `s + 2 <= 2s(1+s)^2`, since `2s(1+s)^2 - s - 2` has value `673/500 > 0` at `s = 7/10`
and derivative `6s^2 + 8s + 1 > 0`.
*Route:* `show`; `cubic_bound_for_the_action_remainder`.

**H313-E19. The squared factor is `4y^2`.**
*Hypotheses:* `s^2 = 1 - 2y`.
*Conclusion:* `(s - 1)^2 (1 + s)^2 = 4y^2`.
*Step:* `(s-1)(s+1) = s^2 - 1 = -2y`; square.
*Route:* `show`; polynomial identity.

**H313-E20. The remainder becomes the explicit `theta`.**
*Hypotheses:* `p2 > 0`, `y = p2 X`, `theta = I - 1 - y`, `0 <= theta <= 4y^2`,
`t = (I - 1)/p2`, `theta5 = theta/p2`.
*Conclusion:* `t = X + theta5` and `0 <= theta5 <= 4 p2 X^2`.
*Step:* `p2 t = I - 1 = y + theta = p2 X + theta`; divide by `p2`; `theta/p2 <= 4y^2/p2`.
*Route:* `show`; substitution, quotient and order.

**H313-E21. The exact formula for `f`.**
*Hypotheses:* `X = zeta + f + Psi/p2`, `t = X + theta5`.
*Conclusion:* `f = t - zeta - Psi/p2 - theta5`.
*Step:* substitute `X` and rearrange.
*Route:* `show`; substitution.

**H313-E22. The three small terms obey `kappa_n`.**
*Hypotheses:* `|zeta| <= 1/n`, `|Psi|/p2 <= C3p^4`, `0 <= theta5 <= 4 p2 X^2`,
`X <= Bx`, `p2 > 0`, `Bx >= 0`.
*Conclusion:* `|zeta + Psi/p2 + theta5| <= 1/n + C3p^4 + 4 Bx^2 p2`.
*Step:* triangle inequality and `theta5 <= 4Bx^2 p2`.
*Route:* `show`; order.

**H313-E23. The uniform constant for `d <= 1/8`.**
*Hypotheses:* `0 < d <= 1/8`, `X <= 7d`, `0 <= theta5 <= 4 p2 X^2`, `p2 > 0`.
*Conclusion:* `theta5 <= 4 p2`, i.e. `C2 = 4`.
*Step:* `7d <= 7/8 < 1`, so `X^2 <= 1` and `4p2X^2 <= 4p2`.
*Route:* `show`; order.

**H313-E24. The `d`-dependent constant for larger `d`.**
*Hypotheses:* `d > 0`, `X <= 7d`, `0 <= theta5 <= 4 p2 X^2`, `p2 > 0`.
*Conclusion:* `theta5 <= 196 d^2 p2`, i.e. `C2 = 196 d^2`.
*Step:* `X^2 <= 49d^2`, so `4p2X^2 <= 196d^2p2`.
*Route:* `show`; order.

**H313-E25. `kappa_n` is bounded in terms of `n`.**
*Hypotheses:* `n >= 1`, `0 < p < 1/n`, `C3 > 0`, `kappa = 1/n + C3p^4 + 4p2`.
*Conclusion:* `kappa <= 1/n + C3/n^4 + 4/n^2`.
*Step:* `p^2 < 1/n^2` and `p^4 < 1/n^4` for positives.
*Route:* `show`; order and powers.

**H313-E26. The action is the binding plus a small term.**
*Hypotheses:* `f = t - zeta - Psi/p2 - theta5`, `|zeta + Psi/p2 + theta5| <= kappa`,
`k = zeta + Psi/p2 + theta5`.
*Conclusion:* `t = f + k` and `|k| <= kappa`.
*Step:* rearrange the formula and substitute `k`.
*Route:* `show`; substitution.

**H313-E27. The action endpoints clear the middle band.**
*Hypotheses:* `d > 0`, `kappa < d`, `|k1| <= kappa`, `|k2| <= kappa`.
*Conclusion:* `6d + k1 > 5d` and `d + k2 < 2d`.
*Step:* `k1 >= -kappa > -d` and `k2 <= kappa < d`.
*Route:* `show`; `traverse_endpoints_of_the_action`.

**H313-E28. The middle of the action traverse stays in the `f` band.**
*Hypotheses:* `d > 0`, `kappa < d`, `2d <= t <= 5d`, `|k| <= kappa`.
*Conclusion:* `d < t - k < 6d`.
*Step:* `t - k >= 2d - kappa > d` and `t - k <= 5d + kappa < 6d`.
*Route:* `show`; `middle_of_the_action_traverse_lies_in_the_f_band`.

## 4. Dropped pieces, with reasons

- **D01. The negation of (H1) and the construction of the sequence `P_n`.** This is quantifier
  logic (negate "there exist eta, p0, C0", choose the triples `1/n, 1/n, n`) plus the cut at
  `s_n`. It is not a finite algebraic implication and has no chemlean certificate. The scalar
  consequences are H313-E01 to H313-E04; the existence of the sequence is hand logic. Ineligible.
- **D02. J1, the note 95 definitions and conservation.** `B = |V|^2/2 - K/R`,
  `E = eps + rho B - Psi`, `L = s + rho h`, `eps = |u|^2/2 - 1/r`, `a = -1/(2eps)`,
  `p = rho sqrt(K)/|L|`, and conservation of `E`, `L`. A read join; no program checks it.
  Ineligible. Rows may take these identities as exact hypotheses (H313-E05, H313-E13).
- **D03. J2, the safe-prefix structure and flow continuity.** Collision-free segment, cut at any
  time, continuous phase variables, continuity of the flow. A read join and external analysis.
  Ineligible; only scalar consequences are rows.
- **D04. J3, the compactness bounds on a safe prefix.** `r <= r_max`, `|s| <= S_max`,
  `|h| >= sqrt(K)/p - S_max/rho`, and the persistence of "pair 12 closest, gaps at least one"
  along the prefix. Read join from notes 184 and 95, not rechecked. Ineligible; H313-E08 and
  H313-E09 take the `|h|` and `r` bounds as hypotheses. The stronger smallness `S p <= k/4` in
  H313-E09 is realized only for small `p`, which is D12.
- **D05. J4, the outer Kepler identities.** `1/R = K(1 + A.N)/|h|^2`,
  `B = K^2(|A|^2 - 1)/(2|h|^2)`, and hence `B < 0` gives `|A| < 1`. A read join from note 95;
  the passage `B < 0 -> |A| < 1` is not an elementary row. Ineligible; H313-E08 takes
  `R K (1 + x) = H2` with `|x| < 1` as its hypothesis.
- **D06. J5, the diameter geometry.** `diam <= R + r` from the three gaps `|q|`, `|Y + beta q|`,
  `|Y - alpha q|`. Read off, not rechecked; a vector-norm step. Ineligible; H313-E03 takes
  `diam <= R + rmax` as its hypothesis.
- **D07. J6, the note 183 normal form.** The canonical change moves the inner action by
  `O(p^6)` and its `t` by `O(p^4)`; the note 183 `B` differs from the physical `B` by `O(p^7)`.
  A read join and asymptotic analysis. Ineligible; used only in the child's closing remark, and
  no row depends on it.
- **D08. Continuity of `f` and the first intermediate-value selection.** `f` is continuous on
  `[0,s_n]` because `B` is continuous, `R > 0` and the flow is continuous; the set
  `{g <= l}` has a least element and `{g >= u}` a greatest element, giving `t1 < t2` with
  `g(t1) = u`, `g(t2) = l` and `l < g < u` between. This is external analysis (completeness of
  the reals), and in the `.chem.py` it is the single `sorry`
  (`intermediate_value_selection_of_endpoints`). Ineligible; items 3's existence is not
  established by any row. The downstream scalar rows H313-E14 to H313-E24 are conditional on
  `d <= f <= 6d`.
- **D09. Continuity of `t` and the second intermediate-value selection.** `t` is continuous on
  `[t1,t2]` because `a` is continuous and `eps < 0`; the same intermediate-value lemma gives
  `s1 < s2` with `t = 5d`, `t = 2d` and `2d < t < 5d` between. External analysis. Ineligible;
  item 4's existence is not a row. H313-E26 to H313-E28 give only the endpoint and middle-band
  inequalities conditional on that existence.
- **D10. Taylor's formula and the quadrupole bound.** The expansion of `1/|x|` about `Y` with
  Hessian norm `2/|x|^3 <= 16/R^3`, the cancellation of the dipole terms and sum of the monopole
  terms, giving `|Psi| <= 8 gamma r^2/R^3`. Taylor's formula is a cited mathematical source; the
  estimate and the `|y| <= R/2` separation are external analysis. Ineligible. The finite
  cancellation `alpha beta^2 + beta alpha^2 = nu` is H313-E11, and the power-counting after the
  bound is H313-E12, but neither proves the bound.
- **D11. The limit `p^2|h|^2/K -> 1` and `1 - |A|^2 -> 2f/(rho K)`.** Passing from
  `1 - |A|^2 = 2 f p^2 |h|^2/(rho K^2)` to `1 - |A|^2 -> 2f/(rho K)` is a limit. External
  analysis. Ineligible; only the exact scalar consequence `1 - 2f/(rho K) > 0` is H313-E10.
- **D12. All threshold and limit selections.** The existence of `N` with `r_max p^2 <= 1`,
  `M_n >= rho K/d`, `7d + 1/n + C3 p^4 <= 1`, `kappa_n < d`, `p` small enough for
  `r_max <= R/2` and `y <= 1/4`, and the diagonal `d_k -> 0`, `n_k >= N(d_k)`. These are
  Archimedean/limit facts and a quantifier order. External analysis. Ineligible. Rows H313-E04,
  H313-E14, H313-E15 and H313-E25 are stated conditionally on the corresponding threshold
  hypothesis; no row produces the threshold.
- **D13. Any route through A06, A15, or wave-integral composition.** No eligible row uses a
  definite integral, a symbolic angle, a trigonometric parametrisation, a phase average, or
  `FTC2`. The child's route is finite algebra, and such a route is excluded by the round rule.
- **D14. Numerical and float evidence.** The child uses no float run and no numerical
  certificate. The constants `C3`, `C1`, `C2` are symbolic. The only numeric comparisons in the
  rows are exact rationals (`49/100 < 1/2`, `7/8 < 1`, `9/16 > 1/2`, `673/500 > 0`); none is a
  float. No row rests on numerical evidence.

## 5. Already machine-checked, not open obligations

The child's `.chem.py` already closes H313-E03, H313-E05, H313-E06, H313-E08, H313-E10,
H313-E16, H313-E17, H313-E18, H313-E27 and H313-E28, as the theorems
`the_diameter_forces_a_large_scaled_radius`, `far_point_has_small_binding`,
`initial_value_is_above_the_upper_endpoint`, `pericentre_floor_on_the_outer_radius`,
`twelve_d_below_rho_K_keeps_eccentricity_real`, `y_small_puts_s_in_the_working_range`,
`action_identity_term_is_exact`, `cubic_bound_for_the_action_remainder`,
`traverse_endpoints_of_the_action` and `middle_of_the_action_traverse_lies_in_the_f_band`.
The remaining eligible rows (H313-E01, H313-E02, H313-E04, H313-E07, H313-E09, H313-E11 to
H313-E15, H313-E19 to H313-E26) are elementary implications of the same kind, not yet written
as programs. None is an open dynamical claim.

## 6. What the eligible rows give, and what they do not

- They give the **scalar skeleton** of h313: the sequence's small parameters (H313-E01, H313-E02);
  the diameter-to-radius step (H313-E03); the far-point binding (H313-E04, H313-E05); the initial
  height (H313-E06); the sign of `B` and the outer pericentre (H313-E07, H313-E08); the spin
  half-power bound (H313-E09); the eccentricity scalar (H313-E10); the tide algebra (H313-E11,
  H313-E12); the exact action identity (H313-E13); the band range of `X`, `y`, `s` (H313-E14 to
  H313-E16); the exact remainder and its cubic bound (H313-E17 to H313-E19); the `theta` range
  and the item 5 formula (H313-E20, H313-E21); the `kappa_n` bookkeeping and its two constant
  cases (H313-E22 to H313-E25); and the action endpoints and middle band (H313-E26 to
  H313-E28).
- They do **not** prove h313. The missing inputs are exactly the six joins J1-J6 (D02 to D07),
  the sequence construction (D01), the two intermediate-value selections and the two continuity
  claims (D08, D09), the Taylor/quadrupole bound (D10), the limit comparison (D11), and every
  threshold selection (D12). No eligible row establishes that a real orbit has `f` in the band,
  that `t1`, `t2`, `s1`, `s2` exist, or that `Psi` obeys its bound.
- **No strict closure.** No node is closed here. h313 remains conditional on J1-J6 and on the
  intermediate value theorem, and the eligible rows are only the mechanical part, recorded so a
  reviewer can see exactly what is left.
