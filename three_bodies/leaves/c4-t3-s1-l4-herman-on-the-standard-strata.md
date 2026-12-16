# c4-t3-s1-l4: Herman's question on the standard invariant strata

Core c4-t3, strategy S1, lemma l4. Status: **proved-conditional, with the statement corrected.** Adversarial check: table cells that
claimed P and O points on the planar and spatial levels were unsupported and are now marked "not shown".
Every step of Theorems 1 to 5 is shown by hand. The conditions are the named joins below.
The two open entries (planar level, spatial level) are open, and are not decided here.
Program: `c4-t3-s1-l4-herman-on-the-standard-strata.totum.py`. It checks the arithmetic at exact
rational states. It does not prove the general identities. `--sorries` lists 7 named sorries.

## Joins made by reading, and sources

Joins that no program checks:

- **J1.** Continuation of ODE solutions while gaps stay bounded below. On a line, two bodies
  cannot swap order without a collision. Textbook.
- **J2.** "Hit". I read the repo's hit distance as a positive number. A collision sends a gap to
  0, so it is a hit for every such distance. I did not re-read the repo's definition.
- **J3.** Homographic invariance (a start with central configuration data stays homographic).
  Wintner, Moeckel. Recalled, **not read**. Used only for the homographic row (section 6).
- **J4.** Poincare recurrence turns "compact forward-invariant set with interior" into "interior
  in the non-wandering set". Proved in `c2-m1-c1-certifying-set-with-interior-is-nonwandering.md`
  (sections 5 to 6, read). Not re-run.
- **J5.** The status of Herman's question (open) is the status the sources say. I proved nothing
  about the planar or spatial level.
- **J6.** The Kepler problem, for the central and homographic rows. Textbook.
- **J7.** My definition of `Q_fl(S)` below. It is not Herman's wording.

| Source | Status |
| --- | --- |
| Herman, ICM 1998, Doc. Math. Extra Vol. II, 797-808, section 7 | **read in part.** Sections 7.1 to 7.3 and the next two paragraphs, verbatim, as returned by a search tool (the imj-prg.fr and EMIS copies). I did not open the PDF. Sections 1 to 6 not read. |
| Birkhoff, *Dynamical Systems*, p. 290 | **named by Herman, not read.** Herman says Birkhoff "only considers the case n = 3 and the angular momentum nonzero". Whether that is the planar problem I do not know. |
| Clarke, Fejoz, Guardia, Publ. IHES 2024 (doi 10.1007/s10240-024-00151-z) | **quoted** (search extract). It repeats Herman's question and says it is "wide open". Nothing rests on it beyond that word. |
| Guardia, Paradela, Seara, Ann. ENS (2025) | **quoted** (abstract extract). It says Arnold 1963 (planar) and Fejoz 2004 (spatial) give positive-measure sets of quasi-periodic motions. Not used in a proof. |
| Gorodetski, Kaloshin (Sitnikov) | not searched again, not used. |
| `c2-m1-c2-two-dimensional-invariant-subsystems.md` sections 0 to 5 | **read.** The list of fixed spaces and the pair-gap concavity for the isosceles families. |
| `r2-g9-t3-hardness-or-collapse.md` section 1 | **read** for the definition of X. |
| Alekseev, Chazy, Wintner, Moeckel | **not read.** Named only. |

No float is used. Constants are exact fractions. G = 1 in this file; the repo's G is a rational
factor and scales every statement below.

## 0. Verdict

1. **Collinear (fixed line): X does not meet it.** Any masses. Theorem 1. Your guess is right, and
   the proof is clean: the outer gap is strictly concave.
2. **The same holds for the mirror isosceles families,** planar (ii) and pair-axis (iv) (Theorem 2).
   `c2-m1-c2` only showed "the pair hits or escapes". With E < 0 it hits, always.
3. **Spatial (Sitnikov-type) isosceles (iii) does have an open set of bounded orbits with a gap
   floor,** open inside the stratum's energy level (Theorem 4). It has an explicit rational
   example in X. Herman's question, in the form l3 needs, is **false on this stratum**.
4. **The central stratum and the homographic strata are integrable** (Kepler). Herman fails there,
   trivially. They meet X (Theorem 5).
