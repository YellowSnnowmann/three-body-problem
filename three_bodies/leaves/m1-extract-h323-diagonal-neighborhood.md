# m1-extract-h323-diagonal-neighborhood: mechanical micro-ledger

**Scope.** Child `h323-diagonal-neighborhood` under parent `H32`, closing step of `H3`, in
[`LEAF_B.md`](../LEAF_B.md) (the H3/H32 lines at 145-147). Statement in
[`h323-diagonal-neighborhood.md`](h323-diagonal-neighborhood.md), scalar checks in
[`h323-diagonal-neighborhood.chem.py`](h323-diagonal-neighborhood.chem.py). This is a ledger,
not a proof: it writes no chemlean program, edits no existing file, and closes no node. `h323`
stays **proved-conditional**. Nothing here declares a strict closure.

**Sources, and read status.** Read in full: `h323-diagonal-neighborhood.md` (the statement,
sections 1 to 8) and `h323-diagonal-neighborhood.chem.py` (thirteen theorems, one named
`sorry`). Read only for the parent line and its children: `LEAF_B.md` lines 140-165. The child
names notes 95, 183, 184 and the leaves h311, h313, h321, h331 as read sources. They enter here
only through the child's joins J1-J9; none of their content is re-proved. No paper is read. No
float run is used.

**Method.** Each eligible row is one self-contained implication: exact hypotheses, one exact
conclusion, exactly one proof step. The step is finite algebra, order, substitution, or
quotient/remainder. Where the child's `.chem.py` already checks the step, its theorem name is
given. A scalar or geometric hypothesis is admitted only as the exact antecedent of the
implication. A join's scalar consequence may appear as a hypothesis; the join itself is not
asserted and is listed in section 4. No desired conclusion is hidden as a hypothesis. No bound
is widened and no case is dropped.

Notation. `d > 0`, `r` in `(0,1]`, `p` in `(0,1]`, `g = C1 p^7`, `C1 > 0`. `b_n = -rho B_n/p^2`
is the binding, `t_n = (I_n - 1)/p^2`, `zeta_n = (E_n + 1/2)/p^2`. The constants `C2, C4, C_u,
C_A, K1` are finite positives depending on `d`; `C_h, p1_h, 50` do not. `A = X f + Y1 g`,
`l = sqrt(1 - c^2)`.

**Legend.** ELIGIBLE = finite algebra, order, substitution or quotient that current chemlean can
check and that needs none of the excluded inputs. DROPPED = needs A06 (FTC2), A15 (symbolic
trigonometry), wave-integral composition, a cited source, an unproved read-only join, external
analysis, or numerical evidence, or is the open dynamical or selection claim itself.

## 1. The exact remaining claim, split

Fix the masses and `b0`, and the hypothetical sequence of J2. For `r` in `(0,1]` set
`d_U = min(r/200, rho K/30, d0)`. Claim: for every `d` in `(0,d_U]` there is `p*(d,r) > 0` so
that every wide traverse with `p < p*` and `|zeta| < d/16` has

1. a nonempty central portion `{n : n1 < n < n2}` with at least `3d/(C1 p^7) - 1` sections;
2. both buffers at least `0.7 d/(C1 p^7)` sections, more than twice every window of J9;
3. every central section in `U(r) = U0(r) union Upi(r)`;
4. all central sections in one and the same one of `U0(r)`, `Upi(r)`.

This splits into: the choice scaffolding (section 5 of the child); the band of `t` and the
endpoints; the definition and count of the central portion; the two buffer counts; the window
budget; the membership of `v`, `phi` and `u`; the band of `|A|`; the step of `phi` and the gap
between the two neighborhoods; and the finite chain that keeps the sign. The finite algebra and
order pieces are eligible rows. The dynamics (J1-J9), the two selections of `n1` and `n2`, the
finite telescoping and induction, the sine concavity, and the quantifier choices are dropped.

## 2. Case coverage

Every part of the child's claim is assigned eligible rows or entered in section 4.

