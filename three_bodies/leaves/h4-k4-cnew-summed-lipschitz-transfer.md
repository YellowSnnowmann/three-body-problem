# h4-k4-cnew-summed-lipschitz-transfer

Lemma `h4-k4-cnew-summed-lipschitz-transfer`, core k4-cnew. Kind: reduction. Third attempt
(escalation). Program:
[h4-k4-cnew-summed-lipschitz-transfer.chem.py](h4-k4-cnew-summed-lipschitz-transfer.chem.py).
`uv run chemlean` on it: "not finished (25 theorems; resting 1 on sorry, 24 on assumptions)"; it
prints "Summed Lipschitz transfer: sizes, the crux and the obstruction checked; H4 traverse
checked." `uv run chemlean --sorries` lists exactly ten items -- S-avg, S-rem, S-shift, S-dir,
J23, OBSTRUCTION, H4-END, J-far, J-conj, J-A1w -- and nothing else. The 24 "on assumptions" are the
`given` hypotheses of the scalar theorems. `ruff format --check` passes; `ruff check` reports 20
E501 (long `sorry` strings), the same profile as the sibling `*-k4-cnew-*.chem.py` programs (the
final judge owns the full-repo checks). No float run.

This is the route the strategy names as the honest outcome of the per-circuit question: run H3 and H4
on the **summed (telescoping)** statement, which needs only the **Lipschitz (size)** content of the
rows. The obstruction found in round 3
([r3-k4-cnew-per-circuit-monotone](r3-k4-cnew-per-circuit-monotone.md) Part B,
[r3-k4-cnew-rows](r3-k4-cnew-rows.md) section 7) and **settled in round 4** by the siblings
[h4-k4-cnew-row4-v-completion](h4-k4-cnew-row4-v-completion.md) (the complete `p^5 v` coefficient is
`Theta`, nonzero) and [h4-k4-cnew-monotonicity-obstruction](h4-k4-cnew-monotonicity-obstruction.md)
(no region-wide per-circuit sign even from the refined row alone) is carried through, not hidden.

## Verdict

**proved-conditional**, and three steps beyond the second attempt:

