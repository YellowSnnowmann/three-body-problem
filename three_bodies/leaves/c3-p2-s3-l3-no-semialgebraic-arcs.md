# c3-p2-s3-l3: no semialgebraic arcs in the reduced stable set

Serves node P2 of `LEAF_B.md`, strategy S3 (Pila-Wilkie). Program:
`c3-p2-s3-l3-no-semialgebraic-arcs.chem.py` (`uv run chemlean FILE`, then `--sorries`).

**Status: reduced.** The statement as posed is ill-posed in four places (section 1), and the
proposed proof's main input is false in the first-order model (section 4). Proved by hand:
Theorem O (no arc along an orbit, section 3) and Theorem I (an arc that reaches infinity forces the
ladder series to be algebraic along it, section 5). Open and named: AN, TRANSPORT, TRANSVERSE_CONE,
DIV, DEF_INF. Not proved and not refuted: that the algebraic part of the stable set is empty.

This is the second pass at this leaf. New here: S1-l1 and S1-l5 now exist and were read; they
change the picture (section 4). Theorem I and the cone reduction (sections 5 and 6) are new.

## Joins made by reading, and sources

- [r1](r1-parabolic-asymptotics.md) parts (a) to (c) (R -> infinity, the inner pair stays bounded with
  floor d, the tidal inner acceleration is O(R^-3), the direction of Y converges): **read** in the
  first pass. Used in section 3.
- [S1-l1](c3-p2-s1-l1-critical-energy-expansion.md) sections 0 and 1 (the corrected ladder
  S F(0) = sum_{k>=4} d_k(d) S^(-k/2) + rho_N, |rho_N| <= C_N S^(-(N+1)/2); item (d), the d_k are
  polynomial in the data, in cos and sin of multiples of E0, and in a^-1, ecc^-1, |s|^-1, nu^-1; its
  sorries NF_N and CHART): **read, this pass.** Used in sections 4 and 5. Its proof sections 2 to 7:
  not read; I use its statement, with its sorries.
- [S1-l5](c3-p2-s1-l5-beyond-all-orders-remainder.md) in full: **read, this pass.** Used in section 4
  (its Prop. 1 / C1, in the model; its (BS) sorry).
- [s3-l1](c3-p2-s3-l1-sigma-real-analytic.md) sections 0 and 1, [s3-l4](c3-p2-s3-l4-pila-wilkie-sparsity.md)
  section 0: **read.** s3-l1 is the leaf for AN (proved-conditional there on BFM and H16). s3-l4
  says why a compact box in start space need not hold finitely many leaves.
- H16 (for data in the compact family and R = S >= S0 on an outward leg, Sigma is the graph of one
  critical speed v*(d; S)): **read through the quotations** in s3-l1, s3-l4 and S1-l1. p2 itself was
  read in the first pass, sections 0 and 8 only.
- van den Dries and Speissegger, "The field of reals with multisummable series and the exponential
  function", Proc. LMS 81 (2000) 513-565: **abstract read (web), paper not read.** Named in section 6
  as one possible way to DEF_INF. Nothing rests on it.
- Pila-Wilkie (2006) and piecewise monotonicity of one-variable semialgebraic functions: **quoted,
  not read.** Section 3 uses only "a semialgebraic function of one variable is piecewise monotone with
  finitely many pieces". Section 5 uses only "a semialgebraic function of one variable has a
  convergent Puiseux expansion at an end point" (also quoted).
- Morales-Ramis, Baldoma-Fontich-Martin: **named, not read** (by me). Nothing rests on them.
- One web search (the reference above). No float run is used. No number here is a float result.

Hand joins, no program checks them:

- (J1) the flow is real analytic in t for all t >= 0 on a NOHIT orbit (section 3);
- (J2) a semialgebraic curve has a finite cell decomposition (quoted);
- (J3) the passage from the orbit to the reduced orbit (section 3.4);
- (J4) the bounded-coordinate argument (section 3.3; its algebra is in the program);
- (I1) uniqueness of asymptotic expansions in the scale s^r, r rational (section 5);
- (I2) the d_k are semialgebraic functions of the Cartesian start data on the ecc > 0 chart, and
  bounded near a chart-interior limit point (from S1-l1 (d) and CHART, read);
