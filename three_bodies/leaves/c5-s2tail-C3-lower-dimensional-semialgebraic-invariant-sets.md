# c5-s2tail-C3: lower-dimensional semialgebraic invariant sets

Serves node S2, strategy C (class-K certificates of the compact tail). Program:
`c5-s2tail-C3-lower-dimensional-semialgebraic-invariant-sets.chem.py`.

**Status: reduced. The statement as written is false (energy-only reading) or ill-posed; the corrected
statement C3\* is open.** This round adds four things to the first attempt.

1. **C3\* is at least as hard as an open conjecture.** For every polynomial f in (q, v, 1/r), the set of
   states along whose orbit f is constant is an invariant algebraic set (section 3). With f = r_12 this
   shows: C3\* implies that the planar three-body problem has no *partially rigid* motion (one mutual
   distance constant, not a relative equilibrium) on any regular negative fibre, for **all** masses.
   Moeckel (2025) proves that for three equal masses only, and reports that his method fails for
   unequal masses. The cases inside the classical families are settled here by hand (section 4). C3\*
   also reduces Saari's conjecture and Saari's homographic conjecture for n = 3 to their collinear and
   isosceles cases (not worked out here). Both are claimed proved in the literature
   (computer-assisted or long), so they serve only as consistency checks. So the thin case of class K cannot be closed
   without solving at least Moeckel's open problem.
2. **A sharper split** (section 5, proved by hand): C3\* is equivalent to C3\*-inv (rotation-invariant
   invariant subvarieties are classical) together with C3-rot (every invariant hypersurface of the
   fibre is rotation invariant). C3-rot is equivalent to a precise cohomological statement: the
   angular velocity of the reduced flow is not the derivative of an algebraic angle. In the Kepler
   problem this fails (Laplace-Runge-Lenz), which shows exactly where three-body content enters.
3. **Lemma RR** (section 6, proved by hand): a closed invariant set that is not rotation invariant
   meets a rotationally recurrent orbit only in whole rotation circles. A continuous version of
   C3-rot is false (escape region), so any proof of C3-rot must use algebraicity.
4. **A correction to the first attempt.** The mirror-isosceles family has dimension 5 in the centred
   frame, not 6. In the fibre M = {E = h, L = c} (dim 6) every classical family has dimension at most
   4. So C3\* says in particular that **M has no invariant hypersurface at all.** Old piece C3-f
   ("codimension 2 not inside an invariant hypersurface") is therefore all of codimension >= 2.

## Joins made by reading (no program checks them)

- H1. Step Z, section 2 (hand proof).
- H2. Lemma K (K_f is invariant and algebraic), section 3 (hand proof).
- H3. Properness of K_f in M, section 3 (hand proof; the program checks the linear-algebra core at
  one exact point only).
- H4. The partially rigid cases inside the classical families, section 4 (hand proof; the program
  checks the force and energy formulas at an exact point and G(0) on a grid).
- H5. The rotation sweep and its equivalences, section 5 (hand proof).
- H6. Lemma RR, section 6 (hand proof).
- H7. Fixed sets of finite symmetries, section 8 (hand, kept from the first attempt).
- H8. Real algebraic geometry facts (BCR): dimension of a semialgebraic set equals that of its
  Zariski closure; a proper closed subvariety of an irreducible variety has smaller dimension; the
  image of an irreducible variety has irreducible Zariski closure. Named sorry
  `real_algebraic_dimension_facts`.
- H9. Analyticity of solutions of an analytic ODE; uniqueness for linear ODEs. Textbook.

## Sources and read status

