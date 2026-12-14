"""Leaf b4-m2-transfers-a9-exit-section (group m2-transfers; residuals r22, r23, r24).

Node S2 / M2 interface.  The exit section of `s2-transversal-exit-section` is the labelled far
distance R_far = R_{j(t)}.  At a hysteresis switch g_P = h g_Q the label j jumps, so R_far jumps by
the factor h; Claim A (only the two end values excluded) is therefore false, and the extra
hypothesis (H-jump) is needed.  This leaf repairs the section to a CONTINUOUS, LABEL-FREE function,
discharges (H-jump) rather than assuming it, makes the finite exit engine as effective as its
algebra allows, and states the exact remaining obstruction.

THE SECTION.  The label-free envelopes are
    D = max(r_12, r_13, r_23)   (the largest gap; "the gap of the fixed binary" on the far region)
    g = min(r_12, r_13, r_23)   (the smallest gap; "the min of the three gaps", the near pair).
Both are functions of the physical state alone: a hysteresis switch renames the three gaps but does
not change the multiset, so neither D nor g moves, and the old jump intervals J_k are EMPTY.  The
analytic work (Claim A, the implicit function theorem, grazing) is done on D ITSELF: at any time
where one gap is strictly the largest, D equals that gap nearby, and each gap r_ab = |x_a - x_b| is
real analytic off collisions.  The only non-smooth points of D are ties (two gaps equal at the max);
on a compact window they are finitely many (J2) unless the tie holds identically, in which case D is
already one analytic gap.  Their section values join the finite bad set.  So D needs neither a label
hypothesis nor a chamber-local proxy.  The fixed-binary Jacobi radius Phi_k = |x_k - c_ij| is kept
only as an auxiliary consistency check (it is a convex combination of the two far gaps); it is not
on the proof path, because Phi_k is chamber-local (a fixed near pair (i,j)) while D is global.

WHAT THIS PROGRAM CHECKS (the algebra; nothing here is a float and nothing is a guess).
  1. The label-free envelopes D and g are unchanged by a relabelling (H-jump discharged), and the
     old labelled section jumps where the envelope does not.
  2. D and g are 1-Lipschitz in the gap arguments; a max of Lipschitz gaps is Lipschitz, so D is
     Lipschitz in the state with the row-norm constant (the box radius eta/L is effective).
  3. The fixed-binary radius is a convex combination of the two far gaps, hence at most the larger
     of them and at least the largest gap minus the inner gap.
  4. Grazing of the active gap r > 0 is the EXACT polynomial condition
     (x_a - x_b).(v_a - v_b) = 0 (at a good crossing D equals this gap, J-D).
  5. A rational enclosure of the crossing derivative that excludes 0 yields a rational floor eps>0
     (the whole of D3 once the enclosure is in hand).
  6. The box of radius eta/L keeps the section on the same side (no crossing created/destroyed) --
     in exact rational arithmetic, both signs, and the fold model that makes D2/D3 hard.
  7. The validated-enclosure core: the Gronwall drift of two nearby orbits; the interval width
     recursion and its geometric closed form; the plain interval factor never converges (the
     correction that forces preconditioning); the interval-Newton operator contains the root, the
     one-sided Newton point lies on the root side of the midpoint, and the widths tend to zero
     (Archimedes) under the halving invariant.
  8. The all-time question: a positive start width cannot stay below a fixed bound under the
     per-window growth, so the full-state Gronwall chain cannot certify the tail; a contraction
     rho<1 would, and IT is what the tail needs.
  9. The admission function A(x) is the minimum of its slots; the min of Lipschitz slots is
     Lipschitz; and the one-launch implication A(z) >= mu_low - Lip_j w on a convex compact set.

JOINS MADE BY READING (no program checks them; J1-J4 are textbook facts NOT read here and are the
three named `sorry`s; J5 is the triangle inequality / row norms; J-switch and J-D are reductions
read from repo leaves and elementary analysis, not textbook facts):
  J1. The three-body field is real analytic off collisions, so the flow is real analytic on its open
      domain, and f(t,y) = D(Phi(t,y)) is analytic wherever D is locally its unique largest gap
      (see J-D).
  J2. A non-zero real analytic function of one variable has finitely many zeros on a compact
      interval (identity theorem), so the critical values of f(.,y0) on a window are finitely many
      (a constant branch gives one value).
  J3. The analytic implicit function theorem; the intermediate value theorem; a compact set has a
      finite subcover.
  J4. Picard-Lindelof local existence and uniqueness; the interval-inclusion theorem; Taylor's
      theorem with remainder; the mean value theorem.  These are the three textbook facts that turn
      the checked enclosure algebra of sections 7-8 into a proof about the TRUE orbit.
  J5. Triangle inequality: for the pair centre c_ij, r_ik <= (m_j/kappa) r_ij + Phi_k, and the
      reverse; the row norms c_ab <= sqrt 2 of the Jacobi change (as stated in
      `s2-exit-margin-lipschitz` section 2, read).
  J-switch. At a hysteresis switch the PHYSICAL STATE is unchanged and only the assigned pair label
      changes (definition of the hybrid system, `b4-m2-transfers-labelled-state-and-grazing.md`
      section 0, read).  Hence the multiset of the three gaps is unchanged across the switch.
  J-D. D is locally its unique maximising gap: if one gap strictly exceeds the other two at some
      state, then in a neighbourhood D equals that gap.  Each gap r_ab = |x_a - x_b| is real
      analytic where x_a != x_b (off collision), so D(Phi(t,y)) is real analytic at every time where
      the maximum is unique.  The tie times (two gaps equal at the max) are zeros of an analytic
      difference r_ab - r_cd, hence finitely many on a compact window or the difference is
      identically zero (in which case D already equals that common analytic gap); their section
      values join the finite bad set.  Hand proof using J1 and J2; no program checks it.  This is
      what lets the section be the label-free D directly, with no chamber and no transfer.
No source outside the repo was read.  No float enters any claim.  The three named `sorry`s are
J1-J2, J3, and J4 above.
"""

