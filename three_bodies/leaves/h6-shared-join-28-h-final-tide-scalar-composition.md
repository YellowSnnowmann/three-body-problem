# h6-shared-join-28-h-final-tide-scalar-composition: the final tide bound as one scalar assembly

Shared join **28** of the H cluster: the exact scalar composition that turns the checked tide
ingredients into

    |Psi| <= C_Psi p^6 xi^3,    C_Psi = G m3 M r_+^2,

free of the band width `d`. It closes, once, the read step that
[h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md) states in sections 1 and 5 and never
proves as a single theorem. Its program carries `tide_high`, `tide_low`,
`the_tidal_potential_bound` and `three_mu_is_at_most_the_total_mass`, but
`the_tidal_potential_bound` starts at `3 mu`, so the chain from `|S|` to the final bound is at
present joined by reading. This file supplies that chain.

**Status: proved as finite arithmetic; `strict_closed = false`.** Every step is exact
ordered-field algebra and the companion program
[h6-shared-join-28-h-final-tide-scalar-composition.chem.py](h6-shared-join-28-h-final-tide-scalar-composition.chem.py)
checks all of it, including a genuine `use` of the source's mass theorem. There is no `sorry`, no
join made only by reading, no open reduction, and no new chemlean rule. The statement is an
**implication**: it takes the two tide conclusions of the consumer as hypotheses and does not
re-open the consumer's geometry. It is not `strict_closed` only because
[H-CLOSURE](H-CLOSURE.md) also asks for an independent second-agent recheck of every node, which
this single-agent pass did not perform (section H).

## The shared statement

Bodies `1, 2` are the inner pair (masses `m1, m2`), body `3` the third (mass `m3`), with

    M = m1 + m2,   mu = m1 m2 / M,   S = m1/a1 + m2/a2 - M/R,   Psi = G m3 S,

`r` the inner separation, `R` the third body's distance from the pair centre, `r_+` a fixed bound
with `r <= r_+`, and `xi = 1/(p^2 R)` (so `1/R^3 = p^6 xi^3`). The shared statement is

    (SJ)   |G m3 S| <= G m3 M r_+^2 p^6 xi^3,

equivalently the two-sided pair `G m3 S <= C_Psi p^6 xi^3` and `-C_Psi p^6 xi^3 <= G m3 S` with
`C_Psi = G m3 M r_+^2`. `C_Psi` is a product of the masses and `r_+` only; no `d` enters.

The route is the consumer's chain, in the order of its sections 1 and 5:

    |Psi| = G m3 |S|
          <= G m3 (2 mu r^2 / R^3)            (tide_high and tide_low)
          <= 3 G m3 mu r^2 / R^3              (2 mu <= 3 mu)
          <= G m3 M r^2 / R^3                 (3 mu <= M)
          <= G m3 M r_+^2 p^6 xi^3.           (r <= r_+, 1/R^3 = p^6 xi^3)

The last two lines together are the second claim of `the_tidal_potential_bound`; the first two are
the new glue.

## Consumer and its instance, read

The only listed consumer is [h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md). I read
its markdown in full (sections 1 to 11, in particular section 1 "Setup and notation" and section 5
"The constant `C_Psi`") and its program
[h4-k4-cnew-mean-tide-bound.chem.py](h4-k4-cnew-mean-tide-bound.chem.py), all 19 theorems and the
three named sorries. The parts the assembly uses are these:

* **tide_high** shows `2 * mu * r * r / R**3 >= S`, i.e. `S <= 2 mu r^2/R^3`. That is exactly the
  hypothesis `2 * mu * r * r / R**3 >= S` of SJ's assembly, theorem (4).
* **tide_low** shows `-(mu * r * r) / (2 * R**3) <= S`. That is exactly the second hypothesis of
  theorem (4).
* **the_tidal_potential_bound** shows both `3 * mu <= M` (first claim) and
  `3 * G * m3 * mu * r * r / R**3 <= G * m3 * M * rplus**2 * p**6 * xi**3` (second claim). The
  program's theorem `the_tidal_potential_bound_tail` re-derives the second claim from the first
  plus `r <= r_+` and `xi p^2 R = 1`; the assembly's theorem (3) then carries the `2 mu` form to
  the `3 mu` form. So both claims are used.
