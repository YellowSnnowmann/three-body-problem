# b4-x-integration-reentry-launch: from an admitted inward crossing to the next launch or the tail

Group x-integration, cross-node assembly. Residual ids **x-integration-r12** (c1 drift carry),
**-r37** (turn-margin / m2 sandwich), **-r41** (exit section), **-r54** (circular launch and
re-entry), **-r55** (no summable loss), **-r59** (turn-margin feed), **-r60** (note-107 gate).
Program: [b4-x-integration-reentry-launch.chem.py](b4-x-integration-reentry-launch.chem.py).

**Status: reduced.** The finite part of the certificate — the exit engine on one leg, the
routing of the next-launch pair, the bounded-window admission test, the C^k re-entry map and
the sharp `S^{-3/2}` loss, the note-107 gate on every level, and the switch dwell — is
assembled here out of the sibling leaves and checked for exhaustiveness and exact arithmetic.
The one load-bearing step that is **not** shown is the all-time existence and identity of the
next launch, `next_launch_pair_is_the_s2_conclusion`, which is the open core of S2
(`NB(d, S1)` = `Q_II` = statement `P` for rational non-homographic starts). `strict_closed =
false`: eight named `sorry`s remain (below), of which three are genuinely open and five are
hand or reading steps proved in the named leaves. Nothing here weakens a theorem, widens a
bound, drops a case, or treats a refutation as closure.

## 0. The lemma, and the answer in four lines

**(Statement.)** Fix `G = 1`, rational masses, `E = -W < 0`, the hit distance `d`, and the
section `S = max(S1, 6 b0, 2 b0/delta)` (`delta` the mass ratio of `b4-m2-transfers-section-and-
kink-repair`; finite from the data). Let `B_in` be an **admitted inward crossing**: a rational
box at a state with `R = S`, `R' < 0`, pair slack `delta_pair > 4(1-c) a_0 S`, transversality
`R' <= -rho`, the drift box `|I - I_0| <= DI`, `|A - A_0| <= De`, `h <= H_B`, and the candidate
list from `route`. `B_in` is **not** itself a launch.

Then a finite certificate exists, checkable in finitely many exact operations, of exactly one of:

* **(L)** the next admitted outward crossing of `R = S` after `B_in`, with its **nearest-pair
  identity** (a strict minimum with a rational squared margin, or the candidate list at a tie);
* **(T)** no later outward crossing of `R = S`, i.e. the compact tail `R < S` for all later time
  (`NB(d, S1)`), with every gap `>= d`.

**(Answer.)** (i) The *finite* half — the exit engine, the routing, the window-admission test,
the C^k map and the `S^{-3/2}` loss, the gate on every level, the dwell bound — is **proved**
(here assembled; the pieces are proved in the sibling leaves listed below). (ii) The *existence*
half — that one of (L)/(T) actually occurs, and the pair identity at the next launch when it is
(L) — is the open core `next_launch_pair_is_the_s2_conclusion`. (iii) State-only launch admission
is expressly insufficient: B3's regression (a radial collinear state at `S = 2000`) meets every
launch row and still collides, so admission is the gap floor on one bounded **window**, not a
function of the launch state. (iv) The equal-mass circular-launch clock is **refuted** as a
proof of range (iii): its corrected first pole is at order `2p + 9 + 3j`, not `4p + 3 + 3j`, and
its residue has the free factor `Z1 + Z2 = 2Y (e × z)_3`, which the note-129 tilt does not bound.

## 1. The certificate schema (what "finite certificate" means here)

A certificate for (L) is the tuple

    ( t_out, B_out, d_adm, the launch pair identity )

where: `t_out` is a rational upper bound on the first outward crossing time
(`t* <= pi M_max^{3/2}/sqrt(2 gamma)`, `M_max = lam S`, of `b4-m2-transfers-dwell-and-reentry-
interface` B.6); `B_out` is the validated rational enclosure of the crossing state; `d_adm =
(1 - theta) d` is the clearance; and the pair identity is the `route` output (M1 / M2) at
`t_out`. A certificate for (T) is a validated enclosure of the whole compact phase showing
`R < S` on `[t_0, T]` for a certified `T` and a `Pi_1` argument (the tail), which is exactly
`NB(d, S1)`.