from chemlean import *

# ==================================================================================================
# 1. The label-free envelope: a relabelling does not move it (H-jump discharged)
# ==================================================================================================

r1, r2, r3 = unknown("r1"), unknown("r2"), unknown("r3")


@theorem
def the_largest_gap_does_not_depend_on_the_pair_names():
    """D = max(r_12, r_13, r_23) is symmetric in its three arguments: naming the pairs differently
    does not change D.  A hysteresis switch is exactly such a renaming, so D is continuous across
    it (indeed D is a function of the physical state alone)."""
    return show(max(r1, max(r2, r3)) == max(r2, max(r3, r1)))


@theorem
def the_smallest_gap_does_not_depend_on_the_pair_names():
    """g = min(r_12, r_13, r_23) is symmetric too, so g is continuous across a switch."""
    return show(min(r1, min(r2, r3)) == min(r2, min(r3, r1)))


@theorem
def a_switch_relabelling_keeps_both_envelopes():
    """Before a switch the three gaps are (a, b, c); after, the same three numbers with the pair
    names permuted.  Both D and g take the same value, so the section has no jump crossing and the
    old jump intervals J_k are empty.  (H-jump) is therefore unnecessary for D and g: the task's
    alternative ("show the jump intervals do not cover [S1,2S1]") holds in the strongest form."""
    a, b, c = unknown("a"), unknown("b"), unknown("c")
    return show(max(a, max(b, c)) == max(b, max(c, a))) and show(
        min(a, min(b, c)) == min(b, min(c, a))
    )


@theorem
def the_old_labelled_section_jumps_where_the_envelope_does_not():
    """Model of the old labelled section.  At a switch the labelled far distance jumps from r_i to
    r_j = h r_i (h > 1), while the physical gaps are the same three numbers, so D is unchanged.
    The old Claim A excluded only S = r_i and S = r_j; every S strictly between them is crossed by
    the jump.  The label-free D has no such value: it is one continuous function of the state."""
    ri, rj, rk, h, S = (unknown(nm) for nm in ("ri", "rj", "rk", "h", "S"))
    with given(
        h > 1,
        ri > 0,
        rj == h * ri,
        rk >= 0,
        rk <= ri,
        ri < S,
        rj > S,
        example=[ri == 1, rj == 2, rk == 1 / 2, h == 2, S == 3 / 2],
    ):
        return (
            show(ri != S) and show(rj != S) and show(max(ri, max(rj, rk)) == max(rj, max(ri, rk)))
        )


@theorem
def the_largest_gap_is_its_unique_maximising_gap():
    """If r_1 is strictly larger than both r_2 and r_3, then D = max(r_1, max(r_2, r_3)) = r_1.  So
    at a time when one gap is the unique largest, D equals that gap, and by continuity it does so in
    a neighbourhood of the state.  That active gap is the analytic object for the exit derivative;
    D's kinks occur only where two gaps tie for the maximum."""
    with given(r1 > r2, r1 > r3):
        return show(max(r1, max(r2, r3)) == r1)