5. **Planar level and spatial level: open.** The spatial one is Herman's question. The planar one
   is a neighbouring question that Herman did not ask.
6. **Correction to the task.** l3 must not use "Herman on the level" for the strata. Herman's
   question is for the full spatial level. A stratum is a set of measure zero in it, so
   `Q_fl(S)` for a stratum S is a different statement and does not follow from Herman. Section 7.

## 1. Definitions

`X`: rational masses, positions, velocities; E < 0; no hit; no escape with positive limit speed
(`r2-g9-t3-hardness-or-collapse`, section 1). A stratum `S` is an invariant symplectic
submanifold or variety of the 3-body phase space defined over Q. `S_E` is `S` cut by `H = E`.

For `d, R > 0` let `F_{d,R}(S_E)` be the set of points of `S_E` whose forward orbit exists for all
time, keeps all three gaps >= d and keeps the diameter <= R. It is compact and forward invariant.

**`Q_fl(S, E)` (J7):** for all d, R, the set `F_{d,R}(S_E)` has empty interior in `S_E`.

Link to Herman. Herman's question, `Q(S)`: the non-wandering set of the reparametrised flow has
empty interior in `S_E`. By J4 (with the time change of `c2-m1-c1`, section 6), the interior of
`F_{d,R}` lies in the non-wandering set. So **`Q(S)` implies `Q_fl(S)`**. `Q_fl` is the weaker
statement, and it is the one a BV argument uses (an open witness needs an open set of floored
orbits).

Herman's own `Q` is `Q(spatial level)`, the 3-body problem in space with the centre of mass fixed.
For N = 3 it is stated as a question about the nonwandering set being nowhere dense (section 7.3
of the paper).

## 2. Strata (from `c2-m1-c2`, with the reduced dimensions)

Reduced dimension counts degrees of freedom after the centre of mass and the rotations that
preserve the stratum.

| Stratum | Reduced dof | Notes |
| --- | --- | --- |
| spatial level | 4 | full problem, 12-dim phase space less centre of mass |
| planar level | 3 | angular momentum fixed |
| collinear, fixed line | 2 | any masses |
| planar mirror isosceles (ii), m_i = m_j | 2 | pair mirror in the line through k; L = 0 |
| pair-axis isosceles (iv), m_i = m_j | 2 | pair on an axis, k in the mirror plane |
| Sitnikov-type isosceles (iii), m_i = m_j | 2 | pair half-turn symmetric about a line l, k on l |
| central, planar or spatial | 1 | q_j = -q_i, q_k = 0 (m_i = m_j) |
| homographic (Lagrange; Euler) | 1 | fixed central-configuration shape |

"Planar isosceles" means (ii) together with the central family. The planar problem also contains
the collinear Euler *rotating* solutions. They are not in the fixed-line stratum.

## 3. Theorem 1: the collinear stratum does not meet X

**Theorem 1.** Any masses, any E < 0. Every collinear solution of the 3-body problem (all bodies
on one fixed line) has a collision at a finite time t >= 0. So its forward orbit has a hit, and
`Collinear cap X = empty`. Also `F_{d,R}(collinear) = empty`. Hence `Q_fl(collinear)` is true,
vacuously.

*Proof.* Suppose x(t) exists for all t >= 0 with no collision (J1, J2). The order of the bodies
cannot change. Call them 1, 2, 3 left to right. Put a = x2 - x1 > 0, b = x3 - x2 > 0,
c = a + b. Newton gives

    x1'' = G m2/a^2 + G m3/c^2,  x2'' = -G m1/a^2 + G m3/b^2,  x3'' = -G m2/b^2 - G m1/c^2.

Hence

    c''  = -G m2 (1/a^2 + 1/b^2) - G (m1 + m3)/c^2   <   0,   c'' <= -G (m1 + m3)/c^2,
    a''  = -G (m1 + m2)/a^2 + G m3 (1/b^2 - 1/c^2),
    b''  = -G (m2 + m3)/b^2 + G m1 (1/a^2 - 1/c^2).

(Program: `collinear_outer_gap_is_strictly_concave`, 300 exact random states.)

