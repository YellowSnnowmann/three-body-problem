# S2 strict assembly: not strict, math-open

Canonical parent **S**, child **S2** ("Compact encounters and transfers"). Assembly author:
sole. Date: 2026-12-14. Branch `h-polar-leaves`.

**Classification: `math-open`.** S2 cannot be made strict by composing existing strict results.
No consumer program `s2-strict-assembly.chem.py` is written, because a consumer would have to
invent a direct theorem for a structural node or disguise open premises as composition. S2 has
no leaf of its own; it is the structural node over its 11 canonical children, and its descendant
assembly leaf is itself reduced and open.

## Joins no program checks

This file is a classification, not a proof, so there is no program to check a join. The joins
that must not be mistaken for composition are these.

- **J-structure.** S2 is a structural child. Its statement is not a theorem with its own
  hypotheses; it is the requirement that the 11 children together decide every admitted inward
  crossing or initial compact state. Promoting a child would still leave the S2-level join that
  the outputs cover HIT, S2(a), S2(b) and EXT. That join is written in
  `b4-s2-tail-b4-analytic-total-s2-and-parent-assembly.md` section 3 (a tautology on sign pairs)
  and is not a program step for S2.
- **J-children.** Each child below makes joins by reading, or names `sorry`. None is strict. A
  strict scalar row inside a child does not make the child strict, and no child strictness can be
  inferred from a micro-obligation.
- **J-micro.** The 43 strict micro-obligations under S2 are single scalar implications. Their own
  leaves say they check one row and claim no closure of the consumer. Names such as D-SUM,
  D-MULT, D-N93, NB(d,S1), H_I and Q_II stand for the dropped analysis and sources.
- **J-reuse.** chemlean's `use(name)` can import public theorems from another program and carries
  their unfinished steps into the consumer. Here no importable micro-row states an orbit, gap,
  flow or certificate conclusion, so importing the scalar facts would still leave all the named
  analysis and source joins. No consumer may hide those by restating them as givens.

## The exact S2 statement

From `LEAF_B.md` (S2 row):

> An admitted inward crossing, or the initial compact state. Keep all gaps >= d until the next
> launch, including an infinite compact tail if there is none. Return a valid certificate for
> the next launch. A transfer must use the new Jacobi variables.

It splits into four obligations.

- **S2(a), finite segment.** All gaps >= d up to the next launch, and the launch state is
  admitted at the section S.
- **S2(b), infinite compact tail.** No later launch, every gap >= d and R <= S1 for all later
  time (NB(d, S1)), with a finite certificate.
- **Transfer.** A change of nearest pair carries a certificate, using the new Jacobi variables.
- **HIT / EXT.** A certified hit under d, or a certified hand-off to node O or node P.

## The 11 canonical children

All 11 are non-strict. This is the authoritative graph in `m1-micro-inventory.md` section S2 and
the per-child status in `M2-STRICT-REGISTRY.md`/`M2-PARENT-INVENTORY.md`. Fresh
`uv run chemlean --sorries` on each program confirms the named `sorry` list below.

