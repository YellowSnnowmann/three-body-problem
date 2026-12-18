# h24-lambda-assembly-and-saddle

Leaf of H24 in [LEAF_B.md](../../LEAF_B.md), for
[note 183](../notes/183-b-polar-torque.md) section 4, equation (5).
Program: [h24-lambda-assembly-and-saddle.totum.py](h24-lambda-assembly-and-saddle.totum.py).

## Verdict

**proved-conditional.** The statement is true. (Review: sound; J6 added, rate on the eta-ball only.) Every step is shown, by
totum or by hand below, except three inputs taken from other places
(J1, J2, J4). No claim is weakened. The result is sharper than stated:
the slow eigenvalues are +-p^2 sqrt(Lambda)|A| + O(p^3), not only + o(p^2).

What is new against the first attempt:

* The implicit function step (old J3) is gone. In its place there is an
  elementary count: four sign tests, the intermediate value theorem, and
  the fact that a degree-four polynomial has at most four roots
  (section 5). No Fenichel theory and no implicit function theorem.
* No Schur inverse is needed. A row-scaling identity, true for every
  4x4 matrix, turns the scaled characteristic polynomial into a plain
  determinant (section 4).
* The "fifth variable |A|" (old J4) is no longer an open gap. In the
  section chart of note 184, |A| is a function of (t, z), t is a neutral
  parameter, and every term through which |A| could enter the 4x4
  Jacobian has a factor sin(phi), which is zero at both alignments
  (section 6). What is left of J4 is only a join by reading to that chart.

`--sorries` lists exactly three sorries: J1, J2, J4. Since 2026-12-18 J1
and J4 are not sorries of their own (below), and the list is J2 and the
sorries that J1 and J4 rest on: h23's R4 and what its R1, R2 call (through
(4)), h24-slow's completeness, and H21's N1 and N2.

## Joins made by reading (no program checks them)

