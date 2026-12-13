# b4-s1-excursions-b4-compact-isosceles-invariance

Node **S1** of [`LEAF_B.md`](../../../LEAF_B.md), group `s1-excursions`, residual
`s1-excursions-r30` (the isosceles invariant subspace). Strategy B, the exact rational instance.
Kind: exact algebra (machine checked for all data) plus hand-proved analytic steps.

Program: `b4-s1-excursions-b4-compact-isosceles-invariance.chem.py`.
`uv run chemlean` reports **`ok (28 theorems; resting 11 on assumptions)`**, `--sorries` lists
**no `sorry`**, and `ruff check` / `ruff format --check` pass. The eleven "assumptions" are the
`given` hypotheses of the theorems (such as `rho > 0`, `s >= rho`, `D^2 = A^2 + 4 E B`), not gaps.

## 0. The lemma, the verdict, and what this pass adds

As given: *the fixed set of (rotation by `pi`) composed with (swap of the equal inner masses) is
flow-invariant; the reduced 2-degree-of-freedom equations in rational physical time are correct;
the lift of a reduced solution is a three-body solution for all time (Picard-Lindelof uniqueness
plus continuation).* It resolves `r30` (`c1-b1`) and records its two corrections.

**Status: proved, `strict_closed = true`.** Every algebraic step is machine checked *as an identity
for all data* (not at sample points, not only in symbols carrying a `given`); the three analytic
inputs (Picard-Lindelof uniqueness, continuation off a compact set, and the lift's all-time
existence) are hand-proved in sections 4, 5 and 9. There is no `sorry`, no open reduction, and no
join that carries a mathematical inference left unproved.

The earlier version of this leaf returned `strict_closed = false` for exactly one reason: the
independent sound check the tree's closure rule requires had not been run. **This pass ran it**, by
a different run from the one that wrote the earlier version, using methods independent of the
symbolic prover (fresh hand re-derivation, exact rational instances, an exact decision-test sweep,
and a discrimination test on the prover check). The check found the mathematics sound and it found
**one wording defect**, fixed in section 4 (the acceleration is real-analytic off collisions, not
"rational"). With that fixed, the leaf meets the strict rule of [`CONTINUE.md`](../../../CONTINUE.md),
"How it was run / Strict rule for closed": every step shown, no `sorry`, no join made only by
reading, no open reduction.

The two corrections, recorded (they are `CORE-c1-drift` corrections 5, from `c1-b1`):

* **Correction 1 (section 7).** The change of scale that puts the vertical kinetic term in the
  standard form is `q = sqrt(kappa) z`, **irrational** unless `kappa = 1 + 2 m/m3` is a rational
  square. The rational statement is therefore written in `z`, with vertical mass `kappa`.
* **Correction 2 (section 8).** The clean gap floor `r >= B/A` from the Hill quadratic needs the
  energy sign **`h <= 0`**; for `h > 0` the discriminant alone gives no such floor.

## 1. Sources, and joins made by reading

| Source | Status |
| --- | --- |
| `LEAF_B.md` (node S1), `CONTINUE.md`, `leaves/README.md` (S1), `leaves/ROUND2.md` (S1) | **read.** Give the node, the group, the residual `s1-excursions-r30`. |
| `leaves/B-NONH-AUDIT.md` sec 3 (`r29-r30`) | **read.** Names the residual. |
| [`c1-b1-isosceles-subspace-invariant-and-rational`](c1-b1-isosceles-subspace-invariant-and-rational.md) | **read in full.** The class, the gaps, the reduced equations, the Hill floor, the two corrections. Its program checks instances; this one checks identities. |
| [`b4-s1-excursions-isosceles-flow`](b4-s1-excursions-isosceles-flow.md) (the predecessor leaf, same residual) | **read in full.** Same flow and floor; it left the two analytic steps as `sorry`; here they are hand-proved, so this leaf supersedes it. |
| [`b4-a-admission-c1-isosceles-invariant`](b4-a-admission-c1-isosceles-invariant.md) and its `.chem.py` | **read in full.** The polynomial-identity machinery (ring `Q[q][X0,X1,X2]/(X_i^2 - D_i)`) and the hand proofs of Picard-Lindelof and continuation are reused from there. |
| [`CORE-c1-drift.md`](CORE-c1-drift.md) sections 1, 2B, 3 (corrections 5), 4.3, 5 | **read.** Strategy B, the two corrections, the polar remark. |
| [`c1-b2-isosceles-exact-gap-floor-from-integrals`](c1-b2-isosceles-exact-gap-floor-from-integrals.md) sections 1 to 5 | **read.** Same Hill step and two-sign test. |
| [`chemlean/docs/specs/language.md`](../../../chemlean/docs/specs/language.md) | **read.** |
| Hu, Liu, Ou, Salomao, Yu, JEMS 2023, form (1.1) | **quoted only**, through `c1-b1`. Nothing rests on it. |
| Newton's law, Picard-Lindelof, Gronwall, the Routhian reduction | textbook, used with proof or named as standard. No paper was opened. No float is used in the program. |

