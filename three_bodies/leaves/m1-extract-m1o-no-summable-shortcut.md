# m1-extract-m1o-no-summable-shortcut: mechanical micro-ledger for child `m1o-no-summable-shortcut` under parent `M1`

Date: 2026-12-14. Extract step of the mechanical micro-ledger round for child
`m1o-no-summable-shortcut` of parent `M1` in [`LEAF_B.md`](../LEAF_B.md). Read-only: this file is
new, no existing leaf, program or ledger is edited, and no proof program is written. It extracts
only elementary obligations that current chemlean could check as exact algebra, order,
substitution or quotient/remainder steps. Nothing here closes `m1o-no-summable-shortcut`, `M1`,
`M`, `B`, `H` or `D`, and no row is a self-declared strict closure.

## The exact remaining claim of the child

[`m1o-no-summable-shortcut.md`](m1o-no-summable-shortcut.md) is node `M1`'s impossibility leaf.
The claim it carries (sections 1 to 4, read):

> Fix `0 < c <= C`, `p >= 3`, and radii `R_n >= 1`. The class `A(R,c,p,C)` is every real sequence
> `(u_n)` with `u_{n+1} = u_n + d_n` and `c R_n^{-p} <= |d_n| <= C R_n^{-3}`, constants uniform in
> `n`. **Then:** (2) at `p = 3`, `c = C`, the member `d_n = -C/x_n` with `x_n = R_n^3 = n + n0` has
> `sum |d_n| = C sum 1/(n+n0) = infinity` and `u_n -> -infinity` for every `u_0`; (3) if
> `S = sum R_n^{-3}` is finite, every member with `u_0 > C S` has `u_n > 0` for all `n`, while if
> `S` is infinite, `d_n = -C R_n^{-3}` is a member with `u_n -> -infinity`; (4) a member with
> `|d_n| = C/n` and recursively alternating signs has `limsup u_n = +infinity` and
> `liminf u_n = -infinity`.

The consequence drawn for `M1` is meta: no argument using only (i) the absolute per-trip bound
`C R^{-3}`, (ii) the lower bound `c R^{-p}` and (iii) trip-uniform constants can preserve one
common margin across unboundedly many returns without a summable growth rate for the `R_n`.

The eligible rows below are the scalar core: class membership, the finite harmonic block bounds,
the telescoping margin, the triangle/order core of the dichotomy, the oscillation sign and growth
algebra, and the finite `n^{-2}` bound. Every cited, read, analytic, limit-taking, realisability
or numerical piece is named in DROPPED.

## Read basis

- [`m1o-no-summable-shortcut.md`](m1o-no-summable-shortcut.md): the child claim, sections 1 to 6,
  read in full.
- [`m1o-no-summable-shortcut.chem.py`](m1o-no-summable-shortcut.chem.py): the program, read in
  full. Its three named sorries are the universal dyadic bound, the oscillation and the
  realisability.
- [`m1-extract-m1.md`](m1-extract-m1.md): the directly linked parent extraction for `M1`. Its
  Group C rows `M1E-23` to `M1E-26` already consume the constant per-trip loss; the rows here do
  not duplicate them and supply only the child's own scalar core. Its entries `D-M1-13` and
  `D-M1-19` classify this child and the read joins.
- [`m1-extract-m.md`](m1-extract-m.md): the grandparent extraction, read only for its row `D-M-16`,
  which states where this child was already DROPPED and why.

No note or outside paper was read. Sources not read are marked in DROPPED; nothing here rests on
a paper.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or geometric hypotheses and whose single step is finite algebra, order, substitution, or
quotient/remainder. It must not need `A06` (FTC2 / integral term former), `A15` (symbolic
trigonometry), wave-integral composition, a cited mathematical source, an unproved read-only join,
external analysis or numerical evidence. A desired conclusion is never used as a hypothesis. No
conclusion is weakened and no bound is widened. Every row is one step; an induction (`repeats`)
or a finite case split counts as one step.

Conventions. `x_n = R_n^3`; the section 2 construction uses `x_n = n + n0`; the section 4
construction uses `x_n = n` (`n0 = 0`). `s_n = sum_{k=0}^{n-1} R_k^{-3}` is the partial sum.
`S` is an explicit finite scalar bounding every `s_n`; its existence from convergence is DROPPED.
`eps_j` is a sign in `{-1,+1}`. No float and no infinite sum appears in an eligible row.

