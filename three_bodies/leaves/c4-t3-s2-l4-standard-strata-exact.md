# c4-t3-s2-l4: the standard strata, exact equations and exact invariance

Serves core c4-t3, strategy S2, as the part of Z(c) that a program can check now.
Program: [c4-t3-s2-l4-standard-strata-exact.chem.py](c4-t3-s2-l4-standard-strata-exact.chem.py).
`uv run chemlean` on it passes 22 theorems. Five rest on a named `sorry` (section 9).

## Status

**proved-conditional.** The cofactor identities for all four strata are checked exactly,
as polynomial identities with Fraction coefficients. The geometry that says the equations
cut out the stated states is by hand, and three of its steps are named sorries. Nothing
here says these strata are all of Z(c).

## Joins made by reading, and sources

Joins that no program checks:

* J1. The polynomial lift is the one of t2 and L5' (J1 of t2): `s_ij = 1/|q_i - q_j|`, with
  `s_ij' = -s_ij^3 (r_ij . r_ij')`. I wrote it again in relative coordinates. The program checks
  that it equals the difference of Newton's accelerations (a different path to the same field).
* J2. The geometric reading of each stratum (sections 3 to 6). Sorries 1 and 2 of section 9.
* J3. "Homographic motions are exactly the Euler and Lagrange ones" is classical and **quoted,
  not read**. The strata below are defined by equations. Nothing rests on this fact.
* J4. A stratum meets each classical level in a proper subset (sorry 4).
* J5. The meaning of "rational start" (section 1, correction 1).

| Source | Status |
| --- | --- |
| [r2-g9-t3-parabolic-witness-L5prime.md](r2-g9-t3-parabolic-witness-L5prime.md), Theorems 1 to 3 | read |
| [t2-finite-checkability-of-witnesses.md](t2-finite-checkability-of-witnesses.md), lines about the lift | read in part |
| [r2-g7-f3-rational-euler-homothetic-starts.md](r2-g7-f3-rational-euler-homothetic-starts.md), section 1 (the quintic `P`) | read in part. I check my quintic against its `P` by program. |
| [f3-no-rational-lagrange-cp.md](f3-no-rational-lagrange-cp.md), Claim A | read, sections 1 and 2. The descent for `y^2+z^2=3` is its sorry, not mine. |
| Laplace, Lagrange, Wintner on homographic motion; Moulton 1910 | quoted, **not read** |

No float is used.

## 1. The statement, and what is corrected

Asked: Q-defining equations in the lifted variables of the planar, collinear, isosceles
(`m_i = m_j`) and homographic strata. Exact invariance by a cofactor matrix. An exact
membership test.

Four points need care.

**Correction 1: a rational start has irrational lift in general.** A start is rational when
places and velocities are in `Q^3`. Then `s_ij = 1/sqrt(rational)`. It is rational only if the
squared distance is a rational square. So the lifted point is rational only for special starts.
L5' Theorem 1(a) says `I(x)` has rational generators "because x and the field are rational".
For a start with irrational `s` that is wrong as written. The generators have coefficients in
`Q(s_12, s_13, s_23)`. The orbit ideal of the lifted point is defined over that field, and its
Galois conjugates are the ideals of the lifted points with signs of the `s_ij` flipped. Their union
is Q-defined. The strata below avoid the issue: planar, collinear and Lagrange use no `s` in the
test, and isosceles and Euler need only `s^2`, which is rational (section 7).

**Correction 2: sheets.** `D_ij = s_ij^2 |r_ij|^2 - 1 = 0` has eight sign sheets. Only `s > 0` is
physical. The lifted ideals below are right on the whole variety `V(D)`, but the equivalence with
the geometric strata uses `s > 0`.

**Correction 3: "isosceles" needs equal masses.** For `m_i != m_j` a symmetric triangle is not
invariant. The program treats the stratum in the mass level `m_i = m_j`, where `m_j` is replaced
by `m_i` in the field. Masses are constants of the lift (`m' = 0`).

