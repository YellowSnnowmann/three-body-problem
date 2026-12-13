# b4-m2-transfers-jacobi-chart-and-energy: the exact Jacobi change, the energy split in both
charts, and the velocity-split criterion

Serves node **M2** (a change of the nearest pair) of [LEAF_B.md](../../LEAF_B.md). Residual ids
**m2-transfers-r4** (Jacobi carry) and **m2-transfers-r39** (Jacobi joins). Program:
[b4-m2-transfers-jacobi-chart-and-energy.chem.py](b4-m2-transfers-jacobi-chart-and-energy.chem.py)
(25 theorems, 0 `sorry`; `--sorries` lists none).

**Status: proved**, with the hand joins R1 to R4 listed below. The statement is true as given.
This leaf discharges the three joins that
[s2-jacobi-change-map](s2-jacobi-change-map.md) left "by reading" (the polarisation step, the
angular-momentum step, the singular-value/monotonicity step), and the two general hand steps H1
(`jacobi_split_in_general`) and H2 (`velocity_split_exists_iff_caps_reach_L`) of
[r2-g3-s2-switch-state-margin-decision](r2-g3-s2-switch-state-margin-decision.md), together with
J-jacobi of [m2-band-transfer](m2-band-transfer.md). It does **not** touch reachability, the note
107 gate, or the orbit-level carry.

## Joins made by reading, and sources

Joins that no program checks. All four are elementary and are written out where they are used
(sections 5, 6, 8). None is an unproved statement; each is a one- or two-line order/analysis fact.

| Join | What it is | Where |
| --- | --- | --- |
| R1 | `A` is constant, so `u.' = A u.` from `u' = A u` (differentiation of a constant linear map). | section 5 |
| R2 | The cross product is bilinear and antisymmetric; the space cross product is assembled from its coordinates. The program checks every coordinate identity (plane and all three space components). | section 5 |
| R3 | Order/real-closure facts: a nonnegative real has a real square root; `t -> t + sqrt(t^2-4)` is nondecreasing on `[2, inf)`; `abs(x+y) <= abs(x)+abs(y)`; real intervals `[-X, X]`, `[L-Y, L+Y]` with `X, Y >= 0` meet iff `abs(L) <= X + Y`. | sections 6, 8 |
| R4 | `sigma_1` of a 2x2 real matrix is the square root of the larger root of the characteristic polynomial of `A^T A`; the singular values are the square roots of its eigenvalues. | section 6 |

Sources.

| Source | Status |
| --- | --- |
| `three_bodies/leaves/s2-jacobi-change-map.md` and its `.chem.py` | read in full. The scalar identities, the metric, `det A`, and the constants are re-derived here, not quoted. |
| `three_bodies/leaves/r2-g3-s2-switch-state-margin-decision.md` and its `.chem.py` | read in full. H1 and H2 are its two named `sorry`s; both are proved here. Its two-line hand argument for H2 is the model for section 8. |
| `three_bodies/leaves/m2-band-transfer.md` | read in full. Its crossing identity (X) is re-derived exactly in section 9; its J-jacobi is H1 here. |
| `three_bodies/leaves/m2-turn-margin-formula.md` | read, sections 1 and 2. Its `jacobi_split` sorry is H1 here. |
| Whittaker, Szebehely, the repo notes 41, 92, 107, 108 | **not read** for this leaf. Nothing here rests on them. |

No float run is used in any claim. No outside paper is used.

## 1. Setting

Masses `m_i, m_j, m_k > 0`. `kappa = m_i + m_j`, `kappa' = m_i + m_k`, `M = m_i + m_j + m_k`. Two
charts share the body `i`:

    (ij; k):  q  = x_j - x_i,   Y  = x_k - (m_i x_i + m_j x_j) / kappa;
    (ik; j):  q' = x_k - x_i,   Y' = x_j - (m_i x_i + m_k x_k) / kappa'.

Both are differences of positions, so a shift of the origin changes nothing; the centre of mass is
used only for the moment of inertia (section 6). The three gaps are `r_ij = |q| = |x_j - x_i|`,
`r_ik = |q'|`, `r_jk = |x_k - x_j|`.

## 2. The change map and its determinant

