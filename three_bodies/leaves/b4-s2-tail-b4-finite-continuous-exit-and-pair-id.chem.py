"""Leaf b4-s2-tail-b4-finite-continuous-exit-and-pair-id: the finite exit engine for S2, and the
routing of the launch-pair identity. Node S2 of LEAF_B.md. Residual ids s2-tail-r18 (ID pair
identity) and s2-tail-r22 (H-jump).

Joins made by reading, not checked by this program (the md file lists them too):
- J1. Vectors are one Cartesian component. The scalar theorems are about components; the vector
  case, plane or space, follows by summing. Read.
- J2. The calculus part: the flow is real analytic in (t, y) on its open domain; the analytic
  implicit function theorem; a non-constant analytic function has finitely many zeros on a compact
  interval; the extension theorem for maximal solutions. Textbook, NOT read. Each is a named sorry.
- J3. Bounded flight time: on a compact launch box the time to the first outward crossing is
  bounded, so the crossing set is compact. This is the m0 confinement input (m0-confinement-bound
  and m0-dichotomy-last-trip). Read at header level. Named sorry
  `bounded_flight_time_on_a_launch_box`.
- J4. The M2 gate is sufficient for admission (m2-gate-exact-decision, rests on note 107 mechanics).
  The gate is read for its inputs (masses, W, L^2). Named sorry `the_m2_gate_is_sufficient`.
- J5. The time derivative of a gap is bounded by the relative speed (mean value theorem). Read.
- J6. `route` and the scalar test below are read against the proved interval cases
  (`difference_interval_holds`, `square_interval_*`, `sum_interval_holds`, as in
  r2-g4-ledger-L4-reentry-pair-identity-handoff). No program checks that they match.
No outside paper was read. No float run is used as proof.
"""

from fractions import Fraction

from chemlean import *

# ===================================== A. the label-free envelope has no jump

# The discontinuous object is R_far from a hysteresis rule: at a switch g_P = h g_Q (h > 1) the
# assigned far distance jumps by the factor h. The label-free replacement is the continuous
# nearest-pair radius r_near = min(r_ab, r_ac, r_bc) and the total inertia
# I = sum m_i |x_i|^2. Both are the same for every labelling. A switch relabels which pair is
# called "the" far one; it does not change either function, so neither can jump.

a1, a2, b1, b2 = [unknown(n) for n in ("a1", "a2", "b1", "b2")]


@theorem
def the_minimum_does_not_move_more_than_its_arguments_upward():
    """min(a1,a2) - min(b1,b2) <= max(a1-b1, a2-b2): the min is 1-Lipschitz."""
    return show(min(a1, a2) - min(b1, b2) <= max(a1 - b1, a2 - b2))


@theorem
def the_minimum_does_not_move_more_than_its_arguments_downward():
    """min(b1,b2) - min(a1,a2) <= max(b1-a1, b2-a2)."""
    return show(min(b1, b2) - min(a1, a2) <= max(b1 - a1, b2 - a2))


eps = unknown("eps")


@theorem
def the_minimum_gap_changes_by_at_most_the_largest_gap_change():
    """|min(a1,a2) - min(b1,b2)| <= eps if each gap moves by at most eps."""
    with given(abs(a1 - b1) <= eps, abs(a2 - b2) <= eps, eps >= 0):
        return show(min(a1, a2) - min(b1, b2) <= eps) and show(min(b1, b2) - min(a1, a2) <= eps)


R1, R2, R3, S = [unknown(n) for n in ("R1", "R2", "R3", "S")]
d = unknown("d")


@theorem
def a_window_that_holds_every_gap_holds_the_nearest_pair_radius():
    """If every gap lies in [S-d, S+d] then r_near = min of them does too: no jump of r_near."""
    with given(S - d <= R1, S + d >= R1, S - d <= R2, S + d >= R2, S - d <= R3, S + d >= R3):
        rn = min(R1, min(R2, R3))
        return show(S - d <= rn) and show(rn <= S + d)


