# b4-x-integration-final-leg: the last outward leg, assembled

Serves node R of `LEAF_B.md` (group **x-integration**). Residual IDs covered:
**x-integration-r14** (ledger row Rt), **r43** (later crossings), **r44** (grid route dead),
**r45** (r5/r6), **r46** (Claim W), **r47** (r7 soft). Kind: integration and reduction.

Program: [b4-x-integration-final-leg.chem.py](b4-x-integration-final-leg.chem.py)
(`uv run chemlean FILE` prints `not finished (30 theorems; resting 7 on sorry, 19 on assumptions)`;
`--sorries` lists the 7 named in section 10).

**Status: reduced.** The lemma asks for one of two things: a proof of node R with uniform
constants, or an exact counterexample that transfers the start to P or O. Neither is shown.
What this file does: it **assembles** the last outward leg from the sibling leaves, proves the
parts that are exact (the record-height and apocentre exponent arithmetic, the non-drifting tail
constants, the boundary-layer dichotomy arithmetic, the rational-preimage height bound, the
note-179 bookkeeping), and isolates the single statement the direct **record-height** route
reduces to. It attacks the lemma as stated, and it finds that the direct record-height inequality
is **equivalent** to statement P on the boundary layer and to Claim W off it — so it is not a
shortcut around the hard core. The grid and soft-nullness routes are not used; they are dead
(section 8).

`status = proved` and `strict_closed = true` would need every step shown with no `sorry`, no
read-only join and no open reduction. That is false here, so `strict_closed = false`.

## 0. The claim, made exact

**Setting.** `G = 1`, positive rational masses `m1, m2, m3`, centre-of-mass frame, total energy
`E < 0`, total angular momentum `L`, NOHIT (a positive distance floor `d` for all future time),
a fixed nearest pair (Jacobi `q, u` inner, `Y, V` outer, `R = |Y|`, `v = R'`). A **final outward
leg** is: `R` increasing from some time on, `R -> infinity`. It is a **zero-speed departure** when
`v -> 0` (the P case), and a **positive-speed escape** when `v -> v_inf > 0` (the F2 case).

**The lemma in full.** Under the contradiction hypothesis of a final outward leg:

1. **(r43, later crossings)** prove the hypotheses of notes 132 / 178 / 182 at **every integer
   crossing** with constants that do not drift with the crossing index;
2. **(r45, r5/r6)** complete r5's four remaining steps `L, Q, A/B, O` and r6's `N1/N2` in the
   plane and in space;
3. **(r45, note 179)** include all five §3-4 inputs, the §5 transfer, and the spatial equal-mass
   case;
4. **(r46)** establish an **effective apocentre/height inequality** at successive records that
   decides the sub-threshold circular limit and Claim W, yielding either a return certificate or a
   route to exact P2/O;
5. **(the "preimages" clause)** cover rational crossing preimages, not only rational points on the
   current section;
6. **(conclusion)** node R with uniform constants, or an exact counterexample transferring the
   start to P or O.

Four corrections to the statement, none weakening it.

* **"non-drifting" is the real content of (1).** The sibling [b4-r-return-later-crossing-joins](b4-r-return-later-crossing-joins.md)
  already supplies the explicit constants; here the point is only that they are functions of the
  fixed data and the bound is **decreasing** in `R`, so summing or iterating over crossings cannot
  accumulate error. Section 1 proves this monotonicity.
* **(2) is not new mathematics.** `L` and `Q` are proved in [b4-r-return-tail-calculus](b4-r-return-tail-calculus.md); `A/B`
  and `N1/N2` are the interface of [b4-r-return-forced-eccentricity](b4-r-return-forced-eccentricity.md); `O` reduces to the
  nonvanishing of one coefficient. Sections 2 and 3 assemble these; none is re-proved here.
* **(4) is the whole difficulty and is the same open core as R.** The "apocentre inequality" and
  the "record-height inequality" are the two faces of one exponent condition (section 5); on the
  boundary layer they are exactly statement P; off it they are Claim W. So (4) does not close.
* **(6) has no witness.** No rational start is known in the parabolic-elliptic set `W`
  ([CORE-c3-p2](CORE-c3-p2.md) section 2, question Q1), and no rational start is excluded.

## 1. What is joined by reading, and sources

