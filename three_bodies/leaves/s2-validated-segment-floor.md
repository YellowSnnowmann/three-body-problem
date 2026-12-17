# S2 lemma: validated segment floor

Serves node S2 of `LEAF_B.md`, kind computation.
Status: **proved-conditional** (adversarial check: sound-with-fixes; the
regularised form for the spatial case was not written, only Form 1 covered 3D; since
2026-12-17 Part G writes and checks it).
The algebra of the regularised system is checked
by `s2-validated-segment-floor.totum.py`. The convergence argument is a hand proof.

## Joins made by reading, and sources

- Hand join: the planar and spatial three-body fields are real analytic off
  collisions, so the flow exists and is analytic on the collision-free window.
  Textbook, not read here.
- Hand join: Picard-Lindelof a priori enclosure, Lagrange remainder of Taylor
  series, mean value form of an interval extension, Gronwall. Textbook, not read here.
- Hand join **J-KS** (2026-12-17), for Part G: a rate in t is the KS rate over r (dt/ds = r > 0);
  the four constraints stay 0 from a start where they are 0 (their rates are 0, or a multiple
  of themselves), and sg_i > 0 by continuity, so sg_i = 1/rho_i; then P = m3 (B - A) is the
  tide and -(M/kappa)(m1 A + m2 B) is Y'' by the two Jacobi identities (one component, the same
  in each); L(u) is the KS matrix of `p1-certified-prefix`, row by row, so its lift of a start
  applies; no fixed point and monotone time as in Part F.
- Hand join: Levi-Civita (planar) and Kustaanheimo-Stiefel (spatial) regularisation.
  Textbook, not read here. The planar equations are derived below and checked by the
  program. The spatial system is written and checked in Part G (since 2026-12-17).
- Hand join: the crossing function f (from `s2-transversal-exit-section.md`) is
  analytic near T* with f' > 0 there. That note was read. Its hypotheses H-lab and
  H-simple are inherited, not checked.
- Hand join **J-a7** (2026-12-17): Part E is a7's `validated_enclosure_converges` for the
  field of Part A on the compact tube K (no collision on K), the start box of Part B and the
  horizon T0; Part D is a7's `transversal_first_crossing_enclosure` with g = f - S^2, t* = T*
  (first and transversal by HYP): a7's bracket is the choice of the last step, and a7's
  section box is the exit box. a7's joins J5 to J7 are relied on.
- Hand join: the Jacobi form of the equations. The program checks one component.
- Repo: `settled_by.totum.py` and `three_body_ellipsoid.totum.py` headers were read.
  Their step-by-step Taylor solver is the same idea as Part C. Soundness of that
  solver is a hand join per note 37. Nothing here rests on it.
- Notes 37-b-transit and 89-b-binary-clock: not read. Nothing rests on them.
- Float runs: none made. Nothing here is a float result.

## Problems with the statement as given

1. **The regularisation is not needed for existence.** On the segment all gaps
   are > d. The Cartesian field is polynomial after adding the variables
   rho_ij = 1/r_ij (Part A). A validated integrator exists with no regularisation.
   Regularisation only buys larger steps near a close pair. So the lemma is
   proved in two forms. Form 1 (Cartesian) is the proof. Form 2 (regularised) is
   the same proof run on a second polynomial field.
2. **T* is not rational.** "0=t_0<...<t_N=T*" cannot hold with rational t_N in
   general. The correct form is: rational t_0<...<t_{N-1}, then a rational time
   interval [t_N^-, t_N^+] that contains the unique crossing time, and an exit
   box that contains the state for every time in it. See Part D.
3. **The regularised start is not rational.** Levi-Civita needs w with w^2 = q.
   The square root of a Gaussian rational is not a Gaussian rational. So the
   start is a small rational box around w, not a point. The width of the output box
   is then at least the width of this box times a Lipschitz factor. The statement
   "for every eps" is still true, since the input box can be shrunk first. Part B.
