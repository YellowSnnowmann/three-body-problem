# Lemma f3-lagrange-test-gap (node F3)

Status: **proved-conditional**, on the hand joins J1 to J4 below. No `sorry`.

**Joins made by reading (no program checks them):**

- J1. The scaling solution. If the start is a central configuration, the three bodies keep that
  shape and only the size r(t) changes. The vector identity behind it is checked. The ODE step is read.
- J2. Enclosures are sound: the true value lies between `least` and `most`. So if the exact value
  fails a strict test, no enclosure of the orbit passes it.
- J3. What `all_part` and `leaves_a_loose_pair` compute. Read from their code, quoted below.
- J4. s -> 0 (calculus step, section 5).

**Sources.**

- `three_bodies/for_ever_parting.totum.py`: `all_part`, `leaves_a_loose_pair`. Read (code and docstrings).
- `three_bodies/fact_what_is_left.totum.py`: **not opened**. Only the statement named in the task
  is used for context, and nothing here rests on it.
- `LEAF_B.md`, node F3. Read.
- No paper is used. The central configuration of the equilateral triangle is standard (Lagrange,
  1772). It is **not read** here. Everything needed is derived below.

Checked by `uv run totum three_bodies/leaves/f3-lagrange-test-gap.totum.py`: 16 theorems, ok,
`--sorries` lists none. Nine of them rest on `given` assumptions, all stated in the theorem.

## 1. The statement, and what was wrong with it

The task says "r'^2 r = 6 G m", "r'' = -3Gm/r^2", "w^2 r = (3/2) G m", and "the test fails by 8/3".
All four are right. Two things are tightened.

- The failure of `leaves_a_loose_pair` is **not** a matter of s -> 0 or of "room u < w". It fails
  at every moment for a simpler reason (section 4): the loss term alone is bigger than R'^2.
  That is a stronger and cleaner statement. s -> 0 is true (section 5) but is not what blocks it.
- "Sup over masses of the ratio" needs a definition, as `all_part` tests three pairs. Section 3 gives both.

## 2. The orbit, for any masses (G arbitrary)

Take sides all equal to r. Put M = m1+m2+m3, sigma = m1 m2 + m1 m3 + m2 m3, c the centre of mass.

**Pull.** Every distance is r. So body i has acceleration
a_i = (G/r^3) sum_j m_j (x_j - x_i) = (G M / r^3)(c - x_i).
Checked: `pull_on_body_one_is_toward_the_centre_when_all_sides_are_equal` (identity
m2(x2-x1) + m3(x3-x1) = M c - M x1, for free coordinates).

**Shape is kept (J1).** Put x_i(t) = c + (r(t)/r0)(x_i0 - c), with c fixed (zero total momentum, which
radial velocity from the centre gives). Then a_i points along x_i - c, and the ODE reduces to
r'' = -G M / r^2. Equal masses: r'' = -3 G m / r^2. So the hand calculation asked for is the one
line above with M = 3m.

