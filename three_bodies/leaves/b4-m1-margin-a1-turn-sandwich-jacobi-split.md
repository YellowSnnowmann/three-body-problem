# b4-m1-margin-a1-turn-sandwich-jacobi-split

Serves the group `m1-margin` (M1 outside H, and c1/c2). Program:
`b4-m1-margin-a1-turn-sandwich-jacobi-split.chem.py` (run `uv run chemlean FILE` and `--sorries`).
Inventory residuals covered: `m1-margin-r29`, `m1-margin-r41`.

**Status: proved-conditional, and sorry-free.** Every arithmetic and algebraic step is checked by
chemlean, for every case; the program holds **no `sorry`**. What remains is a set of named hand
joins, listed below: the Jacobi geometry (Newton's law, the distance law, the turn condition) and
the S1 definition, each read from a named source or textbook. No second-agent sound check has run,
so strict closure is not claimed.

This leaf re-derives, in one place, the load-bearing input of `c2-m1-a1-margin-iff-bounded-apocentres`
and of `m2-turn-margin-formula`: the Jacobi energy split and the turn sandwich
`(275/686) B/R <= u <= (345/343) B/R`. It replaces the two textbook calculus `sorry`s of the earlier
versions — Taylor's integral remainder and the mean value inequality for a vector — by elementary
algebra, so that the tide and the outer push are bounded exactly, with no remainder term. It adds
the piece those two leaves only quoted: the R-sandwich of m2, `R >= 8 r` and `R >= 2 h^2/(G M)`,
derived from the section S1 of `fact_what_is_left` (section 6 here).

## Joins by reading, and sources

| Source | Status |
| --- | --- |
| `c2-m1-a1-margin-iff-bounded-apocentres.md` and `.chem.py` (all) | **read in full.** Its K1 to K7 are re-derived here; its three `sorry`s become none. |
| `m2-turn-margin-formula.md` and `.chem.py` (all) | **read in full.** Formula (F), bound (T1), the far numbers (S), and join 3 (the R-sandwich) are re-derived here. |
| `r2-g4-ledger-K6-...md` and `.chem.py` (all) | **read in full.** Theorem S, N, E and the three `sorry`s of its section 2 are superseded here. |
| `three_bodies/fact_what_is_left.chem.py` lines 315 to 520 (`the_pull_of_the_pair_is_near_G_M_over_R_squared`, `the_far_body_is_pulled_as_by_one_mass`, `the_far_body_is_pulled_between_two_bounds_beyond_an_explicit_size`, `the_spin_of_the_far_body_is_bounded`) | **read.** The S1 definition and the pull and spin bounds are taken from here. |
| `LEAF_B.md`, `three_bodies/leaves/README.md`, `CORE-c1-drift.md`, `CORE-c2-m1.md` | **read.** Node M1, the margin-diameter remark, and the c1/c2 verdicts. |
| `docs/specs/{language,every-case,sorry}.md` (chemlean) | **read.** The words `unknown`, `given`, `show`, `sorry`, and what the prover does. |
| Newton's law, the triangle inequality, Cauchy-Schwarz, Taylor, the mean value inequality | textbook, recalled, **not read.** Only Newton and the triangle inequality are used here; Taylor and the mean value inequality are **not**. |
| GMPS (arXiv:2207.14351), Chazy classes, Sitnikov, Herman | **quoted, not read** (through `CORE-c1-drift.md` and `CORE-c2-m1.md`). Nothing here rests on them. |

Joins that no program checks:

1. **J-def.** The turn, `u`, `R`, `r`, `B` are those of `c2-m1-a1` and `m2-turn-margin-formula`. A turn
   is an **apocentre** of the far body: `R' = 0` and `R'' <= 0`.
2. **J-eq.** Newton's law with `F(z) = z/|z|^3` in the Jacobi variables `q = x_j - x_i`,
   `Y = x_k - (m_i x_i + m_j x_j)/M_p`. The program uses the algebra (A2, A3, C1), not the law itself.
3. **J-rad.** At `R' = 0`, `|Y'| = h/R` and `R R'' = |Y'|^2 + Y.Y''` (differentiate `R^2 = Y.Y` twice).
4. **J-geom.** `d_i = |Y + alpha q|` gives `t_i^2 = 1 + 2 alpha x mu + alpha^2 x^2` (likewise `t_j`),
   with `x = r/R`, `mu = Y.q/(R r)`; and `t_i >= 1 + alpha x mu` (the part of `t_i^2` that is a square).
5. **J-tri.** `|Y + s q| >= R - |s| r` (triangle inequality), giving `t_i, t_j` in `[1 - x, 1 + x]`.
6. **J-frame.** `E` and `E_pair` are in the centre-of-mass frame (zero total momentum), which the split needs.
7. **J-link.** The `given` hypotheses of the computation, each derived by hand in section 3: the
   distance law `t_i^2`, the mass identity, the reciprocal bounds, and the radial-projection identity.
8. **J-S1.** The S1 definition is read from `fact_what_is_left`; the two consequences used here,
   `R >= 8 r` and `R >= 2 h^2/(G M)`, are **derived** in section 6, not quoted.
9. **J-seq.** The step from the pointwise sandwich to sup, inf, liminf, limsup of sequences is in
   `c2-m1-a1` section 4 and is not repeated here.

## 1. Statement

Setting. Planar or spatial, masses `m_i, m_j, m_k > 0`, `G > 0`. The inner pair is `{i, j}`, the far
body `k`. Jacobi variables: `q = x_j - x_i`, `r = |q|`, `Y = x_k - (m_i x_i + m_j x_j)/M_p`,
`R = |Y|`, `M_p = m_i + m_j`, `M = M_p + m_k`, `n = m_i m_j/M_p`, `f = m_k M_p/M`,
`alpha = m_j/M_p`, `beta = m_i/M_p` (so `alpha + beta = 1`), `B = G m_k M_p`. The pair energy is
`E_pair = (n/2)|q'|^2 - G m_i m_j/r`, and the margin at a turn is `u = E_pair - E`.

Hypothesis (T). `t_n -> infinity` are apocentre turns of the far body (`R' = 0`, `R'' <= 0`) with
`R_n >= 8 r_n`. No collision, so `Y` is analytic. Beyond `S1` (section 6) this holds automatically.

> **Theorem (sandwich).** For every `n`:
>
>     (275/686) B  <=  u_n R_n  <=  (345/343) B,       275/686 > 0.4008,  345/343 < 1.0059.
>
> **Corollary.** No true far-apocentre sequence has `u_n <= 0`. If the pair changes between turns,
> `B_n = G m_k M_p` takes at most three values, and `(275/686) B_min/R_n <= u_n <= (345/343) B_max/R_n`.

The upper side needs only `R' = 0` and `R >= 8 r`; the lower side also needs `R'' <= 0`. The
sandwich is an inequality between `u_n` and `B/R_n`, not an equivalence at one state (that is
`m2-turn-margin-formula` section 5).

## 2. The shape of the proof

1. Exact formula at a turn: `u = w - motion + tide`, `w = B/R`, `motion = (f/2)|Y'|^2 >= 0`.
2. Exact tide: `tide/w = beta/t_i + alpha/t_j - 1`, bounded to `[-1/512, 1/196]` by elementary
   algebra (section 3, part B). **No Taylor remainder.**
3. At an apocentre the radial projection of `a_tide` is bounded, giving `motion <= w/2 + 5w/512`
   (section 3, part C). **No mean value inequality, no spectral theorem.**
4. Add: `u >= (1/2 - 5/512 - 1/512) w = (125/256) w` and `u <= (1 + 1/196) w = (197/196) w`. Since
   `125/256 > 275/686` and `197/196 < 345/343`, the stated sandwich follows.

Chem names: `the_margin_is_kepler_term_minus_motion_plus_tide`,
`the_tide_is_the_reciprocal_sum_minus_one`, `the_tide_is_at_least_minus_one_over_five_hundred_twelve`,
`the_tide_is_at_most_one_over_one_ninety_six`, `the_radial_push_is_the_exact_projection`,
`the_projection_sum_is_at_most_five_over_two_hundred_fifty_six`,
`at_an_apocentre_the_motion_is_at_most_a_half_plus_five_over_five_hundred_twelfth_of_w`,
`the_margin_is_at_least_one_hundred_twenty_five_over_two_hundred_fifty_six_of_w`,
`the_margin_is_at_most_one_hundred_ninety_seven_over_one_ninety_six_of_w`,
`the_sandwich_follows_from_the_exact_bounds`.

## 3. The steps, by hand

### 3.1 The Jacobi split (A)

The kinetic energy of the three bodies in the centre frame is `(1/2) n |q'|^2 + (1/2) f |Y'|^2`. This
is the polynomial identity, per coordinate,

    M M_p (m_i v_i^2 + m_j v_j^2 + m_k v_k^2)
      = M_p (m_i v_i + m_j v_j + m_k v_k)^2 + m_i m_j M (v_j - v_i)^2 + m_k (M_p v_k - m_i v_i - m_j v_j)^2.

The first term is zero in the centre frame. **Checked for all masses and velocities:**
`kinetic_energy_splits_in_jacobi_variables`. The potential is
`-G m_i m_j/r - G m_k m_i/d_i - G m_k m_j/d_j` with `d_i = |Y + alpha q|`, `d_j = |Y - beta q|`
(positions `x_i = c - alpha q`, `x_j = c + beta q`, `x_k = c + Y`). So
`E = E_pair + (f/2)|Y'|^2 - G m_k m_i/d_i - G m_k m_j/d_j`. Put
`tide = G m_k (m_i/d_i + m_j/d_j - M_p/R)`. Then `u = B/R - motion + tide`. **Checked from these
definitions:** `the_margin_is_kepler_term_minus_motion_plus_tide`. This is the Jacobi split
`H = H_pair + H_outer`, read as a margin. At `R' = 0` the motion term is `f h^2/(2 R^2)` (J-rad); the
program checks the algebra `at_a_turn_the_motion_is_the_spin_over_R_squared`.

### 3.2 The exact tide (B) — no Taylor remainder

Put `t_i = d_i/R`, `t_j = d_j/R`, `x = r/R`, `mu = Y.q/(R r)`. From the definitions of `tide`, `w`,
`B`, `t_i`, `t_j`:

    tide / w = beta / t_i + alpha / t_j - 1.                                     (B1)

**Checked:** `the_tide_is_the_reciprocal_sum_minus_one`. This is the whole tide; there is no
remainder term, because the pair distances are used exactly, not expanded.

The distance law (J-geom) is `t_i^2 = 1 + 2 alpha x mu + alpha^2 x^2` and
`t_j^2 = 1 - 2 beta x mu + beta^2 x^2`. With `Z = alpha beta x^2` and `alpha + beta = 1`,

    beta t_i^2 + alpha t_j^2 = 1 + Z.                                            (B2)

**Checked:** `the_distance_weights_add_to_one_plus_alpha_beta_r_over_R_squared`. From J-tri,
`t_i, t_j` lie in `[1 - x, 1 + x]`, and `x <= 1/8`, so `7/8 <= t_i, t_j <= 9/8`; **checked:**
`each_distance_is_within_one_pair_radius_of_R`.

*Lower bound.* On `[7/8, 9/8]`, `1/t >= (3 - t^2)/2`, because `1/t - (3 - t^2)/2 = (t - 1)^2 (t + 2)/(2t) >= 0`.
**Checked:** `one_over_a_distance_is_at_least_three_minus_its_square_over_two` and
`the_reciprocal_sum_is_at_least_three_minus_its_square_over_two`. Summing the two, with (B2),

    beta/t_i + alpha/t_j >= (3 - (beta t_i^2 + alpha t_j^2))/2 = 1 - Z/2.       (B3)

**Checked:** `the_reciprocal_sum_is_at_least_one_minus_half_the_quadratic_term` (resting on the two
`1/t` bounds and the mass identity (B2) as a named fact). With (B1):

    tide / w >= -Z/2.                                                            (B4)

**Checked:** `the_tide_is_at_least_minus_half_the_quadratic_term`. Now `Z = alpha beta x^2 <= 1/256`
(`alpha beta <= 1/4` from `alpha + beta = 1`, `x <= 1/8`); **checked:**
`the_quadratic_term_is_at_most_one_over_two_hundred_fifty_six`. Hence

    tide / w >= -1/512.                                                          (B5)

**Checked:** `the_tide_is_at_least_minus_one_over_five_hundred_twelve`.

*Upper bound.* Since `t_i >= S_i = 1 + alpha x mu > 0` (J-geom) and `t_j >= S_j = 1 - beta x mu > 0`,
`1/t_i <= 1/S_i` and `1/t_j <= 1/S_j`; with (B1),

    tide / w <= beta/S_i + alpha/S_j - 1.                                        (B6)

**Checked:** `the_reciprocal_sum_is_at_most_the_quadratic_form`. And exactly,

    beta/S_i + alpha/S_j - 1 = Z mu^2/(S_i S_j),                                 (B7)

**checked:** `the_reciprocal_sum_upper_identity`. Since `|mu| <= 1` and `S_i, S_j >= 1 - x`,

    Z mu^2/(S_i S_j) <= Z/(1 - x)^2.                                             (B8)

**Checked:** `the_quadratic_form_is_at_most_the_quadratic_term_over_y_squared`. And
`Z/(1 - x)^2 <= (1/256)(64/49) = 1/196` (`x <= 1/8`); **checked:**
`the_quadratic_term_over_y_squared_is_at_most_one_over_one_ninety_six`. Chaining (B6) to (B8),

    tide / w <= 1/196 < 2/343.                                                   (B9)

**Checked:** `the_tide_is_at_most_one_over_one_ninety_six` and
`the_upper_tide_bound_is_less_than_two_over_three_forty_three`.

### 3.3 The radial push (C) — no mean value inequality, no spectral theorem

Newton's law gives (algebra checked in `c2-m1-a1`'s `the_pair_force_cancels_in_the_outer_acceleration`,
re-derived here as `the_pair_force_cancels_in_the_outer_acceleration`)

    Y'' = -G M (beta F(D1) + alpha F(D2)),   D1 = Y + alpha q,   D2 = Y - beta q,   F(z) = z/|z|^3.

