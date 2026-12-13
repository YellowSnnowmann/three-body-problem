# c3-p2 S2 l5. Algebraic certificate exhaustion

Serves core problem c3-p2 (exact equality in P2), strategy S2. Kind: reduction plus a corrected statement.
Program: `c3-p2-s2-l5-algebraic-certificate-exhaustion.chem.py`
(`uv run chemlean FILE`, then `--sorries`).

**Status: reduced (sharper than round 2).** The lemma as worded is **not proved**, and BP and NDL
cannot prove it (section 3). It is not refuted either. Round 2 cut it down to a window of dimensions
(2 to 4 in the 6-dimensional fibre M) and one spatial slice. This round adds the missing idea, which
is the homoclinic tangle at parabolic infinity:

* **Theorem A (fibre saturation, section 9).** If V meet U is nonempty and inside W, and d = dim V_x,
  then V contains the whole stable manifold W^s(gamma_c) of each periodic orbit at infinity gamma_c,
  for c in a family C of labels of dimension exactly d - 2. For d = 2 this says that V_x is the Zariski
  closure of W^s(gamma) of the single asymptotic state of x. The proof also gives L5' Theorem 5
  (d >= 2) again, with no Bezout.
* **Theorem B (homoclinic exclusion, section 10).** If some label in C is the forward label of a
  transversal homoclinic channel, then V meet U inside W is impossible. The proof is the t2 Theorem 7
  argument carried down to every dimension.
* **Corollary C.** In the regime of Guardia, Martin, Paradela and Seara (unequal binary masses, large
  angular momentum, nearly circular binary) **the lemma holds** at every point whose label is in the
  channel region. It rests on quoted facts (J11 to J16).
* **Barrier (section 11).** If the tide is dropped (decoupled model), the lemma is **false**: the
  parabolic set is a branch of a polynomial hypersurface (checked by the program). So every proof
  has to use the coupling. GMPS find the coupling's effect exponentially small in the angular momentum,
  which is beyond all orders. So no finite-order perturbation argument can give the lemma.

What is left (HC, section 10): a transversal homoclinic channel over some label of x, outside the
GMPS regime. The claim "S2-l1's separation is the unique route in the plane" is **not** earned. It
needs HC everywhere, and also needs non-algebraic certificates ruled out.

## Joins made by reading, and sources

| Item | Status |
| --- | --- |
| [r2-g5-p2-no-extra-integral-for-structural-equality](r2-g5-p2-no-extra-integral-for-structural-equality.md) (Theorems 1, 2, Prop 3, sections 6, 7) | **read** (all of it) |
| [r2-g9-t3-parabolic-witness-L5prime](r2-g9-t3-parabolic-witness-L5prime.md) (status, sections 0 to 8, Theorems 1 to 6, Prop 7) | **read** (all of it, not only the header) |
| [t2-finite-checkability-of-witnesses](t2-finite-checkability-of-witnesses.md), Theorems 5, 7, 8, Cor 5.1, section 5.1 | **read**, proofs of 7 and 8 read, not re-derived |
| [c5-s2tail-C2](c5-s2tail-C2-no-algebraic-invariant-hypersurface-in-the-floored-set.md) section 1 and the source table | read. Used for the Darboux and cofactor vocabulary. |
| Bruns 1887, Painleve 1897 (BP) | **not read, not found.** The task names them. Nothing here rests on them, see section 3. |
| McGehee 1973, Robinson 1984, Baldoma-Fontich-Martin (Q_P); Moeckel 2007, Guardia-Martin-Paradela-Seara 2022 (Q_T) | **quoted, not read.** Theorems 1 and 3 rest on Q_P and Q_T. |
| Guardia, Martin, Paradela, Seara 2022, arXiv 2207.14351 (GMPS22) | **abstract and section 2 outline read** in a search excerpt. The body is **not read**: Theorem 4.3 (channels), Theorem 5.4 (parabolic Lambda lemma). Corollary C rests on it. |
| Baldoma, Fontich, Martin 2020 (BFM20) | **quoted, not read.** Known only from the GMPS22 outline: each periodic orbit at infinity has stable and unstable manifolds that are analytic away from infinity and smooth in the base orbit. Theorem A uses this (J12). |
| Chazy 1922 (final motions) | **not read.** The asymptotics of a parabolic escape (J11). |
| Delshams, de la Llave, Seara (homoclinic channel, scattering map) | **not read.** I take "homoclinic channel" to mean that the wave maps are local diffeomorphisms. That is how GMPS22 use the word in the outline. |
| Bochnak, Coste, Roy, *Real Algebraic Geometry* (BCR) | not re-read. Dimension facts (J15). |
| No float is used. | |