1. **The obstruction is settled modulo the two conditional siblings, not "not excluded".** The
   second attempt wrote O-Theta (that `Theta != 0` at a band point) and O-rows (that no other
   `p^5 v` term cancels it) as unproved premises. This attempt takes O-Theta **as a theorem** (the
   program evaluates `Theta` at `X = 0, Y1 = 1/2` and shows it is `-gamma/(4 sqrt K) < 0`), and
   replaces O-rows by the sibling leaves' result: [row4-v-completion](h4-k4-cnew-row4-v-completion.md)
   computes the **complete** `p^5 v` coefficient and finds the three sources **reinforce** (the two
   `O_0` sources both give `+3 nu X Y1/16`, the boundary term `-nu Y1/4`); and
   [monotonicity-obstruction](h4-k4-cnew-monotonicity-obstruction.md) shows that the region-wide
   per-circuit sign fails from the refined row **(R) alone**, needing no `Theta`. So "no per-circuit
   monotone route" no longer rests on an unproved cancellation statement; it rests on the two
   siblings, which are themselves `proved-conditional` (row4-v-completion's joins J-note, J-drift,
   J-rows; monotonicity-obstruction's open reduction (R) and join J-rot). Those joins are the
   `OBSTRUCTION` entry below, not discharged here.
2. **The crux that makes the summed route decisive is proved here.** The obstruction is that on the
   a priori domain `|v| = O(1/p)` the row-4 term `p v Theta` is of order one, so it cannot be peeled
   off to expose `T` (the refined row fails). But the **size** of `D0 C*` is still `M1 p^4` with a
   constant `M1` **free of any bound `V`** of `|v|`: theorem
   `the_row_four_size_constant_is_independent_of_the_v_bound` shows that
   `D0 C* = p^4[T + p v Theta + R]`, `|T| <= Tmax`, `|Theta| <= Thmax`, `|R| <= K p`,
   `|p v| <= v0` gives `|D0 C*| <= (Tmax + v0 Thmax + K) p^4`. So h331's Lipschitz step runs with a
   fixed constant, and the barrier survives **whichever branch of the uniformity question is true**:
   `the_refined_row_implies_the_size_row` shows (R) is strictly stronger than the size row the
   summed route uses.
3. **The H4 piece is reduced to a cited join.** The second attempt carried J-xi and J-tide as separate
   sorries; the round-4 siblings now carry them
   ([xi-weighted-lie-series](h4-k4-cnew-xi-weighted-lie-series.md),
   [mean-tide-bound](h4-k4-cnew-mean-tide-bound.md)), and
   [traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md) assembles them into the one
   analytic input E-identity plus Claim T (the traverse, IVT only). This leaf cites that assembly as
   `H4-END`.

What is **not** shown is the list of named joins the parent transfers already carry: the five H3
transfer joins S-avg, S-rem, S-shift, S-dir, J23; the obstruction join OBSTRUCTION (into the two
conditional round-4 siblings); the H4 join H4-END (into the conditional traverse-end-energy-tests);
the hypothesis J-far; and the two **open reductions** J-conj (= H64/G6c) and J-A1w (the `d`-uniform
weighted A1 neighbourhood of H44, which the H3 transfer does **not** deliver for every admitted `d`).
Strict closure fails on J-conj and J-A1w and on the read joins; conditional progress is not closure.
This leaf proves no dynamics; it shows that the dynamics that **is** in the tree suffices, and that,
within the monotone-vs-summed dichotomy, the summed route is the **only** one, the per-circuit-monotone
route being impossible modulo the two conditional siblings cited under `OBSTRUCTION`.

**Correction to the second attempt.** Its section 6 claimed that the two size rows `(S1)`, `(S2)`
"deliver" the A1 neighbourhood owed to H3. That is wrong: `(S1)`, `(S2)` bound the slow mismatch `v`,
not the fast row `(u1, u2)`. The `d`-uniform weighted A1 neighbourhood is a separate H3 obligation,
an **open reduction** (`J-A1w`; [transfer-two-ends](h4-k4-cnew-transfer-two-ends.md) section 5). This
attempt states it as such.

## Sources, with read status

**Read in full this session, and relied on.**

- [r3-k4-cnew-h3-transfer](r3-k4-cnew-h3-transfer.md) and its program. The H33 transfer to `C*`;
  its five sorries S-avg, S-rem, S-shift, S-dir, J23; sections 4 and 5 (H33new by sizes, H33old by
  the `O(p^5)` shift).
- [r3-k4-cnew-per-circuit-monotone](r3-k4-cnew-per-circuit-monotone.md) and its program. Part B (the
  contrast for `v_old`); section 3 (the telescoping `sum_j p^2 J_j = O(p^5)`).
- [r3-k4-cnew-rows](r3-k4-cnew-rows.md) section 7 (the frame factor `kappa`, the term `p v Theta`).
- [r3-k4-cnew-section-shift](r3-k4-cnew-section-shift.md) (5.1), (6.1), section 7.
- [r3-k4-cnew-h4-pullback](r3-k4-cnew-h4-pullback.md) route B, its two-end energy pullback.
- [r3-k4-cnew-definition](r3-k4-cnew-definition.md) (`C*`, `C_new = C* + R`, condition S-H, `L o Phi = L`).
- [h4-k4-cnew-row4-v-completion](h4-k4-cnew-row4-v-completion.md) verdict and sections 1 to 4 (the
  complete `p^5 v` coefficient `Theta`, nonzero, no cancellation).
- [h4-k4-cnew-monotonicity-obstruction](h4-k4-cnew-monotonicity-obstruction.md) verdict and sections
  1 to 6 (both signs on the caps from (R) alone; the orbit-level failure).
- [h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md) verdict and sections
  1 to 5 (E-identity; the two tests; Claim T).
- [h4-k4-cnew-transfer-two-ends](h4-k4-cnew-transfer-two-ends.md) section 5 (the A1 blocking step) and
  section 6 (no physical shift meets the `p^M` tube).
- [h331-spin-mismatch-vanishes](h331-spin-mismatch-vanishes.md) (the theory the summed route is);
  [h332-section-rates](h332-section-rates.md) (C1, C2; constants not uniform in `d`);
  [h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md) (Claim T, the barrier);
  [H-ROUND3.md](H-ROUND3.md) section k4, [H-ROUND2.md](H-ROUND2.md) G5, [H-README.md](H-README.md),
  [LEAF_B.md](../../LEAF_B.md) sections H/H6/H7.
- Notes [183](../notes/183-b-polar-torque.md) sections 1 to 4, [184](../notes/184-b-polar-band.md)
  sections 1, 2, 5, [185](../notes/185-b-shrinking-band.md) sections 1 to 6: the parts the cited
  leaves read.

**Quoted, not re-derived this session:** the round-4 siblings' own inputs (their joins J-note,
J-drift, J-rows of row4-v-completion; J-rot of monotonicity-obstruction; E-identity of
traverse-end-energy-tests; the `d`-uniform A1 argument of transfer-two-ends). Nothing here rests on
an outside paper. No float run; every checked number is an exact rational or an integer power of `p`.