- (I3) in the cone R >= S0, a phase point with R' > 0 and data in the compact family is its own
  section point, so the part Sigma_cone of Sigma_0 that escapes on the current leg is the H16 graph
  without any flow (section 6). Starts in the cone that fall back and escape on a later leg are not
  in Sigma_cone; they belong to the TRANSPORT part.

## 1. What is wrong with the statement as posed

1. **Before the quotient it is false.** Rotation orbits and scaling orbits are semialgebraic arcs
   in Sigma: rotation by ((1-s^2)/(1+s^2), 2s/(1+s^2)); scaling x -> mu^2 x, v -> v/mu (time
   mu^3 t). Both preserve the escape (program, first two theorems). So the lemma is about a quotient:
   fix the energy E (kills scaling) and use rotation invariants (dot and cross products).
2. **"Sigma in the section" is the wrong set,** except in the cone R >= S0. A rational start is not a
   section point in general. It reaches R = S after a flow that is not semialgebraic. Pila-Wilkie
   counts in the coordinates where height is measured, so the algebraic part must be that of
   Sigma_0, the set of starts, in start coordinates. Outside the cone that needs boxes of bounded
   passage time, a countable union with no uniform exponent (sorry TRANSPORT). Inside the cone it
   needs nothing (I3, section 6).
3. **"Continuation in S/a" does not exist at a fixed section.** On a fixed section S is a constant.
   The correct split is not "S/a fixed or not" but "R bounded on the arc, or R -> infinity on it"
   (section 5).
4. **The leading term is algebraic, and Morales-Ramis does not give transcendence.** In the Kepler
   limit v*^2 = 2K/S - h^2/S^2, algebraic. Non-integrability (no meromorphic first integral) does not
   imply that v* is not algebraic on a curve: Kepler is integrable and its v* is algebraic, and
   nothing forbids a non-integrable system from having algebraic v* on some curve.

## 2. The corrected statements

Planar problem, NOHIT with floor d > 0, E < 0 fixed, Sigma_0 the set of starts whose orbit is a
final zero-speed escape, Sigma_0,red its image under rotation invariants.

- **(O) Orbit direction. Proved, section 3.** No semialgebraic arc of Sigma_0,red lies in one orbit.
- **(I) Arcs to infinity. Proved, section 5 (on H16, NF_N, CHART).** If a semialgebraic arc of
  Sigma_cone (escape on the current leg) has R -> infinity along it, the ladder series of S1-l1, re-expanded along the arc, is the
  convergent Puiseux series of a semialgebraic function.
- **(T_cone) Transverse, bounded R, in the cone. Open, sorry TRANSVERSE_CONE.**
- **(DIV) Open, named sorry.** The ladder series is not algebraic along any algebraic germ at
  infinity. With (I), DIV excludes every arc to infinity.
- **(DEF_INF) Open, named sorry.** Sigma_cone in the compactified cone is o-minimal.
- **Cone theorem (conditional, section 6).** DEF_INF + TRANSVERSE_CONE + DIV + Theorem O give: the
  rational starts in the cone R >= S0 that lie on Sigma_cone (zero-speed escape on the current leg)
  and have height at most H number at most c(eps) H^eps, one constant for the whole cone. No
  TRANSPORT is needed for them.
- Outside the cone the statement stays (T) in start coordinates on bounded-passage boxes, with AN
  and TRANSPORT.

## 3. Proof of (O)

**Theorem O.** Let an orbit be NOHIT with floor d > 0, E < 0, and R(t) -> infinity (final escape of
body 3 from the pair {1,2}). No semialgebraic arc of dimension 1 is contained in the (reduced) orbit.

3.1 *The orbit tail lies in one algebraic curve.* Suppose such an arc a. The orbit is injective
(R -> infinity, so not periodic), so a = x([t1, t2]) for some t1 < t2. Let C be the Zariski closure of
a; it has dimension 1 (quoted). Let P_1..P_k generate its ideal. The P_j(x(t)) are real analytic in t
on [0, infinity) (J1: the orbit stays at distance >= d from collisions and the field is analytic
there). They vanish on [t1, t2], so for all t >= 0. So x(t) lies in C for all t >= 0.

3.2 *The tail lies in one cell.* C minus a large ball is a finite union of disjoint open
semialgebraic arcs, each the image of a semialgebraic homeomorphism psi: (0,1) -> arc (J2). The
orbit leaves every bounded set, so its tail lies in one arc: x(t) = psi(sigma(t)), sigma continuous
and injective, hence monotone. For any semialgebraic f, f o psi is piecewise monotone with finitely
many pieces, so **f(x(t)) is eventually monotone.**

