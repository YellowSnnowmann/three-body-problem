# m1-extract-m1: mechanical micro-ledger for child M1 under parent M

Date: 2026-12-14. Extract step of the mechanical micro-ledger round for child `M1` of parent
`M` in [`LEAF_B.md`](../LEAF_B.md). Read-only: this file is new, no existing leaf, program or
ledger is edited, and no proof program is written. It extracts only elementary obligations that
current chemlean could check as exact algebra, order, substitution or quotient/remainder steps.
Nothing here closes `M1`, `M`, `B`, `H` or `D`, and no row is a self-declared strict closure.

## The exact remaining claim of child M1

`LEAF_B.md`, row `M1` (read): **"Same binary and a returning visit. Propagate membership through
re-entry and the next launch, preserving one common margin. A sum of independent absolute error
bounds can diverge. See [note 108]."** The parent split is in
[`m1-extract-m.md`](m1-extract-m.md): `M` keeps a common positive margin `u_n >= u_* > 0` at
every far turn beyond `S1 = 8P/e`, and `M1` is the same-nearest-pair case.

The claim to split is:

> Let `G = 1`, masses `m_1,m_2,m_3 > 0`, hit distance `d > 0`, `E < 0`, `e = -E`, and
> `P = m_1m_2 + m_1m_3 + m_2m_3`, with `NOHIT(d)` and no final outward leg. Let `{i,j}` be the
> nearest pair at every turn `n >= n0` beyond the section `S1`, `R = |Y|` the far-body distance
> to the pair centre, `r` the pair gap, and `u_n = I(t_n) - E` the turn margin, `I` the Kepler
> energy of `{i,j}`. **M1:** some single `u_* > 0` has `u_n >= u_*` for every `n >= n0`,
> carried through each re-entry and the following launch without summing per-trip losses.

Two routes are on record for this claim, and the ledger separates their mechanical parts: the
bounded-diameter route (`u_n` is a function of the diameter bound, no sum over trips) and the
launch/carry route (a fresh launch margin each trip, plus the pair identity through the compact
phase). The polar-band subcase `H` is the named child of `M1` and is handled only in DROPPED.

## Read basis

- [`LEAF_B.md`](../LEAF_B.md): the tree, rows `M`, `M1`, `H`; the B-to-encounter paragraph.
- [`m1-extract-m.md`](m1-extract-m.md): the directly linked parent extraction. Row IDs `M-*` and
  `M1-*` there are reused for notation; the rows below are M1-specific and do not duplicate them.
- [`b4-m1-margin-a2-margin-iff-bounded-diameter.md`](b4-m1-margin-a2-margin-iff-bounded-diameter.md):
  Theorem A (turn margin iff bounded diameter), Theorem B (launch margin `J`), the factorisation
  `J = (kappa/a)(q-d)(Q-d)` and the `j_*` assembly. Read in full.
- [`b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes.md`](b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes.md):
  the excursion bootstrap, the per-trip bounds `DI`, `De`, the non-summability proposition, the
  carry lemma C2, the Kepler pericentre floor C3 and the `C^k` launch map C4. Read in full.
- [`CORE-c2-m1.md`](CORE-c2-m1.md): the M1 verdict; used only to identify the blockers and the
  outside-band split.
- [`m1-micro-inventory.md`](m1-micro-inventory.md): the list of M1's non-strict children, used to
  confirm the coverage cases below.

No note or outside paper was read. Sources not read are marked in DROPPED; nothing here rests on
a paper.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or geometric hypotheses and whose single step is finite algebra, order, substitution, or
quotient/remainder. It must not need `A06` (FTC2 / integral term former), `A15` (symbolic
trigonometry), wave-integral composition, a cited mathematical source, an unproved read-only
join, external analysis or numerical evidence. A desired conclusion is never used as a
hypothesis: a join's conclusion may appear only as an antecedent of a one-step implication, and
the join itself is listed in DROPPED. No conclusion is weakened and no bound is widened.

Conventions. `c_s` is an explicit positive lower sandwich constant (`104/441` on the K3 route,
`275/686` on the a1 route; only positivity is used). `ecc` is a pair eccentricity, distinct from
the energy magnitude `e = -E`. `kappa = m_i + m_j`, `M0 = kappa + m_k`. `q, Q` are pair
periapsis and apoapsis, `q0, Q0` their launch-osculating values. `DI`, `De`, `eta`, `eps` are
explicit nonnegative scalars. Every row is one step; `show` means `unknown(...)` with
`given(...): return show(...)`; `repeats` is induction.

