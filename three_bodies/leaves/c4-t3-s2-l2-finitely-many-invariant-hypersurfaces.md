# c4-t3 S2 l2. Finitely many invariant hypersurfaces, and the relative version

Serves core problem c4-t3 (T3, coverage), strategy S2, under l1.
Program: [c4-t3-s2-l2-finitely-many-invariant-hypersurfaces.chem.py](c4-t3-s2-l2-finitely-many-invariant-hypersurfaces.chem.py)
(`uv run chemlean FILE`: 15 theorems, all pass, 7 rest on a named `sorry`; `--sorries` lists exactly
those 7, see section 10).

## Status

**reduced** (round 3, sharper than round 2).

* At one parameter the lemma is a corollary of Jouanolou-Hrushovski, once l1 holds at that parameter.
* The relative form "a finite list works outside a proper Zariski-closed set of parameters" is **not** a
  consequence of Jouanolou-Hrushovski. It is false for abstract families (Proposition 6, checked), and
  false even for families of plane foliations with singularities of fixed analytic type (Lins Neto 2002,
  statement read). For the three-body family it is open (Q1).
* **New this round: Q1 is the wrong target for S2.** What S2 needs is an exact test of "x lies on an
  invariant hypersurface" at **rational** levels. Section 7 shows:
  1. If a level has a rational first integral, every start on it is algebraically special (Theorem 8,
     proved by hand). So failure of l1 at c0 (Q2) does no harm. It is not needed as a hypothesis.
  2. Every level has a finite number d*(c0) that settles its codimension-1 part (Theorem 9, on J1).
  3. The "special" side of the test is semi-decidable with no bound at all. Given any computable
     D(c0) >= d*(c0), the test is decidable (Theorem 10, on J-EFF).
  4. In the toy family the bad set is dense (Q1 fails) and yet d* is computable (Proposition 11,
     checked). So Q1 is not necessary for S2. Q1 together with its recursion on the bad strata would
     give the bound, so the bound is the weaker target.

  So the open part of this leaf, for S2's purpose, is **one** statement, PB (section 7): a computable
  Poincare-type bound on rational three-body levels. Q1 and Q2 stay open as the task's literal
  statements, but S2 does not need them.
* Also new: a reversing symmetry psi of each level is checked (Theorem 2b). A time-reversal route
  (Maciejewski-Przybylska) to Q3 is checked and blocked for the lift (section 8).

The statement as worded is **ill-posed**. Corrected statements: Theorem 1 (fixed parameter),
Theorem 4 (relative, by degree), Theorems 8 to 10 (what S2 uses), with the open PB.

## Joins made by reading, and sources

Hand joins (no program checks them). Each is a named `sorry` unless marked hand only.

* **J1.** Jouanolou-Hrushovski, as Bell-Moosa-Topaz Corollary 1.2: an algebraic D-variety (X, s) over an
  algebraically closed field K of characteristic 0 with infinitely many D-subvarieties of pure
  codimension one has g in K(X) \ K with delta(g) = 0. Same as Freitag-Moosa Theorem 4.2 with m = 1,
  r = 0. Named sorry `jouanolou_hrushovski_finiteness_...`.
* **J2.** Bruns / Julliard-Tosel gives L1 at the generic fibre. Done in leaf
  [c4-t3-s2-l1](c4-t3-s2-l1-lifted-bruns-no-rational-integral.md), on the Julliard-Tosel abstract.
  Named sorry `the_generic_fibre_has_no_rational_first_integral`.
* **J3.** Chevalley constructibility, generic flatness, and constructibility of geometric
  irreducibility in families (EGA IV 9.7.7). Textbook, not read. Named sorry
  `the_incidence_sets_...`.
* **J-EFF.** The effective form of J3 at one rational level: for (c0, d), the set S_d(c0) of points on
  invariant hypersurfaces of degree <= d, and the existence of a rational first integral of degree
  <= d, are computable (comprehensive Groebner systems, elimination over Qbar). Textbook, not read.
  Named sorry `effective_constructibility_...`.
* **J4.** Galois descent by traces and norms (hand only, section 3).
* **J5.** Components of a D-variety are D-subvarieties in characteristic 0 (minimal primes of a
  delta-stable radical ideal are delta-stable). Standard, hand only. Used to work one component at a
  time, so no irreducibility of the levels is assumed.