## Eligible ledger

### Group Q: class `A` membership and the size bounds (section 1)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| MS-01 | `C > 0`, `c = C`, `p = 3`, `R > 0`, `x = R^3`, `abs(d) = C/x` | `c R^(-p) <= abs(d)` and `abs(d) <= C R^(-3)` | `R^(-3) = 1/R^3 = 1/x`; with `c = C`, `p = 3` both bounds equal `C/x = abs(d)` |
| MS-02 | `R >= 1`, `R > 0`, integer `p >= 3`, `c > 0` | `c R^(-p) <= c R^(-3)` | `R^p = R^3 * R^(p-3)` and `R^(p-3) >= 1` by induction on `p - 3`, so `1/R^p <= 1/R^3`; multiply by `c > 0` |
| MS-03 | `x >= 1`, `R > 0`, `R^3 = x` | `R >= 1` | if `0 < R < 1` then `R^3 < 1 <= x`, contradicting `R^3 = x` |

### Group H: finite harmonic block bounds and the telescoping margin (section 2)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| MS-04 | `N >= 1`, `C > 0` | `sum_{n=N+1}^{2N} C/n >= C/2` | `N` terms, each `n <= 2N` so `C/n >= C/(2N)`; sum `>= N * C/(2N) = C/2` |
| MS-05 | `N >= 1`, `n0 >= 1`, `C > 0` | `sum_{n=N+1}^{2N} C/(n+n0) >= C/(2(1+n0))` | `n >= 1` gives `n + n0 <= (1+n0) n`, so each term `>= C/((1+n0)n) >= C/((1+n0)2N)`; `N` terms |
| MS-06 | `s_{2^j} = sum_{n=1}^{2^j} C/n`, `C > 0`, integer `j >= 1` | `s_{2^j} >= j C/2` | split `2..2^j` into blocks `2^(i-1)+1 .. 2^i`, `i = 1..j`, each `>= C/2` by MS-04 with `N = 2^(i-1)`; add, with the positive `n = 1` term |
| MS-07 | `d_n = -C/(n+n0)`, `u_{n+1} = u_n + d_n` for all `n >= 0`, `u_0` real | for every `n >= 0`, `u_n = u_0 - C * sum_{k=0}^{n-1} 1/(k+n0)` | induction on `n`; the empty `n = 0` sum is `0` and each step adds `d_n` |
| MS-08 | `u = u_0 - C s`, `C > 0`, `s >= u_0/C` | `u <= 0` | `C s >= u_0`, so `u_0 - C s <= 0` |

### Group D: the dichotomy core (section 3)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| MS-09 | `R_k > 0`, `abs(d_k) <= C R_k^(-3)` for all `k >= 0`, `s_n = sum_{k=0}^{n-1} R_k^(-3)`, `u_n = u_0 + sum_{k=0}^{n-1} d_k`, `C > 0` | for every `n >= 0`, `abs(u_n - u_0) <= C s_n` | `abs(u_n - u_0) = abs(sum d_k) <= sum abs(d_k) <= C sum R_k^(-3) = C s_n`; induction |
| MS-10 | `abs(u_n - u_0) <= C s_n`, `s_n <= S`, `u_0 > C S`, `C >= 0` | `u_n > 0` | `u_n >= u_0 - abs(u_n - u_0) >= u_0 - C s_n >= u_0 - C S > 0` |
| MS-11 | `C > 0`, `c = C`, `p = 3`, `R_n > 0`, `d_n = -C R_n^(-3)` | `c R_n^(-p) <= abs(d_n)` and `abs(d_n) <= C R_n^(-3)` | `abs(d_n) = C R_n^(-3)`; with `c = C`, `p = 3` the lower bound equals it |