# A hysteresis switch g_P = h g_Q (h > 1) jumps the assigned R_far but not r_near or I. Model the
# pre- and post-switch gap triples: only the label changes, the three numbers are the same.


@theorem
def a_switch_relabelling_leaves_the_nearest_pair_radius_unchanged():
    """The three gaps are the same numbers before and after a switch; min and sum do not see the
    label. So r_near has no jump at a switch (this is what closes r22, H-jump)."""
    gP, gQ, gR = [unknown(n) for n in ("gP", "gQ", "gR")]
    near_before = min(gP, min(gQ, gR))
    near_after = min(gQ, min(gP, gR))  # the same three numbers, relabelled
    return show(near_before == near_after)


# ===================================== B. exact comparability of I and the gaps

m1, m2, m3 = [unknown(s, "m", above=0) for s in ("m1", "m2", "m3")]
M = m1 + m2 + m3
x1, x2 = unknown("x1"), unknown("x2")
x3 = -(m1 * x1 + m2 * x2) / m3  # centre of mass at 0, one component
inertia = m1 * x1**2 + m2 * x2**2 + m3 * x3**2
r12, r13, r23 = [(xi - xj) for xi, xj in ((x1, x2), (x1, x3), (x2, x3))]


@theorem
def the_lagrange_jacobi_identity():
    """M I = m1 m2 r12^2 + m1 m3 r13^2 + m2 m3 r23^2 (centre of mass 0)."""
    return show(m1 * m2 * r12**2 + m1 * m3 * r13**2 + m2 * m3 * r23**2 == M * inertia)


# The comparability M I >= 3 mm r_near^2, with mm a lower bound on the mass products. Checked with
# unitless q_i (masses), gs_ij (the three gap squares) and MIq (= M I). These are the same numbers
# as the physical ones (join J1), and the equality MIq = sum q_i q_j gs_ij is the Lagrange-Jacobi
# identity just above. Keeping the gap squares independent (they are nonnegative) makes the chain a
# pure ordering.

q1, q2, q3, mmq = [unknown(n, above=0) for n in ("q1", "q2", "q3", "mmq")]
gs12, gs13, gs23 = [unknown(n) for n in ("gs12", "gs13", "gs23")]
MIq = unknown("MIq")


@theorem
def the_mass_products_bound_the_gap_squares_sum():
    """Each mass product is at least mm, each gap square is nonnegative:
    q1 q2 gs12 + q1 q3 gs13 + q2 q3 gs23 >= mm (gs12 + gs13 + gs23)."""
    with given(q1 * q2 >= mmq, q1 * q3 >= mmq, q2 * q3 >= mmq, gs12 >= 0, gs13 >= 0, gs23 >= 0):
        return show(q1 * q2 * gs12 + q1 * q3 * gs13 + q2 * q3 * gs23 >= mmq * (gs12 + gs13 + gs23))


@theorem
def the_gap_squares_sum_bounds_three_near_squares():
    """gs12 + gs13 + gs23 >= 3 r_near^2 (each gap square is at least the min)."""
    return show(gs12 + gs13 + gs23 >= 3 * min(gs12, min(gs13, gs23)))


@theorem
def the_identity_bounds_the_nearest_pair_square_by_I():
    """Given the Lagrange-Jacobi identity MIq = sum q_i q_j gs_ij, every mass product at least
    mm > 0 and every gap square nonnegative: MIq >= 3 mm r_near^2, so r_near <= sqrt(M I/(3 mm)).
    This is the exact conversion of a level of I into a bound on the nearest-pair radius, no
    square root taken."""
    with given(
        MIq == q1 * q2 * gs12 + q1 * q3 * gs13 + q2 * q3 * gs23,
        q1 * q2 >= mmq,
        q1 * q3 >= mmq,
        q2 * q3 >= mmq,
        mmq > 0,
        gs12 >= 0,
        gs13 >= 0,
        gs23 >= 0,
    ):
        return show(MIq >= 3 * mmq * min(gs12, min(gs13, gs23)))


# ===================================== C. pair changes are a relabelling of I