| case | exact case | disposition |
| --- | --- | --- |
| C01 | Order `r`, then `d`, then `p`; `p*` a minimum of finitely many positives | H323-E01; threshold existence dropped (D13) |
| C02 | `d in (0, d_U]`, `d_U = min(r/200, rho K/30, d0)` | `d_U` definition dropped (D13); rows take `d > 0`, `200 d <= r`, `d <= rho K/30` |
| C03 | Band of `t`: `7d/8 < t_n < 6d + d/8` | H323-E02 |
| C04 | First section `t_0 > 5.8 d` | H323-E03 |
| C05 | Last section `t_M < 1.2 d` | H323-E04 |
| C06 | `n2` first with `t_{n2} <= 2d`, `n1` last with `t_{n1} >= 5d` | H323-E05; existence dropped (D10) |
| C07 | `n1 < n < n2` gives `2d < t_n < 5d` | H323-E05 |
| C08 | Central portion has `>= 3d/(C1 p^7) - 1` sections | H323-E06, H323-E07 |
| C09 | Left buffer `>= 0.7 d/g` sections | H323-E08 |
| C10 | Right buffer `>= 0.7 d/g` sections | H323-E09 |
| C11 | Buffer `>= 2m`, `m = ceil(K1 p^-5)` | H323-E10, H323-E11, H323-E12 |
| C12 | `g <= d/10` from R5 | H323-E13 |
| C13 | Every window `[n-m, n+m]` inside the traverse | H323-E14 |
| C14 | `|v_n| <= r/2 < r` | H323-E15; the bound is J8 (D08) |
| C15 | `sin^2 phi <= sin^2 alpha` from `cos alpha = l cos phi` | H323-E16 |
| C16 | `dist(phi, pi Z) < r` from `|sin phi| <= r/2` | H323-E17, H323-E18; sine bound is J8 (D08) |
| C17 | `|u|^2 = |b|^2/p^4` | H323-E19 |
| C18 | `|u| <= 50d + C_u p^4 < r`, `|u1|,|u2| < r` | H323-E20; `|b| <= 50 d p^2` is J5 (D05) |
| C19 | `1 - |A|^2 <= 0.41`, `|A|^2 > 1/2` | H323-E21; the identity is J7 (D07) |
| C20 | A central point lies in `U(r)` | H323-E22 |
| C21 | `phi` step `<= 1` and `1 < pi - 2r` | H323-E23; the rate law is J6 (D06) |
| C22 | `|k| pi < pi` from the two neighborhoods and the step | H323-E24 |
| C23 | Integer `k` with `|k| < 1` is `k = 0` | H323-E25 |
| C24 | One step stays in the same one of `U0`, `Upi` | H323-E26 |
| C25 | Every case `U0` vs `Upi` (both signs of `j`) | H323-E26 covers both; no parity case is omitted |
| C26 | All central sections in one component, by induction over `n1..n2` | step is H323-E26; the finite induction is dropped (D11) |
| C27 | `sin(e) >= 2e/pi` on `[0, pi/2]` | dropped (D12) |
| C28 | The diagonal sequence `d_j = d_U/j`, `p_{n(j)} -> 0` | dropped (D13) |
| C29 | Uniformity of J8 over all traverses and sections | dropped (D08) |
| C30 | Any route through A06, A15, or wave-integral composition | excluded (D14) |
| C31 | Numerical or float evidence | none used (D15) |

## 3. Eligible obligations

**H323-E01. The minimum of finitely many positives is positive.**
*Hypotheses:* `a1 > 0`, `a2 > 0`, `a3 > 0`, `a4 > 0`, `a5 > 0`, `m = min(a1,a2,a3,a4,a5)`.
*Conclusion:* `m > 0`, `m <= a1`, `m <= a5`.
*Step:* a finite minimum is one of the entries, hence positive and no larger than each entry.
*Route:* `show`; child theorem `order_of_choices_is_consistent`.