# ==================================================================================================
# 2. The envelopes are Lipschitz in the gap arguments (the box radius is effective)
# ==================================================================================================

a1, a2, b1, b2, e = (unknown(nm) for nm in ("a1", "a2", "b1", "b2", "e"))


@theorem
def the_largest_gap_moves_no_more_than_its_largest_gap_change():
    """|max(a1,a2) - max(b1,b2)| <= max(|a1-b1|, |a2-b2|): D is 1-Lipschitz in the gaps."""
    with given(abs(a1 - b1) <= e, abs(a2 - b2) <= e, e >= 0):
        return show(max(a1, a2) - max(b1, b2) <= e) and show(max(b1, b2) - max(a1, a2) <= e)


@theorem
def the_smallest_gap_moves_no_more_than_its_largest_gap_change():
    """The same for g = min: |min(a1,a2) - min(b1,b2)| <= max(|a1-b1|, |a2-b2|)."""
    with given(abs(a1 - b1) <= e, abs(a2 - b2) <= e, e >= 0):
        return show(min(a1, a2) - min(b1, b2) <= e) and show(min(b1, b2) - min(a1, a2) <= e)


@theorem
def a_maximum_of_lipschitz_gaps_is_lipschitz():
    """If each of the three gaps moves by at most c*e then D moves by at most c*e; the max of
    Lipschitz functions is Lipschitz with the largest constant.  With the row norms c_ab <= sqrt 2
    (J5) this gives D Lipschitz in the state with constant sqrt 2 (the honest value; the loose
    constant 2 is also valid and is what the section slot of section 9 charges)."""
    c, e2 = unknown("c"), unknown("e2")
    with given(c >= 0, e2 >= 0, abs(a1 - b1) <= c * e2, abs(a2 - b2) <= c * e2):
        return show(max(a1, a2) - max(b1, b2) <= c * e2) and show(
            max(b1, b2) - max(a1, a2) <= c * e2
        )


# ==================================================================================================
# 3. The fixed-binary Jacobi radius: a convex combination of the two far gaps
# ==================================================================================================

mi, mj, mk = [unknown(z, above=0) for z in ("mi", "mj", "mk")]
xi, xj, xk = unknown("xi"), unknown("xj"), unknown("xk")
kap = mi + mj


@theorem
def the_fixed_binary_jacobi_radius_is_a_convex_combination():
    """Auxiliary, not on the proof path.  For the fixed binary (i,j) and far body k, x_k - c_ij =
    (m_i/kappa)(x_k - x_i) + (m_j/kappa)(x_k - x_j) with kappa = m_i + m_j.  One Cartesian
    component; the vector case is its components.  The coefficients are positive and sum to 1, so
    the radius is a convex combination of the two far gaps.  This is a consistency check on Phi_k;
    the section is D, and its analytic work uses D's active gap directly (J-D)."""
    with given(mi > 0, mj > 0):
        return show(
            xk - (mi * xi + mj * xj) / kap == (mi / kap) * (xk - xi) + (mj / kap) * (xk - xj)
        )


u, v, c1, c2 = (unknown(nm) for nm in ("u", "v", "c1", "c2"))


@theorem
def a_convex_combination_lies_within_the_largest_argument():
    """Auxiliary.  c1, c2 >= 0 with c1 + c2 = 1: |c1 u + c2 v| <= max(|u|, |v|).  So the
    fixed-binary radius Phi_k is at most the larger of the two far gaps r_ik, r_jk, both at most
    D."""
    with given(c1 >= 0, c2 >= 0, c1 + c2 == 1):
        return show(abs(c1 * u + c2 * v) <= max(abs(u), abs(v)))


rik, rjk, rij, phik = unknown("rik"), unknown("rjk"), unknown("rij"), unknown("phik")
ka, kb = unknown("ka"), unknown("kb")


