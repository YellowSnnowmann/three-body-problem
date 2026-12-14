# CHEMLEAN-GAP-MAP: which missing chemlean features block the 143 open children

Date: 2026-12-14. Read-only mapping. No proof, program or chemlean file was changed. Nothing is committed.

## Retry correction at chemlean 6f04e153

The completed `wf_d78bdf41-092` retry supersedes the optimistic "completable" labels below for the
newly available features. Independent reviews closed **zero** of the eleven attempted children.
Polynomial Taylor/MVT does not cover sine or inverse-distance vector calculus; fixed-rise `hits`
does not cover the original two-sided-rate IVT/traverse claims; explicit finite lists do not express
arbitrary squarefree families or polynomial-term induction. See `FEATURE-RETRY-6f04e153.md` and the
per-child retry reviews for exact blockers. The remaining rows are retained as the original mapping,
not as instructions to repeat the same probes.

## How this was made, and its limits

- Children are the 143 non-strict children of the 24 blocked parents in `m1-micro-inventory.md`.
- Evidence is each leaf's own words: its named `sorry` strings in the `.chem.py`, its "Joins by reading"
  section and status line in the `.md`. Leaf `.md` files are the same in the main checkout and in
  `worktrees/h-polar-leaves` and `worktrees/leaf-b-leaves`; only `H-README.md` differs, and it is not a leaf.
- **One reader, not a fleet.** The request said to put Sonnet agents on all children. This run had no
  agent-spawning tool, so one reader did all 143 from the sorry texts and joins. It did not re-read every
  proof body. Treat a tag as a first pass; a Sonnet pass per leaf could still move some tags.
- A gap "blocks" a child if a named sorry or hand join of the child needs that feature to be a machine
  step. A child can have several gaps. Tags are about what is missing, not whether the maths is true.
- Two non-chemlean labels: `source-join` (a cited paper or note not read; reading would fix it) and
  `math-open` (the leaf says the step is open, false or only a hand proposal). A third label, `other`,
  marks needs outside your list: quantifier elimination, Jordan-Schoenflies and Stokes topology,
  Bezout, rational-function and mod-p algebra, measure theory.
- 22 children are structural: they have no leaf of their own and inherit from their sub-children. They are
  listed at the end and not counted below. 13 more (H61 to H66, H71 to H77) have only a hand note, no leaf; they
  are tagged `math-open` because no leaf or check exists.
- K7 integral micro-parents (K7-I01a etc.) are not among these 143. A06 is merged and A15 and
  wave-integral composition are open PRs (`CHEMLEAN-PR-DRAFTS.md`). Those do not appear as gaps here.

## Ranked summary (121 leaf-bearing or note-only children)

| Rank | Gap | Children blocked | Only chemlean gap (no MO, no SJ) |
|---:|---|---:|---:|
| 1 | series | 38 | 1 |
| 2 | ode-flow | 28 | 0 |
| 3 | events-happen | 22 | 2 |
| 4 | taylor-mvt | 22 | 1 |
| 5 | integrals-ext | 21 | 0 |
| 6 | vectors | 17 | 2 |
| 7 | integers | 14 | 0 |
| 8 | exp-log | 13 | 0 |
| 9 | program-formula | 11 | 1 |
| 10 | finite-sets | 7 | 0 |
| - | source-join (not chemlean) | 56 | - |
| - | math-open (not chemlean) | 55 | - |
| - | other (outside the list) | 8 | - |

Key facts:

- **25 of 121** children need only chemlean gaps. **59** need only chemlean gaps plus reading a source.
  The other 62 carry `math-open` or `other`; a chemlean feature cannot finish them alone.
- **55** children name an open or hand-proposal step, and **56** rest on a note or paper not read or not re-derived. Neither is a chemlean gap.
- `series`, `ode-flow`, `events-happen` and `integrals-ext` lead, but each mostly appears inside leaves that also
  have `math-open`. Their value is as parts of the H-band estimate chains (note 183/184 error bounds).
- The mechanical tally (`m2-blocker-tally.md`) ranks integers first and finite sets second, counting small
  proof obligations. Among these 143 children `integers` is 7th and `finite-sets` last (10th), but both are clean:
  `a1`, `a2`, `a3` hang on one fact, so the two views agree these are small, cheap features.

## Per gap: what filling it would make completable

"Completable" means: if the gap were filled and the leaf's other steps were proved, the leaf has no other
chemlean, math or source gap. "Alone" = this gap is the only one. "+reading" = also needs a source read.

### series (38 children)
- Alone: h23-outer-eccentricity-drift.
- With other chemlean gaps only: s2-validated-segment-floor (ode-flow+taylor-mvt+events-happen+vectors), r6-forced-eccentricity (integrals-ext+ode-flow), m1o-equal-mass-octupole-vanishing (integrals-ext+vectors), h773-fifth-pole-determinant-independence (integers+vectors+finite-sets).
- +reading: r1-parabolic-asymptotics, h21-equivariant-normal-form, h22-inner-averaged-rates, h22-spin-rate-and-frame-lock, h24-slow-row-correction-terms, h314-slow-drift-per-revolution, h322-limit-secular-equations, h332-section-rates, h41-graph-transform-gap, h774-apsidal-angle-contradiction.
- Still blocked by `math-open`/`other` even if filled: 23 (P1, P3, O2, s1-degenerate-torque-and-high-eccentricity, s2-compact-tail-omega-limit, r2-g6-r-statement-p, r2-g6-r-sorry-c, m1o-no-summable-shortcut, m1o-trip-map-normal-form, b4-m1-margin-a2-margin-iff-bounded-diameter, h41-section-chart-uniform, h43-herman-hypotheses-and-separation, H61, H62, ...).