*Step 1: c' >= 0 for all t.* If c'(t1) < 0, concavity gives c(t) <= c(t1) + c'(t1)(t - t1) < 0
for large t. That contradicts c > 0. So c' >= 0 and c is non-decreasing.

*Step 2: c -> infinity.* If c <= L for all t, then c'' <= -G(m1 + m3)/L^2 < 0 and c' tends to
minus infinity. That contradicts Step 1. So c is unbounded, and it is non-decreasing, so
c(t) -> infinity.

*Step 3: one gap stays bounded.* T >= 0 gives U = E - T <= E, that is

    G (m1 m2/a + m2 m3/b + m1 m3/c) >= |E|.

Let K = 2G(m1 m2 + m2 m3)/|E|. For t so large that c > 2 G m1 m3/|E|, if both a > K and b > K
the left side is less than |E|/2 + |E|/2. So min(a, b) <= K for all t >= T1. The two closed sets
{a <= K} and {b <= K} are disjoint once c > 2K, and they cover [T1, infinity), which is
connected. So one of them is all of it. Say a <= K (the other case is the same with b'' ).

*Step 4: that gap hits 0.* Then b = c - a >= c - K -> infinity. In a'' the term
G m3 (1/b^2 - 1/c^2) <= G m3/b^2 -> 0. So for t >= T2, a'' <= -G(m1 + m2)/(2K^2) =: -gamma < 0.
Then a(t) <= a(T2) + a'(T2)(t - T2) - gamma (t - T2)^2/2 -> -infinity. That contradicts a > 0.

So some collision occurs. Where the solution ends, a gap tends to 0. QED (given J1, J2).

**What this changes for D.** On the collinear stratum every E < 0 start has a hit in finite time.
The kind is always "hit" (branch F2). B, P and O never occur there. A finite integration that
tracks the gaps stops.

**On the guess "binary collision breaks NOHIT(d)".** True, but the guess hid the real reason.
Nothing is needed about d. Every collinear E < 0 orbit collides. This is the 1-dimensional
version of: bodies on a line cannot avoid each other, and the outer pair always pulls inward.
This also corrects `c2-m1-c2`, section 5: there the collinear case needed `m_k < (4/3)(m_i + m_j)`.
The outer-gap argument above needs no mass condition.

## 4. Theorem 2: the mirror isosceles strata do not meet X

**Theorem 2.** Let m_i = m_j = m. Let i and j be mirror images across a line (planar case (ii)) or
a plane (pair-axis case (iv)) that contains k. Take E < 0. Then every orbit has a collision at a
finite time t >= 0. So `(ii) cap X = (iv) cap X = empty`, `F_{d,R} = empty`, and `Q_fl` is true on
both, vacuously.

*Proof.* Let rho = |q_i - q_j| and s = |q_i - q_k| = |q_j - q_k| (mirror, k in the mirror).
The vector q_i - q_j is along the mirror normal n. Every force on i has a component along n that
points to the mirror, so with rho > 0

    rho'' = -2 G m/rho^2 - G m_k rho/s^3  <=  -2 G m/rho^2  <  0.

(Program: `mirror_isosceles_pair_gap_is_strictly_concave`, three exact states.)
Suppose there is no collision. The argument of Theorem 1, Steps 1 and 2 gives rho' >= 0 and
rho -> infinity. Energy: U <= E < 0 means G(m^2/rho + 2 m m_k/s) >= |E|. With rho large, the first
term is below |E|/2, so s <= 4 G m m_k/|E| for large t. But the triangle inequality gives
rho <= 2s. So rho is bounded. Contradiction. QED.

The planar mirror family has L = 0 identically (the angular momenta of i and j cancel and k moves
on the axis). That is why no orbit can orbit and avoid collision. In (iv) the whole triangle turns
about n, but the pair has no spin about its own axis, so the pair gap equation is the same.

So the planar isosceles problem at E < 0 (mirror part) has **no** open set of bounded orbits
with a gap floor. It has no such orbit at all. The "central" planar isosceles family is separate
(section 6).

## 5. Theorem 4: the Sitnikov-type stratum has an open floored bounded set

