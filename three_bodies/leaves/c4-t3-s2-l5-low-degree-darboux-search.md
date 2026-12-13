# c4-t3-s2-l5: low-degree Darboux search

Serves core problem c4-t3, strategy S2 (algebraic stratification), lemma 5.
Program: [c4-t3-s2-l5-low-degree-darboux-search.chem.py](c4-t3-s2-l5-low-degree-darboux-search.chem.py)
(`uv run chemlean FILE` passes in about 35 s; `--sorries` lists 5 named sorries.)

## Status

**reduced.** The task as written (spatial or planar problem, "a classical level", all masses) is
not done. A corrected statement, for the **collinear** problem, is shown: partly by program,
partly by three short hand lemmas (J-WEIGHT, J-COFACTOR, J-WINDOW below).

Corrected statement (T). Fix the collinear three-body field in the gap variables, see section 1.
Let A be its lifted coordinate ring (section 1). Let S_3 be the Q-space of elements of A that have
a representative of degree at most 3 in the lifted variables. For each of the masses
(1,1,1), (1,2,3), (2,3,5), (1,1,2): every g in S_3 with g | L g in A is a product

    g = a^n1 b^n2 c^n3 (c0 + c1 H),   n in Z^3,   c0, c1 in Q.

So the Darboux polynomials of degree at most 3 are the three collision strata (as units, with
their powers), the energy H, and the energy levels H - e. Nothing else. A run for degree 4 and
masses (1,2,3), outside the checked file, gave the same shape (with c0 + c1 H + c2 H^2).

What this is not.

* It is **not** a statement about the planar or spatial problem (section 7, sorry 3).
* It is **not** a statement on a level M_c. A Darboux polynomial of the lifted field restricts to
  a Darboux polynomial of M_c, but a polynomial that is Darboux only modulo H - c is not searched
  (section 6, sorry 4).
* It is **not** for all rational masses (sorry 2) and not for all degrees (sorry 5).
* The task text expected "the classical integrals". In the collinear problem the only classical
  integral left is H, since the centre of mass is already removed and the angular momentum is
  zero. The "standard strata" appear as the units a, b, c (collision hyperplanes).

## 0. Joins made by reading, and sources

Hand joins (no program checks them).

* **J-FORM.** The field. Section 1 derives it. The program checks only that its energy is
  conserved, exactly, and that a wrong force sign breaks this. The gap variables and the lift are
  my choice, not a source's.
* **J-WEIGHT.** The weight lemma (section 3). Proved by hand.
* **J-COFACTOR.** The cofactor lemma (section 4). Proved by hand.
* **J-WINDOW.** The window for n (section 5). Proved by hand.
* **J-A.** "Darboux" means g | L g in A, where A is the lifted ring with the relations divided
  out. For the ambient polynomial ring Q[a,b,pa,pb,ua,ub,uc] with an ambient identity
  L g = k g, a solution gives one in A. The converse (every solution in A is an ambient identity
  up to a lift) is not claimed; the search is the wider one.
* **J-SCREEN.** A prime-field test (prime 2^61 - 1) is used first to skip values of n. It never
  discards a true solution if the prime divides no denominator in the sampled matrix; the program
  asserts that. Every survivor is then redone over Q and checked as an exact polynomial identity.

Sources.

| Source | Status |
| --- | --- |
| LEAF_B.md, leaves/README.md, leaves/ROUND2.md (hard-core list) | read |
| c4-t3-s1-l1, section "Joins" (style of joins) | read |
| Kruff, Llibre, Pantazi, Walcher, degree bounds for invariant algebraic curves | abstract only, not read. Used only to pick D = 3, and nothing rests on it. |
| Julliard-Tosel (generalised Bruns), Jouanolou, Hrushovski, Ghys | named in the task text. Not read. Not used here. |
| Darboux theory (cofactor, `g | L g`) | textbook, recalled, not read |

## 1. The field

Bodies 1, 2, 3 on a line with masses m1, m2, m3 and positions x1 < x2 < x3. Gaps a = x2 - x1,
b = x3 - x2, c = a + b. The centre of mass X is at rest and removed.

Positions in terms of (X, a, b): x_i = X + c_i . (a, b) with
c_1 = (-(m2+m3), -m3)/M, c_2 = (m1, -m3)/M, c_3 = (m1, m1+m2)/M, M = m1 + m2 + m3.
Kinetic energy in the rest frame: (1/2) qdot^T G qdot, G_rs = sum_i m_i c_i[r] c_i[s]. With
momenta p = G qdot (conjugate to (a, b)):

    H = (1/2) p^T G^-1 p - m1 m2 / a - m2 m3 / b - m1 m3 / c.

