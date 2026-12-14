# Independent review: h5-two-sided-zero-threshold-decay strict assembly

Review of [h5-two-sided-zero-threshold-decay-strict-assembly.md](h5-two-sided-zero-threshold-decay-strict-assembly.md)
for parent **H5**, child `h5-two-sided-zero-threshold-decay`, in `worktrees/h-polar-leaves`.
Read fresh: the child [h5-two-sided-zero-threshold-decay.md](h5-two-sided-zero-threshold-decay.md) and
[h5-two-sided-zero-threshold-decay.chem.py](h5-two-sided-zero-threshold-decay.chem.py), the assembly
report, [m1-extract-h5-two-sided-zero-threshold-decay.md](m1-extract-h5-two-sided-zero-threshold-decay.md),
[m1-extract-h5.md](m1-extract-h5.md) rows H5-27 to H5-41 and drops H5-D18 to H5-D20,
[M2-STRICT-REGISTRY.md](M2-STRICT-REGISTRY.md), [CHEMLEAN-GAP-MAP.md](CHEMLEAN-GAP-MAP.md), the four cited
micro-leaves (`m2-g1947.md`, `m2-g1826.md`, `m2-g1452.recheck.md`, `m2-g1453.recheck.md`), and the
chemlean language specs at `/home/ubuntu/work/chemlean/docs/specs/` (`language.md`, `every-case.md`,
`each-n.md`). No proof, statement, report or chemlean file was edited. Only this review file was written.

**Later coordinator note:** this review predates `h5-extended-cylinder-lipschitz`. Its J3
possibly-ill-posed and smoothing-gap warnings are historical, not current blockers. J3 is now
independently reviewed by hand under explicit (D1)/(G1) antecedents, which remain unshown inputs
of the
whole child. The whole-child `strict_closed=false` verdict and feature classification are unchanged.

**Later coordinator note:** this review predates `h5-extended-cylinder-lipschitz`. Its J3 warnings
are historical, not current blockers. The whole-child verdict remains false: J3's (D1)/(G1)
antecedents, J1/J2, and the chemlean features remain unclosed.

## Verdict

- **strict_closed = false.** The child has no strict assembly and cannot have one now. The displayed
  Parts A, B and C cannot all be stated in chemlean, and every strict leaf that touches the matching
  rows is either a weaker lower bound or a gap verdict.
- **Classification confirmed: `missing-chemlean-feature`.** The primary blocker is the claim language,
  reproduced fresh below. The child also rests on read-only joins (a source-join), and one join (J3) is
  flagged by the child itself as possibly ill-posed; those are recorded, but they do not displace the
  language classification because the language gap blocks the whole statement before any join matters.
  The repository's own gap map tags this child `EL SJ`, not `MO`, consistent with this verdict.

The assembly report is accurate in substance and honest about its residuals. It does not claim a
closure it does not have. The findings below are minor wording imprecisions, not defects in the verdict.

## Fresh checks run

All chemlean calls with a 180 s timeout from the worktree, using the editable chemlean checkout.

| command | result |
|---|---|
| `uv run chemlean three_bodies/leaves/h5-two-sided-zero-threshold-decay.chem.py` | `ok (6 theorems; resting 6 on assumptions)`, exit 0 |
| `uv run chemlean --sorries three_bodies/leaves/h5-two-sided-zero-threshold-decay.chem.py` | `ok (6 theorems; resting 6 on assumptions)`, nothing listed, exit 0 |
| `probe_power.chem.py`: `(1 + a) ** (-e) >= 0`, symbolic `e` | `error: the power of an unknown has to be a whole number`, exit 1 |
| `probe_exp.chem.py`: `(1 + a) ** (-e) <= exp(-kappa * e)` | `error: the power of an unknown has to be a whole number`, exit 1 |
| `probe_exp2.chem.py`: `exp(-kappa * e) <= 1` | `error: cannot take exp of - e kappa: it is not an exact number or quantity`, exit 1 |
| `probe_min.chem.py`: `min(j, n - j) >= 0` | `ok (1 theorems; resting 1 on assumptions)`, exit 0 |
| `uv run ruff check three_bodies/leaves/h5-two-sided-zero-threshold-decay.chem.py` | 5 pre-existing errors (1 `E501`, 4 `SIM300`), exit 1 |
| `uv run ruff format --check` on the same file | `1 file already formatted`, exit 0 |

