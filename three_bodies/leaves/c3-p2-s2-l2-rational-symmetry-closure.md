# C3-P2-S2-L2. Rational symmetry closure of Z

Serves hard core "exact equality in P2", strategy S2. Kind: reduction.
Status: **proved-conditional, with a corrected statement** (adversarially checked; the
"finite exception list" clause and the planar-only scope of Proposition 5 were tightened). The lemma as worded is wrong in
two places (sections 1 and 5). The corrected lemma is proved by hand and its algebra is
checked. It rests on named sorries that are hand joins (section 7), so it is not "proved".
Program: [the program](c3-p2-s2-l2-rational-symmetry-closure.chem.py)
(17 theorems, 11 checked under assumptions, 4 named sorries).

## Joins by reading, and sources

- [r2-g5-p2-rational-points-on-sigma](r2-g5-p2-rational-points-on-sigma.md) section 3.1
  (symmetry), with sections 1 and 4: **read.** It says scaling maps Sigma to Sigma with
  another S, and "never creates" a rational point. This leaf makes that exact.
- [c3-p2-s2-l1-decidable-iff-computable-separation](c3-p2-s2-l1-decidable-iff-computable-separation.md)
  section 0 (definition of D_sec, Z_sec, Delta) and its H16 list: **read.** Note 16
  itself: **not read.** H16 (e) is used only as that leaf states it (join J-b).
- Witt's extension theorem, Hasse-Minkowski, unique factorisation in Z[i]: **named from
  memory, not read.** Nothing rests on them: section 6 gives the planar orbit test with
  elementary steps only, and the mod 5 argument of section 4 avoids factorisation.
- No web source was used. No float run. Every constant is exact.
- **J-a.** The conjugacy of the flows (section 2): chain rule and uniqueness for the
  noncollision ODE. Hand, standard. Program: sorry.
- **J-b.** H16 (e): `v*(d; S) in [1/sqrt S, 3/sqrt S)`, so Sigma has `R' > 0`. As quoted in
  the l1 leaf. Used only for the sign claim of section 5. Program: sorry.
- **J-c.** The definition of Z (section 0). It is a reading, fixed here, because the task
  text does not define it.
- **J-d.** The compact family K of the P2 leaves is rotation invariant as a set of inner
  shapes (used in section 4 for Z_sec). Not checked; it is how I read "family of Kepler
  states, direction e, spin b".
- **J-e.** Transfer of the limits along the conjugacy (section 3). Hand. Program: sorry.

## 0. Setting

Planar or spatial Newtonian three-body problem, G = 1. A **start** is
`z = (m_1, m_2, m_3; X_1, X_2, X_3; V_1, V_2, V_3)`, all rational, masses positive,
positions distinct (no collision at time 0). Write `g = (m, X, V)` for the data.

**Definition of Z (J-c).** `z in Z` iff the orbit from `z` exists for all `t >= 0` without
collision and is a **parabolic final escape**: for some proper split of the bodies into two
clusters, the distance between the centres of mass of the clusters tends to infinity and
the relative speed of those two centres tends to 0 as `t -> infinity`. Only relative
quantities enter. This matters: a Galilean boost must not change membership (section 1).

`Z_sec(K, S)` for rational S is the set of rational starts of the labelled kind of the
l1 leaf: inner pair {1,2}, outer body 3, outer Jacobi vector `Y` with `|Y| = S`, inner
data in the family K, and `Delta(x) = 0`, i.e. `x` on Sigma_S. `Z_sec` is a subset of the
lemma's `Z`, but its definition carries more structure (the labels, K, the section).

## 1. The statement, checked generator by generator

Fix `lam > 0` and `mu > 0` rational (this positivity is a correction, section 5).