**H323-E02. The band of `t`.**
*Hypotheses:* `d > 0`, `p > 0`, `C2 > 0`, `|zeta_n| <= d/16`, `C2 p^2 < d/16`,
`d <= b_n <= 6d`, `|t_n - b_n - zeta_n| <= C2 p^2`.
*Conclusion:* `7d/8 < t_n < 6d + d/8`.
*Step:* `t_n >= b_n + zeta_n - C2p^2 > d - d/16 - d/16` and
`t_n <= b_n + zeta_n + C2p^2 < 6d + d/16 + d/16`.
*Route:* `show`; triangle order and substitution.

**H323-E03. The first section clears `5.8 d`.**
*Hypotheses:* `d > 0`, `p > 0`, `C4 > 0`, `C4 p^4 < d/16`, `C2 p^2 < d/16`, `|zeta_0| < d/16`,
`b_0 >= 6d - C4 p^4`, `|t_0 - b_0 - zeta_0| <= C2 p^2`.
*Conclusion:* `t_0 > 5.8 d`.
*Step:* `t_0 >= 6d - C4p^4 - d/16 - d/16 > 6d - 3d/16 = (93/16)d > (29/5)d`.
*Route:* `show`; order and exact rationals `93/16 > 29/5`.

**H323-E04. The last section stays below `1.2 d`.**
*Hypotheses:* `d > 0`, `p > 0`, `C4 > 0`, `C4 p^4 < d/16`, `C2 p^2 < d/16`, `|zeta_M| < d/16`,
`b_M <= d + C4 p^4`, `|t_M - b_M - zeta_M| <= C2 p^2`.
*Conclusion:* `t_M < 1.2 d`.
*Step:* `t_M <= d + C4p^4 + d/16 + d/16 < d + 3d/16 = (19/16)d < (6/5)d`.
*Route:* `show`; order and exact rationals `19/16 < 6/5`.

**H323-E05. The central sections lie in the open band `(2d, 5d)`.**
*Hypotheses:* `n1 < n < n2`; `n2` is the least index with `t_{n2} <= 2d`; `n1` is the greatest
index with `n1 < n2` and `t_{n1} >= 5d`.
*Conclusion:* `2d < t_n < 5d`.
*Step:* `n < n2` and minimality give `t_n > 2d`; `n > n1` and maximality give `t_n < 5d`.
*Route:* `show`; order from the two selection properties.

**H323-E06. The central portion spans at least `3d` of `t`.**
*Hypotheses:* `d > 0`, `g > 0`, `t_{n1} >= 5d`, `t_{n2} <= 2d`,
`(n2 - n1) g >= t_{n1} - t_{n2}`.
*Conclusion:* `n2 - n1 >= 3d/g`.
*Step:* `t_{n1} - t_{n2} >= 3d`, so `(n2 - n1) g >= 3d`; divide by `g > 0`.
*Route:* `show`; child theorem `step_count_from_total_change`.

**H323-E07. The central portion is nonempty and has the stated count.**
*Hypotheses:* `d > 0`, `g > 0`, `g <= d/10`, `n2 - n1 >= 3d/g`, `n1`, `n2` integers.
*Conclusion:* `n2 - n1 - 1 >= 3d/g - 1` and `n2 - n1 - 1 >= 1`.
*Step:* subtract one; `3d/g >= 3d/(d/10) = 30`, so the count is at least `29` (strictly positive).
*Route:* `show`; order and exact rational `30 - 1 = 29`.

**H323-E08. The left buffer is long enough.**
*Hypotheses:* `d > 0`, `g > 0`, `g <= d/10`, `t_0 > 5.8 d`, `t_{n1} < 5d + g`,
`n1 * g >= t_0 - t_{n1}`.
*Conclusion:* `n1 >= 0.7 d/g`.
*Step:* `t_0 - t_{n1} > 5.8d - 5d - g = 0.8d - g >= 0.7d`, so `n1 g > 0.7d`; divide by `g`.
*Route:* `show`; order and exact rationals.

