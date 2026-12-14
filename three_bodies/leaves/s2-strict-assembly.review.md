# Review of `s2-strict-assembly.md`

Reviewer: independent adversarial pass. Date: 2026-12-14. Branch `h-polar-leaves`.
Reviewed file: `three_bodies/leaves/s2-strict-assembly.md`.

**Verdict: `strict_closed = false`, classification `math-open` confirmed.**

The assembly report is correct in its bottom line. S2 cannot be assembled from strict
leaves. It is a structural node whose 11 canonical children are all non-strict, two of
them carry statements that are false or refuted as written, and the tail children rest on
open mathematics (spin floor, KAM, `Q_II`, pair identity). No consumer program can bridge
this without inventing premises. The classification is `math-open`, not
`missing-chemlean-feature`: the library gaps are real but are a co-blocker only, because
even with every missing feature the open mathematics would remain.

## What I checked, and what I found

### 1. The child source is quoted correctly

`LEAF_B.md` (S2 row) reads: "An admitted inward crossing, or the initial compact state |
Keep all gaps >= d until the next launch, including an infinite compact tail if there is
none. Return a valid certificate for the next launch. A transfer must use the new Jacobi
variables." The report's split into S2(a) finite segment, S2(b) infinite compact tail,
transfer with new Jacobi variables, and HIT/EXT covers the row without dropping a clause.
Checked against the live `LEAF_B.md` S2 row.

### 2. All 11 canonical children are non-strict (re-verified)

`m1-micro-inventory.md` section "S2 (11 non-strict children)" lists exactly the 11 children
the report names, each marked non-strict. Fresh `uv run chemlean --sorries` in this
worktree reproduced the report's table:

- `s2-jacobi-change-map`: ok, 11 theorems, 0 sorry (6 resting on assumptions).
- `s2-hysteresis-dwell-time`: ok, 3 theorems, 0 sorry (1 on assumptions).
- `s2-transversal-exit-section`: no program (file absent).
- `s2-validated-segment-floor`: 10 theorems, 3 sorry.
- `s2-exit-margin-lipschitz`: 9 theorems, 1 sorry.
- `s2-compact-spin-bootstrap`: 13 theorems, 3 sorry.
- `s2-switch-gate-all-levels`: 8 theorems, 1 sorry.
- `s2-switch-certificate-carry`: 6 theorems, 2 sorry.
- `s2-compact-tail-omega-limit`: 8 theorems, 3 sorry.
- `s2-tail-sufficient-invariant`: 10 theorems, 7 sorry.
- `b4-s2-tail-b4-analytic-total-s2-and-parent-assembly`: reduced; 10 named sorry.

Two children with no program or with `sorry`-free programs are still non-strict by join:
`--sorries` reports "resting on assumptions" for `s2-jacobi-change-map` (6) and
`s2-hysteresis-dwell-time` (1), and the report correctly refuses to call a no-`sorry`
program strict when its whole statement is closed by reading. This matches the strict rule
in `CONTINUE.md`/the assembly rules (a read join means non-strict).

### 3. Two children are false/ill-posed as written (verified)

- `s2-transversal-exit-section.md` states in its own header: "Status: gap (adversarial
  check). Claim A and Part B are wrong as written for a jump of R at a label switch ..."
  and gives the counterexample (`R` jumps by `lambda`; the original proof only excluded the
  two end values). So the report's "false as written" is right, not an overstatement.
- `s2-compact-tail-omega-limit.md`: "part (b) refuted as written and corrected", with both
  implications refuted in the file. Report right.
- `s2-tail-sufficient-invariant.md`: "the statement as asked is ill-posed." Report right.

### 4. The 43 strict micro-rows do not compose (verified)

Registry: 43 rows name S2 via `parent S2` (42 literal) plus the shared row `g1976`
(`s2-exit-margin-lipschitz`, shared with B and M0). Per-consumer: 17
`s2-switch-certificate-carry`, 15 `s2-compact-tail-omega-limit`, 10
`s2-transversal-exit-section`, 1 shared `s2-exit-margin-lipschitz`. This matches the
report's table. Seven children have no S2 micro-row, also matching the report.