Since `beta + alpha = 1`, `a_tide = Y'' + G M F(Y) = -G M [beta (F(D1) - F(Y)) + alpha (F(D2) - F(Y))]`.
Projecting on `Yhat = Y/R`, and using `F(D1) = D1/|D1|^3`, `Yhat.Y = R`, `Yhat.q = r mu = x R mu`:

    Yhat . a_tide = -(G M / R^2) Sigma,   Sigma = beta (1 + alpha x mu)/t_i^3 + alpha (1 - beta x mu)/t_j^3 - 1.
                                                                                 (C1)

**Checked (given the projection identity as a J-eq input):** `the_radial_push_is_the_exact_projection`.
No derivative of `F` beyond `F` itself is taken; the second derivative (K6's third derivative of
`1/|z|`) and the spectral theorem are both gone.

*The reciprocal-square bound.* For `-1/8 <= s <= 1/8` and `1 + s > 0`,

    1/(1 + s)^2 <= 1 - 2 s + 5 s^2,   since (1 - 2s + 5s^2)(1 + s)^2 - 1 = 2 s^2 (1 + 4 s) + 5 s^4 >= 0.
                                                                                 (C2)

**Checked:** `the_reciprocal_square_is_at_most_its_quadratic_bound`. From `t_i >= S_i > 0`,

    S_i/t_i^3 <= 1/S_i^2,   S_j/t_j^3 <= 1/S_j^2;                                (C3)

