# m1-extract-q: mechanical micro-ledger for child Q under parent D

Date: 2026-12-14. Read-only extraction. This file adds no proof program and edits no existing
file. Sources read: `LEAF_B.md` (the Q row and the "D to Q" paragraph); the directly linked
dependency ledger `three_bodies/leaves/b4-x-integration-assemble-poq.md` and its program; and
`three_bodies/fact_what_is_left.chem.py` only for the statement of
`what_goes_on_for_ever_is_one_of_three_kinds` / `the_three_kinds_below_zero`. No paper was read.
Nothing here closes Q or D.

## Q's exact remaining claim

Under parent D, child Q is the node "Separate the remaining negative-energy motions". Its exact
claim, as the linked ledger states it, is:

> Let x be an exact rational start with E < 0, NOHIT(x, d), and no escape with positive limit
> speed. Let S = max(r12, r13, r23) be the size. Set
> B := [limsup S < infinity], O := [limsup S = infinity and liminf S < infinity],
> P := [liminf S = infinity]. Then exactly one of B, O, P holds.

The linked ledger proves the finite cover-and-disjointness of the three predicates, imports the
three-kind classification, and proves the two class-shape transfers P1&P2&P3 => P and
O1&O2&O3 => O. **The partition is not open; Q's OPEN badge is the decision** (a finite method that
tells which kind holds for a given rational start). This ledger does not attempt the decision.

## Rule used

Eligible: a self-contained elementary implication with exact hypotheses and one proof step, in
small finite algebra, order, substitution, or finite enumeration, that current chemlean can check
with the constructs already used by the linked program (`unknown(..., above=0)`, `given(...)`,
`show(...)`, exact rational comparison). A geometric or scalar fact may appear **only as an exact
antecedent** of such an implication, never as its conclusion. Everything needing A06, A15,
wave-integral composition, a cited source, an unproved read-only join, external analysis, or
numerical evidence is dropped in the last section.

**Hypothesis audit.** The only facts carried as hypotheses are (i) the pointwise geometry
`r_ik >= R_k - a`, `S >= r_ik`, `S <= R_k + a`, (ii) the Jacobi energy split
`E_pair = E - h + c`, and (iii) the class labels B/O/P as case predicates. Each is used only as an
antecedent of order/substitution arithmetic, so no conclusion of Q appears as its own hypothesis.
The derivations of (i) and (ii), and the identification of the labels with limits of S, are dropped
below.

## Coverage of the claim's cases

| Case of Q | Eligible rows | Dropped pieces (ids below) |
| --- | --- | --- |
| Partition / exactly one kind | Q-M01, Q-M09 | Q-D07, Q-D10, Q-D13, Q-D18 |
| B (bounded, limsup S < infinity) | Q-M01 only (its membership predicate) | Q-D12; no self-contained elementary B content |
| P (liminf S = infinity) | Q-M02, Q-M03, Q-M04, Q-M05, Q-M06 | Q-D01, Q-D02, Q-D03, Q-D08, Q-D09, Q-D14, Q-D15 |
| O (limsup infinity and liminf finite) | Q-M07, Q-M08 | Q-D04, Q-D05, Q-D06, Q-D08, Q-D11, Q-D14 |
| Decision (which kind for a given start) | none | Q-D11, Q-D16, Q-D17 |
| Reading bookkeeping (auxiliary) | Q-M10 | Q-D03 |

## Eligible micro-obligations

All bounds are exact rationals. `a > 0` is the close-pair bound `G P0 / |E|`; `W = -E > 0`;
`S1 > 0` is the section; `B > 0` a preset bound; `M > 0` a visit peak; `delta, eps1, eps2 >= 0`.
"Route" names the existing theorem in `b4-x-integration-assemble-poq.chem.py` whose checked
`given`-hypothesis scalar fragment is exactly this row (the program runs; it is not finished and
rests on the six named sorries P1-P3, O1-O3).

