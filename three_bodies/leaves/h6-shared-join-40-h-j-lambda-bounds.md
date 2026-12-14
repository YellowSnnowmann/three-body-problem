# h6-shared-join-40-h-j-lambda-bounds: the two-sided bound on `Lambda`

Shared join **40** (type **arithmetic, source evaluation**) of the H cluster. It closes, once,
the exact read step that
[h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md)
carries in **S-ROWS**: the slow-field coefficient of note 183 (5)

    Lambda = (15 - 35 nu + w^2)/32

satisfies `25/128 <= Lambda <= 265/512`, hence `0 < Lambda <= 1`. The consumer's program takes
the bound as part of the sorry `S_ROWS_the_new_variable_has_the_refined_row`; this leaf evaluates
the quadratic on the physical parameter range by exact algebra, with no sorry, no reduction and
no join made only by reading.

**Status: independently strict.** A second Sonnet agent returned `sound`, `strict_closed=true`,
and fresh coordinator checks passed. The arithmetic is proved below and checked by the companion program. There is no `sorry`, no open
reduction, no missing case and no read join. By [H-CLOSURE](H-CLOSURE.md) the only remaining bar
to `strict_closed = true` is an independent second-agent check; this pass is a single agent.

## The shared statement

Let `alpha, beta` be the two inner mass fractions of note 183 section 1: **positive**, with
`alpha + beta = 1`. Put

    delta = alpha - beta,        nu = alpha beta,        w = 5 delta / 4,               (defs)

and let `Lambda = (15 - 35 nu + w^2)/32`, the coefficient of `X Y1` in the slow field
`phi' = v, v' = Lambda X Y1` of note 183 (5).

**SJ40 (Lambda bounds).**

1. **Mass range.** `0 < nu <= 1/4`, and `w^2 = 25(1 - 4 nu)/16`, so `0 <= w^2 < 25/16` and
   `w^2 = 25/16` only on the degenerate boundary `nu = 0`.
2. **Closed form.** `Lambda = (265 - 660 nu)/512`, decreasing in `nu`.
3. **Lower end.** `Lambda >= 25/128`, with equality at equal masses `alpha = beta = 1/2`
   (`nu = 1/4`, `w = 0`).
4. **Upper end.** `Lambda <= 265/512`, with equality only on the boundary `alpha = 1, beta = 0`
   (`nu = 0`, `w^2 = 25/16`). For positive masses `nu > 0`, so the upper end is strict.
5. **Conclusion.** `25/128 <= Lambda <= 265/512` and `0 < Lambda <= 1` (indeed `Lambda < 1`).
6. **Weaker box.** A citer who carries only `0 <= nu <= 1/4` and `0 <= w^2 <= 25/16` still gets
   statements 3 to 5; the mass relation is not needed for the two-sided bound.

The two ends are sharp, so no narrower constant-free interval holds on the whole physical range.

## Consumer

One consumer is listed.

* **h4-k4-cnew-physical-per-circuit-impossible** (`h4-k4-cnew-physical-per-circuit-impossible.md`
  and `.chem.py`). **Read**: the head and verdict, section 1 (notation: `Lambda =
  (15 - 35 nu + w^2)/32`), section 2 (the row `D0 v_old = p^2(Lambda s + J) + eps`), section 5
  (the region `R_region = {|s| < (J0 - M p)/Lambda}`), section 12 (the boundary), and the
  program's S-ROWS docstring (`S_ROWS_the_new_variable_has_the_refined_row`, `.chem.py` lines
  386 to 395). Its statement is verbatim: "with `Lambda = (15 - 35 nu + w^2)/32,
  25/128 <= Lambda <= 265/512 (so `0 < Lambda <= 1`)". The `.md` line 81 repeats
  `25/128 <= Lambda <= 265/512` with `T = Lambda X Y1` on the graph. SJ40 is exactly that
  sentence; the consumer adds no hypothesis and drops no case.

