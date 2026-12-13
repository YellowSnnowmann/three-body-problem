# c1-a4. The tangency class T_d has no open certificate

Serves c1 (drift and a common margin), strategy A, reduction step "pin down the failure set".
Kind: impossibility, with a corrected statement. Status: **proved-conditional.** Every step is shown
by hand. The only things not shown are textbook: uniqueness and continuity of the finite-time flow,
and the Kepler problem. The statement as posed is replaced by a stronger and simpler one (section 1).
Program: [the checks](c1-a4-tangency-class-has-no-open-certificate.chem.py)
(8 theorems, 5 checked, 3 named sorries).

## Joins by reading, and sources

- **Sources read.** `LEAF_B.md`; `r2-g5-p2-no-open-certificate-for-equality.md` and its program (the
  template); the opening of `r2-g8-o-validated-flow.md`; `general_theorem.chem.py` (how a hit is worded).
  chemlean `docs/specs/language.md` (the lines on `sorry`).
- **Sources not read.** The ROUND2 note r2-g7-f3-pair-pericentre-knife-edge was only looked up by title
  in the index, not opened. Any ODE text (continuous dependence, uniqueness): used by name.
  Any text on the Kepler problem: used by name. Chenciner and Montgomery (the figure eight, Annals 2000):
  **quoted from memory, not read. Nothing rests on it.**
- **J1 (hand, sections 2 and 3).** The scaling law of the flow. The program checks its algebraic core only.
- **J2 (textbook, named sorry).** Kepler orbits exist, are periodic, and pass every phase.
- **J3 (textbook, named sorry).** C^1 dependence of the finite-time flow. Used only in section 4.
- **J4 (reading).** That "hit" means a gap strictly below d. `general_theorem` says "no two bodies come
  within d". Section 6 shows Theorem 1 does not care which of < or <= is meant, but the non-emptiness example does.
- **J5 (reading).** That the verifier of c1 only ever sees the start. A test that also sees d as a
  free parameter is not covered (section 6).
- A float run is a guess. There is none here. All program numbers are exact fractions.

## 0. Setting and names

Fixed: masses m_1, m_2, m_3 > 0, gravity G (any positive value), hit distance d > 0. A start is
x = (q, v) with all three gaps positive. Its orbit is Phi_t(x) while there is no collision. Let
m(t) be the smallest of the three gaps at time t, and mu(x) = inf over t >= 0 of m(t).

- HIT(x): some gap is below d at some finite time. Equivalently mu(x) < d.
- B_strict(x): the orbit exists for all t >= 0, it is bounded, and mu(x) > d.
- T_d (tangency class): the orbit exists for all t >= 0, it is bounded, and mu(x) = d.

A **certificate** is a test C on starts. It is **open** if the set where it accepts is open in the
start space (positions and velocities, all of them, not a section). **Sound for** a set S: C(x) implies
x in S. Finite-time interval and bracket checks with strict inequalities are open (the claim in section 3
of the P2 leaf, J3 there). A statement about all time is not open in general. That is the point here.

## 1. The statement as posed, and what is wrong with it

The task: *if the gap, along times t_k with gap(t_k) -> d, has a derivative along a direction v that stays
away from zero, then every neighbourhood of x has starts that hit and starts in B_strict.*

1. **It is not what is needed, and the hypothesis is not what makes it true.** The conclusion holds for
   **every** x in T_d, with no hypothesis on derivatives. The reason is the scaling symmetry of the
   Newton problem (section 2). So the non-degeneracy hypothesis can be dropped.
2. **With the hypothesis alone, the hit half is not provable from a derivative bound at x**, unless
   the second-order control is uniform in k. Section 4 shows what is needed and why. The B half is not
   provable from it at all: the future of a nearby start is a statement about infinite time.
3. **Corrected statement (Theorem 1 below).** For x in T_d and every neighbourhood U of x there are
   starts in U with HIT, and starts in U with B_strict. In fact along one explicit curve, lambda -> 1.
   Moreover the starts with HIT hit **after time 0** if x has all initial gaps above d.

## 2. Scaling

For lam > 0 define s_lam(q, v) = (lam q, lam^(-1/2) v). It is a homeomorphism of the start space onto
itself, with inverse s_(1/lam), and s_1 is the identity. So s_lam(x) -> x as lam -> 1.