**Read in full in this worktree:** notes [132](../notes/132-b-integer-crossings.md),
[178](../notes/178-b-space-record.md), [182](../notes/182-b-small-spin-transition.md);
[r2-hypotheses-at-later-crossings](r2-hypotheses-at-later-crossings.md);
[r2-g6-r-circular-below-threshold-obstruction](r2-g6-r-circular-below-threshold-obstruction.md);
[r6-forced-eccentricity](r6-forced-eccentricity.md); [r5-circular-limit](r5-circular-limit.md);
[r2-g6-r-note179-sec3-4-constant-point-powers](r2-g6-r-note179-sec3-4-constant-point-powers.md);
[r2-g6-r-note179-sec5-descent-and-transfer-to-178](r2-g6-r-note179-sec5-descent-and-transfer-to-178.md);
[r2-g6-r-ch-use-of-degree-and-height-tradeoff](r2-g6-r-ch-use-of-degree-and-height-tradeoff.md);
[r2-g6-r-ch-exponent-chain](r2-g6-r-ch-exponent-chain.md); `LEAF_B.md`, `CONTINUE.md`,
`B-NONH-AUDIT.md`, `leaves/README.md`, `leaves/ROUND2.md`.

**Read at statement plus the cited sections:** note [179](../notes/179-b-axis-trace.md) (header
and statement; its sections 3-4 through the two sibling audits above, its section 5 through the
transfer leaf). **Not read:** note [41](../notes/41-b-matched-limits.md) inside itself (used only
as quoted in 132/178/179 and the leaves); notes 122, 123, 125, 126, 127, 128, 129, 130, 131, 177,
180, 181 (only as quoted). **No outside paper was opened.** Kellogg, Borel-Cantelli, Weil height,
Fejer, Hermite-Lindemann, Hasse/Chebotarev are quoted from the leaves, not read.

**Joins made by reading (no program checks them).** (J1) The record `X(R)` and the exclusion
`Ex(C)` are as in note 132 through the two leaves; (J2) the chain bound `C(H,D) > 2H+5` (planar),
`> 2H+6` (space); (J3) the tail constants and `c_J^2 = 8/(27K)`; (J4) the Riccati identity
`B = R'^2/2 - K/R + h^2/(2R^2)`, `dB/dR = e.W`; (J5) the note-179 moments and the radial
equation (3); (J6) the rational-to-algebraic extension (sub-lemma A); (J7) monotonicity of
`R -> R^-t`. Each is cited where used.

## 2. (r43) Non-drifting constants at every integer crossing

On a zero-speed NOHIT departure with a fixed nearest pair, the tail calculus
([b4-r-return-tail-calculus](b4-r-return-tail-calculus.md), proved) gives, for every real `R >= R0`,

    |s(R) - s_inf| <= c_s R^(-3/2),   |A(R) - A_inf| <= c_A R^(-3/2),
    |E_in(R) - E| <= c_3 R^(-2),      |h(R) - h_inf| <= c_h R^(-3/2),

with `c_s = 16 m3 a^2 c_J`, `c_A = 32 m3 a^2 V0 c_J`, `c_3 = f(c2+H^2)/2 + 8 m m3 a^2`,
`c_J^2 = 8/(27K)`, all functions of the fixed data `(masses, a, V0, H, K)`. **None contains `R`.**

**Claim 2.1 (non-drifting, exact).** Write `sq = R^(-1/2) in (0,1]`. Then `c_s sq^3 <= c_s`, and
at the next crossing `sq2 = (R+1)^(-1/2) < sq` gives `c_s sq2^3 < c_s sq^3`. So the tail bound is
monotone decreasing in the crossing index and the constants do not accumulate. Program:
`the_tail_bounds_are_monotone_in_the_crossing_radius`, `the_tail_bound_at_the_next_crossing_is_smaller`.

**Claim 2.2 (eccentricity slack, exact).** With `eta = e_inf/2` fixed and `|A(R) - A_inf| <= c_A R^(-3/2)`,
condition (2) of note 132 (`|A(R)|/m >= eta`) holds at every integer `R >= R_e`, and `R_e`
depends only on the fixed data. Program: `the_eccentricity_slack_is_non_drifting`.

**Claim 2.3 (finer than the grid).** The tail rate `R^(-3/2) = sq^3` is below the grid rate
`R^(-1) = sq^2` for `sq < 1`. Program:
`the_speed_bound_improves_by_a_half_power_from_grid_to_record`.