## Eligible ledger

### Group A: the common turn margin is a function of a diameter bound (Theorem A)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1E-01 | `u_* > 0`, `R > r`, `u >= u_*`, `u (R - r) <= B_k`, `B_k <= B_max` | `R - r <= B_max/u_*` | `u_*(R-r) <= u(R-r) <= B_k <= B_max`; divide by `u_* > 0` |
| M1E-02 | `R <= r`, `u_* > 0`, `B_max >= 0` | `R - r <= B_max/u_*` | left side `<= 0`, right side `>= 0` |
| M1E-03 | `R - r <= B_max/u_*`, `r <= P/e`, `R >= 0`, `r >= 0` | `R <= P/e + B_max/u_*` | `R = r + (R - r)` and add the two bounds |
| M1E-04 | `R <= P/e + B_max/u_*`, `r <= P/e` | `R + r <= 2P/e + B_max/u_*` | add the two bounds |
| M1E-05 | `R <= S'` on the compact phases and at `t = 0`; `R <= P/e + B_max/u_*` at every far turn; `S' = max(S, R(0), P/e + B_max/u_*)`, `S >= 0` | `R(t) <= S'` for every time `t` | finite case split: compact phase, launch, far turn |
| M1E-06 | `R <= S'` for all `t`, `r <= P/e` for all `t`, `d_ik <= R + r`, `d_jk <= R + r`, `r_ij = r` | `max(d_ij, d_ik, d_jk) <= S' + P/e` for all `t` | add the two bounds in each of the three distances |
| M1E-07 | `R <= D`, `R > 0`, `u >= c_s B_k/R`, `B_k >= B_min > 0`, `c_s > 0` | `u >= c_s B_min/D` | `1/R >= 1/D`; multiply by `c_s B_k >= c_s B_min > 0` |
| M1E-08 | `u_* = c_s B_min/D`, `c_s > 0`, `B_min > 0`, `D > 0` | `D = c_s B_min/u_*` and `u_* > 0` | multiply the equality by `D/u_*`; a positive quotient is positive |

### Group B: the launch margin `J` and the fresh `j_*` at each launch (Theorem B)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1E-09 | `q = a(1-ecc)`, `Q = a(1+ecc)`, `kappa > 0`, `a > 0`, `0 <= ecc <= 1`, `d >= 0` | `kappa(q-d)(Q-d)/a = kappa a(1-ecc^2) - 2 kappa d + kappa d^2/a` | substitute `q, Q` and expand |
| M1E-10 | `J = kappa(q0-d)(Q0-d)/a0`, `q0 - d >= delta/2`, `Q0 - d >= delta/2`, `0 < a0 <= a_hi`, `kappa, delta > 0` | `J >= kappa(delta/2)^2/a_hi` | product of the two lower bounds; `1/a0 >= 1/a_hi` |
| M1E-11 | `Q0 = a0(1+ecc)`, `q0 = a0(1-ecc)`, `a0 > 0` | `Q0 = 2 a0 - q0` | expand and collect |
| M1E-12 | `Q0 = 2 a0 - q0`, `a0 >= q0`, `q0 - d >= delta/2`, `d >= 0` | `Q0 - d >= delta/2` | `Q0 = 2a0 - q0 >= q0`, so `Q0 - d >= q0 - d` |
| M1E-13 | `J = kappa(q-d)(Q-d)/a`, `Q = 2a - q`, `q <= a`, `q >= d >= 0`, `kappa > 0` | `J <= 2 kappa (q - d)` | `Q - d <= Q <= 2a`, so `(Q-d)/a <= 2` |
| M1E-14 | `3 j_*/4 <= J`, `J <= 2 kappa (q-d)`, `j_*, kappa > 0` | `q - d >= 3 j_*/(8 kappa)` | chain, then divide by `2 kappa > 0` |
| M1E-15 | `q - d >= 3 j_*/(8 kappa)`, `j_*, kappa > 0`, `r >= q` | `r >= d + j_*/(4 kappa)` | `3/8 >= 1/4`; `r >= q >= d + j_*/(4kappa)` |
| M1E-16 | `q0 = a0(1-e0)`, `q = a(1-e)`, `abs(a-a0) <= Da`, `abs(e-e0) <= De`, `0 <= e0 <= 1`, `0 < a <= a_hi` | `q0 - q <= Da + a_hi De` | `q0-q = (a0-a)(1-e0) + a(e-e0)`; bound `(1-e0) <= 1` and `a <= a_hi` |
| M1E-17 | `q0 - eps <= m <= q0 + eta`, `eps, eta >= 0`, `eps0 = max(eta, eps)` | `abs(m - q0) <= eps0` | split on the sign of `m - q0` |
| M1E-18 | `m >= d + delta`, `m <= q0 + eps0`, `eps0 <= delta/2` | `q0 >= d + delta/2` | `q0 >= m - eps0 >= d + delta - delta/2` |
| M1E-19 | `T = S^{3/2}`, `S > 0`, `K > 0`, `delta > 0`, `T >= 2K/delta` | `2K/T <= delta` | divide `2K <= T delta` by `T > 0` |
| M1E-20 | `0 <= x <= 1` | `(1 - x/2)^2 >= 1 - x` | difference equals `x^2/4 >= 0` |
| M1E-21 | `E3 > 0`, `a = M0/(2E3)`, `0 <= x <= 1`, `e = sqrt(1-x)`, `1 - e >= x/2`, `h^2 = x M0^2/(2E3)`, `M0 > 0`, `R_min = a(1-e)` | `R_min >= h^2/(2M0)` | `R_min >= a x/2 = x M0/(4E3) = h^2/(2M0)` |
| M1E-22 | `h^2 >= 2 M0 R_c`, `M0 > 0`, `R_c > 0`, `R_min >= h^2/(2M0)` | `R_min >= R_c` | divide by `2M0 > 0`, then chain |