**Lemma S (scaling law).** If (q(t), v(t)) solves Newton's equations without collision on [0, T], then
y(t) = lam q(lam^(-3/2) t) solves them without collision on [0, lam^(3/2) T], and has start s_lam(q, v).
Hence Phi_t(s_lam x) = s_lam Phi_(lam^(-3/2) t)(x) for all t >= 0 for which either side exists.

*Proof.* Write tau = lam^(-3/2) t. Then y'(t) = lam * lam^(-3/2) q'(tau) = lam^(-1/2) q'(tau), and
y''(t) = lam^(-1/2) lam^(-3/2) q''(tau) = lam^(-2) q''(tau). By the equations, q_i''(tau) is the sum
over j of G m_j (q_j - q_i) / |q_j - q_i|^3 taken at q(tau). That expression is homogeneous of degree -2
in the positions: replacing q by lam q gives lam^(-2) times it. So
sum_j G m_j (y_j - y_i) / |y_j - y_i|^3 = lam^(-2) q_i''(tau) = y_i''(t). QED
(The program checks the homogeneity exactly in one dimension with unequal masses, for lam from 1/2 to 3.)
Uniqueness of the solution from a given start (J, textbook) then gives the second sentence.

**Corollary.** Gaps scale: the gap of y at t is lam times the gap of q at tau. So
mu(s_lam x) = lam mu(x) (the set of times is all t >= 0, tau runs over all tau >= 0). The orbit of s_lam x
exists for all t >= 0 exactly when that of x does, and its diameter is lam times that of x, so it is
bounded exactly when x's is. *Proof.* Immediate from Lemma S.
The center of mass is fixed at 0 if it was. Energy is sent to E/lam, so its **sign is kept**
(the energy of every orbit bounded for all t >= 0 is negative, by hand: the Lagrange-Jacobi identity gives I'' = 4E + 2U > 0 with U > 0, and E >= 0 would force I to grow without bound; so the family stays inside the
negative-energy case Q of `LEAF_B.md`). Angular momentum scales by lam^(1/2).

## 3. The theorem

**Theorem 1.** Let x be in T_d. For every lam < 1, s_lam(x) has HIT. For every lam > 1, s_lam(x) is in
B_strict, with floor lam d. Since s_lam(x) -> x as lam -> 1, every neighbourhood of x contains both kinds.

*Proof.* mu(s_lam x) = lam d by the Corollary. If lam < 1 then lam d < d, so by the definition of an infimum
there is t with m(t) < d: HIT. If lam > 1 then mu = lam d > d and the orbit is bounded and global: B_strict.
Neighbourhood: s_lam is continuous in lam, equal to the identity at lam = 1. QED

**Corollary 2 (no open certificate at a point of T_d).** Let C be open and let x be in T_d with C(x).

- C is not sound for NOHIT (all gaps >= d for ever): U contains a HIT start.
- C is not sound for HIT: U contains a B_strict start, which has no hit.
- C is not sound for B_strict: U contains HIT starts.
- C is not sound for T_d itself: mu(s_lam x) = lam d is not d for lam != 1, so s_lam x is not in T_d.

So **no open test can prove any of the answers {HIT, NOHIT, B_strict, T_d} at a point of T_d.** Whichever
it says, it says it also for a nearby start where it is false. In particular T_d has empty interior,
and its starts lie on one scaling curve through each: T_d meets each curve {s_lam x} in at most the point lam = 1
(since mu is strictly monotone along it).

**Corollary 3 (what this does to c1).** A certificate for B_strict is a test that accepts a set inside
B_strict. If it is open, it never accepts a point of T_d, and never a point of the closure of HIT that lies
in T_d. A closed or exact method is needed to say anything at a point of T_d. A verifier built
from open tests alone has to answer "unknown" at a point of T_d, or search forever. This is the same shape as
Sigma in the P2 leaf. There the obstruction was a codimension one graph; here the scaling
curve shows T_d is transverse to the scaling flow (it is the level set mu = d, and mu is
strictly monotone along scaling curves). That it is a hypersurface is not shown: mu is an infimum over
infinite time, and its continuity is not claimed. The difference: the scaling proof needs neither a stable
manifold nor any estimate.

## 4. The posed hypothesis: what it gives, and where it falls short

