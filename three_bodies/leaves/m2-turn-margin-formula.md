# m2-turn-margin-formula: the margin at a turn and the size R

Serves node M2 of `LEAF_B.md`. Kind: computation.

**Status: proved-conditional.** The Jacobi vector energy split is now checked, in totum's vector
language: the kinetic split, the position split, the exact squared-distance identities and the
Lagrange identity at a turn are program-checked. The tide bound T1 of section 2 is now checked too:
`taylor_bound` takes a reciprocal square root since totum's ADR 50, and the program has no sorry.
What is left are the joins by reading below. The task as worded has two faults, corrected in
section 5.

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `three_bodies/the_end_state.totum.py`, `staying_is_the_margin_at_every_turn` | read |
| `three_bodies/what_staying_rests_on.totum.py`, `at_a_turn_the_pair_keeps_back`, `a_pair_that_keeps_back_holds_the_third` | read |
| `three_bodies/leaves_a_and_c.totum.py`, `a_far_body_has_little_motion_at_a_turn` | read |
| `three_bodies/notes/41-b-matched-limits.md` section 1 (notation, `a`, `r < a`, `C`) | read, first 80 lines |
| `three_bodies/notes/37-b-transit.md` (tide expansion) | not read. Nothing here rests on it. The tide is derived afresh in section 2. |

Joins that no program checks:

1. The three-body energy splits in the centre frame as in section 1. The vector algebra of the split
   is checked (`the_kinetic_energy_splits_in_jacobi_variables`,
   `the_far_position_is_the_outer_position_plus_the_pair_offset`); naming the checked polynomial
   pieces as the physical `T`, `V`, `E_pair` is the join (hand, textbook).
2. The tide bound T1 is checked in scalar form: for `R`, `P`, `r` with `-R r <= P <= R r` and any
   `rho` with `0 < rho <= R - alpha r`, `rho <= R - beta r`
   (`one_over_the_distance_stays_near_its_tangent_on_the_segment`, then
   `the_tide_is_the_sum_of_the_two_remainders`). The join is the reading `R = |Y|`, `P = Y.q`,
   `r = |q|`, `1/d_i = 1/sqrt(R^2 + 2 alpha P + alpha^2 r^2)`,
   `1/d_j = 1/sqrt(R^2 - 2 beta P + beta^2 r^2)` (the checked squared-distance identities), and
   that the Taylor claims at `a = alpha` and at `a = beta` with `-P` are the four givens of the
   sum. `-R r <= P <= R r` is checked by Lagrange's identity for two vectors read as `Y`, `q`.
3. The hypotheses `R >= 8 r` and `R >= 2 h^2/(G M)` hold at every turn beyond S1. This is quoted from
   `fact_what_is_left` through the docstrings of `at_a_turn_the_pair_keeps_back` and
   `a_far_body_has_little_motion_at_a_turn`. It was not re-read there. Since 2026-12-18 it is shown
   in `m2-band-transfer.totum.py` (`the_turn_hypotheses_hold_at_every_turn_beyond_S1`, its join
   J-turn) from `fact_what_is_left`'s checked nearest-pair and far-spin bounds and its S1.
4. The program takes the section 3 numbers as `given`s. It checks only the linear steps. The
   numbers themselves, from `R >= 8 r`, `R >= 2 h^2/(G M)` and T1 at `rho = R - r`, are checked in
   `m2-band-transfer.totum.py` (`the_turn_hypotheses_give_the_sandwich`).

## 1. Setup and the exact formula

Far body k, pair {i, j}. Units are free: G is kept.

    M_p = m_i + m_j,   n = m_i m_j / M_p,   f = m_k M_p / M
    alpha = m_j / M_p,   beta = m_i / M_p      (alpha + beta = 1)
    q = x_j - x_i,   r = |q|,   Y = x_k - (m_i x_i + m_j x_j)/M_p,   R = |Y|
    h = |Y x Y'|  (spin per unit of f),   B_k = G m_k M_p

Then `x_k - x_i = Y + alpha q` and `x_k - x_j = Y - beta q`. Write d_i, d_j for their lengths.
In the centre frame the energy is exactly

    E = E_pair + (f/2)|Y'|^2 - G m_k m_i / d_i - G m_k m_j / d_j.

So, with u_k = E_pair - E,

    u_k = G m_k m_i / d_i + G m_k m_j / d_j - (f/2)|Y'|^2.

