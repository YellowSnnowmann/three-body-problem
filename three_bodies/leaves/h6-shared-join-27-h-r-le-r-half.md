# h6-shared-join-27-h-r-le-r-half: `r <= R/2` on the safe prefix, for small `p`, with a `d`-free threshold

Shared join **27** of the H cluster. Type: **J-source / regime hypothesis**. This file closes,
once, the missing regime sentence behind the hypothesis `r <= R/2` that the consumer
[h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md) carries in `tide_high`, `tide_low`,
`body_high`, `body_low` and `the_multipole_ratio_is_at_most_a_half` (its G-geom). The source is
reviewer issue (a): the hypothesis is stated without saying that it holds for small `p`, and the
task asked for the `d`-free threshold argument. Program:
[h6-shared-join-27-h-r-le-r-half.chem.py](h6-shared-join-27-h-r-le-r-half.chem.py).

**Status: proved-conditional; `strict_closed = false`.** The implication itself is a finite chain
of ordered-field inequalities, checked exactly by the companion program with no `sorry`, no float,
no analysis and no new read join. Its two premises are taken as explicit hypotheses, not
re-derived: `r <= r_+` is the sibling join
[h6-shared-join-26-h-r-plus-d-free](h6-shared-join-26-h-r-plus-d-free.md), which gives `r_+ = 4`
conditionally on its own read of note 185 section 2, and `R p^2 >= c` is the same note-185 sentence's
`R >= const p^{-2}` (or the chart bound `xi <= X`). Those are the residuals; they stay exactly where
the consumer already records them. Nothing is weakened, no case
is dropped, and no new chemlean rule is needed.

## The shared statement

Let `p, R, r, r_+, c` be real with

    p > 0,   r >= 0,   r_+ > 0,   c > 0,   R > 0,
    r <= r_+ ,        R p^2 >= c ,        p^2 <= c/(2 r_+) .                          (hyp)

Then

    (H27)    r <= R/2 .

The number `p_0 := sqrt(c/(2 r_+))` is the threshold. If `r_+` and `c` are free of the band width
`d`, so is `p_0`, and (H27) holds on every safe prefix for every `0 < p <= p_0`. The hypothesis
`R p^2 >= c` is the note-185 lower bound `R >= const p^{-2}` with constant `c`; `r <= r_+` is the
note-185 bound `r = O(1)`, centralized as join 26. No statement is made here about whether those
uniform bounds hold; they are the consumer's inputs (the `r-plus` join and the `R` half of G-geom).

In the consumer's own exterior chart `xi = 1/(p^2 R)` the outer bound can also be written
`R p^2 = 1/xi >= 1/X` whenever the fixed chart has `0 < xi <= X`. Then `c = 1/X`, and the threshold
is `p^2 <= 1/(2 X r_+)`, again free of `d`. Both forms are proved below.

## The proof, every case

**A.1 The ratio chain, as the task states it.** From `R p^2 >= c > 0`,

    1/R <= p^2/c,

so dividing `r <= r_+` by `R > 0` gives

    r/R <= r_+/R <= r_+ p^2 / c.

The threshold `p^2 <= c/(2 r_+)` is exactly `r_+ p^2 / c <= 1/2`. Hence

    r/R <= 1/2,    i.e.   r <= R/2.

This is the task's route `r_+/R <= C p^2 < 1/2`, with `C = r_+/c`. Every comparison is between
nonnegative quantities and every division is by a positive one (`R > 0`, `c > 0`, `r_+ > 0`,
`p > 0`), so no inequality is reversed and no boundary case is lost.

**A.2 The product form, checked.** The same chain without division is

    2 r_+ p^2 <= c <= R p^2    =>    (R - 2 r_+) p^2 >= 0    =>    R >= 2 r_+,

the last step because `p^2 > 0`. Together with `r <= r_+` this gives `2 r <= 2 r_+ <= R`, hence
`r <= R/2`. Program `the_threshold_makes_R_at_least_twice_r_plus` proves `2 r_+ <= R` from
`R p^2 >= c` and `2 r_+ p^2 <= c`; `the_safe_prefix_has_r_at_most_half_the_outer_distance` adds
`r <= r_+` and concludes `r <= R/2`. These are the only two steps, and every case of (hyp) is
covered.

**A.3 The threshold is the stated one.** For `r_+ > 0`, `2 r_+ p^2 <= c` is equivalent to
`p^2 <= c/(2 r_+)`. Programs `the_threshold_condition_is_p_squared_at_most_c_over_twice_r_plus`
and `the_p_squared_form_returns_the_threshold_condition` check the two directions. Thus the
threshold is exactly `p_0 = sqrt(c/(2 r_+))`; it uses only `c` and `r_+`.

