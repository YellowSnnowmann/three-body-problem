# h6-shared-join-21-h-xi4-le-xi3-correction: the `xi^4 <= xi^3` row paid by the fixed bound `X`

Shared join **21** of the H cluster: an arithmetic correction in a consumer's term table, not a new
analytic rule. The task's source is reviewer note (i) at the term table of
[h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md) section 2, line 130,
which bounds

    rho beta/p^2 = O(p^7 xi^4)   at most   C_b p^4 xi^3

with the one-line reason "`p^7 <= p^4`, `xi^4 <= xi^3`". The second inequality needs `xi <= 1`.
The tree has only `xi <= xi_max <= X` for a fixed `X` (note 185 section 2, as the consumer records
in its section 5), and `X` need not be at most one. The correction keeps the same `p^4 xi^3` and
pays the extra `p^3 xi` by the fixed factor `X`:

    p^7 xi^4 = (p^3 xi)(p^4 xi^3) <= p^3 X p^4 xi^3 <= X p^4 xi^3      (0 < p <= 1, 0 < xi <= X).

With the row's constant `C_b >= 0` this reads `C_b p^7 xi^4 <= (C_b X) p^4 xi^3`. This file proves
that implication once, in every case, and records how the consumer uses it.

**Status: proved as finite arithmetic; no analysis base.** Every step is shown below and checked by
the companion program [h6-shared-join-21-h-xi4-le-xi3-correction.chem.py](h6-shared-join-21-h-xi4-le-xi3-correction.chem.py).
There is no `sorry`, no join made only by reading, no open reduction, no missing case, and no new
chemlean rule. The statement is an **implication**: it takes the J-xi row
`|rho beta/p^2| <= C_b p^7 xi^4` with `C_b` free of `d`, and `0 < xi <= X`, as hypotheses; it does
not re-derive J-xi or `xi <= X`, both of which stay exactly where the consumer already carries them.
Because `C_b` and `X` are free of `d`, the corrected constant `C_b X` is free of `d` too.

**Strict closure.** As a proof of this arithmetic implication the node is strict: the base is the
ordered field arithmetic of exact rationals, chemlean checks every case, and no unshown analysis is
used. [H-CLOSURE](H-CLOSURE.md) also asks for an independent second-agent recheck of every node;
this pass is a single agent and does not claim one. That recheck is owed by the tree, not by this
file, and no statement below depends on it.

## The shared statement

Let `p, xi, X, C_b` be real with `0 < p <= 1`, `0 < xi <= X`, `X > 0` and `C_b >= 0`. Then

    (R1)   p^7 xi^4 <= X p^4 xi^3,
    (R2)   C_b p^7 xi^4 <= (C_b X) p^4 xi^3.

If in addition `p^3 X <= 1` (equivalently `p <= X^(-1/3)`), then

    (R3)   p^7 xi^4 <= p^4 xi^3,   hence   C_b p^7 xi^4 <= C_b p^4 xi^3.

The hypothesis `p <= 1` is the consumer's small-`p` regime: its term-table theorem and its `p^10`
row are both stated for `0 < p <= 1`, and its thresholds are `p -> 0` statements. The boundary
`xi = 0` is trivial (`0 <= 0`); the consumer's `xi = 1/(p^2 R)` is strictly positive on the safe
prefix, which is the case stated.

**On the task's wording.** The task says "`C_b' = C_b X` works for `p < X^(-1/3)`". Read precisely,
the two clauses pair differently. Keeping the factor in the constant gives `C_b' = C_b X` under the
weaker condition `p <= 1`; dropping the factor gives the literal `C_b' = C_b` under `p^3 X <= 1`,
i.e. `p <= X^(-1/3)`. Both are proved here, as (R2) and (R3). The consumer needs only one thing:
a constant and a `p`-threshold that are both free of `d`. Both readings supply that; the constant is
`C_b X` in the first and `C_b` in the second.