3.3 *Contradiction.* Take f = alpha = q.(Y/|Y|) and beta = q x (Y/|Y|), semialgebraic rotation
invariants. They are bounded: |q| is bounded because the inner energy tends to a negative limit (r1
(b)). Bounded and eventually monotone, they converge. Y/|Y| converges (its angular rate h/R^2 is
O(t^(-4/3)), integrable; r1 (a), (b)). So q -> q_inf with |q_inf| >= d > 0. Now
q'' = -kappa q / r^3 + (tidal term), and the tidal term is O(R^-3) -> 0 (r1). So q'' tends to
c = -kappa q_inf / |q_inf|^3, a nonzero vector. In a component with c_i != 0, q_i'' is eventually
bounded away from 0 with a sign, so q_i is unbounded (program: completing the square). This
contradicts boundedness. QED.

3.4 *Reduced orbit (J3).* The rotation quotient is by invariants (alpha, beta and the other dot and
cross products), the scaling quotient is the slice E = const, which the orbit does not leave. All maps
are semialgebraic, and 3.1 to 3.3 use only invariant coordinates. So O holds in the reduced space.

**Why the inner binary is needed (program).** The two-body parabola x = p(1-D^2)/2, y = pD with
velocity (-pD, p)/(c(1+D^2)), c^2 = p^3/(4K), has |v|^2 = 2K/r exactly. It is a rational curve in
phase space. So O is false without the bound inner motion, and O is not a soft fact.

## 4. What S1-l1 and S1-l5 now say about the proposed proof

The proposal rested on "the expansion of S1-l1 with a nonzero beyond-all-orders term (S1-l5)". Both
files now exist. Read together, they close that route.

**Prop. F (every finite order is algebraic).** By S1-l1 (d), each d_k is a polynomial in the data,
in cos and sin of multiples of E0, and in a^-1, ecc^-1, |s|^-1, nu^-1, over Q(m)[sqrt(2K)]. Each of
these is a semialgebraic function of the Cartesian start data on the ecc > 0 chart (I2). So for every
N the truncation sum_{k<=N} d_k(d) S^(-k/2) is algebraic in the start, and so is its restriction to any
algebraic curve. The program shows the leading (Kepler) case on an arc S = 1/s. **No finite order of
the ladder can witness that v* is not algebraic.** The inner phase enters through cos E0, sin E0:
algebraic, not transcendental, at every order. The "transcendental time law of r1" enters F(0) only
through the inner phase drift, which S1-l1 keeps out of every d_k (its item (e): no log S).

**The beyond-all-orders term is not there (S1-l5 C1, model).** In the first-order model the one-sided
defect is the Laplace transform of an analytic Psi with no singularity on the path. It is the Borel
sum of its own series. There is no Stokes constant and no independent exp(-c (S/a)^(3/2)) term; that
size is only the optimal-truncation floor. The exponentially small amplitude that does exist is
two-sided (the return defect), not a property of Sigma. So the proposal's input "a nonzero
beyond-all-orders term" is **false in the model** for the object Sigma is made of. It is not merely
unproved.

**Consequence.** The only place the expansion can show non-algebraicity is the divergence of the
whole series: not any one term, not a flat remainder. That is sorry DIV (section 5). In the
nonlinear problem the step "no flat remainder" is S1-l5's (BS).

## 5. Theorem I: arcs that reach infinity