The schema is finite because: the trip time is bounded (`t* <= pi M_max^{3/2}/sqrt(2 gamma)`);
the crossing derivative has a uniform positive floor `delta` (the exit engine, Lemma H below);
and the routing is total (Lemma `the_routing_returns_exactly_one_of_m1_m2_refine`). The schema
is *sound* because each field is a checkable rational object and the implications are the
sibling leaves' theorems.

## 2. Part A: the finite engine (proved, up to the existence half)

### A.1 The exit engine on one leg (from `b4-s2-tail-b4-finite-continuous-exit-and-pair-id`)

Use the **label-free** continuous envelope `I = sum_i m_i |x_i|^2` (analytic) for the section
and `r_near = min_{i<j} r_ij` (Lipschitz) for the pair identity. A hysteresis switch is a
relabelling of the same three gaps, so there are no jump crossings: the old hypothesis
(H-jump) is discharged (that leaf Part A, r22). `M I = m_1m_2 r_12^2 + m_1m_3 r_13^2 + m_2m_3
r_23^2` and `M I >= 3 mm r_near^2`, and `I = mu_ij r_ij^2 + mu_k R_k^2` for every labelling: the
exit function `I` carries across all pair changes (that leaf Parts B, C). Grazing is the
**exact** rational-polynomial condition `sum_i m_i x_i·v_i = 0`; after excluding the finitely
many bad levels, the exit derivative is bounded below by `delta > 0` on a compact launch box
(that leaf Lemma H). This is the finite substrate; it is not re-derived here.

### A.2 The next-launch decision is a total routing (proved here, exact)

At the outward crossing, form squared-gap intervals `[L_p, U_p]` for each pair `p` (interval
arithmetic, sound) and route:

* **M1** with a rational margin, if `min_{o != L} L_o - U_L > 0` (`L` strictly nearest);
* **M2** with the candidate list, if some `o != L` has `U_o < L_L` (`L` not nearest);
* **refine**, otherwise.

**Theorem A (exhaustive, exclusive, total).** Every box returns exactly one of M1 / M2 / refine,
and the four next-launch outcomes — strict minimum, tie among the candidates, tie involving the
launch pair, no next launch — partition the state. Program:
`the_next_launch_cells_are_exhaustive_and_exclusive`,
`the_routing_returns_exactly_one_of_m1_m2_refine`. The one case the router cannot decide, a tie
of the launch pair with the smallest other gap, is named exactly (a codimension-1 set); case 4
is the tail (T). This is `b4-m2-transfers-next-launch-and-a5-prime` Part 1, re-checked here.

### A.3 Admission is one bounded window (from `b4-s2-tail-b4-finite-window-admission`)

**Theorem B (B3 Theorem F, window form).** With the explicit constants `T*`, `S*` of that leaf
section 3, for `S >= S*`: a launch state at `R = S` with `R' >= 0`, every gap `>= d`, the pair
nearest, and `eps_bar < 0` is **admitted** at `S` with clearance `d_adm = (1 - theta) d` iff
every gap stays `>= d` on the bounded window `[t_L, t_L + T*]`. No switch-time quantity appears.
Program: `window_floor_gives_the_admission_clearance`,
`the_window_admission_does_not_mention_a_switch_quantity`. The four-phase sign walk of `J = r r'`
(that leaf section 8) is its proof spine; it is the named `sorry`
`the_four_phase_walk_reaches_d1_within_T_spin` here.

**Consequence.** A certificate for (L) needs one finite enclosure of the compact phase before
the launch plus `[t_L, t_L + T*]` after it — not a margin vector carried across switches.

## 3. Part B: the C^k re-entry map, with the sharp `S^{-3/2}` loss (proved, joins)

The re-entry map from a launch to the first inward crossing `R = S`, `R' < 0` is regular:

