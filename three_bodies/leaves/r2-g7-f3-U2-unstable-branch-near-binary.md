# r2-g7-f3-U2: the unstable branch near an Euler homothetic orbit ends in a binary

Node F3, kind new-math. Status: **proved in the collinear slice by hand**. The
planar L = 0 part is **reduced** to two named open statements (Section 8). The
task statement is ill-posed as written (Section 1). A corrected statement is
proved. No chemlean theorem proves the dynamics. The program checks only the
algebra (Section 9).

## Joins made by reading, and sources

- J1. Every equation in Sections 2 to 7 is derived here by hand from Newton's
  law. I did not check them by program. The program checks the algebra pieces.
- J2. Lagrange-Jacobi: I'' = 2(2E + U) for I = |q|^2. Standard, used once
  (Section 2). Not re-read, but it is a two-line computation.
- J3. Jacobi coordinates split the kinetic energy and I into a pair part and a
  part for the third body (Section 6). Standard, derived inline.
- J4. McGehee blow-up, lambda-lemma: **not read**. The proof does not use
  them. The collinear E = 0 flow is a planar flow with a Lyapunov function,
  and everything is done by monotonicity. The names are only for orientation.
- J5. Marchal and Saari 1976 (shape of E = 0 all-part orbits tends to a CC):
  **quoted, not read, and not used**. In the collinear slice it is not needed.
- J6. Planar L = 0 (Section 8): the index of the Euler point on the shape
  sphere (one stable-transverse pair). Quoted from memory. **Not read.** Nothing
  proved rests on it.
- J7. Siegel-Moser and Levi-Civita regularisation: **not read, not used**.
  The no-open-clearance corollary avoids regularisation (Section 7).
- Read as context: `LEAF_B.md`, the round 1 `README.md`,
  `f3-no-open-clearance-near-euler-cp.md` and its program.
- A float run (Section 9) is evidence, not proof.

## 1. What is wrong with the statement as given

Statement (U2 part 1, as given): fix masses and d > 0, x an Euler homothetic
E = 0 state with L = 0. For every neighbourhood V of x there is y in V not in
W^s_E, and for **any such y** the orbit reaches a state with a bound pair
(h < 0), the third farther than R*, shape on the unstable branch.

Four defects.

**1a. "Any such y" is false for a large V.** The pair energy at the collision
is h = (U_b - v_c^2/2)/r_c (Section 6). Here v_c is the limit of the blow-up
speed. It can be small if y has small speed v. Example in the collinear slice:
take y in Q (Section 4) very close to the collision end with v(y) tiny. By
Section 5, v can only grow by an amount that tends to 0 as the distance to
the end tends to 0. So v_c^2 < 2 U_b and the colliding pair has h > 0. It
collides, but it is not bound. So V must be small. The corrected condition is
a speed threshold (Section 5, Theorem B).

**1b. "The third is farther than R*" cannot hold for all y in V.** A y in V
with moderate distance to W^s leaves Euler after a bounded time, with r near
r(x). The right statement: for each R*, the y in V that are close enough to W^s
satisfy it. An open set of such y exists in every neighbourhood.

**1c. "Bound" is about the colliding pair, and the limit h exists only at the
collision.** The statement must say: h(t) < 0 for t close to the collision
time. Proved in Section 6.

**1d. "Tends to the Lagrange CC or another CC" is empty in the collinear
slice.** The shape lives on one arc, with one CC. In the plane it is a real
question (Section 8). One half is proved there: the speed argument excludes
every CC with U~ below the Euler value, Lagrange included.

Scope note (added in the adversarial check). "Euler homothetic E = 0 state"
is read as the expanding one (r' > 0). For a collapsing x (r' < 0) Corollary D
holds trivially: the Euler orbit itself reaches a triple collision, so r_ij <= d
at a finite time, and continuity of the flow gives an open set. Theorems A to C
are about r' > 0 only.

## 2. Setup: the collinear E = 0 flow is a planar flow