**Consequence (r43 closed as a join).** Hypotheses of 132/178/182 — floor (NOHIT), bounded `|h|`,
inner spin slack (note 132 §1, one-sided leg), eccentricity `eta = e_inf/2`, normalized `A -> m`,
the velocity box and `|e x z|^2 = O(1/R)` — hold at **every** integer crossing with constants
independent of the crossing index. This is [r2-hypotheses-at-later-crossings](r2-hypotheses-at-later-crossings.md) (a)-(c) with the
constants made explicit and shown non-drifting; the sub-lemmas S1 (spin slack) and S3 (dependence
of `C, p`) are in [b4-r-return-later-crossing-joins](b4-r-return-later-crossing-joins.md). **The one gap is the same as r2's:** 132/178
do not apply in the sub-threshold circular case, where `e(R) = O(R^(-3))` is far below `eta`
(Claim 2.4). That gap is (r46), section 6.

## 3. (r45) r5's four steps, and r6's N1/N2

**r5's `L, Q` (proved).** [b4-r-return-tail-calculus](b4-r-return-tail-calculus.md) proves the limits `E_in -> E`, `s -> s_inf`,
`A -> A_inf`, `h -> h_inf` and the exact rates above. These are r5's `L` and `Q`
([r5-circular-limit](r5-circular-limit.md) §6 items 1, 2). No `sorry` here.

**r5's `A/B` (interface).** The order `e(R) = C (a/R)^(5/2)(1 + O(R^(-1/2)))` for `d != 0`, the
spatial form with the factor `(1 - 5 cos^2 iota)`, the remainder constant, the Gronwall closure
and the equal-mass case are the interface of [b4-r-return-forced-eccentricity](b4-r-return-forced-eccentricity.md) (its sections 2-7,
conditional on its `S-sp`/`S-sub`). This file uses only the **order**, not the coefficient.

**r6's `N1`, `N2`.** r6's sorry C reduces to `N1` (an equivariant normal form with
`|dF_N/dE~| <= C R^-3` and remainder `|r_N| <= C_N t^-(2+N)`) plus `N2` (the composition). The
closing step is the backward-Gronwall inequality `M <= theta M + b`, `theta <= 1/2` giving
`M <= 2b`; the program checks `M <= M/2 + b => M <= 2b`
(`r6_N1_all_order_averaging_closes_the_equal_mass_mean`). `N1` is the all-order form of r6 sorry
A; `N2` of r6 sorry B; the plane is in [r2-g6-r-circular-sorryC](r2-g6-r-circular-sorryC-equal-mass-all-orders.md), the spatial form is the
interface of [b4-r-return-forced-eccentricity](b4-r-return-forced-eccentricity.md). Named sorry (section 10): `N1/N2`.

**r5's `O` (reduced).** `O` asks for a version of the 132/178/182 obstruction whose constant `C`
stays finite as `eta -> R^(-5/2)`, or a proof none exists. By section 6 below, `O` reduces to the
nonvanishing of one coefficient `b_{k0}` of the outer-energy functional; off the boundary layer the
self-refuting argument of [r5-circular-limit](r5-circular-limit.md) §5 shows no record-coordinate obstruction can hold.
Named sorry: `the_diophantine_obstruction_O`.

## 4. (r45) The note-179 inputs, the transfer, the spatial equal-mass case

**The five §3-4 inputs (J5).** [r2-g6-r-note179-sec3-4-constant-point-powers](r2-g6-r-note179-sec3-4-constant-point-powers.md) audits them, each
proved-conditional: (i) formula (1) of note 127 at `xi != 0`; (ii) the excess-one terms vanish for
equal masses (parity plus note-177 bookkeeping); (iii) the constant point is radial (note 128);
(iv) the first-order expansion solves the linear ODE; (v) the reduction at every degree-one prime
(Hasse/Frobenius/Chebotarev). The program re-checks the exact bookkeeping: odd moments vanish at
equal masses (`odd_moments_vanish_at_equal_inner_masses`), the third moment carries the mass
difference (`the_third_moment_carries_the_mass_difference`), `xi^2 = 1` is excluded by
`4K - m > 0` (`xi_squared_one_is_excluded_by_four_k_minus_m`), and the six-germ determinant is
`2^18 3^7 5^3 7 19 29` (`the_six_germ_determinant_is_a_product_of_small_primes`). Named sorry:
`the_five_inputs_reduce_to_the_r6_and_note179_audits`.