How the consumer uses each part: the region `{|s| < (J0 - M p)/Lambda}` needs `Lambda > 0` so the
division is defined and the region is an interval (SJ40(5)); the membership condition
`rho_A >= (M + Lambda S) p/C0` uses a uniform upper bound on `Lambda`, so `Lambda <= 1` suffices
to absorb it into a fixed constant (SJ40(4)). The bound is not a sign statement and is not used
as one; S-ROWS's own conditional row content (its ledger S1, S2, S3, S7a and quoted rows) is
untouched by this leaf.

## Sources actually read

* [Note 183](../notes/183-b-polar-torque.md), sections 1 and 4. **Read** this pass. Section 1:
  "fixed positive mass ratios. Write `alpha, beta` for the two inner mass fractions,
  `delta = alpha - beta`, `nu = alpha beta`, ..., `w = 5 delta/4`". Section 4: the slow field
  (5) `phi' = v, v' = Lambda X Y1`, `Lambda = (15 - 35 nu + w^2)/32 > 0`, and the sentence
  "Positivity uses `nu <= 1/4`". The "(5)" of the source is this displayed equation in section 4.
  Sections 2 and 3 were not read and are not used by this leaf; they enter the consumer through
  other leaves, not here.
* [Note 101](../notes/101-b-cubic-clearance.md), section 1. **Read** (lines 15 to 45). "Fix
  positive mass ratios with `delta != 0`", `P = |h0|^2/K`, `w = 5 delta/4`. This fixes the sign
  and normalization of `w` used here; the same `w` is used in `w^2` only.
* [r3-k4-cnew-rows](r3-k4-cnew-rows.md), statement and sections 1 and 2, and its program.
  **Read** this pass. Statement: `Lambda = (15 - 35 nu + w^2)/32 >= 25/128`; section 2 item 6:
  `w^2 = 25(1 - 4 nu)/16`, `Lambda = (265 - 660 nu)/512 >= 25/128` for `nu <= 1/4`, equality at
  `nu = 1/4`. Status `reduced`. This leaf re-derives the facts independently and supplies the
  upper end the consumer also quotes; nothing here rests on the source's other sorries.
* [h4-k4-cnew-physical-per-circuit-impossible](h4-k4-cnew-physical-per-circuit-impossible.md)
  and its program: **read** as described under Consumer.
* [H-CLOSURE](H-CLOSURE.md): **read**, the strict-closure and second-agent rule.
* No outside paper. No float run. There is no numerical approximation anywhere: every step is
  exact rational arithmetic.

## Proof

### A. The mass range

Since `beta > 0` and `alpha + beta = 1`, `alpha = 1 - beta < 1`; symmetrically `beta < 1`. Hence
`0 < alpha, beta < 1` (program `the_mass_ratios_are_in_the_unit_interval`). With
`nu = alpha beta`:

    nu > 0        (product of positives),
    4 nu = 4 alpha beta <= (alpha + beta)^2 = 1     (since 0 <= (alpha - beta)^2),

so `0 < nu <= 1/4` (program `nu_is_the_product_and_lies_between_zero_and_a_quarter`). This is
the range the source and note 183 (5) use.

### B. The relation between `w` and `nu`

From `alpha + beta = 1`,

    delta^2 = (alpha - beta)^2 = (alpha + beta)^2 - 4 alpha beta = 1 - 4 nu,

exactly (program `delta_squared_is_one_minus_four_nu`). With `w = 5 delta/4`,

    w^2 = 25 delta^2/16 = 25(1 - 4 nu)/16

(program `w_squared_is_the_exact_mass_relation`). Because `0 < nu <= 1/4`, `1 - 4 nu` lies in
`[0, 1)`, so `0 <= w^2 < 25/16`; the cap `25/16` is attained only on the degenerate boundary
`nu = 0` (programs `w_squared_is_between_zero_and_twentyfive_sixteenths` for the closed box and
`w_squared_is_strictly_below_the_cap_for_positive_masses` for the strict bound).

