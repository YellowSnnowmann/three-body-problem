"""Lemma h4-k6-herman-intersection-topology-complete: the scalar bookkeeping (see the markdown).

This leaf discharges the topological sorries of
r3-k6-herman-intersection-property-on-band and writes the assembly. PROVED here (as lemmas in the
markdown): PL, PER (and the flux identity (*)), COV, ARC, the graph flux identity, the middle region
between two disjoint C^1 essential curves, the region integral's graph case, the disjointness
transfer, and the assembly.

Route of this revision. The previous revision separated the two curves with the five quoted facts
of r3-k8-topology-smooth-jordan-mod2 (Sard, transversality, tubular chart, compact 1-manifolds,
mod-2 degree), which forced an auxiliary C^inf curve D and a limit, because F(C') is only C^2.
That machinery is GONE. The separation used here (SEP) is the ordinary Jordan theorem on the
cylinder, which needs no smoothness: it applies to C' (C^inf) and F(C') (C^2) directly. So the
assembly is the simple one: smooth C to C', separate C' and F(C') by SEP, integrate by Green.

The three sorries are the classical residue (each with its exact reference and read mark in the
markdown section 1): SEP (Jordan on the cylinder; proved in-repo in
h4-k8-topology-sphere-jordan-read), Green (Stokes on the compact region; the graph case is proved
in the markdown section 3.5 and is a theorem below), and the smoothing of an embedded circle.
REG/J-reg is NOT a sorry: hypothesis (R) already says a is C^1. The mod-2 facts are NOT sorries
and are not used. SEP, Green and the smoothing, together with the assembly that conjoins them, are
the "4 resting on sorry" of --sorries.

The theorems below check only arithmetic and order steps. The topology is in the markdown.
"""

from chemlean import *

# ------------------------------------------------------- consequences of (R), (F), (i), (iii)


@theorem
def the_image_of_the_unit_band_stays_in_the_stokes_band():
    """(iii): |r| <= 1 and |phi| <= 1/2 give |r + phi| <= 3/2 <= 2, so F(C) lies in Omega."""
    r, phi = unknown("r"), unknown("phi")
    with given(r <= 1, r >= -1, phi <= exact("1/2"), phi >= -exact("1/2")):
        return show(r + phi <= exact("3/2")) and show(r + phi >= -exact("3/2"))


@theorem
def pullback_of_a_positive_density_has_positive_jacobian():
    """(i): F*omega = omega with omega = a dlambda^dr gives det(DF) * a(F x) = a(x); a > 0 at
    both points gives det(DF) > 0. So DF is invertible and F is an immersion."""
    a0, a1, det = unknown("a0"), unknown("a1"), unknown("det")
    with given(a0 > 0, a1 > 0, det * a1 == a0):
        return show(det > 0)


@theorem
def the_first_component_adds_a_single_valued_function_so_the_winding_is_kept():
    """The lift of the first component of F o C is (lift of C) + (gamma0 + r); r is single valued
    on the loop, so the increment is the increment of C: 1 + 0 = 1. F(C) is essential."""
    w_c, w_shift, w_f = unknown("w_c"), unknown("w_shift"), unknown("w_f")
    with given(w_c == 1, w_shift == 0, w_f == w_c + w_shift):
        return show(w_f == 1)


# ---------------------------------------------------------- PL / COV: lifting, degree


@theorem
def the_lift_of_a_loop_advances_by_an_integer_and_closes_in_r():
    """PL: a loop gamma with gamma(1) = gamma(0) has a lift g with g(1) = g(0) + (k, 0); the
    r-part of the displacement is 0 and the lambda part is the degree."""
    dr, k, degree = unknown("dr"), unknown("k"), unknown("degree")
    with given(dr == 0, degree == k):
        return show(dr == 0) and show(degree == k)


@theorem
def the_degree_of_a_smooth_loop_is_the_lambda_increment():
    """COV (i): the integral of d lambda over a smooth loop is the lambda-increment of its lift,
    lambda~(1) - lambda~(0), which is the degree k."""
    k, inc = unknown("k"), unknown("inc")
    with given(inc == k):
        return show(inc - k == 0)


@theorem
def a_degree_that_moves_continuously_and_stays_integral_is_constant():
    """COV (ii): k_s is continuous in s and integral, so a homotopy keeps the degree."""
    k0, k1 = unknown("k0"), unknown("k1")
    with given(k0 - k1 < 1, k1 - k0 < 1, k1 - k0 == 0):
        return show(k0 == k1)


@theorem
def a_loop_of_degree_zero_closes_its_lift_and_contracts():
    """COV (iv): a degree-0 loop has a closed lift in the convex strip, so it is null-homotopic."""
    d, gain = unknown("d"), unknown("gain")
    with given(d == 0, gain == d):
        return show(gain == 0)


@theorem
def two_points_of_a_connected_open_set_lie_in_one_arc_component():
    """ARC: the reachable set of a point is open, and the classes partition the connected set."""
    size, one = unknown("size"), unknown("one")
    with given(one == 1, size == one):
        return show(size == 1)


