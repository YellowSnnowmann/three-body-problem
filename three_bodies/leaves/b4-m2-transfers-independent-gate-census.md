# Independent gate census for M2 transfers

Lemma `b4-m2-transfers-independent-gate-census`, group m2-transfers, serving node M2 of
[LEAF_B.md](../../LEAF_B.md). Kind: computation. Program:
[b4-m2-transfers-independent-gate-census.chem.py](b4-m2-transfers-independent-gate-census.chem.py)
(15 theorems, no `sorry`; `--sorries` lists nothing).

**Status: proved-conditional.** The census itself is proved, exactly, with no `sorry` and no
float: every theorem rests on nothing but its own numbers. What is conditional is reading the
census as a statement about an orbit: that is join H2 (the mechanics of [note
107](../notes/107-b-handover-gate.md), which gives the gate its meaning) and join H3
(the per-orbit B/O attachment for the ungated levels, owned by the other strategies). The
arithmetic is not conditional on anything.

This leaf re-derives the census that
[m2-gate-exact-decision](m2-gate-exact-decision.md) and
[s2-switch-gate-all-levels](s2-switch-gate-all-levels.md) computed, from the source table and the
original draw rather than from a copied table, and adds the checks those two left open: the copied
`draw` against the original, the two tables against each other, and outward rational enclosures of
the algebraic `W` for every case. It supersedes neither file; it is a second, independent count.

## Joins by reading, and sources

Joins no program checks:

- **H1.** From the exact square brackets `s_lo^2 <= |r_ij|^2 <= s_hi^2` (checked for every pair)
  to the enclosure `W_low <= W <= W_high`: the reciprocal is monotone on the positives. Elementary
  calculus; it is why the census runs at both ends of the enclosure.
- **H2.** The mechanics of note 107, sections 1 and 2: that the arithmetic test (1) at `t` and at
  `1+h`, with `eta > 0`, excludes the band `y in [t, 1+h]`, and that `E_jk < -eta W < 0` there.
  I read this and did not re-derive it. The census is arithmetic only; H2 is what makes it say
  something about an orbit.
- **H3.** The interface to the rest of M2, not shown here. On the 12 gated levels a change of the
  nearest pair through the band needs a jk-bound interval, and the margin must be carried in the
  new Jacobi variables (`m2-band-transfer`). On the 183 ungated levels the note 107 method gives
  nothing, and their transfer is decided by the per-orbit B/O split (bounded vs oscillatory) of the
  other strategies. A `neither` verdict below is a failing arithmetic test and is **never** a
  verdict on the dynamics.

| Source | Status |
| --- | --- |
| `notes/107-b-handover-gate.md` | read in full |
| `b_handover_gate.py`, `b_handover_gate.chem.py` | read |
| `m2-gate-exact-decision.md` / `.chem.py` | read; its table and its copied `draw` are recomputed here, not quoted |
| `s2-switch-gate-all-levels.md` / `.chem.py` | read; its 26/12/183 counts are recomputed here |
| `r2-g3-s2-switch-state-margin-decision.md` | read; its witness program is not used |
| `data/any_start_longer.csv`, `data/what_staying_needs.csv`, `any_start_map.draw` | read in use |
| Any outside paper | none |

No float decides anything. The copied `draw` uses floats, inside itself, only to choose the scale
of a start, exactly as the original; the start that comes out is exact. Floats appear in the
printout only.

## 1. What is shown, and what is not

Shown, exactly, with no `sorry`:

1. The copied `draw` of `m2-gate-exact-decision.chem.py`, executed from its own source text, gives
   for every one of the 195 start numbers exactly the rows of `any_start_map.draw` — mass, place,
   velocity and dimension equal.
2. The two tables `any_start_longer.csv` and `what_staying_needs.csv` list the same 195 numbers.
3. For every (start, middle body, h) with `h in {1, 501/500}`: the note 107 gate is decided by
   exact rational arithmetic at the two ends of an outward enclosure of the algebraic `W = -E`, and
   the labels agree. No case is left open.
4. The counts: 0 frozen, 26 gated cases on 12 starts, 7 fully gated levels, 5 partly gated levels,
   183 ungated levels — the same at both `h`.
5. Every ungated level fails the gate at the large-`y` test `y = 1+h`, for all three middle bodies,
   at both `h`. So the 183 are certified failures of *this* gate, not undecided.

Not shown here, and not claimed: that a change of pair occurs or does not occur on any level (join
H2). Whether some sharper, shape-aware gate would recover some of the 183 is a new argument, left
open (section 6).

## 2. Row-for-row equality of the draw (proved)