| Child | Fresh `--sorries` | Whole statement still blocked by |
|---|---|---|
| `s2-jacobi-change-map` | ok, 11 theorems, 0 `sorry` | Non-strict by joins: polarisation to the vector case, `L' = L`, and the singular-value formula are read, not checked. No program closes them. |
| `s2-hysteresis-dwell-time` | ok, 3 theorems, 0 `sorry` | Non-strict by joins: the note 107 section 1 gate for the exchanged pair, the J2 exchange argument, and the tau arithmetic are read. |
| `s2-transversal-exit-section` | no program | Claim A and Part B are false as written for a switch. Hand joins: analytic flow, analytic implicit function theorem, the crossing function. |
| `s2-validated-segment-floor` | 10 theorems, 3 `sorry` | `validated_enclosure_width_tends_to_zero`, `exit_time_enclosure_by_interval_newton`, `spatial_ks_equations_with_third_body`; hand joins Picard-Lindelof, interval Newton, Levi-Civita/KS, Jacobi form. |
| `s2-exit-margin-lipschitz` | 9 theorems, 1 `sorry` | `the_gradient_bound_and_the_mean_value_inequality`; hypothesis H-A (the notion A(x)) is missing in the repo; three statement corrections. |
| `s2-compact-spin-bootstrap` | 5 assertions, 13 theorems, 3 `sorry` | `the_set_of_good_times_is_open_and_closed`, `the_spin_rate_is_the_tide_in_the_plane`, plus the whole-chain assembly; textbook facts not read. |
| `s2-switch-gate-all-levels` | 8 theorems, 1 `sorry` | `the_gate_does_not_control_a_transfer_beyond_the_band`: carrying the margin across a change of nearest binary is open. |
| `s2-switch-certificate-carry` | 6 theorems, 2 `sorry` | `the_gate_itself_is_note_107` (note read, not re-derived) and `the_margin_across_a_compact_segment_with_switches` (no segment-length bound known). Carry on ungated levels is open. |
| `s2-compact-tail-omega-limit` | 8 theorems, 3 `sorry` | `tail_lemma_needs_compactness`, `regularised_space_facts`, `inertia_stays_away_from_zero` (H_I: `inf I > 0` is not derived; the spin floor). Part (b) refuted as written and corrected. |
| `s2-tail-sufficient-invariant` | 10 theorems, 7 `sorry` | `no_local_maximum_of_the_potential_on_the_shape_sphere`, `the_hill_component_of_any_start_reaches_a_vanishing_gap`, `no_strict_barrier_certifies_any_regular_start`, `a_rational_point_on_a_kam_torus`, `a_posteriori_kam_for_three_degrees_of_freedom`, `the_floored_set_has_empty_interior_in_every_level`. Statement ill-posed. |
| `b4-s2-tail-b4-analytic-total-s2-and-parent-assembly` | 10 `sorry` in the reduced implication | Includes `ID_pair_identity_at_the_next_launch`, `is_kind_O_empty_in_case_II`, `C3_star_invariant_subvarieties_lie_in_the_classical_families`, `the_pivot_P_decides_the_rational_kind_O_question`; NB(d,S1) and Q_II open. |

No child is strict, so the structural child cannot be assembled. This is not a feature gap that
a consumer program could bridge: two of the children contradict their own statements as written,
and the tail children carry open mathematics.

## The strict micro-leaves that feed S2

`M2-STRICT-REGISTRY.md` has exactly **43** rows whose branch names parent S2. They are strict as
single scalar obligations. They do not close any S2 child.

| Consumer child | Count | IDs |
|---|---:|---|
| `s2-switch-certificate-carry` | 17 | g0030, g0156, g0622, g0623, g0624, g0845, g1095, g1223, g1748, g1749, g2261, g2568, g2834, g3594, g3707, g3820, g3821 |
| `s2-compact-tail-omega-limit` | 15 | g0397, g0631, g0852, g0853, g1232, g1364, g1499, g1623, g1758, g1880, g2141, g3227, g3354, g3710, g3711 |
| `s2-transversal-exit-section` | 10 | g0729, g1094, g2011, g2132, g2260, g2404, g2833, g2976, g3220, g3221 |
| `s2-exit-margin-lipschitz` | 1 | g1976 (shared with B and M0) |

Seven children have **no** strict micro-row under S2 at all: `s2-jacobi-change-map`,
`s2-hysteresis-dwell-time`, `s2-validated-segment-floor`, `s2-compact-spin-bootstrap`,
`s2-switch-gate-all-levels`, `s2-tail-sufficient-invariant`, and the total assembly leaf.

Why these 43 cannot compose to S2:

- Each is a one-step implication on stated numbers. The registry conclusion column is, for
  example, `e - S > 0` from `S <= e - einf` and `einf > 0` (g0030), or the dip constant
  `a^2/(3*k) = b*M^2/(2*L2)` (g0397). Neither mentions an orbit, a gap, a flow or a certificate.
- The micro leaves name what they drop. `m2-g0030.md` says its ledger row is `strict_closed =
  false` and that D-SUM, D-MULT and D-N93 are external analysis or a cited source. `m2-g0397.md`
  says it is pure rational algebra.
- The consumer children need the dropped pieces, not the arithmetic. The arithmetic only
  discharges scalar steps inside a non-strict argument.
- Composing them in a new program would be a restatement of 43 scalar facts plus the missing
  analysis, which is a new proof, not theorem reuse. The missing analysis is exactly the
  non-strict content.

Therefore the correct report of consumed micro-leaves is **none**. The 43 are listed above for
traceability; no consumer proof consumes them.

## Remaining clauses, mapped to what is missing