### Group O: the oscillating member's sign and growth algebra (section 4)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| MS-12 | `b >= 2 abs(x) + C`, `C > 0`, `x` real, `eps` in `{-1,+1}` | `eps (x + eps b) > 0` | if `eps = 1`: `x + b >= b - abs(x) >= abs(x) + C > 0`; if `eps = -1`: `-(x - b) = b - x >= b - abs(x) > 0` |
| MS-13 | `b >= 2 abs(x) + C`, `C > 0`, `x` real, `eps` in `{-1,+1}` | `abs(x + eps b) >= abs(x) + C` | `abs(x + eps b) >= abs(eps b) - abs(x) = b - abs(x) >= abs(x) + C` |
| MS-14 | `S_0 = 0`, `S_j = S_(j-1) + eps_j b_j`, `eps_j` in `{-1,+1}`, `b_j >= 2 abs(S_(j-1)) + C`, `C > 0` | for every `j >= 1`, `abs(S_j) >= j C` | `abs(S_j) >= abs(S_(j-1)) + C` by MS-13; induction on `j` from `abs(S_0) = 0` |
| MS-15 | `S_j = S_(j-1) + eps_j b_j`, `eps_j` in `{-1,+1}`, `b_j >= 2 abs(S_(j-1)) + C`, `C > 0` | `eps_j S_j > 0` and `abs(S_j) >= abs(S_(j-1)) + C` | MS-12 and MS-13 with `x = S_(j-1)`, `b = b_j`, `eps = eps_j` |

### Group E: the summable example's finite arithmetic (section 3)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| MS-16 | integer `N >= 1` | `sum_{n=1}^{N} 1/n^2 < 2` | for `n >= 2`, `1/n^2 <= 1/(n(n-1)) = 1/(n-1) - 1/n`; telescope to `1 - 1/N`; add the `n = 1` term `1`: total `2 - 1/N < 2` |
| MS-17 | `R > 0`, `R^3 = n^2`, `n >= 1` | `R^(-3) = 1/n^2` | `R^(-3) = 1/R^3 = 1/n^2` |
| MS-18 | `C > 0`, `u_0 = 2C`, `u_N = u_0 - C sum_{n=1}^{N} 1/n^2`, `N >= 1` | `u_N > 0` for every `N >= 1` | `sum < 2` by MS-16, so `C sum < 2C = u_0`; subtract |

## Coverage of every case of the child's claim

| Case of the child claim | Eligible rows | Status of the case |
|---|---|---|
| Class `A` at `p = 3`, `c = C`, and the `p >= 3` weakening; `R_n >= 1` | MS-01, MS-02, MS-03 | eligible; that `A` is the class notes 105 to 109 give is DROPPED (D-MS-01) |
| The divergent member's step is in `A` (`x_n = n + n0`) | MS-01, MS-03 | eligible conditional on the substitution `x_n = n + n0`; `R_n -> infinity` is DROPPED (D-MS-05) |
| `sum 1/(n+n0)` block bounds, `n0 = 0` and `n0 >= 1` | MS-04, MS-05, MS-06 | eligible as finite block and dyadic bounds; divergence itself is DROPPED (D-MS-02) |
| `u_n = u_0 - C * partial sum` and the crossing arithmetic | MS-07, MS-08 | eligible; the divergence that supplies a crossing index is DROPPED (D-MS-02, D-MS-05) |
| Dichotomy, finite `S`: `abs(u_n - u_0) <= C s_n` and `u_n > 0` | MS-09, MS-10 | eligible conditional on `S` bounding every `s_n`; deriving `S` from convergence is DROPPED (D-MS-03) |
| Dichotomy, infinite `S`: `d_n = -C R_n^(-3)` is in `A` | MS-11 | eligible membership; the divergent sum and `u_n -> -infinity` are DROPPED (D-MS-03, D-MS-05) |
| Oscillating member: block sign, magnitude growth, `abs(S_j) >= j C` | MS-12, MS-13, MS-14, MS-15 | eligible given the recursive block hypothesis `b_j >= 2 abs(S_(j-1)) + C`; existence of the `N_j` is DROPPED (D-MS-04) |
| Summable example `x_n = n^2`: `sum 1/n^2 < 2` and `u_0 = 2C` stays positive | MS-16, MS-17, MS-18 | eligible as finite arithmetic; the program's 3000-term run is DROPPED (D-MS-07) |
| The meta-corollary "no argument using only (i) to (iii) closes M1", and the carry to `M1` | none | DROPPED in full (D-MS-06) |
| Section 6: realisability by `T0`, and whether growth forces `sum R_n^(-3) = infinity` | none | DROPPED in full (D-MS-08, D-MS-11) |
| Note 108 section 5: `W(S)` infinite on unbounded returns | none | DROPPED (D-MS-09) |
| The program's finite checks and its `p = 3` tautology | none | DROPPED (D-MS-07) |