**H323-E09. The right buffer is long enough.**
*Hypotheses:* `d > 0`, `g > 0`, `g <= d/10`, `t_{n2} > 2d - g`, `t_M < 1.2 d`,
`(M - n2) g >= t_{n2} - t_M`.
*Conclusion:* `M - n2 >= 0.7 d/g`.
*Step:* `t_{n2} - t_M > 2d - g - 1.2d = 0.8d - g >= 0.7d`; divide by `g`.
*Route:* `show`; order and exact rationals.

**H323-E10. The general buffer-versus-window count.**
*Hypotheses:* `p > 0`, `K > 0`, `C > 0`, `D > 0`, `2 K C p^2 <= D`.
*Conclusion:* `D/(C p^7) >= 2K/p^5` and `2 K C p^7 <= D p^5`.
*Step:* multiply `2KCp^2 <= D` by `p^5 > 0`; divide `2KCp^7 <= Dp^5` by `Cp^7 > 0`.
*Route:* `show`; child theorem `buffer_has_more_sections_than_any_window`.

**H323-E11. R5 supplies the buffer hypothesis.**
*Hypotheses:* `K1 > 0`, `C1 > 0`, `p > 0`, `d > 0`, `10 K1 C1 p^2 <= d`.
*Conclusion:* `4 K1 C1 p^2 <= d/2`.
*Step:* `4 K1 C1 p^2 <= (4/10)d = 0.4d <= 0.5d`.
*Route:* `show`; order and exact rational `4/10 < 1/2`.

**H323-E12. A buffer holds at least twice a window.**
*Hypotheses:* `K1 > 0`, `p > 0`, `m > 0`, `m <= 2 K1 p^-5`, `buffer >= 4 K1 p^-5`.
*Conclusion:* `buffer >= 2m`.
*Step:* `2m <= 4 K1 p^-5 <= buffer`.
*Route:* `show`; order and substitution.

**H323-E13. R5 gives `g <= d/10`.**
*Hypotheses:* `C1 > 0`, `0 < p <= 1`, `K1 >= 1`, `d > 0`, `10 K1 C1 p^2 <= d`.
*Conclusion:* `C1 p^7 <= d/10`.
*Step:* `C1 p^7 = (C1 p^2) p^5 <= (d/(10 K1)) p^5 <= d/(10 K1) <= d/10`.
*Route:* `show`; order and positive powers.

**H323-E14. Every tested window lies inside the traverse.**
*Hypotheses:* `n1 < n < n2`, `n1 >= m`, `M - n2 >= m`, `m >= 0`.
*Conclusion:* `n - m >= 0` and `n + m <= M`.
*Step:* `n - m > n1 - m >= 0` and `n + m < n2 + m <= M`.
*Route:* `show`; order.

**H323-E15. The velocity stays inside the neighborhood.**
*Hypotheses:* `r > 0`, `|v_n| <= r/2`.
*Conclusion:* `|v_n| < r`.
*Step:* `r/2 < r` for `r > 0`.
*Route:* `show`; order.

**H323-E16. The alignment angle bounds the phase.**
*Hypotheses:* `0 < l`, `l <= 1`, `x = cos(alpha)`, `y = cos(phi)`, `x = y l`.
*Conclusion:* `1 - y^2 <= 1 - x^2` (i.e. `sin^2(phi) <= sin^2(alpha)`).
*Step:* `x^2 = y^2 l^2 <= y^2`; subtract from one.
*Route:* `show`; child theorem `sine_of_alignment_angle_bounds_sine_of_phi`.

**H323-E17. Converting a sine bound to an angle bound.**
*Hypotheses:* `PI > 0`, `s >= 0`, `r > 0`, `PI * s < 2 r`, `a <= PI * s / 2`.
*Conclusion:* `a < r`.
*Step:* `a <= PI s/2 < r`.
*Route:* `show`; child theorem `sine_to_angle`.

**H323-E18. The constant `/2` reading.**
*Hypotheses:* `PI < 4`, `r > 0`, `s = r/2`.
*Conclusion:* `PI * s < 2 r`.
*Step:* `PI r/2 < 4 r/2 = 2r`.
*Route:* `show`; order and substitution.