| Clause of S2 | State | Missing |
|---|---|---|
| HIT certificate | finite engine conditional on a1-a7, t1 and a7 enclosure convergence | `program-formula`, `ode-flow`, `taylor-mvt`, `series`, `events-happen`; the finite engine is itself conditional. |
| S2(a) launch admission | conditional on B3 Theorem F and its joins J1-J9 | `vectors`, `ode-flow`, `events-happen`, `taylor-mvt`; B3 Theorem F is a hand conditional. |
| S2(b) NB(d,S1) certificate | **open** | The spin floor / `NB(d,S1)` is not proved. Class-K under C3* is open; the analytic route needs Q-torus/Q-wall; Q_II is open; the pair identity ID is open. |
| Infinite compact tail / omega-limit | **open and refuted as stated** | `inf I > 0` (H_I), Sundman, Levi-Civita/KS regularisation, Liouville, Poincare recurrence; rational points on KAM tori; Herman (ICM 1998) not read. |
| Transfer with new Jacobi variables | **open** | Note 107 gate read, not re-derived; no segment-length bound for the carry; change of nearest pair beyond the band is open. |
| Transversal exit section | **false as written** | Claim A and Part B fail at a label switch. Needs restatement before any proof. |
| Validated segment floor | conditional; 3 named `sorry` | Interval enclosure convergence, interval Newton exit time, spatial KS equations. |

## Needed chemlean features

These are real gaps in the library, but they are not decisive here. Even with all of them, S2
stays open. Listed for the record, from `CHEMLEAN-GAP-MAP.md` (structural row S2):
`program-formula`, `taylor-mvt`, `integers`, `finite-sets`, `events-happen`, `vectors`,
`ode-flow`, `series`, `integrals-ext`.

## Needed math and sources (not chemlean features)

- The spin floor / `NB(d, S1)` for rational non-homographic starts (Pi_1; open).
- `Q_II`, the pivot P, and the kind-O question.
- `C3*` invariant subvarieties, and the pair identity `ID` at the next launch.
- Note 107 gate for ungated levels; no bound on the segment length across switches.
- H_I: `inf_t I(t) > 0` along a bounded orbit.
- KAM: rational points on tori, a posteriori KAM in three degrees of freedom, Herman's open
  question on invariant hypersurfaces. None of these papers were read in the repo.
- Note 89/183/184 and the GMPS papers, quoted only in the tails.

## Descendant assembly assessment

The descendant assembly is
`b4-s2-tail-b4-analytic-total-s2-and-parent-assembly`. It is **reduced**, not closed. Its
routing of S2 into HIT, S2(a), S2(b), EXT is exhaustive and exclusive (Proposition 1, a
tautology on three sign pairs). Each output is then reduced to a premise: S2(a) to B3 Theorem F,
S2(b) to `NB(d, S1)` or a tail certificate, EXT to `Q_II` and nodes O and P. The total assembly
does not discharge any external premise, does not close S2, and does not touch H. So even the
strongest existing assembly stops at named open premises.

Because S2 is structural and not a standalone theorem, no direct S2 theorem may be invented. The
correct action is to leave S2 open and keep the children and premises open, which this file does.

## What would change the classification

S2 would become `missing-chemlean-feature` only if every remaining step were a machine step once
the features exist, and S2 would become `strict` only after that plus independent review of every
child. Neither holds. Concretely, the classification changes only when:

1. `s2-transversal-exit-section` is restated correctly and proved.
2. `s2-compact-tail-omega-limit` and `s2-tail-sufficient-invariant` stop naming open mathematics
   (H_I, KAM arithmetic, Herman).
3. `s2-switch-certificate-carry` and `s2-switch-gate-all-levels` get a segment-length bound or an
   all-levels gate.
4. `b4-s2-tail-b4...` discharges `NB(d,S1)`, `Q_II`, `ID`, `C3*` and the pivot.

## Checks run in this worktree

- Fresh `uv run chemlean --sorries` on all 10 S2 child programs plus the total assembly program.
  Results are the table above. `s2-transversal-exit-section` has no program.
- Fresh `uv run chemlean --sorries three_bodies/general_theorem.chem.py`: not finished, 10
  theorems, 1 on `sorry`. The only `sorry` is `what_is_left_is_open` at line 328. That is the
  expected `general_theorem.chem.py` state, unchanged.
- No new `.chem.py` is added, so there is no new program for Ruff/format. `uv run ruff check .`
  and `uv run ruff format --check .` fail on pre-existing files in this worktree (for example
  `three_bodies/leaves/s2-jacobi-change-map.chem.py:98`, SIM300, an unmodified file). Those
  failures are not introduced here.
- Nothing is committed. No existing proof is edited.

## Files

- This file: `three_bodies/leaves/s2-strict-assembly.md`.
- No `three_bodies/leaves/s2-strict-assembly.chem.py`.
- No chemlean change, no new rule, no use of the integral+wave K7 rules (litmas#122 unmerged).