### Group C: per-trip loss and the divergence of an absolute-error sum

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1E-23 | `u = I - E`, `u_0 = I_0 - E`, `abs(I - I_0) <= DI`, `DI >= 0` | `u >= u_0 - DI` | `I >= I_0 - DI`; subtract `E` |
| M1E-24 | `u_0` real, `DI >= 0`, `u_{k+1} >= u_k - DI` for all `k`, base `u_0 >= u_0` | `u_n >= u_0 - n DI` for every `n >= 0` | induction on `n` (`repeats`) |
| M1E-25 | `DI = D_0 S^{-3}`, `D_0 > 0`, `S > 0` | `DI > 0`, `D_0 = DI S^3` | positive quotient; multiply back |
| M1E-26 | `DI = D_0 S^{-3}`, `D_0, S, u_0 > 0`, integer `N > u_0 S^3/(2 D_0)` | `2 N DI > u_0` | `N DI > (u_0 S^3/(2D_0)) D_0 S^{-3} = u_0/2`; double |

### Group D: carrying the same pair and margin through re-entry to the next launch

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| M1E-27 | `kappa = m_i + m_j`, `m_i, m_j > 0`, `c = max(m_i,m_j)/kappa` | `0 < c < 1` | `max(m_i,m_j) < kappa`; divide by `kappa > 0` |
| M1E-28 | `r_ik >= R - c r`, `r_jk >= R - c r`, `R >= R_c`, `r <= r_max`, `R_c - c r_max > r_max`, `r_ij = r`, `c >= 0` | `r_ik > r_ij` and `r_jk > r_ij` | `R - c r >= R_c - c r_max > r_max >= r` |
| M1E-29 | `products` `DR.Dphi` with `abs(DR.Dphi) <= K`, `R' >= v_min > 0`, `Dtau = -(DR.Dphi)/R'` | `abs(Dtau) <= K/v_min` | `abs(Dtau) = abs(DR.Dphi)/R' <= K/v_min` |
| M1E-30 | `u_n >= m > 0` at the first turn `n0`; `u_n >= m` implies `u_{n+1} >= m` for all `n >= n0` | `u_n >= m > 0` for every `n >= n0` | induction on the trip index (`repeats`) |
| M1E-31 | `u_* = c_s B_min/D`, `c_s, B_min, D > 0`, `B_max > 0` | `u_* > 0` and `B_max/u_* > 0` | positive quotient of positives; quotient of positives |

## Coverage of every case of M1