**checked:** `each_push_term_is_at_most_one_over_its_reciprocal_square`. And with `S_i = 1 + alpha x mu`
(`|alpha x mu| <= 1/8`), (C2) gives

    1/S_i^2 <= 1 - 2 alpha x mu + 5 (alpha x mu)^2,   1/S_j^2 <= 1 + 2 beta x mu + 5 (beta x mu)^2;
                                                                                 (C4)

**checked:** `one_over_S_is_at_most_its_quadratic_bound` and `one_over_Sj_is_at_most_its_quadratic_bound`.
Chaining (C1) to (C4),

    Sigma <= beta (1 - 2 alpha x mu + 5 (alpha x mu)^2) + alpha (1 + 2 beta x mu + 5 (beta x mu)^2) - 1
          = 5 alpha beta x^2 mu^2 = 5 Z mu^2.                                    (C5)

**Checked:** `the_projection_sum_is_at_most_the_quadratic_expansion` and
`the_quadratic_expansion_is_five_times_the_quadratic_term`. As `Z <= 1/256` and `|mu| <= 1`,

    Sigma <= 5/256.                                                              (C6)

**Checked:** `the_projection_sum_is_at_most_five_over_two_hundred_fifty_six`. Hence

    Yhat . a_tide >= -(G M / R^2)(5/256).                                        (C7)

