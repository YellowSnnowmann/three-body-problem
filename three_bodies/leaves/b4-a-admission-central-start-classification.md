# b4-a-admission-central-start-classification

Node A of `LEAF_B.md`. Program:
[`b4-a-admission-central-start-classification.chem.py`](b4-a-admission-central-start-classification.chem.py).

Covers residuals **`a-admission-r25`** (rational Euler homothetic) and
**`a-admission-r32`** (central-configuration admission) of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 2. The residual index there is:
r21-r25 = "C5 rational start; r2-g8-o rational start in N; o7; p2 Diophantine;
rational Euler homothetic" (so **r25** = rational Euler homothetic); and
r32-r37 = "central-configuration admission; transversal exit; P2 equality; ..."
(so **r32** = central-configuration admission).

The task's ALLPART test plays **no role** here. It is refuted
([f3-allpart-fails-at-any-central-config](f3-allpart-fails-at-any-central-config.md)): at every
central configuration the strict test fails by a factor two. Nothing below uses it.

## Status

**reduced.** The two obligations split as:

- **r25** — exact rational Euler homothetic admission: **proved-conditional**, on the standard
  ODE joins J1 (scaling) and J2 (Picard-Lindelof) and the hand elimination J4. Everything
  algebraic and finite is machine-checked: the Moulton quintic identity, the unique positive
  root, the three rational-root tests, the exact recognition test, the one-parameter start
  family, the radial ODE, the persistent radial speed, and the closed-form NOHIT equality.
- **r32** — central-configuration admission: the **classification** is proved-conditional
  (Euler/Lagrange quoted, J4; no-rational-Lagrange proved with the descent J3). The
  **non-homothetic completely-parabolic** part is **open**: whether a rational point lies on a
  stable manifold `W^s(N)` other than the rest point is not known in either direction (J5,
  Fenichel quoted). So the parent r32 is cut into that one smaller open statement and is not
  closed.

Strict closure is **false**: there are three named `sorry`s (J3 descent, J5 stable manifold, and
the J1/J2 ODE joins) and the read-only joins J4 (CC classification) and J6 (rational root
theorem). `status=proved` and `strict_closed=true` are not claimed.

## Joins made by reading, and sources

No program checks the following. Each is marked in the program where used.

- **J1 (scaling).** `x_i = S(t) a_i` solves Newton's equations iff `a` is a central
  configuration and `S'' = -kappa / S^2`. The pull scales as `S^-2`; the program checks the
  radial ODE and its kept energy, not the vector scaling.
- **J2 (Picard-Lindelof).** The scaled curve is the true motion from the start, and it lives
  for all `t >= 0`. Read from [f3-exact-homothetic-clearance](f3-exact-homothetic-clearance.md),
  steps 1 and 4, where it is a hand proof. Standard ODE off collisions.
- **J3 (descent).** No rational `y, z` solve `y^2 + z^2 = 3`. The program checks the squares
  mod 3 and a finite search; the infinite descent is a `sorry`, the same one as
  [f3-no-rational-lagrange-cp](f3-no-rational-lagrange-cp.md) (`three_is_not_a_sum_of_two_squares`).
- **J4 (CC classification).** For three bodies every central configuration is Lagrange's
  equilateral triangle or one of Euler's three collinear ones, one per ordering up to mirror.
  Textbook (Lagrange, Euler); **quoted, not read**. Used for the *classification* only; the
  program checks the CC equation for the equilateral family and for one collinear family, not
  the exhaustion.
- **J5 (stable manifold).** The completely-parabolic set at `E = 0` is the union of the stable
  manifolds `W^s(N)` of the rest points at infinity of the reduced flow (Fenichel). **Quoted,
  not read.** From [f3-cp-structure](f3-cp-structure.md) sections 5, 6 (their H1). Nothing in
  the program models it.
- **J6 (rational root theorem).** If `p/q` in lowest terms is a root of an integer polynomial,
  then `p | c_0` and `q | c_n`. The program checks the reduction identity `q^5 P(p/q) = ...`;
  the divisibility step (gcd) is standard and not machine-checked.
- **Sources, not read:** Moulton 1910 (the quintic — quoted from memory; the quintic is derived
  in section 2, nothing rests on the quote); Wintner (homographic solutions); Moeckel (central
  configurations); Saari 1971 and McGehee 1974 (collision-null, blow-up — quoted, not read
  here; see `f3-cp-structure`); Fenichel (J5). Nothing rests on a paper except through a named
  join above.