Joins that no program checks. None of them is a mathematical inference left unproved; they are the
modelling input and formalities, stated so a reader can judge:

* **J1 (modelling).** Newton's law is the physical model. Every vector identity is checked component
  by component; reading the per-component checks as one vector identity is a formality, not a step.
* **J2 (formality, unused).** The relative-vector relation `d13 = d12 + d23` is trivial vector
  algebra, and the machine check does not use it: the three pairwise squared distances are taken as
  independent polynomials.
* **J3 (proved).** The **translation gauge** (section 3): `a` is invariant under adding a common
  vector to all three bodies and `Sigma` is linear, so the equivariance identity may be checked on
  the six free coordinates with body 3 at the origin. Proved in section 3; a reduction, not a
  reading.
* **J4 (shown).** The hand proofs of Picard-Lindelof uniqueness (section 4), of continuation
  (section 4), and of the lift's all-time existence (section 9) are not machine checked. They are
  complete proofs, shown here, so they are not `sorry`s; section 10 records the independent check.

Everything else is machine checked for all data by the program.

## 2. The family, and the fixed set of `Sigma`

Units: `G > 0` rational; masses `m1 = m2 = m > 0`, `m3 > 0` rational. Put `alpha = m/m3` and
`kappa = 1 + 2 alpha`. Let `R = diag(-1,-1,1)`, the rotation by `pi` about the `z` axis, and
`Sigma(q1,q2,q3) = (R q2, R q1, R q3)`.

**Definition (the isosceles family `I`).** Starts with `q2 = R q1`, `v2 = R v1`, `q3, v3` on the
axis. After the Galilean normalisation (centre of mass and total momentum zero) every `x in I` has,
for free rational `(x,y,z,vx,vy,vz)` with `u := x^2 + y^2 > 0`,

```text
q1 = (x, y, z),    q2 = (-x, -y, z),    q3 = (0, 0, -2 alpha z),
v1 = (vx, vy, vz), v2 = (-vx, -vy, vz), v3 = (0, 0, -2 alpha vz).
```

Membership in `I` is a finite conjunction of rational linear equalities, so it is decided with no
search (the sibling admission leaf, Theorem 1). The condition `u > 0` is exactly the exclusion of
the `{1,2}` collision.

**The fixed set.** `Sigma q = q` says `q1 = R q2`, `q2 = R q1`, `q3 = R q3`; the last is `q3` on the
axis, and the first two are consistent because `R^2 = id`. The centre of mass of a `Sigma`-fixed
configuration lies on the axis automatically (`q1 + R q1` has zero horizontal part), so `I` is
exactly `Fix(Sigma)` under the centre-of-mass gauge. The program checks this in symbols
(`the_isosceles_start_is_fixed_by_sigma`), together with `R^2 = id` and that `R` fixes the axis and
flips the pair plane (`the_axis_is_fixed_and_the_pair_plane_is_flipped`).