4. **"The enclosure of the min of each gap" is over the segment, not at steps.**
   It is the lower bound of the gap over a box that contains the trajectory for
   the whole step, not only at its ends. See Part C.
5. **Exit crossing is not the end of the hypothesis.** T* is given as the first
   crossing and transversal. Without f' > 0 (grazing) there is no interval Newton,
   and the exit box is not obtainable by this method (Part D).
6. **Transfers inside the segment.** A change of the close pair inside [0,T*] needs
   the Jacobi change of `s2-jacobi-change-map`. The change is exact and linear in
   Cartesian data, so Form 1 has no problem. Form 2 must re-take a square root
   at each change, with a new input box (Part B).

## Setup

Positions x_i in R^2 (planar), masses m_i > 0, G = 1 (or the file's G, which only
scales the equations). Centre of mass at rest. gap_ij = |x_i - x_j|.
Hypothesis (HYP): the exact orbit x(t) exists on [0,T*], and every gap_ij(t) > d
there. Then by compactness

    m := min over t in [0,T*] and pairs of gap_ij(t)  >  d.

Put eta := m - d > 0. This is the only quantity that enters the step size.

## Part A. A polynomial field with no singularities on the segment

Add rho_ij with rho_ij * r_ij = 1. Then

    x_i' = v_i
    v_i' = sum_{j != i} m_j rho_ij^3 (x_j - x_i)
    rho_ij' = - rho_ij^3 (x_i - x_j) . (v_i - v_j)