## Joins made by reading (no program checks these)

Each is a named `sorry` in the program. `D0` is the section increment divided by `Delta = 2 pi a0 p^3`;
`s = p^2 tau`; `P = pi`, `sk = sqrt K`.

- **S-avg.** h332 J1 to J5 are statements in the coordinates of normal form (1) of note 183, so
  h332 C1, C2 hold for `C*` and `phi_new` on `theta_new = 0` sections, with h332's `M1, M2`, at
  fixed `d` (h3-transfer section 2; h332 sections 1, 3, 5).
- **S-rem.** `C_new = C* + R` with `||R||_{C^k} <= K_R p^12` on the band (definition leaf (4.2),
  condition S-H, its sorry S-H). Only the power `p^12` enters; any `|R| = o(p^3)` would do.
- **S-shift.** At the sections `C_old - C_new = (3 nu sqrt K/8) W^3 p^7 cos 2 lam (1 + O(p)) + O(p^8)`,
  so `|v_old - v_new| <= M p^5` (section-shift (5.1), (6.1); its sorries S-torque, S-ripple, S-other,
  S-spin, S-cross). Only `|C_old - C_new| = o(p^3)` at sections is used.
- **S-dir.** The change of coordinates moves `c`, `|b|`, `I`, `phi` by `O_d(p^6)` at sections (note
  184 section 2, one sentence, no proof); only `O(p^2)` in `c` and `o(1)` in `phi` is used.
- **J23.** h331 J2 (`c = O(p)`) and J3 (`phi` within `eps` of `pi Z` at every section of the window),
  in physical coordinates as note 184 argues them. The obstruction shows J23 is essential and not a
  size statement.
- **OBSTRUCTION.** The complete `p^5 v` coefficient of `D0 C*` is `Theta = (2 gamma/sqrt K)(3X/8 -
  1/4) Y1`, nonzero, with no cancelling source (row4-v-completion, its joins J-note, J-drift, J-rows);
  and given the refined row (R) alone, `D0 v*` takes both signs on the window (monotonicity-obstruction,
  no `Theta` needed). Hence the per-circuit-monotone route is impossible on the a priori domain and the
  summed route is the only one.
- **H4-END.** The two-end energy tests of traverse-end-energy-tests (its single analytic input
  E-identity, whose `J-xi` and `J-tide` are carried by xi-weighted-lie-series and mean-tide-bound),
  plus the intermediate value theorem for Claim T.
- **J-far.** The contradiction hypothesis supplies a physical point with `rho K xi_ph <= d`,
  `xi_ph = 1/(p^2 R_phys)`. For fixed `d` this is note 184 section 1; for `d = p^s` it is the stronger
  `R p^2 >= rho K p^{-s}`, a hypothesis, not a cost.
- **J-conj.** H41 to H44 and the H5 contradiction hold for the image orbit in the new coordinates on
  the band `[2d, 5d]` of the centred `t` (H64, G6c). **Open reduction**, the largest piece.
- **J-A1w.** The weighted A1 neighbourhood of H44 delivered by H3 for every admitted `d`, not merely
  fixed `d` (transfer-two-ends section 5). **Open reduction**: h332's constants are not `d`-uniform,
  and the weight/coupling product condition of h44 is unshown.

## 1. The statement

Setting of note 183. `C*` is the formula `C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)` in the coordinates
of (1); `C_new = C* + R`; `v_new = (C_new - sigma p)/p^2`, `v_old = (C_old - sigma p)/p^2`;
`phi_new = arg(X + i Y1)` in the same coordinates. `B(d, V)`: `0 < d <= |A| <= 1 - d`, `|b| <= K p^2`,
`|v_new| <= V`, `0 < p <= p0(d, V)`. Sections `theta_new = 0` for new quantities.

**The two size rows.** On `B(d, V)`, at the sections of the true flow in coordinates (1):

    (Row-C)    |D0 C*| <= M1 p^4,
    (Row-phi)  |D0 phi_new - (C* - sigma p)| <= M2 p^3,

with `M1, M2` functions of `(M, eps(d), nu, gamma, K)` (h332 C1, C2, via S-avg), at fixed `d`.