**Claim.** `q' = Y + (m_j/kappa) q` and `Y' = (m_i M/(kappa kappa')) q - (m_k/kappa') Y`.

*Proof.* `kappa q' = kappa x_k - (m_i + m_j) x_i`, and `kappa Y + m_j q = kappa x_k - m_i x_i -
m_j x_j + m_j x_j - m_j x_i = kappa x_k - (m_i + m_j) x_i`. This is the first line. For the second,
`kappa kappa' Y' = m_i M q - m_k (kappa Y)` after clearing `kappa kappa'`; the program checks it as a
polynomial identity in `x_i, x_j, x_k`. [] (Checked: `q_prime_is_Y_plus_the_q_part`,
`Y_prime_is_the_stated_combination`.)

So `(q', Y') = A (q, Y)` with `A = [[a, 1], [b, -c]]`, `a = m_j/kappa`,
`b = m_i M/(kappa kappa')`, `c = m_k/kappa'`, the same `A` on each Cartesian component, i.e.
`A (x) I_d` on `R^d x R^d`.

**Determinant.** `det A = -a c - b = -(m_j m_k + m_i M)/(kappa kappa') = -1`, because
`m_i M + m_j m_k = m_i^2 + m_i m_j + m_i m_k + m_j m_k = (m_i + m_j)(m_i + m_k) = kappa kappa'`.
(Checked: `the_two_products_agree`, `the_determinant_is_minus_one`.) So `A` is invertible with
rational entries; `A^{-1} = [[c, 1], [b, -a]]`, the same change with `j` and `k` swapped.

The third gap: `r_jk = |Y - (m_i/kappa) q|` (checked: `the_third_gap_formula`).

## 3. The metric form

Let `n = m_i m_j/kappa`, `f = kappa m_k/M`, `n' = m_i m_k/kappa'`, `f' = kappa' m_j/M`, and
`W = diag(n, f)`, `W' = diag(n', f')`.

**Claim.** `A^T W' A = W`, entry by entry: `n' a^2 + f' b^2 = n`, `n' a - f' b c = 0`,
`n' + f' c^2 = f`. (Checked: `the_weights_satisfy_the_matrix_identity`.)

Equivalent scalar form: `n q^2 + f Y^2 = n' q'^2 + f' Y'^2` as a polynomial identity in `q, Y`
(checked: `the_metric_in_the_plane`, `the_metric_in_space`).

## 4. The vector form in the plane and in space (the polarisation join, discharged)

For `q, Y` in `R^d` write `q_alpha`, `Y_alpha` for the components, `q'_alpha = Y_alpha + a q_alpha`,
`Y'_alpha = b q_alpha - c Y_alpha`.

**Claim.** `n |q|^2 + f |Y|^2 = n' |q'|^2 + f' |Y'|^2`,`|q|^2 = sum_alpha q_alpha^2`.

*Proof.* This is the scalar identity of section 3 summed over the components. The program checks the
summed statement directly with symbolic components: two components (the plane) and three components
(space). No program reads a polarisation argument; the vector identity is itself a checked
polynomial identity. [] (Checked: `the_metric_in_the_plane`, `the_metric_in_space`.)

This is the first of the three joins that `s2-jacobi-change-map` left by reading. It is now a
computation.

## 5. Conservation of angular momentum

`L = n (q x q.) + f (Y x Y.)`, i.e. `L = sum_{alpha, beta} W_{alpha beta} u_alpha x u._beta` with
`u = (q, Y)`, `W` diagonal. The map sends `u' = A u`, and, by R1, `u.' = A u.`, since `A` is
constant.

**Plane.** `L` is the scalar `n (q_x q._y - q_y q._x) + f (Y_x Y._y - Y_y Y._x)`. Substituting
`q' = A(q, Y)`, `q.' = A(q., Y.)` and combining against `W'` gives `L' = L`. (Checked:
`angular_momentum_in_the_plane`.)

**Space.** `L = n (q x q.) + f (Y x Y.)` is a vector; its `z`-, `x`-, `y`-components are the scalar
identities on the coordinate pairs `(x, y)`, `(y, z)`, `(z, x)`. All three are checked
(`angular_momentum_in_space_component_y`, `..._x`, and `angular_momentum_in_the_plane` for `z`), and
the assembly of the vector from its coordinates is R2.