**Energy.** The identity
M sum m_i |x_i - c|^2 = sum_{i<j} m_i m_j |x_i - x_j|^2 is checked
(`lagrange_identity_for_the_inertia_about_the_centre`, free coordinates). With all sides r it gives
sum m_i |x_i - c|^2 = sigma r^2 / M. Velocities are v_i = (r'/r)(x_i - c), so

- kinetic = (sigma / 2M) r'^2,
- potential = -G sigma / r (three pairs, all at distance r).

At E = 0 (parabolic): (sigma/2M) s^2 = G sigma / r, so **s^2 r = 2 G M**, with s = r'.
Checked: `zero_energy_gives_r_prime_squared_r_equals_2GM`, and for equal masses
`equal_masses_give_6Gm` (s^2 r = 6 G m).

**Consistency.** d/dt (s^2 r) = 2 s r'' r + s^3 = s (s^2 - 2GM/r) = 0 along r'' = -GM/r^2.
Checked: `acceleration_of_the_side_matches_the_energy_law`. So E = 0 is kept, and the orbit exists
for all later time with s > 0 (start outward).

## 3. `all_part` on this orbit

`all_part` reads, for each pair k with third body of mass m_k (code lines 92 to 117):
growing = x.x'/r = r' = s here (all three pairs have the same r and s).
w = s/2. The share is 1/(w r) for each pair. The loss for pair k is
G((m_i + m_j)/(w r) + m_k (1/(w r) + 1/(w r))) = G (M + m_k)/(w r).
The test needs w - loss > 0, i.e. **w^2 r > G (M + m_k)**. (This matches the task's
"s > w + G(m1+m2)/(wr) + ...".)

On the orbit w^2 r = s^2 r / 4 = G M / 2. So

    w^2 r - G (M + m_k) = - G (M/2 + m_k) < 0.

Checked: `the_all_part_inequality_for_a_pair_fails_by_a_fixed_gap`, `the_pair_margin_is_negative`.

**Ratio** (left side over right side) for pair k:

    rho_k = (G M / 2) / (G (M + m_k)) = M / (2 (M + m_k)).

- Equal masses: rho = 3m / (2 * 4m) = **3/8**. The test fails by the factor **8/3**.
  Checked: `equal_masses_ratio_is_3_over_8`.
- For every masses and every pair, rho_k < 1/2, because M < M + m_k. Checked:
  `the_ratio_is_below_one_half_and_at_most_3_over_8_for_the_heaviest`.
- `all_part` needs all three pairs. The binding one has the heaviest third body, so the whole
  test's ratio is rho = M / (2 (M + m_max)). Since m_max >= M/3, **rho <= 3/8**, with equality
  exactly when all masses are equal. Checked in the same theorem (8M <= 6(M + m_k) iff m_k >= M/3).
- So the supremum over all positive masses of the whole-test ratio is **3/8**, attained at equal
  masses. The supremum over masses of one pair's ratio is 1/2 (m_k -> 0), not attained.
  **Both are below 1.** `all_part` returns `None` at every moment of every Lagrange parabolic
  expansion, whatever the masses.

(Evidence only: `a_rational_grid_never_reaches_one_half` and
`a_rational_grid_has_best_whole_test_ratio_3_over_8` run exact rationals on a 12^3 grid of integer masses.)

Waiting longer does not help. The ratio is constant in time: r drops out. It is not a rounding or
time-cutoff effect (given J2, intervals around the true values cannot pass either).

## 4. `leaves_a_loose_pair` on this orbit

The code (lines 137 to 166) returns a speed `slow` only if some A, k give
`leaving^2 - slow^2 - lost > 0`, where
lost = 2 (slow/(slow - spread)) G M_total / (far - reach), with 0 <= spread < slow and 0 < reach.
Then slow/(slow - spread) >= 1 and far - reach < far, so

    lost > 2 G M / R,

where R = far is the leaver's distance from the pair centre. The test then needs R'^2 > 2GM/R.

**On the orbit.** Let the leaver be body j and the pair i, k, with P = m_i + m_k and p the pair
centre. Stewart's identity, checked (`distance_from_leaver_to_pair_centre_by_stewart`):
P^2 R^2 = P (m_i |x_j-x_i|^2 + m_k |x_j-x_k|^2) - m_i m_k |x_i-x_k|^2.
All sides r give R^2 = r^2 (1 - tau), tau = m_i m_k / P^2, 0 < tau <= 1/4. So 3r^2/4 <= R^2 < r^2.
Checked: `the_leaver_is_nearer_the_pair_centre_than_a_side`.

By J1, R = (R/r) r-scaled, so R' = (R/r) s > 0. Then R'^2 R = R^3 s^2 / r^2 < r s^2 = 2GM
(since R < r and s^2 r = 2GM). Checked: `leaver_speed_squared_is_below_the_loss_term_for_every_mass`.
So **R'^2 < 2GM/R < lost** for every choice of A and every k. The function returns `None` at every moment.

**Factor.** R'^2 / (2GM/R) = (R/r)^3 = (1 - tau)^(3/2), below 1 for all positive masses.
Equal masses: (3/4)^(3/2) = 0.6495. (Squared: 27/64 < 1, checked.) The supremum over masses is 1,
approached as tau -> 0 (one body of the pair very light), **not attained**. So here the gap is below 1 for
every mass but not uniformly bounded away from 1, unlike `all_part` (3/8).

The first guard `leaving > 0` holds (R' > 0), and the `near < far` guard holds. So the failure is at the last
inequality, as claimed, and it holds for all `reach` in the loop.

## 5. s -> 0 (J4, read)

s^2 = 2GM/r. Also d/dt r^(3/2) = (3/2) r^(1/2) s = (3/2) sqrt(2GM), so
r^(3/2)(t) = r0^(3/2) + (3/2) sqrt(2GM) t. Hence r -> infinity, and s = sqrt(2GM/r) -> 0 like t^(-1/3).
All three limiting speeds are 0, as the F3 branch wants. This is why the strict speed test
cannot help in the limit: the sufficient margin w^2 r vs G(M+m_k) is scale-free along this orbit.

## 6. What this shows for LEAF_B node F3

- The strict test in `for_ever_parting.totum.py` cannot certify the all-limiting-speeds-zero case, at
  least not the Lagrange homothetic one: both `all_part` and `leaves_a_loose_pair` give `None` at
  every moment, by a **fixed** factor (8/3 for `all_part` with equal masses). Time does not help.
- This is a statement about these two tests on one exact orbit. It does not say the orbit hits (it
  does not: all sides grow) or is unclassified: the zero-energy theorem still applies by the F3 route.
- It does not show that no other tests could certify it. It shows the node cannot be closed by
  waiting for `all_part` to say yes.

## 7. Remaining joins (hand)

1. J1: the scaling ODE reduction (read).
2. J2: sound enclosures (read).
3. J3: that the quoted formulas are what the code computes (read, quoted).
4. J4: the calculus for r^(3/2) (read).
5. `leaves_a_loose_pair`'s other guards (`far/4`, `far/16`, ...) only choose `reach`. The bound
   above holds for any reach > 0, so they do not matter.