@theorem
def the_largest_gap_is_at_most_the_far_radius_plus_the_inner_gap():
    """Auxiliary consistency check (not on the proof path).  r_ik <= (m_j/kappa) r_ij + Phi_k and
    r_jk <= (m_i/kappa) r_ij + Phi_k (J5), so D <= Phi_k + r_ij; with Phi_k <= D this sandwiches
    Phi_k between D - r_ij and D.  The two functions D and Phi_k therefore differ by at most the
    inner gap r_ij and do NOT coincide: Phi_k is a convex combination of r_ik and r_jk and is
    generally strictly below their maximum.  This is exactly why the analytic work is done on D's
    active gap and no transfer from Phi_k to D is claimed."""
    with given(
        rik <= ka * rij + phik,
        rjk <= kb * rij + phik,
        rij >= 0,
        phik >= 0,
        ka >= 0,
        ka <= 1,
        kb >= 0,
        kb <= 1,
    ):
        return show(max(rik, max(rjk, rij)) <= phik + rij)


# ==================================================================================================
# 4. Grazing is the exact polynomial condition
# ==================================================================================================

r, rp, P = unknown("r"), unknown("rp"), unknown("P")


@theorem
def grazing_of_a_far_gap_is_the_exact_polynomial_condition():
    """For the active gap r > 0 (at a good crossing D equals this gap, J-D), the rate of r^2 is
    P = 2 r r' = 2 (x_a - x_b).(v_a - v_b), a rational polynomial in the state.  Since r > 0,
    r' = 0 exactly when P = 0.  So a grazing exit of D is an exact polynomial condition, and a bad
    section level is CERTIFIED, not guessed."""
    with given(r > 0, 2 * r * rp == P, rp == 0):
        return show(P == 0)


@theorem
def a_zero_polynomial_rate_is_a_grazing_exit():
    """The converse: P = 0 with r > 0 gives r' = 0, i.e. a grazing (non-transversal) exit."""
    with given(r > 0, 2 * r * rp == P, P == 0):
        return show(rp == 0)


d1, d2, d3 = [unknown(n) for n in ("d1", "d2", "d3")]


@theorem
def a_finite_set_of_positive_exit_derivatives_has_a_positive_minimum():
    """Finitely many used crossings, each transversal (|D'| > 0).  The minimum of finitely many
    positive numbers is positive: eps = min |D'| > 0.  (The continuum version is J2 + J3.)"""
    with given(d1 > 0, d2 > 0, d3 > 0):
        return show(min(d1, min(d2, d3)) > 0)


# ==================================================================================================
# 5. D3: a rational enclosure of the crossing derivative that excludes 0 gives the floor eps
# ==================================================================================================

lo, hi, der = unknown("lo"), unknown("hi"), unknown("der")


@theorem
def a_rational_enclosure_that_excludes_zero_gives_a_positive_floor():
    """Let [lo, hi] be a RATIONAL enclosure of the crossing derivative Phi' at a used crossing
    (lo <= Phi' <= hi).  If lo > 0 then Phi' >= lo > 0: eps = lo is a rational transversality
    floor.  This is the whole of D3 once the enclosure is in hand -- no existence argument, an
    actual rational number."""
    with given(lo > 0, der >= lo, der <= hi):
        return show(der > 0)


@theorem
def a_rational_enclosure_that_excludes_zero_gives_a_negative_floor():
    """The mirror: if hi < 0 then Phi' <= hi < 0.  Either way the enclosure excludes 0 and yields a
    rational floor |Phi'| >= eps.  What remains open is only that such an enclosure EXISTS for the
    orbit (the validated segment, section 7), not that it would settle the crossing."""
    with given(hi < 0, der >= lo, der <= hi):
        return show(der < 0)


@theorem
def an_enclosure_containing_zero_decides_nothing():
    """If lo <= 0 <= hi the enclosure of Phi' contains 0, so it neither certifies a crossing
    (Phi' > 0) nor certifies none (Phi' < 0): the interval test is silent.  This is the exact
    sense in which D3 is an enclosure question and not a compactness question."""
    with given(lo <= 0, hi >= 0):
        return show(lo <= 0) and show(hi >= 0)


# ==================================================================================================
# 6. The box radius, and the fold obstruction that makes D2/D3 hard
# ==================================================================================================

D0, D, S, L, dy, eta = (unknown(nm) for nm in ("D0", "D", "S", "L", "dy", "eta"))


@theorem
def a_box_of_radius_eta_over_L_keeps_the_section_above():
    """If D0 is at least 2 eta above the section S, and D moves by at most L*dy <= eta, then D stays
    at least eta above S: no crossing is created inside the box.  This is the explicit box radius
    delta = eta/L of the finite cover, in exact rational arithmetic (mean value inequality: the
    mean value needs only Lipschitz, so it holds at the kink of D too)."""
    with given(S + 2 * eta <= D0, L * dy >= D0 - D, L * dy <= eta):
        return show(S + eta <= D)