### ode-flow (28 children)
- Alone: none.
- With other chemlean gaps only: s2-validated-segment-floor (taylor-mvt+events-happen+series+vectors), s2-compact-spin-bootstrap (events-happen+vectors), r6-forced-eccentricity (integrals-ext+series), m1o-quadrupole-secular-classification (integrals-ext+program-formula).
- +reading: h12-nearest-pair-trapped, h14-inner-eccentricity-band, h21-return-map-differentiated, h314-slow-drift-per-revolution, h322-limit-secular-equations, h41-averaged-closeness-c8, h5-hyperbolic-max-step.
- Still blocked by `math-open`/`other` even if filled: 17 (F1, P1, P2, T3, a7-section-propagation, s2-compact-tail-omega-limit, s2-tail-sufficient-invariant, b4-r-return-boundary-families, m0-recurrence-excludes-nothing, m0-tail-spin-floor, m1o-reentry-same-pair-gap-floor, b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes, m2-frozen-reduces-to-M1, m2-band-transfer, ...).

### events-happen (22 children)
- Alone: h15-traverse-selection, h313-traverse-extraction.
- With other chemlean gaps only: F2 (program-formula+integers), s2-validated-segment-floor (ode-flow+taylor-mvt+series+vectors), s2-compact-spin-bootstrap (ode-flow+vectors), m0-dichotomy-last-trip (taylor-mvt), h11-diameter-from-spin (vectors), h312-closest-pair-trap (vectors).
- +reading: h311-floor-small-eccentricity.
- Still blocked by `math-open`/`other` even if filled: 13 (F1, P1, P2, O1, a7-section-propagation, s2-transversal-exit-section, b4-s2-tail-b4-analytic-total-s2-and-parent-assembly, b4-m1-margin-a2-margin-iff-bounded-diameter, m2-band-transfer, h5-graph-crossing-contradiction, H71, H74, H75).

### taylor-mvt (22 children)
- Alone: h323-diagonal-neighborhood.
- With other chemlean gaps only: s1-tidal-force-and-potential-bounds-general (vectors), s2-validated-segment-floor (ode-flow+events-happen+series+vectors), s2-exit-margin-lipschitz (vectors), m0-dichotomy-last-trip (events-happen), m2-turn-margin-formula (vectors).
- +reading: s2-hysteresis-dwell-time, h311-floor-small-eccentricity, h23-torque-integration-by-parts, h314-slow-drift-per-revolution, h321-secular-alignment-algebra, h41-averaged-closeness-c8, h41-graph-transform-gap, h43-herman-normal-form, h44-tube-entry-growth.
- Still blocked by `math-open`/`other` even if filled: 7 (F1, F3, P2, a7-section-propagation, s1-degenerate-torque-and-high-eccentricity, h44-shadow-and-crossing, H65).

### integrals-ext (21 children)
- Alone: none.
- With other chemlean gaps only: r6-forced-eccentricity (ode-flow+series), m1o-quadrupole-secular-classification (program-formula+ode-flow), m1o-equal-mass-octupole-vanishing (series+vectors).
- +reading: s1-spin-and-energy-drift-whole-excursion, s1-averaging-remainder-many-revolutions, r1-parabolic-asymptotics, m1o-trip-net-signed-invariant, h22-inner-averaged-rates, h23-torque-integration-by-parts, h322-limit-secular-equations, h332-section-rates.
- Still blocked by `math-open`/`other` even if filled: 10 (P3, s2-tail-sufficient-invariant, r2-g6-r-statement-p, m1o-trip-map-normal-form, b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes, h42-area-density-and-crossing, h43-herman-hypotheses-and-separation, h44-shadow-and-crossing, H61, H63).

### vectors (17 children)
- Alone: s1-far-gaps-and-pair-identity, s2-jacobi-change-map.
- With other chemlean gaps only: s1-tidal-force-and-potential-bounds-general (taylor-mvt), s2-validated-segment-floor (ode-flow+taylor-mvt+events-happen+series), s2-exit-margin-lipschitz (taylor-mvt), s2-compact-spin-bootstrap (ode-flow+events-happen), m0-pair-floor-from-spin (program-formula), m1o-equal-mass-octupole-vanishing (series+integrals-ext), m2-turn-margin-formula (taylor-mvt), h11-diameter-from-spin (events-happen), h312-closest-pair-trap (events-happen), h773-fifth-pole-determinant-independence (integers+series+finite-sets).
- +reading: h24-lambda-assembly-and-saddle.
- Still blocked by `math-open`/`other` even if filled: 4 (m2-frozen-reduces-to-M1, m2-infinite-switches-time, m2-band-transfer, H73).

### integers (14 children)
- Alone: none.
- With other chemlean gaps only: F2 (program-formula+events-happen), a1-sqrt-independence (finite-sets), a2-radical-sign-sound (finite-sets), a3-multiquad-reduction (finite-sets), r3-grid-approximation (exp-log), h773-fifth-pole-determinant-independence (vectors+series+finite-sets).
- +reading: a4-sign-tower, m1o-equal-mass-circular-launch.
- Still blocked by `math-open`/`other` even if filled: 6 (O1, b4-a-admission-assembled-predicate, b4-s2-tail-b4-analytic-total-s2-and-parent-assembly, h42-area-density-and-crossing, H73, h7-effective-threshold-or-impossibility).

