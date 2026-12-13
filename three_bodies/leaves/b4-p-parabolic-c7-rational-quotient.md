# b4-p-parabolic-c7-rational-quotient

Group p-parabolic (node P, node P2, core c3-p2, strategy C part (iv)). Kind: new-math
(the explicit quotient) plus source audit. Residuals covered of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 8: **p-parabolic-r78** (finite-S analyticity),
**r79** (K semialgebraic, Sigma equivariant), **r80** (the quotient map, corrected to
two-sheeted), **r81** (the height count h^72), **r82** (the spatial SO(3) case). Files: this
note and [`b4-p-parabolic-c7-rational-quotient.chem.py`](b4-p-parabolic-c7-rational-quotient.chem.py)
(39 theorems; 2 named sorries, 12 resting on stated assumptions).

**Status: proved-conditional.** This is the second pass. Against the first pass the changes
are: **r82 is reduced to a single precise statement** — the separation of `SO(3) x R^*` orbits
by its weight-zero invariant ring on `{Y != 0}`, a standard-flavoured invariant-theory fact
whose structural prerequisites (closed orbits, compact slice) are checked but which is not
proved here, with the precise obstruction to the naive compact reduction stated; **J6 (the
count of rational mates) is resolved** with an explicit exponent (`<= 16 H^2`, section 9); and
**J7 (the immersion) is dropped** as an unneeded extra the lemma never asked for (section 12).
The two remaining sorries are the two honest inputs: `AN` (finite-S analyticity, a hypothesis of
the lemma, = C6) and the spatial separation.

What is proved here, up to `AN` (J2) and the hand joins `J1`, `J3`, `J4`:

1. **r79.** `K` is semialgebraic and `Sigma` is equivariant. Rotation invariance of `Sigma` is
   exact (dot and cross of two rotated vectors are fixed). Scaling equivariance is exact
   Newtonian scaling: `Y -> mu^2 Y`, `V -> V/mu`, `t -> mu^3 t` gives `N -> mu^4 N`,
   `R -> mu R`, `p -> p`; by H16 (c), (e) the unique unresolved-forever speed scales the same
   way. The algebra is in the program; the logical step on `v*` is the join `J4`.
2. **r80.** An explicit map `pi` over Q (2 components of `p = q conj(Y)/N`, and the 35 quartics
   in `R = (Y.V, Y x V, Y.u, Y x u)` divided by `N = |Y|^2`) has fibres exactly the `G`-orbits
   up to time reversal (fourth-tensor lemma). On `Sigma`, `Y.V > 0` excludes the reversed
   branch, so `pi` is injective on `Sigma/G` unconditionally. The posed graph clause is
   **false**: `Sigma_red` is a two-sheeted cover of the base `B`, not a graph, and this is now
   a theorem, not a genericity remark.
3. **r81.** A rational state of height `h` maps to a rational point of height at most
   `16 h^64 <= 16 h^72`. The exponent `64` is sharper than the stated `72`.
4. **J6 (new).** A rational `Sigma_red` point has at most `16 H^2` rational mates of height at
   most `H` (section 9).
5. **r82 (reduced, new).** The weight-zero spatial invariants are exactly the invariants of the
   enlarged group `SO(3) x R^*` (the `R_+` scaling extended to negative scalars, whose `-1`
   element is time reversal). Their fibres are the `G`-orbits up to time reversal **provided**
   the invariant ring of `SO(3) x R^*` separates its orbits on `{Y != 0}`; the orbits are
   closed there and the only accumulation is at `Y = 0`, outside the family. That separation is
   the second named sorry. No further spatial input is named: the fibre theorem, the
   two-sheeted cover and the height count transfer from the planar case by the same
   arguments, but that transfer is asserted here, not re-derived.

`strict_closed = false`: `AN` is a named sorry (itself conditional on H16 and unread BFM), the
spatial separation rests on a quoted theorem, and the equivariance, the semialgebraicity of `K`
and the height count are joins made by reading. Nothing is weakened to make a step pass.

This leaf **supersedes the status of**
[c3-p2-s3-l2-symmetry-reduction-over-Q](c3-p2-s3-l2-symmetry-reduction-over-Q.md) (it edits
nothing; it re-derives, sharpens and corrects). The corrections are in section 11.

