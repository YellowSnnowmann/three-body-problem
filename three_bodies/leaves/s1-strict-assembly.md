# S1 strict assembly: why the child cannot be closed

Node S1 of [LEAF_B.md](../../../LEAF_B.md): "Inner passages during an
excursion". This note is the strict-assembly assessment for the canonical
child S1 of parent S. It records the exact statement, the descendant
assembly, and why no consumer program can be written.

**Classification: `math-open`.**

S1 is a structural child: it has no leaf of its own and is assembled from
its eight direct children. Every one of the eight is non-strict. Three name
an open step in the mathematics itself (a band the method cannot decide, a
final-leg integral not proved, an equality case owned by another node).
The rest carry named `sorry`s or read joins that the 465 strict leaves do
not touch. So the child cannot be assembled and no `s1-strict-assembly.chem.py`
is written. A consumer program here would have to pass the open clauses in
as givens; that is disguised composition, not composition, and this rule
forbids it.

## 1. The exact child statement

From `LEAF_B.md`, row S1:

- **Assume:** an admitted exterior launch (a fresh launch state with a
  positive inner-pair margin `j_l`, an interval `d <= a_lo < a_hi`, and
  section radius `S >= S_0`, in the notation of
  `b4-s1-excursions-parent-assembly` §2).
- **Conclude:** all three gaps stay `>= d` from launch to re-entry, or for
  the entire final leg when there is no re-entry. A spin value at one
  endpoint alone does not suffice.

The assembly of these children is `b4-s1-excursions-parent-assembly`. It
proves the implication "admitted launch plus DR plus TAIL implies the S1
conclusion", but it is itself one of the eight non-strict children and is
marked `proved-conditional`. The newer `b4-s1-excursions-b4-cert-s1-assembly` separates the
S1 floor from launch admission and assigns the grazing band and P2/P3 equality to other nodes;
it is also non-strict and lists eight named `sorry`s. Thus S1 has no strict descendant to consume.
The older assembly's TAIL and S2 dependencies below describe that route, not premises of the newer
floor argument.

## 2. Descendant assembly, child by child

The eight direct children, with the exact reason each is non-strict. This
reproduces `M2-PARENT-INVENTORY.md` §"What blocks S1" against the current
files.

| Child | Strict micro-leaves | Remaining blocker |
|---|---|---|
| `s1-far-gaps-and-pair-identity` | none | No `sorry`. Joins by reading: vector components vs. the lemma's `q`, `Y`; Lagrange and scaled-sum identities used as named unknowns; textbook osculating Kepler facts; `max(m1,m2)/M` bound. Part (b) was false as stated and is replaced by a corrected form. |
| `s1-tidal-force-and-potential-bounds-general` | none | Named program `sorry` `taylor_remainder_and_segment_steps` (Taylor with integral remainder along the segment for `F(z)=z/\|z\|^3`, norms 2, 6, 24). Read joins: Gegenbauer coefficients, squared-norm identification, osculating inequality. |
| `s1-spin-and-energy-drift-whole-excursion` | none | Two named `sorry`s: `averaging_remainder_note_87_section_3` and `quartic_equals_true_integral`. Hand joins on the Jacobi equations, the bootstrap, and the square-root Taylor step. Note 18 sections 2-3 not read. |
| `s1-averaging-remainder-many-revolutions` | none | Two named `sorry`s: `analysis_steps` (section 5) and `outer_arc_perturbation_join` (true outer arc, hypothesis O). Read joins: note 87 integration by parts and clock integral, smoothness/compactness. |
| `s1-escape-and-return-endpoint-hypotheses` | `g0271`, `g0384`, `g0385`, `g0506`, `g0618`, `g1216`, `g2680`, `g2824`, `g2825`, `g2826`, `g3461`, `g3815` | **Non-strict.** `s1-uniform-drift` now proves DR by hand, conditional on J1-J5; the consumer still has the named `sorry` `drift_over_excursion`. The strict rows prove only scalar consequences of DR. |
| `s1-compact-launch-set-interval-validation` | none | **Math-open.** Named `sorry` `grazing_launch_band_outside_the_spin_margin`; the corrected statement still needs an interval margin that `LEAF_B.md` does not name. |
| `s1-degenerate-torque-and-high-eccentricity` | none | **Math-open / ill-posed.** Three named `sorry`s: the next-order redo of note 87, and a certificate for tangency of the true flow. The statement as given asks for a decision no finite order of the expansion can make; only a corrected smaller statement is stated. Notes 89, 105, 183, 184 not read. |
| `b4-s1-excursions-parent-assembly` | none | **Math-open.** No program `sorry`, but conditional on DR uniform in launch radius (open), TAIL (final-leg integrability from P1, open), the grazing band (open `sorry`), the P2/P3 equality case (node P), and S2's uniform `j_*` at every launch. |

