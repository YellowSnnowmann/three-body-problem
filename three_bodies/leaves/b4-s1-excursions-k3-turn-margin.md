# b4-s1-excursions-k3-turn-margin: both K3 directions, with the kink gap closed

Group s1-excursions, residual `s1-excursions-r34` ("K3 margin"). Program:
`b4-s1-excursions-k3-turn-margin.chem.py` (`uv run chemlean FILE` says
`ok (6 theorems; resting 6 on assumptions)`; `--sorries` lists none). This reproves the two directions
of K3 (`r2-g4-ledger-K3-margin-from-diameter-bound`) from the Jacobi split, and replaces the
smooth-fixed-pair turn convention by **local maxima of `R_max` beyond the strict-pair section**, so a
maximum of `R_max` that sits on a change of the nearest pair (a kink) is covered. H enters only as the
explicitly quantified uniform safe-prefix diameter interface, never as a proved hypothesis. No pair
floor is used.

**Status: proved-conditional.** Both directions are proved: a uniform safe-prefix diameter bound
gives `u >= 104 B_min/(441 D_max)` at every far turn, and RETURN together with `u >= u_*` bounds every
turn radius and hence the diameter. The two open inputs are the named interfaces **H** and **RETURN**;
neither is proved here. The vector steps (F1), (F2), the radial equation (K), the kink lemma and the
join "R is largest at a turn" are hand proofs below; the program checks only the arithmetic on
numbers. Nothing here is strict-closed: no second agent has checked it, H and RETURN are unproved
interfaces, and the safe-prefix definition is a join.

This leaf supersedes the K3 content of `r2-g4-ledger-K3-margin-from-diameter-bound.md`, whose join 3
left the kink case to M2 and whose hypothesis was written as "every trip turns" without saying
whether a trip is bounded in time or in value; section 5 removes the kink case beyond `S1`, and
section 8 fixes the reading. The two agree where both speak.

## 1. Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `r2-g4-ledger-K3-margin-from-diameter-bound.md` (all) | read in full. Directions A and B are re-derived here; its section 5 (per-prefix) is kept. |
| `CORE-c5-s2tail.md`, section 2B (lines 73 to 107) | read. Names the kink case and the reduction of (Sw). |
| `c5-s2tail-B5-what-is-left-of-the-margin-core.md` (all) | read in full. Its section 3 (no kinks beyond `S1`) is reused; I did not re-run its program. |
| `m2-turn-margin-formula.md` (all) | read in full. Only the split (F) is used. Its tide bound T2 is not needed. |
| `LEAF_B.md` (nodes R and M, the paragraph "R and M together") | read |
| `the_end_state.chem.py` (head, lines 1 to 75: STAY, `staying_is_the_margin_at_every_turn`) | read |
| `c1-a2-...md` (head, J-def and START(S)) | read. It fixes the same smooth-turn convention this leaf replaces. |
| Textbook mechanics (Jacobi coordinates, Cauchy-Schwarz, Lagrange, the Hessian of `1/|x|`) | not read in a text. Derived in section 3 and 4 below. |

Joins that no program checks:

1. **J-def.** "Safe prefix" is as `LEAF_B.md` and H use it: a time interval `[0, T]` on which the
   orbit is admitted (NOHIT holds). It is not re-derived. It is used only as: H gives one number
   `D_max` with diameter `<= D_max` on every safe prefix, and every turn time lies in a safe prefix.
2. **J-split.** The Jacobi split (F1), the radial equation at a turn (K) and the distance bounds
   (F2), (F4). Hand proofs in sections 3 and 4. The program checks the arithmetic on numbers, not the
   vectors.
3. **J-kink.** Beyond `S1` the nearest pair is strict and locally constant, so `R_max` is smooth there
   and a local maximum of `R_max` beyond `S1` is a smooth local maximum of the fixed nearest pair.
   Hand proof in section 5. This is the correction to K3 join 3.
