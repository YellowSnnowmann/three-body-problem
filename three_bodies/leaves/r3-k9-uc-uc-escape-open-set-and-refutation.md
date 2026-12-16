# r3-k9-uc-uc-escape-open-set-and-refutation

Leaf `r3-k9-uc-uc-escape-open-set-and-refutation` (serves k9-uc, kind new-math).
Program: [r3-k9-uc-uc-escape-open-set-and-refutation.totum.py](r3-k9-uc-uc-escape-open-set-and-refutation.totum.py)
(11 theorems, 3 `sorry`, listed in sec 7).

**Status: proved-conditional.** The condition is one named hypothesis (H, sec 1): the
quantitative form of the kick lemma. Given H, the three claims of the task are proved by
hand (sec 2 to 5), with the scalar algebra checked by the program. H itself is not shown.
It rests on the sorries of the r2 leaf (fall tracking, kick formula, sign of f).

## Joins made by reading (no program checks them)

1. Units, symbols and the conserved E, L of note 95 sec 1: G(m1+m2)=1, K = 1+gamma = total
   mass, rho = lambda/K, E = eps + rho B - Psi. Read only through
   `r2-g6b-low-spin-plunge-Uc.md` (joins 1 to 5 there), not in the note.
2. NOHIT means no pair ever reaches distance one. Read from the r2 leaf, join 3. How "floor"
   and "hit" differ in `general_theorem.totum.py` was not checked.
3. The three calculus facts of sec 2: the tide bounds (Lipschitz and Taylor bounds of
   F(x) = x/|x|^3), the integral of (R1 + c t)^(-n), and continuous dependence of a
   collision-free orbit on finite-horizon data. Hand proofs here, using textbook facts.
4. The size of the energy exchange and the threshold c P^(3/2) <= ln S for U_c-mid come
   from the r2 leaf sec 3. Used only to say what H asks of the kick lemma.

**Sources and read status.** Read: `r2-g6b-low-spin-plunge-Uc.md` in full (sec 5, 6 and 7
for sorry 5 and U1), the task text. Not read: LEAF_B.md section H, ROUND2.md, notes 183 to
187, `general_theorem.totum.py` (I took their content only through the r2 leaf). Textbook,
not read, and nothing rests on any of it as a quote: continuous dependence on initial
data for ODEs; Chazy-type asymptotics and hyperbolic escape for three bodies. The proof
below does not cite Chazy. It proves the little it needs (sec 2).

## 0. What is asked, and two corrections

The claim under test: "under NOHIT, R <= S^c for all later times on U_c". The r2 leaf sec
5 refutes it by an intermediate value argument. It says the event "third body reaches
R >= S^c" is open in the launch data when there is no hit. That is a statement about a
**finite horizon**. A set of orbits with no hit up to time T is open, but its members
may hit later. So it does not give a NOHIT-forever orbit, and sorry 5 of the r2 leaf
(`nohit_forever_set_is_nonempty_in_U_c`) stays open on that route.

**Correction 1: which NOHIT is used.** Two different things are used, and they must not
be mixed.

* Finite horizon [0, T1]: "all pair distances > 1 on [0, T1]". Open in the launch data
  by continuous dependence. This is the only place a finite-horizon open set is used.
* Infinite horizon t >= T1: NOHIT is **not** obtained by openness. It comes from a
  forward-invariant escape region (the trapping lemma, sec 2). A state in that region
  never hits, whatever the later evolution does.

So the NOHIT-forever orbits are the pre-image of the trapping region under the flow at
time T1. That pre-image is open because the trapping region has an open interior and
the flow at the fixed time T1 is continuous.

**Correction 2: the hypothesis must be strict and finite-time.** The task says "all pair
distances >= 1 for all times". Openness needs a strict margin: inf over all time of the
distances must exceed 1 by a fixed amount. And "outer eccentricity > 1 after the first
pericentre" is not enough as stated: the osculating outer energy B changes by the tide
for as long as R is finite. Positive B at one instant does not imply escape, because the
tail of the tide, of order r^2/R^3, can be larger than the tiny B = delta(B) + B_launch
after the kick (exponentially small in P^(3/2), r2 leaf sec 3). H below asks for B to be
positive **with the tidal tail already smaller than it**. That is a real requirement on
the kick lemma, not a technicality.