| id | exact hypotheses | exact conclusion | one proof step | route / status |
| --- | --- | --- | --- | --- |
| Q-M01 | The pair (sup, inf) of finiteness flags is one of (f,f), (i,f), (i,i) (the feasible `(limsup finite?, liminf finite?)` patterns under liminf <= limsup). | Exactly one of B = [sup = f], O = [sup = i and inf = f], P = [inf = i] holds. | Finite enumeration: on each of the three patterns the indicator sum `[sup=f] + [sup=i and inf=f] + [inf=i]` equals 1. | `the_partition_is_the_limsup_liminf_split` — CHECKED (finite model) |
| Q-M02 | `r_ik >= R_k - a`; `S >= r_ik`. | `S >= R_k - a`. | Transitivity of order. | `the_size_is_within_a_of_the_far_body_distance` — CHECKED |
| Q-M03 | `R_k >= B + a`; `S >= R_k - a`. | `S >= B`. | `S >= R_k - a >= (B + a) - a = B`. | `a_far_body_leaving_a_bound_pair_takes_the_size_past_every_bound` — CHECKED, uniform in B |
| Q-M04 | `E_pair = E - h + c`; `h >= 0`; `c >= 0`; `W = -E`; `W > 0`; `c <= W/2`. | `E_pair <= -W/2` and `E_pair < 0`. | Substitute: `E_pair <= E + c <= -W + W/2 = -W/2 < 0`. | `the_bound_pair_has_a_negative_pair_energy` — CHECKED |
| Q-M05 | `E_pair = E - h + c`; `h >= 0`; `c >= 0`; `h <= delta`; `c <= delta`. | `E - delta <= E_pair <= E + delta`. | Substitute: `E_pair <= E + c <= E + delta`; `E_pair >= E - h >= E - delta`. | `with_zero_limit_speed_the_pair_energy_tends_to_E` — CHECKED |
| Q-M06 | `R_k'^2 <= eps1`; `j^2 / R_k^2 <= eps2`; `R_k > 0`. | `R_k'^2 + j^2 / R_k^2 <= eps1 + eps2`. | Add the two inequalities termwise. | `a_bounded_spin_and_a_vanishing_radial_speed_vanish_the_relative_speed` — CHECKED |
| Q-M07 | `S <= R_k + a`; `R_k = S1`. | `S <= S1 + a`. | Substitute `R_k = S1`. | `a_return_to_the_section_bounds_the_size` — CHECKED |
| Q-M08 | `M >= B + a`; `S >= M - a`. | `S >= B`. | `S >= M - a >= (B + a) - a = B`. | `a_peak_past_every_bound_takes_the_size_past_every_bound` — CHECKED, uniform in B |
| Q-M09 | The three feasible patterns of Q-M01; O = [sup = i and inf = f]. | `(exists p: sup = i and not O) and (exists p: inf = f and not O)`. | Exhibit (i,i) for the first conjunct and (f,f) for the second; finite check. | `neither_o1_nor_o2_alone_pins_the_class_o` — CHECKED (finite model) |
| Q-M10 | `(S, C)` ranges over {true,false}^2; accept iff `S and C`. | Exactly one accepting row; `(S true, C false)` is a non-accepting pair. | Four-row truth table. | `the_total_reading_is_the_promise_reading_plus_clearance` — CHECKED (finite boolean) |

Q-M10 is auxiliary reading bookkeeping, not a case of Q's mathematical claim. It is eligible
because it is pure finite boolean algebra; it is listed because the linked Q ledger uses it.

**No row is a closure.** Q-M01 is a model over flag pairs, not a proof that any orbit realizes
them; Q-M02/Q-M03/Q-M07/Q-M08 are pointwise order steps for a **fixed** bound B, not liminf/limsup
statements; Q-M04/Q-M05/Q-M06 are pointwise epsilon-bounds, not limits. Connecting them to B, O, P
needs the dropped joins below. Q remains OPEN, and none of the six named sorries of the linked
program is discharged here.

## Dropped pieces, and why each is ineligible

