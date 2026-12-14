# H313 feature retry review: first hits (`hits`)

Leaf: `h313-traverse-extraction`. Chemlean commit: `6f04e153`
(full hash `6f04e153299ade20f6e562c101820d66d7e436f7`). Review date: 2026-12-14.

**candidate=false**

The retry is correctly blocked. There is no CANDIDATE STRICT result, including no
result pending a follow-up PR. The child remains non-strict. No `sorry` was removed,
and no newly proved step was claimed.

## Original claim and scope

The original claim was not weakened. The `.chem.py` docstring at lines 98-101 still
asks for the first lower endpoint and last preceding upper endpoint of an arbitrary
continuous `g`, with `g(0) > u > l >= g(s)`, the two level equalities, and the strict
open-band inequality. This is the intermediate value lemma in markdown section 4.
The retry quotes that statement and does not add monotonicity, a positive descent
rate, a Lipschitz hypothesis, or any other antecedent.

A fresh `git diff --exit-code origin/main --
three_bodies/leaves/h313-traverse-extraction.chem.py
three_bodies/leaves/h313-traverse-extraction.md` produced no diff and exited 0.
The worktree diff for those two files is also empty. Thus the retry did not alter the
original theorem or its markdown claim.

Both required uses remain open: markdown section 4 selects `t1,t2` for the `f`
traverse (item 3), and section 6 applies the same lemma again to select `s1,s2` for
the action traverse (item 4). The hand-written proof and the J1-J6 reading joins do
not discharge the named `sorry` or count as chemlean evidence.

## Fresh required checks

Run from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves` with the
chemlean checkout at the commit above.

```text
$ uv run chemlean three_bodies/leaves/h313-traverse-extraction.chem.py
three_bodies/leaves/h313-traverse-extraction.chem.py: not finished (11 theorems; resting 1 on sorry, 10 on assumptions)
exit=0

$ uv run chemlean --sorries three_bodies/leaves/h313-traverse-extraction.chem.py
three_bodies/leaves/h313-traverse-extraction.chem.py: not finished (11 theorems; resting 1 on sorry, 10 on assumptions)
  three_bodies/leaves/h313-traverse-extraction.chem.py:101: theorem 'intermediate_value_selection_of_endpoints'
    to show: intermediate value theorem for a continuous real function; proved in words in the markdown, section 4
exit=0

$ uv run chemlean --proofs /tmp/h313-traverse-extraction-feature-review-proofs.json three_bodies/leaves/h313-traverse-extraction.chem.py
three_bodies/leaves/h313-traverse-extraction.chem.py: not finished (11 theorems; resting 1 on sorry, 10 on assumptions)
/tmp/h313-traverse-extraction-feature-review-proofs.json: ok (10 theorems about every case, checked again)
exit=0
```

## Certificate inspection

The fresh JSON has format 1, ten theorem entries, and seventeen statements. Every
statement has rule `numbers`; there is no first-hit or continuity statement. The ten
entries are exactly:

- `far_point_has_small_binding`
- `the_diameter_forces_a_large_scaled_radius`
- `initial_value_is_above_the_upper_endpoint`
- `pericentre_floor_on_the_outer_radius`
- `action_identity_term_is_exact`
- `cubic_bound_for_the_action_remainder`
- `y_small_puts_s_in_the_working_range`
- `traverse_endpoints_of_the_action`
- `middle_of_the_action_traverse_lies_in_the_f_band`
- `twelve_d_below_rho_K_keeps_eccentricity_real`

There is no entry for `intermediate_value_selection_of_endpoints`. The certificates
therefore check only the pre-existing scalar micro-obligations. They do not prove
existence of either traverse and do not close any part of the continuity argument.

## Independent probe check

The four existing probes were rerun at the same chemlean commit. Their outputs match
the retry file:

```text
$ uv run chemlean /tmp/h313_probe_falling.chem.py
/tmp/h313_probe_falling.chem.py:13: error: '- g' may rise more slowly than 'c': its change is - a
exit=1

$ uv run chemlean /tmp/h313_probe_positive.chem.py
/tmp/h313_probe_positive.chem.py: ok (1 theorems; resting 1 on assumptions)
exit=0

$ uv run chemlean /tmp/h313_probe_ivt.chem.py
/tmp/h313_probe_ivt.chem.py:13: error: 'g - l == 0' does not hold in every case: it fails for g = -1000, l = -1, u = -1/3
exit=1

$ uv run chemlean /tmp/h313_probe_ivt2.chem.py
/tmp/h313_probe_ivt2.chem.py: ok (1 theorems)
exit=0
```

The successful positive-rate probe is not a proof of the leaf: it explicitly adds
`-a >= c` to `throughout`, an assumption absent from the original claim. The finite
`least` probe concerns two listed unknowns, not a condition-selected closed set of
times. Neither successful probe supplies any missing leaf step.

## Exact blockers

1. **Rate mismatch.** ADR 41 and `docs/specs/first-hits.md` require a level rising
   by at least a fixed `c > 0`. The original IVT assumes continuity alone. The cited
   physical speed bound gives at most `-cap <= f' <= cap`; for the rising level
   `l-f` this does not imply the required positive lower rate. The falling probe
   confirms that `hits` rejects the available hypothesis shape.
2. **No permissible strengthening.** Adding `-f' >= c > 0`, or monotone descent,
   would change the theorem. The successful positive probe demonstrates the missing
   antecedent rather than proving the original statement.
3. **No general continuity/IVT statement.** At this commit the language has no
   predicate for an arbitrary continuous real function and no theorem quantifier over
   such functions. The named `sorry` therefore cannot be replaced by a few scalar
   pointwise cases.
4. **No condition-selected extremum.** `least` and `greatest` cover finitely many
   written-out polynomials. They cannot express the least time in
   `{t in [0,S] : g(t) <= l}` or the greatest preceding time in
   `{t : g(t) >= u}`, and they supply no completeness argument.
5. **Both traverses depend on the gap.** Items 3 and 4 both require the same general
   intermediate value selection. The ten scalar certificates do not reduce that
   dependency.

A sound continuation needs a new chemlean rule and certificate support for the full
continuity-based selection, with tests and an ADR through a chemlean PR. Until then,
`three_bodies/leaves/h313-traverse-extraction.chem.py:101` remains open and the leaf
must not be promoted.

Sources read for this review: the leaf `.chem.py`, its markdown, the feature retry,
chemlean ADR 41, `docs/specs/first-hits.md`, `docs/specs/finite-sets.md`, and
`docs/specs/language.md`; the fresh proof JSON and all four probe programs were
inspected directly. No outside source was used.
