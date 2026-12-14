# f3-strict-assembly.review: independent review of parent F, child F3

Date: 2026-12-14. Reviewer of the assembly result in
[f3-strict-assembly.md](f3-strict-assembly.md) for parent F, child F3.
Reviewed: the exact child source
[b4-f-foundations-f3-clearance-of-parabolic-orbits.md](b4-f-foundations-f3-clearance-of-parabolic-orbits.md)
and its program, the canonical synthesis `b6-focus-f-f3.md` and program, the child node in
[LEAF_B.md](../../LEAF_B.md), every claimed dependency leaf, the strict registry, the parent
inventory, the gap map and the mechanical ledger. Nothing was edited except this review file.
No agent or workflow was launched and nothing was committed.

**Verdict: `strict_closed = false`. Classification `math-open` is CONFIRMED, not corrected.
`used_micro_leaves = []` is correct. No consumer program exists and none can remove the open step.**

## 1. Fresh checks actually run in this worktree

`uv run chemlean --sorries` on the two programs the classification rests on:

- `b6-focus-f-f3.chem.py`: prints the child verdict line, then
  `not finished (21 theorems; resting 1 on sorry, 12 on assumptions)`. `--sorries` lists exactly
  `the_per_start_clearance_decision` at line 386. Matches the report's section 9 exactly.
- `b4-f-foundations-f3-clearance-of-parabolic-orbits.chem.py`: prints
  `parabolic clearance: verdict is the gap comparison; 5 named sorries`, then
  `not finished (13 theorems; resting 5 on sorry, 3 on assumptions)`. `--sorries` lists exactly the
  five named steps at lines 166, 177, 190, 203, 216. Matches the report.

`uv run ruff check` on both programs: `All checks passed!`.
`uv run ruff format --check` on both: `2 files already formatted`.

There is no `f3-strict-assembly.chem.py` (the report says so, and `ls` confirms), so there is no
new program to run through chemlean or Ruff. That is consistent with the author result's
`assembly_file = ""`. The report is 249 lines, at or below the 500-line limit.

`--sorries` on `general_theorem.chem.py` was started as a background sanity run but had not
returned when this review was written; it is not relied on. The report also does not rely on it and
says so. No theorem under it was changed.

## 2. The registry claim is correct

`M2-STRICT-REGISTRY.md` has **437** unique obligation rows (its header says 437; a row count of
`^| [gNNNN]` gives 437). Searching the rows for `f3`, `b4-f`, `foundations-f`, `clearance`,
`homothetic`, and the branch labels `F1`/`F2`/`F3` finds **0** rows. The only `parabolic` hits are
the separate `b4-p-parabolic-b2-computable-separation-equivalence` P2 leaf, which the report
explicitly excludes. So there are no strict micro-leaves under F3 or any leaf it consumes, exactly
as section 2 says.

The one place this could have gone wrong is the gap between the 437-row manifest and the 464-leaf
reconciled strict set. `M2-PARENT-INVENTORY.md` says the extra 27 are **older H leaves**, and
"every non-H strict leaf is in the mechanical manifest." F3 is non-H. So no F3 strict micro-leaf
is hiding in the 27. The report's `used_micro_leaves = []` is right.

`M2-PARENT-INVENTORY.md` also confirms 143 non-strict direct children, 0 strict direct children,
0 ready or strict parents. The report's summary of it is accurate.

## 3. The mechanical ledger does not close F3

[m1-extract-f3.md](m1-extract-f3.md) has 19 eligible rows (`F3-O1` to `F3-E7`), none with a `g`
ID. Its own text says "No row is a proof of F3" and drops the decisive row D13 (decide `m(x) > d`)
as open, plus D14 (r38/O1) and D15 (r37). The report's section 2 characterisation is exact.

## 4. Dependency leaves: statuses are as quoted

- `b4-f-foundations-rational-cp-and-pericentre.md`: `Status: reduced`, `strict_closed` is false,
  and the three open cores are exactly a non-trivial rational tie (r37), a rational non-homothetic
  CP start (r38/O1), and U2′ off the collinear slice. The report's section 4 quotation is exact.
- `b4-f-foundations-euler-cc-and-homothetic-clearance.md`: `strict_closed = false`, no `sorry`; the
  homothetic base case is checked arithmetic but the ansatz is a read join.
- `b4-f-foundations-limit-binary-and-asymptotics.md`: `strict_closed = false`.
- The other named F3-side leaves have zero registry rows, as claimed.