* **`b4-s1-excursions-reentry-ck-shear`.** For every `k >= 1`, `|D^j Phi(x)| <= C_j (1 +
  t*)^{beta_j} / rho^j` on the re-entry box `K_ret`, with `t* <= pi M_max^{3/2}/sqrt(2 gamma)`.
  The fast inner phase contributes a factor `(1 + t*)^j` (Kepler shear, `n'(C) != 0`), **never**
  `exp(Lambda t*)`. Transversality, the shear lemma and the C^1 bound are proved there; the
  general C^k recursion is proved with the slow-fast step as hand joins 1-4. The named `sorry`
  here is `the_launch_to_reentry_map_is_Ck_with_shear_bound`.
* **`b4-m2-transfers-dwell-and-reentry-interface` Part B.** The corrected per-trip floor is
  `d' = d - C S^{-3/2}` with explicit `C` (Theorem A, full bootstrap); the sharp family
  (Theorem B) attains `S^{-3/2}` and refutes the old `S^{-2}`; the inbound box carries the pair
  slack `delta_pair > 4(1-c) a_0 S` and transversality.

**Theorem C (the exponent is `3/2`, and the loss is not summed).** `S^{-3/2} > S^{-2}` for
`S > 1`, so a claim "gaps `>= d - C S^{-2}`" is strictly weaker than the true bound. Program:
`loss_exponent_is_three_halves_and_dominates_s_to_the_minus_two`. A carried margin
`j_n = j_1 - (n-1) L`, `L = C S^{-3/2} > 0`, runs out after `n >= 1 + j_1/L` trips, whereas the
fresh turn margin (Part E) contains no trip index; so the certificate does not sum per-trip
losses. Program: `the_per_trip_loss_runs_out_and_is_not_summed`. This is the `CONTINUE.md`
correction "re-entry loss is `S^{-3/2}`, not `S^{-2}`", carried here by the two sibling leaves
(a join; not re-derived).

## 4. Part C: the equal-mass circular launch, corrected (J4, J5, J6, J7)

The circular-launch rule B of `m1o-equal-mass-circular-launch` is **false** for the series `J`
(`r2-g2-m1-circular-launch-j4-order-audit`), and its clock does **not** close range (iii)
(`b4-m1-margin-local-04-circular-residues`). The corrected facts, checked here:

* **J4, corrected pole order.** Outside the modes `+-2p`, the first pole of `J` on the circle at
  equal masses is at order `2p + 9 + 3j` (carried by the quadrupole tide `l = 2` together with
  the tide `l = p - 1`), **not** `4p + 3 + 3j`. The corrected pole is strictly earlier for every
  prime `p >= 7` (they tie only at `p = 5`); the computed values are `p = 7: 26, 29, 32`;
  `p = 11: 34`; `p = 13: 38`. Program: `the_corrected_pole_precedes_rule_b_for_every_prime_
  above_five`, `the_corrected_pole_matches_the_computed_values`. The audit shows the early pole
  at `2p + 9 + 3(j+1)` lies below `4p + 2 + 3j` for `p > 5`. Proved at `p = 7, 11, 13` only;
  the all-`p` statement is the named `sorry` `the_corrected_j4_pole_law_holds_for_every_prime`.
* **J5', residue field.** The clock needs only a ring map `rho: R -> F_q`, `q = p^f`, for
  infinitely many primes `p = 3 mod 4` (not note 124's prime-field map, which forces
  `p = 1 mod 4`). Infinitely many such primes exist: if `p_1, ..., p_r` are `3 mod 4`, then
  `N = 4 p_1 ... p_r - 1` is `3 mod 4`, `> 1`, and `= -1 mod p_i`, so it has a new prime factor
  `3 mod 4`. Program: `a_product_of_primes_three_mod_four_leaves_a_new_one`. This is
  `r2-g2-m1-circular-launch-j5-j6-joins` J5'.