**A.4 The chart form.** In the consumer's chart `xi = 1/(p^2 R)`, with `0 < xi <= X` and `X > 0`,

    R p^2 = 1/xi >= 1/X,

so `R p^2 >= c` holds with `c = 1/X`. Program
`the_chart_bound_supplies_the_outer_distance_lower_bound`. Substituting `c = 1/X` into A.3 gives the
threshold `p^2 <= 1/(2 X r_+)`, i.e. `2 r_+ p^2 <= 1/X`; with `r <= r_+` and `xi <= X` this yields
`r <= R/2`. Program `the_chart_threshold_gives_r_at_most_half_the_outer_distance`. This shows the
task's abstract constant `c` is supplied by the chart's fixed-domain bound `xi <= X` (note 185
section 2), so the threshold is free of `d` whenever `X` and `r_+` are.

**No missing case.** `p > 0` is the consumer regime (`p -> 0`); `r >= 0` is `r = |rho|`; `r_+`,
`c`, `X` are positive constants; `R > 0` is the outer distance. The endpoint `r = 0` is included
and trivial; the endpoint `p = p_0` gives `R = 2 r_+` and `r = R/2`, which is still `r <= R/2`
(non-strict, as the consumer uses it). Nothing above needs `r > 0` or a strict threshold.

## How the consumer's instance is covered

The consumer is [h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md), read in full, and its
[program](h4-k4-cnew-mean-tide-bound.chem.py). The places where `r <= R/2` enters:

* **`tide_high`** (program line 357) takes `r <= R / 2` as a `given`, together with `r >= 0`,
  `R > 0`, `sig^2 <= 1` and the G-geom definitions. Its `using` list then records
  `r * r <= R**2 / 4`, `s1 <= R**2 / 4`, `s2 <= R**2 / 4`. (H27) supplies exactly `r <= R/2`; the
  `s_i` bounds follow from `s_i = (m_other/M)^2 r^2 <= r^2 <= R^2/4`, as the consumer already
  chains.
* **`tide_low`** (program line 448) takes the same `r <= R / 2` given. (H27) supplies it.
* **`body_high`** and **`body_low`** take `s_ <= R_*R_/4` and `(a_-R_)^2 <= s_` (program lines
  around 268 and 310). The `s` bound is the consumer's consequence of `r <= R/2`; (H27) supplies
  the `r` bound they derive it from, and does not alter the per-body split.
* **`the_multipole_ratio_is_at_most_a_half`** (program line 241) takes `r >= 0`, `r <= R / 2`,
  `w * R == r` and proves `0 <= w <= 1/2`, `1/(1-w) <= 2`. (H27) supplies `r <= R/2`; `r >= 0` is
  already a given there.
* **Section 2 of the leaf** uses the same bound twice in prose: `a >= R - r/2 >= R/2` for the
  per-body correction, and `(2R+a)/a <= 5`. Both are the consumer's own consequences of `r <= R/2`
  and `|sig| <= 1`; (H27) changes neither.
* **The G-geom docstring** (program line 57) lists `r <= R/2` among the geometry hypotheses. This
  join is the sentence that justifies putting it there for small `p`.

In every instance the shared statement is the same predicate, `0 <= r <= R/2`, with `R > 0`; no
consumer asks for a different form. The consumer's statements are asymptotic `p -> 0` statements,
so restricting to `0 < p <= p_0` is exactly its regime; the effective threshold is
`min(p_185, sqrt(c/(2 r_+)))`, still free of `d` because both factors are.

## Sources actually read

* [Note 185](../notes/185-b-shrinking-band.md) section 2, lines 53 to 111 — **read**. Used: the
  uniform sentence "`r, |s| = O(1)`, `H = sqrt(K)/p + O(1)`, `R >= const p^{-2}`, `|V| = O(p)`,
  `|b| = O(p^2)`" on safe prefixes, stated for `0 < p < p_0` and
  `exp(-a/p^3) <= d <= d_0`; and the exterior chart `xi = 1/(p^2 R)` with fixed domains covering
  these bounds. The `r = O(1)` half is the consumer's `r-plus` (centralized as join 26); the
  `R >= const p^{-2}` half is the part of G-geom this join uses.
* [h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md) — **read in full**, all sections, to
  confirm the shared predicate covers each instance (sections 1, 2, 3, 7, 9, 11) and that the
  consumer already records `r-plus` as a read.
