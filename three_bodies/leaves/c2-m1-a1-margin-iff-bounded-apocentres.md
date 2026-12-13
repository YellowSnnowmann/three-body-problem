# c2-m1-a1: the margin is bounded below iff the apocentres are bounded

Serves core problem c2-m1, strategy A. Program:
`c2-m1-a1-margin-iff-bounded-apocentres.chem.py` (run `uv run chemlean FILE` and `--sorries`).

**Status: proved-conditional.** The program checks the algebra and arithmetic. The three textbook calculus facts
are named `sorry`s, and the glue listed under J-link below is by hand (re-derived and re-read by an adversarial
review, not by a program) (Taylor remainder, mean value inequality, spectral theorem for a symmetric
matrix). Hand proofs of these are in section 3. The statement is true with the constants below. It is
a little different from the one posed: see section 1.

## Joins by reading, and sources

| Source | Status |
| --- | --- |
| `r2-g4-ledger-K6-...md` and `.chem.py` (Theorem S, Corollary E, sections 2, 3) | read in full. Its three sorries are discharged or removed here. |
| `m2-turn-margin-formula.md` sections 1 and 2 (formula F, bound T1) | read. Re-derived in section 3 of this file, not just quoted. |
| `LEAF_B.md` (u, turns, nodes M, R) | read. |
| `ROUND2.md`, `README.md` | not re-read for this leaf. Only the task text names their results. |
| Legendre generating function, `abs(P_k) <= 1`, Banach's diagonal-norm fact | **not used.** They were K6's third sorry. Section 3 shows they are not needed. |
| Hessian of `1/abs(z)`, Taylor's formula, mean value inequality, spectral theorem | textbook, recalled, not read. |
| GMPS (fixed-binary oscillatory orbits), Chazy classes, Sitnikov | **quoted, not read.** Named in the task. Section 6 uses them only as orientation. Nothing rests on them. |

Joins that no program checks:

1. **J-def.** The turn, `u`, `R`, `r`, `B` are those of K6 and `LEAF_B.md`. A turn is an
   **apocentre** of the far body: `R' = 0` and `R'' <= 0`. The program takes the Newton law only
   through the algebra of K2.
2. **J-rad.** At `R' = 0`, `R R'' = abs(Y')^2 + Y . Y''`. Differentiate `R^2 = Y . Y` twice.
3. **J-tri.** `abs(Y + s q) >= R - abs(s) r` (triangle inequality), and `1/z^3` falls as `z` grows.
4. **J-seq.** The step from the sandwich at each turn to sup, inf, liminf, limsup of sequences
   (section 4, by hand).
5. **J-time.** The step from turns to the whole orbit (section 5, by hand).
6. **J-val.** The five stored K6 turns in the last theorem are K6's enclosure midpoints, not re-run.
7. The float run of section 7 is evidence, not proof.
8. **J-link.** In the program, several inputs to later theorems are `given` hypotheses, not derived in it:
   the Taylor remainders `e1, e2` obey `abs(e1) <= alpha^2 r^2 K`, `abs(e2) <= beta^2 r^2 K` (from
   `g'' = q^T Hess q <= 2 r^2 K` on the segment, with the Hessian formula `(3 z z^T - abs(z)^2 I)/abs(z)^5`
   recalled, not checked); `tide = B (beta e1 + alpha e2)`; the bounds on `abs(F(D1)-F(Y))`, `abs(F(D2)-F(Y))`;
   `abs(a_tide) <= G M (beta d1 + alpha d2)`; and the rewrites `T1 y^3 <= w alpha beta x^2` and
   `P y^3 <= 2 w alpha beta x` (K = 1/(R y)^3, x = r/R, y = 1 - rho x). Section 3 derives each by hand. The
   final sandwich theorem also takes `motion <= w/2 + P`, `P <= 32w/343`, `tide >= -2w/343` as givens.
9. **J-frame.** `E` and `E_pair` are taken in the centre-of-mass frame (zero total momentum), which K1 needs.