| Source | Used for | Read? |
| --- | --- | --- |
| Moeckel, *Partially rigid motions in the planar three-body problem*, arXiv 2506.13570 (2025) | status: one constant distance forces a relative equilibrium for equal masses; unequal masses not done | **abstract read** (arXiv page). The introduction was read **only through a tool summary**, which says the unequal-mass reduction "was not feasible". Only the status claim of item 1 rests on it; no proof step does. |
| Moeckel, *A computer-assisted proof of Saari's conjecture for the planar three-body problem*, Trans. AMS 357 (2005) | Saari for n = 3 is known | **search snippet only, quoted.** Nothing rests on it. |
| Fujiwara, Fukuda, Ozaki, Taniguchi, *Saari's homographic conjecture for general masses in planar three-body problem*, J. Phys. A 48 (2015) 265205, arXiv 1503.00407 | homographic conjecture for n = 3 is claimed proved | **abstract seen through a tool summary, quoted.** Nothing rests on it. |
| Diacu, Fujiwara, Perez-Chavela, Santoprete, arXiv 0909.4991 | history of the homographic conjecture | **search snippet only.** Nothing rests on it. |
| Simo (numerics: the figure-eight is not an algebraic curve of degree 4, 6, 8); a Kyoto RIMS note listing algebraicity of the eight as open | section 7 | **search snippets only, quoted.** Nothing rests on them. |
| Chenciner, Montgomery (2000), existence of the figure-eight | section 7 | **not read.** |
| Chazy (1922), final motions; openness of hyperbolic escape | the remark in section 6 that a continuous C3-rot is false | **not read, quoted from memory.** Only that remark rests on it, and the remark is not used. |
| Bochnak, Coste, Roy, *Real Algebraic Geometry* | H8 | **not read.** Named sorry. |
| Euler, Lagrange, Moulton (central configurations, finitely many for 3 bodies) | the homographic family is a finite union | **not read**; already sorry J2 of `s2-tail-sufficient-invariant`. |
| `c5-s2tail-C2-...md` | setting (extended field, fibre), Bruns gap | **read**, sections 1 to 6. |
| `c5-s2tail-C4-...md`, `c5-s2tail-C5-...md` | how C3 is used | read by grep only. |

## 1. Setting and the corrected statement

Planar, G = 1, masses m_a > 0. Extended variables (q, v, rho_ab = 1/r_ab): the field X is polynomial
and the true phase space is the invariant variety {rho_ab^2 |q_ab|^2 = 1, rho > 0} (checked in C2).
Centred frame (centre of mass 0, momentum 0): dimension 8. **Fibre** M = M_{h,c} = {E = h, L = c},
h < 0, (h, c) a regular value: dimension 6. Regular values exclude exactly the levels that contain a
relative equilibrium (RE): critical points of (E, L) are the RE. The rotation group SO(2) acts on M
freely; the quotient N has dimension 5.

**Why not the energy level alone.** On {E = h} (dim 7) the slice {L = c} is invariant, semialgebraic,
of dimension 6. The classical families have dimension 4, 4, 3 there (table). So the lemma read on
energy levels is **false**. In space, the set of planar states is a second counterexample.

| Family (centred frame, dim 8) | dim | in M | spin |
| --- | --- | --- | --- |
| collinear: positions and velocities on one line | 5 (line angle + 4) | 4 | L = 0 only |
| mirror isosceles (m_1 = m_2): fixed set of reflection in a fixed axis composed with the swap | 5 (axis angle + 4) | 4 | L = 0 only |
| homographic, one central configuration c: q_a = z(t) c_a, z in C | 4 | 2 | any |

The first attempt gave 6 for isosceles, counting an "axis angle rate". That is wrong: the fixed set of
a reflection is the fixed set for one fixed axis, so the axis does not turn. The program computes 5
and 5 by exact rank. Euler's collinear homographic motions are in the third row, not the first.

**C3\* (corrected statement).** Let M be a regular planar fibre with h < 0. Every irreducible real
algebraic subset Z of M (in the coordinates q, v, rho) with dim Z <= 5 and X tangent to Z (flow
invariant) lies in the union Fam of collinear, mirror-isosceles (for each pair of equal masses) and
homographic states.

Fam is semialgebraic and explicit. Since every row has dimension <= 4 in M, C3\* implies: **M carries
no flow-invariant algebraic hypersurface.** That is the statement Q-C2 of leaf C2, for the fibre.

## 2. Step Z: semialgebraic reduces to algebraic (proved by hand)

Let A in M be invariant (under the local flow, both time directions). Let I be the ideal of
polynomials vanishing on A. For f in I and a in A, f(phi_t a) = 0 for small t, so (Xf)(a) = 0: X I is
in I. Take generators f_1..f_k of I (Hilbert). Then X f_i = sum c_ij f_j. For p in Z(I), u_i(t) =
f_i(phi_t p) solves a linear ODE with u(0) = 0, so u = 0: Z(I) is invariant. By H8, dim Z(I) = dim A.
Each irreducible component of Z(I) is invariant: the flow is continuous in t and permutes the finitely
many components, and phi_0 is the identity. So C3 for semialgebraic A reduces to C3\* for irreducible
algebraic Z. The same argument works if A is only invariant inside an open set U (only small t is
used); this is used in section 5.