## 1. Setting and the hypothesis H

Units G = 1. Masses m1, m2, m3, M12 = m1+m2, K = M12+m3 (as in the r2 leaf, with
G M12 = 1 after scaling; I keep M12 and K1 = M12 explicit below). Coordinates:

* r = x2 - x1 (inner), c = (m1 x1 + m2 x2)/M12, Y = x3 - c, R = |Y|.
* Inner osculating elements: eps = |r'|^2/2 - M12/|r|, s = |r x r'|. For eps < 0: semi-major
  axis a = M12/(2|eps|), eccentricity e^2 = 1 + 2 eps s^2/M12^2, periapsis
  q = a(1-e), apoapsis Q = a(1+e).

Exact equations:

    r'' = -M12 r/|r|^3 + m3 [F(x3-x2) - F(x3-x1)],            F(x) = x/|x|^3
    Y'' = -(K/M12) [ m1 F(Y + (m2/M12) r) + m2 F(Y - (m1/M12) r) ].

(The second one: x3'' - c'' with c'' = m3 (m1 F(x3-x1) + m2 F(x3-x2))/M12 pointing at
body 3. Both are algebra from Newton's law, not shown by the program.)

**Margin set.** Fix eps0 > 0, q0 > 1 and let I = { (eps, s) : eps <= -eps0, q(eps,s) >= q0 }.
On I: |r| <= Q <= 2a <= rbar := M12/eps0, and |r'|^2 = 2(eps + M12/|r|) <= 2 M12/q0, so
|r'| <= vbar := sqrt(2 M12/q0). (Uses r >= q, sec 2 step 1.)

**Hypothesis H** (on a launch x0 of U_c-mid, an exact point in the slice Y.V = 0, with the
strict inequalities of U_c-mid and E < -1/4). There are T1 > 0, eps0 > 0, q0 > 1, v > 0,
d > 0 and R1 such that

* (H1) all pair distances along the orbit exceed 1 on [0, T1] (so no collision, the orbit
  exists);
* (H2) at T1: (eps, s) lies in I and the d-ball around it also lies in I;
* (H3) at T1: R = R1 > 2 rbar and R' >= v, and the constants satisfy the three
  size conditions
      (S1) 8 K' <= v^2 R1, with K' = K + Co rbar^2/R1^2 (Co is in sec 2),
      (S2) 16 m3 vbar rbar <= d v R1^2,
      (S3) 16 m3 rbar^2 <= d v R1^2 (same d for s; use the larger of the two bounds).

All of H1 to H3 are strict or open conditions in the state at T1, except that I is closed;
H2 asks for an interior point with margin d, so it is open as well.

What H asks of the kick lemma: after the first pericentre the third body leaves with
R' >= v > 0 at some R1 with R1 v^2 >= 8 K'. For a nearly radial outgoing orbit
R'^2 = 2B + 2K/R - L_o^2/R^2 >= 2B for large R, so S1 is met by R1 >= 4 K'/B when
B > 0. Together with the tidal tail bound C rbar^2/R_e^3 < B/4 from sec 0, this is what
"B' > 0" must mean. If the kick lemma only gives B' > 0 without these, it does not
give H. This is the content of the sorry `kick_gives_a_quantitative_escape_state`.

## 2. Lemma A (trapping). Proved by hand.

**Statement.** Suppose the state at some time T1 satisfies H2 and H3. Then for all
t >= T1: the solution exists; all three pair distances are > 1 (at least min(q0, R1/2));
R(t) >= R1 + (3v/4)(t-T1) -> infinity; the inner elements stay in I; and the outer
asymptotic speed lim |Y'| exists and is >= 3v/4 > 0.

**Step 0, tide bounds.** Let |r| <= rbar and R >= 2 rbar. The points z on the segment
between x3-x2 and x3-x1 have the form Y + theta r with |theta| <= 1, so |z| >= R - |r| >= R/2.
The operator norm of DF(z) = (I - 3 zhat zhat^T)/|z|^3 is 2/|z|^3. Hence

    |r'' + M12 r/|r|^3| <= m3 * 2 |r| / (R/2)^3 = 16 m3 |r|/R^3.            (T)

For the outer force, the first-order terms cancel because m1 theta1 + m2 theta2 = 0
with theta1 = m2/M12, theta2 = -m1/M12. F is homogeneous of degree -2, so D^2 F is
homogeneous of degree -4 and bounded by cF/|z|^4 with cF = sup of |D^2 F| on the unit
sphere. Taylor with remainder gives m1 F(Y + theta1 r) + m2 F(Y + theta2 r) = M12 F(Y) + E,
|E| <= (M12/2) cF |r|^2 (R/2)^(-4) (using |theta| <= 1). So

    |Y'' + K F(Y)| <= Co |r|^2/R^4,   Co = 8 K cF.                          (O)

**Step 1, element drift.** From the exact equation, eps' = r'.(tide) and s' is
bounded by |r| |tide| (angular momentum of the inner relative motion changes by the
torque of the tide). So by (T), while (eps,s) in I and R >= 2 rbar:

    |eps'| <= 16 m3 vbar rbar/R^3,    |s'| <= 16 m3 rbar^2/R^3.

The osculating ellipse passes through the current position, so q <= |r| <= Q. The algebra
is the program's `quadratic_for_the_inner_distance_factors` and
`distance_lies_between_periapsis_and_apoapsis`: |r'|^2 >= s^2/r^2 gives
2 eps r^2 + 2 M12 r - s^2 >= 0, which equals 2|eps| (r-q)(Q-r) after the factorisation
q+Q = M12/|eps|, qQ = s^2/(2|eps|). Hence **the pair distance is bounded below by the
osculating periapsis at every time**. No bootstrap on r >= 1 is needed. This is why the
inner part of the proof closes by elements alone.

**Step 2, bootstrap.** Let t* be the supremum of times tau >= T1 such that on [T1, tau]:
(a) the elements stay within d of their values at T1 (hence in I); (b) R(t) >= R1 + (v/2)(t-T1).
At t = T1 (a) holds strictly (distance 0 < d) and (b) holds with equality, but R'(T1) >= v > v/2, so (b) holds strictly just after T1. On [T1, t*), by (a), |r| <= rbar, |r'| <= vbar and R >= R1 >= 2 rbar
so (T) and (O) apply. Then:

* Drift: the integral of R^(-3) over t >= T1 under (b) is at most
  integral of (R1 + (v/2) tau)^(-3) dtau = 1/(v R1^2). So the total drift of eps is at most
  16 m3 vbar rbar/(v R1^2) <= d by S2, and that of s is at most 16 m3 rbar^2/(v R1^2) <= d by
  S3 (program: `inner_drift_is_below_the_margin`). To get strict "< d" take the margin d
  slightly bigger than needed; H2 already has a d-ball inside I, and the inequalities
  are open, so choose d' < d with S2, S3 for d'. So (a) holds with room.
* Radial speed: R'' = (|Y'|^2 - R'^2)/R + Y.Y''/R = L_o^2/R^3 - K/R^2 + Y.(Y'' + K F(Y))/R
  where L_o = |Y x Y'|. Dropping L_o^2/R^3 >= 0 and using (O):
  R'' >= -K/R^2 - Co rbar^2/R^4. Integrate over t >= T1 using (b):
  the loss is at most 2K/(v R1) + 2 Co rbar^2/(3 v R1^3) <= 2K'/(v R1) <= v/4 by S1
  (program: `radial_speed_loss_is_at_most_a_quarter_of_v`). So R'(t) >= R'(T1) - v/4 >= 3v/4
  (`radial_speed_stays_above_three_quarters_of_v`), hence R(t) >= R1 + (3v/4)(t-T1), which
  beats (b) with factor 3/2 and keeps it strict.
* So neither (a) nor (b) can fail first at a finite time: by continuity both hold with
  strict room at t*, which contradicts the definition of t* unless t* = infinity. Since
  no pair distance is smaller than min(q0, R/2) > 1 (`periapsis_margin_gives_all_pair_distances_above_one`;
  needs R1 > 2, true because R1 > 2 rbar and rbar >= q0 > 1), there is no collision and the
  solution continues. So t* = infinity.

**Step 3, asymptotic speed.** |B'| = |Y'.(Y'' + K F)| <= |Y'| Co rbar^2/R^4. Along the
orbit |Y'| is bounded (energy of the outer orbit is bounded by B(T1) plus the integrable
drift) so B' is integrable (R >= R1 + (3v/4) t) and B(t) converges to B_inf. R' >= 3v/4 gives
lim |Y'| >= 3v/4, so B_inf >= (3v/4)^2/2 > 0. QED.

