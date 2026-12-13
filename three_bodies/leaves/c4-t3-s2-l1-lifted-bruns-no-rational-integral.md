# c4-t3-s2-l1: the lifted field has no rational first integral beyond the classical ones

Serves strategy S2 of core problem c4-t3 (see [LEAF_B.md](../../LEAF_B.md)). Feeds l2 (finiteness of
invariant hypersurfaces) and the unused Remark 5.2 of
[r2-g9-t3-parabolic-witness-L5prime.md](r2-g9-t3-parabolic-witness-L5prime.md).
Program: [c4-t3-s2-l1-lifted-bruns-no-rational-integral.chem.py](c4-t3-s2-l1-lifted-bruns-no-rational-integral.chem.py).

## Status

**proved-conditional, and the statement is corrected.** Three things come out.

1. **The statement as given is ill-posed in two places** (section 1). The centre of mass is not an
   autonomous integral, and "c generic" is the generic fibre, not a rational level.
2. **For the generic fibre the lemma is true, on one quoted theorem** (Julliard-Tosel). Sections 3 to 6
   prove it from that theorem: lift adds nothing, translations add nothing, the generic fibre is
   geometrically irreducible, and then no first integral is left. Planar case in full; spatial case outlined.
3. **For a given rational c the lemma is not implied** (sections 7 and 8). The bad c lie in a countable
   union of proper Q-closed sets Z_d. No bound on d is known. This is what l2 really needs, and it is
   stated below as a smaller open statement (L1-fibre). The lift and the hand steps do not break; the
   gap is the passage from a generic fibre to a fibre.

## Joins made by reading, and sources

Sources.

| Source | Status |
| --- | --- |
| Julliard-Tosel, *Bruns' theorem: the proof and some generalizations*, CMDA 76 (2000) 241-281 | **abstract only read** (found by web search; the quotation in section 2 was re-checked against the published abstract by an adversarial pass, which also found no restriction on the masses there). The proof was not read. Section 4 rests on it. Named sorry. |
| Bruns 1887; Painleve 1897 | **not read.** Known only through the item above. |
| [r2-g9-t3-parabolic-witness-L5prime.md](r2-g9-t3-parabolic-witness-L5prime.md), [t2-finite-checkability-of-witnesses.md](t2-finite-checkability-of-witnesses.md) (lift J1, the sections quoted) | read |
| [c5-s2tail-C2-no-algebraic-invariant-hypersurface-in-the-floored-set.md](c5-s2tail-C2-no-algebraic-invariant-hypersurface-in-the-floored-set.md) (section 6, the fibre gap) | read, sections 6 to 8 |
| Jouanolou, Hrushovski, Ghys | not used here. Only named as the consumer (l2). |

Hand joins (no program checks them; the program checks the exact parts named in section 9).

* **J1.** The lifted field restricted to s_ij = +1/r_ij is the real three-body field. Read off the
  formulas; the program checks that g_ij = s_ij^2 r_ij^2 - 1 stays in its ideal.
* **J2.** The reading of the Julliard-Tosel statement: "algebraic function" means a function satisfying
  a polynomial equation with constant (complex) coefficients, in the classical integrals, and a
  first integral that is a quotient of polynomials (so may have poles) is covered. The abstract does
  not say. If poles are excluded, the lemma needs a pole-clearing step, not done.
* **J3.** Standard field theory, used as textbook: transitivity of regular extensions, constants of a
  derivation, transcendence degree. Not re-proved, named in the sections that use them.
* **J4.** Spatial case (d = 3) of the regularity step (section 6). Outline only. Named sorry.
* **J5.** Spreading out (section 7): a constructible set that contains the generic point is dense.
  Textbook (Chevalley).

## 1. What is wrong with the statement as written

Write y = (q, v) for positions and velocities of three bodies in R^d, d = 2 or 3, with masses
m_i > 0, W for the lift (q, v, s_ij) with s_ij^2 r_ij^2 = 1, and X for the polynomial field of t2.