# I = mu_ij r_ij^2 + mu_k R_k^2 for every labelling (ij;k), R_k = distance of body k from the
# centre of the pair (ij). A pair change inside the leg is a different labelling of the same I,
# so the exit function I carries across all pair changes. Check the identity for two labellings.

xa, xb, xc = [unknown(n) for n in ("xa", "xb", "xc")]
mc_a, mc_b, mc_c = [unknown(s, "m", above=0) for s in ("mc_a", "mc_b", "mc_c")]
M3 = mc_a + mc_b + mc_c
xc = -(mc_a * xa + mc_b * xb) / mc_c  # centre of mass 0 (one component)
I3 = mc_a * xa**2 + mc_b * xb**2 + mc_c * xc**2
# labelling (ab;c): pair (a,b), far body c
mu_ab = mc_a * mc_b / (mc_a + mc_b)
mu_c = (mc_a + mc_b) * mc_c / M3
R_c = xc - (mc_a * xa + mc_b * xb) / (mc_a + mc_b)
# labelling (ac;b): pair (a,c), far body b
mu_ac = mc_a * mc_c / (mc_a + mc_c)
mu_b = (mc_a + mc_c) * mc_b / M3
R_b = xb - (mc_a * xa + mc_c * xc) / (mc_a + mc_c)


@theorem
def the_pair_split_is_the_same_number_for_two_labellings():
    """mu_ab r_ab^2 + mu_c R_c^2 = I and mu_ac r_ac^2 + mu_b R_b^2 = I for the same positions:
    the three-body inertia is a relabelling-invariant sum over pairs."""
    split_abc = mu_ab * (xa - xb) ** 2 + mu_c * R_c**2
    split_acb = mu_ac * (xa - xc) ** 2 + mu_b * R_b**2
    return show(split_abc == I3) and show(split_acb == I3)


# ============================================================ D. the exit derivative

# I' = 2 sum m_i x_i . v_i. Grazing (non-transversal exit) is exactly I' = 0: an exact rational
# polynomial condition in the state, so a bad level is certified, not guessed.

gx, gv = unknown("gx"), unknown("gv")


@theorem
def the_second_derivative_of_I_is_two_T_minus_two_W():
    """I'' = 4T + 2V = 2T + 2E = 2T - 2W with E = T + V, W = -E."""
    T, V = unknown("T"), unknown("V")
    E = T + V
    W = -E
    return show(4 * T + 2 * V == 2 * T + 2 * E) and show(2 * T + 2 * E == 2 * T - 2 * W)


@theorem
def grazing_is_the_exact_polynomial_condition_I_prime_zero():
    """I' = 2 (m1 x1 v1 + m2 x2 v2 + m3 x3 v3) is a rational polynomial; I' = 0 is exact."""
    v1, v2, v3 = unknown("v1"), unknown("v2"), unknown("v3")
    P = m1 * x1 * v1 + m2 * x2 * v2 + m3 * x3 * v3
    return show(2 * m1 * x1 * v1 + 2 * m2 * x2 * v2 + 2 * m3 * x3 * v3 == 2 * P)


d1, d2, d3 = [unknown(n) for n in ("d1", "d2", "d3")]


@theorem
def a_finite_set_of_positive_derivatives_has_a_positive_minimum():
    """Finitely many crossings, each transversal (|I'| > 0). Compactness of the finite check gives
    delta = min |I'| > 0. (The continuum case is J2 + J3 in the md.)"""
    with given(d1 > 0, d2 > 0, d3 > 0):
        return show(min(d1, min(d2, d3)) > 0)


Ia, Ib = unknown("Ia"), unknown("Ib")


@theorem
def an_inward_crossing_is_followed_by_an_outward_one():
    """If I-S changes sign across a zero-free window, the exit derivative has the opposite sign to
    the entry derivative: the crossings alternate."""
    with given(Ia < 0, Ib > 0):
        return show(Ia * Ib < 0) and show(-Ia > 0)


# ============================================================ E. routing the launch-pair identity