### exp-log (13 children)
- Alone: none.
- With other chemlean gaps only: r3-grid-approximation (integers).
- +reading: m1o-trip-net-signed-invariant, h44-tube-entry-growth, h5-hyperbolic-max-step, h5-two-sided-zero-threshold-decay.
- Still blocked by `math-open`/`other` even if filled: 8 (m1o-reentry-same-pair-gap-floor, b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes, h5-graph-crossing-contradiction, H61, H64, H65, H66, h7-effective-threshold-or-impossibility).

### program-formula (11 children)
- Alone: m0-confinement-bound.
- With other chemlean gaps only: F2 (integers+events-happen), m0-pair-floor-from-spin (vectors), m1o-quadrupole-secular-classification (integrals-ext+ode-flow).
- +reading: T2, r2-hypotheses-at-later-crossings.
- Still blocked by `math-open`/`other` even if filled: 5 (F1, T1, T3, b4-s2-tail-b4-analytic-total-s2-and-parent-assembly, H75).

### finite-sets (7 children)
- Alone: none.
- With other chemlean gaps only: a1-sqrt-independence (integers), a2-radical-sign-sound (integers), a3-multiquad-reduction (integers), h773-fifth-pole-determinant-independence (integers+vectors+series).
- +reading: none.
- Still blocked by `math-open`/`other` even if filled: 3 (b4-a-admission-assembled-predicate, b4-s2-tail-b4-analytic-total-s2-and-parent-assembly, b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes).

### Best single-feature payoffs

- **integers + finite-sets together** finish `a1-sqrt-independence`, `a2-radical-sign-sound` and
  `a3-multiquad-reduction` (all hang on one named sorry, "sqrt_independence"). `a4` also needs a source read.
  They feed A and `b4-a-admission-assembled-predicate`, which still carries GMPS and other open parts.
- **vectors** alone finishes `s1-far-gaps-and-pair-identity`, `s2-jacobi-change-map`.
- **taylor-mvt (with vectors)** finishes `s1-tidal-force-and-potential-bounds-general`, `s2-exit-margin-lipschitz`,
  `m2-turn-margin-formula`, `m0-dichotomy-last-trip`, `h323-diagonal-neighborhood`.
- **events-happen** alone finishes `h15-traverse-selection` and `h313-traverse-extraction`; with vectors it
  finishes `h11-diameter-from-spin` and `h312-closest-pair-trap`. These are IVT and first-time statements.
- **exp-log** finishes no child alone. **program-formula** alone finishes only `m0-confinement-bound`.

## Per-child table

Gap codes follow the list. SJ = source-join, MO = math-open, OT = other. Quotes are the leaf's own words.