The m2 leaf embeds a copy of `any_start_map.draw`, with two cosmetic changes: `math.pow(10, u)`
for `10 ** u`, and `Q = Fraction` for `Fraction`. To check the copy rather than trust it, the
program parses the m2 file, takes its `draw` `FunctionDef` alone, and executes that function with
`Q = Fraction`, `math`, `random` and `PAIRS` in scope. It then compares the rows with
`any_start_map.draw` on all 195 numbers. Theorem
`the_copied_draw_equals_the_original_row_for_row` passes: 0 mismatches.

Taking only the function also keeps the m2 file's named `sorry` out of this program, so nothing
here rests on it (`--evidence` confirms every theorem rests on its own numbers).

The two lists of numbers are equal (`the_source_table_lists_the_195_numbers`), so the source CSV,
the sibling CSV and the draw agree on the 195 starts.

## 3. Outward enclosure of the algebraic W (proved, plus H1)

`W = -E` is not rational: `E = moving - pull` with `pull = sum_ij m_i m_j / |r_ij|`, and each
`|r_ij|` is a square root of a rational. For every pair the program takes rational brackets
`s_lo, s_hi` with `s_lo = floor(|r_ij| 2^120) / 2^120` and `s_hi = s_lo + 2^-120` (from the
integer square root, `math.isqrt`). Theorem `the_square_brackets_are_outward_for_every_pair`
checks, by exact integer comparison, `s_lo > 0` and `s_lo^2 <= |r_ij|^2 <= s_hi^2`. Then

    W_low = sum_ij m_i m_j / s_hi - moving <= W <= sum_ij m_i m_j / s_lo - moving = W_high

by monotone reciprocal (join H1). The enclosure width is below `1e-30` on every start
(`the_energy_enclosure_is_tight`), and the two ends give the same label in every case, so the
decision does not depend on the rounding.

This replaces the one-sided choice of the sibling programs. `s2-switch-gate-all-levels` uses
`W = -energy(rows).hi`, which is a lower bound of `W`; that is the correct direction for proving a
gate, but a `no-gate` verdict from it is only a check by size. Here both directions are exact, so
the `neither` verdicts are proved, not checked by margin.

## 4. The gate decision (proved arithmetic)

Fix a start, a middle body `i`, and `h >= 1`. With `A = m_j m_k`, `B = m_i (m_j + m_k)`,
`M = m_i + m_j + m_k`, `K = 2 W M L^2` and

    f_h(y) = (A/y + B)^2 (A y^2 + B h^2),

note 107 tests `K > f_h(t)` and `K > f_h(1+h)` for some `t in (0,1)`. The program uses the
following, all exact:

- **Monotonicity.** `y f_h' - 2 f_h = 2AB(A + B y)(y^3 - h^2)`, so `f_h` falls on `(0,1]` and
  rises after `h^{2/3}`. Hence `f_h(t) < K` for some `t in (0,1)` iff `f_h(1) < K`, and the best
  `t` is the root `t*` of `f_h = K` in `(0,1)` approached from above.
- **`eta`.** `eta(t) = 1 - (A+B)^2 C(t)/K`, `C(t) = B h^2 + n(M z - m_i z^2)`,
  `n = A/(m_j+m_k)`, `z = min(t, M/(2 m_i))`, is nonincreasing in `t`; so the largest `eta` is at
  `t -> t*`.
- **Decision.** `f_h(1+h) >= K` or `f_h(1) >= K` gives `neither` (no `t`). Otherwise bisection
  brackets `t*` with `f_h(lo) > K > f_h(hi)`. `eta(hi) > 0` gives a gate at `t = hi`; `eta(lo) <= 0`
  gives no gate. The program runs 120 bisections, so `t*` is bracketed to `2^-120`.

For the true algebraic `W`, the gate is monotone in `W` (`K` and `eta` rise, `G0` falls), so the
program computes the label at `W_low` and at `W_high` and keeps it only when they agree
(`gate` at `W_low` proves the gate; `neither` at `W_high` proves no gate). The label is `gate`,
`frozen`, `neither`, or `open`; `open` would be a start the bracketing could not settle. None
occurs. `G0 = A/(W(1 - B^2 D/K))`, `D = B h^2 + A t^2`, is computed at `t_lo` and `t_hi` to bound
the infimum `G0(t*)` from both sides; `frozen` means `G0(t*) < d` with `d = 1/1000`.

## 5. The census (exact)

Theorems `every_case_is_decided_at_h_one`, `every_case_is_decided_at_h_501_over_500`:

| h | cases | decided (labels agree) | open | gate | starts | fully gated | partly gated | ungated | frozen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 585 | 585 | 0 | 26 | 12 | 7 | 5 | 183 | 0 |
| 501/500 | 585 | 585 | 0 | 26 | 12 | 7 | 5 | 183 | 0 |