@theorem
def a_box_of_radius_eta_over_L_keeps_the_section_below():
    """The mirror: D0 at least 2 eta below S keeps D at least eta below S."""
    with given(S - 2 * eta >= D0, L * dy >= D - D0, L * dy <= eta):
        return show(S - eta >= D)


@theorem
def the_box_radius_is_the_margin_over_the_lipschitz_bound():
    """delta = eta/L > 0 exactly when the margin eta > 0 and the bound L > 0 are both finite."""
    with given(eta > 0, L > 0):
        return show(eta / L > 0)


tt, yy, hh = unknown("tt"), unknown("yy"), unknown("hh")


@theorem
def a_fold_leaves_the_box_with_no_crossing():
    """D2/D3 obstruction, model g(t,y) = t^2 + y at level S = 0.  For y > 0 there is NO crossing:
    g = t^2 + y > 0 for every t.  So the crossing count is not constant on any box that contains a
    point of y > 0 and the fold y = 0: no single S serves the family."""
    with given(yy > 0):
        return show(tt * tt + yy > 0)


@theorem
def a_fold_box_straddles_a_zero_crossing_derivative():
    """At the fold y = 0 the crossing is t = 0 with g_t = 2t; on any box [t-h, t+h] the derivative
    ranges over [-2h, 2h] and so CONTAINS 0 for every h > 0.  Hence no rational enclosure of g_t on
    a fold box excludes 0, and no eps > 0 bounds |g_t| there: the box must shrink (below the fold)
    or the level S must move.  This is the precise reason D3 cannot be closed by compactness."""
    with given(hh > 0):
        return show(-2 * hh < 2 * 0) and show(2 * hh > 2 * 0)


# ==================================================================================================
# 7. The validated-enclosure core: Gronwall, the width recursion, interval Newton
# ==================================================================================================
# The checked algebra of the enclosure.  J4 (Picard-Lindelof, interval inclusion, Taylor remainder,
# mean value theorem) is what turns any of this into a statement about the TRUE orbit; it is a named
# sorry and nothing here pretends otherwise.

xg, yg, dg = unknown("xg"), unknown("yg"), unknown("dg")
g0, gE, gW = unknown("g0"), unknown("gE"), unknown("gW")


@theorem
def two_orbits_drift_by_at_most_the_gronwall_factor():
    """The Gronwall core of the enclosure error bound.  g = (x-y)^2 for the linear field x' = x,
    y' = y + d has g' = 2g - 2 d (x-y) <= 3g + d^2 (the difference (x-y+d)^2 >= 0 is the square the
    prover uses), so with K = 3 and c = d^2, g < g0 E + W at every later time.  This is exactly how
    the width of a validated enclosure grows: an exponential factor times the start width plus the
    additive local error.  Machine-checked, not assumed."""
    return gronwall(
        (xg - yg) ** 2,
        [(xg, xg), (yg, yg + dg)],
        grows_by=3,
        adds=dg**2,
        starts_below=g0,
        growth=gE,
        total=gW,
        using=[(xg - yg + dg) ** 2 >= 0],
    )


rw, rz = unknown("rw"), unknown("rz")
rw0, rb, rA = unknown("rw0"), unknown("rb"), unknown("rA")


@theorem
def the_width_recursion_has_the_geometric_closed_form():
    """One validated step gives the box width recursion w_{k+1} = A w_k + b.  From z_{k+1} = A z_k,
    z_0 = 1, the keeps (A-1) w_k <= (A-1) w_0 A^k + b (A^k - 1) hold, so w_k <= w_0 A^k + b (A^k -
    1)/(A-1).  This is the closed form of the whole hand proof of Part E of
    `s2-validated-segment-floor`, here machine-checked."""
    with given(rA > 1, rb >= 0, rw0 >= 0):
        return repeats(
            [(rw, rA * rw + rb), (rz, rA * rz)],
            start=[(rw, rw0), (rz, 1)],
            keeps=[(rA - 1) * rw <= (rA - 1) * rw0 * rz + rb * (rz - 1)],
        )


bpP, bpn, bpa = unknown("bpP"), unknown("bpn"), unknown("bpa")


