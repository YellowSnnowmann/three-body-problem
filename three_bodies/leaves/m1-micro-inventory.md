# m1-micro-inventory: blocked parents and non-strict children

Date: 2026-12-14. This is the Inventory step of the mechanical micro-ledger round. It is
read-only: no proof, program, ledger or totum file is edited. It recomputes the bottom-up
Leaf B/H dependency graph from the current worktree and records every non-strict child of
each blocked parent. H8 scalar-action and H8 vector-tide are excluded because the
coordinator adds those synthetic children separately.

## Result

- **Blocked parents: 24.** They are exactly the 24 nodes with no strict closure in the
  current graph: D, F, Q, B, P, O, T, A, S, S1, S2, R, M, M0, M1, M2, H, H1, H2, H3,
  H4, H5, H6, H7. The count matches the audits' 24; none was forced.
- **Ready parents: 0. Strict parents: 0.** No parent has every required child
  independently strict. This agrees with `SHARED-JOIN-AUDIT.md` (`strict_parents=[]`,
  `ready=[]`), `H-CLOSURE.md` (`no ready parents`) and `H-README.md` (`0 strict H nodes`).
- **Strict registry used: 465 leaves (219 H, 246 non-H), 0 tree nodes.** The final reconciled
  strict set has 465 independently audited leaves. The mechanical manifest
  `M2-STRICT-REGISTRY.md` records 438 of them (192 H, 246 non-H), including the reconciled
  non-H rows g0645, g1589, g2032 and g3441, and excluding the later-refuted g0477 and g0953. The
  remaining 27 are the older H leaves (26 older H leaves plus the scalar-action package)
  recorded in `H-README.md`, `H-CLOSURE.md` and `SHARED-JOIN-AUDIT.md`. Every non-H strict leaf
  is in the mechanical manifest. Author `proved` labels and `strict_closed=true` author claims
  are not counted unless independently checked.
- **Every child below is non-strict.** No canonical direct child of these 24 parents is a strict
  leaf. The 465 strict rows are micro-obligations or join pieces, not whole child leaves, and
  `M2-STRICT-REGISTRY.md` states that no consumer or parent is promoted by them. Each of the 143
  child obligations still carries a named `sorry`, a read join or an open reduction. The **143-child
  graph below is still the current graph** and is unchanged.
- Child count (non-strict): 143.

## Evidence base

Read: `LEAF_B.md`, `CONTINUE.md`, `three_bodies/leaves/H-README.md`, `H-CLOSURE.md`,
`SHARED-JOIN-AUDIT.md`, `MECHANICAL-PROGRESS.md`, `README.md`, `ROUND2.md`,
`B-NONH-AUDIT.md`, `H-ROUND3.md`, the linked `K3-K4-MICRO-LEDGER.md` and
`K7-MICRO-LEDGER.md`, and the current leaf `.md`/`.totum.py` files and H-README H tables.
Strict status was taken only from the independent registry, never from a leaf header.

## The 24 blocked parents and their non-strict children

### D (4 non-strict children)

| Child ID | Markdown | Program | Evidence |
| --- | --- | --- | --- |
| `F` | `LEAF_B.md` | `—` | subnode F, open |
| `Q` | `LEAF_B.md` | `—` | subnode Q, open |
| `T` | `LEAF_B.md` | `—` | subnode T, open |
| `what_is_left_is_open` | `three_bodies/general_theorem.totum.py` | `three_bodies/general_theorem.totum.py` | sole direct sorry at line 328 |

### F (3 non-strict children)

| Child ID | Markdown | Program | Evidence |
| --- | --- | --- | --- |
| `F1` | `three_bodies/leaves/b4-f-foundations-validated-tracking.md` | `three_bodies/leaves/b4-f-foundations-validated-tracking.totum.py` | exact sign and finite tracking; validated-prefix open |
| `F2` | `three_bodies/leaves/b4-f-foundations-three-kinds-and-search-joins.md` | `three_bodies/leaves/b4-f-foundations-three-kinds-and-search-joins.totum.py` | hit or positive-speed escape; model-to-code open |
| `F3` | `three_bodies/leaves/b4-f-foundations-f3-clearance-of-parabolic-orbits.md` | `three_bodies/leaves/b4-f-foundations-f3-clearance-of-parabolic-orbits.totum.py` | zero-energy classification and clearance; clearance open |