The field L (time derivative along the flow):

    a' = va = (G^-1 p)_a,       b' = vb = (G^-1 p)_b,       c' = vc = va + vb,
    pa' = - m1 m2 / a^2 - m1 m3 / c^2,
    pb' = - m2 m3 / b^2 - m1 m3 / c^2.

Lift: ua = 1/a, ub = 1/b, uc = 1/c, with
ua' = - ua^2 va, ub' = - ub^2 vb, uc' = - uc^2 vc. In the lifted variables
(a, b, pa, pb, ua, ub, uc) the field is polynomial of degree 3, and the relations
a ua = 1, b ub = 1, c uc = 1 are invariant (the derivative of a ua - 1 is va ua - a ua^2 va, which is 0 on the variety, and the same for b, c).

A = Q[a, b, pa, pb][1/a, 1/b, 1/c] is the coordinate ring of the lifted variety. It is a domain.
Degree of an element of A: the least degree of a representative in the 7 lifted variables.
S_D is the space of elements of degree at most D. A Darboux element is g in A, g != 0, such
that L g = k g with k in A.

Known Darboux elements: a, b, c and their inverses (cofactor n1 va/a + n2 vb/b + n3 vc/c for
a^n1 b^n2 c^n3); H - e for every rational e (cofactor 0).

## 2. What the program does

For each weight w, it takes the monomials of degree at most 3 of weight w, and picks a maximal
independent set of their images in A (exact, by numerators over the common denominator (abc)^3).
That is 120 monomials, rank 90, in 12 weight slices (a check in the file).

For each n in the window [-3, 9]^3 (2197 vectors), and each slice, it asks for the kernel of

    g  ->  L g - k_n g,       k_n = n1 va/a + n2 vb/b + n3 vc/c,

on the slice. Sampled rational points give a matrix whose kernel contains every true solution.
Each kernel vector is then checked as an exact identity (numerator of L g - k_n g is the zero
polynomial). Finally the kernel vector is compared with x^n H^j, where j is fixed by weight:
2 (n1+n2+n3) - 2 j = w. The kernel is one-dimensional and equals x^n H^j every time, for all four
mass triples.

Counts (degree 3, every mass triple gives the same): 115 pairs (w, n) with a nonzero kernel;
105 are pure units x^n; 10 involve H once: the energy itself (w = -2, n = 0), the three
products a H, b H, c H (w = 0), and six products x^n H with a negative entry (w = -4), which are in
S_3 because a/a-type factors cancel in degree. Nothing else.

Reading the result. The kernel for n = 0 is the span of 1 and H, so the first integrals of
degree at most 3 are c0 + c1 H. For n != 0, the weight components of a non-homogeneous g all have
the same cofactor k_n (section 3), so g = x^n (c0 + c1 H) as in (T).

Degree 4 (not in the file; one run of 84 s, masses (1,2,3), window [-4, 12]^3): 219 units, and
the products x^n H^j with j = 1, plus H^2 at w = -4, n = 0. No other kernel. Not part of the
checked claims.

## 3. Lemma J-WEIGHT

Weights: w(a) = w(b) = 2, w(pa) = w(pb) = -1, w(ua) = w(ub) = w(uc) = -2. The relations
a ua - 1 etc. are homogeneous of weight 0, so A is graded and a domain. L maps weight w to
weight w - 3 (check: a' = va has weight -1 = 2 - 3; pa' has weight -4 = -1 - 3).

**Claim.** If g != 0 in A and L g = k g with k != 0, then k has weight -3 and every weight
component g_w of g (nonzero) satisfies L g_w = k g_w.

*Proof.* Let g = sum g_w, k = sum k_v, with top weights w+ and v+, bottom weights w- and v-. The
product k g has a nonzero component of weight v+ + w+ (A is a domain). L g has only weights at
most w+ - 3, so v+ + w+ <= w+ - 3, i.e. v+ <= -3. The bottom component of k g has weight v- + w-
and L g has none below w- - 3, so v- >= -3. Hence v- >= -3 >= v+ >= v-, so k = k_{-3}. Then
comparing weights of L g = k g gives L g_w = k g_w for each w. QED.

If k = 0, then L g_w = 0 for each w separately by the same grading.

## 4. Lemma J-COFACTOR

Write p-degree for the degree in (pa, pb). L = L+ + L-, with L+ = va d/da + vb d/db acting on
a, b, and on ua, ub, uc through their derivatives: it raises p-degree by 1. L- = Fa d/dpa +
Fb d/dpb: it lowers it by 1.

**Claim.** If L g = k g with k != 0, then there are integers n with k = k_n, and the top
p-degree part g_J of g equals x^n h, where h is a first integral of L+.

