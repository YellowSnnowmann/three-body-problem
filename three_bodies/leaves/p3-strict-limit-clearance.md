# P3 strict limit clearance: the floor on the tail when rho_inf > d

Status: **proved-conditional** (adversarially checked: the bound-pair
(`e < 1` for all `t >= T0`) assumption was hidden and is now part of H_conv). The tail arithmetic is checked in
`p3-strict-limit-clearance.totum.py`. It rests on three named hypotheses
that are not shown here (the `sorry`s of that file).

## Joins made by reading (no program checks these)

1. The inner pair has osculating Kepler elements for its relative
   two-body problem, with total mass `m_i + m_j`. At every time
   `r = a(1-e^2)/(1 + e cos f)` with `a > 0`, `0 <= e < 1`.
2. That the `g`, `R` and `r` of step 4 are `|x_k - x_i|` (or
   `|x_k - x_j|`), `|x_k - c|` and `|x_i - x_j|` at one moment, where `c`
   is the centre of mass of the pair. The vector step itself,
   `|x_k - x_i| >= R - r` and `|x_k - x_j| >= R - r`, is checked
   (`the_vector_triangle_inequality_for_the_far_gap`).
3. The three hypotheses H_conv, H_R, H_prefix of section 2. Since 2026-12-17 H_R is a call to
   part (a) of [p1-zero-speed-iff-gap-zero](p1-zero-speed-iff-gap-zero.md) (a crossing with
   `g = 0` at a level `S >= S0` gives no inward crossing of `S0`; a named sorry there, a tree
   step of P1). Read (J-HR): `t_c` is the outward crossing with `g = 0` that P2 certifies for
   this departure, taken at a level `R(t_c) >= S0` with `S0 >= d + 2 a_hi` (P1 md section 5: any
   level of the final ascent will do); part (a) is used only through items 1 and 2 of P1 md
   section 3 at this crossing (`R` strictly increases after it), which need `v*` and its
   uniqueness at `t_c`'s data (note 16 sections 1 to 4) and not NOHIT, which enters only through
   note 16 section 6; so `R(t) >= R(t_c) >= S0` for all `t >= t_c`.
4. The input data are rational enclosures. That a program computes them
   with outward rounding is not checked.

## Sources and read status

* Notes 101 and 103 (`three_bodies/notes/`): only the first page was
  read (103 at most; 101 not confirmed). Nothing rests on either note. The proof below is
  self-contained.
* `p1-certified-prefix.md` and its chem file: **read.** Used as the
  source of H_prefix. Note that p1 itself has status **gap** (its CERT
  completeness is a sketch), so H_prefix is a hypothesis, not a result.
* `LEAF_B.md`, node P3: **read.**
* No literature.

## 1. The statement as given is ill-posed in four places

1. **"p3-limit-binary-exists with explicit constants"** is not a result
   in this repository. No file of that name exists. The lemma cannot be
   proved without it. It is the real content of P3 (see section 4). It
   is taken here as a named hypothesis.
2. **"T_tail depends only on the certified crossing enclosure, d and
   rho_inf - d."** The true `rho_inf` is not known, only an enclosure.
   `T_tail` must depend on a rational lower bound `delta <= rho_inf - d`
   with `delta > 0`. If the enclosure of `rho_inf` straddles `d`, no
   `delta` exists and the lemma gives nothing. That is the equality
   case, which belongs to P2.
3. **"Every periapse of the inner pair after T_tail."** The floor is on
   the distance `r(t)` at every time, not only at periapses. Section 3
   shows the distance is bounded below by the osculating periapse at
   every time, so no separate treatment of periapses is needed.
4. **"The other two distances exceed R - r_max >= d after S0."** This
   needs `S0 >= d + 2 a_hi`, not just `S0 >= d`, and it needs `R(t) >= S0`
   for all later times. Growth of `R` is not automatic. It is H_R.
   Also `|x_k - x_i| >= R - r`, with `r < 2a` strict.

## 2. The corrected statement

**Hypotheses.** Let `t_c` be the crossing time. Let `rho(t) = a(t)(1 - e(t))`
be the osculating periapse of the inner pair.

* **H_conv.** There are rationals `rho_inf`, `a_hi`, `K >= 0`, `T0 >= t_c` such
  that for all `t >= T0` the inner pair is bound (`a(t) > 0`, `0 <= e(t) < 1`;
  this is part of the hypothesis, since a third body can unbind the pair and
  the Kepler formula of join 1 then fails), and
  `a(t) <= a_hi` and `|rho(t) - rho_inf| <= K / t` for all `t >= T0`.
  (Any explicit decreasing rate `eps(t) -> 0` works. `K/t` is the
  example whose `T_tail` has a closed form.) This is
  p3-limit-binary-exists with constants.