**Checked:** `the_projection_is_at_least_minus_five_over_two_hundred_fifty_six_of_gm_over_rsq`.

*At an apocentre* (J-rad): `R R'' = |Y'|^2 + Y.Y''` and `Y.Y'' = -G M/R + Y.a_tide`, with
`Y.a_tide = R (Yhat.a_tide) >= -(G M/R)(5/256)` by (C7). So `R'' <= 0` gives

    |Y'|^2 <= (G M/R)(1 + 5/256),   motion = (f/2)|Y'|^2 <= w/2 + 5 w/512.       (C8)

**Checked:** `at_an_apocentre_the_motion_is_at_most_a_half_plus_five_over_five_hundred_twelfth_of_w`.

### 3.4 The sandwich (D)

`u = w - motion + tide` with (C8) and (B5) gives `u >= (1/2 - 5/512 - 1/512) w = (125/256) w`;
**checked:** `the_margin_is_at_least_one_hundred_twenty_five_over_two_hundred_fifty_six_of_w`. With
`motion >= 0` and (B9) it gives `u <= (1 + 1/196) w = (197/196) w`; **checked:**
`the_margin_is_at_most_one_hundred_ninety_seven_over_one_ninety_six_of_w`. Since `125/256 > 275/686`
and `197/196 < 345/343` (**checked:** `the_constants_are_what_the_md_says`), the stated sandwich
follows; **checked:** `the_sandwich_follows_from_the_exact_bounds`, and the two sides restated as
`at_every_far_apocentre_the_margin_is_at_least_275_over_686_of_B_over_R` and
`at_every_far_turn_the_margin_is_at_most_345_over_343_of_B_over_R`.