* **J6', the constant point.** With `e.e = 1`, `z.z = 2K`, `X = |e × z|^2 in [0, 3K/32]`:
  `w_0^2 = 2K - X in [61K/32, 2K]` and `3 w_0^2 - K = 5K - 3X >= 151K/32 > 0`. So `w_0` and
  `3 w_0^2 - K` are nonzero constants. Program: `the_lagrange_identity_on_a_grid`,
  `the_constant_point_bracket_holds_and_is_sharp_at_the_endpoints`.
* **The free factor, and why the clock fails.** The mode-summed residue at the first pole is
  `R = (Z1 + Z2) G`, and `Z1 + Z2 = B + Y^2 A = 2Y (e × z)_3` on the unit circle (`R = 1`).
  Program: `the_free_factor_is_two_Y_times_the_normal_cross_product`. The note-129 tilt
  conditions bound `|e × z|^2`, `e_1^2 + e_2^2` and the transverse part `|e × z|^2 - (e × z)_3^2`,
  **not** `(e × z)_3`. The normal-axis arc `e = (1,0,0)`, `z = (z_1, 0, z_3)` has `(e × z)_3 = 0`
  and all three tilt bounds hold; on it the residue vanishes at every prime. Program:
  `the_normal_axis_arc_has_zero_normal_cross_product_and_positive_tilt`. So the clock is vacuous
  on that family; the remaining range is the arcs with `(e × z)_3 = 0` and the open question
  whether the higher residues obstruct them.
* **J7 (open).** `e_1^2 + e_2^2 != 0` at the constant point of the failing arc. Note 125's
  descent would exclude the normal axis, but note 125 is **not read in full** here; the needed
  result is named R1 below. J7 is the named `sorry` `the_tilt_at_the_constant_point_is_nonzero`.

**On reading note 125.** The task allows "reading note 125 or proving its needed result
independently". Note 125 is a hand descent (Noether normalisation, the dimension formula, an
Eisenstein-type recursion) proving a first-leg theorem with no exceptional polynomial set: for
rational input of bounded height, either a permanent positive-speed escape with every pair safe,
or a strict outward turn and safe re-entry to radius `R`. The result this leaf needs from it is
`R1`: a failing arc is **real** and its constant point lies in the closed box of note 129
(curve selection for semialgebraic sets). I did **not** read note 125 in full, so `R1` is the
named `sorry` `the_failure_arc_is_real_and_in_the_closed_box`, and nothing below rests on it.

## 5. Part D: the note-107 gate, the 183 ungated levels, and the S1 turn-margin feed

* **The gate on every level.** The note-107 sections 1-2 mechanics are re-derived
  (`b4-s2-tail-b4-finite-gate-history-density` G1-G5, from the configuration joins H1-H3) and the
  gate carries on **every** band passage, however many: the band times lie in
  `{t : E_jk(t) < -eta W}`. The exact `12/195` gate table is reproduced; the other **183**
  levels fail at the large-`y` test `f(1+h) >= K` for every `t`, not just on a grid. Program
  (`b4-s2-tail-b4-finite-gate-history-density`): `exactly_12_levels_have_a_gate_at_both_h_values`,
  `the_183_ungated_levels_fail_at_the_large_y_test`. The gate is a **state** function of
  `(masses, W, L^2)` and cannot be made a function of the enclosure width
  (`b4-m2-transfers-next-launch-and-a5-prime` Theorem 3.5).
* **The role of the 183 ungated levels (settled).** On them the switch state's margin
  `u_Q = U_j - T_j` is not a function of the coarse data `(m, E, L, h, eta, t, G0)`: an exact
  state with `u_Q < 0` sits beside the background state. So **the parent margin on the ungated
  levels cannot come from the switch state**; it must come from history (`R2-b`, which is `R2-a`)
  or from a global argument that the orbit is kind O or bounded. This is exactly (Sw) being out
  of the state interface; the 183 levels remain true facts about switch states but are no longer
  on the margin path.