| Case of the M1 claim | Eligible rows | Status of the case |
|---|---|---|
| Turn margin `<->` bounded diameter; one margin from the bound, no sum over trips | M1E-01 to M1E-08 | eligible conditional on the sandwich, the pointwise distance facts and the turn convention, all DROPPED (D-M1-03, D-M1-04, D-M1-05) |
| Same binary at a far turn and across one excursion | M1E-01, M1E-27, M1E-28 | eligible conditional on the far-gap inequality and the turn convention, DROPPED (D-M1-04, D-M1-05) |
| Re-entry / compact phase: the launch pair stays nearest | M1E-27, M1E-28 | eligible given the annulus `R >= R_c` and the inner floor `r <= r_max`; supplying those floors is DROPPED (D-M1-10) |
| Next launch: a fresh launch margin `J >= j_* > 0` | M1E-09 to M1E-22 | eligible conditional on the one-period proximity and the element drift, DROPPED (D-M1-06, D-M1-07) |
| Carry the same margin across every trip (the "one common margin") | M1E-23, M1E-24, M1E-30 | eligible as an induction; the per-trip loss bound it consumes is DROPPED (D-M1-06, D-M1-14) |
| "A sum of independent absolute error bounds can diverge" | M1E-25, M1E-26 | eligible arithmetic: the constant per-trip bound has a divergent sum and gives no uniform margin |
| Polar band `H` (high angular momentum, unequal pair) | none | DROPPED in full (D-M1-01) |
| Outside the band, equal inner masses, planar orbits, pair changes | none | DROPPED in full (D-M1-02, D-M1-13, D-M1-15) |
| Strict floor `(i-c)` on the compact phase | none | DROPPED (D-M1-12) |
| Structural set `J` and finite exact start test (node A) | none | DROPPED (D-M1-20) |

No case of `M1` is omitted: each case has either an eligible mechanical part or a DROPPED entry,
and most have both.

## DROPPED (ineligible), with the exact reason

- **D-M1-01. The polar-band child `H` and its descendants.** `LEAF_B.md` H1 to H5, H6 (H61 to
  H66), H7 (H71 to H77, H771 to H774): notes 183 to 187 (cited), invariant-circle/Herman/KAM
  theory, normal forms, two- and three-time-scale matching, the polar torque and averaging. H2/H3
  need integration by parts and symbolic angles. Ineligible: cited sources, external analysis,
  unproved joins, `A06`, `A15` and wave-integral composition.
- **D-M1-02. GMPS and the unequal-pair counterexample route.** Guardia-Martin-Paradela-Seara
  arXiv:2207.14351, the `U`/`LS`/`Theta*` dictionary, the `a2` to `a5` reduction and the
  equal-mass second-order splitting (b4 H6b/H6c, b5 T2). Reads a cited source and unread proofs;
  the equal-mass case is open new mathematics. Ineligible: cited source, unproved joins,
  external analysis.
- **D-M1-03. The turn sandwich `c_s B_k <= u R <= C B_k` at every far apocentre.** Rests on the
  three textbook calculus facts of `c2-m1-a1`/K6 and their own sorries (spectral theorem, Taylor
  remainder, mean value inequality). The constant enters only as the explicit positive `c_s` of
  M1E-07; the derivation is not claimed. Ineligible: cited source and unproved join.
- **D-M1-04. The pointwise geometric facts F2 to F5, K and the far-gap inequality.** The
  unsquared distance bounds `R - r <= d_i,d_j <= R + r`, `r <= P/e`, `R <= diam`,
  `u <= B_k/(R-r)`, the radial-turn kinetic inequality, and `r_ik, r_jk >= R - c r`. They appear
  only as explicit antecedents of M1E-03, M1E-04, M1E-06, M1E-28. Ineligible as facts: unproved
  read-only joins.
- **D-M1-05. The turn convention and `J-turn`.** `R' = 0`, `R'' <= 0` at a turn, `R` is largest on
  a trip at its turn, and the exclusion of a pair-switch kink maximum; plus `RET` (every trip
  ends in a turn) and `NOHIT(d)`. Ineligible: unproved read-only joins. No eligible row converts a
  pointwise bound into an all-time maximum.
- **D-M1-06. The assembled drift `DR`.** The one-excursion element drifts `|Delta s| <= C_s
  S^{-3/2}`, `|Delta I| <= 2 DI`, the excursion bootstrap J-A with its constants `256, 2048,
  2304, 4096/3`, and the exponent-3 barrier. Hand real analysis and ODE estimates. Ineligible:
  external analysis. Only the arithmetic that consumes `DI` (M1E-23 to M1E-26) is eligible.
- **D-M1-07. One-period osculating proximity and Kepler pericentre attainment.** `min r <= q0 +
  eta` and `q(t) >= q0 - eps` with `eta, eps = O(S^{-3/2})`, and the hand join that a Kepler
  ellipse attains its pericentre within one period. Ineligible: external analysis and a cited
  textbook fact. Only its scalar consequences M1E-17, M1E-18 and the algebra M1E-09 to M1E-16 are
  eligible.
- **D-M1-08. The energy exponent-3 sharpness and Lemma AV.** The averaged remainder dropping
  below the boundary term, the exact `Delta I` identity, and the symmetric excursion's zero-drift
  witness. The identity is over an integral and its average is external analysis. Ineligible:
  `A06`, external analysis.