* **(a) The centre of mass is not an autonomous integral.** K = sum m_i q_i has X K = P, where P is the
  total momentum (checked exactly in the program, with masses 1, 2, 3, d = 2). The classical integral
  is the time-dependent G = K - tP. Julliard-Tosel include it (they allow time). The autonomous
  integrals are H, P, the angular momentum L, and **K x P** (the shadow of G, one scalar for d = 2,
  two independent for d = 3). So "the level M_c of all classical integrals" has to mean one of:
  * **(D) the drifting level**: the common level of H, P, L, K x P. Its c is generic.
  * **(R) the reduced level**: the invariant subspace P = 0, K = 0 (cm at rest at the origin) and the
    level of H and L in it. This is the level the repo uses.
  The two differ, and (D) with P = 0 is **not** (R): on P = 0 the level of (H, P, L, K x P) has K as
  a polynomial first integral. So in (D), the locus P = 0 is a proper closed set of bad c. This is
  a first example of a bad c (section 7).
* **(b) "c generic over Q" is the generic fibre.** The fibre over a point whose coordinates are
  algebraically independent over Q is not a level of a rational start. A rational start has rational c.
  Section 7 and 8 treat that.
* **(c) "Rational first integral on M_c" has two readings.** (i) The restriction to M_c of a rational
  function that is an integral on all of W. (ii) A rational function on the variety M_c itself, killed
  by X. (ii) is the one l2 needs and is strictly stronger (the fibre gap of the C2 leaf, section 6
  there). For the generic fibre they coincide (section 5).

The lemma proved below is therefore:

> **L1-gen.** Let K0 = Q(c) with c = (H, L) (reduced, R) or (H, P, L, K x P) (drifting, D) algebraically
> independent indeterminates. Let W_eta be the fibre of c over the generic point. Then W_eta is
> geometrically integral, and every rational function F on W_eta over the algebraic closure of K0 with
> X F = 0 is a constant (an element of the algebraic closure of K0). Conditional on Julliard-Tosel (J2).
> Planar case shown, spatial case J4.

## 2. The theorem used (quoted, not read)

**JT (generalised Bruns, abstract of Julliard-Tosel 2000, quoted).** In the Newtonian (n+1)-body
problem in R^p with n >= 2 and 1 <= p <= n+1, every first integral that is algebraic with respect to
positions, linear momenta and time is an algebraic function of the classical first integrals: the
energy, the p(p-1)/2 components of angular momentum, and the 2p integrals that come from the uniform
linear motion of the centre of mass.

The case n = 2 (three bodies) and p = 2, 3 is covered. The masses are not said in the abstract to be
restricted beyond positive. Used here as: if F is an algebraic function of (q, v) (single branch, on an
open set of the real phase space, possibly with poles) and constant along solutions, then there is a
nonzero polynomial relation Phi(F, H, P, L, G) = 0 with constant coefficients, G = K - tP (J2).

## 3. The lift adds nothing algebraic

**Proposition 1 (the lift is a degree 8 cover; the planar case is checked).** Let U = (q, v). The field
of rational functions C(W) is the extension of C(U) by s_12, s_13, s_23 with s_ij^2 = 1/r_ij^2. It is
irreducible, of degree 8 over C(U), and every rational function on W is algebraic over C(U).

Proof. Degree 8 and irreducibility are the same as: no non-empty product of r_12^2, r_13^2, r_23^2 is a
square in C[q]. For d = 2, r_ij^2 = (z_i - z_j)(w_i - w_j) with z = x + iy, w = x - iy. These are six
pairwise non-proportional linear forms (z and w are different variables). By unique factorisation any
non-empty product has a simple factor, so it is not a square. The program checks the three z-forms are
pairwise non-proportional (the exact part). For d = 3, r_ij^2 is an irreducible quadric (rank 3) and the
three are pairwise non-associate, so again no product is a square (J3, unique factorisation). Algebraic
over C(U): the three generators satisfy s_ij^2 = 1/r_ij^2. QED.