* **J6.** Reduction to total momentum P = 0 and centre of mass G = 0. Classical. Hand only.
* **J7.** The open statements are named sorries: `the_bad_parameter_set_is_not_zariski_dense_...` (Q1),
  `l1_holds_at_a_given_rational_parameter` (Q2), and `a_computable_poincare_bound_...` (PB).
  They stand for open questions, not for cases of anything.
* **J8.** "l1" is taken to be leaf c4-t3-s2-l1, which gives L1 only at the generic fibre.

Sources.

| Source | Status |
| --- | --- |
| Bell, Moosa, Topaz, "Invariant hypersurfaces", J. Inst. Math. Jussieu 21 (2022) 713-739, arXiv:1812.08346 v2 | **statement read** this session (abstract, Theorem 1.1, Corollary 1.2 and the two-line derivation from 1.1). Proof of 1.1 not read. J1 rests on it. |
| Freitag, Moosa, "Finiteness theorems on hypersurfaces in partial differential-algebraic geometry", Adv. Math. 2017, arXiv:1606.08492 | **statement read** (abstract, Definition 4.1, Theorem 4.2), proof not read. BMT cite it as [4, Theorem 4.2], the published account of Hrushovski's theorem. Same content as J1. Its relative version is about nonconstant coefficient fields. Here the parameters are constants, so it does not give Q1. |
| Lins Neto, "Some examples for the Poincare and Painleve problems", Ann. Sci. ENS 35 (2002) 231-266 | **abstract and Main Theorem statement read**. Proof not read. Used only as a remark (section 5). Nothing rests on it. |
| Maciejewski, Przybylska, "Darboux polynomials and first integrals of natural polynomial Hamiltonian systems", Phys. Lett. A 326 (2004), arXiv:math/0404366 | **abstract and Theorems 1, 2 read**. Proof of Theorem 2 seen in outline (G = tau(F) F). Used only in section 8 for a route that is blocked. |
| Julliard-Tosel 2000; Bruns 1887 | abstract only, through leaf l1. J2. |
| Jouanolou 1978, Hrushovski (unpublished), Ghys 2000; Weispfenning (comprehensive Groebner bases) | **named only, not read.** |
| [r2-g9-t3-parabolic-witness-L5prime.md](r2-g9-t3-parabolic-witness-L5prime.md) sections 0 to 3; [c4-t3-s2-l1](c4-t3-s2-l1-lifted-bruns-no-rational-integral.md) Status; [c4-t3-s2-l5](c4-t3-s2-l5-low-degree-darboux-search.md) Status; [c5-s2tail-C2](c5-s2tail-C2-no-algebraic-invariant-hypersurface-in-the-floored-set.md) Status | **read** |

No float is used. Every number in the program is an exact Fraction.

## 0. Setting

