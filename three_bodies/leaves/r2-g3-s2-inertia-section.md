# Leaf r2-g3-s2-inertia-section: a label-free analytic exit section

Serves node S2 of `LEAF_B.md` (goal g3-s2). Kind: textbook calculus.
Program: `r2-g3-s2-inertia-section.totum.py` (algebra checked, four named `sorry`s).

**Status (checked adversarially: one error in section 6 corrected, the rest sound): proved in parts (a), (b), (c), (d) up to the textbook joins below, with one
false side claim corrected and one hand join left open.**

* (a), (b), (c), and the two-sided comparison of (d) are shown, given the textbook joins.
* The claim "I constant excludes L != 0" is FALSE. Corrected in section 3.
  The exception does no harm: it is covered by the same proof.
* Not shown, named, and not claimed: that the repo's trips in the sense of R_far at S1
  are the same sequence as the trips of I across a level S (section 6, `sorry`
  `end_state_trips_restated_through_I`).

## Joins made by reading, and sources

Joins checked by no program (hand joins):

* H1. The three-body vector field is real analytic off collisions. So a solution on
  [0,T*) is real analytic in t, and the flow Phi(t,y) is real analytic in (t,y) on its
  open domain. Analytic implicit function theorem. Textbook. NOT read. Quoted from memory.
  Program `sorry`: `analytic_flow_and_implicit_function_theorem`.
* H2. A real analytic function on an interval that is not identically zero has only
  isolated zeros, so finitely many on a compact subinterval. Elementary, NOT read. Program
  `sorry`: `one_dimensional_critical_values_are_countable`.
* H3. Extension theorem: a maximal solution of an ODE on an open set leaves every
  compact subset as t goes to T*. Textbook. NOT read. Program `sorry`:
  `a_bounded_orbit_ending_in_finite_time_comes_close`.
* H4. The Lagrange-Jacobi identity I'' = 4T + 2V in its usual form. Quoted from memory,
  NOT read. The algebra behind it is derived below and checked in the program
  (`euler_step_for_one_pair`, `second_derivative_is_two_T_plus_two_E`).
* H5. The vector identities are applied one Cartesian component at a time.
* H6. Section 6: the restatement of the repo's S1 through I.

Sources read: `s2-transversal-exit-section.md` (read in full). `s2-hysteresis-dwell-time.md`
(header only, read here; its section 3 was not needed). `LEAF_B.md` and
`leaves/README.md` (read). `the_end_state.totum.py` and `fact_what_is_left.totum.py`
(grep for S1 only, not read in full). No paper was used. Nothing here is a float run.

## Setting

Planar or spatial three-body problem, G = 1, masses m1, m2, m3 > 0, M = m1+m2+m3.
Orbit x(t) on the maximal interval [0,T*), no collision on it, centre of mass at 0.
Energy E = T + V with T the kinetic energy and V = -U, U = sum_{i<j} m_i m_j / r_ij.
The sign E < 0 is used only where W = -E > 0 is written.

I(t) = sum m_i |x_i|^2.

## 1. Part (a): I is analytic, positive, and has no label

**I is analytic.** It is a polynomial in the coordinates, which are analytic in t (H1).

**I > 0.** I = 0 forces all x_i = 0, a triple collision, excluded on [0,T*).

**Lagrange-Jacobi form** (checked, `lagrange_jacobi_form_of_I`):
M I = sum_{i<j} m_i m_j r_ij^2 when sum m_i x_i = 0. Proof: sum over pairs of
m_i m_j (|x_i|^2 + |x_j|^2) is sum_i m_i |x_i|^2 (M - m_i). Also
2 sum_{i<j} m_i m_j x_i.x_j = |sum m_i x_i|^2 - sum m_i^2 |x_i|^2 = -sum m_i^2 |x_i|^2.
Subtract: M I - sum m_i^2 |x_i|^2 + sum m_i^2 |x_i|^2 = M I.

**The split for (ij;k)** (checked for k = 3, `split_of_I_for_far_body_three`; the
others are a relabelling). R_k is the distance of x_k from c = (m_i x_i + m_j x_j)/(m_i+m_j).
With centre of mass 0, c = -m_k x_k/(m_i+m_j), so R_k = |x_k| M/(m_i+m_j)
(`far_distance_is_M_over_pair_mass_times_position`). The parallel axis rule gives
I = mu_ij r_ij^2 + (m_i+m_j)|c|^2 + m_k |x_k|^2. And (m_i+m_j)|c|^2 + m_k|x_k|^2 =
m_k |x_k|^2 M/(m_i+m_j) = mu_k R_k^2. So I = mu_ij r_ij^2 + mu_k R_k^2 for all three
labellings of the same function I.