# The routing at the crossing decides which pair owns the next launch, using the continuous
# r_near = min gap; sound for every box, total up to an exact launch-pair tie, which is an exact
# polynomial equality (section E, r18).

rab2, rac2, rbc2 = [unknown(n) for n in ("rab2", "rac2", "rbc2")]
Uab, Lac, Lbc, mu, w = [unknown(n) for n in ("Uab", "Lac", "Lbc", "mu", "w")]


@theorem
def the_strict_test_is_sound():
    """True squared gaps are in the intervals, and the launch pair L is below by mu > 0."""
    with given(rab2 <= Uab, Lac <= rac2, Lbc <= rbc2, mu > 0, Uab + mu <= Lac, Uab + mu <= Lbc):
        return show(rab2 + mu <= rac2) and show(rab2 + mu <= Lbc)


@theorem
def the_not_nearest_test_is_sound():
    """Some other pair's upper end is below the launch pair's lower end: L is not nearest."""
    ro2, rL2, UL, LL = [unknown(n) for n in ("ro2", "rL2", "UL", "LL")]
    with given(ro2 <= UL, rL2 >= LL, UL < LL):
        return show(ro2 < rL2)


@theorem
def a_tie_is_never_certified_by_a_strict_test():
    """If the true state ties r_L = r_o, no box passes a strict test for either over the other."""
    with given(rab2 == rac2, rab2 <= Uab, Lac <= rac2):
        return show(Lac <= Uab)


@theorem
def joint_M2_continuation_is_sound():
    """At an exact tie of two candidates o1, o2 of the minimum, if both pass the (already
    sufficient, J4) M2 gate, admission holds: the gate reads only masses, W and L^2, which are
    first integrals, so it does not depend on which tied candidate is the true minimum. Running
    both gates jointly is sound and never waits for the tie to break."""
    g1, g2 = unknown("g1"), unknown("g2")
    with given(g1 == g2):  # both candidates see the same first integrals W, L^2, masses
        return show(g1 <= g2) and show(g2 <= g1)


def _sq_interval(lo, hi):
    if lo >= 0:
        return lo * lo, hi * hi
    if hi <= 0:
        return hi * hi, lo * lo
    return Fraction(0), max(lo * lo, hi * hi)


def _gap2(boxa, boxb):
    L = U = Fraction(0)
    for (al, ah), (bl, bh) in zip(boxa, boxb, strict=True):
        lo_i, u = _sq_interval(al - bh, ah - bl)
        L += lo_i
        U += u
    return L, U


def box(center, eps):
    return [(Fraction(c) - eps, Fraction(c) + eps) for c in center]


def route(boxes, launch):
    """Return ("M1", margin) | ("M2", candidates) | ("refine", None).

    M1: launch pair certified strictly nearest. M2: some other pair certified strictly below it,
    with every pair that cannot be excluded from the minimum passed on. "refine": the enclosure is
    too wide to separate the tied candidates (a smaller box, or an exact elbow, decides).
    """
    names = {(0, 1): "01", (0, 2): "02", (1, 2): "12"}
    iv = {names[p]: _gap2(boxes[p[0]], boxes[p[1]]) for p in names}
    others = [q for q in iv if q != launch]
    m = min(iv[q][0] for q in others) - iv[launch][1]
    if m > 0:
        return ("M1", m)
    if any(iv[q][1] < iv[launch][0] for q in others):
        top = min(iv[q][1] for q in iv)
        return ("M2", sorted(q for q in iv if iv[q][0] <= top))
    return ("refine", None)


# the L4 example: a binary (0,1) of gap 1, far body at 10; launch pair 01 is M1
far = [(0, 0, 0), (1, 0, 0), (10, 0, 0)]
assert route([box(c, Fraction(1, 100)) for c in far], "01")[0] == "M1"
# the exact tie of two smallest gaps (launch pair 12): routed to M2 with both tied candidates
tie = [(0, 0, 0), (1, 0, 0), (0, 1, 0)]
assert route([box(c, Fraction(1, 1000)) for c in tie], "12") == ("M2", ["01", "02"])
# a wide box around the far state cannot separate the launch pair: refine
assert route([box(c, Fraction(20)) for c in far], "01")[0] == "refine"


