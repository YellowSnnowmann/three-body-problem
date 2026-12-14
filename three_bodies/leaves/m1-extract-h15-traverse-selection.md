# m1-extract-h15-traverse-selection: mechanical micro-ledger for child h15 under parent H1

**Scope.** Child **h15-traverse-selection** of the H1 subnode in
[`LEAF_B.md`](../../LEAF_B.md). The child is carried by
[`h15-traverse-selection.md`](h15-traverse-selection.md) and its program
[`h15-traverse-selection.chem.py`](h15-traverse-selection.chem.py). This is a
ledger, not a proof. It writes no chemlean program, edits no existing file, and
closes no node. h15 stays **OPEN**. Nothing here declares a strict closure.

**Sources, and read status.**

- Read in full: `h15-traverse-selection.md` (307 lines) and
  `h15-traverse-selection.chem.py` (218 lines).
- Read as the directly linked dependency ledgers needed for the blockers J3 and
  J6: the statement and join sections of
  [`h11-diameter-from-spin.md`](h11-diameter-from-spin.md) (its J1 to J3, which
  h15's J3 quotes) and
  [`h16-action-coordinate-identity.md`](h16-action-coordinate-identity.md) (its
  J1 to J6, which h15's J6 quotes), with
  [`h313-traverse-extraction.md`](h313-traverse-extraction.md) opened only to
  confirm that it names the same J1 to J6 and the constant `kappa_n`.
- Not read, not used: notes 95, 183, 184 at first hand (their content reaches
  this ledger only through the join text quoted in the three leaf files above),
  leaves h12, h14, and every source outside the worktree. No paper is imported.
- The chemical engine's constructs named below (`show`, `given`, `exact`,
  `lasts`) are the ones already used in the h15 program; no new rule is
  proposed.

**Method.** Every eligible row is one self-contained elementary implication. It
has exact hypotheses, one exact conclusion, and exactly one proof step, which is
finite polynomial algebra, an order comparison, a quotient/remainder division,
or a substitution. A scalar or geometric hypothesis is admitted only as the
exact antecedent of the implication. No desired conclusion is hidden as a
hypothesis, and no step assumes `A06`, `A15`, wave-integral composition, a cited
source, an unproved read-only join, external analysis, or numerical evidence.

**Legend.** CHECKED = the h15 program already proves the row in this exact
form, under the named theorem. CHECKABLE = the row is not a separate theorem
there but follows by the named current construct from the stated antecedents.
DROPPED = the piece is ineligible for one of the reasons listed in section 3.

## 0. The exact remaining claim

Fix the masses, the positive constant `b0`, and the notation of note 95 as
quoted in h15's J1: `f = -rho B/p^2`, `B = |V|^2/2 - K/R`,
`p = rho sqrt(K)/|L|`, `L = s + rho h`, `A = V x h/K - Y/R`, and
`t = (I-1)/p^2`. Suppose H1 fails, so that for `eta = p0 = 1/n` and `C0 = n`
there are safe prefixes `P_n` with `0 < p_n < 1/n`,
`|E_n + 1/2| <= p_n^2/n`, `f_n(0) >= b0`, and a time `s_n` with
`diam(s_n) > n/p_n^2` (h15 section 1).

The remaining claim of h15 is: for every `d` in `(0, b0/12]` there is `N(d)`
such that for all `n >= N(d)` the prefix `P_n` carries a traverse of `f` from
`6d` down to `d`, inside it a traverse of `t` from `5d` down to `2d`, on which
`d < f < 6d`, `0 < |A| < 1` and `|A| >= 1/2`, of length `t2 - t1 >= 5d/cap`
with `cap = C_f p_n^7`, together with the finite order facts that make every
long sub-piece contain a sample with a window on both sides. The empty regime
`b0 > rho K/2` is disposed of pointwise.

The pieces that state the flow, the identity `t = f + e`, the selection of
times, and the limits are not part of the eligible ledger (section 3).

## 1. Case coverage of the child's claim

Every case is assigned eligible rows or is entered in section 3. No case is
omitted.

| case | exact case | disposition |
| --- | --- | --- |
| C01 | Initial data in the non-empty regime `b0 <= rho K/2` | E05, E06, E08, E09, E10 |
| C02 | Initial data in the empty regime `b0 > rho K/2` | pointwise contradiction E07; the vacuity reading is dropped (D16) |
| C03 | The far point `s_n` of the sequence | E01, E02 |
| C04 | Diameter larger than `n/p_n^2` | E03 |
| C05 | Start of the `f`-traverse, `f(0) >= b0` | E04 |
| C06 | The band interior `d < f < 6d` | ceiling E05, floor E06, margin E09, E10 |
| C07 | Existence of the first and last traverse times | dropped (D07, D08) |
| C08 | Kepler ceiling on `f` | E05 |
| C09 | Spin floor near `rho K/2` | E06 |
| C10 | The condition `12 d < rho K` is redundant | E08 |
| C11 | `|A|` bounded away from zero on the band | E09, E10 |
| C12 | `|A| < 1` on the band | E11 |
| C13 | Outer radius floor and speed bound | E12, E13 |
| C14 | The tide bound `|grad_Y Psi| <= 256 c p^8` | final scalar step E14; the Taylor/homogeneity derivation dropped (D12, D13) |
| C15 | The rate `|df/dt| <= C_f p^7` | E15 |
| C16 | `f` falls no faster than its cap; traverse duration | E16, E17 |
| C17 | Action traverse endpoints `5d`, `2d`, middle in `(2d,5d)` | E19, E20 |
| C18 | Action traverse duration `> d/cap` | E18 |
| C19 | Windows inside a traverse | E21, E22; the physical-time window reading dropped (D19) |
| C20 | `t` defined and continuous on the band | dropped (D06) |
| C21 | Limits `p_n -> 0`, `zeta_n -> 0`, diagonal `d_k`, `n_k` | dropped (D09, D10, D11, D14) |
| C22 | Final assembly into H1's diameter bound | dropped (D20) |
| C23 | Equal inner masses, or the region outside the band | not h15's claim; outside this child (D20) |

## 2. Eligible obligations

**H15-E01. The kinetic term gives the upper bound on `f`.**
*Hypotheses:* `rho > 0`, `K > 0`, `R > 0`, `T >= 0`, `p2 > 0`,
`B = T - K/R`, `f = -rho B/p2`.
*Conclusion:* `f <= rho K/(R p2)`.
*Step:* `-B = K/R - T <= K/R`, then multiply by `rho/p2 > 0`.
*Route:* CHECKED, `kinetic_term_gives_the_upper_bound_on_f` (`show`, `given`).

**H15-E02. A large scaled radius puts `f` below `d`.**
*Hypotheses:* `rho > 0`, `K > 0`, `d > 0`, `M > 0`, `M d >= rho K`.
*Conclusion:* `rho K/M <= d`.
*Step:* divide `rho K <= M d` by `M > 0`.
*Route:* CHECKED, `large_scaled_radius_puts_f_below_d`.

**H15-E03. The diameter forces a large scaled radius.**
*Hypotheses:* `p2 > 0`, `r >= 0`, `r <= rm`, `D <= R + r`, `D p2 > n`,
`rm p2 <= 1`.
*Conclusion:* `R p2 > n - 1`.
*Step:* `D p2 <= (R+r) p2 <= R p2 + rm p2 <= R p2 + 1`, so
`R p2 > D p2 - 1 > n - 1`.
*Route:* CHECKED, `the_diameter_forces_a_large_scaled_radius`.

**H15-E04. The initial value is above the upper endpoint.**
*Hypotheses:* `d > 0`, `6d < b0`, `f0 >= b0`.
*Conclusion:* `f0 > 6d` and `6d > d`.
*Step:* chain `f0 >= b0 > 6d > d`.
*Route:* CHECKED, `initial_value_is_above_the_upper_endpoint`.

**H15-E05. The Kepler identity caps `f`.**
*Hypotheses:* `rho > 0`, `K > 0`, `h2 > 0`, `p2 > 0`, `A2 >= 0`,
`B = K^2 (A2 - 1)/(2 h2)`.
*Conclusion:* `-rho B/p2 <= rho K^2/(2 p2 h2)`.
*Step:* `-B = K^2 (1 - A2)/(2 h2) <= K^2/(2 h2)` from `A2 >= 0`, then multiply
by `rho/p2 > 0`.
*Route:* CHECKED, `kepler_identity_caps_f`.

**H15-E06. The spin floor caps `f` near `rho K/2`.**
*Hypotheses:* `rho > 0`, `K > 0`, `0 <= x < 1`, `P2 >= K (1 - x)^2`,
`2 f P2 <= rho K^2`.
*Conclusion:* `f (1 - x)^2 <= rho K/2`.
*Step:* if `f >= 0`, multiply `P2 >= K(1-x)^2` by `f` and chain
`2 f K (1-x)^2 <= 2 f P2 <= rho K^2`, then divide by `2K`; if `f < 0` the
left side is negative and the right side positive.
*Route:* CHECKED, `spin_floor_caps_f_near_half_rho_K` (the program's two
exhaustive branches).

**H15-E07. A start above half `rho K` is empty.**
*Hypotheses:* `rho > 0`, `K > 0`, `0 <= x < 1`,
`2 b0 (1 - x)^2 > rho K`, `2 f0 (1 - x)^2 <= rho K`.
*Conclusion:* `f0 < b0`.
*Step:* if `f0 >= b0` then `2 f0 (1-x)^2 >= 2 b0 (1-x)^2 > rho K`, against
`2 f0 (1-x)^2 <= rho K`; order comparison.
*Route:* CHECKED, `a_start_above_half_rho_K_is_empty_for_small_p`.

**H15-E08. `12 d < rho K` follows from `6 d < b0`.**
*Hypotheses:* `d > 0`, `6d < b0`, `2 b0 <= rho K`.
*Conclusion:* `12 d < rho K`.
*Step:* `12 d < 2 b0 <= rho K`.
*Route:* CHECKED, `twelve_d_below_rho_K_follows_from_six_d_below_b0`.

**H15-E09. The margin factor is below two.**
*Hypotheses:* `0 <= x <= 1/10`.
*Conclusion:* `(1 + x)^2 <= 2`.
*Step:* `(1+x)^2 <= (11/10)^2 = 121/100 < 2`; polynomial order.
*Route:* CHECKABLE (`show`).

**H15-E10. The outer eccentricity stays away from zero.**
*Hypotheses:* `rho > 0`, `K > 0`, `d > 0`, `f >= 0`, `f <= 6d`, `0 <= x <= 1/10`,
`0 <= P2 <= (1 + x)^2`, `12 d <= b0`, `2 b0 <= rho K`,
`A2 = 1 - 2 f P2/(rho K)`.
*Conclusion:* `A2 >= 1/4`.
*Step:* `12 d <= b0` and `2 b0 <= rho K` give `d <= rho K/24`; then
`2 f P2/(rho K) <= 12 d (1+x)^2/(rho K) <= (121/200) < 3/4`, so
`A2 >= 1 - 3/4 = 1/4`.
*Route:* CHECKED, `outer_eccentricity_stays_away_from_zero`.

**H15-E11. `|A|` is below one on the band.**
*Hypotheses:* `rho > 0`, `K > 0`, `f > 0`, `P2 > 0`,
`A2 = 1 - 2 f P2/(rho K)`.
*Conclusion:* `A2 < 1`.
*Step:* `2 f P2/(rho K) > 0`, so `A2 = 1 - (positive) < 1`; with the identity
`A2 >= 0` this is `|A| < 1`.
*Route:* CHECKABLE (`show`). The reading `A2 = |A|^2 >= 0` is dropped (D17).

**H15-E12. The outer radius has a floor.**
*Hypotheses:* `K > 0`, `p2 > 0`, `h2 > 0`, `R > 0`, `|A.N| <= 1`,
`1/R = K(1 + A.N)/h2`, `h2 >= K/(2 p2)`.
*Conclusion:* `R >= 1/(4 p2)`.
*Step:* `1/R <= 2K/h2 <= 4 p2` since `h2 >= K/(2p2)`; invert a positive
quantity.
*Route:* CHECKABLE (`show`).

**H15-E13. The outer speed is of order `p`.**
*Hypotheses:* `K > 0`, `R > 0`, `p2 > 0`, `B < 0`, `B = V2/2 - K/R`,
`R >= 1/(4 p2)`.
*Conclusion:* `V2 < 8 K p2`.
*Step:* `B < 0` gives `V2/2 < K/R`, so `V2 < 2K/R <= 8K p2`.
*Route:* CHECKABLE (`show`).

**H15-E14. The tide force is of order `p^8`.**
*Hypotheses:* `G >= 0`, `c >= 0`, `R > 0`, `p2 > 0`, `G R^4 <= c`,
`4 R p2 >= 1`.
*Conclusion:* `G <= 256 c p2^4`.
*Step:* `R >= 1/(4p2)` gives `R^4 >= 1/(256 p2^4)`, hence
`G <= c/R^4 <= 256 c p2^4`.
*Route:* CHECKED, `tide_force_is_order_p_to_the_eighth`.

**H15-E15. The rate of `f` is of order `p^7`.**
*Hypotheses:* `K > 0`, `c >= 0`, `p2 > 0`, `v >= 0`, `G >= 0`,
`v^2 <= 8 K p2`, `G <= 256 c p2^4`, `w p2 = v G`.
*Conclusion:* `w^2 <= 8 K (256 c)^2 p2^7`.
*Step:* `w^2 p2^2 = v^2 G^2 <= 8K p2 (256c)^2 p2^8 = 8K(256c)^2 p2^9`, then
divide by `p2^2 > 0`.
*Route:* CHECKED, `rate_of_f_is_order_p_to_the_seventh`.

**H15-E16. `f` falls no faster than its rate cap.**
*Hypotheses:* `f' = w`, `tau' = 1`, `|w| <= cap` at every moment.
*Conclusion:* `f(t) + cap tau(t) >= f(t1)` for all `t >= t1` (the quantity
never falls).
*Step:* one application of the machine-checked library rule `lasts`, with
`|w| <= cap` as its `throughout` clause.
*Route:* CHECKED, `f_falls_no_faster_than_its_rate_cap`.

**H15-E17. A traverse lasts at least `5d/cap`.**
*Hypotheses:* `d > 0`, `cap > 0`, `d + cap tau >= 6d`.
*Conclusion:* `tau >= 5d/cap`.
*Step:* `cap tau >= 5d`, divide by `cap > 0`.
*Route:* CHECKED, `a_traverse_lasts_at_least_five_d_over_the_cap`.

**H15-E18. The action traverse lasts longer than `d/cap`.**
*Hypotheses:* `d > 0`, `cap > 0`, `s1 < s2`, `f(s1) - f(s2) > d`,
`f(s1) - f(s2) <= cap (s2 - s1)`.
*Conclusion:* `s2 - s1 > d/cap`.
*Step:* `cap (s2 - s1) >= f(s1) - f(s2) > d`, divide by `cap > 0`.
*Route:* CHECKABLE (`show`; the rate hypothesis is supplied by E16).

**H15-E19. The action endpoints lie outside the middle band.**
*Hypotheses:* `d > 0`, `kap >= 0`, `kap < d`, `|e1| <= kap`, `|e2| <= kap`.
*Conclusion:* `6d + e1 > 5d` and `d + e2 < 2d`.
*Step:* `e1 >= -kap > -d` gives `6d + e1 > 5d`; `e2 <= kap < d` gives
`d + e2 < 2d`.
*Route:* CHECKED, `action_endpoints_lie_outside_the_middle_band`.

**H15-E20. The middle of the action traverse lies in the `f` band.**
*Hypotheses:* `d > 0`, `kap < d`, `|e| <= kap`, `t > 2d`, `t < 5d`, `f = t - e`.
*Conclusion:* `f > d` and `f < 6d`.
*Step:* `f = t - e > 2d - kap > d` and `f = t - e < 5d + kap < 6d`.
*Route:* CHECKED, `middle_of_the_action_traverse_lies_in_the_f_band`.

**H15-E21. A long sub-piece contains a point with a window on both sides.**
*Hypotheses:* `w >= 0`, `a <= b`, `b - a >= 2w`, `m = (a + b)/2`.
*Conclusion:* `m - a >= w` and `b - m >= w`.
*Step:* `m - a = b - m = (b - a)/2 >= w`.
*Route:* CHECKABLE (`show`).

**H15-E22. Every point has at least half the traverse on one side.**
*Hypotheses:* `t1 <= t <= t2`.
*Conclusion:* `2(t - t1) >= t2 - t1` or `2(t2 - t) >= t2 - t1`.
*Step:* if `2(t - t1) < t2 - t1` then
`2(t2 - t) = 2(t2 - t1) - 2(t - t1) > t2 - t1`; one exhaustive order split.
*Route:* CHECKABLE (`show` in the two cases, as in E06).

## 3. Dropped pieces and why each is ineligible

**D01 — J1, the definitions of note 95 and the outer Kepler identity.** That
`B = |V|^2/2 - K/R`, `A = V x h/K - Y/R`, `L = s + rho h`,
`B = K^2(|A|^2 - 1)/(2|h|^2)`, `f = -rho B/p^2`, `t = (I-1)/p^2`. Read-only
joins. Rows E05, E11, E12 start from these identities as hypotheses; no program
checks the identities themselves.

**D02 — J2, the safe prefix.** That a collision-free solution segment is
continuous, may be cut at any time and stays safe. Read-only join about the
flow. Used only to justify evaluating the scalar rows along it.

**D03 — J3, the bounds of leaf h11.** That `r <= r_max`, `|u| <= C1`,
`|s| <= S` on the whole prefix. Unproved read-only join, and h11 carries its own
hand joins (its J1 to J3). Used in E01 and E06.

**D04 — J4, Newton's equation.** That
`rho Y'' = -rho K Y/R^3 + grad_Y Psi` and hence
`|df/dt| = |V| |grad_Y Psi|/p^2`. ODE and read-only join; no finite step
checks a derivative identity. E15 starts only from `w p2 = v G`.

**D05 — J5, the geometry.** That the gaps are `|q|`, `|Y + beta q|`,
`|Y - alpha q|`, hence `diam <= R + r`. Read-only geometric join (norm triangle
inequality). E03 takes `D <= R + r` as an exact hypothesis.

**D06 — J6, the action identity.** That on the band `t = f + e` with
`|e| <= kappa_n`, `kappa_n -> 0`, and `t` continuous. Read-only join to h16 and
h313; h16 rests on the H21 black box of note 183. E19 and E20 take
`|e| <= kap` as an exact hypothesis.

**D07 — The traverse lemma of section 3.** The least and greatest elements of
closed bounded sets of reals, and the intermediate-value selection of `t1`,
`t2`. External analysis: completeness of the reals, which chemlean has no sets
for. The h15 program marks it `sorry` (`traverse_exists_from_intermediate_values`).

**D08 — The existence of the traverse times `t1, t2, s1, s2` and the strict
interior inequalities.** Continuity plus the intermediate value theorem applied
to `f` on `[0, s_n]` and to `t` on `[t1, t2]`. External analysis; no finite
step. Only the endpoint values `6d`, `d`, `5d`, `2d` and their order relations
are kept, in E04, E19 and E20.

**D09 — The negation and the sequence construction.** Choosing
`eta = p0 = 1/n`, `C0 = n`, the prefixes `P_n`, cutting at `s_n`, and the
limits `p_n -> 0`, `zeta_n -> 0`, `M_n -> infinity`. External analysis with
countable choice. Only the finite scalar consequences E01 to E08 survive.

**D10 — The limit `b0 <= rho K/2`.** From `f_n(0) >= b0` and
`f_n(0)(1-x_n)^2 <= rho K/2` with `x_n -> 0`. Uses a limit over the sequence;
external analysis. The finite contrapositive at a fixed `x` is E07; the limit
step is dropped.

**D11 — The diagonal choice of `d_k` and `n_k`.** That each error
`C_j(d_k) p_{n_k}^{r_j} < d_k` holds for all large `n`, that the admissible set
is cofinite, and that `d_k -> 0`. External analysis and choice. No finite step
is extracted.

**D12 — Taylor's formula with remainder and the homogeneity bound on the
tide.** That `grad_Y Psi` has canceling zeroth- and first-order terms,
`|D^2 F(x)| <= c3/|x|^4`, and
`|grad_Y Psi| <= 8 c3 gamma r^2/R^4`. Cited mathematical source (Taylor's
theorem) and external analysis; the constant `c3` is not computed. Only the
final scalar step E14 is eligible.

**D13 — The chain to `|grad_Y Psi| <= 256 c p^8` through `r <= r_max` and
`R >= 2 r_max`.** It composes the Taylor bound (D12) with the h11 bounds (D03);
both are excluded. Only the scalar finishing step E14 is kept.

**D14 — The Archimedean claim about window lengths.** That
`5d/(2 C_f p_n^7)` exceeds any fixed window (7 or 20 units) for `n >= N3(d)`.
A limit over the sequence; external analysis. E17 supplies the finite formula
only.

**D15 — Definitional identifications.** That `f` is the physical
`-rho B/p^2`, that `p = rho sqrt(K)/|L|`, and that `t = (I-1)/p^2` is the
action. Read-only joins; E01 to E22 never assert them.

**D16 — The vacuity implication.** From "no admissible start exists" to "H1
holds for that `b0`". A logical implication over the quantifiers of H1, not a
scalar step. E07 gives only the pointwise contradiction.

**D17 — The nonnegativity identity `A2 = |A|^2 >= 0`.** That the eccentricity
squared is a nonnegative real. Read-only geometric identity. E05 and E11 use
`A2 >= 0` only as an exact hypothesis; E11 concludes `A2 < 1`, and the reading
`0 <= A2` is this join, not a finite step.

**D18 — The comparison with h16's band.** That h16 uses the wider band
`d/2 <= f <= 12d`, the domain `[d/4, 24d]`, and `d < rho K/48`, hence the
diagonal choice `d_k < b0/24`. A cross-leaf read-only comparison, not part of
h15's own claim.

**D19 — The physical-time window inside a traverse.** That each point of the
traverse is the centre-side end of a safe window of positive physical length
lying in the traverse. Read-only join to the flow (J2) and to the action
identity (D06); E21 and E22 supply only the finite order arithmetic.

**D20 — Final assembly into H1.** That the diameter is bounded, the outside-
band and no-entry cases, the equal-mass case, and the deduction of `diam <= C0/p^2`.
Not a finite step of this child, and the outside-band and equal-mass regions are
outside h15's claim.

**D21 — Any numerical value.** Of `c3`, `C_f`, `kappa_n`, `delta_n`, or `M_n`.
None is computed in h15; a float run would be numerical evidence and is
ineligible.

**D22 — Any step using A06, A15, or a wave-integral composition.** h15's
sections contain none; this ledger imports none. If a later decomposition adds
such a step, it is ineligible by the same rule.

## 4. What this ledger does and does not do

- It gives 22 eligible elementary implications, 16 already CHECKED by the h15
  program and 6 CHECKABLE by `show`.
- It covers every case of the child's claim in section 1, with the boundary
  cases assigned to section 3.
- It does not select the traverse times (D07, D08), does not state any join
  (D01 to D06), does not take a limit (D09 to D14), and does not assemble H1
  (D20).
- It declares no strict closure. The child h15 remains OPEN, blocked by the
  unproved joins J1 to J6 and the `sorry` of section 3.