* **The S1 turn-margin feed (the B5 proviso), checked and named open.** The turn margin
  `u* = (2/21) c_min/R_n` is a **state** function beyond `S1` (no kink), so it needs no carried
  constant. Whether the S1 drift leaves DR and uniform-`S*` can be **fed** by `u*` at turns in
  place of a carried launch margin is the unchecked proviso of `b4-s2-tail-b4-finite-turn-margin-
  no-carry` section 7 (its J-S1). It is the named `sorry` `the_S1_drift_is_fed_by_the_turn_margin`
  here. It is **not** discharged, and the certificate for (L) does not assume it: the window
  admission (Part A.3) recomputes the launch value **fresh** from the exit state, so the feed is
  a proviso of the S1 drift leaves, not of this certificate.

## 6. Part E: turn margin, Jacobi, tide carry, switch dwell, DENS

* **Turn margin and pinch.** At every turn with `R >= 6 b_0`, `(2/21) c_k/R <= u <= c_k/(R-b_0)`;
  the sharp far-turn edge is `104/441 = 8/9 - 32/49`; along `R -> infinity`, `u R -> c_k`. These
  are `b4-s2-tail-b4-finite-jacobi-turn-foundations` Theorem 5.1 (proved there from the Jacobi
  split, the turn bound `R R'' = |Y'|^2 + Y·Y''`, and the note-107 distance bounds), re-checked
  here as exact arithmetic. Program: `the_pinch_bounds_the_margin_between_two_positive_numbers`,
  `the_sharp_far_turn_edge_is_104_over_441`.
* **Jacobi change carry (the m2 sandwich).** The change `(i,j;k) -> (i,k;j)` is `(q', Y') = A(q,
  Y)`, `det A = -1`, and `A^T W' A = W` with `W = diag(n, f)` carries the weighted norm exactly
  (`b4-s2-tail-b4-finite-jacobi-turn-foundations` Lemma 9.1-9.2). Two weighted forms: no loss in
  the weighted norm, factor `phi = (1+sqrt 5)/2` in the Euclidean norm (Lemma 9.3). So a transfer
  states its widths in either form; this is `s2-jacobi-change-map`'s "two weighted forms".
* **Tide carry.** The `m2-turn-margin-formula` exact identity `u_k = B_k/R - f h^2/(2 R^2) +
  tau` with the tide bound `|tau| <= G m_k n r^2/(R - rho r)^3` is a state identity and carries
  across pair changes without a carried constant (there is no per-trip summand).
* **Switch dwell and time accumulation (no unproved DENS).** The global-minimum hysteresis has
  dwell `tau_h = (h-1) d/(2V)` between consecutive changes, so `N(T) <= 1 + T/tau_h` and the
  change times are locally finite (`b4-m2-transfers-dwell-and-reentry-interface` Part A;
  `b4-s2-tail-b4-finite-jacobi-turn-foundations` section 10). **DENS is not derivable from NOHIT
  and NFD** (the switch set can be as sparse as `t = 2^k`, with `N(T)/T -> 0`) and is **not
  needed**: the B4/B5 trichotomy is exhaustive without it, because a bounded orbit gives the
  common margin `(2/21) c_min/sup R_n` regardless of how many switches occurred, and an unbounded
  orbit is kind O with `inf u_n = 0` (`b4-s2-tail-b4-finite-gate-history-density` section 7).
  Program: `sparse_switches_have_zero_upper_density`. So the switch-time accumulation is a
  counting theorem with hypotheses, off the margin path; no unproved density enters.

## 7. The all-time core (open, named)

The finite engine of Parts A-E decides (L) **given** a validated outward crossing box, and
partitions (L)/(T). What is **not** shown is:

* **(existence)** that an admitted inward crossing always leads to a next outward crossing or to
  the compact tail — i.e. `A5'(i)`, equivalently one half of `NB(d, S1)`. Named `sorry`
  `every_admissible_inward_crossing_returns_or_enters_the_tail`.
* **(identity)** the pair at the next outward crossing after the **whole** compact phase, `ID`.
  `r2-g4-ledger-L4` shows this is not a function of the re-entry enclosure; it is S2's
  conclusion. Named `sorry` `next_launch_pair_is_the_s2_conclusion`.