At a turn R' = 0, so `|Y'| = h/R` and the motion term is `f h^2 / (2 R^2)`. Split the pull as
`m_i/d_i + m_j/d_j = M_p (beta/d_i + alpha/d_j)`. This gives the **exact formula**

    u_k = B_k / R - f h^2 / (2 R^2) + tau,
    tau = B_k [ beta (1/d_i - 1/R) + alpha (1/d_j - 1/R) ].        (F)

This is an identity at every turn. `tau` is the tide (the remainder of the potential after the
Kepler term of Y). It is not an estimate. Chem: `jacobi_split`, proved from the checked vector
pieces:

- `the_kinetic_energy_splits_in_jacobi_variables`: the exact vector polynomial identity for the
  kinetic energy, `M M_p sum m_a |v_a|^2 = M_p |sum m_a v_a|^2 + m_i m_j M |v_j - v_i|^2
  + m_k |M_p v_k - m_i v_i - m_j v_j|^2`;
- `the_far_position_is_the_outer_position_plus_the_pair_offset`: `x_k - x_i = Y + alpha q` and
  `x_k - x_j = Y - beta q`, entry by entry;
- `the_squared_distance_to_i_expands_exactly` and `the_squared_distance_to_j_expands_exactly`:
  `|x_k - x_i|^2 = |Y|^2 + 2 alpha (Y.q) + alpha^2 |q|^2`, and the same with `-2 beta` and
  `beta^2` for `j`;
- `the_weighted_squared_distances_are_R_squared_plus_alpha_beta_r_squared`:
  `beta |x_k - x_i|^2 + alpha |x_k - x_j|^2 = |Y|^2 + alpha beta |q|^2`, the exact norm identity
  behind the first-order cancellation;
- `at_a_turn_the_squared_spin_is_R_squared_times_the_squared_speed`: Lagrange's identity and
  `Y.Y' = 0` give `|Y x Y'|^2 = |Y|^2 |Y'|^2`;
- `at_a_turn_the_motion_is_f_h_squared_over_two_R_squared` and
  `the_margin_is_the_kepler_term_minus_motion_plus_the_tide`: the scalar assembly of (F).

The last line, `jacobi_split`, joins these with the names of the physical energy pieces. That
naming is a join by reading, not a checked step.

## 2. The exact bound on the tide

Let `g(t) = 1/|Y + t q|`. Then `1/d_i = g(alpha)`, `1/d_j = g(-beta)`, `1/R = g(0)`. Now

    beta g(alpha) + alpha g(-beta) - g(0)
      = [beta g(alpha) + alpha g(-beta) - (beta + alpha) g(0)].

Taylor to order two with the integral remainder. The first-order terms are
`g'(0) q (beta alpha - alpha beta) = 0`. So only the second-order remainders stay:

    |remainder of g at t| <= (t^2 / 2) r^2 sup |Hess(1/|x|)| <= t^2 r^2 / (R - |t| r)^3,

since the Hessian of `1/|x|` is `(3 x x^T - |x|^2 I)/|x|^5` with eigenvalues `2/|x|^3` and
`-1/|x|^3`, and the segment stays at distance at least `R - |t| r` from the origin (needs
`|t| r < R`). Hence, with `rho = max(alpha, beta)`:

    |tau| <= B_k (beta alpha^2 + alpha beta^2) r^2 / (R - rho r)^3
           = B_k alpha beta r^2 / (R - rho r)^3
           = G m_k n r^2 / (R - rho r)^3                    (T1)
          <= B_k r^2 / (4 (R - r)^3).                       (T2)

(T1) uses `B_k alpha beta = G m_k n`. (T2) uses `alpha beta <= 1/4` and `rho <= 1`. This is the exact
bound. It is not compared with a "2 G m_k a^2/(R-a)^3"-type bound: the constants differ in mass units
(`G m_k n` against `G m_k`), so no ordering is claimed. We state T1 and T2 and do not use the factor 2. Chem: `tide_is_small` checks T1 (with `rho` for
`R - max(alpha, beta) r`, and for every smaller `rho` above 0). The second rate is bounded as here:
`g'' = (3 (P + t r^2)^2 - r^2 D) / D^(5/2)` with `(P + t r^2)^2 <= r^2 D` and `D >= rho^2`.
Float check (evidence, not proof): 200000 random draws with `R/r` in [8, 200], masses in [0.05, 5]:
the largest `|tau| / (T1 bound)` was 0.992, never above 1.

## 3. The numbers under the beyond-S1 hypotheses

Assume `R >= 8 r` and `R >= 2 h^2 / (G M)` (join 3).

- Motion: `f h^2 / (2 R^2) <= f G M / (4 R) = B_k / (4 R)`, since `f G M = G m_k M_p = B_k`. This is
  `a_far_body_has_little_motion_at_a_turn`. It is also `>= 0`.
- Tide: `R - r >= 7R/8`, `r^2 <= R^2/64`, so `(R - r)^3 >= 343 R^3 / 512` and by T2
  `|tau| <= B_k (1/64)(512/343) / (4 R) = (2/343) B_k / R <= 0.0059 B_k / R <= B_k / (100 R)`.

So with `w = B_k / R`:

    0.74 w <= (1 - 1/4 - 1/100) w <= u_k <= (1 + 1/100) w = 1.01 w.      (S)

Chem: `with_the_stated_hypotheses_u_is_between_two_multiples_of_the_kepler_term` (checked, resting on
the `given`s).

## 4. Margin and size are inter-convertible

Corollaries of (S) at one turn of a far body k.

- **Size gives margin.** `R <= 0.74 B_k / e` implies `u_k >= e`. So `R <= C_k(e) := 0.74 B_k / e`.
  Chem: `size_form_of_the_margin`, `a_size_bound_gives_the_margin`.