The right side is a polynomial of degree 4. It has no division. The constraint
rho_ij^2 r_ij^2 = 1 is invariant: with c = rho^2 N - 1 and N = |x_i-x_j|^2 one has
c' = -2 rho^2 (d.e) c. This is checked in the program
(`the_inverse_distance_constraint_is_invariant`). So c(0) = 0 gives c = 0 for
all time, and rho = + 1/r (the sign is fixed by continuity, rho(0) > 0, rho never 0
in finite time since rho' is polynomial in bounded variables on the segment).

The Taylor coefficients x^[k] of the solution at a point are computed by the
Cauchy product recurrence

    x^[k+1] = F(x)^[k] / (k+1),

in exact rational arithmetic. Each is a rational polynomial in the start x.

## Part B. The start box

For Form 1 the positions and velocities are rational, but rho_ij(0) = 1/|x_i - x_j|
is in general irrational (a square root of a rational). So the Form 1 start is also a
small rational box: positions and velocities as points, rho_ij in a rational
interval containing 1/r_ij (bisection on squares). Its width delta can be any
positive number. The Part E bound has delta in it.

For Form 2 (Part F) the start needs w with w^2 = q0 = q0r + i q0i. A rational
box that contains it: with a = |q0| enclosed by a rational interval [a-, a+]
(bisection on rational squares, a^2 = q0r^2 + q0i^2), put

    Re w in sqrt([(a- + q0r)/2, (a+ + q0r)/2]),
    Im w in sign(q0i) sqrt([(a- - q0r)/2, (a+ - q0r)/2]),

each real square root enclosed by rational bisection (clamp the lower end of each
radicand at 0, since a- may lie below |q0r|). This is a rational box
of any width delta > 0. The other root is -w and gives the same q(t), so one root
suffices. From w, omega = conj(w) qdot / 2 and the state variable
ep = (2|omega|^2 - kappa)/|w|^2 are rational functions of w. They are evaluated
by interval arithmetic with the box, a width O(delta).

## Part C. One validated step, and its step size

Let B = [x_j] be a rational box in R^n (n = number of state variables) that
contains x(t_j) and h > 0 a rational.

**(C1) A priori enclosure (Picard).** Let F be the polynomial field. If a box D
with B subset D satisfies

    B + [0,h] * F(D)  subset  D    (interval arithmetic, exact rationals),

then for every start in B the solution exists on [0,h] and stays in D. This is
the Banach fixed point argument on the Picard operator on C([0,h], D). Hand join,
textbook.

**(C2) Taylor step with remainder, order p >= 1.**

    x(t_j + h) in  sum_{k=0}^{p} h^k x^[k](B)  +  h^{p+1} x^[p+1](D)

by Lagrange's remainder in each component at an intermediate state, which lies
in D by (C1). Evaluation by interval arithmetic gives a rational box B'.

**(C3) Mean value form against the wrapping effect.** Let c be the centre of B,
Phi_p the polynomial of (C2) without remainder, J(B) an interval enclosure of
its Jacobian by automatic differentiation. Then

    x(t_j+h) in Phi_p(c) + J(B)(B - c) + h^{p+1} x^[p+1](D).

The box has width vector w' with w' <= |J|(B) w + 2 h^{p+1} r(D). Here |J| is the
entrywise upper magnitude and r(D) the radius of x^[p+1](D).

**(C4) Gap floor over the whole step.** D contains the trajectory over all of
[t_j, t_j+h]. So

    lowgap_ij := min over y in D of |y_i - y_j|

is a rational lower bound of the gap over the whole step. This is exact
for a box: the box distance, a rational computation (square root avoided by
comparing squares with d^2). A gap minimum that falls strictly inside the
step needs no special case: it is not located, it is bounded. The step is
accepted only when lowgap_ij > d for all pairs.

**(C5) Step size control (stated).** Fix a rational tolerance tau > 0 and
the target eta. Start with h = h_prev. Reject and halve h until all three hold:

1. the Picard inclusion of (C1) holds with D = B + [-1,1] * (2 M h) where M is
   the sup norm of F on a first guess box (a standard ladder: D grows by the
   result until it is a fixed point, at most K tries, else halve h);
2. the width of D in each position variable is at most eta/4 (then
   2 sqrt(3) eta/4 < eta, so the gap floor of (C4) holds in the plane and in space);
3. the remainder width 2 h^{p+1} r(D) is at most tau h / T0, with T0 a rational
   upper bound of T*.

Accept, set t_{j+1} = t_j + h and B_{j+1} = B' from (C3). Halving terminates
(Part E) because (1) holds for all small h (the field is bounded on a compact
tube), (2) holds for h <= eta/(16M), (3) holds for h^p small. If h would pass
the last time T0, shorten it. Doubling after an easy step is allowed and does
not affect the proof.

**Tangent-in-time case.** The step may contain a time at which some gap is at
its minimum and equals m exactly, with gap' = 0 there. Nothing special happens in
(C1)-(C4). The condition (C4) only needs lowgap > d, which holds as soon as
radius(D) < eta/2, because for y in D and the true state x(t) in D,
|y_k - x_k| <= wD in each coordinate (wD the largest coordinate width of D), so
|gap(y) - gap(x(t))| <= |y_i - x_i| + |y_j - x_j| <= 2 sqrt(n) wD (n = 2 or 3), and
gap(x(t)) >= m = d + eta. So wD < eta/(2 sqrt(n)) suffices, e.g. wD <= eta/4.
(An earlier draft said radius < eta/2 and radius <= eta/4. Both mistook the
distance between two points of a box for its radius; they are false.) If
the exact minimum of the gap over the step is wanted (a sharper rational
interval for it), take the Taylor model of gap^2(t) in s = t - t_j, a polynomial
of degree 2p plus a remainder. Isolate its critical points by Sturm on the
rational derivative polynomial, evaluate at those and at the ends, and widen by
the remainder. A double root of the derivative is found as an isolating interval
with the Sturm sequence of the squarefree part. That bound is above the true
minimum minus the remainder, so it is again > d for small h.

## Part D. The exit step

Let f be the crossing function (R^2 on the branch of the hysteresis label that is
active at T*; H-lab, H-simple inherited). Let N-1 be the first step with
f(B') possibly >= S^2 (the box straddles or passes). Then use the Taylor model of
f in s on the last step:

    f(x(t_{N-1} + s)) = P(s) + remainder, s in [0,h].

Transversality f'(T*) > 0 gives (for small h and small widths) a rational
interval of s on which P' - |remainder'| > 0, so P - S^2 + remainder crosses 0
exactly once. Interval Newton (Moore-Krawczyk) on that interval converges to an
interval [s-, s+] that contains the unique root, with width tending to 0. The exit
box is the C3 box evaluated over [t_N^-, t_N^+] = t_{N-1} + [s-, s+]. Its width is
at most (width of the state box) + |x'| (s+ - s-), which tends to 0.

**Choice of the last step.** A step flagged by f(D_j) >= S^2 need not contain T*,
because D_j is an enclosure and not the trajectory. So the last step is taken as
follows. From the last box B_j certified with f < S^2 on the step, take a step of
length h_last with the Taylor model of f certified: P(s) - |rem| > S^2 at s = h_last,
and P' - |rem'| > 0 on [0, h_last]. This exists because f' > 0 at T* and the orbit
continues analytically past T* with all gaps > d on a neighbourhood (the gap
floor is strict at the closed end T*, so by continuity it holds a little beyond).
The hypothesis (HYP) is only on [0,T*]; the overshoot uses this continuity, and
the Picard box (C1) is taken over [0,h_last] with the same check (C4). Then the
Newton root lies inside [0,h_last].

If the crossing is not transversal (grazing) the interval Newton may fail. This
is the case that `s2-transversal-exit-section` excludes.

## Part E. Proof that eps can be achieved

Fix the exact orbit. Let K = {y : |y - x(t)| <= r for some t in [0,T*]}, a compact
tube in the extended state space. Pick r so small that on K all gaps are > d + eta/2,
all rho_ij are within a factor 2 of 1/gap, and so on. Constants on K:

- M: bound of |F|; L: bound of the matrix norm (infinity norm) of |DF|;
- C: bound of the (p+1)-th Taylor coefficient on K, in the infinity norm.

For h <= h0(r, M, L, p) one has ||J(B) - I||_inf-magnitude <= h L (1 + O(h)),
so ||w'||_inf <= (1 + 2 L h) ||w||_inf + 2 C h^{p+1} by (C3), for any box B inside the
tube. Induction: if ||w_j||_inf + 2 M h <= r, then D_j is in K, so the step is
valid. Unrolling with N = T0/h steps

    ||w_N||_inf <= e^{2 L T0} ( delta + 2 C T0 h^p ).

Choose h and delta so the right side is < min(r/2, eps/2); then the induction
holds in every step (the box never leaves the tube, the Picard inclusion holds,
all gaps > d by (C4)). So (i) holds, with all D_j of coordinate width <= eta/4 and (ii) holds
for the exit box after Part D (width <= width of the state box + a small
multiple of the time width). The uniform steps used here do satisfy (C5) once h
is small. The adaptive loop of (C5) is at least as fine, so it terminates with
the same bound.

This is the hand proof. The program had it as the sorry
`validated_enclosure_width_tends_to_zero`; since 2026-12-17 that theorem is a7's
`validated_enclosure_converges` (join J-a7), which calls the (E) half of
`b4-f-foundations-validated-tracking`. The Gronwall constants are not tabulated.

**Statement as proved.** Let (HYP) and the transversal exit hold. For every
eps > 0 there is a rational h, order p, rational start box, and a finite list
of rational boxes B_0,...,B_{N-1} with a priori boxes D_j, and exit box
B_exit of width < eps, such that all the interval checks in (C1)-(C5), (D) pass
in exact rational arithmetic, each lowgap_ij(D_j) > d, and the true orbit
lies in these boxes. The checks are finite (N finite, each a rational
polynomial evaluation). The correctness of each check is hand join (C1)-(C3).

## Part F. The regularised planar system (Form 2)

Pair (1,2) is close. Jacobi variables: q = x2 - x1, Y = x3 - (m1 x1 + m2 x2)/kappa,
kappa = m1 + m2, a = m2/kappa, b = m1/kappa. The distances to the third body are

    rho1 = |Y + a q| = |x3 - x1|,    rho2 = |Y - b q| = |x3 - x2|.

Write A = (Y + a q)/rho1^3, B = (Y - b q)/rho2^3. Newton gives (checked in the
program, one component, `pair_acceleration_has_the_third_body_tide` and
`far_body_acceleration_in_jacobi_form`):

    q'' = - kappa q/|q|^3 + P,     P = m3 (B - A)
    Y'' = - (M/kappa)(m1 A + m2 B)

Complex form: q = q1 + i q2 and Y complex. Put q = w^2, dt = |w|^2 dtau, ' = d/dtau,
omega = w'. Let ep be the osculating Kepler energy, ep = |qdot|^2/2 - kappa/|q|.

**The regularised system** (state w, omega, ep, Y, V = dY/dt, t, sigma1, sigma2,
where sigma_i = 1/rho_i):

    w'   = omega
    omega' = (ep/2) w + (1/2) w conj(w)^2 P
    ep'  = 2 Re( conj(w omega) P )
    Y'   = |w|^2 V
    V'   = - (M/kappa) |w|^2 (m1 A + m2 B)
    t'   = |w|^2
    sigma1' = - sigma1^3 Re( conj(Y + a w^2) (Y' + 2a w omega) )
    sigma2' = - sigma2^3 Re( conj(Y - b w^2) (Y' - 2b w omega) )