**I'' = 2T + 2E.** Newton gives x_i'' = F_i/m_i with F_i = sum_j m_i m_j (x_j - x_i)/r_ij^3.
So I'' = 2 sum m_i |v_i|^2 + 2 sum x_i . F_i = 4T + 2 sum x_i.F_i. For one pair the two
terms add to m_i m_j [x_i.(x_j-x_i) + x_j.(x_i-x_j)]/r^3 = -m_i m_j r^2/r^3 = -m_i m_j/r
(`euler_step_for_one_pair`). So sum x.F = -U = V, and I'' = 4T + 2V = 2T + 2(T+V) =
2T + 2E (`second_derivative_is_two_T_plus_two_E`). With W = -E, I'' = 2T - 2W.
It does not mention a label. QED (a), given H1 and H4.

## 2. Part (b): the bad levels are countable, with no hypothesis on a hysteresis rule

Define B = { S : some t in [0,T*) has I(t) = S and I'(t) = 0 }.

**Claim B.** B is countable. If I is not constant, B is the countable set of
critical values. If I is constant, B = {that constant}.

Proof. If I is constant on [0,T*), then B has one point. Otherwise I' is analytic and not
identically zero on the interval (if it vanished identically, I would be constant). By
H2, I' has finitely many zeros on each [0,T_n], T_n increasing to T*. So the critical
points are countable, and their values are countable. QED.

This is stronger than the statement: it does not need the equation I'' = 2T - 2W, and
it does not need to know when I is constant. The statement's route (I'' cannot vanish
unless T = W) is not required.

## 3. The constant case: the statement's side claim is false

The statement says: I constant forces T = W and "all bodies at rest relative to a
homothetic equilibrium", which "excludes L != 0".

* I constant gives I'' = 0, hence T = W: this part is right.
* "At rest": a state with all bodies at rest does not stay at rest (the forces are
  nonzero), so I' = 0 for all t is not that. The words are wrong.
* **I constant does not exclude L != 0.** The Lagrange equilateral relative equilibrium
  rotates rigidly: every |x_i| is constant, so I is constant, and L != 0. The program
  checks that T = W exactly there (`lagrange_equilateral_has_T_equal_W`: masses m,
  side a, omega^2 = 3m/a^3, circumradius^2 = a^2/3, T = 3m^2/(2a) = -E).
  The collinear Euler relative equilibrium also has I constant.
* A homothetic orbit x(t) = rho(t) x0 has I = rho^2 I0, and rho'' = -k/rho^2 is never 0,
  so rho cannot be constant. I is not constant there.
* Whether other non-rigid orbits have I constant is not settled here and not needed.

**Corrected statement.** The constant case is a listed exception, and it is harmless:
there B = {I0}. For S != I0 the orbit never meets {I = S}, and for S = I0 the orbit
lies in it. So there are no crossings at all for S outside B, and (c) is empty but true.
The recorded orbits of relative equilibria never need the section.

## 4. Part (c): transversal crossings, trichotomy, analytic exit map

Fix S not in B, and a non-constant I (else nothing to show).

**Every crossing is transversal.** If I(t) = S then I'(t) != 0, since S is not in B.

**The crossing times are isolated** (I - S has nonzero derivative at each zero). On each
compact [0,T_n] they are finitely many. They can accumulate only at T*.

**Alternation.** Between consecutive zeros t_a < t_b, I - S has no zero, so it has one
sign. At t_a it has the sign of I'(t_a), and at t_b the opposite sign. So the crossings
alternate inward (I' < 0) and outward (I' > 0). The whole itinerary of one orbit is a
sequence of transversal trips for one single S. No hypothesis (H-lab), (H-jump), or
(H-simple) of `s2-transversal-exit-section.md` is used, because I has no label and no jump.

**Trichotomy for the exit time.** Start at t0 with I(t0) = S, I'(t0) < 0. Put
T_out = inf { t > t0 : I(t) = S }, with inf of the empty set = T*. Since zeros are
isolated, T_out > t0.

1. T_out < T*. By continuity I(T_out) = S. I < S on (t0, T_out). So I'(T_out) >= 0,
   and it is nonzero, so **I'(T_out) > 0**.