**The summed shift.** At the sections, by S-shift, `|v_old - v_new| <= M p^5`; equivalently, writing
`p^2 J_n` for the extra per-circuit rate of `v_old` over `v_new`, the accumulated change over a run of
`N` circuits is `Delta sum_n p^2 J_n = (v_old - v_new)(N) - (v_old - v_new)(0) = O(p^5)`, the
"`sum_j p^2 J_j = O(p^5)` in `v`" of the task.

**Lemma S (summed transfer).** Assume S-avg, S-rem, S-shift, S-dir, J23 for the H33 part and H4-END,
J-far for the H4 part. Fix `M, eps, d`; let `M1, M2, p0` be h332's constants and `eta > 0`. Put
`M' = M1 + eta`, `c1' = M2 + 3 eta`, `lambda > 0`. For `p <= p1(d, eta)` in `B(d, V)`:

- **(S1) H33new.** If `eps + Kf p^6 <= M' lambda^2/16`, `p <= M' lambda/(4 c1')` and J23 holds on a
  window of `s`-length `>= lambda`, then at every section of the window
  `v_new^2 <= 8 M' eps + 2 M' c1' lambda p`.
- **(S2) H33old.** At every section of such a window, `v_old^2 <= 8 M' eps + 2 M' (c1' + eta) lambda p`.
- **(S3) H4 traverse.** Let a safe prefix start with `-rho B_phys >= rho b0 p^2` and later reach a
  physical point with `rho K xi_ph <= d`, `xi_ph = 1/(p^2 R_phys)` (J-far). Then for `p <= p_1`
  (masses and `b0` only) and every `d` in `(0, d0]`, `d0 = rho b0/14`, the image orbit traverses
  `[2d, 5d]` in the centred `t`.

None of (S1), (S2), (S3) uses per-circuit monotonicity or the sign of `D0 C`.

**The three absorptions into `c1' = M2 + 3 eta`.** One `eta` for `R` in the `phi` row (the `C` row's
`R` is absorbed in `M' = M1 + eta`), one for the alignment shift `eps -> eps + Kf p^6`, one for the
one-section granularity loss. Each is a threshold on `p` alone; the program checks them
(`the_alignment_shift_is_absorbed_and_case_B_needs_the_thresholds`,
`the_granularity_loss_is_absorbed_into_the_window_eta`).

## 2. The obstruction, now settled

The refined row, needed by the per-circuit route
([r3-k4-cnew-per-circuit-monotone](r3-k4-cnew-per-circuit-monotone.md) Part A), is

    (R)   |D0 v_new - p^2 Lambda X Y1| <= M_r p^3,   Lambda > 0.

**Fact (a): the coefficient is complete and nonzero.** By
[row4-v-completion](h4-k4-cnew-row4-v-completion.md), differentiating the `p^4` coefficient `P` in
`c`,

    D0 C* = p^4 [T + p (v Theta + R_1) + O(p^2)],     Theta = (2 gamma/sqrt K)(3X/8 - 1/4) Y1,