### Q (3 non-strict children)

| Child ID | Markdown | Program | Evidence |
| --- | --- | --- | --- |
| `B` | `LEAF_B.md` | `—` | subnode B |
| `P` | `LEAF_B.md` | `—` | subnode P |
| `O` | `LEAF_B.md` | `—` | subnode O |

### B (4 non-strict children)

| Child ID | Markdown | Program | Evidence |
| --- | --- | --- | --- |
| `A` | `LEAF_B.md` | `—` | subnode A |
| `S` | `LEAF_B.md` | `—` | subnode S |
| `R` | `LEAF_B.md` | `—` | subnode R |
| `M` | `LEAF_B.md` | `—` | subnode M |

### P (3 non-strict children)

| Child ID | Markdown | Program | Evidence |
| --- | --- | --- | --- |
| `P1` | `three_bodies/leaves/b4-p-parabolic-a5-section-admissibility-and-critical-shot.md` | `three_bodies/leaves/b4-p-parabolic-a5-section-admissibility-and-critical-shot.totum.py` | locate last outward leg; certified prefix open |
| `P2` | `three_bodies/leaves/b4-p-parabolic-b2-computable-separation-equivalence.md` | `three_bodies/leaves/b4-p-parabolic-b2-computable-separation-equivalence.totum.py` | equality at escape threshold; no exact certificate |
| `P3` | `three_bodies/leaves/b4-p-parabolic-a7-limit-binary-exists-corrected-rate.md` | `three_bodies/leaves/b4-p-parabolic-a7-limit-binary-exists-corrected-rate.totum.py` | future clearance of the remaining binary; tail open |

### O (3 non-strict children)

| Child ID | Markdown | Program | Evidence |
| --- | --- | --- | --- |
| `O1` | `three_bodies/leaves/b4-o-oscillatory-a1-rational-start.md` | `three_bodies/leaves/b4-o-oscillatory-a1-rational-start.totum.py` | infinitely many returns of this orbit |
| `O2` | `three_bodies/leaves/b4-o-oscillatory-a5-peak-divergence.md` | `three_bodies/leaves/b4-o-oscillatory-a5-peak-divergence.totum.py` | subsequence of peaks diverges |
| `O3` | `three_bodies/leaves/b4-o-oscillatory-b8-gate-pairchange.md` | `three_bodies/leaves/b4-o-oscillatory-b8-gate-pairchange.totum.py` | transitions through close encounters |

### T (3 non-strict children)

| Child ID | Markdown | Program | Evidence |
| --- | --- | --- | --- |
| `T1` | `three_bodies/leaves/b4-t-termination-soundness-ledger.md` | `three_bodies/leaves/b4-t-termination-soundness-ledger.totum.py` | every accepted certificate implies its answer |
| `T2` | `three_bodies/leaves/b4-t-termination-finite-validation-dovetail.md` | `three_bodies/leaves/b4-t-termination-finite-validation-dovetail.totum.py` | finite enumeration and validation |
| `T3` | `three_bodies/leaves/b4-t-termination-coverage.md` | `three_bodies/leaves/b4-t-termination-coverage.totum.py` | coverage of every rational input |

### A (8 non-strict children)

| Child ID | Markdown | Program | Evidence |
| --- | --- | --- | --- |
| `a1-sqrt-independence` | `three_bodies/leaves/a1-sqrt-independence.md` | `three_bodies/leaves/a1-sqrt-independence.totum.py` | admission leaf; non-strict |
| `a2-radical-sign-sound` | `three_bodies/leaves/a2-radical-sign-sound.md` | `three_bodies/leaves/a2-radical-sign-sound.totum.py` | admission leaf; non-strict |
| `a3-multiquad-reduction` | `three_bodies/leaves/a3-multiquad-reduction.md` | `three_bodies/leaves/a3-multiquad-reduction.totum.py` | admission leaf; non-strict |
| `a4-sign-tower` | `three_bodies/leaves/a4-sign-tower.md` | `three_bodies/leaves/a4-sign-tower.totum.py` | admission leaf; non-strict |
| `a5-kepler-state-table` | `three_bodies/leaves/a5-kepler-state-table.md` | `three_bodies/leaves/a5-kepler-state-table.totum.py` | admission leaf; non-strict |
| `a6-parametric-family-qe` | `three_bodies/leaves/a6-parametric-family-qe.md` | `three_bodies/leaves/a6-parametric-family-qe.totum.py` | admission leaf; non-strict |
| `a7-section-propagation` | `three_bodies/leaves/a7-section-propagation.md` | `three_bodies/leaves/a7-section-propagation.totum.py` | admission leaf; non-strict |
| `b4-a-admission-assembled-predicate` | `three_bodies/leaves/b4-a-admission-assembled-predicate.md` | `three_bodies/leaves/b4-a-admission-assembled-predicate.totum.py` | no single admission predicate; assembled predicate open |