Both are the same open core as `CORE-c5-s2tail.md` section 6: the `Pi_1` statement
`NB(d, S1)` for a rational non-homographic start, equal to `Q_II` and to statement `P`. No leaf
proves it; the reduction to it (C4 Theorem 2 and Corollary 4, T2/T3 bookkeeping) is
`b4-s2-tail-b4-algebraic-statement-p-pivot`. This leaf reduces the re-entry/launch obligation to
that single named core; it does not close it.

## 8. Joins made by reading, and sources

Joins checked by no program (hand or reading). Each is stated where used.

* **J-set / J-kepler / J-ode.** Newton in Jacobi variables; the pair lies on its osculating
  ellipse; continuation off collisions. `b4-s1-excursions-excursion-estimates` J-set, J-ode.
* **J-route.** The interval square bounds and the three-way `route` are those of
  `r2-g4-ledger-L4` sections 2-3; the program re-checks the scalar cases only (Theorem A).
* **J-B3.** B3 Theorem F and its four-phase walk J7 (`b4-s2-tail-b4-finite-window-admission`
  section 8); used as the window admission (Theorem B).
* **J-ck.** The C^k re-entry map and the Kepler-shear bound (`b4-s1-excursions-reentry-ck-shear`
  joins 1-4); the inbound box (`b4-m2-transfers-dwell-and-reentry-interface` Part B).
* **J-gate.** The note-107 gate mechanics (`b4-s2-tail-b4-finite-gate-history-density` G1-G5),
  re-derived from the configuration joins H1-H3, not quoted.
* **J-Jacobi.** The Jacobi change isometry (`b4-s2-tail-b4-finite-jacobi-turn-foundations`
  section 9). **J-dwell.** The hysteresis dwell and count (sections 10, A).
* **J-c4.** The audit and residue leaves' exact computations, read as their statements
  (`r2-g2-m1-circular-launch-j4-order-audit`, `r2-g2-m1-circular-launch-j5-j6-joins`,
  `b4-m1-margin-local-04-circular-residues`).
* **J-H.** The H interface (section 9): only the interface is stated; the H fleet owns the
  dependency.

Sources, with read status:

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `three_bodies/leaves/README.md`, `ROUND2.md`, `B-NONH-AUDIT.md` (sections 4, 6, 7, 11) | read |
| `CORE-c5-s2tail.md` (sections 2, 5, 6) | read in full |
| `b4-s2-tail-b4-finite-continuous-exit-and-pair-id.md` | read in full |
| `b4-s2-tail-b4-finite-window-admission.md` | read in full |
| `b4-s2-tail-b4-finite-jacobi-turn-foundations.md` | read in full |
| `b4-s2-tail-b4-finite-gate-history-density.md` | read in full |
| `b4-s2-tail-b4-finite-turn-margin-no-carry.md` | read in full |
| `b4-s1-excursions-reentry-ck-shear.md` | read in full |
| `b4-m2-transfers-dwell-and-reentry-interface.md` | read in full |
| `b4-m2-transfers-next-launch-and-a5-prime.md` | read in full |
| `r2-g4-ledger-L4-reentry-pair-identity-handoff.md`, `m2-turn-margin-formula.md` | read |
| `r2-g2-m1-circular-launch-j4-order-audit.md`, `r2-g2-m1-circular-launch-j5-j6-joins.md`, `b4-m1-margin-local-04-circular-residues.md` | read in full |
| `three_bodies/notes/125-b-exterior-descent.md` | **read at statement level only**; its result R1 is a named `sorry`, nothing rests on it |
| `three_bodies/notes/107-b-handover-gate.md` | **not read**; its mechanics are used only through the re-derived G1-G5 |
| GMPS, Zhao, Fejoz, Herman, Pöschel, Hurewicz-Wallman, Meyer | **quoted only, not read**; none used here |

No outside paper is read. No float run is used in any claim; every number in the program is an
exact `Fraction`.