**The §5 transfer (FL-eq / SP / G131).** [r2-g6-r-note179-sec5-descent-and-transfer-to-178](r2-g6-r-note179-sec5-descent-and-transfer-to-178.md) proves
Theorem T from `FL-eq`, `SP`, `G131`. The clock-order step is `C > p + 3` (plane) / `p + 4`
(space); the program checks `C > p + 3` for `p >= 1`
(`the_note_179_transfer_reduces_to_three_hypotheses`). The ceiling is `C > 2H+5`, so the transfer
never beats the grid (program `the_transfer_ceiling_is_below_the_grid_exponent`). Named sorry (via
the transfer): `the_note_179_transfer_reduces_to_three_hypotheses` stands as an interface; the
sub-lemma A of that leaf (rational to bounded-degree algebraic) is section 7 here.

**Spatial equal-mass case.** [b4-r-return-later-crossing-joins](b4-r-return-later-crossing-joins.md) S2 proves that the note-182 extra
condition `|Proj e_inf| > 0` is **false in general** (the axial configuration), and that the
audited note-179 route covers the spatial equal-mass case **without** note 182. So section 3's
`A/B` spatial form is used, not note 182, in space at equal masses.

## 5. (r46) The direct record-height / apocentre inequality

This is the new route the task names. State it exactly.

**The record-height inequality.** A power series `X(R) = sum_k a_k R^(-k/2)` with `R`-independent
algebraic coefficients in a field of degree `d` gives, at truncation `N`, an algebraic approximant
of height exponent `A = H/d + 1/2` and error exponent `N/2` ([r2-g6-r-ch-use-of-degree-and-height-tradeoff](r2-g6-r-ch-use-of-degree-and-height-tradeoff.md)
§4). By the exclusion `Ex(C)` with `C = C(H,D) > 2H+5`, such an approximant refutes the leg
**iff** `A > C`. Program: `a_direct_approximant_decides_the_leg_exactly_when_its_exponent_beats_the_chain`.

**The apocentre inequality.** In the circular limit the inner eccentricity is `e(R) = C R^-p`
with `p = 5/2` (unequal masses, r6 §5) or `p = 3` (equal masses, r6 §6.1). Note 182 (radial case)
needs `e >= R^(-1/2-delta)` with `delta < 1/2`, i.e. `p <= 1/2 + delta`. Program:
`the_circular_limit_eccentricity_is_below_the_note_182_threshold`,
`the_equal_mass_circular_limit_is_below_the_note_182_threshold` — both show `p > 1/2 + delta` for
`delta < 2`, so the sub-threshold circular limit fails the note-182 apocentre lower bound.

**The two faces are one condition.** `A = H/d + 1/2 <= H + 1/2 < 2H + 5 <= C` (program:
`the_record_power_series_slope_is_at_most_one`, `a_slope_one_expansion_falls_short_of_the_chain_bound`).
So **the direct record-height inequality, as a power series, never reaches the exclusion exponent.**
Its only non-series version is: `X(R)` has a fast phase `M(R)`, so the series does not exist
([r2-g6-r-ch-use-of-degree-and-height-tradeoff](r2-g6-r-ch-use-of-degree-and-height-tradeoff.md) §2), and the approximant question becomes a
Diophantine condition on the phase constant `tau` — Claim W (section 6).

**Where the direct route lands (exact).** The outer-energy functional
`B = R'^2/2 - K/R + h^2/(2R^2)` has `dB/dR = e.W = O(R^-4)` (J4), so it is essentially constant
on the leg, and `B -> 0` on a departure. Its sign decides escape (`B >= 0`) or turn (`B < 0`) at
the larger Kepler root `R_+`, unless `|B| = O(R^-3)` (the boundary layer). Program:
`the_barrier_dominates_a_small_negative_outer_energy`, `a_departure_lies_in_the_boundary_layer`,
`the_boundary_layer_width_is_exponential_in_the_clock_order`. **On a zero-speed departure the orbit
lies in the boundary layer**, so the leading apocentre inequality degenerates; the first nonzero
coefficient `b_{k0}` of `B` in `s = R^(-1/2)` decides it. `k0` bounded = **statement P**;
`k0` unbounded (flat `B`) = the diagonal complement. This is the exact content of
[b4-r-return-radial-circular-p](b4-r-return-radial-circular-p.md) §4-5, reached here from the apocentre side.