2. T_out = T* = infinity. Then I < S for all t > t0. This is a compact tail in the sense
   of I (I <= S). Since M I >= m_i m_j r_ij^2 for each pair, all gaps are bounded by
   sqrt(M S/(m_i m_j)).
3. T_out = T* < infinity. Then I < S on (t0,T*), so all positions are bounded
   (|x_i|^2 <= S/m_i). By H3 the orbit must leave every compact set of the non-collision
   set, while the positions stay bounded. If min r_ij were bounded below along the
   orbit, U would be bounded, hence T = E + U, hence the velocities, and the solution
   would extend. So min r_ij(t_n) -> 0 along some t_n -> T*: a collision. This is
   what "collision" means here (liminf). Whether the limit exists and is a binary
   collision (Painlevé) is not used and not shown.

All three cases are exclusive and are the three of Part B of the old leaf. They do not
depend on R. Note this fixes problems 4 and 1 of the old leaf for one orbit.

**Analytic exit map.** Let Sigma = { (q,v) : I(q) = S }. It is an analytic hypersurface
in the (centre of mass) phase space, because the gradient of I in q is 2 m_i x_i, nonzero
off the triple collision. Let Sigma^- = Sigma intersected with { dI/dt < 0 }, open in Sigma.
Let x0 in Sigma^- be such that, for the orbit through it, case 1 holds with T_out < T*.
Put Phi(t,y) for the flow, F(t,y) = I(Phi(t,y)) - S. By H1 F is real analytic near
(T_out, x0), with F = 0 and dF/dt = I'(T_out) > 0 there.

* The analytic implicit function theorem (H1) gives a neighbourhood U of x0 and a real
  analytic tau on U with F(tau(y), y) = 0, tau(x0) = T_out, and F_t > 0 on a box around
  (T_out, x0).
* **tau(y) is the first return for y in U intersected with Sigma^-.** Three windows.
  (i) Near t = 0: dI/dt < 0 at x0 and is continuous, and I(y) = S, so I(Phi(t,y)) <= S - c t
  on [0,delta] for all y in Sigma near x0. (ii) On [delta, T_out - eps]: by compactness
  and I < S there at x0, I <= S - eta there for y near x0. (iii) On [T_out - eps, tau(y)):
  F_t > 0 in the box and F(tau(y),y) = 0, so F < 0 before tau. The flow is defined up to
  T_out + eps for y near x0 because its domain is open. So no earlier crossing exists.
* **Derivative** (`implicit_differentiation_is_a_one_line_division`): for v tangent to
  Sigma,
      d tau(y) . v = - ( grad I(P(y)) . D_y Phi(tau(y), y) v ) / I'(tau(y)),
  with grad I the gradient in the phase space, and P(y) = Phi(tau(y), y) the exit state,
  which is real analytic with
      D P = D_y Phi + (d/dt Phi) (d tau),
  and P maps into Sigma^+ = Sigma intersected with { dI/dt > 0 }.
* **Grazing** is the case I'(T_out) = 0, where tau is not even continuous in general. It
  is excluded by S not in B for this orbit only. It is NOT excluded for nearby orbits
  that have another S in their B: see section 5.

No (H-jump) is needed: I is continuous (it is analytic), so there are no jump crossings.
No (H-simple) is needed: the exit map does not depend on a label, so a label switch
cannot shift T_out. Both hypotheses of the old leaf were consequences of using R_far.

**So the first half of the old gap closes for a single orbit.** For each exact orbit,
with one S not in B, every crossing is transversal, and the exit time and state are
analytic in the start, with the formula above.

## 5. What is NOT closed (the remaining content of S2)