This is the "stability of hyperbolic escape with integrable tide": the tide on the pair
and on the orbit is of order R^-3 and R^-4, and R grows linearly, so both are
time-integrable. Chazy asymptotics are not needed.

## 3. Lemma B (open set). Proved by hand, with one textbook fact.

Let Phi_t be the flow of the three-body equations on the open set of states with all
pair distances positive. It is a smooth flow (textbook; join 3). Let x0 satisfy H1 to
H3. The orbit of x0 on [0, T1] has all distances > 1, so it stays in the domain, and
by continuous dependence Phi_{T1} is defined and continuous on a neighbourhood of x0,
uniformly in time on [0, T1].

Define W = the set of launches x in the slice (Y.V = 0, E < -1/4, U_c-mid strict
inequalities) with (H1) (minimum over [0, T1] of the pair distances > 1) and Phi_{T1}(x)
satisfying the strict versions of H2, H3. Each condition is open in x: (H1) because the
minimum over a compact interval is continuous in x. H2 and H3 because they are
strict inequalities in continuous functions of the state at T1 (R, R', eps, s, the
ball margin d). So W is open in the slice and contains x0.

By Lemma A applied at time T1 to each x in W: **every x in W has all pair distances
> 1 for all time**, with the margin min(1+margin on [0,T1], q0, R1/2), and R(t) -> infinity
linearly. So W is a set of NOHIT-forever escape launches, **open**, which is claim (a).