### S (2 non-strict children)

| Child ID | Markdown | Program | Evidence |
| --- | --- | --- | --- |
| `S1` | `LEAF_B.md` | `—` | subnode S1 |
| `S2` | `LEAF_B.md` | `—` | subnode S2 |

### S1 (8 non-strict children)

| Child ID | Markdown | Program | Evidence |
| --- | --- | --- | --- |
| `s1-far-gaps-and-pair-identity` | `three_bodies/leaves/s1-far-gaps-and-pair-identity.md` | `three_bodies/leaves/s1-far-gaps-and-pair-identity.totum.py` | S1 leaf; non-strict |
| `s1-tidal-force-and-potential-bounds-general` | `three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.md` | `three_bodies/leaves/s1-tidal-force-and-potential-bounds-general.totum.py` | S1 leaf; non-strict |
| `s1-spin-and-energy-drift-whole-excursion` | `three_bodies/leaves/s1-spin-and-energy-drift-whole-excursion.md` | `three_bodies/leaves/s1-spin-and-energy-drift-whole-excursion.totum.py` | S1 leaf; non-strict |
| `s1-averaging-remainder-many-revolutions` | `three_bodies/leaves/s1-averaging-remainder-many-revolutions.md` | `three_bodies/leaves/s1-averaging-remainder-many-revolutions.totum.py` | S1 leaf; non-strict |
| `s1-escape-and-return-endpoint-hypotheses` | `three_bodies/leaves/s1-escape-and-return-endpoint-hypotheses.md` | `three_bodies/leaves/s1-escape-and-return-endpoint-hypotheses.totum.py` | S1 leaf; non-strict |
| `s1-compact-launch-set-interval-validation` | `three_bodies/leaves/s1-compact-launch-set-interval-validation.md` | `three_bodies/leaves/s1-compact-launch-set-interval-validation.totum.py` | S1 leaf; non-strict |
| `s1-degenerate-torque-and-high-eccentricity` | `three_bodies/leaves/s1-degenerate-torque-and-high-eccentricity.md` | `three_bodies/leaves/s1-degenerate-torque-and-high-eccentricity.totum.py` | S1 leaf; non-strict |
| `b4-s1-excursions-parent-assembly` | `three_bodies/leaves/b4-s1-excursions-parent-assembly.md` | `three_bodies/leaves/b4-s1-excursions-parent-assembly.totum.py` | S1 residual group assembly; DR uniform in launch radius open |

### S2 (11 non-strict children)

| Child ID | Markdown | Program | Evidence |
| --- | --- | --- | --- |
| `s2-jacobi-change-map` | `three_bodies/leaves/s2-jacobi-change-map.md` | `three_bodies/leaves/s2-jacobi-change-map.totum.py` | S2 leaf; non-strict |
| `s2-hysteresis-dwell-time` | `three_bodies/leaves/s2-hysteresis-dwell-time.md` | `three_bodies/leaves/s2-hysteresis-dwell-time.totum.py` | S2 leaf; non-strict |
| `s2-transversal-exit-section` | `three_bodies/leaves/s2-transversal-exit-section.md` | `—` | S2 leaf; non-strict |
| `s2-validated-segment-floor` | `three_bodies/leaves/s2-validated-segment-floor.md` | `three_bodies/leaves/s2-validated-segment-floor.totum.py` | S2 leaf; non-strict |
| `s2-exit-margin-lipschitz` | `three_bodies/leaves/s2-exit-margin-lipschitz.md` | `three_bodies/leaves/s2-exit-margin-lipschitz.totum.py` | S2 leaf; non-strict |
| `s2-compact-spin-bootstrap` | `three_bodies/leaves/s2-compact-spin-bootstrap.md` | `three_bodies/leaves/s2-compact-spin-bootstrap.totum.py` | S2 leaf; non-strict |
| `s2-switch-gate-all-levels` | `three_bodies/leaves/s2-switch-gate-all-levels.md` | `three_bodies/leaves/s2-switch-gate-all-levels.totum.py` | S2 leaf; non-strict |
| `s2-switch-certificate-carry` | `three_bodies/leaves/s2-switch-certificate-carry.md` | `three_bodies/leaves/s2-switch-certificate-carry.totum.py` | S2 leaf; non-strict |
| `s2-compact-tail-omega-limit` | `three_bodies/leaves/s2-compact-tail-omega-limit.md` | `three_bodies/leaves/s2-compact-tail-omega-limit.totum.py` | S2 leaf; non-strict |
| `s2-tail-sufficient-invariant` | `three_bodies/leaves/s2-tail-sufficient-invariant.md` | `three_bodies/leaves/s2-tail-sufficient-invariant.totum.py` | S2 leaf; non-strict |
| `b4-s2-tail-b4-analytic-total-s2-and-parent-assembly` | `three_bodies/leaves/b4-s2-tail-b4-analytic-total-s2-and-parent-assembly.md` | `three_bodies/leaves/b4-s2-tail-b4-analytic-total-s2-and-parent-assembly.totum.py` | S2 residual group assembly; spin floor / Q_II open |