| Generator | Action on the data | Time change |
| --- | --- | --- |
| rotation `Rot_w`, `w = (a^2-b^2 + 2ab i)/(a^2+b^2)` (planar; spatial: any `SO(3)(Q)`) | `X -> Rot X`, `V -> Rot V`, `m` fixed | none |
| length scaling `L_lam` | `X -> lam^2 X`, `V -> V/lam`, `m` fixed; `S -> lam^2 S` | `t -> lam^3 t` |
| translation `T_a` | `X_i -> X_i + a` | none |
| Galilean boost `B_u` | `V_i -> V_i + u` | none (`X_i(t) -> X_i(t) + u t`) |
| relabelling `P_sigma` of equal masses (any permutation if masses are carried along) | permute `(m_i, X_i, V_i)` together | none |
| mass scaling `M_mu` | `m -> mu^2 m`, `V -> mu V`, `X` fixed | `t -> t/mu` |

All maps are bijections of the set of rational starts onto itself (each has a rational
inverse of the same kind) and keep "positions distinct". They compose to a group `G_Q`.
The scalings commute with each other and with rotations; `L_lam M_mu` acts by
`(m, X, V) -> (mu^2 m, lam^2 X, (mu/lam) V)`.

Checked in the program:

- rotation entries are rational with unit norm; dot product and cross product of two
  vectors are kept (`a_pythagorean_rotation_*`). Cross product kept means `det = +1`, so
  the spin `Y x V` and the hand of the configuration are kept;
- the pair acceleration `m D/|D|^3` goes to itself under `L_lam` with the factor
  `lam^2/lam^6` on the left and `m (lam^2 D)/(lam^2 d)^3` on the right
  (`length_scaling_maps_the_pair_acceleration_...`), and under `M_mu` with
  `mu^2 * A = (mu^2 m) D/d^3` (`mass_scaling_maps_...`);
- the outer energy `F = |V|^2 - 2K/S` is multiplied by `lam^-2` under `L_lam` and by `mu^2`
  under `M_mu`, so `F = 0` (the Kepler parabola level) is kept
  (`..._multiplies_the_outer_energy_by_...`). A rational zero-energy start and its
  images are shown in `the_kepler_example_has_a_scaled_copy_...`.

Translations and boosts leave the pair differences `X_i - X_j` and the relative velocities
unchanged (for a boost, `X_i(t) - X_j(t)` is unchanged for all t), so the equations of
motion in relative coordinates do not see them. This is why Z must be defined by relative
quantities (section 0). If "zero speed" meant the absolute speed of a body in a fixed frame,
a boost would change it and the closure would be false. In the centre of mass frame
(`sum m_i X_i = 0`, `sum m_i V_i = 0`) translations and boosts are quotiented out, and
`G_Q` acts by the remaining generators.

## 2. The flow conjugacy (hand, J-a)

Let `x_i(t)` solve `x_i'' = sum_{j != i} m_j (x_j - x_i)/|x_j - x_i|^3` on a noncollision
interval. For each generator `g` there is `c_g > 0` and a bijection `g` of data with
`(g x)(t) := Phi_g(x(c_g^{-1} t))`, where `Phi_g` is the same map applied to positions.

- `L_lam`: `y(t) = lam^2 x(t/lam^3)`. Then `y'' = lam^2 lam^-6 x''(t/lam^3)`. The
  right side of the equation for `y` at time `t` is `m (lam^2 D)/(lam^2 d)^3 =
  lam^-4 m D/d^3`, with `D, d` taken at `t/lam^3`. They agree by the identity checked in
  `length_scaling_maps_...`. Initial data: `y(0) = lam^2 x(0)`, `y'(0) = lam^2 lam^-3 x'(0)
  = x'(0)/lam`. So `y` is the solution from `L_lam z`.
- `M_mu`: `y(s) = x(mu s)`, masses `mu^2 m`. Then `y'' = mu^2 x''(mu s) = mu^2 m D/d^3 =
  (mu^2 m) D/d^3`. `y'(0) = mu x'(0)`.
- rotations: the equation is invariant because `Rot` is linear, orthogonal and
  `|Rot D| = |D|`.
- translation: `D` is unchanged. Boost: `y_i(t) = x_i(t) + u t`; `y_i'' = x_i''`, `D` unchanged.
- relabelling: the equations are symmetric when `(m_i, x_i)` are permuted together.

