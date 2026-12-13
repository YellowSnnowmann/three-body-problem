# Lemma f3-allpart-fails-at-any-central-config (node F3)

Status: **proved-conditional**, on the hand joins J1 to J4 below. No `sorry`.
Nothing is left open in the statement. It is **true, and stronger than asked**.

**Joins made by reading (no program checks them):**

- J1. Homothetic motion. If the start is a central configuration (CP) and the motion is radial, then
  x_i(t) = c + (rho(t)/rho0)(y_i - c) solves the equations. Reason: a_i(y) = -L0 (y_i - c) with
  L0 > 0, and a_i scales as rho^-2. The ODE step is read.
- J2. Euler's homogeneity: sum m_i (y_i - c) . a_i(y) = -U(y). With sum m_i |y_i - c|^2 = M this gives
  L0 M = U(y). Read.
- J3. The triangle inequality for the three vectors that make a_i - a_j (section 3). Read.
- J4. `all_part` computes exactly the inequality of section 1. By reading its code
  (`three_bodies/for_ever_parting.chem.py`, lines 92 to 117). The algebra after that is checked.

**Sources.**

- `three_bodies/for_ever_parting.chem.py` (`all_part`): read.
- `three_bodies/fact_zero_push.chem.py` (rho, u, W; M rho^2 = sum m_i |x_i|^2, rho' = u, E = 0 gives
  u^2 <= 2W): read, header only. `fact_zero_all_part.chem.py`: header only.
- `three_bodies/leaves/f3-lagrange-test-gap.md` (equal sides, any masses): read. This note contains it.
- Marchal and Saari (1976), Saari and Hulkower (1981): **not read**, not used. Nothing rests on them.
- The Euler quintic is **not needed**. The proof is the same for every CP, collinear or not.

Checked by `uv run chemlean three_bodies/leaves/f3-allpart-fails-at-any-central-config.chem.py`:
9 theorems, ok, 4 of them on stated `given` assumptions. `--sorries` lists none.

## 0. The claim, corrected and strengthened

For every CP of three positive masses, with E = 0 and radial (homothetic) outward motion, **all three**
pairs fail `all_part`, not just one. For each pair k

    w_k^2 r_k  <=  (1/2) G [ (m_i + m_j) + m_l (r_k/r_a)^2 + m_l (r_k/r_b)^2 ].

So the left side of the test is at most **half** of the right side, for every masses and every CP.
The factor 1/2 is sharp: it is attained exactly by the outer pair of every Euler (collinear) CP.
The Lagrange CP gives M/(2(M + m_l)), which is below 1/2 and tends to 1/2 as m_l/M tends to 0 (equal masses: 3/8, as in `f3-lagrange-test-gap`). It is not bounded by 3/8 for all masses.

The wording "for some pair" in the task is true but weaker. Nobody needs the explicit function of
c_ij: the inequality is stated through the distances r_k = c_k rho directly, and no list of the c_ij
(and so no quintic) is needed.

## 1. What `all_part` asks of a pair

For the pair k = (i, j), third body l, the other two pairs a = (i, l), b = (j, l). With
s_k = r_k' > 0 and w = s/2, the code asks s > w + G[(m_i+m_j)/(w r) + m_l/(w_a r_a) + m_l/(w_b r_b)].
That is w > G[...]. Multiply by w_k r_k > 0:

    w_k^2 r_k  >  G [ (m_i + m_j) + m_l (w_k r_k)/(w_a r_a) + m_l (w_k r_k)/(w_b r_b) ].    (T)

Checked: `all_part_pair_test_is_the_same_as_w2r_above_G_times_loss`. (J4 is that the code means this.)
The test passes only if (T) holds for all three pairs. The lemma shows (T) holds for none.

## 2. The motion

Let the CP be y_i, with centre c and sum m_i |y_i - c|^2 = M (so rho = 1 at y). CP means
a_i(y) = -L0 (y_i - c), L0 > 0 the same for all i. By J1 the radial motion has
rho'' = -L0/rho^2. Let U0 = U(y) > 0 (the pull, U = G sum m_i m_j / r_ij). J2: U0 = L0 M.

Energy: E = (M/2) rho'^2 - U0/rho. E = 0 gives **rho'^2 rho = 2 L0**.
Checked: `energy_zero_gives_rho_prime_squared_rho_equals_2_L0`.

For pair k, r_k = c_k rho (c_k the distance in y). So r_k' = c_k rho', r_k'' = -c_k L0/rho^2, and

    r_k'' r_k^2 = -c_k^3 L0,       r_k'^2 r_k = 2 c_k^3 L0.

Checked: `pair_distance_follows_the_same_law`. Hence, with w_k = r_k'/2,

    w_k^2 r_k  =  (1/2) r_k^2 (-r_k'').                                                    (1)

Checked: `zero_energy_and_pull_give_w2r_equals_half_r2_times_minus_r2prime`.