Work in the cone R >= S0, outward leg (R' > 0), data d in the interior of the compact family on the
ecc > 0 chart. Let Sigma_cone be the starts there that escape with zero final speed **on this leg**
(no further return). By H16 and S1-l1, on Sigma_cone:

    G := S F(0) = sum_{k=4}^{N} d_k(d) S^(-k/2) + rho_N,   |rho_N| <= C_N S^(-(N+1)/2),   (5.1)

with S = R and F(0) = R'^2 + h^2/R^2 - 2K/R, a semialgebraic function of the start.

**Theorem I.** Let gamma: (0, s0) -> Sigma_cone be a semialgebraic arc, with R(gamma(s)) ->
infinity as s -> 0 and d(gamma(s)) -> d_inf in the chart interior. Then the formal series

    T(s) := sum_{k>=4} d_k(d(s)) S(s)^(-k/2),   each term re-expanded in s,

is well defined and equals the Puiseux expansion at s = 0 of the semialgebraic function
G(gamma(s)). In particular T(s) converges and is the expansion of an algebraic function of s.

*Proof.* (i) G(gamma(s)) is semialgebraic in s (composition), so it has a convergent Puiseux
expansion at 0 (quoted). (ii) S(s) is semialgebraic and tends to infinity, so S(s) = b s^(-alpha)
(1 + o(1)) with b > 0 and alpha > 0 rational, and S(s)^(-k/2) has a Puiseux expansion with leading
order s^(alpha k / 2). (iii) d_k(d(s)) is semialgebraic (I2) and bounded near 0 (continuity at
d_inf, CHART), so it has a Puiseux expansion of order >= 0. So term k of T has order >= alpha k/2, and
only finitely many k contribute to each exponent below any bound: T is a well defined formal
generalized series. (iv) By (5.1), for every N, G(gamma(s)) - sum_{k<=N} (term k) = O(s^(alpha(N+1)/2))
(C_N is uniform on the compact family). So the expansion of G(gamma(s)) and T agree below the exponent
alpha(N+1)/2, for every N (I1). Hence they are equal. QED.

**Corollary.** DIV implies: no semialgebraic arc of Sigma_cone reaches R = infinity (with d_inf in
the chart interior). An arc of Sigma_0 to infinity in the cone lies eventually in Sigma_cone if the
cone is chosen with S0 beyond the return radius of H16 for the compact family (a hand reading of
H16, not checked); otherwise its points fall back and the arc is a TRANSPORT question.

**Remarks.**

1. This is the right form of the proposal's "continuation in S/a": an arc with R -> infinity is the
   only place where the large-S expansion speaks, and it speaks only through the whole series.
2. The special germ d(s) = d_inf (inner data fixed, S -> infinity) is the proposal's case. It is not
   in the slice E = const exactly (E_in(0) moves by O(S^-3) on Sigma), so in the reduced space the
   germ is d(s) = d_inf + O(s^...); Theorem I covers it either way. For it, DIV says the series
   sum_k d_k(d_inf) S^(-k/2), with the E-correction, has radius of convergence 0 or is not algebraic.
   S1-l5 section 5 gives factorial growth in the model. That is **evidence, not proof**: the model's
   rho depends on S, and the growth of the true d_k is S1-l1's open (HG)-type question.
3. A converse, sketch only (not claimed): if (BS) holds, the critical speed along a germ is the Borel
   sum of T; if T is convergent and algebraic, the Borel sum is that algebraic function, and an arc of
   Sigma_0 to infinity exists along that germ. So under BS, "no arc to infinity" is **equivalent** to
   DIV, a statement about the computable coefficients d_k only.
4. For each degree bound D the semialgebraic germs of degree <= D form a finite-dimensional family,
   and "T agrees with an algebraic function of degree <= D up to order N" is, for each N, an algebraic
   condition on the germ. These conditions decrease with N and stabilise (Noetherian). So for each D,
   DIV at degree D is decided by finitely many d_k. Which N suffices is not known to me (it would need
   S1-l1's height and degree growth).

## 6. The cone reduction

Why it matters: S3's own stated aim is to confine rational points of Sigma to a sparse set in the
large-S cone, where the separation of S1 lives. In the cone three of the obstacles vanish.

- **No TRANSPORT (I3).** A start with R >= S0, R' > 0, d in the compact family is its own section
  point. Sigma_cone is the H16 graph v = v*(d; R), and the box in start coordinates is the box of
  section coordinates. No flow is applied. (Starts in the cone that fall back and escape later are
  not in Sigma_cone. They are counted, if at all, by the TRANSPORT part.)
- **One box, not a countable union.** Use y = 1/|Y|^2, rational at rational starts (program). The cone
  becomes the compact box 0 <= y <= 1/S0^2, times the compact family. Heights in (y, rest) are a fixed
  power of heights in start coordinates.
- **Finitely many leaves.** By H16 the graph is one leaf over each (d, S); the leaf-count problem of
  s3-l4 does not arise in the cone.

What remains in the cone:

- **AN at finite S** (s3-l1, proved-conditional there) gives analyticity on y > 0.
- **DEF_INF.** At y = 0 Sigma is not analytic (the ladder diverges, expected). Pila-Wilkie holds in any
  o-minimal structure, so definability suffices. One route: v* multisummable in R^(-1/2), uniformly in
  d, which needs (BS) of S1-l5 in the nonlinear problem and a parametric form of the van den Dries and
  Speissegger theorem. I did not read that paper beyond its abstract, so this route is named, not used.
- **The algebraic part.** Let A be a connected semialgebraic set of positive dimension in
  Sigma_cone,red on the compactified cone. It contains a semialgebraic arc. Either the arc reaches y = 0 (excluded by
  Theorem I and DIV), or it lies in y >= y0 > 0. In the second case it is tangent to the flow along a
  subarc (excluded by Theorem O, applied to the subarc: if an analytic-in-t orbit runs along a
  semialgebraic arc on a t-interval, 3.1 applies) or it is transverse somewhere (TRANSVERSE_CONE). One
  caveat: an arc tangent to the flow at isolated points only is transverse on open subarcs, so the two
  cases do cover it.

**Cone theorem (conditional on AN, DEF_INF, TRANSVERSE_CONE, DIV, H16, NF_N, CHART).** For every
eps > 0 there is c(eps) such that the rational starts in the cone R >= S0 (outward, compact family,
E fixed) that lie on Sigma_cone (zero-speed escape on the current leg) and have height at most H
number at most c(eps) H^eps.
*Proof.* The set is definable (DEF_INF, AN), its algebraic part is empty (above), and Pila-Wilkie
(quoted) gives the bound for the transcendental part, which is all of it. Rotation-invariant
coordinates are polynomial over Q, so heights change by a fixed power. QED (conditional).

This is sparseness, not emptiness. It is the existence-side arithmetic obstruction S3 promised,
restricted to where S1 needs it.

## 7. What is not shown

- **TRANSVERSE_CONE** (and TRANSVERSE outside the cone). A semialgebraic arc gamma of Sigma_0,red with
  bounded R, not tangent to the flow. Its flow images are analytic, non-semialgebraic arcs of
  Sigma_0. The tools I see do not reach it. (i) Theorem O's mechanism needs the arc inside one orbit.
  (ii) Theorem I needs R -> infinity on the arc. Flowing gamma to large R does not help: phi_t(gamma)
  is not semialgebraic. (iii) A flow-invariant open piece of an algebraic hypersurface would give a
  Darboux polynomial (the question of c5-s2tail-C2), but one arc gives no invariant hypersurface.
  (iv) A generic analytic hypersurface contains no algebraic arc (each degree class imposes
  infinitely many conditions on finitely many parameters), but "generic" proves nothing for this one;
  z = e^x contains the lines x = const. I could not refute it either: I know no semialgebraic arc of
  Sigma_0,red and no mechanism that would make one.
- **DIV.** Section 5. Evidence only (S1-l5 section 5, model).
- **DEF_INF.** Section 6.
- **AN** (s3-l1; here a named sorry, not re-proved) and **TRANSPORT** (outside the cone).

## 8. Verdict

- The lemma as posed (section coordinates, continuation in S/a, beyond-all-orders term,
  Morales-Ramis) is ill-posed, and its main input is false in the first-order model (section 4).
- The corrected lemma: no positive-dimensional semialgebraic set in Sigma_0,red, in start
  coordinates, E fixed, rotation invariants. Proved: the orbit direction (O). Proved: an arc to
  infinity forces the ladder to be algebraic along it (I). So the lemma, in the cone, is reduced to
  TRANSVERSE_CONE (bounded R) and DIV (a statement about the coefficients d_k of S1-l1 only).
- The large-S cone is the right home for S3: there TRANSPORT and the leaf count disappear and one
  box suffices, at the price of DEF_INF.
- Next leaves, in order: DIV at fixed inner data (one germ, show the d_k(d_inf) grow factorially, using
  S1-l1's recursion); DEF_INF via (BS); TRANSVERSE_CONE is the hard residue and I see no route.

## 9. Program

`uv run chemlean three_bodies/leaves/c3-p2-s3-l3-no-semialgebraic-arcs.chem.py`: 11 theorems,
5 resting on sorry, 6 on assumptions. `--sorries` lists exactly: AN, TRANSPORT, TRANSVERSE_CONE, DIV,
DEF_INF. Checked without sorry: the rotation arc, the scaling of E, the completed square of 3.3, the
two-body parabola as a rational phase curve with zero energy, the Kepler part of v*^2 on an arc S = 1/s,
and the rational coordinate y = 1/|Y|^2.