@theorem
def the_plain_interval_factor_is_never_below_the_linear_growth():
    """(1 + a)^n >= 1 + n a for a >= 0, n >= 0 (Bernoulli, by induction).  With a = L h and
    n = N = T0/h this is (1 + L h)^N >= 1 + L T0 >= 1: a plain interval box never converges to zero
    width under many steps.  This is the honest reason the mean value form / preconditioning is
    needed, not a convenience."""
    with given(bpa >= 0):
        return repeats(
            [(bpP, bpP * (1 + bpa)), (bpn, bpn + 1)],
            start=[(bpP, 1), (bpn, 0)],
            keeps=[bpn >= 0, bpP >= 1 + bpn * bpa],
        )


gw, gK, gh, grho, gb = unknown("gw"), unknown("gK"), unknown("gh"), unknown("grho"), unknown("gb")


@theorem
def the_guard_makes_the_preconditioned_recursion_geometric():
    """0 <= w <= rho with K, h, b >= 0 gives (1 + K h w) w + b <= (1 + K h rho) w + b.  So the
    preconditioned (Lohner / mean value) recursion meets the geometric recursion of the theorem
    above with A = 1 + K h rho: the wrapping term K h w is exactly what a plain box leaves
    uncontrolled, and the guard keeps it within the geometric factor."""
    with given(gK >= 0, gh >= 0, gw >= 0, gw <= grho, gb >= 0):
        return show((1 + gK * gh * gw) * gw + gb <= (1 + gK * gh * grho) * gw + gb)


nc, nts, nlo, nhi, nd, ns = [unknown(x) for x in ("nc", "nts", "nlo", "nhi", "nd", "ns")]


@theorem
def the_interval_newton_operator_contains_the_root_right():
    """On the exit step the crossing function g has g(c) = s (c - t*) with s in [lo, hi], lo > 0, by
    the mean value theorem (J4).  With d = c - t* > 0 (c right of the root): the low end c - g/lo is
    at most t* and the high end c - g/hi is at least t*.  So t* lies in the Newton operator N(X)."""
    with given(nlo > 0, ns >= nlo, ns <= nhi, nd > 0):
        gc = ns * nd
        t = nc - nd
        return show(nc - gc / nlo <= t) and show(nc - gc / nhi >= t)


@theorem
def the_interval_newton_operator_contains_the_root_left():
    """d = c - t* < 0 (c left of t*): g(c) = s d < 0, the ends swap, and again t* lies in N(X)."""
    with given(nlo > 0, ns >= nlo, ns <= nhi, nd < 0):
        gc = ns * nd
        t = nc - nd
        return show(nc - gc / nhi <= t) and show(nc - gc / nlo >= t)


@theorem
def the_interval_newton_point_lies_left_when_the_residual_is_positive():
    """The Newton point c - g/s with g > 0 and s > 0 lies strictly LEFT of the midpoint c, on the
    side of the root when the residual at c is positive and g increases across the root.  This is
    the one-sided Newton step.  (The stronger claim that the whole interval N(X) cap X lies in one
    half of X is NOT proved here: it needs the residual sign at the midpoint together with the
    interval in place of a point, and it is not used by this leaf.)"""
    ng, ns2 = unknown("ng"), unknown("ns2")
    with given(ng > 0, ns2 > 0):
        return show(nc - ng / ns2 < nc)


@theorem
def the_interval_newton_point_lies_right_when_the_residual_is_negative():
    """Mirror: g < 0, s > 0 puts the Newton point c - g/s strictly RIGHT of the midpoint c."""
    ng, ns2 = unknown("ng"), unknown("ns2")
    with given(ng < 0, ns2 > 0):
        return show(nc - ng / ns2 > nc)


nw, ncn = unknown("nw"), unknown("ncn")


@theorem
def the_interval_newton_width_halves_at_every_step():
    """With the width normalised to w_0 = 1: the step w := w/2, cn := 2 cn keeps the invariant
    w * cn <= 1 (it starts at 1 * 1 = 1), so after k steps w <= 2^{-k}.  This is the k-th step of
    the interval-Newton enclosure of the EXIT TIME T_out, replacing the hand step of Part D of
    `s2-validated-segment-floor` with machine-checked algebra."""
    return repeats(
        [(nw, nw / 2), (ncn, 2 * ncn)],
        start=[(nw, 1), (ncn, 1)],
        keeps=[nw * ncn <= 1],
    )


neps = unknown("neps")