### C. The closed form

Substituting `w^2 = 25(1 - 4 nu)/16` into `Lambda = (15 - 35 nu + w^2)/32` and putting both
terms over `512`:

    512 Lambda = 16(15 - 35 nu) + 25(1 - 4 nu) = 240 - 560 nu + 25 - 100 nu = 265 - 660 nu,

so

    Lambda = (265 - 660 nu)/512.                                                       (C)

This is checked by `lambda_is_the_closed_form_in_nu` (both the substitution and (C)). Its slope
`-660/512 = -165/128` is negative; hence `nu <= nu'` gives `Lambda(nu') <= Lambda(nu)`
(`lambda_is_decreasing_in_nu`). So the extrema on `nu in [0, 1/4]` are at the endpoints.

### D. The lower end

At `nu = 1/4`, (C) gives `(265 - 165)/512 = 100/512 = 25/128`. Since `Lambda` decreases in
`nu`, for `0 < nu <= 1/4`

    Lambda >= 25/128 > 0

(program `lambda_is_at_least_twentyfive_over_128`). This is `0 < Lambda`, the property the
consumer needs to divide by `Lambda` and to define `R_region`. The equality case is
`nu = 1/4`, i.e. `alpha = beta`.

### E. The upper end

At `nu = 0`, (C) gives `265/512`. Since `Lambda` decreases in `nu`, for `nu >= 0`

    Lambda <= 265/512,

equality only at `nu = 0` (program `lambda_is_at_most_265_over_512`). Because `265 < 512`,
`265/512 < 1`, hence `Lambda <= 1`; combined with D,
`0 < Lambda <= 1` (program `the_upper_end_is_below_one`). For positive masses `nu > 0` and the
upper bound is strict, `Lambda < 265/512`; the non-strict cap quoted by the consumer still holds.

### F. The two-sided statement

Combining A to E, the full physical statement is

    25/128 <= Lambda <= 265/512,        0 < Lambda <= 1,

proved in one place by `the_mass_parameter_range_gives_the_two_sided_bound`, whose hypotheses are
exactly `alpha > 0, beta > 0, alpha + beta = 1` and whose conclusions include the mass range,
the `w`-relation, the closed form, both ends, and `0 < Lambda <= 1`.

### G. The ends are attained, so the bound is sharp

* `alpha = beta = 1/2`: `nu = 1/4`, `delta = 0`, `w = 0`, `Lambda = 25/128`
  (`equal_masses_attain_the_lower_end`). The lower bound cannot be raised.
* `alpha = 1, beta = 0` (the boundary of the positive range): `nu = 0`, `delta = 1`,
  `w^2 = 25/16`, `Lambda = 265/512` (`a_vanishing_mass_attains_the_upper_end`). The upper bound
  cannot be lowered. The boundary point is not a positive-mass instance; it only shows the cap
  is sharp, and the cap is non-strict, so no case is lost.

### H. The weaker parameter box

Statements 3 to 5 hold under the weaker hypotheses `0 <= nu <= 1/4` and
`0 <= w^2 <= 25/16`: the lower end uses only `w^2 >= 0`, and the upper end only `nu >= 0` and
`w^2 <= 25/16`. This is `the_parameter_box_also_gives_the_two_sided_bound`. It covers every
instance of the mass relation, because B gives exactly this box; it exists so that a downstream
citer who has `nu` and `w^2` bounds but not the mass relation can still apply SJ40 without
re-deriving it.

### I. The consumer's instance, checked verbatim