- **Margin gives size.** `u_k >= e` implies `R <= 1.01 B_k / e`. Chem: `the_sandwich_fixes_the_size_to_a_factor`.
- **One e for all far bodies.** Let `B = min_k B_k` and `Bmax = max_k B_k`. If `R <= S` at a turn
  (any k), then `u_k >= 0.74 B_k / S >= 0.74 B / S`. The stated `e = B / (4 S)` is below this, so it
  works: it is the same bound that `at_a_turn_the_pair_keeps_back` proves with the weaker constants
  (pulls `>= B_k/(2R)`, motion `<= B_k/(4R)`). Our (S) improves 1/4 to 0.74.
- **Margin gives diameter.** If `u_k >= e` at every turn, then `R <= 1.01 Bmax / e`, so `R` has a
  uniform bound across all far bodies. The diameter `D` obeys `R - r <= D <= R + r` (the far body is
  at distance between `R - r` and `R + r` from a pair end), so `R <= 8D/7` and `D <= 9R/8`. Hence
  `D <= 1.14 Bmax / e`.
- **Diameter gives margin.** If `D <= D0` at the turns, `R <= 8 D0 / 7`, and `e = 0.74 B (7/8) / D0
  = 0.64 B / D0` works. In particular `e = B / (4 S1)` with `S1 >= 8 D0 / 7`.

So M2 reduces, for all identities of the far body, to one diameter bound at the turns. The conversion
constants are `B = min_k B_k` (diameter to margin) and `Bmax = max_k B_k` (margin to diameter).

## 5. Corrections to the statement as given

1. **No "iff" for a fixed turn.** `u_k >= e` is not equivalent to `R <= C_k(e)` at a single state,
   because `u_k` also depends on `h` and `tau`. The truth is the sandwich (S): the two thresholds
   `0.74 B_k/e` and `1.01 B_k/e` differ by a factor 1.37. The "if and only if" in
   `staying_is_the_margin_at_every_turn` is about the existence of one `e` over all turns, and the
   sandwich proves it.
2. **The two constants differ.** Size to margin uses `min_k B_k`. Margin to size uses `max_k B_k`.
   Only if the three `B_k` are equal is one constant enough. "Inter-convertible with `min_k`" is
   true in one direction only.
3. **The tide bound.** The sharp bound is T1, with `alpha beta <= 1/4` (so `G m_k n <= B_k/4`). It needs `rho r < R`, which `R >= 8 r` gives.

## 6. Check against the existing theorems

- `at_a_turn_the_pair_keeps_back`: given the energy identity, motion `<= (sum of pulls)/(4R)`,
  `d_i, d_j <= 2R`, `R <= S`, it concludes `-E_pair <= -E - B/(4S)`, that is
  `E_pair >= E + B/(4S)`. Its hypotheses are weaker than ours (it never splits the tide), and
  (S) gives the same conclusion with a larger constant. Consistent. Its `B` is `_one + _two`,
  which is `G m_k M_p` for the far body k. The "least B of the three" is the `min_k B_k` here.
- `a_pair_that_keeps_back_holds_the_third`: from `-E_pair <= -E - e` and both distances `>= D`
  it concludes `e D <= B`. That is, `e * min(d_i, d_j) <= B_k`, so `min(d_i, d_j) <= B_k/e` with
  constant 1. Our sandwich gives only `R <= 1.01 B_k/e`, and `min(d_i, d_j) <= R + r <= 9R/8`, so
  `min(d_i, d_j) <= 1.14 B_k/e`. (An earlier draft of this file said ours gives the same constant,
  from `min(d_i, d_j) >= 7R/8`. That is a lower bound and the wrong direction.) So the existing
  theorem is sharper here, by direct use of the pulls, and ours is not needed for it. Both are
  consistent: neither contradicts the other. Ours is used only for `R` and `D`, in section 4.

## 7. What is left (smaller statements)

- `jacobi_split`: the exact energy split. Now checked through the vector lemmas of section 1; the
  naming of the physical pieces is the remaining join by reading.
- `tide_is_small`: checked. The function `(R^2 + 2 t (Y.q) + t^2 r^2)^(-1/2)` is a reciprocal
  square root; totum's `taylor_bound` takes it since ADR 50, with the help claims of each runner
  (`D >= rho^2`, `sqrt(D) >= rho`, `(P + t r^2)^2 <= r^2 D`, and two bounds on powers of
  `1/sqrt(D)`) shown inside. What is read is join 2 above.
- Join 3: that `R >= 8 r` and `R >= 2 h^2/(G M)` hold at each turn beyond S1. This is the content of
  `fact_what_is_left`, not re-proved here; since 2026-12-18 `m2-band-transfer` shows it from there
  (J-turn). M2 itself (carrying `D` across changes of pair) is not
  addressed: this lemma only turns margin into diameter and back.

The child has no sorry left. It is not closed until an independent reader checks the joins.

Check: `uv run totum three_bodies/leaves/m2-turn-margin-formula.totum.py` reports 19 theorems,
none on sorry, 13 on assumptions. It takes about 4.5 minutes, nearly all of it the Taylor bound.