@theorem
def the_interval_newton_width_tends_to_zero():
    """GIVEN the invariant w * cn <= 1 for each n (kept by the halving recursion above): for each
    eps > 0, any n with eps * cn >= 1 has w <= 1/cn <= eps, and cn = 2^n passes every bound
    (Archimedes).  The `each` list is an assumption, so this does NOT show that a row meeting `each`
    for large count exists; that row is exactly the induction invariant of the previous theorem.
    Under that invariant the nested intervals for the exit time T_out and the exit box have width
    tending to zero on the segment: the first-exit enclosure of r23, machine-checked up to J4."""
    with given(neps > 0, nw >= 0):
        return for_each_n(
            ncn,
            nw <= neps,
            each=[nw * ncn <= 1],
            large=[neps * ncn - 1 >= 0],
            example=[ncn == 2, nw == 1 / 2, neps == 1],
        )


# ==================================================================================================
# 8. The all-time tail: the per-window growth, and the contraction that would be needed
# ==================================================================================================

tw0, tC = unknown("tw0"), unknown("tC")
tcount = unknown("tw minus count", above=0)
tw = unknown("tw")


@theorem
def a_large_step_makes_the_width_exceed_any_bound():
    """The negative, non-vacuously.  The per-window mean value form multiplies the state-box
    width by at least A >= 2 per window (the factor e^{L T0} with L T0 >= log 2), so w_k = tw0 *
    count with count = A^k, tw0 > 0.  For each bound tC > 0 take the step with tw0*count >= 2 tC
    (Archimedes); there tw = tw0*count >= 2 tC > tC, so the width EXCEEDS the bound.  Hence no
    fixed tC bounds all the widths: the full-state Gronwall chain cannot certify the all-time
    tail.  This is the task's "the chain grows and is unbounded", as an exact implication."""
    with given(tw0 > 0, tC > 0, tw0 * tcount >= 2 * tC, tw == tw0 * tcount):
        return show(tw > tC)


cw, cw0 = unknown("cw"), unknown("cw0")
ceps = unknown("ceps")
ccount = unknown("ccount", above=0)


@theorem
def a_contraction_below_one_would_drive_the_width_to_zero():
    """The sound alternative: if the section return map contracts, |DP| <= rho < 1, the widths keep
    the invariant w * ccount <= w_0 with ccount = rho^{-k} passing every number.  Given that
    invariant (the `each` list), for each eps > 0 any ccount >= w_0/eps gives w <= eps.  So a
    contraction rho < 1 DOES certify the tail -- and supplying rho < 1 (or the equivalent diameter
    bound) is exactly the H / core-c5 obligation.  This leaf never calls H proved."""
    if ceps > 0:
        return for_each_n(
            ccount,
            cw <= ceps,
            each=[cw * ccount <= cw0],
            large=[ceps * ccount - cw0 >= 0],
            example=[ccount == 2, cw == 1 / 2, cw0 == 1, ceps == 1],
        )
    return show(ceps <= 0)


# ==================================================================================================
# 9. The admission function A and the uniform exit-margin bound (r24)
# ==================================================================================================

f, g = unknown("f"), unknown("g")


@theorem
def a_positive_margin_is_every_slot_positive():
    """A(x) = min_a j_a(x) > 0 exactly when every slot j_a(x) > 0.  Two slots f, g stand for the
    five of the definition (three pair floors, the energy slot, the section slot)."""
    with given(min(f, g) > 0):
        return show(f > 0) and show(g > 0)


@theorem
def a_nonpositive_slot_makes_the_margin_nonpositive():
    """If one slot is <= 0 then A(x) <= 0: the admission predicate fails."""
    with given(f <= 0):
        return show(min(f, g) <= 0)


S1, S2, Dp = unknown("S1"), unknown("S2"), unknown("Dp")


@theorem
def the_distance_to_a_fixed_interval_is_one_lipschitz():
    """dist(., [S1,S2]), written max(0, S1-D, D-S2), is 1-Lipschitz in D: if D and Dp differ by at
    most e then their distances differ by at most e.  (Sigma_A here is the fixed, state-independent
    admission band [S1,S2]; this repairs the label-dependent slot of the predecessor leaf.)"""
    with given(S1 <= S2, D - Dp <= e, Dp - D <= e, e >= 0):
        return show(abs(max(0, S1 - D, D - S2) - max(0, S1 - Dp, Dp - S2)) <= e)