S-ROWS writes `Lambda = (15 - 35 nu + w^2)/32` with `25/128 <= Lambda <= 265/512` and
`0 < Lambda <= 1`. Its `nu` and `w` are note 183 (1)'s, i.e. `nu = alpha beta`,
`w = 5(alpha - beta)/4` with positive `alpha + beta = 1`; that is exactly SJ40's hypothesis.
`the_consumer_S_ROWS_instance_is_this_bound` checks both ends and `0 < Lambda <= 1`, and the two
consequences the consumer draws: `R_region = (J0 - M p)/Lambda > 0` when `J0 > M p`, and the
exact distributivity `(M + Lambda S) p = M p + Lambda S p` used in the membership threshold
`rho_A >= (M + Lambda S) p/C0`. The consumer's statement is not weakened, no hypothesis is
added elsewhere, and no consumer case is dropped.

## What is a definition and what is proved

1. `alpha, beta` positive with `alpha + beta = 1`, `delta = alpha - beta`, `nu = alpha beta`,
   `w = 5 delta/4`, and `Lambda = (15 - 35 nu + w^2)/32` are the definitions and notation of
   note 183 section 1 and note 101 section 1. They are not proved claims.
2. The positive-mass hypothesis is note 183 section 1's ("fixed positive mass ratios"). It is
   the premise, not a conclusion of this leaf.
3. `0 < nu <= 1/4`, the exact relations `delta^2 = 1 - 4 nu` and `w^2 = 25(1 - 4 nu)/16`, the
   closed form `Lambda = (265 - 660 nu)/512`, both ends, and `0 < Lambda <= 1` are **proved**
   by the program with exact rational arithmetic.
4. The sharpness values at the two ends are proved arithmetic, not attained-sup claims in a
   limit.

## Joins made by reading

**None.** The only inputs are note 183's definitions and positive-mass hypothesis and note 101's
normalization `w = 5 delta/4`; both are definitions of the parameters, not claims proved in
another leaf. Every inequality and identity is checked by the companion program. In particular
this leaf does not use `h24-lambda-assembly-and-saddle`, which the source marks "not read", and
does not use note 183's `Lambda >= 25/128` assertion as a premise: it derives it.

## Independent closure

The second-agent check required by [H-CLOSURE](H-CLOSURE.md) returned `sound`,
`strict_closed=true`, with no remaining join or sorry. Fresh coordinator runs reproduced the
checks below.

## Checks and run results

Commands in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-40-h-j-lambda-bounds.chem.py
    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-40-h-j-lambda-bounds.chem.py
    uv run ruff check three_bodies/leaves/h6-shared-join-40-h-j-lambda-bounds.chem.py
    uv run ruff format --check three_bodies/leaves/h6-shared-join-40-h-j-lambda-bounds.chem.py

Exact outputs:

    h6-shared-join-40-h-j-lambda-bounds.chem.py: ok (16 theorems; resting 14 on assumptions)
    h6-shared-join-40-h-j-lambda-bounds.chem.py: ok (16 theorems; resting 14 on assumptions)
    All checks passed!
    1 file already formatted

The first two lines are `chemlean` and `chemlean --sorries`; both exit `0`, and `--sorries` lists
no sorry. The 14 "resting on assumptions" are the `with given(...)` hypotheses of the theorems
that carry the mass relation or the parameter box; the two theorems with no hypotheses are the
endpoint evaluations `equal_masses_attain_the_lower_end` and
`a_vanishing_mass_attains_the_upper_end`. No new proof rule was needed, chemlean was not edited,
no other file was edited, and no commit was made.

The whole-tree check was also run, although this leaf is not imported by the general theorem:

    uv run chemlean --sorries three_bodies/general_theorem.chem.py
    three_bodies/general_theorem.chem.py: not finished (10 theorems; resting 1 on sorry,
    9 on assumptions)
      three_bodies/general_theorem.chem.py:328: theorem 'what_is_left_is_open'
        to show: open: a finite calculation that tells, for every exact start with energy
        of 0 or below, whether the three stay within some size, or one leaves with no speed
        to spare, or one swings out for ever

It exit `0` and lists exactly the one pre-existing sorry of the open problem, unchanged from
[H-CLOSURE](H-CLOSURE.md); this leaf adds none.