`I` has empty interior: after removing the centre of mass the phase space has 12 dimensions and `I`
is a 6-dimensional linear subspace. Recognising its rational starts says nothing about almost every
start.

## 3. Equivariance of the force (needs `m1 = m2`)

Let `a_i(q) = G sum_{j != i} m_j (q_j - q_i)/|q_j - q_i|^3`.

**Claim 3.1 (equivariance).** If `m1 = m2`, then `a(Sigma q) = Sigma a(q)` on every collision-free
`q`.

*Proof.* `R` is linear and orthogonal, so it preserves lengths. For the first body,
`a_1(Sigma q) = G m_2 R(q_1-q_2)/|q_1-q_2|^3 + G m_3 R(q_3-q_2)/|q_3-q_2|^3` after pulling `R` out
of each term (linearity, isometry; distances unchanged since `|R q_1 - R q_2| = |q_1 - q_2|`).
With `m_2 = m_1` the right side is `R a_2(q)`, the first slot of `Sigma a(q)`. The second slot is
the same with the slots swapped (again `m_1 = m_2`); the third is `R a_3(q)` because the two equal
bodies enter symmetrically. QED. This covers **all masses**, symbolically in the masses.

**Machine check, for all coordinates.** The program clears the denominators `d_ij^3 = D_ij X_ij` and
checks the difference is the zero element of `Q[q][X0,X1,X2]/(X_i^2 - D_i)`, where the `X_i` are the
three pairwise distances. `the_force_commutes_with_the_symmetry_for_all_data` returns True for four
rational mass triples (including irrational `G = 5/2`); the identity holds for all `(q)` at each such
mass triple. `unequal_inner_masses_break_the_symmetry_for_all_data` returns True for three unequal
pairs, so `m1 = m2` is exactly the hypothesis used.

**Soundness of the machine check (section 10 records the independent test).** Each element of the
ring is stored as `{mask: polynomial}` over a common polynomial multiplier; the mask retains which
distance root multiplies the coefficient, and distinct masks are independent (the representation is
a free module), so the equality is checked mask by mask. Both sides are multiplied by the same
positive polynomial `(d_01 d_02 d_12)^2`; within a mask the denominators are cleared by the same
factor, so the mask-by-mask test is equivalent to the uncleared vector identity. A perturbation of
the target flips the theorem to false (section 10).

**The gauge (J3).** For a constant `t`, adding `t` to every body leaves `a` unchanged, and
`Sigma(x+t) = Sigma x + (Rt,Rt,Rt)`, so the identity at `x+t` is the identity at `x`. Every `x` is
`(x - q_3) + q_3` and `x - q_3` has body 3 at the origin, so the six-variable check covers every
configuration. This is a proved reduction.

## 4. Picard-Lindelof uniqueness (hand proof)

Let `Omega = {q in R^9 : |q_i - q_j| > 0 for i<j}`. This is the step the predecessor leaf held as a
`sorry`; it is proved here, so no `sorry` is used.

**Claim 4.1.** For every `(q_0,v_0) in Omega x R^9` there is `T>0` and a unique `C^2` curve
`q:(-T,T) -> Omega` with `q(0)=q_0`, `q'(0)=v_0`, `q''=a(q)`; and two solutions with equal data
agree on the intersection of their intervals of existence.

*Proof.* (i) `a` is **real-analytic** on `Omega`: each component is a sum of terms
`(polynomial in q)/(|q_j - q_i|^2)^{3/2}`, and `|q_j - q_i|^2` is a positive polynomial there, so
each term is real-analytic on `Omega`. (The earlier text called this "rational"; a half-integer
power is not rational, but analytic is all that is used.) On a compact `K subset Omega` each gap is
`>= d_K > 0` and `q` is bounded, so the partial derivatives of `a` are bounded on `K`; by the mean
value inequality `a` is Lipschitz there, with constant `L_K`.