Probes were written under `/tmp/h5review-probe/`, outside the repo. There is no assembly `.chem.py`
(`assembly_file` is empty), so the Ruff/format requirement applies to nothing new; I ran it on the
unchanged child program only as a courtesy. The 5 Ruff findings are pre-existing (the file is not
modified in this worktree) and do not bear on the assembly; the report's statement that no new program
needed checking is correct. The report's own repo-wide Ruff counts were not re-derived and are not
load-bearing.

## What the report gets right

1. **The three language gaps are real, and fresh probes reproduce all three.**
   - Symbolic exponent: `Unknown.__pow__` refuses `(1+a)**(-e)`. This blocks Part A's
     `C(1+a)^(-min(j,n-j))`, the `c^(-(n-j))` and `c0(1+a)^(-(n-i))` rows, and the `q` exponent in Part C.
   - `exp`/`log` of an unknown: the spec `every-case.md` says plainly "`exp` and `log` of an unknown are
     not in the language", and the probe hits it. This blocks J4 and the exponential envelope.
   - No pointwise universal-over-index conclusion. `repeats` carries one running invariant;
     `for_each_n` requires a claim "about no number that changes with n" and a count that passes every
     number, so it cannot state "for every `j` in `0..n`, `M_j <= C(1+a)^(-min(j,n-j))`". The report's
     feature 3 is sound, and the `H5-D20` cross-reference exists in `m1-extract-h5.md` (line 147:
     "hand induction over sets and types; ... only the scalar `repeats` chain H5-31 is kept").
2. **No strict micro-leaf composes to the whole statement.**
   - `g1947` (registry, strict) concludes `M_n >= c^(n-j) M_j` from a finite nonnegative list — a
     **lower** bound on the end from the start, encoded as a running product. It is the H5-31 / TZD-04
     arithmetic but does not state the child's **upper envelope** with `min(j,n-j)`, and its conclusion
     is not the displayed power. The report's description is accurate.
   - `g1826` (registry, strict) gives only `min(j,n-j) >= L` from two lower bounds — the index
     comparison, nothing more.
   - `g1725` serves the hyperbolic sibling (H5-27), not Parts A to C.
   - `g1452` (H5-32) and `g1453` (H5-33) are **gap** verdicts, `strict_closed = false`, and are
     **absent** from the frozen registry (verified: zero hits for either in `M2-STRICT-REGISTRY.md`).
     Their rechecks reproduce the same symbolic-exponent refusal. The registry contains no leaf for this
     child by name (zero hits for `h5-two-sided-zero-threshold-decay`).
3. **The six companion theorems are one-step facts and the two `repeats` inductions, not the displayed
   claims.** Fresh run confirms 6 theorems, 6 resting on assumptions, `--sorries` clean. None of their
   names appears in the strict registry. The report's Part A / B / C table correctly lists what each
   clause would need.
4. **The whole-statement coverage table is honest.** Part A's instability/ stability staleness step and
   chain, Part B's two halves and constants, and Part C's recurrence are each mapped to extraction rows
   and either a needed feature or a named dropped join. Nothing is omitted or silently strengthened.
5. **The non-chemlean blockers are all named.** J1, J2, J3, J4 (textbook plus feature), J5, J6, orbit
   existence (D06), and the asymptotic `O(p^(M+4))` reading (D07/D12) are all recorded. The exact
   `4(c/kappa1)p^4 C` is kept at TZD-28, and the report says it is not an asymptotic certificate.

