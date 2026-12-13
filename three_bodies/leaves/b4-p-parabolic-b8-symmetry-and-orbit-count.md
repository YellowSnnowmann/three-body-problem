# b4-p-parabolic-b8-symmetry-and-orbit-count

Group p-parabolic (node P, node P2, core c3-p2, strategy B). Kind: new-math.
Residuals covered: `p-parabolic-r60` (equivariance up to time reparametrisation),
`p-parabolic-r61` (parabolic escape preserved), `p-parabolic-r62` (time reversal leaves
`Z_sec`), `p-parabolic-r63` (the finite-orbits alternative).
Files: this note and [the program](b4-p-parabolic-b8-symmetry-and-orbit-count.chem.py).
This note **supersedes** the first version of this leaf; it edits no other file.

**Status: proved-conditional.** Every mathematical step is shown by hand and the algebra is
checked in exact fractions. Two analytic joins (`J-a`, `J-b`) and one open arithmetic
question (the finiteness of `Z/G_Q`) are the named sorries, so the program lists **three**
sorries (the first version listed four: the `H16(e)` dependency of `r62` is now removed, see
section 6). `strict_closed` is **false**. Three things are new here over the first version:

- `r62` is made **unconditional** by adopting the definition of `Z_sec` that the source
  leaf `c3-p2-s2-l1` actually uses (`0 < v <= vmax`); the `H16(e)` interface that the first
  version carried is not needed for it.
- **The spatial orbit test is closed** (Proposition 6). The first version left it open,
  calling it "Witt-type facts, not read". It is elementary: the Householder reflection
  construction gives a rational element of `SO(3,Q)` and the planar two-reflection
  construction gives the rational rotation in the perpendicular plane.
- **The finiteness of `Z/G_Q` is given a precise obstruction** (Theorem G): the
  `G_Q`-action alone forces no orbit count, so `r63`'s finiteness is exactly the arithmetic
  of which rational starts escape parabolically (the `Q1` content), not a structural
  question. This is the "finite exception list" clause of the lemma made precise and closed
  as far as it can be.

A second repair round (independent verdict) applied prose fixes only, touching no claim:
Theorem G's distinctness uses the strictly increasing largest ratio `2+j` (already fixed);
Proposition 6 now lists the **four** independent relative data, not six; Theorem B states the
reverse implication so the closure is two-sided; and the mod-5 induction and Pythagorean
parametrisation are now listed as hand joins (J-e, J-f). Reading (R1) of `Z_sec` is confirmed
against `c3-p2-s2-l1` `D_sec` (`0 < v <= vmax`, line 38 there) and kept.

## Joins by reading, and sources

- [`c3-p2-s2-l2-rational-symmetry-closure`](c3-p2-s2-l2-rational-symmetry-closure.md):
  **read in full.** The source. Its corrected statement, its generator table, its
  empty-or-infinite argument, its two corrections and its planar orbit test are re-derived
  here; the two readings of `Z_sec` are separated.
- [`c3-p2-s2-l1-decidable-iff-computable-separation`](c3-p2-s2-l1-decidable-iff-computable-separation.md):
  **read in full.** Definitions of `D_sec`, `Z_sec`, `Delta`, and the outward condition
  `0 < v <= vmax`. These fix reading (R1) below.
- [`CORE-c3-p2`](CORE-c3-p2.md): **read in full.** The setting, `Q1`, `Q2`, `Z`, `Z_sec`.
- [note 16](../notes/16-b-radial-graph.md): **read**, opening and sections 1 and 2 (the
  hand proof is under review). It gives one critical speed `v*`, `v* in [1/sqrt S, 3/sqrt S)`
  at `R = S`. This is note 16's `H16(e)`; it is used here only to record the second reading
  (R2) of `Z_sec`, not in any theorem (section 6).
- [`r2-g5-p2-rational-points-on-sigma`](r2-g5-p2-rational-points-on-sigma.md) section 3.1:
  **read.** "Scaling maps Sigma to Sigma with a different `S` ... It never creates one."
  Made exact in Theorem D.
- [`b4-p-parabolic-b7`](b4-p-parabolic-b7-zq-and-rational-points-reduction.md):
  **read**, header and its section on `Z_Q` (`Z_Q` is `Sigma^0_2`-complete over the H16 class;
  `Q1` open). It gives a "structure does not decide it" statement for the H16 graph class, by a
  different route from Theorem G here.
- [`b9`](b4-p-parabolic-b9-monotonicity-and-algebraic-exhaustion.md),
  [`b10`](b4-p-parabolic-b10-relativization-and-witness-dimension.md),
  [`b1`](b4-p-parabolic-b1-stable-manifold-and-integral-structure.md): **headers read.** They
  carry the other c3-p2 obstructions (`b10`: the `Pi^0_1` barrier is about the encoding, not a
  fixed field; `b1`: `GL` needs a datum outside H16). No conflict.