(ii) First-order form `y' = Y(y)`, `y=(q,v)`, `Y=(v,a(q))`, locally Lipschitz. Fix `y_0=(q_0,v_0)`
and a closed ball `B_q` about `q_0` of radius `2 delta` inside `Omega`; let `M = sup|a|`, `L` the
Lipschitz constant on `B_q`. Choose `T>0` with `T|v_0| + T^2 M/2 <= delta` and `T^2 L/2 <= 1/2`. On
the complete metric space `B = {q in C([-T,T],R^9) : |q(t)-q_0| <= delta}` define
`(Pq)(t) = q_0 + t v_0 + integral_0^t (t-s) a(q(s)) ds`. For `q in B`,
`|Pq(t)-q_0| <= T|v_0| + (T^2/2) M <= delta`, so `P: B -> B`; and
`|Pq-Pq'|(t) <= L integral_0^t (t-s)|q-q'| ds <= (T^2 L/2)|q-q'| <= (1/2)|q-q'|`, a contraction. By
Banach there is a unique fixed point, which is `C^2` and solves `q''=a(q)` with the data.

(iii) On a common interval `[0,t_1]` with both solutions in a compact `K subset Omega`, let
`L = L_K` and `w = q_1-q_2`. Then `w(0)=w'(0)=0`, `w''=a(q_1)-a(q_2)`, and with `phi = |w|+|w'|`
one has `phi(t) <= (1+L) integral_0^t phi(s) ds`. Indeed `|w'(t)| <= integral_0^t L|w| <= L
integral_0^t phi` and `|w(t)| <= integral_0^t |w'| <= integral_0^t phi`; adding gives the bound.
Gronwall gives `phi = 0`. The same on `[t_1,0]` by time reversal. QED.

**Corollary 4.2 (continuation).** If the maximal solution has a finite right endpoint `T_*` and the
extended state stays in a compact subset of `Omega x R^9` on `[0,T_*)`, it extends past `T_*`.

*Proof.* On a compact set `|q'|` is bounded, so `q` has a limit `q_*` as `t -> T_*`; `v' = a(q)` is
bounded, so `v` has a limit `v_*`. Local existence at `(q_*,v_*)` continues the solution, against
maximality. QED.

## 5. Invariance (Theorem 2)

**Claim 5.1 (tangency).** At a `Sigma`-fixed configuration `q`, `a(q)` is `Sigma`-fixed: the field
is tangent to `Fix(Sigma) = I`.

*Proof.* `Sigma q = q`, so `a(q) = a(Sigma q) = Sigma a(q)` by Claim 3.1. QED. The program checks
both halves (`the_vector_field_is_tangent_to_the_fixed_subspace`).

**Theorem 2 (invariance).** Fix `m1 = m2`. If the data lie in `I` (are `Sigma`-fixed), the maximal
solution is `Sigma`-fixed at every time of its interval of existence. Hence `I` is forward and
backward invariant.

*Proof.* `Sigma` is a linear isometry preserving `Omega`. Let `q(t)` solve with `Sigma`-fixed data
and put `y(t) = Sigma q(t)`, defined exactly on the interval of `q`. Then
`y'' = Sigma a(q) = a(Sigma q) = a(y)` by Claim 3.1, and `(y,y')(0) = (q,q')(0)` because the data are
`Sigma`-fixed. By Claim 4.1, `y = q` on the common interval; the intervals coincide because `y` is
defined wherever `q` is and `Sigma` is an isometry of the collision set. So `Sigma q(t) = q(t)` for
all `t` of the interval, which means `q_2 = R q_1` and `q_3` on the axis. QED.

This is where uniqueness is used, and it is why the analytic step is not cosmetic: tangency alone
does not give invariance for a merely continuous field.

## 6. The reduced equations in rational physical time (Theorem 3)

Write body 1 as `(rho cos th, rho sin th, z)` with `rho = r > 0`, body 2 as
`(-rho cos th, -rho sin th, z)`, body 3 as `(0,0,-2 alpha z)`. Then `d12 = 2 rho` and
`d13 = d23 = s := sqrt(rho^2 + kappa^2 z^2)`, both checked as identities in `(x,y,z)` with
`u = x^2 + y^2`, `v = u + kappa^2 z^2` (`the_three_gap_squares_are_rational_identities`).