I also independently read the child's mathematics for a false step that would force `math-open` rather
than a language gap: Part A's case split (including empty induction ranges at `j=n` and `j=0`), Part B's
odd/even `min(j,n-j) >= n-1-j` step and the `Z_j <= Z_n` endpoint, and the constants
`2c p^4 <= kappa1`, `a <= 1 => 4c p^4 <= 3kappa1 - kappa1 a` all hold. The child's statements are true as
mathematics; the gaps are expressibility and read-only joins, not falsehood.

## Findings (minor; none changes the verdict)

1. **J3 residual is a real caveat and the report handles it, but the classification deserves the
   qualifier.** The child's section 5 item 2 says the Lipschitz join "may be ill-posed" if the
   comparison coordinates are the whole cylinder (Lipschitz constant at least `1+a`, violating
   `bL < a`), and the lemma holds "for whichever coordinates give `bL < a`". The assembly records this
   in the J3 bullet. If the coordinate reading cannot be repaired, Part B is math-open for that reason
   too. It does not change the classification here: Parts A and B cannot even be **stated** without the
   missing features, so `missing-chemlean-feature` is the correct coarse label, matching the gap map's
   `EL SJ`. Recommend keeping the sentence "If the coordinate reading cannot be repaired by reading,
   this clause becomes math-open" visible whenever this child is promoted; it is the one clause that
   could later move the label.
2. **"read-only source joins J1 to J5" is imprecise.** J1, J2, J3 are source joins; J4 is a textbook
   inequality that is also a missing feature; J5 is hand index bookkeeping, not a source. The report's
   later "Non-chemlean blockers" list gets each right, so this is only the summary line at the top.
3. **The probe error quote is slightly off.** The report quotes `cannot take exp of - kappa e`; the
   actual fresh message is `cannot take exp of - e kappa` (factor order). The substance is identical.
4. **"the exact envelope rows" overstates g1452/g1453.** H5-32 is the division/chain step
   `Mj <= Mn c^(-(n-j)) <= r0 c^(-(n-j))`, and H5-33 is the `min`/`max` case split. They are envelope
   conversion rows, not the full `M_j <= C(1+a)^(-min(j,n-j))`. The report elsewhere is precise about
   this; only the one sentence is loose.
5. **No audit of endpoint cases is shown in the report.** The child's Part A proof silently treats the
   empty induction ranges at `j=n` (unstable) and `j=0` (stable) as trivial; that is standard and
   correct, and the report's non-strict conclusion does not depend on it, but a reader of the assembly
   table could wrongly infer that every case is machine-covered. It is not.

## Residuals that keep strict_closed false

- Missing chemlean features: symbolic exponent with order/monotonicity, `exp`/`log` of an unknown, and a
  pointwise finite-family conclusion over an index with `min` selection. All three reproduced fresh.
- Read-only joins: J1 (note 184 s.5 rows), J2 (base-vs-graph `bD|w_j|`), J3 (Lipschitz in unspecified
  coordinates, possibly ill-posed), J4 (§3 cross-check), J5 (odd-length index bookkeeping), J6 (glue of
  the `repeats` inductions), plus orbit existence (D06) and the asymptotic reading (D07/D12).
- Insufficient strict leaves: `g1947` is a lower-bound chain; `g1826` is a `min` comparison;
  `g1452`/`g1453` are gap verdicts and not in the registry.

No `sorry`, no open reduction, and no float are used in the child program; the failure to compose is
the language plus the named joins, exactly as the assembly says.

## Verdict line

- Parent: **H5**
- Child: `h5-two-sided-zero-threshold-decay`
- strict_closed: **false**
- Classification: **missing-chemlean-feature** (confirmed; source-join residuals recorded, J3 possibly
  math-open if its coordinates cannot be repaired)
- Assembly program: none written; nothing to run under Ruff/format