## Consumers

Only one consumer is listed in the task.

* **h4-k4-cnew-traverse-end-energy-tests** ([file](h4-k4-cnew-traverse-end-energy-tests.md)), read
  in full, and its [program](h4-k4-cnew-traverse-end-energy-tests.chem.py). The relevant places are
  section 2's term table (line 130), the prose immediately below it, the theorem
  `each_error_term_is_below_C_p4_xi3` (program lines 146-155), and the two assembly theorems
  `the_two_sibling_bounds_assemble_the_link_error` and `error_in_the_link_is_at_most_A_xi3`
  (program lines 158-241). Section "How the consumer's instance is covered" below checks each
  against R1-R3.

The same row also appears in
[h4-k4-cnew-map-h4-two-ends](h4-k4-cnew-map-h4-two-ends.md) line 201, with the same reason
"`p^7 <= p^4`, `xi^4 <= xi^3`". That leaf is **not** a task consumer; I read only that line and the
program's docstring for it, not the leaf, so nothing here is claimed about the rest of it. The
arithmetic statement applies to it verbatim because its hypotheses are the same.

## The gap, exactly

The consumer's old line is

    for 0 < p, xi <= 1:   p^7 xi^4 <= p^4 xi^3.

Its proof is correct **under `xi <= 1`**: `p^7 <= p^4` because `0 < p <= 1`, and `xi^4 <= xi^3`
because `0 < xi <= 1`. But `xi <= 1` is not available. What is available is `xi <= xi_max <= X`,
and when `X > 1` it says nothing at `xi` between `1` and `X`. The gap is real, not cosmetic: at
`p = 1` and `xi = 2`,

    p^7 xi^4 = 16 > 8 = p^4 xi^3.

So the old line cannot be used as written. The repair is (R1): keep the needed `p^4 xi^3` (an
`xi^4` bound would not give the energy identity its `xi^3` form) and put the fixed factor `X` into
the constant.

## The proof, every case

**A.1 The split.** For every real `p, xi`, `p^7 xi^4 = p^3 xi · p^4 xi^3`, since `7 = 3 + 4` and
`4 = 1 + 3`. This is exact; program `the_fourth_power_splits_exactly`.

**A.2 The factor bound (R1).** Assume `0 < p <= 1` and `0 < xi <= X`. Multiplying `xi <= X` by
`p^3 > 0` gives `p^3 xi <= p^3 X`. Multiplying by `p^4 xi^3 > 0` gives

    p^7 xi^4 = (p^3 xi)(p^4 xi^3) <= (p^3 X)(p^4 xi^3) = p^3 · (X p^4 xi^3).

Now `0 < p <= 1` gives `0 < p^3 <= 1`, and `X p^4 xi^3 >= 0`; hence
`p^3 · (X p^4 xi^3) <= X p^4 xi^3`. Together with the previous display this is (R1). Program
`the_corrected_row_carries_X_in_the_constant`.

**A.3 The constant (R2).** Multiply (R1) by `C_b >= 0`. Program
`the_corrected_row_carries_X_in_the_constant`.

**A.4 The literal-constant form (R3).** If also `p^3 X <= 1`, then the middle factor
`p^3 X p^4 xi^3` is at most `p^4 xi^3` because `p^4 xi^3 >= 0`. Combined with A.2 this is (R3).
Program `the_literal_constant_needs_p_cubed_X_at_most_one`.

**A.5 The neighbouring `p^10` row.** The argument here never uses `xi <= 1`:
`p^10 xi^3 = p^6 · (p^4 xi^3) <= p^4 xi^3` for `0 < p <= 1` and `xi > 0`. So the `R12` row of the
same table (`C_r p^4 xi^3`, "since `p^10 <= p^4`") was already correct. Program
`the_p10_row_needs_only_p_le_one`.