### R (9 non-strict children)

| Child ID | Markdown | Program | Evidence |
| --- | --- | --- | --- |
| `r1-parabolic-asymptotics` | `three_bodies/leaves/r1-parabolic-asymptotics.md` | `three_bodies/leaves/r1-parabolic-asymptotics.totum.py` | R leaf; non-strict |
| `r2-hypotheses-at-later-crossings` | `three_bodies/leaves/r2-hypotheses-at-later-crossings.md` | `—` | R leaf; non-strict |
| `r3-grid-approximation` | `three_bodies/leaves/r3-grid-approximation.md` | `three_bodies/leaves/r3-grid-approximation.totum.py` | R leaf; non-strict |
| `r6-forced-eccentricity` | `three_bodies/leaves/r6-forced-eccentricity.md` | `three_bodies/leaves/r6-forced-eccentricity.totum.py` | R leaf; non-strict |
| `r7-soft-exclusion-impossible` | `three_bodies/leaves/r7-soft-exclusion-impossible.md` | `three_bodies/leaves/r7-soft-exclusion-impossible.totum.py` | R leaf; non-strict |
| `r2-g6-r-claim-w` | `three_bodies/leaves/b4-r-return-certificate-obstructions-w-torus-wall.md` | `three_bodies/leaves/b4-r-return-certificate-obstructions-w-torus-wall.totum.py` | R canonical child Claim W; non-circular departure open |
| `r2-g6-r-statement-p` | `three_bodies/leaves/b4-r-return-statement-p-radial-circular.md` | `three_bodies/leaves/b4-r-return-statement-p-radial-circular.totum.py` | R canonical child Statement P; circular first-leg separator open |
| `r2-g6-r-sorry-c` | `three_bodies/leaves/b4-r-return-circular-limit-sorries.md` | `three_bodies/leaves/b4-r-return-circular-limit-sorries.totum.py` | R canonical child sorry C; equal-mass circular order open |
| `b4-r-return-boundary-families` | `three_bodies/leaves/b4-r-return-boundary-families.md` | `three_bodies/leaves/b4-r-return-boundary-families.totum.py` | R residual group; non-strict |

### M (3 non-strict children)

| Child ID | Markdown | Program | Evidence |
| --- | --- | --- | --- |
| `M0` | `LEAF_B.md` | `—` | subnode M0 |
| `M1` | `LEAF_B.md` | `—` | subnode M1 |
| `M2` | `LEAF_B.md` | `—` | subnode M2 |

### M0 (5 non-strict children)

