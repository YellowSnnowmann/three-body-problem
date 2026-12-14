# f1-strict-assembly: strict-assembly attempt for child F1 of parent F

Date: 2026-12-14. Assembly author's report for canonical parent F, child F1. **No consumer
program is written.** The whole child cannot be made strict by composing existing strict
results, so an `f1-strict-assembly.chem.py` here would be a fake consumer that passes the open
clauses in as givens. This file classifies F1 exactly and lists what remains. No existing
proof, program, ledger or chemlean file was edited; no new chemlean rule is used; no K7
integral+wave rule is used (litmas#122 has not merged); nothing is committed.

Joins at this file's top: **none added here.** This is a read-only classification. The child's
own joins and named sorries are unchanged and are listed in sections 4 and 5.

## 1. Classification: `math-open`

F1 is **not** `strict`, and it is not closable by a missing chemlean feature alone. It is
`math-open`, `strict_closed = false`.

The evidence for the label:

- `CHEMLEAN-GAP-MAP.md` tags F1 `TM OD EH PF SJ MO` and lists it, four times, under "still
  blocked by `math-open`/`other` even if [the chemlean gaps] filled" (the `ode-flow`,
  `events-happen`, `taylor-mvt` and `program-formula` sections).
- The inventory row is explicit: F1 is "exact sign and finite tracking; **validated-prefix
  open**" (`m1-micro-inventory.md` line 55; `B-NONH-AUDIT.md` totals: "f-foundations ... F1
  field sign" is a main open core).
- `B-NONH-AUDIT.md` records the independent rejection of F1's third strict claim: "the
  advertised acceleration majorant is false for masses `(1/10,1,1)`, and its general tracking
  argument is hand analysis with no horizon totality."
- The F1 leaf's second half is open mathematics: boundary equality for transcendental images
  is the open `Z_Q` (`p2` N4), refuted only as a total decision on unrestricted inputs.

A chemlean feature cannot finish the child, because one of its clauses is an open statement and
the real-coefficient independence statement the exact-sign clause needs is machine-checkably
false (section 4, point 3). So the exact classification is
`math-open`, not `missing-chemlean-feature`. The missing feature that blocks the exact-sign
clause is still named in section 5; it would not close F1.

## 2. The exact child statement

From `LEAF_B.md` row F1 ("Exact sign and finite tracking") and the canonical leaf row in
`m1-micro-inventory.md` (`b4-f-foundations-validated-tracking`). The child is a conjunction.

**Clause A, exact sign.** For a valid exact start (rational masses `m_i > 0`, rational
positions and velocities, `G > 0`, every gap at least the hit distance `d > 0`), decide the sign
of the total energy `E` exactly. With one far body `k` and the inner pair `{i, j}`,

    E = (n/2)|u|^2 + (f/2)|V|^2 - G(m_i m_j/r_ij + m_k m_i/r_ik + m_k m_j/r_jk)

lies in `Q(sqrt s_ij, sqrt s_ik, sqrt s_jk)` with `s_ab = |x_a - x_b|^2`, a linear combination of
three distinct square roots with rational coefficients. Equality must be decided first (group by
square-free part; distinct square-free radicals are linearly independent over `Q`), then the
strict sign. The output is a sign in `{-1, 0, +1}`, exact and finite. This is the reading of
`LEAF_B.md` D to Q and of `b4-f-foundations-sign-versus-critical-speed.md` section 2.

**Clause B, finite tracking.** For every finite horizon `T` with the orbit in a compact
collision-free subset of the domain, a validated interval/Taylor enclosure of the flow
`phi_t(y0)` from the rational start has width `-> 0` as the precision grows; equivalently the
validated prefix is total up to `T`. This is `b4-f-foundations-validated-tracking.md` clause (E)
and the named sorry `enclosure_width_tends_to_zero_as_precision_grows` of
`b4-f-foundations-p1-computable-interface.md`.