## 3. Lemma K, and what C3\* would prove

**Lemma K (proved by hand).** Let f be a polynomial in (q, v, rho). Let
K_f = {p : t -> f(phi_t p) is constant on the maximal interval of existence}. Then K_f is an invariant
real algebraic subset, equal to {p : (X^k f)(p) = 0 for all k >= 1}.

*Proof.* X is analytic, so t -> f(phi_t p) is real analytic on a connected interval. It is constant iff
all its derivatives at t = 0 vanish, and the k-th derivative at 0 is (X^k f)(p). The ideal generated by
all X^k f is finitely generated (Hilbert), so K_f is the zero set of finitely many polynomials. K_f is
invariant because phi_s p has the same maximal orbit as p. QED.

**Properness (proved by hand, H3).** For f = r_12^2 and for f = I = sum m_a |q_a|^2, K_f has empty
interior in M, so it has positive codimension.

*Proof.* K_f lies in {X f = 0}, that is {q_12 . v_12 = 0}, resp. {sum m_a q_a . v_a = 0}. Both are
linear in v. Fix positions q. The velocities with P = 0 and L = c form an affine space A_q of
dimension 3 (6 minus three independent linear conditions; independent when the q_a are not all equal).
Kinetic energy is positive definite, so {E = h} cut with A_q is an ellipsoid surface, a point, or
empty. The point case is the set v = argmin of T on A_q, of dimension 4 in M; so an open U in M has
points with a 2-dimensional fibre, and near such a point U contains an open piece of that ellipsoid.
If l(v) = 0 on U, an open piece of an ellipsoid lies in a plane, which is impossible, **unless l is
constant on A_q**, i.e. l is a combination of P_x, P_y and the spin functional. Suppose
q_12 . (v_1 - v_2) = alpha . sum m_a v_a + gamma sum m_a (J q_a) . v_a. The v_3 part gives
alpha = -gamma J q_3. The v_1 part gives q_12 = gamma m_1 J q_13, the v_2 part -q_12 = gamma m_2 J q_23.
If gamma = 0 then q_12 = 0, a collision. Otherwise q_12 is perpendicular to q_13 and to q_23, so
q_13 and q_23 are parallel; then q_12 = q_13 - q_23 is parallel to them and also perpendicular to
them, so q_12 = 0. Contradiction. For I: q_a = alpha + gamma J q_a for all a, and 1 - gamma J is
invertible, so all q_a are equal. Contradiction. QED. (The program checks rank 4 at one exact point.)

**Corollaries of C3\* (conditional, hand).**

- **(P) No partially rigid motions.** For every masses and every regular fibre with h < 0: no motion
  has a constant mutual distance. *Proof from C3\*:* K_{r_12^2} intersected with M is a proper
  invariant algebraic set, so by C3\* it lies in Fam. Section 4 shows a motion in Fam with a constant
  distance is an RE. A regular fibre has no RE. Relabel for the other pairs. QED.
- **(S) Saari, n = 3, plane** (constant I implies RE), on regular negative fibres: same argument with
  f = I; inside Fam, constant I gives constant scale; in the homographic row that is an RE, and
  collinear or isosceles motions with constant I would make I'' = 4E + 2U = 0 constant, so U
  constant; this case is not worked out here. (S) is quoted as known (Moeckel 2005); it is listed
  only as a consistency check.
- **(H) Homographic conjecture, n = 3** (constant U^2 I implies homographic), the same way with
  f = U^2 I, a polynomial in (q, rho). Quoted as known (FFOT 2015). Consistency check only.

**Why (P) matters.** Moeckel 2025 (abstract read) proves (P) for three **equal** masses, with
computer algebra (Groebner bases, Newton polygons). The summary of his introduction says the unequal
mass case could not be reduced. So, as far as I know, (P) is **open for unequal masses**, even
restricted to regular negative fibres. C3\* implies it. Since (P) only uses the rotation-invariant
set K_{r_12^2}, already C3\*-inv (section 5) implies it. **The thin case of class K therefore contains
an open problem of current research.** A proof of C3\* must in particular solve, uniformly in f, the
infinite family of rigidity problems "f constant along an orbit implies classical". Moeckel's method
does one f at a time.

## 4. Partially rigid motions inside the classical families (proved by hand, H4)

**Homographic.** q_a = z(t) c_a with fixed central configuration c. r_ab = |z| r_ab(c) constant gives
|z| constant. z solves a Kepler problem; a Kepler orbit of constant radius is circular and uniform.
That is a rigid rotation: an RE.