The "strict" label is about one scalar implication, not closure. `m2-g0030.md` proves
`e - S > 0` from `S <= e - einf; einf > 0`, and says in terms: "This leaf proves only the
row the task fixes ... It does not claim the rest of the ledger or any strict closure," and
names D-SUM, D-MULT, D-N93 as dropped external analysis/source. `m2-g0397.md` says its
claim is "exact rational algebra". These strided scalar rows cannot assemble to an orbit,
gap, flow or certificate statement, so `used_micro_leaves = []` is the honest answer.

Reuse cannot rescue this. I checked the chemlean source: `show(claim, using=...)`,
`repeated`, `joined` take earlier claims from the same program; there is no cross-program
theorem import. So consuming a micro-row in a new S2 consumer would be restatement, not
theorem reuse. The report's "J-reuse" point stands.

### 5. Structural node, no consumer program is correct

S2 has no leaf of its own; it is the structural parent over the 11 children
(`M2-PARENT-INVENTORY.md` "What blocks S2 (11 non-strict children)"). The only descendant
assembly, `b4-s2-tail-b4-...`, is reduced and discharges no external premise. I confirmed
its program has 10 named `sorry` (`a1_radical_...`, `F2_and_a7_...`, `f3_clearance_...`,
`B3_theorem_F_...`, `NB(d,S1)`, `ID`, `is_kind_O_...`, `C3_star`, `P_rational_kind_O_...`).
Writing `s2-strict-assembly.chem.py` would require inventing a direct theorem for a
structural node or importing open premises as assumptions; not writing it is the correct
call under the strict rule.

### 6. Classification: math-open is right, not missing-chemlean-feature

The report lists chemlean gaps (`program-formula`, `taylor-mvt`, `ode-flow`, `series`,
`events-happen`, `vectors`, `integrals-ext`, ...) from `CHEMLEAN-GAP-MAP.md`, but correctly
subordinates them. The decisive blockers are open mathematics that no feature supplies:
the spin floor `NB(d,S1)` / `inf I > 0` (H_I), `Q_II`, the pivot P, `C3*`, the pair identity
`ID`, rational points on KAM tori, a posteriori KAM in 3 DOF, and Herman's
invariant-hypersurface question. `s2-compact-tail-omega-limit` and
`s2-tail-sufficient-invariant` name these as open `sorry`s in the fresh run. Features alone
would not close S2, so `math-open` is the correct label.

### 7. Repo checks

- `uv run chemlean --sorries three_bodies/general_theorem.chem.py`: not finished, 10
  theorems, 1 on `sorry` — only `what_is_left_is_open` at line 328. Matches the report.
- `uv run ruff check three_bodies/leaves/s2-jacobi-change-map.chem.py`: SIM300 at
  line 98 (Yoda condition `0 < b`). The file is unmodified (`git status` shows only the
  new `s2-strict-assembly.md` untracked), so the Ruff failure is pre-existing and not
  introduced by this report. No new `.chem.py`, so no new format target.
- No commits, no edited proofs, no chemlean change, no K7 integral+wave rules.

## Findings (none change the verdict)

1. **Total-assembly `sorry` undercount.** The report table says "3+ `sorry` in the reduced
   implication" and lists four names; the program actually has 10 `sorry` calls (the
   `grep -c sorry` count and `--sorries` "resting 10 on sorry" agree). The verdict is
   unaffected (still reduced/open), but the count is inaccurate and should read 10 named
   `sorry`, alongside the full list.
2. **"43" includes a shared row.** 42 registry rows literally say `parent S2`; the 43rd is
   `g1976`, which names `s2-exit-margin-lipschitz` without the phrase `parent S2`. The
   report already flags it as shared with B and M0, so the number is defensible; a reader
   counting literal `parent S2` rows will see 42.
3. **`strict_closed = false` in `m2-g0030.md`** refers to the parent ledger status, not this
   one-step leaf (the leaf does prove its scalar row). The report does not misread this.

## Joins no program checks

As the report says, this is a classification, not a proof, so there is no join program to
run. The joins that must not be confused with composition are `J-structure` (the S2-level
routing is a tautology on sign pairs), `J-children` (every child is non-strict by join or
`sorry`), and `J-reuse` (no cross-program import). All three are correctly identified.

**Bottom line.** Confirmed: `strict_closed = false`, `classification = math-open`,
`used_micro_leaves = []`. The report should fix the total-assembly `sorry` count (10, not
3+/4), but the conclusion stands.