**Clause C, the assigned leaf's second half.** The F1 residual also carries
`boundary_equality_for_transcendental_images`: (B) is soundly decided. It is false as a total
decision on unrestricted inputs and open on the rational starts Leaf B uses (`Z_Q`). Whether
this clause is read as part of the child's literal words or only of the leaf's assigned
conjunction, it is open (section 4).

## 3. Strict micro-leaves that feed this child

**No row of [M2-STRICT-REGISTRY.md](M2-STRICT-REGISTRY.md) names F1 as consumer.** The registry
records micro-obligations only ("No consumer or parent is promoted by this list"). The same is
true of the D crumbs that mention energy: `g0002` (`U > 0`), `g0705` (`E < 0` from `E <= 0` and
`E != 0`) and `g2650` (`T = U` from `E = T - U` and `E = 0`). They are boolean/sign bookkeeping,
not F1's sign decider.

The only strict rows in a leaf that F1's derivation reads are the eight under
`a7-section-propagation`. All eight pass fresh `--sorries` (section 6) and none has a `sorry`:

| Micro-leaf | Strict conclusion | What it is |
|---|---|---|
| [g0490](m2-g0490.md) | `E < 0` iff `k^2 (x^2 + y^2) < 1` | two-body energy, `E = k - 1/r`, one square root, `K = 1` |
| [g0491](m2-g0491.md) | `E = 0` iff `k^2 (x^2 + y^2) = 1` | same two-body energy, equality case |
| [g0820](m2-g0820.md) | `p(x)` in `Q` and its sign decided exactly | rational polynomial at a rational point |
| [g0952](m2-g0952.md) | `Phi(x0)` not in `Omega` given the box lies in the complement | conditional box test |
| [g1209](m2-g1209.md) | `B` not inside `{x : x > c}` given `min(B) = c` | interval bookkeeping |
| [g1341](m2-g1341.md) | `L^2 < c` is a rational comparison and is decided | one scalar comparison |
| [g1860](m2-g1860.md) | `Phi(x0)` in `Omega` given the box lies in the interior | conditional box test |
| [g2391](m2-g2391.md) | `Omega*_eps` inside `Omega*_{eps/2}` for every `eps > 0` | monotone box shrinks |

**Consumed micro-leaves: none.** These eight are the exact strict rows in the neighbourhood of
F1, but none states Clause A or Clause B. `g0490`/`g0491` decide a one-radical two-body energy
with unit constant; F1's `E` is a three-radical sum with coefficient vectors. `g0820` decides a
polynomial sign at a rational point, not a radical sum. `g0952`/`g1860` assume a validated box
already contains the image, which is exactly Clause B. `g1209`/`g1341`/`g2391` are scalar and
interval bookkeeping. Composing all eight yields their conjunction, which does not entail
either clause.

No strict micro-leaf feeds Clause A's independence step. That step needs a statement over
rational coefficients, and no such strict row exists (section 5). No strict micro-leaf states
Clause B's flow-enclosure convergence.

## 4. Why no consumer program can be made strict

1. **Cross-file reuse does not supply the missing conclusions.** chemlean's `use(name)` imports
   another program's public theorems and propagates every unfinished step. The eight a7 programs
   could therefore be consumed directly, but none states Clause A or Clause B. Importing the
   validated-tracking program would carry its seven `sorry`s into the consumer. This correction
   follows the independent review; the earlier claim that separate programs cannot be composed
   was wrong.
2. **No strict theorem has either clause as its conclusion.** Restating Clauses A and B inside
   a new file would mean writing them as `given` hypotheses or as named `sorry`s. That is
   disguised composition: the consumer would conclude the child by assuming it.
3. **Clause A is not a statement chemlean can make today.** Its core is the `Q`-linear
   independence of distinct square-free radicals, which is false over the reals and chemlean
   quantifies only over the reals. `b4-f-foundations-multiquadratic-independence-and-sign.md`
   proves this in Part 4 with the machine-checked counterexample
   `real_coefficients_break_independence` and states that closure needs a rational or integer
   sort plus field theory (a new chemlean rule, a separate PR).