**H323-E19. The inner vector norm is the binding over `p^2`.**
*Hypotheses:* `p > 0`, `bi = p^2 u1`, `bg = p^2 u2`.
*Conclusion:* `bi^2 + bg^2 = p^4 (u1^2 + u2^2)`.
*Step:* factor `p^4` from the two squares.
*Route:* `show`; child theorem `norm_of_u_is_norm_of_b_over_p_squared`.

**H323-E20. The inner vector stays inside the neighborhood.**
*Hypotheses:* `r > 0`, `d > 0`, `200 d <= r`, `e >= 0`, `4 e <= r`, `ub >= 0`,
`ub <= 50 d + e`.
*Conclusion:* `ub < r`; hence `|u1|, |u2| <= ub < r`.
*Step:* `50d + e <= r/4 + r/4 = r/2 < r`.
*Route:* `show`; child theorem
`u_is_inside_the_neighborhood_when_d_is_chosen_after_the_radius`.

**H323-E21. `|A|` is bounded away from zero.**
*Hypotheses:* `rho > 0`, `K > 0`, `d > 0`, `C_A > 0`, `p > 0`, `d <= rho K/30`,
`C_A p <= 1/100`, `1 - |A|^2 <= (12d/(rho K))(1 + C_A p)`.
*Conclusion:* `1 - |A|^2 <= 0.41` and `|A|^2 >= 0.59 > 1/2`.
*Step:* `12d/(rho K) <= 12/30 = 2/5` and `1 + C_Ap <= 101/100`, product `<= 202/500 = 0.404`.
*Route:* `show`; order and exact rationals.

**H323-E22. A central point lies in `U(r)`.**
*Hypotheses:* `r > 0`, `|u| < r`, `|u1| <= |u|`, `|u2| <= |u|`, `|v| < r`,
`dist(phi, pi Z) < r`.
*Conclusion:* the point `(u1, u2, v, phi)` lies in `U(r)`.
*Step:* substitute the four bounds into the defining inequalities of `U(r)`.
*Route:* `show`; definition and substitution.

**H323-E23. The step of `phi` is below the gap.**
*Hypotheses:* `PI >= 3`, `a0 > 0`, `0 < p <= 1`, `c3 >= 0`, `0 <= v <= 1`, `0 <= r <= 1`,
`2 PI a0 (1 + c3) p^3 <= 1`.
*Conclusion:* `2 PI a0 p^3 (p^2 v + c3 p^3) <= 1` and `1 <= PI - 2r`.
*Step:* `p^2 v + c3 p^3 <= p^2 + c3 p^3 <= (1 + c3) p^2`; multiply by `2PI a0 p^3`; and
`PI - 2r >= 3 - 2 = 1`.
*Route:* `show`; child theorem `phi_step_is_below_the_gap`.

**H323-E24. The two neighborhoods are a gap apart.**
*Hypotheses:* `PI > 0`, `r >= 0`, `-r <= e1 <= r`, `-r <= e2 <= r`,
`dphi = k PI + e2 - e1`, `-(PI - 2r) < dphi < PI - 2r`, `r <= 1`.
*Conclusion:* `k PI < PI` and `k PI > -PI`.
*Step:* `kPI = dphi - e2 + e1 < (PI - 2r) + r + r = PI`, and likewise from below.
*Route:* `show`; child theorem `two_neighborhoods_are_a_gap_apart`.

**H323-E25. The integer gap is zero.**
*Hypotheses:* `k` is an integer, `PI > 0`, `-PI < k PI < PI`.
*Conclusion:* `k = 0`.
*Step:* divide by `PI > 0` to get `-1 < k < 1`; the only integer there is `0`.
*Route:* `show`; integer order (the integrality is a finiteness fact, not a real identity).

**H323-E26. One step stays in the same component.**
*Hypotheses:* `phi_n = j PI + e1`, `phi_{n+1} = j PI + e2`, `|e1| < r`, `|e2| < r`.
*Conclusion:* `phi_n` and `phi_{n+1}` lie in the same one of `U0(r)`, `Upi(r)`.
*Step:* substitute the same integer `j` into both; both phases lie in the `j`-th component.
*Route:* `show`; definition and substitution. This covers both `U0` and `Upi` (all `j`).