@theorem
def the_section_slot_is_lipschitz_with_the_largest_gap():
    """The section slot j_D(z) = dist(D(z), Sigma_A) - theta_D is Lipschitz with the constant of D:
    |j_D(z) - j_D(z')| <= L |z - z'| when D changes by at most L|z - z'|.  The fixed,
    state-independent Sigma_A = [S1, S2] is what makes the constant exactly that of D."""
    with given(S1 <= S2, D - Dp <= L * dy, Dp - D <= L * dy, L >= 0, dy >= 0):
        return show(abs(max(0, S1 - D, D - S2) - max(0, S1 - Dp, Dp - S2)) <= L * dy)


A_c, A_z, mu_low, Lip, wbox = (unknown(nm) for nm in ("A_c", "A_z", "mu_low", "Lip", "wbox"))


@theorem
def the_one_launch_implication():
    """Let c be the exact centre of the convex launch set K, w = sqrt(sum h_i^2) its radius, and
    mu_low <= A(c) a proved lower bound at the centre.  Since A is Lip-Lipschitz on K (the min of
    Lipschitz slots), A(z) >= A(c) - Lip |z - c| >= mu_low - Lip w.  If mu_low > Lip w then
    A(z) > 0 on all of K: a margin at one exact rational point gives a certified margin on the
    whole enclosure, with the exact loss Lip w and no hidden constant.  This is one launch."""
    with given(mu_low <= A_c, A_c - A_z <= Lip * wbox, wbox >= 0, Lip * wbox < mu_low):
        return show(A_z > 0)


@theorem
def the_velocity_ceiling_from_the_energy_sign():
    """On K with H <= 0 and every gap >= d, 2T = 2(H + U) <= 2U <= 2P/d, so n_ab |v_ab|^2 <= 2P/d
    and V_ab^2 <= 4P/(m_min d).  This is the velocity bound the energy slot needs; it uses only
    masses, d and the energy sign."""
    T, U, P, d, n, V2 = (unknown(nm) for nm in ("T", "U", "P", "d", "n", "V2"))
    with given(T <= U, U * d <= P, d > 0, n > 0, V2 * n == 2 * T):
        return show(V2 * n * d <= 2 * P)


# ==================================================================================================
# 10. The steps that are NOT algebra: the three named textbook sorries
# ==================================================================================================


@theorem
def analytic_flow_and_isolated_zeros():
    """J1 and J2.  The flow is real analytic off collisions, so where D is locally its unique
    largest gap (J-D), f(t,y) = D(Phi(t,y)) is analytic; its critical values on a compact window are
    finitely many, and a constant branch gives a single value.  Textbook (analytic dependence on
    initial data; the identity theorem for zeros of an analytic function).  NOT read here."""
    return sorry("analytic_flow_and_isolated_zeros: J1, J2; textbook, not read")


@theorem
def implicit_function_and_compactness_for_the_cover():
    """J3.  The analytic implicit function theorem makes each simple crossing time an analytic
    function of the start; the intermediate value theorem and the finite subcover turn per-point
    boxes into a finite list of (box, S) pairs covering the compact launch set, with the window-end,
    launch-on-section, grazing and gap-tie cases excluded by the finite bad set B(y0).  Textbook.
    NOT read here."""
    return sorry("implicit_function_and_compactness_for_the_cover: J3; textbook, not read")


@theorem
def picard_interval_inclusion_and_taylor_remainder():
    """J4.  Picard-Lindelof local existence and uniqueness for a locally Lipschitz field; the
    interval-inclusion theorem (the interval value contains the range); Taylor's theorem with
    remainder; the mean value theorem.  These are the textbook facts that turn the machine-checked
    enclosure algebra of sections 7-8 into a proof about the TRUE orbit.  They are the API of
    chemlean's own validated integrator (`reaches`), which implements them as a certificate
    checker and does not need them to be read.  NOT read here."""
    return sorry(
        "picard_interval_inclusion_and_taylor_remainder: J4 Picard / interval inclusion / Taylor "
        "remainder / mean value theorem; textbook, not read"
    )


# Prints:
#
#     b4-m2-transfers-a9: label-free D/g section; box eta/L; D3 enclosure; Gronwall + interval
#     Newton core; tail needs a contraction (3 sorries)
#
@main
def report():
    print(
        "b4-m2-transfers-a9: label-free D/g section; box eta/L; D3 enclosure; Gronwall + interval"
    )
    print("Newton core; tail needs a contraction (3 sorries)")