**Collinear** (positions and velocities on a line). WLOG x_1 < x_2, d = x_2 - x_1 constant, so
x_2'' = x_1''. Newton gives
d'' = -(m_1 + m_2)/d^2 + m_3 [sgn(x_3 - x_2)/(x_3 - x_2)^2 - sgn(x_3 - x_1)/(x_3 - x_1)^2].
If x_1 < x_3 < x_2 the bracket is negative, so d'' < 0: impossible. If x_3 > x_2, put s = x_3 - x_2;
the bracket is h(s) = 1/s^2 - 1/(d + s)^2, and h'(s) = -2/s^3 + 2/(d + s)^3 < 0, so d'' = 0 fixes s.
The case x_3 < x_1 is the mirror image. So all distances are constant. On a line with velocities along
it and P = 0, constant distances mean all bodies at rest; then the outermost body has a nonzero
acceleration towards the others. Contradiction. **No collinear partially rigid motion.**

**Mirror isosceles** (m_1 = m_2 = m, axis fixed). Axis frame: q_1 = (a, y_1), q_2 = (-a, y_1),
q_3 = (0, y_3), a > 0, h = y_1 - y_3, y_1 = m_3 h / M, y_3 = -2 m h / M, M = 2m + m_3. Leg
r = sqrt(a^2 + h^2), base 2a. Newton (checked exactly at a = 3, h = 4):
acc_1 = (-m/(4a^2) - m_3 a/r^3, -m_3 h/r^3), acc_3 = (0, 2 m h / r^3).
Energy: T = m a'^2 + (m m_3 / M) h'^2, U = m^2/(2a) + 2 m m_3 / r (checked exactly).

- Base constant: a'' = -m/(4a^2) - m_3 a / r^3 < 0. Impossible.
- Leg constant: put w = q_1 - q_3 = (a, h) = r (cos phi, sin phi), |phi| < pi/2. |w| constant gives
  0 = (|w|^2/2)'' = |w'|^2 + w . w''. With w'' = acc_1 - acc_3:
  r^2 phi'^2 = A(c) := m/(4 r c) + (m_3 c^2 + (m_3 + 2m) s^2)/r,  c = cos phi, s = sin phi.
  Energy: r^2 phi'^2 B(c) = h + U(c), B = m s^2 + (m m_3/M) c^2, U(c) = m^2/(2 r c) + 2 m m_3 / r.
  Eliminate phi'^2: G(c) := c (A B - h - U) = 0, with s^2 = 1 - c^2. G is a polynomial in c, and
  G(0) = (m/(4r)) m - m^2/(2r) = -m^2/(4r) != 0. So G has finitely many roots, c(t) is constant,
  phi is constant (continuous, finitely many values), phi' = 0, and then A(c) = 0. But A(c) > 0.
  Contradiction. **No isosceles partially rigid motion.** (When all three masses are equal, relabel.)

So inside Fam, a constant distance forces an RE. This closes the conditional corollary (P).

## 5. The rotation sweep (proved by hand, H5)

Fam and M are rotation invariant, and rotations commute with the flow.

**Lemma S.** Let Z in M be irreducible, algebraic, invariant, of dimension d, and not rotation
invariant. Let Z' be the Zariski closure of SO(2) . Z. Then Z' is irreducible, invariant, rotation
invariant, and dim Z' = d + 1.

*Proof.* SO(2) x Z is irreducible and Z' is the closure of its image (H8), so Z' is irreducible.
SO(2) . Z is invariant (R_theta phi_t = phi_t R_theta), so Z' is invariant by step Z. It is rotation
invariant because each R_theta is a polynomial automorphism. dim Z' <= d + 1. If dim Z' = d, then Z is
a closed subvariety of the irreducible Z' of the same dimension, so Z = Z' (H8), and Z is rotation
invariant. Contradiction. QED.

**Split.** Define
- **C3\*-inv:** every rotation-invariant Z as in C3\* (dim <= 5) lies in Fam.
- **C3-rot:** every invariant irreducible hypersurface (dim 5) of M is rotation invariant.

**Proposition.** C3\* holds iff C3\*-inv and C3-rot hold.
*Proof.* (=>) C3\*-inv is a special case. A hypersurface lies in Fam only if dim <= 4, so C3\* gives
no invariant hypersurface, and C3-rot holds vacuously. (<=) Let Z be as in C3\*. If Z is rotation
invariant, use C3\*-inv. If not, by C3-rot dim Z <= 4, so Z' of Lemma S has dim <= 5, is rotation
invariant, and contains Z; C3\*-inv puts Z' in Fam. QED.