with `R_1` independent of `v`, and `Theta` not identically zero. The program proves the nonvanishing
directly: `Theta_is_nonzero_at_an_explicit_band_point` evaluates `Theta` at `X = 0, Y1 = 1/2` and
returns `-gamma/(4 sqrt K) < 0`. (The completeness side -- that no other `p^5 v` source cancels
`Theta` -- is the sibling's join, not proved here.)

**Fact (b): on the a priori domain the refined row fails.** `D0 v* = D0 C*/p^2`, so
`D0 v* - p^2 Lambda X Y1 = p^2[p v Theta + (T - Lambda X Y1) + p R_1 + ...]`. On the a priori domain
`|v| = O(1/p)` (from `c = O(p)`, h331 step (a)) put `v0 = p v`, a fixed nonzero value where
`Theta != 0`. Then the leading deviation is `p^2 v0 Theta`, of order `p^2` with a nonzero coefficient,
so (R) fails for **every** fixed `M_r` (program:
`the_refined_row_fails_on_the_v_unbounded_domain`). The **size** row survives: its constant absorbs
`|v0 Theta|` (Fact (c) below).

**Fact (c): the size row's constant is free of the bound `V`.** This is the crux, and it is what makes
the summed route decisive rather than merely convenient. Write `D0 C* = p^4[T + p v Theta + R]`. The
bracket remainder below the `p v Theta` level is `R = p R_1 + O(p^2)`, hence `|R| <= K p` uniformly in
`v`: Fact (a) writes `D0 C* = p^4[T + p(v Theta + R_1) + O(p^2)]` with `R_1` free of `v`, and
[r3-k4-cnew-rows](r3-k4-cnew-rows.md) section 7 gives the same bracket as `T + p v Theta + O(p)`.
Recall the a priori `|p v| <= v0`. Then

    |D0 C*| <= (Tmax + v0 Thmax + K) p^4,   Tmax = sup|T|, Thmax = sup|Theta|,

a constant **free of the unknown bound `V` of `|v|`** (program:
`the_row_four_size_constant_is_independent_of_the_v_bound`); the `K p` remainder costs `K p^5 <= K p^4`
for `p <= 1`, so the constant is the same `K` as for a `K p^2` remainder. So h331's Lipschitz step,
which needs a constant independent of `v`, is available on the whole a priori domain, not only on
`B(d, V)` with `V` fixed in advance. And (R) is strictly stronger: `the_refined_row_implies_the_size_row`
shows (R) gives the size row with constant `ra + M_r p`.

**Fact (d): no region-wide per-circuit sign, from (R) alone.**
[monotonicity-obstruction](h4-k4-cnew-monotonicity-obstruction.md) proves that given (R) the increment
`D0 v*` is positive on the cap `{M_r p < Lambda X Y1 < 2 M_r p}` and negative on
`{-2 M_r p < Lambda X Y1 < -M_r p}`, and that a rotating orbit of the reduced slow field visits both
caps. So there is no region-wide (and, on the strips, no orbit-level) per-circuit monotone `v*`. **This
uses only (R), not `Theta`.**

**Consequences for the parent.** (i) The per-circuit-monotone route (needing (R) uniform in `v`) is
**impossible** on the a priori domain -- Fact (b); and even granting (R) it forces no region-wide sign
-- Fact (d). (ii) The summed route is therefore the **only** route, and by Fact (c) it is decisive:
the size row's constant is fixed, so (S1) applies. (iii) Nothing is weakened: `(Row-C)` and
`(Row-phi)` are weaker than `(R)` and give the same conclusion.

**The size rows alone do not imply H33 (J23 is essential).** Take `v_n = V0/p` constant. Then
`D0 v = 0`, so `|D0 C| = p^2|D0 v| = 0 <= M1 p^4` and `D0 phi = p^2 v` exactly, so both size rows hold
(program: `the_constant_v_model_satisfies_both_size_rows`), yet `phi` travels `N Delta p V0 = lambda V0/p`,
unbounded (program: `the_constant_v_model_has_unbounded_phi_travel`). So J23 (alignment) is a logically
independent dynamical input, common to both routes; the summed route still needs it.

## 3. Proof of (S1): H33new from the sizes only

This is h331 sections 2 to 4 with `C = C_new`, `phi = phi_new`, read through h3-transfer section 4.
Reproduced to mark every step as size-only.

**(a) `|v_new| = O(1/p)`.** The exact algebra `C = c S + (S^2 - 1)/(2 rho H)` (h332 (I2)) holds in
the new coordinates for `C*`, `c_new`, `S_new` because `L o Phi = L`. With `c_new = O(p)` (S-dir, J23)
it gives `C* = O(p)`, and `C_new = C* + R`, `|R| <= K_R p^12`. No row of `D0` is used.

**(b) Lipschitz.** `v_{n+1} - v_n = Delta D0 C_new / p^2`, so by (Row-C) and S-rem
`|v_{n+1} - v_n| <= M' p^2 Delta`; summing, `|v_{n+m} - v_n| <= M' (s_{n+m} - s_n)`: `D0 v_new` is
**Lipschitz in `s`** with constant `M'`. Uses `|D0 C*| <= M1 p^4` and nothing else (program:
`the_lipschitz_step_of_v_uses_only_the_size_of_D0C`). By Fact (c) the constant is free of `v`.

**(c) The `phi` slope.** `phi_{n+m} - phi_n = sum Delta (p^2 v_j) + E` with
`|E| <= (M2 + eta) p (s_{n+m} - s_n)` by (Row-phi) and S-rem (program: `the_phi_slope_uses_only_the_size`).
Size only.

**The lift.** One step is `|phi_{n+1} - phi_n| <= Delta (p^2 |v| + (M2 + eta) p^3) = O(p^4)` by (a),
far less than `pi - 2 eps'`, so the reading of the increment in `(-pi, pi]` is unambiguous (h331
section 3). Size only.

**Alignment in new coordinates.** J23 is physical: `|phi_old - j pi| <= eps`. By S-dir
`|phi_new - phi_old| <= Kf p^6`, so `|phi_new - j pi| <= eps + Kf p^6 =: eps'`; the travel on any
sub-window is at most `2 eps'`. Only `Kf p^6 -> 0` is used.

**The window argument (h331 section 4), size-only.** Take a section and put `V = |v_new| > 0`. One
side of it has `s`-length `>= lam = lambda/2` (for every section of a window of length `>= lambda`; a
section is `>= lambda/2` from at least one end). On `[s_0, s_0 + l]`, `l = min(lam, V/(2M'))`, the
Lipschitz bound (b) gives `|v_new| >= V/2` and `v_new` keeps the sign of `v_new(s_0)`; then (c) and
the lift give

    travel of phi  >=  l V/2 - c1 p lam,     and  travel <= 2 eps'.        (*)

Case A: `V <= 2 M' lam`. Then `l = V/(2M')` and (*) reads `V^2/(4M') - c1 p lam <= 2 eps'`, i.e.
`V^2 <= 8 M' eps' + 4 M' c1 lam p`, with `c1 = M2 + eta` the phi-error constant of (c). Substituting
`eps' = eps + Kf p^6` and absorbing the shift once `2 Kf p^5 <= eta lam` gives
`V^2 <= 8 M' eps + 4 M' (c1 + eta) lam p`; the one-section loss of the granularity remark adds
`2 M' V p^2 Delta <= 2 M' eta lambda p` once `M' p Delta <= eta`, so with `lam = lambda/2`,
`V^2 <= 8 M' eps + 2 M' (M2 + 3 eta) lambda p`. (Program: `window_case_A_from_sizes_only`,
`the_alignment_shift_is_absorbed_and_case_B_needs_the_thresholds`,
`the_granularity_loss_is_absorbed_into_the_window_eta`.)

Case B: `V > 2 M' lam`. Then `l = lam` and (*) reads `lam V/2 - c1 p lam <= 2 eps'`. With
`eps' <= M' lam^2/4` and `c1' p <= M' lam/2` this forces `lam V/2 - c1 p lam > 2 eps'`, a
contradiction. (Program: `window_case_B_travel_strictly_exceeds_the_window`.) So Case B does not occur.

**Granularity.** Sections are `p^2 Delta` apart in `s`, so the sums in (c) and (*) lose at most one
section: the travel is at least `(V/2)(l - p^2 Delta) - c1 p lam`. When `l >= p^2 Delta` the loss is
one section, absorbed by the extra `eta` above. When `l < p^2 Delta` there is no full section on that
side, but then `V < 2 M' p^2 Delta`, so `V^2 < 4 M'^2 p^4 Delta^2`, below `8 M' eps + 4 M' c1 lam p`
once `M' p^3 Delta^2 <= c1 lam` (a bound on `p` alone). (Program:
`the_granularity_loss_is_one_section_and_harmless`, `the_small_l_case_is_below_any_fixed_bound`.)

In `lambda`: `eps + Kf p^6 <= M' lambda^2/16` and `p <= M' lambda/(4 c1')`. This is (S1). Every step
uses an **absolute value** of a row; none uses a sign or a named leading term.

## 4. Proof of (S2): H33old via the summed shift

At a physical section, by S-shift, `|v_old - v_new| <= M p^5` with `v_new` at the partner section.
From (S1), `v_new^2 <= B`, so `|v_new| <= b0 = sqrt B`; then

    v_old^2 <= B + 2 b0 M p^5 + M^2 p^10 <= B + 2 M' eta lambda p

once `p^4 (2 b0 M + M^2 p^5) <= 2 M' eta lambda` (program: `the_window_bound_transfers_to_v_old`,
`the_transfer_costs_one_eta_of_the_window`). So h331's claim for the physical `v` keeps its form, with
`c1` replaced by `c1' + eta`.

**Why summed, not per circuit.** (Shift) is used only through the size `M p^5` at the two ends of the
window; the total shift over the window is the difference of the end values, not `N` times a
per-circuit error. Concretely, the per-circuit rate difference `p^2 J_n = D0 v_old - D0 v_new + O(p^3)`
becomes the increment `Delta p^2 J_n = (v_old - v_new)(n+1) - (v_old - v_new)(n)`, and

    sum_n [(v_old - v_new)(n+1) - (v_old - v_new)(n)] = (v_old - v_new)(N) - (v_old - v_new)(0)

has right side `O(p^5)` because each term is `O(p^5)` at the sections. So the `O(p^3)` errors do not
accumulate: the shift telescopes (program: `the_section_shift_telescopes_over_any_run`,
`the_summed_shift_does_not_accumulate`).

**No monotonicity is used.** (S1) is an absolute bound on `v_new`; (Shift) is an absolute bound on the
difference. The per-circuit-monotone obstruction (section 2) is about exactly the sign not used here.

## 5. Proof of (S3): the H4 traverse, two ends only

This is h4-pullback sections 2 to 4, with the exact case-by-case computation of
[traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md), now the join H4-END (its input
E-identity, itself resting on xi-weighted-lie-series and mean-tide-bound). Reproduced to mark it
size-only and monotonicity-free.

**(i) The energy identity (exact).** In the new coordinates `E = -1/(2 I^2) + rho B + U + F`,
`U = -<Psi> + O(p^12 xi^3)`, `F = O(exp(-b0/p^3) xi^3)` (note 185 (1)). The physical outer energy at
the same moment is `B_phys = B(Phi(z)) = B(z) + beta`. With `D = [-1/(2 I^2) - E]/p^2`,

    D = -rho B_phys/p^2 + rho beta/p^2 + <Psi>/p^2 - (O(p^12 xi^3) + F)/p^2,     (5.1)

an exact rearrangement (program: `energy_identity_links_new_t_and_physical_B`). No `||Phi - id||`
enters, only `beta`; `rho beta/p^2 = O(p^7 xi^4)` (J-xi), so

    |D - (-rho B_phys/p^2)| <= A xi^3,   A = C p^4,   C from the masses only.     (5.2)

With the centred action `t = (I - I_inf)/p^2`, `D = g t`, `3/4 <= g <= 5/4` (program:
`centred_D_is_t_times_a_factor_near_one`, which checks the identity and the four corners of
`[1-e, 1+e]^2`; that the corners are the extremes is read from `g` decreasing in each variable).

**(ii) The two endpoint tests.** Let `xi_ph = 1/(p^2 R_phys)`.

- **(L) low end.** Take a physical point with `rho K xi_ph <= d` (J-far). There
  `-rho B_phys/p^2 <= rho K xi_ph <= d`; the new `xi <= 2 xi_ph`. If `A xi^2 <= rho K/4` (a bound on
  `p` free of `d`), then `A xi^3 <= d/2`, `D <= 3d/2` and `t <= 2d` (program:
  `low_end_hit_test_at_a_remote_point`).
- **(H) high end.** At the start `-rho B_phys >= rho b0 p^2`, `b0` fixed. If `A xi_max^3 <= rho b0/2`
  (free of `d`) and `14 d <= rho b0` (i.e. `d <= d0`), then `D >= 7d` and `t >= 5d` (program:
  `high_end_hit_test_at_the_start`).

Both thresholds are on `p` and the masses only, **free of `d`** (program:
`the_endpoint_thresholds_are_free_of_d`): they put no ceiling on `s = log d/log p`.

**(iii) The traverse.** `t` is continuous along the image orbit (`Phi` is a diffeomorphism on its
domain, J-xi). With `t >= 5d` at one time and `t <= 2d` at another, the intermediate value theorem
gives two times with `t = 5d` then `t = 2d` and `2d < t < 5d` between; the band is nonempty,
`2d < 5d` (program: `the_two_end_tests_straddle_the_band`). Claim T, proved in words in
traverse-end-energy-tests section 5; the program lists it in H4-END. So the image orbit traverses
`[2d, 5d]` in the centred `t`.

No step here uses a monotone `v`, a sign of `D0 C`, or a comparison of a physical quantity with the
`p^M` tube. The physical orbit enters H4/H5 at the two traverse ends only, through (5.1), whose error
`A xi^3` is small exactly where (L) is tested (`xi` of order `d`) and at the start (H).

## 6. The barrier argument survives

Assemble. Run H41 to H44 and H5 in the new coordinates on the image orbit `z(t) = Phi^-1(x(t))`, an
exact orbit of the transformed Hamiltonian. Read from note 184 sections 1 and 5 and from h44/h5:

- **H3's local input (class A).** The L4 rates used by H64's S3 and the `v`-strength of H3 are the
  two size rows (Row-C), (Row-phi); (S1), (S2) deliver them **at fixed `d`**, with a `v`-independent
  constant by Fact (c). They are stated with `M1`, `M2` functions of `eps(d)`, not `d`-uniformly; the
  `d = p^s` extension is carried under J-A1w, below. No sign is needed. (What the size rows do **not**
  deliver is the **fast** `(u1, u2)` neighbourhood A1; that is J-A1w, a separate open H3 obligation --
  the second attempt's conflation of the two is corrected here.)
- **H44/H5.** The `p^M` tube, the zero-threshold shadow and the crossing contradiction are statements
  about the image orbit in the new coordinates (J-conj). The traverse (S3) feeds them: a graph orbit
  that starts above `5d` and ends below `2d` contradicts the invariant circle (h5 section 3).
- **Conclusion.** A safe prefix that starts with `-rho B_phys >= rho b0 p^2` and later reaches
  `p^2 R_phys >= rho K/d` cannot exist, for `p <= p_1` and every `d in (0, d0]`, whenever J-conj
  holds at that `d` and the A1 input (J-A1w) is available.

**Where the obstruction would have mattered, and does not.** The monotone route (per-circuit-monotone)
would have used the **sign** of `D0 v_new` from the refined row `(R)`. Section 2 shows that route is
impossible: `(R)` fails on the a priori domain (Fact (b)), and even granting `(R)` the caps carry both
signs (Fact (d)). The route here never asks for a sign: it uses (Row-C) as an absolute bound with a
fixed constant (Fact (c), section 3), the shift as an absolute bound (section 4), and the traverse as
an IVT statement about a continuous function (section 5). So the barriers of H3 and H4 stand with the
obstruction in place, and the barrier's **survival does not depend on the answer to the row-4
uniformity question** -- that is the decisive point: `(Row-C)` holds with a fixed constant whether or
not `(R)` does. This is the "strengthens nothing" of the strategy.

## 7. What remains (strictly smaller statements)

1. **S-avg.** Confirm h332 J1 to J5 are read in the coordinates of (1). h3-transfer section 2 shows the
   alternative reading contradicts the section-shift leaf, so only the J2-for-mean-potential
   confirmation remains.
2. **S-rem.** `||R||_{C^k} <= K_R p^12` (definition leaf (4.2), condition S-H). Any `|R| = o(p^3)` would do.
3. **S-shift.** Section-shift (5.1), its five sorries. Only `|v_old - v_new| = O(p^5)` at sections is used.
4. **S-dir.** `|c_new - c_old| = O(p^2)` and `|phi_new - phi_old| = o(1)` at sections. Note 184 claims
   `O_d(p^6)` without proof.
5. **J23.** As in h331: hand arguments of note 184 section 2 (and note 185 section 5 for H64).
6. **OBSTRUCTION.** Its two halves are the round-4 siblings: the completeness of `Theta`
   (row4-v-completion, its joins J-note, J-drift, J-rows) and the no-region-wide-sign
   (monotonicity-obstruction). Neither is closed; both are `proved-conditional`.
7. **H4-END.** The traverse-end-energy-tests assembly; its analytic input E-identity is itself
   conditional (J-xi via xi-weighted-lie-series; J-tide via mean-tide-bound, proved with hand steps).
8. **J-far, IVT.** A hypothesis and a textbook theorem; neither is a cost.
9. **J-conj.** H41 to H44 and the H5 contradiction in the new coordinates, with `d = p^s` (H64/G6c).
   **Open reduction**, the largest piece.
10. **J-A1w.** The `d`-uniform weighted A1 neighbourhood (transfer-two-ends section 5). **Open
    reduction**: needs either a `d`-uniform bound on h332's `M1, M2`, or a return-map statement in the
    unweighted norm removing the weight.

## Unshown steps, named

- The program's `sorry` list: S-avg, S-rem, S-shift, S-dir, J23, OBSTRUCTION, H4-END, J-far, J-conj,
  J-A1w. Run `uv run chemlean --sorries three_bodies/leaves/h4-k4-cnew-summed-lipschitz-transfer.chem.py`:
  it lists exactly these ten.
- Hand joins: the same ten, plus the reading (sections 3 to 5) that no step uses a sign, and the
  corner-extremum read of section 5.
- Not done: no float run. No number in this file is a float result. `general_theorem.chem.py` was not
  run for `--sorries`: this leaf edits no file that program imports.

## Checks

`uv run chemlean three_bodies/leaves/h4-k4-cnew-summed-lipschitz-transfer.chem.py`: 25 theorems, 1
resting on sorry (the assembled theorem, with 10 named sorries), 24 resting on assumptions; prints
"Summed Lipschitz transfer: sizes, the crux and the obstruction checked; H4 traverse checked."
`--sorries` lists exactly S-avg, S-rem, S-shift, S-dir, J23, OBSTRUCTION, H4-END, J-far, J-conj and
J-A1w. All 24 scalar theorems pass. `ruff format --check` passes on the program; `ruff check` reports
20 E501 long lines in the `sorry` strings, matching the sibling `*-k4-cnew-*.chem.py` programs (the
final judge runs the full-repo checks). Only this file and its program were written; no other file
was edited; nothing was committed.