- **D-M1-09. Existence and uniqueness of the symmetric excursion.** Construction of an admitted
  launch with `R'' < 0` above the section and closing the bootstrap. Ineligible: ODE existence and
  uniqueness, external analysis.
- **D-M1-10. The compact-phase pair identity flanks.** A lower bound on the compact-phase angular
  momentum `h` (the non-plunge threshold) and the inner floor `r <= r_max`. Neither follows from
  the re-entry box; the tide there is `O(1)`. Ineligible: external analysis, open (`the_compact_
  phase_pair_identity`).
- **D-M1-11. The launch map `C^k` and its uniform bounds.** The implicit-function theorem at the
  transversal crossing, the variational recursion, the fast Kepler phase's `exp(Lam T)` bound and
  the polynomial slow part of `Phi_exc`. Ineligible: external analysis (IFT, ODE variational
  equations). Only the scalar reciprocal bookkeeping M1E-29 is eligible.
- **D-M1-12. The strict floor `(i-c)` (node S2).** Every compact-phase gap `>= d + delta_c` with
  `delta_c > 0`, including an infinite compact tail. Open; not implied by the turn margin. Ineligible:
  external analysis and open S2.
- **D-M1-13. The `m1o` leaves.** Re-entry same-pair gap floor, equal-mass octupole vanishing,
  quadrupole secular classification, equal-mass circular launch, outside-band Lyapunov, trip-map
  normal form, trip-net signed invariant. Cited notes, analytic estimates, external KAM/Nekhoroshev,
  named sorries and open reductions. Ineligible: cited sources, external analysis.
- **D-M1-14. The per-trip loss derivation.** The bounds `2 DI = O(S^{-3})`, `2 De = O(S^{-3/2})`,
  the sharp coefficient `(9 sqrt2/20) mu a_0^2 e_0^2/sqrt(Gamma)`, and the elapsed-time Lemma L.
  Ineligible: external analysis. The M1E-25/M1E-26 arithmetic takes `DI = D_0 S^{-3}` only as an
  explicit scalar antecedent.
- **D-M1-15. Pair changes and the level counts.** The 188/195 gated-level table, the dwell count,
  the jump `|J_i| < 2S/d`, `F` finiteness on ungated levels, B6 summable loss, and the
  Chenciner-Montgomery figure-eight (quoted, not read). Ineligible: cited source, numerical/table
  evidence and open reductions.
- **D-M1-16. Numerical evidence of every kind.** The 195 starts, the 400 random states, the 200000
  draws, H's numerical order tests, float/`Decimal` runs and finite integration. Numerical evidence
  only; it decides nothing.
- **D-M1-17. Cited sources.** GMPS (arXiv:2207.14351), Herman, KAM, Nekhoroshev, Arnold diffusion,
  notes 16/41/89/105/107/108/109/143/180/182/183 to 187, Chenciner-Montgomery, Marchal-Bozis,
  Murray-Dermott, Volterra/Gronwall, and the textbook Kepler facts. Cited mathematical sources;
  not read or not derived here.
- **D-M1-18. `A06`, `A15` and wave-integral composition.** FTC2 / any integral term former,
  symbolic trigonometry, and any wave-integral atom. Explicitly excluded by the round rule. No
  eligible row uses one.
- **D-M1-19. Unproved read-only joins.** J-def, J-pair, J-sandwich, J-split, J-turn, J-eq, J-osc,
  J-force, J-A, J-even, J-AV, J-NP, J-pinch, J-peri, MOD, DR, and the C3 standard ODE joins (smooth
  flow, IFT at a transversal crossing, variational recursion). Ineligible: unproved read-only joins.
  They appear only as explicit scalar antecedents where an eligible row states their consequence.
- **D-M1-20. The structural invariant set `J` and the finite exact start test.** Node A's "exact
  input and a specified family or invariant set" and its acceptance/coverage. Ineligible: external
  analysis and open node A/T3.

## Boundary

This ledger is a mechanical decomposition, not a proof of `M1`. It proves no dynamical fact: no
invariant set, no confinement, no re-entry, no compact-phase pair identity, no polar band, no
per-trip drift. It decides no rational start and closes no node. Every eligible row is one exact
implication, conditional on the dropped joins and child conclusions named above. No strict closure
is claimed. `--sorries` on `general_theorem.chem.py` is unchanged: the sole parent `sorry`
remains `what_is_left_is_open`.
