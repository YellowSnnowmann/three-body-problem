# c4-t3-s2-l3: codimension two and higher invariant subvarieties

Serves node T3 of [LEAF_B.md](../../LEAF_B.md), strategy S2, lemma l3.
Program: [c4-t3-s2-l3-codimension-two-strata.chem.py](c4-t3-s2-l3-codimension-two-strata.chem.py).
Builds on [r2-g9-t3-parabolic-witness-L5prime.md](r2-g9-t3-parabolic-witness-L5prime.md) (L5').
This is the second pass. The first pass left the residual statement O and the search O3 open.
Its results (Theorems 1 to 6 there) are kept, in short form, in section 2.

## Status

**reduced, with a refutation of the general principle.**

* **The general form of l3 is false.** Theorem A gives an explicit algebraic D-variety over Q, of
  dimension 3, with no nonconstant rational first integral and infinitely many *orphans*: invariant
  algebraic curves (codimension 2) that lie in no invariant surface. It is the sixth Painleve
  equation with Picard's parameters. So statement O of the first pass ("no rational first integral
  implies finitely many orphans") is refuted, and O3 is answered. The first pass did not know this.
* **The phenomenon is known in the literature.** Bell, Launois, Leon Sanchez and Moosa (Theorem 4.1)
  build such D-varieties in every dimension >= 3 from Manin kernels, through model theory.
  Theorem A is one explicit case. Its proof here uses no model theory, except the quoted
  Jouanolou-Hrushovski-Ghys finiteness (only for the word "orphan").
* **Consequence for l3.** Nothing that holds for every D-variety with no rational first integral
  can prove l3. That rules out JHG "in codimension p", Darboux or Plucker relations, and
  Hilbert-scheme degree bounds used alone. A proof of l3 for the three-body level M_c must use a
  property of the three-body field that the Picard field does not have. l3 for M_c stays open.
  Section 6 states it (O_3b) and splits it into smaller questions.
* **Consequence for the S2 plan.** The "finite exact test a1 to a4" for "x is special" cannot come
  from general D-variety finiteness. In the Picard example, "x is special" amounts to asking whether
  a period-coordinate of x is rational (Remark A.9).

What is checked exactly by the program: the Picard-Fuchs identity, Picard's reduction of the field
to that operator, the symmetry of the operator, the Frobenius recurrence and the bound
a_n >= 1/(4n) (for every n), and one invariant algebraic curve. The analytic steps are hand proofs.
`uv run chemlean` on the program: 11 theorems, 6 shown exactly, 5 rest on named sorries (section 8).

## Joins made by reading, and sources

Hand joins (no program checks them):

* **K1.** Abel-Jacobi for the Legendre curve E_t: y^2 = x(x-1)(x-t). The Abel map
  P -> int_{(0,0)}^P dx/y is an isomorphism E_t -> C/Lambda_t. Its inverse gives a meromorphic
  X(u, t), single-valued in t off {0, 1, infinity}. Torsion points of E_t are algebraic over Q(t).
  Textbook (Silverman, *The arithmetic of elliptic curves*), not reread for this.
* **K2.** The two periods omega_1, omega_2 of dx/y are linearly independent over C. Reason: their
  ratio tau determines j(E_t) = 256(t^2-t+1)^3/(t^2(t-1)^2), which is not constant. Textbook.
* **K3.** The periods continue along loops in t by an integer matrix. Reason: H_1(E_t, Z) is a
  local system over C minus {0, 1}. Textbook.
* **K4.** Frobenius method: at a regular singular point with a double indicial root, the
  solution space has exactly one holomorphic solution up to scale, and a solution with a
  logarithm. So the local monodromy is unipotent and not the identity. Textbook.
* **K5.** Jouanolou-Hrushovski-Ghys (JHG). An algebraic vector field with no rational first integral
  has finitely many invariant irreducible hypersurfaces. Quoted, the same status as in l2. Used only
  in A.7 and Corollary B, to say "orphan". The weaker conclusion of A.6 does not use it.
* **K6.** Complex analysis: the identity theorem; R^2 is a uniqueness set in C^2 (a holomorphic
  function on a connected open set that vanishes on an open part of R^2 is zero); meromorphic
  composition. Textbook.
* **K7.** The first-pass hand results (section 2): Noetherian topology, Hilbert schemes,
  Theorem 2 (families give a first integral). Used only for Remark A.10. Not re-checked.

| Source | Status |
| --- | --- |
| Bell, Launois, Leon Sanchez, Moosa, *Poisson algebras via model theory and differential-algebraic geometry*, JEMS 19 (2017), arXiv 1406.0867. Theorem 4.1, sections 4.3 and 4.4, Prop. 5.2, Cor. 5.3 | **read in part**: those sections, through a web extract of the arXiv text. Their Fact 4.6 (model theory) is quoted there and not read by me. Nothing in Theorem A rests on this paper. |
| Picard (1889) and Manin (1998) on PVI(0,0,0,1/2) | **quoted only**, from memory. Nothing rests on them. Picard's reduction is re-proved exactly here (A.1). |
| Jouanolou 1979; Hrushovski (unpublished); Freitag-Moosa 2017; Bell-Moosa-Topaz 2022 | **quoted / excerpt only** (see l2 and the first pass). K5 only. |
| [r2-g9-t3-parabolic-witness-L5prime.md](r2-g9-t3-parabolic-witness-L5prime.md), Theorems 1, 2 | read (first pass) |
| First pass of this lemma (now replaced; summarized in section 2) | read |

**Floats.** One float run is evidence only: with mpmath at 40 digits I checked that
x_c(t) = sn^2(2 c_1 K(1/t) + 2 i c_2 K(1 - 1/t) | 1/t) satisfies the Picard field. Three choices of
(c_1, c_2, t) with t > 1 gave residuals near 1e-41 against |x''| near 0.1. Nothing rests on it.

## 1. What l3 asks, and the words used

M is an irreducible algebraic variety with a rational vector field D (an algebraic D-variety). A
closed subvariety is **invariant** if D is tangent to it. **Z_all** is the union of all proper
invariant irreducible subvarieties. An **orphan** is a maximal proper invariant irreducible
subvariety of codimension at least 2. By maximality it lies in no invariant hypersurface.

l3 asks: is every proper invariant subvariety of codimension >= 2 in one of the finitely many
invariant hypersurfaces of l2, or in an explicit list of standard strata? If not, give an infinite
family of codimension-2 invariant varieties in no invariant hypersurface.

## 2. Kept from the first pass (short form)

Hand proofs, K7. Not re-checked here.

1. **Theorem 1.** Z_all is closed iff it is not dense iff there are finitely many maximal proper
   invariant subvarieties. Then every x off Z_all has V_x = M.
2. **Theorem 2.** An algebraic family of invariant subvarieties with dense union gives a rational
   first integral.
3. **Corollary 3.** With no rational first integral, there are finitely many orphans with each
   Hilbert polynomial. So infinitely many orphans means unbounded degree.
4. **Section 1 there.** JHG "in codimension p" is about foliations of codimension p, and its
   solutions are hypersurfaces. It gives l2 and nothing for codimension >= 2.
5. **Proposition 5.** "x is special" has a finite certificate (semi-decidable). "x is not special"
   needs a computable bound on orphans.
6. **Proposition 6.** Fixed sets of symmetries that commute with the field are Q-defined invariant
   standard strata. The list is not claimed complete.

The first pass reduced l3 to O: *no rational first integral implies finitely many orphans*.
Theorem A refutes O.

## 3. Theorem A: the Picard counterexample

Let r(t, x) = x(x-1)(x-t). Let V be the open set of C^3, with coordinates (t, x, v), where
t(t-1)x(x-1)(x-t) != 0. Let D be the field

    t' = 1,   x' = v,
    v' = F(t, x, v) = 1/2 (1/x + 1/(x-1) + 1/(x-t)) v^2 - (1/t + 1/(t-1) + 1/(x-t)) v
                      + x(x-1) / (2 t (t-1) (x-t)).

This is the sixth Painleve equation with parameters (alpha, beta, gamma, delta) = (0, 0, 0, 1/2).
V and D are defined over Q. V is irreducible (open in C^3). D has no zero on V, since t' = 1.
Multiplying D by 2t(t-1)x(x-1)(x-t) gives a polynomial field on C^3 with the same orbits in V,
the same invariant subvarieties meeting V, and the same rational first integrals.

**Theorem A.**

1. (V, D) has no nonconstant rational first integral.
2. The union of the invariant algebraic curves of (V, D) is Zariski dense in V. So Z_all is dense,
   and (V, D) has infinitely many maximal proper invariant subvarieties.
3. With K5: (V, D) has infinitely many orphans. Each is an invariant algebraic curve, of
   codimension 2, lying in no invariant surface.

Part 2 alone already contradicts the first-pass Theorem 1 conclusion "Z_all closed" for this
field, without JHG.

## 4. Proof of Theorem A

**A.1 Picard's reduction (exact).** Let h(xi, t) = r(t, xi)^(-1/2) and
L = t(1-t) d^2/dt^2 + (1-2t) d/dt - 1/4 (the Picard-Fuchs operator of the Legendre family).
The program checks, as polynomial identities after clearing denominators:

    (I1)  L_t h = d/dxi G,   G = r^(1/2) / (2 (xi - t)^2),
    (I2)  t(1-t)(h a + h_x v^2 + 2 h_t v) + (1-2t) h v + G(x, t) = t(1-t) h (a - F(t, x, v)).

Take an analytic curve x(t) in V near t0, and a branch of y = r^(1/2). Let
u(t) = int_0^{x(t)} h(xi, t) dxi. Near xi = 0, h, h_t and h_tt are O(xi^(-1/2)), because
dr/dt = -xi(xi-1) vanishes at xi = 0. So differentiating under the integral is allowed:

    u' = h x' + int_0^x h_t,    u'' = h x'' + h_x x'^2 + 2 h_t x' + int_0^x h_tt.

So L u = t(1-t)(h x'' + h_x x'^2 + 2 h_t x') + (1-2t) h x' + int_0^x L_t h. By (I1) the last
term is G(x, t) - G(0, t) = G(x, t), since r = 0 at xi = 0. By (I2):

    L u = t(1-t) h(x, t) (x'' - F(t, x, x')).

So **x(t) is a solution of D if and only if L u = 0.** (Program theorems 1 and 2.)

**A.2 The solutions.** By (I1), for any closed cycle gamma on E_t avoiding the poles of the
rational function G, L applied to int_gamma h gives int_gamma dG = 0. So both periods
omega_1, omega_2 of dx/y solve L u = 0. They are independent (K2), so they span the solutions.
Hence u solves L u = 0 iff u = c_1 omega_1 + c_2 omega_2 for constants c = (c_1, c_2) in C^2.
Write c.omega for c_1 omega_1 + c_2 omega_2. By K1, x(t) = X(u(t), t). So near a base point t0
off {0, 1}, with a fixed branch of the periods there, every solution of D is

    x_c(t) = X(c.omega(t), t),   v_c(t) = x_c'(t),   c in C^2,

and every c gives a solution. This is Picard's formula, now proved from A.1 and K1, K2.

Three facts about c:

* (a) **Integer shifts do nothing.** c and c + m with m in Z^2 give the same solution, since
  m.omega is in the lattice Lambda_t for every t.
* (b) **The chart is open.** At fixed t0, let Phi(c) = (x_c(t0), v_c(t0)). It is meromorphic in
  c on C^2 (K1, K6). Its Jacobian is X_u^2 times the Wronskian of omega_1 and omega_2. The
  Wronskian is not zero by K2, and X_u is not identically zero. So Phi is a local
  biholomorphism at generic c, and (t, c) -> (t, Phi_t(c)) covers an open subset of V.
* (c) **Continuation.** Continue x_c along a loop gamma in C minus {0, 1} based at t0. The
  periods come back as omega A_gamma, with A_gamma an integer matrix (K3). X is single-valued
  (K1). So x_c comes back as x_{A_gamma c}.

**A.3 Two transvections.** At t = 0 the indicial equation of L is r^2 = 0, a double root
(program theorem 4). By K4 the local monodromy A_0 is unipotent and not the identity. L is
unchanged by t -> 1 - t (program theorem 3), so the same holds at t = 1 for A_1. An integer
2x2 unipotent A != I can be written A = I + w mu^T, with w a primitive integer vector, mu an
integer vector, and mu.w = 0. Then A^j c = c + j (mu.c) w for every integer j.

The fixed solutions of A_0 are the multiples of the holomorphic solution
f0(t) = sum a_n t^n, with (n+1)^2 a_{n+1} = (n+1/2)^2 a_n and a_0 = 1 (program theorem 4, for every n).
The fixed solutions of A_1 are the multiples of f0(1 - t). These are not proportional. As
t -> 0+, f0(t) -> 1, while f0(1 - t) -> infinity, because a_n >= 1/(4n) > 0 (program theorem 5)
so sum a_n diverges. Write A_0 = I + w_0 mu_0^T and A_1 = I + w_1 mu_1^T. The fixed row vectors of
A_i are those rho with rho.w_i = 0. The fixed lines differ, so **w_0 and w_1 are not parallel.**

**A.4 Proof of Theorem A(1).** Let f be a rational first integral of D. Fix a generic t0 and set
Ft(c) = f(t0, Phi(c)), a meromorphic function on C^2 (A.2(b), K6). Along each solution,
f(t, x_c(t), v_c(t)) is constant in t. Continue around the loop at 0, j times. By A.2(c) the
solution becomes x_{A_0^j c}, and f stays constant along the way. So Ft(A_0^j c) = Ft(c).
With A.2(a):

    Ft(c + (j (mu_0.c) + k) w_0) = Ft(c)   for all integers j, k.

Take a real point p in R^2 where Ft is holomorphic. Such p exists: the polar set is a complex
hypersurface and cannot contain an open piece of R^2 (K6). Take a small ball B around p on which
Ft is holomorphic. For real c in B with mu_0.c irrational, the numbers j (mu_0.c) + k are dense
in R. So Ft is constant on a dense set of the real segment through c in direction w_0, hence on
the whole segment, by continuity. So the derivative of Ft in direction w_0 is zero at c. Such c
are dense in B intersected with R^2. So that derivative is zero on an open piece of R^2, hence on
all of C^2 (K6). The same argument at t = 1 gives a zero derivative in direction w_1. As w_0 and
w_1 span C^2, Ft is constant. By A.2(b), f is constant on an open subset of V, so f is constant.
QED (1).

**A.5 Torsion curves.** For c in Q^2, say N c in Z^2, the point with Abel coordinate c.omega(t)
is a torsion point of E_t (order dividing N, for the group law with origin (0,0)). So x_c(t) is
algebraic over Q(t) (K1). Then v_c = x_c' is algebraic too. So the Zariski closure T_c of
{(t, x_c(t), v_c(t))} is an irreducible algebraic curve. It is invariant, because it is the
closure of an orbit.

**A.6 Proof of Theorem A(2).** Let g be a polynomial vanishing on every T_c with c in Q^2. Then
g(t0, Phi(c)) = 0 for every c in Q^2 (T_c passes through (t0, Phi(c))). Near the real point p
of A.4, g(t0, Phi(.)) is holomorphic and vanishes on Q^2, so on R^2 by continuity, so everywhere
(K6). By A.2(b) g vanishes on an open subset of V, so g = 0 on V. So the union of the T_c is
Zariski dense.

Each T_c lies in some maximal proper invariant irreducible subvariety. If there were finitely
many of these, their union would be a proper closed set (V is irreducible) containing every T_c.
That contradicts density. So there are infinitely many. QED (2).

**A.7 Proof of Theorem A(3).** By (1) and K5, V has finitely many invariant surfaces
W_1, ..., W_s. Their union is a proper closed set, so by (2) infinitely many T_c lie outside it.
Take one such T_c. A proper invariant irreducible subvariety strictly containing it would be a
surface, so one of the W_i. None contains T_c. So T_c is maximal, of codimension 2, and in no
invariant hypersurface: an orphan. Distinct curves give distinct orphans. QED (3).

**A.8 One torsion curve, exactly.** The program checks that x^2 = t, v = 1/(2x) is an invariant
curve (program theorem 6). This is a check of the set-up on a single example, not a step of
the proof.

**Remark A.9 (what "special" means here).** A point (t0, x0, v0) of V lies on a torsion curve
iff its coordinate c = Phi^{-1}(x0, v0) is in Q^2 modulo the monodromy. Otherwise it lies on
some invariant surface or it is not special. For a rational start (t0, x0, v0) in Q^3 that is a
question about periods of E_{t0} and their derivatives. I do not claim it is undecidable. I only
note that general D-variety finiteness gives no finite exact test here.

**Remark A.10 (degrees).** By the first-pass Corollary 3 (K7) the orphans of A.7 have unbounded
degree. So the Poincare-type bound O1 of the first pass is false for D-varieties in general.

**Relation to the literature.** In BLLM (read in part) Theorem 4.1 gives a complex affine algebra
of any Krull dimension >= 3 with a derivation, whose fraction field has constants C, and where the
nonzero prime differential ideals meet in zero. They build it from the Manin kernel of a
nonisotrivial simple abelian variety over a function field such as C(t). Theorem A is the case of
the Legendre elliptic curve over Q(t), made explicit. I believe (V, D) is birational to their X for
this curve, but I have not checked that, and nothing uses it. Our proof replaces their Fact 4.6 (model theory) by A.1 to A.6. BLLM also show (Prop. 5.2, Cor. 5.3)
that adding one variable turns such an example into a Poisson algebra where the Dixmier-Moeglin
equivalence fails.

## 5. Corollary B: orphans of dimension 2

**Corollary B.** Let V' = V x (C minus 0) with the extra coordinate s and s' = s. Then V' has no
nonconstant rational first integral, and with K5 the surfaces T_c x (C minus 0) give infinitely
many orphans of dimension 2 (codimension 2 in dimension 4).

Proof (hand). Chart: (c, sigma) -> (t0, Phi(c), sigma e^{t0}), where sigma = s e^{-t} is constant
on orbits and single-valued in t. A first integral f gives Ft(c, sigma). The argument of A.4 in c
alone shows Ft = g(sigma). Here g(sigma) = f(t0, x0, v0, sigma e^{t0}) is rational. So
f(t, x, v, s) = g(s e^{-t}) on an open set. For fixed s this is a rational function of t that is
periodic with period 2 pi i, so it is constant. So g is constant. The density and orphan steps are
those of A.6 and A.7. Dimension count: a proper invariant subvariety strictly containing
T_c x (C minus 0) has dimension 3, so it is a hypersurface. QED.

So dimension-2 orphans exist in general (O2 of the first pass), but here 2 = n - 2, just outside
the witness range 2 <= dim <= n - 3 of L5'. Larger products (for example a fibre product of two
copies of V over t, times the s-line) give dimension-2 invariant subvarieties inside the witness
range, in no invariant hypersurface. I have not proved maximality for those, so I only claim
they exist and are not in a hypersurface. Hand, not written out. Treat as unshown.

## 6. What this means for l3 and the corrected statement

**The general principle is false.** Statement O of the first pass is refuted by Theorem A. So is
any statement of the form "no rational first integral + algebraic data of bounded size implies
finitely many invariant subvarieties of codimension >= 2". The three tools of the S2 plan are:

* the generalized Bruns theorem (no rational first integral) — Picard has that too;
* JHG finiteness of hypersurfaces — Picard has that too (K5);
* the rank loci S(D, j) — they are defined for Picard too, and their union is dense there.

So **these three tools cannot prove l3.** Nor can the Darboux or Plucker route of the first pass,
since its relations are defined for any D-variety.

**What the Picard example uses.** Its orphans come from a specific structure:

* (S1) a dominant rational map tau: V -> (A^1, d/dt) that sends D to d/dt (a "time function",
  D tau = 1); and
* (S2) over the generic point of the base, a D-group structure on a nonisotrivial
  commutative algebraic group (the Manin kernel of E_t). The orphans are its torsion.

BLLM build all their examples in the same way: a D-map onto a base with a nonconstant derivation,
and a nonisotrivial abelian variety over it.

**Corrected l3 (O_3b).** Let M_c be a classical level of the lifted three-body field, as in l2.
*M_c has finitely many orphans, and each is in the explicit list of standard strata
(first-pass Proposition 6) or in the tree of invariant hypersurfaces of l2.* Open. It is not
implied by "no rational first integral" and JHG.

**Strictly smaller questions.**

* **Q1 (rational factors).** Does the three-body field on M_c have a dominant rational map, sending
  D to a field, onto a D-variety W with 0 < dim W < dim M_c? A first test: a rational tau with
  D tau = 1, or with D tau = lambda tau for a constant lambda. For each degree bound that is a
  finite linear-algebra search, so existence is semi-decidable. Non-existence needs an argument.
  None of the three-body results I know of (Bruns, Julliard-Tosel) says anything here: they are
  about first integrals, that is maps onto W with the zero field.
* **Q2 (group structure on the fibres).** If Q1 has a positive answer, is the generic fibre a
  D-group of a nonisotrivial abelian variety, or a torsor under one? That is where Picard-type
  orphans come from.
* **R (rigidity, a conjecture, not known to me).** If an autonomous D-variety over Q has no rational
  first integral and no rational factor as in Q1, then it has finitely many orphans. I do not know
  whether R is true. I found no counterexample and no proof. If R holds, then "Q1 is no" would prove
  the finiteness half of O_3b. The listing half (orphans equal standard strata) would still be open.
* **O1' (degree bound, three-body only).** A computable degree bound for orphans of M_c. False for
  general D-varieties (Remark A.10), so it must use three-body structure.

**For the S2 outcome.** The S2 plan wants "x is algebraically special" to be a finite exact test.
Theorem A shows this cannot follow from the general tools. It needs O_3b with a computable bound,
or Q1 and R with computable data. Until then, "x is special" is only semi-decidable for M_c
(first-pass Proposition 5). This matters for T3: P and O witnesses must live in Z_all with
2 <= dim V_x <= n - 3. If O_3b fails, they can sit on an infinite family of orphans of unbounded
degree, as the torsion curves do here.

## 7. Why the first pass missed it, and what changed

The first pass asked for "an abstract algebraic D-variety with no rational first integral and
infinitely many orphans" and found none. It excluded group actions (Rosenlicht). The missing idea
is to fibre over a base with a nonconstant derivation. Then the D-group on the fibre is not the
action of an algebraic group on V, and the torsion of a nonisotrivial elliptic curve gives
infinitely many algebraic solutions without a first integral. The monodromy (two transvections
in different directions) kills every rational first integral, while the rational points c in Q^2
give the dense set of invariant curves.

## 8. The program and its sorries

Run: `uv run chemlean three_bodies/leaves/c4-t3-s2-l3-codimension-two-strata.chem.py` and the
same with `--sorries`. Output: `not finished (11 theorems; resting 5 on sorry)`. No errors.

Shown exactly (polynomial identities, so for all values):

1. `picard_fuchs_identity_for_the_legendre_integrand` — (I1).
2. `picard_reduction_turns_the_field_into_the_picard_fuchs_operator` — (I2).
3. `the_picard_fuchs_operator_is_symmetric_under_t_to_one_minus_t`.
4. `the_frobenius_recurrence_holds_for_every_n` — the recurrence and the double indicial root.
5. `central_binomial_lower_bound_induction_step` — a_n >= 1/(4n).
6. `the_curve_x_squared_equals_t_is_invariant` — a degree <= 8 polynomial identity checked at
   12 points, so for all s.

I also changed two coefficients in a scratch copy and saw theorems 1 and 2 fail. So they are
not vacuous.

Sorries, each named:

1. `periods_span_the_picard_fuchs_solutions_and_torsion_is_algebraic` — K1, K2. Textbook.
2. `local_monodromy_at_zero_and_one_is_integral_unipotent_with_different_fixed_lines` — K3, K4
   with theorems 3 to 5. Textbook plus the hand step in A.3.
3. `the_picard_field_has_no_nonconstant_rational_first_integral` — A.4. Hand proof.
4. `the_torsion_curves_are_zariski_dense_and_infinitely_many_are_orphans` — A.5 to A.7. Hand,
   plus K5 (quoted) for the orphan clause.
5. `three_body_level_has_finitely_many_orphans` — O_3b. **Open.**

I did not run the full test suite or ruff, and nothing is committed. The repo's
`general_theorem.chem.py` was not changed, so I did not rerun its `--sorries`.

Not shown anywhere: Corollary B's larger products (section 5), Remark A.9's decidability
question, the irreducibility of M_c (J5 of the first pass), and conjecture R.