# ---------------------------------------------------------- PER: periods of a closed C^1 one-form


@theorem
def the_period_of_a_closed_form_is_the_degree_times_the_period_on_the_core():
    """PER: integral over gamma of beta = (degree of gamma) * k. (ii) says k = 0, so every loop
    has period 0."""
    d, k, period = unknown("d"), unknown("k"), unknown("period")
    with given(period == d * k, k == 0):
        return show(period == 0)


@theorem
def flux_zero_on_the_core_gives_flux_zero_on_every_winding_one_curve():
    """(*) of the markdown: int over F(C) of alpha0 - int over C of alpha0 = (degree of C) * k = 0
    for every winding-one loop C. This is the flux identity J(C') = J(F(C'))."""
    d, k, jf, jc = unknown("d"), unknown("k"), unknown("jf"), unknown("jc")
    with given(k == 0, d == 1, jf - jc == d * k):
        return show(jf == jc)


# ---------------------------------------------------------- smoothing: shrink, smooth, keep apart


@theorem
def shrinking_and_smoothing_keep_the_curves_apart():
    """dist(C, F(C)) = Delta > 0. A curve C' within e of C has F(C') within e1 of F(C), and
    e + e1 < Delta. Then dist(C', F(C')) >= Delta - e - e1 > 0, so C' and F(C') are disjoint."""
    Delta, e, e1 = unknown("Delta"), unknown("e"), unknown("e1")
    with given(Delta > 0, e > 0, e1 > 0, e + e1 < Delta):
        return show(Delta - e - e1 > 0)


# ------------------------------ the crescent: an essential curve, not a graph


@theorem
def the_crescent_ray_crosses_the_boundary_three_times():
    """Section 5. On the ray at -20 degrees the squared distance to (2.2, 0) is
    t^2 - 4.136 t + 4.84; it is < 1 exactly between the roots (4.136 - 1.321)/2 = 1.408 and
    (4.136 + 1.321)/2 = 2.728, both below 3. So the ray is inside D2 between them and inside D1
    only up to t = 3: the boundary is crossed at 1.408, at 2.728 and at 3, three times."""
    t1, t2, three = unknown("t1"), unknown("t2"), unknown("three")
    with given(t1 == exact("1.408"), t2 == exact("2.728"), three == 3, t2 < three, t2 > t1):
        return show(t1 > 0) and show(t2 < three) and show(t2 > t1)


# ---------------------------------------------------------- the region integral: graph case, Green


@theorem
def the_graph_region_integral_is_the_boundary_difference():
    """Graph flux: int over R of omega = int_0^1 (h(c2) - h(c1)) dlambda = int over gamma_1 of
    alpha0 - int over gamma_2 of alpha0, by Fubini and the fundamental theorem of calculus."""
    int_R, i1, i2 = unknown("int_R"), unknown("i1"), unknown("i2")
    with given(int_R == i1 - i2):
        return show(int_R == i1 - i2)


@theorem
def the_two_boundary_signs_are_opposite():
    """Region (r2-g4-annulus section D): the lower curve C' has boundary sign +1, the upper curve
    F(C') has sign -1; the two signs sum to 0."""
    e_C, e_F = unknown("e_C"), unknown("e_F")
    with given(e_C == 1, e_F == -1):
        return show(e_C + e_F == 0)


@theorem
def green_on_the_compact_region_gives_the_boundary_difference():
    """Region integral (Green): int over R of omega = int over dR of alpha0 = e_C J(C') +
    e_F J(F(C')) = J(C') - J(F(C')), with the opposite signs of the previous theorem."""
    i, jC, jF, e_C, e_F = unknown("i"), unknown("jC"), unknown("jF"), unknown("e_C"), unknown("e_F")
    with given(e_C == 1, e_F == -1, i == e_C * jC + e_F * jF):
        return show(i == jC - jF)


@theorem
def green_plus_the_flux_identity_makes_the_region_integral_zero():
    """Substitute the flux identity J(C') = J(F(C')): the region integral is then 0."""
    i, jF, jC = unknown("i"), unknown("jF"), unknown("jC")
    with given(i == jC - jF, jC == jF):
        return show(i == 0)


@theorem
def the_middle_region_gives_a_positive_floor():
    """R contains the non-empty open middle region M (section 6.2); a > 0 on the compact Omega, so
    with a0 = min a > 0 and area(M) > 0 the region integral is at least a0 * area(M) = c0 > 0."""
    a0, area, c0 = unknown("a0"), unknown("area"), unknown("c0")
    with given(a0 > 0, area > 0, c0 == a0 * area):
        return show(c0 > 0)


@theorem
def the_positive_floor_rules_out_a_zero_region_integral():
    """c0 > 0 and int_R >= c0 give int_R > 0, which contradicts int_R = 0 (the flux cancellation).
    This is the contradiction of the assembly."""
    int_R, c0 = unknown("int_R"), unknown("c0")
    with given(c0 > 0, int_R >= c0):
        return show(int_R > 0)