So `L` is carried by the change in the plane and in space. This is the second join of
`s2-jacobi-change-map`, now checked.

## 6. The operator norm and enclosure transport

**Weighted norm.** Put `|(q, Y)|_W^2 = n|q|^2 + f|Y|^2` on the source and `|.|_{W'}` on the target.
From `A^T W' A = W`, `|A u|_{W'}^2 = u^T A^T W' A u = u^T W u = |u|_W^2`. So `A` is an isometry
between the two (different) weighted norms, and so is `A^{-1}`; a weighted enclosure of width `w` is
carried to one of width exactly `w`.

**Euclidean norm.** For the plain norm on both sides, `||A (x) I_d|| = sigma_1(A)`, the larger
singular value (R4). Let `F^2 = 1 + a^2 + b^2 + c^2`, the sum of squares of the entries of `A`.
`A^T A` has trace `F^2` and determinant `(det A)^2 = 1`, so its characteristic polynomial is
`l^2 - F^2 l + 1` (checked for a general 2x2 matrix, then `det A = -1` from section 2:
`the_characteristic_polynomial_of_the_gram_matrix`). Hence `sigma_1^2 + sigma_2^2 = F^2`,
`sigma_1 sigma_2 = 1`, and `sigma_1^2 = (F^2 + sqrt(F^4 - 4))/2`. Also `F^2 = sigma_1^2 + sigma_1^{-2}
>= 2`, so `F^4 - 4 >= 0` and the roots are real.

`A^{-1} = adj(A)/det A = -adj(A)`; `adj(A)^T adj(A)` has the same trace `F^2` and determinant `1` as
`A^T A`, so the same characteristic polynomial, so `sigma_1(A^{-1}) = sigma_1(adj A) = sigma_1(A)`.
(Checked: `the_adjugate_has_the_same_gram_invariants`.)

**Bound `sigma_1 <= phi` with no mass.** `t -> (t + sqrt(t^2 - 4))/2` is nondecreasing on `[2, inf)`:
for `2 <= s <= t`, `s <= t` and `sqrt(s^2 - 4) <= sqrt(t^2 - 4)`, so `s + sqrt(s^2 - 4) <=
t + sqrt(t^2 - 4)` (R3). The program proves `a^2 + b^2 + c^2 <= 2` for all positive masses
(`the_frobenius_square_is_at_most_three`), so `F^2 <= 3`, so

    sigma_1(A)^2 <= (3 + sqrt 5)/2 = phi^2,   phi = (1 + sqrt 5)/2.

Hence `sigma_1(A) = sigma_1(A^{-1}) <= phi = 1.6180...` for every choice of masses. The
monotonicity and the square root are R3; the identity and the inequality `F^2 <= 3` are checked.
`phi` is the supremum, approached as the masses go to an extreme ratio; that sharpness is not needed
here and is not claimed.

**Enclosure transport.** A state enclosure in the chart `(ij; k)` is carried by the exact linear map
`A (x) I_d` to the chart `(ik; j)`. In the weighted norm the width is exactly preserved; in the
Euclidean norm it is multiplied by at most `sigma_1(A) <= phi`. `A` has rational entries and
`det A = +-1`, so the image and the preimage of any rational ball or box are exactly computable; the
norm change is the only loss. This is the transport an M2 transfer must use, and it is the third
join of `s2-jacobi-change-map`.

## 7. The Jacobi energy split in both charts (H1 discharged)

Work in the chart `(ik; j)` (pair `{i, k}`, far body `j`): `rho = x_k - x_i`,
`R = x_j - (m_i x_i + m_k x_k)/kappa'`, `mu = m_i m_k/kappa'`, `nu = m_j kappa'/M`, and
`V = (m_i x_i + m_j x_j + m_k x_k)/M`.

**Kinetic split.** `(1/2) sum_l m_l |v_l|^2 = (mu/2)|rho.|^2 + (nu/2)|R.|^2 + (M/2)|V.|^2`.
(Checked on one Cartesian component; the vector statement is the sum of the components, R2:
`the_kinetic_energy_splits_in_jacobi_variables`.)