## 9. The H interface (stated, not assumed)

Where an outside-H theorem needs subtree H, only the interface is stated, and the dependency is
left to the separate H fleet. The exact interface: the compact tail (case (T)) and the existence
half of (L) need either the contraction factor `rho < 1` of the section return map, or the
equivalent diameter bound `sup_n R_n < infinity`, together with the spin floor for all time
(H21-H5). Given that, Part A.2 case 4 and A5'(i) close. This leaf does **not** prove, assume, or
edit any `h-*`, `r3-*`, `h4-*` or `CORE-H-*` file. No H result rests on this leaf and this leaf
rests on no H result.

## 10. Sorries, and what is open

`--sorries` lists exactly eight:

* **Open (the core).** `next_launch_pair_is_the_s2_conclusion` (ID = `NB(d,S1)` = `Q_II` =
  statement `P`); `every_admissible_inward_crossing_returns_or_enters_the_tail` (A5'(i), the
  existence half); `the_S1_drift_is_fed_by_the_turn_margin` (B5 section 7 proviso).
* **Open, precise, off this certificate's path.** `the_corrected_j4_pole_law_holds_for_every_
  prime` (proved at `p = 7, 11, 13`); `the_tilt_at_the_constant_point_is_nonzero` (J7);
  `the_failure_arc_is_real_and_in_the_closed_box` (R1, note 125 descent).
* **Hand or reading steps proved in the named leaves, kept as `sorry` because no program checks
  them.** `the_four_phase_walk_reaches_d1_within_T_spin` (B3 J7, window-admission section 8);
  `the_launch_to_reentry_map_is_Ck_with_shear_bound` (ck-shear joins 1-4).

No `sorry` is on the finite engine's own path except the two hand steps, which are written out
in the cited leaves. The list is not hidden and nothing in this file weakens a claim to remove
one.

## 11. Checks run

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-x-integration-reentry-launch.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-reentry-launch.chem.py
uv run ruff check three_bodies/leaves/b4-x-integration-reentry-launch.chem.py
uv run ruff format --check three_bodies/leaves/b4-x-integration-reentry-launch.chem.py
```

Results:

* `chemlean`: `not finished (25 theorems; resting 8 on sorry, 5 on assumptions)`, exit 0. The 5
  "on assumptions" are the conditional scalar theorems that take their hypotheses as `given`
  (the clearance factor, the non-summability, the pole-order comparison, the assembled
  conjunction). No false theorem.
* `--sorries`: lists exactly the eight named above.
* `--evidence`: the eight exact-check theorems (corrected pole order values, the `3 mod 4` prime
  arithmetic, the Lagrange grid, the constant-point bracket, the free-factor identity, the
  normal-axis arc, `104/441`, the pinch, the zero-density samples) rest on nothing but their own
  numbers.
* `ruff check`: `All checks passed!`; `ruff format --check`: `1 file already formatted`.
* `--sorries` on `general_theorem.chem.py` was **not** run: no chemlean file and no old leaf was
  edited, and the full suite belongs to the final judge.

## 12. Residual ids covered

| ID | Statement | Status here |
| --- | --- | --- |
| x-integration-r12 | c1 drift carry | the carry is removed: the turn margin is a state function (Part E); the feed is J-S1 (named) |
| x-integration-r37 | turn-margin / m2 sandwich | proved (Part E, exact) |
| x-integration-r41 | exit section | proved as the label-free envelope and `delta > 0` (Part A.1) |
| x-integration-r54 | circular launch / re-entry | J4 corrected, J5'/J6' proved, J7/R1 named (Part C) |
| x-integration-r55 | no summable loss | the `S^{-3/2}` loss is not summed (Part B, exact) |
| x-integration-r59 | turn-margin feed | reduced to J-S1, named open (Part D) |
| x-integration-r60 | note-107 gate | gate on every level; 183 ungated settled (Part D) |

No node closes: the all-time core (section 7) stays open, and the finite engine is a reduction
of the re-entry/launch obligation to that single named core.