* **H_R.** `R(t) >= S0` for all `t >= t_c`, with `S0 >= d + 2 a_hi`.
* **H_prefix.** The floor `min gap > d` on `[0, T_tail]` is certified by
  `p1-certified-prefix`.

**Data.** Rational `d > 0` and `delta` with `0 < delta <= rho_inf - d`.

**Claim.** Put `T_tail = max(T0, 2K/delta)`. Then for all `t >= T_tail`
1. `r(t) >= d + delta/2 > d` (inner pair),
2. the other two distances are `> d`,

and so with H_prefix every gap exceeds `d` on `[0, infinity)`.

## 3. Proof

**Step 1 (checked).** For the osculating orbit at time `t`,
`r (1 + e cos f) = a(1 - e^2)` and `cos f <= 1`. So
`r(1+e) >= r(1 + e cos f) = a(1-e)(1+e)`. Hence `r(t) >= rho(t)`.
This holds at every `t`, because the osculating orbit passes through
the true position. It is the exact fact that replaces any averaging.
Theorem `a_kepler_distance_is_at_least_its_osculating_periapse`.

**Step 2 (checked).** For `t >= 2K/delta`, `K/t <= delta/2`. Theorem
`the_tail_time_for_a_rate_K_over_t_is_two_K_over_delta`.

**Step 3 (checked).** For `t >= T_tail`, H_conv and step 2 give
`rho(t) >= rho_inf - K/t >= rho_inf - delta/2 >= d + delta/2`, using
`rho_inf - d >= delta`. Theorem
`the_osculating_periapse_clears_the_midway_level`. With step 1 this is
claim 1.

**Step 4 (checked, with one hand join).** For `t >= t_c`, body `k` is at
distance `R(t) >= S0` from `c`. Each pair member lies within `r` of
`c`, so `|x_k - x_i| >= R - r` (theorem
`the_vector_triangle_inequality_for_the_far_gap`; join 2 names the
sizes), and `r < 2a <= 2 a_hi`. So
`|x_k - x_i| >= R - r > S0 - 2 a_hi >= d`. Theorem
`the_far_body_is_at_least_d_from_each_member_once_R_exceeds_d_plus_twice_a`.
`r < 2a` uses `e < 1` (theorem
`a_kepler_distance_is_at_most_twice_the_semimajor_axis`).

**Step 5.** Join the three ranges: `[0, T_tail]` by H_prefix, and
`[T_tail, infinity)` by steps 3 and 4. The minimum of the two levels is
`> d` (theorem `the_levels_chain_into_one_floor_after_the_tail_time`).
Note the tail time `T_tail >= t_c` since `T0 >= t_c`. QED.

## 4. What remains (the sorries)

`--sorries` lists three (four before 2026-12-16). They are:

1. `the_osculating_elements_converge_with_explicit_rate` (H_conv).
   **This is P3's real content.** The escaping body perturbs the pair
   by a tidal force of size about `m r / R^3`. If `R(t)` grows
   like `t^(2/3)` (parabolic escape), the force is `O(t^-2)` and is
   integrable, so `a(t)` and `e(t)` converge, with a tail
   `O(1/t)` for `rho(t)`. That is a plausible hand route. It is not
   shown here. It needs a lower bound on `R(t)` growth first, which is
   H_R. The two hypotheses depend on each other.
2. `the_far_body_stays_beyond_S0_after_the_crossing` (H_R). Since 2026-12-17 a call to part (a)
   of p1-zero-speed-iff-gap-zero; `--sorries` lists that program's step (line 59) here.
3. `the_finite_interval_from_the_crossing_to_the_tail_time`. Is
   `p1-certified-prefix`.

`the_vector_triangle_inequality_for_the_far_gap` was a textbook `sorry`.
It is now checked, for every place in space and all masses above 0:
the triangle inequality `|a| >= |a + b| - |b|`, `|k a| = k |a|` for
`k > 0`, and `x_i - c = (x_i - x_j) m_j / (m_i + m_j)`, so
`|x_i - c| = m_j r / (m_i + m_j) <= r`, and the same for `x_j`.

**Do the inputs reach `T_tail`?** `T_tail` is a computable rational once
`K`, `T0`, `delta` are given as rationals. It depends on the crossing
enclosure only through those constants.

## 5. What is not claimed

* No claim for `rho_inf <= d`. For `rho_inf < d` the orbit hits `d`
  eventually, which is a separate and easier search. For `rho_inf = d`
  see P2 and the periapse equality case.
* No claim that H_conv holds for any given start. A float run would be
  only a guess.
* The "textbook bound" that the escaping body cannot hit a member once
  `R >= S0` is step 4, and is exact, but it needs `S0 >= d + 2 a_hi`
  and `e < 1`.
