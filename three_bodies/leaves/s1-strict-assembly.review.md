# Review: s1-strict-assembly

Independent adversarial review of [s1-strict-assembly.md](s1-strict-assembly.md) for parent
**S**, child **S1**. Reviewed against the live `LEAF_B.md` S1 row, the eight canonical child
reports and programs, the twelve scalar micro-leaves the report cites, and the newest S1
descendant assembly the report does not cite.

**Verdict: `strict_closed = false`, classification `math-open` confirmed.**

The bottom line is right: no consumer program can be written, and S1 cannot be closed. Every
one of the eight canonical direct children is non-strict, the twelve cited micro-leaves prove
only scalar consequences and do not compose to S1, and genuine open mathematics remains even
if every missing chemlean feature were supplied. The report's blocker list is partly stale
against a newer descendant assembly, but that leaf also declares `strict_closed = false`.

## 1. Fresh checks run in this review

```sh
uv run chemlean --sorries three_bodies/general_theorem.chem.py
# exit 0: not finished (10 theorems; resting 1 on sorry, 9 on assumptions)
# only sorry: line 328 theorem 'what_is_left_is_open'

uv run chemlean --sorries  <each of the 8 canonical S1 child .chem.py>
uv run ruff check          <the 8 child and 12 micro programs>
uv run ruff format --check <the 8 child and 12 micro programs>
```

- `s1-strict-assembly.chem.py` does not exist, as the report states (`ls` and `find` agree).
- Child `--sorries` results reproduce the report's table exactly:
  - `s1-far-gaps-and-pair-identity`: ok (19 theorems), no sorry.
  - `s1-tidal-force-and-potential-bounds-general`: 1 sorry, `taylor_remainder_and_segment_steps`.
  - `s1-spin-and-energy-drift-whole-excursion`: 2 sorries (`averaging_remainder_note_87_section_3`,
    `quartic_equals_true_integral`).
  - `s1-averaging-remainder-many-revolutions`: 2 sorries (`analysis_steps`,
    `outer_arc_perturbation_join`).
  - `s1-escape-and-return-endpoint-hypotheses`: 1 sorry, `drift_over_excursion`.
  - `s1-compact-launch-set-interval-validation`: 1 sorry, `grazing_launch_band_outside_the_spin_margin`.
  - `s1-degenerate-torque-and-high-eccentricity`: 3 named sorries.
  - `b4-s1-excursions-parent-assembly`: ok (19 theorems, resting on assumptions), no sorry.
- The general-theorem `--sorries` output matches section 8 of the report word for word.

## 2. Child statement and whole-statement coverage

The `LEAF_B.md` S1 row (line 107) is quoted correctly: an admitted exterior launch, all gaps
`>= d` up to re-entry or for the entire final leg, and the caution that one endpoint spin value
does not suffice. The report's expansion of "admitted" via
`b4-s1-excursions-parent-assembly` section 2 (positive launch margin `j_l`, interval
`d <= a_lo < a_hi`, section `S >= S_0`) is a faithful reading of the assembly's hypotheses.

No child covers the whole statement strictly. The strongest descendant,
`b4-s1-excursions-parent-assembly`, proves a conditional implication and says so in sections
8 and 12. The eight children therefore jointly leave the statement open, and the report's
"no strict descendant to consume" is correct.

## 3. The twelve strict micro-leaves do not compose

All twelve cited rows (`g0271`, `g0384`, `g0385`, `g0506`, `g0618`, `g1216`, `g2680`, `g2824`,
`g2825`, `g2826`, `g3461`, `g3815`) are present, tagged to
`s1-escape-and-return-endpoint-hypotheses`, and each independent `m2-gXXXX.review.md` verdict
says `strict_closed = true`. The registry rows agree. But the micro-reviews state explicitly
that each proves only one scalar implication and closes no child. Reading them confirms they
are real-algebra facts about `kappa, a, e, d, J, j_l, loss`; none states the vector, tidal,
Kepler, or drift joins that turn those scalars into the physical quantities of the motion.
The report's section 3 argument is sound.