## 5. Whole-statement coverage

The exact child, from `LEAF_B.md` and the canonical synthesis, is: on rational `E = 0` starts the
parent has not resolved as a hit or a positive-speed escape, decide clearance. The report's split
C1 (collision is a hit), C2 (classification join), C3 (attainment), C4 (verdict on the attained
minimum), C5 (per-start decision) does cover the literal **not-ESC** class:

- collision → HIT(d), C1;
- no collision and not ESC → CP by F-b, C2; attainment by C3; verdict `CLEAR(d) iff m(x) > d` by
  C4; the remaining decision is C5.

Each piece C1, C4 is checked in program terms (the three cited order theorems exist in
`b6-focus-f-f3.chem.py` and the b4 program). C2's hypothesis match and C3's real analysis are read
joins, named J1–J5. So the report is honest that the surrounding lemmas are not strict.

**Coverage caveat (recorded, does not change the verdict).** Under the procedural reading the
child's domain is "starts not yet *resolved*", which includes starts that are in fact ESC but whose
escape the finite search has not certified. C1–C5 do not cover those: their clearance depends on
the escape-branch spin floor `c_inf`, which the report correctly says is open and "belongs to
F2/P3, not to the literal not-ESC F3 class." The canonical synthesis makes the same scoping. So the
report does not hide this case, but it means C5 alone ("decide `m(x) > d` on the CP branch") is not
by itself the whole procedural child: an open external obligation (the escape-branch `c_inf`) also
sits under the child's domain. That is one more reason `strict_closed = false`, and the report
lists it as a blocker. No error, only a scope statement a reader should not miss.

## 6. No strict micro-leaf composes

With zero F3 rows in the registry, there is nothing to import for C1–C5. The canonical consumer
`b6-focus-f-f3.chem.py` already calls `fact_what_is_left` for C2 and checks C1/C4; its single
`sorry` is C5. Re-importing the same theorems would reproduce that sorry, not remove it. C3 is
hand real analysis that cannot be cited with `using`. A consumer would therefore either carry the
same open `sorry` or hide it. The report's refusal to write one is correct and matches the project
rule against fake consumers.

## 7. Classification is `math-open`, confirmed

The report separates two kinds of gap:

- language gaps: real analysis for C3 (continuity on a half-line, limit at infinity,
  compactness/EVT, infimum) and model-to-code semantics for C2;
- open mathematics: CLEAR_CERT (no known finite exact whole-future certificate for `m(x) > d` at a
  non-homothetic rational CP start) and TIE (`m(x) = d`, open as r37), on top of r38/O1.

The binding blockers are the open mathematics. A stronger prover would make C3 and C2 strict but
would still not decide `m(x) > d`. The exact tie witness in the report checks out: masses `2,1,2`
at `-3,0,3`, velocities `-1,0,1` give `U = 2/3+2/3+2/3 = 2`, `T = (2+0+2)/2 = 2`, so `E = 0`; the
first pair gap is `3` and grows, so `m = 3 = d` is attained by exact rational data. `math-open` is
the correct label, not `missing-chemlean-feature`.

Minor wording: section 4 states "there is no finite exact whole-future certificate" where "no
*known*" is meant; sections 6 and 11 say "No method is known". This is an overstatement of an
absence, not a wrong claim, and it does not affect the verdict. Worth tightening in a later pass.

## 8. What the report gets right that a rushed assembly would not

- It keeps the procedural reading and does not take the vacuous literal reading.
- It does not weaken the child or widen `d`.
- It marks every join by reading (J1–J5) and names which sources were only quoted.
- It records the escape-branch value as open and out of the literal class, rather than folding it
  into F3.
- It refuses to write a consumer that would hide the one open `sorry`.

## 9. Final verdict

- **`strict_closed = false`.** C5 is open; C3 is hand analysis; C2 (and C1's collision half) are
  read joins; the escape-branch `c_inf` is open and external. Every one of these independently
  blocks strict closure, and the decisive C5 has no proof.
- **Classification `math-open`.** Confirmed. The binding obstruction is new mathematics (CLEAR_CERT
  and TIE, reducing to r38/O1 and r37), not a missing proof-language feature.
- **`used_micro_leaves = []`.** Confirmed; the registry has no F3 rows and no strict result reaches
  the child.
- **No consumer program.** Correct: it would reproduce `the_per_start_clearance_decision`.