*Proof.* By section 3, k has weight -3. Let K be the top p-degree of k and J that of g. If K >= 2,
the component of p-degree J + K of L g - k g is k_K g_J, which is nonzero. Contradiction, so
K <= 1. If K = 0, k has no p, so it is a Laurent polynomial in a, b, c. Its weight is even,
not -3. So K = 1 and k has only the p-degree 1 part (the p-degree 0 part has even weight, so
vanishes). Then the p-degree J + 1 component gives L+ g_J = k g_J.

In A, write g_J = x^n h with n in Z^3 and h in Q[a,b,pa,pb] not divisible by a, b or c (unique
factorisation; a, b, c are three distinct primes). Then L+ x^n = (sum n_i v_i / x_i) x^n, so
L+ h = k' h with k' = k - sum n_i v_i/x_i, an element of A of weight -3 and p-degree 1.
Now L+ h is a polynomial, hence k' h is a polynomial. Write k' = P/(abc)^r with P a polynomial.
Since h is prime to a, b, c, (abc)^r divides P, so k' is a polynomial. A polynomial of p-degree 1
in (a, b, pa, pb) has coefficients in Q[a,b], of weight at least 0, so its weight is at least -1.
The weight is -3, so k' = 0. QED.

(The map n -> k_n is injective: the three terms have poles on three different lines.)

## 5. Lemma J-WINDOW

Let g in S_D, represented by a polynomial of degree at most D in the lifted variables. Over the
denominator (abc)^D, g = N / (abc)^D with N = sum of
a^(al-ga+D) b^(be-de+D) c^(D-ep) pa^ma pb^mb, over the monomials of the representative.
All exponents are at least 0 (ga, de, ep <= D). The degree of N is 3D + (al+be+ma+mb) -
(ga+de+ep) <= 4D. Take the top p-degree part N_J of N; it is a nonzero polynomial of degree at most
4D. Then n_i = ord_{x_i}(N_J) - D, and ord <= degree <= 4D, and >= 0. So -D <= n_i <= 3D.
For D = 3 that is the window [-3, 9]. QED.

## 6. What the result says about the task

* **l2 and l3 (evidence).** For the collinear lifted field and degree at most 3, there is no
  invariant algebraic hypersurface other than the collision strata and the energy levels. In
  particular, no new invariant hypersurface exists that could carry a certificate (in degree at
  most 3, for these masses).
* **Restriction to a level.** On a level M_e = {H = e}, the Darboux elements of S_3 restrict to
  units times constants: no new stratum.
* **The gap.** A Darboux polynomial of M_e itself (L g - k g in the ideal (H - e)) is a wider
  class. For e = 0 the ideal is homogeneous and the weight lemma still holds, so a search is
  possible; for e != 0 the grading is broken. Not done. This is sorry 4.

## 7. Why not the planar level

The planar problem has 2 dof per body after removing the centre of mass: 4 positions, 4 momenta,
three distances, 11 lifted variables. The force has the form u^3 q (degree 4), so the cofactor
may have degree 3. J-COFACTOR relies on a one-dimensional configuration: the top p-degree
component is a free flight along a line in the plane and its first integrals include
angular-momentum-type terms; the argument must be redone with two momenta per body and the
rotation symmetry. Not done (sorry 3). The weight grading carries over (the same weights, plus
the same lowering by 3), so J-WEIGHT does.

## 8. Named sorries

Run `uv run chemlean --sorries three_bodies/leaves/c4-t3-s2-l5-low-degree-darboux-search.chem.py`.

1. `the_weight_cofactor_and_window_lemmas_hold`: J-WEIGHT, J-COFACTOR, J-WINDOW are proved above
   by hand. The program does not check the proofs.
2. `the_statement_holds_for_every_rational_mass_triple`: four triples only. A symbolic-mass
   computation would give the exceptional mass set.
3. `the_statement_holds_in_the_planar_and_spatial_level_not_only_the_collinear_one`.
4. `darboux_polynomials_of_the_restriction_to_a_level_come_from_the_lifted_field`.
5. `the_statement_holds_for_degree_4_and_higher`.

## 9. What is exact and what is a guess

Everything the program prints is exact rational arithmetic. No float appears. The window
reasoning and the choice of four triples are the only places where the claim leans on something
other than the computation; both are named above.

## 10. Corrected statement for the parent

The task's "expected: only the classical integrals and the standard strata" is true in the
collinear, degree at most 3, four-mass case as the shape x^n (c0 + c1 H). It is not shown for
the planar or spatial problem. The step needed for the planar case is a cofactor lemma for the
two-dimensional free flight (section 7).
