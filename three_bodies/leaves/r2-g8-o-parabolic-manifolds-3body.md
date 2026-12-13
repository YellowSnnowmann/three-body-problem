# R2-G8-O. Parabolic infinity of the planar three-body problem: N, W^s, W^u

Serves g8-o (hypothesis H1 of o3 section 5, item 4) and P2. Kind: textbook, but the
statement as posed is partly ill-posed (section 1).
Status: **reduced.** Corrected statement M below is proved **conditional on H16**
(note 16, hand proof under review, as used in
[p2](p2-equality-is-stable-manifold.md)) and on the hand joins listed here.
No theorem from the literature is used as a proof. Four named sorries remain
(section 6). Program: [r2-g8-o-parabolic-manifolds-3body.chem.py](r2-g8-o-parabolic-manifolds-3body.chem.py)
(10 theorems, 6 checked, 4 named sorries).

## Joins by reading, and sources

- [p2](p2-equality-is-stable-manifold.md) sections 0 to 6, Theorems A, B, C1, Sublemma V:
  **read.** Everything about the graph v*, W^s_loc = {Delta = 0}, and C^1 is taken from
  there, with its hypotheses H16 and J1 to J9.
- Note 16 sections 1 to 4, 6, 9: **read** (H16, including (f), the Lipschitz bound).
- Note 41 sections 1 to 3 (first 120 lines): **read.** Note 41 later parts: not read.
- [o3](o3-sitnikov-prototype-model.md) sections 3, 5, 6: **read** (the count, item 4).
- [r1](r1-parabolic-asymptotics.md) (3.2), (4.1), (6.1), (6.2): **read** via p2 and by grep,
  not re-derived.
- Baldoma, Fontich, Martin, *Invariant manifolds of parabolic fixed points (I)*, J. Differential
  Equations 268 (2020), arXiv 1603.02533: **abstract and the quoted statements of Theorem 2.4,
  Corollary 2.5, Theorem 2.8 in a web excerpt were read. The paper was not read.** Used only to
  say what regularity such theorems give (section 5). Nothing rests on it.
- Baldoma, Fontich, Martin, arXiv 1702.05961 (Gevrey estimates, applied to Sitnikov and the
  restricted planar problem): **abstract only.**
- Baldoma-Haro, DCDS-B 10 (2008) 295 (one-dimensional parabolic manifolds are Gevrey, hence C^infinity,
  at the fixed point): **abstract only.**
- McGehee, J. Differential Equations 14 (1973) 70-88: **title only, not read.** Robinson-Saari,
  Chazy, Marchal-Saari, Fenichel: **not read, named only.**