**Conclusion of (r46).** The effective apocentre/height inequality at successive records is
**equivalent** to: (statement P) on the boundary layer, (Claim W) off it. Neither is decided here;
both are named sorries. The route yields a return certificate **only** when `b_{k0}` is bounded and
its sign is negative (a turn), which is exactly P's first alternative.

## 6. (r46) The sub-threshold circular limit and Claim W

**Sub-threshold circular limit.** The set `e(R) = O(R^-3)` (circular limit). It is inside note
130's ceiling `e <= C R^(-1-eps)` but below note 182's floor `R^(-1/2-delta)` (§5, and
[r2-g6-r-circular-below-threshold-obstruction](r2-g6-r-circular-below-threshold-obstruction.md) §2-3). The uncovered strip is `0 <= H_in < s^(1+gamma)`.
By §5 it is exactly the boundary layer of `B`, i.e. statement P.

**Claim W.** [r2-g6-r-ch-use-of-degree-and-height-tradeoff](r2-g6-r-ch-use-of-degree-and-height-tradeoff.md) §6, restated in record coordinates in
[b4-r-return-record-arithmetic](b4-r-return-record-arithmetic.md) §7: there are `H, D` and infinitely many integers `R` with a real
algebraic four-tuple of degree `<= D`, height `<= R^H` within `R^(-C(H,D))` of `X(R)`. W is a
Diophantine condition on `tau`; the Borel-Cantelli count gives sparsity (finiteness) for almost
every `tau` at exponent `> (D+1)H + 1`, never existence. The dynamics gives no way to place the
departure's own `tau` outside the null set. Named sorry: `statement_W_diophantine_on_the_phase_constant`.

**Why this is not decided by the direct route.** A power series cannot beat `C` (§5), and the
phase form of the approximant is W. So the direct record-height argument, however sharpened,
reduces to P or W; it does not produce a return certificate in general.

## 7. (the preimages clause) Rational crossing preimages

The record `X(R)` at integer `R` is the **flow image** of the rational start, not a rational point
itself. The task requires the argument to cover these preimages. Two exact facts.

* **Non-drifting field degree.** Sub-lemma A ([r2-g6-r-note179-sec5-descent-and-transfer-to-178](r2-g6-r-note179-sec5-descent-and-transfer-to-178.md) §5,
  and [b4-r-return-equal-mass-transfer](b4-r-return-equal-mass-transfer.md) doing it for equal masses) shows the descent applies to
  bounded-degree algebraic inputs with polynomial height: the reconstruction (scaling by `lambda`,
  square roots for `s` and `v_i`) is a fixed number of conjugate-bounded operations, so the field
  degree of `X(R)` is at most a constant `D*` depending on the input bound and the fixed integrals,
  not on `R`. Program: `a_bounded_degree_preimage_stays_in_the_same_class`.
* **The arithmetic lower bound (exact).** For a nonzero algebraic integer `beta` of degree `<= 8`
  with conjugates bounded by `M`, `|N(beta)| >= 1` and `|beta| prod|sigma_i(beta)| = |N(beta)|`, so
  `|beta| >= M^-7`. Program: `the_norm_bound_gives_the_arithmetic_lower_bound`. This is the bound
  (4) of note 125 used by the descent.

So the rational-crossing-preimage case is **inside** the same bounded-degree algebraic framework as
the section case. It does not by itself supply a near-algebraic record: the preimage is the flow
image, whose phase `M(R)` is not algebraic, so W (§6) is the same condition on the same `tau`. The
one place the preimage matters is that the "current section" rational-points question (`Z_sec` of
[CORE-c3-p2](CORE-c3-p2.md)) is **not** equivalent to the start question (`Z`): a rational start reaches the
record only at irrational crossing states. This file treats the start (preimage) case, which is the
one node R needs.

## 8. (r44, r47) The grid and soft-nullness routes play no role

Both routes are dead and are not used here.

