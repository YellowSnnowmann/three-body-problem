# m1-extract-m2-frozen-reduces-to-M1: mechanical micro-ledger for child m2-frozen-reduces-to-M1 under parent M2

Date: 2026-12-14. Read-only extraction. This file adds no proof program and edits no existing
file. It does not close the child, M2 or M1 and claims no strict closure.

Scope. Child **m2-frozen-reduces-to-M1** of parent **M2** in [`LEAF_B.md`](../../LEAF_B.md)
(row M2: "A change of the nearest binary -- carry the same margin across every change, or rule
the changes out"). The carrying leaf is
[`m2-frozen-reduces-to-M1.md`](m2-frozen-reduces-to-M1.md) and its program
[`m2-frozen-reduces-to-M1.chem.py`](m2-frozen-reduces-to-M1.chem.py). Read also, and only for
the blockers and the exact claims, the source the leaf rests on by reading: note 107 sections
1, 2 and 4 (`three_bodies/notes/107-b-handover-gate.md`), `LEAF_B.md`, and
`three_bodies/the_end_state.chem.py` lines 15 to 40. No other leaf was opened. No paper was
read. Notes 183 and 184 were not read and are not used.

Program facts used, confirmed by running it: `uv run chemlean` prints
`not finished (13 theorems; resting 4 on sorry, 7 on assumptions)`. `--sorries` names
`note_107_gate_and_concavity`, `the_bootstrap_for_the_escaping_start` (waited on by
`case_two_has_no_diameter_bound`) and `m1_fixed_pair_diameter`. None is discharged here.

## The child's exact remaining claim

The leaf's status line is "reduced, with one half refuted." The claim to split, in the leaf's
own words (sections 3, 4 and 6), is:

> **(M2R)** After the gate freezes the pair (`d > G0`), the inner pair does not change between
> trips once the section is at least `max(S1, 3b)`; compact moments when `jk` is nearest belong
> to S2 and to M1's re-entry step; and what remains of Case II (`2Wd <= m_i m_j`) is M1 for one
> fixed pair `{i,j}`, width `<= b`, floor `d`, on orbits where `k` does not escape.

The leaf also carries a refutation of the alternative "the diameter bound still holds on all of
Case II": an exact rational start in Case II that is safe for all time and escapes at positive
speed (section 5). That refutation is not part of **(M2R)**'s positive content; it removes the
diameter-bound alternative. The exact remaining open claim is the three named `sorry`s and the
"no escape" restriction on **(M2R)**.

So **(M2R)** decomposes as:

1. the classification algebra: in Case II a frozen input forces `m_i > 2 m_k`, so the
   complementary case is Case I;
2. the nearest-pair order fact beyond `2b` (F2);
3. M2 vacuity at section `max(S1, 3b)` (trips; inner pair `{i,j}`);
4. the compact `jk`-nearest moments and their assignment to S2/M1 re-entry;
5. the pointwise bootstrap algebra carried by the escape refutation;
6. the open residual `m1_fixed_pair_diameter`;
7. the refutation of the diameter-bound alternative;
8. the band-H remark and the float prints.

The eligible rows below are only the self-contained elementary fragments of 1, 2 and 5. They do
not prove 3, 4, 6 or 7.

## Rule used

Eligible: one self-contained implication over rational or real scalars, with exact antecedents
and **one** proof step: a substitution, a rearrangement, a sign division, an addition of two
inequalities, or a quotient/remainder identity. A scalar or geometric fact is admitted only as
an exact antecedent, never as a conclusion. Dropped: anything needing A06, A15, wave-integral
composition, a cited mathematical source, an unproved read-only join, external analysis, or
numerical evidence. No desired conclusion is placed among a row's hypotheses.

Legend. **CHECKED** = the carrying program proves the row in this exact form, or the exact
conjunct named. **CHECKABLE** = follows in one stated step from the named antecedents. Every row
has exact fields; no row uses a float.

## Coverage of the child's claim

| Case of **(M2R)** | Eligible rows | Dropped pieces |
| --- | --- | --- |
| Case II mass classification (`d > G0`, `2Wd <= m_i m_j` imply `m_i > 2 m_k`) | M2FR-01, M2FR-02, M2FR-03 | M2FR-D01 (note 107 gate and Case I bound) |
| F2: nearest pair is `{i,j}` beyond `R > 2b` | M2FR-04 (arithmetic only) | M2FR-D02 (triangle inequality and centre join) |
| M2 vacuous at section `max(S1, 3b)`; every trip has inner pair `{i,j}` | none | M2FR-D03, M2FR-D04, M2FR-D06 |
| Compact `jk`-nearest moments belong to S2 and M1 re-entry | none | M2FR-D05 |
| Pointwise bootstrap algebra carried by the program | M2FR-05, M2FR-06, M2FR-07, M2FR-08, M2FR-09 | M2FR-D08, M2FR-D09 |
| Open residual `m1_fixed_pair_diameter` (M1 for one fixed pair, no escape) | none | M2FR-D07, M2FR-D11 |
| Refutation of the Case II diameter bound | none | M2FR-D08, M2FR-D09, M2FR-D10 |
| Band-H remark and float prints | none | M2FR-D12, M2FR-D13 |
| Source-reading joins | none | M2FR-D01, M2FR-D14 |

## Eligible micro-obligations

### (A) Case II mass classification

| id | deps | exact hypotheses | exact conclusion | one proof step | status / source |
| --- | --- | --- | --- | --- | --- |
| M2FR-01 | none | `W > 0`, `A > 0`, `c < 1`, `G0 = A/(W(1-c))`, `d > G0` | `d W (1-c) > A` | `W(1-c) > 0` from `W > 0`, `1-c > 0`; multiply both sides of `d > G0` by `W(1-c)` and substitute `G0` | CHECKABLE (leaf section 2) |
| M2FR-02 | M2FR-01 | `A > 0`, `W > 0`, `0 < c < 1`, `d W (1-c) > A` | `d W > A` | `d W > 0` from `d W (1-c) > A > 0` and `1-c > 0`; `1-c < 1` gives `d W (1-c) < d W`; chain `d W > d W(1-c) > A` | CHECKED `the_gate_gives_a_floor_on_W_times_d` |
| M2FR-03 | M2FR-02 | `m_j > 0`, `d W > m_j m_k`, `2 W d <= m_i m_j` | `m_i > 2 m_k` | `m_i m_j >= 2 W d > 2 m_j m_k`; divide by `m_j > 0` | CHECKED `an_open_frozen_case_needs_the_inner_mass_above_twice_the_far_mass` |

M2FR-01 is the only bridging step the program does not state as a theorem; it is one
multiplication by the positive scalar `W(1-c)`. The chain M2FR-01 to M2FR-03 is exactly the
leaf's section 2. Its conversion to "if `m_i <= 2 m_k` the input is Case I and has a diameter
bound" is dropped (M2FR-D01), because the Case I bound is the note 107 sorry.

### (B) F2 arithmetic

| id | deps | exact hypotheses | exact conclusion | one proof step | status / source |
| --- | --- | --- | --- | --- | --- |
| M2FR-04 | none | `b > 0`, `R > 2 b` | `R - b > b` | subtract `b` from both sides of `R > 2 b` | CHECKED `far_from_the_pair_the_nearest_pair_is_the_pair` |

M2FR-04 is only the numeric part of F2. F2's conclusion "`r_ik` and `r_jk` are at least
`R - b > b >= r_ij`, so `{i,j}` is nearest" also needs the triangle inequality and the
centre-within-`r_ij` geometry. That composition is dropped (M2FR-D02), not hidden in a
hypothesis.

### (C) Auxiliary pointwise algebra carried by the program

These rows are the exact scalar content of the escape refutation's bootstrap. They are
self-contained and the program checks them, but no row proves motion, continuity, or the
refutation itself; those are dropped (M2FR-D08).

| id | deps | exact hypotheses | exact conclusion | one proof step | status / source |
| --- | --- | --- | --- | --- | --- |
| M2FR-05 | none | `r > 0` | `2 T - a/r = 2 (T - a/r) + a/r` | expand the right side and cancel `-2 a/r + a/r` | CHECKED `the_pair_virial_is_exact` |
| M2FR-06 | none | `r > 0`, `e = (rdot^2 + c2/r^2)/2 - mu/r` | `2 e r^2 + 2 mu r - c2 = r^2 rdot^2` | substitute `e`, distribute `r^2`, cancel `+c2 - c2` and `-2 mu r + 2 mu r` | CHECKED `the_kepler_radial_identity` |
| M2FR-07 | none | `X > 0`, `w > 0`, `s >= 0` | `d/ds[-1/(2 w (X + w s)^2)] = 1/(X + w s)^3` | differentiate the rational function and cancel one factor `(X + w s)` | CHECKED `the_tide_integral_has_this_antiderivative` (first conjunct) |
| M2FR-08 | none | `X > 0`, `w > 0`, `s >= 0` | `d/ds[-1/(w (X + w s))] = 1/(X + w s)^2` | differentiate the rational function and cancel one factor `(X + w s)` | CHECKED `the_tide_integral_has_this_antiderivative` (second conjunct) |
| M2FR-09 | none | `v > 0`, `X > 0`, `M > 0`, `v^2 X > 4 M` | `v - M/((v/2) X) > v/2` | rewrite `M/((v/2) X) = 2 M/(v X)`; the conclusion is equivalent to `v^2 X > 4 M` after multiplying by `v X > 0` | CHECKED `the_far_body_bootstrap_closes` |

## What the rows cover, and what they do not

- **No row proves M2 vacuity.** The conclusion "no change of inner pair between trips" is
  M2FR-D03 to M2FR-D06, and needs `the_end_state` by reading plus the compact-moment argument.
- **No row proves the open residual.** `m1_fixed_pair_diameter` is M2FR-D07: the named sorry
  and the actual remaining claim.
- **No row proves the Case II escape.** M2FR-05 to M2FR-09 are scalar steps. The hand bootstrap
  (Jacobi equations, tide bound, rates, ODE continuation, continuity) is M2FR-D08. The exact
  rational start and its constant checks are M2FR-D09.
- **M2FR-01 to M2FR-03 are classification only.** They do not state the Case I diameter bound,
  which is note 107 by reading (M2FR-D01).
- **M2FR-04 is only `R - b > b`.** It does not by itself say `{i,j}` is the nearest pair.
- **M2FR-05 to M2FR-09 are auxiliary.** They are listed because they are self-contained and the
  program checks them, not because they supply any part of **(M2R)**'s dynamics.

## Dropped pieces, and why each is ineligible

- **M2FR-D01 — note 107 gate, width `b`, and the Case I diameter bound**
  (`note_107_gate_and_concavity`). The freeze of the order of `r_ij` and `r_ik`, the bound
  `r_ij <= b`, and the concavity diameter bound for `2Wd > m_i m_j` are a cited mathematical
  source and a hand proof, joined by reading (note 107 sections 1, 2, 4). Unproved read-only
  join and external analysis; named `sorry`, program line 57. Only the mass algebra M2FR-01 to
  M2FR-03 is eligible.
- **M2FR-D02 — the full F2 conclusion.** "`r_ik` and `r_jk` are at least `R - b > b >= r_ij`,
  so `{i,j}` is the nearest pair" needs the triangle inequality and the fact that the `ij`
  centre is within `r_ij` of both bodies. That is a geometric join, not a scalar step. Only the
  arithmetic `R - b > b` (M2FR-04) is eligible.
- **M2FR-D03 — trips and M2 vacuity at section `max(S1, 3b)`.** The claim that at size above
  `3b` the largest gap is `r_ik` or `r_jk`, that `R >= (largest gap) - r_ij > 2b`, and that
  every trip has inner pair `{i,j}` rests on `the_end_state`'s trip counting and on the join
  that raising `S1` to `max(S1, 3b)` is allowed (by reading its docstring). Unproved read-only
  join plus geometric analysis. The leaf records the caveat that it did not re-read
  `a_far_body_goes_out_or_turns_back`.
- **M2FR-D04 — "every trip has inner pair `{i,j}`" and "there is no change between trips".**
  Both are consequences of M2FR-D03 and inherit its ineligibility.
- **M2FR-D05 — compact `jk`-nearest moments.** "If `r_jk < r_ij <= b` then `R <= 2b`, such a
  moment is compact, lies between a re-entry and the next launch, and belongs to S2 and M1's
  re-entry step." Compactness and the dynamical placement are external analysis; the leaf
  states the piece is still open and not solved here. No elementary implication.
- **M2FR-D06 — the conclusion "M2 is vacuous".** The assembly of D03 and D05: no inner-pair
  change between trips. It depends on unproved read joins and open dynamics, so it is
  ineligible.
- **M2FR-D07 — `m1_fixed_pair_diameter`.** The open residual: `d > G0`, `2Wd <= m_i m_j`, no
  final departure of `k`, therefore a common margin at every turn for the fixed pair `{i,j}`.
  It is the target claim, not a micro-obligation; it is an open `sorry` (program line 210) and
  an open reduction.
- **M2FR-D08 — the escape bootstrap and `case_two_has_no_diameter_bound`.** The hand proof of
  the Jacobi equations, the tide bound `|DF| <= 2/|x|^3`, the rates `e' = q'.tide` and
  `c' = q x tide`, ODE continuation, and the continuity/bootstrap argument. External analysis;
  sorry `the_bootstrap_for_the_escaping_start` (program line 189).
- **M2FR-D09 — the exact start and its constant checks.** `the_start_is_in_the_frozen_case_two`
  and `the_bootstrap_numbers_close` are exact rational ground evaluations of one fixed tuple.
  They are a witness for M2FR-D08, not a general implication; their only role is the refutation
  whose conclusion is dropped. Numerical/witness evidence serving external analysis.
- **M2FR-D10 — the refutation statement and its meta corollary.** "Case II contains a safe
  escape", "no diameter bound holds on all of Case II", and "any condition on masses, `W`,
  `L`, `d`, gate alone that is true at this start cannot give a diameter bound" are a
  counterexample claim plus a quantifier/meta statement over all such conditions. External
  analysis. Not a case of **(M2R)**'s positive content.
- **M2FR-D11 — "what remains of Case II is exactly M1 for one fixed pair."** The classification
  needs M2FR-D08 to remove escaping orbits and M2FR-D07 to supply M1; both are dropped, so the
  equivalence is ineligible.
- **M2FR-D12 — the band H remark.** "Whether Case II lies inside the band of H is not shown; I
  did not read notes 183 and 184." Not read, not claimed; no obligation.
- **M2FR-D13 — the float prints.** The `show_the_start` decimals (`W = 164.30358`,
  `G0 = 0.00017520`, `tau = 2.6881e-05`, `b = 0.0065455`) and any numerical bracket are for
  reading only; a float run is a guess, not a proof.
- **M2FR-D14 — the source-reading joins.** Note 107 sections 1 to 5, the note 92 concavity
  estimate quoted through note 107, and the `the_end_state` docstring on a larger section. Any
  conclusion resting on one of these is ineligible here.

## What remains

The child stays open. The unproved core is M2FR-D03 to M2FR-D07: M2 vacuity at section
`max(S1, 3b)`, the compact `jk`-nearest moments, and `m1_fixed_pair_diameter` for one fixed
pair on non-escaping orbits. The eligible rows are the mass algebra M2FR-01 to M2FR-03, the F2
arithmetic M2FR-04, and the auxiliary pointwise algebra M2FR-05 to M2FR-09. None is a closure,
and no strict closure is claimed. The three named `sorry`s of the carrying program remain open.