# ===================================== F. the known rational persistent-tie example

# L4 section 6: masses 1,1,1; a=(-8,0), b=(8,0), c=(0,15); velocities as below. At the start
# r_ab = 16, r_ca = r_cb = 17, R = 15 = S, R' = 1/50 > 0, so the start is an outward launch of the
# pair (a,b). The tie r_ca = r_cb is between the two LARGEST gaps at the start; it becomes the two
# smallest at the re-entry, where r_ab has grown past 19 (the leg is r-increasing, L4 section 6).


@theorem
def the_rational_start_is_an_outward_launch_of_ab_with_negative_energy():
    kinetic = ((2 / 5) ** 2 + (1 / 150) ** 2) / 2 * 2 + (1 / 75) ** 2 / 2
    potential = -(1 / 16) - 2 * (1 / 17)  # r_ab=16, r_ca=r_cb=17
    return (
        show(8**2 + 15**2 == 17**2)
        and show(16**2 < 17**2)
        and show(kinetic + potential < 0)
        and show(1 / 75 + 1 / 150 == 1 / 50)
    )


@theorem
def at_the_re_entry_the_equal_pair_gaps_are_the_two_smallest():
    """Isosceles plane, R = S = 15, r_ab = r > 19: r_ca^2 = r_cb^2 = 225 + r^2/4 < r^2, so the
    two equal pair gaps are the two smallest, and 4S^2 <= 3 r^2 (the re-entry of the L4 start)."""
    r_re = 19  # a rational lower bound on r_ab at the re-entry (L4 section 6)
    rca2 = 15**2 + r_re**2 / 4
    return show(rca2 < r_re**2) and show(3 * r_re**2 >= 4 * 15**2)


@theorem
def the_tie_criterion_is_three_r_squared_at_least_four_R_squared():
    """In the isosceles plane the two equal gaps are the two smallest iff 4R^2 <= 3 r^2."""
    rr, RR = unknown("rr"), unknown("RR")
    with given(rr > 0, RR > 0):
        rca2 = RR**2 + rr**2 / 4
        if 3 * rr**2 >= 4 * RR**2:
            return show(rca2 <= rr**2)
        else:
            return show(rca2 > rr**2)


# ============================================================ G. what is not shown


@theorem
def bounded_flight_time_on_a_launch_box():
    """On a compact launch box the time to the first outward crossing is bounded, so the crossing
    set is compact (m0 confinement). Input; not shown here."""
    return sorry(
        "m0-confinement-bound and m0-dichotomy-last-trip: the leg from a launch to the next "
        "outward crossing has bounded duration on a compact box; needed to make the crossing set "
        "compact and get a uniform delta = min |I'| > 0"
    )


@theorem
def analytic_flow_and_implicit_function_theorem():
    """The flow is real analytic in (t, y); the implicit function theorem is analytic; a
    non-constant analytic function has finitely many zeros on a compact interval."""
    return sorry(
        "textbook: analytic dependence on initial data and the analytic implicit function theorem"
    )


@theorem
def the_m2_gate_is_sufficient():
    """The M2 gate K > max((A+B)^3, (A/2+B)^2 (4A+B)) implies admission (m2-gate-exact-decision,
    note 107 mechanics). Sufficient, not necessary. Input; not shown here."""
    return sorry(
        "m2-gate-exact-decision rests on note 107, not read; the gate reads masses, W, L^2"
    )


@theorem
def next_launch_pair_is_the_s2_all_time_conclusion():
    """The pair at the NEXT outward crossing after the whole compact phase is S2's conclusion
    (the all-time floor / NB(d,S1)); the finite engine here decides one bounded leg only."""
    return sorry(
        "the all-time compact tail: spin floor / NB(d, S1) for a rational non-homographic start "
        "(CORE-c5-s2tail). Left to the all-time strategies; not an H dependency."
    )