By uniqueness of solutions of the noncollision ODE (analytic right side), the solution
from `g z` is the one written. So `g` maps orbits to orbits. Maximal intervals correspond
under the time change, so "exists for all `t >= 0` without collision" is kept.

## 3. Z is invariant (hand, J-e)

For the relative distance `r_AB(t)` and relative velocity of two cluster centres: each
generator multiplies relative distances by a positive constant (`1`, `lam^2`, or `1` for
`M_mu`) and relative speeds by a positive constant (`1`, `1/lam`, `mu`). Time changes
`t -> c t` with `c > 0` keep `t -> infinity`. Cluster centres of mass are affine in the
positions with the masses as weights (for `M_mu` the weights `mu^2 m_i` give the same
centres). So `r -> infinity` and speed `-> 0` are kept in both directions.

**Theorem 1 (closure).** For `g` in `G_Q` (`lam, mu > 0`): `z in Z` iff `g z in Z`.
*Proof.* Sections 2 and 3 give `=>`. The inverse of `g` is in `G_Q`, which gives `<=`. ∎

## 4. Empty or infinite

**Theorem 2.** `Z` is empty or infinite. More exactly: if `z in Z`, then
(a) the orbit `{ L_lam z : lam = 2^j }` is infinite, and (b) so is the orbit of `z` under
rotations alone, in the plane or in space.

*Proof.* (a) `z` has a nonzero relative position `p` (no collision). `L_(2^j)` sends
`p` to `4^j p`, and the norms `4^j |p|` are distinct. The sample theorem
`a_scaling_other_than_one_moves_every_nonzero_position` checks `c > 1, x > 0 => c x > x`
in one coordinate; the rest is that norms are strictly increasing in `j`. So the points
`L_(2^j) z` are pairwise different, and all lie in `Z` by Theorem 1.

(b) Plane. Take `Rot = (3+4i)/5` and the same `p` as a complex number. If `Rot^k p = p`
with `k >= 1` then `Rot^k = 1` (p != 0), so `(3+4i)^k = 5^k`. Write
`(3+4i)^k = a_k + b_k i` with integers. The identity
`(3a-4b) + 2(4a+3b) = (a+2b) + 10a` (checked) gives `a_{k+1} + 2 b_{k+1} = (a_k + 2 b_k)
+ 10 a_k`, so `a_k + 2 b_k = 1 mod 5` for all k (it is `3 + 8 = 11 = 1` at `k = 1`; at
`k = 0` it is 1). But `5^k + 2*0 = 0 mod 5` for `k >= 1`. Contradiction. So the rotations
`Rot^k z` are pairwise different. (The induction on `k` is by hand.) Space: `p` has a nonzero coordinate pair
(`p_i, p_j`) in some coordinate plane. Rotate that plane by `(3+4i)/5` and fix the third
axis. The pair `p_i + i p_j` is nonzero, so the same argument shows `Rot^k z != z` for
`k >= 1`. (Hand, same proof.) ∎

(b) matters because it holds **at fixed S** and fixed masses: rotations keep `R = S`, `m`,
`|V|`, `R'`. Hence:

**Corollary 3 (the section version).** If K is rotation invariant (J-d) and `Z_sec(K,S)` is
nonempty then it is infinite. For rotations the data `(d, v)` go to `(Rot d, v)` with `e`
rotated, `b` rotated, `v` and `|b|` the same, `Delta` the same (the flow commutes with
`Rot`, section 2, and `v*(Rot d; S) = v*(d; S)`). *Hand, J-d.*

**What is not claimed.** `Z_sec(K, S0)` is **not** closed under `L_lam` or `M_mu` for the
family K of the P2 leaves. In note 16's conventions `K = 1` (total mass normalised) and the
inner states lie in a compact family of Kepler states with energy bounded away from 0.
`L_lam` multiplies the inner Kepler energy by `lam^-2` and the inner size by `lam^2`; `M_mu`
changes `K`. Both leave K. Also `S -> lam^2 S` leaves `S >= S0` when `lam < 1`. So the
scalings send `Z_sec(K, S)` into `Z_sec(K', lam^2 S)` for the scaled family `K'`, which is
another family. Theorem 1 is for the full `Z`, where there is no such restriction.