with A = (Y + a w^2) sigma1^3, B = (Y - b w^2) sigma2^3, P = m3 (B - A).
It is polynomial: no division, no 1/|w|^2.

**Where the singular term went.** The Hamiltonian is H = |p_q|^2/(2n) + |P_Y|^2/(2f)
- m1 m2/|q| + U3, n = m1 m2/kappa, f = kappa m3/M, with U3 the two tide terms. The
regularised Hamiltonian is K = |q| (H - E) with q = w^2, p_q = p_w/(2 conj(w)). Then
|q| |p_q|^2/(2n) = |p_w|^2/(8n), the Kepler term |q| m1 m2/|q| = m1 m2 is a constant,
and the tide term is |w|^2 U3 which is bounded. The term 1/|w|^2 is gone.
The system above is the second-order form of K. The program does not check the
Hamiltonian form. It checks the second-order form against q'' (next).

**It is the right system.** With ep given by the constraint

    c0 := ep |w|^2 - 2 |omega|^2 + kappa  =  0,

one has (program: `regularised_equation_gives_the_original_second_derivative`)

    N (2 omega^2 + ep w^2) - 4 Re(conj(w) omega) w omega + kappa w^2 = c0 w^2   (N=|w|^2)

and (`q_second_derivative_with_the_perturbation`)

    q'' = 2 omega^2 + 2 w omega' = 2 omega^2 + ep w^2 + |w|^4 P.