| Child ID | Markdown | Program | Evidence |
| --- | --- | --- | --- |
| `m0-confinement-bound` | `three_bodies/leaves/m0-confinement-bound.md` | `three_bodies/leaves/m0-confinement-bound.totum.py` | M0 leaf; non-strict |
| `m0-pair-floor-from-spin` | `three_bodies/leaves/m0-pair-floor-from-spin.md` | `three_bodies/leaves/m0-pair-floor-from-spin.totum.py` | M0 leaf; non-strict |
| `m0-dichotomy-last-trip` | `three_bodies/leaves/m0-dichotomy-last-trip.md` | `three_bodies/leaves/m0-dichotomy-last-trip.totum.py` | M0 leaf; non-strict |
| `m0-recurrence-excludes-nothing` | `three_bodies/leaves/m0-recurrence-excludes-nothing.md` | `three_bodies/leaves/m0-recurrence-excludes-nothing.totum.py` | M0 leaf; non-strict |
| `m0-tail-spin-floor` | `three_bodies/leaves/m0-tail-spin-floor.md` | `three_bodies/leaves/m0-tail-spin-floor.totum.py` | M0 leaf; non-strict |

### M1 (11 non-strict children)

| Child ID | Markdown | Program | Evidence |
| --- | --- | --- | --- |
| `H` | `LEAF_B.md` | `—` | subnode H, open |
| `m1o-quadrupole-secular-classification` | `three_bodies/leaves/m1o-quadrupole-secular-classification.md` | `three_bodies/leaves/m1o-quadrupole-secular-classification.totum.py` | M1 leaf; non-strict |
| `m1o-equal-mass-octupole-vanishing` | `three_bodies/leaves/m1o-equal-mass-octupole-vanishing.md` | `three_bodies/leaves/m1o-equal-mass-octupole-vanishing.totum.py` | M1 leaf; non-strict |
| `m1o-reentry-same-pair-gap-floor` | `three_bodies/leaves/m1o-reentry-same-pair-gap-floor.md` | `three_bodies/leaves/m1o-reentry-same-pair-gap-floor.totum.py` | M1 leaf; non-strict |
| `m1o-no-summable-shortcut` | `three_bodies/leaves/m1o-no-summable-shortcut.md` | `three_bodies/leaves/m1o-no-summable-shortcut.totum.py` | M1 leaf; non-strict |
| `m1o-equal-mass-circular-launch` | `three_bodies/leaves/m1o-equal-mass-circular-launch.md` | `three_bodies/leaves/m1o-equal-mass-circular-launch.totum.py` | M1 leaf; non-strict |
| `m1o-outside-band-lyapunov` | `three_bodies/leaves/m1o-outside-band-lyapunov.md` | `three_bodies/leaves/m1o-outside-band-lyapunov.totum.py` | M1 leaf; non-strict |
| `m1o-trip-map-normal-form` | `three_bodies/leaves/m1o-trip-map-normal-form.md` | `three_bodies/leaves/m1o-trip-map-normal-form.totum.py` | M1 leaf; non-strict |
| `m1o-trip-net-signed-invariant` | `three_bodies/leaves/m1o-trip-net-signed-invariant.md` | `three_bodies/leaves/m1o-trip-net-signed-invariant.totum.py` | M1 leaf; non-strict |
| `b4-m1-margin-a2-margin-iff-bounded-diameter` | `three_bodies/leaves/b4-m1-margin-a2-margin-iff-bounded-diameter.md` | `three_bodies/leaves/b4-m1-margin-a2-margin-iff-bounded-diameter.totum.py` | M1 residual; margin iff bounded diameter |
| `b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes` | `three_bodies/leaves/b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes.md` | `three_bodies/leaves/b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes.totum.py` | M1 residual; per-trip loss and pair changes |

### M2 (5 non-strict children)

| Child ID | Markdown | Program | Evidence |
| --- | --- | --- | --- |
| `m2-turn-margin-formula` | `three_bodies/leaves/m2-turn-margin-formula.md` | `three_bodies/leaves/m2-turn-margin-formula.totum.py` | M2 leaf; non-strict |
| `m2-gate-exact-decision` | `three_bodies/leaves/m2-gate-exact-decision.md` | `three_bodies/leaves/m2-gate-exact-decision.totum.py` | M2 leaf; non-strict |
| `m2-frozen-reduces-to-M1` | `three_bodies/leaves/m2-frozen-reduces-to-M1.md` | `three_bodies/leaves/m2-frozen-reduces-to-M1.totum.py` | M2 leaf; non-strict |
| `m2-infinite-switches-time` | `three_bodies/leaves/m2-infinite-switches-time.md` | `three_bodies/leaves/m2-infinite-switches-time.totum.py` | M2 leaf; non-strict |
| `m2-band-transfer` | `three_bodies/leaves/m2-band-transfer.md` | `three_bodies/leaves/m2-band-transfer.totum.py` | M2 leaf; non-strict |

