# Review of t2-strict-assembly: child T2 of parent T

Independent, adversarial review of the assembly report
[t2-strict-assembly.md](t2-strict-assembly.md) for child **T2** ("Finite enumeration and
validation") of parent **T** ("Combine sound certificates with a proof of termination"). The
report, the parent leaf [b4-t-termination-finite-validation-dovetail.md](b4-t-termination-finite-validation-dovetail.md)
and its program, the ledger [m1-extract-t2.md](m1-extract-t2.md), [LEAF_B.md](../../LEAF_B.md),
[M2-STRICT-REGISTRY.md](M2-STRICT-REGISTRY.md), every claimed dependency, and the seven
micro-leaf `.md`/`.chem.py` files were read. No proof, program, ledger or report was edited.

## Verdict

**`strict_closed = false`. Classification `math-open` confirmed.** The report is sound, its
case inventory is complete, and its refusal to write a consumer is correct. The seven strict
micro-leaves cover 7 of T2's 14 eligible ledger rows and none of the child's open content
(Theorem V `Va`/`Vb`/`Vc = H_S`, the general dovetail, the modulus, the general sequence
partition, the concrete encodings). There are a `sorry`, read joins, an open reduction and
source/model assumptions on the path to the child's statement, so no strict composition exists.
A handful of non-blocking wording points are recorded below; none changes the verdict.

## The exact child statement

[LEAF_B.md](../../LEAF_B.md) line 125 states T2 as: "Finite certificates for the positive
answers of each branch. Dovetail all searches by code length and running time. Check each
returned witness in finitely many operations. No branch waits for a failed search to terminate."
[m1-extract-t2.md](m1-extract-t2.md) §"Scope and sources" and §"T2's exact remaining claim"
split this into Theorem V (`Va` totality, `Vb` explicit operation bound, `Vc` soundness =
`H_S`), Theorem D (semidecision at the cost index `c(x)`), Proposition P1 (`H_X`, the `B/P/O`
partition), and uniqueness under `H_S`. The report adopts exactly that decomposition.

Checked for whole-statement coverage. The report's four parts do cover every clause of the
LEAF_B text: "finite certificates" = `Va`/`Vb`; "each branch" = the formats `F_B, F_P, F_O`;
"by code length and running time" = the stage-`s` scan `j <= min(n,s)`, `|w| <= s`, run `s`
steps; "check each returned witness in finitely many operations" = `Va`/`Vc`; "no branch waits
for a failed search" = the non-blocking rows `T2-M07`/`T2-M08` and the looping-verifier
argument in Theorem D. No clause of T2 is dropped or moved to another child. The one piece the
report keeps on the T3 side (coverage, `T2-D08`) is correctly not part of T2's own conclusion,
as b4-t §9 states.

## The seven strict micro-leaves

Exactly seven rows of the frozen registry name T2 as consumer (a full grep of the registry
confirms `g0005, g0258, g1067, g1975, g2243, m2-g2660, g3320`; the neighbouring `g1974` names
parent `T`, not T2). Each leaf and program was read and run.

| micro-leaf | ledger row | statement | independent verdict |
|---|---|---|---|
| [g3320](m2-g3320.md) | T2-M02 | stage `s` does at most `K s min(n,s) |W_s|` steps and ends | sound; `strict_closed = true` |
| [g1067](m2-g1067.md) | T2-M04 | `D` returns at stage exactly `c`, returned pair attains `c` | **contested**: original review says gap/`false`, recheck supersedes to `true` |
| [g2660](m2-g2660.md) | T2-M07 | `D` returns `(2,2,"")` at stage 2; empty-`V_1` branch does not delay | sound; `true` |
| [g0258](m2-g0258.md) | T2-M08 | `c = 3`; `D` returns `(3,2,"")` | sound; `true` |
| [g2243](m2-g2243.md) | T2-M10 | `N(s) <= N(s+1)`; `sum_{s<=c} N(s) <= c N(c)` | sound; `true` |
| [g0005](m2-g0005.md) | T2-M12 | exactly one of `B,P,O` for each of the ten feasible pairs | sound; `true` |
| [g1975](m2-g1975.md) | T2-M14 | no single kind sound for both; `H_S` fails; at most one of `B,P` is `k(x)` | sound; `true` |

Adversarial checks on the leaves and the accounting:

- **Completeness of the 14-row split.** The seven strict rows are `M02, M04, M07, M08, M10,
  M12, M14`; the report correctly names the other seven (`M01, M03, M05, M06, M09, M11, M13`)
  as eligible rows with no strict micro-leaf. 7 + 7 = 14, exactly `m1-extract-t2.md`'s rows;
  no row is double-counted or skipped. `M10` correctly rests on `M11`'s monotonicity as a
  stated hypothesis, and `M11` is correctly listed as open, so the dependency is not smuggled.
- **No smuggled conclusion.** `g1975`/`M14` take `H_S(x)` as an exact antecedent and conclude
  only that it fails for two different-kind acceptances; they never conclude `H_S`. `g0005`/`M12`
  is the four-level order model, not a claim that any orbit realizes a pair. `g1067`/`M04` takes
  `c = min ...` as given. None of the seven quantifies over the concrete formats.
- **No `sorry`, no float, no cited source** in any of the seven (`--sorries` lists nothing on
  all seven; the programs are exact finite/order algebra). This matches the report.
- **The g1067 strictness is genuinely contested, and the report leans on the recheck.**
  [m2-g1067.review.md](m2-g1067.review.md) says "Verdict: gap ... `strict_closed = false`"
  because "existence and attainment of the minimum for an arbitrary finite nonempty `A`" was a
  hand join. [m2-g1067.recheck.md](m2-g1067.recheck.md) supersedes it: the repaired file (~7
  theorems) drops that join by reading `c = min ...` as already the attained least value. The
  frozen registry records the recheck as the latest `strict_closed = true` verdict, and the
  assembly explicitly declares this reading (report line 153). The count of seven therefore
  holds only under that definitional reading. Under the original reading the count would be six
  (g1067 non-strict). Either way `strict_closed = false`, so nothing in the verdict turns on it.

## Why the seven do not compose into T2

Verified independently. The conjunction of the seven is: a stage step bound, an exact stage
`c` on given finite tables, two concrete finite instances, scan-count monotonicity, the
four-level partition, and a two-kind soundness-contradiction truth table. This conjunction does
not entail "there exist total finite verifiers `V_F` for `F_B, F_P, F_O` with an explicit
operation bound and soundness, and a dovetail halting exactly at `c(x)`". The gap is exactly the
dropped content `D01`–`D14` of `m1-extract-t2.md`, which the report reproduces clause by clause:

- `D01` `Va` totality of each concrete `V_F`: needs a1 (hand proof, program `sorry` because
  chemlean has no field theory) and a2–a4 radical sign/zero towers, plus termination of the
  interval-refinement sign test. Source/join/A06.
- `D02` `Vb` explicit operation bound: the sign-test term needs a separation (Weil-height)
  lower bound; `m1-extract-t2.md` records no bit-size bound exists. Source/external analysis.
- `D03` `Vc = H_S`: the t1 obligation, resting on `L1`/`L2`/`L7`, `Q_P`, `Q_T`,
  `H_O`/`H_MOS`/`H_LAM`. This is the parent program's one remaining `sorry`.
- `D04`–`D06` general dovetail over all machines, fuel decidability, computable witness listing:
  read joins `J3`, `J1`, `J2`; only the `3x3` finite shape is checked.
- `D07` a uniform modulus `M(x) >= c(x)`: none proved for any format.
- `D08` coverage: T3, not T2 (correctly kept separate).
- `D09`–`D11` prose-kind identification, the general real-sequence partition, and the four
  concrete encodings D1–D4 with their soundness: read joins / sources / A06 / A15.
- `D12` numerical evidence (excluded), `D13` unconditional semidecision (combines D01–D03),
  `D14` wave-integral term formers (not imported).

A consumer importing the seven would have to pass those named open inputs as givens; the
author's refusal to write one is correct. In particular the child's headline, "check each
returned witness in finitely many operations", is `Va`/`Vc`, which the seven take as an
acceptance table and never prove.

## Classification check

`CHEMLEAN-GAP-MAP.md` line 148 tags T2 `PF SJ` and quotes the `H_S` requirement as T2's named
gap, but it does **not** list T2 among the children "still blocked by `math-open`/`other` even
if filled" (line 111 puts T2 under "+reading"). The report acknowledges this and argues the map
is a one-reader first pass; the map's own header says exactly that. I confirm `math-open` on the
scoping the project's ledger uses, for these reasons:

1. `m1-extract-t2.md` includes `Vc = H_S` in T2's exact remaining claim, and `H_S` is the
   parent program's sole `sorry`, the t1 obligation that `CHEMLEAN-GAP-MAP.md` line 147 tags
   `MO` at T1. Filling chemlean features does not discharge it.
2. `Vb`'s explicit bound needs a finite nonzero-value separation bound that the ledger records
   as absent ("no bit-size bound exists"), and `D07`'s modulus is proved for no format. These
   are unproved analytic/arithmetic statements, not missing syntax.
3. `D11`'s concrete-encoding soundness and `D03`'s analytic substrate are quoted, not read.

So the residue is not a missing feature alone; it is open/unproved mathematics plus unread
sources. `math-open` is the right label, `strict_closed = false`. If T2 were narrowly scoped to
exclude T1's `H_S`, the residue would still contain `Vb`'s separation bound and the modulus, so
the label would not change. This agrees with the sibling reports [t1](t1-strict-assembly.md),
[t3](t3-strict-assembly.md) and [t3-review](t3-strict-assembly.review.md).

## Fresh checks (this review)

Run from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

- `uv run chemlean` on the seven leaves: all exit 0 — g0005 `ok (13 theorems; resting 11 on
  assumptions)`, g0258 `ok (10 theorems)`, g1067 `ok (7 theorems; resting 5 on assumptions)`,
  g1975 `ok (3 assertions, 6 theorems; resting 3 on assumptions)`, g2243 `ok (2 theorems;
  resting 2 on assumptions)`, g2660 `ok (13 theorems)`, g3320 `ok (1 theorems; resting 1 on
  assumptions)`. These match the report's `13 / 10 / 7 / 3+6 / 2 / 13 / 1` line for line.
- `uv run chemlean --sorries` on all seven: exit 0, no `sorry` listed. Matches.
- `uv run chemlean three_bodies/leaves/b4-t-termination-finite-validation-dovetail.chem.py`:
  exit 0, `not finished (12 theorems; resting 1 on sorry)` after `dovetail checked on 9 keys,
  4**9 acceptance tables; the three kinds partition 10 size pairs`. Matches.
- `uv run chemlean --sorries` on the parent: lists exactly one gap at
  `b4-t-termination-finite-validation-dovetail.chem.py:244`, theorem
  `soundness_of_a_verifier_is_the_t1_obligation` (`H_S`). Matches the report.
- `uv run ruff check` on the seven leaves plus the parent: `All checks passed!`.
- `uv run ruff format --check` on the same eight files: `8 files already formatted`.
- No assembly program exists (`t2-strict-assembly.chem.py` is absent, only the `.md`). That is
  correct given no consumer is written; there is no assembly program to check.
- `general_theorem.chem.py --sorries` was not rerun by the author because no program or import
  changed; I agree that is sufficient, since the report adds only a markdown file.

## Non-blocking observations

1. **Stale self-status lines vs. the consumed verdict.** [m2-g0005.md](m2-g0005.md) line 8 still
   says "candidate proof (not a strict closure)" and [m2-g1067.md](m2-g1067.md) line 9 says
   "candidate evidence; strict closure is not self-declared". The assembly's "all seven are
   `strict_closed=true`" correctly relies on the frozen registry and the independent reviews,
   not on these stale status lines, but a reader should not take the leaves to have
   self-declared closure.
2. **g1975 mislabels its parent.** [m2-g1975.md](m2-g1975.md) line 5 says "consumer `T2-M14`
   under child `T2` of parent `D`" and line 113 says "does not close the parent `T2`". The
   registry and the assembly treat it as T2 under T; the content is a parent-independent truth
   table and matches row T2-M14 exactly, so this is a wording blemish, not a scope mismatch.
3. **The gap map does not tag T2 `MO`.** Recorded above; the report's `math-open` rests on the
   ledger scoping (H_S in T2) and on `Vb`/`D07`, which the first-pass map files under
   source/reading. The disagreement is visible and reasoned, not hidden.
4. **Blocked-summary omission.** The author-result `blockers` array omits `D08` (coverage/T3),
   `D12` (numerical) and `D14` (wave-integral), all of which the report's own clause list
   contains. This is a summarization difference only; the report is complete.

None of these is a gap, a missing case, an unjustified hypothesis or a composed-but-unproved
dependency in the assembly's reasoning.

## Scope

This certifies the assembly report only. It closes neither T2 nor T, and no `sorry` of the tree
is discharged. T2 remains open: 7 of its 14 eligible ledger rows are strict micro-leaves (and
`g1067` only under the recheck's definitional reading of `min`); Theorem V (`Va`, `Vb`,
`Vc = H_S`), the general dovetail and its fuel/listing joins, the modulus, the general
real-sequence partition, and the concrete format encodings are open, unread, or outside current
chemlean.