From q' = 2 w omega, qdot = 2 w omega/|w|^2, q . qdot = 2 Re(conj(w) omega), and
q'' = (q . qdot) qdot + |q|^2 qddot, one gets with c0 = 0 exactly
qddot = - kappa q/|q|^3 + P. So solutions of the regularised system with c0 = 0
give solutions of the original equation, after the time change.

**c0 is conserved by the flow** for any P, with no use of c0 = 0 in the proof
(program: `the_energy_constraint_is_conserved`, c0' = 0 as a polynomial
identity). So c0(0) = 0 gives c0 = 0. Likewise c1 = sigma1^2 |Y + a q|^2 - 1 has
c1' = -2 sigma1^2 (d.e) c1, so it stays 0, and the same for sigma2.

**No new fixed points on the segment.** The t-component of the field is
t' = |w|^2 = |q| = r_12 >= m > d > 0 on the segment. So the whole field is
non-zero there: no fixed point. The map w -> w^2 is a local diffeomorphism
where w != 0 (derivative 2w), and it is 2:1, w and -w giving the same q, so no
point of the segment is created or identified except by the sign of w, which is
fixed by continuity. The field has zeros only at w = 0, the collision manifold,
which the orbit does not touch on [0,T*] since |w|^2 = r_12 >= m. The same
holds for the third-body terms: sigma_i = 1/rho_i is finite as rho_i >= m.