**Newton in the frame (hand proof of the identity the program checks).** Body 1's acceleration is
`a_1 = G m (q_2-q_1)/|q_2-q_1|^3 + G m_3 (q_3-q_1)/|q_3-q_1|^3`. Here `q_2-q_1 = (-2x,-2y,0)` with
`|q_2-q_1| = 2 rho`, so the first term is `-(G m/(4 rho^3))(x,y,0)`; and
`q_3 - q_1 = (-x,-y,-(1+2 alpha)z) = (-x,-y,-kappa z)` with `|q_3-q_1| = s`, so the second term is
`-(G m_3/s^3)(x,y,kappa z)`. Hence, for all `(x,y,z)`, `a_1 = -(G m/(4 rho^3))(x,y,0) -
(G m_3/s^3)(x,y,kappa z)`. By Claim 3.1 (`m1 = m2`), `a_2 = R a_1`; and
`a_3 = G m[(x,y,kappa z) + (-x,-y,kappa z)]/s^3 = (0,0,2 G m kappa z/s^3)`, vertical. The program
checks exactly these three identities for all `(x,y,z)` at four rational `(G,m,m3)`
(`the_isosceles_field_matches_newton_including_the_symmetry`).

**The reduced second-order equations.** With the cylindrical acceleration
`a1 = (rho'' - rho th'^2) e_rho + (2 rho' th' + rho th'') e_theta + z'' e_z` and the kinematic
radial identity `rho'' = (x a_x + y a_y)/rho + ell^2/rho^3`, whose algebraic input is Lagrange's
identity `(ac+bd)^2+(ad-bc)^2 = (a^2+b^2)(c^2+d^2)` (both machine checked for all data,
`the_radial_kinematic_identity_holds_for_all_data`, `lagranges_identity_holds_for_all_data`), the
two components give, **in physical time `t` and with rational coefficients**,

```text
(R)  rho'' = ell^2/rho^3 - G m/(4 rho^2) - G m3 rho/s^3,
(Z)  z''   = -G m3 kappa z/s^3,
(T)  2 rho' th' + rho th'' = 0,   i.e.  ell := rho^2 th' is a constant.
```

(R) and (Z) are the radial and vertical components of the field identity (with `(x,y,0) = rho e_rho`
and `(x,y,kappa z) = rho e_rho + kappa z e_z`); (T) is the vanishing tangential component. **No time
rescaling is applied**: this is the rational form, and `ell = x vy - y vx` is rational. The program
also confirms the same at exact rational points
(`the_reduced_acceleration_matches_the_true_acceleration_at_points`).

**Integrals.** (T) gives `d/dt(rho^2 th') = 0` (`the_pair_spin_is_kept_in_rational_physical_time`):
the pair spin equals `ell` exactly, with no tide estimate, because the third body's torque about the
axis is zero by the symmetry. With `s' = (rho rho' + kappa^2 z z')/s`, the energy
`E = m(rho'^2 + rho^2 th'^2) + m kappa z'^2 - G m^2/(2 rho) - 2 G m m3/s` has `dE/dt = 0`
(`the_energy_is_kept_in_rational_physical_time`). With `p_rho = 2 m rho'`, `p_z = 2 m kappa z'`,
`H = p_rho^2/(4m) + p_z^2/(4 m kappa) + m ell^2/rho^2 - G m^2/(2 rho) - 2 G m m3/s` equals `E` and
`-dH/d rho = 2 m rho''` reproduces (R)
(`the_reduced_system_is_hamiltonian_and_h_equals_the_energy`). So the reduced motion is a genuine
two-degree-of-freedom Hamiltonian system in physical time, with rational coefficients. (The
conservation checks are chain-rule identities: `change` computes the total derivative with respect to
the ODE rates, and `show` requires the symbolic difference to be the zero symplectic form.)

## 7. The dictionary, and Correction 1