| Parent | Child | Gaps | Evidence (leaf's words) |
|---|---|---|---|
| F | `F1` | TM OD EH PF SJ MO | "J4 mean value theorem (textbook, quoted not read)"; "J1 Picard-Lindelof ... J5 intermediate value theorem"; "J7 ... Z_Q open"; inventory: "validated-prefix open" |
| F | `F2` | PF IN EH | inventory: "model-to-code open"; "No chemlean theorem about two files' variable names is possible"; floored quotient/remainder identity |
| F | `F3` | TM MO | "attains a positive minimum (compactness); shown in the .md, not in the prover"; "open: decide m(x) > d for every exact rational E = 0 start" |
| P | `P1` | EH OD SE MO | inventory: "locate last outward leg; certified prefix open"; "open by continuous dependence (textbook)"; cone estimate is "new-math" |
| P | `P2` | EH OD TM MO | "the two open searches are computable and halt exactly on (0, v*)"; "uniform computability of the k-th crossing state"; "a computable Lipschitz constant for v*"; "no exact certificate" at equality |
| P | `P3` | SE IX MO | inventory: "future clearance of the remaining binary; tail open"; "J4: H5, a classical solution on [t_c, inf). A hypothesis, not shown" |
| O | `O1` | IN EH MO | "a nonzero whole number has square at least 1"; "3 is not a sum of two rational squares"; "Gauss itinerary of a rational is finite (denominator descent)"; "reduced" |
| O | `O2` | SE SJ MO | "OPEN r18: the uniform strict binding contraction"; "the rational start x0 is admitted to the invariant set ... not a finite test"; "read join: note 143" |
| O | `O3` | MO | "r36 occurrence ... whether the real symmetric passage is a wrong-side tangent maximum" (named sorry, gated by open E*) |
| T | `T1` | PF MO | "open: sigma, that the repo's three composites implement sound formats"; "osculating floor (S1.TRUE_ORBIT)" |
| T | `T2` | PF SJ | "H_S from t1: acceptance of a witness by a format verifier implies the true kind"; J6 "that the repo's integrator is an instance of the scheme is not shown" |
| T | `T3` | OD PF SJ MO | "flow_computable_on_X: validated integration; open"; "witness_search_is_semidecision: textbook Sigma_1"; "h0_Mc: no rational start ... Zariski-dense; open"; "Chazy ... N27 unread" |
| A | `a1-sqrt-independence` | IN FS | "sqrt_independence: hand proof ... for every n and every finite set of squarefree integers" |
| A | `a2-radical-sign-sound` | IN FS | "Lemma a1: sqrt of rationals in pairwise distinct square classes are linearly independent over Q" |
| A | `a3-multiquad-reduction` | IN FS | "a1 sqrt_independence: ... for every finite set of squarefree integers" |
| A | `a4-sign-tower` | IN SJ | "induction on the level of the tower, with the sign rule for x + y sqrt(z)"; Bochnak-Coste-Roy "Not read" |
| A | `a5-kepler-state-table` | MO | "v* is defined by a limit of the motion, may be irrational and is not shown to be algebraic" |
| A | `a6-parametric-family-qe` | SJ OT | "Tarski-Seidenberg quantifier elimination, textbook, not shown here" (quantifier elimination is not on the list) |
| A | `a7-section-propagation` | OD TM EH MO | "standard validated numerics (J1); not read"; "interval Newton with certified monotonicity"; "open; named hand join H-bd" |
| A | `b4-a-admission-assembled-predicate` | IN FS SJ MO | "a1: square roots ... Q-independent"; "a4: the sign tower"; "a6: Tarski-Seidenberg (unread source)"; "GMPS effective Theta*"; "Tail spin floor ... open" |
| S1 | `s1-far-gaps-and-pair-identity` | VE | "Vectors are written by three components. The program checks scalar statements ... That these are the vectors q, Y of the lemma is read"; "reverse triangle inequality (J-vec)" |
| S1 | `s1-tidal-force-and-potential-bounds-general` | TM VE | "Taylor with integral remainder for F(z)=z/|z|^3 along the segment, with the norms 2, 6, 24" |
| S1 | `s1-spin-and-energy-drift-whole-excursion` | IX SJ | "note 87 section 3 (with note 18 tensors M, W1) re-read ... not re-derived, note 18 sections 2-3 not read" |
| S1 | `s1-averaging-remainder-many-revolutions` | IX SJ | "integration by parts along the true orbit; the clock integral I_4 <= K S^(-5/2)"; "from note 87 section 2" |
| S1 | `s1-escape-and-return-endpoint-hypotheses` | MO | "DR is not in the repo. It is a named sorry" (pointwise drift uniform in the turn radius) |
| S1 | `s1-compact-launch-set-interval-validation` | MO | named sorry "grazing_launch_band_outside_the_spin_margin" |
| S1 | `s1-degenerate-torque-and-high-eccentricity` | TM SE MO | "continuity of min B_k in d and strict monotonicity of J0"; "redo note 87 ... with all S^(-5/2) terms kept and remainder O(S^-3)"; "a certificate for tangency of the true flow, or a proof it cannot be recognised" |
| S1 | `b4-s1-excursions-parent-assembly` | MO | "DR uniform in launch radius open"; "the grazing band (an open named sorry)" |
| S2 | `s2-jacobi-change-map` | VE | "proved, with the joins by reading"; "Sources: none read"; inventory: 11 theorems, no sorry; vector algebra by coordinates |
| S2 | `s2-hysteresis-dwell-time` | TM SJ | "J1 ... Lipschitz gaps, intermediate value step, counting. Elementary, by hand"; "J2 ... note 107 section 1 applies to the exchanged pair ... read" |
| S2 | `s2-transversal-exit-section` | EH MO | "gap (adversarial check). Claim A and Part B are wrong as written"; no program |
| S2 | `s2-validated-segment-floor` | OD TM EH SE VE | "validated_enclosure_width_tends_to_zero"; "exit_time_enclosure_by_interval_newton"; "spatial_ks_equations_with_third_body" |
| S2 | `s2-exit-margin-lipschitz` | TM VE | "|F(x) - F(c)| <= sup |grad F| |x - c| along the segment, which lies in the convex box" (calculus by hand) |
| S2 | `s2-compact-spin-bootstrap` | OD EH VE | "J3: continuity argument (open and closed in I) and extension of the solution while the gaps are bounded below"; "J1: the equations of motion for the relative vector" |
| S2 | `s2-switch-gate-all-levels` | MO | "open: from E_jk < -eta W at each band visit, carry the margin to the next launch across a change of nearest binary" |
| S2 | `s2-switch-certificate-carry` | SJ MO | "note_107_gate ... read from note 107, not re-derived"; "carry_margin_across_switches: no bound on the segment length is known" |
| S2 | `s2-compact-tail-omega-limit` | SE OD SJ MO | "omega-limit of a bounded orbit in a compact metric space (textbook)"; "regularised flow is smooth, complete ... (Levi-Civita/KS, textbook, not read)"; "H_I: inf_t I(t) > 0 ... not derived" |
| S2 | `s2-tail-sufficient-invariant` | OD IX SJ MO | "J1: invariant volume on a regular level"; "J2, J5: classification of central configurations (Euler, Lagrange, Moulton; not read)"; "open: arithmetic of rational points on KAM tori"; "wide open (Herman, ICM 1998 ... not read)" |
| S2 | `b4-s2-tail-b4-analytic-total-s2-and-parent-assembly` | IN FS PF EH MO | "a1_radical_sign_independence_and_t1_sign_verifier: decidable exact membership"; "F2_and_a7_finite_engine_convergence"; "NB(d,S1) ... (Pi_1, open)"; "C3_star ... (open)" |
| R | `r1-parabolic-asymptotics` | SE IX SJ | "Chazy 1922, Alekseev, Marchal-Saari (parabolic final motion): not read"; "The three analytic facts that no program checks" |
| R | `r2-hypotheses-at-later-crossings` | PF SJ | "notes 125, 126, 131, 180, 181: not read"; "S4. Join NOHIT as a property of the true orbit to the program's reported"; no program |
| R | `r3-grid-approximation` | IN EL | "floor(y + 1/2) is an integer p with y - 1/2 < p <= y + 1/2"; "h(a+b) <= h(a)+h(b)+log 2 ... h(a) = (1/deg a) log M(a)"; "H(a) <= 2^deg(a) M(a) = (2 e^h)^deg" |
| R | `r6-forced-eccentricity` | IX OD SE | "first-order averaging remainder and Gronwall closure along the exact orbit"; "adiabatic averaging beyond finite order, at equal masses" |
| R | `r7-soft-exclusion-impossible` | SJ | "Chazy 1922 / McGehee, NOT READ"; "Marchal-Saari 1976 ... NOT READ"; "countable sets are Lebesgue null: standard" (measure theory, not on the list) |
| R | `r2-g6-r-claim-w` | SJ MO | "open: 3-dof a posteriori KAM"; "open: hypothesis W (closure(Hit) meets {g>0}?)"; "Herman, ICM 1998 sec. 7 (quoted, not read)"; "Bruns/Poincare, quoted not read" |
| R | `r2-g6-r-statement-p` | SE IX MO | "RESIDUAL OF P. Only two unshown steps remain"; order-six clock coefficient vanishing on the tie set; "TRANSFER (r2 section 5, Theorem T)" |
| R | `r2-g6-r-sorry-c` | SE MO | "O is the subpower-gate first-leg transfer off the exact degeneracy set, and P2 equality on it" |
| R | `b4-r-return-boundary-families` | OD SJ MO | "chain rule on y(t) = lam q(lam^(-3/2) t) ... plus uniqueness of solutions for the collision-free field"; "textbook two-body problem ... not read"; status "reduced" |
| M0 | `m0-confinement-bound` | PF | "proved (textbook) ... the joins below are by reading"; "the program checks the arithmetic only, on the stated givens" |
| M0 | `m0-pair-floor-from-spin` | VE PF | "J1. Lagrange identity ... (chemlean has no vectors here)"; "J2 ... note 41 ... Read"; "Textbook Kepler problem: not read" |
| M0 | `m0-dichotomy-last-trip` | TM EH | "Rolle, strict concavity from R'' < 0, and that R is continuous across R = S1: hand joins, not checked" |
| M0 | `m0-recurrence-excludes-nothing` | OD SJ MO | "Poincare recurrence is textbook and not read in repo form"; "open: an exact rational start near the Euler start that leaves R <= S1" |
| M0 | `m0-tail-spin-floor` | OD SJ MO | "Liouville ... Painleve 1897 ... textbook, not read"; "OPEN: lower bound, from exact data, for the spin of the close pair at every near-encounter" |
| M1 | `m1o-quadrupole-secular-classification` | IX PF OD | "the identity for every (e, i, omega): a computer-algebra run, not repeated here"; "the period is the integral of dx/|x'|"; "the integral of dx / sqrt((x-x1)(x2-x)) over [x1, x2] equals pi" |
| M1 | `m1o-equal-mass-octupole-vanishing` | SE IX VE | "Bernstein: |d/dg P_l(cos g)| <= l ... term-by-term gradient of the Legendre series"; "norm bounds for the primitive of the oscillating degree-4 tensor"; "Poisson brackets" |
| M1 | `m1o-reentry-same-pair-gap-floor` | OD EL MO | "closed form of the C^k variational recursion"; "Gronwall gives |D phi_t| <= exp(Lam t)"; "a common margin over all trips: cancellation of the per-trip spin drifts" |
| M1 | `m1o-no-summable-shortcut` | SE MO | "universal N in the dyadic block bound"; "block alternation"; "realisability of the divergent class member by the actual averaged map; deliberately open" |
| M1 | `m1o-equal-mass-circular-launch` | IN SJ | "one prime p = 3 mod 4 with residue field F_(p^f) suffices"; "every prime p >= p0: the averaging identity ... by hand"; "note 181 ... (read only)" |
| M1 | `m1o-outside-band-lyapunov` | MO | "existence of a T-invariant compact set avoiding Z_delta; deliberately open"; "the given rational start belongs to the invariant set; no argument is known" |
| M1 | `m1o-trip-map-normal-form` | IX SE MO | "averaging to every order with explicit exponent over a leg of length S^(3/2)"; "domain of T: the open set of transversal next crossings"; status "reduced" |
| M1 | `m1o-trip-net-signed-invariant` | IX EL SJ | "explicit constant in the second integration by parts"; "J4. Adiabatic invariance with exponentially small error"; "Neishtadt 1981/84 recalled, NOT read" |
| M1 | `b4-m1-margin-a2-margin-iff-bounded-diameter` | SE EH MO | "DR: one-excursion drift with exponent 3/2, uniform in B"; "one-period osculating proximity: min r <= q0 + eta ... O(S^-3/2)" |
| M1 | `b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes` | IX EL OD FS MO | "averaged remainder below the boundary term (Lemma AV)"; "replace exp(Lam T) by a Kepler-shear bound uniform over trips"; "per-level finiteness of nearest-pair changes on the 188 ungated levels" |
| M2 | `m2-turn-margin-formula` | TM VE | "the energy of three bodies in Jacobi variables"; "Taylor remainder of 1 / |x| along the pair segment, Hessian norm 2 / |x|^3" ("standard calculus") |
| M2 | `m2-gate-exact-decision` | SJ MO | "the mechanics of note 107 sections 1 and 2"; "m2-band-transfer: every change of pair through a bound jk interval keeps the margin" |
| M2 | `m2-frozen-reduces-to-M1` | OD VE SJ MO | "hand: Jacobi equations, tide bound, rates of e and c, and the continuity argument"; "m1-fixed-pair-margin: M1 for one fixed pair in Case II"; "note 107" |
| M2 | `m2-infinite-switches-time` | VE SJ MO | "jacobi_split: textbook kinetic-energy split in Jacobi variables"; "note 107 sections 1 and 2"; "switch intervals versus turns beyond S1: ill-posed" |
| M2 | `m2-band-transfer` | OD EH VE SJ MO | "existence of a safe backward orbit from the explicit crossing state to a turn"; "existence or absence of unbounded returns at negative energy (node O)" |
| H1 | `h11-diameter-from-spin` | VE EH | "J2: |s|<=r|u|, |h|<=R|V|"; "J3: gaps are continuous in time and obey the triangle inequality, so a tie of nearest gaps is an interval-crossing" |
| H1 | `h312-closest-pair-trap` | VE EH | "J1: Jacobi form E = T - U and |L| <= D(|u| + rho|V|)"; "J2: the three gaps satisfy the triangle inequality"; "J3: gaps are continuous in time ... the label ... is constant" |
| H1 | `h12-nearest-pair-trapped` | OD SJ | "eps >= -1/2 - C p^2 on a safe prefix (note 89 (3)), by a floor on the periapsis over a full inner revolution" |
| H1 | `h13-slow-binding-rate` | SJ | "proved, conditional on the hand joins" (inputs from notes 183 and 184 s.1); "Not read: note 89 eq. (3)" |
| H1 | `h14-inner-eccentricity-band` | SJ OD | "J1: note 89 (3) ... read, not rechecked"; "J2 ... read from note 95"; "J4: a window of 20 physical units ... |dx/dt| = O(p^7)" |
| H1 | `h311-floor-small-eccentricity` | TM EH SJ | "J2: |Psi| <= C r^2/R^3 ... by Taylor expansion of 1/|x| to second order"; "J3: the traverse of [d,6d] takes time >= c d p^-7 > 14"; "J1: note 89 (3) is read, not re-derived" |
| H1 | `h15-traverse-selection` | EH | "least and greatest elements of closed bounded sets of reals (completeness), for the first time g <= l and the last earlier time g >= u" |
| H1 | `h313-traverse-extraction` | EH | "intermediate value theorem for a continuous real function; proved in words in the markdown" |
| H1 | `h16-action-coordinate-identity` | SJ | "the H21 estimates themselves, taken as black boxes from note 183 s.1 (hand, not checked)" |
| H2 | `h21-equivariant-normal-form` | SE SJ | "Cauchy estimate for the finitely many Lie steps on nested complex tubes"; "the real system has the toy shape ... analytic" |
| H2 | `h21-return-map-differentiated` | OD SJ | "normal form (1) of note 183 with smooth p-dependence"; "derivative bounds of the remainder of (1) ... any preassigned finite number of derivatives" |
| H2 | `h22-inner-averaged-rates` | IX SE SJ | "bound the remainders 1 to 5: they are hand estimates in note 101 section 3 and note 183 sections 1-2, and no program checks them" |
| H2 | `h22-spin-rate-and-frame-lock` | SE SJ | "J2: relative O(p^2) scale errors"; "J3: quadrupole mean over the inner orbit; octupole ... cost relative p^4"; "J1: the normal form (1) of note 183, taken as given" |
| H2 | `h23-outer-eccentricity-drift` | SE | "bounds: K nu relative corrections from inner |b| = O(p^2), c = O(p), octupole (relative p^4) ... hand join J3" |
| H2 | `h23-torque-integration-by-parts` | IX TM SJ | "R4: the order bookkeeping of the note, section 3 (Taylor in H to second order, remainders O(p^5) in the mean) - a hand proof"; "R1, R2 (leaves H21, H22)" |
| H2 | `h24-slow-row-correction-terms` | SE SJ | "no further term of that order exists (corrections to a, the frame, the fast angle, higher multipoles)"; "apart from note 183 (4)" |
| H2 | `h24-lambda-assembly-and-saddle` | VE SJ | "J1: on the fast graph T = Lambda X Y1 ..."; "J2: rows (2) of note 183 hold with C^1 remainders ... by reading"; "J4: note 184 section 3" |
| H3 | `h314-slow-drift-per-revolution` | SE TM OD SJ | "J2: the one-step analytic estimate (1) of note 52 section 2 on nested invariant complex tubes"; "J6: ... Taylor in q to second order"; "J9: ... the complex flow ... maps a fixed tube into the next larger one" |
| H3 | `h321-secular-alignment-algebra` | SJ TM | "I read note 100 sec. 3. I did not re-derive that limit"; "concavity of sin on [0, pi/2] ... by hand ... The program checks their polynomial parts only" |
| H3 | `h322-limit-secular-equations` | SE IX OD SJ | "H1: Arzela-Ascoli and the Riemann-sum limit k' = c k x m on a fixed window"; "H3: Gronwall comparison"; "J1-J3 ... read, not rederived" |
| H3 | `h323-diagonal-neighborhood` | TM | "sin concave on [0, pi/2] with equal values at 0 and pi/2 chord: elementary, not run here" |
| H3 | `h331-spin-mismatch-vanishes` | SJ | "J1. The two rate laws of note 183 (2) ... used here as given"; "J2. c = O(p) ... note 184"; "J3 ... taken as the hypothesis, not proved here" |
| H3 | `h332-section-rates` | SE IX SJ | "J1: normal form (1) of note 183 section 1 with the C^8 remainder"; "J2: dH/dt = d_theta <Psi>/rho ... relative error O(p^4)"; "J5: ... the inner mean of Psi" |
| H4 | `h41-section-chart-uniform` | SE OD SJ MO | "reduced. The statement as given is false in one clause. All constants are uniform in d fails"; "S4a: ... remainder vector field of C^9 size at most C_n d^-B_n p^n" |
| H4 | `h41-averaged-closeness-c8` | TM OD SJ | "calculus: chain rule, Faa di Bruno, Gronwall on the triangular variational system"; "derivative bounds of the remainder of note 183 (1)" |
| H4 | `h41-graph-transform-gap` | TM SE SJ | "J1: Faa di Bruno count ... C^6"; "J2: derivatives of phi = f_h^{-1} up to order 6"; "J4: C^6-bounded sequence converging in C^0 has a C^5 limit (Arzela-Ascoli)" |
| H4 | `h42-exact-reduced-return` | OD OT | "Cartan's formula ... textbook, cited and not re-proved"; "a continuous path in R/2piZ ... has a unique continuous real lift (covering spaces)"; closed form is exact (forms and homotopy) |
| H4 | `h42-area-density-and-crossing` | IN IX OT | "an integer k with |k| < 1 is 0; chemlean has no integers as a type"; "Jordan-Schoenflies on the sphere with two punctures"; "Stokes on a compact surface" |
| H4 | `h43-herman-normal-form` | TM SJ | "C^5 bound for the inverse of t -> W(lam, t) ... (implicit function theorem with parameter lam; Faa di Bruno)"; "R1-R3 (notes 184 sec 3, 185 (5))" |
| H4 | `h43-herman-hypotheses-and-separation` | SE IX SJ OT | "Banach fixed point: id + b is a bijection of R^2 when Lip(b) < 1"; "Stokes on [the annulus]"; "Herman, Asterisque 103-104 (1983)"; Jordan-curve facts |
| H4 | `h44-tube-entry-growth` | EL TM SJ | "J3: ln(1+x) >= x - x^2/2 on (0,1], and the mean value inequality on the convex ball"; "L = ceil( ln(rho p^-M) / ln(1 + a/2) )"; "J1, J2 (note 184 section 3)" |
| H4 | `h44-shadow-and-crossing` | TM IX SJ OT | "w_{j+1} = (D(T_j)+E_j) w_j ...: fundamental theorem of calculus in the segment"; "f_h is a homeomorphism ... Lipschitz constants 1 + c p^9"; planar topology of an essential circle |
| H5 | `h5-hyperbolic-max-step` | EL OD SJ | "elementary calculus, concavity of ln"; "dynamical input of note 184 section 3 and 5: derivative bounds of the return map"; "H3 (notes 184 section 2)" |
| H5 | `h5-two-sided-zero-threshold-decay` | EL SJ | "J4. (1+a)^(-m) <= exp(-kappa m) ... ln(1+x) >= x/(1+x), textbook (integrate 1/t from 1 to 1+x)"; "J1 to J6 only" |
| H5 | `h5-graph-crossing-contradiction` | EH EL SJ OT | "intermediate value theorem on a continuous curve"; "Jordan separation of the cylinder by an essential circle"; "d in [exp(-a/p^3), d0]"; "invariant curve theorem is used as cited in note 184" |
| H6 | `H61` | EL SE IX MO | note 185 s2: "One exponentially accurate coordinate"; width "down to an exponential in the cube of the angular momentum"; "This is a hand argument"; no leaf |
| H6 | `H62` | SE OD MO | note 185 s3: "Angular equations through the limiting apocentre"; hand argument; no leaf |
| H6 | `H63` | SE IX MO | note 185 s4: "The long period and the twist"; LEAF_B: "Control the long period and its derivatives"; no leaf |
| H6 | `H64` | EL SE MO | LEAF_B: "H64 needs uniform differentiated estimates and the full invariant circle argument of H4"; "loss of powers of width"; no leaf |
| H6 | `H65` | EL TM MO | LEAF_B: "H65 would give a diameter bound proportional to one turn radius below an exponential cutoff"; no leaf |
| H6 | `H66` | EL MO | LEAF_B: "H66 would restrict O to the thinner range"; "Confine any unbounded recurrent survivor to a thin interval"; no leaf |
| H7 | `H71` | SE EH MO | LEAF_B: "Reach any fixed power of the launch radius in one circuit"; "The narrow interval forces a very long first passage"; no leaf |
| H7 | `H72` | SE MO | LEAF_B: "Transport both finite energy expansions back to launch"; note 186 s3 "Two near-zero series at the same input"; no leaf |
| H7 | `H73` | IN SE VE MO | LEAF_B: "Exclude their simultaneous vanishing by height descent"; "H73 also needs tilt and projection bounds"; no leaf |
| H7 | `H74` | EH SE MO | LEAF_B: "Deduce the all-time alternatives under NOHIT"; "H74 derives these bounds for a putative unbounded recurrent survivor"; no leaf |
| H7 | `H75` | EH PF MO | LEAF_B: "Force finite detection when the spin misses its target"; "uses a further spin inequality ... and invoke F2"; no leaf |
| H7 | `H76` | SE MO | LEAF_B: "Bound all later excursions by a power of the launch radius"; "H76 combines the launch height bound with H64"; no leaf |
| H7 | `H77` | SE MO | LEAF_B: "Handle exact outer apsides for separated spin projections"; H-README "H77 | not closed | Reduced only" |
| H7 | `h771-pole-order-table` | SJ OT | "Join 1 (the exact form of g_s) is read from note 129"; pole orders of rational functions by hand; "Note 181 ... quoted" |
| H7 | `h773-fifth-pole-determinant-independence` | IN VE SE FS | "a nonzero (r+1)-minor exists, and it stays nonzero modulo all but finitely many primes; chemlean has no rational-function or reduction-mod-p step" |
| H7 | `h774-apsidal-angle-contradiction` | SE SJ | "note 100 ss.2-3: from P -> oo, E + 1/2 = o(1/P), |A| -> 1 ... the limiting equation ... holds on the window" (hand) |
| H7 | `h77-degenerate-apsidal-cases` | SJ MO | "Nothing here proves the orbit claims"; "Everything depends on notes 185 to 187, which are themselves hand proposals" |
| H7 | `h7-effective-threshold-or-impossibility` | EL IN SE OT MO | "|a| >= exp(-D h(a)) with h the absolute log height"; "Bezout ... not in chemlean"; "explicit exponential cutoff in note 185 section 3"; "D1 to D3" open |

## Structural children (no own leaf; inherit from sub-children)

- `F` (child of D): inherits program-formula, taylor-mvt, integers, events-happen, ode-flow; also source-join, math-open.
- `Q` (child of D): inherits exp-log, program-formula, taylor-mvt, integers, finite-sets, events-happen, vectors, ode-flow, series, integrals-ext; also source-join, math-open, other.
- `T` (child of D): inherits program-formula, ode-flow; also source-join, math-open.
- `what_is_left_is_open` (child of D): the one sorry of `general_theorem.chem.py` line 328; MO. Not a chemlean gap.
- `B` (child of Q): inherits exp-log, program-formula, taylor-mvt, integers, finite-sets, events-happen, vectors, ode-flow, series, integrals-ext; also source-join, math-open, other.
- `P` (child of Q): inherits taylor-mvt, events-happen, ode-flow, series, integrals-ext; also math-open.
- `O` (child of Q): inherits integers, events-happen, series; also source-join, math-open.
- `A` (child of B): inherits taylor-mvt, integers, finite-sets, events-happen, ode-flow; also source-join, math-open, other.
- `S` (child of B): inherits program-formula, taylor-mvt, integers, finite-sets, events-happen, vectors, ode-flow, series, integrals-ext; also source-join, math-open.
- `R` (child of B): inherits exp-log, program-formula, integers, ode-flow, series, integrals-ext; also source-join, math-open.
- `M` (child of B): inherits exp-log, program-formula, taylor-mvt, integers, finite-sets, events-happen, vectors, ode-flow, series, integrals-ext; also source-join, math-open, other.
- `S1` (child of S): inherits taylor-mvt, vectors, series, integrals-ext; also source-join, math-open.
- `S2` (child of S): inherits program-formula, taylor-mvt, integers, finite-sets, events-happen, vectors, ode-flow, series, integrals-ext; also source-join, math-open.
- `M0` (child of M): inherits program-formula, taylor-mvt, events-happen, vectors, ode-flow; also source-join, math-open.
- `M1` (child of M): inherits exp-log, program-formula, taylor-mvt, integers, finite-sets, events-happen, vectors, ode-flow, series, integrals-ext; also source-join, math-open, other.
- `M2` (child of M): inherits taylor-mvt, events-happen, vectors, ode-flow; also source-join, math-open.
- `H` (child of M1): inherits exp-log, taylor-mvt, integers, events-happen, vectors, ode-flow, series, integrals-ext; also source-join, math-open, other.
- `H1` (child of H): inherits taylor-mvt, events-happen, vectors, ode-flow; also source-join.
- `H2` (child of H): inherits taylor-mvt, vectors, ode-flow, series, integrals-ext; also source-join.
- `H3` (child of H): inherits taylor-mvt, ode-flow, series, integrals-ext; also source-join.
- `H4` (child of H): inherits exp-log, taylor-mvt, integers, ode-flow, series, integrals-ext; also source-join, math-open, other.
- `H5` (child of H): inherits exp-log, events-happen, ode-flow; also source-join, other.

Higher parents (D, Q, B, S, M, H) inherit the union below them; each has `math-open` underneath.

## What to do with this

1. **Cheapest, cleanest wins:** integers + finite-sets (A branch: a1, a2, a3), then vectors, then
   taylor-mvt with vectors. These finish whole leaves with no other open step.
2. **events-happen** is a small second tier: IVT and first-hit statements for H1 (h15, h313, h11, h312).
3. **series, ode-flow, integrals-ext** are large but appear inside the H2 to H4 error-bound chains, which also
   rest on note 183/184 reading. Reading those notes in full is a cheaper first step than a chemlean rule.
4. **exp-log** appears in 13 children, mostly the H5 and H6 hyperbolic and decay chain (`ln(1+x) >= x/2`).
   It finishes none alone, so it should wait for taylor-mvt and ode-flow.
5. **program-formula** blocks the model-to-code joins (F2, T1, T2, r2-hypotheses) and cannot be skipped
   if D is ever closed, but no leaf is finished by it alone except `m0-confinement-bound`.
6. No feature unblocks a parent: each of the 24 has at least one child with `math-open`. The checks in
   `CLAUDE.md` (`--sorries` on `general_theorem.chem.py`) still list only `what_is_left_is_open`.