**Correction 4: collinear is not the Euler stratum.** "Collinear stratum" means positions and
velocities all on one line (rank of `[a b va vb]` at most 1). An Euler homographic start has
collinear places and a velocity that turns. It is planar, not collinear. The two meet exactly
in the homothetic Euler starts. The program shows both (section 8).

## 2. Variables and field

Relative variables, so the centre-of-mass integrals are gone: `a = q2 - q1`, `b = q3 - q1`,
`va = a'`, `vb = b'`, and `s12, s13, s23`, masses `m1, m2, m3` (`G = 1`).
The field is

    a' = va,  b' = vb,  va' = F = alpha a + beta b,  vb' = G = gamma a + delta b,
    s12' = -s12^3 a.va,  s13' = -s13^3 b.vb,  s23' = -s23^3 (a-b).(va-vb),

    alpha = -(m1+m2) s12^3 - m3 s23^3      beta  = m3 (s23^3 - s13^3)
    gamma = m2 (s23^3 - s12^3)             delta = -(m1+m3) s13^3 - m2 s23^3.

Theorem `the_relative_field_is_newtons_difference_of_accelerations`: `F = q2'' - q1''` and
`G = q3'' - q1''` from Newton's law. Theorem `the_distance_relations_are_invariant_by_a_cofactor`:
`L D_12 = -2 s12^2 (a.va) D_12`, and the same for 13 and 23. So `V(D)` is invariant.