## 0. Joins by reading, and sources

Read in full this session: `c3-p2-s3-l2-symmetry-reduction-over-Q` (`.md` and `.chem.py`);
`c3-p2-s3-l1-sigma-real-analytic` (`.md` and its sorries);
[CORE-c3-p2.md](CORE-c3-p2.md); [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 8;
[LEAF_B.md](../../LEAF_B.md); [CONTINUE.md](../../CONTINUE.md). Read in part:
`c3-p2-s3-l3-no-semialgebraic-arcs` (header, sections 0 to 1);
[p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md) (sections 0 to 1, the H16
clauses (a) to (f)); [r2-g5-p2-rational-points-on-sigma](r2-g5-p2-rational-points-on-sigma.md)
(sections 0 to 1); [ROUND2.md](ROUND2.md) section g5-p2.

| Source | Status |
| --- | --- |
| note 15 and note 16 (H16) | **not read by me**; read through p2 and c3-p2-s3-l1, the carriers. H16 is a hand proof under review. |
| Baldoma-Fontich-Martin I, arXiv 1603.02533 | **quoted, not read.** Only the source of `AN`, an assumed input here. |
| Pila-Wilkie, Duke 2006; Bhardwaj-van den Dries | **quoted, not read.** The count is applied in [b4-p-parabolic-c8](b4-p-parabolic-c8-pila-wilkie-sparsity.md), not here. |
| Weyl's first fundamental theorem for SO(3) | **quoted, not read.** Used only for the spatial invariant-ring description; nothing in the planar proof rests on it. |
| Invariant theory: the invariant ring of a real group separates its orbits when the orbits are closed (compact case; the reductive closed-orbit case) | **quoted, not read.** This is the r82 input: Kraft, *Geometrische Methoden in der Invariantentheorie*, Kap. II; Procesi, *Lie Groups: An Approach through Invariants and Representations*. Named only; nothing rests on it except the spatial section. |
| o-minimality (definable images, restricted analytic functions) | **textbook, not looked up.** |
| Guardia-Martin-Paradela-Seara, McGehee, Chazy | **quoted, not read.** Named only. |

Hand joins that no program checks:

- **(J1) H16**, as in p2 section 1, clauses (a) to (f). Read.
- **(J2) AN = C6.** `v*` is real analytic on `int(K) x (S0', S1')`, so `Sigma` is a real-analytic
  hypersurface. c3-p2-s3-l1's corrected statement; not proved here.
- **(J3) `K` is semialgebraic and rotation-invariant, and stable under `tau_b`.** Read from
  H16's definition, not checked.
- **(J4) Equivariance of `v*`:** `v*(g M(mu) d; mu^2 S) = mu^(-1) v*(d; S)` wherever both data
  lie in `K`. From the exact scaling symmetry and H16 (c), (e). The algebra is in the program.
- **(J5) The height count.** The two-factor bound is checked; the eight-fold iteration is hand.
- **(J6') The spatial separation** (section 10): the cited invariant-theory theorem, plus the
  closed-orbit check, which is hand.

No float is used anywhere.

## 1. Setting

Planar three-body problem, positive rational masses, `G = 1`, energy `E < 0`, NOHIT, centre of
mass at rest. Jacobi coordinates: inner `(q, u)`, outer `(Y, V)`, each in `R^2`. Write

    N = |Y|^2,   S = |Y|,   W = (Y.V, Y x V),   T = (Y.u, Y x u),   p = q conj(Y) / N,

with `Y x V = y1 v2 - y2 v1`. Let `v = Y.V / S` (radial speed) and `b = Y x V` (outer angular
momentum). The section family is `K x [S0, S1]` of H16: data `d = (q, u, e, b)` with `e = Y/S`,
`S` a coordinate, `v` the section coordinate. `Sigma = {Delta = 0}` is the graph `v = v*(d; S)`
over the base, `v*` the unique unresolved-forever speed (H16 (c), (e)); on `Sigma`,
`Y.V = S v* > 0`.

The symmetry group is `G = SO(2) x R_+`: a rotation `g`, `|g| = 1`, acts on all four vectors by
`z -> g z`; a scaling `M(mu)`, `mu > 0`, acts by `q, Y -> mu^2 (q, Y)` and `u, V -> (u, V)/mu`
(Newtonian scaling, `t -> mu^3 t`). Weights: positions 2, velocities -1; `N` weight 4, each
component of `R` weight 1, `p` weight 0. **Enlarged group** `G' = SO(2) x R_*^*`: the same
formula for every `mu != 0`. Its `mu = -1` element is `M(-1) = tau`, the time reversal
`(u, V) -> (-u, -V)`; the program checks `time_reversal_is_the_negative_scaling_on_the_full_state`
and, on unknowns, `the_scaling_by_minus_one_is_exactly_time_reversal`.

**Why `G'` matters.** A weight-zero invariant is `M(mu)`-invariant for every `mu != 0`, so it is
`G'`-invariant (`every_g_invariant_that_is_also_tau_invariant_is_weight_zero`: `mu^w = 1` for
all `mu` forces `w = 0`). So "the weight-zero invariants" **is** "the `G'`-invariants", and the
fibre theorem is the statement that `pi` separates `G'`-orbits; a `G'`-orbit is a `G`-orbit up to
time reversal. This framing is what makes the spatial case (section 10) a statement about a
single group instead of a parity remark.

## 2. The map pi and its invariance (r80, first half)

Define, on `{Y != 0}`,

    pi(x) = ( Re p, Im p, { R_i R_j R_k R_l / N : 1 <= i <= j <= k <= l <= 4 } ).

There are `C(7,4) = 35` quartics, so `pi` has `2 + 35 = 37` coordinates; it is a rational map
over Q (`the_quotient_map_has_two_plus_thirty_five_coordinates`).

**Theorem 1 (invariance).** `pi` is constant on `G`-orbits and on the `tau`-orbit.

*Proof.* Rotation fixes `N` (a sum of squares), fixes `Y.V` and `Y x V`, hence all four
components of `R` and both components of `p`; so it fixes `pi`
(`rotation_fixes_dot_and_cross_of_two_vectors`, `rotation_fixes_the_outer_norm_squared`,
`rotation_fixes_the_two_components_of_p`). Scaling sends `N -> mu^4 N`, `R -> mu R`, `p -> p`,
so `R^4/N` is fixed (`scaling_fixes_r_fourth_over_n`; the physical stand-in is
`w^4/N = v^4 S^2`, `the_radial_quartic_is_v_fourth_times_S_squared`). Time reversal sends
`R -> -R`, so every quartic `R_i R_j R_k R_l` is fixed and `p` is fixed
(`time_reversal_flips_all_four_components`). QED

**Why the quotient is needed.** `Sigma` is rotation-invariant and the rotation orbit of `Y` is a
circle, a positive-dimensional semialgebraic arc inside `Sigma`, so the algebraic part of
`Sigma` is all of `Sigma` and Pila-Wilkie counts nothing. The quotient by `G` is forced.

## 3. The fibres of pi (r80, second half)

**Theorem 2 (fibres).** If `pi(x) = pi(x')` and `Y, Y' != 0`, then
`x' = g M(mu) tau^e x` for some `|g| = 1`, `mu > 0`, `e in {0, 1}`.

*Proof.* Let `mu = (N'/N)^(1/4) > 0` and `x'' = M(mu) x`, so `N'' = N'`. By Theorem 1,
`pi(x'') = pi(x')`. Both have the same `N`, so the 35 equalities say `R''^{tensor 4} = R'^{tensor 4}`.
By the fourth-tensor lemma below, `R'' = e R'`, `e = +-1`. Choose `g`, `|g| = 1`, with
`Y'' = g Y'` (possible since `|Y''| = |Y'|`). From `p` (and `N'' = N'`): `q'' = g q'`. From
`W'' = e W'`: `V'' = e g V'`; likewise `u'' = e g u'`. Hence `x'' = g tau^e x'`, and
`x' = g^(-1) M(mu) tau^e x`. QED

*Lemma (fourth tensor).* If `R, R'` in `R^4` have equal degree-four monomials, then `R' = +-R`.
The all-equal monomials give `|R'_i| = |R_i|`; if `R_i R_j != 0` then `R_i^3 R_j = R'^3_i R'_j`
gives `sign(R_i) sign(R_j) = sign(R'_i) sign(R'_j)`. The graph on the nonzero indices is
complete, hence connected, so the sign pattern is that of `R` or its negative. QED

The program checks the sign-vector core exhaustively
(`pairwise_sign_products_pin_a_sign_vector_up_to_a_common_sign`, `m = 1..8`), the one-variable
factorisation (`a_fourth_power_of_a_real_number_determines_its_absolute_value`), and the exact
solution set `{+-R}` on a concrete three-vector
(`the_fourth_tensor_of_a_real_vector_fixes_it_up_to_sign`).

## 4. The sign, and injectivity on Sigma/G (r80)

On `Sigma`, `Y.V = S v* > 0` (H16 (e)). Time reversal flips `Y.V`; rotation and scaling keep its
sign. So if `x, x'` in `Sigma` and `pi(x) = pi(x')`, Theorem 2 gives `x' = g M(mu) tau^e x` with
`e = 0`: the branch `e = 1` has `Y' . V' = -mu (Y.V) < 0`, contradicting `x'` in `Sigma`.

**Corollary 3.** `pi` is injective on `Sigma` modulo the `G`-orbits. Unconditional (uses only
Theorem 2 and the sign of `Y.V`).

## 5. Dimension, and the equivariance (r79)

`n = 8`; the base `(d, S)` has dimension `7`; `G` has dimension `2` and acts freely on
`{Y != 0}` (rotation of `Y` alone is free, scaling moves `S`). By `J4`, `Sigma` is
`G`-invariant, so `Sigma/G` has dimension `7 - 2 = 5` and `Sigma_red = pi(Sigma)` has dimension
`5`. The image `B` of the base under its invariants (`p` and the `C(6,4) = 15` quartics in
`(b, T1, T2)`) also has dimension `5`
(`dimension_count_planar`, `the_base_monomials_are_the_degree_four_monomials_in_three_variables`).

**Normality.** `M(-1) = tau`, and `R_*^* = R_+ union (-1) R_+`, so `G' = G` with the single extra
element `tau` (`the_scaling_by_minus_one_is_exactly_time_reversal`). The scaling normalises `N`:
`N(M(mu)x) = mu^4 N(x)`, so `mu = N(x)^(-1/4)` sends `N` to `1` and the slice `{N = 1}` carries
each `G`-orbit once (`the_scaling_normalises_the_outer_norm_squared`). On `{N = 1}` the group
`G'` acts through `SO(2) x {+-1}`, which is **compact**; this is used in section 10.

**r79.** `K` semialgebraic is `J3`. Equivariance is `J4`: the field is exactly
rotation-equivariant and exactly scale-equivariant (program:
`scaling_sends_the_outer_norm_squared_to_the_fourth_power`,
`scaling_multiplies_the_four_components_by_mu`); since `v*` is the unique unresolved-forever
speed, the scaled shot is the critical shot of the scaled data. Both are joins on H16.

## 6. Definability in R_an (r80, clause 4)

Fix a compact semialgebraic box `C` inside the open set of `J2`, `Sigma_C = Sigma ∩ C`. By
`J2`, `Sigma_C` is the graph of a real-analytic `v*` over a compact base, so `v*|C_b` is a
restricted analytic function: definable in `R_an`. `pi` is rational with denominator
`N >= S0^2 > 0`, hence semialgebraic. The image of a definable set under a definable map is
definable, so `pi(Sigma_C)` is definable in `R_an`, of dimension `5`
(`rational_states_have_rational_invariants` for the rationality of `pi`). This is the only place
`AN` is used; clauses (1) to (3) of the lemma need no analyticity.

## 7. Two sheets, not a graph (r80, the correction)

The posed clause "`Sigma_red` is the graph of an analytic function over `B`" is **false**.

The base invariants are even in `(u, b)`: `p` and the 15 quartics in `(b, T1, T2)` are
degree-four, and `(b, T1, T2) -> (-b, -T1, -T2)` leaves every degree-four monomial fixed
(`tau_b_keeps_the_base_invariants_and_the_radial_speed`). Define the involution
`tau_b: (q, u, b, S) -> (q, -u, -b, S)` on the base. It commutes with `G` and is not in `G` (a
rotation fixes `b`, a scaling multiplies it). By `J3` it preserves `K`. So `B` is the quotient
of `base/G` by `tau_b`, and `base/G -> B` is two-to-one over every point whose `tau_b`-pair is
not fixed (the fixed locus is `u = 0, b = 0`).

By Corollary 3, `pi` is injective on `Sigma/G`; and `Sigma` is the graph over the base, so
`Sigma/G = base/G` (via `J4`). Hence `Sigma_red -> B` is two-to-one, and the two `tau_b`-related
`G`-orbits are distinct in `Sigma/G` and stay distinct in `Sigma_red`. The program exhibits a
`tau_b`-pair with the same base image and different `pi` (a quartic with an odd number of `w`
factors flips sign: `the_projection_of_the_quotient_to_the_base_is_two_to_one`;
`a_positive_radial_quartic_separates_two_positive_radial_speeds`).

**Corrected statement.** `Sigma_red` is a two-sheeted (generically) cover of `B`, an analytic
hypersurface of dimension 5, not a graph over `B`. It is isomorphic to the graph of `v*` over
`base/G`; the map `base/G -> B` is the quotient by `tau_b`. Definability and dimension are what
Pila-Wilkie needs; a graph is needed only for the "no semialgebraic arc" step, where the right
object is the analytic manifold `Sigma/G` itself.

## 8. Heights (r81)

Let `x` be a rational state with 8 coordinates `a_i / b_i` in lowest terms, each of height at
most `h` (`|a_i| <= h`, `1 <= b_i <= h`). With `D = b_1 ... b_8 <= h^8`:

- `N D^2 = a_{y1}^2 (D/b_{y1})^2 + a_{y2}^2 (D/b_{y2})^2 <= 2 h^16`, since `D/b_i <= h^7`;
- each component of `R` is a sum of two products of a position and a velocity coordinate, so
  `|R_i| D^2 <= 2 h^16`;
- a quartic `M = R_i R_j R_k R_l` has `|M| D^8 <= (2 h^16)^4 = 16 h^64`;
- `M / N = (M D^8) / ((N D^2) D^6)` with `(N D^2) D^6 <= 2 h^16 h^48 = 2 h^64`;
- `p` has numerator and denominator `<= 2 h^16`.

So `H(pi(x)) <= 16 h^64 <= 16 h^72`. The exponent `64` is sharper than the stated `72`. The
program checks the powers (`the_height_exponents_compose`), the two-factor step
(`a_product_of_two_bounded_denominators_is_at_most_h_squared`), and the bound on one exact state
(`the_exact_sample_respects_the_height_bound`). The eight-fold iteration is `J5`.

## 9. The count of rational mates (J6, resolved)

Over a rational point of `Sigma_red` lie infinitely many rational states, the **mates**. On all
of `{Y != 0}` the fibre of `pi` is `{g M(mu) x, g M(mu) tau x : g in U(1)(Q), mu in Q_+}`
(Theorem 2). On `Sigma` itself the `tau` branch is excluded by `Y.V > 0` (section 4), so the
mates of a `Sigma_red` point are exactly `g M(mu) x` with `g in U(1)(Q)`, `mu in Q_+`, and the
count below is over this branch. The previous passes left the
count of mates of height `<= H` as a named sorry with an unwritten exponent. It is `k = 2` here.

**Height of an orbit element.** Every coordinate of `g M(mu) x` is
`(c a_1 b_2 +- s a_2 b_1) mu^(+-2) / (b_1 b_2)`. With `H(g) = max(|c|,|s|)`,
`H(mu) = max(|p|,|q|)` and every coordinate of `x` of height `<= h`, the numerator of the image
coordinate is at most `2 h^2 H(g) H(mu)^2` and the denominator at most `h^2 H(mu)^2`, so

    H(g M(mu) x)  <=  2 h^2 H(mu)^2 H(g).

Checked symbolically (`the_orbit_element_height_is_bounded_by_the_group_heights`) and on one
exact state (`the_exact_sample_respects_the_orbit_height_bound`).

**The count.** A mate of height `<= H` has `H(mu)^2 H(g) <= A := H/(2 h^2)`. The number of
`mu in Q_+` of height exactly `M` is at most `4 M`; the number of `g in U(1)(Q)` of height at
most `K` is at most `4 K` (the Pythagorean parametrisation `t -> ((1-t^2), 2t)/(1+t^2)` gives
`H(g) ~ 1 + t^2`, and there are at most `6 K` rationals `t` of height at most `2 sqrt(K)`). So

    # mates  <=  sum_{M <= sqrt(A)} (4 M)(4 A / M^2)  =  16 A sum_{M <= sqrt(A)} 1/M
             <=  16 A sqrt(A)  =  16 A^(3/2)   <=  16 H^(3/2)  <=  16 H^2,

using `A <= H` and `H >= 1`. Hence **the number of rational mates of height at most `H` is at
most `16 H^2`** (the program checks the two power comparisons
`the_number_of_rational_mates_is_quadratic_in_the_height` and the two counting bounds by
enumeration to `60`, `the_counts_are_within_the_stated_bounds`; the harmonic-sum step is hand).

This replaces the previous sorry: the mates count is explicit, `k = 2`, and needs no analyticity.

## 10. The spatial case (r82, reduced to one statement)

Spatial state: four vectors in `R^3`, `n = 12`. `G = SO(3) x R_+`, dimension 4. The section base
has dimension 11, so `Sigma_red = Sigma/G` has dimension `11 - 4 = 7`, the dimension of `B`
(`the_spatial_dimension_window`). By Weyl's first fundamental theorem the `SO(3)`-invariant
polynomials of four vectors are generated by the `C(5,2) = 10` dot products and the `C(4,3) = 4`
triple products (`the_spatial_invariant_generators_are_ten_dots_and_four_triple_products`).

**What is shown here.** Exactly as in the plane, weight zero forces an even velocity-slot count,
so every weight-zero spatial invariant is `tau`-blind
(`spatial_weight_zero_forces_an_even_velocity_slot_count`); and the negative scaling is again
time reversal, so the weight-zero spatial invariants are the invariants of the enlarged group
`G' = SO(3) x R_*^*`, whose `-1` element is `tau`
(`the_negative_scaling_gives_spatial_time_reversal`). So the spatial fibre theorem is: *`pi_sp`,
a finite generating set of `R[V]^{G'}`, has fibres the `G'`-orbits*, i.e. the `G`-orbits up to
time reversal — the exact spatial analogue of Theorem 2.

**The single residual statement.** `G' = SO(3) x R_*^*` acts on `V = (R^3)^4` by
`(g, mu): (q,u,Y,V) -> (mu^2 g q, mu^(-1) g u, mu^2 g Y, mu^(-1) g V)`. The spatial fibre
theorem is exactly:

> **(SEP)** the invariant ring `R[V]^{G'}` separates the `G'`-orbits on the open set `{Y != 0}`.

Given **(SEP)**, the fibre theorem, the two-sheeted cover `Sigma_red -> B` (a cover by `tau_b`
modulo the compact `SO(3)`-orbit) and the height count transfer by the same arguments as in the
plane; the transfer is asserted here, not re-derived. The previous
pass called the spatial case open with no reduction; here it is reduced to **(SEP)** alone, and
the structural checks below are what make **(SEP)** a statement about a group with closed
orbits.

1. **The orbits are closed.** The `R_*^*`-orbit of a nonzero `x` is `{M(mu)x : mu != 0}`: as
   `mu -> 0` the positions go to `0` and the velocities to infinity; as `mu -> +-infinity` the
   positions go to infinity. So the orbit is a curve with both ends at infinity, with no finite
   boundary point. A compact `SO(3)` factor times a closed set is closed, so every `G'`-orbit is
   closed in `V`; two distinct `G'`-orbits in `{Y != 0}` do not accumulate on one another (the
   only closure points have `Y = 0`, outside the family).
2. **The slice is compact.** On the slice `{N = 1}` the group acts through `SO(3) x {+-1}`,
   which is compact, and on a compact group the invariant ring separates orbits (classical
   Weyl/Stone-Weierstrass).

**Why (1) and (2) are not yet a proof, i.e. the precise obstruction.** The route from closed
orbits to separation is the GIT theorem "the invariant ring separates **orbit closures**", which
is stated over an algebraically closed field; its real descent (separation of the **real** points
of closed orbits by the **real** invariants) is exactly what was not read, so closedness as
checked here is not yet the theorem over `R`. The compact-slice route
(2) is blocked by a **weight obstruction**: on `{N = 1}`, a weight-`w` invariant `h` has no
weight-zero multiple equal to `h` on the slice unless `4` divides `w` (multiplying by powers of
`N` changes weight by `4`), so the weight-zero subring restricted to the slice may not contain
the `SO(3) x {+-1}`-invariants that compactness needs. Neither obstruction refutes **(SEP)**; it
is plausibly true (the planar `pi` already packages weight-1 data into weight zero via fourth
powers, section 2). It is left as the explicit named input.

**The residual input.** **(SEP)** for `SO(3) x R_*^*` on `{Y != 0}`; the cited invariant theory
(Kraft, Kap. II; Procesi) is stated for the closed-orbit/closures version and was not read. That
is the second named sorry. The remaining spatial steps are not a second input: they are the
planar fibre theorem, two-sheeted cover and height count transferred by the same arguments, an
asserted transfer rather than one re-derived here.

## 11. Corrections to c3-p2-s3-l2

1. **Two-sheeted is a theorem, not a genericity remark.** s3-l2 argued "nothing forces
   `v*(q,u,b) = v*(q,-u,-b)`". The correct argument is stronger: the two `tau_b`-related
   `G`-orbits are distinct in `base/G`, and injectivity of `pi` on `Sigma/G` (Corollary 3) keeps
   them distinct in `Sigma_red`, whatever `v*` does. The graph clause is false unconditionally
   (given `J3`), not only where `v*` disagrees.
2. **Injectivity does not need J4.** It follows from Theorem 2 and the sign of `Y.V` alone.
   `J4` is needed only for the dimension count and for the identification `Sigma/G = base/G`.
3. **The height exponent is 64, not 72.** The stated `72` is a valid but crude bound.
4. **The base has 15 monomials, not one coordinate.** The projection forgets all 20 quartics
   that involve `w = Y.V`, not only `w^4/N`.
5. **The mates count is `k = 2`, and it is explicit** (section 9); the previous leaves left `k`
   unwritten.
6. **The right group for the spatial case is `G' = SO(3) x R_*^*`, not `SO(3) x R_+`.** The
   weight-zero invariants are its invariants (section 1), which is what makes "up to time
   reversal" a group statement rather than a parity accident.

## 12. Residual status, and what is not done

| Residual | Status here |
| --- | --- |
| r78 finite-S analyticity | **named input `AN = C6`** (`J2`); not proved. The lemma's hypothesis. |
| r79 K semialgebraic, Sigma equivariant | **resolved** by hand (`J3`, `J4`); algebra checked. |
| r80 quotient map, two-sheeted | **resolved** structurally (Theorems 1, 2, Corollary 3, section 7); definability conditional on `AN`. |
| r81 height count | **resolved** to `16 h^64 <= 16 h^72` (`J5`). |
| r82 spatial SO(3) | **reduced** to the cited separation theorem for `SO(3) x R_*^*`, with the closed-orbit check; the citation is the second sorry. |
| J6 mates count | **resolved** to `<= 16 H^2` (section 9). |
| J7 immersion | **dropped**: an unneeded extra the lemma never posed. `Sigma/G` is used only as a definable set and as a manifold via its graph over `base/G`, never as an immersed submanifold of `R^37`. |

Not done: `AN`; the cited spatial separation; no rational start of `Sigma` is shown to exist or
not to exist; later legs (`GL`) are not reached. The count gives sparsity, never emptiness.
`status = proved` and `strict_closed = true` would need every step shown with no sorry, no
read-only join and no open reduction; that is false here and is reported false.

## 13. Checks

```sh
uv run chemlean three_bodies/leaves/b4-p-parabolic-c7-rational-quotient.chem.py
```
reports `not finished (39 theorems; resting 2 on sorry, 12 on assumptions)`, exit 0.
`uv run chemlean --sorries` lists exactly: `sigma_is_real_analytic_at_finite_S` (AN = C6) and
`the_spatial_orbit_separation_is_the_named_input` (the cited spatial separation). `uv run ruff
check` and `uv run ruff format --check` pass. Only this note and its program were written; no
old leaf, chemlean file, main checkout or other worktree was edited, and nothing was committed.