4. **Clause B's leaf is not strict.** Fresh `--sorries` lists seven named inputs (J1 to J7),
   and the leaf's sections 1 to 3 rest on the six hand joins H1 to H6 (the constants of the
   preconditioned recursion, the Gronwall identification, the interval-Newton sign link, the
   LC/KS transfer, the enclosure-rule definition and integral conservation, and the
   transcendental-image reading). The independent audit adds that the general tracking argument
   has no horizon totality. Even the assignment of constants is a reading (H1), not a checked
   identity.
5. **Clause C is open mathematics.** `Z_Q`; `p2` N1/N3 is read, inherits `p2`'s H16, and only
   non-equality plus the exact integral faces are decided.

An `f1-strict-assembly.chem.py` would therefore have to start from renamed sorries (`J1` to
`J5`, `Z_Q`) and from a rational-independence hypothesis, and would conclude nothing the leaf
does not already claim. The project rule says a child is strict only when its whole statement is
strict, so the honest outcome is `math-open` and no program.

## 5. Remaining clauses, and the needed features

| Clause | Status | Exact blocker / needed step |
|---|---|---|
| A1. Zero test for `E` | hand proof complete; **not machine-statable** | `Q`-linear independence of distinct square-free radicals (coefficients in `Q`). chemlean has only a real sort, over which the statement is false (machine-checked counterexample). Needs a rational/integer sort plus field theory: a new chemlean rule, not merged. |
| A2. Strict sign after the zero test | hand proof complete; non-strict | rational intervals around the exact value, with the a1/a2 sign procedures read as given; the termination of `radical_sign` is the same rational-coefficient step as A1. |
| B1. Local existence on the horizon | named `sorry` J1 | Picard-Lindelof, textbook; quoted, not read. Needs `ode-flow` and a source read. |
| B2. Interval value contains the range | named `sorry` J2 | textbook interval analysis; quoted, not read. Needs `ode-flow` / interval-arithmetic support. |
| B3. Taylor remainder | named `sorry` J3 | Taylor with integral remainder; quoted, not read. Needs `taylor-mvt`. |
| B4. Mean value and intermediate value at the crossing | named `sorry` J4 and J5 | textbook; quoted, not read. Needs `taylor-mvt` and `events-happen`. |
| B5. Width recursion, guard, halving | checked in the leaf, but joined to the real flow by H1 to H3 | the constants identification and the sign link are readings; no horizon totality. |
| B6. LC/KS close-approach extension | named `sorry` J6, joins H4 | regularized chart; quoted, not read. Extension beyond (E)'s hypothesis. |
| C1. Boundary equality decided | **open** `Z_Q`; refuted as a total decision | `p2` N1/N3 read, inherits H16; non-equality semi-decided, integral faces decided. Math-open. |

Needed chemlean features, from `CHEMLEAN-GAP-MAP.md`, **insufficient alone**: `taylor-mvt` (B3,
B4), `ode-flow` (B1, B2), `events-happen` (B4), `program-formula` (the model-to-code joins).
Not on the gap map list but required by Clause A: a rational or integer sort and field theory
(the `Q`-independence step), which reaches only A1/A2. The open clauses B5, B6-side and C1 would
remain after every feature is added, which is why the label is `math-open`.

## 6. Checks run (fresh, this session)

No new program was written, so there is no new program to check. The F1 programs and the strict
rows in its neighbourhood were run fresh:

- `uv run chemlean --sorries three_bodies/leaves/b4-f-foundations-validated-tracking.chem.py`:
  exit 0, `not finished (28 theorems; resting 7 on sorry, 14 on assumptions)`, listing exactly
  `picard_lindelof_local_existence_and_uniqueness`,
  `the_interval_value_contains_the_range`, `taylor_remainder_with_integral_form`,
  `mean_value_theorem_for_a_C1_crossing`,
  `intermediate_value_theorem_for_a_continuous_crossing`,
  `levi_civita_and_ks_regularize_a_binary_collision`, and
  `no_enclosure_rule_decides_a_transcendental_boundary_equality`.