A **cofactor certificate** for generators `g_1..g_n` is a matrix `C` of polynomials with
`L g_i = sum_j C_ij g_j`. Then `V(g)` is flow invariant and `(g)` is an `L`-stable ideal
(L5' Theorem 1(b), Theorem 3). The program searches for `C` by substitution and division, then
**re-expands `sum_j C_ij g_j` and compares it with `L g_i`**. Only that last step is trusted.

## 3. Planar stratum

`rank [a b va vb] <= 2`: the four minors

    M1 = det(a,b,va),  M2 = det(a,b,vb),  M3 = det(a,va,vb),  M4 = det(b,va,vb).

Cofactors (hand derived, checked): `F` and `G` lie in `span(a,b)`, so

    L M1 = -M3,   L M2 = -M4,   L M3 = beta M2 - delta M1,   L M4 = gamma M1 - alpha M2.

This is `the_planar_stratum_is_invariant_by_a_cofactor_matrix`. Meaning: all places and
velocities, relative to body 1, lie in one plane through the origin. It has dimension 10 in the
12-dimensional relative phase space (two for the plane, eight for the vectors in it).

## 4. Collinear stratum

`rank [a b va vb] <= 1`: the six cross products `a x b, a x va, a x vb, b x va, b x vb, va x vb`
(18 equations). Cofactors, each acting componentwise:

    L(a x b)   = a x vb - b x va
    L(a x va)  = beta (a x b)
    L(a x vb)  = va x vb + delta (a x b)
    L(b x va)  = -(va x vb) - alpha (a x b)
    L(b x vb)  = -gamma (a x b)
    L(va x vb) = alpha (a x vb) + beta (b x vb) - gamma (a x va) - delta (b x va).

Theorem `the_collinear_stratum_is_invariant_by_a_cofactor_matrix`. Theorem
`the_collinear_stratum_lies_inside_the_planar_stratum_by_polynomial_cofactors` writes each
`M_i` as `(cross product) . (vector)`, so collinear is inside planar as an inclusion of ideals.
Dimension 6.

## 5. Isosceles strata, `m_i = m_j`

Pair `(i, j)`, third body `k`. Put `d = q_i - q_j`, `r = q_k - (q_i + q_j)/2`, `P = v_i - v_j`,
`V = v_k - (v_i + v_j)/2`. All four are linear in `a, b, va, vb` and unchanged by a translation
or a boost. The generators (8, with `tau = s_ik - s_jk`):

    d.r,  P.r,  d.V,  P.V,  (r x V)_1, (r x V)_2, (r x V)_3,  tau.

**Why not only the three obvious equations.** The first guess is `d.r = P.r = 0`, `V x r = 0`
(the half turn about the axis through `q_k` and the midpoint). Its ideal is not invariant:
`L(d.r) = P.r + d.V`, and `d.V` is not in it. So `d.V` and `P.V` are needed. And `s_ik = s_jk`
(`tau`) is needed too, because `s_ik^3 - s_jk^3` appears in the field and is not a multiple of
`d.r` in a polynomial ring. It is a multiple of `tau`. On `s > 0` it follows from `d.r = 0`
(`|q_k - q_i|^2 - |q_k - q_j|^2 = -2 d.r`, up to sign), so it adds no points to the real stratum.

With `T1 = s_ik^2 + s_ik s_jk + s_jk^2`, `m` the common mass, `m3` the mass of body `k`,
`kap = (m + m3/2)/2`, `E = -(m + m3/2)(s_ik^3 + s_jk^3)`,
`A = -2 m s_ij^3 - (m3/2)(s_ik^3 + s_jk^3)`, one has `P' = A d + m3 T1 tau r` and
`V' = E r + kap T1 tau d`. Then:

    L(d.r)   = P.r + d.V
    L(P.r)   = A (d.r) + P.V + m3 T1 (r.r) tau
    L(d.V)   = P.V + E (d.r) + kap T1 (d.d) tau
    L(P.V)   = A (d.V) + E (P.r) + T1 (m3 r.V + kap P.d) tau
    L(r x V) = kap T1 (r x d) tau
    L(tau)   = (s_ik^3 + s_jk^3)/2 (P.r + d.V) - T1 (r.V + d.P/4) tau.

Theorem `the_isosceles_stratum_is_invariant_by_a_cofactor_matrix_for_each_pair` checks this for
`(i,j) = (1,2), (1,3), (2,3)`, with `m_j` replaced by `m_i` in the field.

**Geometry (sorry 1).** On `s > 0`, the zero set is exactly the set of states for which some half
turn `R` about a line through the midpoint of `q_i q_j` swaps `q_i, q_j` and `v_i, v_j` and fixes
`q_k` and the direction of `v_k` (in the centre-of-mass frame). If `r != 0` take the axis along `r`:
then `d, P` are normal to it and `V` is parallel to it. If `r = 0` take the axis along `V`, or
any axis normal to `d` and `P` when `V = 0`. Dimension 8.

## 6. Homographic strata

Homographic means the shape stays similar for all time. By J3 these are the Lagrange (equilateral)
and Euler (collinear) motions. I define two strata by equations and take their union.

### 6.1 Lagrange, in the Gram ring

Scalars `A=a.a, B=b.b, C=a.b, p=a.va, q=a.vb, r=b.va, u=b.vb, X=va.va, Y=va.vb, Z=vb.vb`.
The field acts on them inside the Gram ring (`A' = 2p`, `C' = q + r`, `p' = X + alpha A + beta C`,
and so on, see the program). Theorem `the_gram_map_commutes_with_the_flow_on_every_gram_scalar`
checks `phi(L_G x) = L(phi x)` for the ten scalars, where `phi` sends them to dot products. Two
derivations that agree on generators agree everywhere, so Gram cofactors carry over.

Generators (equal side, `T a = b`, `T b = b - a` the rotation by 60 degrees, `va = lam a + mu J a`):

    B - A,  C - A/2,  u - p,  q + r - p,  Z - X,  Y - X/2,  s13 - s12,  s23 - s12,
    3 A X - 3 p^2 - (q - r)^2.

On this set `beta = gamma = 0` and `alpha = delta = -(m1+m2+m3) s12^3`, so each
`a`-vector is pulled along itself. Theorem `the_lagrange_gram_stratum_is_invariant_by_a_cofactor_matrix`
finds the cofactors by substituting `B, C, u, q, Z, Y, s13, s23`. In every row the remainder is
**zero**, so the triangular generators already form an invariant ideal. The last equation
(`3AX = ...`) is then also invariant, and it is what cuts the real set down to the homographic
states. It is not needed on the right side of any row.

**Geometry (sorry 2).** The ten scalars determine the four vectors up to `O(3)`. The Gram
numbers of a model `(a, T a, lam a + mu J a, T(...))` are `B = A`, `C = A/2`, `p = u = lam A`,
`q - r = -sqrt3 mu A`, `X = Z = (lam^2 + mu^2) A`, `Y = X/2`. These satisfy the generators, and the
generators fix all ten scalars from `(A, p, X)` and the sign of `q - r`. So every real solution is
congruent to a model, hence planar and equilateral. Dimension 6, two orientations in one set
(a reflection swaps them and keeps Gram data).

### 6.2 Euler, with constants `k`, `l`, `l2`

Collinear places `b = k a` and a **common** factor for velocities `vb = k va` (rank
`[[a, va],[b, vb]] <= 1`). I add three constants with `k' = l' = l2' = 0`: `k`, `l = 1/k`,
`l2 = 1/(1-k)`. Fix the signs `eps = sign k`, `eps' = sign(1-k)`. Three classes occur:
`k > 1` `(+,-)`, `0 < k < 1` `(+,+)`, `k < 0` `(-,+)`. Generators:

    b - k a (3),  vb - k va (3),  s13 - eps l s12,  s23 - eps' l2 s12,
    k l - 1,  (1-k) l2 - 1,  Psi0,

    Psi0 = k m1 + (k-1) m2 + eps l^2 (k m3 - m1 - m3) + eps' l2^2 (m2 + k m3).

Why `l` and `l2`: `s13 = eps s12 / k` is not polynomial. With `l` it is. A constant has
derivative zero, so the three last generators have zero rows. The remaining rows come out by
substituting `b, vb, s13, s23` and dividing by `k l - 1` and `(1-k) l2 - 1`:

* `L(b - k a) = vb - k va`.
* `L(vb - k va) = (G - k F)` which equals `s12^3 Psi0 a + (delta - k beta)(b - k a)` plus
  multiples of the other generators. This is where the central-configuration (CC) equation enters.
* `L(s13 - eps l s12)` and `L(s23 - eps' l2 s12)` are multiples of `k l - 1` and `(1-k) l2 - 1`.

Theorem `the_euler_stratum_is_invariant_by_a_cofactor_matrix_in_each_sign_class` checks all
three classes.

**The quintic.** After clearing `l, l2`, `k^2 (1-k)^2 Psi0 = chi(k)` with
`chi(k) = k^2(1-k)^2 (k m1 + (k-1) m2) + eps (1-k)^2 (k m3 - m1 - m3) + eps' k^2 (m2 + k m3)`.
Theorem `the_cc_generator_psi0_is_the_quintic_up_to_the_two_unit_relations` shows this is in
`(k l - 1, (1-k) l2 - 1)`. Theorem `the_euler_quintic_is_the_f3_quintic_in_each_region` checks, at
40 values of `k` and four mass triples, that `chi` equals the f3 polynomial `P(rho)`:
`chi = P(k-1)` for `k > 1` (order 1,2,3), `chi = -k^5 P((1-k)/k)` for `0<k<1` (body 3 in the
middle), `chi = -k^5 P(-1/k)` for `k < 0` (body 1 in the middle). The check is a finite list of
points, but `chi` is of degree 5 in `k` and linear in the masses, so 6 points per triple and 4
generic triples settle it. I did not write that argument as a theorem.

The Euler stratum is the image of the extended set under forgetting `k, l, l2`. Since
`k = (a.b)/(a.a)` and `a.a` is a unit (from `D12`), the image is the zero set of the
equations with `k` replaced by `(a.b)/(a.a)`. Dimension 6 for each of the three admissible `k` (by f3 (a): exactly one
positive root per middle body, so one `k` per sign class).

## 7. Exact membership test for a rational start

Input: `q_1, q_2, q_3, v_1, v_2, v_3` in `Q^3`, masses in `Q_{>0}`. Compute
`a, b, va, vb`. All tests below are finite sums and products of rationals.

* **Planar.** `det(a,b,va) = det(a,b,vb) = det(a,va,vb) = det(b,va,vb) = 0`.
* **Collinear.** The six cross products vanish.
* **Isosceles `(i,j)`.** `m_i = m_j`, and `d.r = P.r = d.V = P.V = 0`, `r x V = 0`.
  `tau = 0` is not tested: on `s > 0` it is `d.r = 0`. If the lift is rational it can be
  evaluated directly; the program agrees.
* **Lagrange.** `a.a != 0` and the seven Gram equations of 6.1 (`B=A`, `C=A/2`, `u=p`, `q+r=p`, `Z=X`, `Y=X/2`, and `3AX = 3p^2+(q-r)^2`), each with rational entries. The two `s` equations follow from `B=A`, `C=A/2` on `s>0`.
* **Euler.** `a.a != 0`, `a x b = 0`, `k = a.b/a.a`, `k != 0, 1`, `vb = k va`, and
  `chi_{eps, eps'}(k) = 0` with `eps = sign k`, `eps' = sign(1-k)`. A finite check:
  `k` is a rational root of an explicit quintic, so by the rational root theorem it comes from
  finitely many candidates.
* **Homographic.** Lagrange or Euler.

## 8. What the program also shows

* `the_membership_tests_agree_with_the_hand_examples`: an Euler start with equal masses
  (`q = -1, 1, 0` on a line, `k = 1/2`, `va = (1,3,0)`, `vb = va/2`) is in Euler and planar, not
  collinear. Changing `vb` leaves Euler. A homothetic Euler start is both collinear and Euler.
  A 6-5-5 triangle with `m1 = m2` and symmetric velocities is isosceles for `(1,2)`, not for
  `(1,3)`, and a kicked `v_3` leaves it. A Lagrange start (`a = (1,1,0)`, `b = (1,0,1)`,
  `va = 2b`, `vb = 2(b - a)`) is in Lagrange and planar.
* Three theorems check `L^j g (x) = 0` for `j = 0..4` for every generator at starts whose lift is
  rational: Euler (equal masses), isosceles (6-5-5), and planar and collinear examples. This is
  L5' Lemma 1 as a corroboration. It is not a proof, since the cofactor identities already prove it.
* `the_lagrange_example_has_no_rational_lift_as_the_f3_leaf_predicts`: the side squared is 2, so
  `s = 1/sqrt 2`. By f3 Claim A (its descent for `y^2+z^2=3` is a named sorry there, a standard fact) this is general: **no start with all `s_ij` rational lies in the
  Lagrange stratum**. So for the lifted-rational reading of "rational start" the Lagrange stratum
  has no points. For the base-rational reading it has many.

## 9. Named sorries (`--sorries`)

1. Isosceles geometry on `s > 0` (section 5).
2. Gram data describe the equilateral homographic states (section 6.1).
3. Every homographic orbit is Euler or Lagrange. Quoted, not read, and unused.
4. Each stratum meets each classical level `M_c` in a proper closed subset. Needed for
   "V_x != M_c on the stratum". Hand argument not written.
5. `k` is rational for a rational Euler start. True because `k = a.b / a.a`; I did not state it as a
   program theorem, so it is a sorry rather than a proof.

## 10. What this gives, and what it does not

Gives. For the four standard families there is a finite, explicit, Q-defined, flow invariant
Zariski closed set, with an exact checkable certificate, and an exact test of membership. This is
the part of "x is algebraically special" that is known by name. For an `x` in one of them,
`V_x` is inside the stratum (L5' Theorem 1(c)), so `V_x` is not the whole level once sorry 4 holds.

Does not give.

* That these are all of `Z(c)`. Nothing here finds other invariant hypersurfaces or the strata of
  codimension two or more. That needs the D-variety finiteness of strategy S2, which is not used.
* Irreducibility or minimality: `V_x` can be smaller than the stratum.
* Anything about a start off the strata.
* The sign sheets of the lift, beyond the equivalences above.

## 11. Sublemmas left

* c4-t3-s2-l4-a: sorry 1 and 2 as written proofs (finite, by hand; no new tool needed).
* c4-t3-s2-l4-b: sorry 4, a nonplanar state in every level `(E, L)`.
* c4-t3-s2-l4-c: the stratum closure under all permutations of the labels in the Euler classes
  (the program has one chart `a = q2-q1, b = q3-q1`, and the class `k` takes care of the orders).
* Pass to S1-l4: the lifted-rationality correction of section 1 changes what "defined over Q"
  means for `I(x)`.