* **three_mu_is_at_most_the_total_mass** shows `3 * tm1_ * tm2_ / tM_ <= tM_` from
  `tm1_ + tm2_ = tM_` and `tm1_, tm2_ > 0`. The assembly *calls this theorem through `use`*,
  with `where` substituting its public generic unknowns `tm1_, tm2_, tM_` for the consumer's
  `m1, m2, M`; the mass relation `mu M = m1 m2` then turns `3 m1 m2/M` into `3 mu`.

Thus every hypothesis of the assembly's final theorem is a shown claim of the consumer, and the
`3 mu <= M` ingredient is not merely restated but pulled from the consumer's checked theorem. No
consumer statement is weakened and none is dropped.

## Proof

### A. `3 mu <= M`, composed from the source theorem

The source theorem `three_mu_is_at_most_the_total_mass` proves `3 m1 m2/M <= M` (from
`m1, m2 > 0`, `m1 + m2 = M`, and `m1 m2 <= M^2/4`). With `mu M = m1 m2`,

    3 mu = 3 (m1 m2 / M) = 3 m1 m2 / M <= M.

This is theorem `three_mu_is_at_most_the_total_mass_here`. Its `using` clause is
`_source.three_mu_is_at_most_the_total_mass.where([(_source.tm1_, km1_), (_source.tm2_, km2_),
(_source.tM_, kM_)])`, so the program genuinely rests on the source theorem, not on a fresh
assumption. The source theorem itself rests on no sorry.

### B. The tidal tail

Given `3 mu <= M`, and `G, m3 >= 0`, `r^2/R^3 >= 0`,

    3 G m3 mu r^2/R^3 <= G m3 M r^2/R^3.

Given `0 <= r <= r_+`, `r^2 <= r_+^2`, so

    G m3 M r^2/R^3 <= G m3 M r_+^2/R^3.

Given `xi p^2 R = 1`, `xi = 1/(p^2 R)`, so `xi^3 = 1/(p^6 R^3)` and

    G m3 M r_+^2/R^3 = G m3 M r_+^2 p^6 xi^3.

This is theorem `the_tidal_potential_bound_tail`. It is verbatim the second claim the consumer's
`the_tidal_potential_bound` shows, derived here from that theorem's first claim and the
definitions; it introduces no new hypothesis.

### C. The one new scalar step, `2 mu <= 3 mu`

For `mu >= 0`, `2 mu <= 3 mu`. Multiplying by the nonnegative `G m3 r^2/R^3` and then applying B,

    2 G m3 mu r^2/R^3 <= 3 G m3 mu r^2/R^3 <= G m3 M r_+^2 p^6 xi^3.

This is theorem `the_two_mu_tide_form_is_at_most_C_psi`, whose `using` clause instantiates the tail
of B through `where`. It is the only step that the consumer's markdown does not already display; it
is where the sharp `2 mu` bound meets the `3 mu` form that `the_tidal_potential_bound` carries.

### D. The upper side

With `S <= 2 mu r^2/R^3` and `G m3 > 0`,

    G m3 S <= G m3 (2 mu r^2/R^3) <= G m3 M r_+^2 p^6 xi^3

by C. This is the first conjunct of theorem `the_mean_tide_is_at_most_C_psi_p_six_xi_cubed`.

### E. The lower side

With `-(mu r^2)/(2 R^3) <= S` and `mu r^2/(2 R^3) <= 3 mu r^2/R^3` (since `1/2 <= 3` and
`mu r^2/R^3 >= 0`), we have `-3 mu r^2/R^3 <= S`. Multiplying by `G m3 > 0` and using B reversed,

    -G m3 M r_+^2 p^6 xi^3 <= -3 G m3 mu r^2/R^3 <= G m3 S.

This is the second conjunct of the same theorem. Together D and E give SJ.

## What is an ingredient and what is a definition

The assembly uses these inputs and no others:

1. **The mass definitions** `M = m1 + m2`, `mu = m1 m2/M` with `m1, m2 > 0`. These name `mu`;
   they are model definitions, not a dynamical claim. The step `3 mu <= M` is the checked source
   theorem A, not a fresh assumption.
2. **The two tide conclusions** `S <= 2 mu r^2/R^3` and `-(mu r^2)/(2 R^3) <= S`. These are the
   shown claims of the consumer's `tide_high` and `tide_low`. This file treats them as
   hypotheses; it does not re-open the consumer's geometry (`G-geom`), its longitude mean
   (`H-mean`) or its `r-plus` read fact. Those are the consumer's joins and stay recorded there
   (its sections 3, 6, 7 and 9). Nothing in SJ depends on a band width.