So C3\*-inv is the classification of invariant subvarieties of the **reduced** 5-dimensional
fibre N (images in N of Fam: dimensions 3, 3, 1; so no invariant hypersurface of N either).
(P) of section 3 lives entirely in C3\*-inv.

**C3-rot as a cohomological statement.** On M, e^{i phi} = (q_12x + i q_12y) rho_12 is algebraic, and
phi' = Omega := rho_12^2 (q_12 x v_12), a rotation-invariant polynomial, so a function on N.

**Proposition.** C3-rot fails iff there are an open set V of N, an integer k >= 1 and a semialgebraic
u : V -> S^1 with X_N u = -i k Omega u (equivalently, locally, u = e^{i psi} with X_N psi = -k Omega).

*Proof.* (<=) s = e^{i k phi} u is semialgebraic on the preimage of V, s(phi_t p) is constant
(X s = i k Omega s - i k Omega s = 0), and s(R_alpha p) = e^{i k alpha} s(p). A level set {s = 1}
is a semialgebraic invariant hypersurface of an open set, not rotation invariant; its Zariski closure
is invariant (step Z, local form) and not rotation invariant. (=>) Let Z be an invariant hypersurface,
not rotation invariant. By Lemma S, SO(2) . Z has dimension 6, so it contains an open set U, which we
take rotation invariant (its interior is). Let B = {p : SO(2) p in Z}, a rotation-invariant closed
subset of Z of dimension <= 4 (B != Z). For p in U \ B the set W_p = {theta : R_{-theta} p in Z} is
a nonempty proper algebraic subset of the circle, hence finite. W_{phi_t p} = W_p (Z invariant both
ways), and W_{R_alpha p} = W_p + alpha. Then s(p) = product over W_p of e^{i theta} is invariant,
semialgebraic, and shifts by e^{i k alpha}, k = #W_p >= 1 (constant on an open dense subset where s is
continuous, H8). Put u = s e^{-i k phi}, rotation invariant, so a function on N. QED.

**Sanity check, the Kepler problem.** For two bodies the Laplace-Runge-Lenz vector A is polynomial and
conserved, and its angle shifts under rotation. So {A_y = 0} is an invariant, non-rotation-invariant
hypersurface of a Kepler fibre: the analogue of C3-rot is **false** for Kepler. C3-rot is exactly the
statement that the three-body fibre has no "Runge-Lenz angle", even an algebraic multivalued one on
one fibre. Bruns' theorem (quoted in C2, not read) excludes algebraic integrals on the whole phase
space, not on one fibre (C2, section 6). So C3-rot is not a consequence of Bruns.

## 6. Lemma RR and the limits of dynamics (proved by hand, H6)

Call p **rotationally recurrent** if its forward orbit is complete and R_alpha p lies in the closure
of the forward orbit of p for some alpha with alpha/(2 pi) irrational. (Points of an invariant torus
on which the flow, rotation included, is minimal; points of relative periodic orbits with irrational
rotation angle.)

**Lemma RR.** Let Z in M be closed and forward invariant, and p rotationally recurrent. Then the
circle SO(2) p is either inside Z or disjoint from Z.

*Proof.* Let C = {theta : R_{-theta} p in Z}, closed. If theta is in C and phi_{t_n} p -> R_alpha p,
then R_{-theta} phi_{t_n} p = phi_{t_n} R_{-theta} p is in Z, and its limit R_{-theta} R_alpha p is in
Z. So theta - alpha is in C: C - alpha is in C. If C is not empty it contains
{theta_0 - n alpha : n >= 0}, which is dense, so C is the whole circle. QED.

**Consequence.** For Z invariant, irreducible and not rotation invariant, every rotationally recurrent
point of SO(2) . Z lies in B = intersection of the R_theta Z, a rotation-invariant invariant variety
of smaller dimension. So: **C3-rot holds if rotationally recurrent points are dense in M.** Near a
linearly stable Lagrange RE, KAM theory (quoted, not read) would give a positive-measure set of such
points, so a counterexample Z to C3-rot would have SO(2) . Z meeting that set in measure zero. That is
a constraint, not a contradiction: a full-dimensional semialgebraic set may avoid a region.