Hand joins, none checked by a program:

* **J1.** W is Sigma: kind P, no hit. Sigma meet M is the stable set A_P of parabolic infinity, and
  W^s is inside kind P (L5' J3). Named sorry.
* **J2.** Q_P and Q_T, as in t2 section 5.1. Named sorry. Q_T holds only in some regimes (quoted).
* **J3.** t2 Theorems 7, 8 and L5' Theorems 1, 5 are used as written. L5' Theorem 5 rests on its J4
  (Kepler limit of the pair) and J5 (Bezout). Named sorries.
* **J9.** The singular set of a real algebraic set has smaller dimension (real geometry, as in t2).
* **J10.** The list of finite-order isometries with permutations (section 4). Hand. I checked it by
  reading the group algebra in section 4, not against a source.
* **J11.** Parabolic escape (Chazy): the binary tends to a fixed Kepler ellipse with eccentricity below 1, the
  direction Q/|Q| tends to theta_inf, and the outer velocity tends to 0. L5' J4 is the binary part. Named sorry.
* **J12.** BFM20 as GMPS22 summarise it. W^s(gamma) of each periodic orbit gamma at infinity is an analytic
  2-dimensional manifold away from infinity, connected (a cylinder near infinity), and C^1 in gamma. Named sorry.
* **J13.** GMPS22: for unequal binary masses, large total angular momentum and a nearly circular binary,
  W^s and W^u of infinity meet transversally along two homoclinic channels. Named sorry.
* **J14.** The parabolic Lambda lemma of GMPS22 (Theorem 5.4, not read), run in backward time by the reversing
  symmetry (q, p, t) -> (q, -p, -t), which swaps W^s and W^u. In the form used in section 10. Named sorry.
* **J15.** Real algebraic geometry (BCR). The Zariski closure of a semialgebraic set has the same dimension. A
  real polynomial that does not vanish on an irreducible set cuts it in smaller dimension. A real algebraic
  set contains no C^1 submanifold of larger dimension. Named sorry.
* **J16.** GMPS22 work in the space reduced by rotations (5 dimensions at fixed energy). Lifting their
  channel and Lambda lemma to M (6 dimensions) is a hand step: the rotation acts freely and adds a neutral
  direction. Named sorry.

What the program checks, exactly: the dimension count (12 - 6 = 6, n = 7), the window `{2, 3, 4}`,
that a thin set contradicts nothing of the form "empty interior", and the algebra of the two
spatial slices in section 4 (isosceles by reflection, inversion). It checks no three-body theorem.
Round 3 adds: the label counts, the rank case analysis of Theorem A, the two transversality
determinants of section 10, and the two identities of the decoupled model of section 11.

## 0. The statement, and what is wrong with it

As given: planar problem, E < 0. V a Q-algebraic invariant set, U open, V meet U meet {hit} empty.
If V meet U is inside W, then V meet U is empty.

I read W as Sigma (J1). Four points.

1. **The hit hypothesis is redundant.** Sigma is a set of no-hit starts, so V meet U inside W
   already gives V meet U meet {hit} empty. It adds nothing. It would matter only if W
   were read as a set that may contain hits, which it is not.
2. **Which space.** V is in the phase space (12 dimensions). The facts about W (Q_P, Q_T) are in the fibre
   M_w of all classical integrals w = (E, L, P, G). So the lemma is applied fibre by fibre: V_w = V meet M_w is
   an invariant real algebraic set of M_w, and V_w meet U is inside W meet M_w = A_P.
3. **Dimensions.** The planar phase space has dimension 12. The classical integrals E, L, P (2), G (2) are 6.
   So dim M = n - 1 = 6, n = 7. A_P is a hypersurface of M, dimension 5. (Sigma is of dimension 11 in phase space.)
   Program: `the_fibre_has_dimension_six_and_sigma_has_dimension_five_in_it`.
4. **"Q-algebraic" plays no role in truth.** All theorems used are over R. Q matters for one thing only:
   whether V meet U has a rational point (section 5).

## 1. What is shown (Theorem 1)

**Theorem 1.** Assume J1 to J3, J9 (so Q_P and Q_T in M_w). Let V be a real algebraic
invariant set, U open, and V meet U nonempty and inside W. Let x be a point of V meet U, and
d the local dimension of V_w at x. Then **d is 2, 3 or 4.**

*Proof.* The top-dimensional part of V_w near x, minus the lower-dimensional components and the singular set (J9),
is open in V_w, hence an open piece of V_w inside A_P.

* d = 6: V_w contains an open set of M. A_P has empty interior (t2 Theorem 8). Contradiction.
* d = 5: an open piece of V_w of dimension n - 2 lies in A_P, and V_w is an invariant real algebraic
  variety. t2 Theorem 7 forbids it.
* d <= 1: Let V_x be the minimal invariant variety of the orbit of x (L5' Theorem 1). It is inside V_w
  (Theorem 1(c)), irreducible, and has dim V_x >= 2 (L5' Theorem 5, J4, J5), since x is of kind P.
  The set Sing(V_x) is invariant, proper, and algebraic. The orbit is not inside it, since the orbit is Zariski dense in V_x. So x is a smooth point
  of V_x, and d >= dim V_x >= 2. QED.

Program: `exhaustion_up_to_the_window` (the window `{2, 3, 4}` is computed, the three leaves are named sorries).

So in the plane **no invariant algebraic hypersurface of M, and no algebraic curve, carries a piece of W**,
for Q-algebraic or any real V. This is the exact part of "exhaustion".

## 2. The minimal-variety form (Theorem 2)

**Theorem 2.** The lemma, for real algebraic invariant V, is equivalent to:

> (MV) For every x in W and every open U containing x, V_x meet U is **not** inside W.

*Proof.* (MV implies lemma) If V meet U is nonempty and inside W, take x in it. V_x is inside V
(L5' Theorem 1(c)), so V_x meet U is inside W, against MV. (Lemma implies MV) If V_x meet U is inside W, take V = V_x. QED.

For Q-algebraic V the same proof gives MV for those x whose V_x is defined over Q. That includes every rational
x (L5' Theorem 1(a)). The orbit of x is inside V_x and inside W (W is invariant), so MV says that V_x has a point near x
that is not in W: **W is not a neighbourhood of x in V_x.** By Theorem 1, dim V_x is 2, 3 or 4.

Corrected lemma (CL5), the statement that is a consequence of this leaf and not an overclaim:
> Planar, E < 0, J1 to J3. If V is a real algebraic invariant set, U is open, and V meet U is nonempty and inside W,
> then in the fibre M_w: 2 <= dim_x V_w <= 4 for every x in V meet U; V meet U is inside no
> proper planar symmetry slice (section 4); and (MV) fails at x.

## 3. Why BP and NDL do not give the lemma

* **NDL says Sigma has empty interior in a level set of the classical integrals.** A set of dimension at most 4 in a 6-dimensional
  fibre has empty interior there already. So NDL, and any statement of the form "Sigma contains no open
  piece of an integral level", forbids **nothing** in the window. Program:
  `a_thin_invariant_set_never_contradicts_the_no_interior_lemma`.
* **BP is about first integrals.** r2-g5 Proposition 3 needs F to be a polynomial first integral with Sigma
  a union of components of {F = c}. An invariant variety {f = 0} has only L f = k f, with a cofactor k. It
  is a first integral only if k = 0 (Darboux with cofactor 0). A thin invariant variety is not cut out by first integrals.
  **Example.** The collinear slice is a real algebraic invariant set (r2-g5 row 1). It is of dimension
  less than 5 in the fibre. It is not a level of any classical integral. Its ideal is generated by
  polynomials with non-zero cofactor matrix. BP says nothing about it. So BP cannot classify the invariant
  varieties of the window. What would be needed is a classification of invariant algebraic subvarieties
  (Darboux theory for the whole ideal), which is not the content of BP. I have no source for it.
* **Where the hypersurface case really comes from.** Theorem 1 excludes d = 5 by t2 Theorem 7, on Q_P and Q_T, not on BP and NDL.
  The two routes have different bases. The BP/NDL route needs a first integral and no Q_T. The Q_P/Q_T route
  needs no first integral and Q_T, which is known only in some regimes. Neither contains the other.
  So the lemma, for hypersurfaces, has **two independent partial proofs**, each on quoted input.

## 4. The slices that are left (the symmetry exhaustion)

A symmetry of the three-body problem with equal masses involved: an isometry A of R^3 (R^2 in the plane)
fixing the centre of mass, with a permutation pi of equal masses. Fixed set: q_i = A q_pi(i). J10.

**Planar (r2-g5 section 3, Theorem 2).** Rows 1 (collinear), 3 (isosceles), 4 (centre),
5 (equilateral and homographic). Sigma meet each is empty. These are the planar proper symmetry
slices. So a V inside them with V meet U inside W is impossible. This is proved there (hand, J1 to J3 of that leaf, algebra checked).

**Spatial.** Here A is of order dividing 2 or 3 (pi has order 1, 2 or 3, and the fixed set is
a proper subset only if A is not the identity with the identity permutation).

| A, pi | Fixed set | Sigma meet it |
| --- | --- | --- |
| reflection in a plane, identity | the planar problem | the whole question, not a slice |
| rotation by pi about a line, identity | collinear (r2-g5 row 1) | empty |
| inversion -I, identity | the point q = 0 | trivial |
| reflection in a plane, (12) | q1, q2 mirror images, q3 in the plane. Isosceles in space. | **empty** (new here, below) |
| inversion -I, (12) | q2 = -q1, q3 = 0 | **empty**, all orbits bounded (new here, below) |
| rotation by pi about a line, (12) | q1, q2 symmetric about the axis, q3 on the axis. **The axial slice.** | **not decided** |
| rotation by 2 pi/3, (123), all masses equal | equilateral, in a plane | empty (bounded, r2-g5 row 5) |
| other A with (123) | two bodies coincide | collision |

*Spatial isosceles.* q1 = (x, p), q2 = (-x, p), q3 = (0, s) with p, s in R^2, and rho^2 = x^2 + |s - p|^2 >= x^2. The proof of
r2-g5 Theorem 1 uses only rho >= x: x'' = -G m/(4 x^2) - G m3 x/rho^3 < 0, U <= G m (m/2 + 2 m3)/x,
hence x <= X and x'' <= -c, and a hit before an explicit time. Program:
`spatial_isosceles_reflection_slice_has_the_same_inward_push`.

*Spatial inversion.* U = G m^2/(2s) + 2 G m m3/s with s = |q1|, so s <= G m (m/2 + 2 m3)/|E|, bounded. Program:
`spatial_inversion_slice_is_bounded_at_negative_energy`.

**The slice left: the axial slice.** m1 = m2, A a rotation by pi about the vertical axis with the swap of 1 and 2. Fixed set:
q1 = (x, y, z), q2 = (-x, -y, z), q3 = (0, 0, z3). The pair can be a bound horizontal ellipse
with angular momentum about the axis, and body 3 can leave along the axis. The planar centre slice (row 4) is its z = 0
trace, where nothing escapes. Off z = 0 the slice is a 2 degree of freedom system after reduction by the
rotation about the axis. Whether it has Sigma points, and whether it has an invariant
algebraic certificate, is not decided here (r2-g5 section 7, `NI-axial`). **The planar lemma does not
cover it.** For the plane, this slice does not occur.

So in the plane the symmetry slices are exhausted (all empty). For the spatial problem, exactly one slice is left: the axial one.

## 5. The lemma and L5' (Theorem 3)

**Theorem 3.** (a) If L5' has the answer yes at a rational x, with V0, then the lemma is false. (b) If the lemma is false
for a Q-algebraic V and U, and V meet U has a rational point x, then L5' has the answer yes.

*Proof.* (a) V_x is Q-algebraic (L5' Theorem 1(a)) and inside V0 (Theorem 1(c)). V0 near x lies in W^s, so inside W (J1).
Take V = V_x and U a small neighbourhood of x. (b) At x, V_x is inside V and so V_x near x is inside W. V_x is invariant,
of codimension at least 2 in M by Theorem 1, and defined over Q. Take V0 = V_x. QED.

So **the lemma holds (for rational certificates) iff L5' has the answer no.** L5' is open. The gap in (b) is the rational point:
a Q-algebraic V with V meet U inside W but with no rational point in V meet U would fall under Q1
(L5' section 7), the open question of rational points of P. The lemma carries that caveat to its use in S2.

Consequence for S2. A "certificate by algebraic invariance" for the equality at a rational start x is, by L5' Theorem 4
and Corollary 5.1, exactly a V_x of dimension 2 to 4 with W near x inside it. The leaf has shown that
it cannot be a hypersurface, a curve, a symmetry slice of the plane, or a robust (open) test. It has **not** shown that no such V_x exists.

## 6. Labels at parabolic infinity, and an algebraic chart

Planar, E < 0, the fibre M of all classical integrals, dim M = 6. Jacobi coordinates: q is the binary
vector, Q the far body's vector, with velocities. W is Sigma meet M, the stable set of parabolic infinity (J1).

**Labels.** By J11, an orbit in W has a limit: the binary tends to a Kepler ellipse K at energy E (its
angular momentum c_in and Laplace-Runge-Lenz vector are fixed in the limit), and Q/|Q| tends to a unit
vector theta_inf. Call c = (c_in, omega, theta_inf) the **label** of the orbit. The labels form a
3-dimensional set. Parabolic infinity in M is P_inf: the binary on K, Q at infinity, outer velocity 0. It
has dimension 4 (3 labels and the binary phase). It is foliated by the periodic orbits gamma_c = K x {theta_inf}.
W = W^s(P_inf) has dimension 5. The orbits in W form a 4-dimensional set: the label c and one phase offset
sigma (where the binary is on K when the far body passes a given distance). W^s(gamma_c) is the set of orbits
with label c. It has dimension 2. Program: `the_label_counts`.

Note that GMPS22 count the same thing in the space reduced by rotations: infinity there is 3-dimensional,
z in a set U of R^2 and t in a circle, foliated by the periodic orbits z = constant. Our 3 labels are their
2 values of z plus the angle that the rotation removes (J16).

**The chart.** Replace Q by e = Q/|Q| and s = 1/|Q|. The map y -> (q, q', Q', e, s) is a semialgebraic
analytic diffeomorphism from {Q != 0} onto {|e| = 1, s > 0}. The set {s = 0} is the boundary at infinity.
By J11 the omega-limit of an orbit of W with label c is the loop K_c x {Q' = 0} x {e = theta_inf} x {s = 0},
a whole ellipse, since the binary phase keeps turning. Different labels give disjoint loops, because a binary
state fixes c_in and the Laplace-Runge-Lenz vector. The label is an algebraic function of a point of the loop.

## 7. Theorem A: fibre saturation

**Theorem A.** Assume J1, J11, J12, J15 and L5' Theorem 1. Let V be a real algebraic invariant set, U open,
and V meet U nonempty and inside W. Take x in V meet U and d = dim V_x. Then 2 <= d, and there is a C^1
submanifold C of the label space with dim C = d - 2 such that **W^s(gamma_c) is inside V_x for every c in C**.

*Proof.* V_x is inside V (L5' Theorem 1(c)), so V_x meet U is inside W. V_x is irreducible and x is a regular
point of it (as in section 1). Let N be a connected open piece of V_x near x, a d-dimensional analytic manifold
inside W. Let Lambda: N -> labels be the label map. It is C^1 (J12) and constant on orbits, so its rank r is at
most d - 1. Take a point of N where the rank is largest. Near it the rank is constant (r).

The fibres of Lambda in the orbit space of W are inside the circle of sigma values, so they have dimension at most 1.
In the orbit space of N (dimension d - 1) this gives d - 1 - r <= 1. So r is d - 1 or d - 2.

*r = d - 1 is impossible.* Let Z0 be the Zariski closure of the image of N in the chart. N is a connected analytic
manifold, so Z0 is irreducible. dim Z0 = d (J15). The forward orbits of N lie in V_x. Their image is a connected
analytic set that contains the image of N, so its Zariski closure is Z0 too. Hence the omega-limits of the orbits of N
lie in Z0 meet {s = 0}. s does not vanish on Z0, so this set has dimension at most d - 1 (J15). But if r = d - 1, the labels
of N fill a (d-1)-dimensional C^1 submanifold C', and the loops over C' fill a d-dimensional C^1 submanifold. (The map
(c, phase) -> loop point is an injective immersion: the phase direction is the Kepler velocity, and the label is
recovered from the point.) A real algebraic set of dimension d - 1 does not contain a d-dimensional C^1 manifold (J15).
Contradiction.

*r = d - 2.* The fibres of Lambda on N have dimension 2. Each is an open piece of W^s(gamma_c), which is a connected
2-dimensional analytic manifold (J12). A polynomial that vanishes on V_x vanishes on that open piece, so it vanishes on
all of W^s(gamma_c), by the identity theorem. So W^s(gamma_c) is inside V_x, for each c in the image C of a
neighbourhood, and C contains a (d-2)-dimensional C^1 submanifold.

*d >= 2.* For d = 1, r <= 0 = d - 1 and r >= d - 2 = -1, so r = 0 = d - 1, excluded above. (Plainly: a curve's boundary at
infinity is a finite set of points, but the omega-limit of x is a whole ellipse.) QED.

Program: `fibre_saturation_case_analysis` checks the case table: for d = 1 to 5 only r = d - 2 survives, and
d = 1 has none.

Consequences.

* **d = 2.** V_x contains W^s(gamma_{c_x}). Both are 2-dimensional and V_x is irreducible, so V_x is the Zariski
  closure of the global stable manifold of x's own asymptotic periodic orbit. An algebraic certificate of
  equality with d = 2 **is** the statement "W^s(gamma) is algebraic".
* **d = 3, 4.** V_x contains the stable manifolds of a 1- or 2-parameter family of periodic orbits at infinity. That
  family lies in the algebraic set of labels whose loop is in Z0 meet {s = 0}, which has dimension at most d - 1.
* **d = 5** gives C = an open set of labels, which is the case of t2 Theorem 7.
* This proof of d >= 2 needs only J11 and the dimension facts. L5' Theorem 5 used J4 and Bezout (J5).

## 8. Theorem B: the homoclinic exclusion, and Corollary C

A **homoclinic channel** is a piece Gamma of W^s(P_inf) meet W^u(P_inf), along which the two meet transversally in M,
such that the forward label map Gamma -> P_inf is a local diffeomorphism (DLS convention, as GMPS22 use the word; J13).
In the orbit space (c, sigma), Gamma is then locally a graph sigma = sigma_h(c) over an open set R_h of labels.

**Theorem B.** Assume the hypotheses of Theorem A and J14. Let C be the label family of Theorem A. If some c in C lies
in R_h for a homoclinic channel Gamma, then V meet U inside W is impossible.

*Proof.* Take h in Gamma with label c in C. Let D be W^s(F) near h, where F is the family of the gamma_c for c in C near the
label of h. D is a d-dimensional manifold, and D is inside V_x by Theorem A and invariance (h is on the global
W^s(gamma_c), which V_x contains).

*D is transverse to W^u at h.* Both contain the flow direction, so it is enough to check in the 4-dimensional orbit
space. There D is C x (sigma circle) and W^u meet W^s is the graph of sigma_h. The sigma direction and the three
graph vectors span R^4 whatever the slopes of sigma_h. Program: `a_saturated_family_crosses_every_channel_graph`
(a determinant equal to 1 up to sign). Then T D + T W^u contains T(W^s meet W^u) and a vector outside it. Since W^s and W^u
are transverse, this is all of T M.

*Backward images.* By J14, there are times t_m -> infinity and d-dimensional pieces D_m of phi_{-t_m}(D) that converge in
C^1 to a d-dimensional piece L of W^s_loc(P_inf), namely W^s_loc(F_-) for the backward labels F_- of D meet W^u.
(The sigma direction is what makes L d-dimensional: the passage time near infinity grows without bound and winds the
phase.) D_m is inside V_x by invariance. L is inside V_x because V_x is closed.

*D_m misses L.* Take W^s_loc to be the points whose forward orbit stays in {s < s1}, with s1 below the s of every
point of D (D is near h, at finite distance). A point of D_m reaches D after time t_m, so it leaves {s < s1}. So it is not in L.

*Contradiction.* V_x has dimension d. Its singular set and its parts of lower dimension have dimension at most d - 1
(J9), and L has dimension d. The accumulation set of the D_m is closed and flow invariant, so it is all of L near
the section. Take p in L that is a regular point of V_x of dimension d. Near p, V_x is a d-dimensional manifold and L
is a d-dimensional manifold inside it, so V_x near p equals L near p. Points of D_m come as close to p as we like and lie
in V_x, so they lie in L. They do not. QED.

This is t2 Theorem 7 (d = 5, where D is W^s itself) carried down to every d. The new step is Theorem A. Without
it, D would not contain the sigma direction and transversality could fail. Program:
`an_unsaturated_family_can_be_tangent_to_a_channel` shows the determinant is then a1 - b1, which may be 0.

**Corollary C (the lemma holds in the GMPS regime).** Assume J1, J9, J11 to J16. Planar, E < 0, the binary pair of unequal
masses, total angular momentum large, and the binary nearly circular, in the region where GMPS22 build their two channels.
Let V be any real algebraic invariant set (Q-algebraic or not) and U open, with V meet U inside W. Then no point of
V meet U has its label in the channel region R_h. In particular, if every point of V meet U has its label there,
V meet U is empty. That is the lemma, restricted to that region.

*Proof.* Let y be in V meet U with c_y in R_h. Apply Theorem A to V_y. Its family C is built at a point y' of largest
rank, which may be taken as close to y as we like (the points of largest rank are open and dense in N). Labels are
continuous (J12) and R_h is open, so c_{y'} is in R_h, and c_{y'} is in C. Theorem B gives the contradiction. QED.

Scope. GMPS22 state their transversality for "the third body far, its angular momentum large, the binary nearly
circular", with m0 != m1 for the binary. I have not read the exact region, nor whether every label in it is covered by a
channel. Corollary C holds on whatever region R_h their channels cover (J13). For a rational start this gives: **if a
rational x in Sigma has its label in R_h, it has no algebraic invariant certificate of any dimension.** Whether such x
exists is Q1 of L5'.

**What is left (HC).** IVW, and so the lemma, follows from

> **HC.** For each x in W, some label in the family C of Theorem A (for V_x) lies in R_h for some transversal homoclinic channel.

For d = 2, C is the single label c_x, and HC asks for a transversal homoclinic channel over x's own asymptotic state.
HC is open outside the GMPS regime: eccentric binaries, small or moderate angular momentum, equal binary masses. It is a
question about the splitting of the parabolic manifolds and needs no algebra.

## 9. Barrier: the lemma is false without the tide

In the **decoupled model** (binary Kepler at energy E_in < 0, outer body Kepler about the binary's centre of mass, no tidal
term; its own phase space at fixed total energy, not the fibre M of the true field) the outer energy h_out = |P|^2/2 - mu/|Q| is kept (program: `decoupled_outer_kepler_energy_is_kept`). The polynomial
g = |P|^4 |Q|^2/4 - mu^2 factors as |Q|^2 h_out (h_out + 2 mu/|Q|) (program:
`decoupled_parabolic_set_is_a_branch_of_a_polynomial_hypersurface`). So {h_out = 0} is a branch of the invariant real
algebraic hypersurface {g = 0}, and every orbit on it escapes parabolically with the binary bound. Taking
V = {g = 0} and U a small ball around a point of that branch, V meet U is inside the parabolic set and nonempty. **The lemma
fails for the decoupled model.** There W^s(P_inf) = W^u(P_inf), and no channel is transversal, which is why Theorem B does
not apply.

Consequences.

* Any proof of the lemma must use the tide, at a point where it splits the manifolds. Algebraic invariance,
  analyticity and the shape of parabolic infinity (a 4-dimensional set foliated by periodic orbits, with
  2-dimensional stable manifolds) are shared by the decoupled model, where the lemma is false.
* GMPS22 (outline) find the splitting "exponentially small in Theta^{-3}" (their words; Theta the total angular momentum) in their
  regime. The averaging removes the tide to every power of 1/Theta. So **no finite-order perturbative computation proves the
  lemma** even in the GMPS regime. The proof has to go through an exponentially small splitting. This is the same "beyond
  all orders" wall as S1-l5.
* This is in the spirit of S2-l4 (relativization): two fields with the same structure at infinity, one with the
  lemma true (coupled, GMPS regime) and one with it false (decoupled). I have not checked that the decoupled
  model meets the H16 constants of S2-l4, so this is an analogy, not a case of that leaf.

## 10. Sublemmas

| Id | Statement | Status |
| --- | --- | --- |
| E1 | The hit hypothesis is implied by V meet U inside W | proved (trivial) |
| E2 | Dimension counts: dim M = 6, Sigma meet M = 5, window {2, 3, 4} | proved (program, exact) |
| E3 | V meet U inside W gives d in {2, 3, 4} (Theorem 1) | proved on Q_P, Q_T, L5' J4, J5, J9, J1 |
| E4 | Minimal-variety form (MV) of the lemma | proved (Theorem 2), on L5' Theorem 1 |
| E5 | BP and NDL do not exclude the window | proved (section 3, by dimension) |
| E6 | Planar symmetry slices hold no Sigma | r2-g5 Theorem 2 |
| E7 | Spatial isosceles and inversion slices hold no Sigma | proved by hand and program, J10 |
| E8 | Axial spatial slice | **open** (NI-axial) |
| E9 | The lemma iff L5' is no (Theorem 3) | proved, rational-point caveat |
| A | Fibre saturation: V_x contains W^s(gamma_c) over a (d-2)-family; d >= 2 without Bezout | proved on J1, J11, J12, J15 (section 7) |
| B | Homoclinic exclusion: a channel over a label of C is impossible | proved on A, J9, J14 (section 8) |
| C | The lemma holds over the GMPS channel region | proved on B, J13, J16 (section 8) |
| BAR | The lemma is false in the decoupled model | proved (section 9, program exact) |
| HC | A transversal channel over some label of x, outside the GMPS regime | **open**. Implies IVW. |
| IVW | No invariant algebraic variety of dim 2 to 4 in M carries an open piece of W | **open**. Follows from HC. |

## 11. Corrected lemma, and what to carry into D and S2

The lemma as worded is not proved. The corrected statements that this leaf earns (on the joins named):

> **CL5.** Planar, E < 0. If V is a real algebraic invariant set, U is open, and V meet U is nonempty and inside W, then at
> each x in V meet U: 2 <= dim V_x <= 4 in M; V_x contains W^s(gamma_c) for a (dim V_x - 2)-family of labels c, which
> comes as close to c_x as we like (Theorem A); none of these labels is the forward label of a transversal homoclinic channel (Theorem B); V meet U is in
> no proper planar symmetry slice (section 4); and (MV) fails at x.
>
> **CL5-GMPS.** In the GMPS regime the lemma holds on the channel region (Corollary C).

For S2: an algebraic invariant certificate of equality at a rational start x exists only if the asymptotic state of x has
no transversal homoclinic channel over its label family. That needs the manifolds of infinity to fail to split along
a whole family: an "integrable" situation like the decoupled model. Everything known points against it, but HC is open
outside the GMPS regime. **The claim "S2-l1's separation is the unique route in the plane" is still not supported.** It
would need HC everywhere, and it would also need a way to rule out exact certificates that are not algebraic, which no leaf
here gives. For real starts the algebraic route is thin already (L5' Theorem 6). For rational starts nothing more follows.

Check commands:
`uv run chemlean three_bodies/leaves/c3-p2-s2-l5-algebraic-certificate-exhaustion.chem.py` and
`uv run chemlean --sorries three_bodies/leaves/c3-p2-s2-l5-algebraic-certificate-exhaustion.chem.py`.
Result: 36 theorems, no errors, 24 rest on sorries. The `--sorries` run lists 15 named sorries: Q_P and Q_T, J1, L5' J4 and J5,
L5' Theorem 1, r2-g5 Theorem 2, J10, IVW, NI-axial, J11 (Chazy), J12 (BFM), J15 (BCR), J13 (GMPS channels),
J14 (parabolic Lambda lemma), J16 (lift), and HC. No float is used.