Also w_k r_k = c_k^2 rho rho'/2, so (w_k r_k)/(w_a r_a) = c_k^2/c_a^2 = (r_k/r_a)^2.
Checked: `with_homothetic_scaling_the_ratios_are_ratios_of_squared_distances`. So (T) reads

    w_k^2 r_k  >  G r_k^2 [ (m_i+m_j)/r_k^2 + m_l/r_a^2 + m_l/r_b^2 ]  =:  G A_k.         (T')

## 3. The pull bound

By Newton, with x_ij = x_i - x_j,

    a_i - a_j = -G (m_i + m_j) x_ij / r_k^3  +  G m_l (x_l - x_i)/r_a^3  -  G m_l (x_l - x_j)/r_b^3.

Three vectors. Their norms are G(m_i+m_j)/r_k^2, G m_l/r_a^2, G m_l/r_b^2. By the triangle
inequality (J3): |a_i - a_j| <= G A_k / r_k^2.

On the other hand the motion is homothetic, so a_i - a_j = rho'' (y_i - y_j) as vectors (J1), and
|a_i - a_j| = |rho''| c_k = |r_k''| = -r_k''. So

    r_k^2 (-r_k'')  <=  G A_k.                                                              (2)

## 4. The conclusion

From (1) and (2): w_k^2 r_k = (1/2) r_k^2 (-r_k'') <= G A_k / 2 < G A_k, as A_k > 0. This contradicts
(T') for every k. Checked: `a_pull_below_the_sum_of_its_parts_fails_the_test_by_a_factor_two`.
So `all_part` returns `None` on every state of every such orbit. QED, on J1 to J4.

Nothing used rho' > 0 except that r_k' > 0, so that the code gets past its first check. If it did
not, `all_part` also returns `None`, so the conclusion is the same.

## 5. Sharpness (when is the factor 1/2 reached?)

Equality in (2) needs the three vectors to point the same way.

- Lagrange CP: they are not parallel. Strict. Ratio M/(2(M + m_l)).
- Euler CP, outer pair (third body l in the middle): the mutual pull and the two pulls of l on the
  ends all point inward, so the three vectors are parallel and equal. **Ratio exactly 1/2.**
- Euler CP, a pair that contains the middle body: l is at one end, and its pulls on the two
  bodies point the same way, so the two l-vectors in a_i - a_j point opposite ways. Strict.

An exact instance, for **all masses at once**: bodies at -1, 0, 1 with masses m, mu, m (a CP for any
m, mu > 0 by symmetry, kappa = G (mu + m/4)). With kappa as the pull, w_k^2 r_k = d_k^3 kappa / 2:

- outer pair (d = 2): left 4 kappa = 4 mu + m, right 2 m + 8 mu. Left is exactly **half** the right.
- inner pair (d = 1): left kappa/2, right (m + mu) + m (1/4 + 1). Fails strictly.

Checked, in m and mu free: `euler_symmetric_the_outer_pair_has_ratio_exactly_one_half`,
`euler_symmetric_an_inner_pair_fails_strictly`,
`euler_symmetric_two_inner_pairs_are_alike_and_all_three_fail`.

**Float evidence only (not proof):** 37252 random asymmetric collinear CPs (masses 1e-3 to 1e3,
distance ratio 1e-2 to 1e2, middle mass solved from the CP condition). The largest ratio of the
two sides of (T) over all pairs was 0.5000000000 (to 2e-12). No pass. The script was a throwaway
and is not kept.

## 6. What it says for F3, and what it does not

- It says that at a CP with E = 0 the strict test fails with room: left <= right/2. Any state whose
  shape is close enough to a CP and whose motion is close to homothetic still fails, by continuity of
  each side in (r, r'), because the margin is a factor 2, not an edge.
  **That step is not shown here**, and the closeness is a hypothesis. It needs the CP-structure
  result (shape tends to a CP) of node F3, which is `f3-cp-structure` and **not** this lemma.
  Named sorry-level statement for the join: `near_cp_fails_all_part`: if the shape is within eps of a
  CP, and the velocities are within eps of the homothetic ones, then the pair test (T') fails, for eps small (depends on masses). Easy by continuity,
  but written down by hand only.
- It does **not** say that every completely parabolic orbit tends to a CP. That is the content of the
  two papers that were not read.
- No counterexample exists: there is no mass choice and no CP for which `all_part` passes. So no new
  certifiable family from this route. The new certificate type that the LEAF_B note asks for is
  still needed for F3.
- The lemma is about the instantaneous strict test only. A weaker test with a factor 1/2 in front
  of the loss (that is, w > (G/2) A / (w r)) would be exactly marginal at the outer pair of every
  Euler CP. So even halving the loss term would not make a test that passes there. A loss
  factor strictly below 1/2 would let the outer pair of an Euler CP pass, but such a test is not
  proved sound here, and it was not tried.

## 7. Remaining

- J1 to J3 are classical and were not machine-checked. J3 (triangle inequality) could be given to
  chemlean in coordinates; it was not, to keep the file small.
- `near_cp_fails_all_part`, a continuity statement, written down by hand only.