## 5. Two corrections to the lemma as worded

**(i) `lam` and `mu` must be positive.** Read literally, `x -> lam^2 x`, `v -> v/lam` for any
rational `lam != 0` includes `lam < 0`. Then `v -> -|v|/|lam|`: that is velocity reversal
`T` composed with `L_|lam|`. Velocity reversal maps a solution to its time reverse. It sends
a future parabolic escape to a past one, so it maps Z to the set `Z^-` of backward
parabolic escapes. Z need not equal Z^-. For the section set it is certain:

**Proposition 4.** `T(Z_sec(K, S)) cap Z_sec(K, S) = empty` (J-b). Points of Sigma_S have
`R' = v* > 0` (H16 (e)). `T` sends them to `R' = -v* < 0`. Programs:
`a_negative_lam_flips_the_radial_speed_...` (the sign) and the sorry for H16 (e). ∎

So `G_Q` is a group with `lam, mu in Q_{>0}` (and `det = +1` rotations). Reflections of the
plane or space (`det = -1`, applied to positions and velocities together) are also
symmetries of Z and may be added; they do not change anything below. Time reversal is
**not** in `G_Q`, and the lemma's list does not include it.

**(ii) Permutations and labels.** For the full Z, every permutation of the bodies with
masses carried along is a symmetry. For `Z_sec`, the section is tied to the labelled
split (inner pair, outer body). A permutation that moves the outer body into the pair
sends a start of Z_sec to a start of Z, but to Z_sec only for the new labelling. Z_sec is
closed under the swap `1 <-> 2` (with `m_1 = m_2`, or carrying masses along), and
under any permutation if the label structure is carried too. The lemma's "equal masses" is
the sufficient condition for a permutation to act on the mass vector trivially; it is not
needed for closure if the masses are permuted too.

## 6. Orbit test and the "finite exception list" clause

**What the clause says, made exact.** A decision procedure for Z of the form "answer by a
finite list of exceptions" can mean:

- (E1) Z is a finite set. By Theorem 2, this holds only if `Z = empty`. Then no list is needed.
- (E2) Z is a finite union of `G_Q` orbits, `Z = G_Q z_1 cup ... cup G_Q z_r`, i.e. `Z / G_Q`
  finite. Then `z in Z` iff `z` is in one of finitely many orbits, which is decidable if
  orbit membership is. It is the only way a hard-coded answer can exist for a nonempty Z.

So the corrected clause is: "**a finite list of exceptions (finitely many explicit points,
read as finitely many `G_Q` orbits) describes Z iff `Z = empty` or `Z / G_Q` is finite**".
Here "finite exception list" is *defined* as E1 or E2, so the iff is by definition. It does
not say that no other finite description (a program deciding an infinite set of orbits) can
exist: that is the whole decision problem and is not touched. The membership test for the
"if" direction is Proposition 5, which is proved for the **planar** case only; the spatial
case is not shown here (it needs Witt-type facts, not read). This leaf does not
decide whether `Z / G_Q` is finite. It is the open question of c3-p2 in another form.

**Proposition 5 (planar orbit test, elementary).** Given two planar rational starts
`z, z'`, whether `z' in G_Q z` is decidable.
*Proof.* There are finitely many relabellings `P` (6); fix one. In relative coordinates
(quotienting translations and boosts) `g` acts by `(m, p_k, q_k) -> (mu^2 m, rho w p_k,
sigma w q_k)`, where the `p_k, q_k` are relative positions and velocities written as
complex numbers, `w` is a unit complex number of `Q(i)`, `rho = lam^2`, `sigma = mu/lam`,
`lam, mu in Q_{>0}`. Pick `p_1 != 0` (some relative position is nonzero).
1. `mu^2 = m'_1/m_1`: a rational positive square, or reject. Then `mu` is determined and
   all `m'_i = mu^2 m_i` is checked.