If one wants K6's better constant `2325/4802`, the older second-derivative route works, but it needs
Legendre and Banach, both recalled and not read. Nothing here depends on it
(`the_superseded_constant_is_larger_but_the_new_one_is_positive`).

## 4. No true far-apocentre sequence has `u_n <= 0` (E)

The lower side gives `u_n >= (275/686) B/R_n > 0`, as `B, R_n > 0`. **Checked:**
`no_true_far_apocentre_sequence_has_a_margin_at_or_below_zero`. So no sequence of far apocentre turns
of one pair ever reaches a margin at or below zero: K6's Theorem N, at the constant `275/686`.

When the pair changes between turns, `B_n = G m_k M_p` takes at most three values (the three choices
of pair). With `B_min <= B_n <= B_max`, the sandwich gives `(275/686) B_min/R_n <= u_n <=
(345/343) B_max/R_n`. **Checked:** `the_sandwich_holds_with_the_extreme_pair_constants`. This is the
form node M2 needs; it is the extension `c2-m1-a1` section 1 records but does not claim.

## 5. What the sandwich is for (orientation only)

With `E < 0` and infinitely many far apocentres of one pair, the sandwich says: **M1 holds (the
margin does not go to zero) iff the far body's distance is bounded.** This is `c2-m1-a1`'s lemma, and
it feeds `m2-turn-margin-formula`'s conversion of margin into diameter. The margin itself is not
proved here; the open input is `sup_n R_n < infinity` (nodes R and O, and `c2-m1-a4`, `c2-m1-a5`).
This leaf claims only the sandwich and the R-sandwich. It is H-agnostic: any masses, planar or
spatial, equal or unequal inner masses; the polar band is not used.

## 6. The R-sandwich of m2, derived rather than quoted (F)

`m2-turn-margin-formula` join 3 quotes `R >= 8 r` and `R >= 2 h^2/(G M)` at every turn beyond S1
from `fact_what_is_left` through docstrings. Here they are derived. Neither follows from the energy
split alone: `R >= 8 r` is the far-body condition of the section S1, and `R >= 2 h^2/(G M)` needs the
spin bound. What is derived here is the S1 chain itself, not a docstring.