### H (5 non-strict children)

| Child ID | Markdown | Program | Evidence |
| --- | --- | --- | --- |
| `H1` | `three_bodies/leaves/H-README.md` | `—` | subnode H1 |
| `H2` | `three_bodies/leaves/H-README.md` | `—` | subnode H2 |
| `H3` | `three_bodies/leaves/H-README.md` | `—` | subnode H3 |
| `H4` | `three_bodies/leaves/H-README.md` | `—` | subnode H4 |
| `H5` | `three_bodies/leaves/H-README.md` | `—` | subnode H5 |

### H1 (9 non-strict children)

| Child ID | Markdown | Program | Evidence |
| --- | --- | --- | --- |
| `h11-diameter-from-spin` | `three_bodies/leaves/h11-diameter-from-spin.md` | `three_bodies/leaves/h11-diameter-from-spin.totum.py` | H1 leaf; non-strict |
| `h312-closest-pair-trap` | `three_bodies/leaves/h312-closest-pair-trap.md` | `three_bodies/leaves/h312-closest-pair-trap.totum.py` | H1 leaf; non-strict |
| `h12-nearest-pair-trapped` | `three_bodies/leaves/h12-nearest-pair-trapped.md` | `three_bodies/leaves/h12-nearest-pair-trapped.totum.py` | H1 leaf; non-strict |
| `h13-slow-binding-rate` | `three_bodies/leaves/h13-slow-binding-rate.md` | `three_bodies/leaves/h13-slow-binding-rate.totum.py` | H1 leaf; non-strict |
| `h14-inner-eccentricity-band` | `three_bodies/leaves/h14-inner-eccentricity-band.md` | `three_bodies/leaves/h14-inner-eccentricity-band.totum.py` | H1 leaf; non-strict |
| `h311-floor-small-eccentricity` | `three_bodies/leaves/h311-floor-small-eccentricity.md` | `three_bodies/leaves/h311-floor-small-eccentricity.totum.py` | H1 leaf; non-strict |
| `h15-traverse-selection` | `three_bodies/leaves/h15-traverse-selection.md` | `three_bodies/leaves/h15-traverse-selection.totum.py` | H1 leaf; non-strict |
| `h313-traverse-extraction` | `three_bodies/leaves/h313-traverse-extraction.md` | `three_bodies/leaves/h313-traverse-extraction.totum.py` | H1 leaf; non-strict |
| `h16-action-coordinate-identity` | `three_bodies/leaves/h16-action-coordinate-identity.md` | `three_bodies/leaves/h16-action-coordinate-identity.totum.py` | H1 leaf; non-strict |

### H2 (8 non-strict children)

| Child ID | Markdown | Program | Evidence |
| --- | --- | --- | --- |
| `h21-equivariant-normal-form` | `three_bodies/leaves/h21-equivariant-normal-form.md` | `three_bodies/leaves/h21-equivariant-normal-form.totum.py` | H2 leaf; non-strict |
| `h21-return-map-differentiated` | `three_bodies/leaves/h21-return-map-differentiated.md` | `three_bodies/leaves/h21-return-map-differentiated.totum.py` | H2 leaf; non-strict |
| `h22-inner-averaged-rates` | `three_bodies/leaves/h22-inner-averaged-rates.md` | `three_bodies/leaves/h22-inner-averaged-rates.totum.py` | H2 leaf; non-strict |
| `h22-spin-rate-and-frame-lock` | `three_bodies/leaves/h22-spin-rate-and-frame-lock.md` | `three_bodies/leaves/h22-spin-rate-and-frame-lock.totum.py` | H2 leaf; non-strict |
| `h23-outer-eccentricity-drift` | `three_bodies/leaves/h23-outer-eccentricity-drift.md` | `three_bodies/leaves/h23-outer-eccentricity-drift.totum.py` | H2 leaf; non-strict |
| `h23-torque-integration-by-parts` | `three_bodies/leaves/h23-torque-integration-by-parts.md` | `three_bodies/leaves/h23-torque-integration-by-parts.totum.py` | H2 leaf; non-strict |
| `h24-slow-row-correction-terms` | `three_bodies/leaves/h24-slow-row-correction-terms.md` | `three_bodies/leaves/h24-slow-row-correction-terms.totum.py` | H2 leaf; non-strict |
| `h24-lambda-assembly-and-saddle` | `three_bodies/leaves/h24-lambda-assembly-and-saddle.md` | `three_bodies/leaves/h24-lambda-assembly-and-saddle.totum.py` | H2 leaf; non-strict |