2. `rho w p_1 = p'_1` gives `|p'_1|^2 = rho^2 |p_1|^2`
   (`the_planar_orbit_test_forces_...`). So `rho^2 = |p'_1|^2/|p_1|^2`, a rational; take its positive
   root (or reject if it is not a rational square), and `lam^2 = rho` must be a rational
   square (or reject). Then `lam` is determined, `rho` too, and `w = p'_1/(rho p_1)` (complex
   division in `Q(i)`). It has modulus 1 by construction.
3. `sigma = mu/lam` is determined. Check `p'_k = rho w p_k` and `q'_k = sigma w q_k` for all
   `k`. Accept iff all hold.
Every choice is forced, so there is no search. (Scope: `G_Q` here is the planar group with
rotations `det = +1` in the plane. If `G_Q` is the spatial `SO(3)(Q)`, it also contains
rotations by pi about an in-plane axis, which act on a planar start as the reflection
`p -> conj(p)`; then step 2 must also be run on the conjugated data, a second forced
branch. Still no search.) A rational unit complex number is
`(a^2-b^2 + 2ab i)/(a^2+b^2)` (standard parametrisation; hand), so `w` is a Pythagorean
rotation. ∎

**The normal form for counting (for S3).** From the proof: the invariants of a planar
orbit are (a) the mass ratios `m_i/m_1`, which `G_Q` leaves fixed; (b) the class of `m_1` in
`Q_{>0}/Q^{*2}`, which `M_mu` leaves fixed; (c) the class of `|p_1|^2` in
`Q_{>0}/Q^{*4}` (from step 2: `L_lam` multiplies it by `lam^4`); (d) the rest of the data, after those normalisations, which is an arbitrary finite list of
rationals. So each orbit meets the set where `m_1` is a squarefree positive integer and
`|p_1|^2` is fourth-power free. That representative is unique only up to the finite
relabelling group and the residual freedom; I have not shown more. (Statements (c) and (d) are by the proof of Proposition 5; the "unique representative"
claim is by hand and I have not written it out beyond this.)

## 7. Named sorries and hand joins

Program `c3-p2-s2-l2-rational-symmetry-closure.chem.py`; `uv run chemlean --sorries`
lists 4 named sorries:

1. `the_flow_commutes_with_G_Q_up_to_a_time_reparametrisation`: section 2 (J-a).
2. `parabolic_final_escape_is_kept_by_each_generator`: section 3 (J-e).
3. `sigma_has_positive_radial_speed_so_time_reversal_leaves_z_sec`: H16 (e) (J-b).
4. `z_or_z_sec_is_in_finitely_many_orbits_or_not`: whether `Z / G_Q` is finite; open.

Hand steps with no program: the induction on `k` in Theorem 2 (b); the spatial rotation
of infinite order; the standard parametrisation of rational unit complex numbers; the
passage from the norm identity of Theorem 2 (a) to "pairwise different"; the uniqueness of
the normal form; J-d.

## 8. Result

| Claim of the lemma | Status |
| --- | --- |
| Z (and a rotation-invariant `Z_sec` at fixed S) is closed under rotations, translations, boosts, relabellings | **Proved** (sections 1 to 3), conditional on J-a, J-e. Z defined by relative quantities. |
| Z is closed under `L_lam`, `M_mu` | **Proved** for `lam, mu > 0`. **False as worded** for `lam < 0` (time reversal) in the section set (Proposition 4). |
| `Z_sec(K, S)` is closed under scalings | **Not true as stated**: the scaling leaves the family K and the range `S >= S0` (section 4). The right statement is for Z, or for the scaled family. |
| Z empty or infinite | **Proved** (Theorem 2), and the same for `Z_sec(K, S)` at fixed S if K is rotation invariant. |
| "No finite exception list unless `Z / G_Q` finite" | **Corrected** (section 6): a finite hard-coded description exists iff `Z = empty` or `Z / G_Q` finite. Finiteness of `Z / G_Q` is **open**. |
| Normal form for counting | **Reduced** to the invariants of section 6, hand. |

The decision problem is not touched: nothing here shows Z is nonempty, finite mod `G_Q`,
or decidable. The result only removes the finite-exception-list escape, as intended.