## 3. Why no consumer program can be strict

chemlean checks scalar real-arithmetic statements. The strict registry rows
that touch S1 are twelve scalar facts inside
`s1-escape-and-return-endpoint-hypotheses`: the pericentre identity and
floor (`g0271`, `g0384`, `g0618`, `g2680`), the margin and loss arithmetic
(`g2824`, `g2825`, `g2826`), the far-gap reverse-triangle step
(`g0506`), the square and spin inequalities (`g0385`, `g3461`, `g3815`),
and the drift-loss algebra (`g1216`). They are listed in
[M2-STRICT-REGISTRY.md](M2-STRICT-REGISTRY.md) and are `strict_closed=true`.

These rows do not state, and cannot supply:

- that the scalar symbols are the physical vectors, energies and spins of
  the actual motion (the vector and instantiation joins);
- the analytic facts: Taylor remainder, the drift DR, the final-leg
  integral TAIL, and smoothness of the flow;
- a decision of the grazing band `j_l <= Loss`;
- the `J_infty = 0` equality case, which belongs to P2/P3.

An `s1-strict-assembly.chem.py` would therefore have to start from `sorry`s
renamed as hypotheses: `drift_over_excursion`, `grazing_launch_band_...`,
`taylor_remainder_...`, and a TAIL premise. That is not reuse of strict
theorems. The project rule says a child is strict only when its whole
statement is strict, so the honest outcome is `math-open` and no program.

The newest audit, [s1-uniform-drift.md](s1-uniform-drift.md), closes the
mathematical DR bottleneck at exponent `3/2` by hand, uniformly in turn
radius and launch speed. It is explicit that it is **conditional on the
analytic joins J1-J5 and is not strict**, and that it does not close S1.
It removes the open status of DR as a piece of mathematics but not the
strict `sorry` or the other clauses below.

## 4. Remaining clauses of S1

| Clause | Status | Owner / needed step |
|---|---|---|
| Grazing launch band `j_l <= Loss` | open | A uniform launch margin from M, or a hit certificate, or note 87's averaged sign in its window. Named `sorry` in `s1-compact-launch-set-interval-validation`. |
| TAIL: final-leg integrability | open | Escape-speed growth from P1. Used by `b4-s1-excursions-parent-assembly` §5. |
| P2/P3 equality `J_infty = 0` | open | Node P; S1 supplies only strictly positive clearance. |
| DR strict joins J1-J5 | hand, conditional | Newton in Jacobi variables, osculating Kepler facts, tidal estimate, real analysis, ODE continuation. `s1-uniform-drift.md` §1. |
| Degenerate torque / high eccentricity | open, statement ill-posed | A corrected finite-order statement and a tangency certificate, or a proof no finite test recognises it. |
| Corrected compact-launch interval | conditional | Interval margin not named in `LEAF_B.md`. |

## 5. Needed chemlean features (not sufficient alone)

These features would remove the scalar gaps inside the children but would
not close S1 while the math-open clauses stand. From
[CHEMLEAN-GAP-MAP.md](CHEMLEAN-GAP-MAP.md):

- `taylor-mvt` — the tidal Taylor remainder and the `1/|x|` segment bounds.
- `vectors` — components-to-vector joins, Lagrange identity, reverse
  triangle inequality from components.
- `series` — the averaging remainders and note 87 error bounds.
- `integrals-ext` — integration by parts along the true orbit and the clock
  integral.

The map already records S1 as inheriting `taylor-mvt, vectors, series,
integrals-ext`, plus `source-join` and `math-open`.

## 6. Rules kept

- No new chemlean rule was used or added. No chemlean file was touched.
- No K7 integral+wave rule is used; litmas#122 has not merged.
- No existing proof was edited and no statement was weakened.
- No commit was made.

## 7. Sources read in this pass

- `LEAF_B.md` in full; `M2-PARENT-INVENTORY.md`; the S1 section of
  `m1-micro-inventory.md`; `M2-STRICT-REGISTRY.md` rows for S1;
  `CHEMLEAN-GAP-MAP.md`.
- Each of the eight S1 child `.md` heads and their `.chem.py` `sorry`
  lines; `b4-s1-excursions-parent-assembly.md` §§2, 5-12 in full.
- `s1-uniform-drift.md` and `.chem.py` head and tail.

## 8. Checks

No new program was written, so there is no new `--sorries` run to report.
The last standing result is unchanged: `uv run chemlean --sorries
three_bodies/general_theorem.chem.py` lists only
`what_is_left_is_open` at line 328. Ruff and format were not run on a new
file because none was created.

## 9. Exact classification

`math-open`. S1 cannot be made strict. Its descendant assembly is
`proved-conditional` with the grazing band, TAIL, P2/P3 equality and DR
strict joins still open. No consumer proof is written.