## 1. Statement, and what changes from the task text

Setting. Planar or spatial, masses `m_1, m_2, m_3 > 0`, `G > 0`. The inner pair is `{i, j}` and the far body
is `k`. Jacobi variables: `q = x_j - x_i`, `r = abs(q)`, `Y = x_k - (m_i x_i + m_j x_j)/M_p`, `R = abs(Y)`,
`M_p = m_i + m_j`, `M = M_p + m_k`, `f = m_k M_p / M`, `B = G m_k M_p`. The pair `{i, j}` is the same at every
turn `n >= n0`, so **`B` is one fixed positive number**. `E_pair = (1/2) n abs(q')^2 - G m_i m_j / r`, with
`n = m_i m_j / M_p`. The margin at a turn is `u = E_pair - E`.

Hypothesis (T). Apocentre turns `t_n -> infinity` (`n >= n0`), with `R_n >= 8 r_n` (`R_n >= max(S1, 8 r_n)`
as posed). No collision, so `Y` is analytic.

> **Theorem (sandwich).** For every `n >= n0`:
>
>     (275/686) B  <=  u_n R_n  <=  (345/343) B,       275/686 > 0.4008,  345/343 < 1.0059.
>
> **Lemma c2-m1-a1.**
> (i) `(exists m > 0, for all n >= n0: u_n >= m)` iff `sup_n R_n < infinity`.
> Quantitatively `u_n >= m` gives `R_n <= (345/343) B/m`, and `R_n <= S` gives `u_n >= (275/686) B/S`.
> (ii) `liminf u_n = 0` iff `limsup R_n = infinity`. More: `u_n -> 0` iff `R_n -> infinity`.

Remarks on the posing.

* **The constant.** K6 had `2325/4802 > 0.484` for the lower side. Here it is `275/686 > 0.4008`, because
  the third-derivative bound is replaced by a first-derivative bound (section 3). The lemma needs only that the
  constant is positive. The upper constant `345/343` is K6's.
* **`E < 0`, `NOHIT(d)`, `S1` are not used** by the proof, except that `NOHIT` keeps `Y` smooth and
  `r_n > 0`. The sandwich holds for any energy. They matter only for the existence of the turns (hypothesis T).
* **"For all n" in (i)** means `n >= n0`. Finitely many earlier turns do not change (i), as long as each has
  `u > 0` (this is what a common margin on every turn presumes). The sandwich does not cover them.
* **What the lemma does not say.** It is vacuous if the turns stop. A last outward leg (node R) has no
  apocentre. The upper side `u <= (345/343) B/R` still holds at every time with `R >= 8 r` (the proof uses only
  `motion >= 0`), so on a last leg `u` is at most of order `B/R`. The lower side needs `R'' <= 0`.
* **Same pair is only used for `B`.** If the pair changes between turns, `B_n = G m_k M_p` takes at most three
  values. The same proof gives `0 < c B_min <= u_n R_n <= C B_max`, so (i) and (ii) hold word for word.
  This is an extension, not claimed in the task. It is the form needed for node M2.

## 2. The shape of the proof

1. Exact formula at a turn: `u = w - motion + tide`, `w = B/R`, `motion = (f/2) abs(Y')^2 >= 0`.
2. `abs(tide) <= (2/343) w` when `R >= 8 r`. (T1.)
3. `motion <= w/2 + P` at an apocentre, `P <= (32/343) w`.
4. Add: upper side `u <= w + (2/343) w`. Lower side `u >= (1/2 - 32/343 - 2/343) w = (275/686) w`.
5. Read the sandwich off as inequalities between sequences (section 4).

Chem names: `the_margin_is_kepler_term_minus_motion_plus_tide`, `tide_bound_T1`,
`outer_acceleration_bound_from_the_first_derivative`,
`at_every_far_apocentre_the_margin_is_at_least_275_over_686_of_B_over_R`,
`at_every_far_turn_the_margin_is_at_most_345_over_343_of_B_over_R`.