- Hand joins no program checks: J-A (the t-time field is analytic in x on x >= 0, from the Legendre
  expansion in 1/R); J-B (N is invariant and its coordinates, section 2); J-C (the asymptotic phase,
  section 4); J-D (flow saturation is a C^1 immersion, section 3); J-E (the level set is transverse
  to the graph, section 3); J-F (note 41's first motion is in W^s, section 7).
- The program checks: dimension arithmetic, the Laplace-vector identity, the orders of the field at
  x = 0, the exponent for the phase, the reversor identity, and a sample margin only.
  It does **not** check that the lists of terms are complete.
- No float run is used. Constants are not computed.

## 1. What is wrong with the statement as posed

1. **N is not a manifold of fixed points.** In McGehee coordinates x = R^(-1/2),
   y = R^(1/2) R' the set x = 0, y = sqrt(2K) is invariant, but the binary phase turns on it
   at rate nu(E) > 0. So N is a 3-manifold foliated by **periodic orbits** (circles). In s-time
   (ds = dt / R^(3/2)) the phase rate nu x^-3 blows up at x = 0, so the field is not smooth
   there. In t-time it is smooth, and degenerate (section 2). Any quoted "degenerate fixed
   point" theorem needs this slow-fast shape checked. It is not a literal fit.
2. **"C^k stable manifold" has two readings.** At x > 0 (finite R) W^s_loc is an immersed
   submanifold, and one can ask for C^k there. Up to the boundary N the regularity of a
   parabolic manifold is usually only C^1 (as a manifold with boundary), with finite or
   Gevrey regularity of the expansions (section 5). "C^k for all k" is not supported
   by anything here. What is proved here is C^1, conditional.
3. **The count 2 extra** is right for the section, for N, and for W^s (section 3).
   It is for E < 0 and L fixed (any L; the sign is not used). It is not 4: that is the
   spatial count.
4. **Dependence on the binary phase** is two things. (i) The set W^s depends on the phase
   at a crossing: v* depends on the inner state (p2). (ii) Note 41's matching data Z contain
   no binary phase. So a matched pair is matched **on the circle of N**, with a free phase
   shift between the incoming and outgoing asymptotic phases (section 7). It is not
   a homoclinic point of one periodic orbit unless that shift vanishes.
5. **Global vs local.** The escape set of notes 16 and 41 is W^s_loc. The global stable set may
   be bigger (P2, sorry GL).

## 2. The invariant set N

Planar, masses positive, G = 1, centre of mass removed, E < 0, L fixed. Fix a decomposition:
pair ij inside, body k outside. Jacobi coordinates as in note 16: inner (q, u), outer (Y, V),
R = |Y|, e = Y/R, h = Y x V, s = q x u, A = u x s - kappa q/r, kappa = G (m_i + m_j),
L = n s + f h.

**Coordinates.** x = R^(-1/2), y = R^(1/2) R', slow data (s, A, h, e), phase theta
(the circle action of p2 5.2, free where s != 0, J5). Rotation is quotiented by dropping the
angle of e.

**Field in t-time (program, orders).**

    x' = -x^4 y / 2,    y' = x^3 (y^2/2 - K + h^2 x^2 + ...),
    (s, A, h)' = O(x^6),   e' = O(x^4),   theta' = nu(eps) + O(x^6).

By the Legendre expansion in 1/R = x^2 the right side is analytic in x on x >= 0 (J-A).
All first derivatives in (x, y) of the (x, y) components vanish at x = 0. That is
**normal degeneracy**: N is not normally hyperbolic. (After the time change ds = x^-3 dt the
(x, y) part has the saddle rates -sqrt(K/2), +sqrt(2K), as in p2, but the phase is then singular.)

**N.** N = {x = 0, y = sqrt(2K)} on the level (E, L). On N the outer energy is 0, so the
binary energy eps = E. Then s is fixed by h through L = n s + f h, and (s, A) lie on
|A|^2 + (-2E) s^2 = kappa^2 (program, with the planar identity |A|^2 = kappa^2 + 2 eps s^2).
This is a 2-sphere. Remove s = 0 (collision). What is left is two open caps (s > 0 and s < 0),
each with a centre pole A = 0 (circular binary, still regular, theta is still a free phase).
So **N has six components, N_{k,+} and N_{k,-} for k = 1, 2, 3, each an open disc times a circle**,
and dim N = 3. (J-B.)

**Count (program).** 8 - 2 (E, L) - 1 (rotation) = 5 for the reduced level. Section R = S: 4.
N: 3. Sitnikov (extended phase): N is one circle, section 0-dimensional points, and W^s in the
section is a curve. So the extras are 2 in the section (4 - 2), in N (3 - 1), and in W^s
(3 - 1). This is the o3 count and it matches.

**Reversibility.** The map (x, v, t) -> (Sigma x, -Sigma v, -t), Sigma a reflection, keeps the
equations, E and L (program). It maps the level to itself and exchanges
forward and backward motions. So W^u(N) = Rev(W^s(N)) and everything below for W^s holds
for W^u with time reversed. (It also maps N to itself, with theta -> -theta.)

## 3. Statement M and its proof

**Theorem M (conditional on H16, J1 to J9 of p2, J-A to J-E).** Fix a decomposition, a
compact piece K of N_{k,sigma} (so eps = E, |s| >= s0 > 0), and the section family of note 16
over K. There is S0 so that for S >= S0:

- (a) **Sections.** Delta = v - v*(d; S) has Delta < 0 exactly for returns, Delta > 0 exactly for
  fast escapes, and W^s_loc(N) = {Delta = 0}: the orbits that stay in R >= S for t >= 0 and have
  x -> 0, y -> sqrt(2K). This is p2 Theorems A and B.
- (b) **Regularity.** {Delta = 0} is a C^1 hypersurface of the section (p2 Theorem C1).
  Its intersection with the level {E = E0, L = L0} is a C^1 submanifold of dimension 3 of
  the 4-dimensional reduced section.
- (c) **Saturation.** W^s_loc as a subset of phase space is the image of
  [0, infinity) x ({Delta = 0} ∩ level) under the flow. It is an embedded C^1 submanifold with
  boundary of the 5-dimensional reduced level, of dimension 4, transverse to the section.
- (d) **Entry set.** W^u_loc is its image under the reversor.

*Proof of (b).* The family space has dimension 7 (inner state 4, e 1, b 1, v 1). E and L are
functions on it. dL does not vanish: move the inner angle between q and u at fixed r, |u|
(this changes s, keeps eps). On that direction dE = 0. dE does not vanish along v:
dE/dv = f v > 0. So the level M0 = {E = E0, L = L0} is a C^1 (indeed analytic) 5-dimensional
submanifold of the 7-dimensional family. The graph Gamma = {Delta = 0} is C^1 of dimension 6.
Transversality (J-E): take w = d/dv + z, with z a change of the inner state at fixed s with
d(eps)(z) = -f v, so dE(w) = 0, dL(w) = 0, and |z| <= c S^(-1/2) because v <= 3 S^(-1/2). By
H16 (f) (the Lipschitz bound, constant N independent of S) |dv*(z)| <= N c S^(-1/2).
So dDelta(w) = 1 - dv*(z) >= 1 - N c S^(-1/2) > 0 for S^(1/2) > N c. Hence M0 and Gamma
are transverse and the intersection is C^1 of dimension 5 + 6 - 7 = 4 in the family; after
the rotation quotient it has dimension 3 in the 4-dimensional reduced section. (The program
holds only a sample of this margin, and the dimension arithmetic.)

*Proof of (c).* On the graph v* >= 1/sqrt(S) > 0 (p2 Theorem A), so R' > 0 at the section and
the flow is transverse to {R = S}. After the crossing R' >= 0 for ever (R'' < 0 and R' -> 0,
H16 (a), (d)), so the orbit crosses R = S outward exactly once. Hence (t, p) -> phi_t(p) is
injective. It is a C^1 immersion by transversality. The image is exactly the set of points
of W^s_loc with R >= S. (J-D.) QED