No case of the child's claim is omitted: each has an eligible mechanical part or a DROPPED entry,
and most have both.

## DROPPED (ineligible), with the exact reason

- **D-MS-01. The abstract class as the notes' class, and the margin `u_n` as an orbit quantity.**
  That `A(R,c,p,C)` is exactly what notes 105 to 109 give for `M1`, that `c R_n^(-p)` is note 109,
  and that `u_n` is defined from the orbit, are read joins. Ineligible: unproved read-only join and
  cited notes. They appear only as the explicit antecedents of MS-01, MS-02, MS-09, MS-11.
- **D-MS-02. Divergence of the harmonic series.** The step from the per-block bound (MS-04 to
  MS-06) to "the partial sums are unbounded" is the Archimedes/limit step; it is the program's
  named sorry `divergence_for_every_unbounded_growth_rate_of_the_partial_sums`. Ineligible:
  external analysis. No eligible row produces "diverges" or "unbounded".
- **D-MS-03. The finite tail `S = sum R_n^(-3)` and the divergent tail sum.** Reading a finite
  limit as a bound `s_n <= S` for all `n`, and reading an infinite series as summing to
  `-infinity`, are limit statements. Ineligible: external analysis. Only their scalar
  consequences MS-10 and MS-11 are eligible.
- **D-MS-04. Existence of the recursively chosen block ends `N_j`.** "Choose `N_j` so large that
  `b_j = C sum_{n=N_(j-1)+1}^{N_j} 1/n >= 2 abs(S_(j-1)) + C`" uses the divergence of the harmonic
  series (D-MS-02). Ineligible: external analysis. MS-12 to MS-15 take the inequality as an
  explicit antecedent.
- **D-MS-05. Every limit conclusion.** `R_n -> infinity`, `u_n -> -infinity`, "the margin crosses
  zero at a finite trip for every `u_0`", `limsup u_n = +infinity` and `liminf u_n = -infinity`.
  These need limits and subsequences. Ineligible: external analysis. The finite sign and magnitude
  algebra is MS-12 to MS-15; the finite crossing test is MS-08.
- **D-MS-06. The section 5 meta-corollary and the transfer to `M1`.** "No argument that uses only
  (i) to (iii) can prove a common margin unless it supplies a summable growth rate" is a statement
  about what arguments can do, not a scalar implication; the transfer needs the turn margin
  `u_n = I(t_n) - E` and the note-108 error bounds as facts. Ineligible: interpretive, and an
  unproved read-only join. The scalar content is the two dichotomy directions MS-09 to MS-11.
- **D-MS-07. Numerical and finite-run evidence.** The `N < 300` block checks, the crossings from
  `u_0 = 1, 2, 3`, the 3000-term `n^2` run, and the program's `p = 3` tautology. Numerical
  evidence only; it decides nothing. MS-16 to MS-18 replace the finite runs with symbolic finite
  arithmetic.
- **D-MS-08. Realisability of a divergent or oscillating member by `T0`.** The named sorry
  `a_real_orbit_realises_a_divergent_member` and the section 6 statement that no orbit-level claim
  is made. Ineligible: open and external dynamics. Nothing here claims a real orbit.
- **D-MS-09. Note 108 section 5 and the `W(S)` integral.** The claim that the absolute work `W(S)`
  is infinite on unbounded returns, and the relation between `W(S)` and `sum R_n^(-3)`, are quoted
  from a note read but not rechecked. Ineligible: cited source read not verified. Nothing rests on
  it.
- **D-MS-10. `A06` (FTC2), `A15` (symbolic trigonometry), and wave-integral composition.** No
  eligible row uses an integral, a trigonometric atom or a wave-integral term. They are excluded by
  the round rule and are not used here.
- **D-MS-11. Any growth-rate statement about the return radii.** Whether the actual dynamics forces
  `sum R_n^(-3) < infinity`, or forbids `R_n^3 ~ n`, is the separate question of `R` in
  `LEAF_B.md`. Ineligible: external dynamics and open.

## Boundary

This ledger is a mechanical decomposition, not a proof of `m1o-no-summable-shortcut`. It proves no
divergence, no limit and no orbit-level fact. Every eligible row is one exact implication,
conditional on the dropped joins, limits and open claims named above. No strict closure is
claimed. `--sorries` on `general_theorem.chem.py` is unchanged: the sole parent `sorry` remains
`what_is_left_is_open`.