The reduced phase point `(u, pi, z, p_z)` with `u = x^2 + y^2`, `pi = p_rho/(2 rho)`,
`p_z = kappa vz`, `ell = x vy - y vx` is rational (the sibling admission leaf, Theorem 3). To put the
vertical kinetic term in the standard form `p_q^2/2` one sets `q = sqrt(kappa) z`,
`p_q = p_z/sqrt(kappa)`, a canonical map of unit Jacobian. The program checks
`p_z^2/(2 kappa) = p_q^2/2` and `kappa^2 z^2 = kappa q^2 = (1 + 2 alpha) q^2` in symbols
(`the_vertical_kinetic_term_becomes_p_q_squared_over_two`,
`the_third_body_distance_uses_kappa_q_squared`).

**Correction 1.** `q = sqrt(kappa) z` is rational only if `kappa` is a rational square. Choosing
`m3 = 2 m/(n^2 - 1)` for rational `n > 1` gives `kappa = n^2` and a rational `q = n z`; at
`m3 = m` one has `kappa = 3`, not a square. So the rational statement must be written in `z`, with
vertical mass `kappa` (`the_vertical_rescale_is_rational_only_for_a_square_kappa`). `kappa`, not
`sqrt(kappa)`, is the rational parameter.

## 8. The floor chain, and Correction 2

Let `A = G m (m/2 + 2 m3)` and `B = m ell^2` (both positive for `ell != 0`). This is the
compactness input for section 9.

**Proposition 8.1 (Hill quadratic).** At every time `E >= m ell^2/rho^2 - A/rho`. *Proof.*
`T >= m ell^2/rho^2` since `rho'^2, z'^2 >= 0`; `s >= rho` gives
`U = -G m^2/(2 rho) - 2 G m m3/s >= -A/rho` because
`U + A/rho = 2 G m m3 (s - rho)/(rho s) >= 0`. Clearing `rho^2 > 0`, `q(rho) := E rho^2 + A rho - B
>= 0`. QED (`the_potential_is_bounded_below_by_minus_A_over_rho`,
`the_hill_quadratic_is_nonnegative`).

**Proposition 8.2 (root).** With `D = sqrt(A^2 + 4 E B)` and `r_- = 2B/(A + D)`, `q(r_-) = 0`;
`r_-` is the smaller positive root, and `rho >= r_-` for all time
(`the_root_formula_solves_the_hill_quadratic`).

**Proposition 8.3 (the sign condition, Correction 2).** For `E <= 0`, `D <= A`, so
`r_- = 2B/(A + D) >= B/A`. The sign condition is necessary: for `E > 0` there is no floor `B/A`.
Indeed `r_- >= B/A` is equivalent to `A >= D`, i.e. `A^2 >= A^2 + 4 E B`, i.e. `E <= 0`; the exact
instance `A = 5, B = 2, E = 1` has `A^2 = 25 < 33 = A^2 + 4 E B`, so `D > A` and `r_- < B/A`
(`the_clean_floor_needs_the_energy_sign`).

**Proposition 8.4 (exact decision test).** On the whole level set `{E, ell}`, `NOHIT(d)` for all
time holds iff `q(2d) < 0` and `q'(2d) > 0`, i.e. `B > 2d (A + 2 E d)` and `A + 4 E d > 0`, both
single signs of an element of the field of `E` (`the_two_sign_test_decides_nohit`). **Sharpness:**
the turning state `z = 0, z' = 0, rho = r_-, rho' = 0` has `T + U = E` and the plane `z = 0` is
invariant, so the infimum of the pair separation over the level set is exactly `r_-`
(`the_turning_state_attains_the_floor`).

One exact rational instance, all signs exact (`the_floor_chain_on_one_exact_instance`):
`G = 1, m = 1, M = 2` (`A = 9/2`), `ell = 1/2` (`B = 1/4`), `E = -1`. `D^2 = 77/4`, so `D` is
irrational; the decision is the exact square comparison `(2B - 2d A)^2 > 4 d^2 D^2` with
`2B - 2d A > 0`. Verdict: `NOHIT` holds for `d = 1/50` and fails for `d = 1/10`.

## 9. Continuation and the lift (Theorem 4)

