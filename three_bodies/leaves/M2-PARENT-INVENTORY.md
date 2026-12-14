# M2 parent inventory: delta after the final strict set

Date: 2026-12-14. Read-only recomputation of the Leaf B/H parent graph. No proof, program,
ledger or chemlean file was changed. This is a delta on
[m1-micro-inventory.md](m1-micro-inventory.md), not a replacement for its 143-child tables.

## Recomputation method

- **Strict set.** The coordinator's final reconciled strict set is **465 leaves: 219 H, 246
  non-H, 0 tree nodes**. The mechanical manifest [M2-STRICT-REGISTRY.md](M2-STRICT-REGISTRY.md)
  records 438 of them (192 H, 246 non-H), including the reconciled non-H rows `g0645`, `g1589`,
  `g2032` and `g3441`. It excludes `g0477` and `g0953`, whose latest independent verdicts are
  non-strict.
  The remaining 27 are the older H leaves (26 older H leaves plus the scalar-action package)
  recorded in `H-README.md`, `H-CLOSURE.md` and `SHARED-JOIN-AUDIT.md`; every non-H strict leaf is
  in the mechanical manifest. All mechanical rows are micro-obligations; no parent is promoted by
  them.
- **Granularity.** The graph is evaluated at canonical-child granularity, exactly as in
  `m1-micro-inventory.md`. A child is strict only when its **whole statement** is strict: no
  `sorry`, no join made only by reading, no open reduction. A strict micro-obligation inside a
  child does not make the child strict. This follows `M2-STRICT-REGISTRY.md` ("No consumer or
  parent is promoted by this list") and `SHARED-JOIN-AUDIT.md` ("closing a shared obligation
  removes a named scalar or algebraic read step; it does not erase the consumer's other source,
  ODE, topology, or dynamical joins").
- **Graph.** LEAF_B.md and H-README.md still give the same 24 parents and the same direct-child
  sets as `m1-micro-inventory.md`. The 143-child graph is current and was re-parsed from the
  inventory tables: 24 parent sections, 143 rows, every referenced `.md` file present.
- **Child status.** Every one of the 143 canonical child obligations was checked for a remaining
  named `sorry`, read join or open reduction in its current `.md`/`.chem.py` and, as a first pass,
  in [CHEMLEAN-GAP-MAP.md](CHEMLEAN-GAP-MAP.md). The S1 and S2 sets and the strongest-looking
  "no program sorry" children were read directly.

## Exact result

| Quantity | Value |
|---|---:|
| Blocked parents (at least one non-strict direct child) | **24** |
| Ready parents (all direct children strict, assembly still open) | **0** |
| Strict parents (children strict and joins checked) | **0** |
| Non-strict direct children | **143** |
| Strict direct children of the 24 parents | **0** |
| Nearest parent (fewest remaining direct children) | **S, 2** |

The 24 parents are D, F, Q, B, P, O, T, A, S, S1, S2, R, M, M0, M1, M2, H, H1, H2, H3, H4,
H5, H6, H7. Their remaining direct-child counts are unchanged:

| Parent | Remaining | Parent | Remaining | Parent | Remaining |
|---|---:|---|---:|---|---:|
| S | 2 | D | 4 | H1 | 9 |
| F, Q, P, O, T, M, H5 | 3 each | B | 4 | H4 | 9 |
| M0, M2, H | 5 each | M1, S2 | 11 each | R | 9 |
| H3 | 6 | H2 | 8 | H7 | 12 |
| H6 | 6 | A, S1 | 8 each | | |

No direct child became strict. The strict additions are micro-obligations and join pieces:
for example, the S1 arithmetic rows `g0271`, `g0384`, `g0385`, `g0506`, `g0618`, `g1216`,
`g2680`, `g2824`, `g2825`, `g2826`, `g3461`, `g3815` and the S2 interval/algebra rows `g0030`,
`g0156`, `g0397`, `g0622`-`g0624`, `g0729`, `g1094`, `g1095`, `g1223`, `g1748`, `g1749`,
`g2261`, `g2568`, `g2833`, `g2834`, `g3707`, `g3820`, `g3821`. They discharge scalar steps
inside a child; they do not close the child's analytic or dynamical joins.

## Delta from m1-micro-inventory.md

| Item | Before | Now |
|---|---:|---:|
| Strict leaves | 25 | **465** |
| Strict H leaves | not separated in m1 (25 overall) | **219** |
| Strict tree nodes | 0 | **0** |
| Blocked parents | 24 | **24** |
| Ready parents | 0 | **0** |
| Strict parents | 0 | **0** |
| Non-strict direct children | 143 | **143** |
| Nearest parent | S (2) | **S (2)** |

The strict registry grew; the canonical parent graph did not change.

## Nearest parent: S

S has only two direct children, **S1** and **S2**, and both are non-strict. It is the unique
minimum in the remaining-child count. S is not ready: neither child is strict, and S also
carries the parent-level join that an excursion bound and a compact-tail bound cover every
case. The next tier is F, Q, P, O, T, M and H5 at three remaining children each.

## What blocks S1 (8 non-strict children)

| Child | Current status and blocker |
|---|---|
| `s1-far-gaps-and-pair-identity` | Part (a) proved with a sharper radius; part (b) false as stated, corrected form proved. No program `sorry`, but the argument rests on read joins (note 87/89 usage, Kepler facts). Non-strict. |
| `s1-tidal-force-and-potential-bounds-general` | Hand proof in full with explicit constants, but the analysis is one named program `sorry` (`taylor_remainder_and_segment_steps`) plus read joins (note 87, osculating Kepler inequality). Non-strict. |
| `s1-spin-and-energy-drift-whole-excursion` | Proved-conditional. Two named `sorry`s: `averaging_remainder_note_87_section_3` and `quartic_equals_true_integral`; further hand joins on the Jacobi equations and concavity. Non-strict. |
| `s1-averaging-remainder-many-revolutions` | Proved-conditional. Hand proof resting on the `sorry`s `analysis_steps` and `outer_arc_perturbation_join`; constants depend on masses and bounds. Non-strict. |
| `s1-escape-and-return-endpoint-hypotheses` | Proved-conditional. The hand-over is proved from hypothesis **DR**, the drift lemma, which is a named `sorry` and is not in the repo. The strict micro-rows only prove its scalar consequences. Non-strict. |
| `s1-compact-launch-set-interval-validation` | Proved-conditional for a corrected statement. One named `sorry`; interval arithmetic needs a strict margin that `LEAF_B.md` does not name. Non-strict. |
| `s1-degenerate-torque-and-high-eccentricity` | Reduced; the statement as given is ill-posed. Three named `sorry`s; notes 89, 105, 183 and 184 not read. Non-strict. |
| `b4-s1-excursions-parent-assembly` | Proved-conditional. The assembly implication is shown, but the grazing band is an open named `sorry`, the P2/P3 equality case is owned by node P, and DR uniform in launch radius is open. No program `sorry`; unproved inputs enter as assumptions. Non-strict. |

S1 therefore remains blocked by: DR (uniform in launch radius), the grazing launch band,
the corrected compact-launch interval statement, the degenerate-torque/high-eccentricity
case, and the P2/P3 equality interface. No S1 child is strict, so S1 cannot be assembled.

## What blocks S2 (11 non-strict children)

| Child | Current status and blocker |
|---|---|
| `s2-jacobi-change-map` | "Proved", 11 theorems, no program `sorry`, but joins by reading (polarisation and the canonical-form change) are not checked by any program. Non-strict under the strict rule. |
| `s2-hysteresis-dwell-time` | No program `sorry`, but joins by reading (note 107 gate, the J2 exchange argument, the arithmetic of `tau`) are unchecked. Non-strict. |
| `s2-transversal-exit-section` | Gap. Claim A and Part B are wrong as written for a switch; no program. Hand joins: analytic implicit-function theorem, analyticity of the three-body flow, and the repo rule. Non-strict. |
| `s2-validated-segment-floor` | Proved-conditional, sound-with-fixes. Hand joins: Picard-Lindelöf enclosure, Levi-Civita/KS regularisation, the crossing function, and the Jacobi form. Non-strict. |
| `s2-exit-margin-lipschitz` | Proved-conditional. One named calculus `sorry`; read joins on the pair-floor interpretation and on which thresholds and pairs enter the certificate. Non-strict. |
| `s2-compact-spin-bootstrap` | Proved-conditional. Two named `sorry`s (spin rate J1 and time continuation J3); textbook facts not read. Non-strict. |
| `s2-switch-gate-all-levels` | One named `sorry`; hand joins H1 and H3; repeated band passages remain open. Non-strict. |
| `s2-switch-certificate-carry` | Statement ill-posed in three places and not proved. The gate is a named `sorry` (`the_gate_itself_is_note_107`); the corrected carry remains open. Non-strict. |
| `s2-compact-tail-omega-limit` | Reduced; part (b) refuted as written and corrected. Three named `sorry`s (Sundman, regularised-space facts, zero-limit); further hand joins. Non-strict. |
| `s2-tail-sufficient-invariant` | Reduced; the statement as asked is ill-posed. Seven steps rest on a named `sorry`; no robust finite certificate is shown. Non-strict. |
| `b4-s2-tail-b4-analytic-total-s2-and-parent-assembly` | Reduced. S2(b) certificate existence is open (`NB(d,S1)`, class-K/Q-torus/Q-wall); `Q_II` is open; no external premise is discharged. Non-strict. |

S2 therefore remains blocked by: the missing spin floor / `NB(d,S1)` certificate, `Q_II`,
the corrected switch-carry gate, the transversal exit section, and the infinite compact-tail
and tail-invariant reductions. No S2 child is strict, so S2 cannot be assembled.

## Can any canonical parent now be assembled?

**No.** For every one of the 24 parents, at least one direct child is non-strict. The nearest,
S, needs both S1 and S2, and both are non-strict. The 465 strict leaves remove scalar,
algebraic and order-count steps; they do not supply the source, ODE-flow, topology or dynamical
joins that the strict closure rule requires of a child or a parent. `strict_parents=[]` and
`ready=[]` are therefore reproduced, now against the reconciled 465-leaf registry.

Checks not rerun: no proof changed, so the docs' last `--sorries` result stands:
`three_bodies/general_theorem.chem.py:328 what_is_left_is_open` is still the only sorry.