Open in the slice, where the slice is the rational linear subspace Y.V = 0
of the launch data: the family of states (Y, V, inner state) with Y.V = 0 and the inner
pair data free. The U_c-mid conditions, E < -1/4 and floors are strict inequalities
(open), and the relation T = |Y x V|^2/S is a function, not a constraint. (Remark, not used: x0 is taken strictly inside U_c-mid by H, so no boundary case arises.) If the
base point x0 sits on the boundary P = C0 (ln S)^(2/3)/K, then moving V slightly changes
P continuously and strictly, so W meets the interior. (It is the choice of what "U_c-mid"
means that makes the range closed or open; both versions contain a nonempty open set.)

## 4. Claim (b): rational points. Proved.

The slice is a linear subspace of R^n defined over Q (equations with integer
coefficients: Y.V = 0 is linear after fixing Y = (S, 0) rational and V = (0, v)). Rational
points are dense in it. W is a non-empty open subset of the slice, so it contains a
rational point x_Q. For x_Q: all pair distances > 1 for all time, R(t) -> infinity.
So sup_t R(t) = infinity > S^c for every c, and NOHIT holds forever. This is claim (b).

**Which NOHIT, again.** For x_Q the statement "no pair ever reaches distance one" is
proved by: finite horizon [0, T1] (open, continuity) plus the trapping lemma for t >= T1
(forward invariance). The finite-time openness alone would not suffice.

Caveat on rationality. The slice should be taken in coordinates in which the family
is rational: S rational (not S = sqrt of a rational) and V rational perpendicular to Y. The r2
witness (`witness_outer_data`) is of that kind. If U_c is defined with S = |Y| and Y
rational vector with irrational |Y|, restrict to Y = (S, 0) in a rotated frame: this is a
rotation of the whole system and changes nothing.

## 5. Conclusion: the statement is false on U_c-mid, given H