**Potential split.** `P = m_i m_k/rho + m_i m_j/r_ij + m_j m_k/r_jk = m_i m_k/rho + U_j`, with the
far pull `U_j = m_i m_j/r_ij + m_j m_k/r_jk`.

**Energy split.** With `V = 0`, `T = T_pair + T_far`, so

    E = T - P = E_pair + T_far - U_j,   E_pair = T_pair - m_i m_k/rho.

*Proof.* `E - (E_pair + T_far - U_j) = T_total - T_pair - T_far`, an identity in the speeds and
masses (checked: `the_energy_split_residual_is_the_centre_of_mass_term`); the right side is `0` in
the centre-of-mass frame (checked with `V = 0`: `the_energy_split_in_the_centre_of_mass_frame`). []

**The margin functions.** With `u_k := E_pair - E`,

    u_k = U_j - T_j   exactly,      (chart (ik; j))

and, with the labels `j` and `k` interchanged (chart `(ij; k)`), `u_j = U_k - T_j`. Both are the
same one-line consequence of the split (checked: `the_margin_identity_in_both_charts`). So the
exact margin of the incoming pair and of the outgoing pair are both joined to the same energy split;
no separate reading is needed. `T_j = nu|R.|^2/2` and `T_k = (the far kinetic term in the other
chart)` are the two far kinetic terms.

This is H1 of `r2-g3-s2-switch-state-margin-decision`, now a checked polynomial identity rather than
a `sorry`. It is exact at every state, not only at turns; at a turn `R. = 0` it specialises to
`u_k = U_j` and the turn formula of `m2-turn-margin-formula` follows.

## 8. The velocity-split criterion (H2 discharged)

Setting (drawn from `r2-g3-s2-switch-state-margin-decision` section 2). Fix the shape by
`s = r_ik = |rho|` and `R = |R|`, and give the pair a kinetic budget `a >= 0` and the far body a
kinetic budget `b >= 0`. Here `mu = m_i m_k/(m_i + m_k)` is the pair reduced mass and
`nu = m_j (m_i + m_k)/M` the far reduced mass.

**Criterion.** There is a state at this shape, with total momentum `0`, pair kinetic energy `a`,
far kinetic energy `b`, and angular momentum of size `L`, **if and only if**

    L <= s sqrt(2 mu a) + R sqrt(2 nu b).            (C)

Write `X = s sqrt(2 mu a)`, `Y = R sqrt(2 nu b)`.

**Necessity.** Let `l_p = mu (rho x rho.)` be the pair angular momentum (a scalar in the plane) and
`l_j = nu (R x R.)` the far one. The Lagrange identity in the plane gives

    l_p^2 = 2 mu a s^2 - mu^2 (rho . rho.)^2 <= 2 mu a s^2,

using `(mu/2)|rho.|^2 = a` and `|rho| = s`; the inequality uses `(rho . rho.)^2 >= 0`. (Checked:
`the_lagrange_pair_cap_identity`, `the_pair_cap_necessity`.) So `|l_p| <= X`, and likewise
`|l_j| <= Y`. Since `L = l_p + l_j`, R3 (the triangle inequality) gives `|L| <= |l_p| + |l_j| <= X + Y`.
In space the same holds: `|rho x rho.|^2 = |rho|^2 |rho.|^2 - (rho . rho.)^2 <= s^2 |rho.|^2 =
2 a s^2/mu` by the scalar Lagrange identity on the components, so `|l_p| <= X`, then the vector
triangle inequality. So (C) is necessary in the plane and in space.

**Sufficiency.** Assume (C). By R3 the two real intervals `[-X, X]` and `[L - Y, L + Y]` meet (they
meet iff `|L| <= X + Y`); choose `l_p` in their intersection, so `|l_p| <= X` and `|L - l_p| <= Y`.
Set `l_j = L - l_p`, so `|l_j| <= Y`. Build the pair velocity

    rho. = (l_p/(mu s^2)) J rho + w (rho/s),     J rho = (-rho_y, rho_x),