* [h4-k4-cnew-mean-tide-bound.chem.py](h4-k4-cnew-mean-tide-bound.chem.py) — **read**, the
  hypotheses and `using` lists of `tide_high`, `tide_low`, `body_high`, `body_low` and
  `the_multipole_ratio_is_at_most_a_half`.
* [h6-shared-join-21-h-xi4-le-xi3-correction](h6-shared-join-21-h-xi4-le-xi3-correction.md) —
  **read** for the shared-join format and the convention that a finite-arithmetic implication may
  report itself strict while a read premise stays at the consumer.
* [h6-shared-join-26-h-r-plus-d-free](h6-shared-join-26-h-r-plus-d-free.md) — **read in full**.
  It supplies the explicit `r_+ = 4` for the premise `r <= r_+`, conditional on the note-185
  energy bound `(E)`; its section 3 explicitly leaves `r <= R/2` and the `R >= c p^{-2}` sentence
  to G-geom, which is the instance this join closes.
* [H-CLOSURE](H-CLOSURE.md) — **read**, the strict-closure rule at the top: no `sorry`, no join
  made only by reading, no open reduction, no missing case.
* Note 95 was **not read this pass**. The uniform bounds used above are quoted from note 185
  section 2, which is what the consumer reads; nothing here rests on note 95 directly.
* No paper, no float run.

## What is strict, and the exact residual

**Strict in this file.** The statement (H27) is an implication, and its proof is the two
inequalities of A.2/A.3 (or the ratio chain A.1) plus the chart substitution A.4. The program
checks every direction exactly over the rationals; there is no `sorry`, no open reduction, no
missing case, and no unshown analysis. The premises are `with given` hypotheses, not asserted
facts.

**The residuals.** The regime sentence on the actual safe prefix needs two inputs.

1. `r <= r_+`. Join 26 supplies `r_+ = 4`, but only from the read energy bound `(E)` of note 185
   section 2 (and note 95 section 2 behind it). It is `proved-conditional` on `(E)` at its own
   leaf.
2. `R p^2 >= c` (or `R p^2 >= 1/X` from the chart bound `xi <= X`). This is the `R >= const
   p^{-2}` half of the same note 185 section 2 sentence, a read.

This file does not re-derive either input and introduces **no new read**: the premise set is
`(E)` plus the `R` bound, both already carried by the consumer (as `r-plus` and G-geom). By the
tree's strict-closure rule the node is therefore conditional on those reads, so
`strict_closed = false`; what is removed is the separate, previously unstated regime assumption
`r <= R/2` itself.

**No new chemlean rule.** The statement is polynomial ordered-field arithmetic. The companion
program uses only `unknown`, `given`, `show` and `exact`; it does not touch `certificates.py`. If a
future proof wanted to discharge the note-185 read itself, that is a dynamical/energy argument, not
a prover rule, and belongs in a separate leaf.

**Sharpness.** The threshold cannot be dropped: for `r_+ > 0`, `c > 0` and any `p` with
`p^2 > c/r_+`, one can have `r = r_+` and `R = c/p^2`, so `r = r_+ > R`. Thus a small-`p`
restriction is genuinely needed; the content of the join is that a `d`-free one exists, and it is
`p^2 <= c/(2 r_+)` (any smaller constant threshold would also work, but this is the exact boundary
for `R >= 2 r_+`).

## Checks run

In `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean            three_bodies/leaves/h6-shared-join-27-h-r-le-r-half.chem.py
    # ok (6 theorems; resting 6 on assumptions), exit 0

    uv run chemlean --sorries  three_bodies/leaves/h6-shared-join-27-h-r-le-r-half.chem.py
    # ok (6 theorems; resting 6 on assumptions), exit 0; no sorry listed

    uv run ruff check          three_bodies/leaves/h6-shared-join-27-h-r-le-r-half.chem.py
    # All checks passed!, exit 0

    uv run ruff format --check three_bodies/leaves/h6-shared-join-27-h-r-le-r-half.chem.py
    # 1 file already formatted, exit 0

The six "resting on assumptions" are the `with given` proofs of the scalar claims, each with its
own exact rational `example`; no theorem rests on a `sorry`. No other file was edited, and no
commit was made. `general_theorem.chem.py` was also run with `--sorries`; it reports
`not finished (10 theorems; resting 1 on sorry, 9 on assumptions)`, the unchanged baseline whose
single sorry is the open problem `what_is_left_is_open` at line 328. This new leaf is not imported
by that program, so it changes nothing there.