Section S1 of `fact_what_is_left` (read) defines `S1 = max(8 rho, 2 C/K)`, with `K = G M`,
`C = 6 K rho + jm^2`, `rho` a bound on the pair radius (`r <= rho`), and `jm^2` a bound on the far
body's spin squared `j^2 = h^2` (`the_spin_of_the_far_body_is_bounded`). A far turn beyond S1 has
`R >= S1`. Then:

* **`R >= 8 r`.** `R >= S1 >= 8 rho >= 8 r`, as `rho >= r`. **Checked:**
  `beyond_S1_the_far_distance_is_at_least_eight_pair_radii`.
* **`R >= 2 h^2/(G M)`.** `R >= S1 >= 2 C/K >= 2 jm^2/K >= 2 h^2/(G M)`, as `C >= jm^2 >= h^2`.
  **Checked:** `beyond_S1_the_far_distance_is_at_least_twice_the_spin_squared_over_G_M`.

A self-contained cross-check, needing no S1. At an apocentre the radial split reads
`R'' = h^2/R^3 - g` with `g` the pull toward the pair, and the pull bound of `fact_what_is_left`
gives `g <= G M/R^2 + 6 G M rho/R^3` for `R >= 8 rho`. So `R'' <= 0` gives
`h^2 <= G M R + 6 G M rho <= (7/4) G M R`, that is `R >= (4/7) h^2/(G M)`. **Checked:**
`the_apocentre_condition_alone_gives_the_weaker_spin_bound`. The constant is weaker than `2`; the
factor `2` in the S1 route is slack, not sharp.

With the spin bound, the motion term is at most a quarter of `w`: `motion = f h^2/(2 R^2) <=
f G M/(4 R) = w/4`. Then `u >= (1 - 1/4 - 1/512) w = (383/512) w > 0.74 w`. **Checked:**
`with_the_spin_bound_the_margin_is_at_least_1021_over_1372_of_B_over_R` and
`the_m2_constant_is_what_the_md_says`. This is the `(S)` of `m2-turn-margin-formula`, now resting on
the derived R-sandwich instead of the quoted one.

## 7. Checks

```
uv run chemlean three_bodies/leaves/b4-m1-margin-a1-turn-sandwich-jacobi-split.chem.py
  -> three_bodies/leaves/b4-m1-margin-a1-turn-sandwich-jacobi-split.chem.py: ok (45 theorems; resting 38 on assumptions)

uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-a1-turn-sandwich-jacobi-split.chem.py
  -> three_bodies/leaves/b4-m1-margin-a1-turn-sandwich-jacobi-split.chem.py: ok (45 theorems; resting 38 on assumptions)
     (no sorry is listed: the program is sorry-free)
```

The `38 on assumptions` are the `given` hypotheses of the computation, each derived by hand in
section 3 (J-link) or read from `fact_what_is_left` (J-S1). `--evidence` shows every theorem resting
on nothing but its own numbers, or on named givens; no theorem is vacuous. Full checks (ruff,
pytest, `--sorries` on `general_theorem.chem.py`) belong to the final judge and were not run.

## 8. Summary of what is shown and what is not

* **Shown (checked by chemlean, for every case):** A to G. The Jacobi split (kinetic identity,
  marginal formula, pair-force cancellation), the **exact** tide and its bounds `[-1/512, 1/196]`,
  the exact radial projection of the outer acceleration and its bound `Sigma <= 5/256`, the
  apocentre motion bound `motion <= w/2 + 5w/512`, the two sides of the sandwich, the positivity of
  the margin at every far apocentre, the extreme-pair-constant form, and the two R-sandwich bounds
  from S1.
* **Sorries (0):** the two textbook calculus `sorry`s of the earlier versions —
  `taylor_second_order_remainder` and `mean_value_inequality_for_a_vector` — are **removed**,
  replaced by the elementary algebra of sections 3.2 and 3.3. K6's third-derivative `sorry` and
  c2-m1-a1's spectral-theorem `sorry` were already gone; the constant `2325/4802` is superseded by
  `275/686`.
* **Hand joins:** J-def, J-eq, J-rad, J-geom, J-tri, J-frame, J-link, J-S1, J-seq.
* **Not shown:** M1 itself; `sup_n R_n < infinity` (nodes R and O); that any rational start is in
  M1; the isosceles/polar-band positive instances (subtree H, owned elsewhere). This leaf does not
  depend on H.