- Read as context, in full: [r2-g7-f3-rational-euler-homothetic-starts](r2-g7-f3-rational-euler-homothetic-starts.md),
  [r2-g7-f3-rational-cp-non-homothetic](r2-g7-f3-rational-cp-non-homothetic.md),
  [f3-cp-structure](f3-cp-structure.md), [f3-no-rational-lagrange-cp](f3-no-rational-lagrange-cp.md),
  [f3-exact-homothetic-clearance](f3-exact-homothetic-clearance.md),
  [f3-allpart-fails-at-any-central-config](f3-allpart-fails-at-any-central-config.md),
  [f3-no-open-clearance-near-euler-cp](f3-no-open-clearance-near-euler-cp.md),
  [CORE-c3-p2](CORE-c3-p2.md), [b4-a-admission-cross-interface-closure](b4-a-admission-cross-interface-closure.md),
  [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 2, `LEAF_B.md`, `CONTINUE.md`. The
  `fact_zero_*` / `for_ever_parting` repo files were **not** opened here; they are used only
  through `f3-cp-structure`, which is read.

No float run is used. The program is exact.

## 1. The two obligations

Fix rational masses `m_i > 0`, `G = 1`, and a hit distance `d > 0`. A **start** is a phase-space
point `(X, V)` with centre of mass at rest (`sum m_i X_i = sum m_i V_i = 0`) and distinct `X_i`.
Write `E = T - U`.

- **r25** asks: decide, by exact rational arithmetic, whether `(X, V)` is a start on an expanding
  **Euler homothetic** orbit at `E = 0`, and how the whole such family looks.
- **r32** asks: decide membership in the family of **central** starts (orbits `x_i(t) = s(t) a_i`
  with `a` a central configuration) and in the **completely-parabolic** (CP) set (no collision
  ever and all `r_ij -> infinity`), with the exact hypotheses each membership needs.

The two meet: a homothetic `E = 0` orbit is CP (section 4), and it is the rest point of the
reduced flow whose stable manifold is the nearby CP set (section 6).

## 2. r25: the Moulton quintic, derived (not quoted)

Number the bodies by the middle one `k`, ends `i, j`. Put them at `0, 1, 1 + rho` in line order
`(i, k, j)`, `rho > 0` the ratio of gaps. Let `A_i = sum_j M_j sign(x_j - x_i)/(x_j - x_i)^2` be
the pull:

    A_1 = M_2 + M_3/(1+rho)^2,   A_2 = -M_1 + M_3/rho^2,   A_3 = -M_1/(1+rho)^2 - M_2/rho^2,

with `(M_1, M_2, M_3) = (m_i, m_k, m_j)`. The configuration is central iff `A_i = kappa(c - x_i)`
for all `i`. Subtracting consecutive equations and eliminating `kappa` gives `rho (A_1 - A_2) =
A_2 - A_3` (E). Conversely (E) forces the three `A_i - kappa(c - x_i)` equal, and `sum M_i A_i =
0`, `sum M_i (c - x_i) = 0`, so that common value is 0: central. **(E) is equivalent to "central"
(J4, hand elimination.)**

Clearing (E) by `rho^2 (1+rho)^2` gives the quintic

    P(rho) = M_1 rho^3 (rho^2+3rho+3) + M_2 (rho+1)^2 (rho^3-1) - M_3 (3 rho^2+3 rho+1).

The program shows the identity `rho^2 (1+rho)^2 [rho(A_1-A_2) - (A_2-A_3)] = P(rho)`
(`the_cleared_elimination_is_the_moulton_quintic`) and the expanded coefficients
(`the_coefficients_of_the_quintic`).

**One positive root.** `P(rho)/rho^3 = c5 rho^2 + c4 rho + c3 - d2/rho - d1/rho^2 - d0/rho^3`
with `c5,c4,c3,d2,d1,d0 > 0`. For `t > rho > 0`, `f(t) - f(rho)` is an explicit sum of positive
terms (`p_over_rho_cubed_goes_up_strictly`). So `P/rho^3` strictly increases on `(0, infinity)`,
tends to `-infinity` at 0 and `+infinity`: exactly one positive root per ordering.

**The three tests.** Different middle bodies give different orderings; the reversal swaps `i, j`
and sends `rho -> 1/rho`, rational iff `rho` is (`reversal_sends_rho_to_one_over_rho`). So there
are at most three Euler shape classes per mass triple (`three_middle_body_choices`), and
existence is decided by three integer-quintic rational-root tests.

**The test is finite and complete.** The program checks the reduction identity `q^5 P(p/q) = rc5
p^5 + rc4 p^4 q + ... + rc0 q^5` (`q_fifth_times_p_of_p_over_q_is_the_integral_form`). By J6 a
rational root is `p/q` with `p | c_0`, `q | c_5`; the search over divisors of `c_0` and `c_5` is
finite (`positive_rational_roots`). Worked cases (`at_most_one_positive_root_per_ordering`):

- masses `(1,1,1)`: `P = 2rho^5+5rho^4+4rho^3-4rho^2-5rho-2`, only positive rational root `1`,
  for all three orderings.
- masses `(19,19,167)`: orderings with the unequal pair give `rho = 2` (`P(2) = 1976+1197-3173 =
  0`), the equal-pair ordering gives `rho = 1` (`masses_19_19_167_have_the_rational_shape_rho_2`);
  three shapes, one per ordering.
- masses `(1,2,3)`: no ordering has a rational root, so **no** rational homothetic start
  (`masses_1_2_3_have_no_rational_euler_shape_so_no_rational_start`).
- `M_1 = M_3` always gives `rho = 1` (`symmetric_end_masses_always_give_rho_1`), an identity.

## 3. r25: the start set and the exact recognition test

With `a` the centred shape `(0, 1, 1+rho_k)`, `kappa_1 = U(a)/I(a)` is a positive rational, and a
start `(s a, lambda a)` has energy `E = (1/2) lambda^2 I(a) - U(a)/s`. So `E = 0` iff
`lambda^2 = 2 kappa_1 / s`. Given `s > 0`, a rational `lambda` exists iff `2 kappa_1 / s` is a
rational square, iff `2 kappa_1 s` is. Put `s = 2 kappa_1 u^2`, `u` rational `> 0`; then
`lambda = 1/u`. The set of such starts is `{(2 kappa_1 u^2) a, (1/u) a : u in Q_{>0}}`, and the
set of scales is `2 kappa_1 (Q^*)^2`, never empty.

- Equal masses: `a = (-1,0,1)`, `kappa_1 = 5/4` (`equal_masses_collinear_shape_is_a_central_configuration_with_kappa_5_over_4`).
  With `u = 2/q`: `s = 10/q^2`, `lambda = q/2`, `E = 0` (`..._s_equals_10_over_q2_v_equals_q_over_2_has_energy_zero`).
  The scale set is `10 (Q^*)^2`, so `s = 1` is **not** in it
  (`equal_masses_s_set_is_ten_times_the_squares`).
- Unequal instance (19,19,167): `a = (-104/41, -63/41, 19/41)`, `kappa_1 = 533/36` (program output).

**Recognition (d).** Given `(X, V)`: check the centre at rest, `X` central (exact rational pull
test), `V = mu X` with `mu > 0` rational, and `E = 0` (`recognise`). Cases that must fail do
(`wrong_speed_or_wrong_scale_is_not_recognised`); many `q` pass
(`equal_masses_starts_are_recognised_for_many_q`). A start with `V = mu X` and `E = 0` but `X`
**not** central is not homothetic: a homothetic orbit forces `X` central (section 4), so the CC
test is necessary.

## 4. r25: the scaled-solution ODE, persistent speed, and the closed-form NOHIT equality

Write `S` for the scale, `w = S'`. By J1 the radial law is `S'' = -kappa / S^2`, and by J2 it is
the true motion, for all `t >= 0`.

- **The ODE.** `(w^2/2 - kappa/S)' = 0` (`the_radial_energy_is_kept`), and `(S w^2 - 2 kappa)' =
  (w/S)(S w^2 - 2 kappa)` (`the_radial_push_changes_as_w_over_s_times_its_gap`). Both are machine
  checks of J1's ODE.
- **Persistent radial speed.** From `S >= s0 > 0`, `w > 0`, energy kept at 0: `S >= s0`, `w > 0`
  and the energy stays 0 (`the_radial_speed_never_vanishes_and_s_never_falls`, a `lasts` search
  resting on the start values). The reason: energy 0 gives `w^2 = 2 kappa/S > 0`, so `w` never
  vanishes and, being continuous from `w(0) = lambda > 0`, stays positive. So `S' > 0` for all
  `t >= 0` and `S(t) > s0` for `t > 0`.
- **Closed form.** `y = S^(3/2)` has `y' = (3/2) sqrt(S S'^2) = (3/2) sqrt(2 kappa)`, constant. So
  `S(t)^(3/2) = s0^(3/2) + (3/2) sqrt(2 kappa) t`, and the radial identity `S'^2 S = s0^3 mu^2`
  holds with no `t` (`the_radial_identity_on_the_closed_form`).
- **NOHIT equality.** `r_ij(t) = (S(t)/s0) r_ij(0)`, so every distance strictly increases and
  `min_{t >= 0} r_ij(t) = r_ij(0)`. With the normalised shape the smallest gap is
  `s0 min(1, rho)`, and the exact test is the rational inequality `s0 min(1, rho) > d`
  (`clearance_distance_is_the_starting_distance_times_s_over_s0`,
  `exact_clearance_is_a_rational_inequality`). If it fails, the start itself has a pair within
  `d`. This is a **closed-form** certificate: no open set, no interval, just one rational
  inequality at the point.

This is a thin family: zero angular momentum, at most three shapes per mass triple, one rational
parameter `u` each.

## 5. r32: the Euler/Lagrange classification, and no rational Lagrange start

The three-body central configurations are exactly the equilateral ones (Lagrange, any masses) and
the collinear ones (Euler, one per ordering). **This is J4, quoted, not re-proved.** The program
checks the defining equations for the two families that occur:

- **Lagrange (equilateral).** Every pair at distance `L`: `pull_i = -(M/L^3)(x_i - c)`, so
  `kappa = M/L^3` (`equal_sides_make_the_pull_proportional_to_the_place`).
- **Euler (collinear, symmetric masses `m, mu, m` at `-a, 0, a`).** `pull_end = -(mu/a^3 +
  m/(4a^3)) a` and `pull_mid = 0` (`symmetric_collinear_masses_form_a_central_configuration`).

**No rational Lagrange start at `E = 0`.** Let a rational start have an equilateral
configuration. Its squared side `q = r^2` is a positive rational. `U = Sigma / sqrt(q)` with
`Sigma = m_1 m_2 + m_1 m_3 + m_2 m_3 > 0`. If `q` is not a rational square, `U` is a nonzero
rational times `sqrt(q)`, irrational, while `T` is rational: `E = T - U != 0`. That `q` is never
a rational square for a rational equilateral triangle is Claim A of
[f3-no-rational-lagrange-cp](f3-no-rational-lagrange-cp.md): scale to `|u| = |v| = 1`,
`u.v = 1/2`; then `P = 2v - u` is rational with `P.u = 0` and `|P|^2 = 3`; a rational
reflection sends `u` to `e_1`, so `P` maps to `(0, y, z)` with `y^2 + z^2 = 3`; and J3 says no
such rational `y, z` exist. The program checks the squares mod 3 and a finite search
(`squares_mod_three_are_zero_or_one`,
`a_squared_plus_b_squared_is_three_c_squared_has_no_small_integer_solution`); the infinite
descent is the `sorry` `three_is_not_a_sum_of_two_squares`.

So **among rational `E = 0` central starts only the collinear (Euler) ones occur**, and section 2
classifies them. This is exactly the r25 family; r32's "central" branch is therefore r25 plus the
statement that Lagrange is empty.

## 6. r32: the non-homothetic completely-parabolic starts — the open core

For `E = 0`, the dichotomy of the repo ([f3-cp-structure](f3-cp-structure.md) section 7, using
`fact_zero_push`, `fact_zero_all_part`, `fact_zero_one_leaves`) is: a non-colliding motion either
becomes CP (all `r_ij -> infinity`), or reaches `u > 0, P > N_0` (a bound pair, an escaper with
speed to spare). A CP start lies on the stable manifold: the reduced flow at infinity
([f3-cp-structure](f3-cp-structure.md) sections 2, 5, 6) has finitely many rest points `N`, one
per rotation class of central configurations, and

    CP = union over N of W^s(N) x (0, infinity),

with `dim W^s(N)` giving **codimension 1 at Euler** and **codimension 2 at Lagrange** in the
`E = 0` surface (J5, Fenichel; **quoted, not read**). The expanding homothetic orbit of section 4
is the rest point itself; a **non-homothetic** CP start is a point of `W^s(N)` other than `N`, so
its shape is not constant. The program records this as the `sorry`
`the_non_homothetic_cp_set_is_a_finite_union_of_stable_manifolds`.

**The open question (r32's residue).** For a rational `E = 0` start, is it on `W^s(N)`? Two
facts:

- By [f3-no-rational-lagrange-cp](f3-no-rational-lagrange-cp.md) and its Corollary B (conditional
  on a1's square-root independence), a rational `E = 0` start has all three distances rational,
  so a non-collinear one is a rational-side triangle. The Lagrange class is codimension 2.
- In the collinear class (`L = 0`), the CP set is a curve per Euler ordering, and **no rational
  point of `W^s(e) \ {e}` is known** ([r2-g7-f3-rational-cp-non-homothetic](r2-g7-f3-rational-cp-non-homothetic.md),
  section 6, item (i)). Real non-homothetic CP points exist (the stable curve through a saddle
  has more than one point); whether a rational one exists is **open**. `W^s` is null and has no
  known algebraic description, so no finite exact membership certificate is available, and
  non-membership is not proved either.

Therefore this leaf **cannot** give, for the non-homothetic rational candidates, either a finite
exact membership-and-clearance certificate or a proof of non-membership. It states the exact
interface instead: such a start, if it exists, is an exact point of a null, codimension-`>= 1`
stable manifold, and the only known exact certificate at a CP start is a **closed** condition
(exact symmetry, or the homothetic ansatz, or an exact equation of `W^s`), never an open-set
one — by [f3-no-open-clearance-near-euler-cp](f3-no-open-clearance-near-euler-cp.md) (collinear)
and [CORE-c3-p2](CORE-c3-p2.md) (the parabolic-infinity separation problem). The residual r32 is
**reduced** to this single question; it is not closed.

## 7. What ALLPART does not do

The task's rejected test `all_part` is a strict instantaneous inequality on the pair. At every
three-body central configuration it fails by at least a factor two
([f3-allpart-fails-at-any-central-config](f3-allpart-fails-at-any-central-config.md), `w_k^2 r_k
<= G A_k / 2 < G A_k`), and it fails on the Lagrange homothetic orbit as well. So it cannot serve
as an admission certificate for any central start, homothetic or not. This leaf does not use it.
The exact certificate for the homothetic starts is the closed-form inequality of section 4; for
the non-homothetic CP starts there is none known.

## 8. Program results (exact)

```sh
uv run chemlean three_bodies/leaves/b4-a-admission-central-start-classification.chem.py
uv run chemlean --sorries  three_bodies/leaves/b4-a-admission-central-start-classification.chem.py
uv run chemlean --evidence three_bodies/leaves/b4-a-admission-central-start-classification.chem.py
```

Recorded exactly:

- `chemlean`: `not finished (28 theorems; resting 3 on sorry, 2 on assumptions)`, no false claim.
- `--sorries` lists three, each naming its join:
  1. `three_is_not_a_sum_of_two_squares` — the J3 descent.
  2. `non_homothetic_cp_membership_is_open` — J5 and the open r32 residue.
  3. `homothetic_motion_is_the_true_motion` — J1 and J2.
- `--evidence`: the two on assumptions are `the_radial_speed_never_vanishes_and_s_never_falls`
  (its `lasts` start values) and `q_fifth_times_p_of_p_over_q_is_the_integral_form` (its
  `given(q > 0)`). Every other theorem rests on nothing but its own numbers.
- Printed output: equal-mass shapes `[(0,1),(1,1),(2,1)]`; masses `(19,19,167)` shapes
  `[(0,2),(1,2),(2,1)]`; masses `(1,2,3)` shapes `[]`; the `rho = 2` centred shape
  `(-104/41, -63/41, 19/41)` with `kappa_1 = 533/36`.

Not run here: `ruff`, `pytest`, and `--sorries` on `general_theorem.chem.py`. No file there was
changed; the deferred full check belongs to the final judge. The sibling leaves also carry
`ruff` line-length warnings, so this leaf matches them.

## 9. What stays open

1. **r32 residue.** A rational point of `W^s(N) \ N`, or a proof that none exists. This is the
   only open core of this leaf; it is the collinear case of item (i) of
   [r2-g7-f3-rational-cp-non-homothetic](r2-g7-f3-rational-cp-non-homothetic.md).
2. **Joins.** J1, J2 (standard ODE), J4 (CC classification), J5 (Fenichel), J6 (rational root
   theorem). None is machine-checked; all are stated above with read/quoted status.
3. **J3.** The descent `y^2 + z^2 = 3` has no rational solution — shown for the residues mod 3
   and a finite box, held as a `sorry`.
4. **Non-collinear Euler limit.** A rational start with a non-collinear Euler limit shape is not
   found or excluded (r2-g7-f3-rational-cp-non-homothetic, item 6).
