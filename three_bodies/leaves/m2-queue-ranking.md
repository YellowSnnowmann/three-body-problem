# Ranked mechanical micro-ledger queue

The first workflow was stopped at 1000 agent starts. Every one of the 4318 inputs occurs exactly
once after conservative semantic reconciliation; uncertain merges were split.

- Canonical obligations: **4015**.
- Children represented: **145**.
- Children with no dropped source/rule obligation: **0**.
- First four proof shards: **200 obligations each**; 800 total.
- Deferred until these complete: **3215** canonical obligations.

No extracted child is fully strict-completable from eligible obligations alone: every child has at
least one dropped source/rule residual. The queue therefore ranks the fewest TOTAL residuals first.
Closing these mechanical obligations can add strict micro-lemmas but cannot by itself close a child.

| Rank | Child | Mechanical | Dropped | Total |
|---:|---|---:|---:|---:|
| 1 | m2-frozen-reduces-to-M1 | 9 | 14 | 23 |
| 2 | what_is_left_is_open (under parent D; three_bodies/general_theorem.totum.py:322-332, sorry at line 328) | 9 | 16 | 25 |
| 3 | Q (child of parent D): for E<0, NOHIT(d), no positive-speed escape, exactly one of B=[limsup S<inf], O=[limsup S=inf and liminf S<inf], P=[liminf S=inf] holds; the partition is proved, the decision is open. | 9 | 19 | 28 |
| 4 | s1-escape-and-return-endpoint-hypotheses (parent S1, LEAF_B row S1) | 12 | 16 | 28 |
| 5 | H61 (note 185 section 2, "One exponentially accurate coordinate") under parent H6 (note 185 section 1) | 13 | 15 | 28 |
| 6 | T2 | 14 | 14 | 28 |
| 7 | r3-grid-approximation (child under parent R, LEAF_B.md) | 15 | 13 | 28 |
| 8 | H74 | 11 | 18 | 29 |
| 9 | h21-return-map-differentiated | 12 | 17 | 29 |
| 10 | b4-m1-margin-a2-margin-iff-bounded-diameter | 17 | 12 | 29 |
| 11 | m1o-no-summable-shortcut | 18 | 11 | 29 |
| 12 | h5-hyperbolic-max-step | 14 | 17 | 31 |
| 13 | T1 | 15 | 16 | 31 |
| 14 | h773-fifth-pole-determinant-independence | 19 | 12 | 31 |
| 15 | O1 | 14 | 18 | 32 |
| 16 | h43-herman-hypotheses-and-separation | 16 | 16 | 32 |
| 17 | h42-exact-reduced-return | 11 | 22 | 33 |
| 18 | h23-outer-eccentricity-drift | 18 | 15 | 33 |
| 19 | R — Exclude a last outward leg with no return (child of parent B, "Safe and bounded"), under E<0 and NOHIT(d). Ledger written to /home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves/three_bodies/leaves/m1-extract-r.md; no proof program written, no existing file edited. | 17 | 17 | 34 |
| 20 | h16-action-coordinate-identity | 19 | 15 | 34 |
| 21 | m0-confinement-bound (under parent M0) | 21 | 13 | 34 |
| 22 | H71 under H7 | 15 | 20 | 35 |
| 23 | s2-compact-tail-omega-limit under parent S2 (the infinite compact tail and its omega-limit set) | 15 | 20 | 35 |
| 24 | m1o-outside-band-lyapunov | 19 | 16 | 35 |
| 25 | s2-transversal-exit-section (parent S2) | 14 | 22 | 36 |
| 26 | T | 16 | 20 | 36 |
| 27 | s2-switch-certificate-carry (under parent S2) | 17 | 19 | 36 |
| 28 | r7-soft-exclusion-impossible (child of parent R) | 19 | 17 | 36 |
| 29 | h43-herman-normal-form | 21 | 15 | 36 |
| 30 | h77-degenerate-apsidal-cases | 12 | 25 | 37 |
| 31 | a7-section-propagation | 15 | 22 | 37 |
| 32 | P2 — Certify equality at the escape threshold (leaf b4-p-parabolic-b2-computable-separation-equivalence) | 17 | 20 | 37 |
| 33 | H72 | 21 | 16 | 37 |
| 34 | H76 | 21 | 16 | 37 |
| 35 | h24-slow-row-correction-terms | 22 | 15 | 37 |
| 36 | s1-far-gaps-and-pair-identity (parent S1) | 22 | 15 | 37 |
| 37 | s2-compact-spin-bootstrap | 26 | 12 | 38 |
| 38 | h41-averaged-closeness-c8 (leaf serving H41; recorded under parent H4) | 14 | 25 | 39 |
| 39 | T3 | 15 | 24 | 39 |
| 40 | a1-sqrt-independence | 20 | 19 | 39 |
| 41 | h13-slow-binding-rate (child of H1 under H/M1) | 20 | 19 | 39 |
| 42 | m2-band-transfer | 23 | 16 | 39 |
| 43 | h42-area-density-and-crossing | 15 | 25 | 40 |
| 44 | h23-torque-integration-by-parts (child H23 of parent H2) | 18 | 22 | 40 |
| 45 | h22-inner-averaged-rates | 19 | 21 | 40 |
| 46 | h332-section-rates | 20 | 20 | 40 |
| 47 | H65 | 24 | 16 | 40 |
| 48 | a2-radical-sign-sound | 26 | 15 | 41 |
| 49 | h323-diagonal-neighborhood (leaf of H32 under H3) | 26 | 15 | 41 |
| 50 | m1o-trip-net-signed-invariant | 27 | 14 | 41 |