No case is dropped: `p > 0` is the consumer's regime, `xi > 0` is its safe prefix, `X > 0` follows
from `xi > 0` and `xi <= X`, and `C_b >= 0` is a constant. No inequality is reversed: every
multiplication in A.2-A.4 is by a nonnegative quantity.

## How the consumer's instance is covered

**1. The table row.** The consumer's line 130 should read

    | rho beta/p^2 | O(p^7 xi^4) | J-xi | C_b X p^4 xi^3  (since p^3 xi <= p^3 X <= X for p <= 1) |

or, under its stronger small-`p` condition `p <= X^(-1/3)`, `C_b p^4 xi^3`. This is (R1)-(R3) with
the consumer's own symbols. The consumer's `C_b` is the constant of J-xi, whose statement says the
constants depend only on the masses, `xi_max` and the chart margins and are free of the band width
`d` ([h4-k4-cnew-xi-weighted-lie-series](h4-k4-cnew-xi-weighted-lie-series.md), statement (J-xi),
read). Hence `C_b X` also depends only on those and is free of `d`.

**2. The consumer's checked subcase.** The theorem `each_error_term_is_below_C_p4_xi3` proves the
old line under `xi <= 1`; that step is valid and is reproduced as
`the_old_line_holds_when_xi_is_at_most_one`. It does not supply the consumer's actual hypothesis
`xi <= X`, which is what (R1) supplies. The counterexample
`a_large_xi_breaks_the_old_line` shows the difference is not bookkeeping.

**3. The assembly.** `the_two_sibling_bounds_assemble_the_link_error` writes the four bounds as
`c p^4 xi^3` with `c >= 0` and names `C = C_b + C_p + C_r + C_f`.
`error_in_the_link_is_at_most_A_xi3` then takes **arbitrary** nonnegative `cb, cp, cr, cf` and only
uses the four two-sided bounds `|term| <= c p^4 xi^3` to prove
`|D - (-rho B_phys/p^2)| <= A xi^3` with `A = (cb + cp + cr + cf) p^4`. It never uses a numerical
value of `cb`, only `cb >= 0`. So substituting `cb := C_b X` is exactly the replacement R2 permits;
the conclusion keeps the form `A = C' p^4` with `C' = C_b X + C_p + C_r + C_f >= 0` and free of `d`.
Programs `a_signed_error_bounded_by_the_row_is_bounded_by_the_corrected_row` and
`the_four_term_sum_keeps_the_d_free_form` check the two steps of this substitution.

**4. Everything downstream.** Sections 3 and 5 of the consumer use `A` only through the two
small-`p` conditions `A xi_max^2 <= rho K/4` and `A xi_max^3 <= rho b0/2`, and the low-end step uses
`A xi^2 <= rho K/4` to get `A xi^3 <= (rho K/4)(2 xi_ph)`. Each is a condition on `p` whose
right-hand side is free of `d` once `xi_max <= X`. Replacing `C` by `C'` can only make the required
`p` smaller; the threshold stays free of `d`. No conclusion of the consumer changes, no bound is
widened, no case is dropped, and the "largest term is the mean tide" statement is about `p`-powers,
unchanged.

## Sharpness: why the constant must be `C_b X`

At `p = 1` and `xi = X > 1`, (R1) is an equality:

    p^7 xi^4 = X^4 = X · 1 · X^3 = X p^4 xi^3.

So on the full range `0 < p <= 1`, `0 < xi <= X`, the factor `X` in `C_b X` cannot be removed when
`X > 1`; `C_b` alone would fail at that endpoint. This is precisely why the task's literal-constant
reading carries the extra condition `p <= X^(-1/3)`: under it, A.4 removes the factor. Program
`the_X_factor_is_attained_at_the_endpoint` checks the equality at `X = 2` in exact rationals.

## What is not claimed

* This file does not prove J-xi (`|rho beta/p^2| <= C_b p^7 xi^4`), does not prove `xi <= X`, and
  does not reprove note 185 section 2. Both are the consumer's inputs; J-xi stays
  `proved-conditional` at its own leaf.