**The time rescaling is monotone.** dt/dtau = |w|^2 >= m > 0 and continuous, so
t(tau) is a C^1 increasing bijection from [0,tau*] onto [0,T*], with inverse
dtau/dt = 1/|q|. Its length is tau* = int_0^{T*} dt/|q| in [T*/R_max, T*/m],
where R_max is the maximum pair distance on the segment. Hence a finite number
of regularised steps reaches t = T*. The crossing time T* is the root of
t(tau) = T*, or better the crossing of f in the regularised variables, which
has the same transversality (f' w.r.t. tau equals |w|^2 f' w.r.t. t > 0).

**Validated enclosure for Form 2.** Run Part C on this field. In (C4) the gap of
pair (1,2) is |w|^2 (a polynomial), and the gaps to body 3 are 1/sigma_i (take the
lower bound via sigma_i upper bound, or via |Y +- ..| directly). Part E applies
with the same proof: a polynomial field, no singularity on the tube. The start box
comes from Part B. The conserved quantities c0, c1, c2 are tested in each box as a
sanity check, not as a proof step.

**Benefit of regularising.** Form 1 has the step bound h <~ eta/M with M ~ the
largest speed. Near a close pass, speed ~ sqrt(kappa/r), so h ~ r^{3/2} must shrink.
In tau the field is bounded by a constant on the segment, so h_tau does not shrink.
This is an efficiency remark, not part of the proof.

## Part G. The spatial case