## 3. The three sorries of K6, discharged

### 3.1 The Jacobi split of the energy (formula F)

The kinetic energy of the three bodies in the centre frame is
`(1/2) n abs(q')^2 + (1/2) f abs(Y')^2`. This is the polynomial identity, per coordinate,

    M M_p (m1 v1^2 + m2 v2^2 + m3 v3^2)
      = M_p (m1 v1 + m2 v2 + m3 v3)^2 + m1 m2 M (v2 - v1)^2 + m3 (M_p v3 - m1 v1 - m2 v2)^2.

The first term is zero in the centre frame. **Checked for all masses and velocities:**
`kinetic_energy_splits_in_jacobi_variables`. The potential is `-G m_i m_j / r - G m_k m_i / d_i - G m_k m_j / d_j`
with `d_i = abs(Y + alpha q)`, `d_j = abs(Y - beta q)`, `alpha = m_j / M_p`, `beta = m_i / M_p`. (Positions:
`x_i = c - alpha q`, `x_j = c + beta q`.) So `E = E_pair + (f/2) abs(Y')^2 - G m_k m_i / d_i - G m_k m_j / d_j`.
Put `tide = G m_k (m_i/d_i + m_j/d_j - M_p/R)`. Then `u = E_pair - E = B/R - motion + tide`.
**Checked from these definitions:** `the_margin_is_kepler_term_minus_motion_plus_tide`.
At `R' = 0` the motion term is `f h^2 / (2 R^2)`, as in K6, but `motion >= 0` is all that is used here.
This closes the sorry `jacobi_split`. It never needed more than algebra.

### 3.2 The tide bound T1

Let `g(t) = 1/abs(Y + t q)`. Then `1/d_i = g(alpha)`, `1/d_j = g(-beta)`, `1/R = g(0)`, and since
`beta + alpha = 1`:

    tide = B [ beta (g(alpha) - g(0) - alpha g'(0)) + alpha (g(-beta) - g(0) + beta g'(0)) ].

The first-order terms `beta alpha g'(0) - alpha beta g'(0)` cancel. So the tide is `B (beta e1 + alpha e2)` with
`e1, e2` the Taylor remainders.

*Hessian fact.* `Hess(1/abs(z)) = (3 z z^T - abs(z)^2 I)/abs(z)^5`. For a vector `v`, put `a = (z . v)^2` and
`Z = abs(z)^2 abs(v)^2`. Cauchy-Schwarz gives `0 <= a <= Z`, so `-Z <= 3a - Z <= 2Z`. So the quadratic form
has absolute value at most `2 abs(v)^2 / abs(z)^3`. **Checked:**
`hessian_quadratic_form_is_at_most_twice_the_scale`. The matrix is symmetric, so its operator norm is the sup
of its quadratic form on unit vectors (spectral theorem, sorry `symmetric_norm_is_sup_of_quadratic_form`). So
`norm(Hess) <= 2/abs(z)^3`.

*Segment.* For `abs(t) <= rho = max(alpha, beta)`, `abs(Y + t q) >= R - rho r > 0` (J-tri, needs `R > rho r`,
true as `R >= 8 r`). So `g'' = q^T Hess q <= 2 r^2 K` with `K = 1/(R - rho r)^3`.

*Taylor.* `g(t) - g(0) - t g'(0) = int_0^t (t - s) g''(s) ds`, absolute value at most `(t^2/2) 2 r^2 K = t^2 r^2 K`
(sorry `taylor_second_order_remainder`: the integral remainder, and `int_0^1 (1 - s) ds = 1/2`). So
`abs(e1) <= alpha^2 r^2 K`, `abs(e2) <= beta^2 r^2 K`, and

    abs(tide) <= B (beta alpha^2 + alpha beta^2) r^2 K = B alpha beta r^2 / (R - rho r)^3 = T1.