* **Families.** B depends on the orbit. At a nondegenerate turn (I' = 0, I'' < 0) of one
  orbit, the turn value M(y) = I at its maximum is an analytic function of the start
  (implicit function theorem on I' = 0 at fixed y). If M is nonconstant on a ball of
  starts, then every S in the range of M is in B(y) for some y. Then no single S is good
  for the ball. This is the old D2, unchanged. It is a sketch (that M is nonconstant
  is not shown, but it fails only for a special family) and is not used below.
* **Effectivity.** "S is not in B" is a statement about the whole future of the orbit. A
  finite certificate needs a verified lower bound on |I'| at the crossings it uses. Not
  given here. Old D3, unchanged.
* The effective form is: for starts in a set K, give S and delta with
  |I'| >= delta > 0 at every crossing of {I = S} up to the next launch. That is the real
  content left for S2. It is not proved. It is not claimed.

## 6. Part (d): joining to the repo's S1 and the far body

**What is proved: the two-sided comparison.** For each labelling (ij;k), with I the same
number (checked: `the_far_part_is_at_most_I_and_the_pair_part_closes_it`),

    mu_k R_k^2  <=  I  <=  mu_k R_k^2 + mu_ij r_ij^2 ,   (the right side is an equality)

so I - mu_k R_k^2 = mu_ij r_ij^2. The correct form: the sandwich is not two-sided in the
sense of two different numbers. The upper bound is I itself. A comparison of I with
R_k alone needs a bound on r_ij.

**A bound on r_ij with no extra hypothesis.** For E < 0, W = -E > 0: U = T - E >= W.
So at least one of the three pair potentials m_a m_b / r_ab is at least W/3, hence that
pair has r_ab <= 3 m_a m_b / W. NOTE: this pair is the one with the largest potential
term m_a m_b / r_ab, which is not in general the closest pair (the closest pair has
the smallest r, and its own mass product can be smaller). The closest pair (ij) only
satisfies r_ij <= r_ab, so r_ij <= rho0 := 3 max_{a<b}(m_a m_b)/W. (An earlier draft wrote
3 m_i m_j / W with the closest pair's masses; that is not justified.) Let (ij) be the pair
of the largest potential term, or any pair with r_ij <= rho0 (the closest pair works), and
k the body not in it. The pair and k may change in time; the constants below do not. Then,
for all t,

    mu_k R_k^2  <=  I  <=  mu_k R_k^2 + mu_ij rho0^2 ,  with mu_ij <= max over pairs of mu.

Conversions of thresholds. Let mu_k, mu_ij be the constants of that labelling.

* R_k >= S1 gives I >= mu_k S1^2.
* I >= S gives R_k >= sqrt( (S - mu_ij rho0^2)/mu_k ), when S > mu_ij rho0^2.
* I <= S gives R_k <= sqrt(S/mu_k).

So a threshold on R_far at S1 converts to a threshold on I with an additive error
mu_ij rho0^2 (a constant depending on masses and E only), and the same with a different
far body under the sup over the three labellings: mu_min = min_k mu_k, mu_max = max_k mu_k.
For the repo's own far body (by hysteresis, possibly not the complement of the closest
pair) the comparison needs r_ij <= rho for its pair. The repo's `fact_what_is_left`
carries such a rho; whether it equals rho0 or a different explicit size was NOT checked.

**Hand join, not shown (`end_state_trips_restated_through_I`).** The repo's end state tree
speaks of trips beyond S1 in R of the far body, with a turn on each trip. The claim that
every orbit of the tree is a sequence of trips across a level S of I, with the same
turns and the same outward exits, needs: (i) a level S with mu_* S1^2 + (pair size) <= S
covering the repo's S1; (ii) that a turn of R (R' = 0 beyond S1) is a turn of I (I' = 0)
near the same time. (ii) is false as an identity: I' = 0 and R' = 0 are different
conditions, since I' includes the pair's own motion. Only up to an error of order
the pair's size and speed. So the trips match only as intervals, not by their turn
times. Not shown. Not claimed.

## 7. The statement, corrected

**Claim (corrected).** Let the orbit have E < 0, no collision on [0,T*). Then:

1. (a) holds as stated.
2. (b): B is countable, with no condition on the hysteresis rule. If I is constant
   (including every relative equilibrium, with L != 0), B is one point and there are no
   crossings of any other level. The claim "I constant implies L = 0" is false.
3. (c): For S not in B every crossing is transversal and they alternate. The exit
   time is one of three exclusive cases (finite with I' > 0 / compact tail / collision),
   and near a start with finite T_out the exit time and state are real analytic with the
   formula of section 4. No (H-jump), (H-lab), (H-simple).
4. (d): the sandwich above holds with no hypothesis; the repo's S1 on R_far becomes a
   level of I only up to an additive constant mu_ij rho0^2, and the equivalence of trip
   sequences is left as a hand join.

## 8. Hand joins and sorries

Hand joins: H1 to H6 above. The `sorry`s in the program, from `--sorries`:

* `one_dimensional_critical_values_are_countable` (H2).
* `analytic_flow_and_implicit_function_theorem` (H1).
* `a_bounded_orbit_ending_in_finite_time_comes_close` (H3).
* `end_state_trips_restated_through_I` (H6).

Also not shown: uniformity over a family of starts (section 5), effectivity (section 5).
These are the two next leaves.