**Corollary 1 (one rational in (q, v, s) is algebraic in (q, v)).** Yes, by Proposition 1. And the
converse direction matters: let F in C(W), X F = 0. On the real region s_ij > 0 the substitution
s_ij = 1/r_ij(q) turns F into an algebraic function of (q, v), and X into the real three-body field (J1).
So F restricted to that region is an algebraic first integral of the three-body problem in the sense
of JT. **No new variable is created**: this is the whole content of "the lift adds no integral".

**Warning (not a gap but a trap).** The field X on W is not a pullback of a field on U. It is not
invariant under s_ij -> -s_ij (v_i' contains s_ij^3). So the deck group of W over U does not act on the
integrals, and one cannot average F over the 8 sheets. The argument above does not need that: JT is
applied to the physical branch of F only.

## 4. Translations add nothing (the reduction from (D) to (R) is not needed to prove (D))

JT gives, for F in C(W) with X F = 0, a relation Phi(F, H, P, L, K - tP) = 0, true for all t because F
does not depend on t. Put t = 0: F is **algebraic over E = C(H, P, L, K)** (the substitution is
injective because H, P, L, K are algebraically independent; the program checks the Jacobian rank, which
proves independence at a smooth point of W).

**Lemma 2 (coefficients are constants of X).** Let F be algebraic over E with X F = 0, X extended to the
algebraic closure. Then the minimal polynomial Z^m + a_1 Z^(m-1) + ... of F over E has X a_i = 0.

Proof. Apply X to the identity F^m + a_1 F^(m-1) + ... = 0. Since X F = 0 we get
sum X(a_i) F^(m-i) = 0, a polynomial of degree at most m - 1 in F (below m) with coefficients in E. By minimality it
is the zero polynomial. QED.

**Lemma 3 (constants of X in E).** X acts on E = C(H, P, L, K) by X H = X P = X L = 0 and X K_a = P_a.
Its constants are C(H, P, L, K x P), where K x P stands for the independent components
P_a K_b - P_b K_a. Proof: X is, over C(H, P, L), the derivation sum P_a d/dK_a of a rational function
field in K, with P_a transcendental. A rational function killed by it is a function of the
quotient coordinates K_b - (P_b / P_a) K_a, that is of the K x P components (J3). QED.

Hence the coefficients of F lie in E0 = C(H, P, L, K x P), the field of the autonomous classical
integrals of (D). So **F is algebraic over C(c), c = (H, P, L, K x P).** (JT, plus Lemmas 2, 3.)

**Reduced case (R).** Let pi: W -> W_red be the projection that removes the centre of mass and
momentum (Jacobi coordinates; s_ij depend on differences only). Let F be a rational first integral
of X on W_red. Then F o pi is a rational first integral on W. By the above it is algebraic over
C(H, P, L, K), and H = H_rel + P^2 / 2M, L = L_rel + K x P / M with H_rel, L_rel functions of the
relative variables. So C(H, P, L, K) = C(H_rel, L_rel, P, K). Put R = C(W_red) and R0 = C(H_rel, L_rel).
F lies in R and is algebraic over R0(P, K), where P, K are algebraically independent over R. Then
trdeg R0(F, P, K) = trdeg R0(F) + 2d (independence) and = trdeg R0 + 2d (algebraic over R0(P,K)). So F is
algebraic over R0. **In (R): F is algebraic over C(H, L).**

## 5. The generic fibre has no non-constant integral

Let c be the list of classical autonomous integrals of the case (D) or (R), K0 = Q(c) (or C(c)), and
W_eta the generic fibre of c: W -> A^N (resp. W_red -> A^{N'}). Since c is dominant and W integral, the
function field of W_eta over K0 is the field C(W) itself (resp. C(W_red)), with K0 inside it.

**Proposition 4 (regularity).** In the planar case, W_eta is geometrically integral, that is
C(W) / K0 is a regular extension.

Proof (planar, case R; D is the same with two more linear forms). Let Y be the base (q, s) with
s_ij^2 r_ij^2 = 1, relative positions only. Y is geometrically integral by Proposition 1 applied to
the three forms restricted to the relative-position space (the six linear forms stay pairwise
non-proportional in the 2 free relative z, w). The fibre of W_red over a point of Y is the v-space
A^4. On it L is a linear form (rotation field J q) and H is a positive quadratic form plus the constant
-U(q, s). The level {L = l, H = h} is a quadric surface in the affine 3-space {L = l}. The quadratic part
is the mass form restricted to ker L, which is non-degenerate iff the mass form is non-degenerate on
the span of Jq, that is iff the moment of inertia I(q) = sum m_i |q_i - R|^2 is non-zero. I(q) is a nonzero
polynomial. For the (D) case, with P and K x P fixed too, the same holds with the Gram determinant
M (M I' - |K|^2) of the two translations and the rotation, which is M^2 times I(q). The program checks
this is non-zero at a rational point of W. A non-degenerate affine quadric surface with generic
(nonzero) constant term is geometrically irreducible. So C(W) is the function field of a
geometrically integral quadric over the function field of the geometrically integral base Y_eta. Both
steps are regular, so by transitivity of regularity (J3) C(W) / K0 is regular. QED (planar).

The spatial case (d = 3): the base Y is as in Proposition 1 (d = 3, by J3). The velocity fibre is a
surface quadric whose quadratic part is the mass form restricted to the orthogonal complement of the
translations and the three rotation fields, non-degenerate iff the inertia tensor of the cluster is
non-singular; its determinant is a nonzero polynomial. The same transitivity applies. **Not written out
in full: J4, named sorry.**

**Theorem 5 (L1-gen, conditional on JT).** Let Omega = Frac of (C(W) tensor over K0 of the algebraic
closure of K0), that is the function field of W_eta over the algebraic closure. Every F in Omega with
X F = 0 lies in the algebraic closure of K0.

Proof. (i) By regularity (Prop. 4), the tensor product with any finite extension K' of K0 is a field
whose algebraic closure of K0 is K'. So Omega is the union of fields K'(W). (ii) Each element F of Omega is
algebraic over C(W), hence over C(U) by Prop. 1: it is an algebraic function of (q, v) and X F = 0 along
the physical branch (Cor. 1). (iii) By JT and Lemmas 2 and 3, F is algebraic over C(c)... here the
coefficients of the minimal polynomial over C(W) may lie in K' (algebraic over K0); Lemma 2 is applied
over E K' in place of E, the same proof, since X K' = 0 (K' is algebraic over K0 and X K0 = 0). So F is
algebraic over K0. (iv) By (i) the algebraic closure of K0 in the field K'(W) is K'. So F is in the
algebraic closure of K0, that is a constant. QED, planar, conditional on JT (J2).

**This is the lemma c4-t3-s2-l1 for the generic fibre, and Remark 5.2 of L5' for the generic fibre.**

## 6. What the proof does and does not give

* It proves: there is no rational first integral of the lifted field on the generic fibre other than
  constants. Remark 5.2 of L5' is therefore true for the generic fibre (on JT) and is not shown for a rational c0.
* It does **not** by itself give the hypothesis of Jouanolou-Hrushovski for a given c0.
* The proof uses JT once and only at one place: the step "F algebraic and an integral implies F
  algebraic over C(H, P, L, K)". Everything else is exact or textbook (J3).

## 7. From the generic fibre to a rational c0

For c0 in C^N let B(c0) be the statement "the fibre W_c0 has a rational function F, non-constant on the
fibre, with X F = 0 on the fibre". For a degree bound d let B_d be the set of c0 such that the fibre has
such an F = P1/P2 with deg P1, P2 <= d: there exist P1, P2 of degree <= d, not proportional modulo the
ideal of the fibre, with X(P1) P2 - P1 X(P2) in that ideal. This is a first-order statement over the
parameters.

**Proposition 6 (spreading out, J5).** B_d is constructible and defined over Q. Theorem 5 says the generic
point is not in B_d. So B_d is contained in a proper closed Z_d, defined over Q. Hence **every c0 outside
the countable union of Z_d has no non-constant rational first integral on its fibre**, in particular every
c0 generic over Q. This explains "c generic over Q".

**What is not given.** A rational c0 lies in Z_d for some d unless d is bounded. A point of Q^N can lie in
countably many proper Q-closed sets; **Q^N can be covered** by them. No uniform bound on d is known. So
Proposition 6 gives no rational c0, and gives no Hilbert-irreducibility statement either (a countable
union of thin sets is not thin).

**Bad c0 exist in the drifting level** (section 1a): P = 0 is in Z_1, since K is an integral there. In the
reduced level (R) the first bad c0 have not been found, and none is claimed absent. The known invariant
subvarieties of the reduced level (collinear, isosceles, homothetic, the L = 0 cone) are invariant
varieties, and none is known to carry a rational first integral of the whole fibre. That is a statement
about what is known to me, not a proof.

## 8. The smaller open statements that remain

* **L1-fibre (open).** For each rational c0 = (h, l), regular for (H, L), the fibre M_c0 in the reduced
  lift W_red has no non-constant rational first integral. This is the "Q-C2-family fibre version" of the
  C2 leaf, section 6. It is strictly stronger than JT and not implied by it, because a first integral
  of one fibre need not extend to W (the extension has the form X P = K P + A (E - h) + B (L - c), which is
  not an integral). It is exactly the hypothesis of Jouanolou-Hrushovski at c0.
* **L1-bound (open, would suffice).** There is d0 such that for all rational c0, if the fibre has a
  non-constant rational first integral, it has one of degree <= d0. With it, Z = Z_d0 is a single proper
  Q-closed set, and the finite exact test "c0 not in Z" is decidable by elimination over Q.
* **L1-irreducible-fibre (open, smaller).** For which rational c0 is the fibre W_c0 irreducible? Needed
  for "locally constant" to be "constant". Proposition 4 gives it for generic c0 only. For c0 where the
  velocity quadric degenerates on a whole component the fibre can split. The locus is not computed here.

Consequence for strategy S2. As l2 is stated ("Jouanolou-Hrushovski for every c0") it needs L1-fibre or
L1-bound. With only what is proved here, l2 holds for every c0 outside a countable union of proper
Q-closed sets, and nothing is said about the rational ones. So the "finite explicit Q-defined Z(c)" of
the strategy is **not** delivered by this lemma. What is delivered: if L1-bound holds, Z is explicit
and finite; the lifted Bruns part is then done.

## 9. Sublemmas

| Name | Status |
| --- | --- |
| 9.1 H, L, P first integrals of the lift; K' = P; g_ij Darboux | **proved**, exact, in the program |
| 9.2 The three r_ij^2 are independent mod squares (d = 2): W irreducible, degree 8 | **proved** by hand, one exact check in the program; d = 3 by J3 |
| 9.3 One rational in (q, v, s) is algebraic in (q, v); on the physical branch it is an algebraic integral | **proved** by hand (Prop. 1, Cor. 1) |
| 9.4 Lemmas 2 and 3: the coefficients of F are constants of X, in C(H, P, L, K x P) | **proved** by hand, textbook J3 |
| 9.5 Independence of H, L, P, K on W | **proved** at one smooth point, exact Jacobian rank, in the program |
| 9.6 Regularity of C(W) over C(c), planar | **proved** by hand (quadric bundle), nondegeneracy checked at a point; d = 3: **sorry** J4 |
| 9.7 JT: an algebraic integral is algebraic over the classical ones | **sorry, quoted, abstract only** |
| 9.8 Theorem 5, L1-gen (generic fibre) | **proved on 9.7 (J2) and 9.6**, planar |
| 9.9 Spreading out, every c0 generic over Q | **proved on 9.8**, J5 |
| 9.10 L1-fibre, L1-bound, L1-irreducible-fibre for rational c0 | **open**, sorry |

Run: `uv run chemlean three_bodies/leaves/c4-t3-s2-l1-lifted-bruns-no-rational-integral.chem.py`;
`--sorries` lists three: JT (quoted), the spatial regularity step (J4), and the open rational-c0 bound.