4. **J-turn.** On an excursion beyond `S1` the value of `R_max` is largest at a turn, and RETURN says
   every such excursion ends in a turn. This is K3 join 4, quoted from `the_end_state.chem.py` and
   corrected to `R_max`. Not proved in the program.
5. **J-flow.** The orbit is analytic (NOHIT), so `R_max` is `C^2` wherever it is smooth, and
   `diam`, `g` and `R_max` are continuous.
6. **Float evidence only** (K3's): 200000 random draws gave `u R / B >= 0.498` at an outer
   `R'' = 0`. The proved constant is `104/441 = 0.2358`, so the proof is not tight. The float run is
   not part of the proof.

H itself is not proved here; nothing here depends on how H is proved.

## 2. Setting and definitions

`G = 1` (otherwise put `G` in every `B`). Masses `m1, m2, m3 > 0`, `E = -e < 0`, `NOHIT(x, d)`: every
gap is `>= d > 0` on the orbit, so the motion is smooth and analytic. `P = m1 m2 + m1 m3 + m2 m3`.

For a nearest pair `{i, j}` at a time, far body `k`:

    M_p = m_i + m_j,  n = m_i m_j / M_p,  f = m_k M_p / M,  B_k = m_k M_p,  M = m1 + m2 + m3,
    alpha = m_j / M_p,  beta = m_i / M_p,  q = x_j - x_i,  r = |q|,
    Y = x_k - (m_i x_i + m_j x_j)/M_p,  R = |Y|,
    d_i = |Y + alpha q|,  d_j = |Y - beta q|,  u = E_pair - E.

`B_min = min_k B_k`, `B_max = max_k B_k` over the three choices of far body and nearest pair, so
`B_min <= B_k <= B_max` always. No pair-change assumption is made: every estimate is pointwise in
time and uses `B_min`, `B_max` only.

For each pair `{a, b}` with third body `c`, `R_ab(t) = |x_c(t) - c_ab(t)|` is the distance from `c` to
the centre `c_ab` of the pair. Define

    R_max(t) = max over the three pairs of R_ab(t).

`g(t)` is the least of the three distances, `diam(t)` the largest.

**Excursion.** A maximal open interval on which `R_max > S1`. Its ends (if finite) have
`R_max = S1`; at `t = 0` the left end may be `0`.

**Turn (corrected).** A time that is a **local maximum of `R_max`** with `R_max >= S1`. This replaces
K3's "a local maximum of `R` for a fixed pair". Section 5 shows the two agree beyond `S1`, so the
switch kinks that K3 excluded are included here. `R_n`, `u_n` are the values of `R_max`, `u` at turn `n`.

**H (the interface).** There is `D_max < infinity` with `diam(t) <= D_max` on every safe prefix, i.e.
for all `t >= 0`. A bound that depends on the prefix is weaker; section 8 says why H must be uniform.

**RETURN.** Every excursion beyond `S1` ends in a turn, so on every excursion the value of `R_max` is
attained at an interior turn.

## 3. Pointwise facts (hand, all times)

**(F1) Jacobi split.** In the centre frame the kinetic energy is `(n/2)|q'|^2 + (f/2)|Y'|^2`, so

    E = E_pair + (f/2)|Y'|^2 - m_k (m_i/d_i + m_j/d_j),
    u = m_k (m_i/d_i + m_j/d_j) - (f/2)|Y'|^2.                                (U)

**(F2) Distances.** The pair centre `c` lies on the segment `[x_i, x_j]`, so `x_k - x_i = Y + alpha q`
with `|alpha q| <= r`, and likewise for `j`. Hence, as long as `R > r`,

    R - r <= d_i, d_j <= R + r.

**(F3) The nearest gap obeys `r <= P/e`.** This is m0-confinement-bound part (a), sharp form:
`U >= e` and `U <= P/g` give `g e <= P` for the smallest gap `g`. The pair is a nearest pair, so
`r = g`.

**(F4) `R_max <= diam`.** `c` is on the segment `[x_i, x_j]`, and the distance from a point to a point
of a segment is at most the larger of its distances to the ends. So each `R_ab <= max(d_ac, d_bc) <= diam`,
and `R_max <= diam`.

**(F5) Upper bound on `u` everywhere.** In (U) drop the term `-(f/2)|Y'|^2 <= 0` and use (F2):
`u <= m_k M_p/(R - r) = B_k/(R - r)`, for `R > r`.

## 4. The radial equation at a turn (hand)

The pair is isolated from `k` in its own motion, so `c'' = -F_k/M_p`, where `F_k` is the force on `k`.
Then `Y'' = x_k'' - c'' = F_k (1/m_k + 1/M_p) = F_k / f`, with

    F_k = -m_k [ m_i (Y + alpha q)/d_i^3 + m_j (Y - beta q)/d_j^3 ].

From `R^2 = Y.Y` we get `R'^2 + R R'' = |Y'|^2 + Y.Y''`. At a turn `R' = 0`, so `Y'` is perpendicular
to `Y`, `h = |Y x Y'| = R|Y'|`, and

    R'' = h^2/R^3 + Yhat.Y'' ,   so   f R'' = f h^2/R^3 + Yhat.F_k.

Now `|Yhat.(Y + alpha q)| <= d_i`, so by Cauchy-Schwarz each term of `-Yhat.F_k` is at most
`m_k m_i/d_i^2`. By (F2), `-Yhat.F_k <= m_k M_p/(R - r)^2 = B_k/(R - r)^2`. A turn has `R'' <= 0`, so

    f h^2 / R^3 <= B_k/(R - r)^2,   hence   (f/2)|Y'|^2 = f h^2/(2R^2) <= B_k R / (2 (R - r)^2).   (K)

## 5. No kinks beyond S1 (the correction to K3)

K3 defined a turn as a smooth local maximum of `R` for one fixed pair, and left a maximum of `R_max`
that sits on a change of the nearest pair to M2 (its join 3). Beyond `S1` no such maximum exists. This
is what lets pair changes in at all.

**Lemma 5.1.** At a time with `R_max >= S1 = 8 P/e`, the nearest pair is strict.

Proof. Let `{i, j}` be a nearest pair, so `R_ij = R_max >= S1`. Its gap is `r = g <= P/e` (F3), so
`r <= P/e <= S1/8 <= R_max/8 = R_ij/8`. The other two gaps are at least `R_ij - r >= 7 R_ij/8 > r` by
the reverse triangle inequality (the third body is at distance `R_ij` from the pair centre, which is
inside the segment, so its distance to an end is at least `R_ij - r`). Hence `{i, j}` is the strict
nearest pair. Program: `beyond_the_section_the_nearest_pair_is_strict` checks `r <= R/8` and
`R - r > r` on numbers. QED.

**Corollary 5.2.** The far set `F = {t : R_max(t) >= S1}` is closed, and on its interior the nearest
pair is locally constant, so `R_max` equals the `R` of one fixed pair and is smooth (analytic) there.
Hence a local maximum of `R_max` with `R_max > S1` is a smooth local maximum of the fixed nearest
pair: `R' = 0` and `R'' <= 0` for that pair. So the corrected turn of section 2 carries K3's smooth
analysis, and no switch kink remains beyond `S1`.

Proof. Gaps and `R_max` are continuous (J-flow), so the two strict inequalities of Lemma 5.1 hold on a
neighbourhood, and the nearest pair is locally constant. On that neighbourhood `R_max = R_ij` for the
fixed pair, which is smooth because the motion is analytic and `R_ij > 0` (J-flow). At a local maximum
of the smooth `R_max`, `R' = 0` and `R'' <= 0`. QED.

The order of the three gaps can still swap at a time where two gaps are equal and `R_max < S1`; such a
time is a compact-phase switch and is not a turn of this leaf, exactly as in K3.

## 6. Direction A: a diameter bound gives a margin

**Claim A.** Let `S1 = 8P/e`. At every turn with `R >= S1`, for every choice of nearest pair and far
body,

    u >= 104 B_k / (441 R) >= 104 B_min / (441 R).

If in addition `R <= D_max`, then `u >= u_* := 104 B_min / (441 D_max) > 0`.

Proof. By (F3), `r <= P/e = S1/8 <= R/8`, so `R >= 8r > r` and (F2) applies. Three steps.

1. **Potential.** By (F2), `d_i, d_j <= R + r <= 9R/8`, so `m_k(m_i/d_i + m_j/d_j) >= 8 B_k/(9R)`.
2. **Kinetic.** By (K) and `R - r >= 7R/8`: `R/(R - r)^2 <= 64/(49 R)`, so
   `(f/2)|Y'|^2 <= 32 B_k/(49 R)`.
3. By (U), `u >= (8/9 - 32/49) B_k/R = (392 - 288)/441 B_k/R = 104 B_k/(441 R)`.

Then `B_k >= B_min` and, by (F4), `R <= D_max`. QED.

Program: `a_far_turn_keeps_a_fixed_part_of_B_over_R` (steps 1 to 3 on numbers) and
`a_diameter_bound_gives_the_common_margin`.

**Per-trip constants.** Trip `n` turns at `R_n >= S1` with `R_n <= D_max`, so `u_n >= 104 B_min/(441 R_n)
>= u_*`. The bound on `R_n` alone gives `u_n`; it is used at the turn times only. Turns with
`R < S1` are inside the section and are not turns of this statement.

## 7. Direction B: a common margin gives a diameter bound

**Claim B.** Suppose RETURN: every excursion beyond `S1` ends in a turn, and each turn has `u_n >= u_*
> 0`. Then `R_n <= P/e + B_max/u_*` at every turn. Let

    S = max( S1, R_max(0), P/e + B_max/u_* ).

Then `R_max(t) <= S` for all `t`, and `diam(t) <= S + P/e` for all `t`.

Proof. By (F5) at the turn `n`, `u_* <= u_n <= B_k/(R_n - r_n)` if `R_n > r_n`, so
`R_n - r_n <= B_max/u_*`. If `R_n <= r_n` the same bound is trivial. With (F3), `r_n <= P/e`, so
`R_n <= P/e + B_max/u_*`. Program: `a_common_margin_bounds_every_turn_radius`.

On an excursion beyond `S1` the largest `R_max` is at a turn (J-turn), so `R_max <= P/e + B_max/u_*`
there; off the excursions `R_max <= S1`; and at `t = 0` the value `R_max(0)` covers a first excursion
that may not start beyond `S1`. So `R_max <= S` at all times. Now for the nearest pair at time `t`,
`d_ij = g <= P/e` and `d_ik, d_jk <= R_max + g` by the triangle inequality (F2). So all three are
`<= S + P/e`. Program: `a_radius_bound_gives_a_diameter_bound`. QED.

Note that Claim B needs RETURN (not the stronger "STAY" of `the_end_state.chem.py`, which is itself
Lagrange stability, a diameter bound, and would be circular): without "every excursion turns" a final
outward leg is allowed, and then `u` is never evaluated on it. This is why `LEAF_B.md` says `R` and
`M` together, not `M` alone, are equivalent to a bounded diameter.

## 8. The two directions, and what "per safe prefix" means

On the domain `E < 0`, NOHIT, positive masses, RETURN, and no pair-change assumption:

    sup over safe prefixes of diam < infinity   <=>   (RETURN and inf over turns beyond S1 of u_n > 0).

Claim A gives `(=>)` with `u_* = 104 B_min/(441 D_max)`; the reverse implication (bounded prefix
diameters give H) is immediate. Claim B gives `(<=)` with `diam <= S + P/e`, which is a uniform bound
on every safe prefix, hence H. Both directions are pointwise in time, apart from J-kink (section 5)
and J-turn (join 4). The pair-change question (M2) is not touched; section 5 only removes the kinks
beyond `S1`.

**What a per-prefix bound gives.** If the diameter on `[0, T_n]` is at most `D(T_n)`, where `T_n` is
the turn time of trip `n`, then `u_n >= 104 B_min / (441 D(T_n))`. That is a per-trip constant. It
stays bounded away from 0 exactly when `sup D(T_n) < infinity`, by Claim B. So

* a bound `D(T)` for each prefix, with no uniform control in `T`, gives `u_n > 0` for each `n` and
  nothing more; it cannot give `u_*`. Orbits of type O, with turn radii tending to infinity, have a
  finite `D(T)` for each `T` and `u_n` tending to 0, and by Claim B no `u_*` exists for them.
* H must therefore be read as a bound uniform over all safe prefixes. A per-trip bound is not H.

This fixes the implication in `LEAF_B.md`: M1.MARGIN_COMMON follows from H (with `D_max` from H),
given `S1 = 8P/e` as a section size, J-kink and J-turn. H is the one hypothesis; R is covered by
Claim B in the other direction.

## 9. Corrections to the task wording

1. The pair floor `r >= s^2/(2 kappa)` is **not used**. The lower bound on `u` needs only an upper
   bound on `r` (F3 gives `r <= P/e`), because the potential lower bound uses `d_i, d_j <= R + r` and
   the kinetic upper bound uses `d_i, d_j >= R - r`. A floor on `r` never enters. The floor serves S,
   not K3.
2. "The energy gap `E_pair - E >= j` at each turn" is the margin `u_n` itself. Used as an input it is
   circular for Claim A. It is correct as the hypothesis of Claim B (`j = u_*`), and that is where it
   appears.
3. The condition `R >= 8r` at the turn is not free. It holds at turns beyond `S1 = 8P/e` only. For a
   turn inside the section no margin is claimed (`u` there can be negative, since the far body is not
   far).
4. "No assumption on pair changes" is met for the corrected turn (a local maximum of `R_max` beyond
   `S1`), by Lemma 5.1 and Corollary 5.2. K3's smooth-fixed-pair turn left a maximum of the
   nearest-pair `R` at a switch to M2; beyond `S1` there is none.
5. The diameter bound is on "every safe prefix", so the safe-prefix definition from `LEAF_B.md` is
   needed (join 1). A bound for only the turn radii `R_n` would do for Claim A, since only `R_n <= D_max`
   is used.

## 10. What is not shown

* **H.** Nothing here proves a diameter bound.
* **RETURN.** Nothing here proves that every excursion ends in a turn (only that if it does, the
  radius is bounded).
* The definition of safe prefix is not re-derived (join 1).
* J-turn and the smooth-turn convention (join 3 of K3) are not proved in the program; J-turn is quoted
  from `the_end_state.chem.py`, and the smooth-turn convention is replaced by section 5, whose scalar
  content the program checks.
* The vector steps (F1), (F2), sections 3 and 4 are hand proofs. The program checks only arithmetic, on
  numbers.
* The float run is evidence for the constant only, not part of the proof.
* No second agent has checked this leaf, so it is not strict-closed.

## 11. Check

```sh
uv run chemlean three_bodies/leaves/b4-s1-excursions-k3-turn-margin.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-k3-turn-margin.chem.py
```

Both report `ok (6 theorems; resting 6 on assumptions)`; `--sorries` lists none. The six theorems are
`a_far_turn_keeps_a_fixed_part_of_B_over_R`, `a_diameter_bound_gives_the_common_margin`,
`a_common_margin_bounds_every_turn_radius`, `a_radius_bound_gives_a_diameter_bound`,
`beyond_the_section_the_nearest_pair_is_strict`, and `the_two_directions_up_to_the_interfaces`.
`general_theorem.chem.py` was not touched.