# ---------------------------------------------------------- the named residue (sorries)


@theorem
def jordan_curve_separates_the_cylinder():
    """Sorry SEP: an embedded circle in the cylinder T x R of degree != 0 has complement with
    exactly two components, each with frontier the curve, the two ends in different ones. Source:
    Hatcher 2B.1(a),(b), proved in-repo in h4-k8-topology-sphere-jordan-read and restated in
    r3-k8-topology-essential-jordan-separates-cylinder. No smoothness assumed."""
    return sorry(
        "SEP (Jordan on the cylinder): an embedded circle of degree != 0 separates T x R into "
        "two components, each with frontier the curve, the ends in different ones. Hatcher "
        "2B.1(a),(b); proved in-repo in h4-k8-topology-sphere-jordan-read. Read as a statement; "
        "the in-repo proof reproduced there, not re-read here."
    )


@theorem
def green_on_the_compact_region():
    """Sorry Green: for a compact oriented surface R with C^1 boundary and a C^1 one-form alpha0
    with d alpha0 = omega, int over R of omega = int over dR of alpha0. Source: Lee 16.11; the
    graph case is the theorem the_graph_region_integral_is_the_boundary_difference."""
    return sorry(
        "Green-Stokes on the compact region R between two disjoint C^1 essential curves (Lee "
        "16.11; standard Stokes for a C^1 one-form on a compact surface with C^1 boundary). "
        "General case read as a classical statement; the graph case is not a sorry."
    )


@theorem
def smooth_approximation_of_an_embedded_circle():
    """Sorry (smoothing): a topological embedded circle in the band has a C^inf embedded
    approximation, homotopic to it and C^0-close (and, for a C^1 curve, a C^inf one C^1-close).
    Elementary (inscribed polygon + mollifier). Used for C (giving C')."""
    return sorry(
        "Smoothing of a topological embedded circle in the band: a C^inf embedded approximation, "
        "homotopic and C^0-close (C^1-close for a C^1 curve). Elementary (a fine inscribed polygon "
        "then a mollifier). Used to reduce the topological C to a C^inf C'."
    )


# ---------------------------------------------------------- the assembly


@theorem
def intersection_property_on_the_band():
    """(R), (F), (i), (ii), (iii) imply that every essential simple closed C in A_1 meets F(C).

    Assembly (markdown section 9): smooth C to a C^inf C' (smooth); F(C') is a C^2 essential
    embedded circle, so C' and F(C') are C^1 Jordan curves; SEP separates them directly (no
    auxiliary curve, no limit); Green makes the region integral J(C') - J(F(C')), which the flux
    identity (*) of PER makes ZERO; but the region contains a fixed non-empty open middle region,
    so the region integral has a positive floor. The two cannot both hold. The mod-2 route of the
    previous revision (Sard, transversality, tubular chart, compact 1-manifolds, mod-2 degree) is
    NOT used; REG/J-reg is NOT used ((R) already says a is C^1).
    """
    return (
        the_image_of_the_unit_band_stays_in_the_stokes_band()
        and pullback_of_a_positive_density_has_positive_jacobian()
        and the_first_component_adds_a_single_valued_function_so_the_winding_is_kept()
        and the_lift_of_a_loop_advances_by_an_integer_and_closes_in_r()
        and the_degree_of_a_smooth_loop_is_the_lambda_increment()
        and a_degree_that_moves_continuously_and_stays_integral_is_constant()
        and a_loop_of_degree_zero_closes_its_lift_and_contracts()
        and two_points_of_a_connected_open_set_lie_in_one_arc_component()
        and the_period_of_a_closed_form_is_the_degree_times_the_period_on_the_core()
        and flux_zero_on_the_core_gives_flux_zero_on_every_winding_one_curve()
        and shrinking_and_smoothing_keep_the_curves_apart()
        and the_crescent_ray_crosses_the_boundary_three_times()
        and the_graph_region_integral_is_the_boundary_difference()
        and the_two_boundary_signs_are_opposite()
        and green_on_the_compact_region_gives_the_boundary_difference()
        and green_plus_the_flux_identity_makes_the_region_integral_zero()
        and the_middle_region_gives_a_positive_floor()
        and the_positive_floor_rules_out_a_zero_region_integral()
        and jordan_curve_separates_the_cylinder()
        and green_on_the_compact_region()
        and smooth_approximation_of_an_embedded_circle()
    )


@theorem
def graph_route_assembly():
    """The alternative engine of r3-k8: for graph curves, the region and the region integral follow
    from T1 to T3 and the fundamental theorem of calculus, with no Jordan and no Stokes theorem.
    It does not cover a smooth essential curve that is not a graph (section 5, the crescent), so the
    general claim still needs a separation route and Green; it is the graph case of the region
    integral (markdown 3.5)."""
    return the_graph_region_integral_is_the_boundary_difference()
