# c4-t3-s1-l3: what Herman forces on the varieties of a BV scheme

Serves core problem c4-t3 (T3), strategy S1 (Herman reduction), lemma 3. Second pass.
Program: [c4-t3-s1-l3-herman-forces-proper-varieties.chem.py](c4-t3-s1-l3-herman-forces-proper-varieties.chem.py)
(`uv run chemlean FILE` passes with no false claim. `--sorries`: 17 theorems, 6 rest on a sorry, 2 on
assumptions (`given`). Section 9 lists the sorries.)

## Status

**reduced.** As posed, the lemma is ill posed (section 0): its conclusion contradicts its own
hypothesis, and "proper" is the wrong dividing line. The corrected lemma (Theorem 2) is proved by
hand, conditional on two named joins (J1, J2'). This pass adds four things to the first pass:

1. **A weaker return hypothesis.** Theorem 1 no longer needs a floor "gap >= d for all time". It needs
   only `liminf_t (size + 1/gap) < infinity`: the orbit comes back again and again to one compact set
   free of collisions. This turns the old open item "floor for O" into the smaller join J2'.
2. **The measure is finite on every planar level except the Euler ones.** This was the old sorry IM-fin.
   For the planar problem, at every level (E < 0, c) of the integrals, the fibre measure of
   K(R, d) is finite. Regular levels follow by compactness. The level c = 0 is always regular.
   The Lagrange critical levels follow from an exact check: the Lagrange relative equilibrium is
   non-degenerate for **all** positive masses (determinant 9 m12 m13 m23) plus a scaling lemma.
   Only the Euler critical levels are left (sorry), and the spatial problem (sorry).
3. **Critical levels are not empty of rational starts.** There is an exact rational start on the
   equal-mass Lagrange critical level, E c^2 = -9/2 (program, item 5). So item 2 is needed and not
   a formality.
4. **The floor can not be dropped by the obvious time change.** With ds = sqrt(U) dt the size has a
   bounded rate, but the weighted fibre measure diverges (log) at binary collisions on the level of
   all integrals (Remark 3). So kind O without a return to a collision-free compact set stays open.

What stays as in the first pass: no semidecision obstruction is obtained; existence of a rational
start with V_x = M_full is not shown; Herman on M_full is a reduced-level statement, not the quoted
energy-level question; kind P is untouched by Herman.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J1 (INT).** T2 Theorem 5(b), read as a statement and not re-audited: if a certificate (t, Y, V0)
  accepts x with answer a, Y is a full box and Phi_t(x) lies in int Y, then x has a neighbourhood
  N, open in V0, inside the answer set A_a. Sorry `the_witness_gives_an_open_part_of_the_kind`.
* **J2' (RET).** Every state of the B or O answer set of a witness satisfies
  `liminf_{t -> infinity} (size + 1/gap)(Phi_t y) < infinity`. For B with a floor this is immediate.
  For O it is what is needed (Remark 3 shows why). Sorry `the_answer_set_returns_to_a_collision_free_compact`.
* **J3 (Leray).** The Leray form of the integrals is invariant (section 2, three lines, by hand).
* **J4 (speed).** On gap >= d', U <= s/d' with s = m1 m2 + m1 m3 + m2 m3, and m_i |v_i|^2 <= 2 U
  (program, item 7). So all speeds are at most c0(d') = sqrt(2 s / (d' m_min)). Hand for the first
  half.
* **J5.** Q_P and Q_T on the level of all integrals, as read in L5' section 0(b). Quoted there, not
  read by me. Used only for kind P (section 5).
* **J6.** Kinds B, P, O as in t2 J7 and c4-t3-s1-l1, l2 (read).
* **J7 (amended potential).** On {J = c} of the planar problem, H = K_h + V_c with
  V_c = -U + c^2/(2I). A four-line proof by hand is in section 2(c).
* **J8 (Morse lemma with a slice).** Standard calculus, used from memory: near a non-degenerate
  critical point a smooth function is a quadratic form after a change of coordinates. Not a
  source anything delicate rests on.