**Dimension.** dim W^s_loc = 4 = dim N + 1, in the 5-dimensional reduced level. The one extra
direction is the stable direction of the (x, y) saddle; the three tangent to N are (spin or h,
Laplace angle, asymptotic phase) (section 4).

## 4. The map to N and the binary phase

For a point of W^s_loc, define (h_inf, s_inf, A_inf) by the limits at infinity, and
the angle omega_inf of A_inf against e_inf. P2 Theorem B gives these limits, with rate
R^(-3/2) for s and A, and rate R^(-2) for e.

**Proposition (asymptotic phase; hand, J-C).** On W^s_loc the limit
theta_inf = lim (theta(t) - nu(E) t) exists.

*Proof.* theta' = nu(eps) + O(R^-3). Total energy gives eps - E = -(E_out + U) where U is the
quadrupole tidal term, O(R^-3), and E_out = f F / 2 with F = O(R^-3) on the critical shot
(p2 6.1, using F -> 0 and |F(t) - F(T)| <= C R(t)^-3). So |nu(eps) - nu(E)| = O(R^-3) = O(t^-2)
(R ~ t^(2/3), r1). It is integrable. QED

The crude route does not work: |eps'| <= C R^-3 integrates from t to infinity to
t^-1, and then the phase has a log divergence (program). The energy identity is needed.

So there is a map Pi: W^s_loc -> N, p -> (s_inf, A_inf, theta_inf), by following the orbit to its
limit orbit on N. It is continuous (the rates are uniform on the compact family).
The fibre over a point of N is one curve. This is why dim W^s = dim N + 1.
**C^1 of Pi is not shown** (sorry PI_C1): Sublemma V of p2 gives |d theta| <= C (1 + t)
along shots, but on the level set d(eps_inf) = 0, so the linear growth is expected to drop out.
This is a guess.

**Dependence on the phase, in one place.** (i) The fibre label theta_inf is a circle
coordinate on N_{k,sigma}; Pi commutes with the phase rotation up to the shift nu(E) times time.
(ii) The graph v*(d; S) depends on the inner phase at the section, but only through
the averaged slow field and the R^-4 remainder (p2 5.2), so it varies by lower order than the
size of v* (p2 Proposition D, not re-derived here).

## 5. Regularity: what can be said

- **At x > 0** the field is analytic. W^s_loc is C^1 (section 3). P2 gives a method that
  plausibly reaches C^2 and stops (shear factors t^k against R^-4); it says nothing about
  C^k, k >= 3, or analyticity (sorry CK).