One caveat about evidence provenance: the leaf `.md` files themselves say "no strict closure
claimed" (for example `m2-g2826.md`, `m2-g0384.md`, `m2-g3461.md`). Strictness is supplied by
the separate `.review.md` verdicts and the registry, not by the leaf self-assessments. The
report relies on the registry, which is the right source, but a reader should not expect the
leaf files to confirm it.

## 4. Findings that qualify the report

1. **A newer assembly supersedes the one the report cites.**
   `b4-s1-excursions-b4-cert-s1-assembly.md` / `.chem.py` (same mtime as the cited assembly)
   says it "supersedes" `b4-s1-excursions-parent-assembly`. It separates S1-floor (proved from
   an admitted launch, conditional on the hand-proved tidal input r8 and joins J1-J6) from
   S1-admission (assigned to node A) and states the floor "does not use H3, DR, the regress, the
   tangency decision, S2, or H". The report never mentions this leaf. The verdict does not
   change: the newer leaf declares `strict_closed = false` and its program still lists eight
   named sorries. But the report's blocker attribution is stale: it charges the grazing band,
   the P2/P3 equality, and S2's uniform `j_*` to S1-floor, while the newer leaf assigns the band
   and the equality to nodes A and P and S2 to the parent S. Those items still block a strict
   canonical S1 only because the canonical child set includes the compact-launch and
   degenerate-torque children.

2. **"DR is not in the repo" in the section 2 table is inaccurate.**
   `s1-uniform-drift.md` / `.chem.py` and `r2-g1-drift-bootstrap-nohit` are in the repo; the
   uniform DR is hand-proved conditional on J1-J5, with `no sorry` in `s1-uniform-drift.chem.py`.
   The report's section 3 later states this correctly, so the table row is stale rather than
   load-bearing. The strict blocker remains the `drift_over_excursion` sorry in the escape
   child, not the absence of every DR argument.

3. **Strict-leaf count is off by one.** Line 14 says "the 464 strict leaves"; the current
   `M2-PARENT-INVENTORY.md` states 465 (219 H, 246 non-H). Cosmetic, not load-bearing.

4. **Ruff is not green, but not because of this task.** Current `ruff 0.17.7` reports E501 and
   SIM300 violations in unchanged child programs (for example `s1-far-gaps-and-pair-identity`,
   `s1-averaging-remainder-many-revolutions`, `s1-compact-launch-set-interval-validation`), and
   `uv run ruff check .` fails on pre-existing and tracked scratch files as well. The author is
   correct that no Ruff run applies to a program that was not written; the tree should not be
   described as lint-clean on that basis.

5. **TAIL attribution is inherited from the older assembly.** The cited parent assembly needs
   TAIL for its final-leg branch (section 5); the newer certified assembly claims its Route A
   closes the final leg by continuity. Neither is strict, so this changes no verdict, but the
   report's "TAIL: open, from P1" should be read as a blocker of the older assembly route.

## 5. Classification

`math-open` is confirmed, not `missing-chemlean-feature`. The missing features named in section
5 (`taylor-mvt`, `vectors`, `series`, `integrals-ext`, `source-join`) are real co-blockers: the
tidal hand proof, the DR joins J1-J5, and the vector-to-scalar steps in the newer certified
assembly all need them. But even with every one of those features, open mathematics remains:
the grazing-band decision cannot be made by the finite-order test, the degenerate-torque
statement is ill-posed as given, and the exact equality `min J = 0` / tangency decision is open
(`r14`, core c3) with no rational start decided either way. These are mathematical gaps, not
machine-checkability gaps. The newest assembly leaf itself reaches the same status:
`proved-conditional`, `strict_closed = false`.

No consumer program can bridge S1 without passing these open clauses in as hypotheses. Writing
one would be disguised composition. The report's refusal to write `s1-strict-assembly.chem.py`
is correct.