### H3 (6 non-strict children)

| Child ID | Markdown | Program | Evidence |
| --- | --- | --- | --- |
| `h314-slow-drift-per-revolution` | `three_bodies/leaves/h314-slow-drift-per-revolution.md` | `three_bodies/leaves/h314-slow-drift-per-revolution.totum.py` | H3 leaf; non-strict |
| `h321-secular-alignment-algebra` | `three_bodies/leaves/h321-secular-alignment-algebra.md` | `three_bodies/leaves/h321-secular-alignment-algebra.totum.py` | H3 leaf; non-strict |
| `h322-limit-secular-equations` | `three_bodies/leaves/h322-limit-secular-equations.md` | `three_bodies/leaves/h322-limit-secular-equations.totum.py` | H3 leaf; non-strict |
| `h323-diagonal-neighborhood` | `three_bodies/leaves/h323-diagonal-neighborhood.md` | `three_bodies/leaves/h323-diagonal-neighborhood.totum.py` | H3 leaf; non-strict |
| `h331-spin-mismatch-vanishes` | `three_bodies/leaves/h331-spin-mismatch-vanishes.md` | `three_bodies/leaves/h331-spin-mismatch-vanishes.totum.py` | H3 leaf; non-strict |
| `h332-section-rates` | `three_bodies/leaves/h332-section-rates.md` | `three_bodies/leaves/h332-section-rates.totum.py` | H3 leaf; non-strict |

### H4 (9 non-strict children)

| Child ID | Markdown | Program | Evidence |
| --- | --- | --- | --- |
| `h41-section-chart-uniform` | `three_bodies/leaves/h41-section-chart-uniform.md` | `three_bodies/leaves/h41-section-chart-uniform.totum.py` | H4 leaf; non-strict |
| `h41-averaged-closeness-c8` | `three_bodies/leaves/h41-averaged-closeness-c8.md` | `three_bodies/leaves/h41-averaged-closeness-c8.totum.py` | H4 leaf; non-strict |
| `h41-graph-transform-gap` | `three_bodies/leaves/h41-graph-transform-gap.md` | `three_bodies/leaves/h41-graph-transform-gap.totum.py` | H4 leaf; non-strict |
| `h42-exact-reduced-return` | `three_bodies/leaves/h42-exact-reduced-return.md` | `three_bodies/leaves/h42-exact-reduced-return.totum.py` | H4 leaf; non-strict |
| `h42-area-density-and-crossing` | `three_bodies/leaves/h42-area-density-and-crossing.md` | `three_bodies/leaves/h42-area-density-and-crossing.totum.py` | H4 leaf; non-strict |
| `h43-herman-normal-form` | `three_bodies/leaves/h43-herman-normal-form.md` | `three_bodies/leaves/h43-herman-normal-form.totum.py` | H4 leaf; non-strict |
| `h43-herman-hypotheses-and-separation` | `three_bodies/leaves/h43-herman-hypotheses-and-separation.md` | `three_bodies/leaves/h43-herman-hypotheses-and-separation.totum.py` | H4 leaf; non-strict |
| `h44-tube-entry-growth` | `three_bodies/leaves/h44-tube-entry-growth.md` | `three_bodies/leaves/h44-tube-entry-growth.totum.py` | H4 leaf; non-strict |
| `h44-shadow-and-crossing` | `three_bodies/leaves/h44-shadow-and-crossing.md` | `three_bodies/leaves/h44-shadow-and-crossing.totum.py` | H4 leaf; non-strict |

### H5 (3 non-strict children)

| Child ID | Markdown | Program | Evidence |
| --- | --- | --- | --- |
| `h5-hyperbolic-max-step` | `three_bodies/leaves/h5-hyperbolic-max-step.md` | `three_bodies/leaves/h5-hyperbolic-max-step.totum.py` | H5 leaf; non-strict |
| `h5-two-sided-zero-threshold-decay` | `three_bodies/leaves/h5-two-sided-zero-threshold-decay.md` | `three_bodies/leaves/h5-two-sided-zero-threshold-decay.totum.py` | H5 leaf; non-strict |
| `h5-graph-crossing-contradiction` | `three_bodies/leaves/h5-graph-crossing-contradiction.md` | `three_bodies/leaves/h5-graph-crossing-contradiction.totum.py` | H5 leaf; non-strict |