3. **The chart identity** `xi p^2 R = 1`, i.e. `xi = 1/(p^2 R)`. The exterior chart of note 185
   section 2 defines `xi` this way; its only use here is `1/R^3 = p^6 xi^3`. It is a definition of
   `xi`, not an assertion about the motion. `r <= r_+` is likewise a hypothesis of the tail, not
   re-derived.
4. **Ordered-field algebra.** Every multiplication by a nonnegative factor, every `r <= r_+` to
   `r^2 <= r_+^2` step, and the substitution `xi = 1/(p^2 R)` is exact over the rationals.
   `chemlean` checks each for all values of the unknowns.

There is no analysis, no limit, no series, no Legendre polynomial, and no float in this leaf.

## Sources actually read

* [h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md): **read in full**, sections 1 to 11.
  Its section 1 states the new chain verbatim; its section 5 states the `C_Psi` claim and the
  `3 mu <= M` derivation. It is the consumer and the source of the statement.
* [h4-k4-cnew-mean-tide-bound.chem.py](h4-k4-cnew-mean-tide-bound.chem.py): **read in full**, all
  19 theorems and the three named sorries (`the_geometric_setup_is_by_hand`,
  `the_multipole_series_is_by_hand`, `the_mean_is_by_the_supremum_is_by_hand`). I confirmed the
  exact shown statements of `tide_high`, `tide_low`, `the_tidal_potential_bound` and
  `three_mu_is_at_most_the_total_mass` against the assembly's hypotheses and conclusions.
* chemlean's `docs/specs/language.md` and `docs/specs/every-case.md` (the editable checkout):
  **read**, for `use`, `where`, `show(..., using=[...])`, `given`, and the `example` rule, before
  writing the program.
* Note 185 and note 183 are cited by the consumer for `xi = 1/(p^2 R)` and `r <= r_+`. **Not read
  here**; this leaf takes `xi p^2 R = 1` and `r <= r_+` as the consumer's hypotheses, so nothing
  rests on the unread notes. No paper or textbook was read or quoted.

## Joins made by reading

None beyond the ingredients named above. The assembly adds no claim of another leaf or note as a
premise that is not one of the two tide conclusions or the definitions; it cites the source's mass
theorem through `use`. The consumer's `G-geom`, `H-mean` and `r-plus` remain the consumer's joins
and are not discharged or re-claimed here.

## Checks and run results

Commands in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```
uv run chemlean three_bodies/leaves/h6-shared-join-28-h-final-tide-scalar-composition.chem.py
uv run chemlean --sorries three_bodies/leaves/h6-shared-join-28-h-final-tide-scalar-composition.chem.py
uv run ruff check three_bodies/leaves/h6-shared-join-28-h-final-tide-scalar-composition.chem.py
uv run ruff format --check three_bodies/leaves/h6-shared-join-28-h-final-tide-scalar-composition.chem.py
```

Exact outputs:

```
h6-shared-join-28-h-final-tide-scalar-composition.chem.py: ok (4 theorems; resting 4 on assumptions)
h6-shared-join-28-h-final-tide-scalar-composition.chem.py: ok (4 theorems; resting 4 on assumptions)
All checks passed!
1 file already formatted
```

The "resting on assumptions" are the `with given(...)` hypotheses of the four theorems: the mass
relations and the two tide conclusions. `--sorries` lists no sorry. A deliberate weakening of the
tail's constant (`0.5` in place of `1`) is refuted by `chemlean`, so the checked chain is not
vacuous; the exact sample named in each `example` is a genuine state. `--sorries` on
`general_theorem.chem.py` was not run: this leaf edits no file that program imports, and full-repo
checks belong to the final judge. No commit was made, no other file was edited, and chemlean was
not touched.

## H. The exact blocker to `strict_closed`

The assembly is a complete proof of SJ as an arithmetic implication: no `sorry`, no join made only
by reading, no open reduction, no missing case, and every step machine-checked. It is not
`strict_closed` for the one reason [H-CLOSURE](H-CLOSURE.md) gives for every node: an independent
second-agent recheck of the argument is owed by the tree, and this single-agent pass cannot certify
its own proof. Two things are outside this node and are not claimed closed here:

* the consumer's `tide_high` and `tide_low` conclusions are hypotheses of the final theorem; their
  `G-geom`, `H-mean` and `r-plus` joins stay open in [h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md);
* the parent `r3-k4-cnew-h4-pullback` and `h4-k4-cnew-traverse-end-energy-tests` stay conditional
  on those ingredients, exactly as before. This leaf removes the scalar read-join, and nothing more.