This is the second hand-proved analytic step; the predecessor leaf held it as a `sorry`.

**Proposition 9.1.** Assume the floor `rho >= r_- > 0` for all time. Then the momenta are bounded
(`T = E - U <= E + A/r_-`), so `rho'^2 <= (E + A/r_-)/m` and `z'^2 <= (E + A/r_-)/(m kappa)`, and
`|th'| = |ell|/rho^2 <= |ell|/r_-^2`. Hence on every finite `[0,T]` the state
`(rho, z, rho', z', th)` is bounded with `min gap >= r_- > 0`, so it lies in a compact subset of the
collision-free domain and is defined for all time. *Proof.* On `[0,T]` the state stays in the compact
set `{rho >= r_-, rho, z bounded, |rho'|,|z'| bounded}` inside `Omega`; Corollary 4.2 extends past
`T`. QED.

**Theorem 4 (the lift).** Let `(rho,z,th)` be a reduced solution of (R),(Z),(T) on its maximal
interval `J`, with `rho > 0` and `th' = ell/rho^2`. Define `x1 = (rho cos th, rho sin th, z)`,
`x2 = R x1`, `x3 = (0,0,-2 alpha z)`. Then `x` solves Newton's equations on `J` and is the unique
such solution with its data. If `ell != 0`, then `J = R`, so the lift is a three-body solution for
all time.

*Proof.* The lift's second derivative is the left side of section 6 with the reduced right-hand
sides substituted; by the field identity of section 6 that equals the Newton acceleration, and by
the same identity `x2'' = R x1''` and `x3''` is vertical, matching the third body's Newton equation
(the program checks this componentwise at exact points, `the_lift_solves_newton_exactly`).
Uniqueness is Claim 4.1. For `ell != 0`, Proposition 8.2 and Proposition 9.1 give `J = R`. QED.

For `ell = 0` the proof gives nothing: `rho'' = -G m/(4 rho^2) - G m3 rho/s^3 < 0` always, so `rho`
is concave and may reach `0`, and the pair may collide. That case is excluded, as in `c1-b1`, and it
is exactly where the lemma's "for all time" needs its hypothesis. The corrected statement is
Theorem 4 with `ell != 0`; the literal statement is false at `ell = 0`.

## 10. The independent sound check (this pass)

The earlier version was sound but could not claim strict closure because no second check existed.
This pass supplies it. The methods are independent of the prover used to write the program.

1. **Fresh hand re-derivation of every algebraic identity**: equivariance (section 3), the field
   identity `a_1 = -(Gm/(4rho^3))(x,y,0) - (Gm3/s^3)(x,y,kappa z)`, `a_2 = R a_1`, `a_3` vertical
   (section 6), the gap squares, Lagrange's identity, the kinematic radial identity, `H = E`, and
   `-dH/drho = 2 m rho''`. Each is a short computation; all agree with the program.
2. **Exact rational instances, independent of the prover.** A separate script built 100 exact
   instances on Pythagorean data (`rho`, `kappa z`, `s` integer legs; `cos,sin` rational; four mass
   triples) with rational, nonzero gaps, and checked by exact `Fraction` arithmetic that the field
   identity, `a_2 = R a_1`, `a_3` vertical, the radial and vertical reduced components, and the
   vanishing tangential component all hold. Result: 100 / 100.
3. **Equivariance by a second method.** 2000 random exact-configuration instances with equal inner
   masses all satisfy `a(Sigma x) = Sigma a(x)`; with unequal inner masses the identity fails
   generically (verified). This matches the hand proof and the program's two theorems.
4. **The two-sign test against the direct root.** 1995 exact cases (`A, B, E, d` rational, `D`
   allowed irrational) compared `[q(2d) < 0 and q'(2d) > 0]` with `[2d < r_-]` decided by exact
   squares: 0 mismatches. Correction 2 (`E <= 0 => D <= A`; `E > 0 => D > A`) held on the same
   grid. The file's instance (`D^2 = 77/4`; `NOHIT` at `d = 1/50`, not at `d = 1/10`) reproduced.