The 12 starts with a gate, and the middle bodies gated (the same at both `h`,
`the_same_26_cases_on_the_same_12_starts_at_h_501_over_500`):

| Start | Dim | middle bodies with a gate | part |
| --- | --- | --- | --- |
| 101 | 3 | 1 | part |
| 314 | 3 | 0, 1, 2 | full |
| 341 | 2 | 0, 1, 2 | full |
| 376 | 2 | 0, 1, 2 | full |
| 551 | 3 | 2 | part |
| 1059 | 3 | 0 | part |
| 1102 | 3 | 0, 1, 2 | full |
| 1320 | 3 | 0 | part |
| 1544 | 3 | 0, 1, 2 | full |
| 1561 | 2 | 1 | part |
| 1947 | 3 | 0, 1, 2 | full |
| 1987 | 2 | 0, 1, 2 | full |

Seven fully gated (314, 341, 376, 1102, 1544, 1947, 1987) and five partly gated (101, 551, 1059,
1320, 1561), theorem `seven_levels_are_fully_gated_and_five_partly`. The other 183 are ungated
(`the_other_183_levels_are_ungated`). The four sampled levels of note 107 section 3 come out again
with `eta` and `G0` inside its rounded bounds (`the_four_sampled_levels_of_note_107_are_found_again`).

**No case is frozen** (`no_case_is_frozen_at_the_floor`): the smallest `G0` upper bound over the 26
gate cases is `0.0283` (start 1320, `i = 0`), 28 times the floor `d = 1/1000`. So the order of
`r_ij, r_ik` cannot be forced through the band at this floor by this route, and the freezing
reduction (`m2-frozen-reduces-to-M1`) applies to none of the 195.

On every gated case `eta > 0` (`eta_is_positive_wherever_the_gate_holds`), so there the third pair
is bound on every visit to the band (join H2).

The program prints all 195 rows with `K/top` and, for gate cases, `eta` and the `G0` upper bound.
A ratio `K/top` above 1 is the gate. The exact fractions are in the run; the table above is a count.

## 6. The 183 ungated levels

Theorem `every_ungated_level_fails_the_gate_by_the_large_y_test`: on each ungated level, at both
`h`, all three middle bodies fail at `y = 1+h` — `f_h(1+h) >= K_high >= K` — so condition (1)
fails for **every** `t in (0,1)`, not merely on a grid. This is the exact certificate of failure of
this gate: 549 (level, middle) cases per `h`. None fails the small-`y` test or `eta` alone; the
loss is always at the triangle-inequality worst case `y = 1+h = 2` (at `h = 1`), where the bound
uses no shape information beyond `r_jk <= r_ij + r_ik`.

So the 183 are certified failures of *this* gate, and there are two honest readings:

- **Attach (join H3).** Their transfer is not addressed by note 107 at all. It is decided by the
  per-orbit B/O split of the other strategies: an orbit here is either bounded (B) or has
  arbitrarily large returns (O), and the transfer question must be settled inside that split. This
  is an interface, not a proof, and it is where the remaining work on M2 lives.
- **A sharper gate is a new argument.** Replacing `y = 1+h` by a shape-aware bound on `r_jk/p`
  derived from the energy and angular momentum — the closest ungated levels miss by under 1.5
  percent at `y = 2` — might recover some. Proving it is a new proof strategy, not in note 107,
  and is left open. This leaf does not claim it.

## 7. What this gives M2, and what it does not

- **Order frozen (M2 vacuous):** proved for none of the 195 at `d = 1/1000`. The smallest `G0`
  over the gate cases is above `0.028`; a floor above that would freeze start 1320 at `i = 0`, but
  the floor is fixed by the problem.
- **Gate holds:** 26 cases on 12 starts, at both `h`. This is the input of `m2-band-transfer`:
  inside the band the third pair is bound, `E_jk < -eta W`. That bound is instantaneous and says
  nothing after the band is left (join H2), so `m2-band-transfer` remains open.
- **Neither:** 559 cases on 183 starts. This is the open core for the note 107 method. It is a
  failing arithmetic test, not a statement that no change of pair occurs. A `neither` verdict is
  never an answer to the dynamics.

## 8. Checks

Run from the worktree root:

    uv run chemlean three_bodies/leaves/b4-m2-transfers-independent-gate-census.chem.py
      -> ok (15 theorems); the last line prints
         "counts h=1: gate 26 on 12 starts (7 full, 5 part), neither 559, ungated 183, frozen 0"
    uv run chemlean --sorries ... -> lists no theorem (no `sorry`)
    uv run chemlean --evidence ... -> every theorem "rests on nothing but its own numbers"

`ruff check` and `ruff format --check` pass on the file. Full tests and the general theorem's
`--sorries` are left to the final judge, by instruction.