* **Grid route (r44).** [r4-exponent-comparison](r4-exponent-comparison.md) and [r2-g6-r-ch-exponent-chain](r2-g6-r-ch-exponent-chain.md) show `C(H) > 2H+5`,
  so the grid exponent `A = H` never reaches `C` (§5). [r2-g6-r-ch-alpha-below-one-or-refute](r2-g6-r-ch-alpha-below-one-or-refute.md) shows
  the grid route is circular for `C < H`. Program: `the_grid_exponent_is_below_the_chain_bound`.
* **Soft-nullness route (r47).** [r7-soft-exclusion-impossible](r7-soft-exclusion-impossible.md) shows measure/nullity cannot exclude
  rational starts: a null (or full-measure) set can contain every rational point of the relevant
  (non-open) kind. So it cannot close R. Not used.

Both are recorded only to say they are **not** part of the proof of this lemma.

## 9. Assembly into node R

The claim R splits into the pieces above, joined as follows. Given a zero-speed NOHIT final leg
with a fixed nearest pair and `e_inf > 0`:

1. Non-drifting hypotheses at every integer crossing (§2, §3, §4). **Reduced to S1, S3 of
   [b4-r-return-later-crossing-joins](b4-r-return-later-crossing-joins.md) and to FL-eq/SP/G131.**
2. The exclusion `Ex(C)`, `C > 2H+5`, at every integer crossing with non-drifting constants
   ([r2-hypotheses-at-later-crossings](r2-hypotheses-at-later-crossings.md), [b4-r-return-later-crossing-joins](b4-r-return-later-crossing-joins.md)).
3. The direct record-height/apocentre inequality (§5). **Equivalent to P or W.**
4. Coverage of rational crossing preimages (§7). **Reduction, no numeric content.**
5. The conclusion: return certificate, or route to P/O. **Not reached:** the boundary layer is P,
   the off-layer is W, and no exact rational P-witness exists ([CORE-c3-p2](CORE-c3-p2.md) Q1).

For the sub-threshold circular case (`e_inf = 0`), step 3 is the boundary layer and is statement P;
the return certificate is obtained only when `b_{k0}` is bounded and negative. The assembly is
**conditional** and does not close node R.

## 10. What is shown, and what is not; the sorries

**Shown by hand and checked in chemlean:** the record-height exponent compatibility (`A > C`),
the slope-one shortfall (`H + 1/2 < 2H+5`), the apocentre threshold failure (`5/2, 3 > 1/2 + delta`);
the non-drifting tail constants (monotone, next-crossing-smaller, eccentricity slack); the
boundary-layer dichotomy arithmetic (turn root, layer domination, widths); the rational-preimage
height bound (norm bound, non-drifting degree); the note-179 bookkeeping (odd moments, third moment,
`xi^2 = 1`, six-germ determinant); the transfer ceiling and the Gronwall closure step.

**Named sorries (`--sorries`, seven):**

1. `the_five_inputs_reduce_to_the_r6_and_note179_audits` — the five note-179 §3-4 inputs.
2. `r6_N2_composition_is_the_interface_of_the_forced_eccentricity_leaf` — N1/N2 plane and space.
3. `statement_P_radial_circular` — the open core (boundary layer).
4. `flat_clock_functional_beyond_all_orders` — P's diagonal complement.
5. `statement_W_diophantine_on_the_phase_constant` — Claim W.
6. `the_diophantine_obstruction_O` — r5's `O`.
7. `exact_rational_parabolic_witness` — the counterexample route to P.

**Not shown, and not claimed:** that P, P-eq or W holds or fails for the true orbit; that any
rational start is in `W`; any closure of node R or M0; any upper bound on `C(H,D)`; that the
grid or soft-nullness routes can be revived.

**Supersedes nothing.** This file assembles and does not edit the siblings; where a sibling is
sharper, it is cited, not repeated.

## 11. Checks run

```sh
uv run ruff check three_bodies/leaves/b4-x-integration-final-leg.chem.py     # All checks passed!
uv run ruff format --check three_bodies/leaves/b4-x-integration-final-leg.chem.py  # already formatted
uv run chemlean three_bodies/leaves/b4-x-integration-final-leg.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-final-leg.chem.py
```

Recorded exactly: `not finished (30 theorems; resting 7 on sorry, 19 on assumptions)`; the seven
sorries above; the 19 "assumptions" are the `given(...)` hypotheses of the analytic steps. No
float run. `--sorries three_bodies/general_theorem.chem.py` was not run: no file there changed.
No node closes.