- **At the boundary N.** The cited family of results (BFM I, abstract and excerpts read) treats
  parabolic fixed points of maps and parabolic periodic orbits of periodic vector fields, with
  parameters, by the parametrization method. In the excerpt the parametrization is C^1 at
  the origin and is C^r' on the open star-shaped set V, with r' = r in one case and a possible loss
  of regularity in others, and analytic under further conditions. Baldoma-Haro (abstract) gives
  Gevrey, hence C^infinity, in one dimension. The abstracts say the method is applied to the parabolic
  infinity in the elliptic spatial three-body problem and to the Sitnikov problem.
  **I did not read the proofs, so I do not know if a case covers our N.** The shape
  differs: N has a phase with state-dependent frequency nu(eps), and two slow parameters
  (s, omega) that are not parameters of an external period. A reduction to a periodic field
  needs the averaging of p2 5.2. This is the sorry BFM_FIT.
- So the honest statement is: **C^1 now; C^k at x > 0 conjectured for finite k;
  not analytic at N in general** (the one-dimensional model x' = -x^2, y' = y has a W^s whose
  formal series diverges; that is the standard picture and is not asserted for this problem).

## 6. Strictly smaller open statements

1. **BFM_FIT.** A parabolic invariant manifold theorem for the t-time field of section 2:
   N a 3-manifold of periodic orbits with state-dependent frequency, degeneracy order (4, 3) in
   (x, y), slow variables O(x^4) or smaller. Gives existence and C^k at x > 0, and the regularity
   at N. Read the full paper (BFM I and II, sections on periodic orbits and parameters) to decide
   a direct citation. If it needs a periodic field, reduce by averaging.
2. **PI_C1.** Pi is C^1 (and the fibres are C^1 curves).
3. **CK.** C^k, k >= 3, or analyticity of the C^1 hypersurface {Delta = 0}, or a counterexample.
4. **GL.** The global stable set equals the saturation of the local one, or not (P2 Proposition E).

Theorem M does not need 1 to 4. They are needed for any use of W^s as a C^k object, for
transversality of W^s and W^u by perturbation theory in the style of McGehee-Moser (o3 H3, H4),
and for a smooth scattering map.

## 7. Notes 16 and 41 as W^s and W^u

- **Note 16.** The escape with zero limit speed is the critical shot v = v*, which is W^s_loc
  (p2 Theorem B). The return, fast-escape and critical sets are the three sets of
  p2 Theorem A.
- **Note 41, first motion** (out from S for all future time, with v^2 <= 4/R on every visit).
  Since R'' <= -1/(2R^2) < 0, if R' < 0 at some time then R' stays below that value, so R
  would fall to S. So R' >= 0 for ever. If R were bounded then R'' <= -c would make R' -> -infinity.
  So R -> infinity, and v^2 <= 4/R gives R' -> 0 with R R'^2 <= 4. That is an unresolved shot
  in the sense of note 16. If its data at the crossing lie in the compact family
  of H16 (J-F: spin bounded below and r <= a, which note 41 section 1 gives for r, and the spin bound
  is the missing read), then by p2 Theorem A the speed is v*, and by Theorem B the orbit is in
  W^s_loc(N_k). **Conditional on that join.**
- **Note 41, second motion** (in from S from all past time): its reversor image is a
  first motion, so it is in W^u_loc(N_k) (section 2).
- **Matching.** Z = (e, h, s, A) has no phase (note 41 section 2). So the two limits are
  matched on N_k / circle, which is 2-dimensional (a disc). On N the phases theta_inf (forward)
  and theta_inf (backward) are independent. Matching modulo phase is a codimension-2 condition
  in the family of pairs (2 = dim of the disc), not a point of W^s ∩ W^u.
  Whether the phases can also be matched (a true homoclinic orbit to one periodic orbit) is the
  transversality question of o3 H3 and is not addressed here.

## 8. Verdict

The posed statement is ill-posed in three places (N has periodic, not fixed, dynamics; "C^k" has
two readings; matching data contain no phase). The corrected Theorem M is proved, conditional
on H16 and the listed hand joins: N, the dimension counts (3, 4, 3, and 2 extra in every
count), W^s_loc and W^u_loc as C^1 embedded submanifolds, the asymptotic phase, and the
identification with notes 16 and 41. Open: BFM_FIT, PI_C1, CK, GL. Status **reduced**.

```sh
uv run chemlean three_bodies/leaves/r2-g8-o-parabolic-manifolds-3body.chem.py
uv run chemlean --sorries three_bodies/leaves/r2-g8-o-parabolic-manifolds-3body.chem.py
```

The second command lists four sorries: BFM_FIT, PI_C1, CK, GL.