**Theorem (conditional on H).** If some launch x0 of U_c-mid satisfies H, then there is a
rational launch in U_c-mid satisfying NOHIT for all time with sup_t R(t) = infinity.
Therefore "under NOHIT, R <= S^c for all later times on U_c-mid" is false for that c. (U_c depends on c, so H must hold for a launch of U_c-mid for each c separately; the sup R = infinity > S^c step itself needs no more.)
It is false in the strong form: the failure set contains an open subset of the slice,
so it is not a degenerate or measure-zero effect.

What this does **not** show: that H holds, i.e. that a positive-speed escape actually
occurs for some phase. That needs three things from the r2 leaf: fall tracking (sorry 1),
a kick lower bound with a positive-sign phase (sorries 2, 3), and the quantitative
exit condition of sec 1. If instead f(phi) <= 0 for all phi, or the kick is
always smaller than |B|, the branch (a) of U1 never happens and the bound question is
decided by the returns branch alone.

Note that the energy budget does not forbid H: E = eps_inf + rho B_inf <= -1/4 with
B_inf > 0 forces eps_inf < -1/4 (`total_energy_forces_inner_binding_below_minus_quarter`).
The kick moves eps by about rho times the kick, tiny, so the r2 witness
(eps = -37/96, periapsis 81/74) has room (`witness_inner_pair_has_room_for_a_kick`).

## 6. Corrected statement and what D must do

The r2 leaf sec 5 conclusion "R <= S^c fails because the apocentre S' can exceed S^c" is
a finite-horizon claim and does not give a NOHIT-forever orbit. Replace by:

**U1' (dichotomy, with the escape branch an open certificate).** For launches in U_c-mid
under NOHIT-forever either (a) the orbit enters the trapping region of Lemma A at some
finite time T1 (then R -> infinity and NOHIT holds forever), or (b) it returns to a
new apocentre S1 with B1 = B + delta(B) < 0 and the same question is asked again. No
uniform bound R <= S^c is claimed for (b), and none holds if (a) occurs.

For D (decision procedure on returns):
* Branch (a) is **certifiable by a finite computation**: integrate to T1 with enclosures
  and check H1 to H3 with S1 to S3. This is the first clean use of a finite exact check
  that proves an infinite-time statement here, and it needs no uniform theory in S.
* Branch (b) is the Kepler-map-type iteration. It still has no stopping rule. The point is
  that **D cannot prove "bound" on U_c-mid** (the bound is false if H holds). D can only
  classify returns, certify escape by Lemma A, and detect hits by finite integration.
* Sorry 5 of the r2 leaf (`nohit_forever_set_is_nonempty_in_U_c`) is reduced to H:
  non-empty and open given H, by sec 3 and 4.

## 7. What is shown and what is not

Shown by hand (and algebra checked in `.totum.py`): Lemma A (trapping) and Lemma B
(openness), claim (a), claim (b), the conclusion given H. Shown only by program: the
scalar steps (radial speed closure, drift below margin, periapsis factorisation,
distance between periapsis and apoapsis, energy bookkeeping).

Named sorries (`uv run totum --sorries`):

1. `kick_gives_a_quantitative_escape_state`: H itself. The kick lemma in the
   form H1 to H3, with the tidal tail below B/4. Depends on the r2 sorries 1 to 3.
2. `quadrupole_remainder_bound`: the Taylor bound (O). Done by hand in sec 2 step 0 but
   not checked by program.
3. `continuous_dependence_on_finite_horizon`: textbook ODE fact, not read.

Hand joins: the exact equations of motion in Jacobi form (sec 1); the bound ||DF(z)|| = 2/|z|^3;
the homogeneity argument for D^2 F; eps' = r'.tide and |s'| <= |r||tide|; the
integral of (R1 + c t)^(-n); the sign convention that 2 eps r^2 + 2 M12 r - s^2 >= 0 from
|r'|^2 >= s^2/r^2 (Lagrange identity of the r2 leaf); the choice of d' < d for strictness.

**Float evidence.** None run here. A float run of an escape would be evidence and not
proof; Lemma A makes it checkable with enclosures.