This section tests the original statement (non-degenerate derivative), because the task asked for it.

**Finite touching time.** Suppose the infimum is attained: there is t* with gap_ij(t*) = d for one pair,
and no gap is below d. Let the start-space direction v be such that the derivative of
f(eps) = gap_ij(Phi_t*(x + eps v)) at eps = 0 is not zero. The gap is smooth off collision, and the finite-time flow is
C^1 in the start (J3), so f is C^1 with f(0) = d and f'(0) != 0. Hence for small eps of the right sign,
f(eps) < d. That start hits, at time t* exactly. **Proved** (given J3). Nothing is said about the
other side.

**Times t_k tending to infinity.** Let a_k = gap(t_k) - d >= 0 with a_k -> 0 and f_k(eps) the gap at t_k
of the start x + eps v, minus d, with f_k'(0) = g_k, |g_k| >= c > 0. For fixed k, f_k(eps) = a_k + g_k eps + o_k(eps).
To get f_k(eps) < 0 at some eps in a given small range you need a_k < c |eps|/2 **and** the o_k(eps) term smaller than
c |eps|/4. The first needs k large given eps, the second needs eps small given k. **These pull in opposite directions**,
and nothing in the hypothesis says that they can be met together.

- **Hit half, with a uniform hypothesis.** Suppose (U): there is rho > 0 with |f_k'(eps) - g_k| <= c/2 for all k and
  all |eps| <= rho. Then for any s in (0, rho], choose the sign of eps against g_k (so eps g_k = -|g_k| |eps|),
  and f_k(eps) <= a_k - c|eps|/2 for |eps| = s. Take k with a_k < c s/2. Then f_k < 0: HIT, at distance s from x.
  As s is arbitrary, every neighbourhood has HIT. **Proved** under (U). It is an equi-C^1 condition on the
  infinite family of maps eps -> gap(t_k). It is a bound on second derivatives of the flow, uniform over all
  times: for a chaotic orbit that is expected to fail. It is therefore not something a verifier could check.
- **The need for (U) in an abstract model.** On the real line take f_k(eps) = a_k (1 + c eps / (2 a_k))^2
  = a_k + c eps + c^2 eps^2 / (4 a_k). Then f_k >= 0, f_k(0) = a_k -> 0, f_k'(0) = c, so the derivative at 0 is bounded away
  from zero, and no f_k goes below 0 (it touches 0 at eps = -2 a_k / c). So the abstract implication
  "non-degenerate derivative at x, along t_k, implies a hit nearby" is false for general families. **This is an
  abstract counter-model, not a three-body orbit.** It shows the posed statement needs (U) or the scaling argument.
- **B half.** The nearby start x + eps v with the gap raised at t_k has a future after t_k that
  the derivative says nothing about. No argument is given here from the hypothesis. Theorem 1 gives it
  instead, at a different nearby start (on the scaling curve and not along v).

## 5. T_d is not empty: explicit starts

**Example 1 (elliptic Lagrange family; hand proof).** Take equal masses m, any G, and set mu~ = G m / sqrt(3).
Let q_0(t) be a planar Kepler orbit with parameter mu~ (acceleration -mu~ q / |q|^3), semi-major axis A and
eccentricity e in [0, 1), and let q_j(t) = R(2 pi j / 3) q_0(t) for j = 0, 1, 2 (R a rotation).

*Check.* The three positions sum to 0 and are the corners of an equilateral triangle of side
sqrt(3) |q_0| at every time. The pull on body j from the other two is, by symmetry,
G m sum_k (q_k - q_j) / (sqrt(3)|q_0|)^3 = -3 G m q_j / (3 sqrt(3) |q_0|^3) = -mu~ q_j / |q_j|^3.
(The program checks the identity "sum of vectors to the other two = -3 q_j" and "side^2 = 3 |q|^2" on one exact
rational triangle.) So each q_j satisfies the Kepler equation, and R(2 pi j/3) q_0 does by rotation
equivariance. This is a solution of the three-body problem (Lagrange). It exists for all time (J2), is periodic,
bounded, collision free, and **every gap equals sqrt(3)|q_0(t)|**, which ranges over [sqrt(3) A (1 - e),
sqrt(3) A (1 + e)].