| Source | Status |
| --- | --- |
| c4-t3-s1-l1, l2 (bounded / oscillatory interior is non-wandering) | read in the first pass. Theorem 1 re-proves their step in relative form with one counting argument and no Baire step. |
| t2-finite-checkability-of-witnesses, Theorems 5, 7, 8, 9 | read as statements. |
| r2-g9-t3-rational-points-on-thin-sets, Theorem A | read. |
| r2-g9-t3-parabolic-witness-L5prime, section 0 and Theorem 1 | read. Section 0(b) fixes M_full. |
| Herman, ICM 1998, the question on non-wandering sets | **quoted** from c4-t3-s1-l1, l2. **Not read.** Nothing rests on it beyond the name. |
| Non-degeneracy of Euler relative equilibria (e.g. Moeckel's notes on central configurations) | **not read, recalled only.** Kept as a sorry. Nothing rests on it. |
| Lagrange non-degeneracy | **not taken from a source.** Proved here by an exact determinant. |
| Bruns 1887 | named only, not read. One remark (section 6). |

No float run is used. The rational start of item 3 was found by an exact search over fractions (a
scratch script, not kept). The program checks the start itself, exactly.

## 0. Faults of the statement, and the corrected one

**F1. It contradicts itself.** "Assume Herman(V) for every V in 𝒱. Then every accepted x lies in a
member on which Herman fails." If Herman holds on every member, none fails. Read literally the
conclusion is "no x is accepted". Read as "if Herman fails somewhere", it is the dichotomy of
Theorem 2. I take the dichotomy.

**F2. "Proper" is the wrong dividing line.** The recursion "accepted only through a proper member,
and recursively so" needs, on each proper member, Herman **and** an invariant measure positive on
open sets. A proper symplectic member has one and is excluded exactly as M_full is. A member without
one is not excluded (section 4 toy). So the division is "carries IM" against "carries no IM".

**F3. Zariski-dense in which M.** In the energy level M^E the angular momentum is a polynomial first
integral (program, item 3), so V_x lies in {J = J(x)} and "V_x = M^E" never happens. M must be the
level M_full of all classical integrals (L5' 0(b)). Herman on M_full is Herman for the reduced system.
It is not the quoted energy-level question: an open set of M_full is a null set of M^E.

**F4. Interior.** T2 Theorem 5(b) needs Phi_t(x) in int Y. Acceptance at the boundary of Y is not
covered.

**F5. Kind P.** P-orbits wander. Herman says nothing about them. P is excluded only by Q_P and Q_T in
M_full and its invariant hypersurfaces (t2 Theorems 7, 8).

**Corrected lemma, in one line.** A certificate of kind B or O with an open part in V0, under J1 and
J2', forces Herman(V0) to fail whenever V0 carries IM. So if Herman holds on every member that carries
IM, a start is accepted only through members that carry no IM.

## 1. Setting

Planar or spatial three bodies, G = 1, masses positive, E < 0 rational, centre of mass at rest at 0,
lifted coordinates of t2 (J1 there). Phi_t is the partial flow. size = largest mutual distance,
gap = smallest. For R, d > 0, K(R, d) = {gap >= d, size <= R} on the level; it is compact. Put

    Ret = { y : Phi_t(y) exists for all t >= 0, and liminf_t (size + 1/gap)(Phi_t y) < infinity }.

Ret contains every bounded orbit with a floor (B_d) and every oscillatory orbit with a floor (O_d).
M_full = common level of energy, momentum, centre of mass and angular momentum. 𝒱 = the real algebraic
invariant sets a scheme may name, each defined over Q, each closed.

**Herman(V).** Omega(V), the non-wandering set of the flow restricted to V, has empty interior in V.

**IM(V).** V has an invariant, relatively open, dense subset V° that is a smooth manifold with a
smooth positive density mu_V kept by the flow, and **IM-fin**: mu_V(K(R, d) ∩ V°) < infinity for all
R, d > 0.

## 2. The measure on the planar integral level

(a) **Invariance (J3).** On the 8-dimensional phase space (centre of mass removed) the Liouville
volume L is kept. At a point where dH and dJ are independent, the Leray form omega = L / (dH ^ dJ)
restricted to {H = E, J = c} is a smooth positive volume. L_X L = 0 and L_X dH = L_X dJ = 0 give
dH ^ dJ ^ L_X omega = 0, so L_X omega = 0 on the level.

(b) **Where the level is singular.** Claim: dJ is never 0 on the collision-free set with centre of mass
0. Take the direction delta with delta q = 0, delta p_i = m_i q_i^perp. It keeps total momentum 0, as
sum m_i q_i^perp = (sum m_i q_i)^perp = 0. And dJ(delta) = sum q_i x m_i q_i^perp = I > 0. So
dH ^ dJ = 0 only where dH = lambda dJ, that is where X_H = lambda X_J: the motion is a rigid rotation
at rate lambda, a relative equilibrium (RE). lambda = 0 would be an equilibrium, and there is none, as
q . grad U = -U != 0. For an RE, c = I lambda != 0. Hence:

* **the level c = 0 is regular,** at every E;
* the singular levels are the RE levels E c^2 = -kappa_k, one for each class of central configuration
  (by scaling, E c^2 is constant along each class).

(c) **Lagrange levels (J7 and exact checks).** For the equilateral class, kappa = s^3/(2M) with
s = m1 m2 + m1 m3 + m2 m3, M = m1 + m2 + m3 (program, item 4). Rational for rational masses.

J7, by hand. Fix a configuration q. Split each velocity into a part along the rotation of q and a
part orthogonal to it in the kinetic metric: v = v_h + w (rotation). Then J = I w, so on {J = c}
the kinetic energy is K_h + c^2/(2I). So H = K_h(q, p_h) + V_c(q), with V_c = -U + c^2/(2I), and H is
rotation invariant. Near a non-collinear configuration the three side lengths r_a are coordinates on
configurations modulo rotation. On the slice, the critical points of H are p_h = 0, grad V_c = 0.
There the Hessian is block diagonal: the K_h block is the (positive definite) kinetic metric; the
mixed block vanishes, as d_q K_h is quadratic in p_h.

Exact (program, item 6). With m_a = m_i m_j for the pair a, I = sum m_a r_a^2 / M:
grad V_c = 0 at r = (1, 1, 1) when c^2 = s^2/M, and the Hessian of V_c there is
`-3 diag(m_a) + (4/s) m m^T`, with determinant `9 m12 m13 m23 > 0`. (By the determinant lemma:
(-3)^3 prod m_a (1 - (4/(3s)) sum m_a) = 9 prod m_a, as sum m_a = s.) Eigenvalues for equal masses:
+1 once, -3 twice. So the RE circle is a non-degenerate (Morse–Bott) critical set of H on {J = c},
with transverse rank 6 = 3 (momenta) + 3 (shape and size).

**Scaling lemma (J8, hand).** Let Q be a non-degenerate quadratic form on R^n, n >= 3. Then
`integral_{|y| < rho} delta(Q(y)) dy = C rho^(n-2)` with C finite. Proof: Q(rho u) = rho^2 Q(u)
(program checks the homogeneity), so the integral is rho^(n-2) times its value at rho = 1; in polar form
that value is integral_0^1 t^(n-3) dt times the Leray measure of {Q = 0} on the unit sphere, which is
finite because 0 is a regular value of Q on the sphere (the critical values of Q on the sphere are the
eigenvalues, none 0). For n = 2 and Q = xy the integral is infinite (log); that is why n matters.

Near the RE circle take coordinates (theta, y), theta along the circle and y in R^6 on a slice. H
does not depend on theta, and by the Morse lemma H - E_crit = Q(y) after a change of y with bounded
Jacobian. The density of L restricted to {J = c} is smooth. So the fibre measure of a tube around the
circle is at most a constant times 2 pi times the integral of the lemma with n = 6: finite.

(d) **Conclusion (planar).** IM-fin holds on M_full at every rational (E < 0, c):

* at regular levels, because K(R, d) ∩ M_full is compact and the Leray density is continuous there;
* at Lagrange levels, by (c) and a finite cover of the compact set by regular pieces and tubes
  (if, for special masses, kappa_Euler = kappa_Lagrange, the Euler circles on that level fall
  under the next item);
* at Euler levels **only if** the Euler RE are non-degenerate (sorry
  `euler_relative_equilibria_are_non_degenerate`). An Euler level holds a rational start only if
  kappa_Euler(m) is rational, which needs special masses; I did not decide when that happens.

The spatial problem is not done (sorry `the_spatial_integral_level_has_finite_fibre_measure`): the
vector J is singular on rectilinear motions at c = 0, and that set is large.

(e) **The critical case is not empty.** Equal masses: kappa = 9/2. The start with positions
(-1, -4/3), (2, -4/3), (-1, 8/3) (sides 3, 4, 5, centroid 0) and velocities
(7133/16060, -2171/9636), (3921/16060, 5371/12045), (-5527/8030, -3543/16060) (total momentum 0)
has E = -121/450, c = 45/11, E c^2 = -9/2 (program, item 5, exact). It lies on the Lagrange critical
level. Whether its V_x is M_full is not decided.

## 3. Relative recurrence

**Counting (F-3).** Let f be an injective partial map and W a set with f^k(W) ∩ W empty for all
k > T0. Then each y lies in at most T0 + 1 of the sets f^n(W), n >= 0. Proof: y in f^n W and f^m W,
n < m, gives f^n a = f^m b with a, b in W, so a = f^(m-n) b and m - n <= T0. Exhaustive check on 4
points (program, item 1).

**Theorem 1.** Let V in 𝒱 carry IM. Let W0 be open in V, inside V°, and inside Ret. Then W0 lies in
Omega(V). So Herman(V) fails if Ret has an open part in V°.

Proof. Let x in W0 be wandering in V: a neighbourhood W of x, inside W0, and T0 with
Phi_t(W) ∩ W empty for t > T0. For w in W put R(w), d(w) with
liminf (size + 1/gap) < R + 1/d; the sets A_{R,k} = {w in W : size <= R and gap >= 1/k at
arbitrarily late times} cover W (R, k in N). mu_V(W) > 0, so mu_V(A_{R,k}) > 0 for some R, k. Put
d = 1/k.

Speed: on K(R + 1, d/2) all speeds are at most c0 = c0(d/2) (J4). So size and gap move at rate at
most 2 c0 there. Put tau = min(1, d/2) / (2 c0) and S = Phi_tau. If Phi_t(w) is in K(R, d), then
Phi_s(w) is in K(R + 1, d/2) for all s in [t, t + tau], and that window holds a time n tau. So for w
in A_{R,k}, S^n(w) lies in K' = K(R + 1, d/2) ∩ V° for infinitely many n.

S^k(W) ∩ W is empty for k tau > T0. By the counting step, each y lies in at most T0/tau + 1 of the
S^n(W). S keeps mu_V. So

    integral over W of #{n : S^n w in K'} d mu_V = sum_n mu_V(S^n W ∩ K') <= (T0/tau + 1) mu_V(K') < infinity

by IM-fin. Hence the count is finite almost everywhere on W, against mu_V(A_{R,k}) > 0. So x is
non-wandering. []

What is new against the first pass: no floor "gap >= d for all t". The orbit may pass near
collisions as often as it likes, as long as it also comes back to some K(R, d) again and again.

**Remark 3 (the floor can not simply be dropped).** Without any return to a collision-free compact,
the natural move is the time change ds = sqrt(U) dt. Then |d size / ds| <= 2 sqrt(2 / m_min) is
bounded (J4), and the new flow keeps sqrt(U) mu. But on M_full (planar) near a binary collision at
distance r, the fibre density behaves as r^(-1/2) (area r dr, 1/r from delta(J), r^(-1/2) from the
disc of the third body's momentum), so with the weight r^(-1/2) it is r^(-1): log divergent. On M^E
alone the same weight is fine (r^(-1/2)). Exponents in the program (item 7). This is a hand estimate
with the constants not tracked. It shows that J2' is a real input, not a technicality.

## 4. Why IM can not be dropped

H = pq on R^2: q' = q, p' = -p. The line V = {q = 0} is a real algebraic invariant variety. On it the
flow is p -> p e^(-t). The arc (1, 2) is bounded and never returns (exact, with the halving map, for
n <= 200, program item 2). Omega(V) = {0}. So Herman(V) holds and V has an open bounded arc. The
restricted flow contracts and has no invariant measure positive on opens. A toy outside the three-body
problem: it shows that F2 is a real gap, not that such a variety exists in the three-body level.

## 5. The corrected lemma and the corollaries

**Theorem 2.** Let (t, Y, V0) be a certificate with V0 in 𝒱, IM(V0), answer a in {B, O}, and
int Y ∩ V0° non-empty.

(a) N' = Phi_t^{-1}(int Y ∩ V0°) is open in V0, inside A_a (J1) and inside Ret (J2'). If non-empty,
N' lies in Omega(V0) (Theorem 1), so Herman(V0) fails.
(b) So if Herman(V0) and IM(V0), no such certificate accepts any start; in particular no x with
Phi_t(x) in int Y.
(c) If Herman holds on every member of 𝒱 that carries IM, every start accepted with kind B or O
through an open part is accepted through a member without IM. []

**Theorem 3 (Zariski-dense starts).** Planar problem. Let x be rational with V_x = M_full (L5'
Theorem 1), at a level that is not an Euler critical level (or assume the Euler sorry). Assume
Herman(M_full) at that level. Then no BV witness with Phi_t(x) in int Y accepts x with kind B or O
(under J1, J2'). With Q_P and Q_T (J5), none accepts x with kind P either.

Proof. Every invariant real algebraic set through x contains V_x (L5' Theorem 1(c)), so the witness
variety is M_full. IM(M_full) holds by section 2(d). Theorem 2(b) excludes B and O. For P, t2 Theorem 8
in M_full gives A_P empty interior, while J1 gives an open neighbourhood. []

Compared with the first pass, IM(M_full) is no longer a hypothesis in the planar problem; it is
proved, except at Euler levels.

**Corollary 4 (hardness with open targets).** A reduction to T3 whose targets are non-empty open
subsets of M_full (planar, non-Euler level) inside Ret with kind B or O contradicts Herman(M_full) at
that level. Targets that are thin (Cantor-like, no interior) are not touched.

## 6. Which members carry IM

(a) M_full, planar: section 2. (b) A regular level of further invariant polynomials inside a member
with IM: the same Leray argument; IM-fin then needs its own critical analysis. (c) Fixed sets of a
symplectic symmetry (isosceles, collinear with equal masses): the restricted symplectic volume; by
hand, not checked. (d) A periodic orbit that is a real algebraic curve carries dt, but then
Omega = V and Herman(V) is **false**; so "Herman on all of 𝒱" fails for a scheme that names one. (e) A
V_x of none of these kinds: no claim (S1-L2, open). Bruns (not read) is about integrals, not about
which invariant varieties exist.

## 7. What is left, as precise statements

1. **J1.** T2 Theorem 5(b) as stated (read, not re-audited), and acceptance at the boundary of Y,
   which is not covered.
2. **J2'.** For kind O: every state of the O answer set has liminf (size + 1/gap) < infinity. For
   kind B with a floor this is given. Without J2', Remark 3 shows the obvious repair fails.
3. **Euler levels.** Non-degeneracy of the Euler relative equilibria for the given masses, and
   whether kappa_Euler(m) is ever rational.
4. **Spatial IM-fin.** The singular set of the vector J at c = 0 (rectilinear motions), and RE levels.
5. **Reduced Herman.** Herman(M_full) at each rational level. Not the quoted energy-level question;
   neither implication between the two is proved.
6. **Existence.** A rational start of kind B, O or P with V_x = M_full. Not shown, not excluded.
   Theorem 3 is empty if none exists. The rational start of section 2(e) is a candidate place to look
   (a critical level), but nothing about its V_x or kind is known.
7. **IM for proper V_x** (S1-L2) and kind P in codimension >= 2 (L5'): untouched.

## 8. What this does to S1, S3 and S3'

* They are **not** replaced by a named conjecture. They are reduced to "reduced Herman" through a true
  one-way link: an accepted rational start of kind B or O with V_x = M_full (planar, non-Euler level)
  makes Herman(M_full) fail. The measure hypothesis of the first pass is now discharged at those levels.
* The posed "every accepted x lies in a proper variety" does not follow. What follows is "in a member
  without IM, or one where Herman fails".
* No semidecision obstruction for T3 is obtained.

## 9. Sorries

`--sorries` on the program lists six theorems resting on a sorry:

1. `the_witness_gives_an_open_part_of_the_kind` (J1).
2. `the_answer_set_returns_to_a_collision_free_compact` (J2').
3. `euler_relative_equilibria_are_non_degenerate` (section 2(d)).
4. `the_spatial_integral_level_has_finite_fibre_measure` (section 2(d); not used by the chain, listed
   so the spatial gap is visible).
5. `finite_fibre_measure_on_planar_levels` (waits on 3).
6. `the_corrected_lemma` (waits on 1, 2, 3).

Two theorems rest on assumptions (`given`, the sign E < 0). The exact checks (items 1 to 7 of the
program docstring) pass. `general_theorem.chem.py --sorries` was not run: this leaf edits no other file.