- `uv run chemlean --sorries three_bodies/leaves/b4-f-foundations-kepler-table-complete.chem.py`:
  exit 0, `not finished (19 theorems; resting 1 on sorry, 9 on assumptions)`, the sorry being
  `the_critical_speed_equality_is_the_open_p2_separation_core`.
- `uv run chemlean --sorries` on `b4-f-foundations-multiquadratic-independence-and-sign.chem.py`:
  `ok (12 theorems; resting 1 on assumptions)`, no `sorry`.
- `uv run chemlean --sorries` on `b4-f-foundations-sign-versus-critical-speed.chem.py`:
  `ok (16 theorems)`, no `sorry`.
- `uv run chemlean --sorries` on `b4-f-foundations-span-basis-and-tower.chem.py`:
  `ok (15 theorems; resting 2 on assumptions)`, no `sorry`.
- `uv run chemlean --sorries` on the eight a7 strict programs `m2-g0490`, `m2-g0491`,
  `m2-g0820`, `m2-g0952`, `m2-g1209`, `m2-g1341`, `m2-g1860`, `m2-g2391`: all exit 0 with no
  `sorry` (11, 8, 4, 8, 7, 10, 8 and 7 theorems).
- `uv run chemlean --sorries three_bodies/general_theorem.chem.py`: exit 0,
  `not finished (10 theorems; resting 1 on sorry, 9 on assumptions)`, the one sorry
  `what_is_left_is_open` at line 328. Unchanged.
- `uv run ruff check` on the five F1 programs above: `All checks passed!`
- `uv run ruff format --check` on the same five: `5 files already formatted`.

The absence of a `sorry` in the multiquadratic and sign programs does **not** make them strict:
their load-bearing steps are the hand proofs of Part 1 and sections 2 to 5, and the strict rule
counts joins made by reading. The absence of a `sorry` in the eight a7 rows is genuine, but
those rows do not state F1's clauses.

## 7. Sources, and whether they were read

Read this session: `LEAF_B.md` (tree, rows D and F1, D to Q); `M2-PARENT-INVENTORY.md`;
`M2-STRICT-REGISTRY.md` (all rows; the F1 search and the eight a7 rows); `CHEMLEAN-GAP-MAP.md`
(ranked summary, per-gap sections, per-child table); `m1-micro-inventory.md` (the F rows);
`B-NONH-AUDIT.md` (F1 entries and the f-foundations totals); the F1 leaves
`b4-f-foundations-validated-tracking.md` and `.chem.py` in full,
`b4-f-foundations-kepler-table-complete.md`,
`b4-f-foundations-multiquadratic-independence-and-sign.md` (head and Part 4),
`b4-f-foundations-sign-versus-critical-speed.md` (head and status), and the eight
`m2-g0490`/`g0491`/`g0820`/`g0952`/`g1209`/`g1341`/`g1860`/`g2391` `.md` heads; the chemlean
`docs/specs/language.md` (`use`) and `src/chemlean/joins.py` (`joined`).

Quoted, not read here: Picard-Lindelof, the interval inclusion theorem, Taylor's theorem, the
mean value and intermediate value theorems, Levi-Civita and Kustaanheimo-Stiefel, Moore,
Neumaier, Lohner, Tucker; the field-theory sources of a1/a4 (Besicovitch, Mordell, Bochnak-Coste-
Roy); note 16. Nothing in this report rests on any of them beyond the named sorries and joins
already recorded in the F1 leaves.

## 8. Exact classification

`math-open`. F1 cannot be made strict: no strict micro-leaf states either half, the exact-sign
half needs a rational/integer rule chemlean does not have and a field-theory proof, the
finite-tracking half rests on seven named textbook inputs and six read joins with no horizon
totality, and the boundary clause `Z_Q` is open. No consumer proof is written and no fake
composition is offered. The nearest strict rows, the eight a7 micro-obligations, are recorded in
section 3 and consumed by no program here.