- **Q-D01 — P1: an admissible outward crossing of `R_k = S >= S0` with inner gap `<= a`, plus
  hypothesis A (the crossing's pair is the one bound at late times).** Requires locating a last
  outward leg for a given start; existence/completeness argument, external analysis, not a
  self-contained implication.
- **Q-D02 — P2 = H16: `Delta = R_k' - v* = 0` gives the critical shot (`R_k -> infinity`,
  `R_k' -> 0`, pair in the note-16 compact family).** Cited mathematical source (notes 15 and 16);
  a hand proof under review; asymptotic ODE analysis. Also an unproved read-only join.
- **Q-D03 — P3: tail clearance = the hidden clearance C (every gap `> d` for all later t).** A
  whole-tail `Pi^0_1` statement; external analysis via the S/S2 tail dynamics; any such floor
  argument uses wave-integral composition and A06-type integration. Ineligible on four grounds
  (external analysis, whole-tail join, A06, wave-integral composition).
- **Q-D04 — O1: infinitely many returns to `R_k = S1` at times tending to infinity, gaps `>= d`.**
  Existence of the returns for a given start; external analysis.
- **Q-D05 — O2: a subsequence of visit peaks diverges, at times tending to infinity.** Geometric
  growth/unbounded-peaks argument; external analysis (the `CORE-c4` core). Any float bracket for
  the peaks is numerical evidence and is not proof.
- **Q-D06 — O3: every compact transition is valid (one orbit, gaps `>= d`, return times diverge).**
  Close-encounter transition validity; external analysis; rests on node S2.
- **Q-D07 — J-A: the class predicates are the limits of the continuous size `S`, and the
  limit steps themselves** ("from each margin to the limit", `R_k' -> 0` giving relative speed
  `-> 0`, `E_pair -> E`, `R_k -> infinity` giving `liminf S = infinity`, divergent peaks giving
  `limsup S = infinity`). Unproved read-only join plus continuity/limit analysis. Only the pointwise
  rows Q-M02..Q-M08 survive; no limit is asserted here.
- **Q-D08 — J-B: the geometry `S - a <= R_k <= S + a` as a conclusion.** Geometric read join. The
  halves `r_ik >= R_k - a` and `S <= R_k + a` are admitted only as exact antecedents of Q-M02 and
  Q-M07; deriving them is ineligible.
- **Q-D09 — the Jacobi split `E = E_pair + h - c`.** Textbook energy decomposition, unproved join;
  admitted only as an antecedent in Q-M04/Q-M05, never concluded.
- **Q-D10 — the Chazy (b),(c) class-P characterization ("one fixed bound pair + a leaver with
  relative speed `-> 0`" is kind P).** Cited mathematical source; a characterization, not
  elementary algebra.
- **Q-D11 — the decision: a finite method that tells, for each exact rational start, which of
  B, P, O holds.** This is Q's open core (`what_is_left_is_open`, `CORE-c3`, `CORE-c4`). External
  analysis; no elementary proof step exists.
- **Q-D12 — the B-side certificate composition A & S & R & M => B, and `R & M <=> bounded
  diameter`.** Belongs to child B, not Q; whole-orbit dynamics and the S1/S2 cover; external
  analysis. Q's B case has no self-contained elementary obligation beyond its membership predicate
  in Q-M01.
- **Q-D13 — importing `fact_what_is_left.what_goes_on_for_ever_is_one_of_three_kinds` as Q's
  partition instance.** The imported theorem is machine-checked, but its statement is in the
  kind-1/2/3 vocabulary, its own proof records joins made by reading, and matching its kinds to the
  predicates B/O/P is exactly Q-D07. Ineligible as an elementary obligation of this ledger.
- **Q-D14 — every limit/eventually-quantifier step** (`for every B there is a time with S >= B`
  upgraded to `limsup S = infinity`; `for every bound eventually R_k >= B + a` upgraded to
  `liminf S = infinity`; epsilon-bounds upgraded to `-> 0`). External analysis; only the fixed-B
  and fixed-epsilon rows are eligible.
- **Q-D15 — the kinematic decomposition `|v_rel|^2 = R_k'^2 + j^2 / R_k^2`** (radial/tangential
  projection). Unproved geometric join; the tangential projection uses A15 (symbolic trigonometry).
  Only the termwise addition Q-M06 is eligible.
- **Q-D16 — anything requiring A06 (definite integral / FTC part 2)**, including any integrated
  energy drift or tail-floor integral inside P3/O3 and the wave-integral composition across turns.
  chemlean has no integral term former, so this is ineligible by rule. No eligible row here uses an
  integral.
- **Q-D17 — anything requiring A15 (symbolic trigonometry)**: polar angle parametrization,
  `(cos, sin)` rates, or `|v_rel|^2` tangential projection. Ineligible by rule; only the algebraic
  square-sum Q-M06 survives.
- **Q-D18 — numerical evidence** for peak growth, crossing tests, or floor brackets. A float run is
  a guess, not a proof.
- **Q-D19 — the exact energy-sign decision `E < 0`.** This is a domain hypothesis supplied by
  parent F (`F1`/`F2`), not an obligation of Q; the radical-sign comparison is F's, and is outside
  Q's ledger.

## What remains

Nothing in this ledger closes Q. The eligible rows are only the finite and order-theoretic
fragments of the class-shape transfers already checked inside the linked Q program. The blockers
that keep Q open — the six sub-node clauses, the limsup/liminf identification, the geometric and
Jacobi joins, the Chazy characterization, and the decision itself — are dropped above and stay
open. Q under D must not be marked strict.