- `LEAF_B.md` (nodes P1 to P3), `CONTINUE.md`, `leaves/README.md`, `ROUND2.md` (g5-p2),
  `B-NONH-AUDIT.md` section 8: **read.**
- Witt's extension theorem, Hasse-Minkowski, unique factorisation in `Z[i]`: **named from
  memory, not read, and not used.** The orbit tests are elementary and explicit.
- Picard-Lindelof uniqueness for analytic ODEs: **textbook**, not a paper; used in Theorem A.

Hand joins that no program checks: **(J-a)** the flow conjugacy (section 2, chain rule plus
uniqueness); **(J-b)** the transfer of the limits (section 3); **(J-c)** the definition of
`Z` by relative quantities (section 0); **(J-d)** the family `K` of note 16 is rotation
invariant as a set of inner shapes and is tied to the mass and inner-energy data
(Corollary C', Theorem D); **(J-e)** the mod-5 induction that gives `(3+4i)/5` infinite
order for every `k` (the program checks the one-step invariant and the first six powers;
"for all `k`" is the induction by hand, Corollary C'); **(J-f)** the Pythagorean
parametrisation of every rational planar rotation (the program checks that each such matrix
is orthogonal and rational; surjectivity onto the rational rotations is standard hand
algebra, section 1).

## 0. Setting and definitions

Planar (`d = 2`) or spatial (`d = 3`) Newtonian three-body problem, `G = 1`. A **start** is
`z = (m, X, V)`, `m in Q_{>0}^3`, `X, V in (Q^d)^3`, positions pairwise distinct. Newton's
equations are `X_i'' = sum_{j != i} m_j (X_j - X_i)/|X_j - X_i|^3`.

**Kind P; `Z` (join J-c).** `z in Z` iff the maximal solution exists for all `t >= 0` without
collision and there is a proper partition `{A, B}` of `{1,2,3}` with, writing
`C_A = (sum_{i in A} m_i X_i)/(sum_{i in A} m_i)` and `C_B` likewise,

    |C_B(t) - C_A(t)| -> infinity   and   |C_B'(t) - C_A'(t)| -> 0   as t -> infinity.

Only relative quantities enter. The specific Chazy form ("one body leaves, the other two stay
a bound pair that never hits") is the case `A = {i}`, `B = {j,k}` with the inner pair energy
negative. Both conditions are relative and both are handled in section 3.

**`G_Q` and its positive part.** `G_Q` is the group generated by

| Generator | Action on `(m, X, V)` | Time change |
| --- | --- | --- |
| rotation `Rot` (planar: `(a^2-b^2+2ab i)/(a^2+b^2)`, `a,b in Q`; spatial: `SO(3)(Q)`) | `X -> Rot X`, `V -> Rot V`, `m` fixed | none |
| length scaling `L_lam`, `lam in Q_{>0}` | `X -> lam^2 X`, `V -> V/lam`, `m` fixed | `t -> lam^3 t` |
| translation `T_a` | `X_i -> X_i + a` | none |
| boost `B_u` | `V_i -> V_i + u` | none |
| relabelling `P_sigma` | permute `(m_i, X_i, V_i)` together | none |
| mass scaling `M_mu`, `mu in Q_{>0}` | `m -> mu^2 m`, `V -> mu V`, `X` fixed | `t -> t/mu` |

The **positive part** `G_Q^+` is the subgroup with `lam, mu > 0` and `det = +1` rotations.
Each generator is a bijection of the rational starts onto itself with a rational inverse of
the same kind. Time reversal `T: (X, V) -> (X, -V)` is **not** in `G_Q^+`; and `L_lam` for
`lam < 0` equals `T` composed with `L_|lam|` (program:
`a_negative_lam_flips_the_radial_speed_which_is_time_reversal`).

**Section and the two readings of `Z_sec`.** On the section `R = S`, `Y` is the outer Jacobi
vector, `R = |Y|`, `V = v e + b/S` with `e` unit and `b` perpendicular to `e`, and
`v = R' = (Y . V)/|Y|` is the outer radial speed. Two readings are used:

- **(R1, the definition of `c3-p2-s2-l1`.)** `Z_sec(K, S)` is the set of rational starts of
  the labelled kind (inner pair `{1,2}`, outer body 3, inner data in the family `K`,
  `|Y| = S`) with `Delta = v - v*(d; S) = 0` **and** `0 < v <= vmax`. This is `D_sec` of the
  l1 leaf with `Delta = 0`.
- **(R2, the literal reading of `c3-p2-s2-l2`.)** the whole rational zero set on the labelled
  section, with no `v > 0` restriction.

Section 6 shows the two readings give the same `r62` conclusion, but (R1) makes it a
one-liner while (R2) needs note 16's `H16(e)`. I adopt (R1), which is the source's
definition.

## 1. The generators are rational bijections (r60, part 1)

Each generator has a rational parameter and a rational inverse of the same kind: `Rot^{-1}` is
the rotation by the conjugate unit complex number (or the transpose in `SO(3)(Q)`;
`L_lam^{-1} = L_{1/lam}`, `T_a^{-1} = T_{-a}`, `B_u^{-1} = B_{-u}`, `P_sigma^{-1} =
P_{sigma^{-1}}`, `M_mu^{-1} = M_{1/mu}`. So `G_Q^+` acts by bijections of the rational starts.
The scalings commute: `L_lam M_mu` acts by `(m, X, V) -> (mu^2 m, lam^2 X, (mu/lam) V)`.

The program checks the algebra of the action:

- a Pythagorean rotation has unit entries and keeps dot and cross products, so `det = +1` and
  the spin `Y x V` is kept (`a_pythagorean_rotation_has_unit_entries`,
  `a_pythagorean_rotation_keeps_the_dot_product`,
  `a_pythagorean_rotation_keeps_the_cross_product`); `(3+4i)/5` is such a rotation with
  `(a,b) = (2,1)` (`the_three_four_five_rotation_is_a_pythagorean_rotation`);
- `x -> lam^2 x`, `t -> lam^3 t` maps the pair acceleration `m D/|D|^3` to itself
  (`length_scaling_maps_the_pair_acceleration_to_the_pair_acceleration`); `m -> mu^2 m`,
  `t -> t/mu` likewise (`mass_scaling_maps_the_pair_acceleration_to_the_pair_acceleration`);
- `F = |V|^2 - 2K/S` is multiplied by `lam^{-2}` under `L_lam` and by `mu^2` under `M_mu`, so
  the Kepler parabola level `F = 0` is kept
  (`length_scaling_multiplies_the_outer_energy_by_lam_to_the_minus_two`,
  `mass_scaling_multiplies_the_outer_energy_by_mu_squared`);
- translations and boosts leave the pair differences `X_i - X_j` and relative velocities
  unchanged (`translation_leaves_pair_differences_unchanged`,
  `a_boost_leaves_pair_differences_unchanged`).

## 2. Flow equivariance (r60, part 2; join J-a)

**Theorem A.** *For each `g in G_Q^+` there is `c_g in Q_{>0}` and a rational bijection (also
called `g`) of starts such that: if `x(t)` is the maximal solution from `z` on an interval
`I`, then the maximal solution from `g z` is `y(t) = g_lin(x(t/c_g))` on `c_g I`, where
`g_lin` is the linear part on positions. Consequently `g` maps orbits to orbits, preserves
the future half-line (`c_g > 0`), preserves noncollision, and maps collision times to
collision times.*

*Proof.* For each generator, direct computation shows that `y(t) = g_lin(x(t/c_g))`
satisfies Newton's equations with the new masses and the initial data `g z`:

- `L_lam`: `y = lam^2 x(t/lam^3)`, so `y'' = lam^2 lam^{-6} x''(t/lam^3) = lam^{-4} x''`; the
  right side for `y` is `m (lam^2 D)/(lam^2 d)^3 = lam^{-4} m D/d^3`, equal by the checked
  identity. Initial data `(lam^2 X, V/lam)`.
- `M_mu`: `y = x(mu t)`, masses `mu^2 m`; `y'' = mu^2 x''(mu t) = mu^2 m D/d^3 =
  (mu^2 m) D/d^3`. Initial data `(X, mu V)`.
- rotation: `y = Rot x(t)`; `Rot` is linear and orthogonal, so `|Rot D| = |D|` and the
  equation is invariant. Translation, boost, relabelling: the differences `X_j - X_i` are
  unchanged (boost: `(X_j + u t) - (X_i + u t) = X_j - X_i`), and the equations are symmetric
  under a simultaneous relabelling.

The right side of Newton's equations is real-analytic on the open set where all positions are
distinct. By the Picard-Lindelof uniqueness theorem for such a field, a solution with the
given initial data is unique, so `y` is the solution from `g z`. The time change `t -> c_g t`
with `c_g > 0` is a bijection of `[0, infinity)` onto itself and of each maximal interval onto
a maximal interval, so existence for all `t >= 0` and noncollision are preserved. QED (join
J-a; program: `the_flow_commutes_with_each_generator_up_to_a_time_reparametrisation`).

## 3. Parabolic final escape is preserved (r61; join J-b)

**Theorem B.** *If `z in Z` then `g z in Z` for every `g in G_Q^+`. Hence `Z` is
`G_Q^+`-invariant.*

*Proof.* Cluster centres are affine in the positions with weights `m_i`; under `g` the
difference of two centres is multiplied by a positive constant `k_1(g)` and its derivative by
a positive constant `k_2(g)`:

| `g` | `k_1` on `C_B - C_A` | `k_2` on `C_B' - C_A'` |
| --- | --- | --- |
| rotation | `1` | `1` |
| `L_lam` | `lam^2` | `1/lam` |
| `M_mu` | `1` (weights `mu^2 m_i` give the same centres) | `mu` |
| translation, boost | `1` | `1` |
| relabelling | `1` (the split is carried) | `1` |

For `L_lam` the position factor is `lam^2` and the velocity factor is `lam^2/lam^3 = 1/lam`;
for `M_mu` positions are fixed and velocities are multiplied by `mu` (the program checks the
position and velocity scalings). All constants are positive. The time change is `t -> c_g t`
with `c_g > 0`, so `t -> infinity` is preserved. Therefore `|C_B - C_A| -> infinity` becomes
`k_1 |C_B - C_A| -> infinity`, and `|C_B' - C_A'| -> 0` becomes `k_2 |C_B' - C_A'| -> 0`. For
the Chazy form, the inner pair relative energy `E = |v_rel|^2/2 - (m_1+m_2)/|r_rel|` is
multiplied by a positive constant (`lam^{-2}` under `L_lam`, `mu^2` under `M_mu`, `1`
otherwise), so its sign, the boundness and the absence of a collision are preserved; the
inner distance is multiplied by a positive constant. QED (join J-b; program:
`parabolic_final_escape_is_kept_by_each_generator`).

The implication is two-sided, so it is an invariance and not only a forward closure:
`G_Q^+` is a group, so `g^{-1} in G_Q^+`, and the same argument with `g^{-1}` gives that if
`g z in Z` then `z = g^{-1}(g z) in Z`. Hence `z in Z` iff `g z in Z` for every
`g in G_Q^+`.

**Remark.** This is why `Z` must be defined by relative quantities: a boost changes the
absolute speed of a body, so a definition using absolute speeds would not be closed. In the
centre-of-mass frame (`sum m_i X_i = sum m_i V_i = 0`) translations and boosts are quotiented
out.

## 4. Z is empty or infinite

**Theorem C.** *If `Z` is nonempty then `Z` is infinite. More exactly, if `z in Z` then the
orbit `{ L_{2^j} z : j = 1, 2, ... }` is an infinite subset of `Z`.*

*Proof.* Positions are pairwise distinct, so some relative position `p = X_i - X_j` is
nonzero. `L_{2^j}` sends `p` to `4^j p`, and the norms `4^j |p|` are pairwise distinct, so
the starts `L_{2^j} z` are pairwise distinct. Each lies in `Z` by Theorem B. QED (program:
`a_scaling_other_than_one_moves_every_nonzero_position`).

**Corollary C'.** *If the family `K` is rotation invariant (join J-d) and `Z_sec(K, S)` is
nonempty, then `Z_sec(K, S)` is infinite; rotations alone give an infinite orbit at fixed
`S`.*

*Proof.* Take the planar rotation `Rot = (3 + 4 i)/5`, a Pythagorean rotation in `G_Q^+`. It
preserves `S`, the masses, the split, the outward half-line `0 < v <= vmax` and `Delta` (it
rotates `d`, and `v*(Rot d; S) = v*(d; S)` by J-d), so it preserves `Z_sec(K, S)` under
either reading. It has infinite order: if `(3 + 4 i)^k = 5^k` for some `k >= 1`, write
`(3 + 4 i)^k = a_k + b_k i`; then `a_{k+1} + 2 b_{k+1} = (a_k + 2 b_k) + 10 a_k`, so
`a_k + 2 b_k = 1 mod 5` for all `k` (it is `1` at `k = 0`), while `5^k + 2 * 0 = 0 mod 5`
for `k >= 1`, a contradiction (program:
`the_class_mod_five_of_a_plus_two_b_is_kept_by_multiplying_with_three_plus_four_i`,
`the_three_four_five_rotation_has_no_finite_order_below_six`). Hence `Rot^k != 1`, so
`Rot^k p != p` for `p != 0`, and the starts `Rot^k z` are pairwise distinct. The spatial case
is the same on a nonzero coordinate pair. QED (join J-d).

## 5. Z_sec and its stabilizer

**Theorem D.** *Let `H_sec` be the subgroup of `G_Q^+` that preserves the labelled section data
(`S`, the family `K`, the split `{1,2} | {3}`). Then*

- *(a) `H_sec` contains the rotations, the translations, the boosts, and the swap `1 <-> 2`
  (with the masses carried, or equal masses). These preserve `Z_sec(K, S)`: they preserve
  `S`, the masses, the split, the outward half-line, and `Delta` (the relative data are
  unchanged or rotated, and `v*(Rot d; S) = v*(d; S)`).*
- *(b) If `Z_sec(K, S)` is nonempty then it is **not** closed under `L_lam` for `lam != 1` or
  under `M_mu` for `mu != 1`. `L_lam` sends a point with `|Y| = S` to one with
  `|Y| = lam^2 S != S`, and it multiplies the inner Kepler energy by `lam^{-2}` and the inner
  size by `lam^2`, leaving the family `K`. `M_mu` changes the masses by `mu^2`. Both act, so
  the image of a nonempty `Z_sec(K, S)` is not contained in it.*
- *(c) Hence for `lam != 1` with `lam > 0`, `Z_sec(K, S) cap L_lam(Z_sec(K, S)) = empty`, and
  `Z_sec` is closed under `H_sec` but not under all of `G_Q^+`. A relabelling that moves the
  outer body into the pair is also outside `H_sec`: it sends a start of `Z_sec(K, S)` to a
  start of `Z` under a different labelled split.*

*Proof.* (a) is section 2 with `Delta` preserved. (b) is the scaling of `|Y|` and of the
masses; the family `K` of note 16 is a compact set of inner Kepler states with energy bounded
away from zero and inner size bounded, and `L_lam`, `M_mu` change those quantities (join J-d).
(c) follows from (b), using that `Z_sec(K, S)` is nonempty. **Note the nonemptiness caveat:**
if `Z_sec(K, S)` is empty it is closed under every map, vacuously (program:
`the_empty_set_is_closed_under_every_map`). QED.

**Remark.** This is the exact sense of "closed only under the subgroup that preserves the
family": when `Z_sec` is nonempty the stabilizer is strictly smaller than `G_Q^+`, and the
scalings are outside it. It is not a claim that a scaling is not a symmetry of `Z` itself
(Theorem B: it is).

## 6. Time reversal leaves Z_sec (r62)

Let `T` be velocity reversal, `(X, V) -> (X, -V)`. On the section it fixes the positions and
negates the velocities, so it sends the outer radial speed `v = (Y . V)/|Y|` to `-v`. Recall
`L_lam = T` composed with `L_|lam|` for `lam < 0`.

**Theorem E.** *`T(Z_sec) cap Z_sec = empty`.*

- *(i) Under reading (R1) (`Z_sec` is a subset of the outward states `0 < v <= vmax`), the
  conclusion is **unconditional**: `T` sends `v > 0` to `-v < 0`, and `-v` is not in
  `(0, vmax]`, so `T(Z_sec)` misses the whole outward half-line, hence `Z_sec`.*
- *(ii) Under reading (R2) (`Z_sec` is the whole rational zero set on the labelled section),
  note 16's `H16(e)` gives `v* in [1/sqrt S, 3/sqrt S)`, so every point of `Z_sec` has
  `v = v* > 0`; then (i) applies. This is a variant, not used in the proof below.*

*Proof (R1).* `T` acts on the section by `v -> -v` (program:
`time_reversal_sends_a_positive_radial_speed_out_of_the_outward_half_line`); `v > 0` gives
`-v < 0`, and `-v` is not in `(0, vmax]`. So `T(Z_sec) cap {0 < v <= vmax} = empty`, and since
`Z_sec` contains only outward states, `T(Z_sec) cap Z_sec = empty`. QED. (Under reading (R2)
this is part (ii), conditional on `H16(e)`, note 16, a hand proof under review.)

**Corollary E'.** *A negative length scaling (`lam < 0`) is not a symmetry of `Z_sec`: it
equals `T` composed with `L_|lam|`, and `T(Z_sec)` misses `Z_sec`. So the group must be the
positive part, `lam, mu > 0`.*

**Why the first version needed more.** The first version carried `H16(e)` as a named sorry
because it also treated reading (R2). The source definition of `Z_sec`
([`c3-p2-s2-l1`](c3-p2-s2-l1-decidable-iff-computable-separation.md) `D_sec`) is (R1):
`0 < v <= vmax` is part of the set. Under (R1), `r62` needs no interface at all, so the sorry
is removed.

## 7. Orbit membership: the planar and spatial tests (r63, decidability)

Both tests fix one of the finitely many relabellings and work in relative coordinates
(quotienting translations and boosts, which act on the absolute frame only). In relative
coordinates `g` acts by `(m, p_k, q_k) -> (mu^2 m, rho R p_k, sigma R q_k)`, where `p_k, q_k`
are relative positions and velocities, `R` is a rotation, `rho = lam^2 > 0`, `sigma = mu/lam
> 0`. Translations and boosts are quotiented out completely, so `z' in G_Q z` for rational
starts iff the relative data match up to a relabelling, `mu`, `lam` and `R`.

**Lemma 1 (Householder reflection).** *For rational vectors `u, w in Q^d` with `u != w` and
`|u| = |w|`, the reflection `s(x) = x - 2 (x . d)/(d . d) d`, `d = u - w`, is rational, has
`det = -1`, and sends `u` to `w`.* *Proof.* `d . d = |u - w|^2 = 2(|u|^2 - u . w) = 2 (u . d)`
since `|u|^2 = |w|^2`; so `2 (u . d)/(d . d) = 1` and `s(u) = u - d = w`. The reflection
preserves the norm (program: `the_householder_reflection_is_an_isometry`,
`the_householder_reflection_maps_u_to_w_when_the_norms_match`). QED.

**Lemma 2 (rational rotation in a rational plane).** *Let `(Pi, B)` be a positive-definite
rational plane and `a, b in Pi(Q)` with `B(a) = B(b)`, `a != 0`. Then there is `S in
SO(B)(Q)` with `S a = b`.* *Proof.* By Lemma 1 the reflection `s_{a-b}` maps `a` to `b`
(rational, `det = -1` on `Pi`); composing with the reflection in the rational line `Q b`
(fixes `b`, `det = -1`) gives `det = +1`. Both reflections are rational. QED.

**Proposition 5 (planar orbit test).** *Given two planar rational starts `z, z'`, whether
`z' in G_Q z` is decidable.*

*Proof.* The plane is 2-dimensional, so `SO(2,Q)` acts simply transitively on the nonzero
vectors of a given length. Pick `p_1 != 0`.

1. `mu^2 = m'_1/m_1`: a rational positive square, or reject. Then all `m'_i = mu^2 m_i` is
   checked (program: `the_planar_orbit_test_forces_the_mass_scaling_to_be_a_rational_square`).
2. `p'_1 = rho w p_1` gives `|p'_1|^2 = rho^2 |p_1|^2`
   (program: `the_planar_orbit_test_forces_the_modulus_ratio_to_be_a_rational_fourth_power`).
   So `rho^2 = |p'_1|^2/|p_1|^2` is rational; take the positive root `rho` (or reject if
   `rho^2` is not a rational fourth power, since `rho = lam^2` must be a rational square).
   Then `lam` is determined and `w = p'_1/(rho p_1)`, a rational unit complex number.
3. `sigma = mu/lam` is determined. Check `p'_k = rho w p_k` and `q'_k = sigma w q_k` for all
   `k`. Accept iff all hold.

Every choice is forced, so there is no search. QED.

**Proposition 6 (spatial orbit test).** *Given two spatial rational starts `z, z'`, whether
`z' in G_Q z` is decidable.*

*Proof.* Here `SO(3,Q)` acts on the nonzero vectors with a 1-dimensional stabilizer (the
rotations about the vector), so the first vector does not determine `R`; a second datum is
needed. Pick `p_1 != 0`.

1. `mu^2 = m'_1/m_1`, a rational positive square; check `m'_i = mu^2 m_i`.
2. `rho^2 = |p'_1|^2/|p_1|^2`, a rational fourth power; `rho = lam^2`, `lam = sqrt(rho)`.
3. By Lemma 1 there is `R_0 in SO(3,Q)` with `R_0 p_1 = p'_1/rho`: take the Householder
   reflection `s_{p_1 - p'_1/rho}` and, to fix the determinant, compose with the reflection
   with normal `(p'_1/rho) x w_0` for a rational `w_0` not parallel to `p'_1/rho`. Both are
   rational and the composite is in `SO(3,Q)` (program:
   `a_rational_so3_element_maps_u_to_w_when_the_norms_match`,
   `a_cross_product_is_perpendicular_to_both_factors`). Now any `R` with `R p_1 = p'_1/rho` is
   `R = R_0 S` with `S in SO(3,Q)` fixing `p_1` (a rotation of the rational plane `p_1^perp`).
   With translations quotiented out (the absolute frame removed), the relative data are
   **four** vectors, not six: taking body 1 as the anchor, the two relative positions
   `p_1 = X_2 - X_1`, `p^{(2)} = X_3 - X_1` and the two relative velocities
   `q^{(2)} = V_2 - V_1`, `q^{(3)} = V_3 - V_1`. Label them `d_1 = p_1, d_2 = p^{(2)}, d_3 = q^{(2)}, d_4 = q^{(3)}`,
   with the position scaling `rho` on `d_1, d_2` and the velocity scaling `sigma` on
   `d_3, d_4`, and put `xi_j = R_0^{-1}(d'_j / c_j)`. The conditions `R d_j = d'_j/c_j`
   become `S d_j = xi_j` for all `j`; note `d_1 = p_1` and
   `xi_1 = R_0^{-1}(R_0 p_1) = p_1`.
4. Let `j*` be the first index `in {2, 3, 4}` with the component of `d_{j*}` perpendicular
   to `p_1` nonzero. Then `S` is uniquely determined: it is the rotation of the rational plane
   `p_1^perp` taking `perp(d_{j*})` to `perp(xi_{j*})`, which exists and is rational by
   Lemma 2 (and exists only if `B(perp d_{j*}) = B(perp xi_{j*})` and the `p_1`-components
   match). Then check `S d_j = xi_j` for every remaining datum. If no such `j*` exists
   (every datum is parallel to `p_1`), take `S = Id` and check `d_j = xi_j` for all `j`.
5. `sigma = mu/lam` is determined; accept iff all the checks hold.

Every choice is forced, so there is no search. The spatial case thus **closes**: it needs
one extra forced datum, not a Witt existence search. QED.

## 8. Finite exception lists and the orbit count (r63)

A decision procedure for `Z` of the form "answer by a finite list of exceptions" is one of:

- **(E1)** `Z` is a finite set;
- **(E2)** `Z = G_Q z_1 cup ... cup G_Q z_r` for finitely many explicit rational `z_i`, i.e.,
  `Z / G_Q` is finite.

**Theorem F.** *(a) `E1` holds iff `Z = empty` (by Theorem C). (b) `E1 or E2` holds iff
`Z / G_Q` is finite. (c) If `Z / G_Q` is finite and orbit membership in `G_Q` is decidable on
rational starts (Propositions 5 and 6), then `Z` is decidable: check `z in G_Q z_i` for each
`i`. (d) Whether `Z / G_Q` is finite is open.*

*Proof.* (a) Theorem C. (b) `E1` gives a finite `Z`, which has finitely many orbits; `E2` gives
`Z / G_Q` contained in the `r` orbits of the `z_i`. Conversely if `Z / G_Q` is finite, pick one
rational representative per orbit (`Z` consists of rational starts), giving `E2`. (c) is
immediate. (d) see Theorem G. QED (program:
`a_finite_union_of_orbits_has_finitely_many_orbits`).

**Theorem G (the obstruction: the orbit count is not structural).** *The hypothesis "`Z` is a
nonempty `G_Q`-invariant set of rational starts" forces no orbit count: there are such sets
with `Z / G_Q` of size `1` and with `Z / G_Q` infinite.*

*Proof.* The unordered multiset of mass ratios `{ m_i/m_j }` is a `G_Q`-invariant: a rotation,
a translation, a boost and `L_lam` fix the masses; `M_mu` multiplies each by `mu^2` and
`(mu^2 m_i)/(mu^2 m_j) = m_i/m_j`; a relabelling permutes the three ratios (program:
`the_mass_ratio_multiset_is_kept_by_every_generator`).

- Size `1`: take any rational start `z_0` with distinct positions (e.g. masses `(1,2,3)`) and
  `A = G_Q z_0`. Then `A` is `G_Q`-invariant and `A / G_Q` has one element.
- Infinite: the family `z_j` has masses `(1, 2, 2+j)`. Its full ratio multiset
  `{1/2, 2, 1/(2+j), 2+j, 2/(2+j), (2+j)/2}` has largest element `m_3/m_1 = 2+j`, which is
  strictly increasing in `j`, so the multisets for different `j` are pairwise distinct and
  `z_1, z_2, z_3, ...` lie in pairwise different `G_Q`-orbits (program:
  `mass_ratio_multisets_of_the_family_are_pairwise_distinct` checks the multisets for
  `j = 1, 2, 3` and that the largest element is `2+j`). Their union `B = union_j G_Q z_j`
  is `G_Q`-invariant with infinitely many orbits (program:
  `a_g_invariant_set_can_have_one_or_infinitely_many_orbits`).

Both `A` and `B` consist of valid rational starts. So invariance under `G_Q` and nonemptiness
do not bound the orbit count, and no proof that uses only the `G_Q`-action can decide whether
`Z / G_Q` is finite. QED.

**What Theorem G does and does not say.** It does **not** prove `Z` nonempty (that is `Q1`).
It says the finiteness of `Z / G_Q` is not answerable from the symmetry structure: it is
determined by the arithmetic of `Z` itself (which rational starts escape parabolically), not
by the group acting. The group action alone provides only the alternatives "empty" and
"infinite" (Theorem C), never a finite nonempty orbit count; so no proof that uses only the
`G_Q`-action can settle it. This is the precise form of the lemma's "the finite-orbits
alternative needs finiteness".

## 9. What is joined by reading

- **J-a** (Theorem A): the passage from the checked vector-field identities to the flow, by
  the chain rule and uniqueness of solutions of the noncollision ODE. Hand, standard.
- **J-b** (Theorem B): the transfer of the limits `|C_B - C_A| -> infinity`,
  `|C_B' - C_A'| -> 0` along the conjugacy. Hand.
- **J-c** (section 0): the definition of `Z` by relative quantities. A reading, fixed here.
- **J-d** (Corollary C', Theorem D): the family `K` of note 16 is rotation invariant as a set
  of inner shapes, and is tied to the mass and inner-energy data. Not checked; it is how the
  P2 leaves read "a compact family of Kepler states with energy bounded away from 0".
- **J-e** (Corollary C'): the induction on `k` giving `a_k + 2 b_k = 1 mod 5` for every `k`,
  hence `(3+4i)^k != 5^k`. The program checks the one-step identity and the first six powers;
  the "every `k`" step is the induction by hand.
- **J-f** (section 1): the Pythagorean parametrisation of every rational planar rotation. The
  program checks the forward direction (a Pythagorean matrix is orthogonal, rational, with
  unit entries); that every rational rotation arises this way is standard hand algebra.

## 10. Program and checks

```sh
uv run chemlean three_bodies/leaves/b4-p-parabolic-b8-symmetry-and-orbit-count.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-p-parabolic-b8-symmetry-and-orbit-count.chem.py
```

Result, recorded exactly:

- `uv run chemlean`: the program's own print line, then
  `not finished (32 theorems; resting 3 on sorry, 16 on assumptions)`, exit 0. No false
  claim.
- `--sorries`: lists exactly three named sorries:
  `the_flow_commutes_with_each_generator_up_to_a_time_reparametrisation` (J-a),
  `parabolic_final_escape_is_kept_by_each_generator` (J-b),
  `whether_z_mod_g_q_is_finite` (the open finiteness of `Z/G_Q`, shown by Theorem G not to be
  decidable from the action alone). The 16 "on assumptions" are the `given` hypotheses of the
  inequality lemmas, each shown for all reals under its hypotheses.
- `uv run ruff check` and `uv run ruff format --check`: pass.
- No float run. `general_theorem.chem.py --sorries` was not run: no file there changed. This
  file changes no program of the repository, so the sorry list of `general_theorem.chem.py`
  is unchanged (sole sorry `what_is_left_is_open`).

## 11. Residual ledger and status

| Residual | What it is | Disposition |
| --- | --- | --- |
| `p-parabolic-r60` | equivariance up to time reparametrisation | **proved** (Theorem A; hand join J-a) |
| `p-parabolic-r61` | parabolic escape preserved | **proved** (Theorem B; hand join J-b) |
| `p-parabolic-r62` | time reversal leaves `Z_sec` | **proved unconditionally** under (R1) (Theorem E); (R2) variant on note 16's `H16(e)`, not used |
| `p-parabolic-r63` | the finite-orbits alternative and the orbit count | `E1`/`E2` iff finite **proved** (Theorem F); the orbit test **proved decidable in the plane and in space** (Propositions 5, 6); the finiteness is **obstructed** from being structural (Theorem G) and is **open** as arithmetic (`Q1`) |

`status=proved` and `strict_closed=true` would need every step shown with no sorry and no
read-only join. That is false here: the program lists the hand joins J-a and J-b and the open
finiteness of `Z/G_Q` as named sorries, and J-d is a read-only join (J-e, J-f are hand algebra
the program checks only one step of). So `status=proved-conditional` and `strict_closed=false`.

What is left, most useful first:

1. **The finiteness of `Z/G_Q`** (r63). Theorem G shows it is not a structural question: only
   the arithmetic of which rational starts escape parabolically can settle it. That underlying
   existence content (`Q1`: is there a rational start of kind P) is open, and `b7` shows it is
   `Sigma^0_2`-complete over the H16 class.
2. **J-a and J-b** (r60, r61). Standard ODE facts (flow conjugacy, limit transfer) that the
   chemlean prover does not formalise; they remain hand joins, each stated exactly above.
3. **J-d.** The precise definition of the family `K` (its rotation invariance, its tie to the
   mass and inner-energy data) is a reading of note 16, not checked.