**Dynamics alone cannot prove C3-rot.** On the open set of states where one body escapes
hyperbolically from a binary (Chazy, not read), the asymptotic direction of escape is a continuous
first integral that shifts under rotation. So the **continuous** version of C3-rot is false. Any proof
must use that Z is algebraic. (This remark is not used anywhere.)

## 7. The curve case

An invariant algebraic curve in M is a finite union of orbits (there are no equilibria). By Lemma S
its sweep is a rotation-invariant surface, so the curve case is part of C3\*-inv. Example of what
C3\* asserts: the figure-eight (equal masses, L = 0, existence quoted, not read) is not in Fam, so
C3\* implies its orbit is not semialgebraic in (q, v, rho). Whether even the position curve of the
eight is algebraic is listed as open in a RIMS note, with numerics of Simo against degrees 4, 6, 8
(search snippets only, quoted). So the curve case alone contains a known open transcendence question
(in a weaker form: algebraic trace is weaker than algebraic orbit, so C3\* asks for less than
"the eight is transcendental").

## 8. Fixed sets of finite symmetries (kept, hand, H7)

For m_1 = m_2, an order-two isometry S fixing the centre, composed with the swap of bodies 1 and 2:
reflection in a line gives mirror isosceles; point reflection gives x_3 = 0, x_1 = -x_2, which is the
Euler homographic family (inside a homographic motion of the collinear central configuration with
body 3 in the middle). For three equal masses the 3-cycle with rotation by 2 pi / 3 gives the
Lagrange homographic family. So every fixed set of a finite symmetry is in Fam. An exotic invariant
set cannot come from a finite symmetry.

## 9. What is left: precise smaller statements

- **C3-a (proved, hand).** Step Z.
- **C3-b (proved).** Energy-only reading false; planar states in space are a second counterexample.
- **C3-c (proved, hand).** Finite-symmetry fixed sets are in Fam.
- **C3-g (proved, hand, new).** Lemma K and properness: C3\* implies (P) for all masses (with
  section 4). With f = I and f = U^2 I it reduces (S) and (H) to their collinear and isosceles
  cases, which are not worked out here. So C3\* is at least as hard as Moeckel's open unequal-mass
  problem.
- **C3-h (proved, hand, new).** C3\* iff C3\*-inv and C3-rot (Lemma S). C3-rot iff no semialgebraic
  solution u of X_N u = -i k Omega u on an open set of N.
- **C3-i (proved, hand, new).** Lemma RR; C3-rot holds if rotationally recurrent points are dense;
  the continuous version of C3-rot is false.
- **C3\*-inv (open).** Rotation-invariant invariant subvarieties of M lie in Fam. First concrete
  target inside it: (P) for unequal masses on regular negative fibres.
- **C3-rot (open).** No algebraic "Runge-Lenz angle" on one fibre.

Old pieces C3-d (hypersurfaces) and C3-f (codim >= 2) are now: C3-d = C3-rot plus the hypersurface
part of C3\*-inv; C3-f is all of codim >= 2 in C3\*-inv (there is no invariant hypersurface to sit in,
if C3\* is true). Old C3-e (curves) is inside C3\*-inv (section 7).

**For strategy C.** The thin case of class K is not closed and cannot be closed cheaply: it contains
(P). The impossibility theorem of strategy C should be stated relative to C3\*-inv and C3-rot, or the
class K should be restricted to certificates whose invariant core is open in the fibre (the fat case,
handled by C2 and C4). The first attempt's point stands: omega-limit sets of generic bounded orbits
(KAM tori) are analytic and in general not semialgebraic, so class K already excludes them.

## 10. Checks and sorries

`uv run chemlean ...C3....chem.py`: runs, prints
`fibre dim 6, reduced 5; classical families in the fibre: [4, 4, 2]`, ends "not finished
(12 theorems; resting 5 on sorry)". `--sorries` lists three gaps:
`real_algebraic_dimension_facts` (H8, BCR not read), `C3_inv_rotation_invariant_part` (open),
`C3_rot_no_shifting_algebraic_integral` (open). They feed `C3_star` and its corollary (P). The exact
checks: level dimensions, exact ranks of the collinear and isosceles fixed spaces, rank 4 of the
functionals at one point, the isosceles force and energy formulas at one Pythagorean point, G(0) on a
grid, and monotonicity of h on a grid. The grid checks are samples, not proofs; the proofs are the hand
arguments above. No float is used. The full test suite and ruff were not run. Nothing was committed;
no other file was edited.