## 4. Dropped pieces, with reasons

- **D01. J1, the frame and definitions.** The conserved `E, L, p`, the plane of `A`, the unit
  vectors `f = (k - cm)/l`, `i = (m - ck)/l`, `l = sqrt(1-c^2)`, the orthonormal pair `i, g`,
  and hence `|b| = p^2 |(u1,u2)|`. A read join from notes 95 and 183; no program checks it.
  Ineligible. H323-E16 and H323-E19 take its exact scalar consequences as hypotheses.
- **D02. J2, the traverse and the wide traverse.** The hypothetical sequence with `p -> 0`,
  `zeta -> 0`, and for each small `d` a stretch with `-rho B/p^2` running from `6d` down to `d`
  and staying in `[d,6d]`. Read in note 184 sec 1, extracted by h313. A read join and a
  dynamical existence claim. Ineligible. Every row that uses the band takes `d <= b_n <= 6d` as
  a hypothesis.
- **D03. J3, the drift of `t`.** `|t_{n+1} - t_n| <= C1(d) p^7` for consecutive sections. A
  read join from note 184 sec 1 and note 183. Ineligible. H323-E06 and H323-E08, E09 take the
  telescoped consequences as hypotheses.
- **D04. J4, `t` against the binding.** `|t + rho B/p^2 - zeta| <= C2(d) p^2` at every section,
  and `-rho B/p^2` varies by at most `C4(d) p^4` over one revolution. Read joins from notes 183
  and 184. Ineligible. H323-E02 to E04 take these as hypotheses.
- **D05. J5, small eccentricity.** `|b| <= 50 d p^2` for the seven-unit window of leaf h311,
  and the comparison of the normal-form `u` with the physical one up to `C_u(d) p^4`. A read
  join from h311 with its own joins, plus a change-of-variables estimate. Ineligible. H323-E20
  takes `ub <= 50d + e` as its hypothesis; it does not prove the bound.
- **D06. J6, the rate law for `phi`.** `D0 phi = C - sigma p + O(p^3)` and the per-section step
  bound. A read join from note 183 and h331. Ineligible. H323-E23 takes the step formula and
  the smallness condition as hypotheses.
- **D07. J7, the band relation.** `1/|h|^2 = (p^2/K)(1 + O(p))` and
  `B = K^2(|A|^2 - 1)/(2|h|^2)`, hence `1 - |A|^2 <= (12d/(rho K))(1 + C_A p)`. A read join
  from note 95 and h313, with an asymptotic comparison. Ineligible. H323-E21 takes the exact
  inequality as its hypothesis.
- **D08. J8 and its uniformity.** The uniform conclusions `|c_n| <= delta`,
  `sin(alpha_n) <= delta`, `|v_n| <= delta` of H321, H322 and H331, over every wide traverse and
  every central section, with `m = ceil(K1(d) p^-5)`. These are the dynamical content, proved
  elsewhere conditional on their own joins; the uniformity over traverses is not rechecked by
  the child. Ineligible. H323-E15, E16, E17 take `|v| <= r/2` and `|sin alpha| <= r/2` as
  hypotheses.
- **D09. J9, the window budget.** The count that the alignment, `1/|c|` and h331 windows together
  need at most `K1(d) p^-5` sections on one side. A read count from notes 100 and 184 and h331,
  not rechecked. Ineligible. H323-E12 and E14 take `m <= 2 K1 p^-5` and the buffer-window
  comparison as hypotheses.
- **D10. Existence of `n1` and `n2`.** `n2` is the least index with `t_n <= 2d`, `n1` the
  greatest below it with `t_n >= 5d`. These are finite least/greatest-element selections on the
  finite section list: a finite-choice/completeness step, not a scalar implication. Ineligible.
  H323-E05 and E06 take the two selection properties as hypotheses; no row produces the indices.