### H6 (6 non-strict children)

| Child ID | Markdown | Program | Evidence |
| --- | --- | --- | --- |
| `H61` | `three_bodies/notes/185-b-shrinking-band.md` | `—` | no dedicated leaf; note 185 only |
| `H62` | `three_bodies/notes/185-b-shrinking-band.md` | `—` | no dedicated leaf; note 185 only |
| `H63` | `three_bodies/notes/185-b-shrinking-band.md` | `—` | no dedicated leaf; note 185 only |
| `H64` | `three_bodies/notes/185-b-shrinking-band.md` | `—` | no dedicated leaf; note 185 only |
| `H65` | `three_bodies/notes/185-b-shrinking-band.md` | `—` | no dedicated leaf; note 185 only |
| `H66` | `three_bodies/notes/185-b-shrinking-band.md` | `—` | no dedicated leaf; note 185 only |

### H7 (12 non-strict children)

| Child ID | Markdown | Program | Evidence |
| --- | --- | --- | --- |
| `H71` | `three_bodies/notes/186-b-rational-returns.md` | `—` | no dedicated leaf; note 186 only |
| `H72` | `three_bodies/notes/186-b-rational-returns.md` | `—` | no dedicated leaf; note 186 only |
| `H73` | `three_bodies/notes/186-b-rational-returns.md` | `—` | no dedicated leaf; note 186 only |
| `H74` | `three_bodies/notes/186-b-rational-returns.md` | `—` | no dedicated leaf; note 186 only |
| `H75` | `three_bodies/notes/186-b-rational-returns.md` | `—` | no dedicated leaf; note 186 only |
| `H76` | `three_bodies/notes/186-b-rational-returns.md` | `—` | no dedicated leaf; note 186 only |
| `H77` | `three_bodies/notes/186-b-rational-returns.md` | `—` | no dedicated leaf; note 186 only |
| `h771-pole-order-table` | `three_bodies/leaves/h771-pole-order-table.md` | `three_bodies/leaves/h771-pole-order-table.totum.py` | H7 leaf; non-strict |
| `h773-fifth-pole-determinant-independence` | `three_bodies/leaves/h773-fifth-pole-determinant-independence.md` | `three_bodies/leaves/h773-fifth-pole-determinant-independence.totum.py` | H7 leaf; non-strict |
| `h774-apsidal-angle-contradiction` | `three_bodies/leaves/h774-apsidal-angle-contradiction.md` | `three_bodies/leaves/h774-apsidal-angle-contradiction.totum.py` | H7 leaf; non-strict |
| `h77-degenerate-apsidal-cases` | `three_bodies/leaves/h77-degenerate-apsidal-cases.md` | `three_bodies/leaves/h77-degenerate-apsidal-cases.totum.py` | H7 leaf; non-strict |
| `h7-effective-threshold-or-impossibility` | `three_bodies/leaves/h7-effective-threshold-or-impossibility.md` | `three_bodies/leaves/h7-effective-threshold-or-impossibility.totum.py` | H7 leaf; non-strict |

## Exclusions and boundaries

- **H8 scalar-action** and **H8 vector-tide** are excluded per the coordinator; they are
  synthetic children of `H-I-close-to-one` added downstream, not part of this inventory.
- The `b4-*` residual fleets (for example `b4-s1-excursions-*`, `b4-s2-tail-*`) are
  each represented by that group's assembly or canonical leaf, not by every residual
  line. The exact per-file residual stems are listed by prefix in `B-NONH-AUDIT.md` and
  in the group files themselves; every one is non-strict.
- The five K7 micro-parents (`K7-I01a`, `K7-I06a`, `K7-I07a`, `K7-I08a`, `K7-I11a`) are
  not tree-level parents. They wait only on the missing totum rules A06 (definite
  integral/FTC2) and A15 (symbolic trigonometry) and are recorded in
  `MECHANICAL-PROGRESS.md` and `SHARED-JOIN-AUDIT.md`. No local leaf closes them.
- `--sorries` on `general_theorem.totum.py` still lists only `what_is_left_is_open` at
  line 328; this inventory changes no code and adds no sorry.