Put d = sqrt(3) A (1 - e). Then mu(x) = d for every start x on the orbit (the minimum is attained at pericentre
and every phase is passed, J2), no gap is below d, and the orbit is bounded and global. **So every point of this
orbit is in T_d.** For 0 < e < 1, a start x at a phase other than pericentre has all three initial gaps above d.
By Theorem 1, s_lam x has HIT for lam < 1 close to 1, and since the initial gaps are above d for lam near 1, the
hit comes **after time 0**, at the first time the (scaled) orbit reaches pericentre, lam d < d.
For e = 0 (the rigid triangle, side a = d) gaps are constant, the start is in T_d, and the scaled starts with
lam < 1 hit already at time 0. So use e > 0 when the starts must be admissible.

The orbits of s_lam x for lam > 1 are the same family with a larger A. They are in B_strict with floor lam d.

**Rational starts.** Not claimed. In Example 1 positions need sqrt(3) and the velocities involve square roots.
Whether T_d has a point with exact rational masses, positions, velocities, gravity and d is **not decided here**. It is
a separate question about Sigma-like exact equality, as in the P2 leaf. Note that Lemma S itself keeps
rationality: lam = mu^2 with rational mu sends rational (q, v) to rational (mu^2 q, v / mu) (checked).
So **if** a rational point of T_d exists, the rational starts near it on both sides also do.

**Example 2 (quoted).** The figure eight of Chenciner and Montgomery is a periodic collision-free orbit of three equal masses. Its minimal gap over a period is a number d, attained at some time. It is in T_d for that d.
Quoted from memory, not read. Nothing rests on it.

## 6. Scope and what this does not say

- **Hit convention.** Theorem 1 and Corollary 2 survive if hit means a gap <= d. T_d is then the set of
  bounded global orbits with mu = d where **no gap ever reaches d** (the infimum is not attained). The
  lam < 1 starts have a gap strictly below d (hit in both senses), the lam > 1 ones have floor above d
  (no hit in both senses). **But Example 1 does not survive:** the Lagrange orbits reach d at pericentre,
  so under <= they are HIT, not in T_d. Non-emptiness of T_d under <= needs an orbit whose gap
  approaches d without reaching it. None is given here. That case is **not decided**. Non-emptiness
  (section 5) is proved only for the strict reading of hit used in section 0.
- **The family s_lam changes the start, and not d.** The proof needs d fixed and the *test* open in the
  start space. A verifier that also certifies for a different d at once is not an open test in the
  sense here. This is J5.
- **It does not say the verifier is stuck on all of c1.** B_strict is open-certifiable on the part where
  its inf can be bounded below by finite-time work plus a tail argument. That is the live part of c1. What
  is shown is: the boundary of that part, T_d, can never be reached by open tests.
- **O and P** (the other pieces of the failure set) are unchanged by this leaf. For P, scaling also sends
  zero-speed escape starts to zero-speed escape starts (energy sign is kept, and the energy is 0 when it was 0).
  So Sigma-like sets are also cones under scaling. That is an observation, not proved here with care.
- **Nothing here is about the size of the neighbourhood.** Lam can be taken as close to 1 as one wants,
  but the theorem says nothing about how an open test could use its radius.
- **The third answer.** Any verifier that wants to handle T_d needs one of: an exact test (an identity that is
  closed, as in section 4 of the P2 leaf), a conserved quantity that fixes mu(x), or an explicit "undecided"
  output at the boundary. Scaling suggests one concrete exact reading: on the curve {s_lam x} the function
  lam -> mu is a strictly increasing linear map, so T_d is the zero set of lam mu(x)/d - 1 along it.
  Whether mu(x) = d can be certified at an algebraic point is **not shown**.

## 7. Verdict

**proved-conditional.** Theorem 1 and Corollary 2 are shown in full, on top of two textbook facts
(uniqueness of the flow, Kepler orbits). The posed non-degenerate-derivative hypothesis is **not needed**
for the conclusion, and is **not sufficient** by itself in the infinite-time form (section 4, with an abstract
counter-model, not a three-body one). T_d is **non-empty**: the elliptic Lagrange orbits give a continuum of
points (section 5). Rational points of T_d: **open**.

Sorries (`--sorries`): the flow scaling law (shown by hand in section 2), the Kepler problem, and
C^1 dependence for section 4.