Form 1 (Part A) works in R^3 verbatim. Form 2 uses Kustaanheimo-Stiefel: q in R^3
is the image of u in R^4 by the KS map, dt = |q| dtau, |q| = |u|^2, with the KS bilinear
relation (an antisymmetric bilinear form in u and u' set to 0, for example
u4 u1' - u3 u2' + u2 u3' - u1 u4' = 0; the sign pattern depends on the chosen map
and is not checked here; sum of u_i u_i' is not it). The same method gives a polynomial
field, no fixed points where |u|^2 = r_12 >= m, and monotone t. The explicit system
is not written here and not checked. It was a named sorry in the program,
`spatial_ks_equations_with_third_body`. The Form 1 proof covers the spatial claim
completely, so this did not weaken the lemma, it only left the optional
regularised form for 3D unwritten.

**Written and checked (2026-12-17).** State `u, w` in R^4, `h`, `Y, V` in R^3, `t`, `sigma1`,
`sigma2`; KS time `s`, `x = L(u) u`, `r = |u|^2`, `a = m2/kappa`, `b = m1/kappa`:

    u'   = w
    w'   = (h/2) u + (r/2) L(u)^T P
    h'   = 2 (L(u) w) . P
    Y'   = r V
    V'   = - (M/kappa) r (m1 A + m2 B)
    t'   = r
    sigma_i' = - sigma_i^3 d_i . d_i',   d1 = Y + a x,  d2 = Y - b x

with `A = d1 sigma1^3`, `B = d2 sigma2^3`, `P = m3 (B - A)`, and `P` written with a fourth entry
0. In KS time `x' = 2 L(u) w`, so `d1' = r V + 2a L(u) w`, `d2' = r V - 2b L(u) w`. The program
checks, for every state: `L(u) u` has fourth entry 0 and `d1, d2` move as written
(`the_spatial_ks_pair_lands_in_space_and_the_far_gaps_move_as_written`); `ell' = 0`, `c0' = 0`
(`c0 = h r - 2|w|^2 + kappa`), `c_i' = -2 sigma_i^2 (d_i . d_i') c_i` (`c_i = sigma_i^2 |d_i|^2 - 1`)
(`the_four_constraints_are_kept_with_the_third_body`); and, off a collision, in physical time,
`x'' = -kappa x/r^3 + P + (c0 x + 4 ell L(u) J w)/r^3`, `Y' = V`,
`Y'' = -(M/kappa)(m1 A + m2 B)`, `t' = r`
(`the_spatial_ks_system_is_newton_for_the_pair_and_the_far_body`). With the KS identities and
the lift of a start of `p1-certified-prefix`, reused, and the two Jacobi identities at the top,
this is `spatial_ks_equations_with_third_body`, joined by reading J-KS. The field has no
division but by the constant `kappa`.

## What is proved and what is not

Proved, as hand proof with textbook joins (C1)-(C3), Gronwall:
- For every eps, an exact rational validated enclosure exists, with the gap floor
  over each whole step strictly above d (Parts A, C, E), and an exit box of width < eps
  (Part D). This is Form 1 and covers the planar and spatial case.
- The step size control, including a step that contains a gap minimum.

Checked by the program (exact polynomial identities, planar, one component for Jacobi):
- Jacobi form of the pair and far-body accelerations;
- the regularised second derivative is the original one when c0 = 0;
- c0 is conserved; the inverse-distance constraint is conserved;
- (2026-12-17) the spatial KS system with the third body: its constraints are kept and it is
  Newton for the pair and the far body (Part G).

Hand proof: no fixed point, monotone time (Part F), all because
dt/dtau = |w|^2 >= m > d.

Not shown here. Since 2026-12-17 the program has no sorry of its own (join J-a7):
- `validated_enclosure_width_tends_to_zero` (the Gronwall estimate, Part E) is a7's
  `validated_enclosure_converges`, which calls the (E) half of
  `b4-f-foundations-validated-tracking` (its J1, J2, J3 are named sorries there);
- `exit_time_enclosure_by_interval_newton` (Part D) is a7's
  `transversal_first_crossing_enclosure`: the choice of the last step is a7's narrower sorry
  `a_certified_bracket_of_the_first_crossing_exists`; interval Newton on it is section 3 of
  validated-tracking (its J2, J4, J5 are named sorries there); the exit box width
  w + 2 M d <= eps is checked in a7.
- `spatial_ks_equations_with_third_body` (the Form 2 spatial system) was the third until
  2026-12-17; it is shown in Part G, up to J-KS. totum 0.6.0, after the J-a7 wiring:
  `not finished (13 theorems; resting 2 on sorry, 5 on assumptions)`, about 5 s (it now loads
  a7 and validated-tracking); `--sorries` lists a7's bracket and validated-tracking's J1 to J5.

Does not follow, and is not claimed:
- a bound on N, or the cost, as a function of the data. The proof is existence of
  a finite certificate for one fixed orbit, with no uniform constant;
- that the hypothesis (HYP) holds. It is the input, not an output. A search
  for a certificate halts if (HYP) holds and may run for ever otherwise, so
  this gives a semi-decision (cf. node T2), not a decision;
- transversality of the exit if the crossing is grazing.

## What this gives S2

For an exact start with all gaps > d on [0,T*] and a transversal first outward
crossing, there is a finite, exactly checkable certificate of (i) the gap floor
and (ii) a launch box of any chosen width. Chaining boxes through the next launch
needs the Jacobi change map (exact, linear) and the box through it. The width
growth over many segments is a product of Gronwall factors and does not
stay bounded. That is the real obstruction to "long compact segments" and
is not addressed by this lemma.