* **J1.** On the fast graph, for |A| and phi near the alignments,
  T = Lambda X Y1. That is (4) plus the three terms of the sibling leaf
  [h24-slow-row-correction-terms](h24-slow-row-correction-terms.md),
  taken as that leaf states them. That leaf is itself conditional (its
  completeness sorry). Since 2026-12-18 the program calls, for J1, the
  sibling's checked three means on the graph `u1 = 0`, `z = -w Y1/8` and
  its checked coefficient `(15 - 35 nu + w^2)/32`, its completeness
  sorry, and (4) as [h23](h23-torque-integration-by-parts.md) states it
  (`h23_torque_value`, conditional on its R1, R2 and R4). **J1' (read):**
  T on the fast graph is (4) plus the three terms (J1's own words, and
  the sibling's section 1 with its joins 1, 3 and 4); the means are
  polynomials in X and Y1, so they hold for every `|A| < 1` and phi.
* **J2.** The rows (2) of note 183 hold on a fixed neighbourhood U of the
  points (1), with remainders that are C^1. Value and first derivatives
  are O(p) in rows u1, u2, O(p^3) in row phi, and p^4 O(p) in row C.
  Note 183 section 1 claims differentiated estimates "with any preassigned
  finite number of derivatives". Taken as given.
* **J4.** Note 184 section 3: with the remainder dropped the section map
  in (lambda, t, z) is (lambda + omega(t,z), t, Z(t,z)). |A| is recovered
  from energy as a C^1 function of (t, z), with bounded derivatives, and
  |A| is near e(t), close to 1, on the band (so |A| >= 1/2, say). Since
  2026-12-18 the program calls, for J4, H21's N1 and N2 (the sorries of
  [h21-return-map-differentiated](h21-return-map-differentiated.md)),
  that leaf's checked outer Kepler identities and band step, and
  [h15](h15-traverse-selection.md)'s checked `|A|^2 >= 1/4`. **J4'
  (read):** with the remainder dropped the system is the truncated
  normal form, which has no lambda: t is its first integral and its flow
  commutes with shifts of lambda, so its return map is
  (lambda + omega(t,z), t, Z(t,z)), smooth (that leaf's (A)); |A|^2 =
  1 - 2 beta eta^2/K with beta, eta smooth in (t, z) (its sections 2, 3
  and 7a) and |A| bounded below, so |A| is C^1 with bounded derivatives;
  on the band h15 gives |A| >= 1/2.
* **J6.** Smoothness of T and |A| (first derivatives Lipschitz near (1)),
  needed only for the O(eta) rate on the eta-ball, not at eta = 0. Note 183
  section 4 says T is smooth; not checked further.
* **J5 (scope, not a gap of this leaf).** That this local sign calculation
  controls any real orbit. That belongs to H3 and H4.

Standard facts used without looking them up: the intermediate value
theorem; a real polynomial of degree n has at most n roots; the Leibniz
formula for a determinant; eigenvalues of I + Delta J are 1 + Delta l.

## Sources

* [Note 183](../notes/183-b-polar-torque.md), sections 1, 2 and 4: **read.**
  Equations (2), (4), (5) and the setting are taken from it.
* [Note 184](../notes/184-b-polar-band.md), sections 2 and 3: **read.**
  The points (1), the chart (lambda, t, z), the map form and e(t) are
  taken from it. Its stated multipliers 1 +- Delta(sqrt6 + o(1)),
  1 +- Delta p^2 (sqrt(Lambda) e(t) + o(1)) agree with what is shown here.
* [h24-slow-row-correction-terms](h24-slow-row-correction-terms.md): **read**
  (first 150 lines). Used only through J1.
* Fenichel theory: **not read and not used.**

## 1. Assembly of Lambda (totum: `lambda_assembly`, `lambda_positive`)

Divide each term by X Y1. The four coefficients are

    (4):  5 nu/16          term 1:  0
    term 2:  w^2/32        term 3:  15 (1 - 3 nu)/32.

Sum: (10 nu + w^2 + 15 - 45 nu)/32 = (15 - 35 nu + w^2)/32. With
delta^2 = 1 - 4 nu and w = 5 delta/4, w^2 = 25 (1 - 4 nu)/16, so

    Lambda = (265 - 660 nu)/512.

For 0 <= nu <= 1/4 this is at least 25/128 > 0. Here nu = alpha beta with
alpha + beta = 1, so 0 < nu <= 1/4 always. (The sibling leaf notes that
the common factor removed is p^4, not nu p^4; the formula (5) is right.)

## 2. The alignments and the fast block (totum: `alignment_derivative`, `fast_block`, `graph_derivative_is_schur_entry`)

X = |A| cos phi, Y1 = |A| sin phi, so X Y1 = |A|^2 sin phi cos phi. Its
phi-derivative is |A|^2 (cos^2 - sin^2), which is |A|^2 at phi = 0 or pi.

The fast rows u1' = 2 u2 + w Y1/4, u2' = 3 u1 have matrix
M = [[0,2],[3,0]], det(M - l) = l^2 - 6, det M = -6. Their zero is
u1 = 0, u2 = z(phi) = -w Y1/8. At the alignments Y1 = 0, so the points (1)
of note 184, u1 = u2 = v = 0 and phi = 0 or pi, lie on the fast graph.

Let b = w |A| cos(phi0)/4, the phi-derivative of w Y1/4, and let t1, t2,
tphi be the partial derivatives of T in u1, u2, phi. Then dz/dphi = -b/2,
and the derivative of T along the graph is

    S21 = tphi + t2 dz/dphi = tphi - t2 b/2.

By J1 and the line above, S21 = Lambda |A|^2 = r^2, with
r = sqrt(Lambda) |A| > 0.

## 3. Setting up the Jacobian

Order the variables z = (u1, u2, phi, v). The map coordinate is v, and
D0 v = D0 C / p^2 exactly, since v = (C - sigma p)/p^2 and sigma p is fixed.
So by (2) the field D0 z has the rows

    2 u2 + w Y1/4 + O(p),   3 u1 + O(p),   p^2 v + O(p^3),   p^2 (T + O(p)).

Let J_p(z) be its derivative at a point z of U. Write it in 2x2 blocks,
taking p^2 out of the last two rows:

    J_p = [[ M_p, B_p ], [ p^2 C_p, p^2 D_p ]].

By J2 (and section 6 for the role of |A|), at every z in U

    M_p = M + O(p),           B_p = [[b, 0], [0, 0]] + O(p),
    C_p = [[0, 0], [t1, t2]] + O(p),   D_p = [[0, 1], [tphi, 0]] + O(p).

Here b, t1, t2, tphi are evaluated at z. At the points (1) they are the
numbers of section 2. Within distance eta of (1) they move by O(eta) only
if the first derivatives of T and of |A| are Lipschitz there. Note 183
section 4 says "the rest of T is smooth" (read), but gives no uniform
bound, and J4 gives |A| only as C^1. This is a further hand join (J6). If
only continuity holds, read every O(eta) below as o(1) as eta -> 0
(a modulus of continuity). Nothing changes at eta = 0, where the
O(p^3) statement stands, and the qualitative saddle count on a small
eta-ball is the same.

The first attempt also checked the exact characteristic polynomial of the
model (remainders dropped), (l^2 - 6) l^2 - p^4 tphi (l^2 - 6)
- p^4 b (l t1 + 3 t2) (`characteristic_polynomial_of_the_model`). It is
not needed below, but it agrees with everything that follows.

## 4. Two determinants that need no inverse

**Row scaling** (`row_scaling`, checked for all sixteen entries free).
For any 2x2 blocks,

    det(J_p - p^2 k I) = p^4 det N_p(k),
    N_p(k) = [[ M_p - p^2 k I, B_p ], [ C_p, D_p - k I ]].

Proof: take p^2 out of each of the last two rows.

So the scaled polynomial g_p(k) = p^-4 chi_p(p^2 k), with
chi_p(l) = det(J_p - l I), is det N_p(k). Its limit matrix is

    N_0(k) = [[0,2,b,0],[3,0,0,0],[0,0,-k,1],[t1,t2,tphi,-k]],

and (`slow_limit_determinant`)

    det N_0(k) = -6 (k^2 - S21) = -6 (k^2 - r^2)   at the points (1).

**Fast limit** (`fast_limit_determinant`). Let J_inf = [[M, B],[0, 0]]
with any 2x2 block B. Then det(J_inf - l I) = (l^2 - 6) l^2.

## 5. The four eigenvalues, by counting sign changes

**Lipschitz bound for det** (hand, with `telescoping` and
`telescoping_term_bound`). Let N and E be 4x4 with |N_ij| <= m and
|E_ij| <= eps, m, eps >= 0. By the Leibniz formula det is a sum of 24
signed products of four entries, one from each row. For one product,

    prod(a_i + e_i) - prod a_i
      = e1 (a2+e2)(a3+e3)(a4+e4) + a1 e2 (a3+e3)(a4+e4)
        + a1 a2 e3 (a4+e4) + a1 a2 a3 e4,

and each of the four terms is at most eps (m + eps)^3 in size. Hence

    |det(N + E) - det N| <= 96 eps (m + eps)^3.                      (L)

**Slow pair.** Fix a point z in U within eta of one of the points (1).
For |k| <= 2r every entry of N_p(k) - N_0(k) at (1) is at most
K (p + eta + p^2 r), by section 3. Here K depends only on U and the
constants of J2, and m (a bound for the entries of N_0(k), |k| <= 2r) is
fixed. By (L), for p, eta small,

    |g_p(k) - (-6)(k^2 - r^2)| <= eps_s := K' (p + eta)   for |k| <= 2r.

Take d with eps_s < 6 r d and d < r, for example d = eps_s/(3r) when that
is below r. Then (`slow_sign_tests`, using that k^2 - r^2 is even in k)

    g_p(r + d) < 0,  g_p(r - d) > 0,  g_p(-r + d) > 0,  g_p(-r - d) < 0.

g_p is a polynomial in k, so by the intermediate value theorem it has a
root in (r - d, r + d) and one in (-r - d, -r + d). As l = p^2 k, chi_p
has a root in p^2 (r - d, r + d) and one in p^2 (-r - d, -r + d).

**Fast pair.** For |l| <= 3 the entries of J_p - l I and J_inf - l I,
with J_inf = [[M, B], [0, 0]] and B = [[b, 0], [0, 0]] at (1), differ by at most
K (p + eta): the fast rows by J2, the slow rows because they carry p^2.
Entries are bounded by a fixed m'. By (L) and the fast limit,

    |chi_p(l) - (l^2 - 6) l^2| <= eps_f := K'' (p + eta)    for |l| <= 3.

Take s with eps_f < 3 s and s <= 3, for example s = eps_f/2. Then
(`fast_sign_tests`) chi_p > 0 where l^2 = 6 + s and chi_p < 0 where
l^2 = 6 - s, at both signs of l. So chi_p has a root with
sqrt(6 - s) < l < sqrt(6 + s), and one with -sqrt(6 + s) < l < -sqrt(6 - s).

**Count.** For p small the four intervals are disjoint: the slow ones lie
within 2 r p^2 of 0 and are separated by 0 since d < r; the fast ones lie
beyond sqrt 3. chi_p is a real monic polynomial of degree four, so it has
no other roots. Hence all four eigenvalues of J_p are real and simple:

    l = +-sqrt 6 + O(p + eta),       l = +-p^2 (r + O(p + eta)).

At the points (1) themselves eta = 0, so the slow eigenvalues are
+-p^2 sqrt(Lambda) |A| + O(p^3) and the fast ones +-sqrt 6 + O(p).
That is two positive and two negative eigenvalues, the saddle split of
H24. The bound is uniform on the eta-ball, so it holds equally at the
nearby zero z_*(t) of note 184, which this leaf does not need to construct.

**Map.** D0 is the increment over one circuit divided by
Delta = 2 pi a0 p^3. So the derivative of z -> Z(t, z) is I + Delta J_p,
whose eigenvalues are exactly 1 + Delta l. For p small Delta |l| < 2, so
(`map_multipliers`) the two positive l give multipliers above 1 and the
two negative l give multipliers in (-1, 1). These are two expanding and
two contracting directions of the map. Note that the slow multipliers are
1 +- Delta p^2 (r + O(p)), with a gap of order p^5 from 1, as note 184
uses.

## 6. The variable |A| (the old J4)

In the chart (lambda, t, z) of note 184 the return map, with the remainder
dropped, is (lambda + omega(t,z), t, Z(t,z)) (J4). Its derivative is block
triangular, with diagonal blocks 1 (lambda), 1 (t) and I + Delta J_p (z).
So beyond the neutral pair the normal multipliers are exactly those of
section 5. The variable t is a parameter, not a fifth dynamic direction.

But |A| is not fixed inside a fibre of t: it is a C^1 function |A|(t, z)
(J4). It enters the rows (2) through X = |A| cos phi and Y1 = |A| sin phi.
Its contributions to the Jacobian vanish at the alignments:

* Fast row: d/d|A| of w |A| sin phi/4 is w sin phi/4 = 0 at sin phi = 0.
  The same holds for z = -w |A| sin phi/8.
* Slow row: at phi = phi0 the point (u1, u2) = (0, 0) = (0, z(phi0)) is
  on the fast graph for every |A|. By J1, T(0, 0, X, 0) = Lambda X 0 = 0
  for all X near +-|A|. So dT/dX = 0 there, and the chain term
  (dT/dX cos phi + dT/dY1 sin phi) d|A|/dz_j is zero at sin phi = 0.

So at the points (1) the matrices of section 3 are exactly those with
|A| frozen. Within eta of (1) these terms are O(eta) (o(1) under J6), since d|A|/dz is
bounded (J4). That is absorbed in the O(eta) of section 5.

The eigenvalue +-p^2 sqrt(Lambda) |A| uses |A| at the point. As p goes to
0 on the band this tends to e(t) of note 184, which matches its formula.

## 7. Precisions to the statement

1. The statement says the slow eigenvalues are +-sqrt(Lambda)|A| p^2
   + o(p^2). True, and sharper: + O(p^3) at the points (1).
2. "Two expanding and two contracting directions" is for the normal 4x4
   block in z at fixed t. The (lambda, t) pair has multipliers exactly 1
   with the remainder dropped (section 6).
3. "Persist ... by a slow-fast (Fenichel or block-diagonalization)
   argument." Persistence holds, but by section 5, not by Fenichel. Only a
   linearization is involved, so no invariant manifold theory is needed.
4. The statement says the fast elimination "includes the derivative of z".
   Right: S21 = tphi - t2 b/2 is the derivative of T along the graph
   (section 2), and det N_0(k) = det M (k^2 - S21) up to the sign of
   det M = -6 (section 4).

## 8. What is not shown here

* J1 (sibling leaf, conditional on its completeness sorry; and h23's
  (4), conditional on R1, R2, R4). Called since 2026-12-18.
* J2 (differentiated remainder estimates of note 183 section 1).
* J4 (the chart and map form of note 184 section 3). Called since
  2026-12-18 (H21's N1, N2 and checked steps of h21-return-map and h15).
* J5 is out of scope.

No float run was made. Every number above is exact. The constants K, K',
K'' are not computed: they come from J2, which gives only orders in p.

`uv run totum` on the program: 16 theorems pass, `saddle_algebra`
rests on sorry. `--sorries` lists exactly three: J1, J2, J4. Since
2026-12-18: 18 theorems; its one sorry of its own is J2; J1 brings h23's
and h24-slow's sorries, and J4 the two H21 sorries of
h21-return-map-differentiated, which the tree lists already.