- **D11. Finite telescoping and the finite induction for point 4.** The sums
  `t_0 - t_{n1} <= n1 g`, `t_{n2} - t_M <= (M - n2) g` and
  `t_{n1} - t_{n2} <= (n2 - n1) g`, and the chaining of H323-E26 over `n1 < n < n2`. These are
  finite induction over a variable-length list, not one scalar identity. Ineligible. The
  telescoped bounds are hypotheses of E06, E08, E09; the per-step same-component result is
  E26.
- **D12. Concavity of sine.** `sin(e) >= 2e/pi` on `[0, pi/2]`, used to turn `|sin phi| <= s`
  into `dist(phi, piZ) <= (pi/2)s`. This is a continuity/concavity fact about the sine function,
  external analysis and the cited chord argument; the child marks it as the single named
  `sorry` `the_sine_inequality_is_by_hand`. Ineligible. H323-E17 takes its scalar consequence
  `a <= PI s/2` as a hypothesis.
- **D13. Threshold and limit selections, and the diagonal sequence.** The runtime `d_U`, the
  constant list `C1, C2, C4, C_u, c3, K1, C_A, C_h`, the choice of `p*` as a minimum realizing
  R0-R7 and `|zeta| < d/16`, and the diagonal `d_j = d_U/j` with `p_{n(j)} -> 0`. These are
  Archimedean/limit facts and a quantifier order, not scalar algebra. Ineligible. H323-E01
  gives only that a finite minimum of positives is positive, conditional on the entries.
- **D14. Any route through A06, A15, or wave-integral composition.** No eligible row uses a
  definite integral, `FTC2`, a symbolic angle, a trigonometric parametrisation, or a phase
  average. The excluded rules play no part in the rows above.
- **D15. Numerical and float evidence.** The child uses no float run and no numerical
  certificate. The constants are symbolic. The only numeric comparisons in the rows are exact
  rationals (`93/16 > 29/5`, `19/16 < 6/5`, `202/500 = 0.404 < 0.41`, `4/10 < 1/2`, `30 - 1 =
  29`); none is a float.

## 5. Already machine-checked, not open obligations

The child's `.chem.py` already closes H323-E01, E06, E10, E15, E16, E17, E19, E20, E23 and E24
as the theorems `order_of_choices_is_consistent`, `step_count_from_total_change`,
`buffer_has_more_sections_than_any_window`, `v_is_inside_the_neighborhood`,
`sine_of_alignment_angle_bounds_sine_of_phi`, `sine_to_angle`,
`norm_of_u_is_norm_of_b_over_p_squared`,
`u_is_inside_the_neighborhood_when_d_is_chosen_after_the_radius`,
`phi_step_is_below_the_gap` and `two_neighborhoods_are_a_gap_apart`. The remaining eligible rows
(H323-E02, E03, E04, E05, E07, E08, E09, E11, E12, E13, E14, E18, E21, E22, E25, E26) are
elementary implications of the same kind, not yet written as programs. None is an open dynamical
claim. The one `sorry` in the child's chem file is the sine chord (D12).

## 6. What the eligible rows give, and what they do not

- They give the **scalar skeleton** of h323: the finite-minimum choice (E01); the band of `t`
  and the two endpoints (E02 to E04); the central band, count and nonemptiness (E05 to E07); the
  two buffer counts and the window budget (E08 to E14); the membership of `v`, `phi` and `u`
  (E15 to E20); the band of `|A|` (E21); the membership assembly (E22); the `phi` step, the gap,
  the integer-vanishing and the one-step same-component result (E23 to E26).
- They do **not** prove h323. The missing inputs are exactly the joins J1-J9 (D01 to D09), the
  two finite selections of `n1` and `n2` (D10), the finite telescoping and the induction for
  point 4 (D11), the sine chord (D12), and every threshold and limit choice (D13). No eligible
  row establishes that a real orbit has the band, that `n1` or `n2` exists, that the central
  portion is nonempty in an actual traverse, or that `sin phi` is small.
- **No strict closure.** No node is closed here. `h323` remains conditional on J1-J9, on the
  selections, and on the concavity of sine; the rows above are only the mechanical part,
  recorded so a reviewer can see exactly what is left.