Planar three-body problem, masses m positive. Lift with s_ij = 1/|q_ij|, so the field delta is
polynomial (as in L5'). Coordinates y = (q, v, s), with the masses as constants. For a parameter
b = (m, E, L), with P = 0 and G = 0, let M_b be the level of all classical integrals. It has dimension 6.
X is the family over the parameter variety B.

* **L1(Y).** A D-variety Y has no nonconstant rational first integral over the algebraic closure of its
  field of definition. L1 generic: the same at the generic fibre.
* **Hypersurface** of an irreducible component Y of M_b: an irreducible closed subvariety of dimension 5
  that delta is tangent to.
* **Degree.** H has degree <= d if H is a component of Y meet {f = 0} for a polynomial f of degree <= d
  that does not vanish on Y. Every H has a finite degree: take any f in I(H) \ I(Y); H and Y meet {f = 0}
  both have dimension 5 and H is irreducible. A rational first integral g has degree <= d if g = p/q
  with deg p, deg q <= d.
* **V_x.** The Zariski closure of the (complex analytic) orbit of x. It is irreducible: if the orbit lies
  in A union B (closed), then t -> f(phi_t x) is analytic in t, so the orbit lies in one of them.

Corrections to the wording: "over the algebraic closure of Q(c)" at rational c is just Qbar; the
content of "relative" is specialisation (section 4). "A finite list of Q-polynomials" holds per Galois
orbit (Theorem 4c). "Proper Zariski-closed exceptional set" is a density statement (Theorem 5).

## 1. Fixed parameter

**Theorem 1 (on J1, J4, J5).** Let b0 have coordinates in Qbar and Y a component of M_b0. If L1(Y), then Y
has finitely many invariant hypersurfaces over C, each defined over Qbar.

Proof. A first integral over C gives one over Qbar: the conditions q delta(p) = p delta(q) modulo I(Y),
for p, q of bounded degree, are polynomial equations over Qbar, and a C-point of that variety (with p/q
nonconstant, an open condition) gives a Qbar-point. So L1(Y) holds over C. By J1 the list is finite. It is
stable under Aut(C/Qbar), so each member has a finite orbit and is defined over Qbar. QED.

## 2. Symmetry

**Theorem 2a (rotation; on J1, J5).** Assume L1(Y). Every invariant hypersurface H of Y is a union of
rotation orbits. Proof: the program checks [delta, R] = 0 (`the_lifted_field_commutes_with_rotation`).
SO(2) acts on Y and maps invariant hypersurfaces to invariant hypersurfaces. The list is finite, so the
stabiliser of H, an algebraic subgroup, has finite index in the connected group SO(2): it is all of it.
QED. The list lives on the 5-dimensional quotient, and L1 of Y implies L1 of the quotient.

**Theorem 2b (reversing symmetry; checked).** Let psi(q, v, s) = ((qx, -qy), (-vx, vy), s). The program
checks psi_* delta = -delta, E o psi = E, L o psi = L
(`the_reflected_time_reversal_reverses_the_field_and_fixes_both_levels`). So psi maps each level M_b
onto itself and orbits onto orbits, reversed. It maps invariant hypersurfaces to invariant
hypersurfaces (the ideal of psi(H) is delta-stable because -delta is). The finite list is closed under
psi. This is a constraint on the list. It does not make the list empty.

## 3. The generic fibre

**Theorem 3 (on J2, J4).** L1 generic holds. This is leaf l1. The step used here: a first integral over a
finite extension of K = Q(B) gives first integrals over K by traces of powers. They are constants by
Bruns, so each conjugate is algebraic over the constants, hence constant. A first integral of a fibre
is one of the family with the parameters as constants, since delta kills the parameters.

Bruns for the family gives L1 for the **generic** fibre only. A first integral of one special level need
not extend to the family.

## 4. The relative statement, corrected

Let T_d be the set of pairs (b, H), H an invariant hypersurface of M_b of degree <= d. By J3 it is
constructible, and pi: T_d -> B is a constructible map.

**Theorem 4 (on J1 to J4).** Assume L1 generic.

(a) Over the algebraic closure of Q(B) there are finitely many invariant hypersurfaces H_1, ..., H_N,
of degree at most some d0.
(b) For each d >= d0 there is a proper closed Z_d in B such that for b in B(Qbar) off Z_d, the invariant
hypersurfaces of M_b of degree <= d are exactly the N specialisations of H_1, ..., H_N.
(c) The list is Galois stable over Q(B). Each Galois orbit is cut out by one polynomial P_k in
(masses, E, L, state) with Q-coefficients, after clearing denominators.
(d) The bad set E = {b : the list fails at b} splits as E = E_gain union E_lose. E_lose (some H_k does not
specialise to an irreducible invariant hypersurface of M_b) lies in one proper closed set. Only E_gain
(M_b has a hypersurface that is not a specialisation, or a first integral) can be Zariski dense.

Proof. (a) An infinite generic fibre of T_d would give infinitely many hypersurfaces over the algebraic
closure of K, hence a first integral by J1, against Theorem 3. (b) Components of T_d that do not dominate
B have images in a proper closed set. Dominating ones have finite generic fibre, and are finite étale
over an open set. Put the complement of that open set, those images, and the set E_lose in Z_d.
(c) A conjugate of an invariant hypersurface is invariant. (d) Let H-bar_k be the closure of H_k in X.
It is delta-stable, since the contraction of a delta-stable ideal is delta-stable. By generic flatness
its fibres over an open U are pure of dimension 5 and nonempty. By EGA IV 9.7.7 they are geometrically
irreducible over an open U' (the generic one is). Off U and U' each H_k specialises well. QED.

Note on E_lose. The fibres M_b are affine, so H-bar_k can lose its fibre "at infinity" over a special b.
So E_lose is not empty in general. It is only shown to be contained in a proper closed set.

**Theorem 5.** The task's relative statement holds iff E is not Zariski dense in B. It holds if the
degrees of the invariant hypersurfaces of M_b are bounded on a dense open set of b. Proof: E is inside
the union of the Z_d. If the closure of E is proper, the list works off it, and conversely. QED.

**Rational points.** Even if E is not dense, a rational start may lie on its closure Z. Then one
recurses on the components of Z. That needs L1 generic on each stratum, which Bruns does not give.

## 5. The abstract relative statement is false

**Proposition 6 (checked).** B = A^1 with parameter a, X = A^2 x B, delta: x' = x, y' = a y.
(a) Over Qbar(a) there is no first integral, and the invariant curves are {x = 0} and {y = 0}.
(b) For a = p/q > 0 in lowest terms, y^q - c x^p is invariant for every c (cofactor p). So there are
infinitely many invariant curves, and y^q / x^p is a first integral.
(c) E contains every positive rational a, so E is Zariski dense. Each E_d is finite.

Proof. (a) The Lie derivative is diagonal on monomials x^i y^j with eigenvalue i + a j. For transcendental
a these eigenvalues are distinct. (b) L(y^q - c x^p) = q a y^q - p c x^p = p (y^q - c x^p). Checked for all
p, q in 1..9 (`toy_family_has_an_invariant_curve_for_every_rational_a_and_c`, and
`toy_family_bad_set_by_degree_is_finite_but_dense_in_the_limit`). QED.

**Remark (Lins Neto 2002, statement read).** For degrees 2, 3, 4 there are one-parameter families of
foliations of CP(2) whose singularities are non-degenerate and of **fixed analytic type**, with a
countable dense set of parameters at which there is a rational first integral, of degrees that tend to
infinity. In Proposition 6 the eigenvalue ratio a changes with a, so the resonance is visible at the
singular point. Lins Neto's families have no such local sign. So a proof of Q1 for the three-body
family cannot rest on a local analysis at singular points alone. It would need a global property of
this field. Nothing below rests on this remark.

## 6. The task's literal questions

* **Q1 (density).** E is not Zariski dense in B, for the three-body family. Equivalent to the task's
  wording (Theorem 5). Open. Named sorry.
* **Q2 (L1 at a rational level).** No rational first integral on the single level M_c0. Open. Named sorry.
* **Q3 (empty list).** Is N = 0? No invariant hypersurface of M_c is known to me. Not settled.

## 7. What S2 actually needs, and the sharper reduction

S2 wants, for a rational start x with rational level c0 = c(x), to decide whether V_x is a proper
subvariety of its level, and to find a proper invariant set that holds it. The codimension-1 part of
that is this leaf. It is about **one** level at a time. The relative statement Q1 is a tool, not the goal.

**Theorem 8 (a first integral makes every start special; hand, complete).** Let Y be a component of
M_c0 with a nonconstant rational first integral g. Then V_x != Y for every x in Y. If x is in the
domain U of g, then V_x lies in the closure of the fibre {g = g(x)}.

Proof. Let gamma(t) = phi_t(x) on its maximal interval I, a connected interval. If gamma(I) lies in the
closed proper set Y \ U, then V_x lies in it. Otherwise take t1 with y1 = gamma(t1) in U. On U,
d/dt g(phi_t y) = (delta g)(phi_t y) = 0. So g(gamma(t)) = g(y1) for t near t1. Let F be the Zariski
closure of {g = g(y1)} in Y. It is proper, since g is not constant. For f in I(F), t -> f(gamma(t)) is
real analytic on I and vanishes near t1, so it vanishes on I. So gamma(I) lies in F, and V_x lies in F.
QED.

So when L1 fails at c0, the codimension-1 step says "special" for every x, and the first integral
gives the proper invariant set explicitly. **Q2 is not needed.** When L1(Y) holds, an x on an invariant
hypersurface H has V_x inside H: the Taylor series of f(phi_t x), f in I(H), is
sum of t^n delta^n f(x) / n!, and delta^n f is in I(H).

**Definition.** For a component Y of a level, let d*(Y) be: the least degree of a nonconstant rational
first integral, if one exists; otherwise the largest degree of an invariant hypersurface of Y (0 if
there is none).

**Theorem 9 (d* exists everywhere; on J1, J5).** d*(Y) is a finite number for every component Y of every
level M_b, b in B(Qbar).

Proof. If a first integral exists, its least degree is finite. If not, L1(Y) holds and the list is
finite by Theorem 1. Each member has finite degree (section 0). QED.

This is **unconditional** given J1. It needs neither Q1 nor Q2. Only its computability is in question.

**Theorem 10 (the codimension-1 test; on J-EFF).** Let x be a start with algebraic coordinates in a
component Y of its level M_c0. (A start rational in (q, v) has algebraic s, so algebraic c0; all steps
below work over a number field.) Say x is *codim-1 special* if V_x lies in a proper invariant closed set
of Y found by this step: either Y has a first integral, or x lies on an invariant hypersurface.

(a) The set of codim-1 special rational x is semi-decidable, with no bound: for d = 1, 2, ..., decide
whether Y has a first integral of degree <= d, and whether x is in S_d(Y). Stop when one of them holds.
This halts exactly on the special x, and outputs the proper invariant set.
(b) If a computable D with D(c0) >= d*(Y) is given, the test is decidable. Decide whether Y has a first
integral of degree <= D. If yes, x is special (Theorem 8). If no, then Y has no first integral at all,
since d*(Y) <= D. So L1(Y) holds, every invariant hypersurface has degree <= D, and x is special iff
x is in S_D(Y), which is decidable.

Proof. Both steps are computable by J-EFF. Halting in (a): if Y has a first integral of degree e, the
loop stops by d = e. If x lies on H of degree e, it stops by d = e. The rest is as stated. QED.

**The open statement left, PB.** *There is a computable function D such that D(c0) >= d*(Y) for every
rational level c0 of the planar three-body problem and every component Y of M_c0.* Named sorry
`a_computable_poincare_bound_for_rational_three_body_levels`. It is a Poincare problem (bound the degree
of invariant hypersurfaces, or of a first integral), but per level and only computable, not uniform.

**Proposition 11 (Q1 is not necessary; checked).** In the toy family of Proposition 6, E is Zariski dense,
so Q1 fails. Yet d* is computable: d*(p/q) = max(p, q) for a = p/q > 0, d*(-p/q) = p + q, d*(0) = 1, and
d*(a) = 1 for irrational a (the two axes). The program finds, for every a = n/d with |n| <= 7 and
1 <= d <= 7, the first degree at which two monomials share an eigenvalue, searching to degree 16, and
checks that it equals this formula (`toy_family_poincare_bound_is_computable_but_unbounded`). A shared
eigenvalue gives a pencil, so a first integral, and its absence gives only the axes. The irrational
case is a hand step.

**How PB and Q1 relate.**

* PB does not imply Q1: the toy family.
* Q1 alone does not give PB. One also needs the generic list explicitly, an explicit Z, and Q1 again on
  each component of Z, down to points. With all that, d*(c0) off Z is the largest degree of the
  specialised list, and PB follows by Noetherian induction. So PB is the weaker and the right target.
* PB alone gives the codimension-1 part of Z(c) exactly at every rational level (Theorem 10b). Together
  with l3 for codimension >= 2, this is what S2's "finite exact test" means.

**What would prove PB.** Any of these, none of which I can prove:

1. N = 0 and no first integral and no hypersurface at any rational level. Then D = 0 works. This is
   stronger than PB and would need ideas beyond Bruns.
2. A degree bound in terms of the height of c0. Freitag-Moosa (abstract, read) show that algebraic
   solutions of a first order equation over C(t) have bounded height. I did not read whether the bound
   is effective. Their setting is different (one dimension, nonconstant coefficients), so it does not
   apply here as is.
3. An effective version of Jouanolou-Ghys for this field: the classical Darboux-Jouanolou count bounds
   the **number** of invariant hypersurfaces when there is no first integral, but not their degree.
   It needs the hypersurfaces to be principal (Y has a class group), so even the count is not immediate.

**Is the codimension-1 test undecidable?** I do not know. Lins Neto's examples answer Poincare's
question in the sense "no bound by the degree and the local type of the singularities". They do not show
that algebraic integrability is undecidable. I know of no result either way, and did not search further.

## 8. A route to Q3 that is blocked

Maciejewski-Przybylska (Theorem 2, read): for a natural polynomial Hamiltonian, a proper Darboux
polynomial F gives a polynomial first integral G = F(q, -p) F(q, p). The mechanism is time reversal:
the cofactor of F o rho is -(k o rho), so G has cofactor k - k o rho, the odd part of k, times 2. Their
proof shows the cofactor is even in p.

For the lifted three-body field this fails. The program checks that s_12 is a Darboux polynomial with
cofactor k = -s_12^2 (q_12 . v_12), which is **odd** in v, and that s_12^2 is not a first integral
(`the_lifted_collision_coordinate_is_darboux_with_an_odd_cofactor`). On a level, s_12 is a unit
(s_12^2 r_12^2 = 1), so this is no hypersurface of M_c. But it shows that the even-cofactor step does
not hold for the lift, so their theorem does not carry over as is. A version for Darboux elements of the
level ring would need a new argument. Not attempted.

## 9. Parameters

**Theorem 7 (dilation; weights checked).** delta is weighted homogeneous (w(q) = 2, w(v) = -1,
w(s) = -2, w(m) = 0, time weight 3), E has weight -2 and L weight 1 (checked). So the dilation maps
M_(m,E,L) onto M_(m, lambda^-2 E, lambda L) and maps invariant hypersurfaces to invariant hypersurfaces,
over Qbar. The effective parameters are the mass ratios and J = E L^2 (mass scaling is a hand step).
d* is dilation invariant, so PB need only be shown on a 3-parameter set of levels (over Qbar; for
rational (E, L) the factor lambda may be irrational, but d* does not change under a Qbar isomorphism
that preserves degrees, and the dilation is diagonal, so it preserves degrees).

## 10. Where each claim stands

| Claim | Status | Rests on |
| --- | --- | --- |
| Theorem 1, finiteness at b0 under L1 | proved-conditional | J1, J4, J5 |
| Theorem 2a, rotation stability | proved-conditional | J1, J5, program check |
| Theorem 2b, reversing symmetry psi | shown, program check | none |
| Theorem 3, L1 generic | proved-conditional | J2 (leaf l1), J4 |
| Theorem 4, relative finiteness by degree, E_lose proper | proved-conditional | J1 to J4 |
| Theorem 5, task statement iff E not dense | shown from Theorem 4 | Theorem 4 |
| Proposition 6, abstract relative claim false | shown, program check | none |
| Theorem 7, dilation | weights checked | mass scaling: hand |
| Theorem 8, first integral makes every start special | **proved** (hand) | definitions only |
| Theorem 9, d* finite at every level | proved-conditional | J1, J5 |
| Theorem 10, semi-decision; decision given PB | proved-conditional | J-EFF, J1 |
| Proposition 11, Q1 not necessary | shown, program check (irrational case hand) | none |
| Section 8, MP route blocked for the lift | shown, program check | none |
| Q1, Q2, Q3 | open | |
| PB | **open**: the one statement S2 needs here | |

`--sorries` on the program lists exactly 7 named sorries: J1
(`jouanolou_hrushovski_finiteness_...`), J2 (`the_generic_fibre_has_no_rational_first_integral`), J3
(`the_incidence_sets_...`), Q1, Q2, J-EFF, and PB. Every other theorem is checked in exact arithmetic.

**Verdict.** The lemma as worded (proper Zariski-closed exceptional set) is ill-posed. It is not implied by
Jouanolou-Hrushovski and is false for abstract families. The corrected statements are proved up to
named joins. For S2, the codimension-1 test is **semi-decidable now** (on J-EFF), and **decidable given
PB**. Failure of l1 at a rational level does no harm (Theorem 8). The leaf does not support "a1 to a4
give a finite exact test" without PB.