**Checked** (from the two calculus facts): `tide_bound_T1`. This closes the sorry `tide_bound_T1_of_m2`.
Far constants: `x = r/R <= 1/8`, `rho <= 1` give `1 - rho x >= 7/8`, and `alpha beta <= 1/4`. So
`T1 <= w (1/4)(1/64)(512/343) = (2/343) w`. **Checked:** `far_tide_is_at_most_2_over_343_of_w`.

### 3.3 The outer acceleration: no third derivative needed

K6 bounded `a_tide = Y'' + G M F(Y)`, `F(z) = z/abs(z)^3`, through the **second** derivative of `F`
(`6/abs(z)^4`, from `abs(P_3) <= 1` and Banach's diagonal-norm fact). That is the third derivative of `1/abs(z)`.
It is not needed. Newton's law gives (algebra checked in `the_pair_force_cancels_in_the_outer_acceleration`)

    Y'' = -G M (beta F(D1) + alpha F(D2)),   D1 = Y + alpha q,   D2 = Y - beta q.

Since `beta + alpha = 1`: `a_tide = -G M [beta (F(D1) - F(Y)) + alpha (F(D2) - F(Y))]`. Here no cancellation of
first-order terms is used. Now `DF = -Hess(1/abs(z))`, with norm at most `2/abs(z)^3` by 3.2. The mean value
inequality (sorry `mean_value_inequality_for_a_vector`: `F(Y + v) - F(Y) = int_0^1 DF(Y + s v) v ds`) gives
`abs(F(D1) - F(Y)) <= 2 alpha r K`, `abs(F(D2) - F(Y)) <= 2 beta r K`. Hence

    abs(a_tide) <= G M (beta 2 alpha r K + alpha 2 beta r K) = 4 G M alpha beta r K.

**Checked:** `outer_acceleration_bound_from_the_first_derivative`. The price is the size of the push `P`, not the sign.

At an apocentre (J-rad): `R R'' = abs(Y')^2 + Y . Y''`, and `Y . Y'' = -G M / R + Y . a_tide`. So `R'' <= 0` gives
`abs(Y')^2 <= G M/R + R abs(a_tide)`. Multiply by `f/2`, with `f G M = B`:
`motion <= w/2 + P`, `P = f R abs(a_tide)/2 <= 2 w alpha beta x / (1 - rho x)^3`. (Chem:
`at_an_apocentre_the_motion_is_at_most_half_the_kepler_term_plus_the_push`.) With `alpha beta <= 1/4`,
`x <= 1/8`, `y >= 7/8`: `P <= 2 (1/4)(1/8)(512/343) w = (32/343) w`. **Checked:**
`far_push_is_at_most_32_over_343_of_w`.

Sum, **checked:** `u >= w - w/2 - (32/343) w - (2/343) w = (275/686) w` (`at_every_far_apocentre_...`), and
`u <= w + (2/343) w = (345/343) w` (`at_every_far_turn_...`, needs only `motion >= 0`). The constants are
checked in `the_constants_are_what_the_md_says`.

If one wants K6's better constant `2325/4802`, the second-derivative route works too, but it needs
Legendre and Banach, both recalled and not read. Nothing here depends on it.

## 4. From the sandwich to the lemma (J-seq, by hand, and checked pointwise)

Put `c = 275/686`, `C = 345/343`. For `n >= n0`, `u_n R_n / B =: theta_n` lies in `[c, C]`. Pointwise, checked:

* `a_margin_bounds_the_turn_radius`: `u >= e > 0` gives `R <= C B / e`.
* `a_radius_bound_gives_a_margin`: `R <= S` gives `u >= c B / S`.
* `a_small_margin_forces_a_large_radius`: `0 < u <= e` gives `R >= c B / e`.
* `a_large_radius_forces_a_small_margin`: `R >= S` gives `u <= C B / S`.
* `the_margin_is_positive_at_a_far_apocentre`: `u R > 0`, so `u > 0`.

(i) If `u_n >= m > 0` for all `n >= n0`, then `R_n <= C B / m`: bounded. If `R_n <= S` for all `n >= n0`, then
`u_n >= c B / S > 0`: a common margin. The first direction uses `C B` only.

(ii) Suppose `limsup R_n = infinity`. Take `n_k` with `R_{n_k} -> infinity`. Then
`u_{n_k} <= C B / R_{n_k} -> 0`. Also `u_n > 0` for all `n`, so `liminf u_n = 0`. Conversely suppose
`liminf u_n = 0`. Take `n_k` with `u_{n_k} -> 0`, `u_{n_k} > 0`. Then `R_{n_k} >= c B / u_{n_k} -> infinity`. So
`limsup R_n = infinity`. The same argument along the whole sequence gives `u_n -> 0` iff `R_n -> infinity`. []

In one line: `u_n` and `B/R_n` are equal up to the factor `theta_n`, which stays in `[0.4008, 1.0059]`. No
analysis of the dynamics beyond the sandwich is used.

## 5. From turns to the whole orbit (J-time)

Let the turns be the **strict local maxima** of the continuous function `R(t)`, for `t >= t_{n0}`, indexed in
time. Between two successive strict local maxima `R` has no other local maximum. A continuous function on
`[t_n, t_{n+1}]` takes its sup at an endpoint or at an interior local maximum, so the sup is
`max(R_n, R_{n+1})`. Hence

    sup_{t >= t_{n0}} R(t) = sup_{n >= n0} R_n,     limsup_{t -> infinity} R(t) = limsup_n R_n.

So (i) says: a common margin on the turns iff the far body stays at bounded distance from the pair's centre.
This does not need `R >= 8 r` away from the turns. It is the form that matches the diameter remark of
`LEAF_B.md`. If apocentres are non-strict (a plateau of `R`), indexing them needs a convention and this
section is not claimed.

## 6. What the lemma is for (orientation only)

With `E < 0` and infinitely many far apocentres of one pair, (ii) says: **M1 holds (the margin does not go to
zero) iff the far body's distance is bounded**, i.e. the final motion is bounded in the sense of Chazy. If
`limsup R = infinity` while the pair stays bound and the orbit returns, the motion is oscillatory. Such
orbits with a fixed binary are the subject of the GMPS work named in the task (quoted, not read). Translating
their regime into `S1`, `turns`, `u_n` and `NOHIT(d)`, and the horseshoe step, are the next leaves of strategy A.
**Not done here.** This file does not claim that M1 fails or holds. It claims only the equivalence.

Equal inner masses: nothing in the sandwich uses `m_i != m_j`. (`alpha beta <= 1/4` is the worst case.)

## 7. Float evidence (not proof)

Python float run, 2 million random draws (masses `10^-2` to `10^2`, 2D and 3D, `R/r` from 8 to about 2500,
random inner and outer velocities with `Y . Y' = 0`). Kept the 1.10 million with `R'' <= 0` computed from the
exact forces. Energy `u = E_pair - E` computed directly from three-body positions and velocities in the centre
frame. Result: `u R / B` lay in `[0.4994, 1.0039]`, inside `[0.4009, 1.0058]`. The true lower edge looks near
`1/2`, so `275/686` is not sharp, which is fine for the lemma. A first draft of this run had a bug
(an aliased velocity array) that gave a false violation; it was fixed and the run above is the corrected one.
The run proves nothing. The script was not stored in the repo.

## 8. Summary of what is shown and what is not

* **Shown (checked by chemlean):** K1 to K7, sections 3 and 4, for all cases.
* **Sorries (3), textbook calculus:** `symmetric_norm_is_sup_of_quadratic_form`,
  `taylor_second_order_remainder`, `mean_value_inequality_for_a_vector`. Each has a hand proof above.
* **K6's sorries:** the Jacobi split is now checked algebra; T1 is shown from two calculus facts; the third
  derivative bound is removed. K6 and `m2-turn-margin-formula` themselves were not edited, and keep their
  own sorries.
* **Hand joins:** J-def, J-rad, J-tri, J-seq, J-time, J-val.