* It does not make the consumer strictly closed: its other named inputs (`J-far`, `J-traverse`,
  `J-conj`) and J-xi's own analysis base are untouched.
* No new chemlean proof rule is needed. The statement is finite ordered-field arithmetic, and the
  companion program's only inputs are the `with given` hypotheses.
* No float is used; the two exact-instance checks are rational.

## Joins made by reading

None beyond the two hypotheses. The proof's only premises are `0 < p <= 1`, `0 < xi <= X`,
`X > 0`, `C_b >= 0`, and the consumer's row `|rho beta/p^2| <= C_b p^7 xi^4`. The last is taken as a
hypothesis of the implication, not asserted; no claim of another leaf or note is used to prove R1-R3.
The context statement that J-xi's constants are free of `d` is read from J-xi's statement and is
needed only in the consumer-coverage section, not in the arithmetic proof.

## Sources actually read

* [h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md): **read in full**,
  all sections and the joins and checks. The relevant places are section 2 (term table, line 130),
  section 3 (low-end test and the small-`p` conditions), section 5 (`xi_max` bounded and
  `d`-uniformity), and the joins list.
* [h4-k4-cnew-traverse-end-energy-tests.chem.py](h4-k4-cnew-traverse-end-energy-tests.chem.py):
  **read**, the theorem `each_error_term_is_below_C_p4_xi3` and the two assembly theorems named
  above, plus the low- and high-end tests that consume `A`.
* [h4-k4-cnew-xi-weighted-lie-series](h4-k4-cnew-xi-weighted-lie-series.md): **read the statement
  (J-xi) and its sources/verdict sections**, for the row `N, zeta = O(p^7 xi^4)`, the hypothesis
  `xi in [0, xi_max]`, and the sentence that constants depend only on the masses, `xi_max` and the
  chart margins and are free of `d`. Its proof is not a premise here.
* [h6-shared-join-17-h-physical-energy-lower-bound](h6-shared-join-17-h-physical-energy-lower-bound.md)
  and [h6-shared-join-0-h-jacobi-canonical-two-form](h6-shared-join-0-h-jacobi-canonical-two-form.md):
  **read** the status and strict-closure sections, for the shared-join format and the convention that
  a purely finite-algebra join may report `strict_closed = true` while the tree's independent second
  agent recheck is still owed.
* [H-CLOSURE](H-CLOSURE.md): **read**, the strict-closure rule (section 1 and the rule at the top).
* chemlean's `docs/specs/language.md` (the words `unknown`, `given`, `show`, `exact`) and
  `docs/specs/every-case.md` (proofs for every case, and `with given`): **read** before writing the
  program.
* Note 185 itself was **not read this pass**. Nothing here rests on it: `xi <= X` is the consumer's
  recorded input, and the arithmetic proof uses it only as a hypothesis. The task's reviewer note
  (i) is quoted through the consumer's line 130; I did not find a separate note file in the tree.

## Checks

Run in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-21-h-xi4-le-xi3-correction.chem.py
    # ok (9 theorems; resting 7 on assumptions), exit 0

    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-21-h-xi4-le-xi3-correction.chem.py
    # ok (9 theorems; resting 7 on assumptions), exit 0; no sorry listed

    uv run ruff check three_bodies/leaves/h6-shared-join-21-h-xi4-le-xi3-correction.chem.py
    # All checks passed!, exit 0

    uv run ruff format --check three_bodies/leaves/h6-shared-join-21-h-xi4-le-xi3-correction.chem.py
    # 1 file already formatted, exit 0

The seven "resting on assumptions" are the `with given` proofs of the scalar claims, each with its
own exact `example`; the two exact-instance theorems rest on none. `--sorries` on
`general_theorem.chem.py` was not run: this leaf edits no file that program imports.