5. **The integrals along the flow (evidence, not proof).** A float RK4 integration of the reduced
   system over `t = 20` gave `max|E - E_0| ~ 1.6e-13` and `max|L - L_0| ~ 1.1e-16`; a float run is
   evidence only, and the proof is the exact chain-rule check in the program.
6. **Discrimination test on the prover check.** A scratch copy of the program with the target
   `a_3` coefficient perturbed (`2 G -> 3 G`) makes `the_isosceles_field_matches_newton_including_the_symmetry`
   fail (`chemlean` prints `theorem ... is false`, exit 1). So the identity check is not vacuous.
7. **The prover's reach cross-checked.** `change`/`show` implement the chain rule and a zero-form
   test, so the conservation and Hamiltonian theorems are genuine identities, not samples; the
   `given` hypotheses they use (`rho > 0`, `s > 0`, `s^2 = rho^2 + kappa^2 z^2`, `D^2 = A^2 + 4EB`,
   `sqk^2 = kappa`) are definitions, not extra strength.

One defect was found and fixed: the earlier text called `a` "rational" off collisions; it is
real-analytic (section 4). No mathematical step changed; no claim was weakened.

Independent runs of the program: `ok (28 theorems; resting 11 on assumptions)`; `--sorries` lists
none; `ruff` clean. The default verdict of a check that cannot decide is "gap", and this check
returned "sound"; the eleven "assumptions" are the `given` hypotheses listed above.

## 11. What is shown, and what is not

Shown, machine checked for all data or hand-proved:

1. `R` is an isometry fixing the axis and flipping the pair plane; the isosceles start is
   `Sigma`-fixed (section 2).
2. `a(Sigma q) = Sigma a(q)` for all data (all masses symbolically) when `m1 = m2`, and its failure
   when `m1 != m2` (section 3).
3. Picard-Lindelof uniqueness (Claim 4.1) and continuation (Corollary 4.2), by hand (section 4).
4. Invariance of `I` (Theorem 2, section 5).
5. The reduced equations (R),(Z),(T) in rational physical time, the spin and energy integrals, and
   the Hamiltonian (section 6).
6. The dictionary with `sqk^2 = kappa`, and Correction 1 (section 7).
7. The floor chain with the sign condition, the two-sign test and sharpness, and Correction 2
   (section 8).
8. Continuation under the floor, and the lift (Theorem 4, section 9).

Named `sorry`s: **none.**

Not shown, and outside this lemma: that `I` has an open set of starts (it is measure zero); that a
return map on a section exists; the KAM / invariant-circle step; any statement for `ell = 0` or for
unequal inner masses; a turn margin uniform in the trip index; and the parent theorem D. The joins
J1 to J4 are the file's modelling input and formalities: J1 is the physical model, J2 is an unused
triviality, J3 is proved, and J4 is shown in sections 4, 5 and 9.

**Interface to H (left to the H fleet).** The isosceles family is the polar configuration of
subtree H (third body on the pair's axis, `CORE-c1-drift` 4.3); no H result is used or assumed here.

## 12. Checks

```sh
uv run chemlean three_bodies/leaves/b4-s1-excursions-b4-compact-isosceles-invariance.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-b4-compact-isosceles-invariance.chem.py
uv run ruff check three_bodies/leaves/b4-s1-excursions-b4-compact-isosceles-invariance.chem.py
uv run ruff format --check three_bodies/leaves/b4-s1-excursions-b4-compact-isosceles-invariance.chem.py
```

Results: `ok (28 theorems; resting 11 on assumptions)`; `--sorries` lists none (the eleven
assumptions are the `given` hypotheses); `ruff` passes both checks. The program's `@main` prints
`compact isosceles invariance: identities True ; symmetry closed True ; floor chain True`. No float
is used anywhere in the program; every exact instance uses `fractions.Fraction` and integer square
roots. The algebraic identities are checked by exact multivariate polynomial arithmetic over `Q`, so
they hold for all coordinates, not at samples, for each rational mass triple.