(Numbering skips 3 on purpose: Theorem 3 of the task's plan is the Herman reduction of l3.)

Set up (iii): i and j at (+-r/2 cos phi, +-r/2 sin phi, h), k at (0, 0, w), equal masses m, third
mass m_k, centre of mass at 0, so w = -2 m h/m_k. Let rho = r be the pair gap, and
z = w - h the height of k above the pair midpoint. Let l = (m/2) rho^2 phi' be the axial angular
momentum. It is conserved. The reduced Hamiltonian is

    H = p_rho^2/m + l^2/(m rho^2) + p_z^2/(2 mu_z) - G m^2/rho - 2 G m m_k/s,
    s = sqrt(rho^2/4 + z^2),  mu_z = 2 m m_k/(m_k + 2m).

(Derived by hand from the kinetic energy: pair T = (m/4)(rho'^2 + rho^2 phi'^2) + m h'^2 and
T_k = m_k w'^2/2. G = 1 below. Not checked by program beyond the example.)

Let U(rho, z) = l^2/(m rho^2) - m^2/rho - 2 m m_k/s. Facts, all by calculus:

* At z = 0, U(rho, 0) = l^2/(m rho^2) - (m^2 + 4 m m_k)/rho.
* U(rho, z) >= U(rho, 0) (the term -2 m m_k/s increases with |z|).
* U_rho = 0 at rho0 = 2 l^2/(m^2 (m + 4 m_k)). There U_rhorho = m (m + 4 m_k)/rho0^3 > 0,
  U_zz = 16 m m_k/rho0^3 > 0, U_rhoz = 0 (even in z). So (rho0, 0) is a strict minimum of U.
* The minimum value is E_min(l) = -m (m + 4 m_k)/(2 rho0) < 0.

The point (rho0, z = 0, p = 0) with phi' = 2l/(m rho0^2) is the symmetric circular Euler
configuration: i, k, j collinear and turning rigidly. In the *full* planar problem it is
unstable (Euler). In the stratum it is a minimum of H at fixed l, so it is stable there.

**Theorem 4.** Masses (1, 1, 1), G = 1. Let E = -199/800 and let l^2 lie in the open interval
(24, 251/10). Take any point of the stratum (iii) with these E and l. Then for all t >= 0:

    r > 24/5,   r <= 4000/199 < 21,   s <= 10,   s >= r/2 > 12/5.

So the solution exists for all time with no hit. All gaps are in [12/5, 21]. The orbit is bounded
with floor d = 12/5 and bound R = 21. The set of such points is non-empty and open in the energy
level of the stratum. So `F_{12/5, 21}((iii)_E)` has non-empty interior, and **`Q_fl((iii), E)`
is false** for this E. By J4 the non-wandering set of the flow on the level of (iii) has non-empty
interior, so `Q((iii), E)` is false too.

*Proof.* Constants checked by program: `an_open_energy_band_of_the_sitnikov_stratum_is_bounded_with_a_gap_floor`.
Here U(r, 0) = l^2/r^2 - 5/r. Along an orbit, U(r, z) <= E < 0 (kinetic energy is >= 0).

* Lower bound for r. U(r, 0) <= E < 0 gives l^2/r^2 < 5/r, so r > l^2/5 > 24/5.
* Upper bound for r. U(r, 0) <= E gives 5/r >= l^2/r^2 - E >= -E = 199/800, so r <= 4000/199.
* Bound for s. U(r, z) = l^2/r^2 - 1/r - 2/s <= E, so 2/s >= l^2/r^2 - 1/r - E. The minimum over r
  of l^2/r^2 - 1/r is -1/(4 l^2) >= -1/96. So 2/s >= 199/800 - 1/96 = 572/2400 > 1/5, hence
  s < 10.
* s >= r/2 by the triangle inequality (r = |q_i - q_j| <= 2 s). So s > 12/5.

All three gaps stay in the compact range, so by J1 the solution is global and has no collision.
The energy band is not empty: for every l^2 in (24, 251/10), E exceeds the minimum
E_min(l) = -25/(4 l^2) (checked at the ends; E_min increases with l^2 and 25.1256 is where it
reaches E). Points with p_rho != 0 and E - E_min(l) > 0 exist for l^2 = 25 (so rho0 = 10, the
point x* below is at E_min), so the set is non-empty. The condition "l^2 in an open interval, E
fixed, all other coordinates free" is an open condition on the 5-dim level. QED (given J1, J4).

**The rational example.** `x*` = positions i (5,0,0), j (-5,0,0), k (0,0,0); velocities i (0,1/2,0),
j (0,-1/2,0), k 0; masses (1,1,1). Centre of mass and momentum are 0. Gaps 10, 5, 5. The
acceleration of i is -1/20 e_x = -v^2/r, so the triangle turns rigidly. E = 1/4 - 1/2 = -1/4,
l = 5. Program: `the_circular_symmetric_euler_start_is_a_rational_point_of_X`. At l = 5:
U'(10) = 0, U''(10) = 1/200, U_zz = 2/125, U(10, 0) = -1/4
(`the_reduced_equilibrium_is_a_strict_minimum_in_both_directions`). The start x* is in X: E < 0
is exact, no hit, bounded. Rational starts exist in an open set around `x*` (rationals are dense in phase space), but not
necessarily at the exact energy -199/800: the band is stated at fixed E. The inequalities of
Theorem 4 are strict, so they hold with slightly changed constants for E in a neighbourhood. That
neighbourhood is open in the stratum's phase space and holds rational points. They are in X too:
bounded with a floor, so no positive-speed escape. (Hand argument, not checked by program.)

The result holds for general masses m_i = m_j = m, m_k > 0 and rational l by the same
three calculus steps. Only the constants change, and only the case (1,1,1) is written out.

**What this does not say.**

* The open set is open **in the stratum**. It has measure zero in the full level. It says
  nothing about Herman's question for the full level.
* The stratum is a fixed-point set of a rotation about the fixed axis l, and the full set of
  orientations is not included.
* No KAM is used and no twist condition. I started by computing the fourth-order Birkhoff
  normal form at this equilibrium (it gives a non-degenerate twist at (1,1,1), l = 5). That
  turned out not to be needed: the equilibrium is a strict minimum of H at fixed l, so a small
  energy level around it is compact. That side computation was not saved as a program and
  nothing rests on it.

## 6. Theorem 5: central and homographic strata (Kepler)

**Central** (m_i = m_j = m; q_j = -q_i, q_k = 0). The gaps are 2|r|, |r|, |r|, and the potential
is -G (m^2/2 + 2 m m_k)/|r|, a multiple of 1/|r| (program: `the_central_stratum_has_a_pure_kepler_potential`).
So the stratum is a Kepler problem for r with a positive coupling. At E < 0 and angular momentum
l != 0 every orbit is an ellipse with periapsis > 0. All gaps are >= 2 r_min or r_min, bounded
above by 2 r_max. So all points of the stratum level with l != 0 are in `F_{d,R}` for some d, R.
That is an open subset of the stratum level (l != 0 is open). The orbits are periodic, so every
such point is non-wandering. So `Q_fl` and `Q` are **false** on the central stratum. `x*` is a
point of it. The case l = 0 is a radial fall, a collision.

**Homographic** (J3). Fix a central configuration shape c (Lagrange's equilateral triangle, for any
masses; or an Euler collinear shape). A start with positions r R(theta) c and velocities
(lambda I + mu J) q stays homographic. Gaps are r(t) times fixed gaps of c. The scale r obeys a
Kepler problem. At E < 0 and l != 0, r is an ellipse with r_min > 0: bounded with a floor. So
**`Q_fl` and `Q` are false** on each homographic variety, and its X-points are in B.
Rational Lagrange starts exist in space: the triangle (1,0,0), (0,1,0), (0,0,1) is equilateral
(squared sides 2) and rational. With masses (1,1,1) and velocities (1/10) (1,1,1) x q' (q' from the
centroid) it is a rotation about the normal, rational, E < 0 exactly (T = 3/100, T^2 < 9/2 = (3/sqrt 2)^2).
Program: `a_rational_lagrange_homographic_start_exists_in_space`.
In the plane a Lagrange start is never rational (sqrt 3). In space it is.

## 7. The table, and what l3 needs

`Q_fl(S)` for each standard stratum, at E < 0 and with the floor d, R free:

| Stratum | Meets X? | Kinds of the X-points | `Q_fl(S)` |
| --- | --- | --- | --- |
| spatial level | yes | B (`x*`); P, O not shown here | **open** (Herman's `Q` implies it) |
| planar level | yes | B (`x*`); P, O not shown here | **open** (not Herman's own question) |
| collinear, fixed line | **no** (Thm 1) | none (hit) | true, vacuous |
| planar mirror isosceles (ii) | **no** (Thm 2) | none (hit) | true, vacuous |
| pair-axis isosceles (iv) | **no** (Thm 2) | none (hit) | true, vacuous |
| Sitnikov-type (iii) | yes (`x*`) | B (open set), probably also P, O | **false** (Thm 4) |
| central | yes (`x*`) | B | **false** (Kepler) |
| homographic | yes | B | **false** (Kepler) |

"Meets X" for the spatial and planar levels: `x*` is planar and spatial. For P and O in (iii) I
claim nothing.

**Rows where witnesses can work** (Q_fl fails): (iii), central, homographic. A BV witness on a
stratum with interior relative to that stratum exists exactly there, among the standard ones.
These are the places where S1's conclusion "every BV-accepted start lies in a proper invariant
Q-variety" is *not* a contradiction, and the examples are real: every start in the open band of
Theorem 4, the circular Euler start, the Lagrange start.

**Rows that are closed** (Q_fl holds, vacuously): collinear, (ii), (iv). No BV start lives there.
Nothing about Herman is needed for these. They need none of the Q-variety hypotheses of l3.

**Rows that stay open:** the planar and the spatial level. For l3, Herman on these two is an
assumption, not a theorem. For the planar level the assumption is `Q_fl(planar)`. It is
implied by a planar version of Herman's question, which Herman did not state (J5, J7).

**Corrected statement for l3.** Let `W = {(iii), central, homographic}`. Assume `Q_fl(planar)` and
`Q_fl(spatial)`. Let a scheme accept a start x in X by a BV witness, where the witness needs an
open set of floored orbits of the start's kind around x, relative to a stratum S that contains x.
Then, among the standard strata, S is one of W. (If S is the collinear or a mirror isosceles
family there is no such x. If S is the planar or the spatial level the witness would contradict the
assumption.) What is **not** shown: that the standard strata are all the invariant Q-varieties
(`no_other_invariant_q_variety_is_a_standard_stratum`, a named sorry).

**A second correction.** The sentence "Herman on the level and on each invariant Q-variety a scheme
uses" asks for something different from Herman's question. Herman's `Q` is only for the spatial
level. The planar level and each stratum need their own statement. Of those, three are false and
three are vacuously true. I do not know a result for the planar one.

## 8. What I did not do

* I did not show `Q_fl(planar)`. I looked for a theorem and found none. In the reduced planar
  problem (3 dof) KAM tori do not separate the level, so they give no confined region. The
  Lagrange triangle's linear stability gives no open set of floored orbits either.
* The 2-dof strata (iii) shows what changes with fewer dof. There, an elliptic minimum traps
  orbits at once.
* I did not study the L = 0 locus or levels of other integrals as strata. They are not fixed
  spaces. No claim.
* I did not check P and O kinds in (iii). Only B.

## 9. Sorries (7)

1. `solutions_extend_while_the_gaps_stay_bounded_below` (J1).
2. `a_collision_is_a_hit_for_every_positive_hit_distance` (J2).
3. `a_start_with_central_configuration_data_stays_homographic` (J3).
4. `a_compact_forward_invariant_set_with_interior_is_nonwandering` (J4, proved in c2-m1-c1).
5. `herman_for_the_planar_three_body_level_is_open`. Open.
6. `herman_for_the_spatial_three_body_level_is_open`. Open (Herman 7.3).
7. `no_other_invariant_q_variety_is_a_standard_stratum`. Not claimed.

## 10. Status line

**proved-conditional.** Theorems 1 and 2 are complete by hand modulo J1, J2. Theorem 4 modulo
J1, J4. Theorem 5 modulo J3, J4, J6. The two open rows and the completeness of the list stay
named sorries. No file other than these two was changed.