with `w >= 0` chosen by `w^2 = 2a/mu - l_p^2/(mu^2 s^2)`, which is `>= 0` because `|l_p| <= X`
(R3: the real square root of a nonnegative number). Then `mu (rho x rho.) = l_p` and
`(mu/2)|rho.|^2 = a` (both checked: `the_pair_split_construction_carries_l_p`,
`the_pair_split_construction_has_budget_a`). Build the far velocity

    R. = (l_j/(nu R^2)) J R + W (R/R),           W^2 = 2b/nu - l_j^2/(nu^2 R^2) >= 0,

so `nu (R x R.) = l_j` and `(nu/2)|R.|^2 = b`. Recover the three velocities from `(rho., R.)` by the
inverse of the Jacobi map of section 7; the total momentum is `0` by construction, the pair kinetic
energy is `a`, the far kinetic energy is `b`, and the total angular momentum is `l_p + l_j = L`. []

So the attainable set of `L` at the shape is exactly the interval `[-(X+Y), X+Y]`. The construction
is explicit and its algebra is checked; the only hand facts are R3 (real square roots, the interval
intersection, the triangle inequality). This is H2 of `r2-g3-s2-switch-state-margin-decision`,
now proved.

## 9. The crossing identity, with no sign asserted

On the equal-distance set `r_ij = r_ik = p`:

    u_ij - u_ik = m_i (m_k - m_j)/p - (T_k - T_j).           (X)

*Proof.* By section 7, `u_ij = U_k - T_k` with `U_k = m_k m_i/r_ik + m_k m_j/r_jk`, and
`u_ik = U_j - T_j` with `U_j = m_j m_i/r_ij + m_j m_k/r_jk`. Subtract: the `m_j m_k/r_jk` terms
cancel, and `r_ik = r_ij = p` leaves `m_i(m_k - m_j)/p`. (Checked: `the_crossing_identity`.)

No sign of the right side is asserted. The exact counterexample of
[m2-band-transfer](m2-band-transfer.md) section 3 is a gate state with `r_ij = r_ik` for which
`u_ij > 0` and `u_ik < 0`; so the identity alone forces nothing about the new margin. In particular
a transfer may **not** conclude `u_ik >= 0` from the gate plus `r_ij = r_ik`; that is the content of
the m2-band-transfer refutation (A), and this leaf respects it.

## 10. Interface to H

Where an outside-H theorem needs the polar-band machinery of H, it should use these exact finite
objects: (i) the change map `A` of section 2 with `sigma_1(A) <= phi` for enclosure transport
(section 6); (ii) the energy split of section 7 in the chart of the current inner pair, which gives
the exact margin `u = U_far - T_far`; (iii) the velocity criterion (C) of section 8 as the local
feasibility test at a shape. The all-time carry (the open core of M2) is **not** addressed here and
is left to the H fleet; only the exact interface is fixed.

## 11. What is checked, what is joined, and status

Checked by the program, no `sorry`:

* sections 2, 3, 4: the change map, `det A = -1`, the metric entrywise, and the vector metric in the
  plane and in space;
* section 5: angular momentum carried, in the plane and in all three space components;
* section 6: the gram characteristic polynomial, the adjugate invariants, `F^2 <= 3`;
* section 7: the kinetic Jacobi split, the energy-split residual, the split with `V = 0`, and the
  margin identity in both charts;
* section 8: the Lagrange pair-cap identity and necessity, and the sufficiency construction;
* section 9: the crossing identity `(X)`.

Joined by reading, all proved by hand here (R1 to R4): the constant-map velocity step and the
cross-product assembly (R1, R2); the order/real-closure facts of sections 6 and 8 (R3); the
singular-value characterisation (R4).

Status: **proved**; `strict_closed = false`. Every mathematical step is shown, but R1 to R4 are not
mechanised -- R3 and R4 are analytic order facts about the reals that chemlean's polynomial prover
does not express, and R2 is the assembly of the space cross product from its coordinates. Closing
those would need, respectively, a real-closed-field order decision procedure and a vector type in
chemlean; neither is present, and no new proof rule was added here. The node M2 is not closed: the
orbit-level carry it needs (whether a state with `u_ik <= 0` at a switch is reachable from an
admitted launch) stays open, and is the H-fleet's and `r2-g3-s2`'s question, not this leaf's.