Masses m1, m2, m3 > 0, G = 1, order x1 < x2 < x3. Use mass-orthonormal
coordinates on the centre-of-mass plane: q in R^2 with kinetic energy
|q'|^2/2 and I = |q|^2. The chamber is x1 < x2 < x3. It is an open sector of
the plane. Write q = r g(th), r = |q| = sqrt(I), g on the unit circle. The
chamber is an open arc th in (a, b). At th = a bodies 1 and 2 meet, at th = b
bodies 2 and 3 meet. Put

    U~(th) = U(g(th)),   U(q) = U~(th)/r,   U = sum m_i m_j / r_ij.

Newton: q'' = grad U. In polar form (dots are d/dt)

    r'' - r th'^2 = -U~/r^2,    r th'' + 2 r' th' = U~'(th)/r^2,
    E = r'^2/2 + r^2 th'^2/2 - U~/r.

Blow-up at infinity (McGehee's names, but derived here): set
v = r^(1/2) r', w = r^(3/2) th', rho = r^(-1/2), and a new time tau with
dt = r^(3/2) dtau. A direct computation gives (primes are d/dtau now)

    th' = w,
    w'  = U~'(th) - v w / 2,
    v'  = v^2/2 + w^2 - U~(th),
    rho' = - rho v / 2.

The energy relation E = 0 reads **v^2/2 + w^2/2 = U~(th)**. Substituting it:

    **v' = w^2 / 2 >= 0.**                                    (M)

(M) is checked in the program (`speed_is_monotone`).

Consequences.

- The E = 0 level of the collinear problem, restricted to the chamber, is the
  set {(rho, th, w)} with rho > 0, th in (a, b), w^2 < 2 U~(th) and
  v = sqrt(2 U~ - w^2) > 0. This is the set of states with r' > 0.
- Lagrange-Jacobi: I'' = 2(2E + U) = 2U > 0 at E = 0. So once r' > 0,
  r' > 0 for ever. In blow-up terms, v >= v(start) > 0 for ever, by (M).
  So the flow stays in the region D = {w^2 < 2 U~(th)} in the (th, w) plane.
  D is forward invariant. (On its boundary v = 0 and v' = w^2/2 > 0.)
- The (th, w) equations do not contain rho. So they are an autonomous planar
  flow on D. The rho equation is a slave: rho(tau) = rho(0) exp(-int v/2).
- The Euler homothetic orbit is th = th*, w = 0, where U~'(th*) = 0. In the
  (th, w) plane it is the equilibrium e* = (th*, 0). Its speed is
  v* = sqrt(2 U~(th*)).
- Return to true time: t = int r^(3/2) dtau = int rho^(-3) dtau.

## 3. Convexity and the Euler point

**Lemma 3.1.** U~'' > 0 on (a, b). So U~ has exactly one critical point th*, a
strict minimum, with U~'' (th*) > 0. U~' < 0 on (a, th*), U~' > 0 on (th*, b).

Proof. On the chamber each term m_i m_j / (x_j - x_i) is 1 over a positive
linear form, so it is convex. Hence U is convex on the chamber and its
Hessian is positive semidefinite. On the unit circle g'' = -g. So

    U~'' = Hess U (g', g') + grad U . g'' = Hess U (g', g') - grad U . g.

Euler's relation for degree -1: grad U . g = -U. So U~'' = Hess U(g',g') + U
>= U > 0. Since U~ tends to +infinity at both ends (a binary collision), a
strictly convex function has one critical point, a minimum. QED.

This is the (known) uniqueness of the collinear CC for each order, with
nondegeneracy included. Not the planar Hessian.

(The program has this as a named sorry. The argument above is short and
complete. Encoding Hessians is outside what I checked.)

**Lemma 3.2 (linearisation).** At e*, in the (th, w) plane: d th' = d w,
d w' = k d th - (v*/2) d w, with k = U~''(th*) > 0. The eigenvalues solve
lam^2 + (v*/2) lam - k = 0. The discriminant is v*^2/4 + 4k > 0 and the
product of the roots is -k < 0. So one root lam_+ > 0 and one lam_- < 0:
**e* is a hyperbolic saddle of the planar flow.** (Program:
`euler_point_is_a_saddle_in_the_shape_plane`.) With rho, the linearisation of
the E = 0 flow at (rho = 0, e*) has eigenvalues -v*/2 (rho direction),
lam_-, lam_+. This is U1 in the collinear slice: true, with one unstable
direction.

I do not need the stable manifold theorem. Section 4 gives the whole picture
by monotonicity.

## 4. The global dichotomy in the collinear slice

Cut the plane (th, w) into four quadrants by th = th* and w = 0:

    Q  = {th > th*, w > 0},    Q' = {th < th*, w < 0},
    A  = {th > th*, w < 0},    B  = {th < th*, w > 0}.

**Lemma 4.1 (Q and Q' are forward invariant, th is monotone there).**

Proof. In Q, th' = w > 0. On the edge th = th*, w > 0: th' = w > 0, the flow
goes into Q. On the edge w = 0, th > th*: w' = U~'(th) > 0 by Lemma 3.1, so
the flow goes into Q. So Q is forward invariant. Q' is the mirror image: on
w = 0, th < th*, w' = U~' < 0, and on th = th*, w < 0, th' < 0. QED.

**Lemma 4.2 (from A or B the flow enters Q or Q', or tends to e*).** Take a
point of A. There th' = w < 0 and w' = U~'(th) - v w/2 > 0 (both terms
positive). So th decreases and w increases. Two cases.

1. The orbit leaves A in finite tau. It can only cross w = 0 with th > th*
   (then it is on the edge of Q, and goes into Q by Lemma 4.1), or th = th*
   with w < 0 (then it is on the edge of Q', and goes into Q'). It cannot
   leave D (D is forward invariant).
2. The orbit stays in A for ever. Then th is decreasing and bounded below by
   th*, w is increasing and bounded above by 0. Both converge. The limit is
   an equilibrium of the flow. The only one in the closure of D is e*. So the
   orbit tends to e*.

B is the mirror image. QED.

**Theorem A (collinear dichotomy).** Let y be an E = 0 collinear state with
r' > 0. Then exactly one of these holds.

- (W) The (th, w) orbit of y tends to e*. This is the set W^s_E. Then the
  shape tends to the Euler shape.
- (Q) The orbit enters Q, stays there, and th(tau) is strictly increasing
  after that time. (Branch +.)
- (Q') The same with Q' and th decreasing. (Branch -.)

Proof. Existence of one of these: Lemma 4.2 and Lemma 4.1. Exclusivity: in
Q, th is strictly increasing and th > th* from the entry time, so th cannot
tend to th*. The case (W) needs w tending to 0 and th to th*. Q and Q' are
disjoint. A point on the edges (w = 0 or th = th*) goes into Q or Q'
immediately except e* itself. QED.

So the two sides of W^s_E are the two branches. W^s_E is a curve through e*
in the (th, w) plane, and a surface in (rho, th, w). It separates the
neighbourhood: on one side the orbit goes to Q, on the other to Q'. (That it
separates uses the stable manifold theorem for the saddle; the dichotomy
itself does not.)

**Corollary 4.3 (V contains non-stable points).** Let x be the Euler state
(rho_x, th*, 0). For delta > 0 let y_delta = (rho_x, th*, delta). It lies in D
for small delta, it is an E = 0 state, y_delta tends to x as delta tends to 0,
and y_delta is in Q (edge th = th*, w > 0, flow goes into Q). By Theorem A it
is not in W^s_E. The same with -delta for Q'. So **every neighbourhood of x in
the collinear E = 0 level contains states of both branches, and x is in
W^s_E.** No manifold theorem is used.

## 5. The fate of branch Q: a binary collision in finite time

Take an orbit that enters Q at tau_0. Let sigma = b - th > 0. It decreases.

**Lemma 5.1 (near the end b).** On the unit circle, with Jacobi coordinates
(Section 6), r_23 = sin(sigma)/sqrt(mu_23) for the unit configuration, where
mu_23 = m2 m3/(m2+m3). So

    U~(th) = kappa / sin(sigma) + U~_1(th),    kappa = m2 m3 sqrt(mu_23) > 0,

where U~_1 = m1 m2/r_12 + m1 m3/r_13 on the unit circle is continuous and
bounded on [b - s0, b] (body 1 stays at positive distance from the pair).
Hence there are 0 < c <= C and s0 > 0 with c/sigma <= U~ <= C/sigma for
sigma < s0.

**Lemma 5.2 (v is bounded).** In Q, dv/dth = v'/th' = w/2 and
w = sqrt(2 U~ - v^2) <= sqrt(2 U~). So v(tau) - v(tau_0) <=
(1/2) int sqrt(2 C/sigma) d th, which is finite. So v increases to a finite
limit v_c <= v(tau_0) + (1/2) int_{th_0}^b sqrt(2 U~) d th.

**Lemma 5.3 (th reaches b in finite tau).** First, sigma gets below s0
(added in the adversarial check; the first draft assumed it). In Q, U~' is
increasing (Lemma 3.1), so U~'(th) >= kappa0 := U~'(th_0) > 0 for th >= th_0,
where th_0 is the entry angle. With v <= v_max (Lemma 5.2),
w' = U~' - v w/2 >= kappa0 - v_max w/2, so w >= w_min := min(w(tau_0),
2 kappa0 / v_max) > 0 for all later tau (w cannot cross w_min from above).
Then th' >= w_min, and th would leave (a, b) in finite tau unless it reaches
b first. So th reaches b at some finite tau_c, and sigma passes below s0 on the
way. Second, for sigma < s0: since v is bounded by v_max,
w^2 = 2U~ - v^2 >= 2c/sigma - v_max^2 >= c/sigma for sigma small. So
sigma' = -w <= -sqrt(c) sigma^(-1/2), thus (sigma^(3/2))' <= -(3/2) sqrt(c).
sigma hits 0 at a finite tau_c.

**Lemma 5.4 (true time and size).** rho' = -rho v/2, so r' = r v (in tau), and
v is bounded, so r stays finite on [tau_0, tau_c]. Since v > 0, r increases,
so r >= r(tau_0) > 0. So the collision at tau_c has finite positive r. The
true time t_c = int r^(3/2) dtau is finite.

**Theorem B (fate of Q).** Every collinear E = 0 orbit with r' > 0 and not in
W^s_E ends, in finite time t_c, in a **binary collision** of an adjacent pair,
at positive overall size r_c = r(t_c). Branch Q gives the pair (2,3). Branch
Q' gives the pair (1,2). There is no triple collision, and the shape does not
tend to a CC. The shape is monotone on the branch.

(This is the collinear statement. It uses only (M) and Lemmas 3.1, 4.1, 4.2.)

## 6. The pair energy at the collision, and the third body is far

Jacobi coordinates for the pair (2,3): xi_p = sqrt(mu_23) (x3 - x2) is the
pair coordinate, xi_R = sqrt(mu_{1,23}) R is the other, with R the distance
from body 1 to the centre of mass of 2 and 3 and mu_{1,23} =
m1 (m2+m3)/M. The kinetic energy is (xi_p'^2 + xi_R'^2)/2, and I = xi_p^2 +
xi_R^2. With q = r (cos al, sin al) in these coordinates (al = sigma up to a
fixed sign and shift), the pair energy is

    h_23 = mu_23 (x3' - x2')^2/2 - m2 m3/r_23.

Using E = 0:  **h_23 = - mu_{1,23} R'^2 / 2 + m1 m2/r_12 + m1 m3/r_13.**    (H)

Now

    sqrt(mu_{1,23}) R' = r' cos al - r al' sin al
                       = r^(-1/2) (v cos al - w sin al).

Near the end, sin(sigma) w <= sigma sqrt(2C/sigma) = sqrt(2 C sigma), which
tends to 0. So (using Lemma 5.2) the right side tends to r_c^(-1/2) v_c.
The potential term of (H) equals U~_1(th)/r, and U~_1 tends to the finite
value U_b = m1 (m2+m3) sqrt(mu_{1,23}) (at sigma = 0, R = r/sqrt(mu_{1,23})).
So

    **h_23(t) -> (U_b - v_c^2/2)/ r_c   as t -> t_c.**

(In the program: named sorry `pair_energy_limit_at_binary_collision`. The
steps above are the whole proof.)

**Lemma 6.1 (the key inequality).** For every th in (a, b), U~(th) > U_b. In
particular U~(th*) = min U~ > U_b. The same with U_a, the value at the other
end, in place of U_b.

Proof. For m2, m3 and a = r_12, b = r_13 (a < b in the order 1,2,3),
(m2/a + m3/b)(m2 a + m3 b) >= (m2+m3)^2, equality only for a = b. This is the
program theorem `jensen_two_terms`. So m2/a + m3/b >= (m2+m3)/R, with
R = (m2 a + m3 b)/(m2+m3), the distance to the centre of mass of 2 and 3.
Hence m1 m2/r_12 + m1 m3/r_13 >= m1 (m2+m3)/R. Next I >= mu_{1,23} R^2, so
sqrt(I) >= sqrt(mu_{1,23}) R. On the unit circle:

    U~ >= m1 (m2+m3)/R + m2 m3 /r_23 >= m1(m2+m3) sqrt(mu_{1,23}) = U_b,

and the second inequality is strict since m2 m3 / r_23 > 0. (The step with R
uses sqrt(I) = 1, so R <= 1/sqrt(mu_{1,23}), which gives 1/R >=
sqrt(mu_{1,23}).) The other end is the same by symmetry. QED.

Equal masses: U~* = (5/2) sqrt 2, U_b = 2 sqrt(2/3). Squares 25/2 and 8/3.
Program: `equal_mass_end_value_below_euler_value`.

**Theorem C (bound pair and far third body).** Let U_max = max(U_a, U_b) < U~*.
Let N = {y in the collinear E = 0 level near x : v(y)^2 > 2 U_max}. N is an
open neighbourhood of x (v(x)^2 = 2 U~* > 2 U_max). Take y in N, not in
W^s_E, in branch Q (resp. Q'). Then:

1. By (M), v_c >= v(y), so v_c^2 > 2 U_b. By Section 6 the limit of h_23 is
   **strictly negative**. So there is t_1 < t_c with h_23 < 0 on (t_1, t_c).
2. The distance of body 1 to the pair is R = r cos(al)/sqrt(mu_{1,23}) >=
   r(y) cos(al)/sqrt(mu_{1,23}) at all later times. Moreover for R* > 0 there
   is a neighbourhood N(R*) of W^s_E in N such that, for y in N(R*) not in
   W^s_E, the time t_1 can be taken with R > R* on (t_1, t_c). Reason:
   fix tau_1 with rho(tau_1) small on the Euler orbit. For y close to
   W^s_E the orbit stays close to a point of W^s_E up to tau_1 (continuity
   on a compact tau interval; W^s_E orbits satisfy rho' = -rho v/2 with v
   bounded below by v(y) > 0). So rho(tau_1) is small and r(tau_1) is large.
   After tau_1, r increases.
3. The shape stays on the branch: th monotone in Q, th > th*.

So, in the collinear slice: **for every R* the set of y in N not in W^s_E for
which the orbit reaches a bound pair (h_23 or h_12 < 0), with the third body
at distance > R*, and ends in a binary collision, is nonempty and accumulates
at every point of W^s_E in N, in particular at x.**

Nonemptiness for the neighbourhood: take y_delta of Corollary 4.3 with small
delta. Then the time to leave a compact neighbourhood of e* tends to infinity
as delta tends to 0 (continuity of the flow, e* is an equilibrium), so
r(tau_1) is as large as I like.

## 7. Corollary: no open certificate of clearance near the Euler orbit

**Corollary D.** Let x be as above, in the planar (or spatial) three-body
problem at E = 0, and d > 0. Every neighbourhood V of x in {E = 0} contains
a nonempty **open** set of states y whose orbit has a distance r_ij(t) <= d
at some finite time. Hence no open set containing x certifies "never within
d". (This is the lemma f3-no-open-clearance-near-euler-cp.)

Proof. Take V. Choose y_0 in V, collinear, in branch Q, in N (Corollary 4.3
and Theorem C). By Theorem B its orbit has r_23(t) -> 0 at a finite t_c, and
the flow in the full problem is smooth for t < t_c (no collision before).
Choose t' < t_c with r_23(y_0, t') < d/2. The map y -> state at time t' is
continuous at y_0 in the full phase space. So there is a ball around y_0, in
V, whose orbits have r_23(t') < d. QED.

The proof uses no L, no spin estimate, no Kepler bound, no regularisation.
The Kepler bracket (Claim K of the parent note) is not needed for this
statement. It would be needed to say something about the *form* of the
encounter (a pericentre), not for NEAR(d). The corollary holds for every
rational or irrational x, and for every neighbourhood in the planar problem
with arbitrary L. It removes U1 and U2 from the parent reduction, if the
parent meant NEAR(d). If the parent needs a statement about **every** y not
in the planar W^s_E, the open statements of Section 8 remain.

A note on what Corollary D does not do: it does not show the planar E = 0
states near x all have NEAR(d). It shows a nonempty open subset of every
neighbourhood has it. That is exactly what "no open certificate" needs.

## 8. The planar L = 0 slice: what stays open

Take planar states with L = 0. The reduced flow is the same with the circle
replaced by the shape sphere S (a sphere with three collision points removed).
Equation (M) holds with w^2 replaced by |w|^2 in the shape metric (the same
computation; derived here, not re-derived in the program). Two statements:

**P1 (index of the Euler point).** The Hessian of U~ at the Euler point on S is
positive along the collinear circle (Lemma 3.1) and **negative** in the
transverse direction. Then in the planar L = 0 infinity manifold e* has
exactly one unstable direction (lam_+, along the collinear circle), the
transverse eigenvalues have negative real part (damped), and W^s_E has
codimension one. Status: **not proved here**. Known to me only from Morse
counting: S minus three points has Euler characteristic -1, with two
Lagrange minima, so three saddles; an Euler point cannot be a minimum or
maximum if the three are nondegenerate. Joins J6. I do not assert it.

**P2 (lambda lemma and exit).** Given P1, an orbit near x not in W^s_E leaves
a small ball around e* near the unstable manifold branch, and then follows
the collinear heteroclinic to the collision end for any finite time before
the collision. Then continuity gives: bound pair (h < 0) with spin c
small (c is zero for the collinear orbit, and continuous), third far.
Status: **standard in form, not shown.** J4.

What is proved in the plane (L = 0), without P1:

**Proposition E (speed excludes lower CCs).** In the plane with L = 0, along
every orbit, v' = |w|^2/2 >= 0 (as in (M)). Take x as above. Let K be any
critical point (CC) of U~ on S with U~(K) < U~(Euler at x). Then no
E = 0 orbit with v(y)^2 > 2 U~(K) has K as a limit shape. Proof: along an
orbit tending to a CC with zero shape velocity, v tends to sqrt(2 U~(K)),
but v is nondecreasing from v(y) > sqrt(2 U~(K)). QED.

The Lagrange points are the global minimum of U~ and the other CCs
are strictly higher. Proof: U = P sum p_ij / r_ij with weights p_ij =
m_i m_j / P, sum p_ij r_ij^2 = M I / P. Convexity of t -> t^(-1/2) gives
U sqrt(I) >= P sqrt(P/M), with equality iff all r_ij are equal. So U~_L < U~_E
strictly for every Euler CC E. Hence Lagrange cannot be the limit shape of any
y in N: this is the "exclude Lagrange" claim of the task, proved for L = 0
and for N small. A different Euler CC E' with U~(E') > U~(E) is **not**
excluded by this argument. The planar claim that nearby non-stable orbits do
not tend to any CC therefore stays open as P3 (it needs the shape-sphere
argument that the parent note gives to a separate lemma).

With L != 0 small: v' = |w|^2/2 + (centrifugal term >= 0), so v is still
nondecreasing; I have not checked the blow-up equations with L. Not claimed.

## 9. Evidence and what the program checks

Float run (evidence only). Equal masses, x = (-a, 0, a), a = 1, E = 0 homothetic
velocity, body 2 given an extra speed delta, then the velocities rescaled to
E = 0. Direct integration (DOP853, rtol 1e-12) until a gap is 1e-6:

    delta      time of collision   pair   h_pair        R (third body)
    1e-1       15.7                (2,3)  -0.222        20.0
    1e-3       1.76e3              (2,3)  -8.8e-3       457
    1e-6       2.01e6              (2,3)  -1.3e-4       5.0e4
    -1e-6      2.01e6              (1,2)  -1.6e-4       5.0e4
    1e-9       did not collide by 1e8 (cut off)

h is negative and R is large, both signs of delta give the two branches. h and
R scale as the theory predicts (h ~ 1/r_c, R ~ r_c). The smallest delta is a
time-out, not a counterexample (the orbit stays near e* for a long time).

Program `r2-g7-f3-U2-unstable-branch-near-binary.chem.py` checks:
`speed_is_monotone`, `jensen_two_terms`, `euler_point_is_a_saddle_in_the_shape_plane`,
`equal_mass_end_value_below_euler_value`. Three named sorries:
convexity (Section 3), planar extension (Section 8), pair-energy limit
(Section 6). Run `--sorries` on it to list them.

## 10. Corrected statement, and sub-lemmas

**U2 (corrected, collinear slice, proved by hand).** Fix masses, d > 0, R* > 0.
Let x be an Euler homothetic E = 0 state, L = 0, collinear. There is a
neighbourhood N of x in the collinear E = 0 level (v(y)^2 > 2 max(U_a, U_b))
such that:

1. W^s_E (the states whose shape tends to the Euler shape) is the set of
   orbits whose (th, w) orbit tends to e*. Every neighbourhood of x contains
   states not in W^s_E, on each of the two sides.
2. Every y in N not in W^s_E has an orbit that stays on one branch (shape
   monotone), ends in a binary collision of an adjacent pair at a finite time
   and positive size, and has h_pair < 0 for all t near the collision.
3. For y in N close enough to W^s_E, the third body is farther than R* from the
   pair from some time on before the collision.
4. No orbit in N not in W^s_E has a CC as limit shape (collinear).
5. (Corollary D) every neighbourhood of x in the planar or spatial E = 0 level
   contains a nonempty open set of states with a distance at most d.

**Not proved:** the planar W^s_E dichotomy for all planar y (P1, P2), and
that no planar orbit near x tends to a *higher* Euler CC (P3).

## 11. Sublemmas, joins, and what to audit

1. (M): v' = |w|^2/2 from the blow-up equations. Hand derivation of the
   equations in Section 2 is the one place to audit line by line.
2. Lemma 3.1: Hess U >= 0 on a chamber, g'' = -g, Euler relation.
3. Lemma 5.1: the form U~ = kappa/sin(sigma) + bounded, from the Jacobi split.
4. Section 6: the limit of h_23, the vanishing of w sin(al).
5. Lemma 6.1: the strict inequality U~ > U_b.
6. Corollary D: continuity of the flow up to t' < t_c.

Hand joins that no program checks: items 1 to 6, and the identification of
the E = 0 collinear level with the (rho, th, w) set (Section 2).
